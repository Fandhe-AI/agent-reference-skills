---
source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/extract-variables-policy
---

# ExtractVariables policy

The ExtractVariables policy extracts content from a request, a response or any message variable and sets flow variables to it. It can read headers, URI paths, JSON/XML payloads, form parameters and query parameters by applying a text pattern (or JSONPath / XPath) to the content. This page applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately). It is an *Extensible policy*: use might have cost or utilization implications, depending on your Apigee license.

## Signature / Usage

### Extract from the URI path

```xml
<ExtractVariables name="ExtractVariables-1">
   <DisplayName>Extract a portion of the url path</DisplayName>
   <Source>request</Source>
   <URIPath>
      <Pattern ignoreCase="true">/accounts/{id}</Pattern>
   </URIPath>
   <VariablePrefix>urirequest</VariablePrefix>
   <IgnoreUnresolvedVariables>true</IgnoreUnresolvedVariables>
</ExtractVariables>
```

With the proxy basepath `/svc1` and the request `GET http://example.com/svc1/accounts/12797282`, the variable `urirequest.id` is set to `12797282`. The variable name is `<VariablePrefix>`, a dot, and the name in curly braces in `<Pattern>`; without `<VariablePrefix>` it is just the name in braces.

### Extract from a query parameter

```xml
<ExtractVariables name="ExtractVariables-2">
   <DisplayName>Extract a value from a query parameter</DisplayName>
   <Source>request</Source>
   <QueryParam name="code">
      <Pattern ignoreCase="true">DBN{dbncode}</Pattern>
   </QueryParam>
   <VariablePrefix>queryinfo</VariablePrefix>
   <IgnoreUnresolvedVariables>true</IgnoreUnresolvedVariables>
</ExtractVariables>
```

For `GET http://example.com/accounts/12797282?code=DBN88271` the variable `queryinfo.dbncode` is set to `88271`.

### Extract from a header

```xml
<ExtractVariables name='ExtractVariable-OauthToken'>
  <Source>request</Source>
  <Header name="Authorization">
    <Pattern ignoreCase="false">Bearer {oauthtoken}</Pattern>
  </Header>
  <VariablePrefix>clientrequest</VariablePrefix>
  <IgnoreUnresolvedVariables>true</IgnoreUnresolvedVariables>
</ExtractVariables>
```

For `Authorization: Bearer TU08xptfFfeM7aS0xHqlxTgEAdAM.` the variable `clientrequest.oauthtoken` is set to `TU08xptfFfeM7aS0xHqlxTgEAdAM`.

### Extract from a JSON payload

```xml
<ExtractVariables name="ExtractVariables-3">
  <Source>response</Source>
  <JSONPayload>
    <Variable name="latitude" type="float">
      <JSONPath>$.results[0].geometry.location.lat</JSONPath>
    </Variable>
    <Variable name="longitude" type="float">
      <JSONPath>$.results[0].geometry.location.lng</JSONPath>
    </Variable>
  </JSONPayload>
  <VariablePrefix>geocoderesponse</VariablePrefix>
</ExtractVariables>
```

Applied to this response payload, `geocoderesponse.latitude` is `37.42291810` and `geocoderesponse.longitude` is `-122.08542120`. The suffix comes from the `name` attribute of `<Variable>`.

### Extract from an XML payload

```xml
<ExtractVariables name="ExtractVariables-4">
   <Source>response</Source>
   <XMLPayload>
      <Namespaces>
         <Namespace prefix="dir">urn:43BFF88D-D204-4427-B6BA-140AF393142F</Namespace>
      </Namespaces>
      <Variable name="travelmode" type="string">
         <XPath>/dir:Directions/dir:route/dir:leg/dir:step/@mode</XPath>
      </Variable>
      <Variable name="duration" type="string">
         <XPath>/dir:Directions/dir:route/dir:leg/dir:step/dir:duration/dir:value</XPath>
      </Variable>
      <Variable name="timeunit" type="string">
         <XPath>/dir:Directions/dir:route/dir:leg/dir:step/dir:duration/dir:text</XPath>
      </Variable>
   </XMLPayload>
   <VariablePrefix>directionsresponse</VariablePrefix>
</ExtractVariables>
```

For the source's example Directions response, this sets `directionsresponse.travelmode` to `DRIVING`, `directionsresponse.duration` to `19` and `directionsresponse.timeunit` to `minutes`. Variable extraction from XML (including SOAP) works only when `Content-Type` is set in the message header (or SOAP header), for example `application/xml`.

### Matching rules (URI path, query parameters, headers, form parameters, variables)

