---
source: https://docs.cloud.google.com/iam/docs/roles-permissions
---

# Products owned by gcp-networking

## Signature / Usage

Owner skill: `gcp-networking` (status: 収録済み). gcloud groups: `dns`, `edge-cache`, `edge-cloud`, `ids`, `network-connectivity`, `network-management`, `network-security`, `network-services`, `number-registry`, `service-directory`, `service-extensions`, `zone-management`.

| Product | REST service (Discovery) | Overview | gcloud group | IAM role prefix | Roles | Former name | Lifecycle | Docs | Status |
|---|---|---|---|---|---|---|---|---|---|
| API Management | `apim.googleapis.com` (v1alpha) | Enables users to discover shadow APIs in existing Google Cloud infrastructure. | — | `apim.` | 3 | — | — | https://cloud.google.com/apigee/ | 収録済み |
| Cloud DNS | `dns.googleapis.com` (v1, v1beta2) | — | `dns` | `dns.` | 6 | — | — | https://cloud.google.com/dns/docs | 収録済み |
| Cloud Intrusion Detection System | `ids.googleapis.com` (v1) | Cloud IDS (Cloud Intrusion Detection System) detects malware, spyware, command-and-control attacks, and other network-based threats. Its security efficacy is industry leading, built with Palo Alto Networks technologies. When you use this product, your organization name and consumption levels will be shared with Palo Alto Networks. | `ids` | `ids.` | 3 | — | — | https://docs.cloud.google.com/iam/docs/roles-permissions/ids | 収録済み |
| Cloud Number Registry | `cloudnumberregistry.googleapis.com` (v1alpha) | — | — | `cloudnumberregistry.` | 2 | — | — | https://docs.cloud.google.com/number-registry/reference/rest | 収録済み |
| Distributed Cloud Edge Container | — | — | — | `edgecontainer.` | 23 | — | — | https://docs.cloud.google.com/iam/docs/roles-permissions/edgecontainer | 収録済み |
| Distributed Cloud Edge Network | — | — | — | `edgenetwork.` | 3 | — | — | https://docs.cloud.google.com/iam/docs/roles-permissions/edgenetwork | 収録済み |
| Firewall Insights | — | — | — | `firewallinsights.` | 1 | — | — | https://docs.cloud.google.com/iam/docs/roles-permissions/firewallinsights | 収録済み |
| Network Connectivity Center | `networkconnectivity.googleapis.com` (v1, v1alpha1) | This API enables connectivity with and between Google Cloud resources. | `network-connectivity` | `networkconnectivity.` | 20 | — | — | https://cloud.google.com/network-connectivity/docs/reference/networkconnectivity/rest | 収録済み |
| Network Management API | `networkmanagement.googleapis.com` (v1, v1beta1) | The Network Management API provides a collection of network performance monitoring and diagnostic capabilities. | `network-management` | `networkmanagement.` | 7 | — | — | https://docs.cloud.google.com/iam/docs/roles-permissions/networkmanagement | 収録済み |
| Network Security | `networksecurity.googleapis.com` (v1, v1beta1) | — | `network-security` | `networksecurity.` | 27 | — | — | https://cloud.google.com/networking | 収録済み |
| Network Services | `networkservices.googleapis.com` (v1, v1beta1) | — | `network-services` | `networkservices.` | 6 | — | — | https://cloud.google.com/networking | 収録済み |
| Serverless VPC Access | `vpcaccess.googleapis.com` (v1, v1beta1) | API for managing VPC access connectors. | — | `vpcaccess.` | 4 | — | — | https://cloud.google.com/vpc/docs/configure-serverless-vpc-access | 収録済み |
| Service Directory | `servicedirectory.googleapis.com` (v1, v1beta1) | Service Directory is a platform for discovering, publishing, and connecting services. | `service-directory` | `servicedirectory.` | 6 | — | — | https://cloud.google.com/service-directory | 収録済み |
| Service Extensions | — | — | — | `networkactions.` | 1 | — | — | https://docs.cloud.google.com/iam/docs/roles-permissions/networkactions | 収録済み |
| Service Extensions | — | — | — | `networkactions.`, `serviceextensions.` | 4 | — | — | https://docs.cloud.google.com/iam/docs/roles-permissions/serviceextensions | 収録済み |

```bash
gcloud --help
gcloud dns --help
```

The first command shows the top-level help, which lists the GA command groups; the second lists the commands of one group (replace `dns` with another group in the list above; a group without GA commands needs `gcloud alpha` or `gcloud beta` before its name). Every top-level group, including the alpha- and beta-only groups, is listed with its owner skill in `../gcloud-groups/assignment.md` (from `gcloud meta list-commands`).

## Notes

- Product list: IAM roles-permissions service pages (364 services) as of 2026-12-23.
- REST service, version list, Overview and Docs come from Discovery documents (googleapis/google-api-python-client@ff2498706a01); products without a Discovery document show "—".
- gcloud groups from `gcloud meta list-commands` (593.0.0); the column is filled only where the group name equals the IAM service name. The full group assignment is in `references/gcloud-groups/assignment.md`.
- Lifecycle information covers only products confirmed against official pages as of 2026-11-14 (see `../lifecycle/shutdown-and-deprecated.md`); a product without a Lifecycle entry is not confirmed to be available. Check the official product page before use.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions (retrieved 2026-12-23; content licensed under CC BY 4.0, code samples under Apache 2.0, https://developers.google.com/site-policies).

## Related

- [assignment.md](../gcloud-groups/assignment.md)
- [renamed-products.md](../renames/renamed-products.md)
