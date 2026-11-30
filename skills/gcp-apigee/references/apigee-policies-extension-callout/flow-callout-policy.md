---
source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/flow-callout-policy
---

# FlowCallout policy

The FlowCallout policy calls a shared flow from an API proxy or from another shared flow, like a function call. Shared flows are reusable sequences of policy steps. Extensible policy: use might have cost or utilization implications depending on your Apigee license. Applies to Apigee and Apigee hybrid (Apigee Edge is documented separately).

## Signature / Usage

### Verify an API key in a shared flow

The shared flow definition:

```xml
<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<SharedFlow name="default">
    <Step>
        <Name>Verify-API-Key</Name>
    </Step>
</SharedFlow>
```

The policy inside the shared flow:

```xml
<VerifyAPIKey async="false" continueOnError="false" enabled="true" name="Verify-API-Key">
    <DisplayName>Verify API Key</DisplayName>
    <APIKey ref="request.queryparam.apikey"/>
</VerifyAPIKey>
```

The FlowCallout policy in an API proxy; `verify-apikey-shared` is the shared flow bundle (not shown in the source):

```xml
<FlowCallout async="false" continueOnError="false" enabled="true" name="Auth-Flow-Callout">
    <DisplayName>Auth Flow Callout</DisplayName>
    <SharedFlowBundle>verify-apikey-shared</SharedFlowBundle>
</FlowCallout>
```

### Pass parameters to a shared flow

`Parameter` elements name the variables created at runtime for the shared flow; values can be a literal or a flow variable.

```xml
<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<FlowCallout async="false" continueOnError="false" enabled="true" name="String-Handler">
  <DisplayName>String Handler</DisplayName>
  <Parameters>
    <Parameter name="input">Gladys Kravitz</Parameter>
    <Parameter name="operations">concatenate tolowercase</Parameter>
    <Parameter name="outputVariable">string.handler.output</Parameter>
  </Parameters>
  <SharedFlowBundle>StringHandler</SharedFlowBundle>
</FlowCallout>
```

The `default` shared flow, its JavaScript policy and its script:

```xml
<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<SharedFlow name="default">
  <Step>
    <Name>SharedStringFunctions</Name>
  </Step>
</SharedFlow>
```

```xml
<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Javascript async="false" continueOnError="false" enabled="true" timeLimit="200" name="SharedStringFunctions">
  <DisplayName>SharedStringFunctions</DisplayName> <Properties/>
  <ResourceURL>jsc://SharedStringFunctions.js</ResourceURL>
</Javascript>
```

```javascript
// Input value from the calling API proxy.
var handledString = context.getVariable("input");
// Variable to use for output from this script.
var outputVariable = context.getVariable("outputVariable");
// A space-separated list of things to do to the input string.
// Convert to lower case to handle unintentional capitals in configuration.
var operation = context.getVariable("operations").toLowerCase();

// If "lowercase" was given as an operation, convert the input to lowercase.
if (operation.includes("tolowercase")) {
    handledString = handledString.toLowerCase();
}

// If "concatenate" was given as an operation, concatenate the input.
if (operation.includes("concatenate")) {
    handledString = handledString.replace(/\s+/g, '');
}
// Assign the resulting string to the output variable specified by
// the calling API proxy.
context.setVariable(outputVariable, handledString);
```

Execution then returns from the JavaScript policy to the shared flow and to the FlowCallout policy in the originating proxy.

### Parameter syntax forms

```xml
<!-- A literal value in an attribute. -->
<Parameter name="parameter-name" value='parameter-value' />
<!-- A reference to a variable in an attribute. -->
<Parameter name="parameter-name" ref='source-variable-name' />
<!-- A literal value in the element content. -->
<Parameter name="parameter-name">parameter-value</Parameter>
<!-- A reference to an attribute in the element content. -->
<Parameter name="parameter-name">{source-variable-name}</Parameter>
```

The format of a literal value depends on the code that consumes it.

### Element reference

```xml
<FlowCallout async="false" continueOnError="false" enabled="true" name="Flow-Callout-1">
    <DisplayName>Custom label used in UI</DisplayName>
    <SharedFlowBundle>thereferencedsharedflowbundle</SharedFlowBundle>
</FlowCallout>
```

## Options / Props

### \<FlowCallout\> attributes

| Attribute | Description | Default | Presence |
|---|---|---|---|
| `name` | Internal name of the policy. Letters, numbers, spaces, hyphens, underscores and periods; cannot exceed 255 characters. | N/A | Required |
| `continueOnError` | `false` returns an error when the policy fails; `true` continues the flow. | false | Optional |
| `enabled` | `true` enforces the policy; `false` turns it off. | true | Optional |
| `async` | This attribute is deprecated. | false | Deprecated |

### Elements

| Element | Description | Default | Presence | Type |
|---|---|---|---|---|
| `<DisplayName>` | Label in the proxy editor; defaults to the `name` attribute. | name | Optional | String |
| `<SharedFlowBundle>` | Name of the shared flow to call; must equal the target shared flow's `name` attribute. No attributes. | N/A | Required | N/A |
| `<Parameters>` | Set of `<Parameter>` elements passed as variables into the shared flow. No attributes. | N/A | Optional | N/A |
| `<Parameter>` | Parameter and value (or value source) passed into the shared flow; visible only during the shared flow's execution. | N/A | Required | N/A |

### \<Parameter\> attributes

| Attribute | Description | Default | Presence | Type |
|---|---|---|---|---|
| `name` | Name of the runtime variable created by this parameter. | None | Required | String |
| `ref` | Variable containing the value to use at runtime; omit for a literal value. | None | Optional | String |
| `value` | Value of the runtime variable; omit if a variable is the source. | None | Optional | String |

### Flow variables

| Variable | Description |
|---|---|
| `apigee.edge.sharedflow.name` | Scope: during the shared flow execution. Type: String. Permission: Read. Value of the shared flow's name attribute. |
| `apigee.edge.flowhook.name` | Scope: during execution of the shared flow attached to the flow hook. Type: String. Permission: Read. Name of the flow hook. |

### Runtime errors

| Fault code | HTTP status | Cause |
|---|---|---|
| `flow.SharedFlowNotFound` | `500` | The shared flow does not exist, or exists but is not deployed. |

## Notes

- Applies to Apigee and Apigee hybrid.
- Deployment errors: the source lists N/A.
- A shared flow can also be attached to all proxies in an environment through a flow hook (request pre-processing or response post-processing); see "Attaching a shared flow using a flow hook" in the source.
- The source recommends API Monitoring to investigate fault codes.
- Deprecated: `async` - "This attribute is deprecated."
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/flow-callout-policy (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [javascript-policy.md](./javascript-policy.md)
- [service-callout-policy.md](./service-callout-policy.md)
