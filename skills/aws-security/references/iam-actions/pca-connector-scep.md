---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_pca-connector-scep.html
---

# AWS Private CA Connector for SCEP IAM actions, resources and condition keys (`pca-connector-scep`)

## Signature / Usage

Use `pca-connector-scep:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `pca-connector-scep` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/privateca/latest/userguide/connector-for-scep-setting-up.html (lines 25-73 of its Markdown twin https://docs.aws.amazon.com/privateca/latest/userguide/connector-for-scep-setting-up.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": "pca-connector-scep:*",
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
                    "acm-pca:TemplateArn": "arn:aws:acm-pca:::template/BlankEndEntityCertificate_APICSRPassthrough/V*"
                },
                "ForAnyValue:StringEquals": {
                    "aws:CalledVia": "pca-connector-scep.amazonaws.com"
                }
            }
        },
        {
            "Effect": "Allow",
            "Action": [
                "ram:CreateResourceShare",
                "ram:GetResourcePolicies",
                "ram:GetResourceShareAssociations",
                "ram:GetResourceShares",
                "ram:ListPrincipals",
                "ram:ListResources",
                "ram:ListResourceSharePermissions",
                "ram:ListResourceTypes"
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
| `pca-connector-scep:CreateChallenge` | Grants permission to create a Challenge for a Connector | Write | Connector\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `pca-connector-scep:CreateConnector` | Grants permission to create a SCEP Connector in your account | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `pca-connector-scep:DeleteChallenge` | Grants permission to delete a Challenge for a Connector | Write | Challenge\* | `aws:ResourceTag/${TagKey}` |
| `pca-connector-scep:DeleteConnector` | Grants permission to delete a SCEP Connector in your account | Write | Connector\* | `aws:ResourceTag/${TagKey}` |
| `pca-connector-scep:GetChallengeMetadata` | Grants permission to get a Challenge for a Connector | Read | Challenge\* | `aws:ResourceTag/${TagKey}` |
| `pca-connector-scep:GetChallengePassword` | Grants permission to get a Challenge password for a Connector | Read | Challenge\* | `aws:ResourceTag/${TagKey}` |
| `pca-connector-scep:GetConnector` | Grants permission to get a SCEP Connector in your account | Read | Connector\* | `aws:ResourceTag/${TagKey}` |
| `pca-connector-scep:ListChallengeMetadata` | Grants permission to list Challenges for a Connector | List | not listed | not listed |
| `pca-connector-scep:ListConnectors` | Grants permission to list the SCEP Connectors in your account | List | not listed | not listed |
| `pca-connector-scep:ListTagsForResource` | Grants permission to list the tags for a pca-connector-scep resource in your account | Read | not listed | not listed |
| `pca-connector-scep:TagResource` | Grants permission to tag a pca-connector-scep resource in your account | Tagging, Write | Challenge, Connector | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `pca-connector-scep:UntagResource` | Grants permission to untag a pca-connector-scep resource in your account | Tagging, Write | Challenge, Connector | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `Challenge` | `arn:${Partition}:pca-connector-scep:${Region}:${Account}:connector/${ConnectorId}/challenge/${ChallengeId}` | `aws:ResourceTag/${TagKey}` |
| `Connector` | `arn:${Partition}:pca-connector-scep:${Region}:${Account}:connector/${ConnectorId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateChallenge` | not listed | `pca-connector-scep:CreateChallenge`, `pca-connector-scep:TagResource` |
| `CreateConnector` | not listed | `pca-connector-scep:CreateConnector`, `pca-connector-scep:TagResource` |
| `DeleteChallenge` | not listed | `pca-connector-scep:DeleteChallenge` |
| `DeleteConnector` | not listed | `pca-connector-scep:DeleteConnector` |
| `GetChallengeMetadata` | not listed | `pca-connector-scep:GetChallengeMetadata` |
| `GetChallengePassword` | not listed | `pca-connector-scep:GetChallengePassword` |
| `GetConnector` | not listed | `pca-connector-scep:GetConnector` |
| `ListChallengeMetadata` | not listed | `pca-connector-scep:ListChallengeMetadata` |
| `ListConnectors` | not listed | `pca-connector-scep:ListConnectors` |
| `ListTagsForResource` | not listed | `pca-connector-scep:ListTagsForResource` |
| `TagResource` | not listed | `pca-connector-scep:TagResource` |
| `UntagResource` | not listed | `pca-connector-scep:UntagResource` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_pca-connector-scep.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/privateca/latest/userguide/connector-for-scep-setting-up.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/privateca/latest/userguide/connector-for-scep-setting-up.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Caution about the policy example above (https://docs.aws.amazon.com/privateca/latest/userguide/connector-for-scep-setting-up.html): it allows `pca-connector-scep:*` on `*`, that is, every action of the service on every resource. List only the actions you need and, for actions that support resource types (see the actions table), narrow `Resource`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
