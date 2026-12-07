---
source: https://docs.grok.com/build/agents-window/cloud-agent/self-hosted/worker-reference
---

# Worker command reference

`cursor-agent worker` runs Cloud Agent tool calls on a machine you control; it opens one outbound connection to Grok Build's cloud and executes tool calls locally. The installer creates two names for the same program, `cursor-agent` and `agent`.

## Signature / Usage

Install `cursor-agent`.

Adapted (not in the official docs): the official one-liners pipe remote scripts into a shell; split into download, inspect, run.

```bash
curl -fsS -o cursor-install.sh https://cursor.com/install
less cursor-install.sh
bash cursor-install.sh
```

Adapted (not in the official docs): the official PowerShell one-liner pipes a remote script into `iex`; split into download, inspect, run.

```powershell
irm 'https://cursor.com/install?win32=true' -OutFile cursor-install.ps1
Get-Content cursor-install.ps1
./cursor-install.ps1
```

Check the install and sign in:

```bash
cursor-agent --version
```

```bash
cursor-agent login     # opens a browser
cursor-agent status    # the account this machine signs in as
cursor-agent logout    # clears the stored credential
```

Headless authentication:

```bash
export CURSOR_API_KEY=your_api_key_here
cursor-agent worker start
```

Check a worker before you rely on it:

```bash
cursor-agent worker debug --json
```

## Options / Props

Subcommands:

| Subcommand | Description | Usage |
| :--- | :--- | :--- |
| `start` | Run a worker in this terminal until Ctrl+C | `cursor-agent worker start` |
| `debug` | Check what `start` would register, without starting a worker | `cursor-agent worker debug` |
| `controller` | Claim pending pool requests and run a hook for each, or keep warm workers | `cursor-agent worker controller --spawn <path>` |

Identity and workspace:

| Option | Description |
| :--- | :--- |
| `--name <name>` | Display name for the worker. Defaults to the hostname. |
| `--worker-dir <path>` | Workspace root offered to Cloud Agents. Repeatable; the first one is the worker's identity and defaults to the current directory. |
| `--data-dir <path>` | Directory for logs, artifacts, and recordings. Defaults to `/opt/cursor` when writable, otherwise `~/.local/share/cursor-agent`. |

Credentials:

| Option | Description |
| :--- | :--- |
| `--api-key <key>` | API key the worker registers with. Prefer `CURSOR_API_KEY`. |
| `--auth-token-file <path>` | File holding the worker's auth token, for operator-managed Secret mounts. |

Pools and routing:

| Option | Description |
| :--- | :--- |
| `--pool [name]` | Join a team Self-Hosted Pool instead of registering a personal worker. One Cloud Agent claims the worker at a time, and the name defaults to `default`. |
| `--single-use` | Legacy alias for `--pool`. |
| `--pool-name <name>` | Deprecated alias for `--pool <name>`; needs `--pool` or `--single-use`. |
| `--label <key=value>` | Routing label. Repeatable, and cannot be combined with `--labels-file`. |
| `--labels-file <path>` | JSON or TOML file of worker labels. |
| `--idle-release-timeout <seconds>` | Seconds the worker stays connected after it goes idle before it is released. `0` turns this off. Defaults to `3600`. Every release exits the worker with code 0, so run it under a supervisor. |
| `--mint-scm-token` | Receive short-lived source control tokens during a claimed run. Needs `--pool`, and a team admin must turn on SCM token minting. `--mint-github-token` is a legacy alias. |
| `--sync-dashboard-secrets` | Receive the team's dashboard secrets as environment variables during a claimed run. Needs `--pool` and an admin opt-in. |
| `--clone-git-repos` | Check out the claimed run's repositories in the worker's workspace, reusing a clean checkout of the same repository. Any-repo pool workers only. |
| `--on-session-start <command>` | Command run on this host once a pool claim lands. `hooks.json` remains the primary configuration. |
| `--on-session-end <command>` | Command run before a pool claim is torn down. |

MCP servers:

| Option | Description |
| :--- | :--- |
| `--mcp-tool-timeout <server[/tool]=seconds>` | How long a tool call to a stdio MCP server may take. Repeatable; `server/tool` wins over `server`, and `0` fails each call without waiting. |

Identity tokens and health:

