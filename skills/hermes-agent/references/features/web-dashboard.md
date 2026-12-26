# Hermes Web Dashboard

Deprecated (slated for removal) browser-based administration panel (`hermes dashboard`), replaced by the gateway Webapp (`hermes webapp`) and Hermes Desktop; for configuration, API keys, MCP servers, messaging pairing and channels, webhooks, the gateway, memory, credentials, sessions, logs, analytics, cron jobs and skills.

## Signature / Usage

```bash
hermes dashboard                       # http://127.0.0.1:9119
hermes dashboard --port 8080
hermes dashboard --host 0.0.0.0        # non-loopback bind engages the auth gate
hermes dashboard --no-open
hermes dashboard register              # register a Nous OAuth client id
hermes gateway migrate --backends           # preview the move and check for blockers
hermes gateway migrate --backends --apply   # make the move after reviewing the plan
```

```yaml
dashboard:
  sessions: legacy   # gateway (default) | legacy (false/off/no also mean legacy); read once when serve starts
```

## Options / Props

| Flag | Default | Description |
|------|---------|-------------|
| `--port` | `9119` | Port |
| `--host` | `127.0.0.1` | Bind address |
| `--no-open` | — | Do not auto-open the browser |
| `--insecure` | off | Deprecated no-op; no longer disables authentication |
| `--isolated` | off | Dedicated per-agent server instead of routing to the machine dashboard; it lists only that agent and is not a security boundary (see Notes) |

Auth configuration:

```yaml
dashboard:
  public_url: "https://dashboard.example.com/hermes"
  trusted_proxies: ["172.20.0.5"]
  oauth:
    client_id: agent:01HXYZ...
    token_leeway: 60
    provider: self-hosted
    self_hosted:
      issuer: https://auth.example.com/application/o/hermes/
      client_id: hermes-dashboard
      scopes: "openid profile email"
      id_token_leeway: 60
  basic_auth:
    username: admin
    password_hash: "scrypt$..."
    secret: "<32+ random bytes>"
    session_ttl_seconds: 43200
  session_token_auth:
    enabled: false   # opt out of the deployment session-token provider (registers automatically when HERMES_DASHBOARD_SESSION_TOKEN is set)
```

| Env var | Overrides |
|---|---|
| `HERMES_DASHBOARD_OAUTH_CLIENT_ID` | `dashboard.oauth.client_id` |
| `HERMES_DASHBOARD_BASIC_AUTH_USERNAME` / `_PASSWORD_HASH` / `_PASSWORD` / `_SECRET` / `_TTL_SECONDS` | `dashboard.basic_auth.*` (plaintext password wins over a config hash) |
| `HERMES_DASHBOARD_OIDC_ISSUER` / `_CLIENT_ID` / `_CLIENT_SECRET` / `_SCOPES` | `dashboard.oauth.self_hosted.*` |
| `HERMES_DASHBOARD_PUBLIC_URL` | `dashboard.public_url` |
| `HERMES_DASHBOARD_SESSION_TOKEN` | Deployment session token (`file:<path>` is read at startup and fails loudly when missing/empty); registers the `session-token` provider |
| `HERMES_DESKTOP_REMOTE_URL` | Desktop saved remote URL |
| `HERMES_DASHBOARD_DRAIN_SECRET` | Drain provider bearer secret (min 256 bits) |

## Pages

Status (auto-refresh 5 s, resource pressure banner), Chat (embedded TUI over `/api/pty`, session switcher, workspace picker), Config, API Keys, Sessions, Logs, Analytics (7/30/90 days), Cron, Profiles (agents), Skills (including hub), MCP, Webhooks, Pairing, Channels, System (host stats, update check, Nous Portal, curator, gateway, memory, credential pool, operations, checkpoints, shell hooks).

## REST API

