---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/abac-enable-ddb.html
---

# Enabling ABAC in DynamoDB

## Signature / Usage

For most of the AWS accounts, ABAC is enabled by default. Using the [DynamoDB console](https://console.aws.amazon.com/dynamodb/), you can confirm if ABAC is enabled for your account. To do this, make sure that you open the DynamoDB console with a role that has the [dynamodb:GetAbacStatus](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/abac-enable-ddb.html#required-permissions-abac) permission. Then, open the **Settings** page of the DynamoDB console.

Each AWS Region has its own ABAC setting, so check the **Settings** page in each Region that you use.

If you don’t see the **Attribute-based access control** card or if the card displays a status of **On**, it means ABAC is enabled for your account. However, if you see the **Attribute-based access control** card with a status of **Off**, as shown in the following image, ABAC isn’t enabled for your account.

### Attribute-based access control – not enabled

ABAC isn't enabled for AWS accounts for which tag-based conditions specified in their identity-based policies or other policies still need to be audited. If ABAC isn't enabled for your account, the tag-based conditions in your policies that are intended to act on DynamoDB tables or indexes are evaluated as if no tags are present for your resources or API requests. When ABAC is enabled for your account, the tag-based conditions in the policies of your account are evaluated considering the tags attached to your tables or API requests.

When you enable ABAC, a condition that requires a tag might start to match. A condition that checks for a missing tag (for example, one that uses the `Null` condition operator set to `true`) might stop matching. These changes can allow previously denied requests and deny previously allowed requests.

To enable ABAC for your account, we recommend that you first audit your policies as described in the [Policy audit](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/abac-enable-ddb.html#policy-audit-for-abac) section. Then, include the [required permissions for ABAC](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/abac-enable-ddb.html#required-permissions-abac) in your IAM policy. Finally, perform the steps described in [Enabling ABAC in console](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/abac-enable-ddb.html#abac-enable-console) to enable ABAC for your account in the current Region. After you enable ABAC, you can opt out within the next seven calendar days of opting in.

### Auditing your policies before enabling ABAC

Before you enable ABAC, audit the policies that apply to requests to your DynamoDB tables and indexes. Use the following checklist to find tag-based conditions that might affect access:

- Search for the `aws:ResourceTag/` and `aws:RequestTag/` prefixes and the `aws:TagKeys` condition key. Use a case-insensitive search because IAM accepts condition key names in any capitalization.
- Check for statements that apply these conditions to DynamoDB tables, their indexes, or the `dynamodb:CreateTable`, `dynamodb:TagResource`, and `dynamodb:UntagResource` actions. Indexes use their table's tags. Include statements that use wildcards in the `Action` or `Resource` element, or that use `NotAction` or `NotResource`.
- Check identity-based policies for IAM principals in your account, and for principals in other accounts that access your tables. Also check permissions boundaries, session policies, resource-based policies attached to your tables, service control policies, resource control policies, and VPC endpoint policies.

For examples of how tag-based conditions work before and after you enable ABAC, see [Examples for using ABAC with DynamoDB tables and indexes](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/abac-example-use-cases.html).

### IAM permissions required to enable ABAC

You need the `dynamodb:UpdateAbacStatus` permission to enable ABAC for your account in the current Region. To confirm if ABAC is enabled for your account, you must also have the `dynamodb:GetAbacStatus` permission. With this permission, you can view the ABAC status for your account in the current Region. You need these permissions in addition to the permission needed for accessing the DynamoDB console.

The following IAM policy grants the permission to enable ABAC and view its status for an account in the current Region.

Adapted (not in the official docs): removed the stray `&TCX5-2025-waiver;` entity after `Version` so the policy is valid JSON.

```json
{
"Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "dynamodb:UpdateAbacStatus",
                "dynamodb:GetAbacStatus"
             ],
            "Resource": "*"
        }
    ]
}
```

### Enabling ABAC in console

1. Sign in to the AWS Management Console and open the DynamoDB console at [https://console.aws.amazon.com/dynamodb/](https://console.aws.amazon.com/dynamodb/).

1. From the top navigation pane, choose the Region for which you want to enable ABAC.

1. On the left navigation pane, choose **Settings**.

1. On the **Settings** page, do the following:

   1. In the **Attribute-based access control** card, choose **Enable**.

   1. In the **Confirm attribute-based access control setting** box, choose **Enable** to confirm your choice.

      This enables ABAC for the current Region and the **Attribute-based access control** card shows the status of **On**.

      If you want to opt out after enabling ABAC on the console, you can do so within the next seven calendar days of opting in. To opt out, choose **Disable** in the **Attribute-based access control** card on the **Settings** page.

      > [!NOTE]
      > Updating the status of ABAC is an asynchronous operation. If the tags in your policies aren't evaluated right away, you might need to wait for some time because the application of the changes is eventually consistent.

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/abac-enable-ddb.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/abac-enable-ddb.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Adapted from the official docs: the source twin leaves a stray `&TCX5-2025-waiver;` after `"Version": "2012-10-17",` in the policy JSON; it is removed here.

## Related

- [Using attribute-based access control with DynamoDB](./attribute-based-access-control.md)
- [Get started with ABAC for DynamoDB tables and indexes](./abac-implementation-ddb-tables.md)
- [security](./README.md)
