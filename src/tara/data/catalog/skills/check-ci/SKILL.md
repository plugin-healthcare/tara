---
name: check-ci
description: "Compare this project's CI configuration with Tara's CI template and suggest improvements without running workflows."
---

# Check CI

Identify the CI provider and read the pipeline definitions, including referenced local workflows and scripts.
Compare them with this skill's `references/ci-github.yml`.
If you cannot inspect the template or a referenced workflow, say which part you could not verify.
Check which changes trigger CI, which project checks run, how dependencies are locked and how jobs handle timeouts and superseded runs.
For GitHub Actions, also check token permissions, action pins and checkout credentials.
Accept equivalent controls in other providers and languages.
For each gap, cite the file and job, explain the consequence and suggest the smallest change.
If no pipeline exists, suggest a first job based on the project's existing test command.
Do not create files, run workflows or change repository settings.
