---
source: https://antigravity.google/docs/enterprise#regional-endpoints
---

# Enterprise Regional Endpoints and Network Allowlists

Multi-region deployment endpoints, outbound hostnames to allowlist on TCP 443, and Private Service Connect for `us` / `eu` locations.

## Signature / Usage

Allowlist the endpoints over TCP port `443` for the Antigravity App, Antigravity CLI (`agy`), and Antigravity for IDEs. Regional multi-regional endpoints follow the pattern:

```text
*.<location>.rep.googleapis.com
```

### Regional endpoints

| Region | Location ID | Supported capabilities |
| --- | --- | --- |
| **Global** | `global` | Text generation, code inference, multimodal, image generation |
| **US** (Multi-region) | `us` | Text generation, code inference, multimodal |
| **EU** (Multi-region) | `eu` | Text generation, code inference, multimodal |

Image generation capabilities are currently available exclusively on **`global`** deployment endpoints.

### Network allowlists and mTLS endpoints

| Service and protocol | Allowed hostnames (TCP port 443) |
| --- | --- |
| **AI Developer Tools Orchestration: Global, US, EU** (Standard HTTPS) | `businessaicode.googleapis.com`, `businessaicode.us.rep.googleapis.com`, `businessaicode.eu.rep.googleapis.com` |
| **AI Developer Tools Orchestration** (Mutual TLS) | `businessaicode.mtls.googleapis.com` |
| **Vertex AI / Gemini Enterprise API: Global, US, EU** (Standard HTTPS) | `aiplatform.googleapis.com`, `aiplatform.us.rep.googleapis.com`, `aiplatform.eu.rep.googleapis.com` |
| **Vertex AI / Gemini Enterprise API** (Mutual TLS) | `aiplatform.mtls.googleapis.com` |
| **Discovery Engine: Global, US, EU** (Standard HTTPS) | `discoveryengine.googleapis.com`, `us-discoveryengine.googleapis.com`, `eu-discoveryengine.googleapis.com` |
| **Discovery Engine: Global, US, EU** (Mutual TLS) | `discoveryengine.mtls.googleapis.com`, `us-discoveryengine.mtls.googleapis.com`, `eu-discoveryengine.mtls.googleapis.com` |
| **Cloud Code Telemetry & Client Services** (Standard HTTPS) | `cloudcode-pa.googleapis.com` |

**Global endpoints required across all regions**: Even when using the `us` or `eu` multi-region location, the client connects to the global endpoints (`businessaicode.googleapis.com` and `cloudcode-pa.googleapis.com`) during sign-in to discover assigned licenses and load the model catalog before routing inference traffic to `*.<location>.rep.googleapis.com`. Ensure both global endpoints remain reachable for all regions.

### Private Service Connect (PSC) for regional endpoints

When you select the `us` or `eu` location, Antigravity connects to multi-regional endpoints (`*.<location>.rep.googleapis.com`), such as `businessaicode.us.rep.googleapis.com` and `aiplatform.us.rep.googleapis.com`.

Global Private Google Access VIPs (`private.googleapis.com` and `restricted.googleapis.com`) and global Private Service Connect (PSC) endpoints serve a single-level wildcard TLS certificate for `*.googleapis.com` that does not match multi-level `*.<location>.rep.googleapis.com` subdomains. If your network routes Google APIs privately through PSC, Private Google Access, or VPC Service Controls in the `us` or `eu` locations:

1. **Create a PSC regional endpoint**: Configure a Private Service Connect regional endpoint in your VPC for each multi-regional API you use in your selected region (`businessaicode.<location>.rep.googleapis.com`, and `aiplatform.<location>.rep.googleapis.com` when using pay-as-you-go billing or Application Default Credentials).
2. **Configure a private Cloud DNS zone**: Create a private Cloud DNS zone for each regional hostname (for example, `businessaicode.us.rep.googleapis.com.`) with an `A` record pointing to the reserved internal regional PSC IP address.
3. **Keep global endpoints routed through your global endpoint**: Route `businessaicode.googleapis.com` and `cloudcode-pa.googleapis.com` through your global PSC endpoint or Private Google Access configuration so initial license discovery and model catalog requests succeed.

## Notes

- Network, PSC, DNS and VPC Service Controls concepts are covered by the gcp-networking and gcp-security skills.
- Source: https://antigravity.google/docs/enterprise (retrieved 2026-12-07)

## Related

- [Enterprise sign-in](./enterprise-sign-in.md)
- [Enterprise administrator setup and troubleshooting](./enterprise-admin-and-troubleshooting.md)
