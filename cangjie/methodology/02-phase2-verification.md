# Cangjie Methodology — Phase 2: Verification (F1-F6)

## Purpose

Verify every generator through six gates. Each gate catches a specific class of
extraction error. All six must pass for a generator to be accepted.

## Isolation Protocol

**The verifier MUST be a separate context from the extractor:**
- Receives only: candidate generators + cited evidence + raw source
- Does NOT receive: extractor's reasoning, notes, or chain-of-thought
- Logs all verification decisions with evidence

## Verification Gates

### F1: Recurrence
**Check:** ≥2 independent evidence items support the generator
**Procedure:**
1. List all evidence items for the generator
2. Check independence groups (no shared source location)
3. Count unique independence groups
4. PASS if count ≥ 2

### F2: Transferability
**Check:** Generator predicts novel scenarios in-source
**Procedure:**
1. Identify 3+ scenarios in the source NOT used as evidence
2. Apply the generator to predict outcomes
3. Check predictions against source descriptions
4. PASS if correct predictions / total ≥ 0.5

### F3: Exclusivity
**Check:** Name-stripped test eliminates label bias
**Procedure:**
1. Replace all proper nouns with generic labels
2. Re-apply the generator
3. Check if behavior is unchanged
4. PASS if behavior unchanged (generator is structure-dependent, not label-dependent)

### F4: Fidelity
**Check:** Active counter-example search finds no contradictions
**Procedure:**
1. Search source for potential contradictions
2. Apply generator to contradiction candidates
3. Check if generator handles them correctly
4. PASS if contradictions_found == 0

### F5: Formal Consistency
**Check:** Ontology + type-check pass
**Procedure:**
1. Check generator interface against ontology types
2. Verify input/output type compatibility
3. Check invariant well-formedness
4. PASS if type_errors == 0 AND ontology_violations == 0

### F6: Compression
**Check:** No simpler generator explains same evidence
**Procedure:**
1. For each pair of generators, check if one dominates the other
2. A generator G1 dominates G2 if G1 explains all of G2's evidence with fewer resources
3. PASS if no dominating simpler generator exists

## Verification Log

Every verification must produce a log entry:
```yaml
gate: F1
generator: G01
result: PASS
evidence_checked: [E01, E02, E03]
independence_groups: 2
notes: "Two independent instances in Chapters 3 and 7"
```

## Acceptance Criteria

A generator is ACCEPTED if and only if:
- All six gates PASS
- Verification log is complete
- No SELF_GRADED artifacts

A generator is REJECTED if any gate FAILS.
A generator is DEFERRED if evidence is insufficient for a definitive verdict.
