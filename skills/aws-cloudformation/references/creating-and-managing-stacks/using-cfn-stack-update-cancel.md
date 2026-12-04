---
source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-stack-update-cancel.html
---

# Cancel a stack update

## Signature / Usage

After a stack update has begun, you can cancel the stack update if the stack is still in the `UPDATE_IN_PROGRESS` state. After an update has finished, you can't cancel it. You can, however, update a stack again with any previous settings.

If you cancel a stack update, the stack is rolled back to the stack configuration that existed before initiating the stack update.

### To cancel a stack update (console)

1. Sign in to the AWS Management Console and open the CloudFormation console at [https://console.aws.amazon.com/cloudformation](https://console.aws.amazon.com/cloudformation/).

1. On the navigation bar at the top of the screen, choose the AWS Region where the stack is located.

1. On the **Stacks** page, choose the stack that's currently being updated. Its status must be `UPDATE_IN_PROGRESS`.

1. Choose **Stack actions** and then **Cancel update stack**.

1. To continue canceling the update, choose **Cancel update**. Otherwise, choose **Cancel** to resume the update.

The stack proceeds to the `UPDATE_ROLLBACK_IN_PROGRESS` state. After the update cancellation is complete, the stack is set to `UPDATE_ROLLBACK_COMPLETE`.

### To cancel a stack update (AWS CLI)

Use the command [cancel-update-stack](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/cancel-update-stack.html) to cancel an update. For more information, see [Cancel a stack update](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/service_code_examples.html#cancel-update-stack-sdk).

Snippet taken from https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/service_code_examples.html

```
aws cloudformation cancel-update-stack \
    --stack-name {{myteststack}}
```

## Notes

- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-stack-update-cancel.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-stack-update-cancel.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Snippet taken from https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/service_code_examples.html (retrieved 2026-12-02): Canceling a stack update with the AWS CLI.

## Related

- [Creating and managing stacks](./README.md)
- [Update stacks directly](./using-cfn-updating-stacks-direct.md)
- [Continue rolling back an update](./using-cfn-updating-stacks-continueupdaterollback.md)
