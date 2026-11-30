---
source: https://docs.cloud.google.com/apigee/docs/apihub/manage-versions
---

# Manage API versions in API hub

Add, list, get, edit and delete versions of an API in API hub. This page applies to Apigee and Apigee hybrid (Apigee Edge is documented separately).

## Signature / Usage

### Add a version

Adapted (not in the official docs): added the `\` continuation and `-X POST` with `-d` for the body, removed `Bearer:` colon and the `#` comment, and used `display_name` (the resource field is `displayName` / `display_name`, not `display-name`).

```bash
curl -X POST "https://apihub.googleapis.com/v1/projects/HUB_PROJECT/locations/HUB_LOCATION/apis/API_ID/versions?version_id=VERSION_ID" \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" -H "Content-Type: application/json" \
  -d '{
    "display_name": "DISPLAY_NAME",
    "description": "DESCRIPTION"
    }'
```

### List versions

Adapted (not in the official docs): added the missing `\` line continuation and removed the stray colon in `Bearer:`.

```bash
curl "https://apihub.googleapis.com/v1/projects/HUB_PROJECT/locations/HUB_LOCATION/apis/API_ID/versions" \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" -H "Content-Type: application/json"
```

### Get a version

Adapted (not in the official docs): added the missing `\` line continuation and removed the stray colon in `Bearer:`.

```bash
curl "https://apihub.googleapis.com/v1/projects/HUB_PROJECT/locations/HUB_LOCATION/apis/API_ID/versions/VERSION_ID" \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" -X GET -H "Content-Type: application/json"
```

### Edit a version

Adapted (not in the official docs): added the `\` continuation and `-d`, removed the `Bearer:` colon, quoted the placeholder value, replaced `display-name` with `display_name` and removed the `#` comment.

```bash
curl -X PATCH "https://apihub.googleapis.com/v1/projects/HUB_PROJECT/locations/HUB_LOCATION/apis/API_ID/versions/VERSION_ID?updateMask=LIST_OF_ATTRIBUTES" \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" -H "Content-Type: application/json" \
  -d '{
    "display_name": "DISPLAY_NAME",
    "description": "DESCRIPTION"
  }'
```

### Delete a version

```bash
curl -X DELETE -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  'https://apihub.googleapis.com/v1/projects/API_PROJECT/locations/API_LOCATION/apis/API_ID/versions/VERSION_ID'
```

Delete a version and all underlying specifications:

```bash
curl -X DELETE -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  'https://apihub.googleapis.com/v1/projects/API_PROJECT/locations/API_LOCATION/apis/API_ID/versions/VERSION_ID?force=true'
```

## Options / Props

| Placeholder / parameter | Description |
|-------------------------|-------------|
| `HUB_PROJECT`, `API_PROJECT` | The name of your API hub host project, selected when API hub was provisioned. |
| `HUB_LOCATION`, `API_LOCATION` | The location of the host project, chosen when API hub was provisioned. |
| `API_ID` | The unique ID of the API resource. |
| `VERSION_ID` | Optional on create (a system-generated ID is used if omitted). 4-500 characters; valid characters `/[A-Z][a-z][0-9]-/.` (Console: letters, digits and hyphens). Last part of `projects/PROJECT/locations/LOCATION/apis/API_ID/versions/VERSION_ID`. |
| `DISPLAY_NAME` | Required on create. Any name. |
| `DESCRIPTION` | Optional. Other optional attributes (owner, documentation link and more) are in the Version resource definition: https://docs.cloud.google.com/apigee/docs/reference/apis/apihub/rest/v1/projects.locations.apis.versions#Version |
| `LIST_OF_ATTRIBUTES` | A comma-separated list of fully qualified attribute names. The source example: `?updateMask="description"`. |
| `force` | `true` also deletes all specifications under the version. By default a version can only be deleted if all its specifications are deleted. |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/apihub/manage-versions (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Limits: the full resource name of a version is limited to 700 characters; the version display name is required, other attributes are optional.
- Deleting a version in the Console deletes all underlying specifications. `force=true` does the same through REST: try it in a disposable project first.
- Corrected from the official docs: the original blocks wrote `"display-name": "DISPLAY_NAME"`, `"display-name": DISPLAY_NAME,  # Use the request body to specify attribute changes`, `-H "Authorization: Bearer: ..."`, and passed the JSON body without `-d`; the create, list, get and edit blocks put `curl "https://apihub.googleapis.com/..."` and the `-H` options on separate lines without a `\` continuation (the delete blocks already had one). The `updateMask` query parameter is required by the Discovery document for the patch method.
- The edit text links the "Patch version API" to the API patch page (`projects.locations.apis/patch`); the version resource is documented at the Version link above.
- The source also shows the Console steps, version details fields (operations, specification files, deployments, documentation, additional attributes) and sample outputs.
- The source writes the query parameter as `version_id`; the Discovery document names it `versionId`.
- ID characters: the Discovery document's `versionId` parameter (`projects.locations.apis.versions.create`) says "This value should be 4-500 characters, overall resource name which will be of format `projects/{project}/locations/{location}/apis/{api}/versions/{version}`, its length is limited to 700 characters and valid characters are /a-z[0-9]-_/."; the brackets around `A-Z` were lost in the Discovery document: the proto comment for `version_id` (googleapis commit 97f6460, `google/cloud/apihub/v1/apihub_service.proto`) says "its length is limited to 700 characters and valid characters are `/[a-z][A-Z][0-9]-_/`.", so uppercase letters are allowed. Source inconsistency: the source above gives `/[A-Z][a-z][0-9]-/.` (Console: "letters, digits and hyphens"), without `_`, which the proto comment includes.

## Related

- [manage-apis.md](./manage-apis.md)
- [manage-specifications.md](./manage-specifications.md)
- [manage-operations.md](./manage-operations.md)
- [manage-api-deployments.md](./manage-api-deployments.md)
