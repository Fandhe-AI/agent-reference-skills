---
source: https://docs.cloud.google.com/apigee/docs/api-platform/develop/resource-files
---

# Managing Resources

Resources are the files (JavaScript, Java JARs, XSLT, schemas and more) that implement the code or configuration a policy executes. Resources are scoped to an API proxy revision or to an environment, and managed through the UI or the API. This page applies to Apigee and Apigee hybrid (Apigee Edge is documented separately).

## Signature / Usage

Set the organization, the environment and an access token once; every command on this page uses them (the source mixes `$ORG` / `$ENV` with the literal `myorg`, `my-organization` and `test`).

Adapted (not in the official docs): the variable assignments are not in the source; the token command is the one used in ui-edit-proxy.md.

```bash
export ORG=ORGANIZATION_NAME
export ENV=ENVIRONMENT_NAME
export TOKEN="$(gcloud auth print-access-token)"
```

### Upload a Java resource to an environment

Adapted (not in the official docs): changed `http://` to `https://`, replaced the `\  -X` (backslash followed by spaces, which is not a line continuation) with a line continuation, and replaced `{jar_file}` with the placeholder `JAR_FILE`.

```bash
curl "https://apigee.googleapis.com/v1/organizations/$ORG/environments/$ENV/resourcefiles?name=JAR_FILE&type=java" \
  -X POST \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/octet-stream" \
  --data-binary @JAR_FILE
```

### Create an environment resource from a file

Adapted (not in the official docs): quoted the URL (the unquoted `&` would background the command), added the missing line continuation, and replaced `myorg` / `test` with `${ORG}` / `${ENV}`.

```bash
curl -X POST "https://apigee.googleapis.com/v1/organizations/${ORG}/environments/${ENV}/resourcefiles?name=pathSetter.js&type=jsc" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-type:multipart/form-data" \
  -F file=@pathSetter.js
```

Response:

```json
{
  "name" : "pathSetter.js",
  "type" : "jsc"
}
```

### List environment resources

Adapted (not in the official docs): `myorg` / `test` replaced with `${ORG}` / `${ENV}` and the URL quoted; added the missing line continuation.

```bash
curl -X GET "https://apigee.googleapis.com/v1/organizations/${ORG}/environments/${ENV}/resourcefiles" \
  -H "Authorization: Bearer $TOKEN"
```

### View the contents of a resource

Adapted (not in the official docs): `myorg` / `test` replaced with `${ORG}` / `${ENV}` and the URL quoted; added the missing line continuation.

```bash
curl -X GET "https://apigee.googleapis.com/v1/organizations/${ORG}/environments/${ENV}/resourcefiles/jsc/pathSetter.js" \
  -H "Authorization: Bearer $TOKEN"
```

### Update an environment resource

Adapted (not in the official docs): `myorg` / `test` replaced with `${ORG}` / `${ENV}` and the URL quoted; added the missing line continuation.

```bash
curl -X PUT "https://apigee.googleapis.com/v1/organizations/${ORG}/environments/${ENV}/resourcefiles/jsc/pathSetter.js" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-type:multipart/form-data" \
  -F file=@pathSetter.js
```

### Delete an environment resource

Adapted (not in the official docs): `my-organization` / `test` replaced with `${ORG}` / `${ENV}` and the URL quoted.

```bash
curl -X DELETE "https://apigee.googleapis.com/v1/organizations/${ORG}/environments/${ENV}/resourcefiles/jsc/pathSetter.js" \
  -H "Authorization: Bearer $TOKEN"
```

### Reference a resource from a policy

```xml
<Javascript name='PathSetterPolicy' timeLimit='200'>
    <ResourceURL>jsc://pathSetter.js</ResourceURL>
</Javascript>
```

Adapted (not in the official docs): changed the closing tag `<PostFlow>` to `</PostFlow>`.

```xml
<PostFlow>
  <Request>
    <Step><Name>PathSetterPolicy</Name></Step>
  </Request>
</PostFlow>
```

