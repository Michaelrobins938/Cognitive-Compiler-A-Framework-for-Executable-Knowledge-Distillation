# Cangjie Methodology — Phase 1: Parallel Extraction

## Purpose

Run C1-C6 extractors in parallel, each in genuine isolation, to produce
GMIR-H candidates.

## Isolation Protocol

**Each extractor MUST run in a separate context:**
- Separate subagent invocation
- No shared conversation history
- Each receives only: source text + extraction instructions
- Each outputs: GMIR-H candidates + evidence

**This is NOT:**
- A single conversation narrating "now I am C1"
- A sequential run where later extractors see earlier ones' reasoning
- Any form of shared context between extractors

## Extractor Specifications

### C1 — Framework Extractor
**Search:** Models, architectures, systems, frameworks, taxonomies, layers, stages
**Questions:**
1. What problem does the framework solve?
2. What are the components?
3. What relationships connect components?
4. What transformations occur?
5. Can the framework generate new instances?
**Generator Form:** Problem State → Framework Application → Generated Structure
**Reject If:** Framework only appears once, no component relationships, cannot generate new structures

### C2 — Principle Extractor
**Search:** IF condition THEN transformation BECAUSE mechanism
**Extract:** Trigger condition, Action, Constraint, Expected result
**Generator Form:** Input State → Condition Check → Transformation Rule → Output State
**Reject If:** Descriptive only, no transformation, no repeated usage

### C3 — Mechanism Extractor
**Search:** Input → Process → Feedback → Output
**Extract:** State_before, Transition, State_after
**Generator Form:** state_before → transition → state_after
**Reject If:** Correlation without mechanism, no transition operator, only metaphorical

### C4 — Formal Structure Extractor
**Search:** Equations, algorithms, formal definitions, proof structures, logical operators
**Extract:** Variables, Operators, Constraints, Mappings, Invariants
**Generator Form:** f(input variables) → formal transformation → output
**Reject If:** Equation has no operational interpretation, formalism cannot become generator

### C5 — Case-to-Generator Extractor
**Process:** Example 1, Example 2, Example 3 → Shared causal structure
**Output:** Generator capable of producing equivalent cases
**Reject If:** Only surface similarity, no shared mechanism, no abstraction possible

### C6 — Counterexample Extractor
**Search:** Exceptions, failures, contradictions, edge cases
**Output:** Boundary Generator: IF failure_condition THEN mechanism invalid
**Reject If:** Exception is irrelevant, no boundary condition identified

## Evidence Requirements

Every generator MUST have ≥2 independent evidence items.
Evidence types:
- explicit_quote — direct quote from source
- behavioral_example — described action or behavior
- contradiction — counter-example or exception
- simulation_result — derived from formal analysis
- external_validation — confirmed by external source

## Output

A set of GMIR-H candidates, one per extracted generator, with:
- Unique generator.id
- Class (deterministic/probabilistic/adaptive)
- Signature (inputs/outputs)
- Epistemic status
- Evidence (≥2 items)
- Interface (if applicable)
