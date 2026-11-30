---
source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/assign-message-policy
---

# AssignMessage: Add, Copy and Remove elements

The `<Add>`, `<Copy>` and `<Remove>` child elements of the AssignMessage policy add new properties to a message, copy properties from a source message to the message specified by `<AssignTo>`, and delete properties from a message. This page applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately).

## Signature / Usage

### `<Add>` syntax

`<Add>` adds new properties that do not exist in the original message; to change the values of existing properties use `<Set>`. Its children support message templating.

```text
<AssignMessage
    continueOnError="[false|true]"
    enabled="[true|false]"
    name="POLICY_NAME" >
  <Add>
    <FormParams>
      <FormParam name="FORMPARAM_NAME">FORMPARAM_VALUE</FormParam>
      ...
    </FormParams>
    <Headers>
      <Header name="HEADER_NAME">HEADER_VALUE</Header>
      ...
    </Headers>
    <QueryParams>
      <QueryParam name="QUERYPARAM_NAME">QUERYPARAM_VALUE</QueryParam>
      ...
    </QueryParams>
  </Add>
</AssignMessage>
```

### `<Add>` examples

Get three query parameters, add them as form parameters on the target request, then remove the original query parameters:

```xml
<AssignMessage name="AM-add-formparams-3">
  <Add>
    <FormParams>
      <FormParam name="username">{request.queryparam.name}</FormParam>
      <FormParam name="zip_code">{request.queryparam.zipCode}</FormParam>
      <FormParam name="default_language">{request.queryparam.lang}</FormParam>
    </FormParams>
  </Add>
  <Remove>
    <QueryParams/>
  </Remove>
  <AssignTo>request</AssignTo>
</AssignMessage>
```

Add a `partner-id` header to the request sent to the target endpoint:

```xml
<AssignMessage name="AM-add-headers-1">
  <Add>
    <Headers>
      <Header name="partner-id">{verifyapikey.VAK-1.developer.app.partner-id}</Header>
    </Headers>
  </Add>
  <AssignTo>request</AssignTo>
</AssignMessage>
```

After the form-parameter example runs, the request body contains the URL-encoded form data:

```text
username=nick&zip_code=90210&default_language=en
```

A request that satisfies the `<Add>`/`<FormParams>` conditions (POST with empty form data) is:

Adapted (not in the official docs): added the missing `\` line continuation so the URL is part of the same `curl` command.

```bash
curl -vL -X POST -d "" -H "Content-Type: application/x-www-form-urlencoded" \
  https://ahamilton-eval-test.apigee.net/am-test
```

### `<Copy>` syntax

If you specify no child elements beneath `<Copy>`, all parts of the designated source message are copied.

```text
<AssignMessage
    continueOnError="[false|true]"
    enabled="[true|false]"
    name="POLICY_NAME" >
  <Copy source="VARIABLE_NAME">
    <!-- Can also be an empty array (<FormParams/>) -->
    <FormParams>
      <FormParam name="FORMPARAM_NAME">FORMPARAM_VALUE</FormParam>
      ...
    </FormParams>
    <!-- Copy all headers -->
    <Headers/>
    <!-- or, copy specific headers by name -->
    <Headers>
      <Header name="HEADER_NAME"/>
      <!-- or -->
      <Header name="HEADER_NAME">[false|true]</Header>
      ...
    </Headers>
    <Path>[false|true]</Path>
    <Payload>[false|true]</Payload>
    <!-- Can also be an empty array (<QueryParams/>) -->
    <QueryParams>
      <QueryParam name="QUERYPARAM_NAME">QUERYPARAM_VALUE</QueryParam>
      ...
    </QueryParams>
    <StatusCode>[false|true]</StatusCode>
    <Verb>[false|true]</Verb>
    <Version>[false|true]</Version>
  </Copy>
  <!-- Used as the destination for the <Copy> values -->
  <AssignTo createNew="[true|false]" transport="http"
    type="[request|response]">DESTINATION_VARIABLE_NAME</AssignTo>
</AssignMessage>
```

### `<Copy>` examples

Copy a header, three form parameters, the path, and all query parameters from `request` to a new custom request named `newRequest` (`<Payload>` and `<Verb>` are absent, so they are not copied):

```xml
<AssignMessage name="AM-copy-1">
  <AssignTo createNew="true" transport="http" type="request">newRequest</AssignTo>
  <Copy source="request">
    <Headers>
      <Header name="Header_Name_1"/>
    </Headers>
    <FormParams>
      <FormParam name="Form_Param_Name_1"/>
      <FormParam name="Form_Param_Name_2"/>
      <FormParam name="Form_Param_Name_3"/>
    </FormParams>
    <Path>true</Path>
    <QueryParams/>
  </Copy>
