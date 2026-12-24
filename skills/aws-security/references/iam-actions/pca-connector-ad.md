---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_pca-connector-ad.html
---

# AWS Private CA Connector for Active Directory IAM actions, resources and condition keys (`pca-connector-ad`)

## Signature / Usage

Use `pca-connector-ad:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `pca-connector-ad` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/privateca/latest/userguide/connector-for-ad-getting-started-prerequisites.html (lines 69-135 of its Markdown twin https://docs.aws.amazon.com/privateca/latest/userguide/connector-for-ad-getting-started-prerequisites.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": "pca-connector-ad:*",
            "Resource": "*"
        },
        {
            "Effect": "Allow",
            "Action": [
                "acm-pca:DescribeCertificateAuthority",
                "acm-pca:GetCertificate",
                "acm-pca:GetCertificateAuthorityCertificate",
                "acm-pca:ListCertificateAuthorities",
                "acm-pca:ListTags",
                "acm-pca:PutPolicy"                
            ],
            "Resource": "*"
        },
        {
            "Effect": "Allow",
            "Action": "acm-pca:IssueCertificate",
            "Resource": "*",
            "Condition": {
                "ArnLike": {
                    "acm-pca:TemplateArn": "arn:aws:acm-pca:::template/BlankEndEntityCertificate_APIPassthrough/V*"
                },
                "ForAnyValue:StringEquals": {
                    "aws:CalledVia": "pca-connector-ad.amazonaws.com"
                }
            }
        },
        {
            "Effect": "Allow",
            "Action": [ 
                "ds:AuthorizeApplication",
                "ds:DescribeDirectories",
                "ds:ListTagsForResource",
                "ds:UnauthorizeApplication",
                "ds:UpdateAuthorizedApplication"
            ],
            "Resource": "*"
        },
        {
            "Effect": "Allow",
            "Action": [
                "ec2:CreateVpcEndpoint",
                "ec2:DescribeSecurityGroups",
                "ec2:DescribeSubnets",
                "ec2:DescribeVpcEndpoints",
                "ec2:DescribeVpcs",
                "ec2:DeleteVpcEndpoints"
            ],
            "Resource": "*"
        },
        {
            "Effect": "Allow",
            "Action": [
                "ec2:DescribeTags",
                "ec2:DeleteTags",
                "ec2:CreateTags"
            ],
            "Resource": "arn:*:ec2:*:*:vpc-endpoint/*"
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `pca-connector-ad:CreateConnector` | Grants permission to create a Connector in your account | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `pca-connector-ad:CreateDirectoryRegistration` | Grants permission to create a DirectoryRegistration in your account | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `pca-connector-ad:CreateServicePrincipalName` | Grants permission to create a ServicePrincipalName for a DirectoryRegistration | Write | DirectoryRegistration\* | `aws:ResourceTag/${TagKey}` |
| `pca-connector-ad:CreateTemplate` | Grants permission to create a Template for a Connector | Write | Connector\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `pca-connector-ad:CreateTemplateGroupAccessControlEntry` | Grants permission to create a TemplateGroupAccessControlEntry for a Template | Write | Template\* | `aws:ResourceTag/${TagKey}` |
| `pca-connector-ad:DeleteConnector` | Grants permission to delete a Connector in your account | Write | Connector\* | `aws:ResourceTag/${TagKey}` |
| `pca-connector-ad:DeleteDirectoryRegistration` | Grants permission to delete a DirectoryRegistration in your account | Write | DirectoryRegistration\* | `aws:ResourceTag/${TagKey}` |
| `pca-connector-ad:DeleteServicePrincipalName` | Grants permission to delete a ServicePrincipalName for a DirectoryRegistration | Write | DirectoryRegistration\* | `aws:ResourceTag/${TagKey}` |
| `pca-connector-ad:DeleteTemplate` | Grants permission to delete a Template for a Connector | Write | Template\* | `aws:ResourceTag/${TagKey}` |
| `pca-connector-ad:DeleteTemplateGroupAccessControlEntry` | Grants permission to delete a TemplateGroupAccessControlEntry for a Template | Write | Template\* | `aws:ResourceTag/${TagKey}` |
| `pca-connector-ad:GetConnector` | Grants permission to get a Connector in your account | Read | Connector\* | `aws:ResourceTag/${TagKey}` |
| `pca-connector-ad:GetDirectoryRegistration` | Grants permission to get a DirectoryRegistration in your account | Read | DirectoryRegistration\* | `aws:ResourceTag/${TagKey}` |
| `pca-connector-ad:GetServicePrincipalName` | Grants permission to get a ServicePrincipalName for a DirectoryRegistration | Read | DirectoryRegistration\* | `aws:ResourceTag/${TagKey}` |
| `pca-connector-ad:GetTemplate` | Grants permission to get a Template for a Connector | Read | Template\* | `aws:ResourceTag/${TagKey}` |
| `pca-connector-ad:GetTemplateGroupAccessControlEntry` | Grants permission to get a TemplateGroupAccessControlEntry for a Template | Read | Template\* | `aws:ResourceTag/${TagKey}` |
| `pca-connector-ad:ListConnectors` | Grants permission to list the Connectors in your account | List | not listed | not listed |
| `pca-connector-ad:ListDirectoryRegistrations` | Grants permission to list the DirectoryRegistrations in your account | List | not listed | not listed |
| `pca-connector-ad:ListServicePrincipalNames` | Grants permission to list the ServicePrincipalNames for a DirectoryRegistration | List | DirectoryRegistration\* | `aws:ResourceTag/${TagKey}` |
| `pca-connector-ad:ListTagsForResource` | Grants permission to list the tags for a pca-connector-ad resource in your account | Read | not listed | not listed |
| `pca-connector-ad:ListTemplateGroupAccessControlEntries` | Grants permission to list the TemplateGroupAccessControlEntries for a Template | List | Template\* | `aws:ResourceTag/${TagKey}` |
| `pca-connector-ad:ListTemplates` | Grants permission to list the Templates for a Connector | List | Connector\* | `aws:ResourceTag/${TagKey}` |
| `pca-connector-ad:TagResource` | Grants permission to tag a pca-connector-ad resource in your account | Tagging, Write | Connector, DirectoryRegistration, Template | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `pca-connector-ad:UntagResource` | Grants permission to untag a pca-connector-ad resource in your account | Tagging, Write | Connector, DirectoryRegistration, Template | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `pca-connector-ad:UpdateTemplate` | Grants permission to update a Template for a Connector | Write | Template\* | `aws:ResourceTag/${TagKey}` |
| `pca-connector-ad:UpdateTemplateGroupAccessControlEntry` | Grants permission to update a TemplateGroupAccessControlEntry for a Template | Write | Template\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `Connector` | `arn:${Partition}:pca-connector-ad:${Region}:${Account}:connector/${ConnectorId}` | `aws:ResourceTag/${TagKey}` |
| `DirectoryRegistration` | `arn:${Partition}:pca-connector-ad:${Region}:${Account}:directory-registration/${DirectoryId}` | `aws:ResourceTag/${TagKey}` |
| `Template` | `arn:${Partition}:pca-connector-ad:${Region}:${Account}:connector/${ConnectorId}/template/${TemplateId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by on the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by on the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by on the tag keys that are passed in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateConnector` | not listed | `pca-connector-ad:CreateConnector`, `pca-connector-ad:TagResource` |
| `CreateDirectoryRegistration` | not listed | `pca-connector-ad:CreateDirectoryRegistration`, `pca-connector-ad:TagResource` |
| `CreateServicePrincipalName` | not listed | `pca-connector-ad:CreateServicePrincipalName` |
| `CreateTemplate` | not listed | `pca-connector-ad:CreateTemplate`, `pca-connector-ad:TagResource` |
| `CreateTemplateGroupAccessControlEntry` | not listed | `pca-connector-ad:CreateTemplateGroupAccessControlEntry` |
| `DeleteConnector` | not listed | `pca-connector-ad:DeleteConnector` |
| `DeleteDirectoryRegistration` | not listed | `pca-connector-ad:DeleteDirectoryRegistration` |
| `DeleteServicePrincipalName` | not listed | `pca-connector-ad:DeleteServicePrincipalName` |
| `DeleteTemplate` | not listed | `pca-connector-ad:DeleteTemplate` |
| `DeleteTemplateGroupAccessControlEntry` | not listed | `pca-connector-ad:DeleteTemplateGroupAccessControlEntry` |
| `GetConnector` | not listed | `pca-connector-ad:GetConnector` |
| `GetDirectoryRegistration` | not listed | `pca-connector-ad:GetDirectoryRegistration` |
| `GetServicePrincipalName` | not listed | `pca-connector-ad:GetServicePrincipalName` |
| `GetTemplate` | not listed | `pca-connector-ad:GetTemplate` |
| `GetTemplateGroupAccessControlEntry` | not listed | `pca-connector-ad:GetTemplateGroupAccessControlEntry` |
| `ListConnectors` | not listed | `pca-connector-ad:ListConnectors` |
| `ListDirectoryRegistrations` | not listed | `pca-connector-ad:ListDirectoryRegistrations` |
| `ListServicePrincipalNames` | not listed | `pca-connector-ad:ListServicePrincipalNames` |
| `ListTagsForResource` | not listed | `pca-connector-ad:ListTagsForResource` |
| `ListTemplateGroupAccessControlEntries` | not listed | `pca-connector-ad:ListTemplateGroupAccessControlEntries` |
| `ListTemplates` | not listed | `pca-connector-ad:ListTemplates` |
| `TagResource` | not listed | `pca-connector-ad:TagResource` |
| `UntagResource` | not listed | `pca-connector-ad:UntagResource` |
| `UpdateTemplate` | not listed | `pca-connector-ad:UpdateTemplate` |
| `UpdateTemplateGroupAccessControlEntry` | not listed | `pca-connector-ad:UpdateTemplateGroupAccessControlEntry` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_pca-connector-ad.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/privateca/latest/userguide/connector-for-ad-getting-started-prerequisites.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/privateca/latest/userguide/connector-for-ad-getting-started-prerequisites.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Caution about the policy example above (https://docs.aws.amazon.com/privateca/latest/userguide/connector-for-ad-getting-started-prerequisites.html): it allows `pca-connector-ad:*` on `*`, that is, every action of the service on every resource. List only the actions you need and, for actions that support resource types (see the actions table), narrow `Resource`. Its last statement limits `ec2:DescribeTags` to VPC endpoint ARNs, but the Service Authorization Reference lists no resource type for that action. Whether this statement allows `ec2:DescribeTags` has not been verified.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
