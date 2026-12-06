---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/AutoScaling.Console.html
---

# Using the AWS Management Console with DynamoDB auto scaling

## Signature / Usage

When you use the AWS Management Console to create a new table, Amazon DynamoDB auto scaling is enabled for that table by default. You can also use the console to enable auto scaling for existing tables, modify auto scaling settings, or disable auto scaling.

> [!NOTE]
> For more advanced features like setting scale-in and scale-out cooldown times, use the AWS Command Line Interface (AWS CLI) to manage DynamoDB auto scaling. For more information, see [Using the AWS CLI to manage DynamoDB auto scaling](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/AutoScaling.CLI.html).

### Before you begin: Granting user permissions for DynamoDB auto scaling

In AWS Identity and Access Management (IAM), the AWS managed policy `AmazonDynamoDBFullAccess` provides the required permissions for using the DynamoDB console. However, for DynamoDB auto scaling, users require additional permissions.

> [!IMPORTANT]
> To delete an auto scaling-enabled table, `application-autoscaling:*` permissions are required. The AWS managed policy `AmazonDynamoDBFullAccess` includes the individual actions `application-autoscaling:DeleteScalingPolicy`, `application-autoscaling:DeregisterScalableTarget`, `application-autoscaling:DescribeScalableTargets`, `application-autoscaling:DescribeScalingActivities`, `application-autoscaling:DescribeScalingPolicies`, `application-autoscaling:PutScalingPolicy`, and `application-autoscaling:RegisterScalableTarget`, not `application-autoscaling:*`.

To set up a user for DynamoDB console access and DynamoDB auto scaling, create a role and add the **AmazonDynamoDBFullAccess** policy to that role. Then assign the role to a user.

### Creating a new table with auto scaling enabled

