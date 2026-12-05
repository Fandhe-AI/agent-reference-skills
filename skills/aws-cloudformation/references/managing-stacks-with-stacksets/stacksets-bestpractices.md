---
source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-bestpractices.html
---

# Best practices for using CloudFormation StackSets

## Signature / Usage

This section describes the best practices for defining a StackSet template, creating or adding stacks to a StackSet, or updating a StackSet.

If you are new to CloudFormation, review the [CloudFormation best practices](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/best-practices.html) topic for more recommendations that can help you use CloudFormation more effectively and securely.

### Defining the template
- Define the template that you want to standardize in multiple accounts, within multiple regions.
- As you create the template, be sure that global resources (such as IAM roles and Amazon S3 buckets) do not have naming conflicts when they are created in more than one region in the same account.
- A StackSet has a single template and parameter set. The same stack is created in all accounts that are associated with a StackSet. As you author your templates, make them granular enough to allow you a good balance of control and standardization.
- We recommend that you store your template in an Amazon S3 bucket.

### Creating or adding stacks to the StackSet
- Verify that adding stack instances to your initial StackSet works before you add larger numbers of stack instances to your StackSet.
- Choose the deployment (rollout) options that work for your use case.
  - For a more conservative deployment, set **Maximum Concurrent Accounts** to 1, and **Failure Tolerance** to 0. Set your lowest-impact region to be first in the **Region Order** list. Start with one region.
  - For a faster deployment, increase the values of **Maximum Concurrent Accounts** and **Failure Tolerance** as needed.
- Operations on StackSets depend on how many stack instances are involved, and can take significant time.

### Updating stacks in a StackSet
- By default, updating a StackSet updates all stack instances. If you have 20 accounts each in two regions, you will have 40 stack instances, and all will be updated when you update the StackSet.

  For StackSets with a large number of stack instances, we recommend that to test the updated version of a template, you selectively update the stack instances in a few test accounts before updating all stack instances.
- To get more granular control over updating individual stacks within your StackSet, plan to create multiple StackSets.
- Updating a StackSet that contains a large number of stacks can take significant time. With the Inactive execution configuration, only one operation is permitted at a time on a StackSet. With the Active execution configuration, non-conflicting operations run concurrently and conflicting operations are queued. Plan your updates so you are not blocked from performing other operations on the StackSet.

Snippet taken from https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-getting-started-create-self-managed.html

```
aws cloudformation create-stack-instances \
  --stack-set-name {{my-stackset}} \
  --accounts {{account_ID_1 account_ID_2}} \
  --regions {{us-west-2 us-east-1}} \
  --operation-preferences {{MaxConcurrentCount=1,FailureToleranceCount=0}}
```

## Notes

- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-bestpractices.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-bestpractices.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Corrected from the official docs: the source says "In this release, only one operation is permitted at a time on a StackSet."; the AWS CloudFormation API Reference for ManagedExecution (https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_ManagedExecution.html, retrieved 2026-12-04) says that when `Active` is true "CloudFormation performs non-conflicting operations concurrently and queues conflicting operations", and when false (default) "StackSets performs one operation at a time in request order". `./stacksets-getting-started.md` and `./stacksets-getting-started-create-self-managed.md` describe the same **Active** execution configuration, and `../overview/cloudformation-limits.md` lists StackSets queued operations (10,000 operations).
- Snippet taken from https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-getting-started-create-self-managed.html (retrieved 2026-12-02): the `create-stack-instances` command uses `MaxConcurrentCount=1,FailureToleranceCount=0`, the conservative deployment settings recommended on this page; the page itself has no code.

## Related

- [managing-stacks-with-stacksets](./README.md)
- [Service-managed stack import for CloudFormation StackSets](./service-managed-import.md)
- [Troubleshooting CloudFormation StackSets](./stacksets-troubleshooting.md)
