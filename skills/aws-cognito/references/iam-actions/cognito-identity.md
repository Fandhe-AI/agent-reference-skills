---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cognito-identity.html
---

# Amazon Cognito Identity IAM actions, resources and condition keys (`cognito-identity`)

## Signature / Usage

Use `cognito-identity:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `cognito-identity` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/cognito/latest/developerguide/vpc-interface-endpoints.html (lines 372-390 of its Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/vpc-interface-endpoints.md, retrieved 2026-12-24, verbatim except for the placeholder braces removed as noted below: a policy example from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 4 placeholder values in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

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
                    "aws:SourceVpce": "vpce-1a2b3c4d",
                    "cognito-identity:IdentityPoolArn": "arn:aws:cognito-identity:us-east-1:123456789012:identitypool/us-east-1:12345678-ffff-ffff-ffff-123456"
                }
            }
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `cognito-identity:CreateIdentityPool` | Grants permission to create a new identity pool | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cognito-identity:DeleteIdentities` | Grants permission to delete identities from an identity pool. You can specify a list of 1-60 identities that you want to delete | Write | not listed | `cognito-identity:IdentityPoolArn` |
| `cognito-identity:DeleteIdentityPool` | Grants permission to delete a user pool. Once a pool is deleted, users will not be able to authenticate with the pool | Write | identitypool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-identity:DescribeIdentity` | Grants permission to return metadata related to the given identity, including when the identity was created and any associated linked logins | Read | not listed | `cognito-identity:IdentityPoolArn` |
| `cognito-identity:DescribeIdentityPool` | Grants permission to get details about a particular identity pool, including the pool name, ID description, creation date, and current number of users | Read | identitypool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-identity:GetCredentialsForIdentity` | Grants permission to return credentials for the provided identity ID | Read | not listed | `cognito-identity-auth:AccountId`, `cognito-identity-auth:IdentityPoolArn`, `cognito-identity-unauth:AccountId`, `cognito-identity-unauth:IdentityPoolArn` |
| `cognito-identity:GetId` | Grants permission to generate (or retrieve) a Cognito ID. Supplying multiple logins will create an implicit linked account | Write | not listed | `cognito-identity-auth:AccountId`, `cognito-identity-auth:IdentityPoolArn`, `cognito-identity-unauth:AccountId`, `cognito-identity-unauth:IdentityPoolArn` |
| `cognito-identity:GetIdentityPoolAnalytics` | Grants permission to get analytics data about the total current identity count for all identity pool identity provider (IdPs) | Read | identitypool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-identity:GetIdentityPoolDailyAnalytics` | Grants permission to get analytics data about the number of new identities and total identities for all identity pool identity providers (IdPs) | Read | identitypool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-identity:GetIdentityPoolRoles` | Grants permission to get the roles for an identity pool | Read | identitypool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-identity:GetIdentityProviderDailyAnalytics` | Grants permission to get analytics data about the number of new identities and total identities for one identity pool identity provider (IdPs) | Read | identitypool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-identity:GetOpenIdToken` | Grants permission to get an OpenID token, using a known Cognito ID | Read | not listed | `cognito-identity-auth:AccountId`, `cognito-identity-auth:IdentityPoolArn`, `cognito-identity-unauth:AccountId`, `cognito-identity-unauth:IdentityPoolArn` |
| `cognito-identity:GetOpenIdTokenForDeveloperIdentity` | Grants permission to register (or retrieve) a Cognito IdentityId and an OpenID Connect token for a user authenticated by your backend authentication process | Read | identitypool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-identity:GetPrincipalTagAttributeMap` | Grants permission to get the principal tags for an identity pool and provider | Read | identitypool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-identity:ListIdentities` | Grants permission to list the identities in an identity pool | List | identitypool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-identity:ListIdentityPools` | Grants permission to list all of the Cognito identity pools registered for your account | List | not listed | not listed |
| `cognito-identity:ListTagsForResource` | Grants permission to list the tags that are assigned to an Amazon Cognito identity pool | Read | identitypool | `aws:ResourceTag/${TagKey}` |
| `cognito-identity:LookupDeveloperIdentity` | Grants permission to retrieve the IdentityId associated with a DeveloperUserIdentifier or the list of DeveloperUserIdentifiers associated with an IdentityId for an existing identity | Read | identitypool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-identity:MergeDeveloperIdentities` | Grants permission to merge two users having different IdentityIds, existing in the same identity pool, and identified by the same developer provider | Write | identitypool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-identity:SetIdentityPoolRoles` | Grants permission to set the roles for an identity pool. These roles are used when making calls to GetCredentialsForIdentity action | Write | not listed | not listed |
| `cognito-identity:SetPrincipalTagAttributeMap` | Grants permission to set the principal tags for an identity pool and provider. These tags are used when making calls to GetOpenIdToken action | Write | not listed | not listed |
| `cognito-identity:TagResource` | Grants permission to assign a set of tags to an Amazon Cognito identity pool | Tagging, Write | identitypool\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cognito-identity:UnlinkDeveloperIdentity` | Grants permission to unlink a DeveloperUserIdentifier from an existing identity | Write | identitypool\* | `aws:ResourceTag/${TagKey}` |
| `cognito-identity:UnlinkIdentity` | Grants permission to unlink a federated identity from an existing account | Write | not listed | `cognito-identity-auth:AccountId`, `cognito-identity-auth:IdentityPoolArn` |
| `cognito-identity:UntagResource` | Grants permission to remove the specified tags from an Amazon Cognito identity pool | Tagging, Write | identitypool\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cognito-identity:UpdateIdentityPool` | Grants permission to update an identity pool | Write | identitypool\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `identitypool` | `arn:${Partition}:cognito-identity:${Region}:${Account}:identitypool/${IdentityPoolId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by a key that is present in the request | ArrayOfString |
| `cognito-identity-auth:AccountId` | Filters access by the owning AWS account ID for identity pool authenticated users. Applies to unauthenticated (public) API operations | String |
| `cognito-identity-auth:IdentityPoolArn` | Filters access by the identity pool ID for a given authenticated-user identity ID. Applies to unauthenticated (public) API operations | ARN |
| `cognito-identity-unauth:AccountId` | Filters access by the owning AWS account ID of an identity pool for identity pool guest users. Applies to unauthenticated (public) API operations | String |
| `cognito-identity-unauth:IdentityPoolArn` | Filters access by the identity pool ID for a given guest-user identity ID. Applies to unauthenticated (public) API operations | ARN |
| `cognito-identity:IdentityPoolArn` | Filters access by the identity pool ID for a given identity ID for DeleteIdentities and DescribeIdentity | ARN |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateIdentityPool` | not listed | `cognito-identity:CreateIdentityPool`, `cognito-identity:TagResource` |
| `DeleteIdentities` | not listed | `cognito-identity:DeleteIdentities` |
| `DeleteIdentityPool` | not listed | `cognito-identity:DeleteIdentityPool` |
| `DescribeIdentity` | not listed | `cognito-identity:DescribeIdentity` |
| `DescribeIdentityPool` | not listed | `cognito-identity:DescribeIdentityPool` |
| `GetCredentialsForIdentity` | not listed | `cognito-identity:GetCredentialsForIdentity` |
| `GetId` | not listed | `cognito-identity:GetId` |
| `GetIdentityPoolRoles` | not listed | `cognito-identity:GetIdentityPoolRoles` |
| `GetOpenIdToken` | not listed | `cognito-identity:GetOpenIdToken` |
| `GetOpenIdTokenForDeveloperIdentity` | not listed | `cognito-identity:GetOpenIdTokenForDeveloperIdentity` |
| `GetPrincipalTagAttributeMap` | not listed | `cognito-identity:GetPrincipalTagAttributeMap` |
| `ListIdentities` | not listed | `cognito-identity:ListIdentities` |
| `ListIdentityPools` | not listed | `cognito-identity:ListIdentityPools` |
| `ListTagsForResource` | not listed | `cognito-identity:ListTagsForResource` |
| `LookupDeveloperIdentity` | not listed | `cognito-identity:LookupDeveloperIdentity` |
| `MergeDeveloperIdentities` | not listed | `cognito-identity:MergeDeveloperIdentities` |
| `SetIdentityPoolRoles` | not listed | `cognito-identity:SetIdentityPoolRoles`, `iam:PassRole` |
| `SetPrincipalTagAttributeMap` | not listed | `cognito-identity:SetPrincipalTagAttributeMap` |
| `TagResource` | not listed | `cognito-identity:TagResource` |
| `UnlinkDeveloperIdentity` | not listed | `cognito-identity:UnlinkDeveloperIdentity` |
| `UnlinkIdentity` | not listed | `cognito-identity:UnlinkIdentity` |
| `UntagResource` | not listed | `cognito-identity:UntagResource` |
| `UpdateIdentityPool` | not listed | `cognito-identity:TagResource`, `cognito-identity:UntagResource`, `cognito-identity:UpdateIdentityPool` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cognito-identity.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/vpc-interface-endpoints.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/vpc-interface-endpoints.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 372-390 the Markdown twin wraps 4 placeholder values of the policy example in double curly braces (for example `{{vpce-1a2b3c4d}}`); only the braces were removed, leaving the values unchanged.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
