---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-security-iam.html
---

# Authorizing Regional endpoint API operations with IAM

## Signature / Usage

AWS Identity and Access Management (IAM) is an AWS service that helps administrators securely control access to AWS resources. IAM administrators control who can be authenticated (signed in) and authorized (have permissions) to use Amazon S3 resources in directory buckets and S3 Express One Zone operations. You can use IAM for no additional charge.

By default, users don't have permissions for directory buckets. To grant access permissions for directory buckets, you can use IAM to create users, groups, or roles and attach permissions to those identities. For more information about IAM, see [Security best practices in IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html) in the *IAM User Guide*.

To provide access, you can add permissions to your users, groups, or roles through the following means:
- **Users and groups in AWS IAM Identity Center** – Create a permission set. Follow the instructions in [Create a permission set](https://docs.aws.amazon.com/singlesignon/latest/userguide/get-started-create-a-permission-set.html) in the *AWS IAM Identity Center User Guide*.
- **Users managed in IAM through an identity provider** – Create a role for identity federation. Follow the instructions in [Creating a role for a third-party identity provider (federation)](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_create_for-idp.html) in the *IAM User Guide*.
- **IAM roles and users** – Create a role that your user can assume. Follow the instructions in [Creating a role to delegate permissions to an IAM user](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_create_for-user.html) in the *IAM User Guide*.

For more information about IAM for S3 Express One Zone, see the following topics.

**Topics**

- [Principals](#s3-express-security-iam-principals)
- [Resources](#s3-express-security-iam-resources)
- [Actions for directory buckets](#s3-express-security-iam-actions)
- [IAM identity-based policies for directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-security-iam-identity-policies.html)
- [Example bucket policies for directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-security-iam-example-bucket-policies.html)
- [AWS managed policies for Amazon S3 Express One Zone](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-one-zone-security-iam-awsmanpol.html)

### Principals

When you create a resource-based policy to grant access to your buckets, you must use the `Principal` element to specify the person or application that can make a request for an action or operation on that resource. For directory bucket policies, you can use the following principals:
- An AWS account
- An IAM user
- An IAM role
- A federated user

For more information, see [Principal](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_principal.html) in the *IAM User Guide*.

### Resources

Amazon Resource Names (ARNs) for directory buckets contain the `s3express` namespace, the AWS Region, the AWS account ID, and the directory bucket name, which includes the AWS Zone ID. (an Availability Zone or Local Zone ID).

To access and perform actions on your directory bucket, you must use the following ARN format:

```
arn:aws:s3express:{{region}}:{{account-id}}:bucket/{{base-bucket-name}}--{{zone-id}}--x-s3
```

To access and perform actions on your access point for a directory bucket, you must use the following ARN format:

Adapted (not in the official docs): the access point ARN starts with `arn:aws:s3express:` (one colon after `aws`), like the bucket ARN format above.

```
arn:aws:s3express:{{region}}:{{account-id}}:accesspoint/{{accesspoint-basename}}--{{zone-id}}--xa-s3
```

For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference-arns.html) in the *IAM User Guide*. For more information about resources, see [IAM JSON Policy Elements: Resource](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_resource.html) in the *IAM User Guide*.

### Actions for directory buckets

In an IAM identity-based policy or resource-based policy, you define which S3 actions are allowed or denied. Actions correspond to specific API operations. With directory buckets, you must use the S3 Express One Zone namespace to grant permissions, called `s3express`.

When you allow the `s3express:CreateSession` permission, the `CreateSession` API operation retrieves a temporary session token for all Zonal endpoint API (object level) operations. The session token returns credentials that are used for all other Zonal endpoint API operations, except `CopyObject`, `UploadPartCopy`, and `HeadBucket`, which must be authenticated and signed by using IAM credentials instead (they are still authorized by `s3express:CreateSession`). As a result, you don't grant access permissions to Zonal API operations with IAM policies. Instead, `CreateSession` enables access for all object level operations. For the list of Zonal API operations and permissions, see [Authenticating and authorizing requests](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-authenticating-authorizing.html).

To learn more about the `CreateSession` API operation, see [CreateSession](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateSession.html) in the *Amazon Simple Storage Service API Reference*.

You can specify the following actions in the `Action` element of an IAM policy statement. Use policies to grant permissions to perform an operation in AWS. When you use an action in a policy, you usually allow or deny access to the API operation with the same name. However, in some cases, a single action controls access to more than one API operation. Access to bucket-level actions can be granted in only IAM identity-based policies (user or role) and not bucket policies.

For more information about how to configure access point policies, see [Configuring IAM policies for using access points for directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-directory-buckets-policies.html).

For more information, see [Actions, resources, and condition keys for Amazon S3 Express](https://docs.aws.amazon.com/service-authorization/latest/reference/list_amazons3express.html).

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-security-iam.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-security-iam.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- In-page links of the form `#anchor` are kept as in the source; they point to section anchors of the original HTML page, which this skill does not reproduce, so they may not resolve here.
- Adapted (not in the official docs): the source writes the access point ARN as `arn:aws::s3express:...` (two colons after `aws`); the bucket ARN format on the same page is `arn:aws:s3express:...`, and the access point ARN uses the same format.
- Corrected from the official docs: the source says "used for all other Zonal endpoint API operations."; the `CopyObject` (https://docs.aws.amazon.com/AmazonS3/latest/API/API_CopyObject.html), `UploadPartCopy` (https://docs.aws.amazon.com/AmazonS3/latest/API/API_UploadPartCopy.html) and `HeadBucket` (https://docs.aws.amazon.com/AmazonS3/latest/API/API_HeadBucket.html) API references (API model commit `5f67801`, as recorded in `references/api/s3/operations-1.md`, `operations-4.md` and `operations-2.md`) each state that for directory buckets you must use IAM credentials for the operation instead of the temporary security credentials from `CreateSession`. The same API references state that the `s3express:CreateSession` permission is still required for these operations.
<!-- markdownlint-disable-file MD051 -->

## Related

- [IAM identity-based policies for directory buckets](./s3-express-security-iam-identity-policies.md)
- [Example bucket policies for directory buckets](./s3-express-security-iam-example-bucket-policies.md)
- [AWS managed policies for Amazon S3 Express One Zone](./s3-express-one-zone-security-iam-awsmanpol.md)
- [Authenticating and authorizing requests](./s3-express-authenticating-authorizing.md)
- [Configuring IAM policies for using access points for directory buckets](./access-points-directory-buckets-policies.md)
- [working-with-directory-buckets](./README.md)
