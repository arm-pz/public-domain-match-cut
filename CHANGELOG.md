# Changelog

## 0.1.0 (2026-12-05)
- Initial release. Turns the 4-step match-cut method from Simplifying AI (@simplifyinAI) into a skill: fixed list of ten public-domain libraries, per-image licence gate, anchor alignment, mp4 render and credits file.
- Includes `scripts/build_match_cut.py` (check and render) with 6 passing unit tests, and 10 trigger cases.
- Tests: 6 script tests pass (run); 10 trigger cases reviewed by hand against the description, not executed in a live agent session; 0 fail, 1 warn from check_skill.py (PyYAML missing, simple parser used).
- Discovery kit (findable, 2026-12-05): kept slug public-domain-match-cut; About, topics and README opening drafted in discovery-kit.md and .github-meta.md. Not applied to GitHub yet.
- Not verified: Library of Congress, Europeana, Smithsonian, Rijksmuseum, NYPL and National Gallery of Art queries (blocked by bot check or need keys); see `references/sources.md`.
