---
source: https://docs.cloud.google.com/apigee/docs/api-platform/security/tls-vars
---

# TLS flow variables

Applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately). During a request, Apigee can capture TLS connection information in flow variables that an API proxy can read for analysis and validation. For one-way TLS it captures the cipher and protocol; for two-way TLS it also captures client certificate details.

## Signature / Usage

### Enable two-way TLS on Apigee hybrid ingress

Add to the overrides file so the ingress requests a client certificate:

```yaml
virtualhosts:
  - name: internal
    minTLSProtocolVersion: "1.2" #optional
    maxTLSProtocolVersion: "1.2" #optional
    tlsMode: MUTUAL
    sslSecret: tls-certificates
```

### Read the variables in a proxy

Use the AssignMessage or JavaScript policy, or reference the variables in a `<Condition>` of a proxy or target flow, a `<Step>` or a `<RouteRule>` (for example, to route to different targets based on the SNI name of the client).

## Options / Props

### Variables for one-way and two-way TLS (Apigee and Apigee hybrid)

| Flow variable | Description |
|---|---|
| `tls.cipher` | The cipher used by the TLS connection |
| `tls.protocol` | The protocol used by the TLS connection |
| `tls.server.name` | The requested SNI server name |
| `tls.session.id` | The session identifier |

### Additional variables for two-way TLS (Apigee hybrid)

| Flow variable | Description |
|---|---|
| `tls.client.s.dn` | Subject Distinguished Name (DN) of the client cert |
| `tls.client.i.dn` | Issuer Distinguished Name (DN) of the client cert |
| `tls.client.raw.cert` | The client cert in PEM format |
| `tls.client.cert.serial` | Serial number of the client cert |
| `tls.client.cert.fingerprint` | SHA1 fingerprint of the client cert |
| `tls.session.id` | The session identifier |

## Notes

- Enabling mTLS applies only to Apigee hybrid; the ingress must be configured for two-way TLS before the client certificate variables are populated.
- Ingress TLS and mTLS on the Istio ingress are described on the hybrid "Configuring TLS and mTLS on the Istio ingress" page (`ingress-tls` in the hybrid install config category).
- Source inconsistency: the source names the "Istio ingress", while the hybrid v1.17 page it links (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/ingress-tls) describes the ingress gateway ("Use one-way TLS to secure API proxy endpoints on the ingress gateway."). That page also says: "If MCP is enabled in the cluster, the in-cluster MCP data plane also connects to the ingress gateway for this environment group. With `tlsMode: MUTUAL` alone, the ingress gateway requests a client certificate from the MCP data plane, which has none to present, so MCP tool calls to that environment group fail.", and that in Apigee hybrid `1.17.4` and later you add the `virtualhosts[].mcpMtls` block to the same entry. The overrides example above is kept as the source writes it.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/security/tls-vars (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The AssignMessage and JavaScript policy references and flow variable fundamentals are owned by `gcp-apigee`.

## Related

- [options-configuring-tls.md](./options-configuring-tls.md)
- [google-auth-overview.md](./google-auth-overview.md)
