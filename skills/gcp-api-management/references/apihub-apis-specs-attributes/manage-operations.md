---
source: https://docs.cloud.google.com/apigee/docs/apihub/manage-operations
---

# Manage API operations in API hub

Create, edit, delete, list and get API operations of an API version. This page applies to Apigee and Apigee hybrid (Apigee Edge is documented separately).

## Signature / Usage

### Add an operation

Adapted (not in the official docs): added the `\` after the first line, removed trailing spaces, and the `Authorization` header is in double quotes (inside single quotes `$(gcloud auth print-access-token)` is not expanded).

```bash
curl --location --request POST \
  'https://apihub.googleapis.com/v1/projects/HUB_PROJECT/locations/HUB_LOCATION/apis/API_ID/versions/VERSION_ID/operations?api_operation_id=OPERATION_ID' \
--header "Authorization: Bearer $(gcloud auth print-access-token)" \
--header 'Content-Type: application/json' \
--data '{
    "details":{
         "description":"DESCRIPTION",
         "deprecated":false,
        "documentation":{
                "external_uri":"EXTERNAL_URI"
            },
        "http_operation":{
            "method":"METHOD",
            "path":{
                "path":"PATH",
                "description":"DESCRIPTION"
            }
        }
    }
}'
```

### Edit an operation

Adapted (not in the official docs): double-quoted `Authorization` header (the `$(...)` is not expanded in single quotes) and added `Content-Type: application/json` for the JSON body.

```bash
curl --location --request PATCH 'https://apihub.googleapis.com/v1/projects/HUB_PROJECT/locations/HUB_LOCATION/apis/API_ID/versions/VERSION_ID/operations/OPERATION_ID?update_mask=UPDATE_MASK' \
  --header "Authorization: Bearer $(gcloud auth print-access-token)" \
  --header 'Content-Type: application/json' \
  --data '{
      "details":{
           "description":"DESCRIPTION",
           "deprecated":false,
          "documentation":{
                  "external_uri":"EXTERNAL_URI"
              },
          "http_operation":{
              "method":"METHOD",
              "path":{
                  "path":"PATH",
                  "description":"DESCRIPTION"
              }
          }
      }
  }'
```

### Delete an operation

Adapted (not in the official docs): double-quoted `Authorization` header (the `$(...)` is not expanded in single quotes).

```bash
curl --location --request DELETE 'https://apihub.googleapis.com/v1/projects/HUB_PROJECT/locations/HUB_LOCATION/apis/API_ID/versions/VERSION_ID/operations/OPERATION_ID' \
  --header "Authorization: Bearer $(gcloud auth print-access-token)"
```

### List operations

Adapted (not in the official docs): added the missing `\` line continuation.

```bash
curl -H "Authorization: Bearer $(gcloud auth print-access-token)"  -X GET \
  https://apihub.googleapis.com/v1/projects/HUB_PROJECT/locations/HUB_LOCATION/apis/API_ID/versions/VERSION_ID/operations
```

### Get an operation

```bash
curl -H "Authorization: Bearer $(gcloud auth print-access-token)"  -X GET  https://apihub.googleapis.com/v1/projects/HUB_PROJECT/locations/HUB_LOCATION/apis/API_ID/versions/VERSION_ID/operations/OPERATION_ID
```

## Options / Props

| Placeholder | Description |
|-------------|-------------|
| `HUB_PROJECT` | The project ID of the API hub project. |
| `HUB_LOCATION` | The location of the API hub project. |
| `API_ID` | The ID of the API. |
| `VERSION_ID` | The ID of the API version. |
| `OPERATION_ID` | The ID of the API operation. 4-500 characters; letters, digits and hyphens; the full resource name `projects/PROJECT/locations/LOCATION/apis/API_ID/versions/VERSION_ID/operations/OPERATION_ID` is limited to 700 characters. |
| `UPDATE_MASK` | The update mask of the API operation (the source example uses `details.http_operation.path`). |
| `DESCRIPTION` | The description of the API operation (and of the path). |
| `EXTERNAL_URI` | The external URI of the API operation. |
| `METHOD` | The method of the API operation. |
| `PATH` | The path of the API operation. |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/apihub/manage-operations (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- For API versions with a valid OpenAPI specification and parsed operations, the Operations API can't be used to add, modify or delete operations.
- When a valid OpenAPI specification is added to an API version containing existing operations, the operations defined in the specification take precedence and replace the current ones.
- While specifications from multiple revisions can be stored for API proxies in Apigee and Apigee hybrid organizations, only the OpenAPI specification from the latest deployed revision is used to generate the operations list. Changes in a newer, undeployed revision do not appear until that revision is deployed to an environment.
- Corrected from the official docs: the original blocks wrote `--header 'Authorization: Bearer $(gcloud auth print-access-token)'` and the create / list blocks ended the first line without `\` (`curl --location --request POST `).
- Corrected from the official docs: the edit block sends `--data '{ ... }'` with only the `--header 'Authorization: ...'` header; `--header 'Content-Type: application/json'` (as in the create block) is added.
- The "Operation type" Console field is set automatically to `HTTP`. The twin's "Example" blocks repeat each command with sample values (`test-project`, `test-api`, `test-operation`) and are omitted; the Console steps are omitted.
- Edit text lists the get-operation details: name, specification, description, create time, update time and user-defined attributes.
- The source writes the query parameters as `api_operation_id` and `update_mask`; the Discovery document names them `apiOperationId` and `updateMask`.
- ID characters: the Discovery document's `apiOperationId` parameter (`projects.locations.apis.versions.operations.create`) says "This value should be 4-500 characters, overall resource name which will be of format `projects/{project}/locations/{location}/apis/{api}/versions/{version}/operations/{operation}`, its length is limited to 1000 characters, and valid characters are /a-z[0-9]-_/."; the brackets around `A-Z` were lost in the Discovery document: the proto comment for `api_operation_id` (googleapis commit 97f6460, `google/cloud/apihub/v1/apihub_service.proto`) says "its length is limited to 700 characters, and valid characters are `/[a-z][A-Z][0-9]-_/`.", so uppercase letters are allowed. The proto's 700-character full-name limit matches the source above; the Discovery document's "1000 characters" differs from the proto. Source inconsistency: the source above says "letters, digits and hyphens", without `_`, which the proto comment includes.

## Related

- [manage-versions.md](./manage-versions.md)
- [manage-specifications.md](./manage-specifications.md)
