---
source: https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-test-progressevent.html
---

# ProgressEvent object schema

## Signature / Usage

A `ProgressEvent` is a JSON object which represents the current operation status of the handler, the current live state of the resource, and any additional resource information the handler wishes to communicate to the CloudFormation CLI. Each handler MUST communicate a progress event to the CloudFormation CLI under certain circumstances, and SHOULD communicate a progress event under others. For more information, see [Handler Communication Contract](https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-test-contract.html#resource-type-test-contract-communication).

A handler MAY use progress events on a re-invocation to continue work from where it left off. For a detailed discussion of this, see [Progress chaining, stabilization and callback pattern](https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-develop-stabilize.html).

### Syntax

Below is the syntax for the ProgressEvent object.

```json
{
    "OperationStatus": "string",
    "HandlerErrorCode": "string",
    "Message": "string",
    "CallbackContext": "string",
    "CallbackDelaySeconds": "string",
    "ResourceModel": "string",
    "ResourceModels": [
        "string"
    ],
    "NextToken": "string",
    }
```

### Properties

`OperationStatus`
Indicates whether the handler has reached a terminal state or is still computing and requires more time to complete.
Values: `PENDING` \| `IN_PROGRESS` \| `SUCCESS` \| `FAILED`
 *Required*: No

`HandlerErrorCode`
A handler error code should be provided when the event operation status is `FAILED` or `IN_PROGRESS`.
For a list of handler error codes, see [Handler Error Codes](https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-test-contract-errors.html).
 *Required*: Conditional. A handler error codes MUST be returned from the handler whenever there is a progress event with an operation status of `FAILED`.

`Message`
Information which can be shown to users to indicate the nature of a progress transition or callback delay.
 *Required*: No

`CallbackContext`
Arbitrary information which the handler can return in an event with operation status of `IN_PROGRESS`, to allow the passing through of additional state or metadata between subsequent retries. For example, to pass through a resource identifier which can be used to continue polling for stabilization.
For more detailed examples, see [Progress chaining, stabilization and callback pattern](https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-develop-stabilize.html).
*Required*: No

`CallbackDelaySeconds`
A callback will be scheduled with an initial delay of no less than the number of seconds specified.
Set this value to less than 0 to indicate no callback should be made.
*Required*: No

`ResourceModel`
Resource model returned by a `read` or `list` operation response for synchronous results, or for final response validation/confirmation by `create`, `update`, and `delete` operations.
*Required*: No

`ResourceModels`
List of resource models returned by a `list` operation response for synchronous results.
 *Required*: Conditional. Required for List handlers.

`NextToken`
Token used to request additional pages of resources from a `list` operation response.
*Required*: Conditional. Required for List handlers.

## Notes

- Source: https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-test-progressevent.html (Markdown twin https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-test-progressevent.md; retrieved 2026-12-02; guide Document history latest entry 2023-12-08)
- Layout: the source page gives these as a definition list, not a table, so they are kept verbatim in the source form under `### Properties` in `## Signature / Usage`; `## Options / Props` is used only for tables that the source page itself contains (rule of issue #1636: "Options / Props: reference tables ... Markdown tables only").
- Caution: the JSON examples are shown as in the source and are not valid JSON as written (the syntax example has a trailing comma after the last member).
- Source inconsistency: the `ResourceModel` description says the model is also used for final response validation by `delete`, but the handler contract (`resource-type-test-contract.md`) states that when the `delete` handler returns SUCCESS, the ProgressEvent MUST NOT contain a model. For a successful `delete`, omit the model; the troubleshooting page (`resource-type-troubleshooting.md`) says the same.

## Related

- [extensions](./README.md)
- [Handler error codes](./resource-type-test-contract-errors.md)
- [Progress chaining, stabilization, and callback pattern](./resource-type-develop-stabilize.md)
