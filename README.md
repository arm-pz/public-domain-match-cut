# public-domain-match-cut

An agent skill that builds a short match-cut video (one shape, like a circle, stays in the same spot while the picture changes every fraction of a second) using only public-domain or CC0 images from ten museum and archive libraries. It aligns the shapes, renders an mp4 with ffmpeg, and writes a credits file. No editing skills, no stock fees.

Method adapted from a thread by Simplifying AI ([@simplifyinAI](https://x.com/simplifyinAI/status/2127604374159630714)). The skill adds a licence check on every image and a tested alignment-and-render script.

## Install

```
npx skills add arm-pz/public-domain-match-cut
```

Or copy this folder into your agent's skills directory (`~/.claude/skills/`, `.agents/skills/`, `.cursor/skills/`). It needs `python3` with Pillow, and `ffmpeg`.

Check it loaded: the skill `public-domain-match-cut` appears in your agent's skill list.

## Try it

- "Make me a 5 second match cut of circles using free public domain images."
- "Do a triangle version with pictures from the Met and NASA."
- "I want a loop where a clock, a plate and the moon sit in the same spot, using images I can legally reuse."

## What is in it

| File | Purpose |
| --- | --- |
| `SKILL.md` | The 9-step method |
| `references/sources.md` | The ten libraries, how to search each, the licence to trust |
| `references/alignment.md` | Anchor estimation, shot order, pacing |
| `scripts/build_match_cut.py` | `check` and `render` a manifest into mp4 plus `credits.md` |
| `scripts/test_build_match_cut.py` | Self-check: `python3 -I scripts/test_build_match_cut.py` |
| `evals/` | Prompts and trigger cases |

## Boundaries

- Handles: sourcing public-domain images around one shape and rendering a silent match cut.
- Does not handle: editing your own footage, storyboarding an existing reel (use `reel-cutaway-storyboard`), AI-generated media, or plain stock-photo hunting.

## Test results (0.1.0)

- Script: 6 pass, 0 fail (run).
- Trigger cases: 10 reviewed by hand, 0 executed in a live session.
- Not verified: live queries for Library of Congress, Europeana, Smithsonian, Rijksmuseum, NYPL and National Gallery of Art.

## Licence

MIT-0. See `LICENSE`. Images you fetch keep their own licences; the credits file records them.

Part of [Skillsmith](https://skillsmith.tech).
