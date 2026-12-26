---
source: https://docs.aws.amazon.com/cognito/latest/developerguide/multi-tenant-application-best-practices.html
---

# Building B2B multi-tenant applications

## Signature / Usage

This section describes methods that you can implement to separate tenants between Amazon Cognito resources within the same Region and AWS account. You can also split your tenants across more than one AWS account or Region, and give each of them their own quota. Other advantages of multi-Region multi-tenancy include the highest possible level of isolation, shortest network-transit time for globally distributed users, and adherence to existing distribution models in your organization.

Amazon Cognito user pools operate with multi-tenant applications that generate a volume of requests that must remain within Amazon Cognito quotas. To scale up this capacity when your customer base grows, you can [purchase additional quota capacity](https://docs.aws.amazon.com/cognito/latest/developerguide/quotas.html#managing-request-rate-quotas.title).

> [!NOTE]
> Amazon Cognito [quotas](https://docs.aws.amazon.com/cognito/latest/developerguide/quotas.html) are applied per AWS account and AWS Region. These quotas are shared across all tenants in your application. Review the Amazon Cognito service quotas, and make sure that the quota meets the expected volume and the expected number of tenants in your application.

Single-Region multi-tenancy can also have advantages for your customers and administrators.

The following list covers some of the advantages of multi-tenancy with shared resources.Advantages of multi-tenancy

**Common user directory**  
Multi-tenancy supports models where customers have accounts in more than one application. You can [link identities from third-party providers](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-identity-federation.html#cognito-user-pools-identity-federation.title) into a single consistent user pool profile. In cases where user profiles are unique to their tenant, any multi-tenancy strategy with a single user pool has one point of entry to user administration.

**Common security**  
In a shared user pool, you can create a single standard for security and apply the same [threat protection](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pool-settings-threat-protection.html#cognito-user-pool-settings-threat-protection.title), [multi-factor authentication](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-mfa.html#user-pool-settings-mfa.title) (MFA), and [AWS WAF](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-waf.html#user-pool-waf.title) standards to all tenants. Because an AWS WAF web ACL must be in the same AWS Region as the resource that you associate it with, multi-tenancy offers shared access to a complex resource. When you want to maintain consistent security configuration in multi-Region Amazon Cognito applications, you must apply operational standards that replicate your configuration between resources.

**Common customization**  
You can customize user pools and identity pools with AWS Lambda. Configuration of [Lambda triggers](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-working-with-lambda-triggers.html#cognito-user-pools-working-with-lambda-triggers.title) in user pools and [Amazon Cognito events](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-events.html#cognito-events.title) in identity pools can become complex. Lambda functions must be in the same AWS Region as your user pool or identity pool. Shared Lambda functions can enforce standards for custom authentication flows, user migration, token generation, and other functions within a Region.

**Common messaging**  
Amazon Simple Notification Service (Amazon SNS) requires additional configuration in a Region before you can send [SMS messages](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-sms-settings.html#user-pool-sms-settings.title) to your users. You can send [email messages](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-email.html#user-pool-email.title) with Amazon Simple Email Service (Amazon SES) verified identities and domains that are contained within a Region.   
With multi-tenancy, you can share this configuration and maintenance overhead between all of your tenants. Because Amazon SNS and Amazon SES aren't available in all AWS Regions, splitting your resources between Regions requires additional consideration.  
When you use [custom messaging providers](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-lambda-custom-sender-triggers.html#user-pool-lambda-custom-sender-triggers.title), you gain the *common customization* of a single Lambda function to manage your message delivery.

[Managed login](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-managed-login.html#cognito-user-pools-managed-login.title) sets a session cookie in the browser so that it recognizes a user who has already authenticated. When you authenticate *local users* in a user pool, their session cookie authenticates them for all app clients in the same user pool. A local user exists exclusively in your user pool directory without federation through an external IdP. The session cookie is valid for one hour. With managed login, you can change how long each app client reuses the session when you turn on session tracking. For more information about session duration for each app client, see [Configure per-client SSO session validity](https://docs.aws.amazon.com/cognito/latest/developerguide/managing-user-sessions.html#managing-user-sessions-client-settings).

There are three ways to prevent sign-in across app clients with a hosted UI session cookie:
- Separate your users into per-tenant user pools.
- Replace hosted UI sign-in with Amazon Cognito user pools API sign-in.
- To make an app client always ask users to sign in, set its single sign-on (SSO) session duration (`SSOSession.MaxValidityMinutes`) to `0`. Set this value on each app client that must not accept an existing session. Amazon Cognito still creates the SSO session, so app clients with a value greater than `0` can still reuse it. This setting requires session tracking. Session tracking requires a managed login domain and the [Essentials or Plus feature plan](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-sign-in-feature-plans.html). For more information about session tracking requirements and app client settings, see [Domain and app client requirements](https://docs.aws.amazon.com/cognito/latest/developerguide/managing-user-sessions.html#managing-user-sessions-requirements) and [Configure per-client SSO session validity](https://docs.aws.amazon.com/cognito/latest/developerguide/managing-user-sessions.html#managing-user-sessions-client-settings).

### User-pool multi-tenancy best practices

Create a user pool for each tenant in your app. This approach provides maximum isolation for each tenant. You can implement different configurations for each tenant. Tenant isolation by user pool gives you flexibility in user-to-tenant mapping. You can create multiple profiles for the same user. However, each user must sign up individually for each tenant they can access.

Using this approach, you can set up a hosted UI for each tenant independently and redirect users to their tenant-specific instance of your application. You can also use this approach to integrate with back-end services like [Amazon API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-integrate-with-cognito.html).

The following diagram shows each tenant with a dedicated user pool.

**When to implement user-pool multi-tenancy**  
When isolation and customization are your primary concerns. The relationship between users and tenants might be complex in an architecture with multiple user pools. Consider an example where you have two educational tenants. The same user might be a limited-access student in one app, and a teacher with a high level of permissions in another. You might require MFA in one app but not another, or have a different password policy. Because local users can sign in to multiple app clients in user pools with managed login, user-pool multi-tenancy is also ideal when you want more than one of your tenants to sign in with managed login.

**Level of effort**  
The development and operation effort to use this approach is high. To ensure consistent and predictable outcomes for your family of apps, you must integrate Amazon Cognito resources with your automation tools and maintain your baselines as your authentication architecture grows more complex. When you want to create a single starting place for your apps, you have to build the user-interface (UI) elements to capture the initial decision that routes users to the correct resource.

### App-client multi-tenancy best practices

Create an [app client](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-client-apps.html#user-pool-settings-client-apps.title) for each tenant in your app. With app-client multi-tenancy, you can assign any user to tenant-linked app clients and retain a single user profile. Because you can assign any or all of the [identity providers (IdPs)](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-identity-federation.html#cognito-user-pools-identity-federation.title) in your user pool to an app client, a tenant app client can permit sign-in with a tenant-specific IdP. When users exist in multiple tenants, you can link their profiles with multiple IdPs for a consistent user experience.

The following diagram shows each tenant with a dedicated app client in a shared user pool.

**When to implement app-client multi-tenancy**  
When you can choose a universal configuration for settings at the user-pool level, like Lambda triggers, password policy, and the content and delivery methods of email and SMS messages. Because users in a shared user pool can sign in to any app client, app-client multi-tenancy is ideal for sign-in with app-client-specific IdPs or the Amazon Cognito user pools API. App-client multi-tenancy is also well-suited for one-to-many environments where you want to permit users to transition between multiple applications.

**Level of effort**  
App-client multi-tenancy requires moderate effort. A major challenge of app-client multi-tenancy is the ability for tenants to present a hosted UI cookie and switch between apps. In an app-client multi-tenancy architecture, avoid hosted UI sign-in where isolation is necessary. You can distribute your mobile app or links to your web app with app client logic built in, or you can build initial UI elements that determine users' tenancy. The level of effort is lower because you don't need to standardize and maintain configuration across multiple user pools and identity pools.

### User group multi-tenancy best practices

Group-based multi-tenancy works best when your architecture requires Amazon Cognito user pools with identity pools.

User pool [ID and access tokens](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-using-tokens-with-identity-providers.html#amazon-cognito-user-pools-using-tokens-with-identity-providers.title) contain a `cognito:groups` claim. Additionally, ID tokens contain `cognito:roles` and `cognito:preferred_role` claims. When the primary outcome of authentication in your app is temporary AWS credentials from an identity pool, your users' group memberships can determine the [IAM role](https://docs.aws.amazon.com/cognito/latest/developerguide/iam-roles.html#iam-roles.title) and permissions that they receive.

As an example, consider three tenants that each store application assets in their own Amazon S3 bucket. Assign the users of each tenant to an associated group, configure a preferred role for the group, and grant that role read access to their bucket.

The following diagram shows tenants sharing an app client and a user pool, with dedicated groups in the user pool that determine their eligibility for an IAM role.

**When to implement group multi-tenancy**  
When access to AWS resources is your primary concern. Groups in Amazon Cognito user pools are a mechanism for role-based access control (RBAC). You can configure many groups in a user pool and make complex RBAC decisions with group priority. Identity pools can assign credentials for the role with the highest priority, any role in the groups claim, or from other claims in a user's tokens.

**Level of effort**  
The level of effort to maintain multi-tenancy with group membership alone is low. However, to expand the role of user pool groups beyond the built-in capacity for IAM role selection, you must build application logic that processes group membership in users' tokens, and determine what to do in the client. You can integrate Amazon Verified Permissions with your apps to make client-side authorization decisions. Group identifiers aren't currently processed in Verified Permissions [IsAuthorizedWithToken](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_IsAuthorizedWithToken.html) API operations, but you can [develop custom code](https://docs.aws.amazon.com/verifiedpermissions/latest/userguide/identity-providers.html#identity-providers_other-idp) that parses the contents of tokens, including group-membership claims.

### Custom-attribute multi-tenancy best practices

Amazon Cognito supports [custom attributes](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-attributes.html#user-pool-settings-custom-attributes.title) with names that you choose. One scenario where custom attributes are useful is when they distinguish the tenancy of users in a shared user pool. When you assign users a value for an attribute like `custom:tenantID`, your app can assign access to tenant-specific resources accordingly. A custom attribute that defines a tenant ID should be immutable or read-only to the app client.

The following diagram shows tenants sharing an app client and a user pool, with a custom attributes in the user pool that indicates the tenant that they belong to.

When custom attributes determine tenancy, you can distribute a single application or sign-in URL. After your user signs in, your app can process the `custom:tenantID` claim to determine which assets to load, the branding to apply, and features to display. For advanced access-control decisions from user attributes, set up your user pool as an identity provider in Amazon Verified Permissions, and generate access decisions from the contents of ID or access tokens.

**When to implement custom-attribute multi-tenancy**  
When tenancy is surface-level. A tenant attribute can contribute to branding and layout outcomes. When you want to achieve significant isolation between tenants, custom attributes aren't the best choice. Any difference between tenants that must be configured at the user-pool or app-client level, like MFA or hosted UI branding, requires that you create distinctions between tenants in a way that custom attributes don't offer. With identity pools, you can even choose the IAM role from your users from the custom-attribute claim in their ID token.

**Level of effort**  
Because custom-attribute multi-tenancy transfers the duty of tenant-based authorization decisions on your app, the level of effort tends to be high. If you're already well-versed in a client configuration that parses OIDC claims, or in Amazon Verified Permissions, this approach might require the lowest level of effort.

### Multi-tenancy security recommendations

 To help make your application more secure, we recommend the following:
- Validate tenancy in your app with Amazon Verified Permissions. Build policies that examine user pool, app client, group, or custom-attribute entitlement before you permit a user's request in your application. AWS created Verified Permissions [identity sources](https://docs.aws.amazon.com/verifiedpermissions/latest/userguide/identity-providers.html) with Amazon Cognito user pools in mind. Verified Permissions has [additional guidance](https://docs.aws.amazon.com/verifiedpermissions/latest/userguide/design-multi-tenancy-considerations.html) for multi-tenancy management.
- Use only a verified email address to authorize user access to a tenant based on domain match. Do not trust email addresses and phone numbers unless your app verifies them, or the external IdP gives a proof of verification. For more details on setting these permissions, see [Attribute Permissions and Scopes](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-attributes.html#user-pool-settings-attribute-permissions-and-scopes).
- Use *immutable*, or read-only, custom attributes for the user profile attributes that identify tenants. You can only set the value of immutable attributes when you create a user or a user signs up in your user pool. Also, give app clients read-only access to the attributes.
- Use 1:1 mapping between a tenant's external IdP and application client to prevent unauthorized cross-tenant access. A user who has been authenticated by an external IdP, and who has a valid Amazon Cognito session cookie, can access other tenant apps that trust the same IdP.
- When you implement tenant-matching and authorization logic in your application, restrict users so that they can't modify the criteria that authorize user access to the tenants. Also, if an external IdP is being used for federation, restrict tenant identity provider administrators so that they can't modify user access.

Snippet taken from https://docs.aws.amazon.com/cognito/latest/developerguide/scope-based-multi-tenancy.html

```yaml
AWSTemplateFormatVersion: "2010-09-09"
Description: A sample template illustrating scope-based multi-tenancy
Resources:
  MyUserPool:
    Type: "AWS::Cognito::UserPool"
  MyUserPoolDomain:
    Type: AWS::Cognito::UserPoolDomain
    Properties:
      UserPoolId: !Ref MyUserPool
      # Note that the value for "Domain" must be unique across all of AWS.
      # In production, you may want to consider using a custom domain.
      # See: https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-add-custom-domain.html#cognito-user-pools-add-custom-domain-adding
      Domain: !Sub "example-userpool-domain-${AWS::AccountId}"
  MyUserPoolResourceServer:
    Type: "AWS::Cognito::UserPoolResourceServer"
    Properties:
      Identifier: resource1
      Name: resource1
      Scopes:
        - ScopeDescription: Read-only access
          ScopeName: readScope
      UserPoolId: !Ref MyUserPool
  MyUserPoolTenantBatch1ResourceServer:
    Type: "AWS::Cognito::UserPoolResourceServer"
    Properties:
      Identifier: TenantBatch1
      Name: TenantBatch1
      Scopes:
        - ScopeDescription: tenant1 identifier
          ScopeName: tenant1
        - ScopeDescription: tenant2 identifier
          ScopeName: tenant2
      UserPoolId: !Ref MyUserPool
  MyUserPoolClientTenant1:
    Type: "AWS::Cognito::UserPoolClient"
    Properties:
      AllowedOAuthFlows:
        - client_credentials
      AllowedOAuthFlowsUserPoolClient: true
      AllowedOAuthScopes:
        - !Sub "${MyUserPoolTenantBatch1ResourceServer}/tenant1"
        - !Sub "${MyUserPoolResourceServer}/readScope"
      GenerateSecret: true
      UserPoolId: !Ref MyUserPool
Outputs:
  UserPoolClientId:
    Description: User pool client ID
    Value: !Ref MyUserPoolClientTenant1
  UserPoolDomain:
    Description: User pool domain
    Value: !Sub "https://${MyUserPoolDomain}.auth.${AWS::Region}.amazoncognito.com"
```

## Notes

- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/multi-tenant-application-best-practices.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/multi-tenant-application-best-practices.md; retrieved 2026-12-11; guide Document history latest entry 2026-11-10) Text that changed on the source page was updated from it, retrieved 2026-12-26.
- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/bp_user-pool-based-multi-tenancy.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/bp_user-pool-based-multi-tenancy.md; retrieved 2026-12-11; guide Document history latest entry 2026-11-10): merged as "Per-tenant user pools" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/application-client-based-multi-tenancy.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/application-client-based-multi-tenancy.md; retrieved 2026-12-11; guide Document history latest entry 2026-11-10): merged as "Per-tenant app clients" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/group-based-multi-tenancy.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/group-based-multi-tenancy.md; retrieved 2026-12-11; guide Document history latest entry 2026-11-10): merged as "Per-tenant user pool groups" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/custom-attribute-based-multi-tenancy.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/custom-attribute-based-multi-tenancy.md; retrieved 2026-12-11; guide Document history latest entry 2026-11-10): merged as "Per-tenant custom attributes" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/multi-tenancy-security-recommendations.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/multi-tenancy-security-recommendations.md; retrieved 2026-12-11; guide Document history latest entry 2026-11-10): merged as "Multi-tenancy security recommendations" (decision 2026-12-02).
- Snippet taken from https://docs.aws.amazon.com/cognito/latest/developerguide/scope-based-multi-tenancy.html (retrieved 2026-12-11): the source page has no code, so the AWS CloudFormation template that creates a user pool for custom-scope multi-tenancy, one of the tenant-separation methods this page lists, is borrowed.
- Mechanical change: heading levels are shifted under the template sections; the **Topics** link lists at the start of pages and sections are omitted; tabs are written as sub-headings; callouts are written as GitHub alerts; list markers `+` are written as `-`; merged pages are written as sub-headings in the order of the parent page's topic list; the wording is unchanged.
- Omitted: the figures (images) of the source page are not reproduced; the sentences that refer to them are kept.
- Corrected from the official docs: the source says "user-pool-settings-attribute-                     permissions-and-scopes.html"; the heading "Attribute permissions and scopes" of https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-attributes.html (retrieved 2026-12-11) has the anchor `user-pool-settings-attribute-permissions-and-scopes`.
- Distinction: this page describes Amazon Cognito user pools as an AWS service. For a TypeScript authentication library see the `better-auth` skill, for Supabase Auth the `supabase` skill, and for Google Cloud Identity Platform the `gcp-security` skill.

## Related

- [README](./README.md)
- [Per-tenant custom scopes](./scope-based-multi-tenancy.md)
