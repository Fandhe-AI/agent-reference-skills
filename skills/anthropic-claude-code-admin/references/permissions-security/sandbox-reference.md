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
- Credential masking (`mode: "mask"` in `sandbox.credentials`) substitutes values through the sandbox proxy, so it needs `network.tlsTerminate`, or `allowPlaintextInject` for plain-HTTP test networks. `mask` entries are honored only from user settings, managed settings and the `--settings` flag.
- IPv6 literals in `allowedDomains` / `deniedDomains` are written bracketed, with an optional port: `"[::1]"` allows every port, `"[::1]:443"` one port. `injectHosts` takes the bare compressed address instead.

### Carried over from earlier releases

The following come from earlier fetches and the changelog. The current sandbox pages cover some of these topics, but not every detail here was found on them as of 2026-12-23.

- Hostnames that resolve only to loopback, link-local (e.g. the `169.254.169.254` metadata endpoint) or the machine's own addresses are refused by the proxy (v2.1.284+; before that it connected to whatever address a name resolved to). `localhost` / `*.localhost` may resolve to loopback; add an IP such as `"127.0.0.1:8080"` to `allowedDomains` to permit one. Hostnames sent through an upstream corporate proxy skip the check.
- Per-command allowed domains in auto mode (v2.1.271+): a Bash / PowerShell / Monitor command can carry a host list (domain, wildcard, or IP, optional `:port`) that the classifier reviews with the command; approved hosts open for that one command only. Refused when `strictAllowlist` or `allowManagedDomainsOnly` locks the allowlist; `deniedDomains` still block.
- Sandbox settings automatically deny writes to Claude Code's own `settings.json` files, managed settings, and `.mcp.json` (including symlink targets) — even inside the sandbox — unless filesystem isolation is disabled.
- Shell mode: `!` shell-mode commands you type yourself run unsandboxed, even in strict sandbox mode, except in background sessions and Linux sessions with `CLAUDE_CODE_SUBPROCESS_ENV_SCRUB` set. Before v2.1.260 strict sandbox mode sandboxed shell-mode commands in every session.
- v2.1.323: on macOS, Linux and WSL the Bash sandbox ignores write access granted through a symlink in a writable folder that leads elsewhere or to a missing path (grant the real path instead); `git worktree add`, `move` and `remove` fail read-only inside the sandbox, as do commits in a worktree the session wasn't started in or given; start-up stops when a `--settings` file isn't valid JSON and has a `sandbox` key, even one that turns the sandbox off (and `claude -p` / the Agent SDK stop at start-up naming the invalid setting instead of running Bash unsandboxed).
- v2.1.325: the sandbox refuses sandboxed writes to `.claude` settings, skills, agents, commands and hooks in added directories, as it does in the launch folder; Claude Code's own helper programs started by the sandbox (such as its network bridge) run without Claude Code's sign-in tokens and API keys in their environment.
- Hosted sessions (v2.1.325): Claude Code on the web, cloud scheduled tasks and Cowork cloud sessions start despite `sandbox.failIfUnavailable` because the hosted container has no command sandbox.
- v2.1.326: sandboxed commands on macOS, Linux and WSL no longer write to some sensitive home folders by default (some can be allowed with `sandbox.filesystem.allowWrite` in user or managed settings); the sandbox sets aside unexpected entries in a repository's `.git` folder after a command; on Linux and WSL it creates some missing `--add-dir` folders before each sandboxed command; `claude mcp serve` ignores `sandbox.excludedCommands`; when auto-allow is off, some lines that set environment variables ask first. Commands that a permission hook or SDK host rewrites while approving stay in the sandbox if the original was checked as sandboxed; the approver can add `dangerouslyDisableSandbox: true` (v2.1.326), and a PermissionRequest hook rewrite to a sandbox-excluded command runs outside the sandbox (v2.1.328).
- v2.1.339: HTTP hooks sent through a company proxy with the Bash sandbox on need each hook's host listed in `sandbox.network.allowedDomains`; new hosts that sandboxed commands try to reach are asked about in auto mode instead of refused when its safety check can't run.
- v2.1.336: Claude no longer asks to approve commands such as `npm install` that cannot work because managed settings give the sandbox no network access. v2.1.335 / v2.1.334 fixes: sandboxed `git` on macOS no longer fails on HTTPS hosts when `NODE_EXTRA_CA_CERTS` has blank lines or when a corporate CA is trusted through the keychain.
- v2.1.341: on Linux and WSL, Claude Code says why when the sandbox can't start. Related fixes: MDM / `managed-settings.json` rules (except `cleanupPeriodDays`) were ignored when server settings held nothing valid, so they can now stop startup via `sandbox.failIfUnavailable`.
- v2.1.328: a sandbox that can't start is reported differently unless `sandbox.failIfUnavailable` is set: the next sandboxed Bash command is refused and says the sandbox is off for the session. On v2.1.328+, per the live troubleshooting page, the command is refused, sandboxing is turned off and later commands run unsandboxed unless `failIfUnavailable` is set. v2.1.329: `/sandbox` on Linux no longer lists `allowUnixSockets` entries as allowed (they don't open those sockets there).
- Source: https://code.claude.com/docs/en/sandbox-reference.md, https://code.claude.com/docs/en/settings-reference.md, https://code.claude.com/docs/en/changelog.md (2.1.349, 2.1.353) (fetched 2026-12-23)

## Related

- [sandboxing](./sandboxing.md)
- [sandbox-setup](./sandbox-setup.md)
- [permission-modes](./permission-modes.md)
