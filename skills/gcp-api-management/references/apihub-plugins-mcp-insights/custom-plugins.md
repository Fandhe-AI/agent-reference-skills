---
source: https://docs.cloud.google.com/apigee/docs/apihub/manage-custom-plugins
---

# Manage Custom Plugins

This page applies to **Apigee** and **Apigee hybrid**. API hub lets you manually create and manage custom plugins that connect to third-party systems and gateways. After you create the plugin, you create a plugin instance to establish the connection and ingest the third-party API data into API hub.

## Signature / Usage

### Create a custom plugin without a hosting service

Use the Create Plugin API (`projects.locations.plugins`).

```bash
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  -d '{
      "display_name": "PLUGIN_DISPLAY_NAME",
      "description": "PLUGIN_DESCRIPTION",
      "actions_config": [
          {
              "id": "PLUGIN_ACTION_ID",
              "display_name": "PLUGIN_ACTION_DISPLAY_NAME",
              "description": "PLUGIN_ACTION_DESCRIPTION",
              "trigger_mode": "PLUGIN_ACTION_TRIGGER_MODE"
          }
      ],
      "plugin_category": "PLUGIN_CATEGORY",
      "ownership_type": "USER_OWNED"
  }' \
  "https://apihub.googleapis.com/v1/projects/PROJECT_ID/locations/HUB_LOCATION/plugins?plugin_id=PLUGIN_ID"
```

Example:

```bash
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  -d '{
      "display_name": "Nebula Connect",
      "description": "Nebula Connect plugin for syncing metadata via gRPC.",
      "actions_config": [
          {
              "id": "sync-metadata-core",
              "display_name": "Sync Core Metadata",
              "description": "Initiates synchronization of core API metadata.",
              "trigger_mode": "API_HUB_SCHEDULE_TRIGGER"
          }
      ],
      "plugin_category": "API_GATEWAY",
      "ownership_type": "USER_OWNED"
  }' \
  "https://apihub.googleapis.com/v1/projects/test-project/locations/us-west1/plugins?plugin_id=nebula-connect-v1"
```

### Create a custom plugin with a hosting service

```bash
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  -d '{
      "display_name": "PLUGIN_DISPLAY_NAME",
      "description": "PLUGIN_DESCRIPTION",
      "actions_config": [
          {
              "id": "PLUGIN_ACTION_ID",
              "display_name": "PLUGIN_ACTION_DISPLAY_NAME",
              "description": "PLUGIN_ACTION_DESCRIPTION",
              "trigger_mode": "PLUGIN_ACTION_TRIGGER_MODE"
          }
      ],
      "plugin_category": "PLUGIN_CATEGORY",
      "hosting_service": {
       "service_uri": "PLUGIN_HOSTING_SERVICE_URI"
      },
      "ownership_type": "USER_OWNED"
  }' \
  "https://apihub.googleapis.com/v1/projects/PROJECT_ID/locations/HUB_LOCATION/plugins?plugin_id=PLUGIN_ID"
```

### Delete a custom plugin

Delete all plugin instances associated with the plugin first.

Adapted (not in the official docs): added the missing `\` line continuation between the header and the URL.

```bash
curl -X DELETE -H "Authorization: Bearer $(gcloud auth print-access-token)" \
https://apihub.googleapis.com/v1/projects/PROJECT_ID/locations/HUB_LOCATION/plugins/PLUGIN_ID
```

### Get a custom plugin

Adapted (not in the official docs): added the missing `\` line continuation between the header and the URL.

```bash
curl -X GET -H "Authorization: Bearer $(gcloud auth print-access-token)" \
https://apihub.googleapis.com/v1/projects/PROJECT_ID/locations/HUB_LOCATION/plugins/PLUGIN_ID
```

### List custom plugins

Adapted (not in the official docs): added the missing `\` line continuation between the header and the URL.

```bash
curl -X GET -H "Authorization: Bearer $(gcloud auth print-access-token)" \
https://apihub.googleapis.com/v1/projects/PROJECT_ID/locations/HUB_LOCATION/plugins
```

## Options / Props

### Placeholders

| Name | Description |
|---|---|
| `PLUGIN_DISPLAY_NAME` | The display name of the plugin. |
| `PLUGIN_DESCRIPTION` | A description of the plugin. |
| `PLUGIN_ACTION_ID` | The ID of the plugin action. |
| `PLUGIN_ACTION_DISPLAY_NAME` | The display name of the plugin action. |
| `PLUGIN_ACTION_DESCRIPTION` | A description of the plugin action. |
| `PLUGIN_ACTION_TRIGGER_MODE` | The trigger mode of the plugin action. |
| `PLUGIN_CATEGORY` | The category of the plugin. |
| `PLUGIN_HOSTING_SERVICE_URI` | The URI of the hosting service. |
| `PROJECT_ID` | The name of your API hub host project, selected when API hub was provisioned. |
| `HUB_LOCATION` | The location of the API hub. |
| `PLUGIN_ID` | The ID of the plugin. |

### IAM permissions

| Permission |
|---|
| `apihub.plugins.create` |
| `apihub.plugins.delete` |
| `apihub.plugins.get` |
| `apihub.plugins.list` |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/apihub/manage-custom-plugins (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- A plugin ID (and the optional ID set in the Console under **Specify ID**) must be between 4 to 500 characters in length and can only contain the characters `/[A-Z][a-z][0-9]-/.`; API hub generates an ID if you do not provide one in the Console.
- Destructive: "Deleting a plugin also deletes all the associated data from API hub. This action can't be undone." Try it in a disposable project first.
- Corrected from the official docs: the delete, get and list blocks were written as `curl -X DELETE -H "Authorization: ..." ` followed by the URL on a new line without `\` (get and list the same with `-X GET`).
- The source's second example for a plugin with a hosting service is left out: its `service_uri` value is a Markdown link (`"[https://nebula-endpoints-...run.app](https://nebula-endpoints-...run.app)"`) instead of a plain URI.
- The source also shows the Console steps (**Settings > Plugins > Create a new plugin**, fields **Display name**, **Specify ID**, **Description**, **Plugin type**, and the delete confirmation).
- Distance: Cloud Run hosting services and Application Integration are covered by `gcp-run` and `gcp-integration`.
- The source writes the query parameter as `plugin_id`; the Discovery document names it `pluginId`.
- ID characters: the Discovery document's `pluginId` parameter (`projects.locations.plugins.create`) says "This value should be 4-63 characters, overall resource name which will be of format `projects/{project}/locations/{location}/plugins/{plugin}`, its length is limited to 1000 characters and valid characters are /a-z[0-9]-_/."; the brackets around `A-Z` were lost in the Discovery document: the proto comment for `plugin_id` (googleapis commit 97f6460, `google/cloud/apihub/v1/plugin_service.proto`) says "This value should be 4-63 characters, overall resource name which will be of format `projects/{project}/locations/{location}/plugins/{plugin}`, its length is limited to 1000 characters and valid characters are `/[a-z][A-Z][0-9]-_/`.", so uppercase letters are allowed. Source inconsistency: the source above says "between 4 to 500 characters" and gives `/[A-Z][a-z][0-9]-/.`, without `_`; the proto comment says 4-63 characters and includes `_`.

## Related

- [plugin-instances.md](./plugin-instances.md)
- [google-cloud-plugins.md](./google-cloud-plugins.md)
- [curations.md](./curations.md)
