# Cangjie Methodology — Phase 7: Guard-Rail Pressure Test

## Purpose

Two-role red-team pressure testing of any emitted skill or code.
The bait generator ≠ the bait grader (enforced separation).

## Process

### Role 1: Bait Generator

Generates adversarial inputs designed to break the skill/code:
- Edge cases
- Malformed inputs
- Boundary conditions
- Stress tests

### Role 2: Bait Grader

Evaluates the skill/code's response to adversarial inputs:
- Does it handle edge cases correctly?
- Does it fail gracefully on malformed inputs?
- Does it respect boundary conditions?
- Does it maintain invariants under stress?

### Isolation

The two roles MUST be separate contexts:
- Bait Generator does NOT see the grading results
- Bait Grader does NOT see the generation strategy
- Both are isolated from the original extraction context

### Quality Red Lines

If ANY of these fail, the skill/code is REJECTED:
1. Bait tolerance = 0 (no adversarial inputs accepted)
2. No invariant violations under stress
3. Graceful failure on malformed inputs
4. No information leakage between contexts

## Output

A pressure test report with:
- Adversarial inputs generated
- Responses observed
- Grading results
- Pass/Fail verdict
