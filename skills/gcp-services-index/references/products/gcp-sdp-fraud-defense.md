---
source: https://docs.cloud.google.com/iam/docs/roles-permissions
---

# Products owned by gcp-sdp-fraud-defense

## Signature / Usage

Owner skill: `gcp-sdp-fraud-defense` (status: 収録済み). gcloud groups: `dlp`, `recaptcha`.

| Product | REST service (Discovery) | Overview | gcloud group | IAM role prefix | Roles | Former name | Lifecycle | Docs | Status |
|---|---|---|---|---|---|---|---|---|---|
| Google Cloud Fraud Defense | `recaptchaenterprise.googleapis.com` (v1) | Help protect your website from fraudulent activity, spam, and abuse without creating friction. | `recaptcha` | `recaptchaenterprise.` | 4 | reCAPTCHA Enterprise | Deprecated (the v1beta1 API endpoint and older Mobile SDK versions only; the v1 API continues. The product was renamed (reCAPTCHA Enterprise -> part of Google Cloud Fraud Defense), not shut down) | https://cloud.google.com/recaptcha-enterprise/ | 収録済み |
| Sensitive Data Protection | `dlp.googleapis.com` (v2) | Discover and protect your sensitive data. A fully managed service designed to help you discover, classify, and protect your valuable data assets with ease. | `dlp` | `dlp.` | 37 | — | Shut down (two Data Catalog integration features only (sending inspection results to Data Catalog, and tagging tables based on data profiles); Sensitive Data Protection continues) | https://cloud.google.com/sensitive-data-protection/docs/ | 収録済み |

```bash
gcloud --help
gcloud recaptcha --help
```

The first command shows the top-level help, which lists the GA command groups; the second lists the commands of one group (replace `recaptcha` with another group in the list above; a group without GA commands needs `gcloud alpha` or `gcloud beta` before its name). Every top-level group, including the alpha- and beta-only groups, is listed with its owner skill in `../gcloud-groups/assignment.md` (from `gcloud meta list-commands`).

## Notes

- Product list: IAM roles-permissions service pages (329 services) as of 2026-11-14.
- REST service, version list, Overview and Docs come from Discovery documents (googleapis/google-api-python-client@ff2498706a01); products without a Discovery document show "—".
- gcloud groups from `gcloud meta list-commands` (593.0.0); the column is filled only where the group name equals the IAM service name. The full group assignment is in `references/gcloud-groups/assignment.md`.
- Lifecycle (Sensitive Data Protection): Shut down (two Data Catalog integration features only (sending inspection results to Data Catalog, and tagging tables based on data profiles); Sensitive Data Protection continues). Dates: both features: deprecated February 3, 2025, shutdown September 30, 2025. Successor: Knowledge Catalog (send inspection results to Knowledge Catalog; add Knowledge Catalog aspects based on data profiles). Source: https://docs.cloud.google.com/sensitive-data-protection/docs/deprecations.md.txt (retrieved 2026-11-28).
- Lifecycle (Google Cloud Fraud Defense): Deprecated (the v1beta1 API endpoint and older Mobile SDK versions only; the v1 API continues. The product was renamed (reCAPTCHA Enterprise -> part of Google Cloud Fraud Defense), not shut down). Dates: v1beta1 endpoint deprecated on August 31, 2025; "Starting June 2026, the `v1beta1` endpoint will be progressively shut down."; Mobile SDK: 18.1 and earlier, 17.x and 16.x shut down Q2 2026, SafetyNet reCAPTCHA shut down Q3 2025, 18.2-18.6 deprecated (shut down Q1 2027 to Q1 2028), per the deprecation-policy-mobile table. Successor: reCAPTCHA Enterprise API v1; newer Mobile SDK versions. Source: https://docs.cloud.google.com/recaptcha/docs/migration-v1.md.txt (retrieved 2026-11-28).
- Lifecycle information covers only products confirmed against official pages as of 2026-11-14 (Sensitive Data Protection: 2026-11-28) (Google Cloud Fraud Defense: 2026-11-28) (see `../lifecycle/shutdown-and-deprecated.md`); a product without a Lifecycle entry is not confirmed to be available. Check the official product page before use.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions (retrieved 2026-11-14; content licensed under CC BY 4.0, code samples under Apache 2.0, https://developers.google.com/site-policies).

## Related

- [assignment.md](../gcloud-groups/assignment.md)
- [renamed-products.md](../renames/renamed-products.md)