> [!NOTE]
> DynamoDB auto scaling requires the presence of a service-linked role (`AWSServiceRoleForApplicationAutoScaling_DynamoDBTable`) that performs auto scaling actions on your behalf. This role is created automatically for you. For more information, see [Service-linked roles for Application Auto Scaling](https://docs.aws.amazon.com/autoscaling/application/userguide/application-auto-scaling-service-linked-roles.html) in the*Application Auto Scaling User Guide*.

**To create a new table with auto scaling enabled**

1. Open the DynamoDB console at [https://console.aws.amazon.com/dynamodb/](https://console.aws.amazon.com/dynamodb/).

1. Choose **Create table**.

1. On the **Create table** page, enter the **Table name** and primary key details.

1. If you choose **Default settings**, auto scaling is enabled in the new table.

   Otherwise, choose **Customize settings** and do the following to specify custom settings for the table:

   1. For **Table class**, keep the default selection of **DynamoDB Standard**.

   1. For **Read/write capacity settings**, keep the default selection of **Provisioned**, then do the following:

      1. For **Read capacity**, make sure **Auto scaling** is set to **On**.

      1. For **Write capacity**, make sure **Auto scaling** is set to **On**.

      1. For **Read capacity** and **Write capacity**, set your desired scaling policy for the table and, optionally, all global secondary indexes of the table.
         - **Minimum capacity units** – Enter your lower boundary for the auto scaling range.
         - **Maximum capacity units** – Enter your upper boundary for the auto scaling range.
         - **Target utilization** – Enter your target utilization percentage for the table.
> [!NOTE]
> If you create a global secondary index for the new table, the index's capacity at time of creation will be the same as your base table's capacity. You can change the index's capacity in the table's settings after you create the table.

1. Choose **Create table**. This creates your table with the auto scaling parameters you specified.

### Enabling DynamoDB auto scaling on existing tables

> [!NOTE]
> DynamoDB auto scaling requires the presence of a service-linked role (`AWSServiceRoleForApplicationAutoScaling_DynamoDBTable`) that performs auto scaling actions on your behalf. This role is created automatically for you. For more information, see [Service-linked roles for Application Auto Scaling](https://docs.aws.amazon.com/autoscaling/application/userguide/application-auto-scaling-service-linked-roles.html).

**To enable DynamoDB auto scaling for an existing table**

1. Open the DynamoDB console at [https://console.aws.amazon.com/dynamodb/](https://console.aws.amazon.com/dynamodb/).

1. In the navigation pane on the left side of the console, choose **Tables**.

1. Choose the table on which you want to enable auto scaling, and then do the following:

   1. Choose the **Additional settings** tab.

   1. In the **Read/write capacity** section, choose **Edit**.

   1. In the **Capacity mode** section, choose **Provisioned**.

   1. In the **Table capacity** section, set **Auto scaling** to **On** for **Read capacity**, **Write capacity**, or both. For each of these, set your desired scaling policy for the table and, optionally, all global secondary indexes of the table.
      - **Minimum capacity units** – Enter your lower boundary for the auto scaling range.
      - **Maximum capacity units** – Enter your upper boundary for the auto scaling range.
      - **Target utilization** – Enter your target utilization percentage for the table.
      - **Use the same capacity read/write capacity settings for all global secondary indexes** – Choose whether global secondary indexes should use the same auto scaling policy as the base table.
> [!NOTE]
> For best performance, we recommend that you enable **Use the same read/write capacity settings for all global secondary indexes**. This option allows DynamoDB auto scaling to uniformly scale all the global secondary indexes on the base table. This includes existing global secondary indexes, and any others that you create for this table in the future.
> With this option enabled, you can't set a scaling policy on an individual global secondary index.

1. When the settings are as you want them, choose **Save**.

### Viewing auto scaling activities on the console

As your application drives read and write traffic to your table, DynamoDB auto scaling dynamically modifies the table's throughput settings. Amazon CloudWatch keeps track of provisioned and consumed capacity, throttled events, latency, and other metrics for all of your DynamoDB tables and secondary indexes.

To view these metrics in the DynamoDB console, choose the table that you want to work with and choose the **Monitor** tab. To create a customizable view of table metrics, select **View all in CloudWatch**.

### Modifying or disabling DynamoDB auto scaling settings

You can use the AWS Management Console to modify your DynamoDB auto scaling settings. To do this, go to the **Additional settings** tab for your table, and choose **Edit** in the **Read/write capacity** section. For more information about these settings, see [Enabling DynamoDB auto scaling on existing tables](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/AutoScaling.Console.html#AutoScaling.Console.ExistingTable).

Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/AutoScaling.CLI.html

```
aws application-autoscaling put-scaling-policy \
    --service-namespace dynamodb \
    --resource-id "table/TestTable" \
    --scalable-dimension "dynamodb:table:WriteCapacityUnits" \
    --policy-name "MyScalingPolicy" \
    --policy-type "TargetTrackingScaling" \
    --target-tracking-scaling-policy-configuration file://scaling-policy.json
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/AutoScaling.Console.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/AutoScaling.Console.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/AutoScaling.CLI.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed because the page describes the console procedure for auto scaling and the borrowed command creates the same target tracking scaling policy with the AWS CLI.
- Corrected from the official docs: the source says "managed policy `DynamoDBFullAccess`"; it appears twice (in the permissions paragraph and in the Important callout), and the AWS Managed Policy Reference https://docs.aws.amazon.com/aws-managed-policy/latest/reference/AmazonDynamoDBFullAccess.html (retrieved 2026-12-06) shows that the AWS managed policy is named `AmazonDynamoDBFullAccess` (ARN `arn:aws:iam::aws:policy/AmazonDynamoDBFullAccess`, "Provides full access to Amazon DynamoDB via the AWS Management Console."), the same name that the source uses in the next paragraph.
- Corrected from the official docs: the source says "The AWS managed policy `DynamoDBFullAccess` includes such permissions."; the JSON policy document of `AmazonDynamoDBFullAccess` (policy version v15) at https://docs.aws.amazon.com/aws-managed-policy/latest/reference/AmazonDynamoDBFullAccess.html (retrieved 2026-12-06) grants the seven individual `application-autoscaling` actions listed in the body and does not grant `application-autoscaling:*`. The first sentence of the callout (that `application-autoscaling:*` permissions are required to delete an auto scaling-enabled table) is kept as in the source.
- Caution: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ddb-security-iam.awsmanpol.html (retrieved 2026-12-06, update dated April 28, 2025) states that the `AmazonDynamoDBFullAccess` policy "has been replaced by a scoped-down policy named `AmazonDynamoDBFullAccess_v2`" and that "The `AmazonDynamoDBFullAccess` policy is deprecated and is no longer recommended". The body keeps the policy name that this page uses.
- The AWS CLI in general is covered by the aws-cli skill and the AWS SDKs by aws-sdk-js, aws-sdk-python and aws-sdk-rust; this skill covers DynamoDB only.

## Related

- [dynamodb-throughput-capacity](./README.md)
- [autoscaling](./autoscaling.md)
- [autoscaling-cli](./autoscaling-cli.md)
