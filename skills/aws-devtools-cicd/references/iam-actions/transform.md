---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_transform.html
---

# AWS Transform IAM actions, resources and condition keys (`transform`)

## Signature / Usage

Use `transform:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `transform` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/transform/latest/userguide/security_iam_id-based-policy-examples.html (lines 330-340 of its Markdown twin https://docs.aws.amazon.com/transform/latest/userguide/security_iam_id-based-policy-examples.md, retrieved 2026-12-01, verbatim except for the placeholder braces removed as noted below: a policy example from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 3 placeholder values in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "AllowTransformAccess",
      "Effect": "Allow",
      "Action": "transform:AccessTransformProfile",
      "Resource": "arn:aws:transform:region:account-id:profile/profile-id"
    }
  ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `transform:AccessTransformProfile` | Grants permission to invoke AccessTransformProfile on AWS Transform | Write | profile\* | not listed |
| `transform:AssociateConnectorResource` | Grants permission to invoke AssociateConnectorResource on AWS Transform | Write | connector\* | `aws:ResourceTag/${TagKey}` |
| `transform:CreateProfile` | Grants permission to invoke CreateProfile on AWS Transform | Write | profile\* | not listed |
| `transform:DeleteAgentRuntimeConfiguration` | Grants permission to invoke DeleteAgentRuntimeConfiguration on AWS Transform | Write | not listed | not listed |
| `transform:DeleteConnector` | Grants permission to invoke DeleteConnector on AWS Transform | Write | connector\* | `aws:ResourceTag/${TagKey}` |
| `transform:DeleteProfile` | Grants permission to invoke DeleteProfile on AWS Transform | Write | profile\* | not listed |
| `transform:GetAccountSettings` | Grants permission to invoke GetAccountSettings on AWS Transform | Read | not listed | not listed |
| `transform:GetAgent` | Grants permission to invoke GetAgent on AWS Transform | Read | not listed | not listed |
| `transform:GetAgentRuntimeConfiguration` | Grants permission to invoke GetAgentRuntimeConfiguration on AWS Transform | Read | not listed | not listed |
| `transform:GetConnector` | Grants permission to invoke GetConnector on AWS Transform | Read | connector\* | `aws:ResourceTag/${TagKey}` |
| `transform:GetPartner` | Grants permission to invoke GetPartner on AWS Transform | Read | not listed | not listed |
| `transform:GetPartnerByAccountId` | Grants permission to invoke GetPartnerByAccountId on AWS Transform | Read | not listed | not listed |
| `transform:GetPartnerByArn` | Grants permission to invoke GetPartnerByArn on AWS Transform | Read | not listed | not listed |
| `transform:GetWebAppUrl` | Grants permission to invoke GetWebAppUrl on AWS Transform | Read | not listed | not listed |
| `transform:ListAgents` | Grants permission to invoke ListAgents on AWS Transform | Read | not listed | not listed |
| `transform:ListConnectors` | Grants permission to invoke ListConnectors on AWS Transform | List | not listed | `aws:ResourceTag/${TagKey}` |
| `transform:ListProfiles` | Grants permission to invoke ListProfiles on AWS Transform | List | not listed | not listed |
| `transform:ListTagsForResource` | Grants permission to invoke ListTagsForResource on AWS Transform | Read | connector\* | `aws:ResourceTag/${TagKey}` |
| `transform:PutAgentRuntimeConfiguration` | Grants permission to invoke PutAgentRuntimeConfiguration on AWS Transform | Write | not listed | not listed |
| `transform:PutPartner` | Grants permission to invoke PutPartner on AWS Transform | Write | not listed | not listed |
| `transform:RejectConnector` | Grants permission to invoke RejectConnector on AWS Transform | Write | connector\* | `aws:ResourceTag/${TagKey}` |
| `transform:RemovePartner` | Grants permission to invoke RemovePartner on AWS Transform | Write | not listed | not listed |
| `transform:TagResource` | Grants permission to invoke TagResource on AWS Transform | Tagging, Write | connector\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `transform:UntagResource` | Grants permission to invoke UntagResource on AWS Transform | Tagging, Write | connector\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `transform:UpdateAccountSettings` | Grants permission to invoke UpdateAccountSettings on AWS Transform | Write | not listed | not listed |
| `transform:UpdateAgentAccess` | Grants permission to invoke UpdateAgentAccess on AWS Transform | Write | not listed | not listed |
| `transform:UpdateProfile` | Grants permission to invoke UpdateProfile on AWS Transform | Write | profile\* | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `connector` | `arn:${Partition}:transform:${Region}:${Account}:connector/${WorkspaceId}/${ConnectorId}` | `aws:ResourceTag/${TagKey}` |
| `profile` | `arn:${Partition}:transform:${Region}:${Account}:profile/${Identifier}` | not listed |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_transform.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/transform/latest/userguide/security_iam_id-based-policy-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/transform/latest/userguide/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 330-340 the Markdown twin wraps 3 placeholder values of the policy example in double curly braces (for example `{{region}}`); only the braces were removed, leaving the values unchanged.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
