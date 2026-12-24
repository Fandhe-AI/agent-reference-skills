# Docker Backend

Running Hermes Agent inside Docker (image `nousresearch/hermes-agent`). All user data lives in one directory mounted at `/opt/data`; the image is stateless. (Using Docker as the agent's terminal sandbox backend is a separate config block, `terminal.backend: docker`, documented in Configuration -> Docker Backend.)

## Signature / Usage

First-time setup:

```sh
mkdir -p ~/.hermes
docker run -it --rm \
  -v ~/.hermes:/opt/data \
  nousresearch/hermes-agent setup
```

Gateway in the background:

```sh
docker run -d \
  --name hermes \
  --restart unless-stopped \
  -v ~/.hermes:/opt/data \
  -p 8642:8642 \
  nousresearch/hermes-agent gateway run
```

Interactive chat: `docker run -it --rm -v ~/.hermes:/opt/data nousresearch/hermes-agent`

Webapp (Hermes Desktop in a browser, prebuilt in the image; the mounted `config.yaml` turns it on):

```yaml
webapp:
  enabled: true
  host: 0.0.0.0
  port: 9120
  public_url: "http://localhost:9120"  # the address your browser opens
```

```sh
docker run -d \
  --name hermes \
  --restart unless-stopped \
  -v ~/.hermes:/opt/data \
  -p 127.0.0.1:9120:9120 \
  nousresearch/hermes-agent gateway run
```

A non-loopback `webapp.host` or `public_url` requires a Webapp sign-in provider. Until one is configured the gateway keeps running and serves local native clients, but keeps the Webapp off (the container does not exit). So configure a provider inside the running container, then restart the gateway:

```sh
# Nous Portal OAuth (recommended for tunnels and public hosts)
docker exec hermes hermes webapp register --public-url https://hermes.example.com
# Username and password (discouraged; offline or isolated LAN only, never public internet)
docker exec -i hermes hermes webapp password --username admin --password-stdin < /run/secrets/webapp_password
```

Behind a tunnel or reverse proxy in another container (Cloudflare Tunnel, Caddy, Traefik, nginx):

```yaml
webapp:
  enabled: true
  host: 0.0.0.0                              # reachable from the proxy's container
  port: 9120
  public_url: "https://hermes.example.com"   # the address the browser opens
dashboard:
  trusted_proxies:
    - "172.30.0.0/24"                        # a network only the proxy and Hermes are on
```

Adapted (not in the official docs): the `environment:` block on the `hermes` service supplies the dashboard Basic-auth provider that a non-loopback Webapp requires; set both variables in the shell or an `.env` file next to the Compose file.

```yaml
services:
  hermes:
    image: nousresearch/hermes-agent
    command: gateway run
    restart: unless-stopped
    environment:
      - HERMES_DASHBOARD_BASIC_AUTH_USERNAME=${HERMES_DASHBOARD_BASIC_AUTH_USERNAME}
      - HERMES_DASHBOARD_BASIC_AUTH_PASSWORD=${HERMES_DASHBOARD_BASIC_AUTH_PASSWORD}
    volumes:
      - ~/.hermes:/opt/data
    networks: [tunnel]
  cloudflared:
    image: cloudflare/cloudflared
    command: tunnel --no-autoupdate run
    environment:
      - TUNNEL_TOKEN=${TUNNEL_TOKEN}
    restart: unless-stopped
    networks: [tunnel]
networks:
  tunnel:
    ipam:
      config:
        - subnet: 172.30.0.0/24
```

## Options / Props

Image tags:

| Image tag | Meaning |
|---|---|
| `latest` / `stable` | The image accepted by the stable release gate |
| `main` | Development image from main-branch builds |
| `X.Y.Z` | Versioned stable image (use a digest for an exact pin) |

Legacy dashboard environment variables (the standalone dashboard is deprecated and slated for removal; use the Webapp for new container deployments; `HERMES_DASHBOARD=1` brings up the supervised dashboard):

| Environment variable | Description | Default |
|---------------------|-------------|---------|
| `HERMES_DASHBOARD` | `1` / `true` / `yes` enables the supervised dashboard service | unset (stays down) |
| `HERMES_DASHBOARD_HOST` | Bind address | `0.0.0.0` |
| `HERMES_DASHBOARD_PORT` | Port | `9119` |
| `HERMES_DASHBOARD_INSECURE` | Deprecated no-op; a non-loopback bind always requires an auth provider | ignored |

Persistent `/opt/data` contents: `.env`, `config.yaml`, `SOUL.md`, `sessions/`, `memories/`, `skills/`, `home/` (per-profile HOME for tool subprocesses), `cron/`, `hooks/`, `logs/`, `skins/`.

Other variables mentioned: `API_SERVER_ENABLED`, `API_SERVER_HOST`, `API_SERVER_KEY` (min 8 chars), `API_SERVER_PORT` (per profile `.env`), `HERMES_GATEWAY_NO_SUPERVISE=1` (or `--no-supervise`), `HERMES_UID` / `HERMES_GID` (aliases `PUID` / `PGID`), `HERMES_HOME_MODE`, `HERMES_DOCKER_EXEC_AS_ROOT=1`, `HERMES_ALLOW_ROOT_GATEWAY=1`, `HERMES_SKIP_CONFIG_MIGRATION=1`.

## Notes

- The `$(openssl rand -hex 16)` password in the official `docker run` example is generated inline and never displayed; to sign in, set `HERMES_DASHBOARD_BASIC_AUTH_PASSWORD` to a value you keep (for example from your shell or an `.env` file) instead of relying on the generated one.
- Adapted from the official docs: the Compose example gained `HERMES_DASHBOARD_BASIC_AUTH_USERNAME` / `HERMES_DASHBOARD_BASIC_AUTH_PASSWORD` for the `hermes` service, because a non-loopback Webapp refuses to start without an auth provider.
- Inside the image `gateway run` is supervised by s6-overlay (auto-restart; dashboard supervised alongside). Each profile gets an s6 slot `gateway-<name>` under `/run/hermes-service/`; one container hosting all profiles is the recommended layout. State is restored from each profile's `gateway_state.json`; only an explicit `hermes gateway stop` keeps a gateway down across restarts.
- Per-profile lifecycle:

```sh
docker exec hermes hermes profile create coder
docker exec hermes hermes -p coder gateway start
docker exec hermes hermes -p coder gateway status
docker exec hermes hermes profile delete coder
```

- The legacy dashboard (`HERMES_DASHBOARD=1`) is deprecated and being removed. A startup refusal (for example the auth gate refusing a non-loopback bind with no provider, exit 78) parks the s6 service instead of restarting it; the message is in `docker logs`, and a parked dashboard stays down until `docker restart` after fixing the configuration. With the dashboard session relay enabled (`dashboard.sessions: gateway`) a `HERMES_DASHBOARD=1` container with no running gateway starts one after ~12 seconds, persisting `gateway_state.json` on the volume (a later container on the same volume starts it too); `dashboard.sessions` defaults to `legacy`, set it explicitly to prevent the auto-start, and run `hermes gateway stop` for the affected agent(s) on a reused volume to clear the saved intent. Do not leave a bot or messaging token on a dashboard-only volume if another host polls that token.
- Dashboard auth gate: engages when the bind is non-loopback and a `DashboardAuthProvider` is registered (username/password via `HERMES_DASHBOARD_BASIC_AUTH_USERNAME` + `_PASSWORD` for trusted networks; OAuth via `HERMES_DASHBOARD_OAUTH_CLIENT_ID`; self-hosted OIDC via `HERMES_DASHBOARD_OIDC_ISSUER` + `HERMES_DASHBOARD_OIDC_CLIENT_ID`). With no provider the dashboard fails closed at startup. Behind a reverse proxy set `dashboard.public_url` and `dashboard.trusted_proxies` (unbounded `*`, `0.0.0.0/0`, `::/0` are rejected).
- Webapp in a container: keep `webapp.host: 0.0.0.0` (the default `127.0.0.1` is the container's own loopback, which neither a published port nor another container's proxy can reach; a proxy gets a 502 Bad Gateway; `hermes webapp --status` still reports `Serving at http://127.0.0.1:9120`). A non-loopback host needs one of the dashboard auth providers and refuses to start without one. Without `public_url`, links printed by `hermes webapp` use the container's own address, and behind a TLS-terminating proxy the sign-in callback would be built as `http://`. `dashboard.trusted_proxies` (shared by the Webapp listener) takes the proxy's exact IP or a bounded CIDR; `*`, `0.0.0.0/0` and `::/0` are rejected. Cloudflare Tunnel needs no published port; give its public hostname the service `http://hermes:9120`.
- Webapp next to the legacy dashboard (port 9119 vs 9120, separate hostnames): `dashboard.public_url` applies only to the dashboard and `webapp.public_url` only to the Webapp; username/password and OIDC settings are shared. For Nous sign-in on the Webapp run `docker exec hermes hermes webapp register --public-url https://<webapp-host>`: it saves a dedicated OAuth client in `/opt/data/webapp/sign-in-registration.json` without changing `HERMES_DASHBOARD_OAUTH_CLIENT_ID` in `.env`, so an existing dashboard keeps its own client (see the Webapp Authentication page, Nous Research).
- Moving a dashboard backend to the gateway: `hermes gateway migrate --backends --apply` does not do this in a container (the slot and the Compose sidecar are declared by the image and Compose file; it exits 6). For the `dashboard` slot: `docker exec hermes hermes config set webapp.enabled true`, `webapp.host 0.0.0.0`, `webapp.port 9119` (the container's `HERMES_DASHBOARD_HOST` / `HERMES_DASHBOARD_PORT` if set), copy the dashboard's public address into `webapp.public_url` when it had one and `webapp.public_url` is unset (the dashboard takes the first set of `HERMES_DASHBOARD_PUBLIC_URL` in `/opt/data/.env`, `HERMES_DASHBOARD_PUBLIC_URL` in the container environment, then `dashboard.public_url`; `dashboard.trusted_proxies` already applies to the Webapp), recreate the container without `-e HERMES_DASHBOARD=1`, then check `docker exec hermes hermes webapp --status` and `hermes gateway migrate --backends` (preview only) (a just-started gateway may need ~5 seconds). For the Compose `dashboard` service (host network, `127.0.0.1:9119`): `docker compose exec gateway hermes config set webapp.enabled true`, `webapp.host 127.0.0.1`, `webapp.port 9119`, delete the `dashboard:` service and move its `HERMES_DASHBOARD_*` sign-in variables to the `gateway` service, then `docker compose up -d --remove-orphans` and `docker compose restart gateway`. `docker-compose.windows.yml` publishes `127.0.0.1:9119:9119` and binds `0.0.0.0` inside: set `webapp.host 0.0.0.0`, move the `ports:` entry to `gateway`, give it a sign-in provider, and pass `-f docker-compose.windows.yml`. As with upgrading, anything installed into the container's own filesystem is lost on recreate.
- The TUI uses the same supervised s6 gateway as its local backend, even with no messaging platform configured: an interactive `--tui` launch starts the registered s6 gateway and waits for readiness. Named profiles attach to the root gateway; only profiles with `gateway.standalone: true` use their own slot. Client startup never installs a service or bypasses s6.
- Interactive containers (`docker run -it ... --tui` or `bash`): the entrypoint defaults to `S6_LOGGING=2` and `S6_CMD_USE_TERMINAL=1` so supervised output does not overwrite the screen; console output goes to `/run/uncaught-logs/current` (runtime storage, lost on restart/removal). Headless containers still forward service output to `docker logs`; explicit `S6_LOGGING` / `S6_CMD_USE_TERMINAL` take precedence.
- The image records Chromium's resolved executable in `/etc/hermes/chromium-executable-path` (read by Hermes when launching the browser); browser tools need shared memory (`--shm-size=1g`).
- Never run two gateway containers against the same data directory. A dashboard in a separate container requires a shared PID and network namespace (for example `network_mode: host`).
- NFS, CIFS/SMB and sshfs mounts are detected separately: a fresh database there starts in rollback (`DELETE`) journal mode unless `database.journal_mode` is set (`wal` forces WAL); an existing WAL database keeps WAL, logs a one-time startup warning with the `hermes sessions set-journal-mode delete` remedy, and is flagged by `hermes doctor`. Generic FUSE mounts are not classified (set `database.journal_mode: delete`).
- Unattended gateway and cron sessions enable the tool-loop `same_tool_failure` hard stop by default (`non_interactive_hard_stop_enabled`); interactive CLI, TUI, Desktop and ACP sessions stay warning-only there. A repeated identical call is steered (not run again, the turn continues) on every platform.
- Boot reconciler: a slot comes back only for agents whose recorded run intent is `running` (`desired_state`, written by `hermes gateway start`/`stop`; legacy `gateway_state` on older volumes); a non-standalone agent's slot stays down because its intent starts the root gateway that multiplexes it.
- `state.db` runs in WAL mode; bind mounts across a VM boundary (virtiofs, 9p/drvfs) can corrupt it. A fresh DB there uses rollback (`DELETE`) mode; for an existing one set `database.journal_mode: delete` or use a named volume (`-v hermes-data:/opt/data`). `hermes doctor` flags the issue.
- `/opt/hermes` is root-owned and read-only to the runtime user; mutable state belongs under `/opt/data`. The runtime user cannot apt-install; use a derived image (`FROM nousresearch/hermes-agent:latest`, `USER root`, `RUN apt-get ...`) for repeatable system dependencies.
- `PATH` (v1.0.2): root contexts (PID 1, cont-init and service scripts, root `docker exec`) resolve commands from root-owned directories only (`/opt/hermes/bin`, `/opt/hermes/.venv/bin`, then the system dirs). The `hermes` user's `~/.local/bin` (`/opt/data/.local/bin`: profile aliases, `pip --user`, `uv tool`) sits on the writable data volume, so only processes already running as `hermes` get it (the container's CMD after the privilege drop, the dashboard, supervised gateways, `docker exec <c> hermes ...` via the shim, non-root login shells). A direct, non-login `docker exec`, as root or `--user hermes`, does not find tools installed there by bare name: use a login shell as the `hermes` user (`docker exec -it -u hermes hermes bash -l`, then `work chat`, or `docker exec -u hermes hermes bash -lc 'work chat'`), the profile flag (`docker exec hermes hermes -p work chat`), or the absolute path (`docker exec -u hermes hermes /opt/data/.local/bin/<tool>`).
- Overriding `entrypoint:` drops the s6 supervision tree and the zombie reaper; add `init: true` (Compose) or `docker run --init`. Browser tools need `--shm-size=1g`.
- Permission denied: set `HERMES_UID`/`HERMES_GID` (or `PUID`/`PGID`) to the bind mount's owner. `docker exec hermes <cmd>` drops to the `hermes` user (UID 10000) automatically.
- Logs: per-profile gateway tee'd to `docker logs` and `${HERMES_HOME}/logs/gateways/<profile>/current`; boot reconciler at `${HERMES_HOME}/logs/container-boot.log`; generic logs via `docker exec hermes hermes logs --follow`.
- Upgrading: `docker pull nousresearch/hermes-agent:latest`, recreate the container; config-schema migrations run automatically with timestamped backups. Browser/resource guidance: minimum 1 GB memory, 2-4 GB recommended (2 GB+ with browser tools).
- Local inference servers: on a shared Docker network use the container name as host (`base_url: http://vllm:8000/v1`); on the host use `host.docker.internal` (macOS/Windows) or `--network host` (Linux; `-p` is ignored).

```yaml
model:
  provider: custom
  model: my-model
  base_url: http://vllm:8000/v1
  api_key: "none"
```
- v1.0.3: neither a main push nor a pull-request preview image (`vX.Y.Z-prN-<sha7>` or `…-desktop`, built for maintainers, not a release, may be deleted) advances `stable` / `latest`; only the full release promotion does.
- Source: https://hermesagent.com/docs/user-guide/docker (v1.0.3, retrieved 2026-12-13; some facts updated to v1.0.8 on 2026-12-23)

### Migration (v0.22 -> v0.23)

- Migration (v0.22 -> v0.23): per-profile s6 gateway slots moved from `/run/service/gateway-<name>/` to `/run/hermes-service/gateway-<name>/` (including `/command/s6-svstat /run/hermes-service/gateway-<name>` and the `02-reconcile-profiles` reconciler); the image's browser path file moved from `/etc/hermes/agent-browser-executable-path` to `/etc/hermes/chromium-executable-path`.

### v1.0.8 additions

- Remote clients use the gateway Webapp (port `9120`): configure Nous Portal OAuth (recommended) and never port-forward it to the internet without TLS in front; username/password is for offline or isolated LANs only.
- On a host without a container, `hermes gateway run --listen HOST:PORT` (or `HERMES_GATEWAY_LISTEN`) sets the listener; the image's supervised gateway reads `webapp.host` / `webapp.port` from `config.yaml`.

## Related

- [profiles.md](./profiles.md)
- [multi-profile-gateways.md](./multi-profile-gateways.md)
