---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_s3_rw-bucket.html
---

# Grant read and write access to Amazon S3 bucket objects

## Signature / Usage

This example shows how you might create an identity-based policy that allows `Read` and `Write` access to objects in a specific Amazon S3 bucket. This policy grants the permissions necessary to complete this action programmatically from the AWS API or AWS CLI. To use this policy, replace the {{italicized placeholder text}} in the example policy with your own information. Then, follow the directions in [create a policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_create.html) or [edit a policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_manage-edit.html).

The `s3:*Object` action uses a wildcard as part of the action name. The `AllObjectActions` statement allows the `GetObject`, `DeleteObject`, `PutObject`, and any other Amazon S3 action that ends with the word "Object".

### JSON

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "ListObjectsInBucket",
            "Effect": "Allow",
            "Action": ["s3:ListBucket"],
            "Resource": ["arn:aws:s3:::{{bucket-name}}"]
        },
        {
            "Sid": "AllObjectActions",
            "Effect": "Allow",
            "Action": "s3:*Object",
            "Resource": ["arn:aws:s3:::{{bucket-name}}/*"]
        }
    ]
}
```

> [!NOTE]
> To allow `Read` and `Write` access to an object in an Amazon S3 bucket and also include additional permissions for console access, see [Amazon S3: Allows read and write access to objects in an S3 Bucket, programmatically and in the console](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_s3_rw-bucket-console.html).

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_s3_rw-bucket.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_s3_rw-bucket.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Caution: the policy uses wildcard actions (`s3:*Object`); it is an intentionally broad official example, so review the granted actions before use. It matches every Amazon S3 action that ends with "Object" (read, write and delete), not only the three named in the source.

## Related

- [access-management](./README.md)
- [Amazon S3: Allows read and write access to objects in an S3 Bucket, programmatically and in the console](./reference-policies-examples-s3-rw-bucket-console.md)
- [Amazon S3: Allows Amazon Cognito users to access objects in their bucket](./reference-policies-examples-s3-cognito-bucket.md)
- [Example IAM identity-based policies](./access-policies-examples.md)
