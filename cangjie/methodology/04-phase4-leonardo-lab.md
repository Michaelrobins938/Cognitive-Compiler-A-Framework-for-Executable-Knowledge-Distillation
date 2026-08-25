# Cangjie Methodology — Phase 4: Leonardo Lab Optimization

## Purpose

Evolutionary optimization of the formal model through mutation, simulation,
and selection. This is the Darwin pass operating on GMIR-H.

## Process

### 1. Initialize Population

Start with the verified GMIR-H as the initial individual.
Create variants through mutation:
- Parameter mutations (adjust weights, thresholds)
- Structural mutations (add/remove generators)
- Interface mutations (modify inputs/outputs)

### 2. Fitness Evaluation

Score each variant on multi-objective vector:
- **C** (Coverage): fraction of source structures regenerated
- **A** (Accuracy): fraction of correct outputs on test cases
- **N** (Novelty): unexpected but valid outputs in new domains
- **R** (Robustness): variance under noise or perturbations

Each component normalized to [0,1].

### 3. Selection

Use Pareto dominance for selection:
- A variant dominates another if it's better on at least one objective
  and no worse on all others
- Keep non-dominated variants

### 4. Invariant Filtering

Reject any variant that violates invariants:
- Type-check all generators
- Verify invariant preservation
- Check interface compatibility

### 5. Leverage Discovery

Identify generators with highest impact:
- Which generators support the most invariants?
- Which generators have the most evidence?
- Which generators are most transferable?

### 6. Archive

Persist all evolutionary history:
- Each generation's population
- Mutation records
- Fitness scores
- Selection decisions

## Output

An optimized GMIR-H with:
- Improved generator parameters
- Discovered leverage points
- Evolutionary history archived
- Fitness scores for all objectives
