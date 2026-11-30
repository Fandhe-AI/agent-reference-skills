---
source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/assign-message-policy
---

# AssignMessage: AssignTo, IgnoreUnresolvedVariables, DisplayName and custom messages

`<AssignTo>` determines which message the AssignMessage policy operates on (the request, the response, or a custom message), `<IgnoreUnresolvedVariables>` controls whether unresolved variables stop processing, and `<DisplayName>` labels the policy. This page applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately). It also shows how to create custom request messages.

## Signature / Usage

### `<AssignTo>` syntax

```xml
<AssignMessage
    continueOnError="[false|true]"
    enabled="[true|false]"
    name="POLICY_NAME" >
  <AssignTo createNew="[true|false]" transport="http"
    type="[request|response]">DESTINATION_VARIABLE_NAME</AssignTo>
</AssignMessage>
```

### `<AssignTo>` examples

No message in the element text: the policy acts on the `request` or `response` depending on where it executes. If `createNew="false"` and no message name is given, the other attributes are irrelevant and you can omit `<AssignTo>` entirely.

```text
<AssignMessage name="assignto-1">
  <AssignTo createNew="false" transport="http" type="request"/> <!-- no-op -->
  ...
</AssignMessage>
```

Create a new request object, over-writing the existing object (the other elements, such as `<Add>`, `<Set>` and `<Copy>`, then act on the new object):

```text
<AssignMessage name="assignto-2">
  <AssignTo createNew="true" transport="http" type="request"/>
  ...
</AssignMessage>
```

Create a new request object named `MyRequestObject`, which later policies can access by name or send to an external service with a ServiceCallout policy:

```text
<AssignMessage name="assignto-2">
  <AssignTo createNew="true" transport="http" type="request">MyRequestObject</AssignTo>
  ...
</AssignMessage>
```

### Create custom request messages

After you create a custom request you can access its variables in other policies or pass it to an external service. By default Apigee does nothing with it and continues the flow with the original request; add a ServiceCallout policy that references the new message to send it.

Create `MyCustomRequest`, copy the `user-agent` header from the incoming request (no `source` attribute, so `request` is the source), set the `address` query parameter from the `addy` query parameter, and set the verb to `GET`:

```xml
<AssignMessage name="AssignMessage-3">
  <AssignTo createNew="true" type="request">MyCustomRequest</AssignTo>
  <Copy>
    <Headers>
      <Header name="user-agent"/>
    </Headers>
  </Copy>
  <Set>
    <QueryParams>
      <QueryParam name="address">{request.queryparam.addy}</QueryParam>
    </QueryParams>
    <Verb>GET</Verb>
  </Set>
  <IgnoreUnresolvedVariables>false</IgnoreUnresolvedVariables>
</AssignMessage>
```

Create a custom request called `partner.request` and set its verb and payload:

```xml
<AssignMessage name="AssignMessage-2">
  <AssignTo createNew="true" type="request">partner.request</AssignTo>
  <Set>
    <Verb>POST</Verb>
    <Payload contentType="text/xml">
      <request><operation>105</operation></request>
    </Payload>
  </Set>
</AssignMessage>
```

Later in the flow, read a header of a named custom response into the request:

```xml
<AssignMessage name="AM-Copy-Custom-Header">
  <AssignTo>request</AssignTo>
  <Set>
    <Headers>
      <Header name="injected-approval-id">{MyCalloutResponse.header.approval-id}</Header>
    </Headers>
  </Set>
</AssignMessage>
```

### Get a ServiceCallout response header

If the callout response contains several headers with the same name (`Set-Cookie`) and the Service Callout's response variable is the default `calloutResponse`, this policy gets the second `Set-Cookie` header value:

```xml
<AssignMessage name="AM-Payload-from-SC-header">
  <Set>
    <Payload contentType="application/json">
      {"Cookies from Service Callout":" {calloutResponse.header.Set-Cookie.2}"}
    </Payload>
  </Set>
  <IgnoreUnresolvedVariables>true</IgnoreUnresolvedVariables>
  <AssignTo>response</AssignTo>
</AssignMessage>
```

