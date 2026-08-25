# Cangjie Methodology — Phase 0: Structural Reading

## Purpose

Before extraction, understand the source's structure. This is the "Adler Stage 0"
adapted for machine execution.

## Process

### 1. Classify the Source

| Type | Characteristics | Extraction Strategy |
|------|-----------------|---------------------|
| Treatise | Systematic argument, formal structure | Focus on C1 (frameworks) and C4 (formal structures) |
| Essay collection | Disconnected pieces, recurring themes | Focus on C2 (principles) and C5 (case-to-generator) |
| Narrative | Story-driven, case-heavy | Focus on C3 (mechanisms) and C5 (case-to-generator) |
| Reference | Dictionary, encyclopedia, taxonomy | Focus on C1 (frameworks) and C4 (formal structures) |

### 2. Map the Architecture

Identify:
- **Macro-structure:** Parts, chapters, sections, their relationships
- **Argument flow:** Premises → conclusions, or problems → solutions
- **Key concepts:** Central terms, their definitions, relationships
- **Recurring patterns:** Themes that appear across chapters

### 3. Identify Extraction Targets

For each chapter/section, note:
- What type of generator is likely here? (C1-C6)
- What evidence is available? (quotes, examples, formalisms)
- What invariants might hold?

### 4. Generate Extraction Plan

Produce a prioritized list of extraction targets:
```
Target 1: Chapter 3, §2 — likely C1 (framework) — high confidence
Target 2: Chapter 5, §1 — likely C3 (mechanism) — medium confidence
...
```

## Output

A `structure.md` file with:
- Source classification
- Architecture map
- Extraction plan
- Priority order for C1-C6 extractors
