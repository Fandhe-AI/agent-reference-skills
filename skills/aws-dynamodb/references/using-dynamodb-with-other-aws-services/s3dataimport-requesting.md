---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/S3DataImport.Requesting.html
---

# Requesting a table import in DynamoDB

## Signature / Usage

DynamoDB import allows you to import data from an Amazon S3 bucket to a new DynamoDB table. You can request a table import using the [DynamoDB console](https://console.aws.amazon.com/), the [CLI](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/AccessingDynamoDB.html#Tools.CLI), [CloudFormation](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-dynamodb-table.html) or the [DynamoDB API.](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/Welcome.html)

If you want to use the AWS CLI, you must configure it first. For more information, see [Accessing DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/AccessingDynamoDB.html).

> [!NOTE]
> The Import Table feature interacts with multiple different AWS Services such as Amazon S3 and CloudWatch. Before you begin an import, make sure that the user or role that invokes the import APIs has permissions to all services and resources the feature depends on.
> Do not modify the Amazon S3 objects while the import is in progress, as this can cause the operation to fail or be cancelled.
> For more information on errors and troubleshooting, see [Import format quotas and validation](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/S3DataImport.Validation.html)

### Setting up IAM permissions

You can import data from any Amazon S3 bucket you have permission to read from. The source bucket does not need to be in the same Region or have the same owner as the source table. Your AWS Identity and Access Management (IAM) must include the relevant actions on the source Amazon S3 bucket, and required CloudWatch permissions for providing debugging information. An example policy is shown below.

#### JSON

Adapted (not in the official docs): the CloudWatch Logs `Resource` is written in the log group ARN form `log-group:/aws-dynamodb/imports:*` (the source wrote `log-group/aws-dynamodb/*`, which is not a valid ARN).

```json
{
  "Version":"2012-10-17",
  "Statement": [
    {
      "Sid": "AllowDynamoDBImportAction",
      "Effect": "Allow",
      "Action": [
        "dynamodb:ImportTable",
        "dynamodb:DescribeImport"
      ],
      "Resource": "arn:aws:dynamodb:us-east-1:{{111122223333}}:table/my-table*"
    },
    {
      "Sid": "AllowS3Access",
      "Effect": "Allow",
      "Action": [
        "s3:GetObject",
        "s3:ListBucket"
      ],
      "Resource": [
        "arn:aws:s3:::your-bucket/*",
        "arn:aws:s3:::your-bucket"
      ]
    },
    {
      "Sid": "AllowCloudwatchAccess",
      "Effect": "Allow",
      "Action": [
        "logs:CreateLogGroup",
        "logs:CreateLogStream",
        "logs:DescribeLogStreams",
        "logs:PutLogEvents",
        "logs:PutRetentionPolicy"
      ],
      "Resource": "arn:aws:logs:us-east-1:{{111122223333}}:log-group:/aws-dynamodb/imports:*"
    },
    {
      "Sid": "AllowDescribeLogGroups",
      "Effect": "Allow",
      "Action": "logs:DescribeLogGroups",
      "Resource": "*"
    },
    {
      "Sid": "AllowDynamoDBListImports",
      "Effect": "Allow",
      "Action": "dynamodb:ListImports",
      "Resource": "*"
    }
  ]
}
```

#### Amazon S3 permissions

When starting an import on an Amazon S3 bucket source that is owned by another account, make sure that the role or user has access to the Amazon S3 objects. You can check that by executing an Amazon S3 `GetObject` command and using the credentials. When using the API, the Amazon S3 bucket owner parameter defaults to the current user’s account ID. For cross account imports, make sure that this parameter is correctly populated with the bucket owner’s account ID. The following code is an example Amazon S3 bucket policy in the source account.

##### JSON

Adapted (not in the official docs): added the bucket ARN `arn:aws:s3:::amzn-s3-demo-bucket` to `Resource` so that the bucket-level action `s3:ListBucket` takes effect.

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {"Sid": "ExampleStatement",
            "Effect": "Allow",
            "Principal": {"AWS": "arn:aws:iam::123456789012:user/Dave"
            },
            "Action": [
                "s3:GetObject",
                "s3:ListBucket"
            ],
            "Resource": [
                "arn:aws:s3:::amzn-s3-demo-bucket",
                "arn:aws:s3:::amzn-s3-demo-bucket/*"
            ]
        }
    ]
}
```

#### AWS Key Management Service

When creating the new table for import, if you select an encryption at rest key that is not owned by DynamoDB then you must provide the AWS KMS permissions required to operate a DynamoDB table encrypted with customer managed keys. For more information see [Authorizing use of your AWS KMS key](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/encryption.usagenotes.html#dynamodb-kms-authz). If the Amazon S3 objects are encrypted with server side encryption KMS (SSE-KMS), make sure that the role or user initiating the import has access to decrypt using the AWS KMS key. This feature does not support customer-provided encryption keys (SSE-C) encrypted Amazon S3 objects.

#### CloudWatch permissions

The role or user that is initiating the import will need create and manage permissions for the log group and log streams associated with the import.

### Requesting an import using the AWS Management Console

The following example demonstrates how to use the DynamoDB console to import existing data to a new table named `MusicCollection`.

**To request a table import**

1. Sign in to the AWS Management Console and open the DynamoDB console at [https://console.aws.amazon.com/dynamodb/](https://console.aws.amazon.com/dynamodb/).

1. In the navigation pane on the left side of the console, choose **Import from S3**.

1. On the page that appears, select **Import from S3**.

1. Choose **Import from S3**.

1. In **Source S3 URL**, enter the Amazon S3 source URL.

   If you own the source bucket, choose **Browse S3** to search for it. Alternatively, enter the bucket's URL in the following format – `s3://bucket/prefix`. The `prefix` is an Amazon S3 key prefix. It's either the Amazon S3 object name that you want to import or the key prefix shared by all the Amazon S3 objects that you want to import.