| Endpoint | Purpose |
|---|---|
| `GET /api/status` | Version, gateway status, `auth_required`, `auth_providers`, `memory` and `disk` pressure blocks |
| `GET /api/sessions`, `/api/sessions/{id}`, `/api/sessions/{id}/messages`, `/api/sessions/search?q=` | Session data (messages page: `limit` max 500, `offset`, `order=oldest\|latest`) |
| `GET/PUT /api/config`, `GET /api/config/defaults`, `GET /api/config/schema` | Config |
| `GET/PUT/DELETE /api/env` | Environment variables |
| `DELETE /api/sessions/{id}` | Delete a session; needs the mutation identity from `GET /api/sessions/{id}/mutation-snapshot` (see Notes) |
| `POST /api/sessions/bulk-delete`, `DELETE /api/sessions/empty`, `POST /api/sessions/prune` (non-dry-run), `POST /api/sessions/owner-backfill` | Offline maintenance; refused with `409` while the profile's gateway runs |
| `GET /api/logs`, `GET /api/analytics/usage?days=` | Logs and usage |
| `GET/POST /api/cron/jobs`, `POST /api/cron/jobs/{id}/pause\|resume\|trigger`, `PUT\|DELETE /api/cron/jobs/{id}` | Cron |
| `GET /api/skills`, `PUT /api/skills/toggle`, `GET /api/tools/toolsets` | Skills and toolsets |
| `GET /api/chat/workspaces` | Chat workspaces (`?scan=1` rescans) |
| `GET /api/gateway/migrate/backends/plan`, `POST .../apply`, `POST .../restore`, `GET .../status` | Move to the gateway (`?profile=<name>`; unknown agent = `404` `unknown_profile`). `apply` sends the plan's `expect_token` as `expect` (`409` `plan_changed` when it no longer matches) and `force_interrupt: true` only when you agree to interruptions; no address is needed |
| `/api/mcp/*`, `/api/messaging/platforms/*`, `/api/pairing/*`, `/api/webhooks/*`, `/api/credentials/pool/*`, `/api/memory/*`, `/api/gateway/*`, `/api/ops/*`, `/api/system/stats`, `/api/hermes/update/check`, `/api/curator/*`, `/api/portal` | Admin endpoints |

Management endpoint families accept `?profile=<name>` (or `"profile"` in the JSON body for writes); unknown profiles return 404.

## Notes

