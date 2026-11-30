---
source: https://docs.cloud.google.com/apigee/docs/apihub/manage-gcp-plugins
---

# Manage Google Cloud Plugins (Runtime Project Attachment)

This page applies to **Apigee** and **Apigee hybrid**. API hub provides built-in plugins that connect to supported Google Cloud services and ingest their API data into API hub. These plugins use an on-ramp model: you do not create plugins or plugin instances manually. You attach a Google Cloud runtime project to your API hub instance (a project association), and API hub automatically creates the required plugin instances for all supported services found in that project. Plugin cards for these plugins are not displayed in the **API hub > Settings > Plugins** page.

## Signature / Usage

### Attach a runtime project

Use the `create` method of `projects.locations.runtimeProjectAttachments`.

Adapted (not in the official docs): added the missing `\` line continuations so the shell runs one `curl` command, removed trailing spaces, and used the `bash` language tag; `runtime_project` is the project resource name `projects/RUNTIME_PROJECT_ID`, the format the field requires.

```bash
curl -X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
  -d '{
    "runtime_project": "projects/RUNTIME_PROJECT_ID"
  }' \
  "https://apihub.googleapis.com/v1/projects/HUB_PROJECT_ID/locations/LOCATION/runtimeProjectAttachments?runtime_project_attachment_id=RUNTIME_PROJECT_ID"
```

- `HUB_PROJECT_ID`: The project ID of your API hub host project.
- `LOCATION`: The location of your API hub host project.
- `RUNTIME_PROJECT_ID`: The project ID of the Google Cloud project that you want to attach to API hub; the body writes it as `projects/RUNTIME_PROJECT_ID`, and the attachment ID in the URL must be the same project ID.

### Detach a runtime project

Use the `delete` method of `projects.locations.runtimeProjectAttachments`.

Adapted (not in the official docs): added the missing `\` line continuation between the header and the URL, and used the `bash` language tag.

```bash
curl -X DELETE \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
"https://apihub.googleapis.com/v1/projects/HUB_PROJECT_ID/locations/LOCATION/runtimeProjectAttachments/RUNTIME_PROJECT_ID"
```

- `HUB_PROJECT_ID`: The project ID of your API hub host project.
- `LOCATION`: The location of your API hub host project.
- `RUNTIME_PROJECT_ID`: The Google Cloud project name or ID that you want to detach from API hub.

## Options / Props

### Supported Google Cloud plugins

| Plugin | API data ingested |
|---|---|
| Apigee and Apigee hybrid | Proxy name, environment, organization, and deployment details. |
| API Gateway | API Gateway APIs including gateway definitions and managed service endpoints. |

### Before you begin: Apigee / Apigee hybrid

| Requirement |
|---|
| The data residency status (enabled or disabled) of the attached Apigee runtime project matches the data residency status of the Apigee organization associated with your API hub instance. |
| Your principal account has the Cloud API hub Runtime Project Attachment Editor (`roles/apihub.runTimeProjectAttachmentsEditor`) IAM role. |
| The API proxy is deployed to an environment in the Apigee runtime project. |
| The OpenAPI specification is included as a resource in the API proxy. |

### Before you begin: API Gateway

| Requirement |
|---|
| The APIs are active and deployed in the API Gateway runtime project. |
| Your principal account has the Cloud API hub Runtime Project Attachment Editor (`roles/apihub.runTimeProjectAttachmentsEditor`) IAM role. |
| Your principal account has the Browser (`roles/browser`) role. |

### Project association settings (Console)

| Option | Ingests |
|---|---|
| **Apigee X and Hybrid** | Apigee or Apigee hybrid API data. |
| **Application Integration** | Application Integration API data. |
| **API Gateway** | API Gateway API data. |
| All **Assets to automatically import** cleared | Attaches the runtime project without importing assets. |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/apihub/manage-gcp-plugins (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- API hub automatically creates a plugin instance for the associated runtime project if you choose to import assets. It is shown in the **Associated plugins** column on the **Project associations** page.
- Editing the project association settings (Console: **Settings > Project associations > Edit settings**) updates which API assets are ingested.
- Destructive: "Detaching a runtime project from API hub also deletes all the associated plugin instances and registered APIs from API hub." Attributes that were created for those APIs are not deleted and still show up in API hub. Try it in a disposable project first.
- Corrected from the official docs: the attach block was written as `curl -X POST   ` / `-H "Authorization: ..."   ` / `-H "Content-Type: application/json"` / `-d '{ ... }'   "https://..."` without `\` continuations, and the detach block as `curl -X DELETE   -H "Authorization: ..."` followed by the URL on a new line without `\`.
- Corrected from the official docs: `"runtime_project": "RUNTIME_PROJECT_ID"`, with `RUNTIME_PROJECT_ID` described as "The Google Cloud project name or ID". In the Discovery document `GoogleCloudApihubV1RuntimeProjectAttachment.runtimeProject` is "Required. Immutable. Google cloud project name in the format: \"projects/abc\" or \"projects/123\". As input, project name with either project id or number are accepted.", and `provision-cli.md` sends `"runtimeProject": "projects/YOUR_PROJECT_ID"`. The `runtimeProjectAttachmentId` query parameter "must be the same as the project ID of the Google cloud project specified in the runtime_project_attachment.runtime_project field", so the URL keeps the bare project ID.
- The source also shows the Console steps for attaching, editing and detaching a runtime project.
- Distance: Apigee proxies, environments and organizations are covered by `gcp-apigee` and `gcp-apigee-ops`, not by this page.
- The source writes the query parameter as `runtime_project_attachment_id`; the Discovery document names it `runtimeProjectAttachmentId`.

## Related

- [custom-plugins.md](./custom-plugins.md)
- [plugin-instances.md](./plugin-instances.md)
- [api-insights.md](./api-insights.md)
- [api-observation.md](./api-observation.md)
