---
source: https://docs.grok.com/build/agents-window/cloud-agent/api/endpoints
---

# Cloud Agents API: metadata endpoints

Endpoints that describe the caller and the choices available when creating an agent: API key info, models, and GitHub repositories.

## Signature / Usage

```bash
curl --request GET \
  --url https://api.cursor.com/v1/me \
  -u YOUR_API_KEY:
```

```json
{
  "apiKeyName": "Production API Key",
  "userId": 42,
  "createdAt": "2026-04-13T18:30:00.000Z",
  "userEmail": "developer@example.com",
  "userFirstName": "Alex",
  "userLastName": "Rivera"
}
```

```bash
curl --request GET \
  --url https://api.cursor.com/v1/models \
  -u YOUR_API_KEY:
```

```json
{
  "items": [
    {
      "id": "composer-2",
      "displayName": "Composer 2",
      "aliases": ["composer-latest", "composer"],
      "parameters": [
        {
          "id": "fast",
          "displayName": "Fast",
          "values": [
            { "value": "false" },
            { "value": "true", "displayName": "Fast" }
          ]
        }
      ],
      "variants": [
        {
          "params": [{ "id": "fast", "value": "true" }],
          "displayName": "Composer 2",
          "isDefault": true
        },
        {
          "params": [{ "id": "fast", "value": "false" }],
          "displayName": "Composer 2"
        }
      ]
    },
    {
      "id": "claude-4.6-sonnet-thinking",
      "displayName": "Claude 4.6 Sonnet (Thinking)",
      "variants": [
        {
          "params": [],
          "displayName": "Claude 4.6 Sonnet (Thinking)",
          "isDefault": true
        }
      ]
    }
  ]
}
```

```bash
curl --request GET \
  --url https://api.cursor.com/v1/repositories \
  -u YOUR_API_KEY:
```

```json
{
  "items": [
    {
      "url": "https://github.com/your-org/your-repo"
    }
  ]
}
```

## Options / Props

| Method and path | Purpose |
| :-- | :-- |
| `GET /v1/me` | API key info: `apiKeyName`, `createdAt`, and for user-scoped keys `userId`, `userEmail`, `userFirstName`, `userLastName` |
| `GET /v1/models` | Recommended models for `model.id`: `id`, `displayName`, `description`, `aliases`, `parameters` (`id`, `displayName`, `values`), `variants` (`params`, `displayName`, `description`, `isDefault`) |
| `GET /v1/repositories` | GitHub repositories reachable through Grok Build's GitHub App installation |

## Notes

- Source: https://docs.grok.com/build/agents-window/cloud-agent/api/endpoints (retrieved 2026-12-07)
- Model IDs and display names are copied verbatim from the source; call `GET /v1/models` for the models your key can use. These are Grok Build's model parameters, distinct from the Claude API or Codex model configuration (skills `anthropic-api-core`, `openai-codex`).
- `userId`, `userEmail`, and names are omitted for service-account / team API keys, which aren't tied to a specific user.
- To use the configured default model omit `model` from the create request; Grok Build resolves your user default model, then your team default model, then a system default.
- Repositories: GitHub only. GitLab, Bitbucket Cloud, Azure DevOps, and GitHub Enterprise Server repositories aren't listed even though agents can be created against them with the repository URL. Service account API keys always get an empty list because the endpoint reads the caller's personal GitHub connection.
- Strict rate limits: 5 per minute and 30 per hour for each caller (service account requests count against the service account, user API key requests against the user). The request can take tens of seconds for users with access to many repositories; handle the information being unavailable gracefully.

## Related

- [api-endpoints-agents-runs.md](./api-endpoints-agents-runs.md)
- [api-endpoints-automations.md](./api-endpoints-automations.md)
