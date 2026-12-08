---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/ensure-object-ownership.html
---

# Disabling ACLs for all new buckets and enforcing Object Ownership

## Signature / Usage

We recommend that you disable ACLs on your Amazon S3 buckets. You can do this by applying the Bucket owner enforced setting for S3 Object Ownership. When you apply this setting, ACLs are disabled and you automatically own and have full control over all objects in your bucket. To require that all new buckets are created with ACLs disabled, use AWS Identity and Access Management (IAM) policies or AWS Organizations service control policies (SCPs), as described in the next section.

### Disabling ACLs for all new buckets (bucket owner enforced)

The following example IAM policy denies the `s3:CreateBucket` permission for a specific IAM user or role unless the Bucket owner enforced setting is applied for Object Ownership. The key-value pair in the `Condition` block specifies `s3:x-amz-object-ownership` as its key and the `BucketOwnerEnforced` setting as its value. In other words, the IAM user can create buckets only if they set the Bucket owner enforced setting for Object Ownership and disable ACLs. You can also use this policy as a boundary SCP for your AWS organization.

#### JSON

****  

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "RequireBucketOwnerFullControl",
            "Action": "s3:CreateBucket",
            "Effect": "Deny",
            "Resource": "*",
            "Condition": {
                "StringNotEquals": {
                    "s3:x-amz-object-ownership": "BucketOwnerEnforced"
                }
            }
        }
    ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/ensure-object-ownership.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/ensure-object-ownership.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- The source marks user input placeholders with `{{...}}` (and `{{{{...}}}}` where the value sits inside another placeholder); they are kept verbatim.
- Omitted: the section "Requiring the bucket-owner-full-control canned ACL for Amazon S3 `PUT` operations (bucket owner preferred)" (its text, Note, bucket policy, AWS CLI copy example, the paragraph that says the operation fails without the canned ACL, and the `AccessDenied` error message), because the bucket policy only allows `s3:PutObject` with an `s3:x-amz-acl` condition, and https://docs.aws.amazon.com/AmazonS3/latest/userguide/example-bucket-policies-condition-keys.html (retrieved 2026-12-02) shows that the same permission can be granted "through some other policy" and that "To avoid such permission loopholes, you can write a stricter access policy by adding explicit deny".
- Caution: the first IAM policy example uses `"Resource": "*"` in a `Deny` statement (it denies `s3:CreateBucket` unless Bucket owner enforced is applied), so it is broad but restrictive; apply it as an IAM or Organizations policy only after checking which principals it affects.
- Omitted: the second paragraph of the introduction, which recommends updating the bucket policy to require the `bucket-owner-full-control` canned ACL for all `PUT` requests with the Bucket owner preferred setting, because it refers to the bucket policy of the omitted section above, and https://docs.aws.amazon.com/AmazonS3/latest/userguide/example-bucket-policies-condition-keys.html (retrieved 2026-12-02) shows that a policy that only allows such requests can be bypassed "through some other policy" unless you add an explicit deny.

## Related

- [README](./README.md)
- [Controlling ownership of objects and disabling ACLs for your bucket](./about-object-ownership.md)
- [Setting Object Ownership when you create a bucket](./object-ownership-new-bucket.md)
- [Troubleshooting](./object-ownership-error-responses.md)
