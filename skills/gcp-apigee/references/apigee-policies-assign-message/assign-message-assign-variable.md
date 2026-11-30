---
source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/assign-message-policy
---

# AssignMessage: AssignVariable element

The `<AssignVariable>` child element of the AssignMessage policy assigns a value to a destination flow variable and creates the variable if it does not exist. You can use multiple `<AssignVariable>` elements in one policy; they execute in order of appearance. This page applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately).

The assigned value can be a literal string (`<Value>`), a flow variable (`<Ref>`), a property set key (`<PropertySetRef>`), the contents of a resource file (`<ResourceURL>`) or a message template (`<Template>`). The order of precedence for these child elements is: ResourceURL, Template, Ref, Value, PropertySetRef.

## Signature / Usage

### Syntax

```xml
<AssignMessage
    continueOnError="[false|true]"
    enabled="[true|false]"
    name="POLICY_NAME" >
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
</AssignMessage>
```

### Literal value

```xml
<AssignMessage name="assignvariable-1">
  <AssignVariable>
    <Name>myvar</Name>
    <Value>42</Value>
  </AssignVariable>
</AssignMessage>
```

### Flow variable with a fallback value

If either assignment fails, Apigee assigns `ErrorOnCopy` to the destination flow variable. Omit the `{}` brackets in `<Ref>`.

```xml
<AssignMessage name="assignvariable-2">
  <AssignVariable>
    <Name>myvar</Name>
    <Ref>request.header.user-agent</Ref>
    <Value>ErrorOnCopy</Value>
  </AssignVariable>
  <AssignVariable>
    <Name>Country</Name>
    <Ref>request.queryparam.country</Ref>
    <Value>ErrorOnCopy</Value>
  </AssignVariable>
</AssignMessage>
```

### Default value for a query parameter

For a request such as `http://myCO.com/v1/weather/forecastrss?w=CITY_ID`, the policy assigns `request.queryparam.w` to itself and falls back to the `<Value>` when the `w` parameter was omitted.

```xml
<AssignMessage continueOnError="false" enabled="true" name="assignvariable-3">
  <AssignTo createNew="false" transport="http" type="request"/>
  <IgnoreUnresolvedVariables>true</IgnoreUnresolvedVariables>
  <AssignVariable>
    <Name>request.queryparam.w</Name>
    <Ref>request.queryparam.w</Ref>
    <Value>12797282</Value>
  </AssignVariable>
</AssignMessage>
```

### Message template

Concatenate two context variables with a literal hyphen:

```xml
<AssignMessage name='AV-via-template-1'>
  <IgnoreUnresolvedVariables>false</IgnoreUnresolvedVariables>
  <AssignVariable>
    <Name>my_destination_variable</Name>
    <Value>BADDBEEF</Value>
    <Template>{system.uuid}-{messageid}</Template>
  </AssignVariable>
</AssignMessage>
```

Inject a pre-defined template at runtime through a variable, without modifying the policy:

```xml
<AssignMessage name='AV-via-template-indirectly'>
  <IgnoreUnresolvedVariables>false</IgnoreUnresolvedVariables>
  <AssignVariable>
    <Name>my_destination_variable</Name>
    <Value>BADDBEEF</Value>
    <Template ref='my_template_variable'/>
  </AssignVariable>
</AssignMessage>
```

Use the variable's template if non-null, otherwise the text value as the template (an `override` pattern):

```xml
<AssignMessage name='AV-template-with-fallback'>
  <IgnoreUnresolvedVariables>false</IgnoreUnresolvedVariables>
  <AssignVariable>
    <Name>my_destination_variable</Name>
    <Template ref='my_variable'>{system.uuid}-{messageid}</Template>
  </AssignVariable>
</AssignMessage>
```

### Resource URL

The text value is interpreted as a message template; any of these are valid:

```text
jsc://my-js-file.js
wsdl://{variable-goes-here}
{variable-goes-here}
```