- The `<Pattern>` element holds the template; `{name}` marks the extracted part. All patterns are tested.
- If none match, the policy does nothing and the variable is not created.
- If more than one pattern matches, the pattern with the longest path segments is used; if two matches have the same longest path segments, the pattern specified first is used.
- In `<URIPath>`, `*` matches any one path segment and `**` matches multiple segments. In query parameters, headers and form parameters, `*` matches any number of characters (for example `*;charset={encoding}` matches `text/xml;charset=UTF-16`).
- Escape a literal special character such as `{` with `%`.
- The policy runs from the first extraction to the last; if several write the same variable, the last write wins.
- Variables set by the policy have global scope: available to any later policy or code in PreFlow, PostFlow, PostClientFlow (response only, using the MessageLogging policy) and error flows.

```xml
<ExtractVariables name="ExtractVariables-1">
  <Source>request</Source>
  <URIPath>
    <Pattern ignoreCase="true">/a/{pathSeg}</Pattern>
    <Pattern ignoreCase="true">/a/b/{pathSeg}</Pattern>
    <Pattern ignoreCase="true">/a/b/c/{pathSeg}</Pattern>
  </URIPath>
  <VariablePrefix>urirequest</VariablePrefix>
  <IgnoreUnresolvedVariables>true</IgnoreUnresolvedVariables>
</ExtractVariables>
```

With basepath `/basepath/v1`, the request `http://myCo.com/basepath/v1/a/b` matches the first pattern (`urirequest.pathSeg` = `b`); `http://myCo.com/basepath/v1/a/b/c/d` matches the third (`urirequest.pathSeg` = `d`).

### Element reference

```xml
<ExtractVariables async="false" continueOnError="false" enabled="true" name="Extract-Variables-1">
   <DisplayName> 1</DisplayName>
   <Source clearPayload="true|false">request</Source>
   <VariablePrefix>myprefix</VariablePrefix>
   <IgnoreUnresolvedVariables>true|false</IgnoreUnresolvedVariables>
   <URIPath>
      <Pattern ignoreCase="false">/accounts/{id}</Pattern>
   </URIPath>
   <QueryParam name="code">
      <Pattern ignoreCase="true">DBN{dbncode}</Pattern>
   </QueryParam>
   <Header name="Authorization">
      <Pattern ignoreCase="false">Bearer {oauthtoken}</Pattern>
   </Header>
   <FormParam name="greeting">
      <Pattern>hello {user}</Pattern>
   </FormParam>
   <Variable name="request.content">
       <Pattern>hello {user}</Pattern>
   </Variable>
   <JSONPayload>
      <Variable name="name">
         <JSONPath>{example}</JSONPath>
      </Variable>
   </JSONPayload>
   <XMLPayload stopPayloadProcessing="false">
      <Namespaces/>
      <Variable name="name" type="boolean">
         <XPath>/test/example</XPath>
      </Variable>
   </XMLPayload>
</ExtractVariables>
```

### Fault rule and error response

Adapted (not in the official docs): the outer condition names `ExtractVariables-2`, a policy on this page whose `<Source>` is `request`, instead of `EM-ParseJsonResponse`.

```xml
<FaultRule name="Extract Variable Faults">
    <Step>
        <Name>AM-CustomErrorMessage</Name>
        <Condition>(fault.name = "SourceMessageNotAvailable") </Condition>
    </Step>
    <Condition>(extractvariables.ExtractVariables-2.failed = true) </Condition>
</FaultRule>
```

```json
{
   "fault":{
      "detail":{
         "errorcode":"steps.extractvariables.SourceMessageNotAvailable"
      },
      "faultstring":"request message is not available for ExtractVariable: EV-ParseJsonResponse"
   }
}
```

## Options / Props

### `<ExtractVariables>` attributes

| Attribute | Description | Default | Presence |
|---|---|---|---|
| `name` | Internal name of the policy; letters, numbers, spaces, hyphens, underscores and periods, at most 255 characters. Use `<DisplayName>` for a natural-language label in the management UI. | N/A | Required |
| `continueOnError` | `false` returns an error when the policy fails; `true` continues flow execution after a failure. | false | Optional |
| `enabled` | `true` enforces the policy; `false` turns it off even if still attached to a flow. | true | Optional |
| `async` | This attribute is deprecated. | false | Deprecated |

### Elements

