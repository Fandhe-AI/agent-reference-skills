---
source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/assign-message-policy
---

# AssignMessage policy

The AssignMessage policy changes an existing request or response message, or creates a custom request or response message, during the API proxy flow. It applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately). It is an *Extensible policy*, so its use might have cost or utilization implications depending on your Apigee license.

Typical uses: define a default value for a query string parameter or other input; strip HTTP headers before the request is forwarded to the backend; add HTTP headers before a response is sent to the consumer app; insert JSON or XML content into a response; generate complete request or response messages (for example a custom request for a ServiceCallout policy); add debugging headers.

The policy executes actions in the order in which they appear in the policy configuration. For example, to remove all headers and then set a specific header, put `<Remove>` before `<Set>`.

This overview page covers the full syntax, the default policy, the common attributes and the child element summary. The child elements are detailed in the sibling pages listed under Related.

## Signature / Usage

### Syntax

The source syntax block is a `text` fence because it contains `...` elisions and `--- or ---` separators.

Adapted (not in the official docs): the mismatched closing tags in the `<GoogleIDToken>` / `<Audience>` and `<Version>` lines are corrected (see Notes).

```text
<AssignMessage
    continueOnError="[false|true]"
    enabled="[true|false]"
    name="POLICY_NAME" >
  <!-- All AssignMessage child elements are optional -->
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

  <AssignTo createNew="[true|false]" transport="http"
    type="[request|response]">DESTINATION_VARIABLE_NAME</AssignTo>

  <AssignVariable>
    <Name>VARIABLE_NAME</Name>
    <PropertySetRef>SOURCE_VARIABLE</PropertySetRef>
    <Ref>SOURCE_VARIABLE</Ref>
    <ResourceURL>RESOURCE_URL_OR_TEMPLATE</ResourceURL>
    <Template>MESSAGE_TEMPLATE</Template>
    or
    <Template ref='TEMPLATE_VARIABLE'></Template>
    <Value>VARIABLE_VALUE</Value>
  </AssignVariable>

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

  <DisplayName>POLICY_DISPLAY_NAME</DisplayName>

  <IgnoreUnresolvedVariables>[true|false]</IgnoreUnresolvedVariables>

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

  <Set>
    <Authentication>
      <HeaderName>HEADER_NAME</HeaderName>
      <!-- Use either GoogleAccessToken or GoogleIDToken  -->
      <GoogleAccessToken>
        <Scopes>
          <Scope>SCOPE</Scope>
          ...
        </Scopes>
      </GoogleAccessToken>

    --- or ---
      <GoogleIDToken>
        <Audience ref='FLOW_VARIABLE_NAME'>TARGET_URL</Audience>
      </GoogleIDToken>
    </Authentication>
    <FormParams>
      <FormParam name="FORMPARAM_NAME">FORMPARAM_VALUE</FormParam>
      ...
    </FormParams>
    <Headers>
      <Header name="HEADER_NAME">HEADER_VALUE</Header>
      ...
    </Headers>
    <Path>PATH</Path>
    <Payload contentType="CONTENT_TYPE" variablePrefix="PREFIX"
        variableSuffix="SUFFIX">NEW_PAYLOAD</Payload>
    <QueryParams>
      <QueryParam name="QUERYPARAM_NAME">QUERYPARAM_VALUE</QueryParam>
      ...
    </QueryParams>
    <StatusCode>HTTP_STATUS_CODE or {variable}</StatusCode>
    <Verb>[GET|POST|PUT|PATCH|DELETE|{variable}]</Verb>
    <Version>[1.0|1.1|{variable}]</Version>
  </Set>

</AssignMessage>
```

### Default policy

The default settings when you add an AssignMessage policy to your flow in the Apigee UI. You will probably never want all of the configuration elements shown here: keep the operations you need and remove the rest (for example, for a copy use `<Copy>` and remove `<Add>`, `<Remove>` and the other child elements).

```xml
<AssignMessage continueOnError="false" enabled="true" name="assign-message-default">
  <DisplayName>Assign Message-1</DisplayName>
  <Properties/>
  <Copy source="request">
    <Headers/>
    <QueryParams/>
    <FormParams/>
    <Payload/>
    <Verb/>
    <StatusCode/>
    <Path/>
  </Copy>
  <Remove>
    <Headers>
      <Header name="h1"/>
    </Headers>
    <QueryParams>
      <QueryParam name="q1"/>
    </QueryParams>
    <FormParams>
      <FormParam name="f1"/>
    </FormParams>
    <Payload/>
  </Remove>
  <Add>
    <Headers/>
    <QueryParams/>
    <FormParams/>
  </Add>
  <Set>
    <Headers/>
    <QueryParams/>
    <FormParams/>
    <!-- <Verb>GET</Verb> -->
    <Path/>
  </Set>
  <AssignVariable>
    <Name>name</Name>
    <Value/>
    <Ref/>
  </AssignVariable>
  <IgnoreUnresolvedVariables>true</IgnoreUnresolvedVariables>
  <AssignTo createNew="false" transport="http" type="request"/>
</AssignMessage>
```

### Add a header to the request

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

### Set dynamic content in a response payload

Wrap a flow variable in curly braces (`{prefix.name}`) to embed it in an XML payload.

```xml
<AssignMessage name="AM-set-dynamic-content">
  <AssignTo>response</AssignTo>
  <Set>
    <Payload contentType="text/xml">
      <User-agent>{request.header.user-agent}</User-agent>
    </Payload>
  </Set>
  <IgnoreUnresolvedVariables>false</IgnoreUnresolvedVariables>
</AssignMessage>
```

