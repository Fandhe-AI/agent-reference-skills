---
source: https://docs.cloud.google.com/apigee/docs/apihub/spec-boost
---

# Specification boost add-on

Specification boost is an AI-powered add-on in Apigee API hub (Preview, Pre-GA Offerings Terms) with two capabilities, enabled independently or together. **Boost specifications** enriches existing OpenAPI specifications registered in API hub; **Generate specifications** infers OpenAPI specifications from live Apigee X runtime traffic. The source page applies to **Apigee** and **Apigee hybrid**, but specification generation supports Apigee X only.

## Signature / Usage

Console: **API hub > Add-on management**, **Specification boost** card (**Enable add-on** or **Manage**), then select the capabilities. In the REST API each capability is a separate add-on resource configured with `addons.manageConfig`. `manageConfig` replaces the existing configuration.

### Enable Boost specifications

```bash
curl --location \
  'https://apihub.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/addons/system-specboost:manageConfig' \
  --header "Authorization: Bearer $(gcloud auth print-access-token)" \
  --header 'Content-Type: application/json' \
  --data '{
    "name": "projects/PROJECT_ID/locations/LOCATION/addons/system-specboost",
    "config": {
      "allDataAddonConfig": {
        "enabled": true
      }
    }
  }'
```

### Enable Generate specifications

List the gateway plugin instances of the attached runtime projects and copy the `name` of each entry whose `sourceProjectId` matches an Apigee X runtime project (the list also contains Apigee hybrid instances; include only Apigee X ones):

```bash
curl --location \
  'https://apihub.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/plugins/system-apigee-x-and-hybrid/instances' \
  --header "Authorization: Bearer $(gcloud auth print-access-token)"
```

Enable for specific Apigee X environments, including every Apigee X plugin instance and environment that you want enabled:

```bash
curl --location \
  'https://apihub.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/addons/system-spec-generation:manageConfig' \
  --header "Authorization: Bearer $(gcloud auth print-access-token)" \
  --header 'Content-Type: application/json' \
  --data '{
    "name": "projects/PROJECT_ID/locations/LOCATION/addons/system-spec-generation",
    "config": {
      "gatewayPluginAddonConfig": {
        "gatewayPluginConfigs": [
          {
            "pluginInstance": "projects/PROJECT_ID/locations/LOCATION/plugins/system-apigee-x-and-hybrid/instances/PLUGIN_INSTANCE_ID",
            "apigeeXHybridConfig": {
              "environmentFilter": {
                "environments": [
                  "ENVIRONMENT_1",
                  "ENVIRONMENT_2"
                ]
              }
            }
          }
        ]
      }
    }
  }'
```

