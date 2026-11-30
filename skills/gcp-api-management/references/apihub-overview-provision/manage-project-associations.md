---
source: https://docs.cloud.google.com/apigee/docs/apihub/manage-project-associations
---

# Manage project associations and auto-registration

Attach, edit and detach runtime projects in API hub. Attaching a runtime project creates a project association that automatically registers its APIs in API hub and keeps them synchronized. Applies to **Apigee** and **Apigee hybrid**.

## Signature / Usage

### Attach a runtime project (REST)

Adapted (not in the official docs): the missing `\` line continuations are restored so the command is a single `curl` call; the fence tag `restructuredtext` is changed to `bash`; `runtime_project` is the project resource name `projects/RUNTIME_PROJECT_ID`, the format the field requires.

```bash
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  -d '{
    "runtime_project": "projects/RUNTIME_PROJECT_ID"
  }' \
  "https://apihub.googleapis.com/v1/projects/HUB_PROJECT_ID/locations/LOCATION/runtimeProjectAttachments?runtime_project_attachment_id=RUNTIME_PROJECT_ID"
```

### Detach a runtime project (REST)

Adapted (not in the official docs): the missing `\` line continuation is restored; the fence tag `restructuredtext` is changed to `bash`.

```bash
curl -X DELETE \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  "https://apihub.googleapis.com/v1/projects/HUB_PROJECT_ID/locations/LOCATION/runtimeProjectAttachments/RUNTIME_PROJECT_ID"
```

## Options / Props

### Placeholders

| Name | Description |
|---|---|
| `HUB_PROJECT_ID` | Project ID of your API hub host project. |
| `LOCATION` | Location of your API hub host project. |
| `RUNTIME_PROJECT_ID` | Project ID of the runtime project to attach or detach. In the request body it is written as `projects/RUNTIME_PROJECT_ID`; the attachment ID in the URL must be the same project ID (see Notes). |

### Supported services for auto-registration

| Google Cloud service | Ingested data |
|---|---|
| Apigee and Apigee hybrid | Deployed API proxies and their associated OpenAPI specifications |
| API Gateway | Gateway definitions and managed endpoints |

### Considerations when attaching Apigee runtime projects

| Item | Detail |
|---|---|
| Endpoints | All endpoints imported from Apigee get an `https://` prefix by default. |
| Fetched proxies | Only proxies deployed in an environment are fetched, and the environment must be part of an environment group. |
| Attributes | Attributes `Apigee X and Hybrid Environment` and `Apigee X and Hybrid Organization` are added to imported proxy deployments (no longer added as of July 31, 2025; see Notes). |
| Apigee API | If the Apigee API is not enabled for the runtime project, API hub cannot auto-register or import the proxies. |
| Scheduler | For pull-based Apigee and hybrid plugin instances, API hub runs a scheduler once in six hours: newly attached projects get all proxy definitions, existing ones only the changes. |
| Data residency | API hub does not support creating a plugin instance if Data Residency is enabled for your Apigee organization. |
| OpenAPI specs | Only the OAS file of the latest deployed revision of a proxy is parsed for operations. |

## Notes

- Before you begin: the data residency status (enabled or disabled) of the attached Apigee runtime project must match that of the Apigee organization associated with the API hub host project. Grant `roles/apihub.runTimeProjectAttachmentsEditor` to your principal; on the runtime project this role is sufficient to attach it and authorize data ingestion from all supported services (for example Apigee and API Gateway), even without `roles/apigee.admin` or `roles/apigateway.admin`.
- Warning (source): detaching a runtime project also deletes all associated plugin instances and registered APIs from API hub. Attributes created for those APIs are not deleted. Try it in a disposable project first.
- Attaching with **API assets to automatically import** selected creates a plugin instance for the project, shown in the **Associated plugins** column. The source also shows the Console steps for attaching, editing settings and detaching.
- Provisioning API hub as part of Apigee provisioning automatically attaches associated Apigee runtime projects and creates a default Apigee and hybrid plugin instance; provisioning from the API hub UI does not create a default plugin instance or auto-register proxies.
- Auto-discovery of OpenAPI specs: when a proxy is deployed, API hub detects a valid OpenAPI spec in the proxy's resources folder, ingests and parses it, lints it and populates operations. This happens whether the runtime project is attached manually or automatically as part of Apigee provisioning.
- Deprecated: "Pull-based ingestion is no longer supported for Apigee and Apigee hybrid plugins as of **July 31, 2025**. For existing projects that have pull-based Apigee and hybrid plugins configured, these plugins will continue to function and will be automatically migrated to the push-based type starting **August, 2025**." (the scheduler row applies only to pull-based plugin instances; push-based ingestion is triggered by source changes).
- Deprecated: "The Apigee instance type attribute is no longer added to API deployments as of **July 31, 2025**. For existing projects that have Apigee instance type attributes configured, we recommend that you remove these attributes from any filtered search queries. You can use the **Source project** and **Source environment** fields instead."
- Corrected from the official docs: `"runtime_project": "RUNTIME_PROJECT_ID"`, with `RUNTIME_PROJECT_ID` described as "Google Cloud project name or ID". In the Discovery document `GoogleCloudApihubV1RuntimeProjectAttachment.runtimeProject` is "Required. Immutable. Google cloud project name in the format: \"projects/abc\" or \"projects/123\". As input, project name with either project id or number are accepted.", and `provision-cli.md` sends `"runtimeProject": "projects/YOUR_PROJECT_ID"`. The `runtimeProjectAttachmentId` query parameter "must be the same as the project ID of the Google cloud project specified in the runtime_project_attachment.runtime_project field", so the URL keeps the bare project ID.
- Source: https://docs.cloud.google.com/apigee/docs/apihub/manage-project-associations (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/apigee/docs/apihub/auto-register-apis (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: both REST blocks were fenced as `restructuredtext` and split the `curl` command across lines with trailing spaces instead of `\` (`curl -X POST   ` / `-H "Content-Type: application/json"` / `  }'   "https://apihub.googleapis.com/..."`, and `curl -X DELETE   -H "Authorization: ..."` / `"https://apihub.googleapis.com/..."`).
- The source writes the query parameter as `runtime_project_attachment_id`; the Discovery document names it `runtimeProjectAttachmentId`.

## Related

- [plugins.md](./plugins.md)
- [provision-cli.md](./provision-cli.md)
- [iam-roles.md](./iam-roles.md)
