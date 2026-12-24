---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_b2bi.html
---

# AWS B2B Data Interchange IAM actions, resources and condition keys (`b2bi`)

## Signature / Usage

Use `b2bi:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `b2bi` from the Service Authorization Reference.

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `b2bi:CreateCapability` | Grants permission to create a capability | Write | transformer | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `b2bi:CreatePartnership` | Grants permission to create a partnership | Write | capability\*, profile\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `b2bi:CreateProfile` | Grants permission to create a profile | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `b2bi:CreateStarterMappingTemplate` | Grants permission to generate a starter JSONATA/XSLT template | Write | transformer\* | `aws:ResourceTag/${TagKey}` |
| `b2bi:CreateTransformer` | Grants permission to create a transformer | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `b2bi:DeleteCapability` | Grants permission to delete a capability | Write | capability\* | `aws:ResourceTag/${TagKey}` |
| `b2bi:DeletePartnership` | Grants permission to delete an partnership | Write | partnership\* | `aws:ResourceTag/${TagKey}` |
| `b2bi:DeleteProfile` | Grants permission to delete a profile | Write | profile\* | `aws:ResourceTag/${TagKey}` |
| `b2bi:DeleteTransformer` | Grants permission to delete a transformer | Write | transformer\* | `aws:ResourceTag/${TagKey}` |
| `b2bi:GenerateMapping` | Grants permission to generate a starter JSONATA/XSLT mapping template from Amazon Bedrock | Write | transformer\* | `aws:ResourceTag/${TagKey}` |
| `b2bi:GetCapability` | Grants permission to get a capability | Read | capability\* | `aws:ResourceTag/${TagKey}` |
| `b2bi:GetPartnership` | Grants permission to get a partnership | Read | partnership\* | `aws:ResourceTag/${TagKey}` |
| `b2bi:GetProfile` | Grants permission to get a profile | Read | profile\* | `aws:ResourceTag/${TagKey}` |
| `b2bi:GetTransformer` | Grants permission to get a transformer | Read | transformer\* | `aws:ResourceTag/${TagKey}` |
| `b2bi:GetTransformerJob` | Grants permission to get a transformer job | Read | transformer\* | `aws:ResourceTag/${TagKey}` |
| `b2bi:ListCapabilities` | Grants permission to list all capabilities | List | not listed | not listed |
| `b2bi:ListPartnerships` | Grants permission to list all partnerships | List | not listed | not listed |
| `b2bi:ListProfiles` | Grants permission to list all profiles | List | not listed | not listed |
| `b2bi:ListTagsForResource` | Grants permission to list tags for a B2Bi resource | Read | capability, partnership, profile, transformer | `aws:ResourceTag/${TagKey}` |
| `b2bi:ListTransformers` | Grants permission to list all transformers | List | not listed | not listed |
| `b2bi:StartTransformerJob` | Grants permission to transformer a document | Write | transformer\* | `aws:ResourceTag/${TagKey}` |
| `b2bi:TagResource` | Grants permission to tag a B2Bi resource | Tagging, Write | capability, partnership, profile, transformer | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `b2bi:TestConversion` | Grants permission to convert a JSON/XML to an edi document | Write | transformer\* | `aws:ResourceTag/${TagKey}` |
| `b2bi:TestMapping` | Grants permission to map a sample file | Write | transformer\* | `aws:ResourceTag/${TagKey}` |
| `b2bi:TestParsing` | Grants permission to parse an edi document | Write | transformer\* | `aws:ResourceTag/${TagKey}` |
| `b2bi:UntagResource` | Grants permission to untag a B2Bi resource | Tagging, Write | capability, partnership, profile, transformer | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `b2bi:UpdateCapability` | Grants permission to update a capability | Write | capability\*, transformer | `aws:ResourceTag/${TagKey}` |
| `b2bi:UpdatePartnership` | Grants permission to update a partnership | Write | capability, partnership\* | `aws:ResourceTag/${TagKey}` |
| `b2bi:UpdateProfile` | Grants permission to update a profile | Write | profile\* | `aws:ResourceTag/${TagKey}` |
| `b2bi:UpdateTransformer` | Grants permission to update a transformer | Write | transformer\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `capability` | `arn:${Partition}:b2bi:${Region}:${Account}:capability/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `partnership` | `arn:${Partition}:b2bi:${Region}:${Account}:partnership/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `profile` | `arn:${Partition}:b2bi:${Region}:${Account}:profile/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `transformer` | `arn:${Partition}:b2bi:${Region}:${Account}:transformer/${ResourceId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateCapability` | not listed | `b2bi:CreateCapability`, `b2bi:TagResource` |
| `CreatePartnership` | not listed | `b2bi:CreatePartnership`, `b2bi:TagResource` |
| `CreateProfile` | not listed | `b2bi:CreateProfile`, `b2bi:TagResource` |
| `CreateStarterMappingTemplate` | not listed | `b2bi:CreateStarterMappingTemplate` |
| `CreateTransformer` | not listed | `b2bi:CreateTransformer`, `b2bi:TagResource` |
| `DeleteCapability` | not listed | `b2bi:DeleteCapability` |
| `DeletePartnership` | not listed | `b2bi:DeletePartnership` |
| `DeleteProfile` | not listed | `b2bi:DeleteProfile` |
| `DeleteTransformer` | not listed | `b2bi:DeleteTransformer` |
| `GenerateMapping` | not listed | `b2bi:GenerateMapping` |
| `GetCapability` | not listed | `b2bi:GetCapability` |
| `GetPartnership` | not listed | `b2bi:GetPartnership` |
| `GetProfile` | not listed | `b2bi:GetProfile` |
| `GetTransformer` | not listed | `b2bi:GetTransformer` |
| `GetTransformerJob` | not listed | `b2bi:GetTransformerJob` |
| `ListCapabilities` | not listed | `b2bi:ListCapabilities` |
| `ListPartnerships` | not listed | `b2bi:ListPartnerships` |
| `ListProfiles` | not listed | `b2bi:ListProfiles` |
| `ListTagsForResource` | not listed | `b2bi:ListTagsForResource` |
| `ListTransformers` | not listed | `b2bi:ListTransformers` |
| `StartTransformerJob` | not listed | `b2bi:StartTransformerJob` |
| `TagResource` | not listed | `b2bi:TagResource` |
| `TestConversion` | not listed | `b2bi:TestConversion` |
| `TestMapping` | not listed | `b2bi:TestMapping` |
| `TestParsing` | not listed | `b2bi:TestParsing` |
| `UntagResource` | not listed | `b2bi:UntagResource` |
| `UpdateCapability` | not listed | `b2bi:UpdateCapability` |
| `UpdatePartnership` | not listed | `b2bi:UpdatePartnership` |
| `UpdateProfile` | not listed | `b2bi:UpdateProfile` |
| `UpdateTransformer` | not listed | `b2bi:UpdateTransformer` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_b2bi.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: no page of the AWS B2B Data Interchange User Guide and the AWS B2B Data Interchange API Reference (all pages searched, retrieved 2026-12-24), and none of the 655 searched pages of the IAM User Guide (retrieved 2026-12-01), contains a JSON policy example whose `Action` or `NotAction` names `b2bi:`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
