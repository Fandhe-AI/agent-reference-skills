---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/ensure-object-ownership.html
---

# Disabling ACLs for all new buckets and enforcing Object Ownership

## Signature / Usage

We recommend that you disable ACLs on your Amazon S3 buckets. You can do this by applying the Bucket owner enforced setting for S3 Object Ownership. When you apply this setting, ACLs are disabled and you automatically own and have full control over all objects in your bucket. To require that all new buckets are created with ACLs disabled, use AWS Identity and Access Management (IAM) policies or AWS Organizations service control policies (SCPs), as described in the next section.

To enforce object ownership for new objects without disabling ACLs, you can apply the Bucket owner preferred setting. When you apply this setting, we strongly recommend that you update your bucket policy to require the `bucket-owner-full-control` canned ACL for all `PUT` requests to your bucket. Make sure you also update your clients to send the `bucket-owner-full-control` canned ACL to your bucket from other accounts.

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

### Requiring the bucket-owner-full-control canned ACL for Amazon S3 `PUT` operations (bucket owner preferred)

With the Bucket owner preferred setting for Object Ownership, you, as the bucket owner, own and have full control over new objects that other accounts write to your bucket with the `bucket-owner-full-control` canned ACL. However, if other accounts write objects to your bucket without the `bucket-owner-full-control` canned ACL, the object writer maintains full control access. You, as the bucket owner, can implement a bucket policy that allows writes only if they specify the `bucket-owner-full-control` canned ACL.

> [!NOTE]
> If you have ACLs disabled with the Bucket owner enforced setting, you, as the bucket owner, automatically own and have full control over all the objects in your bucket. You don't need to use this section to update your bucket policy to enforce object ownership for the bucket owner.

The following bucket policy specifies that account {{`111122223333`}} can upload objects to {{`amzn-s3-demo-bucket`}} only when the object's ACL is set to `bucket-owner-full-control`. Be sure to replace {{`111122223333`}} with your account and {{`amzn-s3-demo-bucket`}} with the name of your bucket.

#### JSON

****  

```json
{
   "Version":"2012-10-17",
   "Statement": [
      {
         "Sid": "OnlyAllowWritesToMyBucketWithBucketOwnerFullControl",
         "Effect": "Allow",
         "Principal": {
            "AWS": [
               "arn:aws:iam::{{111122223333}}:user/{{ExampleUser}}"
            ]
         },
         "Action": [
            "s3:PutObject"
         ],
         "Resource": "arn:aws:s3:::{{amzn-s3-demo-bucket}}/*",
         "Condition": {
            "StringEquals": {
               "s3:x-amz-acl": "bucket-owner-full-control"
            }
         }
      }
   ]
}
```

The following is an example copy operation that includes the `bucket-owner-full-control` canned ACL by using the AWS Command Line Interface (AWS CLI).

```bash
aws s3 cp {{file.txt}} s3://{{amzn-s3-demo-bucket}} --acl bucket-owner-full-control
```

After the bucket policy is put into effect, if the client does not include the `bucket-owner-full-control` canned ACL, the operation fails, and the uploader receives the following error: 

`An error occurred (AccessDenied) when calling the PutObject operation: Access Denied`.

> [!NOTE]
> If clients need access to objects after uploading, you must grant additional permissions to the uploading account. For information about granting accounts access to your resources, see [Walkthroughs that use policies to manage access to your Amazon S3 resources](https://docs.aws.amazon.com/AmazonS3/latest/userguide/example-walkthroughs-managing-access.html).

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/ensure-object-ownership.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/ensure-object-ownership.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- The source marks user input placeholders with `{{...}}` (and `{{{{...}}}}` where the value sits inside another placeholder); they are kept verbatim.
- Caution: the conditional `Allow` statement alone does not force the ACL. If the principal receives `s3:PutObject` through any other statement without the condition (for example an IAM policy or group permission), uploads without the `bucket-owner-full-control` canned ACL succeed. The "operation fails" statement above holds only when no other statement allows `s3:PutObject`; to enforce the header in every case, add an explicit `Deny` on `s3:PutObject` with `StringNotEquals` on `s3:x-amz-acl` (see the explicit deny example in `example-bucket-policies-condition-keys.md`).
- Caution: an upload that sends the `x-amz-acl` header on a bucket with ACLs enabled also needs the `s3:PutObjectAcl` permission for the uploading principal, granted in its IAM policy or in the bucket policy. The example policy grants only `s3:PutObject` as in the source; add `s3:PutObjectAcl` where your setup requires it.
- Caution: the first IAM policy example uses `"Resource": "*"` in a `Deny` statement (it denies `s3:CreateBucket` unless Bucket owner enforced is applied), so it is broad but restrictive; apply it as an IAM or Organizations policy only after checking which principals it affects.

## Related

- [README](./README.md)
- [Controlling ownership of objects and disabling ACLs for your bucket](./about-object-ownership.md)
- [Setting Object Ownership when you create a bucket](./object-ownership-new-bucket.md)
- [Troubleshooting](./object-ownership-error-responses.md)
