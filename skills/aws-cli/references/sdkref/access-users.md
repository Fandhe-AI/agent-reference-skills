---
source: https://docs.aws.amazon.com/sdkref/latest/guide/access-users.html
---

# Using AWS access keys to authenticate AWS SDKs and tools

## Signature / Usage

Using AWS access keys is an option for authentication when using AWS SDKs and tools.

### Use short-term credentials

We recommend configuring your SDK or tool to use [Using IAM Identity Center to authenticate AWS SDK and tools](https://docs.aws.amazon.com/sdkref/latest/guide/access-sso.html) to use extended session duration options.

However, to set up the SDK or tool's temporary credentials directly, see [Using short-term credentials to authenticate AWS SDKs and tools](https://docs.aws.amazon.com/sdkref/latest/guide/access-temp-idc.html).

### Use long-term credentials

> [!WARNING]
> To avoid security risks, don't use IAM users for authentication when developing purpose-built software or working with real data. Instead, use federation with an identity provider such as [AWS IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/what-is.html).

#### Manage access across AWS accounts

As a security best practice, we recommend using AWS Organizations with IAM Identity Center to manage access across all your AWS accounts. For more information, see [Security best practices in IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html) in the *IAM User Guide*.

You can create users in IAM Identity Center, use Microsoft Active Directory, use a SAML 2.0 identity provider (IdP), or individually federate your IdP to AWS accounts. Using one of these approaches, you can provide a single sign-on experience for your users. You can also enforce multi-factor authentication (MFA) and use temporary credentials for AWS account access. This differs from an IAM user, which is a long-term credential that can be shared and which might increase the security risk to your AWS resources.

#### Create IAM users for sandbox environments only

If you're new to AWS, you might create a test IAM user and then use it to run tutorials and explore what AWS has to offer. It's okay to use this type of credential when you're learning, but we recommend that you avoid using it outside of a sandbox environment.

For the following use cases, it might make sense to get started with IAM users in AWS:
- Getting started with your AWS SDK or tool and exploring AWS services in a sandbox environment.
- Running scheduled scripts, jobs, and other automated processes that don't support a human-attended sign-in process as part of your learning.

If you're using IAM users outside of these use cases, then transition to IAM Identity Center or federate your identity provider to AWS accounts as soon as possible. For more information, see [Identity federation in AWS](https://aws.amazon.com/identity/federation/).

#### Secure IAM user access keys

You should rotate IAM user access keys regularly. Follow the guidance in [Rotating access keys](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_access-keys.html#Using_RotateAccessKey) in the *IAM User Guide*. If you believe that you have accidentally shared your IAM user access keys, then rotate your access keys.

IAM user access keys should be stored in the shared AWS `credentials` file on the local machine. Don't store the IAM user access keys in your code. Don't include configuration files that contain your IAM user access keys inside of any source code management software. External tools, such as the open source project [git-secrets](https://github.com/awslabs/git-secrets), can help you from inadvertently committing sensitive information to a Git repository. For more information, see [IAM Identities (users, user groups, and roles)](https://docs.aws.amazon.com/IAM/latest/UserGuide/id.html) in the *IAM User Guide*.

To set up an IAM user to get started, see [Using long-term credentials to authenticate AWS SDKs and tools](https://docs.aws.amazon.com/sdkref/latest/guide/access-iam-users.html).

Snippet taken from https://docs.aws.amazon.com/sdkref/latest/guide/access-iam-users.html

```ini
[default]
aws_access_key_id = {{AKIAIOSFODNN7EXAMPLE}}
aws_secret_access_key = {{wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY}}
```

## Notes

- Source: https://docs.aws.amazon.com/sdkref/latest/guide/access-users.html (Markdown twin https://docs.aws.amazon.com/sdkref/latest/guide/access-users.md; retrieved 2026-12-02; guide Document history latest entry 2026-08-14)
- Mechanical change: heading levels are shifted under the template sections, list markers and link-text spacing are normalized to satisfy markdownlint, and trailing whitespace is removed; the text is unchanged.
- Mechanical change: the source's bold callout labels (Warning) are written as GitHub alerts (`> [!NOTE]` etc.); the text is unchanged.
- Snippet taken from https://docs.aws.amazon.com/sdkref/latest/guide/access-iam-users.html (retrieved 2026-12-02): the source page has no code; this is the `credentials` file entry that stores an IAM user's access key, which is the mechanism described on this page.
- Long-term IAM user access keys are stored in plaintext in the shared `credentials` file; the source recommends moving to IAM Identity Center or other temporary credentials as soon as possible and deleting the long-term keys afterwards. Do not use root credentials and do not commit credential files.

## Related

- [sdkref](./README.md)
- [Using long-term credentials to authenticate AWS SDKs and tools](./access-iam-users.md)
- [Using short-term credentials to authenticate AWS SDKs and tools](./access-temp-idc.md)
- [Authentication and access using AWS SDKs and tools](./access.md)
- [Authenticating using IAM user credentials for the AWS CLI](../authentication-and-access-credentials/cli-authentication-user.md)
