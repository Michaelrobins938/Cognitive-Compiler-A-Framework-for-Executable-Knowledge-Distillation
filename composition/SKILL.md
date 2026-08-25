---
name: skill-engineering-stack-compose
description: |
  Layer 4 of the skill-engineering-stack. Combines outputs from Nuwa (cognitive DNA) and Cangjie (formal
  generative model) — and optionally Darwin (evolved outputs) — into a hybrid intelligent system.
  Triggers: "compose <skill-1> with <skill-2>", "combine a cognitive model and a formal model",
            "build a new hybrid skill from <A> and <B>", "run the composition engine",
            "组合这两个模型", "把认知 DNA 和生成模型结合起来".
---
# skill-engineering-stack-compose — Composition Engine

## Purpose

Combines outputs from Layer 1 (Nuwa — cognitive DNA) and Layer 2 (Cangjie — formal
generative model) into a hybrid intelligent system that can do what neither layer
can do alone.

## Composition Principle

The composition is **emergent**, not additive:
- Layer 1 alone can describe how a person thinks (decision function, expression DNA)
- Layer 2 alone can generate domain-specific outputs (generators, invariants)
- The composition produces a system that applies the move (Layer 1) to new domains
  using the generators (Layer 2) as the operational toolkit

## Composition Operations

### Sequence (→)
A followed by B. Output of A feeds input of B.

### Parallel (∥)
A and B run independently on the same state.

### Merge (∪)
Combine generator sets with conflict resolution.

### Switch (?:)
Conditional: if P then A else B.

### Nest (A[B])
A contains B as a sub-generator.

## Composition Process

### 1. Interface Matching

Check that output interface of A matches input interface of B:
- Type compatibility
- State space overlap
- Invariant preservation

### 2. Generator Mapping

Map generators from each layer:
- Layer 1 generators → decision functions, expression DNA
- Layer 2 generators → operational transformations

### 3. Invariant Synthesis

Combine invariants from both layers:
- Layer 1 invariants → fidelity constraints
- Layer 2 invariants → structural constraints
- New composition invariants → emergent constraints

### 4. Evidence Integration

Merge evidence graphs from both layers:
- Deduplicate evidence items
- Resolve independence groups
- Compute combined reliability scores

### 5. Output Assembly

Produce:
- COMPOSITE_MODEL.yaml (combined generators + invariants)
- COMPOSITE_GENERATORS/ (Python code)
- COMPOSITE_DIGEST.md (human-readable overview)
- composition_report.md (what was composed, what it produces)

## Quality Checks

Before emitting composition:
- All interface contracts satisfied
- No invariant conflicts (or resolved)
- Evidence graph is connected
- At least one composite generator emerges

## Output Schema

```yaml
composition:
  id: "<composition_id>"
  layers:
    - layer: 1
      source: "<nuwa_output>"
      generators: [...]
    - layer: 2
      source: "<cangjie_output>"
      generators: [...]
  composite_generators:
    - id: CG01
      title: "<composite generator title>"
      layers_used: [1, 2]
      layer1_input: "<Layer 1 generator>"
      layer2_input: "<Layer 2 generator>"
      emergent_property: "<what emerges>"
  composite_invariants:
    - id: CI01
      title: "<composition invariant>"
      scope: [CG01]
  fidelity_check:
    passed: <n>
    total: <n>
    partial: <n>
```
