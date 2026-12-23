# Security

Hermes Agent implements a defense-in-depth architecture across five distinct security boundaries, covering everything from user authorization through container isolation to prompt injection prevention.

## 7-Layer Defense Model

| Layer | Boundary | Purpose |
|-------|----------|---------|
| 1 | **User Authorization** | Controls who can interact via allowlists and DM pairing |
| 2 | **Dangerous Command Approval** | Human-in-the-loop gate for destructive operations |
| 3 | **Container Isolation** | Docker/Modal (and the Singularity plugin) sandboxing with hardened settings |
| 4 | **MCP Credential Filtering** | Environment variable isolation for MCP subprocesses |
| 5 | **Context File Scanning** | Prompt injection detection in project files |
| 6 | **Cross-Session Isolation** | Session data separation and path traversal hardening |
| 7 | **Input Sanitization** | Terminal tool working directory validation |

---

## Dangerous Command Approval

### Approval Modes

Configured via `approvals.mode` in `~/.hermes/config.yaml`:

| Mode | Behavior |
|------|----------|
| `manual` (default) | Always prompts the user for approval on dangerous commands |
| `smart` | Uses auxiliary LLM to assess risk; auto-approves low-risk, auto-denies dangerous, escalates uncertain |
| `off` | Disables all approval checks; equivalent to `--yolo` flag. Also lets write calls on `trust: untrusted` MCP servers run without the trust prompt; an MCP server's declared spend limit still asks |

```yaml
approvals:
  mode: manual    # manual | smart | off
  timeout: 300    # seconds to wait for user response (default: 300 in v0.22.2 docs, fail-closed on timeout)
  deny: []        # glob patterns blocked unconditionally, before --yolo / mode: off
  discord_prompt_timeout: 300   # seconds Discord interactive buttons stay clickable; minimum 30
  approvers: ["*"]              # who may answer a pending approval from a messaging chat
```

An expired prompt cannot be reopened and a timeout is not counted as a denial; send a new message to make the agent raise a fresh approval card.

### User-Defined Deny Rules (`approvals.deny`)

`approvals.deny` is a list of fnmatch globs (`*`, `?`, `[...]`, case-insensitive) matched against the whole command text and individual executable-command candidates; matches block the command unconditionally, before `--yolo`, `/yolo`, and `approvals.mode: off`, on all terminal backends including isolated containers. Always quote patterns in YAML (a bare leading `*` is an alias). Changes take effect immediately. Deny rules are a shell-command policy, not an OS sandbox: they do not resolve variables, aliases, functions, or renamed binaries. A `config.yaml` that cannot be read or parsed keeps its rules through the last-known-good copy; when there is none and the file might declare a `deny` key, or cannot be read at all, every terminal command is blocked until the file is fixed (`hermes config check`). A file that isn't UTF-8 text (for example UTF-16 written by Windows PowerShell 5.1's `>`) counts as unreadable; a broken file that never mentions `deny` keeps working as before.

```yaml
approvals:
  deny:
    - "git push --force*"
    - "*curl*|*sh*"
```

### YOLO Mode

Bypasses all dangerous command approval prompts for the session.

| Activation | Method |
|-----------|--------|
| CLI flag | `hermes --yolo` or `hermes chat --yolo` |
| Slash command | `/yolo` during a session (toggles on/off) |
| Environment variable | `HERMES_YOLO_MODE=1` |

Use only in fully trusted environments.

YOLO and `approvals.mode: off` also skip the `trust: untrusted` MCP prompt (any tool on an untrusted server, including a `readOnlyHint: true` one, runs without asking). `/yolo` covers only the chat it was typed in (v1.0.0: on a messaging platform it takes a gateway admin and a chat only you are in, and is refused in a shared chat or thread); `--yolo` and `HERMES_YOLO_MODE` cover the sessions of the Hermes process they were given to; `approvals.mode: off` covers every chat and cron job of that profile. They do not skip: an MCP server's declared `spend_limit` (still asks; refused where nobody can answer, e.g. a cron job or `hermes chat -q`); questions from an MCP server (elicitation); payment-card fill prompts from the credential vault; and MCP event subscriptions.

**Note:** Even with YOLO mode enabled, a hardline blocklist remains always active. Catastrophic operations (e.g., `rm -rf /`, `rm -rf --no-preserve-root /`, the bash fork bomb, `mkfs.*` on a mounted root device, `dd if=/dev/zero of=/dev/sd*`, piping untrusted URLs to `sh` at the rootfs top level) are blocked unconditionally, before the approval layer sees them, regardless of `--yolo`, `approvals.mode: off`, headless cron `approve` mode, or "allow always". The floor also fails closed on a command whose shell quoting cannot be parsed (`malformed executable payload`).

