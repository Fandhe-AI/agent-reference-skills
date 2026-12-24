---
source: https://docs.cloud.google.com/iam/docs/google-identities
---

# Identity Management for Google Cloud (User, Workload, Agent Identities)

Methods for configuring identities that Google Cloud recognizes.

## Signature / Usage

Choosing a workload identity method by location:

```text
On Google Cloud:
  - Workload Identity Federation for GKE (Kubernetes service accounts, no impersonation needed)
  - Attached service accounts (default identity of the resource)
  - Short-lived service account credentials (OAuth 2.0 access tokens, OIDC ID tokens)
Outside Google Cloud:
  - Workload Identity Federation (credentials from an external IdP -> short-lived credentials)
  - Service account keys (last resort)
```

## Options / Props

| Category | Method | Summary |
|---|---|---|
| User | Cloud Identity / Google Workspace accounts | Managed user accounts |
| User | Federation via Cloud Identity or Workspace | External identities synced (for example with GCDS); users need two accounts |
| User | Workforce Identity Federation | External IdP sign-in; one account |
| Workload | Workload Identity Federation | IdP-provided identity (AWS, Azure, GitHub, GKE) |
| Workload | Service accounts | Grant access to the service account, workload uses it |
| Workload | Managed workload identities | Attested identities for Compute Engine mTLS; cannot authenticate to Google Cloud APIs |
| Agent | Agent identities | SPIFFE-based identity tied to an agent's lifecycle and hosting resource URI |

## Notes

- Granting a role to a Workspace email alias grants it to the primary email and reveals the primary email; you cannot grant to only the alias.
- Service account keys are a security risk; choose more secure alternatives, and validate externally sourced keys before use.
- Agent Identity ID tokens: an agent on Google Cloud can use its own identity (OIDC ID tokens) to authenticate to external services and to workloads hosted on Cloud Run or GKE. Generally available as of November 23, 2026; agents deployed to Compute Engine VMs are Preview.

### Regional and multi-regional endpoints for Agent Identity

Agent Identity and its auth manager have regional and multi-regional endpoints, for data residency and data sovereignty requirements. They are generally available in supported US regions and in the `us` and `eu` multi-regions as of December 8, 2026.

```text
https://agentidentity.LOCATION.rep.googleapis.com             (manage agent identities and auth providers)
https://agentidentitycredentials.LOCATION.rep.googleapis.com  (retrieve credentials, handle OAuth callbacks)
```

```bash
gcloud config set api_endpoint_overrides/agentidentity \
    https://agentidentity.LOCATION.rep.googleapis.com/
```

- The locations `us-east7` and `us-west8` are themselves Preview.
- TLS terminates in the endpoint's location, and a request succeeds only if the target resource is in that location. Only HTTPS is supported.
- A resource stays in its specified location whichever endpoint created it. The global endpoint and the matching regional endpoint can both view and manage it.
- A 3-legged OAuth auth provider gets a redirect URI on the credentials endpoint that matches the endpoint used to create it. If the hosts differ, `/oauthcallback` returns HTTP 400 with `Callback host mismatch`.
- The organization policy constraint `constraints/gcp.restrictEndpointUsage` can block requests to the global endpoint.

### Sources

- Source: https://docs.cloud.google.com/iam/docs/google-identities
- Source: https://docs.cloud.google.com/iam/docs/configure-regional-endpoints (retrieved 2026-12-24; the endpoint block lists the URL formats from its text, the `gcloud` command is verbatim)
- Source: https://docs.cloud.google.com/iam/docs/agent-identity-locations (retrieved 2026-12-24)
- Source: https://docs.cloud.google.com/iam/docs/auth-agent-own-identity-external (retrieved 2026-12-24)
- Source: https://docs.cloud.google.com/iam/docs/release-notes (November 23 and December 8, 2026)
- Retrieved 2026-11-14 unless noted. Content CC BY 4.0; code samples Apache 2.0.

## Related

- [groups-best-practices.md](./groups-best-practices.md)
- [workload-identity-federation-best-practices.md](../federation-credentials/workload-identity-federation-best-practices.md)
- [managed-workload-identities.md](../federation-credentials/managed-workload-identities.md)
