---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-legal-hold-off.html
---

# Using S3 Batch Operations to turn off S3 Object Lock legal holds

## Signature / Usage

The following example builds on the previous examples of creating a trust policy, and setting S3 Batch Operations and S3 Object Lock configuration permissions. This example shows how to disable Object Lock legal hold on objects using Batch Operations. 

The example first updates the role to grant `s3:PutObjectLegalHold` permissions, creates a Batch Operations job that turns off (removes) legal hold from the objects identified in the manifest, and then reports on it.

To use the following examples, replace the {{`user input placeholders`}} with your own information. 

### Using the AWS CLI

The following AWS CLI examples show how to use Batch Operations to turn off S3 Object Lock legal holds across multiple objects.

**Example — Updates the role to grant `s3:PutObjectLegalHold` permissions**  

Adapted (not in the official docs): a closing brace is added to the policy document so that the JSON is valid (see Notes).

```
export AWS_PROFILE='{{aws-user}}'

read -d '' {{legal_hold_permissions}} <<EOF
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "s3:PutObjectLegalHold"
            ],
            "Resource": [
                "arn:aws:s3:::{{amzn-s3-demo-manifest-bucket}}/*"
            ]
        }
    ]
}

EOF

aws iam put-role-policy --role-name {{batch_operations-objectlock}} --policy-name {{legal-hold-permissions}} --policy-document "${{{legal_hold_permissions}}}"
```

**Example — Turn off legal hold**  
The following example turns off legal hold.  

Adapted (not in the official docs): the unbalanced nested placeholder in `ObjectArn` (`{{{{amzn-s3-demo-manifest-bucket}}/legalhold-object-manifest.csv}}` in the source) is written as `{{amzn-s3-demo-manifest-bucket}}/legalhold-object-manifest.csv`.

```
export AWS_PROFILE='{{aws-user}}'
export AWS_DEFAULT_REGION='{{us-west-2}}'
export ACCOUNT_ID={{123456789012}}
export ROLE_ARN='arn:aws:iam::{{123456789012}}:role/{{batch_operations-objectlock}}'

read -d '' {{OPERATION}} <<EOF
{
  "S3PutObjectLegalHold": {
    "LegalHold": {
      "Status":"OFF"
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
    "ObjectArn": "arn:aws:s3:::{{amzn-s3-demo-manifest-bucket}}/legalhold-object-manifest.csv",
    "ETag": "{{Your-manifest-ETag}}"
  }
}
EOF

read -d '' {{REPORT}} <<EOF
{
  "Bucket": "arn:aws:s3:::{{amzn-s3-demo-completion-report-bucket}}",
  "Format": "Report_CSV_20180820",
  "Enabled": true,
  "Prefix": "{{reports/legalhold-objects-batch_operations}}",
  "ReportScope": "AllTasks"
}
EOF

aws \
    s3control create-job \
    --account-id "${{{ACCOUNT_ID}}}" \
    --manifest "${{{MANIFEST}}//$'\n'}" \
    --operation "${{{OPERATION}}//$'\n'/}" \
    --report "${{{REPORT}}//$'\n'}" \
    --priority {{10}} \
    --role-arn "${{{ROLE_ARN}}}" \
    --client-request-token "$(uuidgen)" \
    --region "${{{AWS_DEFAULT_REGION}}}" \
    --description "{{Turn off legal hold}}";
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-legal-hold-off.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-legal-hold-off.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Adapted (not in the official docs): the policy document in the first example lacks the closing brace of the outer JSON object; it is added so that the JSON is valid.
- Adapted (not in the official docs): the source writes the `ObjectArn` placeholder with unbalanced nested braces (`{{{{amzn-s3-demo-manifest-bucket}}/legalhold-object-manifest.csv}}`); it is written as `{{amzn-s3-demo-manifest-bucket}}/legalhold-object-manifest.csv`.
- Caution: turning off a legal hold (`"Status":"OFF"`) removes the protection that the hold gives to every object in the manifest. Check the manifest and the role's `s3:PutObjectLegalHold` scope before you run the job.

## Related

- [S3 Object Lock retention](./batch-ops-retention-date.md)
- [S3 Object Lock legal hold](./batch-ops-legal-hold.md)
- [Granting permissions for Batch Operations](./batch-ops-iam-role-policies.md)
- [Creating a Batch Operations job](./batch-ops-create-job.md)
- [Performing object operations in bulk with Batch Operations](./batch-ops.md)
- [Enabling S3 Object Lock using S3 Batch Operations](./batch-ops-object-lock.md)
- [Setting Object Lock retention using Batch Operations](./batch-ops-object-lock-retention.md)
- [Using S3 Batch Operations with S3 Object Lock retention compliance mode](./batch-ops-compliance-mode.md)
- [Use S3 Batch Operations with S3 Object Lock retention governance mode](./batch-ops-governance-mode.md)
- [working-with-objects](./README.md)
