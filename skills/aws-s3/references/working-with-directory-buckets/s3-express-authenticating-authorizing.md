---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-authenticating-authorizing.html
---

# Authenticating and authorizing requests

## Signature / Usage

By default, directory buckets are private and can be accessed only by users who are explicitly granted access. The access control boundary for directory buckets is set only at the bucket level. In contrast, the access control boundary for general purpose buckets can be set at the bucket, prefix, or object tag level. This difference means that directory buckets (and access points for directory buckets) are the only resources that you can include in bucket policies or IAM identity policies for S3 Express One Zone access.

Amazon S3 Express One Zone supports both AWS Identity and Access Management (AWS IAM) authorization and session-based authorization:
- To use Regional endpoint API operations (bucket-level, or control plane, operations) with S3 Express One Zone, you use the IAM authorization model, which doesn't involve session management. Permissions are granted for actions individually. For more information, see [Authorizing Regional endpoint API operations with IAM](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-security-iam.html).
- To use Zonal endpoint API operations (object-level, or data plane, operations), except for `CopyObject`, `UploadPartCopy`, and `HeadBucket`, you use the `CreateSession` API operation to create and manage sessions that are optimized for low-latency authorization of data requests. To retrieve and use a session token, you must allow the `s3express:CreateSession` action for your directory bucket in an identity-based policy or a bucket policy. For more information, see [Authorizing Regional endpoint API operations with IAM](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-security-iam.html). If you're accessing S3 Express One Zone in the Amazon S3 console, through the AWS Command Line Interface (AWS CLI), or by using the AWS SDKs, S3 Express One Zone creates a session on your behalf.

With the `CreateSession` API operation, you authenticate and authorize requests through a new session-based mechanism. You can use `CreateSession` to request temporary credentials that provide low-latency access to your bucket. These temporary credentials are scoped to a specific directory bucket.

To work with `CreateSession`, we recommend using the latest version of the AWS SDKs or using the AWS Command Line Interface (AWS CLI). The supported AWS SDKs and the AWS CLI handle session establishment, refreshment, and termination on your behalf.

You use session tokens with only Zonal (object-level) operations (except for `CopyObject`, `UploadPartCopy`, and `HeadBucket`) to distribute the latency that’s associated with authorization over a number of requests in a session. For Regional endpoint API operations (bucket-level operations), you use IAM authorization, which doesn’t involve managing a session. For more information, see [Authorizing Regional endpoint API operations with IAM](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-security-iam.html) and [Authorizing Zonal endpoint API operations with `CreateSession`](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-create-session.html).

### How API operations are authenticated and authorized

The following table lists authentication and authorization information for directory bucket API operations. For each API operation, the table shows the API operation name, IAM policy action, endpoint type (Regional or Zonal), and authorization mechanism (IAM or session-based). This table also indicates whether cross-account access is supported. Access to bucket-level actions can be granted only in IAM identity-based policies (user or role), not bucket policies.

| API | Endpoint type | IAM action | Cross-account access |
| --- | --- | --- | --- |
| CreateBucket | Regional | s3express:CreateBucket | No |
| DeleteBucket | Regional | s3express:DeleteBucket | No |
| DeleteBucketInventoryConfiguration | Regional | s3express:PutInventoryConfiguration | No |
| DeleteBucketPolicy | Regional | s3express:DeleteBucketPolicy | No |
| GetBucketInventoryConfiguration | Regional | s3express:GetInventoryConfiguration | No |
| GetBucketPolicy | Regional | s3express:GetBucketPolicy | No |
| ListBucketInventoryConfigurations | Regional | s3express:GetInventoryConfiguration | No |
| ListDirectoryBuckets | Regional | s3express:ListAllMyDirectoryBuckets | No |
| PutBucketInventoryConfiguration | Regional | s3express:PutInventoryConfiguration | No |
| PutBucketPolicy | Regional | s3express:PutBucketPolicy | No |
| CreateSession | Zonal | s3express:CreateSession | Yes |
| CopyObject | Zonal | s3express:CreateSession | Yes  |
| DeleteObject | Zonal | s3express:CreateSession | Yes  |
| DeleteObjects | Zonal | s3express:CreateSession | Yes  |
| HeadObject | Zonal | s3express:CreateSession | Yes  |
| PutObject | Zonal | s3express:CreateSession | Yes |
| RenameObject | Zonal | s3express:CreateSession | No |
| GetObjectAttributes | Zonal | s3express:CreateSession | Yes |
| ListObjectsV2 | Zonal | s3express:CreateSession | Yes  |
| HeadBucket | Zonal | s3express:CreateSession | Yes  |
| CreateMultipartUpload | Zonal | s3express:CreateSession | Yes |
| UploadPart | Zonal | s3express:CreateSession | Yes  |
| UploadPartCopy | Zonal | s3express:CreateSession | Yes  |
| CompleteMultipartUpload | Zonal | s3express:CreateSession | Yes  |
| AbortMultipartUpload | Zonal | s3express:CreateSession | Yes  |
| ListParts | Zonal | s3express:CreateSession | Yes  |
| ListMultipartUploads | Zonal | s3express:CreateSession | Yes  |
| ListAccessPointsForDirectoryBuckets | Regional | s3express:ListAccessPointsForDirectoryBuckets | Yes |
| GetAccessPointScope | Regional | s3express:GetAccessPointScope | Yes |
| PutAccessPointScope | Regional | s3express:PutAccessPointScope | Yes |
| DeleteAccessPointScope | Regional | s3express:DeleteAccessPointScope | Yes |

