# Webapp Authentication

Remote sign-in for the Hermes gateway Webapp and remote Desktop connections: Nous Portal OAuth, username/password, deployment session tokens and self-hosted OIDC.

## Signature / Usage

Recommended for all remote access: Nous Portal OAuth behind Tailscale Serve, Cloudflare Tunnel or a TLS reverse proxy, with the Webapp kept on loopback. Never directly port-forward port `9120` to the public internet without a reverse proxy or tunnel terminating SSL/TLS in front of it.

```bash
hermes auth add nous            # sign in to Nous Portal (recommended auth)
hermes webapp register --public-url https://<your-hostname>
hermes webapp --host 127.0.0.1 --port 9120 --no-open   # keep loopback when the tunnel/proxy runs on this machine
hermes gateway restart --detach # reload public_url & OAuth registration if 9120 was already running
hermes webapp --status          # confirm: Serving at ...
```

Tailscale Serve (tailnet-only HTTPS):

```bash
tailscale serve status                  # check existing port-443 routes first
tailscale serve --bg 9120               # prints https://<machine>.<tailnet>.ts.net/ -> http://127.0.0.1:9120
hermes auth add nous                    # if not already logged into Nous Portal
hermes webapp register --public-url https://<machine>.<tailnet>.ts.net
hermes webapp --host 127.0.0.1 --port 9120 --no-open
hermes gateway restart --detach         # reload public_url & OAuth registration if 9120 was already running
hermes webapp --status                  # confirm: Serving at ...
```

Direct LAN with Nous Portal (local network only; only if you cannot run a tunnel or TLS proxy, and never port-forward `9120`):

```bash
hermes auth add nous            # if not already logged into Nous Portal
hermes webapp register --lan
hermes webapp --host 0.0.0.0
```

Username and password (discouraged; last resort on an isolated or offline LAN where OAuth/OIDC is unavailable, never on an internet-facing host; `0.0.0.0` serves plain HTTP, so traffic is not protected in transit):

```bash
hermes webapp password --username admin
hermes webapp --host 0.0.0.0
```

Self-hosted OIDC (register a public PKCE (S256) client with redirect URI `https://hermes.example.com/auth/callback`):

```yaml
webapp:
  enabled: true
  host: 127.0.0.1     # keep loopback when the TLS proxy or tunnel runs on this machine
  port: 9120
  public_url: "https://hermes.example.com"

dashboard:
  oauth:
    provider: self-hosted
    self_hosted:
      issuer: "https://auth.example.com/application/o/hermes/"
      client_id: "hermes-webapp"
```

Then restart the gateway and run `hermes webapp --host 127.0.0.1 --port 9120 --no-open`. For local testing, the redirect URI is `http://localhost:9120/auth/callback`.

When the tunnel or reverse proxy connects from another container or host (not loopback), bind `--host 0.0.0.0` (or the LAN IP) and list the proxy as trusted:

```yaml
dashboard:
  trusted_proxies:
    - "172.20.0.5"        # exact proxy IP, or a bounded CIDR such as "172.20.0.0/24"
```

Verify the gate:

```bash
hermes webapp --status
curl -s http://<host>:9120/api/status | jq '.auth_required, .auth_providers'
# true
# ["nous"]      # or ["basic"], ["self-hosted"], ["session-token"]
```

**Hermes Cloud** in Nous Portal is a managed Hermes instance that needs no tunnel, TLS proxy or OAuth registration.

## Options / Props

| Provider | Use for | Accounts it admits |
|---|---|---|
| Nous Research (`nous`, OAuth) | Recommended default for all remote access: Tailscale Serve, Cloudflare Tunnel, TLS reverse proxies, Hermes Mobile and Hermes Desktop | One: the Nous account that registered this Webapp |
| Username and password (`basic`) | Discouraged; last resort on an isolated or offline LAN, never on an internet-facing host | One: the configured username |
| Self-hosted OIDC (`self-hosted`) | Your own OpenID Connect IdP (Keycloak, Authentik, Zitadel, Authelia, Auth0, Okta, Google, ...) | Every account your IdP lets into the app |
| Deployment session token (`session-token`) | Secret-managed, token-only deployments and headless remote Desktop connections | One provisioned token |
| Third-party provider plugin | Custom `DashboardAuthProvider` | Unknown unless the plugin sets `single_account = True` |

