---
source: https://docs.cloud.google.com/apigee/docs/apihub/search-apis
---

# Search APIs in API hub

The Semantic search add-on is an AI-powered search that returns APIs, versions, specifications, operations and deployments whose content is semantically similar to a free-text query. Applies to **Apigee** and **Apigee hybrid**.

## Signature / Usage

### Search with the API

```bash
curl -X POST https://apihub.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION:searchResources \
-H "Authorization: Bearer $(gcloud auth print-access-token)" -H "Content-Type: application/json" \
-d '{
  "query":"QUERY",
  "filter":"resource_type = RESOURCE_TYPE"
 }'
```

Example:

```bash
curl -X POST https://apihub.googleapis.com/v1/projects/{project-id}/locations/{location}:searchResources \
-H "Authorization: Bearer $(gcloud auth print-access-token)" -H "Content-Type: application/json" \
-d '{
  "query":"dog status in the store",
  "filter":"resource_type = SPEC"
  }'
```

## Options / Props

### Placeholders

| Name | Description |
|---|---|
| `PROJECT_ID` | ID of the host project of your API hub instance. |
| `LOCATION` | Location where the instance is hosted. |
| `QUERY` | Free-text query; may contain keywords related to any detail of the resource, including display names, descriptions or other metadata. |
| `RESOURCE_TYPE` | Optional filter: `Api`, `ApiOperation`, `Deployment`, `Definition`, `Spec`, `Version`. |

### Result categories

| Category | Details |
|---|---|
| APIs | Name with link, brief description, owner name and email. |
| Versions | Associated API names, version name, description and metadata. |
| Specifications | Associated API, specification name, description, link to the document, spec type (such as OpenAPI). |
| Operations | Associated API, operation name, description, link to the defining specification and to the version. |
| Deployments | Name, description, deployment type (for example Apigee hybrid), link to the version. |

## Notes

- The call returns a paginated list of API hub resources with resource-specific metadata. Method reference: https://docs.cloud.google.com/apigee/docs/reference/apis/apihub/rest/v1/projects.locations/searchResources.
- Source inconsistency: the source lists resource types as `Api`, `ApiOperation`, ..., `Spec`, `Version` but its example uses `"resource_type = SPEC"`. Both are kept verbatim.
- The Agent Search data store used by Semantic search is not encrypted with your CMEK key; it uses Google-owned and Google-managed encryption keys (GMEK), even when the API hub instance is configured with CMEK. To have all stored API hub data encrypted exclusively with your CMEK, disable Semantic search during provisioning or from Add-on management.
- To disable: **Disable semantic search**, enter `disable` in the confirmation dialog, then **Confirm**. To re-enable: **Enable add-on** on the Semantic search card, select a multi-region location in the dialog, then **Confirm**.
- The Semantic search add-on is enabled by default during provisioning and can be disabled and enabled at any time (Console: **API hub > Add-on management**, Semantic search card). Caution (source): disabling semantic search for a selected region can take up to **5 minutes**, and no new operations can be performed in API hub until the process is complete.
- The source also shows the Console search steps; system attributes and user attributes can refine queries.
- Source: https://docs.cloud.google.com/apigee/docs/apihub/search-apis (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [provision-cli.md](./provision-cli.md)
- [api-hub-resource-concepts.md](./api-hub-resource-concepts.md)