Or for all existing environments of the runtime project (don't set both `allEnvironments` and `environments` in the same `environmentFilter`):

```bash
curl --location \
  'https://apihub.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/addons/system-spec-generation:manageConfig' \
  --header "Authorization: Bearer $(gcloud auth print-access-token)" \
  --header 'Content-Type: application/json' \
  --data '{
    "name": "projects/PROJECT_ID/locations/LOCATION/addons/system-spec-generation",
    "config": {
      "gatewayPluginAddonConfig": {
        "gatewayPluginConfigs": [
          {
            "pluginInstance": "projects/PROJECT_ID/locations/LOCATION/plugins/system-apigee-x-and-hybrid/instances/PLUGIN_INSTANCE_ID",
            "apigeeXHybridConfig": {
              "environmentFilter": {
                "allEnvironments": true
              }
            }
          }
        ]
      }
    }
  }'
```

Poll the long-running operation until `"done": true`, or check the add-on state:

```bash
curl --location \
  'https://apihub.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/operations/OPERATION_ID' \
  --header "Authorization: Bearer $(gcloud auth print-access-token)"
```

```bash
curl --location \
  'https://apihub.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/addons/system-spec-generation' \
  --header "Authorization: Bearer $(gcloud auth print-access-token)"
```

### Stop specification generation only

```bash
curl --location \
  'https://apihub.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/addons/system-spec-generation:manageConfig' \
  --header "Authorization: Bearer $(gcloud auth print-access-token)" \
  --header 'Content-Type: application/json' \
  --data '{
    "name": "projects/PROJECT_ID/locations/LOCATION/addons/system-spec-generation",
    "config": {
      "gatewayPluginAddonConfig": {
        "gatewayPluginConfigs": []
      }
    }
  }'
```

To stop it for specific runtime projects or environments only, call `manageConfig` with the remaining `gatewayPluginConfigs` entries and `environments`.

### Disable Boost specifications

```bash
curl --location \
  'https://apihub.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/addons/system-specboost:manageConfig' \
  --header "Authorization: Bearer $(gcloud auth print-access-token)" \
  --header 'Content-Type: application/json' \
  --data '{
    "name": "projects/PROJECT_ID/locations/LOCATION/addons/system-specboost",
    "config": {
      "allDataAddonConfig": {
        "enabled": false
      }
    }
  }'
```

To disable the whole add-on, disable `system-specboost` and, if enabled, clear `gatewayPluginConfigs` of `system-spec-generation`.

## Options / Props

### Capabilities

| Capability | Add-on resource | Input | Catalog behavior |
|---|---|---|---|
| Boost specifications | `system-specboost` | Existing OpenAPI specifications in API hub | Uses Gemini to add descriptions, examples and error details; stores the boosted version alongside the original without overwriting it. |
| Generate specifications | `system-spec-generation` | Runtime traffic from attached Apigee X environments | Daily OpenAPI snapshots staged for review until you approve, edit or merge them. |

If both are enabled, every generated specification saved to the catalog is also boosted asynchronously.

### How generation works

| Step | Detail |
|---|---|
| Observe traffic | Non-streaming `GET`, `POST`, `PUT`, `PATCH`, `DELETE` requests and responses with JSON payloads (up to 256 KB per body) for proxies deployed in the selected environments. Raw JSON values are scrubbed during inference and not stored, logged or exported. |
| Infer | Parses JSON bodies, HTTP headers, parameters and status codes into an OpenAPI specification per proxy. |
| Snapshot | One snapshot per active proxy every day, so rarer operations and fields are captured across multi-day ranges. |
| Map | Matches by proxy name, Apigee environment and Google Cloud project to an existing API, version, deployment and specification; you can pick another target. |
| Approve | Nothing is published without your explicit approval. |

### Review and merge

| Task | Detail |
|---|---|
| Open | **API hub > API specification**, **Generated API specifications** table, **Review and Approve**. |
| Date range | **Generated specification date range** merges the daily snapshots into a temporary view; nothing is stored until **Save association**. |
| Associate | Select **API**, **Version**, **Deployment** and **Specification** (all required; pre-filled on automatic match), or **Add spec** to create a new specification file. |
| Save new | Copy the generated content into the **Modified specification** pane, edit if needed, **Save association**. |
| Merge drift | Differences from the catalog specification are highlighted; copy the wanted sections into the **Modified specification** pane, then **Save association**. |

### Roles

| Task | Role |
|---|---|
| Enable, configure or disable the add-on | **Cloud API hub Addons Admin** (`roles/apihub.addonsAdmin`) on the host project. |
| List runtime plugin instances, poll operations | **Cloud API Hub Viewer** (`roles/apihub.viewer`) or **Cloud API Hub Admin** (`roles/apihub.admin`), or `apihub.plugininstances.list` and `apihub.operations.get`. |
| Review and save generated specifications | **Cloud API Hub Editor** (`roles/apihub.editor`) or **Cloud API Hub Admin**, or a custom role with `apihub.generatedSpecApis.list`, `.get`, `.retrieveGeneratedSpecView`, `.associate`, `apihub.apis.list`, `apihub.versions.list`, `apihub.deployments.list`, `apihub.specs.list`, `.create`, `.update`. |

### Placeholders

| Name | Description |
|---|---|
| `PROJECT_ID` / `LOCATION` | Host project ID and region of your API hub instance. |
| `PLUGIN_INSTANCE_ID` | Plugin instance ID of the Apigee X runtime project under `system-apigee-x-and-hybrid`. |
| `ENVIRONMENT_1`, `ENVIRONMENT_2` | Apigee X environments whose traffic to analyze. |
| `OPERATION_ID` | Operation ID from the `name` field of the `manageConfig` response. |

### Supported regions

**Generate specifications** is supported in all API hub regions. **Boost specifications** is supported only in `us-central1`, `us-east4`, `us-west1`, `europe-west1`, `europe-west2`, `europe-west3`, `europe-west4`, `europe-southwest1`, `asia-east1`, `asia-northeast1`, `asia-south1`, `asia-southeast1` and `australia-southeast2`.

### Limitations

| Limitation |
|---|
| Generation supports Apigee X traffic only; not Apigee hybrid, Apigee Edge, Edge for Private Cloud (OPDK), API Gateway or Cloud Endpoints. |
| Generation skips other methods, non-JSON payloads, bodies over 256 KB, streaming-enabled proxies, SOAP and GraphQL APIs. |
| The Apigee X organization must be in a Google Cloud project attached to API hub as a runtime project. |
| You can't select specific files to boost, and boosted content can't replace or be merged into the original file. |
| Not supported for projects protected by VPC Service Controls. |

## Notes

- Preview: subject to the "Pre-GA Offerings Terms"; features are available "as is" and might have limited support.
- AI can make mistakes: review generated and boosted specifications before saving or using them in production.
- When **Boost specifications** is enabled, all specification files are boosted asynchronously, and any new or updated specification file (including a generated specification saved to the catalog) is then boosted automatically.
- View results on the API version details page (**Versions** tab, **Specification file** section): the **Boosted specification** column lists the boosted file; **View diff** in the row's more actions menu compares it with the original.
- Only JSON values are scrubbed; JSON keys are kept as schema property names, so don't pass sensitive information in keys.
- Generation never modifies your Apigee proxy configurations, policies or backend behavior.
- Timing: enabling **Generate specifications** the first time can take 25-30 minutes (later changes about 2-3 minutes); enabling **Boost specifications** up to 10 minutes; disabling the whole add-on up to 5 minutes.
- Disabling a capability stops new snapshots or boosted versions; specifications already saved are unchanged.
- Pricing: no additional charge during Preview; pricing will be announced before general availability.
- Source: https://docs.cloud.google.com/apigee/docs/apihub/spec-boost (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/apigee/docs/apihub/release-notes (December 11, 2026: specification generation; retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [manage-specifications.md](./manage-specifications.md)
- [validate-spec.md](./validate-spec.md)
- [manage-project-associations.md](../apihub-overview-provision/manage-project-associations.md)
