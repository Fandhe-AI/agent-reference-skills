---
source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/javascript-policy
---

# JavaScript policy

The JavaScript policy runs custom JavaScript in the context of the API proxy flow, using the Apigee JavaScript object model (`context`, flow variables, fault handling, request / response access, target URL rewriting, basic cryptographic functions). Code comes from a source file (`<ResourceURL>`, stored under `apiproxy/resources/jsc` or at environment / organization level) or inline in `<Source>`. Files must have a `.js` extension; Apigee supports the Rhino JavaScript engine 1.7.13. Extensible policy: use might have cost or utilization implications depending on your Apigee license. Applies to Apigee and Apigee hybrid (Apigee Edge is documented separately).

## Signature / Usage

### Rewrite the target URL

Adapted (not in the official docs): the user name is passed through `encodeURIComponent`, and the `user` query parameter is left out when the form parameter is missing.

```javascript
if (context.flow=="PROXY_REQ_FLOW") {
     var username = context.getVariable("request.formparam.user");
     context.setVariable("info.username", username);
}


if (context.flow=="TARGET_REQ_FLOW") {
     context.setVariable("request.verb", "GET");
     var name = context.getVariable("info.username");
     var url = "http://mocktarget.apigee.net/"
     context.setVariable("target.url", name ? url + "?user=" + encodeURIComponent(name) : url);
}
```

The `target.url` flow variable is read/write in the Target Request flow; setting it rewrites the backend URL given when the proxy was created. The policy that runs this file:

```xml
<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Javascript async="false" continueOnError="false" enabled="true" timeLimit="200" name="target-rewrite">
    <DisplayName>target-rewrite</DisplayName>
    <Properties/>
    <ResourceURL>jsc://js-example.js</ResourceURL>
</Javascript>
```

Attach the policy to the request side of both the Proxy Endpoint PreFlow and the Target Endpoint PreFlow: the `PROXY_REQ_FLOW` branch runs in the ProxyEndpoint request flow and saves the form parameter in `info.username`, and the `TARGET_REQ_FLOW` branch reads it and rewrites `target.url`. If the code needs includes, use `<IncludeURL>` elements.

### Retrieve a property value from JavaScript

```xml
<Javascript async="false" continueOnError="false" enabled="true" timeLimit="200" name="JavascriptURLRewrite">
    <DisplayName>JavascriptURLRewrite</DisplayName>
    <Properties>
        <Property name="source">response.status.code</Property>
    </Properties>
    <ResourceURL>jsc://JavascriptURLRewrite.js</ResourceURL>
</Javascript>
```

```javascript
var responseCode = properties.source; // Returns "response.status.code"
var value = context.getVariable(responseCode); // Get the value of response.status.code
context.setVariable("response.header.x-target-response-code", value);
```

### Inline source

```xml
<Javascript name='JS-ParseJsonHeaderFullString' timeLimit='200' >
  <Properties>
    <Property name='inboundHeaderName'>specialheader</Property>
    <Property name='outboundVariableName'>json_stringified</Property>
  </Properties>
  <Source>
var varname = 'request.header.' + properties.inboundHeaderName + '.values.string';
var h = context.getVariable(varname);
if (h) {
  h = JSON.parse(h);
  h.augmented = (new Date()).valueOf();
  var v = JSON.stringify(h, null, 2) + '\n';
  // further indent
  var r = new RegExp('^(\S*)','mg');
  v= v.replace(r,'    $1');
  context.setVariable(properties.outboundVariableName, v);
}
  </Source>
</Javascript>
```

### Element reference

```xml
<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Javascript async="false"
        continueOnError="false" enabled="true" timeLimit="200"
        name="JavaScript-1">
    <DisplayName>JavaScript 1</DisplayName>
    <Properties>
        <Property name="propName">propertyValue</Property>
    </Properties>
    <SSLInfo>
        <Enabled>trueFalse</Enabled>
        <ClientAuthEnabled>trueFalse</ClientAuthEnabled>
        <KeyStore>ref://keystoreRef</KeyStore>
        <KeyAlias>keyAlias</KeyAlias>
        <TrustStore>ref://truststoreRef</TrustStore>
    </SSLInfo>
    <IncludeURL>jsc://a-javascript-library-file</IncludeURL>
    <ResourceURL>jsc://my-javascript-source-file</ResourceURL>
    <Source>insert_js_code_here</Source>
</Javascript>
```

### Set a flow variable from code

```javascript
context.setVariable("response.header.X-Apigee-Target", context.getVariable("target.name"))
```

### Example fault rule

```xml
<FaultRule name="JavaScript Policy Faults">
    <Step>
        <Name>AM-CustomErrorResponse</Name>
        <Condition>(fault.name Matches "ScriptExecutionFailed") </Condition>
    </Step>
    <Condition>(javascript.JavaScript-1.failed = true) </Condition>
</FaultRule>
```

### Example error response

```text
{
  "fault": {
    "faultstring": "Execution of SetResponse failed with error: Javascript runtime error: "ReferenceError: "status" is not defined. (setresponse.js:6)\"",
    "detail": {
      "errorcode": "steps.javascript.ScriptExecutionFailed"
    }
  }
}
```

## Options / Props

### \<Javascript\> attributes

