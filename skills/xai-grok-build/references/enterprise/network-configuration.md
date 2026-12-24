---
source: https://docs.grok.com/build/agents-window/enterprise/network-configuration
---

# Network configuration

Configure proxies and firewalls so Grok Build (Agents Window) can reach backend services and AI providers, and review the encryption requirements.

## Signature / Usage

Test basic connectivity (shows which SSL certificate is in use; you should see Amazon RSA, and if you see your proxy provider such as Zscaler, SSL inspection is active):

```bash
curl -v https://api2.cursor.sh |& grep -C1 issuer:
```

Test HTTP/1.1 streaming (output should appear line by line over 5 seconds; all at once after 5 seconds means your proxy is buffering streaming responses):

```bash
echo -ne "\x0\x0\x0\x0\x11{\"payload\":\"foo\"}" | \
  curl --http1.1 -No - -XPOST \
  -H "Content-Type: application/connect+json" \
  --data-binary @- \
  https://api2.cursor.sh/aiserver.v1.HealthService/StreamSSE
```

Test HTTP/2 bidirectional streaming (output should appear once per second; buffered for 5 seconds means no HTTP/2 bidirectional streaming support):

```bash
(for i in 1 2 3 4 5; do \
  echo -ne "\x0\x0\x0\x0\x12{\"payload\":\"foo$i\"}"; \
  sleep 1; \
done) | curl -No - -XPOST \
  -H "Content-Type: application/connect+json" \
  -T - \
  https://api2.cursor.sh/aiserver.v1.HealthService/StreamBidi
```

## Options / Props

### Domain patterns to allowlist (IP allowlisting)

Rather than IP lists (which can change), allow these domain patterns: `*.cursor.sh`, `*.cursor-cdn.com`, `*.cursorapi.com`, `*.cursorvm.com`, `*.*.cursorvm.com`.

If your firewall mandates granular subdomain allowlists without wildcards:

| Host | Used for |
| --- | --- |
| `api2.cursor.sh` | Most API requests |
| `api5.cursor.sh` | Agent requests; also network access layer (NAL) requests |
| `api3.cursor.sh` | Tab requests (HTTP/2 only) |
| `repo42.cursor.sh` | Codebase search (HTTP/2 only) |
| `api4.cursor.sh`, `us-asia.gcpp.cursor.sh`, `us-eu.gcpp.cursor.sh`, `us-only.gcpp.cursor.sh` | Tab requests depending on your location (HTTP/2 only) |
| `adminportal42.cursor.sh` | Configure SSO and domain verification |
| `marketplace.cursorapi.com`, `cursor-cdn.com`, `marketplace.cursor-cdn.com`, `downloads.cursor.com`, `anysphere-binaries.s3.us-east-1.amazonaws.com` | Client updates and extension marketplace downloads |
| `agent.api5.cursor.sh`, `agentn.api5.cursor.sh`, `agent.us.api5.cursor.sh`, `agentn.us.api5.cursor.sh`, `agent.global.api5.cursor.sh`, `agentn.global.api5.cursor.sh` | Subdomains also used for NAL requests |
| `authenticate.cursor.sh` | Authorization endpoint |
| `authenticator.cursor.sh` | Auth UI and login webview; fallback sign-in page during the transition |
| `accounts.spacexsi.com` | New sign-in page (`accounts.x.ai` also serves it during the transition) |
| `prod.authentication.cursor.sh` | Production token issuer |
| `authentication.cursor.sh` | JWT issuer (backend) |
| `agent-stores.s3.us-east-1.amazonaws.com`, `agent-stores.s3.amazonaws.com` | Sync skills and agent files (not matched by the patterns above) |
| `cursor.blob.core.windows.net` | Remote SSH server download for Windows remote hosts (Linux and macOS remote hosts use `downloads.cursor.com`) |

### Domains to exclude from SSL inspection

- `.cursor.sh`
- `cursor-cdn.com`, `*.cursor-cdn.com`
- `marketplace.cursorapi.com`
- `authenticate.cursor.sh`
- `authenticator.cursor.sh`
- `*.cursorvm.com`
- `*.*.cursorvm.com`
- `cursor.com` and `*.cursor.com` (`cursor.com/dashboard` links, Cloud Agents at `cursor.com/agents`, and code review pages)
- `grok.com` (Grok Dashboard at `grok.com/dashboard`)

Sign-in also uses `accounts.spacexsi.com` and related auth hosts, plus `accounts.x.ai` during the transition; exclude those too.

## Notes

