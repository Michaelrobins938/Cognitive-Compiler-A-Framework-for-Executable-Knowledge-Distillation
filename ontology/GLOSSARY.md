# Skill Engineering Stack — Glossary

Human-readable definitions of all types and concepts in the ontology.

## Primitives

### Entity
A distinct object with a type. The atomic unit of the state calculus.
Every entity has an `id`, `type`, and `name`.

### Attribute
A property of an entity, represented as a triple `(entity, attribute_name, value)`.
Each entity has exactly one value per attribute name (no duplicates).

### Relation
A connection between entities, represented as `(relation_name, (e1, e2, ..., en))`.
Relations are typed and can have arbitrary arity.

### Type
A named set of entities with common attributes. Types define the schema for entities.

## Generator Types

### Generator
A function `G: C → C'` that transforms a context to a new context.
Every generator has:
- A **precondition** (when it can fire)
- **Postconditions** (what it guarantees)
- **Invariants** (what must hold after)
- **Dependencies** (other generators it uses)
- An **epistemic status** (how confident we are)

### Deterministic Generator
A generator that depends only on `State` and `Parameters`.
Same input always produces same output.

### Probabilistic Generator
A generator that also uses `Randomness`.
Same input may produce different outputs.

### Adaptive Generator
A generator that also uses `History`.
Behavior changes based on what happened before.

## Epistemic Statuses

### Observed
Directly stated or recorded in the source material.
The author explicitly says this.

### Extracted
A repeated structural pattern inferred from multiple examples.
Not stated once, but appears consistently.

### Inferred
Logically derived from observed facts.
Not stated, but follows necessarily.

### Latent
Discovered through simulation or abduction.
Hidden structure that only emerges under analysis.

### Speculative
A candidate requiring validation.
Plausible but unverified.

## Composition

### Sequence (→)
A followed by B. The output of A feeds the input of B.

### Parallel (∥)
A and B run independently on the same state.
No data flow between them.

### Merge (∪)
Combines generator sets with conflict resolution:
1. **Union** — combine sets
2. **Override** — keep higher-fitness if duplicate
3. **Resolve** — reconcile invariant conflicts
4. **Adapt** — insert wrappers if interfaces mismatch

### Switch (?:)
Conditional: if P then A else B.
The predicate P determines which generator fires.

### Nest (A[B])
A contains B as a sub-generator.
B runs within A's context.

## Verification Gates

### F1: Recurrence
At least 2 independent evidence items support the generator.
One-off anomalies are rejected.

### F2: Transferability
Generator predicts novel scenarios in-source.
Descriptive-only patterns are rejected.

### F3: Exclusivity
Name-stripped test eliminates label bias.
Label-dependent patterns are rejected.

### F4: Fidelity
Active counter-example search finds no contradictions.
Source contradictions are rejected.

### F5: Formal Consistency
Ontology + type-check pass.
Incompatible interfaces are rejected.

### F6: Compression
No simpler generator explains same evidence.
Over-engineered generators are rejected.

## GMIR

### GMIR-H (High-level)
Abstract generators, high-level invariants, evidence graph, domain ontology.
The output of extraction and verification.

### GMIR-L (Low-level)
Concrete algorithms, lowered predicates, resolved dependencies, instantiated parameters.
The input to code generation.

### GMIR as ABI
The stable intermediate representation that all layers communicate through.
Layer 1 (Nuwa) and Layer 2 (Cangjie) both lower to GMIR.
All downstream layers consume GMIR.