| `hermes webapp register` flag | Description |
|---|---|
| `--lan` | Register for LAN / Tailscale (`http://<ip>:<port>/auth/callback`); sets `webapp.enabled: true` and `webapp.host: 0.0.0.0` (an existing specific IP is kept), clears `webapp.public_url` |
| `--public-url URL` | Register `<public_url>/auth/callback`; sets `webapp.enabled: true` and `webapp.public_url` |
| `--redirect-uri URI` | Register an explicit `http(s)://.../auth/callback` URL; also sets `webapp.public_url` for non-loopback `https://` callbacks |
| `--name NAME` / `--portal-url URL` | Optional label in Nous Portal / Portal base URL override |
| (no target flag) | Auto-detect from `webapp.public_url`, else a specific `webapp.host`, else the LAN IPv4 address + `webapp.port` (default `9120`) |

| Env var | Overrides |
|---|---|
| `HERMES_DASHBOARD_OAUTH_CLIENT_ID` / `HERMES_DASHBOARD_PORTAL_URL` | `dashboard.oauth.client_id` (`agent:{instance_id}`) / `dashboard.oauth.portal_url` |
| `HERMES_DASHBOARD_BASIC_AUTH_USERNAME` / `_PASSWORD_HASH` / `_PASSWORD` / `_SECRET` / `_TTL_SECONDS` | `dashboard.basic_auth.*` (plaintext `_PASSWORD` wins over a config `password_hash`) |
| `HERMES_DASHBOARD_OIDC_ISSUER` / `_CLIENT_ID` / `_CLIENT_SECRET` / `_SCOPES` | `dashboard.oauth.self_hosted.*` (default scopes `openid profile email`) |
| `HERMES_DASHBOARD_SESSION_TOKEN` | Deployment session token (`file:<path>` supported) |
| `HERMES_DASHBOARD_DRAIN_SECRET` | Drain provider bearer secret for `/api/gateway/drain` (min 256 bits) |

## Notes

