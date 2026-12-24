---
source: https://docs.cloud.google.com/recaptcha/docs/compare-tiers
---

# Compare features between Fraud Defense tiers

Feature matrix for the Essentials, Premium and Enterprise tiers of Google Cloud Fraud Defense. Price amounts are not copied here; see the pricing page linked in Notes.

## Signature / Usage

Example key creation command (borrowed from the website key creation page):

Adapted (not in the official docs): removed the trailing `\` after `--domains=DOMAIN_NAME` so the command does not continue into the next line.

```bash
gcloud recaptcha keys create \
        --web \
        --display-name=DISPLAY_NAME  \
        --integration-type=INTEGRATION_TYPE \
        --domains=DOMAIN_NAME
```

## Options / Props

### Features by tier

| Feature | Essentials | Premium | Enterprise |
|---|---|---|---|
|   | Provides free, foundational bot protection, with enterprise logging, dashboards, and global fraud reports. | Provides enhanced bot, account, and transaction protection. | Provides comprehensive protection with advanced features tailored for security and fraud analysts, including custom policies, advanced analytics, extended risk scoring, and account manager support. |
| **Monthly assessment cost** | - Free up to 10,000 assessments per calendar month^\*^ | - Requires a valid billing instrument in Google Cloud - 0--10,000 assessments per calendar month: Free^\*^ | Fixed monthly volume commitment |
| **Commitment** | None | Monthly + Pay-As-You-Go | Subscription (Minimum 12 months) |
| Network bot defense | Yes | Yes | Yes |
| Enterprise bot defense | Yes (4 levels) | Yes (11 levels) | Yes (11 levels) |
| Visual bot challenges | Yes | Yes | Yes |
| Explainability reasons | No | Basic | Advanced |
| Policy-based challenge | No | Yes | Yes |
| Policy Engine | No | Yes (limited to 3 rules) | Yes |
| iOS SDK | Yes | Yes | Yes |
| Android SDK | Yes | Yes | Yes |
| Account defense | N/A | Basic explainability reasons | Account takeover risk score, and advanced explainability reasons |
| Password defense | No | Yes^\*\*^ | Yes^\*\*^ |
| SMS defense | No | Yes^\*\*^ | Yes^\*\*^ |
| Annotation API | No | Yes | Yes |
| Related accounts API | No | No | Yes |
| Carding detection | No | Yes^\*\*^ | Yes^\*\*^ |
| Chargeback detection | No | Yes^\*\*^ | Yes^\*\*^ |
| Explainability reasons | No | Yes | Yes |
| Annotation API | No | Yes | Yes |
| API-only transaction defense | No | No | Yes |
| Global fraud report | Yes | Yes | Yes |
| Enterprise dashboard | Yes | Yes | Yes |
| Platform logging | Yes | Yes | Yes |
| Account takeover (ATO) analytics | No | No | Yes |
| Site-specific fraud report | No | No | Yes |
| Attack investigation | No | No | Yes |
| Community forum | Yes | Yes | Yes |
| Customer support | Available from Google Cloud | Available from Google Cloud | Available from Google Cloud |
| Dedicated account management | No | No | Yes |

^\*^ The free 10,000 assessments are per organization. The limit aggregates use across all accounts and all sites.

^\*\*^ Requires an extra assessment.

## Notes

- The table is the source table with its links removed. The source lists "Explainability reasons" and "Annotation API" twice; both rows are kept in the source order. The first "Explainability reasons" row links to the reason codes of website assessments (https://docs.cloud.google.com/recaptcha/docs/interpret-assessment-website#understand_reason_codes), the second one to fraud prevention (https://docs.cloud.google.com/recaptcha/docs/fraud-prevention#interpret).
- The price amounts in the **Monthly assessment cost** row (the Premium fees above 10,000 assessments per month and the Enterprise rate per 1,000 assessments) are omitted; see https://cloud.google.com/security/products/recaptcha#pricing and https://docs.cloud.google.com/recaptcha/docs/billing-information#how-it-works.
- For more information about the tiers, the source says to contact your account representative or Google Cloud sales.
- Snippet taken from https://docs.cloud.google.com/recaptcha/docs/create-key-website (the compare-tiers twin has no code).
- Adapted from the official docs: the source line `--domains=DOMAIN_NAME \` ends with a trailing `\`, which continues the command into the next line; it is removed here (see create-key-website.md).
- Source: https://docs.cloud.google.com/recaptcha/docs/compare-tiers (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/recaptcha/docs/compare-tiers (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0; the feature rows)

## Related

- [overview.md](./overview.md)
- [choose-key-type.md](./choose-key-type.md)
- [create-key-website.md](./create-key-website.md)
