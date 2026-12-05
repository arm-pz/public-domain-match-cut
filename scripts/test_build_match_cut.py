#!/usr/bin/env python3
"""Self-check: python3 -I scripts/test_build_match_cut.py  (needs Pillow and ffmpeg)."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import build_match_cut as b  # noqa: E402
from PIL import Image, ImageDraw  # noqa: E402

SCRIPT = Path(__file__).parent / "build_match_cut.py"


def circle_image(path, size, centre, radius, colour):
    im = Image.new("RGB", size, (30, 30, 30))
    ImageDraw.Draw(im).ellipse([centre[0] - radius, centre[1] - radius, centre[0] + radius, centre[1] + radius], fill=colour)
    im.save(path)


def shot(name, cx, cy, r, **kw):
    d = {"file": name, "cx": cx, "cy": cy, "r": r, "title": "t", "library": "Test", "license": "CC0",
         "source_url": "https://example.org/x"}
    d.update(kw)
    return d


class Tests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        circle_image(self.dir / "a.png", (800, 600), (200, 150), 80, (250, 40, 40))     # off-centre, edge-adjacent
        circle_image(self.dir / "b.png", (1200, 900), (900, 700), 200, (40, 250, 40))   # big, bottom right
        circle_image(self.dir / "c.png", (300, 300), (150, 150), 20, (40, 40, 250))     # small, needs upscale

    def tearDown(self):
        self.tmp.cleanup()

    def manifest(self, shots, **kw):
        m = {"output": "out.mp4", "size": [400, 400], "fps": 10, "seconds": 3, "shots": shots}
        m.update(kw)
        return m

    def test_license_gate(self):
        for ok in ("CC0", "Public Domain Mark 1.0", "No known copyright restrictions", "PD-US", "CC0 1.0"):
            self.assertTrue(b.license_ok(ok), ok)
        for bad in ("", "CC BY 4.0", "CC-BY-SA", "All rights reserved", "Rights reserved - free text"):
            self.assertFalse(b.license_ok(bad), bad)

    def test_validate_flags_problems(self):
        m = self.manifest([shot("a.png", 200, 150, 80, license="CC BY 4.0"), shot("missing.png", 1, 1, 5)])
        errors, _ = b.validate(m, self.dir)
        text = "\n".join(errors)
        self.assertIn("licence", text)
        self.assertIn("file not found", text)
        errors, _ = b.validate(self.manifest([shot("a.png", 200, 150, 80)]), self.dir)
        self.assertIn("at least 2 shots", errors[0])
        errors, _ = b.validate(self.manifest([shot("a.png", 9000, 150, 80), shot("b.png", 900, 700, 200)]), self.dir)
        self.assertTrue(any("outside" in e for e in errors))
        errors, _ = b.validate(self.manifest([{"file": "a.png"}, shot("b.png", 900, 700, 200)]), self.dir)
        self.assertTrue(any("missing 'cx'" in e for e in errors))

    def test_frame_plan_sums(self):
        self.assertEqual(sum(b.frame_plan(7, 30, 5)), 150)
        self.assertEqual(b.frame_plan(3, 10, 1), [4, 3, 3])

    def test_shape_lands_on_target(self):
        target = {"cx": 0.5, "cy": 0.5, "r": 0.25}
        for name, cx, cy, r, col in (("a.png", 200, 150, 80, (250, 40, 40)), ("b.png", 900, 700, 200, (40, 250, 40)),
                                     ("c.png", 150, 150, 20, (40, 40, 250))):
            with Image.open(self.dir / name) as im:
                frame = b.place(im, shot(name, cx, cy, r), (400, 400), target)
            self.assertEqual(frame.size, (400, 400))
            # centre pixel carries the shape colour, and a point 0.8 radii out still does; 1.3 radii out does not
            def near(p):
                return all(abs(p[i] - col[i]) < 40 for i in range(3))
            self.assertTrue(near(frame.getpixel((200, 200))), name)
            self.assertTrue(near(frame.getpixel((200 + 80, 200))), name)
            self.assertFalse(near(frame.getpixel((200 + 130, 200))), name)

    def test_cli_check_and_render(self):
        m = self.manifest([shot("a.png", 200, 150, 80), shot("b.png", 900, 700, 200), shot("c.png", 150, 150, 20)])
        mp = self.dir / "manifest.json"
        mp.write_text(json.dumps(m))
        r = subprocess.run([sys.executable, str(SCRIPT), "check", str(mp)], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertFalse((self.dir / "out.mp4").exists())
        r = subprocess.run([sys.executable, str(SCRIPT), "render", str(mp)], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        probe = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_frames", "-show_entries",
                                "stream=nb_read_frames,width,height", "-of", "json", str(self.dir / "out.mp4")],
                               capture_output=True, text=True)
        s = json.loads(probe.stdout)["streams"][0]
        self.assertEqual((s["width"], s["height"], int(s["nb_read_frames"])), (400, 400, 30))
        self.assertIn("1. t, Test, CC0.", (self.dir / "credits.md").read_text())

    def test_cli_rejects_bad_licence(self):
        m = self.manifest([shot("a.png", 200, 150, 80, license="CC BY 4.0"), shot("b.png", 900, 700, 200)])
        mp = self.dir / "manifest.json"
        mp.write_text(json.dumps(m))
        r = subprocess.run([sys.executable, str(SCRIPT), "render", str(mp)], capture_output=True, text=True)
        self.assertEqual(r.returncode, 1)
        self.assertFalse((self.dir / "out.mp4").exists())


if __name__ == "__main__":
    unittest.main(verbosity=2)
