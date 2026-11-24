---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/grant-access-open-models
---

# Grant User Access to Open Models

To enable open models and send prompt requests, a Google Cloud administrator must set the required permissions and verify that the organization policy allows the required APIs.

## Signature / Usage

### Grant the Consumer Procurement Entitlement Manager role

Adapted (not in the official docs): added `--condition=None` (Notes).

```bash
gcloud projects add-iam-policy-binding  PROJECT_ID \
--member=PRINCIPAL --role=roles/consumerprocurement.entitlementManager --condition=None
```

### Grant the Agent Platform User role

Adapted (not in the official docs): added `--condition=None` (Notes).

```bash
gcloud projects add-iam-policy-binding  PROJECT_ID \
--member=PRINCIPAL --role=roles/aiplatform.user --condition=None
```

## Options / Props

| Requirement | Detail |
|---|---|
| Consumer Procurement Entitlement Manager IAM role | Anyone granted this role can enable open models in Model Garden. |
| `aiplatform.endpoints.predict` permission | Included in the Agent Platform User role; required to make prompt requests. |
| Organization policy API allowance | `cloudcommerceconsumerprocurement.googleapis.com` (Cloud Commerce Consumer Procurement API) must be allowed if an organization policy restricts service usage. |
| Model Garden policy | If an organization policy restricts model usage in Model Garden, it must allow access to open models. |

## Notes

- `PRINCIPAL` takes the form `user|group|serviceAccount:email` or `domain:domain`, for example `user:cloudysanfrancisco@gmail.com`, `group:admins@example.com`, `serviceAccount:test123@example.domain.com`, or `domain:example.domain.com`.
- The source's sample output shows `roles/roles/consumerprocurement.entitlementManager`; the correct role is the one in the command, `roles/consumerprocurement.entitlementManager`.
- The source also shows the console flow (IAM page > **Edit principal** > add the two roles > **Save**).
- Both bindings are project-level. Per the table, the entitlement role enables models and `aiplatform.endpoints.predict` sends prompts, so a principal that only calls an enabled model needs only the latter (not in the official docs).
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/grant-access-open-models (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Role scope (not in the official docs): the roles on this page are granted on the project unless stated otherwise, and project-level grants apply to all resources in the project.
- Adapted from the official docs: added `--condition=None` to both grants (an unconditional binding); without it, gcloud 593.0.0 prompts for a condition, or fails in non-interactive mode, when the policy has conditional bindings.

## Related

- [use-open-models.md](./use-open-models.md)
- [call-open-model-apis.md](./call-open-model-apis.md)
- [control-model-access.md](./control-model-access.md)
