---
source: https://docs.cloud.google.com/api-gateway/docs/api-hub-connect
---

# Connect API Gateway with API hub

How an API Gateway administrator connects API Gateway with Apigee API hub to view APIs and centralize API management: provision API hub in a host project, then attach the API Gateway project (the runtime project) to API hub from the Google Cloud console or with the API hub REST API. API hub itself (provisioning details, plugins, attributes) has its own categories in this skill.

## Signature / Usage

### Create the runtime project attachment (REST)

Uses the API hub Create runtime project attachments API (`https://docs.cloud.google.com/apigee/docs/reference/apis/apihub/rest/v1/projects.locations.runtimeProjectAttachments/create`). On success a `RuntimeProjectAttachment` JSON object is returned.

```bash
curl "https://apihub.googleapis.com/v1/projects/HUB_PROJECT_ID/locations/HUB_LOCATION/runtimeProjectAttachments?runtimeProjectAttachmentId=RUNTIME_PROJECT_ID" \
  -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  -d '{"runtimeProject":"projects/RUNTIME_PROJECT_ID"}'
```

### Create the API Gateway plugin instance (REST)

Uses the Create plugin instance API (`https://docs.cloud.google.com/apigee/docs/reference/apis/apihub/rest/v1/projects.locations.plugins.instances/create`). On success an `Operation` JSON object is returned.

```bash
curl "https://apihub.googleapis.com/v1/projects/HUB_PROJECT_ID/locations/HUB_LOCATION/plugins/PLUGIN_TYPE/instances" \
  -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  -d '{
    "displayName": "API Gateway Plugin Instance",
    "sourceProjectId": "RUNTIME_PROJECT_ID",
    "actions": [
      {
        "actionId": "sync-metadata"
      }
    ]
  }'
```

## Options / Props

### Placeholders

| Placeholder | Value |
|---|---|
| `HUB_PROJECT_ID` | Name of the API hub host project, selected when API hub was provisioned |
| `HUB_LOCATION` | Location of the host project, chosen when API hub was provisioned |
| `RUNTIME_PROJECT_ID` | Name of the API Gateway runtime project |
| `PLUGIN_TYPE` | Type of plugin; set to `system-api-gateway` |

### IAM roles

| Where | Role |
|---|---|
| Project where API hub is provisioned | Roles for provisioning, as in "Before you begin" of the API hub provisioning steps |
| API Gateway projects to attach | Cloud API hub Runtime Project Attachment Editor (`roles/apihub.runTimeProjectAttachmentsEditor`) for your principal |
| API Gateway projects to attach, when using the console | Browser (`roles/browser`) for your principal |

## Notes

- A host project is the Google Cloud project in your organization designated as the consumer project for all API hub resources; a single API hub instance can be provisioned per host project. For central discovery across all gateways the source recommends one dedicated host project for API hub and several API Gateway runtime projects attached to it. If an API hub instance already exists in your organization or folder, skip provisioning and attach to it.
- Provision API hub from the console (API hub page, select the host project, **Set up API hub**), the command line, or Terraform. During provisioning you choose the hosting location for the API Gateway API metadata and can choose to encrypt API hub data; the API Gateway service is automatically CMEK-compliant.
- In the console, attach from API hub **Settings** > **Project associations** > **Attach runtime project**, choose the project, select **API Gateway** and any other assets to import, and click **Save** (or **Edit settings** for an already attached project).
- To enable real-time data ingestion, API hub creates an API Gateway plugin instance for the attached runtime project when you select to import API Gateway assets. It shows in the **Associated plugins** column of the **Project associations** page.
- Access tokens come from `gcloud auth print-access-token`, as in the source.
- IAM roles and project setup are covered by `gcp-foundation`; the API hub REST and IAM pages are machine-generated in this skill.
- Source: https://docs.cloud.google.com/api-gateway/docs/api-hub-connect (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [get-started-api-hub.md](./get-started-api-hub.md)
- [api-hub-view-apis.md](./api-hub-view-apis.md)
- [mcp-overview.md](./mcp-overview.md)
