---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants.html
---

# Managing access with S3 Access Grants

## Signature / Usage

To adhere to the principle of least privilege, you define granular access to your Amazon S3 data based on applications, personas, groups, or organizational units. You can use various approaches to achieve granular access to your data in Amazon S3, depending on the scale and complexity of the access patterns.

The simplest approach for managing access to small-to-medium numbers of datasets in Amazon S3 by AWS Identity and Access Management (IAM) principals is to define [IAM permission policies](https://docs.aws.amazon.com/AmazonS3/latest/userguide/user-policies.html) and [S3 bucket policies](https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucket-policies.html). This strategy works, so long as the necessary policies fit within the policy size limits of S3 bucket policies (20 KB) and IAM policies (6,144 characters for each managed policy; for inline policies, 2,048 characters per user, 10,240 characters per role, and 5,120 characters per group), and within the [number of IAM principals allowed per account](https://docs.aws.amazon.com/general/latest/gr/iam-service.html).

As your number of datasets and use cases scales, you might require more policy space. An approach that offers significantly more space for policy statements is to use [S3 Access Points](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points.html) as additional endpoints for S3 buckets, because each access point can have its own policy. You can define quite granular access control patterns, because you can have thousands of access points per AWS Region per account, with a policy up to 20 KB in size for each access point. Although S3 Access Points increases the amount of policy space available, it requires a mechanism for clients to discover the right access point for the right dataset.

A third approach is to implement an [IAM session broker](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_common-scenarios_federated-users.html) pattern, in which you implement access-decision logic and dynamically generate short-term IAM session credentials for each access session. While the IAM session broker approach supports arbitrarily dynamic permissions patterns and scales effectively, you must build the access-pattern logic.

Instead of using these approaches, you can use S3 Access Grants to manage access to your Amazon S3 data. S3 Access Grants provides a simplified model for defining access permissions to data in Amazon S3 by prefix, bucket, or object. In addition, you can use S3 Access Grants to grant access to both IAM principals and directly to users or groups from your corporate directory.

You commonly define permissions to data in Amazon S3 by mapping users and groups to datasets. You can use S3 Access Grants to define direct access mappings of S3 prefixes to users and roles within Amazon S3 buckets and objects. With the simplified access scheme in S3 Access Grants, you can grant read-only, write-only, or read-write access on a per-S3-prefix basis to both IAM principals and directly to users or groups from a corporate directory. With these S3 Access Grants capabilities, applications can request data from Amazon S3 on behalf of the application's current authenticated user.

When you use S3 Access Grants with trusted identity propagation, your applications can make requests to AWS services, including S3 Access Grants, on behalf of an authenticated user. Your users can sign in through IAM federation with your external identity provider or through AWS IAM Identity Center. Your applications no longer need to first map the user to an IAM principal. Because the user's identity is propagated all the way to Amazon S3, each [AWS CloudTrail](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-user-guide.html) data event for Amazon S3 contains a direct reference to the user on whose behalf the data was accessed. For more information, see [S3 Access Grants and corporate directory identities](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-directory-ids.html).

For more information about S3 Access Grants, see the following topics.

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-instance-create.html.

```
aws s3control create-access-grants-instance \
--account-id {{111122223333}} \
--region {{us-east-2}}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Corrected from the official docs: the source says "IAM policies (5 KB)"; the IAM and AWS STS quotas page (https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_iam-quotas.html, retrieved 2026-12-02; owned by the aws-iam skill) states "The size of each managed policy can't exceed 6,144 characters" and, for the total size of inline policies per entity, "User policy size can't exceed 2,048 characters", "Role policy size can't exceed 10,240 characters" and "Group policy size can't exceed 5,120 characters".
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-instance-create.html (retrieved 2026-12-02): the source page has no code block of its own; it shows the AWS CLI command that creates the S3 Access Grants instance this page introduces.

## Related

- [access-control](./README.md)
- [S3 Access Grants concepts](./access-grants-concepts.md)
- [S3 Access Grants and corporate directory identities](./access-grants-directory-ids.md)
- [Getting started with S3 Access Grants](./access-grants-get-started.md)
- [Create an S3 Access Grants instance](./access-grants-instance-create.md)
- [Get the details of an S3 Access Grants instance](./access-grants-instance-view.md)
- [List your S3 Access Grants instances](./access-grants-instance-list.md)
- [Associate or disassociate your IAM Identity Center instance](./access-grants-instance-idc.md)
- [Delete an S3 Access Grants instance](./access-grants-instance-delete.md)
- [Register a location](./access-grants-location-register.md)
- [View the details of a registered location](./access-grants-location-view.md)
- [Update a registered location](./access-grants-location-edit.md)
- [Delete a registered location](./access-grants-location-delete.md)
- [Create grants](./access-grants-grant-create.md)
- [View a grant](./access-grants-grant-view.md)
- [Delete a grant](./access-grants-grant-delete.md)
- [Request access to Amazon S3 data through S3 Access Grants](./access-grants-credentials.md)
- [Accessing S3 data using credentials vended by S3 Access Grants](./access-grants-get-data.md)
- [List the caller's access grants](./access-grants-list-grants.md)
- [S3 Access Grants cross-account access](./access-grants-cross-accounts.md)
- [Managing tags for S3 Access Grants](./access-grants-tagging.md)
- [S3 Access Grants limitations](./access-grants-limitations.md)
- [S3 Access Grants integrations](./access-grants-integrations.md)
