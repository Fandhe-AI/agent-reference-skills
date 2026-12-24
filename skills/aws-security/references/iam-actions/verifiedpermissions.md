---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_verifiedpermissions.html
---

# Amazon Verified Permissions IAM actions, resources and condition keys (`verifiedpermissions`)

## Signature / Usage

Use `verifiedpermissions:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `verifiedpermissions` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/verifiedpermissions/latest/userguide/security-iam-getting-started-policies.html (lines 50-61 of its Markdown twin https://docs.aws.amazon.com/verifiedpermissions/latest/userguide/security-iam-getting-started-policies.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
"Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "verifiedpermissions:CreatePolicy"
            ],
            "Resource": "*"
        }
    ]
 }
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `verifiedpermissions:CreateIdentitySource` | Grants permission to create a reference to an external identity provider (IdP) that is compatible with OpenID Connect (OIDC) authentication protocol, such as Amazon Cognito | Write | policy-store\* | `aws:ResourceTag/${TagKey}` |
| `verifiedpermissions:CreatePolicy` | Grants permission to create a Cedar policy and save it in the specified policy store | Write | policy-store\* | `aws:ResourceTag/${TagKey}` |
| `verifiedpermissions:CreatePolicyStore` | Grants permission to create a policy store | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `verifiedpermissions:CreatePolicyStoreAlias` | Grants permission to create an alias against a policy store | Write | policy-store\*, policy-store-alias\* | `aws:ResourceTag/${TagKey}` |
| `verifiedpermissions:CreatePolicyTemplate` | Grants permission to create a policy template | Write | policy-store\* | `aws:ResourceTag/${TagKey}` |
| `verifiedpermissions:DeleteIdentitySource` | Grants permission to delete an identity source that references an identity provider (IdP) such as Amazon Cognito | Write | policy-store\* | `aws:ResourceTag/${TagKey}` |
| `verifiedpermissions:DeletePolicy` | Grants permission to delete the specified policy from the policy store | Write | policy-store\* | `aws:ResourceTag/${TagKey}` |
| `verifiedpermissions:DeletePolicyStore` | Grants permission to delete the specified policy store | Write | policy-store\* | `aws:ResourceTag/${TagKey}` |
| `verifiedpermissions:DeletePolicyStoreAlias` | Grants permission to delete an alias for a policy store | Write | policy-store-alias\* | not listed |
| `verifiedpermissions:DeletePolicyTemplate` | Grants permission to delete the specified policy template from the policy store | Write | policy-store\* | `aws:ResourceTag/${TagKey}` |
| `verifiedpermissions:GetIdentitySource` | Grants permission to retrieve the details about the specified identity source | Read | policy-store\* | `aws:ResourceTag/${TagKey}` |
| `verifiedpermissions:GetPolicy` | Grants permission to retrieve information about the specified policy | Read | policy-store\* | `aws:ResourceTag/${TagKey}` |
| `verifiedpermissions:GetPolicyStore` | Grants permission to retrieve details about a policy store | Read | policy-store\* | `aws:ResourceTag/${TagKey}` |
| `verifiedpermissions:GetPolicyStoreAlias` | Grants permission to retrieve details about an alias for a policy store | Read | policy-store-alias\* | not listed |
| `verifiedpermissions:GetPolicyTemplate` | Grants permission to retrieve the details for the specified policy template in the specified policy store | Read | policy-store\* | `aws:ResourceTag/${TagKey}` |
| `verifiedpermissions:GetSchema` | Grants permission to retrieve the details for the specified schema in the specified policy store | Read | policy-store\* | `aws:ResourceTag/${TagKey}` |
| `verifiedpermissions:IsAuthorized` | Grants permission to make authorization decisions about the service requests described in the parameters | Read | policy-store\* | `aws:ResourceTag/${TagKey}` |
| `verifiedpermissions:IsAuthorizedWithToken` | Grants permission to make authorization decisions about the service requests described in the parameters. The principal in this request comes from an external identity source | Read | policy-store\* | `aws:ResourceTag/${TagKey}` |
| `verifiedpermissions:ListIdentitySources` | Grants permission to return a paginated list of all of the identity sources defined in the specified policy store | List | policy-store\* | `aws:ResourceTag/${TagKey}` |
| `verifiedpermissions:ListPolicies` | Grants permission to return a paginated list of all policies stored in the specified policy store | List | policy-store\* | `aws:ResourceTag/${TagKey}` |
| `verifiedpermissions:ListPolicyStoreAliases` | Grants permission to return a paginated list of all policy store aliases | List | not listed | not listed |
| `verifiedpermissions:ListPolicyStores` | Grants permission to return a paginated list of all policy stores in the calling Amazon Web Services account | List | not listed | not listed |
| `verifiedpermissions:ListPolicyTemplates` | Grants permission to return a paginated list of all policy templates in the specified policy store | List | policy-store\* | `aws:ResourceTag/${TagKey}` |
| `verifiedpermissions:ListTagsForResource` | Grants permission to view a list of resource tags for the specified resource | Read | policy-store\* | `aws:ResourceTag/${TagKey}` |
| `verifiedpermissions:PutSchema` | Grants permission to create or update the policy schema in the specified policy store | Write | policy-store\* | `aws:ResourceTag/${TagKey}` |
| `verifiedpermissions:TagResource` | Grants permission to add tags to the specified resource | Tagging, Write | policy-store\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `verifiedpermissions:UntagResource` | Grants permission to remove tags from the specified resource | Tagging, Write | policy-store\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `verifiedpermissions:UpdateIdentitySource` | Grants permission to update the specified identity source to use a new identity provider (IdP) source, or to change the mapping of identities from the IdP to a different principal entity type | Write | policy-store\* | `aws:ResourceTag/${TagKey}` |
| `verifiedpermissions:UpdatePolicy` | Grants permission to modify the specified Cedar static policy in the specified policy store | Write | policy-store\* | `aws:ResourceTag/${TagKey}` |
| `verifiedpermissions:UpdatePolicyStore` | Grants permission to modify the validation setting for a policy store | Write | policy-store\* | `aws:ResourceTag/${TagKey}` |
| `verifiedpermissions:UpdatePolicyTemplate` | Grants permission to update the specified policy template | Write | policy-store\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `policy-store` | `arn:${Partition}:verifiedpermissions::${Account}:policy-store/${PolicyStoreId}` | `aws:ResourceTag/${TagKey}` |
| `policy-store-alias` | `arn:${Partition}:verifiedpermissions:${Region}:${Account}:policy-store-alias/${AliasName}` | not listed |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by a tag key and value pair that is allowed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by a tag key and value pair of a resource | String |
| `aws:TagKeys` | Filters access by a list of tag keys that are allowed in the request | ArrayOfString |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_verifiedpermissions.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/verifiedpermissions/latest/userguide/security-iam-getting-started-policies.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/verifiedpermissions/latest/userguide/security-iam-getting-started-policies.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.
- API operations without an entry: the "API operations defined by" section of the reference has 0 entries for this prefix (the rows of "API operations and the actions they authorize"). For 31 further operations of the service API, the actions table links a same-named action to the operation's API Reference page; the section has no entry for them, so they have no row here. The API reference pages generated from the service models show those actions on the operation's `IAM actions` line.

## Related

- [README](README.md)
