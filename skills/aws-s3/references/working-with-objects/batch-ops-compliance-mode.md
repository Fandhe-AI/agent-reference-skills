---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-compliance-mode.html
---

# Using S3 Batch Operations with S3 Object Lock retention compliance mode

## Signature / Usage

The following example builds on the previous examples of creating a trust policy and setting S3 Batch Operations and S3 Object Lock configuration permissions on your objects. This example sets the retention mode to `COMPLIANCE` and the `retain until date` to January 1, 2025. This example creates a job that targets objects in the manifest bucket and reports the results in the reports bucket that you identified.

To use the following examples, replace the {{`user input placeholders`}} with your own information. 

### Using the AWS CLI

The following AWS CLI examples show how to use Batch Operations to apply S3 Object Lock retention compliance mode across multiple objects.

**Example — Set S3 Object Lock retention compliance mode across multiple objects**  

Adapted (not in the official docs): the unbalanced nested placeholders in `ObjectArn` and `Prefix` (for example `{{{{amzn-s3-demo-manifest-bucket}}/compliance-objects-manifest.csv}}` in the source) are written as `{{amzn-s3-demo-manifest-bucket}}/compliance-objects-manifest.csv`, and the doubled braces of the other bucket placeholders are reduced to `{{...}}`.

```
export AWS_PROFILE='{{aws-user}}'
export AWS_DEFAULT_REGION='{{us-west-2}}'
export ACCOUNT_ID={{123456789012}}
export ROLE_ARN='arn:aws:iam::{{123456789012}}:role/{{batch_operations-objectlock}}'

read -d '' {{OPERATION}} <<EOF
{
  "S3PutObjectRetention": {
    "Retention": {
      "RetainUntilDate":"{{2025-01-01T00:00:00}}",
      "Mode":"COMPLIANCE"
    }
  }
}
EOF

read -d '' {{MANIFEST}} <<EOF
{
  "Spec": {
    "Format": "S3BatchOperations_CSV_20180820",
    "Fields": [
      "Bucket",
      "Key"
    ]
  },
  "Location": {
    "ObjectArn": "arn:aws:s3:::{{amzn-s3-demo-manifest-bucket}}/compliance-objects-manifest.csv",
    "ETag": "{{Your-manifest-ETag}}"
  }
}
EOF

read -d '' {{REPORT}} <<EOF
{
  "Bucket": "arn:aws:s3:::{{ReportBucket}}",
  "Format": "Report_CSV_20180820",
  "Enabled": true,
  "Prefix": "{{amzn-s3-demo-completion-report-bucket}}/compliance-objects-batch-operations",
  "ReportScope": "AllTasks"
}
EOF

aws \
    s3control create-job \
    --account-id "${{{ACCOUNT_ID}}}" \
    --manifest "${{{MANIFEST}}//$'\n'}" \
    --operation "${{{OPERATION}}//$'\n'/}" \
    --report "${{{REPORT}}//$'\n'}" \
    --priority 10 \
    --role-arn "${{{ROLE_ARN}}}" \
    --client-request-token "$(uuidgen)" \
    --region "${{{AWS_DEFAULT_REGION}}}" \
    --description "{{Set compliance retain-until to 1 Jul 2030}}";
```

**Example — Extend the `COMPLIANCE` mode's `retain until date` to January 15, 2025**  
The following example extends the `COMPLIANCE` mode's `retain until date` to January 15, 2025.  

Adapted (not in the official docs): the unbalanced nested placeholders in `ObjectArn` and `Prefix` (for example `{{{{amzn-s3-demo-manifest-bucket}}/compliance-objects-manifest.csv}}` in the source) are written as `{{amzn-s3-demo-manifest-bucket}}/compliance-objects-manifest.csv`, and the doubled braces of the other bucket placeholders are reduced to `{{...}}`.