- The official page also has a Combined network allowlist covering the Agents Window, the Grok Build TUI, and the documentation hosts (all HTTPS on port 443; exclude them from TLS inspection or streaming stalls); see [overview.md](./overview.md#network-allowlist).
- HTTP/2 vs HTTP/1.1: Grok Build uses HTTP/2 bidirectional streaming by default. Some enterprise proxies (Zscaler is the most widely used with this limitation) don't support it; Grok Build automatically falls back to HTTP/1.1 Server-Sent Events (SSE) mode, designed to work with Zscaler and similar proxies.
- SSL inspection and DLP is one of the most common enterprise deployment blockers (timeouts, slowness, errors in Agent). Both `cursorvm.com` patterns are required for Grok Bot because hosted computers use nested hostnames. Apply exclusions to off-network and roaming profiles too. If policy requires SSL inspection on all traffic, the proxy must support HTTP/2 bidirectional streaming (or the HTTP/1.1 fallback), SSE passthrough without buffering, long-running connections without forced timeouts, and disabling response buffering for streaming content types.
- Gateways that scan downloads: the web app at `cursor.com` streams agent conversations and code review data as long-lived compressed binary responses; a secure web gateway can hold the whole body until the connection closes (over ten minutes). Symptoms: agents stay on "Loading…" at `cursor.com/agents` while the Agents Window works; a `StreamConversation` request under `/api/connect-proxy/` with no status code; the page renders after ten minutes or more; works immediately with the gateway client off. Fix by excluding `cursor.com` and `*.cursor.com` from TLS inspection and file scanning. For Cloudflare Zero Trust, any one of: (1) Gateway → Firewall policies → HTTP: a **Do Not Inspect** policy for `cursor.com` and `*.cursor.com` placed above other HTTP policies; (2) if TLS inspection must stay on, a **Do Not Scan** policy for `cursor.com` and exclude it from DLP profiles; (3) WARP device settings → Split Tunnels: add `cursor.com` to the exclude list.
- The remote host downloads the Remote SSH server itself; if it can't reach those hosts, Grok Build downloads the server on your machine and copies it over SSH. To always download locally, set `remote.SSH.localServerDownload` to `always`.
- Private connectivity (Enterprise): AWS PrivateLink and Cloudflare Tunnel for Cloud Agents, Bugbot, or backend services reaching private source control and package registries. No VPC peering or customer-facing Google Private Service Connect. Agents run in the editor or the Grok Build TUI inherit the machine's network configuration (security groups, firewall rules, DNS, VPN).
- Encryption: in transit, TLS 1.2 or higher, TLS for third-party AI providers, certificate pinning for critical services. At rest, AES-256, encrypted vector database storage, encrypted code storage for Cloud Agents (when enabled). Grok Build manages keys; enterprise customers can use CMEK.
- LLM gateways: custom gateways can add latency, rate limiting, and compatibility issues; Grok Build recommends its built-in hooks instead. Zero Data Retention does not apply when using your own API keys; data handling follows your AI provider's privacy policies.
- Cloud Agents run on Grok Build's infrastructure, not your local network. They can access public GitHub repositories, GitHub Enterprise Cloud repositories you've granted access to, GitHub Enterprise Server (self-hosted), on-prem and cloud-based GitLab, Bitbucket Cloud repositories, and public package registries. They cannot access resources behind your corporate firewall, on-premises GitHub Enterprise Server, or private package registries without internet access.
- Troubleshooting checklist: test connectivity to `api2.cursor.sh`; check whether SSL inspection is active; check whether download scanning is holding web streams; verify streaming with the curl tests; check firewall rules allow `*.cursor.sh` and related domains; review proxy logs; test from outside your network. Most issues stem from proxies buffering streaming responses.
- The Grok Build TUI's hosts, TLS, and proxy settings are at https://docs.grok.com/build/enterprise#network-requirements. To limit which organizations and teams can use Grok Build from this network, send the tenancy restriction header.
- Grok Build administration is a separate product from Claude Code administration (anthropic-claude-code-admin) and from OpenCode Console (opencode-console).
- Source: https://docs.grok.com/build/agents-window/enterprise/network-configuration (retrieved 2026-12-24)

## Related

- [Enterprise overview](./overview.md)
- [Tenancy restriction](./tenancy-restriction.md)
- [Endpoint security configuration](./endpoint-security.md)
- [Privacy and data governance](./privacy-and-data-governance.md)
- [LLM safety and controls](./llm-safety-and-controls.md)
