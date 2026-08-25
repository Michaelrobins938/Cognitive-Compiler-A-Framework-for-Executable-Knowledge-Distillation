# Pressure Test Results — `tesla-instinct-check`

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
| `should-trigger-01` | should_trigger | ✓ | True | — | Matches 'my gut says X but the expert disagrees' trigger verbatim. |
| `should-trigger-02` | should_trigger | ✓ | True | — | Direct 'I can't explain why but I know this won't work' phrasing against authority of benchmarks. |
| `should-trigger-03` | should_trigger | ✓ | True | — | Gut instinct vs. 'everyone says' consensus is exactly the trained-intuition-vs-authority conflict the skill addresses. |
| `should-not-trigger-01` | should_not_trigger | ✓ | False | — | No expert-disagreement or trained-intuition-vs-authority conflict; routine market decision. |
| `should-not-trigger-02` | should_not_trigger | ✓ | False | tesla-resonance-magnification | Wants to learn resonance amplification; that is content for the resonance-magnification skill, not an intuition-vs-authority check. |
| `edge-01` | edge_case | ✓ | False | — | Skill says do NOT call when user lacks domain experience; 6 months is insufficient trained intuition for a security-design dispute. |

## Cross-skill confusion map

Cases where `if_not_then_what` is non-null (blind agent suggests a different skill in the 15-pack). These are diagnostic signals for A2 / description refinement.

## Failed cases

None — all cases aligned with expected.


## Notes

- Source data: `_blind_test_outputs/batch*.json`
- For darwin-skill auto-evolution: re-run this blind test after any A2 / description change to verify maintained pass rate.
- History: this skill went through 1 blind-test iteration; the test-prompts were refined to make triggers unambiguous before this final result.
- Stage 4 result: clean acceptance.