## Options / Props

### Resource types

| Resource type | Description |
|---|---|
| `GraphQL (graphql)` | GraphQL schema file referenced by GraphQL policies |
| `JAR (java)` | Java classes in a JAR file referenced by JavaCallout policies |
| `JavaScript (js)` | JavaScript referenced by JavaScript policies |
| `JavaScript (jsc)` | Compiled JavaScript referenced by JavaScript policies |
| `OpenAPI Specification (oas)` | OpenAPI Specification used to validate request and response messages of type JSON or YAML |
| `Property Set (properties)` | Key/value pairs referenced as API proxy property sets |
| `Python (py)` | Python scripts referenced by PythonScript policies; must be "pure Python" |
| `Security policy (securityPolicy)` | Custom security policy referenced by JavaCallout policies |
| `WSDL (wsdl)` | WSDL files referenced by SOAPMessageValidation policies |
| `XSD (xsd)` | XML schemas referenced by SOAPMessageValidation policies |
| `XSL Transformations (xsl)` | XSLT transformations referenced by XSLTransform policies |

### Methods available per repository

| Repository | Create (API) | Create (UI) | View (API) | View (UI) | Update (API) | Update (UI) | Delete (API) | Delete (UI) |
|---|---|---|---|---|---|---|---|---|
| API proxy revision | Yes | Yes | No | Yes | Yes | Yes | Yes | Yes |
| Environment | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |

### Environment resource API

| Operation | Method and path |
|---|---|
| Create | `POST /organizations/$ORG/environments/$ENV/resourcefiles?name=NAME&type=TYPE` (`application/octet-stream` or `multipart/form-data`) |
| List | `GET /organizations/$ORG/environments/$ENV/resourcefiles` |
| View contents | `GET /organizations/$ORG/environments/$ENV/resourcefiles/$TYPE/$NAME` |
| Update | `PUT /organizations/$ORG/environments/$ENV/resourcefiles/$TYPE/$NAME` |
| Delete | `DELETE /organizations/$ORG/environments/$ENV/resourcefiles/$TYPE/$NAME` |

### OpenAPI 3.1 validation

Uploading an API proxy or shared flow bundle with an OpenAPI 3.1 specification (`.json`, `.yml` or `.yaml` under `resources/oas`) validates the specification. OpenAPI 3.0 and Swagger 2.0 upload validation is unchanged. Not available for organizations in `northamerica-northeast1` (Montréal).

- By default any finding (`ERROR` or `WARNING`) rejects the upload with HTTP `400` (`INVALID_ARGUMENT`), with `BadBundle` details and a `google.rpc.ErrorInfo` reason `RESOURCE_FILE_VALIDATION_FAILED`.
- Set the query parameter `treatResourceFileValidationErrorsAsWarnings=true` on Create API proxy, Update API proxy revision, Create shared flow or Update shared flow revision to upload successfully and save the findings on the revision. Other bundle errors and some specification errors still reject the upload; if validation cannot run, the upload fails.

| Item | Behavior |
|---|---|
| `resourceFileValidationErrors` | Output-only `google.rpc.Status` findings returned on `Get`; at most 100, `ERROR` before `WARNING`; `ErrorInfo` `metadata` has `file`, `location` (JSON Pointer) and `severity`. |
| `resourceFileValidationErrorCount` | Output-only total, including findings over the cap. |
| YAML specification size limit | 3 MiB (3,145,728 code points) per file. |
| JSON specification size limit | 15 MiB per file. |

## Notes