- Binding to any non-loopback host engages the auth gate; with no auth provider registered the dashboard refuses to start (fail-closed). Providers: `basic` (username/password; trusted networks or VPN only), `nous` (Nous Portal OAuth, suitable for public internet), `self-hosted` OIDC (public PKCE client, or confidential client with a client secret on top of PKCE; HTTPS issuer required except loopback), `session-token` (bundled `plugins/dashboard_auth/session_token`; the provisioned `HERMES_DASHBOARD_SESSION_TOKEN` as a credential), plus custom `DashboardAuthProvider` plugins (`supports_password` or `supports_token`).
- On a loopback address the dashboard's pages never carry its session token, so another account on the machine cannot read it from `http://127.0.0.1:9119`. `hermes dashboard` prints a one-use link (valid for 60 seconds) and opens it in your browser (on macOS, the BSDs and WSL through a page only you can read, or you open the printed link yourself). The link is printed only to a terminal; when output goes to a log or pipe (a service manager) only a reminder to run `hermes dashboard` in a terminal is printed. The link signs that browser tab in and reloading keeps working; a tab opened by typing the address, or left open across a dashboard restart, asks you to run `hermes dashboard` again (with a dashboard already running it prints a new link, valid for 30 seconds). Scripts that read the token from the page must provision it with `HERMES_DASHBOARD_SESSION_TOKEN`, and `hermes serve` no longer serves a token page at `/`.
- A non-loopback `public_url` always engages the gate even on a loopback backend; the callback is `<public_url>/auth/callback`. List non-loopback TLS terminators in `dashboard.trusted_proxies` (wildcards and `0.0.0.0/0` rejected).
- Cookies: `hermes_session_at` (token TTL: 15 min for Nous, 12 h default for basic), `hermes_session_pkce` (10 minutes), `hermes_session_rt` (refresh token TTL; omitted when the provider issues none). Audit log at `$HERMES_HOME/logs/dashboard-auth.log`; `/auth/password-login` is rate limited (default 10 per minute per IP).
- Remote Desktop connects to a running `hermes dashboard` (Settings -> Machines -> Remote machine); the readiness probe hits only `GET /api/status`, while chat uses `/api/ws` (close code 4403 = request guard, 4401 = ticket failed). Verify with `curl -s http://<host>:9119/api/status | jq '.auth_required, .auth_providers'`. Use `RestartPreventExitStatus=78` in systemd units.
- The `/chat` tab needs a POSIX PTY (Linux, macOS, WSL2), Node.js and `ptyprocess`.
- `/reload` in the CLI re-reads `~/.hermes/.env`.
- CORS and browser WebSocket upgrades are granted only to the server's own origin: a loopback origin (`localhost`, `127.0.0.1`, `[::1]`) on the port the server is bound to (default `http://127.0.0.1:9119`, your `--port`, or a Desktop backend's ephemeral port). No fixed dev-server port (3000 / 5173) is trusted any more; other local pages get no CORS headers and their WebSocket upgrades are refused. A reverse proxy on another loopback port that rewrites `Host` needs its address in `dashboard.public_url` (`webapp.public_url` for the Webapp). A desktop dev build's backend also trusts that build's loopback `HERMES_DESKTOP_DEV_SERVER` renderer.
- Session-token provider: no browser sign-in flow (`/login` shows a note). REST sends the token in `X-Hermes-Session-Token` (a bearer `Authorization` header also works and wins when both are sent; only this provider's token works in the dedicated header); `/api/ws` uses the `?token=` upgrade credential. Rotation invalidates every saved client copy (Desktop shows "HTTP reachable but the WebSocket fails" until the new token is pasted). It is a shared secret with no per-user identity; prefer Nous Research or self-hosted OIDC for shared or internet-facing deployments. Nix modules set `HERMES_DASHBOARD_SESSION_TOKEN=file:<path>` from `backend.sessionTokenFile`.
- Self-hosted OIDC: every account that can sign in acts as the machine owner; restrict the app to your own account in the provider (e.g. Okta app assignment, Entra "Assignment required").
- The dashboard frontend builds automatically on first launch (and on `hermes update`) with the Node and pnpm Hermes provisions; if it cannot provision them (e.g. lazy installs disabled) the update skips the build and `hermes dashboard` builds on first launch.
- `DELETE /api/sessions/{id}` must carry the mutation identity (`request_id`, `expected_revision`, `expected_generation`) read from `GET /api/sessions/{id}/mutation-snapshot`; a partial identity is `409 mutation_identity_required`, none at all (Desktop 0.22.2 and older) is `409 client_upgrade_required`. The delete runs in the profile's gateway: a running or queued turn gives `409 session_busy`, a turn lost across a gateway restart `409 unknown_execution`. Deleting a session with executed turns leaves small terminal-receipt tombstones in `state_meta` (kept indefinitely) so exact retries return the same answer.
- Bulk maintenance endpoints (`bulk-delete`, `empty`, non-dry-run `prune`, `owner-backfill`) take the exclusive `gateway.lock`; while that profile's gateway runs they return `409` (`Exclusive maintenance refused: Gateway runtime already owns profile <home>. Drain and stop the gateway, then retry.`). Run `hermes gateway stop` first; `dry_run` prune and read endpoints keep working.
- The Channels page lists the built-in channels (Telegram, Discord, Slack, Matrix, Mattermost, WhatsApp, Signal, BlueBubbles/iMessage, Email, SMS/Twilio, Feishu/Lark, API server, webhooks); platforms from installed plugins (WeChat, QQ Bot, Yuanbao, DingTalk, WeCom, Home Assistant, ...) appear too.
- Built-in themes: `default`, `default-large`, `nous-blue`, `midnight`, `ember`, `mono`, `cyberpunk`, `rose`; extension guide in Extending the Dashboard.
- Development: `hermes dashboard --no-open` plus `pnpm install` + `pnpm run dev` in `web/` (Vite on 5173 proxying `/api` including WebSockets, with `Host` / `Origin` forwarded unchanged; `HERMES_DASHBOARD_URL` selects another backend; Vite's own CORS is off; it serves no session token in any page, so start the backend and `pnpm run dev` with the same `HERMES_DASHBOARD_SESSION_TOKEN` and use the one-use sign-in link (valid for 60 seconds) the dev server prints to its terminal, which signs one tab in through its sessionStorage); build resource caps `HERMES_WEB_BUILD_MAX_OLD_SPACE_SIZE`, `HERMES_WEB_BUILD_THREADS`, `HERMES_WEB_BUILD_LIGHT=1`.
- v1.0.3: `POST /api/ops/debug-share` now runs `hermes debug share --nous` for the scoped profile: it uploads the redacted report and full logs privately to Nous diagnostics storage (never a public paste) and returns `{destination: "nous", view_url, upload_id, expires_at}`. Body `{nous_consent: true, lines?}`; without `"nous_consent": true` (including a legacy `consent: true`) it returns `400` and uploads nothing (v1.0.2 uploaded to a public paste with `consent: true`).
- Deprecated: the standalone web dashboard (`hermes dashboard`) is being removed. Use the gateway Webapp (`hermes webapp`) or Hermes Desktop, and configure remote sign-in with `hermes webapp register` / `hermes webapp password` (see Webapp Authentication). `hermes serve` is also deprecated for hosting chats: the gateway is the supported backend for Hermes Desktop, the Webapp and the mobile apps. For remote/non-loopback browser access on new setups use `hermes webapp --host 0.0.0.0`. Several auth details above (OAuth, basic, session-token, OIDC, `trusted_proxies`, cookies) are now documented on the Webapp Authentication page, and the gateway Webapp reads `webapp.public_url`, never `dashboard.public_url`.
- `--isolated` is a routing and operations convenience, not tenant isolation: every agent under one OS user can read every other agent's files (routes that take an agent selector, `/api/fs/*` and the agent's own terminal and file tools can still reach sibling agents under `~/.hermes/profiles/*`), whatever auth each server uses. To keep people's data apart run each tenant's Hermes as a separate OS user or in a separate container (SECURITY.md section 2.2).
- Dashboard chats run in the gateway (`dashboard.sessions`): by default (`gateway`, or unset) a standalone `hermes serve` / `hermes dashboard` hands each `/api/ws` chat to the gateway that owns the same agent, starting a sessions-only gateway (it serves chats only: it does not connect the agent's messaging platforms and does not run cron jobs on their schedule) if none is running. If a gateway service is installed but stopped, that full gateway is started instead. A turn keeps going when serve restarts or stops (except with `local_runtime.enabled` when serve started the managed local model server). Cron Run now is handed to the gateway too (without one it returns `503` naming `session_relay`'s reason); a client's `/api/ws?profile=<name>` is honored (ignored with `legacy`); an unreachable gateway closes the socket with `4513` (`4514` = gateway socket ended without a close frame), also shown as `session_relay` on `GET /api/status`; Sessions-page bulk delete, Delete empty and prune are carried out by that gateway (a backup import still needs the gateway stopped); the terminal socket (`/api/console`) still runs in serve's own process. Where serve may not start a gateway (an elevated Windows service session, a NixOS / Home Manager install whose gateway is its own unit) chats stay in serve's process and `session_relay.state` reads `local`. On a Hermes Cloud agent (`HERMES_HOSTING=nous_cloud`) the default is `legacy`.
- Moving a dashboard backend to the gateway (v1.0.8): The gateway's Webapp takes over the **existing address** of `hermes dashboard` or `hermes serve`. If the dashboard runs on `:9119` and the Webapp already runs on `:9120`, the Webapp moves to `:9119`. If you chose a custom host or port for the old backend, the Webapp uses that instead. New installs that never ran either backend default to `:9120` and need no migration.
- Automatic migration preserves **Nous OAuth** sign-in. If the dashboard's OAuth client in `.env` already works on `:9119`, Hermes sets aside any stale Webapp registration for `:9120` and uses that client. Otherwise it uses the Web Access registration. A rollback or `--restore` restores the previous Webapp settings and any registration Hermes set aside.
- Use `hermes gateway migrate --backends --status` to check the current or last run, or `hermes gateway migrate --backends --restore` to undo a finished move. Add `-y`/`--yes` to skip confirmation. `--dry-run` prevents changes even with `--apply`; the preview needs neither flag.
- Migration details: `hermes gateway migrate --backends` previews, and `--apply` carries out, the move of an old `hermes dashboard` / `hermes serve` backend onto the gateway's Webapp at the same bind and port. `--dry-run` prevents changes; `--apply [--yes]` records state in `backend_migration.json` with mode-600 backups of `config.yaml` and `.env`, copies `HERMES_DASHBOARD_*` sign-in settings into `.env`, installs the gateway as a user service, stops and disables the old unit (a drop-in with `RestartPreventExitStatus=78` keeps a manual start down), and checks every gateway address within 300 seconds; any failure rolls back what the run changed. `--restore [--yes]` undoes a finished move (refused when `config.yaml` or `.env` changed afterwards), `--status` shows the last or ongoing run. Exit codes: 0 done or nothing to do, 2 invalid invocation, 3 blocked (nothing changed), 4 failed and rolled back, 5 rollback incomplete (manual steps printed), 6 this kind of backend cannot be migrated automatically (Nix, s6/containers, a systemd system unit, Windows; steps printed). A Hermes Cloud agent is never moved. After a move the address serves the Webapp (a different interface: the dashboard's pages are not there) and each browser signs in once more; a loopback address with no sign-in opens only through `hermes webapp`. `hermes dashboard` then cannot start on the gateway's port (exit 78, offering `--port <other>`). The dashboard's System page offers the same move as a "Move to a single Hermes" card (shown only when an older server serves the selected agent's home or the last run needs reporting). To keep the Web Dashboard at its address, do not move it: nothing moves by itself and `hermes update` only prints a notice. Condensed; the official page has the full blocker list.
- Migration blockers and consent: several old backends serving the same home, a running turn, or a bind address or public URL the gateway would refuse block the move (exit 3). A gateway of this home running outside its service also blocks when it has a chat or other work running, was started by hand, or its activity cannot be read: wait for the work to finish or stop that gateway first. Work that starts after the check stops the move before the old backend is shut down (exit 4). The dashboard's **Move** confirmation lists the replies or gateways it would stop, and confirming allows those interruptions; other blockers still disable the button. The move is bound to the backend and address you confirmed: if the server now finds a different one, nothing starts and the card asks you to confirm again.
- Migration recovery: if an earlier migration left the Webapp on its own port and the old dashboard address no longer answers, run `hermes gateway migrate --backends --restore` first, then preview and `--apply` again to use the old backend's address. On systemd, a background rollback cannot restart a backend you started by hand: it leaves it down (exit 5) and prints the `--restore` command to run from a terminal.
- v1.1.1: on a standalone `hermes dashboard` with sign-in enabled, browser writes (including sign-out) must match the dashboard origin (scheme, host, port). Set `dashboard.public_url`; otherwise Hermes uses the first `X-Forwarded-Host` with the first `X-Forwarded-Proto`, falling back to `Host` and the request scheme. Preserve `Origin` and overwrite forwarded headers at the proxy; a mismatch returns HTTP 403.
- Source: https://hermesagent.com/docs/user-guide/features/web-dashboard (pinned to v1.0.3, retrieved 2026-12-13; dashboard migration commands and notes updated to v1.0.8, 2026-12-23; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24; v1.0.8 -> v1.1.1 differences applied 2026-12-26)

### Migration (v0.23 -> v1.0)

- The web dashboard is deprecated in favor of the gateway Webapp and Hermes Desktop (see Notes); `hermes dashboard --host 0.0.0.0` examples were removed from the official page in favor of `hermes webapp --host 0.0.0.0`.
- The MCP page no longer has an install catalog (the MCP catalog was removed; see MCP). Hub actions read "MCP add" instead of "MCP install".
- Channels: WeChat, QQ Bot, DingTalk and WeCom now appear as plugin-provided platforms instead of built-in entries.
- Desktop remote connections moved to Settings -> Machines -> Remote machine.

### Migration (v0.22 -> v0.23)

- CORS: the fixed localhost allow-list (9119, 3000, 5173) is replaced by same-origin loopback on the bound port; Vite apps on 5173 / 5174 no longer get CORS headers or WebSocket upgrades unless proxied as above.
- `DELETE /api/sessions/{id}` without the revision-fence identity now fails with `409` (see above).
- Frontend tooling moved from `npm` to `pnpm` (Hermes-provisioned Node and pnpm); `npm run dev` becomes `pnpm run dev`.
- Basic-auth recipe: the official setup recipe previously wrote `HERMES_DASHBOARD_BASIC_AUTH_SECRET=$(openssl rand -base64 32)` inside a quoted heredoc, which stores the literal text `$(openssl rand -base64 32)`. If `grep BASIC_AUTH_SECRET ~/.hermes/.env` shows that text, replace it with a freshly generated secret and restart the dashboard. The v0.23.1 recipe appends the secret with `echo "HERMES_DASHBOARD_BASIC_AUTH_SECRET=$(openssl rand -base64 32)" >> ~/.hermes/.env` after the heredoc.
- Yuanbao is no longer a built-in Channels entry; it appears as a plugin-provided platform.

## Related

- [Extending the Dashboard](./extending-the-dashboard.md)
- [Curator](./curator.md)
- [MCP](./mcp.md)
