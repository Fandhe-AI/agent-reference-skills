---
source: https://firebase.google.com/docs/ai-logic/cloud-audit-logs
---

# Cloud Audit Logs for Firebase AI Logic

Cloud Audit Logs track administrative and data-access operations on Firebase AI Logic resources, to monitor access and configuration changes. You query them in the Logs Explorer.

## Signature / Usage

In the Google Cloud console, open the [Logs Explorer](https://console.cloud.google.com/logs/query), paste this into the **Query** field, and click **Run query**.

```text
protoPayload.serviceName="firebasevertexai.googleapis.com"
```

To filter one method, use its full name, for example:

```text
protoPayload.methodName="google.firebase.vertexai.v1beta.ConfigService.UpdateConfig"
```

The method names in the table below are prefixed with `google.firebase.vertexai.v1beta.`. None of those audit-logged methods is a long-running or streaming operation.

## Options / Props

| Method | Audit log type | Permission (type) |
| --- | --- | --- |
| `ConfigService.GetConfig` | Data access | `firebasevertexai.configs.get` (`ADMIN_READ`) |
| `ConfigService.UpdateConfig` | Admin activity | `firebasevertexai.configs.update` (`ADMIN_WRITE`) |
| `TemplateService.CreatePromptTemplate` | Admin activity | `firebasevertexai.promptTemplates.create` (`ADMIN_WRITE`) |
| `TemplateService.DeletePromptTemplate` | Admin activity | `firebasevertexai.promptTemplates.delete` (`ADMIN_WRITE`) |
| `TemplateService.GetPromptTemplate` | Data access | `firebasevertexai.promptTemplates.get` (`ADMIN_READ`) |
| `TemplateService.ListPromptTemplates` | Data access | `firebasevertexai.promptTemplates.list` (`ADMIN_READ`) |
| `TemplateService.ModifyLock` | Admin activity | `firebasevertexai.promptTemplates.updateLock` (`ADMIN_WRITE`) |
| `TemplateService.UpdatePromptTemplate` | Admin activity | `firebasevertexai.promptTemplates.update` (`ADMIN_WRITE`) |

## Notes

- Source: https://firebase.google.com/docs/ai-logic/cloud-audit-logs (retrieved 2026-12-23)
- The log category follows the `type` of the IAM permission a method needs: `DATA_READ`, `DATA_WRITE`, and `ADMIN_READ` produce [Data Access](https://cloud.google.com/logging/docs/audit#data-access) logs; `ADMIN_WRITE` produces [Admin Activity](https://cloud.google.com/logging/docs/audit#admin-activity) logs.
- More on audit logs: [types](https://cloud.google.com/logging/docs/audit#types), [entry structure](https://cloud.google.com/logging/docs/audit#audit_log_entry_structure), [storing and routing](https://cloud.google.com/logging/docs/audit#storing_and_routing_audit_logs), [pricing](https://cloud.google.com/stackdriver/pricing#logs-pricing-summary), [enabling Data Access logs](https://cloud.google.com/logging/docs/audit/configure-data-access).

### Methods that don't produce audit logs

The methods below, which include content generation and token counting, don't produce audit logs. A method may produce none because it is high volume with significant log generation and storage costs, has low auditing value, or is already covered by another audit or platform log.

All names are prefixed with `google.firebase.vertexai.v1beta.`.

| Service | Methods |
| --- | --- |
| `GenerativeService` | `BidiGenerateContent`, `CountTokens`, `GenerateContent`, `StreamGenerateContent`, `TemplateGenerateContent`, `TemplateStreamGenerateContent` |
| `LlmBidiService` | `BidiGenerateContent` |
| `PredictionService` | `CountTokens`, `GenerateContent`, `Predict`, `StreamGenerateContent`, `TemplateGenerateContent`, `TemplatePredict`, `TemplateStreamGenerateContent` |
| `TriggerService` | `CreateTrigger`, `DeleteTrigger`, `GetTrigger`, `ListTriggers`, `UpdateTrigger` |

## Related

- [Monitor costs, usage, and metrics](./monitoring.md)
- [Manage server prompt templates](./server-prompt-templates-manage-templates.md)
- [Authenticated-users mode](./auth-mode.md)
