---
source: https://docs.cloud.google.com/kubernetes-engine/security/about-agent-identity
---

# About Agent Identity for GKE

Agent Identity gives AI agent workloads on GKE an attested, short-lived identity based on the SPIFFE standard, with per-Pod X.509 credentials and certificate-bound tokens. It is generally available since 2026-12-16 and needs Workload Identity Federation for GKE enabled in the cluster.

## Signature / Usage

### SPIFFE ID of an agent

```text
spiffe://TRUST_DOMAIN/resources/container/projects/PROJECT_NUMBER/locations/CONTROL_PLANE_LOCATION/clusters/CLUSTER_NAME/ns/NAMESPACE/sa/SERVICEACCOUNT_NAME
```

`TRUST_DOMAIN` is `agents.global.org-ORGANIZATION_ID.system.id.goog` for projects in an organization, or `agents.global.proj-PROJECT_NUMBER.system.id.goog` for projects without one. All Pods of a managed workload, such as a Deployment, share the SPIFFE ID.

### IAM principal identifiers

All agents in a trust domain:

```text
principalSet://TRUST_DOMAIN/*
```

A single agent:

```text
principal://TRUST_DOMAIN/resources/container/projects/PROJECT_NUMBER/locations/CONTROL_PLANE_LOCATION/clusters/CLUSTER_NAME/ns/NAMESPACE_NAME/sa/SERVICEACCOUNT_NAME
```

## Options / Props

### Pod annotations and labels

| Key and value | Where | Effect |
| --- | --- | --- |
| `iam.gke.io/identity: "spiffe://TRUST_DOMAIN/*"` | Pod specification (annotation) | Assigns the Pods a SPIFFE ID from the trust domain |
| `iam.gke.io/inject-podcertificates: "true"` | Pod specification (annotation) | Adds the credential bundle and trust bundle to each Pod; without it you can't get Pod-bound access tokens. Recommended for all agent workloads |
| `registry.gke.io/functional-type: "AGENT"` | `metadata.labels` of a Deployment | Registers the agent in Agent Registry; Deployments only |
| `iam.gke.io/spiffe-identity-type: "agent-identity"` | Pod specification (annotation) | Indicates that the agent uses Agent Identity; required when the `AGENT` label is set |

### Credentials in each Pod

| File | Content |
| --- | --- |
| `x509.credential-bundle.private-key.pem` | X.509 certificate chain with the SPIFFE ID (expires in 24 hours) and the Pod's private key |
| `TRUST_DOMAIN.spiffe-trust-bundle.pem` | Root CA trust bundle, for mTLS between agents in the same trust domain |

### Access tokens

| Type | Behavior |
| --- | --- |
| Bound | Tied to the Pod's X.509 certificate; usable only over mTLS connections authenticated with it. Always uses the `https://www.googleapis.com/auth/cloud-platform` scope |
| Unbound | Not tied to a Pod; works over non-mTLS connections and is more exposed to token replay |

To get unbound tokens while keeping the certificates, set the environment variable `GOOGLE_API_ENABLE_RUNTIME_BOUND_TOKEN` to `false`. This applies to the whole process and to both access and ID tokens, and peer agents that require bound ID tokens reject unbound ones. Also set `GOOGLE_API_USE_CLIENT_CERTIFICATE` to `false` to stop client libraries from routing requests to mTLS endpoints.

### ID token format

| Format | Content | Default in Google authentication libraries |
| --- | --- | --- |
| Full (`format=full`) | Includes the `gcp_workload` claim (project, location, Pod UID and resource name) and the `container` claim (cluster name, namespace) | Bound ID tokens (Java and Python; can't be changed); unbound ID tokens in languages other than Java |
| Standard | Without these claims | Unbound ID tokens in Java (can be changed) |

Bound ID tokens also carry `cnf.x5t#S256`, the fingerprint of the Pod's leaf certificate.

### Compared with Workload Identity Federation for GKE

| Characteristic | Agent Identity | Workload Identity Federation for GKE |
| --- | --- | --- |
| Recommended for | Autonomous workloads such as AI agents | Deterministic microservices such as web servers, APIs and batch jobs |
| Access tokens | Can be bound to per-Pod certificates | Not bound to Pod identities |
| Access token scopes | Bound tokens: `cloud-platform` only | Custom scopes supported |
| ID tokens | Available | Only when the Kubernetes ServiceAccount impersonates an IAM service account |

## Notes

- Versions: the page requires GKE 1.37.2-gke.1803000 or later. The release notes say new clusters need 1.37.3-gke.1094000 or later in the Rapid channel, or 1.37.2-gke.1803000 or later in the Regular and Extended channels.
- Limitations: Linux node pools only; automatic bound tokens only with `google-auth` 2.61.0 or later (Python) or `google-auth-library-oauth2-http` 1.55.0 or later (Java; with GAX-based Cloud Client Libraries also GAX 2.88.0 or later). Some Cloud Client Libraries don't route to mTLS endpoints automatically, so requests with bound tokens can fail with HTTP `401` or gRPC `UNAUTHENTICATED`.
- Certificate rotation: GKE rotates Pod certificates before they expire. A client that loads the certificate only once fails with HTTP `401` or gRPC `UNAUTHENTICATED` on requests with bound tokens after the next rotation; test the client for more than 24 hours.
- Agent-to-agent calls: the caller sends an ID token whose `aud` is the receiving agent's endpoint in the `Authorization: Bearer` header, and the receiver validates it with the public keys of the agent identity pool. IAM isn't checked in this flow. Bound ID tokens work only within one trust domain.
- External services: the Agent Identity auth manager handles 3-legged OAuth (on behalf of a user), 2-legged OAuth (as the agent) and API keys.
- Allow, deny and Principal Access Boundary policies all accept agent principal identifiers.
- Agent Registry, Agent Gateway and the auth manager as products are covered by `gcp-agent-platform`.
- Source: https://docs.cloud.google.com/kubernetes-engine/docs/release-notes (2026-12-16 entry; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/kubernetes-engine/security/about-agent-identity (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [workload-identity-concepts.md](./workload-identity-concepts.md)
- [workload-identity.md](./workload-identity.md)
- [iam.md](./iam.md)
