---
source: https://docs.cloud.google.com/api-gateway/docs/creating-api
---

# Create, list, update and delete an API

An API in API Gateway is the container for API configs and gateways. This page shows the gcloud commands to manage it, the ID rules and domain-scoped projects.

## Signature / Usage

### Create an API

```bash
gcloud config list project
```

```bash
gcloud config set project PROJECT_ID
```

```bash
gcloud api-gateway apis create --help
```

```bash
gcloud api-gateway apis create API_ID
```

Describe the new API:

```bash
gcloud api-gateway apis describe API_ID 
```

Output form from the source:

```text
      createTime: '2020-02-29T21:52:20.297426875Z'
      displayName: API_ID
      managedService: MANAGED_SERVICE_NAME.apigateway.PROJECT_ID.cloud.goog
      name: projects/PROJECT_ID/locations/global/apis/API_ID
      state: ACTIVE
      updateTime: '2020-02-29T21:52:20.647923711Z'
```

### List APIs

```bash
gcloud api-gateway apis list 
```

Output form:

```text
  NAME                                              DISPLAY_NAME  MANAGED_SERVICE                          STATE
  projects/PROJECT_ID/locations/global/apis/API_ID  API_ID        MANAGED_SERVICE_NAME.apigateway.PROJECT_ID.cloud.goog  ACTIVE
```

### Update an API

```bash
  gcloud api-gateway apis update API_ID \
    --update-labels=a=1,b=2
```

```bash
gcloud api-gateway apis update --help
```

### Delete an API

To delete an API, delete the API Gateways associated with the API and its API configs first (list them with the command below and delete each with `gcloud api-gateway gateways delete`, see [deploying-api.md](./deploying-api.md)), then delete the API configs associated with the API, then delete the API:

```bash
gcloud api-gateway gateways list --filter='apiConfig:"projects/PROJECT_ID/locations/global/apis/API_ID"'
```

```bash
gcloud api-gateway api-configs delete CONFIG_ID --api=API_ID 
```

```bash
gcloud api-gateway apis delete API_ID 
```

## Options / Props

### API ID requirements

| Rule |
|---|
| Maximum length of 63 characters |
| Only lowercase letters, numbers or dashes |
| Must not start with a dash |
| Must not contain an underscore |

### `gcloud api-gateway apis create` options named in the source

| Flag | Description |
|---|---|
| `--async` | Return control to the terminal immediately, without waiting for the operation to complete |
| `--display-name=NAME` | Display name shown in the UI. Do not use spaces; use hyphens and underscores. Default is `API_ID` |
| `--labels=KEY1=VALUE1,KEY2=VALUE2,...` | Labels associated with the API config (wording as in the source) |
| `--managed-service` | A pre-existing managed service for the API |

### Update flags

| Flag |
|---|
| `--display-name` |
| `--update-labels` |
| `--clear-labels` |
| `--remove-labels` |

## Notes

- Source: https://docs.cloud.google.com/api-gateway/docs/creating-api (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- After creation only the labels and display name of an API can be updated.
- Domain-scoped projects: if the project ID contains a colon (for example `example.com:my-project`) you must provide a valid managed service with `--managed-service` when creating an API. "Scoping projects to a domain is a legacy feature. You cannot create new domain-scoped projects."
- Deleting an API: "If you deployed an API config to a gateway, then deleting the API causes the gateway to stop serving traffic." Required order: delete the gateways associated with the API and its API configs, delete the API configs, then delete the API. Try the deletion in a disposable project first.
- All commands checked against gcloud 593.0.0 `api-gateway apis` help (`create`, `describe`, `list`, `update`, `delete`) and `api-gateway gateways list` / `api-configs delete`; flags used exist in GA.
- The source also shows the Console steps for creating (via "Deploy an API to a gateway"), listing, updating and deleting an API.

## Related

- [creating-api-config.md](./creating-api-config.md)
- [deploying-api.md](./deploying-api.md)
- [configure-dev-env.md](./configure-dev-env.md)
