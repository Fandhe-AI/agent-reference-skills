---
source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/assign-message-policy
---

# AssignMessage policy error codes

Fault codes, deployment errors and fault variables set by Apigee when the AssignMessage policy triggers an error, for developing fault rules. This page applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately).

## Signature / Usage

### Example error response

For error handling, the best practice is to trap the `errorcode` part of the error response. Do not rely on the text in the `faultstring`, because it could change.

```json
{  
   "fault":{  
      "detail":{  
         "errorcode":"steps.assignmessage.VariableOfNonMsgType"
      },
      "faultstring":"AssignMessage[AM-SetResponse]: value of variable is not of type Message"
   }
}
```

### Example fault rule

Adapted (not in the official docs): the outer condition uses the `assignmessage.POLICY_NAME.failed` variable from the fault variables table (policy `AM-SetResponse`).

```xml
<FaultRule name="Assign Message Faults">
    <Step>
        <Name>AM-CustomNonMessageTypeErrorResponse</Name>
        <Condition>(fault.name Matches "VariableOfNonMsgType") </Condition>
    </Step>
    <Step>
        <Name>AM-CustomSetVariableErrorResponse</Name>
        <Condition>(fault.name = "SetVariableFailed")</Condition>
    </Step>
    <Condition>(assignmessage.AM-SetResponse.failed = true) </Condition>
</FaultRule>
```

## Options / Props

### Runtime errors

These errors can occur when the policy executes.

| Fault code | HTTP status | Cause |
|---|---|---|
| `steps.assignmessage.SetVariableFailed` | `500` | The policy was not able to set a variable. See the fault string for the name of the unresolved variable. |
| `steps.assignmessage.VariableOfNonMsgType` | `500` | The `source` attribute in the `<Copy>` element is set to a variable which is not of type message. Message type variables represent entire HTTP requests and responses; the built-in flow variables `request`, `response` and `message` are of type message. |
| `steps.assignmessage.UnresolvedVariable` | `500` | A variable specified in the AssignMessage policy is either out of scope (not available in the specific flow where the policy executes) or cannot be resolved (is not defined). |

### Deployment errors

These errors can occur when you deploy a proxy containing this policy.

| Error name | Cause |
|---|---|
| `InvalidIndex` | The index specified in the `<Copy>` and/or `<Remove>` elements of the `AssignMessage` policy is `0` or a negative number; deployment of the API proxy fails. |
| `InvalidVariableName` | The child element `<Name>` is empty or not specified in the `<AssignVariable>` element; deployment fails because there is no valid variable name to assign a value to. |
| `InvalidPayload` | A payload specified in the policy is invalid. |

### Fault variables

| Variable | Where | Example |
|---|---|---|
| `fault.name="FAULT_NAME"` | `FAULT_NAME` is the name of the fault, as listed in the Runtime errors table; the fault name is the last part of the fault code. | `fault.name Matches "UnresolvedVariable"` |
| `assignmessage.POLICY_NAME.failed` | `POLICY_NAME` is the user-specified name of the policy that threw the fault. | `assignmessage.AM-SetResponse.failed = true` |

## Notes

- Corrected from the official docs: the source's example fault rule uses `<Condition>(assignmessage.failed = true) </Condition>`, which has no policy name; the fault variables table defines `assignmessage.POLICY_NAME.failed`, so the rule uses `assignmessage.AM-SetResponse.failed` (the table's example policy name). The inner `VariableOfNonMsgType` and `SetVariableFailed` conditions are in the runtime errors table and are kept.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/assign-message-policy (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The source links the `Fix` column to troubleshooting pages for `VariableOfNonMsgType`, `UnresolvedVariable`, `InvalidIndex` and `InvalidVariableName` (runtime and deployment troubleshooting playbooks, covered by `gcp-apigee-ops`).
- Each policy type is defined by an XML schema (`.xsd`); the policy schemas are available in the `apigee/api-platform-samples` GitHub repository.
- Fault handling in general (fault rules, `continueOnError`) is described in the Apigee fault-handling guide, covered by `gcp-apigee`.
- Source inconsistency: the example fault rule uses `<Condition>(assignmessage.failed = true) </Condition>`, while the fault variables table gives `assignmessage.POLICY_NAME.failed` (for example `assignmessage.AM-SetResponse.failed = true`). The fault rule above uses the table's form (see the Corrected line).

## Related

- [assign-message-policy.md](./assign-message-policy.md)
- [assign-message-add-copy-remove.md](./assign-message-add-copy-remove.md)
- [assign-message-assign-variable.md](./assign-message-assign-variable.md)
