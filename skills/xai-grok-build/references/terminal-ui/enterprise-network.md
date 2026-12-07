---
source: https://docs.grok.com/build/enterprise
---

# Enterprise: network requirements

Hosts, TLS and proxy behavior for the Grok Build TUI (`grok`). All connections use HTTPS (port 443). If your organization also uses the Agents Window, allow the combined list from the Agents Window enterprise page.

## Signature / Usage

Snippet taken from https://docs.grok.com/build/settings/reference

```text
HTTPS_PROXY
HTTP_PROXY
NO_PROXY
```

## Options / Props

### Required

These hosts are needed for core functionality:

| Host | Purpose |
| --- | --- |
| `cli-chat-proxy.grok.com` | Inference proxy, settings |
| `auth.x.ai` | OAuth2/OIDC authentication |

If using enterprise OIDC, also allow your IdP's domain (e.g., `login.microsoftonline.com`).

### Additional

These hosts support additional features and can be blocked without affecting core authentication and inference:

| Host | Purpose | Impact if blocked |
| --- | --- | --- |
| `api.x.ai` | Grok API (direct API-key path) | Only needed when using `api_key` auth instead of the inference proxy |
| `code.grok.com` | Remote session sync, sharing, WebSocket relay | Sessions stay local-only; share links unavailable |
| `assets.grok.com` | Profile images, UI assets | User avatars won't load; no functional impact |
| `x.ai` | CLI binary downloads via `curl \| bash` install script | The documented install commands fetch the script from `x.ai` and fail. Fetch it from `https://storage.googleapis.com/grok-build-public-artifacts/cli/unified/install.sh` (or `install.ps1` on Windows) instead |
| `storage.googleapis.com` | Fallback CDN for CLI binaries | Only needed if `x.ai` is unreachable during `curl \| bash` install |

## Notes

- The `x.ai` and `storage.googleapis.com` hosts are only needed for the shell-script installer and in-app `grok update`. If you distribute the CLI through your own software deployment tooling, neither host is required.
- TLS: all connections use TLS 1.2 or TLS 1.3, enforced by `rustls` (no OpenSSL dependency). Root certificates are loaded from the OS trust store. There is no option to disable TLS. For TLS-inspecting proxies, install the proxy's CA certificate into the OS trust store.
- Proxy support: the CLI honors standard proxy environment variables (`HTTPS_PROXY`, `HTTP_PROXY`, `NO_PROXY`). The HTTP connection pool keeps idle connections open for 90 seconds by default (`GROK_POOL_IDLE_TIMEOUT_SECS`), and inference requests use SSE streaming where the per-chunk idle timeout defaults to 600 seconds. Set proxy idle timeouts to at least 10 minutes to avoid premature disconnects during long model responses.
- Source: https://docs.grok.com/build/enterprise (retrieved 2026-12-07)

## Related

- [Enterprise configuration](./enterprise-configuration.md)
- [Enterprise authentication](./enterprise-authentication.md)
- [Environment variables](https://docs.grok.com/build/settings/reference#environment-variables)
