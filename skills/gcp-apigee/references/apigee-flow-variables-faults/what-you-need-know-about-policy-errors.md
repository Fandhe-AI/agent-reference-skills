---
source: https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/what-you-need-know-about-policy-errors
---

# Policy Errors: Structure and Variables

Structure of the default policy error response and the flow variables set when a policy error occurs. This page applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately).

## Signature / Usage

### Default error response

The system-generated message is a JSON object with an `errorcode` and a `faultstring`. The `errorcode` is `[prefix].[error_name]` (here the prefix is `steps.extractvariables` and the error name is `SourceMessageNotAvailable`).

```json
{
   "fault":{
      "detail":{
         "errorcode":"steps.extractvariables.SourceMessageNotAvailable"
      },
      "faultstring":"mymessage message is not available for ExtractVariable: ParseJsonResponse"
   }
}
```

The Policy error reference documents fault strings with place variables:

```text
VAR_NAME message is not available for ExtractVariable: POLICY_NAME
```

### Test `fault.name`

Adapted (not in the official docs): removed the stray leading `<faultrule name="VariableOfNonMsgType"></faultrule>` element so the block has one root, and the trailing space inside the Step condition.

```xml
<FaultRule name="Source Message Not Available Fault">
    <Step>
        <Name>AM-CustomErrorMessage</Name>
        <Condition>(fault.name Matches "SourceMessageNotAvailable")</Condition>
    </Step>
</FaultRule>
```

### Test the `[prefix].[policy_name].failed` flag

Adapted (not in the official docs): removed the stray leading `<faultrule name="VariableOfNonMsgType"></faultrule>` element so the block has one root, and the trailing spaces inside the conditions.

```xml
<FaultRule name="Extract Variable Faults">
    <Step>
        <Name>AM-CustomErrorMessage</Name>
        <Condition>(fault.name Matches "SourceMessageNotAvailable")</Condition>
    </Step>
    <Condition>(extractvariables.ParseJsonResponse.failed = true)</Condition>
</FaultRule>
```

### The `error` and `message` variables

```text
error.ERROR_COMPONENT = VALUE
```

```text
error.status.code = "500"
```

## Options / Props

| Variable | Description |
|---|---|
| `fault.name` | Set to the `error_name` part of the errorcode when a policy throws an error |
| `error.message` | Value of the `faultstring` attribute |
| `error.status.code` | Status code of the error (for example `"500"`) |
| `[prefix].[policy_name].failed` | `true` or `false` after a policy executes; `policy_name` is the policy's `name` attribute (not the display name) and the prefix depends on the policy type (`extractvariables` for ExtractVariables, `acl` for Access Control) |
| `error` | Only available in the error flow; can also set response headers because the response object is not available in the error flow |
| `message` | Available in the error flow and contextual: behaves as the request in a request flow and as the response in a response flow |

## Notes

- The prefix cannot always be guessed from the fault string or error code: look it up in the Policy error reference or inspect the flow variables in a trace.
- The source says `fault.name` is the value of `errorcode` and `error.message` the value of `faultstring`, while also describing `fault.name` as the `error_name` part of the errorcode; the variable table above keeps both statements.
- Corrected from the official docs: the source blocks start with `<faultrule name="VariableOfNonMsgType"></faultrule><FaultRule name=...>`, two root elements; the stray element was removed. The conditions were written with a trailing space before the closing tag (`(fault.name Matches "SourceMessageNotAvailable") </Condition>`, `(extractvariables.ParseJsonResponse.failed = true) </Condition>`); the space is removed.
- The source shows `error.message = "request message is not available for ExtractVariable: ParseJsonResponse"` across two lines; it is omitted from the fences.
- The Debug tool is covered by `gcp-apigee-ops`.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/what-you-need-know-about-policy-errors (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Policy error reference: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/error-code-reference
- Flow variables reference: https://docs.cloud.google.com/apigee/docs/api-platform/reference/variables-reference

## Related

- [fault-handling.md](./fault-handling.md)
- [flow-variables-and-conditions.md](./flow-variables-and-conditions.md)
