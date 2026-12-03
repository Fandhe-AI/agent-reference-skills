---
source: https://docs.aws.amazon.com/sdkref/latest/guide/standardized-credentials.html
---

# AWS SDKs and Tools standardized credential providers

## Signature / Usage

Many credential providers have been standardized to consistent defaults and to work the same way across many SDKs. This consistency increases productivity and clarity when coding across multiple SDKs. All settings can be overridden in code. For details, see your specific SDK API.

> [!IMPORTANT]
> Not all SDKs support all providers, or even all aspects within a provider.

### Understand the credential provider chain

All SDKs have a series of places (or sources) that they check in order to find valid credentials to use to make a request to an AWS service. After valid credentials are found, the search is stopped. This systematic search is called the credential provider chain.

When using one of the standardized credential providers, the AWS SDKs always attempt to renew credentials automatically when they expire. The built-in credential provider chain provides your application with the ability to refresh your credentials regardless of which provider you are using in the chain. No additional code is required for the SDK to do this.

Adapted (not in the official docs): automatic renewal applies only to providers that have a refresh mechanism (for example assume role, IAM Identity Center, container, and IMDS providers). Static temporary credentials in environment variables or the shared `credentials` file have no refresh source, so you must replace them yourself before they expire.

Although the distinct chain used by each SDK varies, they most often include sources such as the following:

