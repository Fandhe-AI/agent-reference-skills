---
source: https://docs.cloud.google.com/apigee/docs/apihub/create-dependency
---

# Create a Dependency Between APIs

This page applies to **Apigee** and **Apigee hybrid**. You can create a dependency between APIs, API versions and API operations in API hub, from registered APIs or external APIs. Find two APIs with potentially dependent operations, decide which is the supplier and which is the consumer (the consumer invokes the supplier), then create the dependency in the Console or with the Create dependency API (`projects.locations.dependencies.create`).

## Signature / Usage

### Create a dependency (REST)

Adapted (not in the official docs): the official template contained `//` comments inside the JSON body, an unquoted `RESOURCE_NAME` and a misquoted `"external_api_resource_name: RESOURCE_NAME"` key, and used `--d` instead of `-d`; the template now uses the `operation_resource_name` form for both entities (use `external_api_resource_name` instead for an external API, as described in Notes).

```bash
curl -X POST 'https://apihub.googleapis.com/v1/projects/HUB_PROJECT/locations/HUB_LOCATION/dependencies?dependency_id=DEPENDENCY_ID' \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H 'Content-Type: application/json' \
  -d '{
      "description": "DESCRIPTION",
      "supplier": {
          "operation_resource_name": "RESOURCE_NAME"
      },
      "consumer": {
          "operation_resource_name": "RESOURCE_NAME"
      }
  }'
```

Example:

Adapted (not in the official docs): replaced `--d` with `-d`.

```bash
curl -X POST 'https://apihub.googleapis.com/v1/projects/myproject/locations/us-central1/dependencies?dependency_id=user-to-pet' \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H 'Content-Type: application/json' \
  -d '{
      "description": "Dependency from user to pet API",
      "consumer": {
          "operation_resource_name": "projects/myproject/locations/us-central1/apis/payments-api/versions/paymentv1/operations/createuser"
      },
      "supplier": {
          "operation_resource_name": "projects/myproject/locations/us-central1/apis/pet-api/versions/petstorev1/operations/addpet"
      }
  }'
```

Sample response:

```json
{
  "name": "projects/myproject/locations/us-central1/dependencies/user-to-pet",
  "consumer": {
      "displayName": "POST - /v2/user",
      "operationResourceName": "projects/myproject/locations/us-central1/apis/payments-api/versions/version1/operations/createuser"
  },
  "supplier": {
      "displayName": "POST - /v2/pet",
      "operationResourceName": "projects/myproject/locations/us-central1/apis/payments-api/versions/version1/operations/addpet"
  },
  "state": "VALIDATED",
  "description": "Dependency from user to pet API",
  "discoveryMode": "MANUAL",
  "createTime": "2024-04-17T19:33:31.664226Z",
  "updateTime": "2024-04-17T19:33:31.664226Z"
 }
```

## Options / Props

### Placeholders

| Name | Description |
|---|---|
| `HUB_PROJECT` | The name of your API hub host project, selected when API hub was provisioned. |
| `HUB_LOCATION` | The location of the host project, chosen when API hub was provisioned. |
| `DEPENDENCY_ID` | Optional. The identifier of the dependency; a system-generated ID is used if not provided. The ID must be 4-500 characters; valid characters are `/[A-Z][a-z][0-9]-/.` It is the last component of `projects/PROJECT/locations/LOCATION/dependencies/DEPENDENCY_ID`. |
| `DESCRIPTION` | Optional. A brief description of the dependency. |
| `RESOURCE_NAME` | Required. Either the resource name of an operation in API hub or of an external API, depending on which attribute you specify. |

### Resource name formats

| Resource | Format | Example |
|---|---|---|
| Operation | `projects/PROJECT/locations/LOCATION/apis/API/versions/VERSION/operations/OPERATION` | `"projects/myproject/locations/us-central1/apis/payments-api/versions/locationv1/operations/getlocation"` |
| External API | `projects/PROJECT/locations/LOCATION/externalApis/EXTERNAL_API` | `"projects/myproject/locations/us-central1/externalApis/petstore"` |

### Console inputs (Create a new dependency)

| Step | Input |
|---|---|
| General details | Optional unique ID (4-500 characters; uppercase A-Z, lowercase a-z, 0-9 and hyphens `-`) and description. |
| Select supplier resource | Resource type **Operation**; supplier API, version and operation (for example `GET-/items`). |
| Select consumer resource | Resource type **Operation**; consumer API, version and operation (for example `GET-/categories`). |
| Attributes | Optional values for user-defined attributes defined in Settings. |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/apihub/create-dependency (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- API hub does not support creating dependencies between Model Context Protocol (MCP) tools.
- To use external APIs to create dependencies, you must use the Dependencies API (REST); the Console flow only offers **Operation** resources. In the request, set `supplier` or `consumer` to `external_api_resource_name` (an external API resource name) instead of `operation_resource_name`.
- Corrected from the official docs: the template read `"operation_resource_name": RESOURCE_NAME` followed by `// OR` and `"external_api_resource_name: RESOURCE_NAME"` inside the JSON, with `--d '{`; the example also used `--d '{`.
- The source also shows the Console steps for **API hub > API supply chain > Create dependency**.
- The source writes the query parameter as `dependency_id`; the Discovery document names it `dependencyId`.
- ID characters: the Discovery document's `dependencyId` parameter (`projects.locations.dependencies.create`) says "This value should be 4-500 characters, and valid characters are `a-z[0-9]-_`."; the brackets around `A-Z` were lost in the Discovery document: the proto comment for `dependency_id` (googleapis commit 97f6460, `google/cloud/apihub/v1/apihub_service.proto`) says "This value should be 4-500 characters, and valid characters are `[a-z][A-Z][0-9]-_`.", so uppercase letters are allowed. Source inconsistency: the source above gives `/[A-Z][a-z][0-9]-/.` (REST) and "uppercase A-Z, lowercase a-z, 0-9 and hyphens `-`" (Console), without `_`, which the proto comment includes.

## Related

- [manage-dependencies.md](./manage-dependencies.md)
