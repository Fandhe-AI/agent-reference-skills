---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/RedshiftforDynamoDB-zero-etl.html
---

# DynamoDB zero-ETL integration with Amazon Redshift

## Signature / Usage

Amazon DynamoDB zero-ETL integration with Amazon Redshift enables seamless analytics on DynamoDB data without any coding. This fully-managed feature automatically replicates DynamoDB tables into an Amazon Redshift database so users can run SQL queries and analytics on their DynamoDB data without having to set up complex ETL processes. The integration works by replicating data from the DynamoDB table to the Amazon Redshift database.

To set up the integration, simply specify a DynamoDB table as the source and an Amazon Redshift database as the target. On activation, the integration exports the full DynamoDB table to populate the Amazon Redshift database. The time it takes for this initial process to complete depends on the DynamoDB table size. The zero-ETL integration then incrementally replicates updates from DynamoDB to Amazon Redshift every 15-30 minutes using DynamoDB incremental exports. This means the replicated DynamoDB data in Amazon Redshift is kept up-to-date automatically.

After it is configured, you can analyze the DynamoDB data in Amazon Redshift using standard SQL clients and tools, without impacting DynamoDB table performance. By eliminating cumbersome ETL, this zero-ETL integration provides a fast, easy way to unlock insights from DynamoDB through Amazon Redshift analytics and machine learning capabilities.

### Prerequisites before creating a DynamoDB zero-ETL integration with Amazon Redshift

