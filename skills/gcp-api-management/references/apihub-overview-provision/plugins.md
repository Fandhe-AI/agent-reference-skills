---
source: https://docs.cloud.google.com/apigee/docs/apihub/plugins
---

# Plugins, plugin instances and curations

Plugins let API hub connect to and ingest API metadata from Google Cloud services and API gateways. A plugin instance is a configured, active connection to one data source. Custom curations are managed in the Settings page. Applies to **Apigee** and **Apigee hybrid**.

## Signature / Usage

### List plugins

```bash
gcloud apihub plugins list --project=my-project \
    --location=us-central1
```

### List curations

```bash
gcloud apihub curations list --project=my-project \
    --location=us-central1
```

## Options / Props

### Plugin types and supported API sources

| Plugin type | Description | Supported API sources |
|---|---|---|
| Google Cloud plugins | Created and maintained by API hub; instances are created automatically when you associate a Google Cloud runtime project. Plugin cards are not shown in **API hub > Settings > Plugins**. | Apigee and Apigee hybrid; API Gateway |
| Third-party plugins | Connect third-party gateways; create and manage instances in **API hub > Settings > Plugins**. | Apigee Edge Public Cloud; Apigee Edge Private Cloud (OPDK); AWS API Gateway (Preview); Azure API Management (Preview); AWS Bedrock AgentCore (Preview); Azure AI Foundry (Preview) |
| Custom plugins | Connect custom on-premises or multi-cloud sources; create and manage instances in **API hub > Settings > Plugins**. | Custom sources |

### Data ingestion methods

| Method | Description |
|---|---|
| Push-based | The data source sends metadata updates as changes occur. All new Apigee, Apigee hybrid, Apigee Edge Public Cloud and Apigee Edge Private Cloud plugins use it by default. For AWS API Gateway and Azure API Management it is optional and complements the default scheduled pull sync (deploy a customer-managed AWS Lambda or Azure Function to relay control-plane change events). |
| Pull-based | API hub periodically polls the source. AWS API Gateway, Azure API Management, AWS Bedrock AgentCore and Azure AI Foundry plugins use it by default, with a full metadata sync every 6 hours. AWS Bedrock AgentCore and Azure AI Foundry are read-only and support pull-based ingestion only. |

### Manage custom curations

| Task | Detail |
|---|---|
| View | **Settings > Curations > Manage curations** lists custom curations. |
| Edit | Follow the curation **Endpoint** URL to the integration editor in Application Integration, change the logic and **Publish**. Not possible while the curation is associated with a plugin instance. |
| Delete | Curation actions > **Delete**. Not possible while the curation is associated with a plugin instance. |

## Notes

- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/apihub/plugins/list (gcloud 593.0.0 help)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/apihub/curations/list (gcloud 593.0.0 help)
- A plugin instance stores the connection configuration (credentials, curation settings, data import schedules). Instances are created automatically when a Google Cloud runtime project is associated, or manually for third-party and custom gateways.
- Deprecated: "Pull-based ingestion is no longer supported for Apigee and Apigee hybrid plugins as of **July 31, 2025**. For existing projects that have pull-based Apigee and hybrid plugins configured, these plugins will continue to function and will be automatically migrated to the push-based type starting **August, 2025**."
- Updating the fingerprint of a custom curation may result in duplicate entries in your project; delete duplicates manually. The source also shows the Console steps. Application Integration belongs to `gcp-integration`.
- Source: https://docs.cloud.google.com/apigee/docs/apihub/plugins (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/apigee/docs/apihub/manage-third-party-plugins (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/apigee/docs/apihub/manage-curations (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [manage-project-associations.md](./manage-project-associations.md)
- [api-hub-resource-concepts.md](./api-hub-resource-concepts.md)
