---
source: https://docs.cloud.google.com/apigee/docs/api-platform/security/data-masking
---

# Data masking and hiding in debug sessions

Applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately). Debug sessions and Trace can capture sensitive data such as credit card numbers or personal health information. A mask configuration, a singleton resource at the environment level, replaces selected XML, JSON and flow variable values with asterisks in debug output; masking is applied in the gateway nodes before the debug data is sent to the control plane. By default no data masking is in effect.

Data residency: send the Apigee API requests on this page to `https://REGIONAL_ENDPOINT/v1/...` instead of `https://apigee.googleapis.com/v1/...`, where `REGIONAL_ENDPOINT` is `CONTROL_PLANE_LOCATION-apigee.googleapis.com` (data residency at rest only) or `apigee.CONTROL_PLANE_LOCATION.rep.googleapis.com` (advanced data residency); see drz-concepts.md in the `apigee-provisioning` category.

## Signature / Usage

`TOKEN` in the commands on this page is your OAuth 2.0 access token; set it with `TOKEN="$(gcloud auth print-access-token)"`, which stores the token without printing it.

### Mask configuration structure

```json
{
  "namespaces": {
    "myco": "http://example.com"
  },
  "requestXPaths": [
    "/myco:Greeting/myco:User"
  ],
  "responseXPaths": [
    "/myco:Greeting/myco:User"
  ],
  "faultXPaths": [
    "/myco:Greeting/myco:User"
  ],
  "requestJSONPaths": [
    "$.store.book[*].author"
  ],
  "responseJSONPaths": [
    "$.store.book[*].author"
  ],
  "faultJSONPaths": [
    "$.store.book[*].author"
  ],
  "variables": [
    "request.header.user-name",
    "request.formparam.password",
    "myCustomVariable"
  ]
}
```

### View the mask configuration

Issue a GET to `/organizations/{org}/environments/{env}/debugmask`:

```bash
curl "https://apigee.googleapis.com/v1/organizations/myorg/environments/test/debugmask" \
  -X GET \
  -H "Authorization: Bearer $TOKEN"
```

Adapted (not in the official docs): added the missing comma after the `name` property so the response is valid JSON.

```json
{
  "name": "organizations/myorg/environments/test/debugmask",
  "namespaces": {
    "myco": "http://example.com"
  },
  "requestXPaths": [
    "/myco:Greeting/myco:User"
  ],
  "responseXPaths": [
    "/myco:Greeting/myco:User"
  ]
}
```

### Update the mask configuration

Issue a PATCH to the same resource. Optional query parameters: `updateMask` (comma-separated fully-qualified field names, for example `"requestJSONPaths"`) and `replaceRepeatedFields` (whether to replace existing values; by default values are appended, `false`):

```bash
curl "https://apigee.googleapis.com/v1/organizations/myorg/environments/test/debugmask" \
  -X PATCH \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-type: application/json" \
  -d \
  '{
     "namespaces": {
       "ns1": "http://example.com"
     },
     "requestXPaths": [
       "/ns1:employee/ns1:name"
     ]
   }'
```

### Mask namespace-scoped XML

If the XML uses namespaces (a prefix or a default namespace), the configuration must declare them in `namespaces`; any valid prefix may be chosen. For this payload with prefixes:

```xml
<cym:employee xmlns:cym="http://cymbalgroup.com" xmlns:id="http://cymbalgroup.com/identity">
  <id:name>Shanmu Tharman</id:name>
  <id:age>50</id:age>
</cym:employee>
```

```json
{
  "namespaces": {
    "cym": "http://cymbalgroup.com",
    "idns": "http://cymbalgroup.com/identity"
  },
  "requestXPaths": [
    "/cym:employee/idns:name"
  ]
}
```

For a default namespace (no prefix) you must still define a prefix for it in `namespaces`, for example `p1`:

```json
{
  "namespaces": {
    "p1": "http://cymbalgroup.com",
    "id": "http://cymbalgroup.com/identity"
  },
  "requestXPaths": [
    "/p1:employee/id:name"
  ]
}
```

### Mask ServiceCallout messages

ServiceCallout request and response content is not masked by `requestXPaths` or `responseJSONPaths`. Name the callout request variable and list its content variable in `variables`:

```text
{
  ...
  "variables": [
    "request.content",
    "response.content",
    "rbacRequest.content"
  ]
}
```

### Hide data with the `private.` prefix

```xml
<KeyValueMapOperations name='KVM-Get-1'>
    <Scope>environment</Scope>
    <ExpiryTimeInSecs>300</ExpiryTimeInSecs>
    <MapName>settings</MapName>
    <Get assignTo='private.privatekey'>
      <Key>
        <Parameter>rsa_private_key</Parameter>
      </Key>
    </Get>
  </KeyValueMapOperations>
```

## Options / Props

### Mask configuration fields

| Field | Masks |
|---|---|
| `namespaces` | Prefix to namespace URI map used by the XPath entries |
| `requestXPaths` / `responseXPaths` / `faultXPaths` | XML elements in request, response or fault payloads (XPath) |
| `requestJSONPaths` / `responseJSONPaths` / `faultJSONPaths` | JSON properties in request, response or fault payloads (JSONPath) |
| `variables` | Flow variables masked in debug output; `request.content`, `response.content` or `message.content` also mask the body |

## Notes

- Adapted from the official docs: the source shows only `apigee.googleapis.com`; organizations created with data residency use the regional endpoints given in https://docs.cloud.google.com/apigee/docs/api-platform/get-started/drz-concepts (retrieved 2026-11-30).
- Masking applies only to data captured in a debug session; it does not affect data sent to targets or client applications. After changing the configuration, start a new debug session to see the effect.
- The full message content may still be captured, so also list `request.content` or `response.content` in `variables`.
- Variables whose names do not start with `private.` appear in clear text in Trace and debug sessions even when they come from an encrypted store such as a key value map; use masking for those.
- Corrected from the official docs: the response example showed `"name": "organizations/myorg/environments/test/debugmask"` without a trailing comma.
- Field definitions are in the DebugMask REST reference: https://docs.cloud.google.com/apigee/docs/reference/apis/apigee/rest/v1/DebugMask
- The source also shows a masked `ServiceRequest` output example, a prefix-less namespace example without namespaces, and `curl` setup links; omitted.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/security/data-masking (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Debug sessions and Trace are covered elsewhere in this skill; the KeyValueMapOperations policy reference is in `gcp-apigee`.

## Related

- [iam-overview.md](./iam-overview.md)
