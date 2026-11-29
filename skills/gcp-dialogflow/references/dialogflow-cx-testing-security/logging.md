---
source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/logging
---

# Cloud logging

Dialogflow API requests and responses can optionally be logged to Cloud Logging for your agent, and you can control the region in which the logs are stored.

## Signature / Usage

- Enable or disable in the logging options of the agent's general settings.
- Browse logs in the Logs Explorer once enabled.
- When redirecting log sinks, filter Dialogflow Cloud logs with `LOG_ID("dialogflow-runtime.googleapis.com/requests")`.
- By default log entries go to the `_Default` logs bucket, which is global; for data residency route them to a region-specific logs bucket (regionalized logs).

With parameter redaction enabled, the redaction page shows logged text like this (the end user said "My address is 1600 Amphitheatre Parkway" and the address resolved to an `address` parameter):

```text
My address is $address_redacted
```

## Notes

- Partial list of log entry titles used by Dialogflow: Dialogflow Request, Dialogflow Response, Dialogflow webhook request, Dialogflow webhook response, Dialogflow webhook error.
- Request and response entries have a `jsonPayload` field in JSON format, resembling the like-named Dialogflow REST requests and responses.
- If the Dialogflow response exceeds the Cloud Logging log entry size limit, the `QueryResult.diagnosticInfo` field is not included in the logs.
- At most 500 turns are logged for each conversation.
- The redaction page says that with redaction enabled, "Log entries in the Logs Explorer display redacted text strings, protecting log sinks from storing plain-text PII."
- Distance line: Cloud Logging itself (buckets, sinks, Logs Explorer) belongs to `gcp-observability`.
- Snippet taken from https://docs.cloud.google.com/dialogflow/cx/docs/concept/redaction
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/logging (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/redaction (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [redaction.md](./redaction.md)
- [security-settings.md](./security-settings.md)
- [conversation-history.md](./conversation-history.md)
