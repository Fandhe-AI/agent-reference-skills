<!-- source: https://code.claude.com/docs/en/sandbox-setup.md / last verified: 2026-12-23 -->

# Set up Bash sandboxing

Choose a sandbox mode, turn on Bash sandboxing, check that it works, and change which folders, hosts and credentials sandboxed commands can reach.

## Signature / Usage

Linux and WSL2 need two packages first (macOS needs nothing; on Windows use WSL2):

```bash
sudo apt-get install bubblewrap socat
```

Run `/sandbox`, pick a sandbox mode on the **Mode** tab (saved to the project's `.claude/settings.local.json`), or turn sandboxing on across projects in `~/.claude/settings.json`:

```json
{
  "sandbox": {
    "enabled": true
  }
}
```

Check it in the Manual permission mode, from a project folder other than your home folder. Decline any unsandboxed retry:

```bash
touch ~/sandbox-probe
curl --noproxy '*' https://example.com
```

The first command fails with `Read-only file system` (Linux, WSL2) or `Operation not permitted` (macOS); the second with `Could not resolve host`.

## Options / Props

| Goal | Setting (in `~/.claude/settings.json`) |
| --- | --- |
| Turn sandboxing on | `sandbox.enabled: true` |
| Auto-allow mode | `sandbox.enabled` and `sandbox.autoAllowBashIfSandboxed` both `true` |
| Allow writes to another folder | `sandbox.filesystem.allowWrite` |
| Allow a host | `sandbox.network.allowedDomains` |
| Refuse other hosts with no prompt | `sandbox.network.strictAllowlist: true` |
| Deny credentials | `sandbox.credentials` |
| Run a program unsandboxed | `sandbox.excludedCommands` |
| Strict sandbox mode (no unsandboxed retries) | `sandbox.allowUnsandboxedCommands: false` |
| Refuse to start without a working sandbox | `sandbox.failIfUnavailable: true` |

Writable folders (create them first on Linux and WSL2):

```json
{
  "sandbox": {
    "filesystem": {
      "allowWrite": ["~/.cache/my-tool", "/tmp/build"]
    }
  }
}
```

Allowed hosts (`example.com` matches only that host, `*.example.com` its subdomains):

```json
{
  "sandbox": {
    "network": {
      "allowedDomains": ["example.com", "*.example.com"]
    }
  }
}
```

Denied credential locations and variables:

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

Excluded commands (end a pattern with ` *` to match with or without arguments):

```json
{
  "sandbox": {
    "excludedCommands": ["docker compose *"]
  }
}
```

## Notes

- Sandboxing is not a security boundary (see [sandboxing](./sandboxing.md)).
- Sandbox modes, as labelled in `/sandbox`: **Sandbox commands, with regular permissions** (the default) asks as your permission rules and mode say; **Sandbox commands, with auto-allow** approves most sandboxed Bash commands. Both apply the same limits.
- Auto-allow is a sandbox mode; auto mode is a permission mode. On v2.1.345+, auto-allow does not approve commands in auto mode.
- With auto-allow, Bash commands can change or delete files with no prompt in folders that sandboxed commands can write to, and a script written there can later run outside the sandbox.
- In auto mode, restart Claude Code after turning sandboxing on so Claude can list the hosts a command needs.
- If a needed program is missing, `/sandbox` shows only the **Dependencies** tab. The **No sandbox** option can be missing when an administrator turned on `allowManagedDomainsOnly` and sandboxing is enabled in your user settings.
- Keep folders you allow for writes off `$PATH` and away from shell startup files. A command can send anything it reads to a host you allow, so avoid broad hosts such as `github.com`.
- By default the permission mode decides on hosts you have not allowed, so a command can reach the network even with an empty allowlist.
- v2.1.341+ hides common credential locations by default; other credential files and exported secrets stay readable. Add a `Read` deny rule to block the Read tool too.
- An excluded command runs with no sandbox limits and can skip the prompt, so keep patterns narrow. Some forms (for example chained with `&&`) stay sandboxed. On Linux and WSL2 the list is ignored while `CLAUDE_CODE_SUBPROCESS_ENV_SCRUB` is `1`.
- Strict sandbox mode is the **Overrides** tab option of `/sandbox`. Excluded commands and `!` commands you type can still run unsandboxed.
- When sandboxing is unavailable, commands run unsandboxed by default; `/status` shows `Sandbox not running` with the reason (v2.1.327+).
- You type `!` commands yourself; they run unsandboxed except in some sessions (see [sandbox-reference](./sandbox-reference.md)).
- Source: https://code.claude.com/docs/en/sandbox-setup.md (fetched 2026-12-23)

## Related

- [sandboxing](./sandboxing.md)
- [sandbox-reference](./sandbox-reference.md)
- [sandbox-admin-config](./sandbox-admin-config.md)
- [sandbox-troubleshooting](./sandbox-troubleshooting.md)
