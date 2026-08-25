# Cangjie Methodology — Phase 8: Consolidation

## Purpose

Assemble all outputs into a single, self-contained `FULL_REPORT.md` that
contains every generated artifact, evidence, provenance, and log.

## Process

### 1. Collect All Artifacts

Gather:
- FORMAL_MODEL.yaml (complete GMIR)
- GENERATORS/ directory (Python code)
- DIGEST.md (human-readable overview)
- Evidence graph
- Verification logs
- Evolution history
- Test results
- Pressure test report

### 2. Cross-Check Numbers

The Consolidation Auditor (isolated context) must:
- Verify all reported numbers against source artifacts
- Check generator counts match
- Verify evidence counts match
- Confirm invariant counts match

### 3. Assemble Report

Produce FULL_REPORT.md with:
1. Executive summary
2. Source description
3. Generator catalog (with epistemic statuses)
4. Invariant catalog
5. Evidence graph
6. Verification log
7. Evolution history
8. Code generation results
9. Pressure test results
10. Provenance headers

### 4. Integrity Audit

Label each section as VERIFIED or UNVERIFIED:
- VERIFIED: all numbers cross-checked, all gates passed
- UNVERIFIED: any discrepancy found, section flagged

### 5. Final Gate

The report is ONLY complete when:
- All sections are VERIFIED
- No SELF_GRADED artifacts
- All provenance headers are valid
- Input hashes match across all passes

## Output

A single `FULL_REPORT.md` that is self-contained and reviewable.