To list all header values, use the following variable instead:

```text
{calloutResponse.header.Set-Cookie.values}
```

### `<IgnoreUnresolvedVariables>`

Set to `true` to ignore unresolved variables and continue processing. This differs from `continueOnError="true"`, which ignores all errors, not just those from setting and getting variables.

```xml
<AssignMessage
    continueOnError="[false|true]"
    enabled="[true|false]"
    name="POLICY_NAME" >
  <IgnoreUnresolvedVariables>[true|false]</IgnoreUnresolvedVariables>
</AssignMessage>
```

Adapted (not in the official docs): the closing tag `<Header>` was corrected to `</Header>` so the XML is well-formed.

```xml
<AssignMessage name="AM-Set-Headers">
  <Set>
    <Headers>
      <Header name='new-header'>{possibly-defined-variable}</Header>
    </Headers>
  </Set>
  <IgnoreUnresolvedVariables>true</IgnoreUnresolvedVariables>
</AssignMessage>
```

Because the value is `true`, the policy does not throw a fault when `possibly-defined-variable` is not defined.

### `<DisplayName>`

Use in addition to the `name` attribute to label the policy in the management UI proxy editor with a more natural-sounding name. It has no attributes or child elements.

```text
<PolicyElement>
  <DisplayName>My Validation Policy</DisplayName>
</PolicyElement>
```

## Options / Props

### `<AssignTo>` element

| Property | Value |
|---|---|
| Default value | N/A |
| Required? | Optional |
| Type | String |
| Parent element | `<AssignMessage>` |
| Child elements | None |

### `<AssignTo>` attributes

| Attribute | Description | Required? | Type |
|---|---|---|---|
| `createNew` | If `true`, creates a new variable of the type given by `type`; with no name given, creates a new request or response object. The existing request or response object is deleted and replaced, so all information in it is lost. If `false`, the policy continues if `<AssignTo>` resolves to a request or response (the request in a request flow, the response in a response flow) and throws an error if it cannot be resolved or resolves to a non-message type. If not specified: a message resolves and processing advances; otherwise a new variable of type `type` is created. | Optional | Boolean |
| `transport` | Transport type for the message. Default and only supported value: `http`. | Optional | String |
| `type` | Type of the new message when `createNew` is `true`: `request` or `response`. Default `request`. If omitted, Apigee creates a request or a response depending on where in the flow the policy executes. | Optional | String |

### Other elements

| Element | Default | Required? | Type | Description |
|---|---|---|---|---|
| `<IgnoreUnresolvedVariables>` | False | Optional | Boolean | `true` ignores unresolved variables and continues; otherwise `false`. |
| `<DisplayName>` | N/A | Optional (if omitted, the policy `name` is used) | String | Common to all policies. |

### `<AssignTo>` behavior

| Situation | Behavior |
|---|---|
| `<AssignTo>` absent, or present with no text value | The policy acts on the default request or response, based on where it executes (request flow: request; response flow: response). |
| `<Add>` / `<Set>` of `<QueryParams>` or `<FormParams>` on the response | Not possible; query and form parameters can only be manipulated on the request. |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/assign-message-policy (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the `<IgnoreUnresolvedVariables>` example in the source ends the header element with `<Header>` (`<Header name='new-header'>{possibly-defined-variable}<Header>`); it was changed to `</Header>`.
- You cannot pass a custom request message to the target endpoint in the flow: Apigee only passes the original request (with any modifications you made) to the target endpoint.
- `createNew="true"` replaces the existing request or response object; all information in it is lost.
- When `<IgnoreUnresolvedVariables>` is `false` and a variable referenced in the policy does not exist, Apigee enters fault state in the API flow.
- ServiceCallout, which sends the custom request, is a separate policy reference in `gcp-apigee`.

## Related

- [assign-message-policy.md](./assign-message-policy.md)
- [assign-message-add-copy-remove.md](./assign-message-add-copy-remove.md)
- [assign-message-set.md](./assign-message-set.md)
- [assign-message-errors.md](./assign-message-errors.md)
