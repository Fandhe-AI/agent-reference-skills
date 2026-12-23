---
source: https://opencode.ai/docs/console/api/
---

# Service Account API Key

Create a models-only service account key for CI, then authenticate Console API requests with it.

```bash
export SERVICE_API_KEY="oc_sk_..."
```

```bash
curl --fail-with-body "https://opencode.ai/inference/v1/models" \
  --header "Authorization: Bearer oc_sk_..."
```

A key that only calls models needs:

```text
Permissions: Models only
```

## Notes

- Owners and admins create service accounts in **API › Service accounts** with **New service account** and **API key** as the sign-in method; **Add key** under **Sign-in** adds another. The full key is shown only once. Store it in a secrets manager, not in the repository.
- Optional **Expiration**: Never, 1, 7, 30, or 90 days, or Custom (1 to 365 days); owners and admins can restrict the choices. Expired keys cannot be renewed.
- Requests outside a key's permissions return HTTP `403`; revoked or expired keys return HTTP `401`.
- New keys start at **Models only**. **Read only**, **Full access** and **Custom** are the other presets. Member, tag, role, key and email writes always need a **Custom** key, and no API key can pay, change billing details, change SSO settings, or delete the workspace.
- Personal keys (**API keys** in the account menu) act as the member who created them; service account usage counts to the service account's budget.
