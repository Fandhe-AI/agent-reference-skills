---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-get-started.html
---

# Getting started with S3 Access Grants

## Signature / Usage

Amazon S3 Access Grants is an Amazon S3 feature that provides a scalable access control solution for your S3 data. S3 Access Grants is an S3 credential vendor, meaning that you register with S3 Access Grants your list of grants and at what level. Thereafter, when users or clients need access to your S3 data, they first ask S3 Access Grants for credentials. If there is a corresponding grant that authorizes access, S3 Access Grants vends temporary, least-privilege access credentials. The users or clients can then use S3 Access Grants vended credentials to access your S3 data. With that in mind, if your S3 data requirements mandate a complex or large permission configuration, you can use S3 Access Grants to scale S3 data permissions for users, groups, roles, and applications.

For most use cases, you can manage access control for your S3 data by using AWS Identity and Access Management (IAM) with bucket policies or IAM identity-based policies.

However, if you have complex S3 access control requirements, such as the following, you could benefit greatly from using S3 Access Grants:
- You are running into the bucket policy size limit of 20 KB.
- You grant human identities, for example, Microsoft Entra ID (formerly Azure Active Directory), Okta, or Ping users and groups, access to S3 data for analytics and big data.
- You must provide cross-account access without making frequent updates to IAM policies.
- Your data is unstructured and object-level rather than structured, in row and column format.

The S3 Access Grants workflow is as follows:

| Steps | Description |
| --- | --- |
| 1 | [Create an S3 Access Grants instance](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-instance.html)To get started, initiate an S3 Access Grants instance that will contain your individual access grants.  |
| 2 | [Register a location](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-location.html)Second, register an S3 data location (such as the default, `s3://`) and then specify a default IAM role that S3 Access Grants assumes when providing access to the S3 data location. You can also add custom locations to specific buckets or prefixes and map those to custom IAM roles.  |
| 3 | [Create grants](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-grant.html)Create individual permission grants. Specify in these permission grants the registered S3 location, the scope of data access within the location, the identity of the grantee, and their access level (`READ`, `WRITE`, or `READWRITE`). |
| 4 | [Request access to S3 data](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-credentials.html)When users, applications, and AWS services want to access S3 data, they first make an access request. S3 Access Grants determines if the request should be authorized. If there is a corresponding grant that authorizes access, S3 Access Grants uses the registered location's IAM role that's associated with that grant to vend temporary credentials back to the requester. |
| 5 | [Access S3 data](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-get-data.html)Applications use the temporary credentials vended by S3 Access Grants to access S3 data. |

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-instance-create.html.

```
aws s3control create-access-grants-instance \
--account-id {{111122223333}} \
--region {{us-east-2}}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-get-started.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-get-started.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-instance-create.html (retrieved 2026-12-02): the source page has no code block of its own; it shows the AWS CLI command for the first step of getting started, creating an S3 Access Grants instance.

## Related

- [access-control](./README.md)
- [Managing access with S3 Access Grants](./access-grants.md)
- [S3 Access Grants concepts](./access-grants-concepts.md)
- [S3 Access Grants and corporate directory identities](./access-grants-directory-ids.md)
- [Create an S3 Access Grants instance](./access-grants-instance-create.md)
- [Get the details of an S3 Access Grants instance](./access-grants-instance-view.md)
- [List your S3 Access Grants instances](./access-grants-instance-list.md)
