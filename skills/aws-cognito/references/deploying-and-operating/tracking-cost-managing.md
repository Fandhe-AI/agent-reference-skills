---
source: https://docs.aws.amazon.com/cognito/latest/developerguide/tracking-cost-managing.html
---

# Managing Amazon Cognito costs

## Signature / Usage

Amazon Cognito bills your user pools based on the number of active users, the features that you enable, and your request volume. When you understand what drives these charges, you can design user pools that meet your needs at a lower cost. To view and anticipate your Amazon Cognito charges, see [Monitoring Amazon Cognito costs](https://docs.aws.amazon.com/cognito/latest/developerguide/tracking-cost.html).

Amazon Cognito has no contracts, minimum fees, or upfront commitments. Your bill depends mainly on monthly active users (MAUs). Amazon Cognito charges for the following dimensions of your usage.
- User pool monthly active users (MAUs)—rate varies by [feature plan](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-sign-in-feature-plans.html)
- User pool MAUs signed in with OIDC or SAML federation
- Request volume for machine to machine (M2M) authorization, from both `client_credentials` grants at the token endpoint and the `GetClientToken` API operation
- Purchased usage above default quotas for some categories of user pool APIs

Additionally, features of your user pool like email messages, SMS messages, and Lambda triggers can incur costs in dependent services. For a complete overview, see [Amazon Cognito Pricing](https://aws.amazon.com/cognito/pricing).

The following tips can help you control your Amazon Cognito usage and bill.

**Don't activate inactive users**  
Typical operations that make a user active are sign-in, sign-up, and password reset. For a more thorough list, see [Monthly active users](https://docs.aws.amazon.com/cognito/latest/developerguide/quotas.html#monthly-active-users). Amazon Cognito doesn't count inactive users toward your bill, so avoid operations that make your inactive users active. The [AdminGetUser](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_AdminGetUser.html) API operation marks a user as active for the month, which adds to your billed MAUs. To read the attributes of users in your user pool, use the [ListUsers](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_ListUsers.html) operation and its [SDK](https://aws.amazon.com/developer/tools/) methods instead. Don't run high-volume administrative tests of user pool operations against inactive users.

**Manage request rates**  
You can provision extra request-rate capacity yourself for each adjustable API category. You can raise or lower your provisioned limit on the Amazon Cognito console or with the provisioning API operations, such as `UpdateProvisionedLimit`. Your provisioned limit can increase up to your account-level maximum, and changes take effect immediately. You pay for extra capacity only while you need it. To raise your account-level maximum, see [Requesting a quota increase](https://docs.aws.amazon.com/cognito/latest/developerguide/quotas.html#api-request-rate-quotas). To manage provisioned limits, see [Managing provisioned limits](https://docs.aws.amazon.com/cognito/latest/developerguide/quotas.html#provisioned-quotas). You might also reduce the volume of requests in your application. For more information, see [Optimize request rates for quota limits](https://docs.aws.amazon.com/cognito/latest/developerguide/quotas.html#optimize-quotas).

Snippet taken from https://docs.aws.amazon.com/cognito/latest/developerguide/quotas.html

```json
{
    "LimitDefinition": {
        "LimitClass": "API_CATEGORY",
        "Attributes": {"Category": "UserAuthentication"}
    },
    "RequestedLimitValue": 300
}
```

**Request a new token only when you need one**  
Machine to machine (M2M) authorization with client credentials grants can reach a high volume of token requests. Each new token request has an effect on your request-rate quota and the size of your bill. To optimize cost, include token expiration settings and token handling in the design of your applications.
- [Cache access tokens](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-using-tokens-caching-tokens.html) so that when your application requests a new token, it receives a cached version of a previously issued token. When you implement this method, your caching proxy acts as a guard against applications that request access tokens without awareness of the expiration of previously acquired tokens. Caching tokens is ideal for short-lived microservices like Lambda functions and Docker containers.
- Implement token-handling mechanisms in your applications that account for token expiration. Don’t request a new token until previous tokens are about to expire. As a best practice, refresh tokens at about 75% of the token lifetime. This practice maximizes token duration while ensuring user continuity in your application.

  Evaluate the confidentiality and availability needs of each application and configure the user pool app client to issue access tokens with an appropriate validity period. Custom token duration works best with longer-lived APIs and servers that can persistently manage the frequency of requests for credentials.

## Notes

- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/tracking-cost-managing.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/tracking-cost-managing.md; retrieved 2026-12-11; guide Document history latest entry 2026-11-10)
- Snippet taken from https://docs.aws.amazon.com/cognito/latest/developerguide/quotas.html (retrieved 2026-12-11): the source page has no code, so the `UpdateProvisionedLimit` request body is borrowed; the "Manage request rates" tip of this page names `UpdateProvisionedLimit` for raising or lowering a provisioned limit.
- Distinction: this page describes Amazon Cognito user pools as an AWS service. For a TypeScript authentication library see the `better-auth` skill, for Supabase Auth the `supabase` skill, and for Google Cloud Identity Platform the `gcp-security` skill.
- Mechanical change: list markers `+` are written as `-`; the wording is unchanged.

## Related

- [README](./README.md)
- [Quotas in Amazon Cognito](./quotas.md)
- [Multi-Region replication for user pools](./user-pool-multi-region.md)
- [Point-in-time recovery for user pools](./user-pool-point-in-time-recovery.md)
- [Tagging Amazon Cognito resources](./tagging.md)
- [Troubleshoot Amazon Cognito](./troubleshooting.md)
