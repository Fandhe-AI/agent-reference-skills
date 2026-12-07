---
source: https://antigravity.google/docs/permissions
---

# Agent permissions: previous permission settings (business and enterprise accounts)

The earlier permission model, still used by business and enterprise accounts, with the extra `unsandboxed` action and no presets.

## Signature / Usage

Allow list:

```text
command(git)                             # Standard git commands
command(regex:npm run (build|lint|test)) # Allow safe npm scripts using regex
unsandboxed(git push)                    # Allow git push outside sandbox
read_file(/var/log/app)                  # Read external log paths
write_file(/tmp/build-output)            # Write to external build directory
read_url(google.com)                     # Fetch Google subdomains
mcp(linter/*)                            # Run linter MCP tools
```

Deny list:

```text
command(rm -rf)                    # Block destructive deletions
command(regex:curl .*)             # Block unvetted curl downloads
command(sudo)                      # Block sudo privileges
read_file(/home/user/.aws)         # Block AWS credentials
write_file(/home/user/.ssh)        # Safeguard SSH keys
```

Ask list:

```text
command(*)                         # Prompt all commands
execute_url(aws.amazon.com)        # Prompt before opening AWS pages
mcp(sql/execute_mutation)          # Prompt modifying SQL queries
```

## Options / Props

| Action | Target Format | Default Fallback |
| --- | --- | --- |
| `read_file` | `read_file(/path)`, `read_file(dir)`, or `read_file(*)` | **Ask** (Allowed in workspace) |
| `write_file` | `write_file(/path)` or `write_file(*)` | **Ask** (Allowed in workspace) |
| `read_url` | `read_url(domain)` or `read_url(*)` | **Ask** |
| `execute_url` | `execute_url(domain)` or `execute_url(*)` | **Ask** |
| `download_url` | `download_url(domain)` or `download_url(*)` | **Ask** |
| `command` | `command(prefix)`, `command(regex:pattern)`, or `command(*)` | **Ask** |
| `unsandboxed` | `unsandboxed(prefix)`, `unsandboxed(regex:pattern)`, or `unsandboxed(*)` | **Ask** |
| `mcp` | `mcp(server/tool)`, `mcp(server/*)`, or `mcp(*)` | **Ask** |

## Notes

- Available on: Antigravity App (business and enterprise accounts). Evaluation order is Deny > Ask > Allow; every operation is `action(target)`.
- Differences from the updated settings in permissions.md: the table adds the `unsandboxed` action and `command` defaults to **Ask** (no sandbox exception); there are no presets; `unsandboxed` matches command prefixes word-by-word literally by default on POSIX shells (or with `regex:`) and commands matching this grant execute outside container isolation when terminal sandboxing is enabled; in sandbox mode, any domain granted under `read_url` is compiled into the container's outbound network allowlist (`AllowedDomains`); the allow-list example uses `unsandboxed(git push)` (Allow git push outside sandbox).
- Default behaviors: (1) commands default to Ask: unconfigured terminal commands (`command` and `unsandboxed`) require manual approval; (2) workspace files are read and written without prompting while non-workspace files require approval; (3) `read_url` and `execute_url` default to Ask; (4) unconfigured MCP tool calls prompt for approval. Explicit rules always take precedence.
- Matching rules for `read_file`, `write_file`, `read_url`, `execute_url`, `download_url`, `command`, and `mcp`, the exact-match requirement for risky shell constructs and Windows shells (`v2.33.0+`), cross-platform path normalization, implicit rules (write implies read, deny read implies deny write), and interactive scope editing are the same as described in permissions.md.
- Terminal sandboxing (preview): `read_file` grants populate the sandbox's read-only filesystem allowlist, `write_file` the read-write allowlist, and `read_url` domains the outbound network policy. See sandbox-previous.md.
- Source: https://antigravity.google/docs/permissions (retrieved 2026-12-07)

## Related

- [permissions.md](./permissions.md)
- [sandbox-previous.md](./sandbox-previous.md)
