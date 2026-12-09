---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_encrypt_permissions.html
---

# Using an AWS KMS key to encrypt your metrics exports

## Signature / Usage

To grant Amazon S3 Storage Lens permission to encrypt your metrics exports by using a customer managed key, you must use a key policy. To update your key policy so that you can use a KMS key to encrypt your S3 Storage Lens metrics exports, follow these steps.

**To grant S3 Storage Lens permissions to encrypt data by using your KMS key**

1. Sign into the AWS Management Console by using the AWS account that owns the customer managed key.

1. Open the AWS KMS console at [https://console.aws.amazon.com/kms](https://console.aws.amazon.com/kms).

1. To change the AWS Region, use the **Region selector**.

1. In the left navigation pane, choose **Customer managed keys**.

1. Under **Customer managed keys**, choose the key that you want to use to encrypt the metrics exports. AWS KMS keys are Region-specific and must be in the same Region as the metrics export destination S3 bucket.

1. Under **Key policy**, choose **Switch to policy view**.

1. To update the key policy, choose **Edit**.

1. Under **Edit key policy**, add the following key policy to the existing key policy. To use this policy, replace the ` {{user input placeholders}} ` with your information.

   Adapted (not in the official docs): extra whitespace inside the `aws:SourceArn` condition value was removed so the ARN matches.

   ```json
   {
       "Sid": "Allow Amazon S3 Storage Lens use of the KMS key",
        "Effect": "Allow",
       "Principal": {
           "Service": "storage-lens.s3.amazonaws.com"
       },
       "Action": [
           "kms:GenerateDataKey"
       ],
       "Resource": "*",
       "Condition": {
          "StringEquals": {
              "aws:SourceArn": "arn:aws:s3:{{us-east-1}}:{{source-account-id}}:storage-lens/{{your-dashboard-name}}",
              "aws:SourceAccount": "{{source-account-id}}"
           }
        }
   }
   ```

1. Choose **Save changes**.

For more information about creating customer managed keys and using key policies, see the following topics in the *AWS Key Management Service Developer Guide*:
- [Create a KMS key](https://docs.aws.amazon.com/kms/latest/developerguide/create-keys.html)
- [Key policies in AWS KMS](https://docs.aws.amazon.com/kms/latest/developerguide/key-policies.html)

You can also use the AWS KMS `PUT` key policy API operation ([PutKeyPolicy](https://docs.aws.amazon.com/kms/latest/APIReference/API_PutKeyPolicy.html)) to copy the key policy to the customer managed keys that you want to use to encrypt the metrics exports by using the REST API, AWS CLI, and SDKs.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_encrypt_permissions.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_encrypt_permissions.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Corrected from the official docs: extra whitespace inside the `aws:SourceArn` condition value (the Storage Lens configuration ARN) was removed, since an ARN containing spaces never matches.
- Caution: the key policy statement uses `"Resource": "*"`, which in a KMS key policy refers to the key the policy is attached to; access is limited to the `storage-lens.s3.amazonaws.com` service principal by the `aws:SourceArn` and `aws:SourceAccount` conditions, so keep both conditions and replace every placeholder with your own values.

## Related

- [README](./README.md)
- [Setting Amazon S3 Storage Lens permissions](./storage-lens-iam-permissions.md)
- [Monitoring your storage activity and usage with Amazon S3 Storage Lens](./storage-lens.md)
- [Create an Amazon S3 Storage Lens dashboard](./storage-lens-creating-dashboard.md)
