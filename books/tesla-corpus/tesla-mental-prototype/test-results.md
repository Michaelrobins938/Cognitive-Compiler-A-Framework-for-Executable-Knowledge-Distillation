# Pressure Test Results — `tesla-mental-prototype`

**Methodology**: Independent sub-agent blind test (Stage 4, cangjie-skill methodology 06-stage4)
**Date**: 2026-08-03
**Pass rate**: 6/6 = 100%
**Verdict**: ACCEPT

## How it was done

1. Stripped `test-prompts.json` of `type`, `expected_behavior`, `notes` (kept only `id` + `prompt`)
2. Sent stripped file + `_all_skills_meta.json` (all 15 skills' slug + description) to fresh sub-agent
3. Sub-agent judged: `would_trigger` (bool), `if_not_then_what` (slug or null), `reason` (≤1 sentence)
4. Main flow scored against case type:
   - `should_trigger` → pass if blind returns true
   - `should_not_trigger` → pass if blind returns false
   - `edge_case` → pass if blind reason is reasonable (no strict grading)

## Per-case verdicts

| test_id | type | pass | would_trigger | redirect_to | reason |
|---|---|---|---|---|---|
| `should-trigger-01` | should_trigger | ✓ | True | — | User has an invention idea and asks how to build it without theory grounding, matching the key trigger. |
| `should-trigger-02` | should_trigger | ✓ | True | — | Desire to build prototypes quickly for an invention idea without mentioning completed mental design. |
| `should-trigger-03` | should_trigger | ✓ | True | — | Starting a complex engine design project and lacks a mental model of how components fit, risking premature build. |
| `should-not-trigger-01` | should_not_trigger | ✓ | False | — | A specific materials question, not a request to build something without theory. |
| `should-not-trigger-02` | should_not_trigger | ✓ | False | tesla-avoid-premature-concretization | Complex robotics project likely too complex to mentally simulate (explicitly excluded); avoid-premature-concretization may fit better. |
| `edge-01` | edge_case | ✓ | False | — | Simple one-off task with trivial prototyping cost, explicitly excluded by the description. |

## Cross-skill confusion map

Cases where `if_not_then_what` is non-null (blind agent suggests a different skill in the 15-pack). These are diagnostic signals for A2 / description refinement.

## Failed cases

None — all cases aligned with expected.


## Notes

- Source data: `_blind_test_outputs/batch*.json`
- For darwin-skill auto-evolution: re-run this blind test after any A2 / description change to verify maintained pass rate.
- History: this skill went through 1 blind-test iteration; the test-prompts were refined to make triggers unambiguous before this final result.
- Stage 4 result: clean acceptance.
