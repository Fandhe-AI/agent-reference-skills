---
source: https://docs.cloud.google.com/apigee/docs/apihub/manage-attributes
---

# Manage attributes in API hub

Attributes are key-value metadata on API hub resources, used to filter resources and to add custom metadata. System attributes are predefined by API hub; user defined attributes (shown as **Additional attributes** in the UI) are defined by you. Values can be String, Enum or JSON. This page applies to Apigee and Apigee hybrid (Apigee Edge is documented separately).

## Signature / Usage

### List system attributes

Adapted (not in the official docs): quoted the URL that contains `?`, because zsh treats an unquoted `?` as a glob pattern.

```bash
curl -H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-type: application/json" \
-X GET \
'https://apihub.googleapis.com/v1/projects/test-project-1/locations/us-central1/attributes?filter=definition_type=SYSTEM_DEFINED'
```

### Update the allowed values of a system Enum attribute

Adapted (not in the official docs): quoted the URL that contains `?`, because zsh treats an unquoted `?` as a glob pattern.

```bash
curl -H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
-d '{"allowed_values": [
{
"id": "bu1",
"display_name": "Business unit 1",
"description": "The API can be used by business unit 1"
},
{
"id": "bu2",
"display_name": "Business unit 2",
"description": "The API can be used by business unit 2"
},
{
"id": "bu3",
"display_name": "Business unit 3",
"description": "The API can be used by business unit 3"
}]}' \
-X PATCH 'https://apihub.googleapis.com/v1/projects/test-15/locations/us-central1/attributes/system-business-unit?update_mask=allowed_values' 
```

### List user defined attributes

Adapted (not in the official docs): quoted the URL that contains `?`, because zsh treats an unquoted `?` as a glob pattern.

```bash
curl -H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-type: application/json" \
-X GET \
'https://apihub.googleapis.com/v1/projects/test-project-1/locations/us-central1/attributes?filter=definition_type=USER_DEFINED'
```

### Create a user defined attribute

Adapted (not in the official docs): removed the trailing commas after the last property of each `allowed_values` entry and after the last array element, which are not valid JSON; quoted the URL that contains `?`, because zsh treats an unquoted `?` as a glob pattern.

```bash
curl -H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json"  \
-d '{
"display_name" : "custom attribute",
"description" : "custom attribute details",
"definition_type" : "USER_DEFINED",
"scope" : "API",
"data_type" : "ENUM",
"allowed_values" : [
{
"id" : "value-1",
"display_name" : "Value 1",
"description" : "Value 1 test description",
"immutable" : false
},
{
"id" : "value-2",
"display_name" : "Value 2",
"description" : "Value 2 test description",
"immutable" : false
}
],
"cardinality" : 4,
"mandatory" : false
}' \
-X POST  'https://apihub.googleapis.com/v1/projects/test-15/locations/us-central1/attributes?attribute_id=attribute-01'
```

### Filter APIs by a user defined attribute

Adapted (not in the official docs): quoted the URL that contains `?`, because zsh treats an unquoted `?` as a glob pattern.

```bash
curl -H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-type: application/json" \
-X GET \
'https://apihub.googleapis.com/v1/projects/test-project-1/locations/us-central1/apis?filter=attributes.projects/test-project-1/locations/us-central1/attributes/cdcb1260-ed63-4e5b-935d-4394f178da4f.string_values.values:helloworld'
```

## Options / Props

### Supported system attributes

| Attribute | Description | Scope | Mandatory |
|---|---|---|---|
| **Accreditation** | Accreditation status of the API version. For example, `ISO 27001`, `PCI DSS 4.0.1`, or `CIS Benchmark 1.1`. Mutable. | Version | No |
| **API Functional Requirements Doc** | Link to the document outlining the functional requirements of the API. | API | No |
| **API Requirements Doc** | Link to the overall requirements document for the API. | API | No |
| **API Style** | API design style. Predefined values: `REST`, `gRPC`, `AyncAPI`, `SOAP`, `GraphQL`, `Model Context Protocol (MCP)`, `A2A` (Preview). Immutable. | API | No |
| **API Technical Requirements Doc** | Link to the document detailing the technical requirements for the API. | API | No |
| **Business Unit** | Business unit responsible for or using the API. For example, `Finance`, `Supply chain`, or `Customer support`. Mutable. | API | No |
| **Compliance** | Compliance standards or regulations applicable to the API version. Mutable. | Version | No |
| **Deployment Type** | Type of deployment environment. Predefined values: `Apigee`, `Apigee hybrid`, `Apigee Edge Private Cloud`, `Apigee Edge Public Cloud`, `Mock server`, `Cloud API Gateway`, `Cloud Endpoints`, `Unmanaged`, `Application Integration`, `Others`. Immutable. | Deployment | Yes |
| **Environment** | Environment where the deployment is active. For example, `Dev`, `Staging`, or `Prod`. Mutable. | Deployment | No |
| **Lifecycle** | Current stage in the API's lifecycle. For example, `Design`, `Deprecated`. Mutable. | Version | No |
| **Management URL** | The URL used to manage the API deployment. | Deployment | No |
| **Maturity Level** | Maturity level of the API. Mutable. | API | No |
| **Plugin Type** | Type of plugin associated with the API. Mutable. | API | Yes |
| **Service Type** | Classifies what a service is, where **API Style** describes how you call it. Predefined values: `Code`, `Model`, `Agent`, `Skill`. An API can have only one service type. Immutable. | API | No |
| **SLO** | Service Level Objectives for the API deployment. Mutable. | Deployment | No |
| **Source URI** | The URI of the source code or definition for the deployment. | Deployment | No |
| **Spec Type** | Specification format. Predefined values: `OpenAPI`, `Proto`, `WSDL`, `A2A Agent Card` (Preview). Immutable. | Specification | Yes |
| **Target Users** | Intended audience for the API. Mutable. | API | No |
| **Team** | Development team responsible for the API. For example, `Front end`, `Back end`, or `Data science`. Mutable. | API | No |

