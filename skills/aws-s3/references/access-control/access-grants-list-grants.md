---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-list-grants.html
---

# List the caller's access grants

## Signature / Usage

S3 data owners can use S3 Access Grants to create access grants for AWS Identity and Access Management (IAM) identities or for corporate directory identities from AWS IAM Identity Center or IAM federation. For a session that carries a corporate user's identity, `ListCallerAccessGrants` returns the grants that match the IAM role, the user, the user's groups, and the user's attributes. For more information, see [Which grants match each sign-in type](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-directory-ids.html#access-grants-directory-ids-matching).

For sessions from IAM federation or from an IAM Identity Center instance that uses the simplified experience for trusted identity propagation, `ListCallerAccessGrants` doesn't return application-scoped grants, because those grants don't match these sessions.

IAM identities and directory identities can in turn use the `ListCallerAccessGrants` API to list all of the Amazon S3 buckets, prefixes, and objects they can access, as defined by their S3 Access Grants. Use this API to discover all of the S3 data an IAM or directory identity can access through S3 Access Grants.

By default, `ListCallerAccessGrants` returns grants from the S3 Access Grants instance in the AWS account ID you provide. To list grants across your own instance and every instance shared with you through AWS Resource Access Manager (AWS RAM), set the `instanceScope` parameter to `ALL`. Each returned grant includes the `AccessGrantsInstanceArn` of the instance it belongs to, so you can tell which account owns it.

You can use this feature to build applications that show the data that is accessible to specific end-users. For example, the AWS Storage Browser for S3, an open source UI component that customers use to access S3 buckets, uses this feature to present end-users with the data that they have access to in Amazon S3, based on their S3 Access Grants. Another example is when building an application for browsing, uploading, or downloading data in Amazon S3, you can use this feature to build a tree structure in your application that an end-user could then browse.

> [!NOTE]
> For corporate directory identities, `ListCallerAccessGrants` also returns the grants for the IAM role that the session uses. If your IAM identity provider is [configured for group-based access](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_federation_configure_group_access.html), or your IAM Identity Center instance uses the simplified experience, and S3 Access Grants can't find the user, it denies the request.

The grantee whether an IAM identity, or a corporate directory identity can get a list of their access grants by using the AWS Command Line Interface (AWS CLI), the Amazon S3 REST API, and the AWS SDKs.

### Using the AWS CLI

To install the AWS CLI, see [Installing the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) in the *AWS Command Line Interface User Guide*.

To use the following example command, replace the `{{user input placeholders}}` with your own information.

**Example List a caller's access grants across all shared instances**
You can list all the grants you have access to across the instances shared with you by setting the `instanceScope` parameter to `ALL`.
Request:

```
aws s3control list-caller-access-grants \
--account-id {{111122223333}} \
--instance-scope ALL \
--region {{us-east-2}} \
--max-results 5
```
Response (grants returned from two different accounts' instances):

```
{
	"CallerAccessGrantsList": [
		{
			"Permission": "READWRITE",
			"GrantScope": "s3://{{amzn-s3-demo-bucket}}/{{prefix1/}}*",
			"ApplicationArn": "NA",
			"AccessGrantsInstanceArn": "arn:aws:s3:{{us-east-2}}:{{111122223333}}:access-grants/default"
		},
		{
			"Permission": "READ",
			"GrantScope": "s3://{{amzn-s3-demo-other-bucket}}/{{reports/}}*",
			"ApplicationArn": "NA",
			"AccessGrantsInstanceArn": "arn:aws:s3:{{us-east-2}}:{{444455556666}}:access-grants/default"
		}
	]
}
```

### Using the REST API

For information about the Amazon S3 REST API support for getting a list of the API caller's access grants, see [ListCallerAccessGrants](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_ListCallerAccessGrants.html) in the *Amazon Simple Storage Service API Reference*.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-list-grants.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-list-grants.md; retrieved 2026-12-23; guide Document history latest entry 2026-12-17)
- Omitted: the examples "List a caller's access grants" and "List a caller's access grants for a bucket" (requests and responses), because the requests do not run as written (the `--region` line has no line continuation, so `--max-results` and `--grant-scope` are not passed, and the `--grant-scope` value has an extra `"`; the rendered page retrieved 2026-12-08 shows the same).
- Dropped languages: Java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).

## Related

- [access-control](./README.md)
- [Managing access with S3 Access Grants](./access-grants.md)
- [Delete a grant](./access-grants-grant-delete.md)
- [Request access to Amazon S3 data through S3 Access Grants](./access-grants-credentials.md)
- [Accessing S3 data using credentials vended by S3 Access Grants](./access-grants-get-data.md)
- [S3 Access Grants cross-account access](./access-grants-cross-accounts.md)
- [Managing tags for S3 Access Grants](./access-grants-tagging.md)
- [S3 Access Grants limitations](./access-grants-limitations.md)