- You cannot store resource files in an organization. Locations are an API proxy revision (available only to that revision) or an environment (available to any proxy deployed there).
- Name resolution goes from the most specific to the most general scope: the first resource at the most granular scope whose name matches is used. A policy reference cannot explicitly resolve to a repository.
- A resource scoped to an API proxy revision can be created, updated or deleted only if the revision has not been deployed; a deployed revision is immutable. Via the API, download the bundle (Get API proxy revision with `format=bundle` and `Accept: application/zip`), change the file and upload it with Update API proxy revision. You cannot view the revision resource repository using the API.
- Archive deployments: in environments enabled for archive deployments, you cannot manage resources using the Apigee UI, API, or gcloud; use Apigee in VS Code.
- JAR upload: use `-T`, `--data-binary` or `-F`, not `-d`. Do not use `io.apigee` or `com.apigee` as package names in JavaCallout policies (reserved). The source shows three variants (`--data-binary`, `-T`, `-F "file=@..."`); only `--data-binary` is kept.
- The source says to use `-F` for the binary upload in curl "in order for the environment- or organization-scoped JavaScript files to be accessible by the JavaScript policy". Source inconsistency: the same page says you cannot store resource files in an organization. You might need to `chmod` the file so curl can upload it. With a REST client such as Postman, set `Content-Type` to `multipart/form-data` and attach the script as a file.
- Corrected from the official docs (Java upload): the source wrote `curl "http://apigee.googleapis.com/v1/organizations/$ORG/environments/$ENV/resourcefiles?name={jar_file}&type=java" \  -X POST \`, that is plain `http://` for a bearer token, a `{jar_file}` placeholder and a backslash followed by two spaces (not a line continuation). The REST `create` method takes the `name` and `type` query parameters (Discovery `apigee` v1).
- Corrected from the official docs (create): the source wrote `curl -X POST https://apigee.googleapis.com/v1/organizations/myorg/environments/test/resourcefiles?name=pathSetter.js&type=jsc` with the URL unquoted and no `\`, so `&` would background the command and the next line would run separately.
- Corrected from the official docs (list): the source wrote `curl -X GET https://apigee.googleapis.com/v1/organizations/myorg/environments/test/resourcefiles` with no `\` before the `-H "Authorization: Bearer $TOKEN"` line.
- Corrected from the official docs (view contents): the source wrote `curl -X GET https://apigee.googleapis.com/v1/organizations/myorg/environments/test/resourcefiles/jsc/pathSetter.js` with no `\` before the `-H "Authorization: Bearer $TOKEN"` line.
- Corrected from the official docs (update): the source wrote `curl -X PUT https://apigee.googleapis.com/v1/organizations/myorg/environments/test/resourcefiles/jsc/pathSetter.js` followed by `  -H "Authorization: Bearer $TOKEN" \` with no `\` after the URL.
- Corrected from the official docs (PostFlow reference): the source closed the element with `<PostFlow>` instead of `</PostFlow>`.
- Suspected error left as written: the proxy-revision delete steps are introduced in the source as "With hybrid, to delete a resource that is scoped to an API proxy using the API".
- Deleting a resource is destructive: try it in a disposable environment first.
- The `-d` create and update variants (`-H "Content-type:application/octet-stream" -d 'request.headers["RequestPath"] = context.getVariable("proxy.basepath");'`), the listing response and the UI steps for proxy-level and environment-level resources are in the source but omitted here.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/develop/resource-files (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the source uses `$ORG`, `$ENV` and `$TOKEN` without setting them, then the literal organization `myorg` (create, list, view, update) and `my-organization` (delete) with the environment `test`. The page sets `ORG`, `ENV` and `TOKEN` once and uses `${ORG}` / `${ENV}` in every command.
- Upload validation is separate from runtime validation: the OASValidation policy supports OpenAPI 3.1 at runtime from Apigee `1-18-0-apigee-11` and Apigee hybrid 1.17.8, and MCP servers accept OpenAPI 3.0.0 to 3.0.3 only. Source for runtime support: https://docs.cloud.google.com/apigee/docs/release-notes (retrieved 2026-12-23).

## Related

- [policy-attachment-and-enforcement.md](./policy-attachment-and-enforcement.md)
- [attaching-policy-proxyendpoint-or-targetendpoint-flow.md](./attaching-policy-proxyendpoint-or-targetendpoint-flow.md)
