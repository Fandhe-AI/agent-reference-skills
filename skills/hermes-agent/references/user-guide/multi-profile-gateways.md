# Running Many Gateways at Once

Operating multiple profiles (each with its own bot tokens, sessions, memory) as managed services on one machine. Multiplexing is on by default: one host gateway process serves every profile.

## Signature / Usage

```bash
hermes profile create coder
coder setup
hermes gateway install      # register the default-profile host gateway
hermes gateway start        # the host serves coder too
hermes -p coder gateway run # optional: attaches to the live host and exits 0
```

A gateway of its own for a named profile (`hermes -p coder gateway install --force`, or `gateway.standalone: true` in `profiles/coder/config.yaml`) is needed only when a boundary blocks the fold, such as a different UNIX user or a `HERMES_HOME` outside `profiles/` (v1.0.8 also lists `gateway.standalone: true` as a temporary compatibility path).

Multiplexing control:

```bash
hermes config set gateway.multiplex_profiles true
hermes gateway restart
```

```yaml
gateway:
  multiplex_profiles: true
```

Per-profile park / unpark without stopping the host:

```bash
hermes -p coder gateway stop     # park coder; other profiles keep running
hermes -p coder gateway start    # unpark coder and serve it again
hermes -p coder gateway restart  # reconnect coder with its current configuration
```

## Options / Props

