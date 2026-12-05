---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/conditional-delete-enforce.html
---

# Enforce conditional deletes on Amazon S3 buckets

## Signature / Usage

 By using Amazon S3 bucket policies, you can enforce `If-Match`header with conditional deletes for objects in general purpose buckets. If the `If-Match` header doesn’t exist, the request will be denied with an `403 Access Denied`. A bucket policy is a resource-based policy that you can use to grant access permissions to your bucket and the objects in it. Only the bucket owner can associate a policy with a bucket. For more information about bucket policies, see [Bucket policies for Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucket-policies.html). 

The following examples show how to use conditions in a bucket policy to force clients to use the `If-Match` HTTP header.

### Example 1: Only allow conditional deletes using the `If-Match` header with the `ETag` value

You can use this bucket policy to only allow conditional deletes using `DeleteObject` and `DeleteObjects` requests that include the `If-Match` header with the `ETag` value. The `Null` condition ensures the `If-Match` header is present, and the `s3:GetObject` permission is granted because conditional deletes with a specific ETag value require both `s3:DeleteObject` and `s3:GetObject` permissions. All non-conditional deletes would be denied and conditional deletes would pass.

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "AllowConditionalDeletes",
            "Effect": "Allow",
            "Principal": {
                "AWS": "arn:aws:iam::{{111122223333}}:user/Alice"
            },
            "Action": "s3:DeleteObject",
            "Resource": "arn:aws:s3:::{{amzn-s3-demo-bucket}}/*",
            "Condition": {
                "Null": {
                    "s3:if-match": "false"
                }
            }
        },
         {
            "Sid": "AllowGetObjectBecauseConditionalDeleteIfMatchETag",
            "Effect": "Allow",
            "Principal": {
                "AWS": "arn:aws:iam::{{111122223333}}:user/Alice"
            },
            "Action": "s3:GetObject",
            "Resource": "arn:aws:s3:::{{amzn-s3-demo-bucket}}/*"
        }
    ]
}
```

### Example 2: Only allow conditional deletes using the `If-Match` header with the `*` value

You can use this bucket policy to only allow conditional deletes using `DeleteObject` and `DeleteObjects` requests that include the `If-Match` header with the `*` value. The `Null` condition ensures the `If-Match` header is present. Because `s3:GetObject` is not granted, conditional deletes with a specific ETag value will fail – only `If-Match: *` (which checks object existence and requires only `s3:DeleteObject` permission) will succeed. All non-conditional deletes would be denied, and only `If-Match: *` conditional deletes would succeed.

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "AllowConditionalDeletes",
            "Effect": "Allow",
            "Principal": {
                "AWS": "arn:aws:iam::{{111122223333}}:user/Alice"
            },
            "Action": "s3:DeleteObject",
            "Resource": "arn:aws:s3:::{{amzn-s3-demo-bucket}}/*",
            "Condition": {
                "Null": {
                    "s3:if-match": "false"
                }
            }
        }
    ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/conditional-delete-enforce.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/conditional-delete-enforce.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- The bucket policy examples apply to the specific IAM user `arn:aws:iam::{{111122223333}}:user/Alice` (a placeholder principal), not `*`; replace the placeholders with your own.
- Source inconsistency: the source says non-conditional deletes "would be denied" with these `Allow` statements. An `Allow` with a `Null` condition does not deny anything by itself: an unconditional `s3:DeleteObject` still succeeds if any other policy (for example an identity-based policy on the same account) allows it. The enforcement holds only when no other policy grants unconditional `s3:DeleteObject` to the principal, or when an explicit `Deny` with `"Null": {"s3:if-match": "true"}` on `s3:DeleteObject` is added (explicit `Deny` always wins; see https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html).

## Related

- [How to perform conditional deletes](./conditional-deletes.md)
- [Enforce conditional writes](./conditional-writes-enforce.md)
- [README](./README.md)
