---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/cross-account-integration-considerations.html
---

# Cross-account integration considerations with CMK

## Signature / Usage

When you attempt to integrate from DynamoDB to Amazon Redshift, the initial action is launched from Amazon Redshift. Without the proper permissions, this action could result in a silent failure. The following sections detail the permissions required for this cross-account integration.

### Required AWS KMS policies and permissions

Replace the following placeholders in the examples:

- `111122223333`: The AWS account ID where Amazon Redshift is hosted
- `444455556666`: The AWS account ID where DynamoDB is hosted
- `REDSHIFT_ROLE_NAME`: The IAM role name used by Amazon Redshift
- `REGION`: The AWS Region where your resources are located
- `TABLE_NAME`: The name of your DynamoDB table
- `KMS_KEY_ID`: The ID of your KMS key

#### KMS key policy in the DynamoDB account

The following AWS KMS key policy enables cross-account access between your DynamoDB and Amazon Redshift services. In this example, account 444455556666 contains the DynamoDB table and AWS KMS key, while account 111122223333 contains the Amazon Redshift cluster that needs access to decrypt the data.

##### JSON

Adapted (not in the official docs): the source key policy allowed only the Redshift IAM role to decrypt; this example adds the `AllowRedshiftDecryptSourceTable` statement granting `kms:Decrypt` to the service principal `redshift.amazonaws.com` with `aws:SourceAccount` / `aws:SourceArn` conditions, as zero-ETL requires.

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "Enable IAM User Permissions",
            "Effect": "Allow",
            "Principal": {
                "AWS": "arn:aws:iam::444455556666:root"
            },
            "Action": "kms:*",
            "Resource": "*"
        },
        {
            "Sid": "Allow Redshift to use the key",
            "Effect": "Allow",
            "Principal": {
                "AWS": "arn:aws:iam::111122223333:role/REDSHIFT_ROLE_NAME"
            },
            "Action": [
                "kms:Decrypt",
                "kms:DescribeKey",
                "kms:GenerateDataKey",
                "kms:GenerateDataKeyWithoutPlaintext"
            ],
            "Resource": "*"
        },
        {
            "Sid": "AllowRedshiftDecryptSourceTable",
            "Effect": "Allow",
            "Principal": {
                "Service": "redshift.amazonaws.com"
            },
            "Action": "kms:Decrypt",
            "Resource": "*",
            "Condition": {
                "StringEquals": {
                    "aws:SourceAccount": "111122223333"
                },
                "ArnEquals": {
                    "aws:SourceArn": "arn:aws:redshift:*:111122223333:integration:*"
                }
            }
        }
    ]
}
```

#### IAM Policy for the Amazon Redshift role (in Amazon Redshift account)

The following IAM policy allows a Amazon Redshift service to access DynamoDB tables and their associated AWS KMS encryption keys in a cross-account scenario. In this example, account 444455556666 contains the DynamoDB resources and AWS KMS keys that the Amazon Redshift service needs to access.

##### JSON

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "AllowDynamoDBAccess",
            "Effect": "Allow",
            "Action": [
                "dynamodb:DescribeTable",
                "dynamodb:BatchGetItem",
                "dynamodb:Scan",
                "dynamodb:Query",
                "dynamodb:BatchGetItem",
                "dynamodb:GetItem",
                "dynamodb:GetRecords",
                "dynamodb:GetShardIterator",
                "dynamodb:DescribeStream",
                "dynamodb:ListStreams"
            ],
            "Resource": [
                "arn:aws:dynamodb:*:444455556666:table/TABLE_NAME",
                "arn:aws:dynamodb:*:444455556666:table/TABLE_NAME/stream/*"
            ]
        },
        {
            "Sid": "AllowKMSAccess",
            "Effect": "Allow",
            "Action": [
                "kms:Decrypt",
                "kms:DescribeKey",
                "kms:GenerateDataKey",
                "kms:GenerateDataKeyWithoutPlaintext"
            ],
            "Resource": "arn:aws:kms:us-east-1:444455556666:key/KMS_KEY_ID"
        }
    ]
}
```

#### Trust relationship for the Amazon Redshift role

