# public-domain-match-cut

An agent skill that builds a short match-cut video from public-domain and CC0 images in museum and archive libraries. One shape, such as a circle, stays in the same spot while the picture changes. It checks each licence, aligns the shots, and renders a silent mp4 plus a credits file. No editing skills, no stock fees. Works with Claude Code, Cursor and similar agents.

```
npx skills add arm-pz/public-domain-match-cut
```

Also on ClawHub: https://clawhub.ai/arm-pz/skills/public-domain-match-cut

Or copy this folder into your agent's skills directory (`~/.claude/skills/`, `.agents/skills/`, `.cursor/skills/`). It needs `python3` with Pillow, and `ffmpeg`.

Check it loaded: the skill `public-domain-match-cut` appears in your agent's skill list.

## Ask it things like

- "Make me a 5 second match cut of circles using free public domain images."
- "Do a triangle version with pictures from the Met and NASA."
- "I want a loop where a clock, a plate and the moon sit in the same spot, using images I can legally reuse."
- "A copyright-free rapid-cut montage from Wikimedia and archive photos, no stock footage."

This is not [Sac-Y/match-cut](https://github.com/Sac-Y/match-cut), which makes beat-synced product promo films (often through Renoise), and not [match-cut-finder](https://www.skills.sh/qiyascc/ai-skills/match-cut-finder), which finds cuts in footage you already have. Two other GitHub drafts, [JustinPerea/match-cut](https://github.com/JustinPerea/match-cut) and [thomasmillercarr/match-cut-skill](https://github.com/thomasmillercarr/match-cut-skill), explore the same public-domain stills idea under the shorter name `match-cut`.

For a storyboard of cutaways on a reel you already shot, use [reel-cutaway-storyboard](https://github.com/arm-pz/reel-cutaway-storyboard) instead.

Method adapted from a thread by Simplifying AI ([@simplifyinAI](https://x.com/simplifyinAI/status/2127604374159630714)). This skill adds a licence check on every image and a tested alignment-and-render script.

## What is in it

| File | Purpose |
| --- | --- |
| `SKILL.md` | The 9-step method |
| `references/sources.md` | The ten libraries, how to search each, the licence to trust |
| `references/alignment.md` | Anchor estimation, shot order, pacing |
| `scripts/build_match_cut.py` | `check` and `render` a manifest into mp4 plus `<output>.credits.md` |
| `scripts/preview_anchor.py` | Contact sheet of each shot's anchor circle |
| `scripts/test_build_match_cut.py` | Self-check: `python3 -I scripts/test_build_match_cut.py` |
| `evals/` | Prompts and trigger cases |

## Boundaries

- Handles: sourcing public-domain images around one shape and rendering a silent match cut.
- Does not handle: editing your own footage, storyboarding an existing reel (use `reel-cutaway-storyboard`), AI-generated media, or plain stock-photo hunting.

## Test results (0.1.1)

- Script tests are in `scripts/test_build_match_cut.py` (licence allow/deny list, coverage warning, end card, preview sheet, credits path).
- Trigger cases: 10 reviewed by hand in 0.1.0, 0 executed in a live session.
- Not verified: live queries for Library of Congress, Europeana, Smithsonian, Rijksmuseum, NYPL and National Gallery of Art.

## Licence

MIT-0. See `LICENSE`. Images you fetch keep their own licences; the credits file records them.

Part of [Skillsmith](https://skillsmith.tech).
