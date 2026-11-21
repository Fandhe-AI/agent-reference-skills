---
source: https://docs.cloud.google.com/iam/docs/roles-permissions
---

# Products owned by gcp-gemini-enterprise-cx

## Signature / Usage

Owner skill: `gcp-gemini-enterprise-cx` (status: 未収録（予定）). gcloud groups: —.

| Product | REST service (Discovery) | Overview | gcloud group | IAM role prefix | Roles | Former name | Lifecycle | Docs | Status |
|---|---|---|---|---|---|---|---|---|---|
| Customer Experience Insights | `contactcenterinsights.googleapis.com` (v1) | — | — | `contactcenterinsights.` | 6 | — | — | https://cloud.google.com/contact-center/insights/docs | 未収録（予定） |
| Gemini Enterprise for Customer Experience | `ces.googleapis.com` (v1, v1beta) | — | — | `ces.` | 11 | — | — | https://docs.cloud.google.com/customer-engagement-ai/conversational-agents/ps | 未収録（予定） |
| Google Cloud Contact Center as a Service | `contactcenteraiplatform.googleapis.com` (v1alpha1) | — | — | `contactcenteraiplatform.` | 3 | — | — | https://cloud.google.com/solutions/contact-center-ai-platform | 未収録（予定） |

```bash
gcloud --help
```

The command shows the top-level help, which lists the GA command groups. Every top-level group, including the alpha- and beta-only groups, is listed with its owner skill in `../gcloud-groups/assignment.md` (from `gcloud meta list-commands`).

## Notes

- Product list: IAM roles-permissions service pages (329 services) as of 2026-11-14.
- REST service, version list, Overview and Docs come from Discovery documents (googleapis/google-api-python-client@ff2498706a01); products without a Discovery document show "—".
- gcloud groups from `gcloud meta list-commands` (593.0.0); the column is filled only where the group name equals the IAM service name. The full group assignment is in `references/gcloud-groups/assignment.md`.
- Lifecycle information covers only products confirmed against official pages as of 2026-11-14 (see `../lifecycle/shutdown-and-deprecated.md`); a product without a Lifecycle entry is not confirmed to be available. Check the official product page before use.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions (retrieved 2026-11-14; content licensed under CC BY 4.0, code samples under Apache 2.0, https://developers.google.com/site-policies).

## Related

- [assignment.md](../gcloud-groups/assignment.md)
- [renamed-products.md](../renames/renamed-products.md)
