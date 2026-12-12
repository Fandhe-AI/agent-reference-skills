---
source: https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-authorization-with-avp.html
---

# Authorization with Amazon Verified Permissions

## Signature / Usage

[Amazon Verified Permissions](https://docs.aws.amazon.com/verifiedpermissions/latest/userguide/what-is-avp.html) is an authorization service for the applications that you build. When you add an Amazon Cognito user pool as an identity source, your app can pass user pool access or identity (ID) tokens to Verified Permissions for an allow or deny decision. Verified Permissions considers your user's properties and request context based on policies that you write in [Cedar Policy Language](https://docs.cedarpolicy.com/). The request context can include an identifier for the document, image, or other resource they requested, and the action that your user wants to take on the resource.

Your app can provide your user's identity or access tokens to Verified Permissions in [IsAuthorizedWithToken](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_IsAuthorizedWithToken.html) or [BatchIsAuthorizedWithToken](https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_BatchIsAuthorizedWithToken.html) API requests. These API operations accept your users as a `Principal` and make authorization decisions for the `Action` on the `Resource` that they want to access. Additional custom `Context` can contribute to a detailed access decision.

When your app presents a token in an `IsAuthorizedWithToken` API request, Verified Permissions performs the following validations.

1. Your user pool is a configured Verified Permissions [identity source](https://docs.aws.amazon.com/verifiedpermissions/latest/userguide/identity-providers.html) for the requested policy store.

1. The `client_id` or `aud` claim, in your access or identity token respectively, matches a user pool app client ID that you provided to Verified Permissions. To verify this claim, you must [configure client ID validation](https://docs.aws.amazon.com/verifiedpermissions/latest/userguide/cognito-validation.html) in your Verified Permissions identity source.

1. Your token isn't expired.

1. The value of the `token_use` claim in your token matches the parameters that you passed to `IsAuthorizedWithToken`. The `token_use` claim must be `access` if you passed it to the `accessToken` parameter, and `id` if you passed it to the `identityToken` parameter.

1. The signature in your token comes from the published JSON web keys (JWKs) of your user pool. You can view your JWKs at `https://cognito-idp.{{Region}}.amazonaws.com/{{your user pool ID}}/.well-known/jwks.json`.

**Revoked tokens and deleted users**  
Verified Permissions only validates the information it knows from your identity source and from the expiration time of your user's token. Verified Permissions doesn't check for token revocation or user existence. If you revoked your user's token or deleted your user's profile from your user pool, Verified Permissions still considers the token valid until it expires.

**Policy evaluation**  
Configure your user pool as an [identity source](https://docs.aws.amazon.com/verifiedpermissions/latest/userguide/identity-providers.html) for your [policy store](https://docs.aws.amazon.com/verifiedpermissions/latest/userguide/terminology.html#term-policy-store). Configure your app to submit your users' tokens in requests to Verified Permissions. For each request, Verified Permissions compares the claims in the token to a policy. A Verified Permissions policy is like an IAM policy in AWS. It declares a *principal*, *resource*, and *action*. Verified Permissions responds to your request with `Allow` if it matches an allowed action and doesn't match an explicit `Deny` action; otherwise, it responds with `Deny`. For more information, see [Amazon Verified Permissions policies](https://docs.aws.amazon.com/verifiedpermissions/latest/userguide/policies.html) in the *Amazon Verified Permissions User Guide*.

**Customizing tokens**  
To change, add, and remove the user claims that you want to present to Verified Permissions, customize the content in your access and identity tokens with a [Pre token generation Lambda trigger](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-lambda-pre-token-generation.html). With a pre token generation trigger, you can add and modify claims in your tokens. For example, you can query a database for additional user attributes and encode them into your ID token.

> [!NOTE]
> Because of the way that Verified Permissions processes claims, don't add claims named `cognito`, `dev`, or `custom` in your pre token generation function. When you present these reserved claim prefixes not in colon-delimited format like `cognito:username` but as full claim names, your authorization requests fail.

### API authorization with Verified Permissions

Your ID or access tokens can authorize requests to back-end Amazon API Gateway REST APIs with Verified Permissions. You can create a [policy store](https://docs.aws.amazon.com/verifiedpermissions/latest/userguide/policy-stores.html) with immediate links to your user pool and API. With the [Set up with API Gateway and an identity source](https://docs.aws.amazon.com/verifiedpermissions/latest/userguide/policy-stores_create.html) starting option, Verified Permissions adds a user pool identity source to the policy store, and a Lambda authorizer to the API. When your application passes a user pool bearer token to the API, the Lambda authorizer invokes Verified Permissions. The authorizer passes the token as a principal and the request path and method as an action.

The following diagram illustrates the authorization flow for an API Gateway API with Verified Permissions. For a detailed breakdown, see [API-linked policy stores](https://docs.aws.amazon.com/verifiedpermissions/latest/userguide/policy-stores_api-userpool.html) in the Amazon Verified Permissions User Guide.

Verified Permissions structures API authorization around [user pool groups](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-user-groups.html). Because both ID and access tokens include a `cognito:groups` claim, your policy store can manage role-based access control (RBAC) for your APIs in a variety of application contexts.

#### Choosing policy store settings

When you configure an identity source on a policy store, you must choose whether you want to process access or ID tokens. This decision is significant to the way that your policy engine operates. ID tokens contain user attributes. Access tokens contain user access-control information: [OAuth scopes](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-define-resource-servers.html). Although both token types have group-membership information, we generally recommend the access token for RBAC with a Verified Permissions policy store. The access token adds to group membership with scopes that can contribute to the authorization decision. The claims in an access token become [context](https://docs.aws.amazon.com/verifiedpermissions/latest/userguide/context.html) in the authorization request.

You must also configure the user and group entity types when you configure a user pool as an identity source. Entity types are principal, action, and resource identifiers that you can reference in Verified Permissions policies. Entities in policy stores can have a *membership* relationship, where one entity can be a member of a *parent* entity. With membership, you can reference principal groups, action groups, and resource groups. In the case of user pool groups, the user entity type that you specify must be a member of the group entity type. When you set up an [API-linked policy store](https://docs.aws.amazon.com/verifiedpermissions/latest/userguide/policy-stores_api-userpool.html) or follow **Guided setup** in the Verified Permissions console, your policy store automatically has this parent-member relationship.

The ID token can combine RBAC with attribute-based access control (ABAC). After you create an [API-linked policy store](https://docs.aws.amazon.com/verifiedpermissions/latest/userguide/policy-stores_api-userpool.html), you can enhance your policies with [user attributes](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-authorization-with-avp.html#amazon-cognito-authorization-with-avp-example-policy) *and* group membership. The attribute claims in an ID token become [principal attributes](https://docs.aws.amazon.com/verifiedpermissions/latest/userguide/policies_examples-abac.html) in the authorization request. Your policies can make authorization decisions based on principal attributes.

You can also configure a policy store to accept tokens with an `aud` or `client_id` claim that matches a list of acceptable app clients that you provide.

#### Example policy for role-based API authorization

The following example policy was created by the setup of a Verified Permissions policy store for a [PetStore](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-create-api-from-example.html) example REST API.

```
permit(
  principal in PetStore::UserGroup::"us-east-1_EXAMPLE|MyGroup",
  action in [ PetStore::Action::"get /pets", PetStore::Action::"get /pets/{petId}" ],
  resource
  );
```

Verified Permissions returns an `Allow` decision to the authorization request from your application when:

1. Your application passed an ID or access token in an `Authorization` header as a bearer token.

1. Your application passed a token with a `cognito:groups` claim that contains the string `MyGroup`.

1. Your application made an `HTTP GET` request to, for example, `https://myapi.example.com/pets` or `https://myapi.example.com/pets/scrappy`.

### Example policy for an Amazon Cognito user

Your user pool can also generate authorization requests to Verified Permissions in conditions other than API requests. You can submit any access control decisions in your application to your policy store. For example, you can supplement Amazon DynamoDB or Amazon S3 security with attribute-based access control before any requests transit the network, reducing quota use.

When you want to specify a principal in a Verified Permissions policy, use the following format:

```cedar
permit (
   principal == [Namespace]::[Entity]::"[user pool ID]|[user sub]",
   action,
   resource
);
```

The following is an example principal for a user in a user pool with ID `us-east-1_Example` with sub, or user ID, `973db890-092c-49e4-a9d0-912a4c0a20c7`.

```cedar
principal == {{ExampleCorp}}::{{User}}::"{{us-east-1_Example}}|{{973db890-092c-49e4-a9d0-912a4c0a20c7}}",
```

When you want to specify a user group in a Verified Permissions policy, use the following format:

Adapted (not in the official docs): the group ID is written as `"[User pool ID]|[Group name]"` instead of `"[Group name]"`.

```cedar
permit (
   principal in [Namespace]::[Group Entity]::"[User pool ID]|[Group name]",
   action,
   resource
);
```

**Attribute-based access control**  
Authorization with Verified Permissions for your apps, and the [attributes for access control](https://docs.aws.amazon.com/cognito/latest/developerguide/attributes-for-access-control.html) feature of Amazon Cognito identity pools for AWS credentials, are both forms of attribute-based access control (ABAC). The following is a comparison of the features of Verified Permissions and Amazon Cognito ABAC. In ABAC, a system examines the attributes of an entity and makes an authorization decision from conditions that you define.

| Service | Process | Result | 
| --- |--- |--- |
| Amazon Verified Permissions | Returns an Allow or Deny decision from analysis of a user pool JWT. | Access to application resources succeeds or fails based on Cedar policy evaluation. | 
| Amazon Cognito identity pools (attributes for access control) | Assigns [session tags](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_session-tags.html) to your user based on their attributes. IAM policy conditions can check tags Allow or Deny user access to AWS services. | A tagged session with temporary AWS credentials for an IAM role. | 

## Notes

- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-authorization-with-avp.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-authorization-with-avp.md; retrieved 2026-12-11; guide Document history latest entry 2026-11-10)
- The source marks user input placeholders with `{{...}}`; they are kept verbatim.
- Mechanical change: heading levels are shifted under the template sections; the **Additional resources** link list is omitted; the callout is written as a GitHub alert; list markers `+` are written as `-`; links to anchors within the page are written with the page URL; the wording is unchanged.
- Omitted: the figures (images) of the source page are not reproduced; the sentences that refer to them are kept.
- Omitted: the example that follows "The following example uses the Cedar Policy Language to permit Finance users..." under "Example policy for an Amazon Cognito user" (the introducing paragraph, the Cedar policy, the sentence "The following request body results in an `Allow` response." and the JSON request body), because the request body passes John's ID token in an `accesstoken` key and has no `policyStoreId`, while `IsAuthorizedWithTokenInput` in the Amazon Verified Permissions API model (api-models-aws commit 5f67801665323ce243c208079783ed895324e99a, `models/verifiedpermissions/service/2021-12-01/verifiedpermissions-2021-12-01.json`; https://docs.aws.amazon.com/verifiedpermissions/latest/apireference/API_IsAuthorizedWithToken.html) defines the members `policyStoreId`, `identityToken`, `accessToken`, `action`, `resource`, `context` and `entities`.
- Adapted (not in the official docs): in the user group format, the source writes the group ID as `"[Group name]"`; the example policy on the same page (https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-authorization-with-avp.html, retrieved 2026-12-11) uses `PetStore::UserGroup::"us-east-1_EXAMPLE|MyGroup"` for a user pool group, so the format writes the group ID as `"[User pool ID]|[Group name]"`.
- Distinction: the comparison of Amazon Verified Permissions with attributes for access control in identity pools involves session tags and IAM roles; for IAM see the `aws-iam` skill. The pre token generation trigger is a Lambda function; for Lambda see the `aws-lambda` skill.

## Related

- [README](./README.md)
- [Integrating Amazon Cognito authentication and authorization with web and mobile apps](./cognito-integrate-apps.md)
- [How authentication works with Amazon Cognito](./cognito-how-to-authenticate.md)
