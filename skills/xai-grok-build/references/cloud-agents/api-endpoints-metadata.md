---
source: https://docs.grok.com/build/agents-window/cloud-agent/api/endpoints
---

# Cloud Agents API: metadata endpoints

Endpoints that describe the caller and the choices available when creating an agent: API key info, models, and GitHub repositories.

## Signature / Usage

A first request from this page (all operations are under Options / Props):

```bash
curl --request GET \
  --url https://api.cursor.com/v1/me \
  -u YOUR_API_KEY:
```

## Options / Props

### API key info

**GET /v1/me**

Retrieve information about the API key being used for authentication.

#### Response fields

`apiKeyName` string — Display name of the API key.

`createdAt` string — When the API key was created (ISO 8601).

`userId` integer (user-scoped keys) — Numeric Grok Build user ID of the API key's owner. Omitted for service-account / team API keys, which aren't tied to a specific user.

`userEmail` string (user-scoped keys) — Email address of the API key's owner.

`userFirstName`, `userLastName` string (user-scoped keys)

First and last name of the API key's owner, when populated.

```bash
curl --request GET \
  --url https://api.cursor.com/v1/me \
  -u YOUR_API_KEY:
```

**Response (user-scoped key):**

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

**Response (service-account key):**

```json
{
  "apiKeyName": "Production Service Account",
  "createdAt": "2026-04-13T18:30:00.000Z"
}
```

### List models

**GET /v1/models**

Returns the recommended models you can pass to the `model.id` field on [Create An Agent](./api-endpoints-agents-runs.md#create-an-agent), along with the parameters and variants each model accepts. Model parameters use the same `model.params` shape as the [TypeScript SDK ModelSelection](https://docs.grok.com/build/agents-window/sdk/typescript#modelselection).

> [!NOTE]
>
> To use the configured default model, omit `model` from the request body entirely. Grok Build resolves your user default model, then your team default model, then a system default.

#### Response fields

Each item in `items` describes one model:

`id` string — Pass this value as model.id when creating an agent.

`displayName` string — Human-readable name shown in the Grok Build UI.

`description` string (optional) — Short description of the model.

`aliases` array (optional) — Alternate IDs that resolve to the same model (for example, composer-latest).

`parameters` array (optional) — Per-model parameter definitions. Each entry has an id, optional displayName, and a values array of permitted \{ value, displayName? } entries. Use these to populate model.params on the create request.

`variants` array (optional) — Concrete id+params combinations the model accepts. Each entry has a params array (which may be empty), a displayName, an optional description, and an optional isDefault flag.

```bash
curl --request GET \
  --url https://api.cursor.com/v1/models \
  -u YOUR_API_KEY:
```

**Response:**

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

### List GitHub repositories

**GET /v1/repositories**

List GitHub repositories accessible to the authenticated user through Grok Build's GitHub App installation.

> [!NOTE]
>
> This endpoint returns GitHub repositories only. Repositories on GitLab, Bitbucket Cloud, and Azure DevOps are not listed here, even though you can create agents against them with [Create An Agent](./api-endpoints-agents-runs.md#create-an-agent).
>
> GitHub Enterprise Server repositories aren't listed either. Service account API keys always get an empty list, because the endpoint reads the caller's personal GitHub connection. In both cases, create the agent with the repository URL.

> [!WARNING]
>
> **This endpoint has strict rate limits.**
>
> Limit requests to **5 per minute** and **30 per hour** for each caller. Requests with a service account API key count against the service account, and requests with a user API key count against the user.
>
> This request can take tens of seconds to respond for users with access to many repositories.
>
> Make sure to handle this information not being available gracefully.

```bash
curl --request GET \
  --url https://api.cursor.com/v1/repositories \
  -u YOUR_API_KEY:
```

**Response:**

```json
{
  "items": [
    {
      "url": "https://github.com/your-org/your-repo"
    }
  ]
}
```

## Notes

- Model IDs and display names are copied verbatim from the source; call `GET /v1/models` for the models your key can use. These are Grok Build's model parameters, distinct from the Claude API or Codex model configuration (skills `anthropic-api-core`, `openai-codex`).
- Source: https://docs.grok.com/build/agents-window/cloud-agent/api/endpoints (retrieved 2026-12-23)

## Related

- [api-endpoints-agents-runs.md](./api-endpoints-agents-runs.md)
- [api-endpoints-automations.md](./api-endpoints-automations.md)
