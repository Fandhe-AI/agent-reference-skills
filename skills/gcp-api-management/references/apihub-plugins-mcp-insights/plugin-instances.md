---
source: https://docs.cloud.google.com/apigee/docs/apihub/create-plugin-instances
---

# Create and Manage Plugin Instances

This page applies to **Apigee** and **Apigee hybrid**. A plugin instance represents a configured and active connection between API hub and a specific API data source via the associated plugin. For built-in Google Cloud plugins, API hub creates the plugin instance automatically while you attach a runtime project. For all third-party and custom plugins, you create the plugin instance manually from the **Settings** page in API hub (a custom plugin must exist first). You can later edit, sync and delete plugin instances.

## Signature / Usage

### Edit a plugin instance

In the Console you can edit the **Instance name** and the **Curation** logic of an instance (**Settings > Plugins > Manage instances > Plugin instance actions > See details**, then **Save**). The matching gcloud command is below.

```bash
gcloud apihub plugins instances update my-instance \
    --plugin=my-plugin --display-name="New Instance Name" \
    --project=my-project --location=us-central1
```

### Sync and delete in the Console

- Sync (**Plugin instance actions > Run**): the status changes to **Running** and then to **Active** when the sync completes. This applies only to pull-based Apigee and hybrid plugin instances; for push-based plugins, data ingestion is automatically triggered by changes in the source.
- Delete (**Plugin instance actions > Delete**, then confirm): deletion time depends on the number of API assets associated with the plugin instance; for example, an instance associated with 1000 APIs might take longer to delete.

## Options / Props

### IAM permissions

| Permission |
|---|
| `apihub.plugininstances.create` |
| `apihub.plugininstances.delete` |
| `apihub.plugininstances.get` |
| `apihub.plugininstances.list` |

### Prerequisites by plugin

| Plugin | Before you begin |
|---|---|
| Apigee Edge Public Cloud | Read about the Apigee Edge API hub connector integration (Apigee Edge documentation). |
| Apigee Edge Private Cloud (OPDK) | Read about the API hub connector integration (Apigee Edge documentation). |
| AWS API Gateway (Preview) | Create a dedicated AWS IAM user with **read-only** access to API Gateway and generate an access key for that user. Store the AWS Secret Access Key in Google Cloud Secret Manager, and grant the API hub service agent (P4SA) the `roles/secretmanager.secretAccessor` role on the secret. |
| Azure API Management (Preview) | Create a dedicated Microsoft Entra service principal and assign it only the built-in **API Management Service Reader** role, scoped to the specific APIM service. Store the Azure client secret in Google Cloud Secret Manager, and grant the API hub service agent (P4SA) the `roles/secretmanager.secretAccessor` role on the secret. |

### Fields in the Create a plugin instance pane

| Plugin type | Field | Description |
|---|---|---|
| All | **Display name** | Name for the plugin instance. |
| All | **Curation** | Curation settings; defaults to **Default**. |
| Apigee Edge Public Cloud | **Organization** | The Apigee Edge organization that hosts the plugin data. |
| Apigee Edge Private Cloud (OPDK) | **Organization** | The Apigee Edge organization that hosts the plugin data. |
| Apigee Edge Private Cloud (OPDK) | **Service account** | The associated service account of the source project. |
| AWS API Gateway | **AWS account ID** | The 12-digit AWS account ID that owns the API Gateway resources to sync. |
| AWS API Gateway | **AWS region** | The AWS region to sync from (for example, `us-east-1`). |
| AWS API Gateway | **Auth type** | **OAuth 2.0 Client Credentials**, the only supported authentication type. |
| AWS API Gateway | **Client ID** | Your AWS Access Key ID. |
| AWS API Gateway | **Client secret** | The Secret Manager resource name of the secret version that stores your AWS Secret Access Key (for example, `projects/PROJECT_ID/secrets/SECRET_ID/versions/1`). |
| AWS API Gateway | **Schedule** | How often API hub runs the scheduled sync of API metadata; defaults to every **6 hours**. |
| Azure API Management | **Azure tenant ID** | The Microsoft Entra tenant ID (GUID). |
| Azure API Management | **Azure subscription ID** | The Azure subscription ID (GUID) that contains the APIM service. |
| Azure API Management | **Azure resource group name** | The resource group that contains the APIM service. |
| Azure API Management | **APIM service name** | The Azure API Management (APIM) service to sync from. |
| Azure API Management | **Auth type** | **OAuth 2.0 Client Credentials**, the only supported authentication type. |
| Azure API Management | **Client ID** | Your Microsoft Entra service principal application ID. |
| Azure API Management | **Client secret** | The Secret Manager resource name of the secret version that stores your Azure client secret (for example, `projects/PROJECT_ID/secrets/SECRET_ID/versions/1`). |
| Azure API Management | **Schedule** | How often API hub runs the scheduled sync; defaults to every **6 hours**. |
| Custom plugin | **Source project ID** | The unique identifier of the source project from which the plugin imports the data. |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/apihub/create-plugin-instances (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/apigee/docs/apihub/manage-plugin-instances (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/apihub/plugins/instances/update (gcloud 593.0.0 help)
- The AWS API Gateway plugin and the Azure API Management plugin are marked "(Preview)" in the source.
- For Apigee Edge Private Cloud (OPDK) instances: if your OPDK organization is within a project protected by a VPC Service Controls perimeter, add the service account to the VPC SC ingress policy; if it is not allowlisted, the plugin fails to sync proxy data to API hub. VPC Service Controls itself is covered by `gcp-security`.
- Destructive: "Deleting a plugin instance also deletes all the associated data from API hub." Try it in a disposable project first.
- Keep AWS and Azure secrets in Secret Manager as the source describes; the instance stores only the secret version resource name.
- On success the instance status is shown as **Active** in the **Plugins** tab under **Manage instances**.
- The source also shows the Console steps and an image of the Active status. Apigee Edge behavior is documented separately and is not described here.
- Deprecated: "Pull-based ingestion is no longer supported for Apigee and Apigee hybrid plugins as of **July 31, 2025**", and existing pull-based Apigee and hybrid plugins "will be automatically migrated to the push-based type starting **August, 2025**"; "The **AWS API Gateway** and **Azure API Management** plugins use pull-based ingestion by default" (https://docs.cloud.google.com/apigee/docs/apihub/plugins; see [plugins.md](../apihub-overview-provision/plugins.md)).

## Related

- [custom-plugins.md](./custom-plugins.md)
- [google-cloud-plugins.md](./google-cloud-plugins.md)
- [curations.md](./curations.md)
