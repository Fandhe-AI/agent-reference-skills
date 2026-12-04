---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_understand-action-summary.html
---

# Action summary (list of resources)

## Signature / Usage

Policies are summarized in three tables: the [policy summary](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_understand-policy-summary.html), the [service summary](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_understand-service-summary.html), and the action summary. The *action summary* table includes a list of resources and the associated conditions that apply to the chosen action.

To view an action summary for each action that grants permissions, choose the link in the service summary. The action summary table includes details about the resource, including its **Region** and **Account**. You can also view the conditions that apply to each resource. This shows you conditions that apply to some resources but not others.

### Understanding the elements of an action summary

The example below is the action summary for the `PutObject` (Write) action from the Amazon S3 service summary (see [Service summary (list of actions)](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_understand-service-summary.html)). For this action, the policy defines multiple conditions on a single resource.

![Action summary dialog image.](https://docs.aws.amazon.com/IAM/latest/UserGuide/images/policies-summary-resource-dialog.png)

The action summary page includes the following information:

1. Choose **JSON** to see additional details about the policy, such as viewing the multiple conditions that are applied to the actions. (If you are viewing the action summary for an inline policy that is attached directly to a user, the steps differ. To access the JSON policy document in that case, you must close the action summary dialog box and return to the policy summary.)

1. To view the summary for a specific resource, type keywords into the **Search** box to reduce the list of available resources.

1. Next to the **Actions** back arrow appears the name of the service and action in the format `action name action in service` (in this case **PutObject action in S3**). The action summary for this service includes the list of resources that are defined in the policy.

1. **Resource** – This column lists the resources that the policy defines for the chosen service. In this example, the **PutObject** action is allowed on all object paths, but on only the `developer_bucket` Amazon S3 bucket resource. Depending on the information that the service provides to IAM, you might see an ARN such as `arn:aws:s3:::developer_bucket/*`, or you might see the defined resource type, such as `BucketName = developer_bucket, ObjectPath = All`.

1. **Region** – This column shows the Region in which the resource is defined. Resources can be defined for all Regions, or a single Region. They cannot exist in more than one specific Region.
   - **All regions** – The actions that are associated with the resource apply to all Regions. In this example, the action belongs to a global service, Amazon S3. Actions that belong to global services apply to all Regions.
   - Region text – The actions associated with the resource apply to one Region. For example, a policy can specify the `us-east-2` Region for a resource.

1. **Account** – This column indicates whether the services or actions associated with the resource apply to a specific account. Resources can exist in all accounts or a single account. They cannot exist in more than one specific account.
   - **All accounts** – The actions that are associated with the resource apply to all accounts. In this example, the action belongs to a global service, Amazon S3. Actions that belong to global services apply to all accounts.
   - **This account** – The actions that are associated with the resource apply only in the current account..
   - Account number – The actions that are associated with the resource apply to one account (one that you are not currently logged in to). For example, if a policy specifies the `123456789012` account for a resource, then the account number appears in the policy summary.

1. **Request condition** – This column shows whether the actions that are associated with the resource are subject to conditions. This example includes the `s3:x-amz-acl = public-read` condition. To learn more about those conditions, choose **JSON** to review the JSON policy document.

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_policy-summary-examples.html

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "FullAccess",
            "Effect": "Allow",
            "Action": ["s3:*"],
            "Resource": ["*"]
        },
        {
            "Sid": "DenyCustomerBucket",
            "Action": ["s3:*"],
            "Effect": "Deny",
            "Resource": ["arn:aws:s3:::customer", "arn:aws:s3:::customer/*" ]
        }
    ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_understand-action-summary.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_understand-action-summary.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_policy-summary-examples.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed. The page explains the action summary of an Amazon S3 action, and the borrowed policy is an example with Amazon S3 statements.
- The console screenshots of the source page are kept as image links to docs.aws.amazon.com; the overview diagram at the top is not reproduced. The text that refers to them is kept as in the source.
- Caution: the borrowed policy allows `"s3:*"` on `"Resource": ["*"]` (with a `Deny` for the `customer` bucket); it is an intentionally broad official example for demonstrating policy summaries and should be narrowed for real use.

## Related

- [access-management](./README.md)
- [Policy summary (list of services)](./access-policies-understand-policy-summary.md)
- [Service summary (list of actions)](./access-policies-understand-service-summary.md)
- [View action summaries](./access-policies-view-action-summary.md)
