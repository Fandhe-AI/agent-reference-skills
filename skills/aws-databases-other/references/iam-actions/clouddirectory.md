---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_clouddirectory.html
---

# Amazon Cloud Directory IAM actions, resources and condition keys (`clouddirectory`)

## Signature / Usage

Use `clouddirectory:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `clouddirectory` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/clouddirectory/latest/developerguide/getting_started_using_vpc_endpoints.html (lines 49-61 of its Markdown twin https://docs.aws.amazon.com/clouddirectory/latest/developerguide/getting_started_using_vpc_endpoints.md, retrieved 2026-12-24, verbatim: a VPC endpoint policy example, not an identity-based policy, from the service's own documentation):

```json
{
  "Statement": [
    {
      "Sid": "ReadOnly",
      "Principal": "*",
      "Action": [
        "clouddirectory:ListDirectories"
      ],
      "Effect": "Allow",
      "Resource": "*"
    }
  ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `clouddirectory:AddFacetToObject` | Grants permission to add a new Facet to an object | Write | directory\* | not listed |
| `clouddirectory:ApplySchema` | Grants permission to copy input published schema into Directory with same name and version as that of published schema | Write | directory\*, publishedSchema\* | not listed |
| `clouddirectory:AttachObject` | Grants permission to attach an existing object to another existing object | Write | directory\* | not listed |
| `clouddirectory:AttachPolicy` | Grants permission to attach a policy object to any other object | Write | directory\* | not listed |
| `clouddirectory:AttachToIndex` | Grants permission to attach the specified object to the specified index | Write | directory\* | not listed |
| `clouddirectory:AttachTypedLink` | Grants permission to attach a typed link b/w a source & target object reference | Write | directory\* | not listed |
| `clouddirectory:BatchRead` | Grants permission to perform all the read operations in a batch. Each individual operation inside BatchRead needs to be granted permissions explicitly | Read | directory\* | not listed |
| `clouddirectory:BatchWrite` | Grants permission to perform all the write operations in a batch. Each individual operation inside BatchWrite needs to be granted permissions explicitly | Write | directory\* | not listed |
| `clouddirectory:CreateDirectory` | Grants permission to create a Directory by copying the published schema into the directory | Write | publishedSchema\* | not listed |
| `clouddirectory:CreateFacet` | Grants permission to create a new Facet in a schema | Write | appliedSchema\*, developmentSchema\* | not listed |
| `clouddirectory:CreateIndex` | Grants permission to create an index object | Write | directory\* | not listed |
| `clouddirectory:CreateObject` | Grants permission to create an object in a Directory | Write | directory\* | not listed |
| `clouddirectory:CreateSchema` | Grants permission to create a new schema in a development state | Write | not listed | not listed |
| `clouddirectory:CreateTypedLinkFacet` | Grants permission to create a new Typed Link facet in a schema | Write | appliedSchema\*, developmentSchema\* | not listed |
| `clouddirectory:DeleteDirectory` | Grants permission to delete a directory. Only disabled directories can be deleted | Write | directory\* | not listed |
| `clouddirectory:DeleteFacet` | Grants permission to delete a given Facet. All attributes and Rules associated with the facet will be deleted | Write | developmentSchema\* | not listed |
| `clouddirectory:DeleteObject` | Grants permission to delete an object and its associated attributes | Write | directory\* | not listed |
| `clouddirectory:DeleteSchema` | Grants permission to delete a given schema | Write | developmentSchema\*, publishedSchema\* | not listed |
| `clouddirectory:DeleteTypedLinkFacet` | Grants permission to delete a given TypedLink Facet. All attributes and Rules associated with the facet will be deleted | Write | developmentSchema\* | not listed |
| `clouddirectory:DetachFromIndex` | Grants permission to detach the specified object from the specified index | Write | directory\* | not listed |
| `clouddirectory:DetachObject` | Grants permission to detach a given object from the parent object | Write | directory\* | not listed |
| `clouddirectory:DetachPolicy` | Grants permission to detach a policy from an object | Write | directory\* | not listed |
| `clouddirectory:DetachTypedLink` | Grants permission to detach a given typed link b/w given source and target object reference | Write | directory\* | not listed |
| `clouddirectory:DisableDirectory` | Grants permission to disable the specified directory | Write | directory\* | not listed |
| `clouddirectory:EnableDirectory` | Grants permission to enable the specified directory | Write | directory\* | not listed |
| `clouddirectory:GetAppliedSchemaVersion` | Grants permission to return current applied schema version ARN, including the minor version in use | Read | appliedSchema\* | not listed |
| `clouddirectory:GetDirectory` | Grants permission to retrieve metadata about a directory | Read | directory\* | not listed |
| `clouddirectory:GetFacet` | Grants permission to get details of the Facet, such as Facet Name, Attributes, Rules, or ObjectType | Read | appliedSchema\*, developmentSchema\*, publishedSchema\* | not listed |
| `clouddirectory:GetLinkAttributes` | Grants permission to retrieve attributes that are associated with a typed link | Read | directory\* | not listed |
| `clouddirectory:GetObjectAttributes` | Grants permission to retrieve attributes within a facet that are associated with an object | Read | directory\* | not listed |
| `clouddirectory:GetObjectInformation` | Grants permission to retrieve metadata about an object | Read | directory\* | not listed |
| `clouddirectory:GetSchemaAsJson` | Grants permission to retrieve a JSON representation of the schema | Read | appliedSchema\*, developmentSchema\*, publishedSchema\* | not listed |
| `clouddirectory:GetTypedLinkFacetInformation` | Grants permission to return identity attributes order information associated with a given typed link facet | Read | appliedSchema\*, developmentSchema\*, publishedSchema\* | not listed |
| `clouddirectory:ListAppliedSchemaArns` | Grants permission to list schemas applied to a directory | List | directory\* | not listed |
| `clouddirectory:ListAttachedIndices` | Grants permission to list indices attached to an object | Read | directory\* | not listed |
| `clouddirectory:ListDevelopmentSchemaArns` | Grants permission to retrieve the ARNs of schemas in the development state | List | not listed | not listed |
| `clouddirectory:ListDirectories` | Grants permission to list directories created within an account | List | not listed | not listed |
| `clouddirectory:ListFacetAttributes` | Grants permission to retrieve attributes attached to the facet | Read | appliedSchema\*, developmentSchema\*, publishedSchema\* | not listed |
| `clouddirectory:ListFacetNames` | Grants permission to retrieve the names of facets that exist in a schema | Read | appliedSchema\*, developmentSchema\*, publishedSchema\* | not listed |
| `clouddirectory:ListIncomingTypedLinks` | Grants permission to return a paginated list of all incoming TypedLinks for a given object | Read | directory\* | not listed |
| `clouddirectory:ListIndex` | Grants permission to list objects attached to the specified index | Read | directory\* | not listed |
| `clouddirectory:ListManagedSchemaArns` | Grants permission to list the major version families of each managed schema. If a major version ARN is provided as SchemaArn, the minor version revisions in that family are listed instead | List | not listed | not listed |
| `clouddirectory:ListObjectAttributes` | Grants permission to list all attributes associated with an object | Read | directory\* | not listed |
| `clouddirectory:ListObjectChildren` | Grants permission to return a paginated list of child objects associated with a given object | Read | directory\* | not listed |
| `clouddirectory:ListObjectParentPaths` | Grants permission to retrieve all available parent paths for any object type such as node, leaf node, policy node, and index node objects | Read | directory\* | not listed |
| `clouddirectory:ListObjectParents` | Grants permission to list parent objects associated with a given object in pagination fashion | Read | directory\* | not listed |
| `clouddirectory:ListObjectPolicies` | Grants permission to return policies attached to an object in pagination fashion | Read | directory\* | not listed |
| `clouddirectory:ListOutgoingTypedLinks` | Grants permission to return a paginated list of all outgoing TypedLinks for a given object | Read | directory\* | not listed |
| `clouddirectory:ListPolicyAttachments` | Grants permission to return all of the ObjectIdentifiers to which a given policy is attached | Read | directory\* | not listed |
| `clouddirectory:ListPublishedSchemaArns` | Grants permission to retrieve published schema ARNs | List | not listed | not listed |
| `clouddirectory:ListTagsForResource` | Grants permission to return tags for a resource | Read | directory\* | not listed |
| `clouddirectory:ListTypedLinkFacetAttributes` | Grants permission to return a paginated list of attributes associated with typed link facet | Read | appliedSchema\*, developmentSchema\*, publishedSchema\* | not listed |
| `clouddirectory:ListTypedLinkFacetNames` | Grants permission to return a paginated list of typed link facet names that exist in a schema | Read | appliedSchema\*, developmentSchema\*, publishedSchema\* | not listed |
| `clouddirectory:LookupPolicy` | Grants permission to list all policies from the root of the Directory to the object specified | Read | directory\* | not listed |
| `clouddirectory:PublishSchema` | Grants permission to publish a development schema with a version | Write | developmentSchema\* | not listed |
| `clouddirectory:PutSchemaFromJson` | Grants permission to update a schema using JSON upload. Only available for development schemas | Write | not listed | not listed |
| `clouddirectory:RemoveFacetFromObject` | Grants permission to remove the specified facet from the specified object | Write | directory\* | not listed |
| `clouddirectory:TagResource` | Grants permission to add tags to a resource | Tagging, Write | directory\* | not listed |
| `clouddirectory:UntagResource` | Grants permission to remove tags from a resource | Tagging, Write | directory\* | not listed |
| `clouddirectory:UpdateFacet` | Grants permission to add/update/delete existing Attributes, Rules, or ObjectType of a Facet | Write | appliedSchema\*, developmentSchema\* | not listed |
| `clouddirectory:UpdateLinkAttributes` | Grants permission to update a given typed link's attributes. Attributes to be updated must not contribute to the typed link's identity, as defined by its IdentityAttributeOrder | Write | directory\* | not listed |
| `clouddirectory:UpdateObjectAttributes` | Grants permission to update a given object's attributes | Write | directory\* | not listed |
| `clouddirectory:UpdateSchema` | Grants permission to update the schema name with a new name | Write | developmentSchema\* | not listed |
| `clouddirectory:UpdateTypedLinkFacet` | Grants permission to add/update/delete existing Attributes, Rules, identity attribute order of a TypedLink Facet | Write | developmentSchema\* | not listed |
| `clouddirectory:UpgradeAppliedSchema` | Grants permission to upgrade a single directory in-place using the PublishedSchemaArn with schema updates found in MinorVersion. Backwards-compatible minor version upgrades are instantaneously available for readers on all objects in the directory | Write | directory\*, publishedSchema\* | not listed |
| `clouddirectory:UpgradePublishedSchema` | Grants permission to upgrade a published schema under a new minor version revision using the current contents of DevelopmentSchemaArn | Write | developmentSchema\*, publishedSchema\* | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `appliedSchema` | `arn:${Partition}:clouddirectory:${Region}:${Account}:directory/${DirectoryId}/schema/${SchemaName}/${Version}` | not listed |
| `developmentSchema` | `arn:${Partition}:clouddirectory:${Region}:${Account}:schema/development/${SchemaName}` | not listed |
| `directory` | `arn:${Partition}:clouddirectory:${Region}:${Account}:directory/${DirectoryId}` | not listed |
| `publishedSchema` | `arn:${Partition}:clouddirectory:${Region}:${Account}:schema/published/${SchemaName}/${Version}` | not listed |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AddFacetToObject` | not listed | `clouddirectory:AddFacetToObject` |
| `ApplySchema` | not listed | `clouddirectory:ApplySchema` |
| `AttachObject` | not listed | `clouddirectory:AttachObject` |
| `AttachPolicy` | not listed | `clouddirectory:AttachPolicy` |
| `AttachToIndex` | not listed | `clouddirectory:AttachToIndex` |
| `AttachTypedLink` | not listed | `clouddirectory:AttachTypedLink` |
| `BatchRead` | not listed | `clouddirectory:BatchRead`, `clouddirectory:GetLinkAttributes`, `clouddirectory:GetObjectAttributes`, `clouddirectory:GetObjectInformation`, `clouddirectory:ListAttachedIndices`, `clouddirectory:ListIncomingTypedLinks`, `clouddirectory:ListIndex`, `clouddirectory:ListObjectAttributes`, `clouddirectory:ListObjectChildren`, `clouddirectory:ListObjectParentPaths`, `clouddirectory:ListObjectParents`, `clouddirectory:ListObjectPolicies`, `clouddirectory:ListOutgoingTypedLinks`, `clouddirectory:ListPolicyAttachments`, `clouddirectory:LookupPolicy` |
| `BatchWrite` | not listed | `clouddirectory:AddFacetToObject`, `clouddirectory:AttachObject`, `clouddirectory:AttachPolicy`, `clouddirectory:AttachToIndex`, `clouddirectory:AttachTypedLink`, `clouddirectory:BatchWrite`, `clouddirectory:CreateIndex`, `clouddirectory:CreateObject`, `clouddirectory:DeleteObject`, `clouddirectory:DetachFromIndex`, `clouddirectory:DetachObject`, `clouddirectory:DetachTypedLink`, `clouddirectory:RemoveFacetFromObject`, `clouddirectory:UpdateLinkAttributes`, `clouddirectory:UpdateObjectAttributes` |
| `CreateDirectory` | not listed | `clouddirectory:CreateDirectory` |
| `CreateFacet` | not listed | `clouddirectory:CreateFacet` |
| `CreateIndex` | not listed | `clouddirectory:AttachObject`, `clouddirectory:CreateIndex` |
| `CreateObject` | not listed | `clouddirectory:AttachObject`, `clouddirectory:CreateObject` |
| `CreateSchema` | not listed | `clouddirectory:CreateSchema` |
| `CreateTypedLinkFacet` | not listed | `clouddirectory:CreateTypedLinkFacet` |
| `DeleteDirectory` | not listed | `clouddirectory:DeleteDirectory` |
| `DeleteFacet` | not listed | `clouddirectory:DeleteFacet` |
| `DeleteObject` | not listed | `clouddirectory:DeleteObject` |
| `DeleteSchema` | not listed | `clouddirectory:DeleteSchema` |
| `DeleteTypedLinkFacet` | not listed | `clouddirectory:DeleteTypedLinkFacet` |
| `DetachFromIndex` | not listed | `clouddirectory:DetachFromIndex` |
| `DetachObject` | not listed | `clouddirectory:DetachObject` |
| `DetachPolicy` | not listed | `clouddirectory:DetachPolicy` |
| `DetachTypedLink` | not listed | `clouddirectory:DetachTypedLink` |
| `DisableDirectory` | not listed | `clouddirectory:DisableDirectory` |
| `EnableDirectory` | not listed | `clouddirectory:EnableDirectory` |
| `GetAppliedSchemaVersion` | not listed | `clouddirectory:GetAppliedSchemaVersion` |
| `GetDirectory` | not listed | `clouddirectory:GetDirectory` |
| `GetFacet` | not listed | `clouddirectory:GetFacet` |
| `GetLinkAttributes` | not listed | `clouddirectory:GetLinkAttributes` |
| `GetObjectAttributes` | not listed | `clouddirectory:GetObjectAttributes` |
| `GetObjectInformation` | not listed | `clouddirectory:GetObjectInformation` |
| `GetSchemaAsJson` | not listed | `clouddirectory:GetSchemaAsJson` |
| `GetTypedLinkFacetInformation` | not listed | `clouddirectory:GetTypedLinkFacetInformation` |
| `ListAppliedSchemaArns` | not listed | `clouddirectory:ListAppliedSchemaArns` |
| `ListAttachedIndices` | not listed | `clouddirectory:ListAttachedIndices` |
| `ListDevelopmentSchemaArns` | not listed | `clouddirectory:ListDevelopmentSchemaArns` |
| `ListDirectories` | not listed | `clouddirectory:ListDirectories` |
| `ListFacetAttributes` | not listed | `clouddirectory:ListFacetAttributes` |
| `ListFacetNames` | not listed | `clouddirectory:ListFacetNames` |
| `ListIncomingTypedLinks` | not listed | `clouddirectory:ListIncomingTypedLinks` |
| `ListIndex` | not listed | `clouddirectory:ListIndex` |
| `ListManagedSchemaArns` | not listed | `clouddirectory:ListManagedSchemaArns` |
| `ListObjectAttributes` | not listed | `clouddirectory:ListObjectAttributes` |
| `ListObjectChildren` | not listed | `clouddirectory:ListObjectChildren` |
| `ListObjectParentPaths` | not listed | `clouddirectory:ListObjectParentPaths` |
| `ListObjectParents` | not listed | `clouddirectory:ListObjectParents` |
| `ListObjectPolicies` | not listed | `clouddirectory:ListObjectPolicies` |
| `ListOutgoingTypedLinks` | not listed | `clouddirectory:ListOutgoingTypedLinks` |
| `ListPolicyAttachments` | not listed | `clouddirectory:ListPolicyAttachments` |
| `ListPublishedSchemaArns` | not listed | `clouddirectory:ListPublishedSchemaArns` |
| `ListTagsForResource` | not listed | `clouddirectory:ListTagsForResource` |
| `ListTypedLinkFacetAttributes` | not listed | `clouddirectory:ListTypedLinkFacetAttributes` |
| `ListTypedLinkFacetNames` | not listed | `clouddirectory:ListTypedLinkFacetNames` |
| `LookupPolicy` | not listed | `clouddirectory:LookupPolicy` |
| `PublishSchema` | not listed | `clouddirectory:PublishSchema` |
| `PutSchemaFromJson` | not listed | `clouddirectory:PutSchemaFromJson` |
| `RemoveFacetFromObject` | not listed | `clouddirectory:RemoveFacetFromObject` |
| `TagResource` | not listed | `clouddirectory:TagResource` |
| `UntagResource` | not listed | `clouddirectory:UntagResource` |
| `UpdateFacet` | not listed | `clouddirectory:UpdateFacet` |
| `UpdateLinkAttributes` | not listed | `clouddirectory:UpdateLinkAttributes` |
| `UpdateObjectAttributes` | not listed | `clouddirectory:UpdateObjectAttributes` |
| `UpdateSchema` | not listed | `clouddirectory:UpdateSchema` |
| `UpdateTypedLinkFacet` | not listed | `clouddirectory:UpdateTypedLinkFacet` |
| `UpgradeAppliedSchema` | not listed | `clouddirectory:UpgradeAppliedSchema` |
| `UpgradePublishedSchema` | not listed | `clouddirectory:UpgradePublishedSchema` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_clouddirectory.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/clouddirectory/latest/developerguide/getting_started_using_vpc_endpoints.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/clouddirectory/latest/developerguide/getting_started_using_vpc_endpoints.md). The policy example in Signature / Usage (a VPC endpoint policy example, not an identity-based policy) is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
