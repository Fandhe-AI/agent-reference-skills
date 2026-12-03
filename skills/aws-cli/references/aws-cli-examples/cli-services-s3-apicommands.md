---
source: https://docs.aws.amazon.com/cli/latest/userguide/cli-services-s3-apicommands.html
---

# Using API-Level (s3api) commands in the AWS CLI

## Signature / Usage

The API-level commands (contained in the `s3api` command set) provide direct access to the Amazon Simple Storage Service (Amazon S3) APIs, and enable some operations that are not exposed in the high-level `s3` commands. These commands are the equivalent of the other AWS services that provide API-level access to the services' functionality. For more information on the `s3` commands, see [Using high-level (s3) commands in the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/cli-services-s3-commands.html)

This topic provides examples that demonstrate how to use the lower-level commands that map to the Amazon S3 APIs. In addition, you can find examples for each S3 API command in the `s3api` section of the [AWS CLI version 2 reference guide](https://docs.aws.amazon.com/cli/latest/reference/s3api/index.html).

### Prerequisites

To run the `s3api` commands, you need to:
- Install and configure the AWS CLI. For more information, see [Installing or updating to the latest version of the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) and [Authentication and access credentials for the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-authentication.html).
- The profile that you use must have permissions that allow the AWS operations performed by the examples.
- Understand these Amazon S3 terms:
  - **Bucket** – A top-level Amazon S3 folder.
  - **Prefix** – An Amazon S3 folder in a bucket.
  - **Object** – Any item that's hosted in an Amazon S3 bucket.

### Apply a custom ACL

With high-level commands, you can use the `--acl` option to apply predefined access control lists (ACLs) to Amazon S3 objects. But you can't use that command to set bucket-wide ACLs. However, you can do this by using the ```[put-bucket-acl](https://docs.aws.amazon.com/cli/latest/reference/s3api/put-bucket-acl.html)` API-level command. 

The following example shows how to grant full control to two AWS accounts (identified by canonical user ID) and read permission to everyone. The identifier for "everyone" comes from a special URI that you pass as a parameter.

```
$ aws s3api put-bucket-acl --bucket {{amzn-s3-demo-bucket}} --grant-full-control 'id="{{canonical-user-id-1}}",id="{{canonical-user-id-2}}"' --grant-read 'uri="http://acs.amazonaws.com/groups/global/AllUsers"'
```

For details about how to construct the ACLs, see [PUT Bucket acl](https://docs.aws.amazon.com/AmazonS3/latest/API/RESTBucketPUTacl.html) in the *Amazon Simple Storage Service API Reference*. The `s3api` ACL commands in the CLI, such as `put-bucket-acl`, use the same [shorthand argument notation](https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-shorthand.html).

### Configure a logging policy

The API command `put-bucket-logging` configures a bucket logging policy. 

In the following example, the AWS account with canonical user ID *canonical-user-id* is granted full control over the log files, and all users have read access to them. Notice that the `put-bucket-acl` command is also required to grant the Amazon S3 log delivery system (specified by a URI) the permissions needed to read and write the logs to the bucket.

```
$ aws s3api put-bucket-acl --bucket {{amzn-s3-demo-bucket}} --grant-read-acp 'URI="http://acs.amazonaws.com/groups/s3/LogDelivery"' --grant-write 'URI="http://acs.amazonaws.com/groups/s3/LogDelivery"'
$ aws s3api put-bucket-logging --bucket {{amzn-s3-demo-bucket}} --bucket-logging-status file://logging.json
```

The `logging.json` file in the previous command has the following content.

```
{
  "LoggingEnabled": {
    "TargetBucket": "amzn-s3-demo-bucket",
    "TargetPrefix": "amzn-s3-demo-bucketLogs/",
    "TargetGrants": [
      {
        "Grantee": {
          "Type": "CanonicalUser",
          "ID": "{{canonical-user-id}}"
        },
        "Permission": "FULL_CONTROL"
      },
      {
        "Grantee": {
          "Type": "Group",
          "URI": "http://acs.amazonaws.com/groups/global/AllUsers"
        },
        "Permission": "READ"
      }
    ]
  }
}
```

### Resources

**AWS CLI reference:**
- [`aws s3api`](https://docs.aws.amazon.com/cli/latest/reference/s3api/index.html)
- [`aws s3api put-bucket-acl`](https://docs.aws.amazon.com/cli/latest/reference/s3api/put-bucket-acl.html)
- [`aws s3api put-bucket-logging`](https://docs.aws.amazon.com/cli/latest/reference/s3api/put-bucket-logging.html)

**Service reference:**
- [Working with Amazon S3 buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingBucket.html) in the *Amazon S3 User Guide*
- [Working with Amazon S3 objects](https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingObjects.html) in the *Amazon S3 User Guide*
- [Listing keys hierarchically using a prefix and delimiter](https://docs.aws.amazon.com/AmazonS3/latest/userguide/ListingKeysHierarchy.html) in the *Amazon S3 User Guide*
- [Abort multipart uploads to an S3 bucket using the AWS SDK for .NET (low-level)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/LLAbortMPUnet.html) in the *Amazon S3 User Guide*

## Notes

- Corrected from the official docs: the source grants permissions by email address (`emailaddress=` and `AmazonCustomerByEmail`); Amazon S3 ended support for email address grantees on 2025-10-01 (see skills/aws-s3/references/api/s3/operations-3.md), so the examples use canonical user IDs (`id=` and `CanonicalUser`).
- Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-services-s3-apicommands.html (Markdown twin https://docs.aws.amazon.com/cli/latest/userguide/cli-services-s3-apicommands.md; retrieved 2026-12-02; guide Document history latest entry 2025-03-20)
- Mechanical change: the page-internal links are written as absolute URLs of this page, list-marker and link-text spacing is normalized to satisfy markdownlint, and the Topics list is omitted; the text is unchanged.
- The ACL examples (`put-bucket-acl`, the log delivery ACL for `put-bucket-logging`) apply only to buckets with ACLs enabled. With Object Ownership set to Bucket owner enforced (the default for new buckets), ACLs are disabled and these calls fail with `AccessControlListNotSupported`; set permissions with a bucket policy instead (see the aws-s3 skill, skills/aws-s3/references/api/s3/operations-3.md).
- The `put-bucket-acl` example with `--grant-read ... AllUsers` and the logging JSON that grants READ to AllUsers are intentional examples of public access; avoid them for data that is not meant to be public, and restrict grants to the principals you need.
- `aws s3api` maps one-to-one to Amazon S3 API operations (covered by the aws-s3 skill); the high-level `aws s3` commands are on the sibling page.
- The commands in this page are examples run against your own AWS account and incur the usual charges. Resource names, IDs, and ARNs in the examples are placeholders; replace them with your own values and run the commands only in an account and Region where changes are acceptable.

## Related

- [aws-cli-examples](./README.md)
- [Using high-level (s3) commands in the AWS CLI](./cli-services-s3-commands.md)
- [Scripting example for the Amazon S3 bucket lifecycle in the AWS CLI](./cli-services-s3-lifecycle-example.md)
