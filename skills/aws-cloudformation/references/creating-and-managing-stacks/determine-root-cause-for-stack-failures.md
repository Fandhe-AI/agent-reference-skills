---
source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/determine-root-cause-for-stack-failures.html
---

# Determine the cause of a stack failure

## Signature / Usage

If your stack creation fails, CloudFormation can help you to determine the event that is likely the root cause for the stack failure. Depending on the scenario and your permissions, AWS CloudTrail events may be able to provide further details about the root cause in case the provided **Status reason** in **Events** is not clear.

**To determine the root cause of a stack failure**

1. Open the CloudFormation console at [https://console.aws.amazon.com/cloudformation](https://console.aws.amazon.com/cloudformation/).

1. On the **Stacks** page, choose the failed stack.

1. Choose the **Events** tab.

1. Choose **Detect root cause**. CloudFormation will analyze the failure and indicate the event that is the likely the cause for the failure by adding a **Likely root cause** label to the specific event **Status**. See **Status reason** for further explanation of the status in the CloudFormation console.

1. Choose the failed **Status** with the **Likely root cause** label to learn more about the cause of the failure. Depending on the scenario and your permissions, you may be able to review a detailed CloudTrail event. These are the following potential outcomes of choosing the **Status**
   - CloudTrail events related to this issue are available and may help with resolution. View CloudTrail events.
   - We couldn't find any CloudTrail events related to this issue that could help with resolution.
   - Your current permissions do not allow access to view CloudTrail events. Learn more.
   - In the process of checking for available CloudTrail events, check back in a few minutes.
   - An error occurred while fetching the CloudTrail events. For manual inspection, visit the CloudTrail console.

1. If the provided reason in **Status reason** isn't clear, and the root cause displays a link to the CloudTrail console, open the link to view the event to find a detailed root cause.

For more information on CloudTrail events, see [Understanding CloudTrail events](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-events.html) and [CloudTrail record contents](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-event-reference-record-contents.html).

For more information on CloudTrail event history, see [Working with CloudTrail Event history](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/view-cloudtrail-events.html).

> [!NOTE]
> Nested stacks don't support **Detect root cause**.

Snippet taken from https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/view-stack-events-by-operation.html

```
aws cloudformation describe-events \
  --operation-id {{1c211b5a-4538-4dc9-bfed-e07734371e57}} \
  --filter FailedEvents=true
```

## Notes

- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/determine-root-cause-for-stack-failures.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/determine-root-cause-for-stack-failures.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Snippet taken from https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/view-stack-events-by-operation.html (retrieved 2026-12-02): Filtering stack events down to the failed events.

## Related

- [Creating and managing stacks](./README.md)
- [View CloudFormation stack events](./view-stack-events.md)
- [View stack events by operation](./view-stack-events-by-operation.md)
- [Choose how to handle failures when provisioning resources](./stack-failure-options.md)
