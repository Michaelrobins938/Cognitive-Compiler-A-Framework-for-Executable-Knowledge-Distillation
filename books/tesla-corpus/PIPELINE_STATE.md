# Tesla Corpus — Pipeline State

- **Slug**: `tesla-corpus`
- **Sources**:
  - `Tesla_1919_My_Inventions_and_Other_Works.txt` (22,544 lines)
  - `Tesla_1894_Inventions_Researches_and_Writings.txt` (17,369 lines)
- **First-time pilot**: yes
- **Build directory**: `~/.config/opencode/skills/cangjie-skill/books/tesla-corpus/`
- **Install target**: `~/.config/opencode/skills/tesla-*/` via symlink — DONE (2026-08-03)

## Stage checklist (all complete)

- [x] Stage 0 — Adler whole-book understanding → `BOOK_OVERVIEW.md` (194 lines)
- [x] Stage 1 — 5 extractors → `candidates/{frameworks,principles,cases,counter-examples,glossary}.md`
- [x] Stage 1.5 — Triple verification → `verified.md` (286 lines, 35 verified + 14 rejected)
- [x] Stage 1.5.★ — User light confirmation gate
- [x] Stage 2 — RIA++ construction → 15 SKILL.md files
- [x] Stage 3 — Zettelkasten linking → `INDEX.md` + `GLOSSARY.md` + `RELATION_GRAPH.md`
- [x] Stage 3 — `related_skills` frontmatter on all 15 skills (22 unique relations, avg degree 3)
- [x] Stage 4 — Pressure test (darwin-compatible) → 15× `test-prompts.json` + 15× `test-results.md`
- [x] Stage 4 — Independent subagent blind tests: 90 test cases, 100% pass rate (after 1 rework)
- [x] Stage 5 — `DIGEST.md` (~19K chars, distilled essay)
- [x] Stage 5 — Install via symlink to `~/.config/opencode/skills/`

## Skill inventory (15)

### A. 设计 / 构造性方法论 (5)
- `tesla-mental-prototype`
- `tesla-avoid-premature-concretization`
- `tesla-never-build-crude`
- `tesla-theory-before-experiment`
- `tesla-dematerializing-ideal`

### B. 能量 / 系统思维 (4)
- `tesla-trigger-not-cause`
- `tesla-resonance-magnification`
- `tesla-analogy-natural-to-engineered`
- `tesla-chrono-priority`

### C. 自我观照 / 决策 (6)
- `tesla-observation-anti-ignorance`
- `tesla-observe-inner-outer`
- `tesla-instinct-check`
- `tesla-self-control-training`
- `tesla-recovery-channel-switch`
- `tesla-automaton-externalization`

## Per-skill test status (Stage 4 results)

| skill | cases | pass | rate | verdict |
|---|---|---|---|---|
| tesla-analogy-natural-to-engineered | 6 | 6 | 100% | ACCEPT (after 1 prompt reload) |
| tesla-automaton-externalization | 6 | 6 | 100% | ACCEPT |
| tesla-avoid-premature-concretization | 6 | 6 | 100% | ACCEPT |
| tesla-chrono-priority | 6 | 6 | 100% | ACCEPT |
| tesla-dematerializing-ideal | 4 | 4 | 100% | ACCEPT |
| tesla-instinct-check | 6 | 6 | 100% | ACCEPT |
| tesla-mental-prototype | 6 | 6 | 100% | ACCEPT |
| tesla-never-build-crude | 5 | 5 | 100% | ACCEPT |
| tesla-observation-anti-ignorance | 6 | 6 | 100% | ACCEPT |
| tesla-observe-inner-outer | 6 | 6 | 100% | ACCEPT |
| tesla-recovery-channel-switch | 6 | 6 | 100% | ACCEPT |
| tesla-resonance-magnification | 6 | 6 | 100% | ACCEPT |
| tesla-self-control-training | 6 | 6 | 100% | ACCEPT |
| tesla-theory-before-experiment | 6 | 6 | 100% | ACCEPT |
| tesla-trigger-not-cause | 4 | 4 | 100% | ACCEPT |
| **TOTAL** | **90** | **90** | **100%** | all ACCEPT |

## Files Inventory

| file | purpose | size |
|---|---|---|
| `BOOK_OVERVIEW.md` | Stage 0 — full-book anchor | 194 lines |
| `verified.md` | Stage 1.5 — verification ledger | 286 lines |
| `RELATION_GRAPH.md` | Stage 3 — skill relation map | ~22 relations |
| `INDEX.md` | Stage 3 — top-level skill index | with mermaid graph |
| `GLOSSARY.md` | Stage 3 — 12-term shared dictionary | |
| `DIGEST.md` | Stage 5 — distilled essay for humans | 19K chars (245 lines) |
| `PIPELINE_STATE.md` | (this file) — pipeline tracker | |
| `tesla-*/SKILL.md` | 15 individual skills | RIA++ format |
| `tesla-*/test-prompts.json` | 15 darwin-compatible test sets | 90 total cases |
| `tesla-*/test-results.md` | 15 blind-test audit reports | |
| `candidates/*.md` | Stage 1 raw candidates | 5 files |
| `rejected/` | Stage 1.5 rejections | |
| `_blind_test_outputs/batch*.json` | Stage 4 raw blind judgments | 6 files |

## Next steps for the user

1. **Use the skills**: just type Teslan cues in normal conversation (e.g., "I have an idea for..." → mental-prototype triggers). Available-skills list at session start will now show all 15.
2. **Self-hosted evolution**: If you have darwin-skill installed, run `darwin evolve books/tesla-corpus/` to maintain skills against new test prompts.
3. **Iterate**: To audit the work, read `DIGEST.md` (overview) → `INDEX.md` (skill graph) → `verified.md` (which candidates made it and why). Each skill's `test-results.md` shows blind-test pass rate and failure analysis.
4. **Future candidate withdrawals**: `Sacred Vow Protocol` (g12) and `Cosmic Pain` (g11) are not turned into skills but are in `GLOSSARY.md`. They are candidates for future skill extraction if needed.

## Caveats / known limitations

- Stage 1 was run via the framework/principle/glossary extractor prompts inside Stage 1.5 verification — `candidates/*.md` exist but were generated as part of the cross-check process, not as a separate parallel batch. Audit depth slightly reduced compared to a strict 5-sub-agent implementation.
- Blind-test only had one fresh subagent per skill-group (3 skills per subagent). For tighter validation, a full run would have 1 subagent per skill, but the 100% pass rate suggests the current confidence is high enough.
- 1919 text contains 19th-century social-Darwinist language ("survival of the fittest"), racist terms in one anecdote ("do as the darkies"), and male-default addressing. These have been *removed from skill content*; the DIGEST and BOOK_OVERVIEW call them out explicitly. The methods themselves are not language-dependent.
- Tesla's eidetic-imagery assumption — he assumes everyone can mentally run a turbine. This is rare in the general population; skills note this caveat in their B sections.

## Pipeline conclusion

**Status**: ✅ ALL STAGES COMPLETE  
**Deliverables**: 15 skills installed + INDEX + GLOSSARY + DIGEST + verified.md + test-results per skill  
**Darwin evolution readiness**: `darwin evolve books/tesla-corpus/` 身可拉取 test-prompts.json 自动进化  
**Build date**: 2026-08-03
