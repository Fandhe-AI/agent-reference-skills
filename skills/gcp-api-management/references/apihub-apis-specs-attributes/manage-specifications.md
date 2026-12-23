---
source: https://docs.cloud.google.com/apigee/docs/apihub/manage-specifications
---

# Manage API specifications in API hub

Add, list, get, edit, delete and read the contents of API specifications attached to an API version. This page applies to Apigee and Apigee hybrid (Apigee Edge is documented separately).

## Signature / Usage

### Add a spec to a version

Adapted (not in the official docs): the request body is the JSON file `DATA_FILE` holding a Spec resource, sent with `-d @DATA_FILE` and `Content-Type: application/json`; the source passes `-d "DATA_FILE or URI"`, which sends that text rather than a Spec resource.

```bash
curl -X POST -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  'https://apihub.googleapis.com/v1/projects/API_PROJECT/locations/API_LOCATION/apis/API_ID/versions/VERSION_ID/specs?spec_id=SPEC_ID' \
  -d @DATA_FILE
```

Adapted (not in the official docs): a Spec resource body with the fields that the Discovery document marks as required (`displayName`, `specType`, and `contents` with `contents` and `mimeType`); the source does not show the file.

```json
{
  "displayName": "DISPLAY_NAME",
  "specType": {
    "enumValues": {
      "values": [
        {
          "id": "SPEC_TYPE_ID"
        }
      ]
    }
  },
  "contents": {
    "contents": "BASE64_ENCODED_SPEC",
    "mimeType": "MIME_TYPE"
  }
}
```

Example with a Base64-encoded OpenAPI spec in `data.json` (a file of the form above):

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
| `DATA_FILE` | A JSON file holding the Spec resource shown above (the source describes the body as "Either a Base64-encoded file containing a valid API spec or a link to a spec"; see Notes). |
| `DISPLAY_NAME` | Display name of the spec; it can contain the file name of the spec. |
| `SPEC_TYPE_ID` | The ID of an allowed value of the `system-spec-type` attribute (the manage-attributes page lists the predefined values `OpenAPI`, `Proto`, `WSDL` and `A2A Agent Card` (Preview); an A2A agent card uses `a2a-agent-card`, see [register-agents.md](../apihub-plugins-mcp-insights/register-agents.md)); list the value IDs with the system attributes request in `manage-attributes.md`. |
| `BASE64_ENCODED_SPEC` | The spec file encoded in Base64. |
| `MIME_TYPE` | The MIME type of the spec, for example `application/json` or `application/yaml`. |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/apihub/manage-specifications (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/apigee/docs/apihub/specs-intro (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/apigee/docs/apihub/manage-attributes (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- API specification parsing for the `REST` API style is only supported for OpenAPI specifications (v2.0, v3.0 and v3.1) in JSON and YAML formats. MCP schemas (`MCP` API style) and A2A agent cards (`A2A` API style, Preview) are parsed into tools and skills. On upload API hub parses the spec and creates a spec entity with descriptive metadata plus operation and definition entities.
- Console only: add a spec while creating a version, and the **Restrict upload of spec file containing errors** checkbox (by default specs containing errors are uploaded). Specification type is a configurable system attribute.
- Deleting a spec also deletes the associated operations from the version: try it in a disposable project first.
- Lint results are shown in the Console (**See Results** in the Lint results column); see validate-spec.md.
- Source inconsistency: the specs-intro page says that API hub parses the MCP schema file of an `MCP` API style version to extract tools, while the manage-attributes page says that specification files are not parsed or validated automatically for API versions with the `MCP` API style.
- Source inconsistency: the delete section says "use the Delete API resource API" and links to `projects.locations.apis/delete`, but the example deletes a spec path (`.../specs/SPEC_ID`).
- Source inconsistency: "To return spec details" shows a GET on the version path (`.../versions/streetcartsv1`), not on the spec.
- Corrected from the official docs: the original edit block was `curl "..." -H "Authorization: Bearer: ..." -X PATCH ... '{ "display-name": DISPLAY_NAME.  # Use the request body ... "contents": Base64-encoded string "mimeType": MIME_TYPE }'`. The Discovery document marks `updateMask` as required for specs patch.
- Corrected from the official docs: the list-specifications, get-specification-details, get-specification-contents and delete blocks were written as `curl "https://apihub.googleapis.com/..."` followed by `-H "Authorization: Bearer: $(gcloud auth print-access-token)" -X GET -H "Content-Type: application/json"` (or `-X DELETE`) on the next line, with no `\` and a colon after `Bearer`.
- Sample outputs (with `[Base64-encoded contents of an OpenAPI 3.0.2 file]`) are omitted. The source also shows the Console steps.
- The source writes the query parameter as `spec_id`; the Discovery document names it `specId`.
- ID characters: the Discovery document's `specId` parameter (`projects.locations.apis.versions.specs.create`) says "This value should be 4-500 characters, overall resource name which will be of format `projects/{project}/locations/{location}/apis/{api}/versions/{version}/specs/{spec}`, its length is limited to 1000 characters and valid characters are /a-z[0-9]-_/."; the brackets around `A-Z` were lost in the Discovery document: the proto comment for `spec_id` (googleapis commit 97f6460, `google/cloud/apihub/v1/apihub_service.proto`) says "its length is limited to 1000 characters and valid characters are `/[a-z][A-Z][0-9]-_/`.", so uppercase letters are allowed. Source inconsistency: the source above gives `/[A-Z][a-z][0-9]-/.`, without `_`, which the proto comment includes.
- Adapted from the official docs: the URLs that contain `?` are quoted; the source leaves them unquoted, and zsh (the macOS default shell) treats an unquoted `?` as a glob pattern and stops with `no matches found`.
- Corrected from the official docs: `-d "DATA_FILE or URI"`, described as "Either a Base64-encoded file containing a valid API spec or a link to a spec". The request body of `projects.locations.apis.versions.specs.create` in the Discovery document is a `GoogleCloudApihubV1Spec`, in which `displayName` is "Required. The display name of the spec", `specType` is "Required. The type of spec. The value should be one of the allowed values defined for `projects/{project}/locations/{location}/attributes/system-spec-type` attribute ... Note, this field is mandatory if content is provided", and `contents.contents` is "Required. The contents of the spec. The contents should be base64 encoded" with a required `mimeType`. The enum value form `{"enumValues": {"values": [{"id": ...}]}}` follows the source's deployment and MCP API request bodies (`enum_values` there). `curl -d` with a file name sends the name itself; `-d @FILE` sends the file.
- The Discovery document also has `sourceUri` ("Optional. The URI of the spec source in case file is uploaded from an external version control system."); it does not say that API hub fetches the spec from that URI, so the body above uses `contents`.

## Related

- [validate-spec.md](./validate-spec.md)
- [spec-boost.md](./spec-boost.md)
- [manage-versions.md](./manage-versions.md)
- [manage-operations.md](./manage-operations.md)