| Key / flag | Description |
|------|-------------|
| `gateway.multiplex_profiles` | Unset = the default gateway decides at boot via the migration preflight; `true` multiplexes regardless; `false` is retired (rewritten to `true`). Env override: `GATEWAY_MULTIPLEX_PROFILES` |
| `gateway.standalone: true` (in a named profile's own `config.yaml`) | Temporary compatibility shim: the host does not serve that profile and it runs its own gateway; ignored with a warning on the default profile; no env var |
| `gateway.auto_multiplex_migration` | `false` on the default profile stops `hermes update` from folding per-profile gateways automatically, and also stops a gateway that booted with only the default profile from serving a newly created second profile in place (the new profile is refused with that reason until `hermes gateway migrate --multiplex` or the key is set back to `true`; the key is re-read on every rescan, about 30 s, no restart) |
| `gateway.parked` (marker file in a profile home) | Written by `gateway stop`; excludes the profile from serving and from cron ticks |
| `gateway.profile_routes` | Route users/guilds/channels/threads sharing one bot token to different profiles |
| `--force` (on `run`, `start`, `install`, `restart`) | Starts a separate per-profile gateway where a real boundary blocks the fold |
| `hermes gateway migrate --multiplex [--dry-run] [-y]` | Fold a per-profile fleet onto one host gateway |

`profile_routes` entry fields: `name`, `platform`, `guild_id`, `chat_id`, `thread_id`, `user_id`, `bot_profile`, `profile`. Specificity scoring is additive: `user_id` = 16, `thread_id` = 8, `chat_id` = 4, `guild_id` = 2; all declared fields must hold; ties keep declaration order. Requires `gateway.multiplex_profiles: true`.

```yaml
gateway:
  multiplex_profiles: true
  profile_routes:
    - name: acme-server
      platform: discord
      guild_id: "1234567890"
      profile: acme
    - name: tg-group
      platform: telegram
      chat_id: "-1001234567890"
      profile: tg-profile
```

## Notes

- v1.0.8: the official Quick start now installs and starts the one host gateway from the default agent (`hermes gateway install` / `start`), as shown above; `hermes gateway stop` takes every agent offline, and `hermes gateway stop --all` also stops leftover per-agent processes.
- Named profiles do not get their own gateway by default: `hermes -p <name> gateway install|start|run` refuses with exit 78 (except `start` on an agent parked with `gateway stop`, which brings it back on the host gateway; attach to the host instead; under a supervisor the attach exits 75 so the unit retries). `hermes -p <name> gateway run` while a host is live attaches and exits 0.
- HTTP-inbound platforms for secondary profiles use the default listener under a prefix `/p/<profile>/` (for example `POST http://host:8644/p/coder/webhooks/<route>`); `api_server` and `webhook` are mirrored and must not be enabled on the secondary; Twilio SMS, LINE, Teams, BlueBubbles, Microsoft Graph, WhatsApp Cloud, WeCom callback, and Feishu webhook run in shared-listener mode. WhatsApp bridge runs per paired profile (`hermes -p work whatsapp`); Relay is owned by the default profile. API-server requests use the named profile's `API_SERVER_KEY`; webhook routes bind to a profile with `profile: <name>` (or `hermes webhook subscribe <name> --route-profile coder`).
- One bot token per profile per platform; a duplicate `(platform, token)` parks the duplicate adapter (`fatal / duplicate_credential`). Audit without printing token values (adapted; duplicate hashes in the first column indicate a shared token):

```bash
for f in ~/.hermes/.env ~/.hermes/profiles/*/.env; do
  [ -f "$f" ] || continue
  for v in TELEGRAM_BOT_TOKEN DISCORD_BOT_TOKEN; do
    val=$(grep -E "^${v}=" "$f" | head -n 1 | cut -d= -f2-)
    [ -n "$val" ] || continue
    h=$(printf '%s' "$val" | shasum -a 256 | cut -c1-12)
    echo "$h $v $f"
  done
done | sort
```

- Adapted: the official audit (`grep -H`) prints raw token values; this version compares hashes and prints only variable and file names.
- Session keys are namespaced `agent:<profile>:...` (default keeps `agent:main:...`); each profile's rows go to its own `state.db`. Credentials, authorization, MCP connections, terminal settings, outbound identity, and hooks are resolved per profile; shared by design: the process, PID/lock, `gateway_state.json`, the HTTP listener, and the `profile_routes` table.
- The served set is live: a profile created, deleted, or renamed while the multiplexer runs is served/unserved without restart; the host also rescans every 30 seconds.
- Hot-serving a new profile also grows the multiplexer's profile reservation: the new profile's `gateway.lock` is taken and its own session authority built, so `hermes -p <name>` finds the multiplexer as its owner and the next `hermes gateway restart` reserves the whole set. A profile whose `state.db` cannot be opened is parked (logged `Profile '<name>' not served`, left out of `served_profiles`) while every other profile keeps booting; fix the store and re-run `hermes profile create` or wait for the periodic rescan.
- Per-profile resolution tables (v0.23.1): auto-designated home channels (no longer only Yuanbao) are resolved per profile; the Camofox VNC address and the `sessions.cjk_fts` knob are no longer listed; "Copilot context limits" became "plugin-provider context limits".
- Migration: `hermes update` auto-folds per-profile gateways when nothing blocks it (same UNIX user, service domain, `profiles/` tree); blockers include duplicate credentials and port-binding platforms without `/p/<profile>/` ingress. Migration is transactional with resume via `~/.hermes/gateway_migration.json`; there is no `--standalone` reverse. In the s6 Docker image, `hermes gateway migrate --multiplex` parks named slots and folds intent into the root slot.
- Service files (v1.0.8): the host gateway installs one service, macOS `~/Library/LaunchAgents/ai.hermes.gateway.plist`, Linux `~/.config/systemd/user/hermes-gateway.service`; only an agent run with `--force` gets `ai.hermes.gateway-<profile>.plist` / `hermes-gateway-<profile>.service`. Logs: `~/.hermes/profiles/<name>/logs/gateway.log`; `hermes logs -f`, `hermes -p coder logs -f`.
- Keep the host awake: macOS `caffeinate -dis` (lid-close still sleeps); Linux `systemd-inhibit`. To keep user services running after logout, `hermes gateway install` tries `loginctl enable-linger` without `sudo` first; run `sudo loginctl enable-linger "$USER"` only if your system denies non-root lingering.
- Troubleshooting: launchd "Could not find service in domain for user gui: 501" after `stop` is auto-handled; stale PID: inspect `gateway.pid`, `kill -TERM`; health check `hermes doctor` / `hermes -p <profile> doctor`.
- In the official Docker image every profile has an s6 slot at `/run/hermes-service/gateway-<profile>` (v0.22.2: `/run/service/gateway-<profile>`).
- Terminology (v1.0.0): the official page now says "agent" where earlier docs said "profile" (anchors keep the old ids); CLI flags (`-p`, `hermes profile`, `profile:` route keys) are unchanged.
- An unknown or unconfigured agent in a `/p/<agent>/` prefix returns `404`; on the `api_server` listener the body is `{"error": "Unknown or unconfigured profile", "code": "profile_unknown"}`, and clients should key on `code` (gateways before it send the `error` sentence alone).
- A shared-bot satellite (an agent with no bot of its own, reached through `profile_routes`) delivers through the shared bot only to a chat a route maps to it, the same rule as its cron jobs and `send_message` sends; any other target, including an unrouted home channel, fails (502). On every platform except Telegram, Slack, Matrix and Mattermost (whose thread ids are scoped to a chat), a `thread_id` target needs a route that names that `thread_id`.
- Agents a plugin runs elsewhere: a plugin that runs an agent's whole backend somewhere other than this host (for example in a sandbox) marks it with `<hermes root>/profiles_run_elsewhere/<profile>.json` containing `{"plugin": "<plugin name>", "since": "<ISO 8601 time>"}`. While that file exists nothing on the host runs the agent: the host gateway does not serve it (platforms, cron, Kanban watchers, `/p/<profile>/` routes) and the Desktop cron ticker skips it; `hermes -p <profile> chat`, `acp`, `cron run`, `cron tick`, `serve` and `dashboard` exit naming the plugin; `hermes -p <profile> gateway run` exits 78 and `hermes gateway ensure` refuses it (`profile_runs_elsewhere`); dashboard cron / session / file / Webapp requests answer `409`; the Kanban dispatcher leaves its cards in `ready` (`skipped_nonspawnable`). The default agent can be marked too (stop the host gateway first). A running host gateway drops a newly marked named agent at its next rescan (30 seconds); a gateway or backend started as the marked agent itself is not stopped by the marker, so stop it before marking. While marked, host processes load no `.env` / `.op.env` or `secrets:` sources from its home, so `hermes -p <profile> status` and `config` show its keys as not set, and host commands start nothing its own files name (`hooks test` runs no shell hook; `mcp test` / `mcp add` refuse). The marker lives under the Hermes root, never in an agent home. The public plugin API offers three functions: `mark_profile_run_elsewhere`, `run_elsewhere`, `clear_profile_run_elsewhere` (from `hermes_cli.profiles_run_elsewhere`); mark / clear raise `ValueError` for a marker another plugin owns. A marker that cannot be read still counts. If the plugin is no longer installed, the refusal names the marker file, and deleting it lets Hermes run the agent on this host again (not while the plugin still runs it).
- v1.1.1: Hermes refuses to remove a plugin while a marker of any agent names it, and to disable it for the marked agent or the default agent; turn the agent off in the plugin first (`--force` goes ahead and leaves the marker).
- Source: https://hermesagent.com/docs/user-guide/multi-profile-gateways (v1.0.3, retrieved 2026-12-13; some facts updated to v1.0.8 on 2026-12-23; v1.0.8 -> v1.1.1 differences applied 2026-12-26)

### Migration (v0.22 -> v0.23)

- Migration (v0.22 -> v0.23): the s6 gateway slot path moved from `/run/service/gateway-<profile>` to `/run/hermes-service/gateway-<profile>`.

## Related

- [profiles.md](./profiles.md)
- [multi-connection-desktop.md](./multi-connection-desktop.md)
- [docker.md](./docker.md)
