---
source: https://docs.cloud.google.com/api-gateway/docs/deploying-api
---

# Deploy an API to a gateway

Deploying an API config to a gateway creates the external `gateway.dev` URL. This page covers creating, listing, updating and deleting gateways with gcloud.

## Signature / Usage

### Create a gateway

```bash
gcloud api-gateway gateways create --help
```

```bash
gcloud api-gateway gateways create GATEWAY_ID \
 --api=API_ID --api-config=CONFIG_ID \
 --location=GCP_REGION 
```

```bash
gcloud api-gateway gateways describe GATEWAY_ID \
 --location=GCP_REGION 
```

```text
apiConfig: projects/PROJECT_ID/locations/global/apis/API_ID/configs/CONFIG_ID
createTime: '2020-02-05T13:44:12.997862831Z'
defaultHostname: my-gateway-a12bcd345e67f89g0h.uc.gateway.dev
displayName: GATEWAY_ID
name: projects/PROJECT_ID/locations/GCP_REGION/gateways/GATEWAY_ID
serviceAccount:
 email: gateway-111111@222222-tp.iam.gserviceaccount.com
state: ACTIVE
updateTime: '2020-02-05T13:45:00.844705087Z'
```

Gateway URL form:

```text
https://GATEWAY_ID-HASH.REGION_CODE.gateway.dev
```

### List gateways

```bash
gcloud api-gateway gateways list 
```

```bash
gcloud api-gateway gateways list --location=GCP_REGION 
```

Adapted (not in the official docs): removed the trailing `\` after the last argument, which made the shell wait for another line.

```bash
gcloud api-gateway gateways list \
--filter="apiConfig:projects/PROJECT_ID/locations/global/apis/API_ID/*"
```

```bash
gcloud api-gateway gateways list \
--filter="apiConfig:projects/PROJECT_ID/locations/global/apis/API_ID/configs/CONFIG_ID" \
--project=PROJECT_ID
```

### Update a gateway

```bash
gcloud api-gateway gateways update GATEWAY_ID \
UPDATE_OPTIONS --api=API_ID --location=GCP_REGION   
```

Deploy a different API config:

```bash
gcloud api-gateway gateways update GATEWAY_ID \
--api-config=NEW_CONFIG_ID --api=API_ID --location=GCP_REGION 
```

### Delete a gateway

```bash
gcloud api-gateway gateways delete GATEWAY_ID \
--location=GCP_REGION 
```

## Options / Props

### Gateway ID requirements

| Rule |
|---|
| Maximum length of 49 characters |
| Only lowercase letters, numbers or dashes |
| Must not start with a dash |
| Must not contain an underscore |

### Allowed `GCP_REGION` values

| Region |
|---|
| `asia-northeast1` |
| `australia-southeast1` |
| `europe-west1` |
| `europe-west2` |
| `us-east1` |
| `us-east4` |
| `us-central1` |
| `us-west2` |
| `us-west3` |
| `us-west4` |

### Options for `gateways create` named in the source

| Flag | Description |
|---|---|
| `--async` | Return control immediately without waiting for the operation to complete |
| `--display-name=NAME` | Display name; do not use spaces. Default is `GATEWAY_ID` |
| `--labels=KEY1=VALUE1,KEY2=VALUE2,...` | Labels associated with the gateway |
| `--enable-streaming` | Streaming support (Public Preview). Create-time only; cannot be modified afterwards. If omitted, API Gateway selects the mode automatically. If the flag is not recognized, run `gcloud components update` |

## Notes

- Source: https://docs.cloud.google.com/api-gateway/docs/deploying-api (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/api-gateway/gateways/create (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the gateway-list filter example ended with `--filter="apiConfig:projects/PROJECT_ID/locations/global/apis/API_ID/*" \` with a dangling backslash.
- A gateway can be updated to deploy a different API config, change the display name or change labels. Streaming mode cannot be changed by update.
- Recreating a gateway within 34 days (from the `gcloud api-gateway gateways create` reference; the API Gateway guide for this page doesn't mention it): a gateway created without `--enable-streaming` that reuses the ID, project, and location of a non-streaming gateway deleted in the last 34 days is created as a non-streaming gateway and keeps the hostname it had before. This does not apply when the API config configures a Model Router. Otherwise, within that 34-day window, a backend deadline over 600 seconds requires `--enable-streaming` or the create fails. With the flag, the gateway is created as a streaming gateway, which gets a different hostname. This override is one-way: later recreates without the flag follow the default mode and may not get the earlier hostname back.
- Gateways only support API configs created under the same API. To deploy an API config created under another API, create a new gateway or use a gateway that already serves configs under that API.
- Zero-downtime update model: during deployment some requests might still be handled by the previous API config; with multiple regions and gateways, redeploy the updated API config in each region separately.
- Model routing: "Gateways that use model routing can instead get a hostname in a second `gateway.dev` format, for example `https://my-gateway-123456789012.us-central1.gateway.dev`. Gateways created earlier keep their existing hostname, which for model routing is a `run.app` hostname."
- Suspected error left as written: the describe output shows `serviceAccount: email: ...`; in the Discovery documents for API Gateway v1 and v1beta, `ApigatewayGateway` has `apiConfig`, `createTime`, `defaultHostname`, `displayName`, `effectiveStreamingMode`, `labels`, `name`, `state`, `streamingMode` and `updateTime`, and no `serviceAccount`.
- Deleting a gateway permanently removes it and its associated configuration from the project. Try it in a disposable project first.
- gcloud 593.0.0 help confirms `gateways create --enable-streaming` in GA and the `--api-config` / `--api` / `--location` flags for create and update. The `UPDATE_OPTIONS` placeholder is the source's wording; `--api` applies together with `--api-config`.
- The source also shows the Console steps and links to the monitoring and "pass data to and from the backend" pages.

## Related

- [creating-api-config.md](./creating-api-config.md)
- [deployment-model.md](./deployment-model.md)
- [using-custom-domains.md](./using-custom-domains.md)