| Option | Description |
| :--- | :--- |
| `--identity-socket` | Give each Cloud Agent its own OIDC identity socket, at `CURSOR_AGENT_SOCKET`. Off by default. |
| `--management-addr <address>` | Serve worker health over HTTP for Kubernetes probes and scraping: `GET /healthz`, `GET /readyz`, and `GET /metrics`, for example on `:8080`. |
| `--wait [seconds]` | Wait for another worker using the same data directory to stop, then start. Without seconds, waits as long as it takes. |
| `--verbose` | Verbose startup logs, including debug output. Goes after `start`. |
| `--debug` | Print the `debug` report before the worker starts. |

Subcommand options:

| Subcommand | Option | Description |
| :--- | :--- | :--- |
| `debug` | `--json` | Emit the debug report as JSON. |
| `controller` | `--pool <name>` | Pool to watch. Repeatable. |
| `controller` | `--spawn <path>` | Hook run once per claimed request, or per missing warm worker. It must exit 0 within 60 seconds, so start the worker in the background; a hook that fails or runs longer is killed and the claim goes back to the queue. |
| `controller` | `--all-pools` | Watch every pool on the team, without registering any. Cannot be combined with `--pool`. |
| `controller` | `--repository <url>` | Only take requests for this repository. Required for repository-scoped keys. |
| `controller` | `--session-token` | Give the hook a token that serves only its claim, as `CURSOR_AUTH_TOKEN`, in place of the API key. Write it to a file and start the worker with `--auth-token-file`. |
| `controller` | `--warm-idle <count>` | Keep this many idle workers connected in each `--pool` without claiming, and let the server assign queued requests to them. At most 100; run one warm controller per pool. |
| `controller` | `--identity-audience <aud>` | Give the hook a short-lived identity token for each claim, bound to this audience, so it can verify the user before provisioning. |

Environment variables:

| Variable | Effect |
| :--- | :--- |
| `CURSOR_API_KEY` | API key used for authentication, instead of `--api-key`. |
| `CURSOR_WORKER_NAME` | Worker display name, instead of `--name`. |
| `CURSOR_WORKER_LABELS_FILE` | Labels file path, instead of `--labels-file`. |
| `CURSOR_WORKER_IDLE_RELEASE_TIMEOUT` | Idle release timeout, instead of `--idle-release-timeout`. |
| `CURSOR_WORKER_POOL_NAME` | Pool name, instead of `--pool-name`. |
| `CURSOR_DATA_DIR` | Data directory, instead of `--data-dir`. |
| `NO_OPEN_BROWSER` | Set to `1` so `cursor-agent login` prints the URL rather than opening a browser. |
| `HTTPS_PROXY`, `https_proxy` | Proxy for the worker's outbound connection. |

## Notes

- Source: https://docs.grok.com/build/agents-window/cloud-agent/self-hosted/worker-reference (retrieved 2026-12-07)
- The installer puts `cursor-agent` and `agent` in `~/.local/bin` on macOS and Linux, and `cursor-agent.exe` and `agent.exe` in its install directory on Windows; it downloads from `downloads.cursor.com`. A Windows worker also needs Git for Windows, including Git Bash.
- On a headless machine set `NO_OPEN_BROWSER=1` to print the login URL, or use an API key. `--api-key` on the command line is readable by other local users from the process list. A pool worker cannot use a personal login; pools authenticate with a team service account key.
- There is no `status` or `stop` subcommand for the worker; stop it by signaling the `cursor-agent worker start` process (Ctrl+C, `SIGTERM`, or your process manager's stop). Worker options go before or after `start`.
- The `CURSOR_` prefix on environment variables is kept because `cursor-agent` reads them on disk and in CI today.
- Moving from `agent worker`: `agent` and `cursor-agent` are two names for the same program and take the same flags. A machine moved to the Grok Build TUI with `cursor-agent update --channel grok` points `agent`, `cursor-agent`, and `grok` at the new build; to move back run `cursor-agent update --channel cursor`. Don't swap in `grok worker`: some builds hand it to this same worker, others run a separate worker that signs in differently, renames `--mint-scm-token` to `--mint-github-token`, has no `--computer-use`, `--display`, `--share-desktop`, or `--verbose`, and doesn't read `CURSOR_DATA_DIR`.
- Run `cursor-agent worker debug` whenever a worker registers but never receives a run. It reports the account, privacy mode, each registration's labels, and the workers that session can already see.
- Adapted from the official docs: the piped one-line installers (`curl ... | bash` / `curl ... | sh` / `irm ... | iex`) are split into download, inspect, run so the script can be reviewed before it executes.

## Related

- [self-hosted-pool.md](./self-hosted-pool.md)
- [self-hosted-my-machines.md](./self-hosted-my-machines.md)
- [identity-oidc.md](./identity-oidc.md)
