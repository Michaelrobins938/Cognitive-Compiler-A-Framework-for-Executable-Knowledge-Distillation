---
name: cangjie-deconstructor
description: |
  Layer 2 of the skill-engineering-stack. A knowledge compiler: turns a book (or long-form source) into a
  FORMAL_MODEL.yaml (generative machinery: generators, invariants, dependency graph) plus a GENERATORS/
  library and a DIGEST.md. SKILL.md files are NOT canonical — they are an opt-in projection compiled from
  the formal model when the user explicitly asks ("emit_skills: true"). Extraction (Phase 1) and verification
  (Phase 2) must run under genuine isolation (see Isolation Protocol) — a single context narrating six
  "extractors" is not multi-extractor extraction and must never be labeled as such.
  Triggers: "compile this book", "deconstruct <text> into generators", "extract the generative model of <source>",
            "what machinery produces <book>'s outputs?", "compile a knowledge pack from <source>",
            "把这本书编译成生成模型", "蒸馏这本书的生成架构", "拆解这本书的生成机器".
  Do NOT call for: "summarize <book>", "review <book>", "extract quotes". The target is the machinery that
  produces what the author says — not what the author says.
---
# cangjie-deconstructor — Text-to-Model Compiler

## Purpose

The Cangjie front-end extracts **conceptual generative machinery** from text-corpra
(books, papers, transcripts). It produces a formal model with verified generators,
invariants, and a dependency graph.

## Pipeline Overview

```
Source Text → Phase 0: Structural Reading
           → Phase 1: Parallel Extraction (C1-C6)
           → Phase 2: Verification (F1-F6)
           → Phase 3: GMIR-H Assembly
           → Phase 4: Leonardo Lab Optimization
           → Phase 5: Lowering (GMIR-H → GMIR-L)
           → Phase 6: Code Generation
           → Phase 7: Guard-Rail Pressure Test
           → Output: FORMAL_MODEL.yaml + GENERATORS/ + DIGEST.md
```

## Extractors (C1-C6)

| Agent | Role | Search Target |
|-------|------|---------------|
| C1 | Framework Extractor | Models, architectures, systems, taxonomies |
| C2 | Principle Extractor | IF-THEN transformation rules |
| C3 | Mechanism Extractor | Input → Process → Feedback → Output |
| C4 | Formal Structure Extractor | Equations, algorithms, formal definitions |
| C5 | Case-to-Generator Extractor | Examples → shared causal structure |
| C6 | Counterexample Extractor | Exceptions, failures, contradictions |

## Isolation Protocol

**CRITICAL:** Each extractor MUST run in genuine isolation:
- Separate subagent/tool invocation with no shared conversation history
- OR fresh API call receiving only the specific inputs that role is entitled to
- A single conversation narrating "now I will act as C1" while retaining
  C0's chain-of-thought satisfies NONE of these and must be logged as SELF_GRADED

## Verification Gates (F1-F6)

Every generator must pass all six gates:
1. **F1 Recurrence** — ≥2 independent evidence items
2. **F2 Transferability** — predicts novel scenarios in-source
3. **F3 Exclusivity** — name-stripped test eliminates label bias
4. **F4 Fidelity** — active counter-example search finds no contradictions
5. **F5 Formal Consistency** — ontology + type-check pass
6. **F6 Compression** — no simpler generator explains same evidence

## Output Schema

```yaml
gmir_version: 1.0
source:
  id: <slug>
  title: "<title>"
  type: book
generators:
  - id: G01
    class: deterministic
    signature: "<inputs> → <outputs>"
    epistemic_status: extracted
    evidence: [E01, E02]
    invariants: [I01]
    interface:
      inputs: [...]
      outputs: [...]
invariants:
  - id: I01
    gml: "<predicate>"
evidence_graph:
  - id: E01
    type: explicit_quote
    location: "Chapter X, §Y"
    supports: G01
    reliability: 0.9
```

## Integration with Stack

- **Input:** Source text (books, papers, transcripts)
- **Output:** GMIR-H (fed to Type Checker → Verification → Leonardo Lab → Lowering → Code Gen)
- **Consumes:** Ontology (Layer 0) for type definitions
- **Produces:** FORMAL_MODEL.yaml, GENERATORS/, DIGEST.md