| Element | Default | Presence | Type | Description |
|---|---|---|---|---|
| `<DisplayName>` | The policy `name` | Optional | String | Label for the policy in the management UI proxy editor. |
| `<Source>` | message | Optional | String | Variable to parse. `message` is the request in a request flow and the response in a response flow. Any variable can be the source (for example an AccessEntity entity, ServiceCallout data, an XML or JSON object). If it cannot be resolved or resolves to a non-message type, the policy fails to respond. |
| `<VariablePrefix>` | N/A | Optional | String | Joined with a dot to the name in `{braces}`: with `myprefix` and name `user`, the variable is `myprefix.user`. |
| `<IgnoreUnresolvedVariables>` | False | Optional | Boolean | `true` treats any unresolvable variable as an empty string (null); `false` throws an error. |
| `<URIPath>` | N/A | Optional (at least one of `<URIPath>`, `<QueryParam>`, `<Header>`, `<FormParam>`, `<JSONPayload>`, `<XMLPayload>` is required) | N/A | Extracts from the `proxy.pathsuffix` (without the basepath) of a `request` source. Does nothing if the source is a `response`. Several `<Pattern>` elements allowed. |
| `<QueryParam>` | N/A | Optional (see `<URIPath>`) | N/A | Extracts from a query parameter of a `request` source; does nothing for a `response`. |
| `<Header>` | N/A | Optional (see `<URIPath>`) | N/A | Extracts from an HTTP header of a request or response. Headers with the same name are stored in an array: `name="myHeader.2"` addresses the second, `name="myHeader.values"` all of them. |
| `<FormParam>` | N/A | Optional (see `<URIPath>`) | N/A | Extracts from a form parameter; only when `Content-Type` is `application/x-www-form-urlencoded`. |
| `<Variable>` | N/A | Optional (see `<URIPath>`) | N/A | Extracts from a named variable using `<Pattern>`; several values per pattern are possible (`hello {firstName} {lastName}`). |
| `<JSONPayload>` | N/A | Optional (see `<URIPath>`) | N/A | JSON extraction; only when `Content-Type` is `application/json`. Contains one or more `<Variable>` (required) with `<JSONPath>` (required, supports message templating). |
| `<XMLPayload>` | N/A | Optional (see `<URIPath>`) | N/A | XML extraction; only when `Content-Type` is `text/xml`, `application/xml` or `application/*+xml`. |
| `<XMLPayload>/<Namespaces>` | N/A | Optional | String | Declares namespaces used in XPath expressions; may be omitted if no namespaces are used. |
| `<XMLPayload>/<Variable>/<XPath>` | N/A | Required | String | XPath 1.0 only; does not support message templating. `parent`, `ancestor`, `following` and `preceding` are not supported (use explicit node names or indexing, for example `/Attributes/Attribute[4]/Value`). |

### Element attributes

| Element | Attribute | Description | Default | Presence | Type |
|---|---|---|---|---|---|
| `<Source>` | `clearPayload` | `true` clears the payload in `<Source>` after extraction and frees its memory; use only if the message is not needed afterwards. | false | Optional | Boolean |
| `<Pattern>` (under `<URIPath>`) | `ignoreCase` | Ignore case when matching. | false | Optional | Boolean |
| `<QueryParam>` | `name` | Query parameter name; use indexes for repeated names. | N/A | Required | String |
| `<Header>` | `name` | Header name; use indexes for repeated names, `.values` for all. | N/A | Required | String |
| `<FormParam>` | `name` | Form parameter name. | N/A | Required | String |
| `<Variable>` | `name` | Name of the variable to extract from. | N/A | Required | String |
| `<JSONPayload>/<Variable>` | `name` | Name of the variable that receives the value. | name | Required | String |
| `<JSONPayload>/<Variable>` | `type` | Data type: string, boolean, integer, long, float, double, nodeset (returns JSON fragment). | N/A | Optional | String |
| `<XMLPayload>` | `stopPayloadProcessing` | `true` stops XPath evaluation after one variable is populated. | false | Optional | Boolean |
| `<XMLPayload>/<Namespaces>/<Namespace>` | `prefix` | The namespace prefix. | N/A | Required | String |
| `<XMLPayload>/<Variable>` | `name` | Name of the variable that receives the value. | name | Required | String |
| `<XMLPayload>/<Variable>` | `type` | Data type: string, boolean, integer, long, float, double, nodeset (returns an XML fragment). | Boolean | Optional | String |

### Runtime errors

| Fault code | HTTP status | Cause |
|---|---|---|
| `steps.extractvariables.ExecutionFailed` | `500` | The input payload (JSON, XML) is empty, or the input passed to the policy is invalid or malformed. |
| `steps.extractvariables.ImmutableVariable` | `500` | A variable used in the policy is immutable; the policy was unable to set it. |
| `steps.extractvariables.InvalidJSONPath` | `500` | An invalid JSON path is used in `JSONPath`, for example the payload has no object `Name` but the policy specifies `Name`. |
| `steps.extractvariables.JsonPathParsingFailure` | `500` | The policy cannot parse a JSON path and extract data from the flow variable in `Source`, typically because that variable does not exist in the current flow. |
| `steps.extractvariables.SetVariableFailed` | `500` | The policy could not set the value of a variable, generally when assigning values to multiple variables whose names start with the same words in a nested dot-separated format. |
| `steps.extractvariables.SourceMessageNotAvailable` | `500` | The message variable in `Source` is out of scope in the current flow or cannot be resolved (not defined). |
| `steps.extractvariables.UnableToCast` | `500` | The policy could not cast the extracted value to the variable, typically when a value of one data type is set into a variable of another. |

