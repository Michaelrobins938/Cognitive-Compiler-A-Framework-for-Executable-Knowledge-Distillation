# Cangjie Methodology — Phase 6: Code Generation

## Purpose

Generate executable Python code from GMIR-L, gated on actual test-harness
execution by an isolated Execution Grader.

## Process

### 1. Generate Generator Functions

For each GMIR-L generator, produce a Python function:
```python
def G01(state: State, params: Params) -> State:
    """Generator G01: <title>"""
    # Preconditions
    assert pre_condition(state)
    
    # Algorithm
    new_state = <algorithm>
    
    # Postconditions
    assert post_condition(new_state)
    
    return new_state
```

### 2. Generate Invariant Checks

For each invariant, produce a runtime check:
```python
def check_I01(state: State) -> bool:
    """Invariant I01: <description>"""
    return <gml_expression>
```

### 3. Generate Test Harness

Create a test suite that:
- Tests each generator independently
- Tests generator compositions
- Verifies invariant preservation
- Checks interface compatibility

### 4. Execution Verification

The Execution Grader (isolated context) must:
- Actually run the test harness
- Report pass/fail for each test
- Log any runtime errors
- Verify coverage ≥95% on changed lines

### 5. Gate: Execution Pass

Code generation is ONLY complete when:
- All tests pass
- Coverage ≥95%
- No runtime errors
- Execution Grader has verified (isolated context)

## Output

- `generators/` directory with Python files
- `tests/` directory with test suite
- `test_results.yaml` with execution results
- Coverage report
