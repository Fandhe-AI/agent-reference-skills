---
source: https://docs.cloud.google.com/iam/docs/roles-permissions
---

# Products owned by gcp-hybrid-migration

## Signature / Usage

Owner skill: `gcp-hybrid-migration` (status: 収録済み). gcloud groups: `migration`.

| Product | REST service (Discovery) | Overview | gcloud group | IAM role prefix | Roles | Former name | Lifecycle | Docs | Status |
|---|---|---|---|---|---|---|---|---|---|
| Appliance Activation Service | — | — | — | `applianceactivation.` | 5 | — | — | https://docs.cloud.google.com/iam/docs/roles-permissions/applianceactivation | 収録済み |
| GDC Hardware Management API | — | — | — | `gdchardwaremanagement.` | 4 | — | Deprecated (legacy Google Distributed Cloud connected rack hardware (Config 1 / Config 2) only: end of sale, existing deployments supported until the end of the contract term; GDC connected servers and refreshed racks continue) | https://docs.cloud.google.com/iam/docs/roles-permissions/gdchardwaremanagement | 収録済み |
| Google Cloud Migration Center | `migrationcenter.googleapis.com` (v1, v1alpha1) | A unified platform that helps you accelerate your end-to-end cloud journey from your current on-premises or cloud environments to Google Cloud. | — | `migrationcenter.` | 5 | — | Shut down (StratoZone and the Migration Center discovery client v5 only (and the Rapid Migration Assessment API, its own svc); Migration Center continues) | https://cloud.google.com/migration-center | 収録済み |
| Migrate to Virtual Machines | — | — | — | `cloudmigration.` | 3 | — | — | https://docs.cloud.google.com/iam/docs/roles-permissions/cloudmigration | 収録済み |
| VM Migration | `vmmigration.googleapis.com` (v1, v1alpha1) | Use the Migrate to Virtual Machines API to programmatically migrate workloads. | — | `vmmigration.` | 3 | — | — | https://cloud.google.com/migrate/virtual-machines | 収録済み |

```bash
gcloud --help
gcloud migration --help
```

The first command shows the top-level help, which lists the GA command groups; the second lists the commands of one group (replace `migration` with another group in the list above; a group without GA commands needs `gcloud alpha` or `gcloud beta` before its name). Every top-level group, including the alpha- and beta-only groups, is listed with its owner skill in `../gcloud-groups/assignment.md` (from `gcloud meta list-commands`).

## Notes

- Product list: IAM roles-permissions service pages (329 services) as of 2026-11-14.
- REST service, version list, Overview and Docs come from Discovery documents (googleapis/google-api-python-client@ff2498706a01); products without a Discovery document show "—".
- gcloud groups from `gcloud meta list-commands` (593.0.0); the column is filled only where the group name equals the IAM service name. The full group assignment is in `references/gcloud-groups/assignment.md`.
- Lifecycle (Google Cloud Migration Center): Shut down (StratoZone and the Migration Center discovery client v5 only (and the Rapid Migration Assessment API, its own svc); Migration Center continues). Dates: StratoZone: end of sale July 30, 2024, shut down September 30, 2024; Migration Center discovery client v5: end of sale July 30, 2024, shut down June 30, 2025. Successor: Migration Center (for StratoZone). Source: https://docs.cloud.google.com/migration-center/docs/deprecations.md.txt (retrieved 2026-11-30).
- Lifecycle (GDC Hardware Management API): Deprecated (legacy Google Distributed Cloud connected rack hardware (Config 1 / Config 2) only: end of sale, existing deployments supported until the end of the contract term; GDC connected servers and refreshed racks continue). Dates: release notes February 21, 2025: legacy rack hardware "has reached end-of-sale and can no longer be ordered"; February 03, 2026: the racks form factor "has been deprecated". Successor: Google Distributed Cloud connected servers and refreshed rack hardware. Source: https://docs.cloud.google.com/distributed-cloud/connected/latest/docs/release-notes.md.txt (retrieved 2026-11-30).
- Lifecycle information covers only products confirmed against official pages as of 2026-11-14 (GDC Hardware Management API: 2026-11-30) (Google Cloud Migration Center: 2026-11-30) (see `../lifecycle/shutdown-and-deprecated.md`); a product without a Lifecycle entry is not confirmed to be available. Check the official product page before use.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions (retrieved 2026-11-14; content licensed under CC BY 4.0, code samples under Apache 2.0, https://developers.google.com/site-policies).

## Related

- [assignment.md](../gcloud-groups/assignment.md)
- [renamed-products.md](../renames/renamed-products.md)
