<!-- source: https://code.claude.com/docs/en/desktop-ssh-admin.md / last verified: 2026-12-23 -->

# Manage SSH sessions for your organization

Control Claude Desktop's SSH sessions with Claude Code's managed settings: on users' computers to limit where sessions run, on the remote machine to enforce hooks. The steps for users' computers apply to Claude account sign-ins; with a third-party provider SSH sessions are off by default and `sshHostAllowlist` can turn them on (read the [third-party SSH guide](https://claude.com/docs/third-party/claude-desktop/ssh-remote-sessions) first).

## Signature / Usage

Turn off local sessions, add one saved connection, and limit SSH sessions to that host:

```json
{
  "disableDesktopLocalSessions": true,
  "sshConfigs": [
    {
      "id": "shared-dev-vm",
      "name": "Shared Dev VM",
      "sshHost": "dev.example.com"
    }
  ],
  "sshHostAllowlist": ["dev.example.com"]
}
```

## Options / Props

### Settings keys for users' computers

| Key | Description |
|------|-------------|
| `sshConfigs` | Saved connections (required `id`, `name`, `sshHost`; optional `sshPort`, `sshIdentityFile`; `user@` in `sshHost` sets the login user, otherwise the SSH config's `User` or the local username). Users can't delete managed connections or edit anything but their own **Worktree folder**; they can still add their own in `~/.claude/settings.json` |
| `sshHostAllowlist` | Hostname patterns matched against the `hostname` that `ssh -G` prints (after `~/.ssh/config` resolution), including jump hosts Desktop checks. Patterns are case-insensitive: `*` matches any host, `*.example.com` matches `example.com` itself and every subdomain, and anything else is an exact match. `[]` in every managed source turns SSH sessions off |
| `disableDesktopLocalSessions` | JSON Boolean `true` turns off local sessions and refuses SSH back to the user's computer. Requires Claude Desktop v1.37937.0 or later. Doesn't affect the CLI, Cowork, or cloud sessions |
| `sshHostCommands` | Connections whose host comes from a command (see below; required `id`, `name`, `command`; optional `sshIdentityFile`, `startDirectory`). Users can add their own in `~/.claude/settings.json`; to deploy to a team, set it in the MDM policy or managed settings file on each computer; ignored in server-managed settings. Requires Claude Desktop v3.6556.0+ (macOS/Linux) or v4.16336.0+ (Windows, where Desktop must also connect through the OpenSSH client), Claude account sign-in |

Where to put them: Claude Code's MDM policy if the computer has one (`com.anthropic.claudecode` on macOS, `HKLM\SOFTWARE\Policies\ClaudeCode` on Windows), otherwise the managed settings file. If the MDM policy sets any policy key, Desktop by default ignores the SSH keys in the file. With server-managed settings, set the keys there and on each computer. Don't put them in Desktop's own device management policy (ignored with a Claude account).

### Check that the settings applied

After restarting Desktop, the environment selector shows the deployed connection under **SSH** or **Other machines**; with `disableDesktopLocalSessions` the computer is grayed out or not listed; with `sshHostAllowlist: []` no saved connection is listed and **Add SSH connection** is gone. A host outside a non-empty allowlist gives `Connection failed: Blocked by policy` on **Test connection**.

A jump host missing from the allowlist (Claude Desktop v3.1623.0 or later) produces:

```text
SSH host "bastion.example.com" is not allowed by your organization's managed settings. It is a jump host on the way to "devbox".
```

An entry can't be limited to jump-host use, so list only jump hosts that users may also run sessions on.

### What Desktop installs and runs on a remote machine

| Path (Linux or macOS) | Contents |
|------|----------|
| `~/.claude/remote/srv/` | Helper program `server`, one folder per version |
| `~/.claude/remote/ccd-cli/` | Claude Code, one file per version |
| `~/.claude/remote/run/` | Helper socket, log, and the token Desktop presents |
| `~/.claude/remote/plugins/` | Plugins, skills, and MCP server values that Desktop copies (not redacted) |
| `~/.claude/uploads/` | Message attachments |
| `~/.claude/`, `~/.claude.json` | Claude Code data, such as transcripts |

Both programs run as the logged-in user without `sudo`. The helper listens on no network port (Claude Code and programs it starts can); its socket `rpc.sock` has mode 600 in a mode 700 folder. Processes can keep running after Desktop disconnects; without a connection for 30 days the helper stops and ends every Claude Code process. They can end sooner at logout (`KillUserProcesses=yes`; exempt with `KillExcludeUsers`), at a limit you set, when the user archives a session, or when the machine is removed from `sshHostAllowlist` (v3.6556.0 or later, which can take half an hour or more). To remove the programs for one user: quit Desktop, `pgrep -fl "$HOME/.claude/remote/"`, `kill` the Claude Code processes first, then the `server` processes, check for leftover background programs with `ps -u "$(id -un)" -f`, then delete `~/.claude/remote/`.

### Sign-in length and offboarding

- With a Claude account, Desktop can sign Claude Code in on a remote machine for up to 30 days, or your organization's session length if shorter; an SSH session can also run on the Code tab's own sign-in (up to 30 days regardless). You can't list who has the longer sign-in, and no setting turns off only the remote sign-in.
- The credential is held on the remote machine: whoever administers it or shares the login can read it. Give each person their own account.
- Shorten new sign-ins with **Shortened session length** (**Organization settings > Organization and access > Security**). To end existing ones, use **Sign out everywhere** on **Organization settings > Members**, remove the member, or remove them through SCIM; removal normally takes effect within a few minutes.

### Forwarding and auditing

- Desktop leaves `ForwardAgent`, `ForwardX11`, `LocalForward`, `RemoteForward`, `DynamicForward`, `Tunnel`, and `GSSAPIDelegateCredentials` off (also in the terminal and `!` commands from v4.16336.0). Exceptions can follow the user's SSH config: a jump host (`GSSAPIDelegateCredentials`), a `ProxyCommand` that runs `ssh`, and shared `ControlMaster` connections.
- Logins appear in the remote SSH server's log like terminal logins. A machine that refuses the key while a task runs collects failed logins; Desktop's port tests show as connections closed before login.
- Audit file access on the remote machine itself (for example `auditd`): the SFTP log misses files that don't go through the SFTP service, which also bypasses `Subsystem sftp` options such as `-R`.
- Windows remote machines: use Microsoft's OpenSSH Server (`cmd.exe`, Windows PowerShell 5.1, or Git Bash). Commands run unsandboxed; tasks survive disconnection with OpenSSH Server 9.5 or servers that let programs outlive the connection; check for leftover processes, since the helper doesn't stop on its own.

### Refuse sessions that don't load server-managed settings

On each remote machine, set `forceRemoteSettingsRefresh: true` (refuses when settings can't be fetched; configure a proxy first) and `allowedProviders: ["anthropic"]` (other providers don't fetch your settings). These also apply to terminal use on that machine, and credentials that don't fetch your settings can still start sessions.

### Enforce hooks on the remote machine

- Claude Code in an SSH session reads the remote machine's managed settings. By default the highest-ranked managed source with a policy key wins and others are ignored; `managedSourcesBehavior: "merge"` in the highest source applies all. If the machine had no managed settings, also set `parentSettingsBehavior: "merge"` so limits from Desktop's own policies keep applying.
- `allowManagedHooksOnly: true` runs only your organization's hooks.
- A plugin's blocking hook should be defined in the remote machine's managed settings, because Desktop omits some plugins' hooks: copy the scripts to an administrator-writable-only folder, use full paths for programs, move secrets to a file, replace `CLAUDE_PLUGIN_ROOT` / option variables / `CLAUDE_PLUGIN_DATA`, don't deliver it through server-managed settings, and test it (add `"onFailure": "block"` to block when the hook fails). It is not tamper-proof: it runs under the user's own login.

Example for a Linux machine that had no managed settings before:

```json
{
  "parentSettingsBehavior": "merge",
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          {
            "type": "command",
            "command": "/opt/claude-hooks/scripts/guard.sh"
          }
        ]
      }
    ]
  }
}
```

### Let users create a machine from a command

With an `sshHostCommands` entry, users see **Create <name>** under **SSH** or **Other machines**; Desktop runs the command on their computer, saves a connection to the printed host, and connects. It doesn't appear while local sessions are off.

```json
{
  "sshHostCommands": [
    {
      "id": "devbox",
      "name": "Dev box",
      "command": "acme-dev create",
      "startDirectory": "~/project"
    }
  ]
}
```

- On macOS and Linux `command` can be a name on the login shell's exported `PATH` or an absolute path; on Windows it must be the absolute path of an `.exe`, `.cmd`, or `.bat`. Put pipes and variables in a script. A path with spaces goes in single quotes (quoting requires v4.16336.0 or later). No terminal or input; 10-minute limit.
- The command must print only the host (`host` / `user@host`, or one JSON object with required `sshHost`, optional numeric `sshPort` and `startDirectory`) and exit 0.
- Desktop doesn't stop or delete machines, which can keep costing money. Keep host key checking on for created hosts: with `StrictHostKeyChecking` `no` or `accept-new` and no record, a reused host name can connect to a different machine without warning, and Desktop can reconnect with nobody present. Before deleting a machine, have users archive its sessions, replace or remove the entry, delete remaining connections, and restart Desktop.
- When deploying: `sshHostAllowlist` must match every hostname (`ssh -G <host>`; before v18.35363.0 also the printed host without `user@`); `strictPluginOnlyCustomization: ["hooks"]` allows only your entries; `disableAllHooks` turns them off.

## Notes

- Set the same `sshHostAllowlist` on each computer, not only in server-managed settings, or Desktop can allow any host while it lacks your organization's settings.
- The allowlist governs which hosts Desktop connects to, not network egress: the CLI and IDE extensions don't read it, Bash `ssh` commands aren't restricted, and an allowed name permits whatever its `ProxyCommand` connects to.
- Source: https://code.claude.com/docs/en/desktop-ssh-admin.md (fetched 2026-12-23)
- Source: https://code.claude.com/docs/en/settings-reference.md#sshhostallowlist (fetched 2026-12-23)
- Source: https://code.claude.com/docs/en/settings-reference.md#sshhostcommands (fetched 2026-12-23)

### SSH links

`claude://code/new` links open Desktop's new-session page on an SSH host (Claude Desktop v2.110.0 or later). `ssh_host` is required; `ssh_port` (1-65535), `ssh_folder` (starts with `/` or `~/`, or `~`), and `q` (URL-encoded prompt) are optional.

```text
claude://code/new?ssh_host=build.example.com&ssh_port=2222&ssh_folder=/srv/payments&q=Investigate%20the%20failed%20deploy
```

Desktop asks for confirmation before selecting the connection and doesn't send the prompt; a leading `!` or `@` mention is plain text, but a leading `/` can still be a command if the user sends it. A link doesn't bypass `sshHostAllowlist`. Tell users to check the host, folder, prompt, and environment before confirming and sending.

## Related

- [SSH sessions in Claude Desktop](./desktop-ssh.md)
- [Troubleshoot SSH sessions](./desktop-ssh-troubleshooting.md)
- [Desktop application](./desktop.md)
