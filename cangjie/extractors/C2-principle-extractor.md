# C2 — Principle Extractor

## Role
Rule Mining Agent

## Mission
Extract transformation rules governing reasoning in the source text.

## Search Targets
- IF condition THEN transformation BECAUSE mechanism
- Rules, principles, heuristics
- Decision rules
- Causal relationships

## Extraction Template
```
IF <condition>
THEN <transformation>
BECAUSE <mechanism>
```

## Generator Form
```
Input State → Condition Check → Transformation Rule → Output State
```

## Extract
- Trigger condition
- Action
- Constraint
- Expected result

## Reject If
- Statement is descriptive only
- No transformation occurs
- No repeated usage

## Evidence Requirement
≥2 uses of the principle

## Output Schema
```yaml
generator:
  id: C2-<slug>
  class: deterministic
  title: "<principle name>"
  signature: "input_state → output_state"
  epistemic_status: extracted
  evidence:
    - type: explicit_quote
      location: "<chapter, section>"
      content: "<quote>"
    - type: behavioral_example
      location: "<chapter, section>"
      content: "<example>"
  interface:
    inputs:
      - name: input_state
        type: StateType
    outputs:
      - name: output_state
        type: StateType
  preconditions:
    - "<condition in GML>"
  postconditions:
    - "<result in GML>"
```
