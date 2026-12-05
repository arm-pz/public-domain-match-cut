#!/usr/bin/env python3
"""Align images on one shared shape and render a match-cut mp4.

Usage:
  build_match_cut.py check  manifest.json     # validate only, no rendering
  build_match_cut.py render manifest.json     # validate, align, render mp4 + credits.md

Manifest (JSON):
{
  "output": "match-cut.mp4",
  "size": [1080, 1080],            # output width, height in pixels
  "fps": 30,
  "seconds": 5,                    # total length; shots share it equally
  "target": {"cx": 0.5, "cy": 0.5, "r": 0.28},   # fractions of width, height, min(width, height)
  "shots": [
    {"file": "clock.jpg", "cx": 412, "cy": 300, "r": 120,   # shape centre and radius, source pixels
     "title": "...", "creator": "...", "library": "Wikimedia Commons",
     "license": "CC0", "source_url": "https://..."}
  ]
}

Needs Pillow and ffmpeg on PATH. Exit codes: 0 ok, 1 manifest problem, 2 render failure.
"""
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageFilter

# Licence strings accepted as "free to reuse without conditions". Anything else is rejected.
PD_MARKERS = ("cc0", "cc-zero", "public domain", "pdm", "no known copyright", "pd-", "pd ")
REQUIRED_SHOT = ("file", "cx", "cy", "r", "title", "library", "license", "source_url")


def license_ok(text):
    t = str(text).strip().lower()
    if not t or t.startswith("cc by") or t.startswith("cc-by"):
        return False
    return any(m in t for m in PD_MARKERS)


def validate(manifest, base):
    """Return (errors, warnings) for a loaded manifest. base = folder holding the image files."""
    errors, warnings = [], []
    shots = manifest.get("shots")
    if not isinstance(shots, list) or len(shots) < 2:
        return ["need at least 2 shots"], warnings
    size = manifest.get("size", [1080, 1080])
    fps = manifest.get("fps", 30)
    seconds = manifest.get("seconds", 5)
    if not (isinstance(size, list) and len(size) == 2 and all(isinstance(v, int) and v > 0 for v in size)):
        errors.append("size must be [width, height] in whole pixels")
    if not isinstance(fps, int) or fps < 1:
        errors.append("fps must be a positive integer")
    if not isinstance(seconds, (int, float)) or seconds <= 0:
        errors.append("seconds must be positive")
    elif isinstance(fps, int) and fps >= 1 and len(shots) > fps * seconds:
        errors.append(f"{len(shots)} shots do not fit in {fps * seconds:g} frames; add seconds or drop shots")
    tgt = manifest.get("target", {"cx": 0.5, "cy": 0.5, "r": 0.28})
    for k in ("cx", "cy", "r"):
        if not isinstance(tgt.get(k), (int, float)) or not 0 < tgt[k] < 1:
            errors.append(f"target.{k} must be a fraction between 0 and 1")
    seen = set()
    for i, s in enumerate(shots, 1):
        tag = f"shot {i}"
        for k in REQUIRED_SHOT:
            if k not in s or s[k] in ("", None):
                errors.append(f"{tag}: missing '{k}'")
        if any(f"{tag}: missing" in e for e in errors):
            continue
        if not license_ok(s["license"]):
            errors.append(f"{tag}: licence '{s['license']}' is not a public-domain or CC0 dedication")
        if not str(s["source_url"]).startswith("http"):
            errors.append(f"{tag}: source_url must be an http(s) link")
        if s["r"] <= 0:
            errors.append(f"{tag}: r must be positive")
        if s["file"] in seen:
            warnings.append(f"{tag}: '{s['file']}' already used; repeated images weaken the cut")
        seen.add(s["file"])
        path = base / s["file"]
        if not path.is_file():
            errors.append(f"{tag}: file not found: {path}")
            continue
        try:
            with Image.open(path) as im:
                w, h = im.size
        except Exception as exc:  # unreadable image
            errors.append(f"{tag}: cannot open image ({exc})")
            continue
        if not (0 <= s["cx"] < w and 0 <= s["cy"] < h):
            errors.append(f"{tag}: centre ({s['cx']}, {s['cy']}) is outside the {w}x{h} image")
        elif isinstance(size, list) and len(size) == 2 and not errors:
            scale = tgt["r"] * min(size) / s["r"]
            if scale > 4:
                warnings.append(f"{tag}: needs {scale:.1f}x upscale; will look soft, prefer a larger image")
    return errors, warnings


