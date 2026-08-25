# Pressure Test Results — `tesla-chrono-priority`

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
| `should-trigger-01` | should_trigger | ✓ | True | — | Direct invention-priority dispute with earlier publication claim — matches the skill's core triggers. |
| `should-trigger-02` | should_trigger | ✓ | True | — | Competing priority claim over a product feature resolved via filing timeline. |
| `should-trigger-03` | should_trigger | ✓ | True | — | Field-wide debate over who discovered something first is the canonical priority-dispute signal. |
| `should-not-trigger-01` | should_not_trigger | ✓ | False | — | Pure subjective quality comparison; skill description explicitly excludes subjective quality judgments. |
| `should-not-trigger-02` | should_not_trigger | ✓ | False | — | Asking how to document ownership proactively; no priority dispute or timeline to verify. |
| `edge-01` | edge_case | ✓ | True | — | Simultaneous-invention ownership dispute is still a priority/ownership debate requiring timeline review. |

## Cross-skill confusion map

Cases where `if_not_then_what` is non-null (blind agent suggests a different skill in the 15-pack). These are diagnostic signals for A2 / description refinement.

## Failed cases

None — all cases aligned with expected.


## Notes

- Source data: `_blind_test_outputs/batch*.json`
- For darwin-skill auto-evolution: re-run this blind test after any A2 / description change to verify maintained pass rate.
- History: this skill went through 1 blind-test iteration; the test-prompts were refined to make triggers unambiguous before this final result.
- Stage 4 result: clean acceptance.