```
export AWS_PROFILE='{{aws-user}}'
export AWS_DEFAULT_REGION='{{us-west-2}}'
export ACCOUNT_ID={{123456789012}}
export ROLE_ARN='arn:aws:iam::{{123456789012}}:role/{{batch_operations-objectlock}}'

read -d '' {{OPERATION}} <<EOF
{
  "S3PutObjectRetention": {
    "Retention": {
      "RetainUntilDate":"{{2025-01-15T00:00:00}}",
      "Mode":"COMPLIANCE"
    }
  }
}
EOF

read -d '' {{MANIFEST}} <<EOF
{
  "Spec": {
    "Format": "S3BatchOperations_CSV_20180820",
    "Fields": [
      "Bucket",
      "Key"
    ]
  },
  "Location": {
    "ObjectArn": "arn:aws:s3:::{{amzn-s3-demo-manifest-bucket}}/compliance-objects-manifest.csv",
    "ETag": "{{Your-manifest-ETag}}"
  }
}
EOF

read -d '' {{REPORT}} <<EOF
{
  "Bucket": "arn:aws:s3:::{{amzn-s3-demo-completion-report-bucket}}",
  "Format": "Report_CSV_20180820",
  "Enabled": true,
  "Prefix": "{{reports/compliance-objects-batch_operations}}",
  "ReportScope": "AllTasks"
}
EOF

aws \
    s3control create-job \
    --account-id "${{{ACCOUNT_ID}}}" \
    --manifest "${{{MANIFEST}}//$'\n'}" \
    --operation "${{{OPERATION}}//$'\n'/}" \
    --report "${{{REPORT}}//$'\n'}" \
    --priority 10 \
    --role-arn "${{{ROLE_ARN}}}" \
    --client-request-token "$(uuidgen)" \
    --region "${{{AWS_DEFAULT_REGION}}}" \
    --description "{{Extend compliance retention to 15 Jan 2025}}";
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-compliance-mode.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-compliance-mode.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Adapted (not in the official docs): the source writes the `ObjectArn` and `Prefix` placeholders of the `create-job` examples with unbalanced nested braces (for example `{{{{amzn-s3-demo-manifest-bucket}}/compliance-objects-manifest.csv}}`); they are written as `{{amzn-s3-demo-manifest-bucket}}/compliance-objects-manifest.csv`, like the other placeholders on the page.
- Source inconsistency: in the first example the source's `RetainUntilDate` placeholder is `2025-01-01T00:00:00`, but its `--description` placeholder says "Set compliance retain-until to 1 Jul 2030"; the page text says January 1, 2025. In the first example the `Prefix` placeholder also embeds a bucket-name placeholder (`{{amzn-s3-demo-completion-report-bucket}}/compliance-objects-batch-operations` after the adaptation above), while the second example uses `reports/compliance-objects-batch_operations`. Replace the placeholders with your own values, and use a retain-until date that is in the future.
- Caution: `COMPLIANCE` mode retention can only be extended, not shortened or removed. The S3 Object Lock retention page of this skill (https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-retention-date.html, retrieved 2026-12-02) states: "You can only extend the retention period of objects with `COMPLIANCE` mode retention dates applied, and this retention period can't be shortened." Check the retain-until date before you run the job.

## Related

- [S3 Object Lock retention](./batch-ops-retention-date.md)
- [S3 Object Lock legal hold](./batch-ops-legal-hold.md)
- [Granting permissions for Batch Operations](./batch-ops-iam-role-policies.md)
- [Creating a Batch Operations job](./batch-ops-create-job.md)
- [Performing object operations in bulk with Batch Operations](./batch-ops.md)
- [Enabling S3 Object Lock using S3 Batch Operations](./batch-ops-object-lock.md)
- [Setting Object Lock retention using Batch Operations](./batch-ops-object-lock-retention.md)
- [Use S3 Batch Operations with S3 Object Lock retention governance mode](./batch-ops-governance-mode.md)
- [Using S3 Batch Operations to turn off S3 Object Lock legal holds](./batch-ops-legal-hold-off.md)
- [working-with-objects](./README.md)
