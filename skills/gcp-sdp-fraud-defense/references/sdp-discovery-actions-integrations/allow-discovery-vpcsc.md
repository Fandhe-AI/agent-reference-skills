---
source: https://docs.cloud.google.com/sensitive-data-protection/docs/allow-discovery-vpcsc
---

# Allow Sensitive Data Discovery in VPC Service Controls Perimeters

How to let Sensitive Data Protection discover and profile data in VPC Service Controls perimeters, either by keeping everything in the same perimeter or by creating ingress and egress rules for a centralized discovery configuration.

## Signature / Usage

### Service agent ID in ingress and egress rules

The service agent's ID, used as an identity in the ingress and egress rules, has this format. Replace `PROJECT_NUMBER` with the numerical identifier of the service agent container.

Adapted (not in the official docs): the domain is `dlp-api.iam.gserviceaccount.com` (the source repeats `.iam`).

```text
service-PROJECT_NUMBER@dlp-api.iam.gserviceaccount.com
```

### Architectural options

- Option 1: all required resources in the same perimeter as the data to scan. These must all be in the same perimeter: the projects to scan, the discovery scan configuration, the service agent specified in the discovery scan configuration, the service agent container (also known as the driver project) that hosts the service agent, and any inspection templates specified in the discovery scan configuration. With multiple perimeters, create dedicated components inside each (for example a discovery scan configuration scoped to a folder whose projects are in one perimeter, with a service agent container that is one of the projects in that perimeter). No ingress and egress rules are needed.
- Option 2: a centralized discovery scan configuration for the entire organization or for multiple projects across multiple perimeters. If it doesn't reside within the same perimeter as the data to scan, create ingress and egress rules.

### Ingress and egress rules (for each perimeter that contains data to scan)

Define the rules with the service agent ID specified in the centralized discovery scan configuration, the project that contains the centralized discovery scan configuration, or both (the source examples use both).

- Ingress rule, service agent ID: in the **From** section, set **Identities** to **Select identities & groups**, then add and select the service agent ID.
- Ingress rule, project: in the **From** section, set **Sources** to the project that contains the centralized discovery scan configuration.
- Egress rule, service agent ID: in the **From** section, set **Identities** to **Select identities & groups**, then add and select the service agent ID.
- Egress rule, project: in the **To** section, set **Resources** to **Select projects**, then add and select the project that contains the centralized discovery scan configuration.

## Notes

- Sensitive Data Protection was formerly Cloud Data Loss Prevention (Cloud DLP). The API stays `dlp.googleapis.com`.
- Required role on the organization: Access Context Manager Editor (`roles/accesscontextmanager.policyEditor`).
- Perform these tasks if your organization uses VPC Service Controls to restrict services in projects that Sensitive Data Protection scans.
- Corrected from the official docs: this page writes the service agent ID as `service-PROJECT_NUMBER@dlp-api.iam.iam.gserviceaccount.com` (twice). The service agent page (https://docs.cloud.google.com/sensitive-data-protection/docs/access-control/service-accounts, retrieved 2026-11-28) and the data profiles overview (https://docs.cloud.google.com/sensitive-data-protection/docs/data-profiles, retrieved 2026-11-28) write `service-PROJECT_NUMBER@dlp-api.iam.gserviceaccount.com`; an identity with the doubled `.iam` does not match the service agent in the ingress and egress rules, so the block above uses the second form.
- The source has no other code block; the ID format block is the only literal in the page.
- The source also shows Console click-paths and screenshots, which are omitted.
- Distance: VPC Service Controls itself is covered by `gcp-security`.
- Source: https://docs.cloud.google.com/sensitive-data-protection/docs/allow-discovery-vpcsc (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [enable-discovery-actions.md](./enable-discovery-actions.md)
