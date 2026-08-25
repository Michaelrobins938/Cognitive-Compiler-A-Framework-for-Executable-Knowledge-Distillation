# Cangjie Methodology — Phase 3: GMIR-H Assembly

## Purpose

Assemble verified generators, invariants, and evidence into a complete GMIR-H
(high-level) representation.

## Process

### 1. Collect Verified Generators

Gather all generators that passed F1-F6 verification.
Group by:
- Epistemic status (observed/extracted/inferred/latent)
- Generator class (deterministic/probabilistic/adaptive)
- Domain

### 2. Build Invariant Set

For each generator, collect its invariants:
- Pre-conditions (when the generator can fire)
- Post-conditions (what the generator guarantees)
- Structural invariants (what must hold throughout)

Express in GML (Generative Model Logic) syntax.

### 3. Construct Evidence Graph

Link evidence to generators:
- Each evidence item supports specific generators
- Independence groups ensure evidence diversity
- Reliability scores weight evidence strength

### 4. Define Domain Ontology

Map the source's vocabulary to formal types:
- Key concepts → Entity types
- Relationships → Relation types
- Properties → Attribute types

### 5. Assemble GMIR-H

Produce the complete high-level representation:
```yaml
gmir_version: 1.0
source: {id, title, type}
generators: [verified generators]
invariants: [collected invariants]
evidence_graph: [linked evidence]
domain_ontology: [type mappings]
```

## Quality Checks

Before proceeding to Phase 4:
- Every generator has ≥2 evidence items
- Every invariant is well-formed GML
- Evidence graph is connected
- No orphan generators (every generator supports at least one invariant)

## Output

A complete GMIR-H file ready for Leonardo Lab optimization.
