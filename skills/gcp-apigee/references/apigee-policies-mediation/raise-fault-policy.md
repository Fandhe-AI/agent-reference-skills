---
source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/raise-fault-policy
---

# RaiseFault policy

The RaiseFault policy generates a custom message in response to an error condition. When it executes, control moves from the current flow to the error flow, no further policy processing occurs, and the designated fault response (HTTP headers, query parameters, payload) is returned to the requesting app. This page applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately). It is a *Standard policy* and can be deployed to any environment type.

## Signature / Usage

### Return a fault response

Usually a Condition is attached to the policy. This policy returns a `404` status code with no payload:

```xml
<RaiseFault name="404">
 <IgnoreUnresolvedVariables>true</IgnoreUnresolvedVariables>
 <FaultResponse>
   <Set>
     <StatusCode>404</StatusCode>
   </Set>
 </FaultResponse>
</RaiseFault>
```

### Return a fault response payload

This fault response carries an XML message, the HTTP status code that Apigee received from the backend, and a header with the type of fault:

```xml
<RaiseFault name="ExceptionHandler">
 <IgnoreUnresolvedVariables>true</IgnoreUnresolvedVariables>
 <FaultResponse>
   <Set>
     <Payload contentType="text/xml">
       <root>Please contact support@company.com</root>
     </Payload>
     <StatusCode>{response.status.code}</StatusCode>
   </Set>
   <Add>
     <Headers>
       <Header name="FaultHeader">{fault.name}</Header>
     </Headers>
   </Add>
 </FaultResponse>
</RaiseFault>
```

### Element reference

```xml
<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<RaiseFault async="false" continueOnError="false" enabled="true" name="Raise-Fault-1">
    <DisplayName>RaiseFault 1</DisplayName>
    <FaultResponse>
        <AssignVariable>
          <Name/>
          <Value/>
        </AssignVariable>
        <Add>
            <Headers/>
        </Add>
        <Copy source="request">
            <Headers/>
            <StatusCode/>
        </Copy>
        <Remove>
            <Headers/>
        </Remove>
        <Set>
            <Headers/>
            <Payload/>
            <StatusCode/>
        </Set>
    </FaultResponse>
    <IgnoreUnresolvedVariables>true</IgnoreUnresolvedVariables>
</RaiseFault>
```

### Assign a variable in the fault response

```text
<FaultResponse>
  <AssignVariable>
    <Name>myFaultVar</Name>
    <Value>42</Value>
  </AssignVariable>
  ...
</FaultResponse>
```

A policy attached to a FaultRule can then read the variable, for example this AssignMessage policy:

```xml
<AssignMessage enabled="true" name="Assign-Message-1">
  <Add>
    <Headers>
      <Header name="newvar">{myFaultVar}</Header>
    </Headers>
  </Add>
  <IgnoreUnresolvedVariables>false</IgnoreUnresolvedVariables>
</AssignMessage>
```

### Payloads

In a JSON payload, variables can be inserted with `variablePrefix` and `variableSuffix` delimiters (JSON payloads cannot use the default `{` character):

```text
<Set>
    <Payload contentType="application/json" variablePrefix="@" variableSuffix="#">
        {"name":"foo", "type":"@variable_name#"}
    </Payload>
</Set>
```

As of cloud release 16.08.17, curly braces can also be used:

```text
<Set>
    <Payload contentType="application/json">
        {"name":"foo", "type":"{variable_name}"}
    </Payload>
</Set>
```

Adapted (not in the official docs): added the missing closing `</root>` tag to the mixed XML payload.

```text
<Set>
    <Payload contentType="text/xml">
        <root>
          <e1>sunday</e1>
          <e2>funday</e2>
          <e3>{var1}</e3>
        </root>
    </Payload>
</Set>
```

### Use a condition to raise the fault

```text
<Flow name="flow-1">
  <Request>
    <Step>
        <Name>RF-Error-MissingQueryParam</Name>
        <Condition>request.queryparam.zipcode = null</Condition>
    </Step>
   ...
   </Request>
   ...
   <Condition>(proxy.pathsuffix MatchesPath "/locations") and (request.verb = "GET")</Condition>
</Flow>
```

```xml
<RaiseFault name='RF-Error-MissingQueryParam'>
  <IgnoreUnresolvedVariables>true</IgnoreUnresolvedVariables>
  <FaultResponse>
    <Set>
      <Payload contentType='application/json'>{
  "error" : {
    "code" : 400.02,
    "message" : "invalid request. Pass a zipcode queryparam."
  }
}
</Payload>
      <StatusCode>400</StatusCode>
    </Set>
  </FaultResponse>
</RaiseFault>
```

### Error response

```json
{
   "fault":{
      "detail":{
         "errorcode":"steps.raisefault.RaiseFault"
      },
      "faultstring":"Raising fault. Fault name: [name]"
   }
}
```

## Options / Props

