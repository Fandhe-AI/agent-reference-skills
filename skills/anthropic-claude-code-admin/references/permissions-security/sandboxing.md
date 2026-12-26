<!-- source: https://code.claude.com/docs/en/sandboxing.md / last verified: 2026-12-23 -->

# Bash sandboxing overview

Bash sandboxing runs Claude's shell commands under limits that the operating system enforces (macOS, Linux, WSL2; on Windows run Claude Code in WSL2). It is off until you turn it on.

**Bash sandboxing isn't a security boundary.** Anyone who can choose the commands Claude runs, for example through a malicious repository, can get around it, such as by having Claude rerun a command outside the sandbox. To limit what Claude Code itself can reach, run it in a container or virtual machine.

## Signature / Usage

```text
/sandbox
```

Turn it on across projects.

Snippet taken from <https://code.claude.com/docs/en/sandbox-setup>:

```json
{
  "sandbox": {
    "enabled": true
  }
}
```

## Options / Props

Default access with sandboxing on:

| Access | Default |
| --- | --- |
| Writing files | The folder you started Claude Code in and a temporary folder Claude Code creates |
| Network | Claude Code can ask before a command connects to a host you have not allowed |
| Reading files | Most files, including many credentials; deny access to specific files |

Effect of two approved commands, started in `~/my-app`:

| Command Claude runs | Sandboxing off | Sandboxing on |
| --- | --- | --- |
| `touch notes.txt` | Creates the file in `~/my-app` | Creates the file in `~/my-app` |
| `touch ~/notes.txt` | Creates the file in your home folder | Fails with `Read-only file system` on Linux and WSL2, or `Operation not permitted` on macOS |

Key settings (full details in the `anthropic-claude-code` skill's settings reference):

| Setting | Purpose |
| --- | --- |
| `sandbox.enabled` | Turn the sandbox on |
| `sandbox.failIfUnavailable` | Refuse to start instead of running unsandboxed |
| `sandbox.autoAllowBashIfSandboxed` | Auto-allow sandbox mode |
| `sandbox.allowUnsandboxedCommands` | Whether a command may be retried unsandboxed. `false` makes Claude Code ignore the `dangerouslyDisableSandbox` parameter when the value in effect comes from user settings, `--settings`, or managed settings (by default also from a project or local file) |
| `sandbox.filesystem.allowWrite` / `denyWrite` / `allowRead` / `denyRead` | Path grants and denies |
| `sandbox.filesystem.ask` | Paths you approve before sandboxed commands use them (v2.1.354+) |
| `sandbox.network.allowedDomains` / `deniedDomains` / `strictAllowlist` | Host allow and deny |
| `sandbox.credentials` | Deny or mask credential files and variables |
| `sandbox.excludedCommands` | Commands that run outside the sandbox |
| `sandbox.allowNewRepositories` | macOS: allow clone / init up to two levels inside the working directory; weakens the sandbox (v2.1.346+) |
| `sandbox.allowNestedUserNamespaces` | Linux / WSL2: allow user namespaces; loosens the sandbox (v2.1.305+) |
| `sandbox.bwrapPath` / `sandbox.socatPath` | Managed only: use binaries at other absolute paths |

## Notes

- Covers commands from the Bash, PowerShell and Monitor tools and the programs they start; subagents use the same sandbox. File tools (Read, Edit, Write) are governed by permission rules instead. Command hooks and local MCP servers run outside the sandbox.
- Permissions run first (rules and permission mode decide whether a command runs), then sandboxing limits it while it runs. In auto mode a blocked write stays blocked, but Claude can then rerun the command unsandboxed without asking you.
- Running unsandboxed: in the Manual permission mode you see a prompt whose terminal title includes **unsandboxed**; auto mode, `bypassPermissions` mode or a matching allow rule can approve it with no prompt. Connecting to a host you have not allowed: Manual asks by default, `bypassPermissions` connects with no prompt.
- Auto-allow is a sandbox mode that approves most sandboxed Bash commands; it is not auto mode (see [sandbox-setup](./sandbox-setup.md)).
- Linux (v2.1.346, breaking; changelog): the sandbox starts your system's `bwrap` and `socat` even if others come first on `PATH`; managed `sandbox.bwrapPath` / `sandbox.socatPath` pick others. The settings reference still says the default finds them on `PATH`.
- v2.1.345 (changelog): the sandbox looks for `@anthropic-ai/sandbox-runtime` on your `PATH`.
- v2.1.353 (changelog only; not on the live page as of 2026-12-23): Claude Code asks for approval when a gateway's managed settings turn on `sandbox.autoAllowBashIfSandboxed`.
- v2.1.346 (changelog): on macOS and Linux the sandbox keeps Claude Code's own program read-only; update project installs of Claude Code or the Agent SDK outside the sandbox.
- v2.1.325: sandboxed Bash follows the normal permission flow by default; set `sandbox.autoAllowBashIfSandboxed: true` (in the highest-ranking managed source when managed settings turn the sandbox on) to keep auto-allow.
- v2.1.341: saved SSH, cloud and similar logins are hidden from sandboxed commands by default (see [sandbox-reference](./sandbox-reference.md)).
- Source: https://code.claude.com/docs/en/sandboxing.md, https://code.claude.com/docs/en/settings-reference.md, https://code.claude.com/docs/en/changelog.md (2.1.325-2.1.356) (fetched 2026-12-23)
- Source: https://code.claude.com/docs/en/settings-reference.md (retrieved 2026-12-26; only the `sandbox.allowUnsandboxedCommands` row was re-checked, so `last verified` is unchanged)

## Related

- [sandbox-setup](./sandbox-setup.md)
- [sandbox-reference](./sandbox-reference.md)
- [sandbox-admin-config](./sandbox-admin-config.md)
- [sandbox-troubleshooting](./sandbox-troubleshooting.md)
- [sandbox-environments](./sandbox-environments.md)
- [permissions](./permissions.md)