| Attribute | Description | Default | Presence |
|---|---|---|---|
| `languageVersion` | Version of the JavaScript language: `VERSION_DEFAULT`, `VERSION_1_0`, `VERSION_1_1`, `VERSION_1_2`, `VERSION_1_3`, `VERSION_1_4`, `VERSION_1_5`, `VERSION_1_6`, `VERSION_1_7`, `VERSION_1_8`, `VERSION_ES6`. | VERSION_DEFAULT | Optional |
| `timeLimit` | Maximum script execution time in milliseconds. If a 200 ms limit is exceeded the policy throws `Javascript.policy_name failed with error: Javascript runtime exceeded limit of 200ms`. For free trial accounts, execution time is limited to 200 ms. | N/A | Required |
| `name` | Internal name of the policy. Letters, numbers, spaces, hyphens, underscores and periods; cannot exceed 255 characters. | N/A | Required |
| `continueOnError` | `false` returns an error when the policy fails; `true` continues the flow. | false | Optional |
| `enabled` | `true` enforces the policy; `false` turns it off. | true | Optional |
| `async` | This attribute is deprecated. | false | Deprecated |

### Elements

| Element | Description | Default | Presence | Type |
|---|---|---|---|---|
| `<DisplayName>` | Label in the proxy editor; defaults to the `name` attribute. | name | Optional | String |
| `<IncludeURL>` | JavaScript library file loaded as a dependency of the main file; evaluated in listed order; repeat for more. Format `jsc://my-javascript-dependency.js`. | None | Optional | String |
| `<Property>` (inside `<Properties>`; attribute `name` required) | Property accessible from code at runtime through the `properties` object; the element value is the literal value received. | None | Optional | String |
| `<ResourceURL>` | Main JavaScript file, for example `jsc://my-javascript.js`; stored at proxy scope (`/apiproxy/resources/jsc`), environment or organization. | None | Either `<ResourceURL>` or `<Source>` is required; if both are present `<ResourceURL>` is ignored | String |
| `<Source>` | JavaScript inserted directly in the policy XML. | None | Either `<ResourceURL>` or `<Source>` is required; if both are present `<ResourceURL>` is ignored | String |
| `<SSLInfo>` | TLS properties for all HTTP client instances created by the policy; configured like a TargetEndpoint/TargetServer. | None | Optional | String |

### Flow variables

This policy does not populate any variables by default; use `context.getVariable` / `context.setVariable`.

### Runtime errors

| Fault code | HTTP status | Cause |
|---|---|---|
| `steps.javascript.ScriptExecutionFailed` | `500` | Many types of errors, commonly RangeError, ReferenceError, SyntaxError, TypeError, URIError. |
| `steps.javascript.ScriptExecutionFailedLineNumber` | `500` | An error occurred in the JavaScript code; see the fault string. |
| `steps.javascript.ScriptSecurityError` | `500` | A security error occurred when the JavaScript executed; see the fault string. |

### Deployment errors

| Error name | Cause |
|---|---|
| `InvalidResourceUrlFormat` | The format of the URL in `<ResourceURL>` or `<IncludeURL>` is invalid. |
| `InvalidResourceUrlReference` | `<ResourceURL>` or `<IncludeURL>` refers to a JavaScript file that does not exist; the file must exist at proxy, environment or organization level. |
| `WrongResourceType` | `<ResourceURL>` or `<IncludeURL>` refers to a resource type other than **jsc**. |
| `NoResourceURLOrSource` | `<ResourceURL>` is not declared or has no resource URL; or `<IncludeURL>` is declared without a resource URL. |

### Fault variables

| Variable | Description | Example |
|---|---|---|
| `fault.name="fault_name"` | Last part of the fault code from the runtime errors table. | `fault.name Matches "ScriptExecutionFailed"` |
| `javascript.policy_name.failed` | `policy_name` is the policy that threw the fault. | `javascript.JavaScript-1.failed = true` |

## Notes

- Applies to Apigee and Apigee hybrid.
- Apigee does not recommend this policy for logging (use the MessageLogging policy), for replacing Apigee policies, or for system calls: the security model does not permit them (file system, current user information, process lists, CPU / memory); some calls might work but are unsupported and subject to active disablement.
- For files at proxy or environment level, upload with `cURL` using the `-F` option or as a file attachment (`Content-Type` is `multipart/form-data`).
- Within the policy, reading `request.content.asJSON` in read-only mode converts large integers to exponential notation in the message body and overwrites the message with the converted values.
- Debug: use `print()`; output appears in the Debug tool under the policy's Properties tab as `stepExecution-stdout`.
- Deprecated: `async` - "This attribute is deprecated."
- The "Rewrite the target URL" source sample targets `http://mocktarget.apigee.net/` over plain HTTP, and the source's test call uses `http://myorg-test.apigee.net/js-example` with a form-post `curl`; that `curl` block is left out here. The source also shows the Console steps, which add the policy to the Proxy Endpoint PreFlow and then to the request side of the Target Endpoint PreFlow.
- Adapted from the official docs: the source sets `target.url` to `url + "?user=" + name`, so a form value containing `&`, `#` or `=` changes the query string of the target URL, and a missing form parameter produces `?user=null`. The sample encodes the value with `encodeURIComponent` and omits the parameter when the value is missing.
- For error handling, trap the `errorcode` part of the error response, not the `faultstring`. The error response example is kept as a `text` block because its `faultstring` contains unescaped quotes.
- Community posts linked from the source do not necessarily represent best practices recommended by Apigee.
- Source inconsistency: the `NoResourceURLOrSource` deployment error row says "`<ResourceURL>` element is a mandatory element.", while the `<ResourceURL>` element reference says "Either `<ResourceURL>` or `<Source>` is required. If both `<ResourceURL>` and `<Source>` are present, the policy ignores `<ResourceURL>`."
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/javascript-policy (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [java-callout-policy.md](./java-callout-policy.md)
- [python-script-policy.md](./python-script-policy.md)
- [service-callout-policy.md](./service-callout-policy.md)
