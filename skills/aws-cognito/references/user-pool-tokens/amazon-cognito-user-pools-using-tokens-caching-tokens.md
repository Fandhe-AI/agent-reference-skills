---
source: https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-using-tokens-caching-tokens.html
---

# Managing user pool token expiration and caching

## Signature / Usage

Your app must successfully complete one of the following requests each time you want to get a new JSON web token (JWT).

- Request a client credentials or authorization code [grant](https://www.rfc-editor.org/rfc/rfc6749#section-1.3) from the [Token endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/token-endpoint.html).
- Request a client-credentials access token with the [GetClientToken](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_GetClientToken.html) API operation, which requires no user pool domain.
- Request an implicit grant from your managed login pages.
- Authenticate a local user in an Amazon Cognito API request like [InitiateAuth](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_InitiateAuth.html).

You can configure your user pool to set tokens to expire in minutes, hours, or days. To ensure the performance and availability of your app, use Amazon Cognito tokens for about 75% of the token lifetime, and only then retrieve new tokens. A cache solution that you build for your app keeps tokens available, and prevents the rejection of requests by Amazon Cognito when your request rate is too high. A client-side app must store tokens in a memory cache. A server-side app can add an encrypted cache mechanism to store tokens.

When your user pool generates a high volume of user or machine-to-machine activity, you might encounter the limits that Amazon Cognito sets on the number of requests for tokens that you can make. To reduce the number of requests you make to Amazon Cognito endpoints, you can either securely store and reuse authentication data, or implement exponential backoff and retries.

Authentication data comes from two classes of endpoints. Amazon Cognito [OAuth 2.0 endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-userpools-server-contract-reference.html) include the token endpoint, which services client credentials and managed login authorization code requests. [Service endpoints](https://docs.aws.amazon.com/general/latest/gr/cognito_identity.html#cognito_identity_your_user_pools_region) answer user pools API requests like `InitiateAuth` and `RespondToAuthChallenge`. Each type of request has its own limit. For more information about limits, see [Quotas in Amazon Cognito](https://docs.aws.amazon.com/cognito/latest/developerguide/quotas.html).

### Caching machine-to-machine access tokens with Amazon API Gateway

With API Gateway token caching, your app can scale in response to events larger than the default request rate quota of Amazon Cognito OAuth endpoints.

You can cache the access tokens so that your app only requests a new access token if a cached token is expired. Otherwise, your caching endpoint returns a token from the cache. This prevents an additional call to an Amazon Cognito API endpoint. When you use Amazon API Gateway as a proxy to the [Token endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/token-endpoint.html), your API responds to the majority of requests that would otherwise contribute to your request quota, avoiding unsuccessful requests as a result of rate limiting.

You can also implement token caching with [ElastiCache (Redis OSS)](https://docs.aws.amazon.com/elasticache/index.html). For fine-grained control with AWS Identity and Access Management (IAM) policies, consider an [Amazon DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/authentication-and-access-control.html#authentication) cache.

> [!NOTE]
> Caching in API Gateway is subject to additional cost. [See pricing for more details.](https://aws.amazon.com/api-gateway/pricing)

Snippet taken from https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-define-resource-servers.html

```bash
aws cognito-idp get-client-token \
    --client-id {{1example23456789}} \
    --secret {{exampleClientSecret123EXAMPLE}} \
    --scopes "{{solar-system-data/asteroids.add}}"
```

## Notes

- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-using-tokens-caching-tokens.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-using-tokens-caching-tokens.md; retrieved 2026-12-11; guide Document history latest entry 2026-11-10)
- The source marks user input placeholders with `{{...}}`; they are kept verbatim.
- Mechanical change: heading levels are shifted under the template sections; tabs are written as sub-headings; callouts are written as GitHub alerts; list markers `+` are written as `-`; links to anchors within the page are written with the page URL; the wording is unchanged.
- Snippet taken from https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-define-resource-servers.html (retrieved 2026-12-11): the source page has no code, so the `aws cognito-idp get-client-token` request is borrowed; this page describes caching of tokens that the `GetClientToken` operation and the token endpoint issue to machine-to-machine clients.
- Omitted: the procedure "To set up a caching proxy with API Gateway", because it keys the cache on the `scope` query string parameter while the token request carries `scope` in the request body, so the cache key and the scope that is actually requested are not guaranteed to match, and a cached token issued for a different scope could be returned. The paragraphs that introduce and describe the procedure's solution (the cache definition and the cache key) are omitted as well, because they refer to steps that are not transcribed and the source describes the cache key's scope as coming from the request body, which the procedure contradicts.
- Omitted: the diagram of an API Gateway that maintains a cache of access tokens for M2M, because the page is transcribed as text only; the sentences that refer to it are kept.

## Related

- [README](./README.md)
- [Understanding user pool JSON web tokens (JWTs)](./amazon-cognito-user-pools-using-tokens-with-identity-providers.md)
- [Verifying JSON web tokens](./amazon-cognito-user-pools-using-tokens-verifying-a-jwt.md)
- [Scopes, M2M, and resource servers](./cognito-user-pools-define-resource-servers.md)
