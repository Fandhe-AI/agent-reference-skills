---
source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/json-threat-protection-policy
---

# JSON threat protection policy

The JSONThreatProtection policy screens JSON payloads for violations of limits on arrays, objects, containers and strings, protecting backends from parser and denial-of-service attacks. It is an Extensible policy: use may have cost or utilization implications depending on your Apigee license. This page applies to Apigee and Apigee hybrid; Apigee Edge is documented separately. The policy executes only if the `Content-Type` of the request or response header is `application/json`.

## Signature / Usage

### Policy configuration

```xml
<JSONThreatProtection async="false" continueOnError="false" enabled="true" name="JSON-Threat-Protection-1">
   <DisplayName>JSONThreatProtection 1</DisplayName>
   <ArrayElementCount>20</ArrayElementCount>
   <ContainerDepth>10</ContainerDepth>
   <ObjectEntryCount>15</ObjectEntryCount>
   <ObjectEntryNameLength>50</ObjectEntryNameLength>
   <Source>request</Source>
   <StringValueLength>500</StringValueLength>
</JSONThreatProtection>
```

### Example error response

```json
{
  "fault": {
    "faultstring": "JSONThreatProtection[JPT-SecureRequest]: Execution failed. reason: JSONThreatProtection[JTP-SecureRequest]: Exceeded object entry name length at line 2",
    "detail": {
      "errorcode": "steps.jsonthreatprotection.ExecutionFailed"
    }
  }
}
```

### Example fault rule

Adapted (not in the official docs): the outer condition names `JSON-Threat-Protection-1`, the policy defined on this page, instead of `JPT-SecureRequest`.

```xml
<FaultRule name="JSONThreatProtection Policy Faults">
    <Step>
        <Name>AM-CustomErrorResponse</Name>
        <Condition>(fault.name Matches "ExecutionFailed") </Condition>
    </Step>
    <Condition>(jsonattack.JSON-Threat-Protection-1.failed = true) </Condition>
</FaultRule>
```

## Options / Props

### Attributes

| Attribute | Description | Default | Presence |
|---|---|---|---|
| `name` | Internal name of the policy: letters, numbers, spaces, hyphens, underscores and periods; cannot exceed 255 characters. | N/A | Required |
| `continueOnError` | `false` returns an error when the policy fails; `true` continues the flow after a failure. | false | Optional |
| `enabled` | `true` enforces the policy; `false` turns it off while it stays attached. | true | Optional |
| `async` | Deprecated. | false | Deprecated |

### Child elements

| Element | Presence | Type | Default | Description |
|---|---|---|---|---|
| `<DisplayName>` | Optional | String | The policy `name` | Label in the management UI proxy editor. |
| `<ArrayElementCount>` | Optional | Integer | No limit if omitted or negative | Maximum number of elements in an array. |
| `<ContainerDepth>` | Optional | Integer | No limit if omitted or negative | Maximum containment depth (objects or arrays); an array containing an object which contains an object has depth 3. |
| `<ObjectEntryCount>` | Optional | Integer | No limit if omitted or negative | Maximum number of entries in an object. |
| `<ObjectEntryNameLength>` | Optional | Integer | No limit if omitted or negative | Maximum string length of a property name within an object. |
| `<Source>` | Optional | String: `request`, `response`, or `message` | `request` | Message to screen. `message` evaluates the request when attached to the request flow and the response when attached to the response flow. |
| `<StringValueLength>` | Optional | Integer | No limit if omitted or negative | Maximum length of a string value. |

### Runtime errors

| Fault code | HTTP status | Cause |
|---|---|---|
| `steps.jsonthreatprotection.ExecutionFailed` | `500` | Many types of `ExecutionFailed` errors, mostly when a threshold in the policy is exceeded: object entry name length, object entry count, array element count, container depth, string value length. Also occurs when the payload contains an invalid JSON object. |
| `steps.jsonthreatprotection.SourceUnavailable` | `500` | The message variable in `<Source>` is out of scope (not available in the flow where the policy runs) or is not one of `request`, `response`, or `message`. |
| `steps.jsonthreatprotection.NonMessageVariable` | `500` | `<Source>` is set to a variable that is not of type message. |

### Deployment errors

None.

### Fault variables

| Variables | Where | Example |
|---|---|---|
| `fault.name="fault_name"` | `fault_name` is the name of the fault listed in the runtime errors table; it is the last part of the fault code. | `fault.name Matches "SourceUnavailable"` |
| `jsonattack.policy_name.failed` | `policy_name` is the user-specified name of the policy that threw the fault. | `jsonattack.JTP-SecureRequest.failed = true` |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/json-threat-protection-policy (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/troubleshoot/policies/runtime/jsonthreatprotection-errors (retrieved 2026-11-30; the runtime error table links there for fixes)
- Source: https://github.com/apigee/api-platform-samples/tree/master/schemas/policy (retrieved 2026-11-30; the source points there for the most recent policy schemas)
- Limits: all settings are optional; an element that is omitted or set to a negative integer enforces no limit, so tune the settings against your service requirements. A non-JSON `Content-Type` skips the policy.
- Corrected from the official docs: the fault rule's outer condition `jsonattack.JPT-SecureRequest.failed` names no policy on this page; it now uses `jsonattack.JSON-Threat-Protection-1.failed` for the policy defined above. Replace it with the name of the JSONThreatProtection policy you handle.
- Source inconsistency: the example error response uses both `JPT-SecureRequest` and `JTP-SecureRequest` for the same policy, and the fault variables example uses `JTP-SecureRequest`; these are copied as written.
- Distance: related policies are the JSONtoXML, XMLThreatProtection and RegularExpressionProtection policy pages of `gcp-apigee`; Cloud Armor request filtering is in `gcp-security`.

## Related

- [JSONtoXML policy](https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/json-xml-policy)
- [XMLThreatProtection policy](https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/xml-threat-protection-policy)
- [RegularExpressionProtection policy](https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/regular-expression-protection)
