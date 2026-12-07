---
source: https://geminicli.com/docs/reference/policy-engine
---

# Policy engine: locations, admin policies and security requirements

Policies are defined in `.toml` files. The CLI loads these files from Default, User, and (if configured) Admin directories.

## Signature / Usage

Create the user policy directory if it doesn't exist; every `.toml` file in it is loaded. Snippet taken from https://geminicli.com/docs/reference/policy-engine (Quick start):

macOS/Linux:

```bash
mkdir -p ~/.gemini/policies
```

Windows (PowerShell):

```powershell
New-Item -ItemType Directory -Force -Path "$env:USERPROFILE\.gemini\policies"
```

## Options / Props

### Policy locations

| Tier | Type | Location |
| --- | --- | --- |
| **User** | Custom | `~/.gemini/policies/*.toml` |
| **Workspace** | Custom | **(Disabled)** `$WORKSPACE_ROOT/.gemini/policies/*.toml` |
| **Admin** | System | See the standard locations below (OS specific) |

### Standard admin locations

| OS | Policy Directory Path |
| --- | --- |
| **Linux** | `/etc/gemini-cli/policies` |
| **macOS** | `/Library/Application Support/GeminiCli/policies` |
| **Windows** | `C:\ProgramData\gemini-cli\policies` |

### Supplemental admin policies

Administrators can also specify supplemental policy paths using:

- The `--admin-policy` command-line flag.
- The `adminPolicyPaths` setting in a system settings file.

These supplemental policies are assigned the same Admin tier (Base 4) as policies in standard locations.

### Security requirements for the standard system policy directory

If checks fail, the policies in that directory are ignored.

- **Linux / macOS:** Must be owned by `root` (UID 0) and NOT writable by group or others (for example, `chmod 755`).
- **Windows:** Must be in `C:\ProgramData`. Standard users (`Users`, `Everyone`) must NOT have `Write`, `Modify`, or `Full Control` permissions. If you see a security warning, use the folder properties to remove write permissions for non-admin groups. You may need to "Disable inheritance" in Advanced Security Settings.

## Notes

- Administrators can enforce system-wide policies (Tier 4) that override all user and default settings.
- **Security Guard**: Supplemental admin policies are ignored if any `.toml` policy files are found in the standard system location. This prevents flag-based overrides when a central system policy has already been established.
- Supplemental admin policies (provided via `--admin-policy` or `adminPolicyPaths` settings) are NOT subject to the strict ownership checks, as they are explicitly provided by the user or administrator in their current execution context.
- The Workspace tier is currently disabled (https://github.com/google-gemini/gemini-cli/issues/18186).
- Source inconsistency: this page assigns admin policies to Tier 4 / Base 4, while the tier table of the policy engine page ([policy-priority-and-modes.md](./policy-priority-and-modes.md)) lists Workspace as base 3, User as 4 and Admin as 5 (its worked examples use Admin = 4). Both are reproduced as written; Admin is the highest tier in either numbering.
- Default policies shipped with Gemini CLI: read-only tools (like `read_file`, `glob`) are generally allowed; agent delegation defaults to `ask_user` to ensure remote agents can prompt for confirmation, but local sub-agent actions are executed silently and checked individually; write tools (like `write_file`, `run_shell_command`) default to `ask_user`; in `yolo` mode, a high-priority rule allows all tools; in `autoEdit` mode, rules allow certain write operations to happen without prompting.
- Distinct from the managed/enterprise settings of Claude Code (anthropic-claude-code-admin), OpenAI Codex (openai-codex) and OpenCode (opencode-usage).
- Source: https://geminicli.com/docs/reference/policy-engine (v0.72.1, retrieved 2026-12-07)

## Related

- [policy-engine.md](./policy-engine.md)
- [policy-priority-and-modes.md](./policy-priority-and-modes.md)
- [policy-toml-schema.md](./policy-toml-schema.md)