> [!NOTE]
> You can't use the same prefix as your DynamoDB export request. The export feature creates a folder structure and manifest files for all the exports. If you use the same Amazon S3 path, it will result in an error.
> Instead, point the import at the folder, which contains data from that specific export. The format of the correct path in this case will be `s3://bucket/prefix/AWSDynamoDB/<XXXXXXXX-XXXXXX>/data/`, where `XXXXXXXX-XXXXXX` is the export ID. You can find export ID in the export ARN, which has the following format – `arn:aws:dynamodb:<Region>:<AccountID>:table/<TableName>/export/<XXXXXXXX-XXXXXX>`. For example, `arn:aws:dynamodb:{{us-east-1}}:{{123456789012}}:table/{{ProductCatalog}}/export/{{01234567890123-a1b2c3d4}}`.

1. Specify if you are the **S3 bucket owner**. If the source bucket is owned by a different account, select **A different AWS account**. Then enter the account ID of the bucket owner.

1. Under **Import file compression**, select either **No compression**, **GZIP** or **ZSTD** as appropriate.

1. Select the appropriate Import file format. The options are **DynamoDB JSON**, **Amazon Ion** or **CSV**. If you select **CSV**, you will have two additional options: **CSV header** and **CSV delimiter character**.

   For **CSV header**, choose if the header will either be taken from the first line of the file or be customized. If you select **Customize your headers**, you can specify the header values you want to import with. CSV Headers specified by this method are case-sensitive and are expected to contain the keys of the target table.

   For **CSV delimiter character**, you set the character which will separate items. Comma is selected by default. If you select **Custom delimiter character**, the delimiter must match the regex pattern: `[,;:|\t ]`.

1. Select the **Next** button and select the options for the new table that will be created to store your data.

> [!NOTE]
> Primary Key and Sort Key must match the attributes in the file, or the import will fail. The attributes are case sensitive.

1. Select **Next** again to review your import options, then choose **Import** to begin the import task. You will first see your new table listed in the “Tables” with the status “Creating”. At this time the table is not accessible.

1. After the import completes, the status shows as "Active" and you can start using the table.

### Getting details about past imports in the AWS Management Console

You can find information about import tasks you've run in the past by clicking **Import from S3** in the navigation sidebar, then selecting the **Imports** tab. The import panel contains a list of all imports you've created in the past 90 days. Selecting the ARN of a task listed in the Imports tab will retrieve information about that import, including any advanced configuration settings you chose.

### Requesting an import using the AWS CLI

The following example imports CSV formatted data from an S3 bucket called bucket with a prefix of prefix to a new table called target-table.

Adapted (not in the official docs): removed the backslash line continuation inside the single-quoted `--table-creation-parameters` JSON, which would leave a literal `\` in the JSON string and make it invalid.

```
aws dynamodb import-table --s3-bucket-source S3Bucket=bucket,S3KeyPrefix=prefix \
            --input-format CSV --table-creation-parameters '{"TableName":"target-table","KeySchema":
            [{"AttributeName":"hk","KeyType":"HASH"}],"AttributeDefinitions":[{"AttributeName":"hk","AttributeType":"S"}],"BillingMode":"PAY_PER_REQUEST"}' \
            --input-format-options '{"Csv": {"HeaderList": ["hk", "title", "artist", "year_of_release"], "Delimiter": ";"}}'
