# Installation Guide — Skill Engineering Stack v5.5

## Table of Contents

1. [Prerequisites](#prerequisites)
2. [Option 1 — Meta-Skill Installation](#option-1--meta-skill-installation)
3. [Option 2 — Individual Layer Installation](#option-2--individual-layer-installation)
4. [Verification](#verification)
5. [Uninstall](#uninstall)
6. [Troubleshooting](#troubleshooting)
7. [CI/CD Integration](#cicd-integration)

---

## Prerequisites

| Requirement | Minimum | Notes |
|-------------|---------|-------|
| **Python** | 3.11+ | Required for YAML validation and tooling |
| **yQ / yamllint** | latest | For validating `ontology/core.yaml` |
| **Git** | latest | For cloning and symlinking |
| **Bash** | 4.0+ | For installation scripts |
| **opencode** | latest | For invoking skills (optional, for skill usage) |
| **Internet** | — | For initial clone and dependency installation |

---

## Option 1 — Meta-Skill Installation (Recommended)

Install the complete compiler as a single unit:

```bash
# Clone the repository
git clone https://github.com/forsythe/Cognitive-Compiler-Skill.git
cd Cognitive-Compiler-Skill

# Create the skills directory if it doesn't exist
mkdir -p ~/.config/opencode/skills/

# Symlink the meta-skill (live — picks up edits)
ln -sfn /path/to/Cognitive-Compiler-Skill \
      ~/.config/opencode/skills/skill-engineering-stack

echo "✅ Meta-skill installed at ~/.config/opencode/skills/skill-engineering-stack"
```

### Verify Installation

```bash
# Check that the symlink exists and points to the correct location
ls -la ~/.config/opencode/skills/skill-engineering-stack

# Verify SKILL.md frontmatter is valid
head -1 ~/.config/opencode/skills/skill-engineering-stack/SKILL.md
# Should output: ---

# Run the validator
cd ~/.config/opencode/skills/skill-engineering-stack
bash -c 'for f in SKILL.md README.md LICENSE; do [ -f "$f" ] || { echo "ERROR: Missing $f"; exit 1; }; done && echo "All required files present."'
```

---

## Option 2 — Individual Layer Installation

Install only the layers you need:

```bash
# Clone the repository
git clone https://github.com/forsythe/Cognitive-Compiler-Skill.git
cd Cognitive-Compiler-Skill

# Create the skills directory
mkdir -p ~/.config/opencode/skills/

# Layer 0 — Ontology Engineering
ln -sfn /path/to/Cognitive-Compiler-Skill/ontology \
      ~/.config/opencode/skills/ontology-engineering

# Layer 1 — Nuwa (Cognitive Decision-Function Extractor)
ln -sfn /path/to/Cognitive-Compiler-Skill/nuwa \
      ~/.config/opencode/skills/nuwa-cogextract

# Layer 2 — Cangjie (Generative Machinery Extractor)
ln -sfn /path/to/Cognitive-Compiler-Skill/cangjie \
      ~/.config/opencode/skills/cangjie-deconstructor

# Layer 3 — Darwin (Evolutionary Optimizer / Leonardo Lab)
ln -sfn /path/to/Cognitive-Compiler-Skill/darwin \
      ~/.config/opencode/skills/darwin-skill

# Layer 4 — Composition (Hybrid Model Composition)
ln -sfn /path/to/Cognitive-Compiler-Skill/composition \
      ~/.config/opencode/skills/skill-engineering-stack-compose
```

### Layer Verification Matrix

| Layer | Path | Verification Command |
|-------|------|---------------------|
| **0** | `~/.config/opencode/skills/ontology-engineering` | `head -1 ~/.config/opencode/skills/ontology-engineering/SKILL.md` |
| **1** | `~/.config/opencode/skills/nuwa-cogextract` | `head -1 ~/.config/opencode/skills/nuwa-cogextract/SKILL.md` |
| **2** | `~/.config/opencode/skills/cangjie-deconstructor` | `head -1 ~/.config/opencode/skills/cangjie-deconstructor/SKILL.md` |
| **3** | `~/.config/opencode/skills/darwin-skill` | `head -1 ~/.config/opencode/skills/darwin-skill/SKILL.md` |
| **4** | `~/.config/opencode/skills/skill-engineering-stack-compose` | `head -1 ~/.config/opencode/skills/skill-engineering-stack-compose/SKILL.md` |

---

## Verification

### Full Verification Suite

Run the complete verification to ensure all components are correctly installed:

```bash
cd /path/to/Cognitive-Compiler-Skill

# 1. File existence check
echo "=== File Existence Check ==="
for f in SKILL.md README.md LICENSE; do
    [ -f "$f" ] && echo "✅ $f exists" || echo "❌ $f MISSING"
done

# 2. SKILL.md frontmatter validation
echo ""
echo "=== SKILL.md Frontmatter Check ==="
for f in SKILL.md ontology/SKILL.md nuwa/SKILL.md cangjie/SKILL.md darwin/SKILL.md composition/SKILL.md; do
    if [ -f "$f" ]; then
        if head -1 "$f" | grep -q "^---"; then
            echo "✅ $f — valid frontmatter"
        else
            echo "❌ $f — missing frontmatter"
        fi
    fi
done

# 3. YAML validation
echo ""
echo "=== YAML Validation ==="
pip install yamllint 2>/dev/null
yamllint -d relaxed ontology/core.yaml && echo "✅ ontology/core.yaml — valid YAML" || echo "⚠️  yamllint not available or YAML issue"

# 4. Symlink verification
echo ""
echo "=== Symlink Verification ==="
for layer in ontology-engineering nuwa-cogextract cangjie-deconstructor darwin-skill skill-engineering-stack-compose; do
    if [ -L "$HOME/.config/opencode/skills/$layer" ]; then
        TARGET=$(readlink -f "$HOME/.config/opencode/skills/$layer")
        if [ -d "$TARGET" ]; then
            echo "✅ $layer → $TARGET"
        else
            echo "❌ $layer — broken symlink"
        fi
    else
        echo "⚠️  $layer — not installed"
    fi
done

echo ""
echo "🎉 Installation verification complete."
```

### CI/CD Validation

The GitHub Actions workflow (`.github/workflows/validate.yml`) runs automatically on every push and PR:

```yaml
# Validates:
# - YAML syntax for ontology/core.yaml
# - SKILL.md frontmatter for all layer SKILL.md files
# - Required file existence (SKILL.md, README.md, LICENSE)
```

---

## Uninstall

### Remove Meta-Skill

```bash
# Remove the symlink
rm -f ~/.config/opencode/skills/skill-engineering-stack

# Verify removal
[ -L ~/.config/opencode/skills/skill-engineering-stack ] && echo "❌ Still exists" || echo "✅ Removed"
```

### Remove Individual Layers

```bash
# Remove one or more layers
rm -f ~/.config/opencode/skills/ontology-engineering
rm -f ~/.config/opencode/skills/nuwa-cogextract
rm -f ~/.config/opencode/skills/cangjie-deconstructor
rm -f ~/.config/opencode/skills/darwin-skill
rm -f ~/.config/opencode/skills/skill-engineering-stack-compose

echo "✅ All layers removed"
```

### Clone Cleanup

```bash
# If you no longer need the cloned repository
rm -rf /path/to/Cognitive-Compiler-Skill
```

---

## Troubleshooting

| Problem | Cause | Solution |
|---------|-------|----------|
| `ERROR: Missing SKILL.md` | Corrupted clone | `git checkout main && git pull` |
| `frontmatter missing` | File edit without YAML header | Restore from `git checkout -- <file>` |
| `broken symlink` | Target directory moved | Re-run symlink commands |
| `yamllint not found` | Python package not installed | `pip install yamllint` |
| `Permission denied` | Read-only filesystem | Use `sudo` or install to writable location |
| `Layer not found` | Symlink not created | Verify `~/.config/opencode/skills/` exists |

---

## CI/CD Integration

### GitHub Actions

The repository includes a validation workflow that runs on every push and pull request:

```yaml
name: Validate
on: [push, pull_request]
jobs:
  validate:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.11"
      - name: Install linters
        run: pip install yamllint
      - name: Validate YAML
        run: yamllint -d relaxed ontology/core.yaml
      - name: Check SKILL.md frontmatter
        run: |
          for f in SKILL.md ontology/SKILL.md nuwa/SKILL.md cangjie/SKILL.md darwin/SKILL.md composition/SKILL.md; do
            [ -f "$f" ] && head -1 "$f" | grep -q "^---" || { echo "ERROR: $f"; exit 1; }
          done
      - name: Verify required files
        run: |
          for f in SKILL.md README.md LICENSE; do
            [ -f "$f" ] || { echo "ERROR: Missing $f"; exit 1; }
          done
```

### Local Pre-commit Hook

Add a pre-commit hook to validate before each commit:

```bash
#!/bin/bash
# .git/hooks/pre-commit
cd "$(git rev-parse --show-toplevel)"
pip install yamllint -q 2>/dev/null
yamllint -d relaxed ontology/core.yaml || exit 1
for f in SKILL.md ontology/SKILL.md nuwa/SKILL.md cangjie/SKILL.md darwin/SKILL.md composition/SKILL.md; do
    [ -f "$f" ] || { echo "ERROR: Missing $f"; exit 1; }
    head -1 "$f" | grep -q "^---" || { echo "ERROR: $f missing frontmatter"; exit 1; }
done
echo "✅ Validation passed"
```

---

<div align="center">
  <p><sub>Skill Engineering Stack v5.5 — Installation Guide</sub></p>
  <p><sub>Every installation is verifiable. Every layer is isolated. Every claim is provenanced.</sub></p>
</div>
