---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-object-lock-retention.html
---

# Setting Object Lock retention using Batch Operations

## Signature / Usage

You can use Amazon S3 Batch Operations with S3 Object Lock to manage retention for many Amazon S3 objects at once. You specify the list of target objects in your manifest and submit it to Batch Operations for completion. For more information, see [S3 Object Lock retention](https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-retention-date.html) and [S3 Object Lock legal hold](https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-legal-hold.html). 

The following examples show how to create an AWS Identity and Access Management (IAM) role with S3 Batch Operations permissions and update the role permissions to include the `s3:PutObjectRetention` permissions so that you can run S3 Object Lock retention on the objects in your manifest bucket. You must also have a `CSV` manifest that identifies the objects for your S3 Batch Operations job. For more information, see [Specifying a manifest](https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-create-job.html#specify-batchjob-manifest).

To use the following examples, replace the {{`user input placeholders`}} with your own information. 

### Using the AWS CLI

The following AWS CLI example shows how to use Batch Operations to apply S3 Object Lock retention across multiple objects.

Adapted (not in the official docs): the doubled braces of the bucket placeholder (`{{{{...}}}}` in the source) are reduced to `{{...}}`.

```
export AWS_PROFILE='{{aws-user}}'

read -d '' {{retention_permissions}} <<EOF
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "s3:PutObjectRetention"
            ],
            "Resource": [
                "arn:aws:s3:::{{amzn-s3-demo-manifest-bucket}}/*"
            ]
        }
    ]
}
EOF

aws iam put-role-policy --role-name {{batch_operations-objectlock}} --policy-name {{retention-permissions}} --policy-document "${{{retention_permissions}}}"
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-object-lock-retention.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-object-lock-retention.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Adapted (not in the official docs): the source writes some bucket placeholders in the policy and command examples with doubled braces (`{{{{...}}}}`); they are written as `{{...}}`, like the other placeholders on the page.

## Related

- [S3 Object Lock retention](./batch-ops-retention-date.md)
- [S3 Object Lock legal hold](./batch-ops-legal-hold.md)
- [Granting permissions for Batch Operations](./batch-ops-iam-role-policies.md)
- [Creating a Batch Operations job](./batch-ops-create-job.md)
- [Performing object operations in bulk with Batch Operations](./batch-ops.md)
- [Enabling S3 Object Lock using S3 Batch Operations](./batch-ops-object-lock.md)
- [Using S3 Batch Operations with S3 Object Lock retention compliance mode](./batch-ops-compliance-mode.md)
- [Use S3 Batch Operations with S3 Object Lock retention governance mode](./batch-ops-governance-mode.md)
- [Using S3 Batch Operations to turn off S3 Object Lock legal holds](./batch-ops-legal-hold-off.md)
- [working-with-objects](./README.md)
