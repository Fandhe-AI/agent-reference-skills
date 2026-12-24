---
source: https://docs.aws.amazon.com/sdkref/latest/guide/feature-credential-refresh.html
---

# Credential refresh behavior

## Signature / Usage

Most AWS credential providers return temporary credentials that expire and must be refreshed. The SDK caches these credentials and refreshes them before they expire so that your requests to AWS services can continue. This page covers the following topics:
- [Credential providers](https://docs.aws.amazon.com/sdkref/latest/guide/feature-credential-refresh.html#credential-refresh-providers): The providers this behavior applies to
- [How credential refresh works](https://docs.aws.amazon.com/sdkref/latest/guide/feature-credential-refresh.html#how-credential-refresh-works): Caching and the refresh windows
- [What happens when a refresh fails](https://docs.aws.amazon.com/sdkref/latest/guide/feature-credential-refresh.html#what-happens-when-a-refresh-fails): Static stability and the refresh backoff
- [Invalidation on authentication failure](https://docs.aws.amazon.com/sdkref/latest/guide/feature-credential-refresh.html#invalidation-on-authentication-failure): Recovery when a service reports that credentials have expired
- [What you might observe](https://docs.aws.amazon.com/sdkref/latest/guide/feature-credential-refresh.html#what-you-might-observe): Differences from earlier SDK versions

### Credential providers

This behavior applies to the following AWS SDK credential providers, which return refreshable temporary credentials:
- [IMDS credential provider](https://docs.aws.amazon.com/sdkref/latest/guide/feature-imds-credentials.html)
- [Container credential provider](https://docs.aws.amazon.com/sdkref/latest/guide/feature-container-credentials.html)
- [Assume role credential provider](https://docs.aws.amazon.com/sdkref/latest/guide/feature-assume-role-credentials.html)
- [IAM Identity Center credential provider](https://docs.aws.amazon.com/sdkref/latest/guide/feature-sso-credentials.html)
- [Login credentials provider](https://docs.aws.amazon.com/sdkref/latest/guide/feature-login-credentials.html)
- [Amazon Cognito credential provider](https://docs.aws.amazon.com/cognito/latest/developerguide/getting-credentials.html)

Credential providers that are not listed here keep their existing behavior. This includes the process credential provider and credential providers that you implement yourself. Because you define how these providers retrieve credentials, the SDK does not change how it caches or refreshes their credentials.

### How credential refresh works

When you use one of these providers, the SDK caches the temporary credentials it receives and reuses them on later requests until they approach expiration.

As credentials approach expiration, they enter refresh windows. The SDK uses two windows, based on how close the credentials are to expiration:
- An *advisory refresh window*, the outer window. When credentials enter this window, the SDK makes a best-effort attempt to refresh them. Where supported by the SDK, this refresh does not block your request.
- A *mandatory refresh window*, the inner window closer to expiration. When credentials reach this window, the SDK blocks the request until the refresh attempt completes. On the normal path, the request then uses the newly refreshed credentials. If the refresh does not succeed, the SDK continues with the cached credentials, as described in [What happens when a refresh fails](https://docs.aws.amazon.com/sdkref/latest/guide/feature-credential-refresh.html#what-happens-when-a-refresh-fails).

The SDK computes the advisory refresh window from the lifetime of the credentials it receives, which is the time from when the SDK receives the credentials until they expire. The following table shows the advisory refresh window for each credential lifetime.

| Credential lifetime | Advisory refresh window |
| --- | --- |
| 20 minutes or less | 5 minutes before expiration |
| More than 20 minutes and less than 90 minutes | 15 minutes before expiration |
| 90 minutes or more | 60 minutes before expiration |

Unlike the advisory refresh window, the mandatory refresh window doesn't depend on credential lifetime. It is 1 minute before expiration.

This behavior does not add settings for configuring the refresh windows. If your SDK already supports configuring a refresh window and you have set a value, the SDK uses your configured value instead of the computed window. SDKs that already refresh credentials earlier than the advisory window, such as the AWS SDK for .NET and the AWS SDK for Java 2.x, preserve that existing behavior.

### What happens when a refresh fails

A refresh attempt can fail, for example, if the credential source is temporarily unreachable. A failure like this is *recoverable* because a later refresh attempt might succeed. When a recoverable failure occurs, the SDK keeps the cached credentials it already has and continues to sign your requests with them instead of failing the request. This behavior is called *static stability*. It keeps your application working while the credential source it depends on is unavailable.

After a failed refresh, the SDK waits a randomized delay of 1 to 10 minutes before contacting the credential source again. This delay is called the *refresh backoff*. The delay gets shorter as cached credentials approach expiration so the SDK can pick up fresh credentials sooner. The refresh backoff reduces load on a credential source that is already under stress. Randomizing the delay also reduces the chance that many clients contact the credential source at the same time. The following table shows example backoff ranges based on the remaining lifetime of the cached credentials.

| Remaining credential lifetime | Refresh backoff |
| --- | --- |
| 20 minutes or more | 1 to 10 minutes |
| 10 minutes | 1 to 5 minutes |
| 5 minutes | 1 to 2.5 minutes |
| 3 minutes or less, including expired credentials | 1 to 1.5 minutes |

Each time a refresh fails, the SDK logs the error from the credential source and the number of seconds until the next attempt. See [The refresh failure log message](https://docs.aws.amazon.com/sdkref/latest/guide/feature-credential-refresh.html#the-refresh-failure-log-message).

Whether requests continue to succeed after the cached credentials expire depends on how those credentials are validated by AWS:
- For some credential sources, such as the Amazon EC2 Instance Metadata Service (IMDS), AWS can continue validating previously issued credentials for a period of time even after they expire. In these cases, requests can continue to succeed while the SDK retries the refresh.
- For other credential sources, the target service doesn't accept your credentials after they expire. The SDK still signs and sends requests with the cached credentials while it retries the refresh, and the service returns an authentication error until fresh credentials are available.

#### Non-recoverable failures

Some refresh failures are non-recoverable, which means that retrying can't resolve them without action from you. Examples include an expired AWS IAM Identity Center session or Login credentials session that requires you to sign in again. An AWS Security Token Service (AWS STS) refresh failure can also be non-recoverable when you need to correct the underlying issue. The SDK raises these failures immediately with an actionable message instead of continuing with cached credentials. You can then address them right away rather than waiting through the refresh backoff.

### Invalidation on authentication failure

Credentials can become invalid before they expire, for example, when a session is revoked. In this case, there is no expiration-based signal that a refresh is needed.

To handle this, the SDK responds when a target service rejects a request with `ExpiredToken` or `ExpiredTokenException`. It invalidates the cached credentials, attempts to refresh them, and retries the request with the refreshed credentials when they are available.

Be aware of the following details:
- The SDK does not treat authorization errors such as `AccessDenied` as a signal to refresh, because those credentials might be valid but lack permission for the operation.
- A few operations return `ExpiredTokenException` for reasons unrelated to your credentials, such as an expired token in the request input. When the operation you called defines that error, the SDK does not invalidate your credentials, because refreshing them can't resolve the error.
- Refresh attempts that come from an invalidation remain subject to the refresh backoff, so repeated rejected requests do not cause repeated calls to your credential source.
- If the refresh backoff is active or the refresh fails, the retry uses the same cached credentials, and the service can reject it again. In that case, your application receives the service's authentication error, such as `ExpiredToken`, and the refresh failure appears in the SDK logs.

### What you might observe

The goal of this behavior is to keep your application running through temporary credential source disruptions instead of failing right away. When the service still accepts the credentials during an outage, your requests continue without interruption while the SDK retries the refresh.

When the service does not accept expired credentials, the difference from earlier SDK versions is where the failure surfaces:
- Previously, a failed credential refresh could surface as a client-side error during credential resolution.
- Now, during an outage, the SDK keeps signing requests with the cached credentials. If the service does not accept them, it rejects the request with an authentication error until a refresh succeeds. The SDK also logs each refresh failure and the number of seconds until the next attempt.

If your application inspects credential-related errors, note that during an outage you now see a service-side authentication error rather than a client-side credential resolution error.

If you monitor credential failures through application exceptions, also monitor your SDK logs. Recoverable refresh failures appear there instead of as client-side errors.

Because refresh timing changed, the pattern of calls to IMDS, AWS STS, or another credential source might also change.

#### The refresh failure log message

After a failed refresh, the SDK logs a message that includes the error from the credential source and the number of seconds until the next refresh attempt. The exact wording varies by SDK.

The following example shows a typical refresh failure log message.

```
Credential refresh failed: {{error from credential source}}. The SDK will continue
using cached credentials. A refresh of these credentials will be attempted again
after {{n}} seconds.
```

## Options / Props

### Support by AWS SDKs and tools

The following table lists the availability of the updated credential refresh behavior in each SDK. This behavior is always on. To get it, upgrade to the minimum version listed for your SDK. No code changes are required. For SDK-specific details, including what changed from previous versions, see your SDK's GitHub announcement.

| SDK | Supported | Minimum version | GitHub announcement |
| --- | --- | --- | --- |
| [SDK for Java 2.x](https://docs.aws.amazon.com/sdk-for-java/latest/developer-guide/) | Yes | 2.61.0 | [Announcement](https://github.com/aws/aws-sdk-java-v2/issues/7637) |
| [SDK for Python (Boto3)](https://docs.aws.amazon.com/boto3/latest/) | Yes | 1.45.0 | [Announcement](https://github.com/boto/boto3/discussions/4889) |
| [SDK for C\+\+](https://docs.aws.amazon.com/sdk-for-cpp/latest/developer-guide/) | Yes | 1.11.950 | [Announcement](https://github.com/aws/aws-sdk-cpp/issues/4044) |
| [SDK for Go V2 (1.x)](https://docs.aws.amazon.com/sdk-for-go/v2/developer-guide/) | Yes | 1.50.0 | [Announcement](https://github.com/aws/aws-sdk-go-v2/issues/3694) |
| [SDK for JavaScript 3.x](https://docs.aws.amazon.com/sdk-for-javascript/latest/developer-guide/) | Yes | 3.1190.0 | [Announcement](https://github.com/aws/aws-sdk-js-v3/issues/8479) |
| [SDK for Kotlin](https://docs.aws.amazon.com/sdk-for-kotlin/latest/developer-guide/) | Yes | 1.10.0 | [Announcement](https://github.com/aws/aws-sdk-kotlin/discussions/2282) |
| [SDK for .NET 4.x](https://docs.aws.amazon.com/sdk-for-net/latest/developer-guide/) | Yes | 4.1.23.0 | [Announcement](https://github.com/aws/aws-sdk-net/issues/4635) |
| [SDK for PHP 3.x](https://docs.aws.amazon.com/sdk-for-php/latest/developer-guide/) | Yes | 3.414.0 | [Announcement](https://github.com/aws/aws-sdk-php/issues/3516) |
| [SDK for Ruby 3.x](https://docs.aws.amazon.com/sdk-for-ruby/latest/developer-guide/) | Yes | 3.276.0 | [Announcement](https://github.com/aws/aws-sdk-ruby/discussions/3520) |
| [SDK for Rust](https://docs.aws.amazon.com/sdk-for-rust/latest/dg/) | Yes | [release-2026-12-14](https://github.com/awslabs/aws-sdk-rust/releases/tag/release-2026-12-14) | [Announcement](https://github.com/awslabs/aws-sdk-rust/discussions/1489) |
| [SDK for Swift](https://docs.aws.amazon.com/sdk-for-swift/latest/developer-guide/) | Yes | 1.8.48 | [Announcement](https://github.com/awslabs/aws-sdk-swift/issues/2283) |
| [AWS CLI v2](https://docs.aws.amazon.com/cli/latest/userguide/) | Yes | 2.44.0 | [Announcement](https://github.com/aws/aws-cli/discussions/11149) |
| [Tools for PowerShell V5](https://docs.aws.amazon.com/powershell/latest/userguide/) | Yes | 5.0.357 | [Announcement](https://github.com/aws/aws-tools-for-powershell/issues/448) |

## Notes

- Source: https://docs.aws.amazon.com/sdkref/latest/guide/feature-credential-refresh.html (Markdown twin https://docs.aws.amazon.com/sdkref/latest/guide/feature-credential-refresh.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-14)
- Mechanical change: the page-internal links are written as absolute URLs of this page, and list markers and heading levels are normalized to satisfy markdownlint; the text is unchanged.
- Mechanical change: the source section "Support by AWS SDKs and tools" is placed under `## Options / Props` as a sub-section.

## Related

- [sdkref](./README.md)
- [AWS SDKs and Tools standardized features](./standardized-features.md)
- [AWS SDKs and Tools standardized credential providers](./standardized-credentials.md)
- [IMDS credential provider](./feature-imds-credentials.md)
- [Container credential provider](./feature-container-credentials.md)
- [Assume role credential provider](./feature-assume-role-credentials.md)
- [IAM Identity Center credential provider](./feature-sso-credentials.md)
- [Login credentials provider](./feature-login-credentials.md)
