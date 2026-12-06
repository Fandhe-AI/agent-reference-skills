---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-object-lock.html
---

# Enabling S3 Object Lock using S3 Batch Operations

## Signature / Usage

You can use Amazon S3 Batch Operations with S3 Object Lock to manage retention or enable a legal hold for many Amazon S3 objects at once. You specify the list of target objects in your manifest and submit it to Batch Operations for completion. For more information, see [S3 Object Lock retention](https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-retention-date.html) and [S3 Object Lock legal hold](https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-legal-hold.html). 

The following examples show how to create an AWS Identity and Access Management (IAM) role with S3 Batch Operations permissions and update the role permissions to create jobs that enable Object Lock. You must also have a `CSV` manifest that identifies the objects for your S3 Batch Operations job. For more information, see [Specifying a manifest](https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-create-job.html#specify-batchjob-manifest).

To use the following examples, replace the {{`user input placeholders`}} with your own information. 

### Using the AWS CLI

1. Create an IAM role and assign S3 Batch Operations permissions to run.

   This step is required for all S3 Batch Operations jobs.

   ```
   export AWS_PROFILE='{{aws-user}}'
   
   read -d '' {{batch_operations_trust_policy}} <<EOF
   {
     "Version": "2012-10-17",
     "Statement": [
       {
         "Effect": "Allow",
         "Principal": {
           "Service": [
             "batchoperations.s3.amazonaws.com"
           ]
         },
         "Action": "sts:AssumeRole"
       }
     ]
   }
   EOF
   aws iam create-role --role-name {{batch_operations-objectlock}} \
   --assume-role-policy-document "${{{batch_operations_trust_policy}}}"
   ```

1. Set up S3 Batch Operations with S3 Object Lock to run.

   In this step, you allow the role to do the following:

   1. Run Object Lock on the S3 bucket that contains the target objects that you want Batch Operations to run on.

   1. Read the S3 bucket where the manifest CSV file and the objects are located.

   1. Write the results of the S3 Batch Operations job to the reporting bucket.

   Adapted (not in the official docs): the doubled braces of the bucket placeholder (`{{{{...}}}}` in the source) are reduced to `{{...}}`.

   ```
   read -d '' {{batch_operations_permissions}} <<EOF
   {
       "Version": "2012-10-17",
       "Statement": [
           {
               "Effect": "Allow",
               "Action": "s3:GetBucketObjectLockConfiguration",
               "Resource": [
                   "arn:aws:s3:::{{amzn-s3-demo-manifest-bucket}}"
               ]
           },
           {
               "Effect": "Allow",
               "Action": [
                   "s3:GetObject",
                   "s3:GetObjectVersion"
               ],
               "Resource": [
                   "arn:aws:s3:::{{amzn-s3-demo-manifest-bucket}}/*"
               ]
           },
           {
               "Effect": "Allow",
               "Action": "s3:PutObject",
               "Resource": [
                   "arn:aws:s3:::{{amzn-s3-demo-completion-report-bucket}}/*"
               ]
           },
           {
               "Effect": "Allow",
               "Action": "s3:GetBucketLocation",
               "Resource": [
                   "arn:aws:s3:::{{amzn-s3-demo-manifest-bucket}}",
                   "arn:aws:s3:::{{amzn-s3-demo-completion-report-bucket}}"
               ]
           }
       ]
   }
   EOF
   
   aws iam put-role-policy --role-name {{batch_operations-objectlock}} \
   --policy-name {{object-lock-permissions}} \
   --policy-document "${{{batch_operations_permissions}}}"
   ```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-object-lock.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-object-lock.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Source inconsistency: this page's permissions policy grants `s3:GetBucketObjectLockConfiguration` on the manifest bucket and has no `s3:PutObjectRetention` or `s3:PutObjectLegalHold` statement, while the S3 Object Lock retention page of this skill (https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-retention-date.html, retrieved 2026-12-02) states that Batch Operations needs `s3:GetBucketObjectLockConfiguration` and `s3:PutObjectRetention` in the IAM role and that Object Lock is verified on the bucket the job runs on. The retention and legal hold pages of this skill add `s3:PutObjectRetention` / `s3:PutObjectLegalHold` in separate steps.
- Adapted (not in the official docs): the source writes some bucket placeholders in the policy and command examples with doubled braces (`{{{{...}}}}`); they are written as `{{...}}`, like the other placeholders on the page.
- Corrected from the official docs: `s3:GetBucketLocation` is a bucket-level action, but the source lists it in statements whose Resource is the object ARN (`/*`), where it has no effect. It is moved to its own statement on the two bucket ARNs.
- The trust policy in the first step lets `batchoperations.s3.amazonaws.com` assume the role; the second step attaches the permissions policy to the role named in the first step.

## Related

- [S3 Object Lock retention](./batch-ops-retention-date.md)
- [S3 Object Lock legal hold](./batch-ops-legal-hold.md)
- [Granting permissions for Batch Operations](./batch-ops-iam-role-policies.md)
- [Creating a Batch Operations job](./batch-ops-create-job.md)
- [Performing object operations in bulk with Batch Operations](./batch-ops.md)
- [Setting Object Lock retention using Batch Operations](./batch-ops-object-lock-retention.md)
- [Using S3 Batch Operations with S3 Object Lock retention compliance mode](./batch-ops-compliance-mode.md)
- [Use S3 Batch Operations with S3 Object Lock retention governance mode](./batch-ops-governance-mode.md)
- [Using S3 Batch Operations to turn off S3 Object Lock legal holds](./batch-ops-legal-hold-off.md)
- [working-with-objects](./README.md)
