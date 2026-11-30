---
source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/json-xml-policy
---

# JSONToXML policy

The JSONToXML policy converts messages from JSON to XML and offers several options for controlling the conversion. It is useful before an XSL transformation: convert the JSON payload to XML, then apply the XSLTransform policy with a custom style sheet. This page applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately). It is a *Standard policy* and can be deployed to any environment type.

## Signature / Usage

### Convert a request

Attach the policy to a request flow (for example Request / ProxyEndpoint / PostFlow) to convert a JSON request into an XML request.

```xml
<JSONToXML name="jsontoxml">
    <Source>request</Source>
    <OutputVariable>request</OutputVariable>
</JSONToXML>
```

The XML-formatted message is placed in the `request` OutputVariable, and Apigee uses it as the message for the next processing step.

### Element reference

```xml
<JSONToXML async="false" continueOnError="false" enabled="true" name="JSON-to-XML-1">
    <DisplayName>JSON to XML 1</DisplayName>
    <Source>request</Source>
    <OutputVariable>request</OutputVariable>
    <Options>
        <OmitXmlDeclaration>false</OmitXmlDeclaration>
        <DefaultNamespaceNodeName>$default</DefaultNamespaceNodeName>
        <NamespaceSeparator>:</NamespaceSeparator>
        <AttributeBlockName>#attrs</AttributeBlockName>
        <AttributePrefix>@</AttributePrefix>
        <ObjectRootElementName>Root</ObjectRootElementName>
        <ArrayRootElementName>Array</ArrayRootElementName>
        <ArrayItemElementName>Item</ArrayItemElementName>
        <Indent>false</Indent>
        <TextNodeName>#text</TextNodeName>
        <NullValue>I_AM_NULL</NullValue>
        <InvalidCharsReplacement>_</InvalidCharsReplacement>
    </Options>
</JSONToXML>
```

### Namespaces

With these settings the source JSON must contain a `#namespaces` property that holds the namespaces (one designated as the default):

```text
<NamespaceBlockName>#namespaces</NamespaceBlockName>
<DefaultNamespaceNodeName>$default</DefaultNamespaceNodeName>
<NamespaceSeparator>:</NamespaceSeparator>
```

```json
{
   "population": {
       "#namespaces": {
           "$default": "http://www.w3.org/1999/people",
           "exp": "http://www.w3.org/1999/explorers"
       },
       "person": "John Smith",
       "exp:person": "Pedro Cabral"
   }
}
```

converts to:

```xml
<population xmlns="http://www.w3.org/1999/people" xmlns:exp="http://www.w3.org/1999/explorers">
  <person>John Smith</person>
  <exp:person>Pedro Cabral</exp:person>
</population>
```

### Root element for a JSON object

With `<ObjectRootElementName>Root</ObjectRootElementName>`, this JSON:

```json
{
  "abc": "123",
  "efg": "234"
}
```

becomes:

```xml
<Root>
   <abc>123</abc>
   <efg>234</efg>
</Root>
```

### Attributes

With `<AttributeBlockName>#attrs</AttributeBlockName>`, properties inside an object named `#attrs` become XML attributes. `<AttributePrefix>` does the same for properties that start with the prefix (for example `@`).

Adapted (not in the official docs): removed the trailing comma after `"occupation" : "explorer"` so the input is valid JSON.

```json
{
    "person" : {
        "#attrs" : {
            "firstName" : "John",
            "lastName" : "Smith"
        },
        "occupation" : "explorer"
    }
}
```

is converted to:

```xml
<person firstName="John" lastName="Smith">
  <occupation>explorer</occupation>
</person>
```

### Arrays

With `<ArrayRootElementName>Array</ArrayRootElementName>` and `<ArrayItemElementName>Item</ArrayItemElementName>`:

```json
[
"John Cabot",
{
 "explorer": "Pedro Cabral"
},
"John Smith"
]
```

is converted to:

```xml
<Array>
  <Item>John Cabot</Item>
  <Item>
    <explorer>Pedro Cabral</explorer>
  </Item>
  <Item>John Smith</Item>
</Array>
```

### Fault rule and error response

```xml
<FaultRule name="JSON To XML Faults">
    <Step>
        <Name>AM-SourceUnavailableMessage</Name>
        <Condition>(fault.name Matches "SourceUnavailable") </Condition>
    </Step>
    <Step>
        <Name>AM-BadJSON</Name>
        <Condition>(fault.name = "ExecutionFailed")</Condition>
    </Step>
    <Condition>(jsontoxml.JSON-to-XML-1.failed = true) </Condition>
</FaultRule>
```

```json
{
  "fault": {
    "faultstring": "JSONToXML[JSON-to-XML-1]: Source xyz is not available",
    "detail": {
      "errorcode": "steps.json2xml.SourceUnavailable"
    }
  }
}
```

## Options / Props