</AssignMessage>
```

Remove everything from the existing `response`, then copy all values from a different message named `secondResponse`:

```xml
<AssignMessage name='AM-Copy-Response'>
  <AssignTo>response</AssignTo>
  <!-- first remove any existing values -->
  <Remove/>
  <!-- then copy everything from the designated message -->
  <Copy source="secondResponse"/>
</AssignMessage>
```

When several headers (or form / query parameters) share a name, use the `name.index` form; this copies `h1`, `h2`, and the second value of `h3` (if `h3` has only one value, it is not copied):

```xml
<AssignMessage name="AM-copy-headers-3">
  <Copy source="request">
    <Headers>
      <Header name="h1"/>
      <Header name="h2"/>
      <Header name="h3.2"/>
    </Headers>
  </Copy>
  <AssignTo createNew="true" transport="http" type="request">MyCustomRequest</AssignTo>
</AssignMessage>
```

### `<Remove>` syntax

An empty `<Remove/>` removes everything from the message. A common use is deleting a query parameter or header that carries sensitive information from the incoming request so it is not passed to the backend.

```text
<AssignMessage
    continueOnError="[false|true]"
    enabled="[true|false]"
    name="POLICY_NAME" >
  <!-- Can also be empty to remove everything from the message (<Remove/>) -->
  <Remove>
    <!-- Remove all form parameters -->
    <FormParams/>
    <!-- or, remove specific form parameters by name -->
    <FormParams>
      <FormParam name="FORMPARAM_NAME"/>
      <!-- or -->
      <FormParam name="FORMPARAM_NAME">[false|true]</FormParam>
      ...
    </FormParams>
    <!-- Remove all headers -->
    <Headers/>
    <!-- or, remove specific headers by name -->
    <Headers>
      <Header name="HEADER_NAME"/>
      <!-- or -->
      <Header name="HEADER_NAME">[false|true]</Header>
      ...
    </Headers>
    <Payload>[false|true]</Payload>
    <!-- Remove all query parameters -->
    <QueryParams/>
    <!-- or, remove specific query parameters by name -->
    <QueryParams>
      <QueryParam name="QUERYPARAM_NAME"/>
      <!-- or -->
      <QueryParam name="QUERYPARAM_NAME">[false|true]</QueryParam>
      ...
    </QueryParams>
  </Remove>
</AssignMessage>
```

### `<Remove>` examples

Remove all form parameters and one query parameter from the request:

```xml
<AssignMessage name="AM-remove-2">
  <Remove>
    <!-- Empty (<FormParams/>) removes all form parameters -->
    <FormParams/>
    <QueryParams>
      <QueryParam name="qp1"/>
    </QueryParams>
  </Remove>
  <AssignTo>request</AssignTo>
</AssignMessage>
```

Remove the `apikey` query parameter (a best practice when you use the VerifyAPIKey policy, so the key is not passed to the backend target):

```xml
<AssignMessage name="AM-remove-query-param">
  <Remove>
    <QueryParams>
      <QueryParam name="apikey"/>
    </QueryParams>
  </Remove>
  <AssignTo>request</AssignTo>
