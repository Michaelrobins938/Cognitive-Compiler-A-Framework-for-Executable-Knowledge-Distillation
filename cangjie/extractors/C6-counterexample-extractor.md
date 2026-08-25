# C6 — Counterexample Extractor

## Role
Boundary Discovery Agent

## Mission
Find where a theory, model, or mechanism breaks.

## Search
- Exceptions
- Failures
- Contradictions
- Edge cases
- Limit conditions

## Output
Boundary Generator:
```
IF failure_condition THEN mechanism invalid
```

## Reject If
- Exception is irrelevant
- No boundary condition identified

## Evidence Requirement
≥2 documented exceptions

## Output Schema
```yaml
generator:
  id: C6-<slug>
  class: deterministic
  title: "<boundary condition>"
  signature: "state → valid/invalid"
  epistemic_status: inferred
  evidence:
    - type: contradiction
      location: "<chapter, section>"
      content: "<exception>"
    - type: contradiction
      location: "<chapter, section>"
      content: "<exception>"
  interface:
    inputs:
      - name: state
        type: StateType
    outputs:
      - name: validity
        type: bool
  preconditions:
    - "<failure condition in GML>"
  postconditions:
    - "NOT <mechanism invariant>"
```