1. You must have your source DynamoDB table and target Amazon Redshift cluster created before creating an integration. This information is covered in [Step 1: Configuring a source DynamoDB table](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/RedshiftforDynamoDB-zero-etl-getting-started.html#RedshiftforDynamoDB-zero-etl-getting-started-configuring) and [Step 2: Creating an Amazon Redshift data warehouse](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/RedshiftforDynamoDB-zero-etl-getting-started.html#RedshiftforDynamoDB-zero-etl-getting-started-creating).

1. A zero-ETL integration between Amazon DynamoDB and Amazon Redshift requires your source DynamoDB table to have [Point-in-time recovery (PITR)](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Point-in-time-recovery.html) enabled.

1. For **resource-based policies**, the zero-ETL integration requires a resource-based policy attached directly to your DynamoDB table. This inline policy grants the Amazon Redshift service permission to access your table data for replication. For more information about resource-based policies for DynamoDB, see [Using resource-based policies for DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/access-control-resource-based.html).

   If you create the integration where your DynamoDB table and Amazon Redshift data warehouse are in the same account, you can use the **Fix it for me** option during the create integration step to automatically apply the required resource policies to both DynamoDB and Amazon Redshift.

   If you create an integration where your DynamoDB table and Amazon Redshift data warehouse are in different AWS accounts, you will need to manually apply the following resource policy on your DynamoDB table.

   *JSON*

   ```json
   {
       "Version":"2012-10-17",
       "Statement": [
           {
               "Sid": "StatementthatallowsAmazonRedshiftservicetoDescribeTableandExportTable",
               "Effect": "Allow",
               "Principal": {
                   "Service": "redshift.amazonaws.com"
               },
               "Action": [
                   "dynamodb:ExportTableToPointInTime",
                   "dynamodb:DescribeTable"
               ],
               "Resource": "*",
               "Condition": {
                   "StringEquals": {
                       "aws:SourceAccount": "111122223333"
                   },
                   "ArnEquals": {
                       "aws:SourceArn": "arn:aws:redshift:us-east-1:111122223333:integration:*"
                   }
               }
           },
           {
               "Sid": "StatementthatallowsAmazonRedshiftservicetoDescribeExport",
               "Effect": "Allow",
               "Principal": {
                   "Service": "redshift.amazonaws.com"
               },
               "Action": "dynamodb:DescribeExport",
               "Resource": "arn:aws:dynamodb:us-east-1:111122223333:table/table-name/export/*",
               "Condition": {
                   "StringEquals": {
                       "aws:SourceAccount": "111122223333"
                   },
                   "ArnEquals": {
                       "aws:SourceArn": "arn:aws:redshift:us-east-1:111122223333:integration:*"
                   }
               }
           }
       ]
   }
   ```

   You might also need to configure the resource policy on your Amazon Redshift data warehouse. For more information, see [Configure authorization using the Amazon Redshift API](https://docs.aws.amazon.com/redshift/latest/mgmt/zero-etl-using.redshift-iam.html#zero-etl-using.resource-policies).

1. **For Identity-based policies:**

   1. The user creating the integration requires an identity-based policy that authorizes the following actions: `GetResourcePolicy`, `PutResourcePolicy`, and `UpdateContinuousBackups`.

      > [!NOTE]
      > The following policy examples will show the resource as `arn:aws:redshift{-serverless}`. This is an example to show that the arn can be either `arn:aws:redshift` or `arn:aws:redshift-serverless` depending on if your namespace is an Amazon Redshift cluster or Amazon Redshift Serverless namespace.

      *JSON*

      ```json
      {
          "Version":"2012-10-17",
          "Statement": [
              {
                  "Effect": "Allow",
                  "Action": [
                      "dynamodb:ListTables"
                  ],
                  "Resource": "*"
              },
              {
                  "Effect": "Allow",
                  "Action": [
                      "dynamodb:GetResourcePolicy",
                      "dynamodb:PutResourcePolicy",
                      "dynamodb:UpdateContinuousBackups"
                  ],
                  "Resource": [
                      "arn:aws:dynamodb:{{us-east-1}}:{{111122223333}}:table/{{table-name}}"
                  ]
              },
              {
                  "Sid": "AllowRedshiftDescribeIntegration",
                  "Effect": "Allow",
                  "Action": [
                      "redshift:DescribeIntegrations"
                  ],
                  "Resource": "*"
              },
              {
                  "Sid": "AllowRedshiftCreateIntegration",
                  "Effect": "Allow",
                  "Action": "redshift:CreateIntegration",
                  "Resource": "arn:aws:redshift:{{us-east-1}}:{{111122223333}}:integration:*"
              },
              {
                  "Sid": "AllowRedshiftModifyDeleteIntegration",
                  "Effect": "Allow",
                  "Action": [
                      "redshift:ModifyIntegration",
                      "redshift:DeleteIntegration"
                  ],
                  "Resource": "arn:aws:redshift:{{us-east-1}}:{{111122223333}}:integration:{{uuid}}"
              },
              {
                  "Sid": "AllowRedshiftCreateInboundIntegration",
                  "Effect": "Allow",
                  "Action": "redshift:CreateInboundIntegration",
                  "Resource": "arn:aws:redshift:{{us-east-1}}:{{111122223333}}:namespace:{{uuid}}"
              }
          ]
      }
      ```

   1. The user responsible for configuring the destination Amazon Redshift namespace requires an identity-based policy that authorizes the following actions: `PutResourcePolicy`, `DeleteResourcePolicy`, and `GetResourcePolicy`.

      Corrected (not in the official docs): the resource policy statement uses the namespace ARN, and the `redshift:DescribeInboundIntegrations` statement uses `"Resource": "*"` (see Notes).

      *JSON*

      ```json
      {
          "Version":"2012-10-17",
          "Statement": [
              {
                  "Effect": "Allow",
                  "Action": [
                      "redshift:PutResourcePolicy",
                      "redshift:DeleteResourcePolicy",
                      "redshift:GetResourcePolicy"
                  ],
                  "Resource": [
                      "arn:aws:redshift:{{us-east-1}}:{{111122223333}}:namespace:{{uuid}}"
                  ]
              },
              {
                  "Effect": "Allow",
                  "Action": [
                      "redshift:DescribeInboundIntegrations"
                  ],
                  "Resource": "*"
              }
          ]
      }
      ```

1. **Encryption key permissions**

   If the source DynamoDB table is encrypted using customer managed AWS KMS key, you will need to add the following policy on your KMS key. This policy allows Amazon Redshift to be able to export data from your encrypted table using your KMS key.

   ```
   {
       "Sid": "AllowRedshiftDecryptSourceTable",
       "Effect": "Allow",
       "Principal": {
           "Service": [
               "redshift.amazonaws.com"
           ]
       },
       "Action": "kms:Decrypt",
       "Resource": "*",
       "Condition": {
           "StringEquals": {
               "aws:SourceAccount": "<account>"
           },
           "ArnEquals": {
               "aws:SourceArn": "arn:aws:redshift:<region>:<account>:integration:*"
           }
       }
   }
   ```

You can also follow the steps on [Getting started with zero-ETL integrations](https://docs.aws.amazon.com/redshift/latest/mgmt/zero-etl-using.setting-up.html#zero-etl-using.redshift-iam) in the Amazon Redshift management guide to configure the permissions of the Amazon Redshift namespace.

### Limitations when using DynamoDB zero-ETL integrations with Amazon Redshift

The following general limitations apply to the current release of this integration. These limitations can change in subsequent releases.

> [!NOTE]
> In addition to the limitations below, also review the general considerations when using zero-ETL integrations see [Considerations when using zero-ETL integrations with Amazon Redshift](https://docs.aws.amazon.com/redshift/latest/mgmt/zero-etl.reqs-lims.html) in the *Amazon Redshift Management Guide*.

- The DynamoDB table and Amazon Redshift cluster need to be in the same Region.
- The source DynamoDB table must be encrypted with either an Amazon-owned or Customer-managed AWS KMS key. Amazon managed encryption is not supported for the source DynamoDB table.

### Viewing DynamoDB zero-ETL integrations with Amazon Redshift

You can view the details of a zero-ETL integration to see its configuration information and current status.

**To view the details of a zero-ETL integration in the Amazon DynamoDB console:**

1. Sign in to the AWS Management Console and open the Amazon DynamoDB console at [https://console.aws.amazon.com/dynamodbv2](https://console.aws.amazon.com/dynamodbv2).

1. In the DynamoDB console, choose **Integrations**.

1. In the **Zero-ETL integration** pane, select the zero-ETL integration you want to view.

**To view the details of a zero-ETL integration in the Amazon Redshift console:**

1. Sign in to the AWS Management Console and open the Amazon Redshift console at [https://console.aws.amazon.com/redshiftv2](https://console.aws.amazon.com/redshiftv2).

1. Follow the steps at [Viewing zero-ETL integrations](https://docs.aws.amazon.com/redshift/latest/mgmt/zero-etl-using.describing.html).

> [!NOTE]
> The possible statuses of a zero-ETL integration with Amazon Redshift are listed in [Viewing zero-ETL integrations](https://docs.aws.amazon.com/redshift/latest/mgmt/zero-etl-using.describing.html) in the *Amazon Redshift Management Guide*.

### Deleting DynamoDB zero-ETL integrations with Amazon Redshift

When you delete a zero-ETL integration, your data isn't deleted from DynamoDB or Amazon Redshift, but DynamoDB stops sending data from your source table to the Amazon Redshift target.

**To delete a zero-ETL integration**

1. Sign in to the AWS Management Console and open the Amazon DynamoDB console at [https://console.aws.amazon.com/dynamodbv2](https://console.aws.amazon.com/dynamodbv2).

1. In the DynamoDB console, choose **Integrations**.

1. In the **Zero-ETL integration** pane, select the zero-ETL integration you want to delete.

1. Choose **Manage**. This will take you to the integration details page.

1. To confirm the deletion, choose **Delete**.

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/RedshiftforDynamoDB-zero-etl.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/RedshiftforDynamoDB-zero-etl.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/RedshiftforDynamoDB-zero-etl-viewing.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/RedshiftforDynamoDB-zero-etl-viewing.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20): merged as "Viewing DynamoDB zero-ETL integrations with Amazon Redshift" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/RedshiftforDynamoDB-zero-etl-deleting.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/RedshiftforDynamoDB-zero-etl-deleting.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20): merged as "Deleting DynamoDB zero-ETL integrations with Amazon Redshift" (decision 2026-12-02).
- Omitted: the "Topics" link list of the source page (the category README and the Related list cover the pages).
- The `{{...}}` values in the policies are placeholders of the source page and are kept as written; `111122223333` is the page's own placeholder account ID, and `<account>` / `<region>` in the KMS statement must be replaced with your own values.
- Corrected from the official docs: in the identity-based policy of the destination namespace, the `redshift:DescribeInboundIntegrations` statement uses `"Resource": "*"` instead of the cluster ARN. The Service Authorization Reference lists no resource type for it (https://docs.aws.amazon.com/service-authorization/latest/reference/list_redshift.html, retrieved 2026-12-23), and an action with an empty resource types column must be given all resources (https://docs.aws.amazon.com/service-authorization/latest/reference/reference_policies_actions-resources-contextkeys.html, retrieved 2026-12-23).
- Corrected from the official docs: in the same policy, the statement for `redshift:PutResourcePolicy`, `redshift:DeleteResourcePolicy` and `redshift:GetResourcePolicy` uses the namespace ARN of the provisioned cluster instead of the source's `cluster:{{cluster-name}}` ARN. The Service Authorization Reference lists `namespace` as the only (required) resource type of the three actions (https://docs.aws.amazon.com/service-authorization/latest/reference/list_redshift.html, retrieved 2026-12-24), the Amazon Redshift guide states that the resource policy "is attached to the namespace of your target data warehouse" (https://docs.aws.amazon.com/redshift/latest/mgmt/zero-etl-using.redshift-iam.html, retrieved 2026-12-24), and the Amazon Aurora guide gives the ARN of a provisioned cluster target as `arn:aws:redshift:{region}:{account-id}:namespace:{{namespace-uuid}}` (https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/zero-etl.creating.html, retrieved 2026-12-24).
- The resource policy, the identity-based policy (`dynamodb:ListTables`, `redshift:DescribeIntegrations` with `"Resource": "*"`) and the KMS key policy statement (`"Resource": "*"`) are intentionally broad examples. Narrow the resources for real use; the resource policy limits access with the `aws:SourceAccount` and `aws:SourceArn` conditions, and in a key policy `"Resource": "*"` refers to the key itself.
- The source requires the source table to be encrypted with an Amazon-owned or customer managed AWS KMS key and states that Amazon managed encryption is not supported; the cross-account page of this category states that the key must be a customer managed key.
- Deleting an integration does not delete data from DynamoDB or Amazon Redshift (stated in the source).
- Distance line: IAM and AWS KMS policy syntax in general are covered by the `aws-iam` skill.

## Related

- [using-dynamodb-with-other-aws-services](./README.md)
- [redshiftfordynamodb-zero-etl-getting-started](./redshiftfordynamodb-zero-etl-getting-started.md)
- [cross-account-integration-considerations](./cross-account-integration-considerations.md)
- [pointintimerecovery-howitworks](../backup-and-restore/pointintimerecovery-howitworks.md)