- Loopback (`127.0.0.1`, `::1`, `localhost`) with no `webapp.public_url`: no sign-in gate; `hermes webapp` opens a private one-use link. Setting `webapp.host` to `0.0.0.0`, `::` or a LAN/Tailscale IP, or setting a non-loopback `webapp.public_url` (even with `webapp.host: 127.0.0.1`), engages the gate. There is no `--insecure` or unauthenticated public-bind mode; with no provider configured the gateway fails closed: the Webapp listener stays off (local native clients on loopback keep working), `hermes webapp --status` shows why, and a refusal that stops a gated listener from starting exits `78` (configuration; generated units use `RestartPreventExitStatus=78`) or `1` (a restart may register a provider). The gateway reads provider settings from its own environment, `~/.hermes/.env`, `~/.hermes/config.yaml` and `<gateway_home>/webapp/sign-in-registration.json`.
- One owner per Hermes: everyone who signs in acts as you (same chats, memory, tools, terminal). To give several people Hermes, give each their own agent (`hermes profile create <name>`; separate, not a sandbox) or, when data must be kept apart, their own instance (separate OS user, container, VM or machine); see SECURITY.md section 2.2. When the gate engages with a provider that can admit more than one account, the gateway logs a warning at startup, `hermes doctor` shows it under Dashboard Sign-in and Desktop's Web Access pane shows it; restrict the IdP app to your own account (Okta app assignment, Entra "Assignment required").
- Plain HTTP on another host loses secure-context APIs (Agent Screen viewer, microphone, clipboard reads, notifications); serve over HTTPS via `webapp.public_url` or reach `127.0.0.1` over an SSH tunnel.
- Nous: `hermes webapp register` stores the registration in `<gateway_home>/webapp/sign-in-registration.json` (never touches `HERMES_DASHBOARD_OAUTH_CLIENT_ID` in `.env`; Desktop's Settings -> Machines -> Web access writes the same file). Manage clients at https://portal.nousresearch.com/local-dashboards. `dashboard.oauth.token_leeway` (default `60`; `0` strict) is the JWT clock-skew tolerance. OAuth contract v1: authorization-code grant with PKCE (`S256`), 15-minute access tokens.
- Basic is a single shared credential with no external identity provider or MFA.
- Basic: sessions are HMAC-signed tokens (stdlib `scrypt` hashing), bound to the username and password so changing either ends every session. `hermes webapp password` writes `username`, a `password_hash` and a signing `secret` under `dashboard.basic_auth` and re-enables the bundled `basic` plugin; restart the gateway afterwards. `--password-stdin` reads the first stdin line (pipe or file, UTF-8, max 1024 bytes); use `-p <profile>` for a standalone agent's own gateway (`hermes -p default webapp password` for the default home). Set an explicit `secret` (e.g. `openssl rand -base64 32`) in Docker/systemd, otherwise every session is logged out on restart. `/auth/password-login` is rate-limited per client IP (default 10 per minute, then `429`) and returns one generic `401`.
- Session token: no browser login flow; REST accepts `X-Hermes-Session-Token` or `Authorization: Bearer` (Bearer wins; only this provider accepts the dedicated header) and WebSockets use `/api/ws?token=`. Disable with `dashboard.session_token_auth.enabled: false`. No per-user identity; prefer Nous or OIDC for browser access or internet-facing hosts.
- Self-hosted OIDC: discovery from `{issuer}/.well-known/openid-configuration`; public PKCE and confidential (`client_secret`, layered on PKCE; keep it in `.env`) clients; ID token (`RS256` / `ES256`) verified against `jwks_uri` with `iss` / `aud` pinned and `id_token_leeway` (default `60`); endpoints must be HTTPS (loopback `http://` allowed for local development). `user_id` comes from `sub`, `email` from `email`, display name from `name` / `preferred_username` / `nickname` / `email`.
- Public URL: use `webapp.public_url`; the gateway Webapp never reads `dashboard.public_url` or `HERMES_DASHBOARD_PUBLIC_URL` (those apply only to the deprecated standalone `hermes dashboard` / `hermes serve`). It must be a valid `http://` or `https://` URL with no credentials, query or fragment (otherwise the listener stays off); OAuth callbacks use `<webapp.public_url>/auth/callback` verbatim, its host (and non-default port) joins the `Host` / `Origin` allowlist (no wildcards), and alias hostnames redirect to the `webapp.public_url` host at sign-in.
- `dashboard.trusted_proxies`: loopback proxies are trusted automatically; proxies in another container or host must be listed by exact IP or a bounded CIDR (`*`, `0.0.0.0/0`, `::/0` rejected). Only trusted peers may supply `X-Forwarded-Proto` (the `Secure` cookie flag) and `X-Forwarded-For` (rate limits, audit IPs).
- Tailscale: if Serve or HTTPS certificates are not yet enabled on your tailnet, `tailscale serve` prints a one-click browser approval link (MagicDNS is on by default on new tailnets). Use `tailscale serve`, never `tailscale funnel` (Funnel exposes the endpoint to the public internet). Enabling Tailscale HTTPS certificates records your `*.ts.net` hostname in public Certificate Transparency logs.
- Cloudflare Tunnel setup: needs a Cloudflare account and a domain using Cloudflare DNS (without a domain, use Tailscale Serve). In the Cloudflare dashboard create a tunnel under **Networking → Tunnels**, run its install commands on the Hermes host, then add a **Published application** route for your hostname with **Service URL** `http://127.0.0.1:9120`. `cloudflared` on the same host is trusted automatically (loopback); list it in `dashboard.trusted_proxies` only when it runs on another machine or container.
- Cloudflare Tunnel: use a named tunnel, not a quick tunnel (`cloudflared tunnel --url …` URLs rotate and break the registered OAuth callback). Do not put Cloudflare Access in front of the Webapp route if you connect from Hermes Mobile or Hermes Desktop. Register the public hostname with `hermes webapp register --public-url`. See [Hermes Mobile](../user-guide/mobile.md).
- `/api/status` adds `bound_host` (the address this listener bound) and `auth_provider_issuers` (each provider in `auth_providers` mapped to its public client id, `null` when it has none) only for a direct local request (loopback peer, one loopback `Host` header, no proxy headers). This proves a direct local connection, not that the caller is on this machine: a same-machine relay that presents `localhost` and adds no forwarding header looks the same.
- A provider's `name` is read once at registration and stays its name (a name that is not a string: the provider is ignored with a warning and the rest of the plugin still loads). Hermes writes the provider name, post-login target and native-app handle into its PKCE cookie itself, ignoring those fields in a `start_login` payload, and sets `provider` on every accepted `Session` / `TokenPrincipal` to that name by copying it with `dataclasses.replace`, so return those classes themselves (a subclass works only if its constructor accepts every dataclass field as a keyword).
- Override the read-only `issuer_id` property (default `None`) to report a public OAuth client id; never return a secret from it. A property that raises reports `null`.
- Cookies: `hermes_session_at` (token TTL: 15 min for Nous, 12 h default for basic; `HttpOnly`, `SameSite=Lax`), `hermes_session_pkce` (10 minutes; `SameSite=None; Secure` over HTTPS), `hermes_session_rt` (refresh token TTL; omitted when the provider issues none). All use `Path=/`.
- Logout: sign out from the Webapp UI (`POST /auth/logout`), or `hermes webapp --sign-out` on the host to close active Webapp sockets (including Agent Screen viewers), revoke one-use loopback links and force every browser signed in through the gate to sign in again (native Desktop / mobile apps that signed in on their own stay signed in). Audit log: JSON lines in `$HERMES_HOME/logs/dashboard-auth.log` with tokens, codes and the `Authorization` header redacted.
- Custom providers: a plugin registers a `DashboardAuthProvider` subclass with `ctx.register_dashboard_auth_provider(...)`; `supports_password = True` + `complete_password_login(*, username, password)` for a password provider (LDAP, credentials DB), `supports_token` + `verify_token(token=...)` for service-to-service bearer auth (the bundled drain provider), `supports_peer_pass` + `verify_peer_pass(token=...)` for peer passes on `/api/peer/<path>` (scopes `agents:message` and `agents:control`; `/api/status` advertises `peer_access`), `revoke_access_session`, `refresh_reuse_detection = False`, `issued_to_native_app(token=...)` and `single_account = True`.
- Keycloak worked example (Keycloak 26+ dev container importing a `hermes` realm with a public `hermes-webapp` client, redirect URI `http://localhost:9120/auth/callback`): `hermes config set webapp.public_url http://localhost:9120`, `hermes config set dashboard.oauth.provider self-hosted`, `hermes config set dashboard.oauth.self_hosted.issuer http://localhost:8080/realms/hermes`, `hermes config set dashboard.oauth.self_hosted.client_id hermes-webapp`, `hermes webapp --host 0.0.0.0 --port 9120 --no-open`; the realm JSON is not reproduced here (see the official page).
- v1.1.1: for the standalone dashboard, a proxy that rewrites `Host` must set `X-Forwarded-Host` (and `X-Forwarded-Proto` when terminating TLS) or you must set `dashboard.public_url`. Peer permission `agents:files` covers `/api/peer/files` only (not included in `agents:control`; up to 100 MB; credential file names such as `.env` refused; give it only to callers you trust with the agent). `GET /api/status` advertises `peer_access` (`0` with no provider; issuers require `>= 1`, or `>= 2` for `agents:files`); file requests log `peer_file` events.
- Source: https://hermesagent.com/docs/user-guide/features/webapp-auth (v1.0.8, retrieved 2026-12-23; condensed; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24; v1.0.8 -> v1.1.1 differences applied 2026-12-26)

## Related

- [Web Dashboard](./web-dashboard.md)
- [Nous Portal](../integrations/nous-portal.md)