def place(im, shot, size, target):
    """Return an RGB frame with the shot's shape centre and radius moved onto the target."""
    W, H = size
    tcx, tcy, tr = target["cx"] * W, target["cy"] * H, target["r"] * min(W, H)
    im = im.convert("RGB")
    cx, cy, r = float(shot["cx"]), float(shot["cy"]), float(shot["r"])
    s = tr / r
    if s < 1:  # shrink first so the affine step does not alias
        im = im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), Image.LANCZOS)
        cx, cy, s = cx * s, cy * s, 1.0
    # blurred cover-scaled backdrop for any area the image does not reach
    k = max(W / im.width, H / im.height)
    bg = im.resize((max(W, round(im.width * k)), max(H, round(im.height * k))), Image.BILINEAR)
    left, top = (bg.width - W) // 2, (bg.height - H) // 2
    bg = bg.crop((left, top, left + W, top + H)).filter(ImageFilter.GaussianBlur(24))
    # inverse affine: destination (x, y) -> source (x/s - (tcx - s*cx)/s, ...)
    ox, oy = tcx - s * cx, tcy - s * cy
    coeffs = (1 / s, 0, -ox / s, 0, 1 / s, -oy / s)
    moved = im.transform((W, H), Image.AFFINE, coeffs, resample=Image.BICUBIC)
    mask = Image.new("L", im.size, 255).transform((W, H), Image.AFFINE, coeffs, resample=Image.BILINEAR)
    return Image.composite(moved, bg, mask)


def frame_plan(n_shots, fps, seconds):
    """Frames each shot is held for, summing to fps*seconds, as even as possible."""
    total = round(fps * seconds)
    base, extra = divmod(total, n_shots)
    return [base + (1 if i < extra else 0) for i in range(n_shots)]


def render(manifest, base):
    size = tuple(manifest.get("size", [1080, 1080]))
    fps = manifest.get("fps", 30)
    seconds = manifest.get("seconds", 5)
    target = manifest.get("target", {"cx": 0.5, "cy": 0.5, "r": 0.28})
    out = (base / manifest.get("output", "match-cut.mp4")).resolve()
    if not shutil.which("ffmpeg"):
        print("ffmpeg not found on PATH", file=sys.stderr)
        return 2
    plan = frame_plan(len(manifest["shots"]), fps, seconds)
    with tempfile.TemporaryDirectory() as tmp:
        n = 0
        for shot, hold in zip(manifest["shots"], plan):
            with Image.open(base / shot["file"]) as im:
                frame = place(im, shot, size, target)
            for _ in range(hold):
                frame.save(Path(tmp) / f"f{n:05d}.jpg", quality=92)
                n += 1
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(fps), "-i", f"{tmp}/f%05d.jpg",
               "-c:v", "libx264", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(out)]
        res = subprocess.run(cmd, capture_output=True, text=True)
        if res.returncode != 0:
            print(res.stderr, file=sys.stderr)
            return 2
    lines = ["# Image credits", "", f"Video: {out.name}", ""]
    for i, s in enumerate(manifest["shots"], 1):
        who = f" by {s['creator']}" if s.get("creator") else ""
        lines.append(f"{i}. {s['title']}{who}, {s['library']}, {s['license']}. {s['source_url']}")
    (out.parent / "credits.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"wrote {out} ({n} frames) and credits.md")
    return 0


def main(argv):
    if len(argv) != 3 or argv[1] not in ("check", "render"):
        print(__doc__)
        return 1
    mpath = Path(argv[2])
    try:
        manifest = json.loads(mpath.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        print(f"cannot read manifest: {exc}", file=sys.stderr)
        return 1
    errors, warnings = validate(manifest, mpath.parent)
    for w in warnings:
        print(f"WARN {w}")
    for e in errors:
        print(f"FAIL {e}")
    if errors:
        print(f"{len(errors)} fail, {len(warnings)} warn")
        return 1
    print(f"manifest ok: {len(manifest['shots'])} shots, {len(warnings)} warn")
    return render(manifest, mpath.parent) if argv[1] == "render" else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
