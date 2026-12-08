---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/configuring-block-public-access-account.html
---

# Configuring block public access settings for your account

## Signature / Usage

> [!IMPORTANT]
> If your account is managed by an organization-level Block Public Access policy, you cannot modify these account-level settings. Organization-level policies override account-level configurations. For more information on centralized management options, see [S3 policy](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_s3.html) in the *AWS Organizations user guide*.

Amazon S3 Block Public Access provides settings for access points, buckets, organizations, and accounts to help you manage public access to Amazon S3 resources. By default, new buckets, access points, and objects do not allow public access. For more information, see [Blocking public access to your Amazon S3 storage](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-control-block-public-access.html).

> [!NOTE]
> Account level settings override settings on individual objects. Configuring your account to block public access will override any public access settings made to individual objects within your account. When organization-level policies are active, account-level settings automatically inherit from the organization policy and cannot be modified directly.

You can use the S3 console, AWS CLI, AWS SDKs, and REST API to configure block public access settings for all the buckets in your account when not managed by organization policies. For more information, see the sections below.

To configure block public access settings for your buckets, see [Configuring block public access settings for your S3 buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/configuring-block-public-access-bucket.html). For information about access points, see [Performing block public access operations on an access point](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-control-block-public-access.html#access-control-block-public-access-examples-access-point).

### Using the S3 console

Amazon S3 block public access prevents the application of any settings that allow public access to data within S3 buckets. This section describes how to edit block public access settings for all the S3 buckets in your AWS account. For more information about blocking public access, see [Blocking public access to your Amazon S3 storage](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-control-block-public-access.html).

**To edit block public access settings for all the S3 buckets in an AWS account**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the navigation pane, choose **Account and organization settings**.

1. Under **Block Public Access settings for this account**:

1. Choose **Edit** to change the block public access settings for all the buckets in your AWS account.

1. Choose the settings that you want to change, and then choose **Save changes**.

1. When you're asked for confirmation, enter **confirm**. Then choose **Confirm** to save your changes.

If you receive an error message that says, "This account does not allow changes to its account-level S3 Block Public Access settings due to an organizational S3 Block Public Access policy in effect," your account is managed by organization-level policies. Contact your organization administrator to modify these settings.

### Using the AWS CLI

You can use Amazon S3 Block Public Access through the AWS CLI. For more information about setting up and using the AWS CLI, see [What is the AWS Command Line Interface?](https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-welcome.html) 

**Account**
- To perform block public access operations on an account, use the AWS CLI service `s3control`. The account-level operations that use this service are as follows:
  - `PutPublicAccessBlock` (for an account)
  - `GetPublicAccessBlock` (for an account)
  - `DeletePublicAccessBlock` (for an account)

    > [!NOTE]
    > `PutPublicAccessBlock` and `DeletePublicAccessBlock` operations will return an "Access Denied" error when the account is managed by organization-level policies. Account-level `GetPublicAccessBlock` operations will return the enforced organization-level policy if present.

For additional information and examples, see [put-public-access-block](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3control/put-public-access-block.html) in the *AWS CLI Reference*.

Adapted (not in the official docs): account-level read-only command using the `s3control` service named above, per https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3control/get-public-access-block.html. The source page has no code block left after the Java example was dropped.

```bash
aws s3control get-public-access-block --account-id {{111122223333}}
```

### Using the AWS SDKs

#### Other SDKs

For information about using the other AWS SDKs, see [Developing with Amazon S3 using the AWS SDKs](https://docs.aws.amazon.com/AmazonS3/latest/API/sdk-general-information-section.html) in the *Amazon S3 API Reference*.

### Using the REST API

For information about using Amazon S3 Block Public Access through the REST APIs, see the following topics in the *Amazon Simple Storage Service API Reference*.
- Account-level operations
  - [PutPublicAccessBlock](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_PutPublicAccessBlock.html) - Fails when account is managed by organization policies
  - [GetPublicAccessBlock](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetPublicAccessBlock.html) - Returns effective configuration including organization policies.
  - [DeletePublicAccessBlock](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DeletePublicAccessBlock.html) - Fails when account is managed by organization policies.

You'll see following error message for restricted operations: "This account does not allow changes to its account-level S3 Block Public Access settings due to an organizational S3 Block Public Access policy in effect."

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/configuring-block-public-access-account.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/configuring-block-public-access-account.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Dropped languages: Java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- The source marks user input placeholders with `{{...}}` (and `{{{{...}}}}` where the value sits inside another placeholder); they are kept verbatim.
- Corrected from the official docs: the source's REST links for the account-level operations pointed at the bucket-level `API_*PublicAccessBlock` pages; they now point at the `API_control_*PublicAccessBlock` pages (S3 Control API, which takes `x-amz-account-id`). The CLI example is the account-level `s3control get-public-access-block --account-id` command (Adapted, see the line before the code block) instead of the bucket-level `s3api get-public-access-block --bucket` command that the source's CLI page uses.

## Related

- [README](./README.md)
- [Blocking public access to your Amazon S3 storage](./access-control-block-public-access.md)
- [Configuring block public access settings for your S3 buckets](./configuring-block-public-access-bucket.md)
- [Reviewing bucket access using IAM Access Analyzer for S3](./access-analyzer.md)
