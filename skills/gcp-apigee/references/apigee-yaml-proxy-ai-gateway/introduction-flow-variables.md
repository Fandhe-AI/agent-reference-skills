---
source: https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/introduction-flow-variables
---

# Introduction to Flow Variables

Flow variables are objects you access from policies or utilities (such as the Debug tool) to maintain state associated with an API transaction processed by Apigee. Some are built in and populated automatically for every request; others are created by policies or by your own AssignMessage, JavaScript, or Java code. Applies to Apigee and Apigee hybrid (Apigee Edge is documented separately). The complete list is in the Flow variables reference (https://docs.cloud.google.com/apigee/docs/api-platform/reference/variables-reference).

## Signature / Usage

### In a policy

An AssignMessage policy takes the flow variable `client.ip` and puts it in the request header `My-Client-IP`. Added to the request flow it sets a header passed to the backend target. The policy below targets the request (`<AssignTo ... type="request">request</AssignTo>`); to send the header back to the client, attach a copy to the response flow with `<AssignTo createNew="false" transport="http" type="response">response</AssignTo>`. Reference variables in policies by enclosing them in curly braces.

```xml
<AssignMessage name="set-ip-in-header">
    <AssignTo createNew="false" transport="http" type="request">request</AssignTo>
    <Set>
        <Headers>
            <Header name="My-Client-IP">{client.ip}</Header>
        </Headers>
    </Set>
    <IgnoreUnresolvedVariables>true</IgnoreUnresolvedVariables>
</AssignMessage>
```

### In a conditional flow

If the request verb is POST, the VerifyAPIKey policy is executed. In conditions the curly braces are not necessary.

```xml
<PreFlow name="PreFlow">
    <Request>
        <Step>
            <Condition>request.verb equals "POST"</Condition>
            <Name>VerifyApiKey</Name>
        </Step>
    </Request>
</PreFlow>
```

### Copy request to response (scope example)

This policy must be placed on the TargetEndpoint response, because the scope of the `response` variable is target response.

```xml
<AssignMessage name="CopyRequestToResponse">
    <AssignTo type="response" createNew="false">response</AssignTo>
    <Copy source="request"/>
</AssignMessage>
```

### Extract variables from a response

The ExtractVariables policy creates the custom variables `geocoderesponse.latitude` and `geocoderesponse.longitude`.

```xml
<ExtractVariables name="ParseGeocodingResponse">
  <Source>response</Source>
  <VariablePrefix>geocoderesponse</VariablePrefix>
  <JSONPayload>
    <Variable name="latitude">
      <JSONPath>$.results[0].geometry.location.lat</JSONPath>
    </Variable>
    <Variable name="longitude">
      <JSONPath>$.results[0].geometry.location.lng</JSONPath>
    </Variable>
  </JSONPayload>
</ExtractVariables>
```

### In JavaScript

JavaScript run by the JavaScript policy uses the Apigee JavaScript object model and has access to all flow variables in scope. Set a response header from the flow variable `target.name`:

```javascript
context.setVariable("response.header.X-Apigee-Target", context.getVariable("target.name"));
```

Get the current year from a globally available system variable, and create a custom variable (available to all flow segments, like a global variable). Give the custom variable your own name and a defined value; `organization.name` is a read-only built-in variable:

```javascript
var year = context.getVariable('system.time.year');
```

Adapted (not in the official docs): `var org = context.setVariable('organization.name.myorg', value);` changed to set a custom variable `my.org.label` to the string `'myorg'`.

```javascript
context.setVariable('my.org.label', 'myorg');
```

## Options / Props

### Variable scopes

| Variable scope | Where these variables are populated |
|---|---|
| proxy request | The ProxyEndpoint request segment |
| target request | The TargetEndpoint request segment |
| target response | The TargetEndpoint response segment |
| proxy response | The ProxyEndpoint response segment |
| always available | As soon as the proxy receives a request; available through the entire proxy flow life cycle |

### Reserved prefixes

| Prefix |
|---|
| `request` |
| `response` |
| `system` |
| `target` |

### JavaScript objects with getter/setter methods

| Object | Corresponds to |
|---|---|
| `context` | Globally available variables, such as system variables |
| `proxyRequest`, `proxyResponse`, `targetRequest`, `targetResponse` | The segments of the proxy flow model |

## Notes

- Applies to Apigee and Apigee hybrid. The proxy flow has four main segments: ProxyEndpoint request, TargetEndpoint request, TargetEndpoint response, ProxyEndpoint response.
- Scope: after a variable is populated in its scope it stays available through the rest of the life cycle. Accessing a variable not yet in scope gives an error or a `NULL` value. Example: `client.ip` has proxy request scope; `target.url` has target request scope, so it is `NULL` in the ProxyEndpoint request segment, and setting it before it is in scope does nothing (no error, variable not set). Some policies can be configured to throw an error or return `NULL` for an undefined variable; see each policy reference.
- Naming: built-in variables use dot notation (`system.time.hour`, `request.content`); Google recommends dot notation for custom variables as well (`approval.code`, `approval.status`).
- Data types: each property has a type such as String, Long, Integer, Boolean, or Collection (listed in the Flow variables reference; policy-created variables are typed in each policy reference). Manually created variables assume the type given when created.
- Example policy-created variables: the Quota policy sets `ratelimit.my-quota-policy.used.count` (where `my-quota-policy` is the policy name); `system.time` is a built-in variable usable in conditions.
- The Flow variables reference indicates which variables are writable and which are read-only.
- Corrected from the official docs: the last JavaScript block was `var org = context.setVariable('organization.name.myorg', value);`, which names the variable under the read-only built-in `organization.name` (variables-reference.md) and uses `value`, which is not defined; it sets the custom variable `my.org.label` to `'myorg'`.
- Corrected from the official docs: the source says that on the response flow the header goes back to the client, while the example policy is fixed to `<AssignTo createNew="false" transport="http" type="request">request</AssignTo>`; the text names the `type="response"` form needed on the response flow.
- The source also shows a video (recorded with a previous UI version) and a second AssignMessage example using the header name `Client-IP`, plus a `<Step>` condition on `request.header.accept` with the XMLToJSON policy.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/introduction-flow-variables (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [understanding-handling-request-response-data.md](./understanding-handling-request-response-data.md)
- [best-practices-api-proxy-design-and-development.md](./best-practices-api-proxy-design-and-development.md)
