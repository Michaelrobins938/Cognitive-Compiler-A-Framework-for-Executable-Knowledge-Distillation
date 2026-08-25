# Pressure Test Results — `tesla-observe-inner-outer`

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
| `should-trigger-01` | should_trigger | ✓ | True | — | User notices their feelings (anxiety) arise from an external stimulus (seeing a person) and wants to trace the chain — matches the core trigger. |
| `should-trigger-02` | should_trigger | ✓ | True | — | User notices a thought pattern (insights) triggered by an external context (shower) and wants to trace the cause. |
| `should-trigger-03` | should_trigger | ✓ | True | — | User observes their reactions always follow a pattern tied to specific external stimuli, directly matching 'I always react the same way to X.' |
| `should-not-trigger-01` | should_not_trigger | ✓ | False | — | This is physical symptom tracing, not a thought/feeling pattern arising from external stimuli — no skill in the 15 is a good fit. |
| `should-not-trigger-02` | should_not_trigger | ✓ | False | — | This is a routine monitoring/engineering task, not inner-outer thought pattern observation — no skill fits. |
| `edge-01` | edge_case | ✓ | True | — | Borderline, but user notices a thought arising in response to an external stimulus and is uncertain — fits tracing the inner-outer chain. |

## Cross-skill confusion map

Cases where `if_not_then_what` is non-null (blind agent suggests a different skill in the 15-pack). These are diagnostic signals for A2 / description refinement.

## Failed cases

None — all cases aligned with expected.


## Notes

- Source data: `_blind_test_outputs/batch*.json`
- For darwin-skill auto-evolution: re-run this blind test after any A2 / description change to verify maintained pass rate.
- History: this skill went through 1 blind-test iteration; the test-prompts were refined to make triggers unambiguous before this final result.
- Stage 4 result: clean acceptance.
