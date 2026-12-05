# Changelog

## 0.1.1 (2026-12-05)

Fixes from a dry run that built a skillsmith.tech intro with the 0.1.0 skill.

- Licence gate is now a deny-list plus an allow-list. Mixed strings such as "Non-free; not public domain", "CC BY 4.0, CC0 remix" and "Public domain in some countries" are rejected.
- Default target radius is 0.38 (was 0.28). `check` warns when a placed image will not cover the frame.
- Optional `end_card` in the manifest is rendered in the same pass as the cut (text, optional subtitle and ring).
- Credits are written to `<output>.credits.md`, and creator strings are cleaned (HTML stripped, doubled Commons labels collapsed).
- New `scripts/preview_anchor.py` draws a contact sheet of the manifest anchors.
- Frame review uses mid-shot indices printed by `render`, and ffmpeg `-fps_mode passthrough` instead of deprecated `-vsync 0`.
- Pillow is listed in `requires` and in step 7.
- `references/sources.md` now covers NASA https and `~large.jpg` / `~orig.jpg` fallback, Wikimedia User-Agent, throttling, retry, Pillow checks and `iiurlwidth=2400`, Met per-object assertions and creator fallback, and Internet Archive trusted collections.

## 0.1.0 (2026-12-05)
- Initial release. Turns the 4-step match-cut method from Simplifying AI (@simplifyinAI) into a skill: fixed list of ten public-domain libraries, per-image licence gate, anchor alignment, mp4 render and credits file.
- Includes `scripts/build_match_cut.py` (check and render) with 6 passing unit tests, and 10 trigger cases.
- Tests: 6 script tests pass (run); 10 trigger cases reviewed by hand against the description, not executed in a live agent session; 0 fail, 1 warn from check_skill.py (PyYAML missing, simple parser used).
- Discovery kit (findable, 2026-12-05): kept slug public-domain-match-cut; About, topics and README opening drafted in discovery-kit.md and .github-meta.md. Not applied to GitHub yet.
- Not verified: Library of Congress, Europeana, Smithsonian, Rijksmuseum, NYPL and National Gallery of Art queries (blocked by bot check or need keys); see `references/sources.md`.