Assign a JSON resource loaded into the proxy's `jsc` folder:

```xml
<AssignMessage name='AM-From-ResourceURL-Proxy-JSC'>
  <AssignVariable>
    <Name>assigned-variable</Name>
    <ResourceURL>jsc://settings.json</ResourceURL>
  </AssignVariable>
</AssignMessage>
```

Assign an OpenAPI Spec resource from the proxy's `oas` folder and return it as the response payload:

```xml
<AssignMessage name='AM-Response'>
  <AssignVariable>
    <Name>assigned-variable</Name>
    <ResourceURL>oas://Fulfillment.yaml</ResourceURL>
  </AssignVariable>
  <Set>
    <Payload contentType='application/yaml'>{assigned-variable}</Payload>
  </Set>
</AssignMessage>
```

### Property set reference

Read a property set key whose property set name and key come from request headers. Do not use the `propertyset` prefix in `<PropertySetRef>`; it is assumed.

```xml
<AssignMessage async="false" continueOnError="false" enabled="true" name="assignMessage">
  <DisplayName>Assign Message-1</DisplayName>
  <Properties/>
  <AssignVariable>
    <Name>flow_variable</Name>
    <PropertySetRef>{request.header.propset_name}.{request.header.propset_key}</PropertySetRef>
  </AssignVariable>
</AssignMessage>
```

Property set values are otherwise addressed statically as `propertyset.<name>.<key>`, for example:

```text
propertyset.routingrules.rule1
propertyset.routingrules.rule2
propertyset.routingrules.rulen
```

### Disable path suffix propagation

```xml
<AssignMessage name='AM-PathSuffixFalse'>
  <AssignVariable>
    <Name>target.copy.pathsuffix</Name>
    <Value>false</Value>
  </AssignVariable>
</AssignMessage>
```

### Set and get variables across policies

Policy 1 (request flow) creates three variables; policy 2 (request flow, after policy 1) reads them into new variables; policy 3 (response flow) returns them in an XML payload.

```xml
<!-- Policy #1: Set variables in the request -->
<AssignMessage name="AM-set-variables">
    <!-- Create a variable named myAppSecret -->
    <AssignVariable>
        <Name>myAppSecret</Name>
        <Value>42</Value>
    </AssignVariable>
    <!-- Create a variable named config.environment -->
    <AssignVariable>
        <Name>config.environment</Name>
        <Value>test</Value>
    </AssignVariable>
    <!-- Create a variable named config.protocol -->
    <AssignVariable>
        <Name>config.protocol</Name>
        <Value>gopher</Value>
    </AssignVariable>
</AssignMessage>
```

```xml
<!-- Policy #2: Get variables from the request -->
<AssignMessage continueOnError="false" enabled="true" name="get-variables">
  <AssignTo createNew="false" transport="http" type="request"/>
  <!-- Get the value of myAppSecret and create a new variable, secret -->
  <AssignVariable>
    <Name>secret</Name>
    <Ref>myAppSecret</Ref>
    <Value>0</Value>
  </AssignVariable>
  <!-- Get the value of config.environment and create a new variable, environment -->
  <AssignVariable>
    <Name>environment</Name>
    <Ref>config.environment</Ref>
    <Value>default</Value>
  </AssignVariable>
  <!-- Get the value of config.protocol and create a new variable, protocol -->
  <AssignVariable>
    <Name>protocol</Name>
    <Ref>config.protocol</Ref>
    <Value>default</Value>
  </AssignVariable>
  <IgnoreUnresolvedVariables>true</IgnoreUnresolvedVariables>
</AssignMessage>
```

```xml
<!-- Policy #3: Add variables to the response -->
<AssignMessage continueOnError="false" enabled="true" name="put-em-in-the-payload">
  <DisplayName>put-em-in-the-payload</DisplayName>
  <Set>
    <Payload contentType="application/xml">
      <wrapper>
        <secret>{secret}</secret>
        <config>
          <environment>{environment}</environment>
          <protocol>{protocol}</protocol>
        </config>
      </wrapper>
    </Payload>
  </Set>
  <IgnoreUnresolvedVariables>true</IgnoreUnresolvedVariables>
  <AssignTo createNew="false" transport="http" type="response"/>
</AssignMessage>
```

