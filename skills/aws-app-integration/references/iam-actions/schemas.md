---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_schemas.html
---

# Amazon EventBridge Schemas IAM actions, resources and condition keys (`schemas`)

## Signature / Usage

Use `schemas:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `schemas` from the Service Authorization Reference.

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `schemas:CreateDiscoverer` | Grants permission to create an event schema discoverer. Once created, your events will be automatically map into corresponding schema documents | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `schemas:CreateRegistry` | Grants permission to create a new schema registry in your account | Write | registry\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `schemas:CreateSchema` | Grants permission to create a new schema in your account | Write | schema\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `schemas:DeleteDiscoverer` | Grants permission to delete discoverer in your account | Write | discoverer\* | `aws:ResourceTag/${TagKey}` |
| `schemas:DeleteRegistry` | Grants permission to delete an existing registry in your account | Write | registry\* | `aws:ResourceTag/${TagKey}` |
| `schemas:DeleteResourcePolicy` | Grants permission to delete the resource-based policy attached to a given registry | Write | registry\* | `aws:ResourceTag/${TagKey}` |
| `schemas:DeleteSchema` | Grants permission to delete an existing schema in your account | Write | schema\* | `aws:ResourceTag/${TagKey}` |
| `schemas:DeleteSchemaVersion` | Grants permission to delete a specific version of schema in your account | Write | schema\* | `aws:ResourceTag/${TagKey}` |
| `schemas:DescribeCodeBinding` | Grants permission to retrieve metadata for generated code for specific schema in your account | Read | schema\* | `aws:ResourceTag/${TagKey}` |
| `schemas:DescribeDiscoverer` | Grants permission to retrieve discoverer metadata in your account | Read | discoverer\* | `aws:ResourceTag/${TagKey}` |
| `schemas:DescribeRegistry` | Grants permission to describe an existing registry metadata in your account | Read | registry\* | `aws:ResourceTag/${TagKey}` |
| `schemas:DescribeSchema` | Grants permission to retrieve an existing schema in your account | Read | schema\* | `aws:ResourceTag/${TagKey}` |
| `schemas:ExportSchema` | Grants permission to export the AWS registry or discovered schemas in OpenAPI 3 format to JSONSchema format | Read | registry\*, schema\* | `aws:ResourceTag/${TagKey}` |
| `schemas:GetCodeBindingSource` | Grants permission to retrieve metadata for generated code for specific schema in your account | Read | schema\* | `aws:ResourceTag/${TagKey}` |
| `schemas:GetDiscoveredSchema` | Grants permission to retrieve a schema for the provided list of sample events | Read | not listed | not listed |
| `schemas:GetResourcePolicy` | Grants permission to retrieve the resource-based policy attached to a given registry | Read | registry\* | `aws:ResourceTag/${TagKey}` |
| `schemas:ListDiscoverers` | Grants permission to list all discoverers in your account | List | discoverer\* | `aws:ResourceTag/${TagKey}` |
| `schemas:ListRegistries` | Grants permission to list all registries in your account | List | registry\* | `aws:ResourceTag/${TagKey}` |
| `schemas:ListSchemaVersions` | Grants permission to list all versions of a schema | List | schema\* | `aws:ResourceTag/${TagKey}` |
| `schemas:ListSchemas` | Grants permission to list all schemas | List | schema\* | `aws:ResourceTag/${TagKey}` |
| `schemas:ListTagsForResource` | Grants permission to lists tags for a resource | Read | discoverer, registry, schema | `aws:ResourceTag/${TagKey}` |
| `schemas:PutCodeBinding` | Grants permission to generate code for specific schema in your account | Write | schema\* | `aws:ResourceTag/${TagKey}` |
| `schemas:PutResourcePolicy` | Grants permission to attach a resource-based policy to a given registry | Write | registry\* | `aws:ResourceTag/${TagKey}` |
| `schemas:SearchSchemas` | Grants permission to search schemas based on specified keywords in your account | List | schema\* | `aws:ResourceTag/${TagKey}` |
| `schemas:StartDiscoverer` | Grants permission to start the specified discoverer. Once started the discoverer will automatically register schemas for published events to configured source in your account | Write | discoverer\* | `aws:ResourceTag/${TagKey}` |
| `schemas:StopDiscoverer` | Grants permission to stop the specified discoverer. Once stopped the discoverer will no longer register schemas for published events to configured source in your account | Write | discoverer\* | `aws:ResourceTag/${TagKey}` |
| `schemas:TagResource` | Grants permission to tag a resource | Tagging, Write | discoverer, registry, schema | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `schemas:UntagResource` | Grants permission to remove a tag from a resource | Tagging, Write | discoverer, registry, schema | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `schemas:UpdateDiscoverer` | Grants permission to update an existing discoverer in your account | Write | discoverer\* | `aws:ResourceTag/${TagKey}` |
| `schemas:UpdateRegistry` | Grants permission to update an existing registry metadata in your account | Write | registry\* | `aws:ResourceTag/${TagKey}` |
| `schemas:UpdateSchema` | Grants permission to update an existing schema in your account | Write | schema\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `discoverer` | `arn:${Partition}:schemas:${Region}:${Account}:discoverer/${DiscovererId}` | `aws:ResourceTag/${TagKey}` |
| `registry` | `arn:${Partition}:schemas:${Region}:${Account}:registry/${RegistryName}` | `aws:ResourceTag/${TagKey}` |
| `schema` | `arn:${Partition}:schemas:${Region}:${Account}:schema/${RegistryName}/${SchemaName}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by allowed set of values for each of the tags | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tag-value associated with the resource | String |
| `aws:TagKeys` | Filters access by the presence of mandatory tags in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateDiscoverer` | not listed | `schemas:CreateDiscoverer`, `schemas:TagResource` |
| `CreateRegistry` | not listed | `schemas:CreateRegistry`, `schemas:TagResource` |
| `CreateSchema` | not listed | `schemas:CreateSchema`, `schemas:TagResource` |
| `DeleteDiscoverer` | not listed | `schemas:DeleteDiscoverer` |
| `DeleteRegistry` | not listed | `schemas:DeleteRegistry` |
| `DeleteResourcePolicy` | not listed | `schemas:DeleteResourcePolicy` |
| `DeleteSchema` | not listed | `schemas:DeleteSchema` |
| `DeleteSchemaVersion` | not listed | `schemas:DeleteSchemaVersion` |
| `DescribeCodeBinding` | not listed | `schemas:DescribeCodeBinding` |
| `DescribeDiscoverer` | not listed | `schemas:DescribeDiscoverer` |
| `DescribeRegistry` | not listed | `schemas:DescribeRegistry` |
| `DescribeSchema` | not listed | `schemas:DescribeSchema` |
| `ExportSchema` | not listed | `schemas:ExportSchema` |
| `GetCodeBindingSource` | not listed | `schemas:GetCodeBindingSource` |
| `GetDiscoveredSchema` | not listed | `schemas:GetDiscoveredSchema` |
| `GetResourcePolicy` | not listed | `schemas:GetResourcePolicy` |
| `ListDiscoverers` | not listed | `schemas:ListDiscoverers` |
| `ListRegistries` | not listed | `schemas:ListRegistries` |
| `ListSchemaVersions` | not listed | `schemas:ListSchemaVersions` |
| `ListSchemas` | not listed | `schemas:ListSchemas` |
| `ListTagsForResource` | not listed | `schemas:ListTagsForResource` |
| `PutCodeBinding` | not listed | `schemas:PutCodeBinding` |
| `PutResourcePolicy` | not listed | `schemas:PutResourcePolicy` |
| `SearchSchemas` | not listed | `schemas:SearchSchemas` |
| `StartDiscoverer` | not listed | `schemas:StartDiscoverer` |
| `StopDiscoverer` | not listed | `schemas:StopDiscoverer` |
| `TagResource` | not listed | `schemas:TagResource` |
| `UntagResource` | not listed | `schemas:UntagResource` |
| `UpdateDiscoverer` | not listed | `schemas:UpdateDiscoverer` |
| `UpdateRegistry` | not listed | `schemas:UpdateRegistry` |
| `UpdateSchema` | not listed | `schemas:UpdateSchema` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_schemas.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: none of the searched AWS documentation pages (1 page(s) of the service's own guide and 655 pages of the IAM User Guide, Markdown twins retrieved 2026-12-01) contains a JSON policy example whose `Action` or `NotAction` names `schemas:`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
