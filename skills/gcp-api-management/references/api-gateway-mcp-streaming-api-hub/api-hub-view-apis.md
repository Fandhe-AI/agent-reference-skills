---
source: https://docs.cloud.google.com/api-gateway/docs/api-hub-view-apis
---

# View API Gateway APIs in API hub

How to view API Gateway APIs in API hub with the Google Cloud console or the API hub REST API, and how API Gateway fields map to API hub fields. Only APIs and API configurations with at least one active and deployed API Gateway are available in API hub. API hub features in general are covered by other categories of this skill.

## Signature / Usage

### List API Gateway APIs (REST)

Uses the API hub List APIs API (`https://docs.cloud.google.com/apigee/docs/reference/apis/apihub/rest/v1/projects.locations.apis/list`). Adding the plugin instance filter lists only the API assets of the specified API Gateway plugin instance.

Adapted (not in the official docs): the `filter` value is passed with `--get` and `--data-urlencode` instead of inside the URL, so its `"` and `=` characters are URL-encoded.

```bash
curl --get 'https://apihub.googleapis.com/v1/projects/HUB_PROJECT_ID/locations/HUB_LOCATION/apis' \
  --data-urlencode 'filter=source_metadata.plugin_instance_action_source.plugin_instance="projects/HUB_PROJECT_ID/locations/HUB_LOCATION/plugins/PLUGIN_TYPE/instances/PLUGIN_INSTANCE_ID"' \
  -X GET \
  -H "Authorization: Bearer $(gcloud auth print-access-token)"
```

### Example response

```json
{
  "apis": [
    {
      "name": "projects/myproject/locations/us-west1/apis/4fc95784-16b0-4b6e-8b7f-a08607febf78",
      "displayName": "test-api-1",
      "versions": [
        "projects/myproject/locations/us-west1/apis/4fc95784-16b0-4b6e-8b7f-a08607febf78/versions/843a7e72-c5d2-4af8-95b0-162fa5d5ea10",
        "projects/myproject/locations/us-west1/apis/4fc95784-16b0-4b6e-8b7f-a08607febf78/versions/b6af2674-4a0e-410e-990d-d90ccbe6867e"
      ],
      "createTime": "2025-12-12T18:55:54.445487Z",
      "updateTime": "2025-12-12T18:55:54.445487Z",
      "apiStyle": {
        "attribute": "projects/myproject/locations/us-west1/attributes/system-api-style",
        "enumValues": {
          "values": [
            {
              "id": "rest",
              "displayName": "REST",
              "description": "REST",
              "immutable": true
            }
          ]
        }
      },
      "fingerprint": "test-api-1",
      "sourceMetadata": [
        {
          "pluginInstanceActionSource": {
            "pluginInstance": "projects/myproject/locations/us-west1/plugins/system-api-gateway/instances/90b21a65-38b4-4159-8e9d-07a8b6cecab0",
            "actionId": "sync-metadata"
          },
          "sourceType": "PLUGIN",
          "originalResourceId": "projects/runtimeproject/locations/global/apis/test-api-1",
          "originalResourceCreateTime": "2025-12-11T01:57:54.841944920Z",
          "originalResourceUpdateTime": "0001-01-01T00:00:00Z"
        }
      ]
    }
  ]
}
```

## Options / Props

### Placeholders

| Placeholder | Value |
|---|---|
| `HUB_PROJECT_ID` | Name of the API hub host project, selected when API hub was provisioned |
| `HUB_LOCATION` | Location of the host project, chosen when API hub was provisioned |
| `PLUGIN_TYPE` | Type of plugin; set to `system-api-gateway` |
| `PLUGIN_INSTANCE_ID` | ID of the API Gateway plugin instance; get it with the List plugin instances API |

### API hub field to API Gateway field mapping

