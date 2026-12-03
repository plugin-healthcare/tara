---
name: check-py-env
description: "Compare this project's Python environment with Tara's uv template and suggest improvements without changing files."
---

# Check the Python environment

Inspect the project's Python version, dependency manifest, lockfile, tool settings and pre-commit configuration.
Compare the settings with this skill's `references/pyproject-tools.toml` and `references/pre-commit-config.yaml`.
If the template is unavailable, state that limitation rather than guessing its contents.
Distinguish a missing check from a check provided by another tool.
For each useful change, cite the file or missing setting, explain the benefit and suggest the smallest adjustment.
If the setup already meets the project's needs, say so.
Do not install packages, run hooks or edit files.