##### JSON

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Principal": {
                "Service": "redshift.amazonaws.com"
            },
            "Action": "sts:AssumeRole"
        }
    ]
}
```

#### DynamoDB Table policy (if using resource-based policies)

If you create an integration where your DynamoDB table and Amazon Redshift data warehouse are in different AWS accounts, you will need to manually apply the following resource policy on your DynamoDB table.

##### JSON

Adapted (not in the official docs): the source's table policy named the Redshift IAM role as principal and listed read/stream actions; this example uses the zero-ETL form with the service principal `redshift.amazonaws.com`, `aws:SourceAccount` / `aws:SourceArn` conditions, and `ExportTableToPointInTime`, `DescribeTable` and `DescribeExport`.

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "AllowRedshiftZeroETLDescribeAndExport",
            "Effect": "Allow",
            "Principal": {
                "Service": "redshift.amazonaws.com"
            },
            "Action": [
                "dynamodb:ExportTableToPointInTime",
                "dynamodb:DescribeTable"
            ],
            "Resource": "arn:aws:dynamodb:*:444455556666:table/TABLE_NAME",
            "Condition": {
                "StringEquals": {
                    "aws:SourceAccount": "111122223333"
                },
                "ArnEquals": {
                    "aws:SourceArn": "arn:aws:redshift:*:111122223333:integration:*"
                }
            }
        },
        {
            "Sid": "AllowRedshiftZeroETLDescribeExport",
            "Effect": "Allow",
            "Principal": {
                "Service": "redshift.amazonaws.com"
            },
            "Action": "dynamodb:DescribeExport",
            "Resource": "arn:aws:dynamodb:*:444455556666:table/TABLE_NAME/export/*",
            "Condition": {
                "StringEquals": {
                    "aws:SourceAccount": "111122223333"
                },
                "ArnEquals": {
                    "aws:SourceArn": "arn:aws:redshift:*:111122223333:integration:*"
                }
            }
        }
    ]
}
```

### Important considerations

1. Ensure the KMS key is in the same region as your DynamoDB table.

1. The KMS key must be a customer managed key (CMK), not an AWS managed key.

1. If you're using DynamoDB global tables, configure permissions for all relevant regions.

1. Consider adding condition statements to restrict access based on VPC endpoints or IP ranges.

1. For enhanced security, consider using `aws:PrincipalOrgID` condition to restrict access to your organization.

1. Monitor KMS key usage through CloudTrail and CloudWatch metrics.

### Integrating with Amazon Redshift

Amazon Redshift is a fast, fully managed, petabyte-scale data warehouse service that makes it simple and cost-effective to efficiently analyze all your data using your existing business intelligence tools.

DynamoDB and Amazon Redshift can be used together to address different data storage and processing needs within an application or data ecosystem.

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/cross-account-integration-considerations.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/cross-account-integration-considerations.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/RedshiftforDynamoDB.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/RedshiftforDynamoDB.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20): merged as "Integrating with Amazon Redshift" (decision 2026-12-02).
- Omitted: the "Topics" link list and the sentence that introduces it in the merged page (the category README lists the pages).
- The key policy and the other policies are intentionally broad examples (`"Action": "kms:*"` for the account root, `"Resource": "*"` in the key policy). In a key policy `"Resource": "*"` refers to the key itself. Narrow the principals, actions and resources for real use.
- `111122223333` and `444455556666` are the page's own placeholder account IDs; replace them and the other placeholders with your own values.
- The page requires a customer managed key (CMK), not an AWS managed key; the zero-ETL page of this category likewise states that Amazon managed encryption is not supported for the source table.
- Corrected from the official docs: the source's DynamoDB table policy named the Redshift IAM role as principal and listed read/stream actions (`Scan`, `Query`, `GetRecords`, ...) without `dynamodb:ExportTableToPointInTime` / `dynamodb:DescribeExport`. It is replaced with the policy form of the zero-ETL page of this category (`redshiftfordynamodb-zero-etl`, sourced from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/RedshiftforDynamoDB-zero-etl.html, retrieved 2026-12-02): service principal `redshift.amazonaws.com`, `aws:SourceAccount` / `aws:SourceArn` conditions, and `ExportTableToPointInTime`, `DescribeTable` and `DescribeExport`. The region is left as `*` and the table name as a placeholder. The source's sentence introducing the policy ("The following resource-based policy allows a Amazon Redshift service in account 111122223333 to access DynamoDB tables and Streams in account 444455556666. Attach this policy to your DynamoDB table to enable cross-account access.") is replaced with the zero-ETL page's sentence introducing that policy.
- Corrected from the official docs: the source's KMS key policy allowed only the Redshift IAM role to decrypt. Zero-ETL exports are performed by the service principal, so the `AllowRedshiftDecryptSourceTable` statement (`kms:Decrypt` for `redshift.amazonaws.com` with `aws:SourceAccount` / `aws:SourceArn` conditions) is added, matching the "Encryption key permissions" step of the zero-ETL page of this category (`redshiftfordynamodb-zero-etl`).
- The `Action` list of the IAM policy for the Amazon Redshift role contains `dynamodb:BatchGetItem` twice; the source lists it twice as well, and the example is kept verbatim.
- Distance line: IAM policy syntax and AWS KMS key policies in general are covered by the `aws-iam` skill.

## Related

- [using-dynamodb-with-other-aws-services](./README.md)
- [redshiftfordynamodb-zero-etl](./redshiftfordynamodb-zero-etl.md)
- [redshiftfordynamodb-copy-data](./redshiftfordynamodb-copy-data.md)
