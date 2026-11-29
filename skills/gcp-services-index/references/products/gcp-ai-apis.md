---
source: https://docs.cloud.google.com/iam/docs/roles-permissions
---

# Products owned by gcp-ai-apis

## Signature / Usage

Owner skill: `gcp-ai-apis` (status: 収録済み). gcloud groups: `ml`.

| Product | REST service (Discovery) | Overview | gcloud group | IAM role prefix | Roles | Former name | Lifecycle | Docs | Status |
|---|---|---|---|---|---|---|---|---|---|
| AI Commerce Search API | `retail.googleapis.com` (v2, v2alpha, v2beta) | The AI Commerce Search API is made up of Retail Search, Browse and Recommendations. These discovery AI solutions help you implement personalized search, browse and recommendations, based on machine learning models, across your websites and mobile applications. | — | `retail.` | 6 | — | — | https://cloud.google.com/recommendations | 収録済み |
| Document AI | — | — | — | `documentai.`, `documentaicore.` | 5 | — | Deprecated (some features only: legacy processors (v1 and v1beta3), Human in the Loop (HITL) and listed processor versions; Document AI continues. Document AI Warehouse is the separate `contentwarehouse` entry) | https://docs.cloud.google.com/iam/docs/roles-permissions/clouddocumentai | 収録済み |
| Speech-to-Text | `speech.googleapis.com` (v1, v1p1beta1) | Converts audio to text by applying powerful neural network models. | — | `speech.` | 4 | — | — | https://cloud.google.com/speech-to-text/docs/quickstart-protocol | 収録済み |
| Talent Solution | — | — | — | `cloudjobdiscovery.` | 6 | — | — | https://docs.cloud.google.com/iam/docs/roles-permissions/cloudjobdiscovery | 収録済み |
| Timeseries Insights API | — | — | — | `timeseriesinsights.` | 5 | — | — | https://docs.cloud.google.com/iam/docs/roles-permissions/timeseriesinsights | 収録済み |
| Translation | — | — | — | `cloudtranslate.` | 5 | — | — | https://docs.cloud.google.com/iam/docs/roles-permissions/cloudtranslate | 収録済み |
| Translation Hub | — | — | — | `translationhub.` | 3 | — | Deprecated | https://docs.cloud.google.com/iam/docs/roles-permissions/translationhub | 収録済み |
| Vision AI | — | — | — | `visionai.` | 41 | — | — | https://docs.cloud.google.com/iam/docs/roles-permissions/visionai | 収録済み |

```bash
gcloud --help
gcloud ml --help
```

The first command shows the top-level help, which lists the GA command groups; the second lists the commands of one group (replace `ml` with another group in the list above; a group without GA commands needs `gcloud alpha` or `gcloud beta` before its name). Every top-level group, including the alpha- and beta-only groups, is listed with its owner skill in `../gcloud-groups/assignment.md` (from `gcloud meta list-commands`).

## Notes

- Product list: IAM roles-permissions service pages (329 services) as of 2026-11-14.
- REST service, version list, Overview and Docs come from Discovery documents (googleapis/google-api-python-client@ff2498706a01); products without a Discovery document show "—".
- gcloud groups from `gcloud meta list-commands` (593.0.0); the column is filled only where the group name equals the IAM service name. The full group assignment is in `references/gcloud-groups/assignment.md`.
- Lifecycle (Translation Hub): Deprecated. Dates: deprecated June 30, 2025; shutdown September 20, 2026 (that date is already past as of 2026-11-15, but the page still says "will be shut down"). Successor: Cloud Translation (translate/docs/deprecations/translation-hub). Source: https://docs.cloud.google.com/translation-hub/docs/deprecations.md.txt (retrieved 2026-11-28).
- Lifecycle (Document AI): Deprecated (some features only: legacy processors (v1 and v1beta3), Human in the Loop (HITL) and listed processor versions; Document AI continues. Document AI Warehouse is the separate `contentwarehouse` entry). Dates: Document AI legacy processors "will be discontinued on **June 30, 2026**" (release notes, February 17, 2026); Human in the Loop (HITL) deprecated January 16, 2024; processor version `pretrained-foundation-model-v1.4-2025-05-16` deprecated March 31, 2026 (deprecation table). Successor: "more stable, higher-quality processors" (release notes). Source: https://docs.cloud.google.com/document-ai/docs/release-notes.md.txt (retrieved 2026-11-28).
- Lifecycle information covers only products confirmed against official pages as of 2026-11-14 (Document AI: 2026-11-28) (Translation Hub: 2026-11-28) (see `../lifecycle/shutdown-and-deprecated.md`); a product without a Lifecycle entry is not confirmed to be available. Check the official product page before use.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions (retrieved 2026-11-14; content licensed under CC BY 4.0, code samples under Apache 2.0, https://developers.google.com/site-policies).

## Related

- [assignment.md](../gcloud-groups/assignment.md)
- [renamed-products.md](../renames/renamed-products.md)
