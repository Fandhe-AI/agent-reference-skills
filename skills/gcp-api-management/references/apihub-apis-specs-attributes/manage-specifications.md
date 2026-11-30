---
source: https://docs.cloud.google.com/apigee/docs/apihub/manage-specifications
---

# Manage API specifications in API hub

Add, list, get, edit, delete and read the contents of API specifications attached to an API version. This page applies to Apigee and Apigee hybrid (Apigee Edge is documented separately).

## Signature / Usage

### Add a spec to a version

```bash
curl -X POST -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  'https://apihub.googleapis.com/v1/projects/API_PROJECT/locations/API_LOCATION/apis/API_ID/versions/VERSION_ID/specs?spec_id=SPEC_ID' \
  -d "DATA_FILE or URI"
```

Example with a Base64-encoded OpenAPI spec in `data.json`:

Adapted (not in the official docs): quoted the URL that contains `?`, because zsh treats an unquoted `?` as a glob pattern.

```bash
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  -d "@data.json" \
  'https://apihub.googleapis.com/v1/projects/myproject/locations/us-central1/apis/streetcarts/versions/streetcartsv1/specs?spec_id=dstreetcarts-spec'
```

### List specifications

Adapted (not in the official docs): added the missing `\` line continuation and removed the stray colon in `Bearer:`.

```bash
curl "https://apihub.googleapis.com/v1/projects/HUB_PROJECT/locations/HUB_LOCATION/apis/API_ID/versions/VERSION_ID/specs" \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" -X GET -H "Content-Type: application/json"
```

### Get specification details

Adapted (not in the official docs): added the missing `\` line continuation and removed the stray colon in `Bearer:`.

```bash
curl "https://apihub.googleapis.com/v1/projects/HUB_PROJECT/locations/HUB_LOCATION/apis/API_ID/versions/VERSION_ID/specs/SPEC_ID" \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" -X GET -H "Content-Type: application/json"
```

### Edit specification metadata

Adapted (not in the official docs): added the `\` continuations, `-X PATCH` quoting and `-d`, removed the `Bearer:` colon, fixed the JSON (`display_name`, quoted values, missing commas, no trailing `.` or comment) and added the required `updateMask` query parameter.

```bash
curl -X PATCH "https://apihub.googleapis.com/v1/projects/HUB_PROJECT/locations/HUB_LOCATION/apis/API_ID/versions/VERSION_ID/specs/SPEC_ID?updateMask=display_name,contents" \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" -H "Content-Type: application/json" \
  -d '{
    "display_name": "DISPLAY_NAME",
    "contents": {
      "contents": "BASE64_ENCODED_STRING",
      "mimeType": "MIME_TYPE"
    }
  }'
```

### Get specification contents

Adapted (not in the official docs): added the missing `\` line continuation and removed the stray colon in `Bearer:`.

```bash
curl "https://apihub.googleapis.com/v1/projects/HUB_PROJECT/locations/HUB_LOCATION/apis/API_ID/versions/VERSION_ID/specs/SPEC_ID:contents" \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" -X GET -H "Content-Type: application/json"
```

### Delete a specification

Adapted (not in the official docs): added the missing `\` line continuation and removed the stray colon in `Bearer:`.

```bash
curl "https://apihub.googleapis.com/v1/projects/HUB_PROJECT/locations/HUB_LOCATION/apis/API_ID/versions/VERSION_ID/specs/SPEC_ID" \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" -X DELETE -H "Content-Type: application/json"
```

## Options / Props

| Placeholder | Description |
|-------------|-------------|
| `API_PROJECT`, `HUB_PROJECT` | The name of your API hub host project. |
| `API_LOCATION`, `HUB_LOCATION` | The location of the host project. |
| `API_ID`, `VERSION_ID` | The API resource and the version attached to it. |
| `SPEC_ID` | Optional on create (system-generated if omitted). 4-500 characters; valid characters `/[A-Z][a-z][0-9]-/.`. Last part of `projects/PROJECT/locations/LOCATION/apis/API_ID/versions/VERSION_ID/specs/SPEC_ID`; the full resource name is limited to 1000 characters. |
| `DATA_FILE or URI` | Either a Base64-encoded file containing a valid API spec or a link to a spec. |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/apihub/manage-specifications (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Specification parsing is only supported for OpenAPI specifications (v2.0, v3.0 and v3.1) in JSON and YAML formats. On upload API hub parses the spec and creates a spec entity with descriptive metadata plus operation and definition entities.
- Console only: add a spec while creating a version, and the **Restrict upload of spec file containing errors** checkbox (by default specs containing errors are uploaded). Specification type is a configurable system attribute.
- Deleting a spec also deletes the associated operations from the version: try it in a disposable project first.
- Lint results are shown in the Console (**See Results** in the Lint results column); see validate-spec.md.
- Source inconsistency: the delete section says "use the Delete API resource API" and links to `projects.locations.apis/delete`, but the example deletes a spec path (`.../specs/SPEC_ID`).
- Source inconsistency: "To return spec details" shows a GET on the version path (`.../versions/streetcartsv1`), not on the spec.
- Corrected from the official docs: the original edit block was `curl "..." -H "Authorization: Bearer: ..." -X PATCH ... '{ "display-name": DISPLAY_NAME.  # Use the request body ... "contents": Base64-encoded string "mimeType": MIME_TYPE }'`. The Discovery document marks `updateMask` as required for specs patch.
- Corrected from the official docs: the list-specifications, get-specification-details, get-specification-contents and delete blocks were written as `curl "https://apihub.googleapis.com/..."` followed by `-H "Authorization: Bearer: $(gcloud auth print-access-token)" -X GET -H "Content-Type: application/json"` (or `-X DELETE`) on the next line, with no `\` and a colon after `Bearer`.
- Sample outputs (with `[Base64-encoded contents of an OpenAPI 3.0.2 file]`) are omitted. The source also shows the Console steps.
- The source writes the query parameter as `spec_id`; the Discovery document names it `specId`.
- ID characters: the Discovery document's `specId` parameter (`projects.locations.apis.versions.specs.create`) says "This value should be 4-500 characters, overall resource name which will be of format `projects/{project}/locations/{location}/apis/{api}/versions/{version}/specs/{spec}`, its length is limited to 1000 characters and valid characters are /a-z[0-9]-_/."; the brackets around `A-Z` were lost in the Discovery document: the proto comment for `spec_id` (googleapis commit 97f6460, `google/cloud/apihub/v1/apihub_service.proto`) says "its length is limited to 1000 characters and valid characters are `/[a-z][A-Z][0-9]-_/`.", so uppercase letters are allowed. Source inconsistency: the source above gives `/[A-Z][a-z][0-9]-/.`, without `_`, which the proto comment includes.
- Adapted from the official docs: the URLs that contain `?` are quoted; the source leaves them unquoted, and zsh (the macOS default shell) treats an unquoted `?` as a glob pattern and stops with `no matches found`.

## Related

- [validate-spec.md](./validate-spec.md)
- [spec-boost.md](./spec-boost.md)
- [manage-versions.md](./manage-versions.md)
- [manage-operations.md](./manage-operations.md)
