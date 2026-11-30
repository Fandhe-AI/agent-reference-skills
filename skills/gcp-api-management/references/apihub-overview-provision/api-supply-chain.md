---
source: https://docs.cloud.google.com/apigee/docs/apihub/api-supply-chain
---

# API supply chain

API supply chain visualizes and manages the dependencies between APIs, API versions and API operations in API hub, for APIs stored in API hub and for external APIs. Applies to **Apigee** and **Apigee hybrid**.

## Signature / Usage

### List dependencies

```bash
gcloud apihub dependencies list --project=my-project \
    --location=us-central1
```

## Options / Props

### Dependency model

| Term | Description |
|---|---|
| Consumer | An API operation or external API that relies on another for data or functionality. |
| Supplier | An API operation or external API that provides data or functionality to one or more consumers. |

For example, if the `PetStore API` calls an operation in the `Location API`, the `PetStore API` is the consumer and the `Location API` is the supplier.

### List view columns

| Column | Description |
|---|---|
| Consumer | Name of the consumer API operation. |
| Supplier | Name of the supplier API operation. |
| Created on | Date and time the dependency was created. |

### Graph view elements

| Element | Description |
|---|---|
| Nodes | Individual APIs, API versions and API operations. The central node is the API you are viewing; use **Set as central node** to reassign it. Expand and collapse controls show upstream (supplier) and downstream (consumer) dependencies. |
| Edges | Dependencies; the direction runs from supplier to consumer; clicking one shows consumer and supplier details, dependency details and user-defined attributes. |

## Notes

- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/apihub/dependencies/list (gcloud 593.0.0 help)
- Benefits (source): improved impact analysis, enhanced troubleshooting, better compliance and cost management, greater API ecosystem visibility.
- A dependency can be based on API operations (APIs in API hub) or external APIs (not in API hub). Dependency mapping for MCP tools is not supported.
- The list view is the default view; the **Filter** field finds dependencies linked with specified supplier or consumer operations. By default the graph shows a limited number of dependent nodes; click **Show additional dependencies** for more. The **Supply Chain** tab on the API details page shows API-specific dependencies.
- Source: https://docs.cloud.google.com/apigee/docs/apihub/api-supply-chain (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [api-hub-resource-concepts.md](./api-hub-resource-concepts.md)
- [what-is-api-hub.md](./what-is-api-hub.md)
