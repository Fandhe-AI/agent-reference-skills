---
source: https://docs.cloud.google.com/api-gateway/docs/creating-api-config
---

# Create, list, update and delete an API config

An API config is created by uploading an API definition (OpenAPI spec, or gRPC service definition and configuration for gRPC services on Cloud Run). API configs cannot be modified except for labels and display name.

## Signature / Usage

### Create an API config

```bash
gcloud config list project
```

```bash
gcloud api-gateway api-configs create --help
```

```bash
gcloud api-gateway api-configs create CONFIG_ID \
      --api=API_ID --openapi-spec=API_DEFINITION \
      --project=PROJECT_ID --backend-auth-service-account=SERVICE_ACCOUNT_EMAIL
```

Describe it:

Adapted (not in the official docs): `--project=PROJECT_ID` is added so the command runs in the same project as the other commands of this procedure.

```bash
gcloud api-gateway api-configs describe CONFIG_ID \
      --api=API_ID --project=PROJECT_ID
```

```text
createTime: '2020-02-04T18:33:11.882707149Z'
displayName: CONFIG_ID
gatewayConfig:
      backendConfig:
        googleServiceAccount: 1111111@developer.gserviceaccount.com
labels: ''
name: projects/PROJECT_ID/locations/global/apis/API_ID/configs/CONFIG_ID
serviceRollout:
      rolloutId: 2020-02-04r2
state: ACTIVE
updateTime: '2020-02-04T18:33:12.219323647Z'
```

Enable the managed service (once, when the API is created):

Adapted (not in the official docs): `--project=PROJECT_ID` is added so the command runs in the same project as the other commands of this procedure.

```bash
gcloud services enable MANAGED_SERVICE_NAME.apigateway.PROJECT_ID.cloud.goog --project=PROJECT_ID
```

With options:

```bash
gcloud api-gateway api-configs create CONFIG_ID \
  --api=API_ID --openapi-spec=API_DEFINITION \
  --backend-auth-service-account=SERVICE_ACCOUNT_EMAIL \
  --async --display-name=MyConfig --labels=a=1,b=2
```

```bash
gcloud api-gateway api-configs list \
  --api=API_ID --format="table(name, labels)"
```

### List API configs

```bash
gcloud api-gateway api-configs list 
```

```bash
gcloud api-gateway api-configs list --api=API_ID 
```

### Update and delete

```bash
gcloud api-gateway api-configs update CONFIG_ID \
  --api=API_ID \
  --update-labels=a=1,b=2
```

```bash
gcloud api-gateway api-configs delete CONFIG_ID --api=API_ID --project=PROJECT_ID
```

## Options / Props

### API config ID requirements

| Rule |
|---|
| Maximum length of 63 characters |
| Only lowercase letters, numbers or dashes |
| Must not start with a dash |
| Must not contain an underscore |

### Options named in the source

| Flag | Description |
|---|---|
| `--async` | Return control to the terminal immediately |
| `--display-name=NAME` | Display name; do not use spaces. Default is `CONFIG_ID` |
| `--labels=KEY1=VALUE1,KEY2=VALUE2,...` | Labels associated with the API config |
| `--backend-auth-service-account` | Service account used to sign tokens for backends with authentication configured |
| `--display-name`, `--update-labels`, `--clear-labels`, `--remove-labels` | The only update options |

## Notes

- Source: https://docs.cloud.google.com/api-gateway/docs/creating-api-config (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Creating an API config can take several minutes; "Creation of a complex API config could take up to ten minutes". Only one config may be created for any API at a time; do not start another while one is being created.
- If the API does not exist, creating the API config also creates it.
- If you want OpenAPI 3.x, update the gcloud CLI components first to avoid upload errors. If `managedService` in the API definition is set to an ESPv2 Beta service, the `host` field (OpenAPI 2.0) or `server.url` field (OpenAPI 3.x) must be set to an `x-google-endpoint` extension in the API config.
- Quotas apply to the whole API, not an individual API config: any metric or limit a new API config declares replaces the definition for the whole API. If you rename or remove a metric, gateways still serving an earlier API config return errors for their quota-enforced methods.
- Deleting: "If you deployed the API config to a gateway, the API config may not be deleted until the gateway is no longer using that API config." Deploy a different API config to the gateway or delete the gateway first. Try deletions in a disposable project first.
- Suspected error left as written: the describe output shows `gatewayConfig: backendConfig: googleServiceAccount` and `serviceRollout: rolloutId`. In the Discovery document for API Gateway v1, `ApigatewayApiConfig` has `gatewayServiceAccount` and `serviceConfigId` ("Output only. The ID of the associated Service Config") and no `gatewayConfig` or `serviceRollout`; `gatewayConfig` (`ApigatewayGatewayConfig.backendConfig.googleServiceAccount`) exists only in v1beta, and `serviceRollout` is in neither version.
- To change an API definition, edit the OpenAPI spec and create a new API config with the same command.
- gcloud 593.0.0 help confirms `api-configs create` accepts `--grpc-files` or `--openapi-spec` (exactly one required), `--api`, `--async`, `--backend-auth-service-account`, `--display-name`, `--labels`.
- The source also shows the Console steps (API config is created when deploying an API to a gateway). The source's update sentence lists the options as "the following \`gcloud\`".
- Adapted from the official docs: in the "Create an API config" procedure the source passes `--project=PROJECT_ID` to `gcloud api-gateway api-configs create` but not to `api-configs describe` or `gcloud services enable`; `--project` applies only to the command it is given on and does not change the gcloud default project, so a command without it runs in whatever project is the default (`gcloud config list project` only shows it). The page adds `--project=PROJECT_ID` to those two commands (`--project` is a gcloud-wide flag; checked with gcloud 593.0.0).

## Related

- [creating-api.md](./creating-api.md)
- [deploying-api.md](./deploying-api.md)
- [configure-dev-env.md](./configure-dev-env.md)