</AssignMessage>
```

## Options / Props

### Element reference

| Element | Required? | Type | Default | Parent | Child elements |
|---|---|---|---|---|---|
| `<Add>` | Optional | Complex type | N/A | `<AssignMessage>` | `<FormParams>`, `<Headers>`, `<QueryParams>` |
| `<Copy>` | Optional | String | N/A | `<AssignMessage>` | `<FormParams>`, `<Headers>`, `<Path>`, `<Payload>`, `<QueryParams>`, `<StatusCode>`, `<Verb>`, `<Version>` |
| `<Remove>` | Optional | Complex type | N/A | `<AssignMessage>` | `<FormParams>`, `<Headers>`, `<Payload>`, `<QueryParams>` |

### `<Copy>` attribute

| Attribute | Required? | Type | Description |
|---|---|---|---|
| `source` | Optional | String | Source object of the copy. If not specified it defaults to `message` (the `request` object in a request flow, the `response` object in a response flow). If the variable cannot be resolved or resolves to a non-message type, `<Copy>` has no effect. The source must differ from the destination message (default or specified by `<AssignTo>`); if they are the same, `<Copy>` has no effect. |

### Child element types and defaults

| Parent | Child | Type | Default |
|---|---|---|---|
| `<Add>` | `<FormParams>` | Array of `<FormParam>` elements | N/A |
| `<Add>` | `<Headers>` | Array of `<Header>` elements | N/A |
| `<Add>` | `<QueryParams>` | Array of `<QueryParam>` elements | N/A |
| `<Copy>` | `<FormParams>` | Array of `<FormParam>` elements or an empty array | N/A |
| `<Copy>` | `<Headers>` | Array of `<Header>` elements or an empty array | N/A |
| `<Copy>` | `<QueryParams>` | Array of `<QueryParam>` elements or an empty array | N/A |
| `<Copy>` | `<Path>`, `<Payload>`, `<StatusCode>`, `<Verb>`, `<Version>` | Boolean | False |
| `<Remove>` | `<FormParams>` | Array of `<FormParam>` elements or an empty array | N/A |
| `<Remove>` | `<Headers>` | Array of `<Header>` elements or an empty array | N/A |
| `<Remove>` | `<QueryParams>` | Array of `<QueryParam>` elements or an empty array | N/A |
| `<Remove>` | `<Payload>` | Boolean | False |

### When each child element can be used

| Element | Criteria |
|---|---|
| `<Add>`/`<FormParams>` | HTTP verb `POST`; message type Request; form data set to some value or "" (for example `curl -d ""`) and/or `Content-Length` header 0 (or the current length in bytes). Adds `Content-Type: application/x-www-form-urlencoded`. No effect on a response. |
| `<Add>`/`<Headers>` | Request or response, as specified by `<AssignTo>`. |
| `<Add>`/`<QueryParams>` | HTTP verbs `GET`, `POST`, `PATCH`, `DELETE`; message type Request (no effect on a response). `<Add><QueryParams/></Add>` adds nothing. |
| `<Copy>`/`<FormParams>` | Message type for source and destination is request; HTTP verb for both is `POST` or `PUT`; the source has `Content-Type: application/x-www-form-urlencoded`. The destination `Content-Type` is set to `application/x-www-form-urlencoded`. |
| `<Copy>`/`<Path>`, `<Verb>`, `<Version>` | Message type for source and destination is request. |
| `<Copy>`/`<QueryParams>` | HTTP verbs `GET`, `PUT`, `POST`, `PATCH`, `DELETE`; message type for source and destination is request. |
| `<Copy>`/`<StatusCode>` | Source and destination are responses (no effect on a request). |
| `<Remove>`/`<FormParams>` | Message type Request; `Content-Type` `application/x-www-form-urlencoded`. |
| `<Remove>`/`<QueryParams>` | HTTP verbs `GET`, `POST`, `PATCH`, `DELETE`; message type Request. |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/assign-message-policy (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source inconsistency: the official `<Add>`/`<FormParams>` Example 2 (`AM-Swap-QueryParam-to-FormParams`) places `<FormParam>` directly under `<Add>` and `<QueryParam>` directly under `<Remove>` without the `<FormParams>` / `<QueryParams>` wrapper that the syntax shows; it was left out here. Also, the source lists the parent element of `<Copy>`/`<QueryParams>` as `<QueryParam>`; the syntax shows `<Copy>`.
- Corrected from the official docs: the `curl` example was written as `curl -vL -X POST -d "" -H "Content-Type: application/x-www-form-urlencoded"` followed by the URL on a new line without a `\` continuation; a `\` was added. Replace the URL with your own proxy URL.
- Copy of multi-valued headers and parameters: use `name.index` (for example `h3.2`, `f3.2`, `qp3.2`); the same form works in `<Remove>`.
- The `<Add>` element does not overwrite existing headers or parameters; use `<Set>` to overwrite.
- Deployment: an index of `0` or a negative number in `<Copy>` / `<Remove>` fails deployment with `InvalidIndex` (see `assign-message-errors.md`).
- Omitted source examples: `<Add>` query parameter, `<Copy>` payload and status code, `<Remove>` payload (`<Payload>true</Payload>` clears the body) and an empty `<Remove/>` (removes everything from the message).
- The source also shows the equivalent `<Add>`, `<Copy>` and `<Remove>` examples for each child element one by one; only representative ones are reproduced here.

## Related

- [assign-message-policy.md](./assign-message-policy.md)
- [assign-message-set.md](./assign-message-set.md)
- [assign-message-assignto-custom-messages.md](./assign-message-assignto-custom-messages.md)
- [assign-message-errors.md](./assign-message-errors.md)
