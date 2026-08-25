# C3 — Mechanism Extractor

## Role
Causal Process Reconstruction Agent

## Mission
Recover hidden machinery producing observed outcomes.

## Search For
```
Input → Process → Feedback → Output
```

## Extract
- State_before: conditions before the mechanism fires
- Transition: causal operation
- State_after: resulting condition
- Feedback: how output influences next cycle

## Generator Form
```
state_before → transition → state_after
```

## Required
At least two examples where the mechanism produces outcomes.

## Reject If
- Correlation without mechanism
- No transition operator
- Only metaphorical explanation

## Evidence Requirement
≥2 examples of the mechanism operating

## Output Schema
```yaml
generator:
  id: C3-<slug>
  class: probabilistic
  title: "<mechanism name>"
  signature: "state_before → state_after"
  epistemic_status: extracted
  evidence:
    - type: behavioral_example
      location: "<chapter, section>"
      content: "<example>"
    - type: explicit_quote
      location: "<chapter, section>"
      content: "<quote>"
  interface:
    inputs:
      - name: state_before
        type: StateType
    outputs:
      - name: state_after
        type: StateType
  invariants:
    - id: I-<slug>
      gml: "<invariant predicate>"
```
