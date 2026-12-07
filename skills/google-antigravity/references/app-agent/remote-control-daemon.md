---
source: https://antigravity.google/docs/remote-control
---

# Remote Control headless daemon

Register an always-on headless CLI instance that starts automatically in the background and stays connected whenever your machine is powered on.

## Signature / Usage

```bash
agy remote-control start
```

Manage the daemon:

```text
agy remote-control start     Register and start the daemon
agy remote-control status    Show the daemon's status and instance name
agy remote-control stop      Stop the daemon and unregister it
```

Name the machine:

```bash
agy remote-control start --name "my-workstation"
```

## Options / Props

How the daemon runs:

| Behavior | Linux | macOS | Windows |
| --- | --- | --- | --- |
| Starts | At boot, nobody needs to log in | When you log in | At boot (Administrator install); at login otherwise |
| Keeps running after you sign out | Yes | No, back at next login. | Yes, with a boot install |
| Comes back by itself after a crash | Yes | Yes | Yes, up to three restart attempts, then at the next boot or by running `agy remote-control start` again |

Daemon logs:

| OS | Location |
| --- | --- |
| Linux | `journalctl --user -u antigravity-cli-daemon -n 50` |
| macOS | `~/Library/Logs/antigravity-cli-daemon.log` |
| Windows | The newest `cli-*.log` under `%USERPROFILE%\.gemini\antigravity-cli\log` |

## Notes

- Available on: Antigravity CLI.
- The daemon registers as an OS service (a systemd user service on Linux, a LaunchAgent on macOS, or a Scheduled Task on Windows) and starts immediately without requiring an open terminal window. Run `agy remote-control status` to view this machine's instance name, then select it from the Antigravity Remote Control Dashboard.
- Sign-in: the daemon uses the credentials you used to sign in to the CLI. This sign-in is separate from the Antigravity editor on the same machine.
- Naming: re-running `start --name` with a new value renames the machine. If you never set a name, the daemon generates a friendly one (such as `my-machine-distant-plume`) on its first start. To rename by editing the settings file instead, open `~/.gemini/config/config.json` on Linux or macOS or `%USERPROFILE%\.gemini\config\config.json` on Windows, change the value of `cliRemoteControlHostname`, save, and run `agy remote-control start` again to restart the daemon; edits do nothing while it's running.
- The file has two similar-looking names: `cliRemoteControlHostname` is this service; `remoteControlHostname` is the Antigravity editor on the same machine (editable in the App under **Settings** > **App**).
- Windows: registering the daemon to start at boot requires an Administrator prompt (PowerShell and Command Prompt both work). From a normal prompt, `start` still works, but if your machine gets logged out or restarted, the daemon resumes only after you log back in. `status` and `stop` work from a normal prompt.
- Troubleshooting: if the machine doesn't show up in the dashboard, run `agy remote-control status`; if it reports sign-in problems, run `agy`, sign in, and run `agy remote-control start` again. The name is read when the daemon starts, so run `agy remote-control start` again after a rename. A Windows daemon that only starts at login means `start` was run from a non-Administrator prompt; re-run it from an elevated prompt. If the connection keeps dropping, an old script-installed daemon may still be registered; run `agy remote-control start` again and it removes the old service automatically. Two similar dashboard entries are the editor and this daemon, separate on purpose.
- Source: https://antigravity.google/docs/remote-control (retrieved 2026-12-07)

## Related

- [remote-control.md](./remote-control.md)
- [remote-agents.md](./remote-agents.md)
