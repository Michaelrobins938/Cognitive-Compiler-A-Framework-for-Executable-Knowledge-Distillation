# Contributing to Skill Engineering Stack

## 🤝 Contributing Guidelines

Thank you for your interest in contributing to the Skill Engineering Stack! This document provides guidelines and instructions for contributing.

---

## 🎯 Contribution Principles

All contributions must uphold the compiler's own isolation and integrity principles:

1. **Isolation** — Extractors and verifiers must operate in genuinely separate contexts
2. **Blinding** — Verifiers see only candidates and evidence, never the producer's reasoning
3. **No self-grading** — The context that produces an artifact cannot verify it
4. **Provenance** — Every claim must have a machine-readable provenance header
5. **Formal correctness** — All outputs must satisfy the GMIR schema and ontology constraints

---

## 🚀 Types of Contributions

| Type | Description | Effort |
|------|-------------|--------|
| 🐛 Bug fixes | Fix validation errors, workflow issues, documentation typos | Low |
| ✨ New extractors | Add new N/C extractor agents to the front-end registry | Medium |
| 🔬 Verification improvements | Enhance F1–F6 checks, add new verification gates | High |
| 📝 Documentation | Improve README, SKILL.md files, methodology docs | Low–Medium |
| 🧪 Test coverage | Add test cases, validation scripts, CI improvements | Medium |
| 🔧 Tooling | Add CLI tools, automation scripts, integrations | Medium–High |
| 📚 New worked examples | Compile new books/person-corpora through the pipeline | High |

---

## 📋 Development Setup

```bash
# 1. Fork the repository
# Visit https://github.com/forsythe/Cognitive-Compiler-Skill and click Fork

# 2. Clone your fork
git clone https://github.com/<your-username>/Cognitive-Compiler-Skill.git
cd Cognitive-Compiler-Skill

# 3. Add upstream remote
git remote add upstream https://github.com/forsythe/Cognitive-Compiler-Skill.git

# 4. Create a feature branch
git checkout -b feat/your-feature-name

# 5. Install dependencies
pip install yamllint
```

---

## 🔧 Workflow

### For Documentation Changes

```bash
# Edit files directly
# All SKILL.md files must have valid YAML frontmatter starting with ---

# Validate before committing
yamllint -d relaxed ontology/core.yaml

# Commit with descriptive message
git commit -m "docs: improve README installation section"
```

### For New Extractors

1. Define the extractor in the appropriate `extractors/` directory
2. Follow the existing extractor schema (see `SKILL.md §3.3 Extractor Output Schema`)
3. Include:
   - `ROLE` — Agent role description
   - `MISSION` — What it extracts
   - `SEARCH` — What to search for
   - `GENERATOR FORM` — Output format
   - `REJECT IF` — Failure conditions
   - `EVIDENCE` — Minimum evidence requirements
4. Add to the extractor registry in `SKILL.md §3`
5. Update `README.md` directory structure if needed

### For Verification Gate Improvements

1. Define the new check in `SKILL.md §3.5` or relevant pass section
2. Add the gate to the `verification` section in `ontology/core.yaml`
3. Update the `Verification Gates` table in `README.md`
4. Add corresponding `Hard Gate` or decision table entry in `SKILL.md`

---

## ✅ Quality Standards

### File Requirements

- **SKILL.md** — Must have valid YAML frontmatter with `name`, `version`, `description`
- **README.md** — Must include badges, architecture diagram, installation instructions
- **YAML files** — Must pass `yamllint -d relaxed` validation
- **All artifacts** — Must include provenance header per `SKILL.md §6.3`

### Commit Message Convention

```
<type>: <description>

[optional body]

[optional footer]
```

Types:
- `docs` — Documentation changes
- `feat` — New features
- `fix` — Bug fixes
- `refactor` — Code refactoring
- `test` — Test additions
- `ci` — CI/CD changes
- `ontology` — Ontology/core.yaml changes
- `skill` — SKILL.md specification changes

---

## 🧪 Testing

Before submitting a PR, ensure:

```bash
# 1. YAML validation
yamllint -d relaxed ontology/core.yaml

# 2. SKILL.md frontmatter check
for f in SKILL.md ontology/SKILL.md nuwa/SKILL.md cangjie/SKILL.md darwin/SKILL.md composition/SKILL.md; do
    [ -f "$f" ] || { echo "ERROR: Missing $f"; exit 1; }
    head -1 "$f" | grep -q "^---" || { echo "ERROR: $f missing frontmatter"; exit 1; }
done

# 3. Required files check
for f in SKILL.md README.md LICENSE; do
    [ -f "$f" ] || { echo "ERROR: Missing $f"; exit 1; }
done

echo "✅ All checks passed"
```

---

## 📝 Pull Request Process

1. **Fork** the repository and create your branch
2. **Follow** the contribution principles (isolation, blinding, provenance)
3. **Validate** all files before submitting
4. **Describe** your changes in the PR description with:
   - What changed and why
   - Which layer(s) are affected
   - Any new extractors, verifiers, or artifacts
5. **Link** any related issues
6. **Wait** for review — maintainers will validate against the compiler's formal constraints

---

## 🔒 Isolation Requirements

For any change that affects the compiler pipeline (extractors, verifiers, code generation):

- **Do not** narrate multiple roles in a single context
- **Do** use separate agent/tool invocations for independent steps
- **Do** checkpoint each step to disk if running sequentially
- **Do** log `isolation_mode` and `verification_mode` for every artifact

---

## 📚 Resources

- [Full Specification](SKILL.md) — Complete compiler specification
- [Installation Guide](INSTALL.md) — Setup and verification
- [Methodology](methodology/00-overview.md) — RIA-TV++ methodology
- [Ontology](ontology/SKILL.md) — Formal vocabulary and type system

---

## 🙏 Acknowledgments

Contributors to the Skill Engineering Stack are acknowledged in:
- The `FULL_REPORT.md` of each compilation run
- The `evolution_archive.yaml` evolution log
- This README's Attributions section

---

<div align="center">
  <p><sub>Contribute with integrity. Every artifact must be provenanced.</sub></p>
</div>
