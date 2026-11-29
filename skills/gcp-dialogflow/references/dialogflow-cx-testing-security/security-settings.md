---
source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/security-settings
---

# Security settings

Security settings configure data redaction and data retention, including how data is redacted in Cloud logging and in conversation history. They are set at the project level; each agent specifies the security settings to apply, and several settings can exist per location.

## Signature / Usage

Template names referenced by `inspect_template` and `deidentify_template` use this shape (this page's table writes `projects//locations//inspectTemplates/` with empty segments; the placeholder form is taken from the redaction page):

```text
projects/PROJECT_ID/locations/LOCATION_ID/inspectTemplates/TEMPLATE_ID
```

- Create: console **Agent Settings** > **Security** tab > **Manage security settings** (CCAI console) > **Create security settings**; API: `create` method of the `SecuritySettings` type (V3 `projects.locations.securitySettings`, V3beta1 also available).
- Assign to an agent: **Agent Settings** > **Security** > choose in **Security settings** > **Save**; API: `patch` / `update` of the `Agent` type (`security_settings` field).

## Options / Props

| Security setting | Description |
|---|---|
| `redaction_strategy` | `RedactionStrategy`: how redaction is done. |
| `redaction_scope` | `RedactionScope`: the data for which Dialogflow applies redaction. The source adds: "Dialogflow does not redact data that it does not have access to -- for example, Cloud logging." (see Notes). |
| `inspect_template` | `string`, Sensitive Data Protection inspect template name defining inspect base settings. The DLP Inspect Templates Reader role (`roles/dlp.inspectTemplatesReader`) is needed on the Dialogflow service identity service account of the agent's project. If empty, the default Sensitive Data Protection inspect config is used. Project-level or organization-level template name (see the block above). Must be in the same region as the `SecuritySettings`. |
| `deidentify_template` | `string`, Sensitive Data Protection deidentify template name. The DLP Deidentify Templates Reader role (`roles/dlp.deidentifyTemplatesReader`) is needed on the same service account. If empty, Dialogflow replaces sensitive info with `[redacted]` text. Project-level or organization-level template name (`deidentifyTemplates` in place of `inspectTemplates`). Must be in the same region as the `SecuritySettings`. |
| `purge_data_types[]` | `PurgeDataType`: types of data removed when the retention settings trigger a purge. |
| `audio_export_settings` | `AudioExportSettings`: audio export for sessions and conversations (`DetectIntent`, `StreamingDetectIntent`, `AnalyzeContent`, `StreamingAnalyzeContent`, `BidiStreamingAnalyzeContent`). If `audio_export_settings.gcs_bucket` is set, audio is recorded and saved to that bucket, subject to the bucket's lifecycle and retention policy; if empty, audio export is disabled. |
| `insights_export_settings` | `InsightsExportSettings`: export to Insights after a conversation completes. If `retention_strategy` is `REMOVE_AFTER_CONVERSATION`, Insights export is disabled regardless. |
| `data_retention` | Union field: only one of `retention_window_days` (`int32`) or `retention_strategy` (`SecuritySettings.RetentionStrategy`). |

## Notes

- `retention_window_days`: retains data for the specified number of days. You must set a value lower than Dialogflow's default 365-day TTL (30 days for Agent Assist traffic); higher values are ignored and the default is used. A missing value or a setting of `0` also uses the default TTL.
- Viewing project-level settings needs access to an agent in the project; updating needs the `dialogflow.securitySettings.update` permission. Dialogflow can take up to one hour to implement updates.
- If an agent does not specify security settings, Dialogflow does not apply redaction.
- Retention changes apply only to data created after the change. Purged data might remain in backup storage for a few days without direct access.
- Caution from the source: if no Sensitive Data Protection inspect template is defined, a default template with only some infoType detectors enabled is used and might be unreliable; always create a template whenever possible.
- The official pages are not consistent about Cloud Logging. This page opens with "For example, these settings control how data is redacted in Cloud logging and the Conversation history", and the redaction page says that when redaction is enabled "Log entries in the Logs Explorer display redacted text strings, protecting log sinks from storing plain-text PII." (https://docs.cloud.google.com/dialogflow/cx/docs/concept/redaction, retrieved 2026-11-28). The `redaction_scope` row above keeps the source's sentence; the source does not say which Cloud Logging data Dialogflow has no access to. See [redaction.md](./redaction.md) and [logging.md](./logging.md) for the redaction behavior of the logs that Dialogflow writes.
- Sensitive Data Protection (formerly Cloud DLP) details belong to `gcp-sdp-fraud-defense`.
- Snippet taken from https://docs.cloud.google.com/dialogflow/cx/docs/concept/redaction
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/security-settings (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/redaction (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [redaction.md](./redaction.md)
- [conversation-history.md](./conversation-history.md)
- [logging.md](./logging.md)