## Options / Props

### `<AssignVariable>` child elements

`<AssignVariable>` is Optional, type Complex type, default N/A, parent `<AssignMessage>`.

| Element | Required? | Type | Default | Description |
|---|---|---|---|---|
| `<Name>` | Required | String | N/A | Name of the destination flow variable. If it does not exist, the policy creates it. Empty or missing `<Name>` fails deployment (`InvalidVariableName`). The name `ratelimit` is reserved. |
| `<Ref>` | Optional | String | N/A | Source flow variable (predefined or custom). Always interpreted as a flow variable, never as a literal string; omit the enclosing `{}`. If the variable does not exist, cannot be read or is null, `<Value>` is used. Unknown variable with `<IgnoreUnresolvedVariables>` `false` throws an error. |
| `<Value>` | Optional | String | N/A | Literal string value; flow variables are not resolved here even with `{}`. Acts as the default (fallback) when used with `<Ref>`, and applies if `<Ref>` is not specified, unresolvable, or null. |
| `<Template>` | Optional | String | N/A | Message template with variable substitution and functions (escaping, case conversion). The `ref` attribute names a flow variable whose value is the template. If defined, it takes precedence over the sibling `<Ref>` and `<Value>`. |
| `<ResourceURL>` | Optional | String | N/A | URL of a text resource (XSD, XSL, WSDL, JavaScript, Property Set or OpenAPI Spec) whose contents are loaded into the variable named in `<Name>`. Interpreted as a message template. If the resource does not exist: `null` is assigned when `<IgnoreUnresolvedVariables>` is `true`, an error is thrown when it is `false`. |
| `<PropertySetRef>` | Optional | String | N/A | Retrieves a property set name/key value dynamically; any mix of flow variables and literal strings. Do not prefix with `propertyset`. |

## Notes

- Corrected from the official docs: `context.getVariables("propertyset.routingrules." + ruleName);`. The JavaScript object model (https://docs.cloud.google.com/apigee/docs/api-platform/reference/javascript-object-model, retrieved 2026-11-30) has no `getVariables` method on the `context` object; a single flow variable is read with `context.getVariable("variable-name")`.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/assign-message-policy (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The `<Name>`, `<Value>` and `<Template>` sections of the source repeat the examples above; they are not repeated here.
- The source also describes a JavaScript alternative for picking a property set key at runtime (`context.getVariable("propertyset.routingrules." + ruleName)`); `<PropertySetRef>` lets you do this without JavaScript.
- Policies #1 and #2 must be attached to the request flow with #1 before #2; policy #3 is attached to the response flow. The source's test step (a `curl -vL` request to a sample proxy URL, optionally piped through `xmllint --format -`) was left out.
- `<AssignVariable>` of `target.url` is described with `<Set>`/`<Path>` in `assign-message-set.md`.
- Deprecated: the property set example uses `<AssignMessage async="false" ...>`; the source's attribute table says of `async`: "This attribute is deprecated."
- Sensitive data: the three-policy example stores the literal value `42` in a variable named `myAppSecret` and returns it to the client in the response payload (`<secret>{secret}</secret>`). Do not put real secrets in `<Value>` or return them in payloads; keep them in an encrypted KVM and read them with the `private.` prefix (see [key-value-map-operations-policy.md](https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/key-value-map-operations-policy)).

## Related

- [assign-message-policy.md](./assign-message-policy.md)
- [assign-message-set.md](./assign-message-set.md)
- [assign-message-assignto-custom-messages.md](./assign-message-assignto-custom-messages.md)
- [assign-message-errors.md](./assign-message-errors.md)
