---
source: https://docs.cloud.google.com/apigee/docs/apihub/manage-dependencies
---

# Manage API Supply Chain Dependencies

This page applies to **Apigee** and **Apigee hybrid**. It explains how to list, view, edit and delete API supply chain dependencies in API hub (**API hub > API supply chain** in the Console, or the `projects.locations.dependencies` REST API). The only editable attribute of a dependency is its description.

## Signature / Usage

### List dependencies

Adapted (not in the official docs): removed the stray `:` after `Bearer` in the `Authorization` header and added the missing `\` line continuation.

```bash
curl "https://apihub.googleapis.com/v1/projects/HUB_PROJECT/locations/HUB_LOCATION/dependencies" \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" -X GET -H "Content-Type: application/json"
```

Sample output:

```json
{
  "dependencies": [
      {
          "name": "projects/myproject/locations/us-central1/dependencies/user-to-pet",
          "consumer": {
              "displayName": "POST - /v2/user",
              "operationResourceName": "projects/myproject/locations/us-central1/apis/payments-api/versions/version1/operations/createuser"
          },
          "supplier": {
              "displayName": "POST - /v2/pet",
              "operationResourceName": "projects/myproject/locations/us-central1/apis/payments-api/versions/version1/operations/addpet"
          }
      }
  ]
 }
```

### View dependency details

Adapted (not in the official docs): removed the stray `:` after `Bearer` in the `Authorization` header and added the missing `\` line continuation.

```bash
curl "https://apihub.googleapis.com/v1/projects/HUB_PROJECT/locations/HUB_LOCATION/dependencies/DEPENDENCY_ID" \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" -X GET -H "Content-Type: application/json"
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
  "createTime": "2024-04-17T19:33:31.215978712Z",
  "updateTime": "2024-04-17T19:33:31.737505297Z"
}
```

A sample response where the error condition indicates the supplier operation was removed (a broken dependency), as the source prints it:

```text
{
  "name": "projects/common-dev-15/locations/us-central1/dependencies/user-to-pet",
  "consumer": {
      "displayName": "POST - /v2/user",
      "operationResourceName": "projects/common-dev-15/locations/us-central1/apis/payments-api/versions/2ff89c88-e8b6-48c4-a1c2-bdbb2a929bde/operations/createuser"
  },
  "supplier": {
      "displayName": "POST - /v2/pet",
      "operationResourceName": "projects/common-dev-15/locations/us-central1/apis/payments-api/versions/2ff89c88-e8b6-48c4-a1c2-bdbb2a929bde/operations/addpet"
  },
  "state": "VALIDATED",
  "description": "Dependency from user to pet API",
  "discoveryMode": "MANUAL",
  "createTime": "2024-04-17T19:33:31.215978712Z",
  "updateTime": "2024-04-17T19:33:31.737505297Z",
  {
    "error": "SUPPLIER_NOT_FOUND",
    "errorTime": 2024-05-18T20:23:42.465324Z
  }
}
```

### Edit a dependency

Adapted (not in the official docs): the official block had no `-d` flag, used single quotes inside a single-quoted body, left `DESCRIPTION` unquoted and omitted the required `updateMask` query parameter (the `projects.locations.dependencies.patch` method requires `updateMask`); the block now sends `{"description": "DESCRIPTION"}` with `updateMask=description`, and also drops the stray `:` after `Bearer`.

```bash
curl "https://apihub.googleapis.com/v1/projects/HUB_PROJECT/locations/HUB_LOCATION/dependencies/DEPENDENCY_ID?updateMask=description" \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" -X PATCH -H "Content-Type: application/json" \
  -d '{
    "description": "DESCRIPTION"
  }'
```

### Delete a dependency

Adapted (not in the official docs): removed the stray `:` after `Bearer` in the `Authorization` header and added the missing `\` line continuation.

```bash
curl "https://apihub.googleapis.com/v1/projects/HUB_PROJECT/locations/HUB_LOCATION/dependencies/DEPENDENCY_ID" \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" -X DELETE -H "Content-Type: application/json"
```

## Options / Props

### Placeholders

| Name | Description |
|---|---|
| `HUB_PROJECT` | The name of your API hub host project, selected when API hub was provisioned. |
| `HUB_LOCATION` | The location of the host project, chosen when API hub was provisioned. |
| `DEPENDENCY_ID` | The unique ID of the dependency (to view, edit or delete). |
| `DESCRIPTION` | The description of the dependency. |

### Dependency fields in the samples

| Field | Value in the samples |
|---|---|
| `state` | `VALIDATED` |
| `discoveryMode` | `MANUAL` |
| `error` (broken dependency) | `SUPPLIER_NOT_FOUND`, with `errorTime` |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/apihub/manage-dependencies (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: every request used `-H "Authorization: Bearer: $(gcloud auth print-access-token)"` (with a colon after `Bearer`) and put the URL and the headers on separate lines without `\`; the edit block was `-X PATCH -H "Content-Type: application/json"` followed by `'{ 'description': DESCRIPTION }'`, with no `-d` and no `updateMask` in the URL (`.../dependencies/DEPENDENCY_ID"`); `-d` and `?updateMask=description` are added.
- Suspected error left as written: the broken-dependency sample is not valid JSON (the error object has no key and `errorTime` is an unquoted timestamp), so it is shown in a `text` fence. In the REST reference the error appears as the `errorDetail` field.
- Destructive: deleting a dependency removes the supplier-consumer link from the API supply chain; try it in a disposable project first.
- The source also shows the Console steps: **API hub > API supply chain** list view with a **Filter** field for supplier and/or consumer operations, graph view, **See Details**, edit under **Dependency details** then **Save**, and the delete icon.

## Related

- [create-dependency.md](./create-dependency.md)
