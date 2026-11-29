---
source: https://docs.cloud.google.com/iam/docs/roles-permissions
---

# Products owned by gcp-media-apis

## Signature / Usage

Owner skill: `gcp-media-apis` (status: 収録済み). gcloud groups: `media`, `transcoder`.

| Product | REST service (Discovery) | Overview | gcloud group | IAM role prefix | Roles | Former name | Lifecycle | Docs | Status |
|---|---|---|---|---|---|---|---|---|---|
| Live Stream | — | — | — | `livestream.` | 4 | — | — | https://docs.cloud.google.com/iam/docs/roles-permissions/livestream | 収録済み |
| Media Asset | — | — | — | `mediaasset.` | 1 | — | — | https://docs.cloud.google.com/iam/docs/roles-permissions/mediaasset | 収録済み |
| Transcoder API | `transcoder.googleapis.com` (v1) | This API converts video files into formats suitable for consumer distribution. | `transcoder` | `transcoder.` | 4 | — | — | https://cloud.google.com/transcoder/docs/ | 収録済み |
| Video Stitcher API | — | — | — | `videostitcher.` | 3 | — | — | https://docs.cloud.google.com/iam/docs/roles-permissions/videostitcher | 収録済み |

```bash
gcloud --help
gcloud transcoder --help
```

The first command shows the top-level help, which lists the GA command groups; the second lists the commands of one group (replace `transcoder` with another group in the list above; a group without GA commands needs `gcloud alpha` or `gcloud beta` before its name). Every top-level group, including the alpha- and beta-only groups, is listed with its owner skill in `../gcloud-groups/assignment.md` (from `gcloud meta list-commands`).

## Notes

- Product list: IAM roles-permissions service pages (329 services) as of 2026-11-14.
- REST service, version list, Overview and Docs come from Discovery documents (googleapis/google-api-python-client@ff2498706a01); products without a Discovery document show "—".
- gcloud groups from `gcloud meta list-commands` (593.0.0); the column is filled only where the group name equals the IAM service name. The full group assignment is in `references/gcloud-groups/assignment.md`.
- Lifecycle information covers only products confirmed against official pages as of 2026-11-14 (see `../lifecycle/shutdown-and-deprecated.md`); a product without a Lifecycle entry is not confirmed to be available. Check the official product page before use.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions (retrieved 2026-11-14; content licensed under CC BY 4.0, code samples under Apache 2.0, https://developers.google.com/site-policies).

## Related

- [assignment.md](../gcloud-groups/assignment.md)
- [renamed-products.md](../renames/renamed-products.md)
