---
source: https://docs.cloud.google.com/sensitive-data-protection/docs/sensitivity-risk-calculation
---

# Data Risk and Sensitivity Calculation

The sensitivity level and data risk level that Sensitive Data Protection assigns to data profiles. Sensitivity is evaluated first; data risk combines sensitivity with access controls.

## Signature / Usage

### Query profiles by sensitivity

The source page has no code. This query over exported data profiles, from the analyze data profiles page, lists buckets whose sensitivity score is `SENSITIVITY_HIGH`:

```sql
SELECT file_store_profile.file_store_path, file_store_profile.resource_visibility, file_store_profile.sensitivity_score
FROM `TABLE_OR_VIEW`
WHERE file_store_profile.sensitivity_score.score ='SENSITIVITY_HIGH'
;
```

## Options / Props

### BigQuery data risk

| Data sensitivity | Is public | Column policy tag applied | Data risk |
|---|---|---|---|
| Low, moderate, or high | No | Yes | Low |
| Low, moderate, or high | Yes | Yes | Low |
| Low | No | No | Low |
| Moderate | No | No | Moderate |
| High | No | No | High |

### Cloud SQL data risk

| Data sensitivity | Requires SSL | Public IP | Data risk |
|---|---|---|---|
| Low | Yes | Yes | Low |
| Low | Yes | No | Low |
| Low | No | Yes | Low |
| Low | No | No | Low |
| Moderate | Yes | Yes | Moderate |
| Moderate | Yes | No | Low |
| Moderate | No | Yes | High |
| Moderate | No | No | Moderate |
| High | Yes | Yes | High |
| High | Yes | No | Moderate |
| High | No | Yes | High |
| High | No | No | High |

### File store data risk

| Data sensitivity | Could contain public files | Data risk |
|---|---|---|
| Low | No | Low |
| Low | Inconclusive `resourceVisibility` | Low |
| Low | Yes | Low |
| Moderate | No | Low |
| Moderate | Inconclusive `resourceVisibility` | Moderate |
| Moderate | Yes | High |
| High | No | Moderate |
| High | Inconclusive `resourceVisibility` | High |
| High | Yes | High |
| Unknown | No | Unknown |
| Unknown | Inconclusive `resourceVisibility` | Unknown |
| Unknown | Yes | Unknown |

## Notes

- Sensitive Data Protection was formerly Cloud Data Loss Prevention (Cloud DLP). The API stays `dlp.googleapis.com`.
- Sensitivity levels: High (highly sensitive information might be present, including credit card numbers and certain national identifiers); Moderate (sensitive information that is not classified as highly sensitive might be present, for example email addresses and phone numbers, which can be considered personally identifiable; the data might also include freeform text or unstructured data, such as comments); Low (sensitive information wasn't detected, and the data doesn't include freeform text or unstructured data); Unknown (the data couldn't be scanned successfully; it is uncertain if sensitive data exists).
- Sensitivity signals: the default sensitivity of each infoType found along with any user overrides; the likelihood that highly sensitive infoTypes are present; whether the data has an unstructured format and contains mostly freeform text, like comments.
- Data risk levels: High (high-sensitivity data might be present and there are no access controls to restrict data exposure; alternatively, moderate or high-sensitivity data is widely accessible); Moderate (moderate-sensitivity data might be present and there are no access controls to restrict data exposure); Low (the sensitivity level is low, or access has been further restricted, for example through access controls; also assigned if you enabled automatic tagging and opted to set the data risk of profiled data assets to `Low`); Unknown (the data couldn't be scanned successfully; it is uncertain if sensitive data exists).
- Data risk signals: the calculated sensitivity level; the presence of access controls that limit access to the data; whether discovery is configured to set the data risk level to `Low` when automatic tagging is enabled (this option automatically overrides any of the storage-specific formulas below).
- Only the infoTypes in your inspection template are scanned. If `CREDIT_CARD_NUMBER` is not listed in the template, sensitivity and data risk for a column with credit card numbers do not reflect them.
- You can override the sensitivity of a built-in infoType or set the sensitivity of a custom infoType (see "Manage infoTypes").
- The source also links to the remediation guidance for reducing data risk and sensitivity.
- Source: https://docs.cloud.google.com/sensitive-data-protection/docs/sensitivity-risk-calculation (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sensitive-data-protection/docs/analyze-data-profiles

## Related

- [data-profiles.md](./data-profiles.md)
- [profile-project.md](./profile-project.md)
- [analyze-data-profiles.md](./analyze-data-profiles.md)
