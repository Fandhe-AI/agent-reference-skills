---
source: https://docs.cloud.google.com/iam/docs/roles-permissions
---

# Products owned by gcp-agent-search

## Signature / Usage

Owner skill: `gcp-agent-search` (status: 収録済み). gcloud groups: —.

| Product | REST service (Discovery) | Overview | gcloud group | IAM role prefix | Roles | Former name | Lifecycle | Docs | Status |
|---|---|---|---|---|---|---|---|---|---|
| Discovery Engine | `discoveryengine.googleapis.com` (v1, v1alpha, v1beta) | Discovery Engine API. | — | `discoveryengine.` | 17 | Vertex AI Search | Deprecated (Grounded Generation API and Agent Search for healthcare only; Agent Search continues) | https://cloud.google.com/generative-ai-app-builder/docs/ | 収録済み |

```bash
gcloud --help
```

The command shows the top-level help, which lists the GA command groups. Every top-level group, including the alpha- and beta-only groups, is listed with its owner skill in `../gcloud-groups/assignment.md` (from `gcloud meta list-commands`).

## Notes

- Product list: IAM roles-permissions service pages (329 services) as of 2026-11-14.
- REST service, version list, Overview and Docs come from Discovery documents (googleapis/google-api-python-client@ff2498706a01); products without a Discovery document show "—".
- gcloud groups from `gcloud meta list-commands` (593.0.0); the column is filled only where the group name equals the IAM service name. The full group assignment is in `references/gcloud-groups/assignment.md`.
- Lifecycle (Discovery Engine): Deprecated (Grounded Generation API and Agent Search for healthcare only; Agent Search continues). Dates: Agent Search for healthcare: won't be available after May 15, 2027; Grounded Generation API: no date in the notice (not accepting new requests). Successor: Gemini Enterprise Agent Platform grounding (for the Grounded Generation API). Source: https://docs.cloud.google.com/generative-ai-app-builder/docs/grounded-gen.md.txt (retrieved 2026-11-21).
- Lifecycle information covers only products confirmed against official pages as of 2026-11-14 (Discovery Engine: 2026-11-21) (see `../lifecycle/shutdown-and-deprecated.md`); a product without a Lifecycle entry is not confirmed to be available. Check the official product page before use.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions (retrieved 2026-11-14; content licensed under CC BY 4.0, code samples under Apache 2.0, https://developers.google.com/site-policies).

## Related

- [assignment.md](../gcloud-groups/assignment.md)
- [renamed-products.md](../renames/renamed-products.md)
