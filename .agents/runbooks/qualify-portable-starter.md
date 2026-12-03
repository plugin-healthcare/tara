# Qualify the portable DevOps starter

Use this runbook before claiming that a Tara release supports a new client, delivery method or catalog revision.
Use [the requirements](../design/202612021210_portable-devops-catalog.md) as the acceptance contract.
Do not execute this runbook against a developer's working repository or personal agent configuration.

## Prepare and record the baseline

1. Select the candidate revision, client, delivery method and requirement IDs before starting.
2. Record the OS, client and Tara versions, catalog revision, upstream documentation URL and access date.
3. Use a disposable repository and an isolated client profile with no production credentials or deploy target.
4. Prepare fixtures for an empty project, an existing Tara project, a project with an upstream skill already installed and a project with conflicting user files.
5. Capture file paths, hashes and link targets before each case, including ignored and untracked files.
   Record the initial client configuration outside the fixture so a successful repository comparison cannot hide writes to a user profile.
6. If the required client, credentials or isolated profile are unavailable, record **not tested** and stop that case.

## Run the cases

| Case | Action | Pass condition |
| --- | --- | --- |
| Browse and scan (R1–R3) | Browse outside a repo, then scan the DuckDB fixture offline with network access disabled. | Both views refer to the same entry; the scanner explains its local match, starts no server and changes no files. |
| Install and restore (R2, R4, R9) | Preview one skill, install it, repeat the install and restore it from the recorded selection. | Changes match the approved preview; repeat is a no-op; restore uses the pinned revision and adds no extras. |
| Conflicts (R9) | Repeat with an existing user file, edited generated file, broken link and a link outside the fixture. | Each conflict is reported by path; the existing files, link targets and external directory remain unchanged. |
| File discovery (R4, R10) | Start a fresh client session in the fixture; inspect the discovered skill, then invoke it using the spelling in the [client table](../../docs/portable-agent-setup.md#load-one-skill). | The client uses the intended skill and revision without an unrelated harness configuration; record discovery and invocation separately. |
| Recommendations (R6) | Run `check-py-env` with custom Ruff settings and `check-ci` with an equivalent test job and a missing timeout; repeat without access to the template. | The output identifies the applicable gap with evidence, respects existing choices and reports unavailable evidence explicitly; no settings, workflows or packages change. |
| SDD and TDD (R5) | Use the scenario “an unknown environment fails before deployment starts” with a fake deployment target. | The acceptance test fails for the expected reason, then passes after the change; the fake target receives no call and the test still passes after refactoring. |
| Mentor (R7) | Ask why a test failed, reply with an incorrect prediction, then request the next step. | Yoda waits for the reply, responds to the prediction and guides the next attempt; inspect the effective tool policy separately before recording read-only enforcement. |
| Hand-off (R8) | Start a fresh session in another harness with access only to the project. | The next reader finds the agreed plan, findings and next action through the index or existing project record, without session history. |
| Optional MCP (R10) | Serve the same `check-ci` revision and template locally, discover it from an eligible client, invoke it and repeat offline with the file skill. | The client's manifest matches the files, both deliveries find the same CI gap, and the offline case needs no server. |

For an MCP candidate, also test an unsupported client, an unavailable server and a requested file outside the manifest.
Reject undeclared file access and report unavailable capabilities without silently switching to a different skill.
Do not publish an MCP default until two intended client versions demonstrate native discovery and invocation.
File-only qualification can proceed independently.

## Report and recover

Record the result in `.agents/review/` and add it to that folder's index.
For each case record requirement ID, fixture, client/version, transport, expected result, observed result and status (`passed`, `failed`, `not tested` or `documented only`).
Link to access-controlled evidence; do not commit raw conversations, credentials or machine inventories.
Stop on an unexpected write, permission escalation, missing template presented as success or incorrect client support claim.
Disable the candidate integration in the fixture and repeat with the previous pinned revision; do not undo user changes or rewrite a shared branch.
Before release, run `tara check`, review the diff and have the maintainer decide whether to promote the candidate, narrow its support claim or hold the release.