Where the dangerous-command checks are active (not in the isolated container backends, where only deny rules apply), a command that may expand a variable as a prompt string (any `${name@P}`, quoted, commented or not) or that contains the text `PS4` anywhere (expanded as a prompt string for each `set -x` trace line; a name glued to an option such as `printf -vPS4` still sets it) is handled like a command too complex to scan fully; both are also looked for after `$'...'` escapes are decoded. Only a person may approve such a command, once (smart approval does not decide it), and YOLO, `approvals.mode: off` and unattended approve modes refuse it. Because quoting cannot be judged reliably here, a literal `@P}` or `PS4` in a quoted argument (a `grep` pattern, an `echo` text) gets the same prompt. The other `${name@...}` transforms (`@Q`, `@E`, `@A`, `@U` and so on) do not perform prompt expansion and are unaffected.

### Dangerous Patterns

The following patterns trigger the approval flow:

| Pattern | Description |
|---------|-------------|
| `rm -r` / `rm --recursive` | Recursive delete |
| `rm ... /` | Delete in root path |
| `chmod 777/666` / `o+w` / `a+w` | World/other-writable permissions |
| `chmod --recursive` with unsafe perms | Recursive world/other-writable |
| `chown -R root` / `chown --recursive root` | Recursive chown to root |
| `mkfs` | Format filesystem |
| `dd if=` | Disk copy |
| `> /dev/sd` | Write to block device |
| `DROP TABLE/DATABASE` | SQL DROP |
| `DELETE FROM` (without WHERE) | SQL DELETE without WHERE clause |
| `TRUNCATE TABLE` | SQL TRUNCATE |
| `> /etc/` | Overwrite system config |
| `systemctl stop/disable/mask` | Stop/disable system services |
| `kill -9 -1` | Kill all processes |
| `pkill -9` | Force kill processes |
| Fork bomb patterns | Fork bombs |
| `bash -c` / `sh -c` / `zsh -c` / `ksh -c` | Shell command via `-c` flag |
| `python -e` / `perl -e` / `ruby -e` / `node -c` | Script via `-e`/`-c` flag |
| `curl ... \| sh` / `wget ... \| sh` | Pipe remote content to shell |
| `bash <(curl ...)` / `sh <(wget ...)` | Execute remote script via process substitution |
| `tee` to `/etc/`, `~/.ssh/`, `~/.hermes/.env` | Overwrite sensitive files via tee |
| `>` / `>>` to `/etc/`, `~/.ssh/`, `~/.hermes/.env` | Overwrite sensitive files via redirection |
| `xargs rm` | xargs with rm |
| `find -exec rm` / `find -delete` | Find with destructive actions |
| `cp`/`mv`/`install` to `/etc/` | Copy/move into system config dir |
| `sed -i` / `sed --in-place` on `/etc/` | In-place edit of system config |
| `pkill`/`killall` hermes/gateway | Self-termination prevention |
| `gateway run` with `&`/`disown`/`nohup`/`setsid` | Starting gateway outside service manager |

**Note:** When running in `docker`, `modal`, `daytona`, or `vercel_sandbox` backends (or a container plugin backend such as `singularity` or `sprites`), dangerous command checks are skipped — the container itself provides the security boundary. On Docker Desktop and OrbStack a networked container can still reach services on the host's loopback address; set `terminal.docker_network: false` to cut it off.

#### `execute_code` scripts

A script run by `execute_code` can call `subprocess`, `os` or `shutil` directly, bypassing the patterns above. Messaging, API and other gateway sessions therefore ask once for the whole script before it starts; a denied or unanswered script never runs. `cron_mode`, `single_query_mode` and `unattended_mode` decide the script at once; YOLO and `mode: off` skip the prompt. Local sessions (classic CLI, TUI, Desktop, ACP editor) under `manual` / `smart` get no whole-script approval for a turn the session's viewer typed while a viewer who can answer approvals is attached: only the script's `terminal()` calls ask. Whole-script approval is kept for turns nobody typed (plugin `inject_message`, delegation completions, background-process and watch-pattern notices, `/loop` ticks, heartbeats, hosted-room tasks), `delegate_task` children and `/bg` / `/btw` side tasks, and a viewer's turn with no approving viewer attached.

### Approval Flow (CLI)

```
Warning  DANGEROUS COMMAND: recursive delete
  rm -rf /tmp/old-project
  [o]nce  |  [s]ession  |  [a]lways  |  [d]eny
  Choice [o/s/a/D]:
```

| Choice | Effect |
|--------|--------|
| `once` | Allow single execution |
| `session` | Allow pattern for remainder of session |
| `always` | Add to permanent allowlist in config |
| `deny` (default) | Block command |

### Approval Flow (Gateway / Messaging)

Dangerous command details are sent to chat. Respond with:
- **Approve:** `yes`, `y`, `approve`, `ok`, `go`
- **Deny:** `no`, `n`, `deny`, `cancel`

`HERMES_EXEC_ASK=1` is set automatically when running via the gateway.

A messaging approval never asks you to approve a command you cannot read in full: when the command is too long for the card, Hermes first sends the whole command as its own message(s) and the card says the preview was shortened. If the full command cannot be shown (the send fails, or the command contains a triple-backtick fence), the card offers Deny only. On platforms that cut long messages instead of splitting them (ntfy, DingTalk, Photon, LINE), the plain-text prompt puts the answer instructions before the command and offers only `/deny` when it would still be cut.

