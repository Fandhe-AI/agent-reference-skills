<!-- source: https://code.claude.com/docs/en/sandbox-reference.md / last verified: 2026-12-23 -->

# Bash sandboxing reference

Default access, hidden credentials, what runs outside the sandbox, new hosts by permission mode, and sandbox settings files.

## Signature / Usage

Protect an additional location or variable that the default list does not cover.

Snippet taken from <https://code.claude.com/docs/en/sandbox-setup>:

```json
{
  "sandbox": {
    "credentials": {
      "files": [
        {"path": "~/.npmrc", "mode": "deny"},
        {"path": "~/.kube", "mode": "deny"}
      ],
      "envVars": [{"name": "GITHUB_TOKEN", "mode": "deny"}]
    }
  }
}
```

## Options / Props

Default access of a sandboxed command:

| Resource | Default |
| --- | --- |
| Writing files | Working directories, a temporary folder at `$TMPDIR`, and some other folders |
| Reading files | Most files on the computer, including `~/.npmrc` and `~/.kube/config`; common credential locations are hidden |
| Environment variables | Claude Code's environment, including exported secrets such as `GITHUB_TOKEN` |
| Network | Hosts on your allowed list, which starts empty |

Credential locations hidden by default (macOS, Linux, WSL2, including self-hosted runners; v2.1.341+):

| Credentials | Hidden location |
| --- | --- |
| SSH | `~/.ssh` except `known_hosts`, `allowed_signers`, and up to 100 `*.pub` files |
| AWS | `~/.aws` |
| Google Cloud | `~/.config/gcloud` |
| Azure | `~/.azure` |
| Okta | `~/.okta` |
| Vault | `~/.vault-token` |
| Terraform | `~/.terraform.d/credentials.tfrc.json` and `~/.terraformrc` |
| GnuPG | `~/.gnupg` |
| Claude Code | Its sign-in token files |

New hosts and unsandboxed commands while sandboxing is on:

| Permission mode | Host you have not allowed | Unsandboxed command needing approval |
| --- | --- | --- |
| Manual, `acceptEdits` | You're asked | You're asked |
| `auto` | Claude can name the host in the command's `allowed_domains` parameter for the classifier; unnamed hosts can be blocked | The classifier decides, apart from actions no mode auto-approves |
| `plan` | Connects if `bypassPermissions` mode is available, otherwise you're asked | See how plan mode handles commands |
| `dontAsk` | Blocked | Denied |
| `bypassPermissions` | Connects with no prompt | Can run with no prompt, apart from actions no mode auto-approves |

## Notes

- The hidden-credential list covers only sandboxed commands. The Read tool, unsandboxed retries and other unsandboxed processes can still read those locations; block the Read tool with a rule such as `Read(~/.aws/**)`.
- The list does not apply when filesystem isolation is disabled, or on Linux and WSL2 with `CLAUDE_CODE_SUBPROCESS_ENV_SCRUB` set. A location is readable if you start Claude Code inside it or grant write access to it. On Linux and WSL2, a location created or replaced after the command started is readable.
- npm, GitHub CLI, Git over HTTPS, Docker and Kubernetes credentials, environment variables, the macOS Keychain, API keys in `~/.claude.json`, and Windows-profile credentials on WSL2 are not covered.
- Re-allow one location with its exact path in `filesystem.allowRead` (user settings), or turn the list off with `sandbox.credentials.preset` set to `"none"`. A trusted repository can still read these locations through hooks, MCP servers and other unsandboxed processes.
- Claude Desktop **Code** tab: some sessions leave the locations readable even with `preset: "standard"`. Set `deny` entries in `sandbox.credentials.files`, or `allowRead` entries, explicitly. Unless the highest-priority managed source sets `parentSettingsBehavior` to `"merge"`, adding managed settings can drop the policy Desktop passes in, turning off a sandbox only Desktop turned on.
- `permissions.blockReadsOutsideWorkingDirectories: true` limits reads in the home folder and mount points such as `/mnt` (v2.1.257+).
- Sandboxed writes can fail on `.claude` settings files, `.mcp.json`, `.git/hooks`, `.git/config`, `.zshrc`, `.vscode`, `.idea` and most of `~/.claude`, even inside working directories; the **Writes denied** row on the `/sandbox` **Config** tab lists paths.
- Permission rules applied to sandboxed commands: `WebFetch(domain:host)` allow and deny (the network prompt's **Yes, and don't ask again** adds an allow rule), `Edit(path)` allow and deny, `Read(path)` deny. Sandboxing ignores domain wildcards such as `example.*`.
- A sandbox network proxy on your computer checks each host. Most database drivers ignore proxy variables, so they fail even for allowed hosts. The proxy checks hostnames, which leaves room for domain fronting.
- Outside the sandbox: file and web tools (governed by permission rules), computer use apps, git commands Claude Code runs for features such as worktrees, command hooks, local MCP servers, plugin LSP servers and monitors, mods, the status line command and `apiKeyHelper`, excluded commands, unsandboxed retries, `!` commands you type, and commands run after sandboxing fails to start. Use a container or VM to limit these.
- A sandboxed command can write parts of the `.git` folder; planted files may run outside the sandbox the next time git runs. Use auto mode with regular permissions, or deny writes to `.git` (the main repository's `.git` for a linked worktree).
- Unsandboxed retries and excluded commands matching an allow rule, read-only excluded commands, and excluded filesystem commands in `acceptEdits` mode can skip approval.
- Auto-allow can still ask about or block: Bash deny rules and ask rules such as `Bash(git push *)`; some commands naming a path under a `Read` or `Edit` deny rule (v2.1.345+); `rm` / `rmdir` on a critical path; PowerShell and some Monitor commands; commands in plan or auto mode; commands that set a variable first.
- Settings files: `~/.claude/settings.json` applies across projects, `.claude/settings.local.json` to one project (entries there can be ignored under an admin-required sandbox; background sessions read settings from the folder they run in).
- Version changes (changelog only; not on the live page as of 2026-12-23): v2.1.349 sandboxed sessions on macOS and Linux run shell startup files in an empty folder, so project-only aliases and functions do not load; a command to a host you have not allowed now fails at once and a card asks after the turn (`Ctrl+X O` allows it for the session, `Ctrl+X Y` always). v2.1.353 changed that card to two lines under the blocked call, and deleting an "always allow" rule in `/permissions` now ends it without a restart in foreground sessions.
- Source: https://code.claude.com/docs/en/sandbox-reference.md, https://code.claude.com/docs/en/changelog.md (2.1.349, 2.1.353) (fetched 2026-12-23)

## Related

- [sandboxing](./sandboxing.md)
- [sandbox-setup](./sandbox-setup.md)
- [permission-modes](./permission-modes.md)
