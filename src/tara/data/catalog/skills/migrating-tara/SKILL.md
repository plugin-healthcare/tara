---
name: migrating-tara
description: Plan a safe merge when upgrading a repository from an earlier Tara setup.
---

# Migrate a Tara setup

Start read-only. Do not run `tara init` or `tara sync` over the existing setup.

1. Identify the installed and target releases from package pins or release records. Report an unknown version rather than guessing from filenames.
2. Check Git status, including untracked files. Inventory Tara config, skill pins, agent instructions and harness files by path. Do not follow symlinks or expose MCP credentials.
3. Compare each selected artifact locally against the original release template and the target template for the same stack. Preserve project edits, skill pins and tool selections. If the original is unknown, treat the existing file as project-owned.
4. Report only proposed additions, merges and conflicts. For example, if both templates and the project changed the same instruction, show both changes and leave the instruction untouched.
5. Stop for approval on a redacted diff. Apply only approved changes, then check the diff and run the project's existing checks. Leave obsolete files and unrelated changes alone.
