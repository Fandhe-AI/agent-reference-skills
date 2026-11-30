---
source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/assert-condition-policy
---

# Assert Condition policy

The AssertCondition policy evaluates a conditional statement over flow variables in the request or response flow and stores the boolean result in the `assertcondition.policy-name.truthValue` flow variable (`true` if the condition holds, `false` otherwise) for later callouts or orchestrated logic. It is a Standard policy (deployable to any environment type). This page applies to Apigee and Apigee hybrid; Apigee Edge is documented separately.

## Signature / Usage

### Syntax

Adapted (not in the official docs): the root start tag read `<AssertCondition">` (a stray quote, contradicting the example below); written as `<AssertCondition>`.

```xml
<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<AssertCondition>
    <!-- Display name for this policy -->
    <DisplayName>DISPLAY_NAME</DisplayName>
    <!-- Assertion's condition where operators are defined -->
    <Condition>CONDITIONAL_STATEMENT</Condition>
</AssertCondition>
```

### Example

Checks that `google.dialogflow.my-prefix.claimAmount` is greater than 0 and less than 1000. With a value of 500, `assertcondition.MyAssertCondition.truthValue` is `true`; with 1200 it is `false`.

```xml
<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<AssertCondition continueOnError="false" enabled="true"
        name="MyAssertCondition">
    <DisplayName>Assert My Condition</DisplayName>
    <Condition>(google.dialogflow.my-prefix.claimAmount > 0)
                and
               (google.dialogflow.my-prefix.claimAmount LesserThan 1000)</Condition>
</AssertCondition>
```

## Options / Props

### Attributes

| Attribute | Default | Required? | Description |
|---|---|---|---|
| `name` | N/A | Required | Internal name of the policy: letters, numbers, spaces, hyphens, underscores and periods; cannot exceed 255 characters. |
| `continueOnError` | false | Optional | `false` returns an error when the policy fails; `true` continues the flow after a failure. |
| `enabled` | true | Optional | `true` enforces the policy; `false` turns it off while it stays attached. |
| `async` | false | Deprecated | This attribute is deprecated. |

### Child elements

| Element | Required? | Type | Description |
|---|---|---|---|
| `<AssertCondition>` | Required | Complex type | The policy element; no default and no parent element. Joins one or more conditions with logical operators; the result is a boolean. |
| `<Condition>` | Required | String | The condition to evaluate; no default and no child elements. |
| `<DisplayName>` | Optional | String | Custom name in the management UI proxy editor; defaults to the policy `name`. Common to all policies; no attributes or child elements. |

### Flow variables

| Variable | Description |
|---|---|
| `assertcondition.policy-name.truthValue` | `true` if the condition evaluates to true, `false` otherwise. `policy-name` distinguishes multiple AssertCondition policies. |

### Runtime errors

| Fault code | HTTP status | Cause |
|---|---|---|
| `steps.assertcondition.ConditionEvaluationFailed` | `500` | Failed to evaluate the conditional statement. There can be many reasons for this error, including incorrect values in the variables at run time. |

### Deployment errors

| Error name | Cause |
|---|---|
| `InvalidCondition` | The policy was not able to validate the conditional statement. There can be many reasons for this error, including malformed conditions or use of unsupported operators. |

### Fault variables

| Variables | Where | Example |
|---|---|---|
| `fault.name="FAULT_NAME"` | `FAULT_NAME` is the name of the fault listed in the runtime errors table; it is the last part of the fault code. | `fault.name Matches "ConditionEvaluationFailed"` |
| `AssertCondition.POLICY_NAME.failed` | `POLICY_NAME` is the user-specified name of the policy that threw the fault. | `AssertCondition.My-AssertCondition.failed = true` |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/assert-condition-policy (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the syntax block began `<AssertCondition">`; the example in the same page uses `<AssertCondition continueOnError="false" ...>`.
- Customize error messages with fault rules or the RaiseFault policy (both must check conditions with the `Condition` element).
- Left out: the generic `<DisplayName>` syntax and example blocks (`PolicyElement` placeholders).
- Distance: condition syntax and operators are in the Conditions reference (official URL below); Dialogflow is in `gcp-dialogflow`.

## Related

- [Conditions reference](https://docs.cloud.google.com/apigee/docs/api-platform/reference/conditions-reference)
- [Handling faults](https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/fault-handling)
