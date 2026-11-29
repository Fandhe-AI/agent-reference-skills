---
source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/data-redaction-retention
---

# Agent Assist data redaction and retention

Data redaction means masking or removing sensitive information from your data to protect a user's privacy; data retention policies dictate how long data is stored. Use security settings to configure data redaction and retention in Agent Assist.

## Signature / Usage

Configure security settings at the project level (separate settings per project and location) and specify the security settings to apply for each conversation profile.

1. Create your inspect and deidentify templates in Sensitive Data Protection (in the Google Cloud console search **Sensitive data protection**, open the **Configuration** tab, enable the **Sensitive Data Protection (DLP)** API, and create a template).
   - **Inspect template**: Defines sensitive data requiring redaction.
   - **Deidentify template**: Specifies how to mask or remove sensitive data.
2. In the unified CCAI (Gemini Enterprise for Customer Experience) console, select your project, click **Create Security Settings**, enter the configuration and click **Create**.
3. In the Agent Assist console, click **Conversation profiles**, select a profile, navigate to **Security Settings** and select the display name of the template you created.

The source has no code. The `inspect_template` and `deidentify_template` settings take Sensitive Data Protection template names; the Dialogflow CX redaction page gives their formats (project-level form shown; the same page also gives `organizations/ORGANIZATION_ID/...` forms):

```text
projects/PROJECT_ID/locations/LOCATION_ID/inspectTemplates/TEMPLATE_ID
```

```text
projects/PROJECT_ID/locations/LOCATION_ID/deidentifyTemplates/TEMPLATE_ID
```

## Options / Props

| Security settings | Description |
|---|---|
| `redaction_strategy` | The strategy used for redaction. |
| `redaction_scope` | The data that redaction is applied to. |
| `inspect_template` | DLP inspect template name. |
| `deidentify_template` | DLP deidentify template name. |
| `retention_window_days` | Number of days that data is retained. The default retention window in Agent Assist is 30 days. |

## Notes

- If you don't specify any security settings in a conversation profile, Agent Assist doesn't apply any redaction for that conversation profile. The default and maximum retention window is 30 days.
- Reference for the settings: https://docs.cloud.google.com/dialogflow/cx/docs/reference/rpc/google.cloud.dialogflow.cx.v3#google.cloud.dialogflow.cx.v3.SecuritySettings.
- Snippet taken from https://docs.cloud.google.com/dialogflow/cx/docs/concept/redaction
- Distance: inspect / deidentify templates are Sensitive Data Protection (formerly Cloud DLP), covered by `gcp-sdp-fraud-defense`.
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/data-redaction-retention (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [cmek.md](./cmek.md)
- [pubsub-intermediate-transcription.md](./pubsub-intermediate-transcription.md)
