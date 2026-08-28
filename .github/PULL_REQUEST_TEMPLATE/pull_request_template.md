---
name: Pull Request
description: Submit a pull request
title: "[PR]: "
labels: []
body:
  - type: markdown
    attributes:
      value: |
        <!-- Please fill out the checklist below -->
        For any changes, please follow the compiler's isolation and provenance principles.
  - type: checkboxes
    id: checklist
    attributes:
      label: Checklist
      description: Ensure all items are addressed before submitting.
      options:
        - label: I have validated all YAML files with yamllint
          required: false
        - label: All SKILL.md files have valid frontmatter
          required: false
        - label: All required files are present (SKILL.md, README.md, LICENSE)
          required: false
        - label: I have updated the README if necessary
          required: false
        - label: I have updated documentation for any new features
          required: false
        - label: I have not introduced self-grading or broken isolation
          required: false
  - type: textarea
    id: description
    attributes:
      label: Description
      description: |
        Provide a clear description of your changes and the motivation behind them.
      placeholder: |
        ## Summary
        <!-- What does this PR do? -->
        ## Changes
        <!-- List the specific changes made -->
        ## Testing
        <!-- How have you verified these changes? -->
      validations:
        required: true
  - type: textarea
    id: related
    attributes:
      label: Related Issues
      description: Link any related issues using "Fixes #<issue>" or "Closes #<issue>"
      validations:
        required: false