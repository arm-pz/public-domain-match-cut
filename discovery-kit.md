# Discovery kit: public-domain-match-cut

Audited 5 December 2026 (IST, Asia/Calcutta). The GitHub repo does not exist yet, so there is no live About panel, topics, homepage, release or social preview to measure. Public apply commands are drafted only; do not run them until Abdul creates `arm-pz/public-domain-match-cut` and says to apply.

## 0. Baseline

### Name searches

| Query | Project found? | Who ranks instead | Where those are listed |
|---|---|---|---|
| `public-domain-match-cut` | No (repo uncreated; 0 GitHub repos with this name; skills.sh count 0; ClawHub API `results: []`) | Nothing under this exact name | — |
| `public-domain-match-cut` + "github" / "agent skill" | No | — | — |
| `arm-pz/public-domain-match-cut` | No; GitHub API 404 | — | — |
| `match-cut` / `match-cut` + "agent skill" | No (this project). The name is already taken by others | **Sac-Y/match-cut** (146 GitHub stars, 38 skills.sh installs): 20-second product promo films through Renoise. Also listed on skill123.app. **qiyascc/ai-skills/match-cut-finder** (11 skills.sh installs): finds match cuts in footage you already have. **priyanshsharma21/aansh-video/match-cut** (4 skills.sh installs). **abundantbeing/matchcut** (6 GitHub stars): product launch films | GitHub, skills.sh, Skill123 |
| `public domain match cut` (GitHub repo search) | No | Two 0-star same-job drafts: [JustinPerea/match-cut](https://github.com/JustinPerea/match-cut) (created 3 Dec 2026) and [thomasmillercarr/match-cut-skill](https://github.com/thomasmillercarr/match-cut-skill) (created 2 Dec 2026). Both describe match-cut videos from public-domain museum and library images. Neither has a license, topics, or a skills.sh / ClawHub listing | GitHub only |
| skills.sh `match-cut` | No | Sac-Y and match-cut-finder lead; the rest are adjacent video-editing skills (fuzzy). Query `public-domain-match-cut` and `public domain match cut` both return 0 skills | skills.sh |
| ClawHub `match-cut` / `public-domain-match-cut` | No real hit. Exact slug: empty results. "match-cut" returned one unrelated skill (`scoping-changes`) | No match-cut skill is listed on ClawHub | clawhub.ai API, 5 Dec 2026 |

### Task searches

Searched on the web, GitHub and skills.sh. This project is unpublished, so it appears nowhere. What does appear:

- Product-promo match cuts: Sac-Y/match-cut, abundantbeing/matchcut, various motion-design skills on skills.sh.
- Finding cuts in existing clips: match-cut-finder.
- The viral method itself: Simplifying AI's thread, and write-ups that repeat the ten-library prompt (for example playbooks crediting @benkaluza). Those posts teach the idea; they are not installable skills under this name.
- Same-job drafts on GitHub, 0 stars, not in directories (JustinPerea, thomasmillercarr).

### Repo metadata (local draft only)

| Field | Today |
|---|---|
| Description, homepage, topics, releases, social preview | Not set (no remote repo) |
| License | MIT-0 file present |
| README opening | Named the task, but did not disambiguate Sac-Y/match-cut or the same-job drafts |
| Install line | `npx skills add arm-pz/public-domain-match-cut` (present) |
| Last push | Local commit only |

Gaps to close once the repo exists: About, topics, homepage (leave empty until a skillsmith.tech page ships), a tagged `v0.1.0` release, and a social preview image.

## 1. Target queries

Phrases a stranger would type. None depend on knowing arm-pz or the skill name. Written from two capabilities: (A) a shape-locked match-cut video, (B) public-domain / copyright-safe museum and archive images.

1. make a match cut video of circles from public domain images
2. 5 second match cut of plates, clocks and the moon
3. public domain museum images montage where the shape stays in the same spot
4. copyright free match cut from Wikimedia and the Met
5. agent skill to render a shape match-cut mp4 without stock footage
6. copyright-safe rapid cut video from NASA and archive photos
7. everything is a circle montage from free library images
8. how to make a match cut with public domain photographs
9. triangle match cut video from museum collections
10. no stock fees match cut from CC0 images

## 2. Name decision

**Keep the slug `public-domain-match-cut` for both the repo and the skill `name`.** Do not shorten it to `match-cut`.

Why:

- **The name says the job.** "Match cut" is what people type for the effect; "public domain" is the differentiator (museum and archive images, licence-checked, no stock fees). Together they match queries 1, 3, 4, 8 and 10.
- **`match-cut` is already taken by a different, established skill.** Sac-Y/match-cut has 146 GitHub stars and leads skills.sh for that query (38 installs), plus a Skill123 page. It makes paid/generated product promos through Renoise, not public-domain stills. A repo named `match-cut` would rank under it forever, and installers would mix the two up. GitHub also has 106 repos with `match-cut` in the name (text-match-cut apps, ML papers, and the 0-star drafts).
- **The exact slug is free.** `public-domain-match-cut` in:name is 0 repos; `topic:public-domain-match-cut` is 0; `arm-pz/public-domain-match-cut` is 404; skills.sh and ClawHub have no listing under this name.
- **Same-job drafts exist, but they are not established.** JustinPerea/match-cut and thomasmillercarr/match-cut-skill (both 0 stars, 2–3 Dec 2026, no license, not on skills.sh or ClawHub) already took the shorter names. Duplicating `match-cut` would add a third same-name, same-job repo under Sac-Y. Keeping the longer, clearer slug is the cheaper way to stay findable. They are worth a disambiguation line, not a rename or a halt.

Qualifying the README and About is still required, because searches for plain "match cut skill" will keep surfacing Sac-Y first.

## 3. GitHub listing

Homepage: leave empty until a page exists at skillsmith.tech.

**About (description, 350 character limit):**

```
Agent skill that builds a short match-cut video from public-domain and CC0 museum and archive images. One shape stays in the same spot while the picture changes. It checks each licence, aligns the shots, and renders an mp4 plus credits. Works with Claude Code, Cursor and similar agents.
```

**Topics:** `agent-skills`, `claude-code`, `cursor`, `openclaw`, `ffmpeg`, `public-domain`, `match-cut`, `cc0`, `wikimedia-commons`, `museum`, `video-editing`, `montage`

Topic counts checked on GitHub (5 Dec 2026): agent-skills 53,512; claude-code 139,420; cursor 24,495; openclaw 10,623; ffmpeg 22,413; public-domain 1,577; match-cut 6; cc0 1,126; wikimedia-commons 246; museum 687; video-editing 5,385; montage 79. Skipped unused or untrue topics (`matchcut` had 0 repos; `qoder` and `codex` are not claimed in this skill).

## 4. README opening

See the rewritten `README.md` in this folder. First screen: task and audience, the install line, four "ask it" prompts, a disambiguation line for Sac-Y/match-cut, match-cut-finder and the two same-job drafts, and a sibling line for `reel-cutaway-storyboard`.

## 5. Release notes

Draft for a first tagged release, once the repo exists and Abdul asks to tag it:

```
v0.1.0

Agent skill that builds a short silent match-cut video from public-domain and CC0 images in ten museum and archive libraries. It checks each licence, aligns one shape to the same spot, and renders an mp4 plus a credits file.

Includes scripts/build_match_cut.py (check and render) with passing unit tests.

Install: npx skills add arm-pz/public-domain-match-cut

Method adapted from Simplifying AI (@simplifyinAI). Not the same project as Sac-Y/match-cut (product promo films).
```

## 6. Site page

Draft in `site-page.md`. The Example slot is left empty: this repo has only synthetic test frames, not a finished cut from real library images. Fill that slot after a real run, then hand the page to `publish-pipeline` for skillsmith.tech.

## 7. Distribution list

Checked 5 Dec 2026. Submit nothing until Abdul approves each one.

| Surface | How it ingests (as checked) | Entry text | Effort |
|---|---|---|---|
| skills.sh | Public GitHub skills are searchable once the repo is public; no separate submission form was found. Confirm on [skills.sh](https://skills.sh) after publish. | Uses the repo README and SKILL.md. One line: "Agent skill: short match-cut videos from public-domain museum images. `npx skills add arm-pz/public-domain-match-cut`" | Low, if auto-index works |
| ClawHub (clawhub.ai) | Publish is a separate CLI step (`clawhub skill publish`), not automatic from GitHub. Search today has no listing under this slug. | Same one-liner, slug `public-domain-match-cut` | Medium; needs Abdul's ClawHub login and an explicit publish ask |
| skillsmith.tech | Hand the site page to `publish-pipeline` so it joins the family index | Site page in `site-page.md` | Medium, after a real example exists |
| Skill123 / Agent Skills Finder / awesome lists | Search for current submission rules before sending anything. Skill123 already lists Sac-Y/match-cut under the name "match-cut", so any entry must use this full slug and the disambiguation line | About text plus install command and repo URL | Only if Abdul wants it |
| Community posts | Only after a real output exists. Say it is Abdul's Skillsmith skill. Lead with the video, not the pitch. Do not ask for stars | — | Later |

Short description for directories: the About text. Tags: the repo topics. Links: repo (once created), install command above, site page when it ships.

## 8. Apply commands

Run only after the empty repo `arm-pz/public-domain-match-cut` exists and Abdul confirms. Homepage stays unset.

```bash
gh repo edit arm-pz/public-domain-match-cut \
  --description "Agent skill that builds a short match-cut video from public-domain and CC0 museum and archive images. One shape stays in the same spot while the picture changes. It checks each licence, aligns the shots, and renders an mp4 plus credits. Works with Claude Code, Cursor and similar agents." \
  --add-topic agent-skills,claude-code,cursor,openclaw,ffmpeg,public-domain,match-cut,cc0,wikimedia-commons,museum,video-editing,montage

# only when Abdul asks to tag the first release:
gh release create v0.1.0 --title "v0.1.0" --notes "Agent skill that builds a short silent match-cut video from public-domain and CC0 images in ten museum and archive libraries. It checks each licence, aligns one shape to the same spot, and renders an mp4 plus a credits file. Includes scripts/build_match_cut.py (check and render) with passing unit tests. Install: npx skills add arm-pz/public-domain-match-cut. Method adapted from Simplifying AI (@simplifyinAI). Not the same project as Sac-Y/match-cut (product promo films)."
```

Social preview (for Abdul to make): 1280 by 640 px, under 1 MB, confirm in repo Settings. Show the name `public-domain-match-cut`, the line "Match-cut videos from public-domain museum images", and `npx skills add arm-pz/public-domain-match-cut`, large and legible.

## 9. Re-check plan

Re-run the baseline table and the ten target queries in the week of 26 December 2026 (IST, Asia/Calcutta), about three weeks after this audit. Compare whether the repo appears for the exact name, for `public domain match cut`, and for `copyright free match cut`, and whether Sac-Y still owns plain `match-cut`. Also check skills.sh and ClawHub for this slug. One check right after publishing will prove little, because indexes lag.
