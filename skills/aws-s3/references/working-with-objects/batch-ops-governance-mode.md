---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-governance-mode.html
---

# Use S3 Batch Operations with S3 Object Lock retention governance mode

## Signature / Usage

The following example builds on the previous example of creating a trust policy, and setting S3 Batch Operations and S3 Object Lock configuration permissions. This example shows how to apply S3 Object Lock retention governance with the `retain until date` of January 30, 2025, across multiple objects. It creates a Batch Operations job that uses the manifest bucket and reports the results in the reports bucket.

To use the following examples, replace the {{`user input placeholders`}} with your own information. 

### Using the AWS CLI

The following AWS CLI examples show how to use Batch Operations to apply S3 Object Lock retention governance mode across multiple objects.

**Example — Apply S3 Object Lock retention governance across multiple objects with the retain until date of January 30, 2025**  

Adapted (not in the official docs): the unbalanced nested placeholder in `ObjectArn` (`{{{{amzn-s3-demo-manifest-bucket}}/governance-objects-manifest.csv}}` in the source) is written as `{{amzn-s3-demo-manifest-bucket}}/governance-objects-manifest.csv`, and the stray trailing `T` in the completion report `Bucket` ARN is removed.

```
export AWS_PROFILE='{{aws-user}}'
export AWS_DEFAULT_REGION='{{us-west-2}}'
export ACCOUNT_ID={{123456789012}}
export ROLE_ARN='arn:aws:iam::{{123456789012}}:role/{{batch_operations-objectlock}}'

read -d '' {{OPERATION}} <<EOF
{
  "S3PutObjectRetention": {
    "Retention": {
      "RetainUntilDate":"{{2025-01-30T00:00:00}}",
      "Mode":"GOVERNANCE"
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
    "ObjectArn": "arn:aws:s3:::{{amzn-s3-demo-manifest-bucket}}/governance-objects-manifest.csv",
    "ETag": "{{Your-manifest-ETag}}"
  }
}
EOF

read -d '' {{REPORT}} <<EOF
{
  "Bucket": "arn:aws:s3:::{{amzn-s3-demo-completion-report-bucket}}",
  "Format": "Report_CSV_20180820",
  "Enabled": true,
  "Prefix": "{{reports/governance-objects}}",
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
    --description "{{Put governance retention}}";
```

**Example — Bypass retention governance across multiple objects**  
The following example builds on the previous example of creating a trust policy, and setting S3 Batch Operations and S3 Object Lock configuration permissions. It shows how to bypass retention governance across multiple objects and creates a Batch Operations job that uses the manifest bucket and reports the results in the reports bucket.  

Adapted (not in the official docs): the unbalanced nested placeholder in `ObjectArn` is written as `{{amzn-s3-demo-manifest-bucket}}/governance-objects-manifest.csv`, and the role name in the `put-role-policy` command is `{{batch_operations-objectlock}}`, as in the `ROLE_ARN` of the same example (see Notes).

```
export AWS_PROFILE='{{aws-user}}'

read -d '' bypass_governance_permissions <<EOF
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "s3:BypassGovernanceRetention"
            ],
            "Resource": [
                "arn:aws:s3:::{{amzn-s3-demo-manifest-bucket}}/*"
            ]
        }
    ]
}
EOF

aws iam put-role-policy --role-name {{batch_operations-objectlock}} --policy-name {{bypass-governance-permissions}} --policy-document "${{{bypass_governance_permissions}}}"

export AWS_PROFILE='{{aws-user}}'
export AWS_DEFAULT_REGION='{{us-west-2}}'
export ACCOUNT_ID={{123456789012}}
export ROLE_ARN='arn:aws:iam::{{123456789012}}:role/{{batch_operations-objectlock}}'

read -d '' {{OPERATION}} <<EOF
{
  "S3PutObjectRetention": {
    "BypassGovernanceRetention": true,
    "Retention": {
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
    "ObjectArn": "arn:aws:s3:::{{amzn-s3-demo-manifest-bucket}}/governance-objects-manifest.csv",
    "ETag": "{{Your-manifest-ETag}}"
  }
}
EOF

read -d '' REPORT <<EOF
{
  "Bucket": "arn:aws:s3:::{{amzn-s3-demo-completion-report-bucket}}",
  "Format": "Report_CSV_20180820",
  "Enabled": true,
  "Prefix": "{{reports/batch_operations-governance}}",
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
    --description "{{Remove governance retention}}";
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-governance-mode.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-governance-mode.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Corrected from the official docs: the source writes the completion report bucket ARN as `arn:aws:s3:::{{amzn-s3-demo-completion-report-bucket}}T`; the trailing `T` is removed because it makes the ARN point to a different bucket name once the placeholder is replaced.
- Adapted (not in the official docs): the source writes the `ObjectArn` placeholders with unbalanced nested braces (`{{{{amzn-s3-demo-manifest-bucket}}/governance-objects-manifest.csv}}`); they are written as `{{amzn-s3-demo-manifest-bucket}}/governance-objects-manifest.csv`.
- Adapted (not in the official docs): in the bypass example the source attaches the permissions policy to the role `{{batch-operations-objectlock}}` but sets `ROLE_ARN` to the role `{{batch_operations-objectlock}}` (the name used on the rest of the page); the `put-role-policy` command uses `{{batch_operations-objectlock}}` so that the role that runs the job receives `s3:BypassGovernanceRetention`.
- Source inconsistency: in the first example the source's `Bucket` placeholder of the completion report ends with a stray `T` (`{{amzn-s3-demo-completion-report-bucket}}T`), which the second example does not have. Replace the whole ARN with your report bucket's ARN.
- Caution: the bypass example removes governance retention from the objects in the manifest (an empty `Retention` with `BypassGovernanceRetention` set to `true`). Grant `s3:BypassGovernanceRetention` only for the objects and the time that you need, and check the manifest before you run the job. The retain-until date in the first example (2025) may already be in the past; use a date in the future.

## Related

- [S3 Object Lock retention](./batch-ops-retention-date.md)
- [S3 Object Lock legal hold](./batch-ops-legal-hold.md)
- [Granting permissions for Batch Operations](./batch-ops-iam-role-policies.md)
- [Creating a Batch Operations job](./batch-ops-create-job.md)
- [Performing object operations in bulk with Batch Operations](./batch-ops.md)
- [Enabling S3 Object Lock using S3 Batch Operations](./batch-ops-object-lock.md)
- [Setting Object Lock retention using Batch Operations](./batch-ops-object-lock-retention.md)
- [Using S3 Batch Operations with S3 Object Lock retention compliance mode](./batch-ops-compliance-mode.md)
- [Using S3 Batch Operations to turn off S3 Object Lock legal holds](./batch-ops-legal-hold-off.md)
- [working-with-objects](./README.md)