| API hub field | API Gateway field | Description |
|---|---|---|
| Overview > Name | Details > Name | Name of the API |
| Overview > API ID | N/A | ID of the API in API hub |
| Overview > Last modified | Details > Updated | Timestamp when the API was last modified |
| Versions > Name | Configs > Configuration ID | ID of the API configuration |
| Versions > Version ID | N/A | ID of the API configuration version in API hub |
| Versions > Last modified | Configs > Updated | Timestamp when the API configuration was last modified |
| Versions > Operations | `paths` in OpenAPI Spec file | Operations in the specification file; ingested details: Path, Specification file, Method, Deprecated flag, Last modified timestamp |
| Versions > Specification file | Configs > Full resource location | Specification file of the API configuration; ingested details: Name, Spec type, Lint results, Last modified timestamp. Only OpenAPI specification files are ingested by API hub at this time |
| Deployments > Deployment name | Gateways > Gateway ID | API Gateway deployment as `LOCATION/GATEWAY_ID` |
| Deployments > Deployment type | N/A | Set to **API Gateway** |
| Deployments > Last modified | Gateways > Updated | Timestamp when the API Gateway was last modified |
| Deployments > Resources URI | Gateways > Full resource name | `projects/RUNTIME_PROJECT_ID/locations/LOCATION/gateways/GATEWAY_ID` |
| Deployments > Management URL | Gateways > gateway | `https://console.cloud.google.com/api-gateway/gateway/GATEWAY_ID/location/LOCATION?project=RUNTIME_PROJECT_ID` |
| Deployments > Source project | Gateways > Full resource name | Source project for the deployment |
| Deployments > Endpoints | Gateways > Gateway URL | IP address at which the deployment resource is listening for API requests |
| Insights | not available | Insights information is not available for API Gateway APIs at this time |
| Security | not available | Security information is not available for API Gateway APIs at this time |

### Response fields populated from API Gateway

| API field | Description |
|---|---|
| `name` | ID of the API in API hub as `projects/HUB_PROJECT_ID/locations/HUB_LOCATION/apis/API_ID`; `API_ID` is used in the resource name to ensure the value is unique |
| `displayName` | Display name of the API |
| `createTime` | Timestamp when the API was created |
| `updateTime` | Timestamp when the API was created (as the source writes it) |
| `fingerprint` | Unique ID for the API (usually set to the display name) |
| `sourceMetadata` | Plugin instance (`projects/HUB_PROJECT_ID/locations/HUB_LOCATION/plugins/system-api-gateway/instances/PLUGIN_INSTANCE_ID`) and original API Gateway resource name (`projects/RUNTIME_PROJECT_ID/locations/LOCATION/apis/API_ID`) |

## Notes

- API Gateway continuously monitors for changes and removes API metadata from API hub for gateways that are no longer active or deployed.
- Source inconsistency: the source's response-field table describes `updateTime` as "Timestamp when the API was created.", while the same page's response example shows `createTime` and `updateTime` as separate fields; the source text is kept as written.
- In the console, open the **APIs** page in API hub and select **Gateway: API Gateway** in the **Filter** drop-down. The source also shows the Console steps.
- The source's field mapping table has an extra empty column in its separator row; it is shown here as three columns.
- For other system and user-defined attributes, see Manage attributes in the API hub documentation (`https://docs.cloud.google.com/apigee/docs/apihub/manage-attributes`).
- Adapted from the official docs: the source puts the filter in the URL as `apis?filter=source_metadata.plugin_instance_action_source.plugin_instance="projects/.../instances/PLUGIN_INSTANCE_ID"`, with unencoded `"` and `=` characters in the query string (RFC 3986 does not allow `"` in a URI); `curl --get --data-urlencode` encodes the value and appends it as the `filter` query parameter.
- Source: https://docs.cloud.google.com/api-gateway/docs/api-hub-view-apis (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [api-hub-connect.md](./api-hub-connect.md)
- [get-started-api-hub.md](./get-started-api-hub.md)