| Credential provider | Description |
| --- | --- |
| [AWS access keys](https://docs.aws.amazon.com/sdkref/latest/guide/feature-static-credentials.html) | AWS access keys for an IAM user (such as AWS\_ACCESS\_KEY\_ID, and AWS\_SECRET\_ACCESS\_KEY).  |
| [Federate with web identity or OpenID Connect](https://docs.aws.amazon.com/sdkref/latest/guide/access-assume-role-web.html#webidentity) - Assume role credential provider | Sign in using a well-known external identity provider (IdP), such as Login with Amazon, Facebook, Google, or any other OpenID Connect (OIDC)-compatible IdP. Assume the permissions of an IAM role using a JSON Web Token (JWT) from the external IdP, which AWS Security Token Service (AWS STS) exchanges for temporary credentials. |
| [Login credentials provider](https://docs.aws.amazon.com/sdkref/latest/guide/feature-login-credentials.html)  | Get credentials for a new or existing console session that you are logged in to. |
| [IAM Identity Center credential provider](https://docs.aws.amazon.com/sdkref/latest/guide/feature-sso-credentials.html) | Get credentials from AWS IAM Identity Center. |
| [Assume role credential provider](https://docs.aws.amazon.com/sdkref/latest/guide/feature-assume-role-credentials.html) | Get access to other resources by assuming the permissions of an IAM role. (Retrieve and then use temporary credentials for a role). |
| [Container credential provider](https://docs.aws.amazon.com/sdkref/latest/guide/feature-container-credentials.html) | Amazon Elastic Container Service (Amazon ECS) and Amazon Elastic Kubernetes Service (Amazon EKS) credentials. The container credential provider fetches credentials for the customer's containerized application.  |
| [Process credential provider](https://docs.aws.amazon.com/sdkref/latest/guide/feature-process-credentials.html) | Custom credential provider. Get your credentials from an external source or process, including IAM Roles Anywhere. |
| [IMDS credential provider](https://docs.aws.amazon.com/sdkref/latest/guide/feature-imds-credentials.html) | Amazon Elastic Compute Cloud (Amazon EC2) instance profile credentials. Associate an IAM role with each of your EC2 instances. Temporary credentials for that role are made available to code running in the instance. The credentials are delivered through the Amazon EC2 metadata service.  |

For each step in the chain, there are multiple ways to assign setting values. Setting values that are specified in code always take precedence. However, there are also [Environment variables](https://docs.aws.amazon.com/sdkref/latest/guide/environment-variables.html) and the [Using shared `config` and `credentials` files to globally configure AWS SDKs and tools](https://docs.aws.amazon.com/sdkref/latest/guide/file-format.html). For more information, see [Precedence of settings](https://docs.aws.amazon.com/sdkref/latest/guide/settings-reference.html#precedenceOfSettings).

### SDK-specific and tool-specific credential provider chains

To go directly to your SDK's or tool's **specific** credential provider chain details, choose your SDK or tool from the following:
- [AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-configure.html)
- [SDK for C\+\+](https://docs.aws.amazon.com/sdk-for-cpp/latest/developer-guide/credproviders.html)
- [SDK for Go](https://docs.aws.amazon.com/sdk-for-go/v2/developer-guide/configure-gosdk.html)
- [SDK for Java](https://docs.aws.amazon.com/sdk-for-java/latest/developer-guide/credentials-chain.html)
- [SDK for JavaScript](https://docs.aws.amazon.com/sdk-for-javascript/latest/developer-guide/setting-credentials-node.html#credchain)
- [SDK for Kotlin](https://docs.aws.amazon.com/sdk-for-kotlin/latest/developer-guide/credential-providers.html)
- [SDK for .NET](https://docs.aws.amazon.com/sdk-for-net/latest/developer-guide/creds-assign.html)
- [SDK for PHP](https://docs.aws.amazon.com/sdk-for-php/latest/developer-guide/guide_credentials.html)
- [SDK for Python (Boto3)](https://docs.aws.amazon.com/boto3/latest/guide/credentials.html)
- [SDK for Ruby](https://docs.aws.amazon.com/sdk-for-ruby/latest/developer-guide/setup-config.html)
- [SDK for Rust](https://docs.aws.amazon.com/sdk-for-rust/latest/dg/credproviders.html)
- [SDK for Swift](https://docs.aws.amazon.com/sdk-for-swift/latest/developer-guide/using-configuration.html)
- [Tools for PowerShell](https://docs.aws.amazon.com/powershell/latest/userguide/creds-assign.html)

Snippet taken from https://docs.aws.amazon.com/sdkref/latest/guide/feature-static-credentials.html

```
[default]
aws_access_key_id = {{AKIAIOSFODNN7EXAMPLE}}
aws_secret_access_key = {{wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY}}
aws_session_token = {{AQoEXAMPLEH4aoAH0gNCAPy...truncated...zrkuWJOgQs8IZZaIv2BXIa2R4Olgk}}
```

## Notes

- Source: https://docs.aws.amazon.com/sdkref/latest/guide/standardized-credentials.html (Markdown twin https://docs.aws.amazon.com/sdkref/latest/guide/standardized-credentials.md; retrieved 2026-12-02; guide Document history latest entry 2026-08-14)
- Mechanical change: heading levels are shifted under the template sections, list markers and link-text spacing are normalized to satisfy markdownlint, and trailing whitespace is removed; the text is unchanged.
- Mechanical change: the source's bold callout labels (Important) are written as GitHub alerts (`> [!NOTE]` etc.); the text is unchanged.
- Mechanical change: the Topics list of the source is omitted; its entries are the pages of this guide.
- Snippet taken from https://docs.aws.amazon.com/sdkref/latest/guide/feature-static-credentials.html (retrieved 2026-12-02): the source page has no code; this is the first provider of the credential provider chain, set in the shared `credentials` file.
- Adapted from the official docs: the automatic renewal statement is limited to providers that have a refresh mechanism, because static temporary credentials in environment variables or the shared `credentials` file have no refresh source.
- Caution: the credential values in the examples are placeholders from the AWS documentation, not real credentials; do not commit real AWS credentials to a repository.
- Corrected from the official docs: the source says "a JSON Web Token (JWT) from AWS Security Token Service (AWS STS)"; in the table row the JWT is issued by the external identity provider, and AWS STS exchanges it for temporary credentials through `AssumeRoleWithWebIdentity` (see the assume role page of this guide).

## Related

- [sdkref](./README.md)
- [AWS SDKs and tools settings reference](./settings-reference.md)
- [AWS access keys](./feature-static-credentials.md)
- [Login credentials provider](./feature-login-credentials.md)
- [Assume role credential provider](./feature-assume-role-credentials.md)
- [IAM Identity Center credential provider](./feature-sso-credentials.md)
- [Container credential provider](./feature-container-credentials.md)
- [Process credential provider](./feature-process-credentials.md)
- [IMDS credential provider](./feature-imds-credentials.md)