```

### Getting details about past imports in the AWS CLI

You can find information about import tasks you've run in the past by using the `list-imports` command. This command returns a list of all imports you've created in the past 90 days. Note that although import task metadata expires after 90 days and jobs older than that are no longer found on this list, DynamoDB does not delete any of the objects in your Amazon S3 bucket or the table created during import.

```
aws dynamodb list-imports
```

To retrieve detailed information about a specific import task, including any advanced configuration settings, use the `describe-import` command.

Adapted (not in the official docs): the source ARN ended in `.../exp` (truncated); replaced it with the import ARN form `table/<table-name>/import/<import-id>`, which is the `ImportArn` returned by `list-imports`.

```
aws dynamodb describe-import \
    --import-arn arn:aws:dynamodb:us-east-1:123456789012:table/ProductCatalog/import/01234567890123-a1b2c3d4
```

### Pre-warming an imported table

You can't set warm throughput in an import request, for the table or for its global secondary indexes. The new table starts with the same warm throughput as any new table: 12,000 read units and 4,000 write units per second in on-demand mode, or its provisioned capacity in provisioned mode. To pre-warm the table, wait until the import completes and the table status is `ACTIVE`. Use `describe-table` to check its current warm throughput. Then increase it with the console, the AWS CLI `update-table` command, or the `UpdateTable` operation. Request values higher than the current ones. A lower value fails.

The following AWS CLI command doubles the default warm throughput of an on-demand table. Replace {{target-table}} with the name of your table, and replace the values with the throughput that you need.

```
aws dynamodb update-table \
    --table-name {{target-table}} \
    --warm-throughput ReadUnitsPerSecond=24000,WriteUnitsPerSecond=8000
```

To pre-warm the table's global secondary indexes in the same request, add `--global-secondary-index-updates`. The update is asynchronous. After you increase warm throughput, you can't decrease it, and you pay a one-time fee for the increase. For more information, see [Increase your existing DynamoDB table's warm throughput](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/update-warm-throughput.html).

## Notes

- Adapted from the official docs: the CloudWatch Logs `Resource` is written in the log group ARN form `arn:aws:logs:<region>:<account>:log-group:/aws-dynamodb/imports:*` (the source wrote `log-group/aws-dynamodb/*`, which is not a valid ARN); the bucket policy lists both the bucket ARN and the object ARN so that `s3:ListBucket` (a bucket-level action) takes effect; the `describe-import` example uses the import ARN form, and the `--import-arn` value is the `ImportArn` returned by `list-imports`.
- Adapted from the official docs: the backslash line continuation inside the single-quoted `--table-creation-parameters` JSON is removed because it would put a literal backslash in the JSON and break it.
- Omitted: the source's AWS KMS note after the `import-table` example, because it refers to a "destination Amazon S3 bucket", which an import does not have (on this page the bucket is the import source and the destination is a new DynamoDB table).
- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/S3DataImport.Requesting.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/S3DataImport.Requesting.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- The `{{111122223333}}` values in the identity-based policy are placeholders of the source page and are kept as written; `123456789012` (user `Dave`) in the bucket policy is the page's own placeholder principal.
- The identity-based policy is an intentionally broad example: `"Resource": "*"` in the `AllowDescribeLogGroups` and `AllowDynamoDBListImports` statements, and the `table/my-table*` and `log-group:/aws-dynamodb/imports:*` patterns. Narrow the resources for real use; the source does not state which of these actions support resource-level permissions.
- Trailing whitespace at line ends in the source code blocks, including after the `\` line continuations of the AWS CLI example, is removed so that the commands can be copied.
- The source says the import feature does not support SSE-C encrypted Amazon S3 objects.
- Distance line: S3 bucket policy syntax in general is covered by the `aws-s3` and `aws-iam` skills.
- Corrected from the official docs: the source says "(encryption.usagenotes.html#"; the relative link target was written as an absolute link with the guide base URL, because a relative .html link does not resolve inside this skill.

## Related

- [using-dynamodb-with-other-aws-services](./README.md)
- [s3dataimport-howitworks](./s3dataimport-howitworks.md)
- [s3dataimport-format](./s3dataimport-format.md)
- [s3dataimport-validation](./s3dataimport-validation.md)
- [s3dataimport-bestpractices](./s3dataimport-bestpractices.md)
- [s3dataexport-output](./s3dataexport-output.md)
