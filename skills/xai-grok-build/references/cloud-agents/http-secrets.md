---
source: https://docs.grok.com/build/agents-window/cloud-agent/http-secrets
---

# HTTP secrets

HTTP secrets keep API tokens and other HTTP credentials off the Cloud Agent VM. Inside the VM, environment variables hold inert placeholders; the egress proxy outside the VM replaces the placeholder with the real credential when a request carrying it reaches the configured host.

## Signature / Usage

Inside the VM, pass the placeholder environment variable to your HTTP client as if it were the real credential:

```bash
# Bearer
curl -H "Authorization: Bearer $VENDOR_API_TOKEN" https://api.vendor.example.com/v1/status

# Basic
curl -u "$ARTIFACT_REGISTRY_USERNAME:$ARTIFACT_REGISTRY" https://registry.acme.example.com/packages

# Custom header
curl -H "X-Api-Key: $ACME_API_KEY" https://api.acme.example.com/v1/projects
```

## Options / Props

| Scheme | Outgoing header | Environment variables in VM | Requirements |
| :--- | :--- | :--- | :--- |
| `Bearer` | `Authorization: Bearer <value>` | `$NAME` | Value required. |
| `Basic` | `Authorization: Basic base64(<username>:<password>)` | `$NAME` and `$NAME_USERNAME` | Username required (1-255 printable ASCII characters, no `:`). Password optional. |
| `Custom header` | `<Header-Name>: <prefix><value>` | `$NAME` | Header name required (1-128 HTTP token characters). Optional prefix up to 64 printable ASCII characters (no leading space or `{{`). |

## Notes

- Source: https://docs.grok.com/build/agents-window/cloud-agent/http-secrets (retrieved 2026-12-10)
- Early access: rolling out to early-access teams; request access via support@x.ai or your Grok Build account team.
- Flow: add the secret in the Cloud Agents dashboard (https://grok.com/dashboard/cloud-agents/secrets, or an environment's **Secrets** tab) with variable name, host, scheme, and value. A managed Linux Cloud Agent gets a placeholder `cursor-http-secret-<26 base32 characters>`; the real value never enters the VM. If the agent prints, logs, commits, or sends the variable to another domain, only the placeholder is exposed.
- The egress proxy terminates TLS only for hosts with an HTTP secret rule, using a managed interception CA in the VM trust store; other traffic stays end-to-end encrypted. Clients that pin TLS certificates for that host fail verification.
- Add: **New HTTP secret**, choose **Bearer**, **Basic**, or **Custom header**, enter **Name** and exact **Host** (for example `api.vendor.example.com`), check **Sent as**, enter the value, **Add secret**. **View details** shows name, scheme, host, header format, and placeholders (read-only viewers too). Scheme and host are immutable and an HTTP secret can't be converted to another type; delete and recreate instead. **Migrate to HTTP secret** converts an existing runtime secret or environment variable (not build secrets).
- Validation: host is an exact FQDN (1-253 characters, at least two labels; no wildcards, IP literals, schemes, ports, or paths); values are 1-4,096 printable ASCII characters with no leading or trailing space and the formatted header stays within 4,096; custom header names can't be `host`, `content-length`, `transfer-encoding`, `connection`, `keep-alive`, `te`, `trailer`, `upgrade`, or any `proxy-*`. HTTP secrets apply to all repositories in their scope; bulk **Change repositories** is disabled for them.
- Network: works under every access mode; in **Default + allowlist** and **Allowlist only** the host must also be on the allowlist. Precedence: environment secrets override personal, personal override team.
- Limitations: managed Linux Cloud Agents only (not Windows VMs); excluded from environment and Dockerfile builds (use Build Secrets or runtime secrets); excluded from Self-Hosted Machines `--sync-dashboard-secrets`; running agents keep the secrets they started with; the Cloud Agents API can't create or update them (`GET /v1/secrets` lists them with `type: "http_secret"`, `DELETE` removes them, `PUT` rejects them).
- Distinct from Claude Code, OpenAI Codex, and OpenCode secrets handling; this page describes Grok Build Cloud Agents only. The placeholder prefix retains a Cursor name as in the source.

## Related

- [security-network.md](./security-network.md)
- [security.md](./security.md)
- [identity-oidc.md](./identity-oidc.md)
- [settings.md](./settings.md)
