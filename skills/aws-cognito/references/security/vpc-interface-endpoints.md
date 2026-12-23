---
source: https://docs.aws.amazon.com/cognito/latest/developerguide/vpc-interface-endpoints.html
---

# Access Amazon Cognito using an interface endpoint (AWS PrivateLink)

## Signature / Usage

You can use AWS PrivateLink to create a private connection between your VPC and Amazon Cognito. You can access Amazon Cognito as if it were in your VPC, without the use of an internet gateway, NAT device, VPN connection, or Direct Connect connection. Instances in your VPC don't need public IP addresses to access Amazon Cognito.

You establish this private connection by creating an *interface endpoint*, powered by AWS PrivateLink. We create an endpoint network interface in each subnet that you enable for the interface endpoint. These are requester-managed network interfaces that serve as the entry point for traffic destined for Amazon Cognito.

For more information, see [Access AWS services through AWS PrivateLink](https://docs.aws.amazon.com/vpc/latest/privatelink/privatelink-access-aws-services.html) in the *AWS PrivateLink Guide*.

> [!IMPORTANT]
> The following authentication types aren't currently supported through AWS PrivateLink:
> Machine to machine (M2M) authorization with the OAuth 2.0 client credentials flow from the token endpoint. M2M authorization with the `GetClientToken` API operation is supported, because it doesn't require a user pool domain.
> Sign-in with managed login and the classic hosted UI.

### Authentication flows for AWS PrivateLink integration

The following table describes the authentication flows available to clients in VPCs, and the IAM policies that you can apply to govern them. The policies that you can evaluate in requests to user pools are resource control policies (RCPs), VPC endpoint policies, and identity-based policies. 

| Resource | Authentication flow | Policies evaluated when client transits a VPC endpoint | Policies evaluated when client origin is public | 
| --- | --- | --- | --- | 
| User pool | [Managed login & classic hosted UI sign-in](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-managed-login.html) | None (no access)[1](https://docs.aws.amazon.com/cognito/latest/developerguide/vpc-interface-endpoints.html#privatelink-vpc-endpoint-note) | None[2](https://docs.aws.amazon.com/cognito/latest/developerguide/vpc-interface-endpoints.html#privatelink-domain-note) | 
| User pool | [Machine-to-machine authorization](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-define-resource-servers.html#cognito-user-pools-define-resource-servers-about-m2m) from the token endpoint (M2M authorization with the GetClientToken API operation is covered by the SDK and REST API unauthenticated requests row) | None (no access)[1](https://docs.aws.amazon.com/cognito/latest/developerguide/vpc-interface-endpoints.html#privatelink-vpc-endpoint-note) | None[2](https://docs.aws.amazon.com/cognito/latest/developerguide/vpc-interface-endpoints.html#privatelink-domain-note) | 
| User pool | SDK and REST API unauthenticated requests | RCPs, VPC endpoint policies[3](https://docs.aws.amazon.com/cognito/latest/developerguide/vpc-interface-endpoints.html#privatelink-no-domain-note) | RCPs | 
| User pool | SDK and REST API SigV4 [authenticated](https://docs.aws.amazon.com/cognito/latest/developerguide/authentication-flows-public-server-side.html#amazon-cognito-user-pools-server-side-authentication-flow) requests | RCPs, VPC endpoint policies, identity-based policies[3](https://docs.aws.amazon.com/cognito/latest/developerguide/vpc-interface-endpoints.html#privatelink-no-domain-note) | RCPs, identity-based policies | 
| Identity pool | SDK and REST API unauthenticated requests ([basic](https://docs.aws.amazon.com/cognito/latest/developerguide/authentication-flow.html#authentication-flow-basic) and [enhanced](https://docs.aws.amazon.com/cognito/latest/developerguide/authentication-flow.html#authentication-flow-enhanced) flows) | RCPs, VPC endpoint policies | RCPs | 
| Identity pool | SDK and REST API SigV4 authenticated requests ([developer-authenticated](https://docs.aws.amazon.com/cognito/latest/developerguide/authentication-flow.html#authentication-flow-developer) flow) | RCPs, identity-based policies | RCPs, identity-based policies | 

<sup>1</sup> VPC endpoints don't accept requests for user pool domains. If the client has a route to the internet, NAT is applied, making the origin public.

<sup>2</sup> The existence of a user pool domain prevents completion of any user pool requests that transit a VPC endpoint. Any client can take public transit paths *only * to the user pool domain and API service endpoints, making the VPC endpoint unusable for the user pool. User pools with domains assigned are incompatible with AWS PrivateLink.

<sup>3</sup> User pool must *not* have a domain assigned.

### Operational modes for AWS PrivateLink

The following example implementation models are supported with AWS PrivateLink and Amazon Cognito.

| Resource | Implementation | Actions | 
| --- | --- | --- | 
| User pool | Fully private SDK or REST API application |  1.  Delete domain <br />2.  Create VPC endpoint <br />3.  Configure RCP to `Deny` all cognito-idp actions except from VPC   | 
| User pool | Private and public |  1.  Delete domain <br />2.  Create VPC endpoint   | 
| User pool | Private or public OAuth 2.0 authorization server |  1.  Not available to VPC   | 
| Identity pool | Fully private |  1.  Create VPC endpoint <br />2.  Configure RCP to `Deny` all cognito-identity actions except from VPC   | 
| Identity pool | Private and public |  1.  Create VPC endpoint   | 

### Considerations for Amazon Cognito

Before you set up an interface endpoint for Amazon Cognito, review [Considerations](https://docs.aws.amazon.com/vpc/latest/privatelink/create-interface-endpoint.html#considerations-interface-endpoints) in the *AWS PrivateLink Guide*. Amazon Cognito supports making calls to all Amazon Cognito API actions through the interface endpoint. For more information about these operations, see the [Amazon Cognito user pools API Reference](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/Welcome.html) and [Amazon Cognito Federated Identities API Reference](https://docs.aws.amazon.com/cognitoidentity/latest/APIReference/Welcome.html). 

#### User pools and AWS PrivateLink

You can make requests to all user pools API operations through the interface endpoint, but not to operations that your application requests from the user pool OAuth 2.0 authorization server for example client credentials grants and managed login.

The `cognito-idp` user pools API has [unauthenticated, authenticated, and token-authorized API operations](https://docs.aws.amazon.com/cognito/latest/developerguide/authentication-flows-public-server-side.html). You can grant permissions for authenticated operations in VPC endpoint and resource control policies. You can *also* grant permissions for unauthenticated and token-authorized operations, unlike in identity-based policies. VPC endpoint and resource control policy types are able to evaluate and deny or allow requests for otherwise-public operations.

Requests to domain endpoints are also public, but you can't evaluate them in policies. VPC private DNS doesn't route requests for user pool domains to your VPC endpoint. You can only make requests for domain services through public-internet paths. For more information, see [Effects of policies on user pool operations](https://docs.aws.amazon.com/cognito/latest/developerguide/vpc-interface-endpoints.html#vpc-endpoint-considerations-policy-effects).

##### Supported operations

Systems in a VPC can send requests to [user pool API actions](https://docs.aws.amazon.com/service-authorization/latest/reference/list_amazoncognitouserpools.html) and the user pool [discovery endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/federation-endpoints.html), `.well-known/openid-configuration` and `.well-known/jwks.json`, but *not* to user pool [domain endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-userpools-server-contract-reference.html). OpenID Connect (OIDC) and OAuth 2.0 workflows that use domain endpoints, for example [machine-to-machine (M2M)](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-define-resource-servers.html), [federated sign-in](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-identity-federation.html), and [authorization code grants](https://docs.aws.amazon.com/cognito/latest/developerguide/authorization-endpoint.html), are inaccessible through VPC endpoints. VPC endpoint policies have no effect on these HTTP workflows and can't process them. Requests to domain endpoints from within a VPC always fail at the interface endpoint, but continue to be available through public DNS and routing when you set up VPC endpoints for your user pools.

To prevent the assignment of domains from systems in a VPC, Amazon Cognito blocks `CreateUserPoolDomain` requests at the interface endpoint. This prevents addition of domains to your user pools from systems that are in a VPC. To prevent the addition of a domain from all systems, apply a [resource control policy](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_rcps.html) (RCP) like the following example to your AWS account. This policy blocks the `CreateUserPoolDomain` action against the specified user pool.

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Principal": "*",
            "Effect": "Deny",
            "Action": [
                "cognito-idp:CreateUserPoolDomain"
            ],
            "Resource": "arn:{{aws}}:cognito-idp:{{us-east-1}}:123456789012:userpool/{{us-east-1_EXAMPLE}}"
        }
    ]
}
```

Your user pool might have a domain, and in all cases that domain is unavailable through AWS PrivateLink. All SDK-based [user pool API requests](https://docs.aws.amazon.com/service-authorization/latest/reference/list_amazoncognitouserpools.html) to `cognito-idp` [service endpoints](https://docs.aws.amazon.com/general/latest/gr/cognito.html#cognito-idp-region) accept requests through AWS PrivateLink when the user pool has no domain assigned, with the exception of `CreateUserPoolDomain`. User pool API service endpoints and domain endpoints remain always accessible through public-internet paths. To address access from public sources, implement [AWS WAF web ACLs](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-waf.html).

##### Effects of policies on user pool operations

All user pool API operations, even those that are typically public and unauthenticated, can be controlled in VPC endpoint policies and resource control policies (RCPs). You can also apply restrictions to user pool access in identity-based policies with VPC condition keys. Only requests that include authentication information in [SigV4 format](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_sigv.html) can be controlled in identity-based policies. Managed login and classic hosted UI operations are a separate category, and aren't eligible for VPC transit or the application of any type of policies to their actions.

**Unauthenticated operations**  
Amazon Cognito operations for client-side applications aren't authenticated with SigV4. Example operations are in the example policy at [Create an endpoint policy for your interface endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/vpc-interface-endpoints.html#vpc-endpoint-policy). Additional examples of unauthenticated operations are `GetUser` and `AssociateSoftwareToken`. When you add these operations to [identity-based policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_identity-vs-resource.html), they have no effect. However, you can permit or restrict access to these actions in VPC endpoint policies and [RCPs](https://docs.aws.amazon.com/cognito/latest/developerguide/vpc-interface-endpoints.html#vpc-endpoint-considerations-rcps).

Unauthenticated operations aren't associated with an IAM principal. Your VPC endpoint policy or RCP must allow all principals for these actions.

**Authenticated operations**  
API operations for user pool administration and server-side authentication *are* authenticated with SigV4. For authenticated operations, you can restrict principals with [endpoint policies](https://docs.aws.amazon.com/vpc/latest/privatelink/vpc-endpoints-access.html) that you apply to the VPC endpoint, [resource control policies](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_rcps.html) in your organization, and in [identity-based policies](https://docs.aws.amazon.com/cognito/latest/developerguide/vpc-interface-endpoints.html#identity-based-vpc-policy) that you apply to principals. Identity-based and resource-control policies are VPC-aware with [network-based condition keys](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html#condition-keys-network-properties) like `aws:SourceVpc` and `aws:SourceVpce`.

For more information about server-side, client-side, and administrative classes of API operations for user pools, see [Authorization models for API and SDK authentication](https://docs.aws.amazon.com/cognito/latest/developerguide/authentication-flows-public-server-side.html).

#### Identity pools and AWS PrivateLink

Amazon Cognito identity pools support all API operations through AWS PrivateLink.

##### Supported operations

All identity pools API operations are supported through the interface endpoint. Identity pools don't have domain endpoints and aren't subject to the same limitations. However, identity pools have specific considerations for network-based access controls due to their integration with AWS STS.

##### Network context limitations with AWS STS integration

Identity pools use AWS STS `AssumeRoleWithWebIdentity` operations to provide temporary AWS credentials. When identity pools call AWS STS through AWS PrivateLink in the enhanced authentication flow, network context keys like `aws:SourceIp`, `aws:SourceVpc`, and `aws:SourceVpce` contain values from the identity pools service infrastructure, not from your application's network context.

If your IAM role trust policies or resource control policies (RCPs) use network-based condition keys to restrict access, identity pools operations might be denied unexpectedly. To address this limitation, you can use one of the following approaches:

**Principal tags for service identification**  
Tag the IAM roles used with identity pools and modify your policies to allow operations when the principal has the appropriate tag. First, add a tag to your identity pool role:

```
aws iam tag-role \
    --role-name {{MyIdentityPoolRole}} \
    --tags Key=CognitoServiceCall,Value=true
```

Then modify your network-based policies to allow tagged principals. For example, in an RCP:

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Deny",
            "Principal": "*",
            "Action": "sts:AssumeRoleWithWebIdentity",
            "Resource": "*",
            "Condition": {
                "NotIpAddress": {
                    "aws:SourceIp": ["{{allowed-ip-ranges}}"]
                },
                "StringNotEqualsIfExists": {
                    "aws:ResourceTag/CognitoServiceCall": "true"
                }
            }
        }
    ]
}
```

##### Service-specific context keys

Identity pools provide service-specific context keys for resource-level authorization in VPC endpoint policies and RCPs. With these context keys, you can enable fine-grained access control and distinguish between authenticated and unauthenticated users in policies.

**Available service-specific context keys for non-SigV4 operations like [GetId](https://docs.aws.amazon.com/cognitoidentity/latest/APIReference/API_GetId.html), [GetCredentialsForIdentity](https://docs.aws.amazon.com/cognitoidentity/latest/APIReference/API_GetCredentialsForIdentity.html), [GetOpenIdToken](https://docs.aws.amazon.com/cognitoidentity/latest/APIReference/API_GetOpenIdToken.html), [UnlinkIdentity](https://docs.aws.amazon.com/cognitoidentity/latest/APIReference/API_UnlinkIdentity.html)**
- `cognito-identity-unauth:IdentityPoolArn` - Filters access by the identity pool ARN for unauthenticated users
- `cognito-identity-unauth:AccountId` - Filters access by the AWS account ID for unauthenticated users
- `cognito-identity-auth:IdentityPoolArn` - Filters access by the identity pool ARN for authenticated users
- `cognito-identity-auth:AccountId` - Filters access by the AWS account ID for authenticated users

**Available service-specific context keys for SigV4 operations like [DeleteIdentities](https://docs.aws.amazon.com/cognitoidentity/latest/APIReference/API_DeleteIdentities.html) and [DescribeIdentity](https://docs.aws.amazon.com/cognitoidentity/latest/APIReference/API_DescribeIdentity.html)**
- `cognito-identity:IdentityPoolArn` - Filters access by the identity pool ARN

You can use these context keys in VPC endpoint policies to restrict access based on authentication status, as demonstrated in the following example:

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Principal": "*",
            "Action": [
                "cognito-identity:GetId",
                "cognito-identity:GetCredentialsForIdentity"
            ],
            "Resource": "*",
            "Condition": {
                "StringEquals": {
                    "cognito-identity-unauth:IdentityPoolArn": "arn:aws:cognito-identity:{{us-east-1}}:{{123456789012}}:identitypool/{{us-east-1:12345678-ffff-ffff-ffff-123456}}"
                }
            }
        }
    ]
}
```

### Controlling access with resource control policies

Amazon Cognito supports controlling access to your resources with [resource control policies](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_rcps.html) (RCPs). With [network-based condition keys](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html#condition-keys-network-properties), RCPs can define the networks and actions that are permitted for AWS PrivateLink access to your user pools and identity pools. The `Action` statements in RCPs can control access to both authenticated and unauthenticated user pool API operations. RCPs can't control access to the user pool [discovery endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/federation-endpoints.html).

For example, the following example policy prevents access to all user pools from outside a specific VPC.

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "DenyCognitoAccessOutsideVPC",
      "Effect": "Deny",
      "Principal": "*",
      "Action": "cognito-idp:*",
      "Resource": "*",
      "Condition": {
        "StringNotEqualsIfExists": {
          "aws:SourceVpc": "vpc-02d6770f46ef1653b"
        }
      }
    }
  ]
}
```

### Create an interface endpoint for Amazon Cognito

You can create an interface endpoint for Amazon Cognito using either the Amazon VPC console or the AWS Command Line Interface (AWS CLI). For more information, see [Create an interface endpoint](https://docs.aws.amazon.com/vpc/latest/privatelink/create-interface-endpoint.html#create-interface-endpoint-aws) in the *AWS PrivateLink Guide*.

Create an interface endpoint for Amazon Cognito user pools using the following service name:

```
com.amazonaws.{{region}}.cognito-idp
```

Create an interface endpoint for Amazon Cognito identity pools using the following service name:

```
com.amazonaws.{{region}}.cognito-identity
```

If you enable private DNS for the interface endpoint, you can make API requests to Amazon Cognito using its default Regional DNS name. For example, `cognito-idp.us-east-1.amazonaws.com` for user pools and `cognito-identity.us-east-1.amazonaws.com` for identity pools.

### Create an endpoint policy for your interface endpoint

An endpoint policy is an IAM resource that you can attach to an interface endpoint. The default endpoint policy allows full access to Amazon Cognito through the interface endpoint. To control the access allowed to Amazon Cognito from your VPC, attach a custom endpoint policy to the interface endpoint.

An endpoint policy specifies the following information:
- The principals that can perform actions (AWS accounts, IAM users, and IAM roles).
- The actions that can be performed.
- The resources on which the actions can be performed.
- The conditions that must be satisfied before the request is allowed or denied.

For more information, see [Control access to services using endpoint policies](https://docs.aws.amazon.com/vpc/latest/privatelink/vpc-endpoints-access.html) in the *AWS PrivateLink Guide*.

**Example: VPC endpoint policy for user pool actions**  
The following is an example of a custom endpoint policy for user pools. When you attach this policy to your interface endpoint, it grants access to the listed administrative actions for the specified principal, and to the listed unauthenticated actions for all principals, on the specified user pool.

Adapted (not in the official docs): the assumed-role session ARN uses the `sts` namespace, and the statement for unauthenticated operations names `"Principal": "*"`.

```json
{
   "Version": "2012-10-17",
   "Statement": [
      {
         "Principal": { 
            "AWS": "{{arn:aws:sts::123456789012:assumed-role/MyWebAppRole/MyWebAppSession}}"
         }, 
         "Effect": "Allow",
         "Action": [
            "{{cognito-idp}}:{{AdminInitiateAuth}}",
            "{{cognito-idp}}:{{AdminRespondToAuthChallenge}}",
            "{{cognito-idp}}:{{AdminSetUserPassword}}"
         ],
         "Resource":"arn:{{aws}}:cognito-idp:{{us-east-1}}:123456789012:userpool/{{us-east-1_EXAMPLE}}"
      },
      {
         "Principal": "*",
         "Effect": "Allow",
         "Action": [
            "{{cognito-idp}}:{{InitiateAuth}}",
            "{{cognito-idp}}:{{RespondToAuthChallenge}}",
            "{{cognito-idp}}:{{ForgotPassword}}",
            "{{cognito-idp}}:{{ConfirmForgotPassword}}"
         ],
         "Resource":"arn:{{aws}}:cognito-idp:{{us-east-1}}:123456789012:userpool/{{us-east-1_EXAMPLE}}"
      }
   ]
}
```

**Example: VPC endpoint policy for identity pool actions**  
The following is an example of a custom endpoint policy for identity pools. This policy uses service-specific context keys to restrict access to authenticated users from a specific identity pool.

```json
{
   "Version": "2012-10-17",
   "Statement": [
      {
         "Effect": "Allow",
         "Principal": "*",
         "Action": [
            "cognito-identity:GetId",
            "cognito-identity:GetCredentialsForIdentity",
            "cognito-identity:GetOpenIdToken"
         ],
         "Resource": "*",
         "Condition": {
            "StringEquals": {
               "cognito-identity-auth:IdentityPoolArn": "arn:aws:cognito-identity:{{us-east-1}}:{{123456789012}}:identitypool/{{us-east-1:12345678-ffff-ffff-ffff-123456}}"
            }
         }
      }
   ]
}
```

### Create an identity-based policy for AWS PrivateLink operations

[Identity-based policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html#policies_id-based) are IAM resources that you can attach to AWS principals. You can control access to Amazon Cognito through VPC endpoints with identity-based policies for IAM-authenticated operations. Unlike endpoint policies, you can't configure permissions for unauthenticated operations in identity-based policies. Authenticated, or administrative, operations require [Signature Version 4](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_sigv.html) authorization. For user pools, authenticated operations include server-side authentication requests like [AdminInitiateAuth](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_AdminInitiateAuth.html) and administrative requests like [UpdateUserPool](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_UpdateUserPool.html). For identity pools, authenticated operations include administrative requests like [DeleteIdentities](https://docs.aws.amazon.com/cognitoidentity/latest/APIReference/API_DeleteIdentities.html) and [DescribeIdentity](https://docs.aws.amazon.com/cognitoidentity/latest/APIReference/API_DescribeIdentity.html).

An identity-based policy specifies the following information:
- The actions that can be performed.
- The resources on which the actions can be performed.
- The conditions that must be satisfied before the request is allowed or denied.

**Example: identity-based policy for user pool server-side authentication**  
The following example policy grants access to the listed user pool actions in the specified user pool, from the specified endpoint. Apply this policy to the assumed IAM role for your web application.

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "cognito-idp:AdminInitiateAuth",
                "cognito-idp:AdminRespondToAuthChallenge",
                "cognito-idp:AdminSetUserPassword"
            ],
            "Resource": "arn:aws:cognito-idp:{{us-east-1}}:{{123456789012}}:userpool/{{us-east-1_EXAMPLE}}",
            "Condition": {
                "StringEquals": {
                    "aws:SourceVpce": "{{vpce-1a2b3c4d}}"
                }
            }
        }
    ]
}
```

**Example: identity-based policy for identity pool administrative operations**  
The following example policy grants access to identity pool administrative actions from the specified VPC endpoint. Apply this policy to the IAM principal that needs to perform identity pool administration.

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "cognito-identity:DeleteIdentities",
                "cognito-identity:DescribeIdentity"
            ],
            "Resource": "*",
            "Condition": {
                "StringEquals": {
                    "aws:SourceVpce": "{{vpce-1a2b3c4d}}",
                    "cognito-identity:IdentityPoolArn": "arn:aws:cognito-identity:{{us-east-1}}:{{123456789012}}:identitypool/{{us-east-1:12345678-ffff-ffff-ffff-123456}}"
                }
            }
        }
    ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/vpc-interface-endpoints.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/vpc-interface-endpoints.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-14)
- The source marks user input placeholders with `{{...}}`; they are kept verbatim.
- Mechanical change: heading levels are shifted under the template sections; the **Topics** link lists at the start of pages and sections are omitted; callouts are written as GitHub alerts; list markers `+` are written as `-`; links to anchors within the page are written with the page URL; the wording is unchanged.
- Corrected from the official docs: the source says "For example, the following example policy prevents access to all user pools from a specific VPC."; the example policy on the same page (Sid `DenyCognitoAccessOutsideVPC`, `Deny` with `StringNotEqualsIfExists` on `aws:SourceVpc`) denies requests that don't come from the specified VPC, and https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html#Conditions_IfExists (retrieved 2026-12-12) shows that an `...IfExists` condition evaluates to true when the key is not present, so requests without `aws:SourceVpc` (public origin) are denied too.
- Adapted (not in the official docs): the source's user pool endpoint policy example uses the principal `arn:aws:iam::123456789012:assumed-role/MyWebAppRole/MyWebAppSession`; https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_identifiers.html (retrieved 2026-12-12) shows that assumed-role session ARNs use the `sts` namespace (`arn:aws:sts::account:assumed-role/role-name/role-session-name`). The second statement of the source omits `Principal`; https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_principal.html (retrieved 2026-12-12) states that the `Principal` element must be used in resource-based policies, and this page states "Your VPC endpoint policy or RCP must allow all principals for these actions." for unauthenticated operations such as `InitiateAuth`, so `"Principal": "*"` is added.
- Corrected from the official docs: the source says "accept requests through AWS PrivateLink, with the exception of `CreateUserPoolDomain`." about user pools that might have a domain; the same page states "The existence of a user pool domain prevents completion of any user pool requests that transit a VPC endpoint.", "User pool must *not* have a domain assigned." (table footnotes for SDK and REST API requests through a VPC endpoint) and lists "Delete domain" as the first action for every user pool implementation in "Operational modes for AWS PrivateLink", so the sentence is limited to user pools with no domain assigned.
- Corrected from the official docs: the source says "it grants access to the listed user pool actions for all principals on all resources."; the example policy on the same page limits the administrative actions (`AdminInitiateAuth`, `AdminRespondToAuthChallenge`, `AdminSetUserPassword`) to one assumed-role session principal and both statements to one user pool ARN in `Resource`, so the description follows the policy.
- Source inconsistency: the source says "modify your policies to allow operations when the principal has the appropriate tag" under "Principal tags for service identification"; the example RCP that follows checks `aws:ResourceTag/CognitoServiceCall`, and the IAM documentation (https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html, retrieved 2026-12-12) states that `aws:ResourceTag` compares the tag "with the key-value pair attached to the resource". The tag that the example checks is the one added to the identity pool role in the preceding `aws iam tag-role` step. The wording is kept verbatim.
- Distinction: this page describes interface endpoints for Amazon Cognito. For IAM roles and policies and AWS STS see the `aws-iam` skill.

## Related

- [README](./README.md)
- [Security in Amazon Cognito](./security.md)
- [Identity and access management for Amazon Cognito](./security-iam.md)

<!-- markdownlint-disable-file MD037 MD039 -->