### `<RaiseFault>` attributes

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
| `<IgnoreUnresolvedVariables>` | `true` | Optional | true/false | Ignores any unresolved variable error in the flow. |
| `<FaultResponse>` | N/A | Optional | N/A | Response message returned to the client; uses the same settings as the AssignMessage policy. |
| `<FaultResponse>/<AssignVariable>` | N/A | N/A | N/A | Assigns a value to a destination flow variable (`<Name>`, `<Value>`), creating it if absent; same syntax as `<AssignVariable>` in AssignMessage. |
| `<FaultResponse>/<Add>/<Headers>` | N/A | Optional | String | Adds HTTP headers to the error message; an empty `<Add><Headers/></Add>` adds nothing. `<Header>` supports message templating. |
| `<FaultResponse>/<Copy>` | N/A | Optional | String | Copies information from the message in the `source` attribute to the error message. |
| `<FaultResponse>/<Copy>/<Headers>` | N/A | Optional | String | Copies the listed headers; `<Copy><Headers/></Copy>` copies all headers. |
| `<FaultResponse>/<Copy>/<StatusCode>` | false | Optional | String | HTTP status code to copy from the `source` object. |
| `<FaultResponse>/<Remove>/<Headers>` | N/A | Optional | String | Removes the listed headers from the error message; `<Remove><Headers/></Remove>` removes all. |
| `<FaultResponse>/<Set>` | N/A | Optional | N/A | Sets information in the error message; its sub-elements support message templating. |
| `<FaultResponse>/<Set>/<Headers>` | N/A | Optional | String | Sets or overwrites HTTP headers; an empty `<Set><Headers/></Set>` sets nothing. |
| `<FaultResponse>/<Set>/<Payload>` | (empty) | Optional | String | Payload of the error message. |
| `<FaultResponse>/<Set>/<StatusCode>` | false | Optional | Boolean | Status code of the response. |
| `<ShortFaultReason>` | false | Optional | Boolean | `true` shortens the `faultstring` to just the policy name (for example `Raise-Fault-1`) instead of `Raising fault. Fault name : Raise-Fault-1`. Valid values: true/false(default). |

### Element attributes

| Element | Attribute | Description | Presence | Type |
|---|---|---|---|---|
| `<Copy>` | `source` | Source object of the copy. If omitted it is treated as a simple message: the request object in a request flow, the response object in a response flow; an absolute flow variable reference such as `{request.header.user-agent}` can then be the source. If the source variable cannot be resolved or resolves to a non-message type, `<Copy>` fails to respond. | Optional | String |
| `<Payload>` | `contentType` | If specified, its value is assigned to the `Content-Type` header. | Optional | String |
| `<Payload>` | `variablePrefix` | Leading delimiter on a flow variable, because JSON payloads cannot use the default `{`. | Optional | Char |
| `<Payload>` | `variableSuffix` | Trailing delimiter on a flow variable, because JSON payloads cannot use the default `}`. | Optional | Char |

### Flow variables

| Variable | Type | Permission | Description |
|---|---|---|---|
| `fault.name` | String | Read-Only | When the RaiseFault policy executes, always set to the string `RaiseFault`. |
| `fault.type` | String | Read-Only | The fault type in the error; an empty string if not available. |
| `fault.category` | String | Read-Only | The fault category in the error; an empty string if not available. |

### Runtime errors

| Fault code | HTTP status | Cause |
|---|---|---|
| `steps.raisefault.RaiseFault` | `500` | See fault string. |

### Fault variables

| Variable | Description | Example |
|---|---|---|
| `fault.name="fault_name"` | `fault_name` is the name of the fault as listed in the runtime errors table: the last part of the fault code. | `fault.name = "RaiseFault"` |
| `raisefault.policy_name.failed` | `policy_name` is the user-specified name of the policy that threw the fault. | `raisefault.RF-ThrowError.failed = true` |

## Notes

- Applies to Apigee and Apigee hybrid. Standard policy: can be deployed to any environment type.
- After RaiseFault executes, Apigee performs normal fault processing: it evaluates fault rules, or terminates request processing if none are defined. Depending on your use case you might use the AssignMessage policy instead (https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/assign-message-policy).
- Deployment errors: none.
- For error handling, trap the `errorcode` part of the error response; do not rely on `faultstring`, which could change.
- Corrected from the official docs: the mixed XML payload example in the source had `<root>` with no closing tag (`<e3>{var1}</e3>` followed directly by `</Payload>`); `</root>` was added (see the Adapted line).
- Source inconsistency: the source lists the `<Copy>/<StatusCode>` default as `false` (type String) and the `<Set>/<StatusCode>` default as `false` (type Boolean), although both take a status code such as `404`. Copied as written. The source's `<Set>` header example mentions the `<AssignTo>` element, which the RaiseFault element reference does not list.
- Headers with the same name are addressed by index in `<Copy>` / `<Remove>` (`<Header name="h3.2"/>` is the second value of `h3`; nothing is copied or removed if `h3` has only one value).
- Omitted from the source: the plain-text and `{"name":"foo", "type":"bar"}` payload snippets, the `<Add>` / `<Remove>` / `<Set>` header snippets, the `<ShortFaultReason>` output snippets and the link to the Learn Apigee ServiceCallout error-handling sample (https://github.com/apigee/api-platform-samples/tree/master/learn-edge/service-callout-2).
- Policy schemas are in https://github.com/apigee/api-platform-samples/tree/master/schemas/policy. For general information see https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/fault-handling.
- Source inconsistency: the source's fault variables table gives "`raisefault.policy_name.failed`" with the example "`raisefault.RF-ThrowError.failed = true`"; the fault handling page (https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/fault-handling, retrieved 2026-11-30) says "`raisefault.failed` (same for all RaiseFault policies)". See [fault-handling.md](../apigee-flow-variables-faults/fault-handling.md).
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/raise-fault-policy (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [extract-variables-policy.md](./extract-variables-policy.md)
- [json-xml-policy.md](./json-xml-policy.md)