### `<JSONToXML>` attributes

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
| `<Source>` | request or response, determined by where the policy is added to the flow | Optional | message | Variable holding the JSON message. If not defined it is treated as `message`. If it cannot be resolved or resolves to a non-message type, the policy throws an error. The `Content-Type` header of the source must be `application/json`, otherwise the policy is skipped. |
| `<OutputVariable>` | request or response, determined by where the policy is added to the flow | Mandatory when the `<Source>` variable is of type string | message | Stores the converted XML; the `Content-Type` of the result is set to `text/xml;charset=UTF-8`. If omitted, the source is used as the output variable. |
| `<Options>/<OmitXmlDeclaration>` | `false` | not stated | not stated | `true` omits the XML declaration line (for example when embedding the output in a larger document). The output is always UTF-8 and XML version 1.0; the declaration cannot be shaped. |
| `<Options>/<NamespaceBlockName>` | not stated | not stated | not stated | JSON property that is the source of namespace definitions in the XML output (example `#namespaces`). |
| `<Options>/<DefaultNamespaceNodeName>` | not stated | not stated | not stated | Example `$default`; see the Namespaces section. |
| `<Options>/<NamespaceSeparator>` | not stated | not stated | not stated | Example `:`; see the Namespaces section. |
| `<Options>/<ObjectRootElementName>` | not stated | not stated | not stated | Root element name when converting a JSON object, which has no named root. |
| `<Options>/<AttributeBlockName>` | not stated | not stated | not stated | Properties inside the JSON object of this name are converted into XML attributes rather than elements. |
| `<Options>/<AttributePrefix>` | not stated | not stated | not stated | Properties starting with this prefix (for example `@`) are converted into XML attributes. |
| `<Options>/<ArrayRootElementName>` | not stated | not stated | not stated | Parent element name for a converted JSON array. |
| `<Options>/<ArrayItemElementName>` | not stated | not stated | not stated | Child element name for the array items. |
| `<Options>/<Indent>` | `false` | not stated | not stated | `true` indents the XML output. |
| `<Options>/<TextNodeName>` | not stated | not stated | not stated | Converts the JSON property of that name into an XML text node; without it the default text node setting is used. |
| `<Options>/<NullValue>` | `NULL` | not stated | not stated | JSON value that is converted to an empty element (example `I_AM_NULL` gives `<person></person>`). |
| `<Options>/<InvalidCharsReplacement>` | not stated | not stated | not stated | String that replaces JSON names producing invalid XML (example `_`). |

### Runtime errors

| Fault code | HTTP status | Cause |
|---|---|---|
| `steps.jsontoxml.ExecutionFailed` | `500` | The input payload (JSON) is empty or invalid or malformed. |
| `steps.jsontoxml.InCompatibleTypes` | `500` | The types of the `<Source>` and `<OutputVariable>` variables differ; they must match. Valid types are `message` and `string`. |
| `steps.jsontoxml.InvalidSourceType` | `500` | The type of the `<Source>` variable is invalid; valid types are `message` and `string`. |
| `steps.jsontoxml.OutputVariableIsNotAvailable` | `500` | The `<Source>` variable is of type string and `<OutputVariable>` is not defined. |
| `steps.jsontoxml.SourceUnavailable` | `500` | The message variable in `<Source>` is out of scope in the current flow or cannot be resolved (not defined). |

### Fault variables

| Variable | Description | Example |
|---|---|---|
| `fault.name="fault_name"` | `fault_name` is the name of the fault as listed in the runtime errors table: the last part of the fault code. | `fault.name Matches "SourceUnavailable"` |
| `jsontoxml.policy_name.failed` | `policy_name` is the user-specified name of the policy that threw the fault. | `jsontoxml.JSON-to-XML-1.failed = true` |

## Notes

- Applies to Apigee and Apigee hybrid. Standard policy: can be deployed to any environment type.
- Deployment errors: none.
- Usage: a JSONToXML policy on the inbound request flow is often paired with an XMLtoJSON policy on the outbound response flow, to expose a JSON API for services that natively support only XML. Start with the default (empty) policy and add configuration elements iteratively. To serve clients that need either format, run the two policies conditionally (see https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/flow-variables-and-conditions).
- Corrected from the official docs: the source's `#attrs` input JSON ended `"occupation" : "explorer",` with a trailing comma; the comma was removed (see the Adapted line).
- Source inconsistency: the example error response shows `"errorcode": "steps.json2xml.SourceUnavailable"` while the runtime errors table lists `steps.jsontoxml.SourceUnavailable`. For error handling, trap the `errorcode` part of the error response and do not rely on `faultstring`.
- Source inconsistency: the source's `InvalidCharsReplacement` output example (`{"First%%%Name": "John"}` to `<First_Name>John<First_Name>`) has no closing slash on the second tag; that block is omitted.
- Omitted from the source: the `<OmitXmlDeclaration>`, `<AttributePrefix>`, `<Indent>`, `<TextNodeName>`, `<NullValue>` and `<InvalidCharsReplacement>` input / output examples; their behaviour is summarized in the Elements table.
- Policy schemas are in https://github.com/apigee/api-platform-samples/tree/master/schemas/policy. For the reverse conversion see https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/xml-json-policy; for XSL see https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/xsl-transform-policy.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/json-xml-policy (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [extract-variables-policy.md](./extract-variables-policy.md)
- [raise-fault-policy.md](./raise-fault-policy.md)