### Attribute fields

| Item | Description |
|------|-------------|
| Data types | `String`, `Enum`, `JSON` (a `JSON` attribute needs a valid JSON schema; an `Enum` attribute needs at least one allowed value). |
| Maximum allowed values | A number from 1 through 20 (Console); the REST example calls it `cardinality`. |
| ID | Unique across all attributes; fewer than 500 characters. If left empty API hub generates one. |
| Immutable enum values | Can't be changed, but new mutable values can be added (for example the **Spec Type** values `OpenAPI`, `Proto`, `WSDL`). |
| Mutable enum values | Can be added, edited or deleted (for example **Lifecycle** values `Dev`, `Stage`, `UAT`, `Prod`). |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/apihub/manage-attributes (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- You can't change the name of a system attribute. Avoid adding sensitive data to system attributes or user defined attributes.
- How API hub interprets the `UpdateAttribute` payload: a value already present is overwritten if updated; a value that is not in the payload is deleted from API hub; a new value in the payload is added. Send the full list of values you want to keep.
- Limitations: you can't change the **API style** attribute to `MCP` while existing API operations are present in the API resource (delete all API operations first). Specification files are not parsed or validated automatically for API versions with the `MCP` API style.
- Source inconsistency: the limitation above (no automatic parsing or validation for the `MCP` API style) comes from this page, while https://docs.cloud.google.com/apigee/docs/apihub/specs-intro says that API hub parses the MCP schema file of an `MCP` API style version to extract the tools of the API.
- Corrected from the official docs: the create body had trailing commas (`"immutable" : false,` before `}`, and `},` before `],`) in the `allowed_values` array.
- The twin's "Edit a user defined attribute" PATCH example is left out: it targets `https://autopush-apihub.sandbox.googleapis.com/...` with an attribute ID that contains a space (`attributes/API Visibility`), a `display_name" :` missing its opening quote and mixed camelCase / snake_case fields, and cannot be repaired from the twin itself. Use the system-attribute PATCH above (same `UpdateAttribute` API, `update_mask=...`): https://docs.cloud.google.com/apigee/docs/reference/apis/apihub/rest/v1/projects.locations.attributes/patch
- The user-defined attribute edits allowed in the Console: update the name, description and maximum allowed values; add new Enum values; delete existing values.
- The source also shows the Console steps (**API hub > Settings**, **Attributes** tab) and the **Add filter** UI.
- The source writes the query parameters as `update_mask` and `attribute_id`; the Discovery document names them `updateMask` and `attributeId`.
- ID characters: the Discovery document's `attributeId` parameter (`projects.locations.attributes.create`) says "This value should be 4-500 characters, and valid characters are /a-z[0-9]-_/."; the brackets around `A-Z` were lost in the Discovery document: the proto comment for `attribute_id` (googleapis commit 97f6460, `google/cloud/apihub/v1/apihub_service.proto`) says "This value should be 4-500 characters, and valid characters are `/[a-z][A-Z][0-9]-_/`.", so uppercase letters are allowed. The source's Console table gives only "fewer than 500 characters".
- Adapted from the official docs: the URLs that contain `?` are quoted; the source leaves them unquoted, and zsh (the macOS default shell) treats an unquoted `?` as a glob pattern and stops with `no matches found`.

## Related

- [manage-apis.md](./manage-apis.md)
- [manage-api-deployments.md](./manage-api-deployments.md)
- [attach-manage-tags.md](./attach-manage-tags.md)
