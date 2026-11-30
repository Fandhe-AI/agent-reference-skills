---
source: https://docs.cloud.google.com/apigee/docs/apihub/manage-apis
---

# Manage APIs in API hub

List, get, edit and delete API resources in API hub with the Console or the `apihub.googleapis.com` v1 REST API. This page applies to Apigee and Apigee hybrid (Apigee Edge is documented separately).

## Signature / Usage

### List APIs

Adapted (not in the official docs): added the missing `\` line continuation and removed the stray colon in `Bearer:`.

```bash
curl "https://apihub.googleapis.com/v1/projects/HUB_PROJECT/locations/HUB_LOCATION/apis" \
  -X GET -H "Authorization: Bearer $(gcloud auth print-access-token)" -H "Content-Type: application/json"
```

### List APIs with a filter

Adapted (not in the official docs): added `--get` so the data is sent as query parameters, and passed `filter` with `--data-urlencode` so its `"` and `=` characters are URL-encoded.

```bash
curl --get -X GET -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  'https://apihub.googleapis.com/v1/projects/HUB_PROJECT/locations/HUB_LOCATION/apis' \
  --data-urlencode filter="owner.email=\"testowner3@gmail.com\"" -d page_size=10
```

### Get an API

Adapted (not in the official docs): added the missing `\` line continuation and removed the stray colon in `Bearer:`.

```bash
curl "https://apihub.googleapis.com/v1/projects/HUB_PROJECT/locations/HUB_LOCATION/apis/API_ID" \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" -X GET -H "Content-Type: application/json"
```

### Edit an API

Adapted (not in the official docs): removed the `#` comment, which is not valid inside a JSON body, and added the required `updateMask` query parameter (the `projects.locations.apis.patch` method requires `updateMask`); the URL now ends with `?updateMask=display_name,description,owner` and is quoted.

```bash
curl -X PATCH -H "Authorization: Bearer $(gcloud auth print-access-token)" -H "Content-Type: application/json" -d '{
          "display_name": "Updated Test Docs API",
          "description": "This is the updated test API.",
          "owner": {
            "display_name": "Updated Docs Owner",
            "email": "updateddocsowner@gmail.com"
            }
          }
          ' "https://apihub.googleapis.com/v1/projects/HUB_PROJECT/locations/HUB_LOCATION/apis/API_ID?updateMask=display_name,description,owner"
```

### Delete an API

```bash
curl -X DELETE -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  'https://apihub.googleapis.com/v1/projects/HUB_PROJECT/locations/HUB_LOCATION/apis/API_ID'
```

Delete the API and all underlying versions with `force=true`:

```bash
curl -X DELETE -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  'https://apihub.googleapis.com/v1/projects/HUB_PROJECT/locations/HUB_LOCATION/apis/API_ID?force=true'
```

## Options / Props

| Placeholder | Description |
|-------------|-------------|
| `HUB_PROJECT` | The name of your API hub host project, selected when API hub was provisioned. |
| `HUB_LOCATION` | The location of the host project, chosen when API hub was provisioned. |
| `API_ID` | The unique ID of the API resource. |

| Parameter | Used by | Description |
|-----------|---------|-------------|
| `filter` | List APIs | Limits the APIs returned, for example by a system-defined attribute such as `owner.email`. |
| `page_size` | List APIs | Page size; the response carries `nextPageToken`. |
| `updateMask` | Edit API | Required. The list of fields to update (comma-separated field names). |
| `force` | Delete API | `true` also deletes all versions under the API. By default an API can only be deleted if all its versions are deleted. |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/apihub/manage-apis (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Deleting in the Console deletes all underlying versions and their specifications. `force=true` deletes all versions in one step: try it in a disposable project first.
- Not every API attribute is editable; the editable ones are listed in the Patch API reference (https://docs.cloud.google.com/apigee/docs/reference/apis/apihub/rest/v1/projects.locations.apis/patch).
- Corrected from the official docs: the list, get blocks wrote `-H "Authorization: Bearer: $(gcloud auth print-access-token)"` and ended the first line without `\`; the edit block had `# Example request body with changes` inside the JSON body and no `updateMask` in the URL (`.../apis/API_ID`). The `updateMask` query parameter is required by the Discovery document for the patch method.
- Corrected from the official docs: the filter example was `curl -X GET ... -d filter="owner.email=\"testowner3@gmail.com\"" -d page_size=10`; without `--get`, curl sends `-d` data as a request body, not as query parameters.
- The twin's sample outputs (list with `...`, get with an unclosed `"Test API,` string) are omitted. The source also shows the Console steps and the Insights tab (see https://docs.cloud.google.com/apigee/docs/apihub/view-api-resource-insights).
- Machine-generated gcloud reference: https://docs.cloud.google.com/sdk/gcloud/reference/apihub/apis (the source shows only REST and Console forms).

## Related

- [manage-versions.md](./manage-versions.md)
- [manage-attributes.md](./manage-attributes.md)
- [attach-manage-tags.md](./attach-manage-tags.md)
