# Preserve existing core files during setup

Scope: `tara init` on the default Copilot path.
Given a project with an existing instruction file or MCP configuration, initialization must preserve its bytes and report the skipped path.
Given a missing core file, initialization creates it unless the destination or a parent below the project root is a symlink.
Dry-run must report the same conflicts without creating files.
The explicit operation to add an MCP server must still be able to update existing configuration.
Verify the two core writers first and then run the CLI integration and full checks.
