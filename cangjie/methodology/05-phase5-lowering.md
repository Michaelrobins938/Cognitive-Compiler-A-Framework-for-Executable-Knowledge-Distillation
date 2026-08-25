# Cangjie Methodology — Phase 5: Lowering (GMIR-H → GMIR-L)

## Purpose

Transform the high-level semantic representation (GMIR-H) into a low-level
executable representation (GMIR-L).

## Process

### 1. Resolve Dependencies

- Topologically sort generators by dependency graph
- Resolve circular dependencies through wrapper injection
- Verify all dependencies are satisfiable

### 2. Lower Predicates

Convert GML predicates to runtime checks:
- `forall x: P(x)` → loop with predicate check
- `exists x: P(x)` → search with early exit
- `A ∧ B` → short-circuit AND
- `A ∨ B` → short-circuit OR

### 3. Instantiate Parameters

Replace abstract parameters with concrete values:
- Default values from source
- Tunable parameters exposed as configuration
- Constants inlined

### 4. Specify Algorithms

For each generator, specify the concrete algorithm:
- Deterministic: direct computation
- Probabilistic: sampling strategy
- Adaptive: history lookup mechanism

### 5. Verify Lowering

Check that GMIR-L preserves GMIR-H semantics:
- Type-check all lowered generators
- Verify invariant preservation through lowering
- Check interface compatibility

## Output

A complete GMIR-L file ready for code generation.
