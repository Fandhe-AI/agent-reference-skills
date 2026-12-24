---
source: https://docs.cloud.google.com/iam/docs/roles-permissions
---

# Products owned by gcp-vmware-engine

## Signature / Usage

Owner skill: `gcp-vmware-engine` (status: 収録済み). gcloud groups: `vmware`.

| Product | REST service (Discovery) | Overview | gcloud group | IAM role prefix | Roles | Former name | Lifecycle | Docs | Status |
|---|---|---|---|---|---|---|---|---|---|
| Google Cloud VMware Engine | `vmwareengine.googleapis.com` (v1) | The Google VMware Engine API lets you programmatically manage VMware environments. | `vmware` | `vmwareengine.` | 7 | — | — | https://cloud.google.com/solutions/vmware-as-a-service | 収録済み |

```bash
gcloud --help
gcloud vmware --help
```

The first command shows the top-level help, which lists the GA command groups; the second lists the commands of one group (replace `vmware` with another group in the list above; a group without GA commands needs `gcloud alpha` or `gcloud beta` before its name). Every top-level group, including the alpha- and beta-only groups, is listed with its owner skill in `../gcloud-groups/assignment.md` (from `gcloud meta list-commands`).

## Notes

- Product list: IAM roles-permissions service pages (364 services) as of 2026-12-23.
- REST service, version list, Overview and Docs come from Discovery documents (googleapis/google-api-python-client@ff2498706a01); products without a Discovery document show "—".
- gcloud groups from `gcloud meta list-commands` (593.0.0); the column is filled only where the group name equals the IAM service name. The full group assignment is in `references/gcloud-groups/assignment.md`.
- Licensing change (Google Cloud VMware Engine): effective June 30, 2027, a Bring Your Own License (BYOL) model is mandatory; see the Notes of `../lifecycle/shutdown-and-deprecated.md`. Source: https://docs.cloud.google.com/vmware-engine/docs/service-announcements (retrieved 2026-12-24).
- Lifecycle information covers only products confirmed against official pages as of 2026-11-14 (see `../lifecycle/shutdown-and-deprecated.md`); a product without a Lifecycle entry is not confirmed to be available. Check the official product page before use.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions (retrieved 2026-12-23; content licensed under CC BY 4.0, code samples under Apache 2.0, https://developers.google.com/site-policies).

## Related

- [assignment.md](../gcloud-groups/assignment.md)
- [renamed-products.md](../renames/renamed-products.md)