**Topics**

- [How API operations are authenticated and authorized](#s3-express-security-iam-authorization)
- [Authorizing Regional endpoint API operations with IAM](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-security-iam.html)
- [Authorizing Zonal endpoint API operations with `CreateSession`](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-create-session.html)

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-security-iam-identity-policies.html

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "AllowRegionalEndpointAPIs",
            "Effect": "Allow",
            "Action": [
                "s3express:CreateBucket",
                "s3express:DeleteBucket",
                "s3express:DeleteBucketPolicy",
                "s3express:GetBucketPolicy",
                "s3express:PutBucketPolicy",
                "s3express:GetEncryptionConfiguration",
                "s3express:PutEncryptionConfiguration",
                "s3express:GetLifecycleConfiguration",
                "s3express:PutLifecycleConfiguration",
                "s3express:GetInventoryConfiguration",
                "s3express:PutInventoryConfiguration",
                "s3express:GetMetricsConfiguration",
                "s3express:PutMetricsConfiguration"
            ],
            "Resource": "arn:aws:s3express:{{region}}:{{account-id}}:bucket/{{bucket-base-name--zone-id--x-s3}}"
        },
        {
            "Sid": "AllowListAndCreateSession",
            "Effect": "Allow",
            "Action": [
                "s3express:ListAllMyDirectoryBuckets",
                "s3express:CreateSession"
            ],
            "Resource": "*"
        }
    ]
}
```

### Authorizing Zonal endpoint API operations with `CreateSession`

To use Zonal endpoint API operations (object-level, or data plane operations), except for `CopyObject`, `UploadPartCopy`, and `HeadBucket`, you use the `CreateSession` API operation to create and manage sessions that are optimized for low-latency authorization of data requests. To retrieve and use a session token, you must allow the `s3express:CreateSession` action for your directory bucket in an identity-based policy or a bucket policy. For more information, see [Authorizing Regional endpoint API operations with IAM](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-security-iam.html). If you're accessing S3 Express One Zone in the Amazon S3 console, through the AWS Command Line Interface (AWS CLI), or by using the AWS SDKs, S3 Express One Zone creates a session on your behalf. However, you can't modify the `SessionMode` parameter when using the AWS CLI or AWS SDKs.

If you use the Amazon S3 REST API, you can then use the `CreateSession` API operation to obtain temporary security credentials that include an access key ID, a secret access key, a session token, and an expiration time. The temporary credentials provide the same permissions as long-term security credentials, such as IAM user credentials, but temporary security credentials must include a session token.

**Session Mode**

Session mode defines the scope of the session. If the session mode is not specified in the CreateSession API request, the CreateSession action will attempt to create the session with the maximum allowable privilege, attempting `ReadWrite` first, then falling back to `ReadOnly` only if `ReadWrite` is not permitted by the policies. In your bucket policy, you can specify the `s3express:SessionMode` condition key to explicitly control who can create a `ReadWrite` or `ReadOnly` session. For more information about `ReadWrite` or `ReadOnly` sessions, see the `x-amz-create-session-mode` parameter for [CreateSession](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateSession.html) in the *Amazon S3 API Reference*. For more information about the bucket policy to create, see [Example bucket policies for directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-security-iam-example-bucket-policies.html).

**Session Token**

When you make a call by using temporary security credentials, the call must include a session token. The session token is returned along with the temporary credentials. A session token is scoped to your directory bucket and is used to verify that the security credentials are valid and haven't expired. To protect your sessions, temporary security credentials expire after 5 minutes.

**`CopyObject`, `UploadPartCopy`, and `HeadBucket`**

Temporary security credentials are scoped to a specific directory bucket and are automatically enabled for all Zonal (object-level) operation API calls to a given directory bucket. Unlike other Zonal endpoint API operations, `CopyObject`, `UploadPartCopy`, and `HeadBucket` don't use `CreateSession` authentication. All `CopyObject`, `UploadPartCopy`, and `HeadBucket` requests must be authenticated and signed by using IAM credentials. However, `CopyObject` and `HeadBucket` are still authorized by `s3express:CreateSession`, like other Zonal endpoint API operations.

For more information, see [CreateSession](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateSession.html) in the *Amazon Simple Storage Service API Reference*.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-authenticating-authorizing.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-authenticating-authorizing.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-create-session.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-create-session.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29): merged as "Authorizing Zonal endpoint API operations with `CreateSession`" (decision 2026-12-02).
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-security-iam-identity-policies.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed because it shows an identity-based IAM policy that allows `CreateSession` and the Regional endpoint API operations, which are the authentication and authorization steps this page describes.
- The borrowed identity-based policy has a second statement with `"Resource": "*"` for `s3express:ListAllMyDirectoryBuckets` and `s3express:CreateSession`, which allows `CreateSession` for all directory buckets. It is intentionally broad as in the source; for real use, narrow `Resource` for `CreateSession` to the bucket ARNs you need.
- In-page links of the form `#anchor` are kept as in the source; they point to section anchors of the original HTML page, which this skill does not reproduce, so they may not resolve here.
- Corrected from the official docs: the source says "`CopyObject` and `HeadBucket`"; the `UploadPartCopy` API reference (https://docs.aws.amazon.com/AmazonS3/latest/API/API_UploadPartCopy.html; API model commit `5f67801`, as recorded in `references/api/s3/operations-4.md`) states "Directory buckets - You must use IAM credentials to authenticate and authorize your access to the `UploadPartCopy` API operation, instead of using the temporary security credentials through the `CreateSession` API operation.", so `UploadPartCopy` is listed together with `CopyObject` and `HeadBucket` as an exception. The `s3express:CreateSession` permission is still required.
- Corrected from the official docs: the source says "`CopyObject` and `HeadBucket` don't use `CreateSession` authentication. All `CopyObject` and `HeadBucket`"; the same `UploadPartCopy` API reference applies to this sentence.
- Corrected from the official docs: the source says "directory buckets are the only resource"; the Service Authorization Reference for Amazon S3 Express (https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3express.html; as recorded in `references/iam-actions/s3express.md`, retrieved 2026-12-01) lists the resource types `accesspoint` and `bucket` for `s3express:CreateSession`, so access points for directory buckets can also be used in these policies.
- Corrected from the official docs: the source says "Zonal" in the rows for `ListAccessPointsForDirectoryBuckets`, `GetAccessPointScope`, `PutAccessPointScope` and `DeleteAccessPointScope`; the Directory bucket API operations page (https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-APIs.html, retrieved 2026-12-02) lists these four operations under "Regional endpoint API operations". The `s3express:*` permissions in the rows are unchanged.
- Source inconsistency: the table lists `HeadBucket` as a Zonal operation authenticated with `CreateSession`, while the `HeadBucket` API reference (https://docs.aws.amazon.com/AmazonS3/latest/API/API_HeadBucket.html; `references/api/s3/operations-2.md`) states that for directory buckets you must use IAM credentials instead of the temporary `CreateSession` credentials, as the text above says. The row is kept as in the source.
<!-- markdownlint-disable-file MD051 -->

## Related

- [Authorizing Regional endpoint API operations with IAM](./s3-express-security-iam.md)
- [IAM identity-based policies for directory buckets](./s3-express-security-iam-identity-policies.md)
- [Example bucket policies for directory buckets](./s3-express-security-iam-example-bucket-policies.md)
- [working-with-directory-buckets](./README.md)
