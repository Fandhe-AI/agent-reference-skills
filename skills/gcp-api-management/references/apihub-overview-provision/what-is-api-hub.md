---
source: https://docs.cloud.google.com/apigee/docs/apihub/what-is-api-hub
---

# What is API hub

Apigee API hub consolidates and organizes information about all APIs of interest to an organization: API resources, versions, specifications, operations, deployments, dependencies and attributes. This page also covers the Get Started with API hub landing page shown after provisioning. Applies to **Apigee** and **Apigee hybrid**.

## Signature / Usage

### List the APIs registered in an API hub instance

Complements the **Total APIs** scorecard on the Get Started page.

```bash
gcloud apihub apis list --project=my-project --location=us-central1
```

## Options / Props

### Key benefits for API hub administrators

| Capability | Detail |
|---|---|
| Catalog | Add, edit and manage a complete catalog of APIs with their associated entities. |
| Lifecycle | Versioning, linking versions to specifications, surfacing operations parsed from a specification, linking a version to a deployment endpoint. |
| Attributes | Add attributes and tag APIs with lifecycle stages, compliance information and more. |
| Search | Filter and search by attributes; semantic (free-form) search. |
| Apigee link | Link one or more Apigee and Apigee hybrid projects; API hub runs a scheduler once in six hours that fetches the latest proxy definitions. |
| Linting | Track compliance of API specification files. |
| Dependencies | Model dependencies between operations (API supply chain). |

### Get Started with API hub dashboard

A minimum of **5 APIs** must be registered in the API hub instance to view the dashboard. If expected data is missing, refresh the page.

| Chart or scorecard | Description |
|---|---|
| Total APIs | Total count of APIs registered in the instance. |
| Total Dependencies | Total count of API supply chain dependencies between API resources. |
| APIs by Team | Distribution by owning or managing team. |
| APIs by Business Unit | Distribution by associated business unit. |
| APIs by Maturity Level | Distribution by maturity level (for example, Experimental, Beta, Stable, Deprecated). |
| APIs by API Type | Distribution by API type (for example, REST, RPC). |
| APIs by Target User | Distribution by target user (for example, Internal developers, Partners, Public consumers). |

### Key features and concepts

| Feature | Summary |
|---|---|
| API resources | An API that exists in the organization's network ecosystem; searchable, with deployments, versions, operations, lifecycle stage and attributes. |
| Versioning | Every API resource has at least one version: the state of an API at a point in time. |
| Auto-register Apigee API proxies | Attach an Apigee or Apigee hybrid runtime project to register all of its proxies. |
| Spec parsing and linting | Parses certain specifications (such as OpenAPI) into definitions and operations; provides linting feedback for imported specs. |
| Searching | LLM-based free-text search and filter-based search. |
| API supply chain | View and manage dependencies between APIs. |

## Notes

- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/apihub/apis/list (gcloud 593.0.0 help)
- The source also shows the Console steps for opening the Get Started with API hub page and tasks reachable from it (register APIs, attach Apigee runtimes, semantic search, user-defined attributes, supply chain dependencies).
- Provisioning is covered by `provision-cli.md` and `provision-terraform.md`; Apigee proxy development is in `gcp-apigee` and Apigee provisioning in `gcp-apigee-ops`.
- Source: https://docs.cloud.google.com/apigee/docs/apihub/what-is-api-hub (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/apigee/docs/apihub/getting-started-apihub (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Deprecated: the six-hour scheduler applies to pull-based Apigee and hybrid plugin instances (see [manage-project-associations.md](./manage-project-associations.md)); "Pull-based ingestion is no longer supported for Apigee and Apigee hybrid plugins as of **July 31, 2025**", and existing pull-based Apigee and hybrid plugins "will be automatically migrated to the push-based type starting **August, 2025**" (https://docs.cloud.google.com/apigee/docs/apihub/plugins; see [plugins.md](./plugins.md)).

## Related

- [api-hub-resource-concepts.md](./api-hub-resource-concepts.md)
- [provision-cli.md](./provision-cli.md)
- [api-supply-chain.md](./api-supply-chain.md)
- [search-apis.md](./search-apis.md)
