---
source: https://docs.cloud.google.com/apigee/docs/apihub/validate-spec
---

# Validate API specifications (Specification linter)

The **Specification linter** add-on validates OpenAPI specifications added to an API version against a style guide and reports findings in the Google Cloud console. Preview (Pre-GA Offerings Terms). This page applies to Apigee and Apigee hybrid (Apigee Edge is documented separately).

## Signature / Usage

### Upload a new style guide

Adapted (not in the official docs): removed the space after the `\` line continuations (a `\` followed by a space does not continue the line) and the trailing spaces; quoted the URL that contains `?`, because zsh treats an unquoted `?` as a glob pattern.

```bash
curl \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
-d '{"name":"projects/test-project-1/locations/us-central1/plugins/standard-linter/styleGuide",
"contents":{  "contents": "ZXh0ZW5kczogWyJzcGVjdHJhbDpvYXMiXQo=",
  "mimeType": "text/yaml"}}' \
-X PATCH \
'https://apihub.googleapis.com/v1/projects/test-project-1/locations/us-central1/plugins/standard-linter/styleGuide?update_mask=contents'
```

### Download the latest style guide

```bash
curl -X \
GET -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  https://apihub.googleapis.com/v1/projects/test-project-1/locations/us-central1/plugins/standard-linter/styleGuide:contents
```

## Options / Props

| Item | Value |
|------|-------|
| Upload endpoint | `PATCH https://apihub.googleapis.com/v1/projects/PROJECT/locations/LOCATION/plugins/standard-linter/styleGuide?update_mask=contents` ([UpdateStyleGuide](https://docs.cloud.google.com/apigee/docs/reference/apis/apihub/rest/v1/projects.locations.plugins/updateStyleGuide)) |
| Download endpoint | `GET https://apihub.googleapis.com/v1/projects/PROJECT/locations/LOCATION/plugins/standard-linter/styleGuide:contents` ([GetStyleGuide](https://docs.cloud.google.com/apigee/docs/reference/apis/apihub/rest/v1/projects.locations.plugins/getStyleGuide)) |
| Default style guide | Rules in OpenAPI Rules: https://meta.stoplight.io/docs/spectral/4dec24461f3af-open-api-rules |
| Console location | **API hub > Add-on management**, **Specification linter** card, **Manage** |

### Limitations of custom style guides

| Limitation | Description |
|------------|-------------|
| No URLs in `extends` property | Style guides can't contain URLs. The source says this construction might cause the upload to fail: `extends: [spectral:oas", "https://mystyle.com/"]`. |
| `functionsDir` not allowed | Spectral style guides with JavaScript are not executed by API hub during linting. Workaround: run Spectral outside API hub with your style guide, then update the results in the `Lint` attribute of the specification file. |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/apihub/validate-spec (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Preview: "This product or feature is subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the Service Specific Terms. Pre-GA products and features are available "as is" and might have limited support."
- The add-on is enabled by default. It can be disabled in **Add-on management** (**Disable specification linter**, then **Disable**, then **Save**).
- To add your own rules, create a new style guide that extends the default style guide (Spectral ruleset: https://meta.stoplight.io/docs/spectral/01baf06bdd05a-create-a-ruleset) and upload it.
- The `contents` value in the upload example is Base64 of the YAML `extends: ["spectral:oas"]`.
- Corrected from the official docs: the upload block had `-d '...' \ ` and `-X PATCH` followed by trailing spaces after `\`.
- The source also shows the Console steps, including **Download default style guide**.
- The source writes the query parameter as `update_mask`; the Discovery document names it `updateMask`.
- Adapted from the official docs: the URLs that contain `?` are quoted; the source leaves them unquoted, and zsh (the macOS default shell) treats an unquoted `?` as a glob pattern and stops with `no matches found`.

## Related

- [manage-specifications.md](./manage-specifications.md)
- [spec-boost.md](./spec-boost.md)