### Store values, then remove headers, form parameters and payload

Values stripped with `<Remove>` cannot be accessed after the policy flow completes unless they are first stored in variables with `<AssignVariable>`.

```xml
<AssignMessage async="false" continueOnError="false" enabled="true" name="AM-StoreAndRemove">
  <DisplayName>AM-StoreAndRemove</DisplayName>
  <AssignVariable>
    <Name>var_grant_type</Name>
    <Ref>request.formparam.grant_type</Ref>
  </AssignVariable>
  <Remove>
    <Headers/>
    <FormParams/>
    <Payload/>
  </Remove>
  <Set>
    <Headers>
      <Header name="Content-Type">application/x-www-form-urlencoded</Header>
      <Header name="Accept">application/json</Header>
      <Header name="Grant-Type">{var_grant_type}</Header>
    </Headers>
  </Set>
  <IgnoreUnresolvedVariables>false</IgnoreUnresolvedVariables>
  <AssignTo createNew="false" transport="http" type="request"/>
</AssignMessage>
```

## Options / Props

### Attributes common to all policies (on `<AssignMessage>`)

| Attribute | Default | Required? | Description |
|---|---|---|---|
| `name` | N/A | Required | Internal name of the policy. Can contain letters, numbers, spaces, hyphens, underscores, and periods; cannot exceed 255 characters. Use `<DisplayName>` to label the policy in the proxy editor with a different name. |
| `continueOnError` | false | Optional | `false` returns an error when a policy fails (expected for most policies). `true` continues flow execution even after the policy fails. |
| `enabled` | true | Optional | `true` enforces the policy; `false` turns it off (it is not enforced even if still attached to a flow). |
| `async` | false | Deprecated | This attribute is deprecated. |

### Child elements of `<AssignMessage>`

All child elements are optional. `<AssignMessage>` is required, type Complex object, with no parent element.

| Child element | Group | Description |
|---|---|---|
| `<Add>` | Common operation | Adds headers or parameters that do not exist in the message specified by `<AssignTo>`. `<Set>` also provides this; to overwrite existing ones use `<Set>`. |
| `<Copy>` | Common operation | Copies information from the message in the `source` attribute to the message specified by `<AssignTo>`. |
| `<Remove>` | Common operation | Deletes the specified elements from the message specified by `<AssignTo>`. |
| `<Set>` | Common operation | Replaces values of existing properties on the request or response (overwrites headers or parameters that already exist, adds new if they do not). |
| `<AssignTo>` | Other | Specifies which message the policy operates on: the standard request or response, or a new custom message. |
| `<AssignVariable>` | Other | Assigns a value to a flow variable; creates the variable if it does not exist. |
| `<IgnoreUnresolvedVariables>` | Other | Determines whether processing stops when an unresolved variable is encountered. |
| `<LLMResponse>` | Other | Shapes an Apigee-generated response into the LLM provider's native format; only on proxies with `<ProxyOperationMode>LLM</ProxyOperationMode>` (Apigee runtime `1-18-0-apigee-11` or later). Children: `<Message>` (required), `<StatusCode>`, `<FinishReason>`, `<Reason>`. Example: [create-llm-proxy.md](../apigee-policies-ai-llm/create-llm-proxy.md). |
| `<DisplayName>` | Other | Natural-language label for the policy in the proxy editor. |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/assign-message-policy (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- `<LLMResponse>` runtime version: from the release notes of December 3, 2026 ("LLM API proxies", announced for Apigee X; https://docs.cloud.google.com/apigee/docs/release-notes, retrieved 2026-12-23).
- Corrected from the official docs: the source syntax block writes `<Audience ref='FLOW_VARIABLE_NAME>TARGET_URL</Scope>`, closes `<GoogleIDToken>` with `</GoogleAccessToken>`, and writes `<Version>[1.0|1.1|{variable}]</Verb>`. The block uses `<Audience ref='FLOW_VARIABLE_NAME'>TARGET_URL</Audience>`, `</GoogleIDToken>` and `</Version>`; the source's `<Authentication>` section also writes the reference form as `<Audience ref='FLOW_VARIABLE_NAME'/>`.
- The default policy template in the UI contains stubs for all operations (`<Properties/>`, `<Copy>`, `<Remove>`, `<Add>`, `<Set>`, `<AssignVariable>`, `<IgnoreUnresolvedVariables>`, `<AssignTo>`).
- `<Remove>`d form parameters, headers and query parameters cannot be read after the policy flow completes unless their values were stored in variables (see the store-and-remove example).
- The source also shows the AssignMessage examples for set / get variables and the ServiceCallout response header; they are covered in `assign-message-assign-variable.md` and `assign-message-assignto-custom-messages.md`. More examples are linked on GitHub (ApigeeSamples AssignMessage gist) and the policy `.xsd` schemas are in the `apigee/api-platform-samples` repository.
- Related policies in other skills' scope: ServiceCallout, VerifyAPIKey and LookupCache are separate policy references in `gcp-apigee`.

## Related

- [assign-message-add-copy-remove.md](./assign-message-add-copy-remove.md)
- [assign-message-set.md](./assign-message-set.md)
- [assign-message-assign-variable.md](./assign-message-assign-variable.md)
- [assign-message-assignto-custom-messages.md](./assign-message-assignto-custom-messages.md)
- [assign-message-errors.md](./assign-message-errors.md)