### Deployment errors

| Error name | Cause |
|---|---|
| `NothingToExtract` | The policy has none of `URIPath`, `QueryParam`, `Header`, `FormParam`, `XMLPayload`, `JSONPayload`. |
| `NONEmptyPrefixMappedToEmptyURI` | A prefix is defined in `Namespace` under `XMLPayload` but no URI. |
| `DuplicatePrefix` | The same prefix is defined more than once in `Namespace` under `XMLPayload`. |
| `NoXPathsToEvaluate` | No `XPath` element within `XMLPayload`; an `XPath` child is required to extract from an XML payload. |
| `EmptyXPathExpression` | An empty `XPath` expression within `XMLPayload`. |
| `NoJSONPathsToEvaluate` | No `JSONPath` element within `JSONPayload`. |
| `EmptyJSONPathExpression` | Source text: "If the policy has an empty `XPath` expression within the `XMLPayload` element, then the deployment of the API proxy fails." |
| `MissingName` | The `name` attribute is missing from `QueryParam`, `Header`, `FormParam` or `Variable`, where it is required. |
| `PatternWithoutVariable` | No variable is specified within `Pattern`; it requires the name of the variable that stores the extracted data. |
| `CannotBeConvertedToNodeset` | An `XPath` expression whose `Variable` type is `nodeset` cannot be converted to a nodeset. |
| `JSONPathCompilationFailed` | The policy could not compile a specified JSON Path. |
| `InstantiationFailed` | The policy could not be instantiated. |
| `XPathCompilationFailed` | The prefix or value used in `XPath` is not part of the declared namespaces. |
| `InvalidPattern` | A `Pattern` definition is invalid in `URIPath`, `QueryParam`, `Header`, `FormParam`, `XMLPayload` or `JSONPayload`; a pattern without a variable is invalid. |

### Fault variables

| Variable | Description | Example |
|---|---|---|
| `fault.name="fault_name"` | `fault_name` is the name of the fault as listed in the runtime errors table: the last part of the fault code. | `fault.name = "SourceMessageNotAvailable"` |
| `extractvariables.policy_name.failed` | `policy_name` is the user-specified name of the policy that threw the fault. | `extractvariables.EV-ParseJsonResponse.failed = true` |

## Notes

- Applies to Apigee and Apigee hybrid. Extensible policy: cost or utilization implications depending on your Apigee license (see the policy types on the policy reference overview).
- Apigee sets numerous variables automatically; see the flow variables reference (https://docs.cloud.google.com/apigee/docs/api-platform/reference/variables-reference). Service Callouts have their own request / response variables, so ExtractVariables is not needed for them.
- If a pattern does not match, the variable is not created and a policy that references it can fail; set `<IgnoreUnresolvedVariables>` to `true` in the referencing policy to treat it as an empty string. In `<JSONPayload>` and `<XMLPayload>` all `<Variable>` elements are evaluated; one that does not evaluate to a valid field is not created.
- If the extracted variable does not show up in the Debug tool, try removing `<VariablePrefix>` (source tip).
- For error handling, trap the `errorcode` part of the error response; do not rely on `faultstring`, which could change.
- Corrected from the official docs: the fault rule's outer condition `extractvariables.EM-ParseJsonResponse.failed` names no policy on this page (the fault variable example and the error response use `EV-ParseJsonResponse`); it now uses `extractvariables.ExtractVariables-2.failed` for the query-parameter sample, whose `<Source>` is `request`, matching the error response below ("request message is not available"). Replace it with the name of the ExtractVariables policy you handle.
- Source inconsistency: the fault variable example and the error response use `EV-ParseJsonResponse`; the source text also writes `queryInfo.secondWeather` and `directionresponse.travelmode` with different spelling from the variables it defines. Deployment error `EmptyJSONPathExpression` is described in the source with `XPath` / `XMLPayload` wording. All copied as written.
- Policy schemas are in https://github.com/apigee/api-platform-samples/tree/master/schemas/policy.
- Omitted from the source: the companion AssignMessage policies that print the extracted variables, the sample JSON response payload, the multiple-query-parameter sample (`w` and `w.2`), the wildcard (`/a/*/{id}`, `/a/**/{id}`) and `%` escape snippets, the multi-variable URIPath variant, and the repeated per-element snippets (covered by the tables above). Complete policy XML for the AssignMessage policy is on https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/assign-message-policy.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/extract-variables-policy (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [json-xml-policy.md](./json-xml-policy.md)
- [raise-fault-policy.md](./raise-fault-policy.md)
