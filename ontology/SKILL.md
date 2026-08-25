---
name: ontology-engineering
description: |
  Layer 0 of the skill-engineering-stack. Defines the formal vocabulary (primitives, relations, invariants)
  that all higher layers consume. Bootstrapped empirically from Nuwa-skill and Cangjie-skill output conventions
  until a full OCompressor/CIR implementation is available.
  Triggers: "what is a skill", "define the ontology of skills", "skill primitives", "formal vocabulary",
           "skill 工程本体论", "skills 的形式化基础".
  Do NOT call this skill on its own for content distillation — use skill-engineering-stack (the root) instead.
---
# ontology-engineering — Skill Ontology

## Purpose

Define the formal vocabulary that all layers of the skill-engineering-stack consume.
This is the foundation — every generator, invariant, and composition rule references
types and relations defined here.

## Scope

This layer defines:
1. **Primitive types** — the basic building blocks (Entity, Attribute, Relation, Type)
2. **Generator types** — deterministic, probabilistic, adaptive
3. **Invariant language** — GML predicates
4. **Epistemic statuses** — evidence classification
5. **Composition primitives** — sequence, parallel, merge, switch, nest

## Files

- `core.yaml` — Machine-readable type definitions
- `GLOSSARY.md` — Human-readable definitions

## Usage

All other layers import from this ontology. When adding new types or relations,
update `core.yaml` first, then propagate to dependent layers.

## Integration with SKILL.md

The formal theory in SKILL.md §1 defines the mathematical foundations.
This layer provides the concrete type definitions that implement those foundations.