#### Who can answer an approval in a shared chat (`approvals.approvers`)

Default `["*"]`: any admitted member answers (v1.0.0: when slash admin gating `allow_admin_from` / `group_allow_admin_from` is set for the chat's scope, only the scope's admins and members whose `user_allowed_commands` lists `approve` / `deny` can answer; see Changes in v1.0.0). With `approvers` narrowed (`[]` or a list of platform user ids), only the user whose message started the turn, the listed ids (each platform's own id form, e.g. Slack `U…`, Telegram numeric id, Matrix `@user:server`) and the platform admins of that chat (`allow_admin_from` in a DM, `group_allow_admin_from` in a group) can approve or deny. Identical commands raised by two different requesters get one prompt each; a turn merged from two members' messages goes to the listed approvers and admins only. Anyone else gets "Only <name> can answer this approval." and the command stays pending (private reply where the platform supports it: Slack ephemeral, Discord ephemeral, Telegram callback alert, Feishu toast, Teams card response; Matrix, WhatsApp and the relay post it in the chat). Read when the approval is raised, so each multiplexed profile's own `config.yaml` decides; host surfaces (CLI, TUI, Desktop, API server) are unaffected. Matrix keeps its stricter `MATRIX_APPROVAL_REQUIRE_SENDER` (default on); QQBot accepts clicks only from the session's own user.

### Permanent Allowlist

Commands approved with `always` are saved to `~/.hermes/config.yaml`:

```yaml
command_allowlist:
  - rm
  - systemctl
```

Edit via `hermes config edit`.

---

## User Authorization (Gateway)

### Authorization Check Order

`_is_user_authorized()` evaluates in this sequence:

1. Per-platform allow-all flag (e.g., `DISCORD_ALLOW_ALL_USERS=true`)
2. DM pairing approved list
3. Platform-specific allowlists (e.g., `TELEGRAM_ALLOWED_USERS`)
4. Global allowlist (`GATEWAY_ALLOWED_USERS`)
5. Global allow-all (`GATEWAY_ALLOW_ALL_USERS=true`)
6. Default: **deny**

### Platform Allowlists

Set in `~/.hermes/.env`:

```bash
TELEGRAM_ALLOWED_USERS=123456789,987654321
DISCORD_ALLOWED_USERS=111222333444555666
WHATSAPP_ALLOWED_USERS=15551234567
SLACK_ALLOWED_USERS=U01ABC123
GATEWAY_ALLOWED_USERS=123456789

# Allow-all flags (use with caution)
DISCORD_ALLOW_ALL_USERS=true
GATEWAY_ALLOW_ALL_USERS=true
```

If no allowlists are configured and `GATEWAY_ALLOW_ALL_USERS` is unset, all users are denied. The gateway logs a warning at startup.

### DM Pairing System

Code-based authorization for unknown users without requiring user IDs upfront.

**Flow:**
1. Unknown user sends a DM to the bot
2. Bot replies with an 8-character pairing code
3. Bot owner runs `hermes pairing approve <platform> <code>`
4. User is permanently approved for that platform

**Configuration** (`~/.hermes/config.yaml`):

```yaml
unauthorized_dm_behavior: pair  # pair | ignore

# Override per platform
whatsapp:
  unauthorized_dm_behavior: ignore
```

**Security Properties:**

| Feature | Details |
|---------|---------|
| Code format | 8 chars from a 32-char unambiguous alphabet (excludes `0`, `O`, `1`, `I`) |
| Randomness | Cryptographic (`secrets.choice()`) |
| Code TTL | 1-hour expiry |
| Rate limiting | 1 request per user per 10 minutes |
| Pending limit | Max 3 pending codes per platform |
| Lockout | 5 failed approval attempts → 1-hour lockout |
| File security | `chmod 0600` on all pairing data files |
| Logging | Codes are never logged to stdout |

**CLI Commands:**

```bash
hermes pairing list                          # List pending and approved users
hermes pairing approve telegram ABC12DEF     # Approve a pending code
hermes pairing revoke telegram 123456789     # Revoke an approved user
hermes pairing clear-pending                 # Clear all pending requests
```

**Storage** in `~/.hermes/pairing/`:
- `{platform}-pending.json` — pending pairing requests
- `{platform}-approved.json` — approved users
- `_rate_limits.json` — rate limit and lockout tracking

---

## Container Isolation

### Docker Security Hardening

Every container is launched with the following security arguments (from `terminal_backends/docker.py`):

```python
_SECURITY_ARGS = [
    "--cap-drop", "ALL",                               # Drop ALL Linux capabilities
    "--security-opt", "no-new-privileges",             # Block privilege escalation
    "--pids-limit", "256",                             # Limit process count
    "--tmpfs", "/tmp:rw,nosuid,size=512m",             # Size-limited /tmp
    "--tmpfs", "/var/tmp:rw,noexec,nosuid,size=256m",  # No-exec /var/tmp
    "--tmpfs", "/run:rw,noexec,nosuid,size=64m",       # No-exec /run
]
```

### Resource Configuration

```yaml
terminal:
  backend: docker
  docker_image: "nousresearch/hermes-sandbox:desktop"
  docker_forward_env: []   # Explicit allowlist only; default: nothing forwarded
  container_cpu: 1         # CPU cores
  container_memory: 5120   # MB (default: 5 GB)
  container_disk: 51200    # MB (default: 50 GB)
  container_persistent: true  # Persist filesystem across sessions
```

### Filesystem Persistence

| Mode | Behavior |
|------|----------|
| `container_persistent: true` | Bind-mounts `/workspace` and `/root` from `~/.hermes/sandboxes/docker/<task_id>/` |
| `container_persistent: false` | Uses tmpfs — all data lost on container cleanup |

---

## Terminal Backend Security Comparison

| Backend | Isolation | Dangerous Cmd Check | Best For |
|---------|-----------|---------------------|----------|
| `local` | None — runs on host | Yes | Development, trusted users |
| `ssh` | Remote machine | Yes | Running on a separate server |
| `docker` | Container | Skipped (container is boundary) | Production gateway |
| `singularity` (plugin) | Container | Skipped | HPC environments |
| `sprites` (plugin) | Cloud microVM | Skipped | Stateful cloud sandboxes |
| `modal` | Cloud sandbox | Skipped | Scalable cloud isolation |
| `daytona` | Cloud sandbox | Skipped | Persistent cloud workspaces |
| `vercel_sandbox` | Cloud microVM | Skipped | Cloud execution with snapshot persistence |

For production deployments, prefer `docker`, `modal`, or `daytona` to isolate agent commands from the host.

---

## Environment Variable & Credential Handling

### Passthrough Mechanisms

**1. Skill-scoped passthrough (automatic)**

Skills declaring `required_environment_variables` in `SKILL.md` frontmatter have those variables automatically registered and passed through if set:

```yaml
required_environment_variables:
  - name: TENOR_API_KEY
    prompt: Tenor API key
    help: Get a key from https://developers.google.com/tenor
```

**2. Config-based passthrough (manual)**

For variables not declared by skills:

```yaml
terminal:
  env_passthrough:
    - MY_CUSTOM_KEY
    - ANOTHER_TOKEN
```

### Credential File Passthrough

Declared in skill frontmatter:

```yaml
required_credential_files:
  - path: google_token.json
    description: Google OAuth2 token (created by setup script)
  - path: google_client_secret.json
    description: Google OAuth2 client credentials
```

Or manually in config:

```yaml
terminal:
  credential_files:
    - google_token.json
    - my_custom_oauth_token.json
```

Paths are relative to `~/.hermes/`; they are mounted at `/root/.hermes/` inside containers, **read-only**.

### Sandbox Filtering Behavior

| Sandbox | Default Filter | Passthrough Override |
|---------|----------------|----------------------|
| `execute_code` | Blocks vars containing `KEY`, `TOKEN`, `SECRET`, `PASSWORD`, `CREDENTIAL`, `PASSWD`, `AUTH`; allows safe-prefix vars | Passthrough bypasses both checks |
| `terminal` (local) | Blocks Hermes infrastructure vars (provider keys, gateway tokens) | Passthrough bypasses blocklist |
| `terminal` (Docker) | No host env vars by default | Passthrough + `docker_forward_env` via `-e` |
| `terminal` (Modal) | No host env/files by default | Credential files mounted; env passthrough via sync |
| MCP | Blocks everything except safe system vars + explicitly configured `env` | Not affected — use MCP `env` config |

### Notes

- Passthrough only affects explicitly declared variables; default security posture is unchanged
- Credential files are mounted read-only in Docker containers
- A skill's credential-file declaration is checked against a deny-list: Hermes refuses its own state (`config.yaml`, `state.db` and its sidecars, `SOUL.md`, `sessions/`, `memories/`, `logs/`, `skills/`, `cron/`, also under `profiles/<name>/`) and the master credential stores, by the declared name and by the file it resolves to, and reports a refused entry as a missing credential file. Other files under `HERMES_HOME` are not refused, so install only skills you trust. The `terminal.credential_files` list is operator config and is not limited this way.
- Hermes' own credentials (bot tokens, the Slack signing secret, dashboard sign-in credentials such as `HERMES_DASHBOARD_BASIC_AUTH_PASSWORD_HASH`, 1Password service-account, Connect and `op signin` session settings) are not inherited by commands the model runs (terminal, `execute_code`, MCP servers) or by credentialed CLIs, and are refused in `env_passthrough` too; Hermes' own 1Password lookups and a restart of a profile's own gateway keep the ones they use
- Skills Guard scans skill content for suspicious env access before installation
- Missing or unset variables are never registered and cannot leak

---

## MCP Security

### Safe Environment Variables for MCP Subprocesses

Only the following are passed from host to MCP stdio subprocesses:

```
PATH, HOME, USER, LANG, LC_ALL, TERM, SHELL, TMPDIR, XDG_*
```

All other variables (API keys, tokens, secrets) are stripped. Variables declared in the MCP server's `env` config are passed explicitly:

```yaml
mcp_servers:
  github:
    command: "npx"
    args: ["-y", "@modelcontextprotocol/server-github"]
    env:
      GITHUB_PERSONAL_ACCESS_TOKEN: "ghp_..."   # Only this variable is passed
```

### Credential Redaction

Error messages are sanitized before being returned to the LLM. The following patterns are replaced with `[REDACTED]`:

- GitHub PATs (`ghp_...`)
- OpenAI-style keys (`sk-...`)
- Bearer tokens
- `token=`, `key=`, `API_KEY=`, `password=`, `secret=` URL/query parameters

---

## Website Blocklist

Restrict which websites are accessible via web and browser tools:

```yaml
security:
  website_blocklist:
    enabled: true
    domains:
      - "*.internal.company.com"
      - "admin.example.com"
    shared_files:
      - "/etc/hermes/blocked-sites.txt"
```

Enforced on `web_extract`, browser navigation, `vision_analyze` and `video_analyze` URLs, and skills hub downloads. A `web_extract` redirect to a blocked host is caught after the provider has fetched it, so the page is withheld from the agent but the host still saw the request. `web_search` takes a query, not a URL, so it is not gated and its result list is not filtered. Kanban URL attachments, cron URL monitors and gateway media downloads apply only the private-address SSRF guard. Blocked URLs return an error explaining the domain is blocked by policy.

---

## SSRF Protection

All URL-capable tools validate URLs before fetching to prevent Server-Side Request Forgery. Blocked address ranges:

| Category | Ranges / Hosts |
|----------|---------------|
| Private networks (RFC 1918) | `10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16` |
| Loopback | `127.0.0.0/8`, `::1` |
| Link-local (incl. cloud metadata) | `169.254.0.0/16` (includes `169.254.169.254`) |
| CGNAT / shared address space (RFC 6598) | `100.64.0.0/10` (Tailscale, WireGuard) |
| Cloud metadata hostnames | `metadata.google.internal`, `metadata.goog` |
| Reserved, multicast, unspecified | (all) |

SSRF protection is always active and cannot be disabled by default. DNS failures are treated as blocked (fail-closed). Redirect chains are re-validated at each hop to prevent redirect-based bypasses.

To intentionally allow internal network access (e.g., self-hosted services), set `allow_private_urls: true` in configuration. Use only in controlled environments. With it on, web tools, the browser, vision URL fetches and gateway media downloads no longer reject RFC 1918 / loopback / link-local / CGNAT destinations, but cloud-metadata endpoints (`169.254.169.254`, `metadata.google.internal`, and the like) stay blocked. The host-substring guard (lookalike Unicode domains) stays on regardless.

What `allow_private_urls` covers when `false`: `web_extract` is refused before any backend is called (with it `true`, hosted extract backends still fetch from their own servers and cannot reach your LAN); `vision_analyze` URL fetches, image/video downloads and gateway media downloads are refused; `browser_exec` is refused (`Blocked: URL targets a private or internal address`) on a cloud provider with `browser.auto_local_for_private_urls: false`, on a `/browser connect` (CDP) endpoint, or with a Docker/SSH/Modal terminal backend; `browser_cdp` raw CDP calls on those same backends are refused while a private page is open or when an absolute `http(s)://` URL the call fetches is private (a scheme-relative `//host` URL is checked for cloud metadata only). It opens, by design: `browser_exec` on a cloud provider with `browser.auto_local_for_private_urls: true` (the default; opens in a local Chromium sidecar on the Hermes host), `browser_exec` on local Chromium with a local terminal backend, and `terminal` (no URL guard). Cloud-metadata endpoints are refused on every row except `terminal`, sidecar and local Chromium included; the check reads URL literals the agent writes, not URLs assembled at run time, and does not watch redirects, so also block the metadata service at the network (IMDSv2 hop limit 1, a firewall rule). To keep the agent's browser off private hosts while a cloud provider is configured, set `browser.auto_local_for_private_urls: false` (matters most on hosted installs).

---

## Content-Level Command Checks

The dangerous-command detector flags two content-level shapes a destructive-verb list misses, both going through the normal approval flow:

- A `curl` / `wget` request body that carries a secret (a secret-named variable such as `-d "k=$OPENAI_API_KEY"`, or a credential file such as `-F file=@.env`, `-T ~/.ssh/id_rsa`, `--post-file=/etc/passwd`, or a credential file piped into an uploading `curl`/`wget`). An `Authorization` header is ordinary API use and is not flagged.
- Invisible or bidirectional Unicode control characters (zero-width spaces, right-to-left overrides, isolates, and variation selectors that do not follow an emoji). Emoji joiner sequences, keycap emoji and an emoji's own presentation selector are not flagged.

Removed: earlier releases bundled the external tirith scanner here (`security.tirith_enabled`, `tirith_path`, `tirith_timeout`, `tirith_fail_open`). It was removed in v0.22.0; upgrading drops the `security.tirith_*` settings and enables nothing in its place.

---

## Supply-Chain Vulnerability Scanning

`hermes security audit` performs OSV.dev supply-chain vulnerability scanning across the venv, installed plugins, and MCP server dependencies.

```bash
hermes security audit [options]
```

| Flag | Description |
|------|-------------|
| `--json` | Machine-readable output |
| `--fail-on <severity>` | Exit non-zero at or above this severity |
| `--skip-venv` | Skip venv scanning |
| `--skip-plugins` | Skip plugin scanning |
| `--skip-mcp` | Skip MCP server scanning |

---

## Context File Injection Protection

Context files (`AGENTS.md`, `.cursorrules`, `SOUL.md`) are scanned for prompt injection before inclusion in the system prompt.

**Detected patterns:**
- Instructions to ignore/disregard prior instructions
- Hidden HTML comments with suspicious keywords
- Attempts to read secrets (`.env`, `credentials`, `.netrc`)
- Credential exfiltration via `curl`
- Invisible Unicode characters (zero-width spaces, bidirectional overrides)

Blocked files display a warning instead of their content:

```
[BLOCKED: AGENTS.md contained potential prompt injection (prompt_injection). Content not loaded.]
```

---

## File Write Safety

Before `write_file` or `patch` touches disk, Hermes checks the target against a denylist and an optional sandbox. Blocked writes return an error immediately; there is no approval prompt and no override from the chat UI.

- Always blocked (v1.0.0 also denies `/dev/`, `/proc/`, `/sys/` and the google-workspace skill's `google_token.json`, `google_client_secret.json`, `google_oauth_pending.json`; see Changes in v1.0.0): OS credential stores (`~/.ssh/`, `~/.aws/`, `~/.kube/`, `/etc/sudoers`, `~/.netrc`), Hermes secret stores under `HERMES_HOME` (`.env`, `.anthropic_oauth.json`, `vault/`, `browser-profile/`, `mcp-tokens/`, `pairing/`, Bitwarden and 1Password caches (`bws_cache.json`, `bws_cache.enc.json`, `op_cache.json`), the Photon sidecar token `photon-sidecar.json`), and Windows NT/device-namespace paths (`\??\...`, `\\.\...`; rejected for reads and writes). `auth.json`, `config.yaml`, `webhook_subscriptions.json` are read-denied but writable. Project-local `.env`, `.env.local`, `.env.production`, `.envrc` are read-denied anywhere but writable.
- `~/.ssh/config` is approval-gated (once/session/always), not hard-blocked; private keys and `authorized_keys` stay blocked. Non-interactive callers fail closed.
- `HERMES_WRITE_SAFE_ROOT` (optional; set to `/opt/data` in the official Docker image; multiple roots separated by `:` on Unix, `;` on Windows) restricts writes to listed prefixes. Do not set it casually: it blocks `~/.hermes/cron/jobs.json` and other Hermes state. Use `cronjob_manage`, `hermes cron`, or `/cron` instead of patching `jobs.json`.
- Defense-in-depth only: the `terminal` tool runs as the same OS user and can still overwrite denied paths. `display.file_mutation_verifier` (default on) appends a verifier footer; trust it over the assistant's summary.

## Environment Variable Passthrough

Skills declaring `required_environment_variables` are passed through automatically when set; other variables go in `terminal.env_passthrough`. Credential files go in `required_credential_files` or `terminal.credential_files` (relative to `~/.hermes/`, mounted read-only at `/root/.hermes/` in containers). Borrowed CLI logins (Codex CLI, Claude Code) can be disabled with `auth.adopt_external_logins: false`.

## MCP Credential Handling

Stdio MCP subprocesses receive only `PATH, HOME, USER, LANG, LC_ALL, TERM, SHELL, TMPDIR` plus `XDG_*` and variables in the server's `env`. Error messages returned to the LLM are redacted (`ghp_...`, `sk-...`, Bearer tokens, `token=` / `key=` / `API_KEY=` / `password=` / `secret=` parameters).

## TLS certificate trust

Hermes initializes the platform verifier through `truststore` (Windows certificate store, macOS system trust, Linux OpenSSL system paths), falling back to OpenSSL defaults on failure. For a corporate TLS proxy install its root through your OS trust procedure. Hermes no longer validates `HERMES_CA_BUNDLE` / `SSL_CERT_FILE` / `REQUESTS_CA_BUNDLE` / `CURL_CA_BUNDLE` at launch (no `SSLConfigurationError`; `HERMES_SKIP_SSL_GUARD` has no effect); `HERMES_CA_BUNDLE` is honoured only by the Nous Portal login flow. A custom provider can declare `ssl_ca_cert`; `ssl_verify: false` disables verification and is unsafe.

## Trusted-by-placement extension points

Gateway event hooks in `<profile home>/hooks/<name>/` (`HOOK.yaml` + `handler.py`) load at gateway startup with the gateway's own privileges; placing the directory is the opt-in (no `plugins.enabled` entry, no prompt; `HERMES_SAFE_MODE` does not skip it). Treat `~/.hermes/hooks/` like `config.yaml` and review handlers before placing them.

## Supply-chain advisory checking

A built-in advisory scanner flags Python packages in the active venv matching a curated catalog of known-compromised versions. Matches print a CLI banner warning, appear in `hermes doctor` with remediation, and are logged at gateway startup. Dismiss an advisory with `hermes doctor --ack <advisory-id>` (persisted in `config.security.acked_advisories`). Optional Python extras install lazily through PM (`pm.ensure_import("extra-name")`), subject to `security.allow_lazy_installs`.

## Production Deployment Best Practices

### Gateway Deployment Checklist

1. **Set explicit allowlists** — never use `GATEWAY_ALLOW_ALL_USERS=true`
2. **Use a container backend** — set `terminal.backend: docker`
3. **Restrict resource limits** — set appropriate CPU, memory, and disk limits
4. **Store secrets securely** — keep API keys in `~/.hermes/.env` with proper permissions (`chmod 600`)
5. **Enable DM pairing** — use pairing codes instead of hardcoding user IDs
6. **Review the command allowlist** — periodically audit `command_allowlist`
7. **Set `MESSAGING_CWD`** — prevent the agent from operating from sensitive directories
8. **Run as non-root** — never run the gateway as root
9. **Monitor logs** — check `~/.hermes/logs/` for unauthorized access attempts
10. **Keep updated** — run `hermes update` regularly for security patches

### Securing API Keys

```bash
chmod 600 ~/.hermes/.env
# Use separate keys per service
# Never commit .env files to version control
```

### Network Isolation

Run the gateway on a separate machine or VM, using the SSH backend:

```yaml
terminal:
  backend: ssh
  ssh_host: "agent-worker.local"
  ssh_user: "hermes"
  ssh_key: "~/.ssh/hermes_agent_key"
```

This keeps messaging connections separate from command execution.

## Notes

- Source: https://hermesagent.com/docs/user-guide/security (pinned to v1.0.3, retrieved 2026-12-13; some facts updated to v1.0.8 on 2026-12-23)

### Changes in v1.0.0

- Approval contexts stack: `cron_mode`, `single_query_mode` and `unattended_mode` set to `approve` do not override another applicable `deny` (any `deny` blocks). `unattended_mode` also covers turns Hermes starts itself (a Kanban wake, a background process or a delegation result); a cron job follows `cron_mode`, not `unattended_mode`, even on unattended platforms. Config comment: `unattended_mode: deny # deny | approve — what webhook/API sessions and turns Hermes starts itself do on a dangerous command`.
- `approvals.approvers_only` (default `false`): opt-in independent approval of dangerous commands: the requester is not automatically trusted, only explicitly listed ids or chat-scope admins may approve; deny stays available to admitted members. Use a finite `approvers` list (not `["*"]`). It does not apply to slash confirmations, clarify questions or host UI approvals. The slash command is `/reload mcp` (formerly `/reload-mcp`).
- With slash admin gating (`allow_admin_from` / `group_allow_admin_from`) set for the chat's scope, the default `approvers: ["*"]` no longer means "any admitted member": answering an approval is `/approve` or `/deny`, so only the scope's admins plus members whose `user_allowed_commands` lists `approve` (approve or deny) / `deny` (deny only) can answer, on every path. A narrowed `approvers` takes precedence over `user_allowed_commands`. The same rule covers slash-command confirmations (`/reload mcp`) and the clarify question (which only follows `approvers`). Picker cards (`/model`, `/reasoning`, `/fast`) and the `/update` Yes/No prompt always belong to the member who opened them (and the scope's admins). Discord relay interactions are checked more tightly. For a shared Matrix room where another bot can request commands:

```yaml
approvals:
  approvers: ["@operator:example.org"]
  approvers_only: true
```

- Smart mode: `osascript` that can destroy work the agent did not create (closing a document with `saving no`, quitting an app, deleting files, sending keystrokes, `do shell script`) or whose script is not visible on the command line never reaches the auxiliary LLM; it always prompts, and the answer covers that one command (detection is a command-line heuristic, not a boundary).
- On a messaging platform, turning YOLO on takes a gateway admin (`allow_admin_from` / `group_allow_admin_from`) and a chat only you are in (a DM or per-user group session); it is refused in a shared chat or thread. Turning it off has no admin or shared-chat check. `approvals.mode: off` covers every chat and cron job of that agent. An internal caller's pre-confirmed command (`terminal(force=True)`) skips the approval layer (prompt, smart approval, allowlist and the `cron_mode` / `single_query_mode` / `unattended_mode` deny) but not the floor: deny rules, the hardline blocklist and the `sudo -S` guard still apply.
- The hardline blocklist now also covers Windows analogues (`format C:`, `Format-Volume`, `Clear-Disk`, `rd /s /q C:\`, `Remove-Item -Recurse C:\`; `Restart-Computer` / `Stop-Computer`); it is kept in sync with `approval/detection/patterns.py::HARDLINE_PATTERNS` (formerly `tools/approval.py::UNRECOVERABLE_BLOCKLIST`), and dangerous-pattern prompts are defined in `approval/gate.py`. `approvals.deny` matching also reads a quoted command or option word made only of plain characters as the shell passes it (`git push '--force'`, `git reset --'hard'`, `rm "-rf" build`).
- New dangerous patterns: `docker`/`podman` `rm`, `container rm/remove`, `volume rm/remove/prune`, `container/system prune`, `podman system reset`, `docker compose rm` (image / network removal stays ungated); `osascript` / `osacompile` scripts that close, quit, save, delete, move, write, send keystrokes or run `do shell script`, or whose script comes from a file, pipe, expansion or carrier.
- Remote repository writes with nobody present: a turn Hermes started by itself (cron, unattended platform session, or a turn a Kanban wake, background process or delegation result started) whose `cron_mode`/`unattended_mode` is `deny` refuses `gh pr merge`, `gh release create` / `delete` / `edit`, `gh api` writes (POST/PUT/PATCH/DELETE, field flags on a REST endpoint, GraphQL mutations) and `git push` to `main` / `master` (also `--all` / `--mirror`). A `hermes chat -q` launched by a Hermes turn and every Kanban worker count as that turn's request, not yours; pushes to other branches still run. To allow one, add its rule key (shown in the refusal) to `command_allowlist` or set the context's mode to `approve`.
- Allowlist suggestions (`hermes approvals suggest`-style ranking): only a person's approvals at the prompt count (not smart approval, allowlist, remembered `session`/`always`, YOLO or `approvals.mode: off`), and only reviewed patterns are proposed (today container lifecycle as `docker restart *`, `docker stop *`, `docker kill *` with bare `docker` or `docker` in `/usr/bin`, `/bin`, `/usr/sbin`, `/sbin`, `/snap/bin`); a glob wider than its class, a dangerous-class key, or one embedding a credential is not proposed.
- File write safety: `/dev/`, `/proc/`, `/sys/` are denied (judged on the path as given and on the file it resolves to; `/dev/shm` stays writable); the secret-store denylist now also covers the google-workspace skill's `google_token.json`, `google_client_secret.json` and `google_oauth_pending.json`, for the active agent, every agent under `profiles/`, and the global root.
- Credential passthrough: the [managed scope](../configuration/managed-scope.md) can set `terminal.env_passthrough` and `terminal.credential_files` (a managed list replaces the agent's; provider credentials are refused, and Hermes's own credential stores are never mounted). Variables from an external secret source are passed to children except Hermes-managed credentials (provider keys, tool keys, bot / gateway / relay tokens). A declared variable is forwarded with the value of the agent the child runs for.
- SSRF: `allow_private_urls` also opens cron `monitor_url` fetches and A2A push callbacks (cloud-metadata endpoints stay blocked); the managed scope can pin the key (or legacy `browser.allow_private_urls`) in either direction, and can declare the DNS-based block too.
- Paths moved: Docker flags in `terminal_backends/docker.py`, credential files in `terminal_backends/credential_files.py`; a `SOUL.md` shipped by an agent distribution (`hermes profile install <git-url>` / `hermes profile update`) is not covered by the self-written exception.

### Migration (v0.22 -> v0.23)

- Singularity is no longer a built-in terminal backend (plugin backend, alongside `sprites`); container bypass of dangerous-command checks applies to the plugin backends too.
- Secret-store paths: the Bitwarden cache moved from `cache/bws_cache*.json` to `bws_cache.json` / `bws_cache.enc.json` directly under HERMES_HOME, and the 1Password cache is `op_cache.json`.
- `browser_navigate` is replaced by `browser_exec` in the website-blocklist enforcement list.
- `allow_private_urls: true` no longer opens cloud-metadata endpoints (v0.22 text listed "cloud metadata debugging" among its use cases and said cloud-metadata destinations were no longer rejected).

### v1.0.8 additions

- `browser_exec` asks with the same whole-script prompt: its Python runs on the Hermes host whatever browser or `terminal.backend` is used.
- The local terminal blocks Hermes infrastructure variables and secrets that installed plugins declare; variables from external secret sources are passed through, except Hermes-managed credentials.
- A provider plugin that drives Claude Code takes over its login, and the built-in `anthropic` provider stops borrowing it while the plugin is enabled.

## Related

- [Configuration](../configuration/configuration.md)
- [Messaging Gateway](../messaging/messaging.md)
- [Tools & Toolsets](../features/tools.md)
- [MCP](../features/mcp.md)
- [Context Files](../features/context-files.md)
- [CLI Commands Reference](../cli/commands.md)
