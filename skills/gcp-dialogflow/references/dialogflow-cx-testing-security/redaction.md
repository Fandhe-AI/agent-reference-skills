---
source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/redaction
---

# Data redaction

Dialogflow CX can redact confidential data (PII, PHI, PCI) before records are written to persistent storage, so that it does not propagate into conversation history, Cloud Logging, BigQuery exports and downstream analytics. Three mechanisms can be combined: consent-based redaction, parameter redaction, and Sensitive Data Protection integration through security settings.

## Signature / Usage

### Parameter redaction

Redacted parameters appear as `$parameter-name_redacted` in logs and transcripts:

```text
My address is $address_redacted
```

- Intent parameters: console **Manage** > **Intents** > select the intent > **Redact in log** next to the parameter; API: `parameters[].redact` set to `true` on the `Intent` resource.
- Form parameters: console **Build** > the page with the form > parameter > **Redact in log**; API: `form.parameters[].redact` set to `true` on the `Page` resource.
- Alternative: redact all parameters of a specific entity type (entity options page).

### Consent-based redaction

Enable in **Agent Settings** > **General** > **Logging settings** > **Enable consent-based end-user input redaction**, or set `advanced_settings.logging_settings.enable_consent_based_redaction` to `true` on the `Agent` type. Collect consent by an initial page or route with affirmative / negative intents, and use parameter presets to set `$session.params.conversation-redaction` to `false` (consent) or `true` (no consent).

- Default state: `$session.params.conversation-redaction` is `true`; with the feature enabled, user input and parameters are redacted from logs and history.
- Consent granted: set it to `false`; user input and parameters are retained. Parameter redaction and Sensitive Data Protection security settings still apply.
- Feature disabled: the parameter is ignored and no consent-based redaction is performed.

### Sensitive Data Protection integration

Template name formats:

```text
projects/PROJECT_ID/locations/LOCATION_ID/inspectTemplates/TEMPLATE_ID
```

```text
organizations/ORGANIZATION_ID/locations/LOCATION_ID/inspectTemplates/TEMPLATE_ID
```

```text
projects/PROJECT_ID/locations/LOCATION_ID/deidentifyTemplates/TEMPLATE_ID
```

```text
organizations/ORGANIZATION_ID/locations/LOCATION_ID/deidentifyTemplates/TEMPLATE_ID
```

Service identity service account (replace `AGENT_PROJECT_NUMBER` with the agent's project number):

```text
service-AGENT_PROJECT_NUMBER@gcp-sa-dialogflow.iam.gserviceaccount.com
```

Grant template read roles on the template project:

```bash
gcloud projects add-iam-policy-binding TEMPLATE_PROJECT_ID \
    --member="serviceAccount:service-AGENT_PROJECT_NUMBER@gcp-sa-dialogflow.iam.gserviceaccount.com" \
    --role="roles/dlp.inspectTemplatesReader"

gcloud projects add-iam-policy-binding TEMPLATE_PROJECT_ID \
    --member="serviceAccount:service-AGENT_PROJECT_NUMBER@gcp-sa-dialogflow.iam.gserviceaccount.com" \
    --role="roles/dlp.deidentifyTemplatesReader"
```

For organization-level templates, grant at the organization level:

```bash
gcloud organizations add-iam-policy-binding ORGANIZATION_ID \
    --member="serviceAccount:service-AGENT_PROJECT_NUMBER@gcp-sa-dialogflow.iam.gserviceaccount.com" \
    --role="roles/dlp.inspectTemplatesReader"

gcloud organizations add-iam-policy-binding ORGANIZATION_ID \
    --member="serviceAccount:service-AGENT_PROJECT_NUMBER@gcp-sa-dialogflow.iam.gserviceaccount.com" \
    --role="roles/dlp.deidentifyTemplatesReader"
```

Then create a `SecuritySettings` resource (console: **Agent Settings** > **Security** > **Manage security settings** > **Create security settings**) with these fields, and assign it to the agent by setting `security_settings` on the `Agent` type (**Security settings** drop-down > **Save**):

- `display_name`: a descriptive name.
- `redaction_strategy`: `REDACT_WITH_SERVICE`.
- `redaction_scope`: `REDACT_DISK_STORAGE`.
- `inspect_template`: your inspection template resource path.
- `deidentify_template`: your de-identification template resource path.

## Options / Props

### Redaction options

| Mechanism | Scope | Configuration point | Best for |
|---|---|---|---|
| Consent-based redaction | End-user utterances and parameters | **Agent Settings** > **General** > **Logging settings** | End-user control over transcript logging based on explicit consent. |
| Parameter redaction | Specific intent or form parameters | Intent settings or page form settings | Removing known parameters (account numbers, addresses) from logs. |
| Sensitive Data Protection integration | Utterances, agent responses, parameters, webhook payloads | Project-level security settings | Automated pattern matching, infoType classification, masking, tokenization. |

## Notes

- Parameter redaction applies to text-based user input. Session parameters (fulfillment presets or passed by upstream clients) have no `redact` field in the `v3` / `v3beta1` API; a **Redact in log** option may appear for presets under experimental access but do not rely on it. Use Sensitive Data Protection security settings, intent / form parameter extraction with redaction, or consent-based redaction.
- `REDACT_WITH_SERVICE` matches configured infoTypes (for example `CREDIT_CARD_NUMBER`, `US_SOCIAL_SECURITY_NUMBER`, `EMAIL_ADDRESS`, `PHONE_NUMBER`); opaque values such as internal identifiers or confirmation tokens are not redacted unless a predefined or custom infoType matches. It requires `redaction_scope` `REDACT_DISK_STORAGE` to redact persisted data.
- If no inspect template is set, a default template with only a subset of infoType detectors is used; create a custom template. If no de-identification template is set, detected data is replaced with `[redacted]`.
- The inspect template, de-identification template and security settings must be in the same region. Creating or updating security settings validates template read access immediately and fails if permissions are missing. With templates in the agent's project, the default `roles/dialogflow.serviceAgent` role grant already provides template read permissions; explicit bindings are mainly for other projects or the organization. Updates take effect within one hour.
- Behavior when enabled: conversation history, Cloud Logging entries and BigQuery export payloads reflect redactions. Exported audio is redacted only when `audio_export_settings.enable_audio_redaction` is `true`, for end-user input audio only (synthesized agent audio is not redacted). Redaction affects storage and logs only; the live session still evaluates parameters in memory.
- De-identification methods of Sensitive Data Protection: masking (obscures characters with a masking character, optionally preserving prefix or suffix characters), replacement (a static token or the infoType name, for example `[redacted]` or `[EMAIL_ADDRESS]`), crypto-based tokenization or pseudonymization (surrogate tokens encrypted by using a cryptographic key; authorized workflows can re-identify tokens), and hashing (a one-way cryptographic hash).
- Sensitive Data Protection (formerly Cloud DLP) belongs to `gcp-sdp-fraud-defense`.
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/redaction (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [security-settings.md](./security-settings.md)
- [conversation-history.md](./conversation-history.md)
- [logging.md](./logging.md)
- [export-bq.md](./export-bq.md)
