---
source: https://docs.cloud.google.com/iam/docs/roles-permissions
---

# Products owned by gcp-apigee

## Signature / Usage

Owner skill: `gcp-apigee` (status: 収録済み). gcloud groups: `apigee`.

| Product | REST service (Discovery) | Overview | gcloud group | IAM role prefix | Roles | Former name | Lifecycle | Docs | Status |
|---|---|---|---|---|---|---|---|---|---|
| Apigee | `apigee.googleapis.com` (v1) | Use the Apigee API to programmatically develop and manage APIs with a set of RESTful operations. Develop and secure API proxies, deploy and undeploy API proxy revisions, monitor APIs, configure environments, manage users, and more. Note: This product is available as a free trial for a time period of 60 days. | `apigee` | `apigee.` | 24 | — | Deprecated (some features only: Apigee Classic UI, apigeectl, ProxyV2 / TargetV2 metrics, Configurable API proxies (Preview), the Gemini Code Assist @Apigee tool and GenAI Incident Summary (Preview); Apigee and Apigee hybrid continue. Apigee hybrid versions 1.13 and older are past their official EOL dates) | https://cloud.google.com/apigee-api-management/ | 収録済み |

```bash
gcloud --help
gcloud apigee --help
```

The first command shows the top-level help, which lists the GA command groups; the second lists the commands of one group (replace `apigee` with another group in the list above; a group without GA commands needs `gcloud alpha` or `gcloud beta` before its name). Every top-level group, including the alpha- and beta-only groups, is listed with its owner skill in `../gcloud-groups/assignment.md` (from `gcloud meta list-commands`).

## Notes

- Product list: IAM roles-permissions service pages (329 services) as of 2026-11-14.
- REST service, version list, Overview and Docs come from Discovery documents (googleapis/google-api-python-client@ff2498706a01); products without a Discovery document show "—".
- gcloud groups from `gcloud meta list-commands` (593.0.0); the column is filled only where the group name equals the IAM service name. The full group assignment is in `references/gcloud-groups/assignment.md`.
- Lifecycle (Apigee): Deprecated (some features only: Apigee Classic UI, apigeectl, ProxyV2 / TargetV2 metrics, Configurable API proxies (Preview), the Gemini Code Assist @Apigee tool and GenAI Incident Summary (Preview); Apigee and Apigee hybrid continue. Apigee hybrid versions 1.13 and older are past their official EOL dates). Dates: Apigee Classic UI: shutdown announced May 29, 2025, shutdown date August 29, 2025 (release notes November 02, 2025: shutdown finalized on November 2, 2025); apigeectl: deprecated April 17, 2024, shutdown date April 17, 2025; ProxyV2 and TargetV2 metrics: April 17, 2024 / April 17, 2025; Configurable API proxies (Preview): August 17, 2023 / November 10, 2023; Gemini Code Assist @Apigee tool: October 9, 2025 / October 14, 2025; GenAI Incident Summary (Preview): deprecated and shut down as of July 10, 2026. Successor: Apigee in the Google Cloud console (for the Classic UI); Helm (for apigeectl). Source: https://docs.cloud.google.com/apigee/docs/deprecations.md.txt (retrieved 2026-11-30).
- Lifecycle information covers only products confirmed against official pages as of 2026-11-14 (Apigee: 2026-11-30) (see `../lifecycle/shutdown-and-deprecated.md`); a product without a Lifecycle entry is not confirmed to be available. Check the official product page before use.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions (retrieved 2026-11-14; content licensed under CC BY 4.0, code samples under Apache 2.0, https://developers.google.com/site-policies).

## Related

- [assignment.md](../gcloud-groups/assignment.md)
- [renamed-products.md](../renames/renamed-products.md)
