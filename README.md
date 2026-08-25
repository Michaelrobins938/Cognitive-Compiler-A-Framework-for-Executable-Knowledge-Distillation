# Skill Engineering Stack — Generative Model Compiler v5.5

> A multi-pass compiler that transforms natural-language sources (books, person-corpora, papers) into formal, typed, executable generative models. Grounded in a formal calculus with axiomatic ontology, a metric space over generators, and a predicate language (GML) for invariants.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Version](https://img.shields.io/badge/version-5.5-blue.svg)](SKILL.md)

---

## What Is This?

The **Skill Engineering Stack** is a compiler pipeline that takes raw, unstructured source material — books, interviews, biographies, papers — and produces **verified, executable generative models** with full provenance tracking.

It is not a summarizer. It does not extract quotes. It extracts the **machinery that produces what the author says** — the generative mechanisms, decision functions, and formal structures that underlie the source content.

The pipeline outputs:

| Artifact | Description |
|---|---|
| `FORMAL_MODEL.yaml` | Typed generators, invariants, dependency graph |
| `GENERATORS/` | Library of individual generator specifications |
| `DIGEST.md` | Human-readable overview |
| `FULL_REPORT.md` | Self-contained consolidation of all outputs |
| `SKILL.md` (optional) | Opt-in projection from the formal model |

---

## Architecture

```
                    ┌─────────────────────────────────┐
                    │      SOURCE (book / person)      │
                    └──────────────┬──────────────────┘
                                   │
                    ┌──────────────▼──────────────────┐
                    │  Pass 0: Ontology Validation     │
                    │  (core.yaml + GLOSSARY.md)       │
                    └──────────────┬──────────────────┘
                                   │
              ┌────────────────────┼────────────────────┐
              │                                         │
   ┌──────────▼──────────┐              ┌───────────────▼──────────┐
   │   Nuwa (Layer 1)    │              │   Cangjie (Layer 2)      │
   │  Cognitive decision │              │  Conceptual generative   │
   │  function extractor │              │  machinery extractor     │
   │                     │              │                          │
   │  N1–N6 extractors   │              │  C1–C6 extractors        │
   │  (parallel, blind)  │              │  (parallel, blind)       │
   └──────────┬──────────┘              └───────────────┬──────────┘
              │                                         │
              └────────────────────┬────────────────────┘
                                   │
                    ┌──────────────▼──────────────────┐
                    │  Pass 2: Type Checking +        │
                    │  Evidence Graph Construction    │
                    └──────────────┬──────────────────┘
                                   │
                    ┌──────────────▼──────────────────┐
                    │  Pass 3: Verification (F1–F6)   │
                    │  (independent, blinded verifier) │
                    └──────────────┬──────────────────┘
                                   │
                    ┌──────────────▼──────────────────┐
                    │  Pass 4: Leonardo Lab Kernel    │
                    │  (evolutionary optimization)     │
                    │  M01–M05 mutations + Pareto     │
                    └──────────────┬──────────────────┘
                                   │
              ┌────────────────────┼────────────────────┐
              │                    │                     │
   ┌──────────▼──────┐  ┌─────────▼────────┐  ┌────────▼────────┐
   │  Pass 5:        │  │  Pass 6:         │  │  Pass 7:        │
   │  Composition    │  │  Lowering        │  │  Code Gen       │
   │  (algebraic     │  │  GMIR-H → GMIR-L │  │  (Python +      │
   │   linking)      │  │                  │  │   test harness) │
   └─────────────────┘  └──────────────────┘  └────────┬────────┘
                                                        │
                                          ┌─────────────▼─────────────┐
                                          │  Pass 7.5: Guard-Rail     │
                                          │  (bait generator ≠ grader)│
                                          └─────────────┬─────────────┘
                                                        │
                                          ┌─────────────▼─────────────┐
                                          │  Pass 8: Consolidation    │
                                          │  (FULL_REPORT.md + audit) │
                                          └───────────────────────────┘
```

### Verification Gates (F1–F6)

Each generator must pass all six gates in strict order:

| Gate | Check | What It Catches |
|------|-------|-----------------|
| **F1** Recurrence | ≥2 independent evidence items | One-off anomalies |
| **F2** Transferability | Predicts novel scenarios in-source | Descriptive-only patterns |
| **F3** Exclusivity | Name-stripped test | Label bias |
| **F4** Fidelity | Active counter-example search | Source contradictions |
| **F5** Formal Consistency | Ontology + type-check | Incompatible interfaces |
| **F6** Compression | No simpler generator explains same evidence | Over-engineering |

---

## Directory Structure

```
Cognitive-Compiler-Skill/
├── SKILL.md                          # Complete compiler specification (v5.5)
├── README.md                         # This file
├── INSTALL.md                        # Installation guide
├── LICENSE                           # MIT License
│
├── ontology/                         # Layer 0 — Formal vocabulary
│   ├── SKILL.md                      #   Ontology engineering skill
│   ├── core.yaml                     #   Primitive types, relations, invariants
│   └── GLOSSARY.md                   #   Human-readable definitions
│
├── nuwa/                             # Layer 1 — Cognitive decision-function extractor
│   ├── SKILL.md                      #   Nuwa skill specification
│   ├── methodology/                  #   Phase-by-phase methodology
│   ├── extractors/                   #   N1–N6 extractor definitions
│   └── templates/                    #   Output templates
│
├── cangjie/                          # Layer 2 — Generative machinery extractor
│   ├── SKILL.md                      #   Cangjie skill specification
│   ├── methodology/                  #   Phase 0–7 methodology
│   │   └── legacy/                   #   Original RIA-TV++ mapping
│   ├── extractors/                   #   C1–C6 extractor definitions
│   └── templates/                    #   Output templates
│
├── darwin/                           # Layer 3 — Evolutionary optimizer
│   ├── SKILL.md                      #   Darwin skill specification
│   ├── methodology/                  #   Step-by-step methodology
│   └── templates/                    #   Output templates
│
├── composition/                      # Layer 4 — Hybrid model composition
│   ├── SKILL.md                      #   Composition engine specification
│   └── methodology/                  #   Step-by-step methodology
│
├── methodology/                      # Root-level methodology overview
│   └── 00-overview.md                #   RIA-TV++ methodological overview
│
├── Templates/                        # Shared output templates
│
├── books/                            # Worked examples (compiled outputs)
│   └── tesla-corpus/                 #   Tesla perspective skills (15 skills)
│
├── extractors/                       # Extractor definitions
│
├── assets/                           # Presentation slides (PNG)
│
└── .github/workflows/                # CI configuration
```

---

## Installation

### Option 1 — Install the meta-skill (recommended)

```bash
# Symlink into opencode skills directory (live — picks up edits):
mkdir -p ~/.config/opencode/skills/
ln -s /path/to/Cognitive-Compiler-Skill \
      ~/.config/opencode/skills/skill-engineering-stack
```

### Option 2 — Install individual layers

```bash
# Layer 0 — ontology
ln -s /path/to/Cognitive-Compiler-Skill/ontology \
      ~/.config/opencode/skills/ontology-engineering

# Layer 1 — person cognitive model
ln -s /path/to/Cognitive-Compiler-Skill/nuwa \
      ~/.config/opencode/skills/nuwa-cogextract

# Layer 2 — book generative model
ln -s /path/to/Cognitive-Compiler-Skill/cangjie \
      ~/.config/opencode/skills/cangjie-deconstructor

# Layer 3 — evolution
ln -s /path/to/Cognitive-Compiler-Skill/darwin \
      ~/.config/opencode/skills/darwin-skill

# Layer 4 — composition
ln -s /path/to/Cognitive-Compiler-Skill/composition \
      ~/.config/opencode/skills/skill-engineering-stack-compose
```

See [INSTALL.md](INSTALL.md) for full details including verification and uninstall.

---

## Quick Start

Once installed, invoke the meta-skill:

```
/skill skill-engineering-stack
```

Then describe what you want to do:

- **"Compile this book"** → Cangjie (Layer 2) extraction pipeline
- **"Extract the decision function of X"** → Nuwa (Layer 1) cognitive model
- **"Evolve my formal model"** → Darwin (Layer 3) optimization
- **"Compose these two models"** → Composition (Layer 4)

---

## The Formal Theory

The compiler is grounded in a formal calculus with three core theorems:

**Theorem 1 (Semantic Preservation):** The operational execution computes the exact denotation of the source semantics — zero loss during extraction-to-execution.

**Theorem 2 (Closure under Composition):** Well-typed, interface-compatible models maintain logical integrity when composed.

**Theorem 3 (Compression Non-Dominance):** No accepted generator is dominated by a simpler generator within the hypothesis space.

### Core Definitions

The compiler operates on a **state calculus** with context tuple:

```
C = (State, History, Parameters, Randomness, Environment)
```

Three execution modes:
- **Deterministic:** Γ ⊢ G : C → C
- **Probabilistic:** Γ ⊢ G : C × Ω → C
- **Adaptive:** Γ ⊢ G : C × Hist → C

### Intermediate Representation (GMIR)

The compiler uses a dual-level IR to decouple semantic abstraction from execution:

| Dimension | GMIR-H (High) | GMIR-L (Low) |
|-----------|---------------|--------------|
| Content | Abstract generators + metadata | Concrete algorithms + code |
| Role | Output of extraction/verification | Input to code generation |
| Domain | Semantic & logical | Algorithmic & executable |

### Epistemic Status Ladder

Every generator carries an epistemic classification:

1. **Observed** — directly stated in the source
2. **Extracted** — repeated structural pattern
3. **Inferred** — logically derived from observations
4. **Latent** — discovered via simulation/abduction
5. **Speculative** — candidate requiring validation

See [SKILL.md](SKILL.md) for the complete specification.

---

## Sub-Skills (Layers 0–4)

| Layer | Skill | Purpose |
|-------|-------|---------|
| **0** | [ontology-engineering](ontology/SKILL.md) | Formal vocabulary (primitives, relations, invariants) |
| **1** | [nuwa-cogextract](nuwa/SKILL.md) | Cognitive decision-function extraction from person-corpra |
| **2** | [cangjie-deconstructor](cangjie/SKILL.md) | Generative machinery extraction from texts |
| **3** | [darwin-skill](darwin/SKILL.md) | Evolutionary optimization of formal models |
| **4** | [skill-engineering-stack-compose](composition/SKILL.md) | Hybrid model composition from multiple sources |

---

## Worked Examples

The `books/` directory contains compiled outputs from real source materials:

| Source | Type | Key Output |
|--------|------|------------|
| Tesla corpus (15 skills) | Person | Cognitive decision functions, perspective skills |

---

## Methodology

The compiler's methodology draws on several established frameworks:

- **Mortimer Adler** — *How to Read a Book* (analytical reading stages)
- **赵周 RIA 拆书法** — Reading / Interpretation / Appropriation scaffold
- **Niklas Luhmann Zettelkasten** — atomic notes + linking + re-expression
- **Tiago Forte Progressive Summarization** — verifiable compression chains
- **Formal semantics** — type theory, predicate logic, state calculi
- **Evolutionary computation** — population-based search, Pareto selection

See [methodology/00-overview.md](methodology/00-overview.md) for the full RIA-TV++ methodology description.

---

## Attributions & Inspirations

This project builds on and is inspired by prior work:

### Direct Predecessors

- **[alchaincyf/cangjie-skill](https://github.com/alchaincyf/cangjie-skill)** — The original Cangjie extraction pipeline (Stage 0–5 methodology, 5 parallel extractors, RIA++ construction, Zettelkasten linking, blind pressure testing). The skill-engineering-stack refactors this into a formal compiler with typed IR, isolated verification, and evolutionary optimization.
  - [Original methodology](https://github.com/alchaincyf/cangjie-skill/tree/main/methodology)
  - [Original extractors](https://github.com/alchaincyf/cangjie-skill/tree/main/extractors)
  - [Original templates](https://github.com/alchaincyf/cangjie-skill/tree/main/templates)
- **[alchaincyf/nuwa-skill](https://github.com/alchaincyf/nuwa-skill)** — Nuwa cognitive decision-function extraction. The parallel isolated extractor architecture and triple verification protocol were adapted into Layer 1.
- **[alchaincyf/darwin-skill](https://github.com/alchaincyf/darwin-skill)** — Darwin evolutionary skill optimization. The 9-dim rubric, paired-judge keep/revert logic, and invariant-preserving mutation framework were adapted into Layer 3 (now operating on formal models rather than SKILL.md files).

### Methodological Foundations

| Framework | Contribution |
|-----------|-------------|
| Mortimer Adler, *How to Read a Book* | Stage 0 analytical reading (structural / interpretive / critical) |
| 赵周, *这样读书就够了* RIA 拆书法 | R-I-A1-A2 scaffold; A2 → trigger mapping |
| Niklas Luhmann Zettelkasten | Atomic note decomposition + cross-linking |
| Tiago Forte, Progressive Summarization | Verifiable compression chains (Stage 4) |
| Formal type theory & category theory | GMIR typing, composition algebra, interface contracts |
| Evolutionary computation (Pareto, multi-objective) | Leonardo Lab kernel design |

### The Key Insight

> Existing reading methodologies are distilled for human readers, not for agent executors. The skill-engineering-stack bridges this gap: it treats knowledge extraction as a **compilation** problem with formal guarantees, not a summarization problem with heuristics.

---

## Contributing

Contributions are welcome. The project follows the compiler's own isolation principles:

1. **Extractors must be independent** — no cross-talk between parallel agents
2. **Verification must be blinded** — the verifier sees only candidates + evidence, not the extractor's reasoning
3. **No self-grading** — the context that produces an artifact cannot verify it

---

## License

[MIT](LICENSE)

---

## Citation

If you use this work, please cite:

```bibtex
@software{skill-engineering-stack,
  title  = {Skill Engineering Stack: Generative Model Compiler},
  version = {5.5},
  year   = {2025},
  url    = {https://github.com/forsythe/Cognitive-Compiler-Skill}
}
```
