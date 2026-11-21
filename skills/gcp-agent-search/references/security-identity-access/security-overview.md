---
source: https://docs.cloud.google.com/gemini/enterprise/docs/security-overview
---

# Gemini Enterprise security overview

Overview of the identity, data security, privacy, compliance and network controls of Gemini Enterprise (formerly Agentspace), a Google-managed SaaS offering built on the Discovery Engine API.

## Signature / Usage

Workforce Identity Federation administrators hold powerful roles (see Notes). To inspect a workforce pool:

```bash
gcloud iam workforce-pools describe my-workforce-pool \
    --location=global
```

## Options / Props

### Supported authentication frameworks

| Framework | Note |
|---|---|
| Workforce Identity Federation | Recommended when you send data to Gemini Enterprise using a third-party connector. |
| Google Identity | — |
| Workload Identity Federation | — |

### Required Google Cloud APIs

| API |
|---|
| Gemini Enterprise Agent Platform API |
| Discovery Engine API |
| Cloud Storage API |
| Identity and Access Management (IAM) API |

## Notes

- Inbound traffic (user to service): all communication from a user's browser to Gemini Enterprise user-facing endpoints (such as `console.cloud.google.com`, `vertexaisearch.cloud.google.com`, and `notebooklm.cloud.google.com`), authentication endpoints (such as `auth.cloud.google`) and programmatic endpoints (such as `*.googleapis.com` and `*.clients6.google.com`) occurs over HTTPS on TCP port 443; your organization's firewalls must allow outbound connections from your user's network to these endpoints on this port.
- Outbound traffic (service to other endpoints): in certain agentic AI workflows, such as extensions or enterprise data grounding, Gemini Enterprise (or agents hosted on Agent Runtime) can initiate outbound connections. All outbound traffic originates from Google's internal IP address ranges, doesn't transit network infrastructure that you control, and uses encrypted channels (HTTPS/TLS).
- Data security: integrated with VPC Service Controls; default data encryption with CMEK, and support for External key manager (EKM) or hardware security module (HSM) (see the CMEK limitations page in the Gemini Enterprise documentation). Not in the official docs: this is the source's wording; without a registered key the data uses Google default encryption, and a CMEK key applies only to resources created after it is registered (cmek.md in this category: "By default, Agent Search encrypts customer content at rest." and "Apps or data connectors created before a key is registered to the project can't be protected by the key.").
- Privacy: Gemini Enterprise doesn't use prompts, generated responses or connected enterprise data (ingested or federated) to train Google's foundation models. Data stays isolated in your project. Unlike the consumer Gemini web app (`gemini.google.com`) it runs under Google Cloud enterprise data protection terms.
- Compliance resources: access transparency, audit logging, locations, compliance certifications and security controls. Gemini Enterprise deletes user-requested data within 60 days.
- Workforce pool admins: `roles/iam.workforcePoolAdmin` and `roles/iam.workforcePoolEditor` can modify workforce pool attribute mappings; incorrect changes, intentional or accidental, risk enabling user impersonation, which can lead to unauthorized document access and actions. Grant them only to trusted administrators who need them, use Privileged Access Manager entitlements to grant and audit them, and feed Workforce Identity Federation audit logs into your SIEM to detect changes to attribute mappings or unauthorized access.
- Third-party connectors talk to public endpoints outside Google's network, which VPC Service Controls don't govern; Gemini Enterprise restricts the egress with granular VPC Firewall rules limited to the FQDNs of the external service you provide.
- Service-side network controls: because it is a Google-managed SaaS you can't implement custom network controls (firewall rules or VPC Service Controls configurations) on the service itself.
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/iam/workforce-pools/describe (gcloud 593.0.0 help)
- Not in the official docs: the data security line keeps the source's "Default data encryption with Customer Managed Encryption Keys (CMEK)" and adds, from the Agent Search CMEK page, that Google default encryption applies unless a key is registered and that a key does not protect apps or data connectors created before it is registered.
- Source: https://docs.cloud.google.com/generative-ai-app-builder/docs/cmek (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/gemini/enterprise/docs/security-overview (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)

## Related

- [use-vpc-service-controls.md](./use-vpc-service-controls.md)
- [configure-identity-provider.md](./configure-identity-provider.md)
- [identity.md](./identity.md)
