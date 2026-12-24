---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_agent-registry.html
---

# AWS Agent Registry IAM actions, resources and condition keys (`agent-registry`)

## Signature / Usage

Use `agent-registry:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `agent-registry` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/registry-record-visibility-examples.html (lines 466-486 of its Markdown twin https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/registry-record-visibility-examples.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "agent-registry:SearchDiscoverableRegistryRecords",
        "agent-registry:ListDiscoverableRegistryRecords",
        "agent-registry:InvokeRegistryMcp"
      ],
      "Resource": "arn:aws:agent-registry:us-east-1:111122223333:registry/<registryId>",
      "Condition": {"StringEquals": {"aws:ResourceTag/team": "${aws:PrincipalTag/team}"}}
    },
    {
      "Effect": "Allow",
      "Action": "agent-registry:GetDiscoverableRegistryRecord",
      "Resource": "arn:aws:agent-registry:us-east-1:111122223333:registry/<registryId>/record/*",
      "Condition": {"StringEquals": {"aws:ResourceTag/team": "${aws:PrincipalTag/team}"}}
    }
  ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `agent-registry:AssociatePublisher` | Grants permission to associate a registry record with a publisher | Write | publisher\*, registry-record\* | `aws:ResourceTag/${TagKey}` |
| `agent-registry:CompleteRegistryRecordTokenAuth` | Grants permission to complete a user-delegated OAuth authorization that records in a registry are waiting on | Write | registry\* | `aws:ResourceTag/${TagKey}` |
| `agent-registry:CreatePublisher` | Grants permission to create a publisher | Write | publisher\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `agent-registry:CreateRegistry` | Grants permission to create a new registry | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `agent-registry:CreateRegistryRecord` | Grants permission to create a new registry record | Write | registry\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `agent-registry:DeletePublisher` | Grants permission to delete a publisher | Write | publisher\* | `aws:ResourceTag/${TagKey}` |
| `agent-registry:DeleteRegistry` | Grants permission to delete an existing registry | Write | registry\* | `aws:ResourceTag/${TagKey}` |
| `agent-registry:DeleteRegistryRecord` | Grants permission to delete an existing registry record | Write | registry-record\* | `aws:ResourceTag/${TagKey}` |
| `agent-registry:DisassociatePublisher` | Grants permission to remove a registry record's publisher association | Write | registry-record\* | `aws:ResourceTag/${TagKey}` |
| `agent-registry:GetDiscoverableRegistryRecord` | Grants permission to retrieve an individual approved registry record. This is a permission-only action used for fine-grained access control with BatchGetDiscoverableRegistryRecord | Read | registry-record\* | `aws:ResourceTag/${TagKey}` |
| `agent-registry:GetPublisher` | Grants permission to retrieve a publisher | Read | publisher\* | `aws:ResourceTag/${TagKey}` |
| `agent-registry:GetRegistry` | Grants permission to retrieve an existing registry | Read | registry\* | `aws:ResourceTag/${TagKey}` |
| `agent-registry:GetRegistryRecord` | Grants permission to retrieve an existing registry record | Read | registry-record\* | `aws:ResourceTag/${TagKey}` |
| `agent-registry:InvokeRegistryMcp` | Grants permission to invoke an MCP operation against an existing registry | Read | registry\* | `aws:ResourceTag/${TagKey}` |
| `agent-registry:ListDiscoverableRegistryRecords` | Grants permission to list approved registry records in a registry | List | registry\* | `aws:ResourceTag/${TagKey}` |
| `agent-registry:ListPublisherAssociations` | Grants permission to list the caller's publisher associations | List | publisher\* | `aws:ResourceTag/${TagKey}` |
| `agent-registry:ListPublishers` | Grants permission to list the caller's publishers | List | not listed | not listed |
| `agent-registry:ListRegistries` | Grants permission to list existing registries | List | not listed | not listed |
| `agent-registry:ListRegistryRecords` | Grants permission to list existing registry records in a registry | List | registry\* | `aws:ResourceTag/${TagKey}` |
| `agent-registry:ListTagsForResource` | Grants permission to list tags for an Agent Registry resource | List | publisher, registry, registry-record | `aws:ResourceTag/${TagKey}` |
| `agent-registry:QuarantineRegisteredWorkload` | Grants permission to quarantine the workload that a registry record describes, denying its invocation until the quarantine is lifted | Write | registry-record\* | `aws:ResourceTag/${TagKey}` |
| `agent-registry:SearchDiscoverableRegistryRecords` | Grants permission to search for registry records | Read | registry\* | `aws:ResourceTag/${TagKey}` |
| `agent-registry:SubmitRegistryRecordForApproval` | Grants permission to submit a registry record for approval | Write | registry-record\* | `aws:ResourceTag/${TagKey}` |
| `agent-registry:TagResource` | Grants permission to tag an Agent Registry resource | Tagging, Write | publisher, registry, registry-record | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `agent-registry:UnquarantineRegisteredWorkload` | Grants permission to lift the quarantine on the workload that a registry record describes, restoring its invocation | Write | registry-record\* | `aws:ResourceTag/${TagKey}` |
| `agent-registry:UntagResource` | Grants permission to untag an Agent Registry resource | Tagging, Write | publisher, registry, registry-record | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `agent-registry:UpdatePublisherAssociationApprovalStatus` | Grants permission to approve or reject a registry record's publisher association | Write | registry-record\* | `aws:ResourceTag/${TagKey}` |
| `agent-registry:UpdateRegistry` | Grants permission to update an existing registry | Write | registry\* | `aws:ResourceTag/${TagKey}` |
| `agent-registry:UpdateRegistryRecord` | Grants permission to update an existing registry record | Write | registry-record\* | `aws:ResourceTag/${TagKey}` |
| `agent-registry:UpdateRegistryRecordStatus` | Grants permission to update the status of a registry record | Write | registry-record\* | `aws:ResourceTag/${TagKey}` |
| `agent-registry:ValidatePublisher` | Grants permission to start domain verification for a publisher | Write | publisher\* | `aws:ResourceTag/${TagKey}` |
| `agent-registry:DeleteResourcePolicy` | Grants permission to delete the resource-based policy from a specified resource | Write | publisher, registry | `aws:ResourceTag/${TagKey}` |
| `agent-registry:GetResourcePolicy` | Grants permission to retrieve the resource-based policy for a specified resource | Read | publisher, registry | `aws:ResourceTag/${TagKey}` |
| `agent-registry:PutRecordVisibilityConfiguration` | Grants permission to set, replace, or remove a registry's record visibility configuration through CreateRegistry or UpdateRegistry | Permissions management, Write | registry\* | `aws:ResourceTag/${TagKey}` |
| `agent-registry:PutResourcePolicy` | Grants permission to set a resource-based policy for a specified resource | Write | publisher, registry | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `publisher` | `arn:${Partition}:agent-registry::${Account}:publisher/${PublisherType}/${PublisherValue}/${PublisherId}` | `aws:ResourceTag/${TagKey}` |
| `registry` | `arn:${Partition}:agent-registry:${Region}:${Account}:registry/${RegistryId}` | `aws:ResourceTag/${TagKey}` |
| `registry-record` | `arn:${Partition}:agent-registry:${Region}:${Account}:registry/${RegistryId}/record/${RecordId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `agent-registry:RecordCreatorAccount` | Filters access by the AWS account ID of the principal that created the registry record | String |
| `agent-registry:RecordSourceAccount` | Filters access by the AWS account ID of the source resource associated with a registry record | String |
| `aws:RequestTag/${TagKey}` | Filters access by creating requests based on the allowed set of values for each of the mandatory tags | String |
| `aws:ResourceTag/${TagKey}` | Filters access by having actions based on the tag value associated with the resource | String |
| `aws:TagKeys` | Filters access by creating requests based on the presence of mandatory tags in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `BatchGetDiscoverableRegistryRecord` | `agent-registry` | `agent-registry:GetDiscoverableRegistryRecord` |
| `ListDiscoverableRegistryRecords` | `agent-registry` | `agent-registry:ListDiscoverableRegistryRecords` |
| `SearchDiscoverableRegistryRecords` | `agent-registry` | `agent-registry:SearchDiscoverableRegistryRecords` |
| `AssociatePublisher` | `agent-registry-control` | `agent-registry:AssociatePublisher` |
| `CreatePublisher` | `agent-registry-control` | `agent-registry:CreatePublisher`, `agent-registry:TagResource` |
| `CreateRegistry` | `agent-registry-control` | `agent-registry:CreateRegistry`, `agent-registry:PutRecordVisibilityConfiguration`, `agent-registry:TagResource` |
| `CreateRegistryRecord` | `agent-registry-control` | `agent-registry:CreateRegistryRecord`, `agent-registry:TagResource`, `iam:PassRole` |
| `DeletePublisher` | `agent-registry-control` | `agent-registry:DeletePublisher` |
| `DeleteRegistry` | `agent-registry-control` | `agent-registry:DeleteRegistry` |
| `DeleteRegistryRecord` | `agent-registry-control` | `agent-registry:DeleteRegistryRecord` |
| `DisassociatePublisher` | `agent-registry-control` | `agent-registry:DisassociatePublisher` |
| `GetPublisher` | `agent-registry-control` | `agent-registry:GetPublisher` |
| `GetRegistry` | `agent-registry-control` | `agent-registry:GetRegistry` |
| `GetRegistryRecord` | `agent-registry-control` | `agent-registry:GetRegistryRecord` |
| `ListPublisherAssociations` | `agent-registry-control` | `agent-registry:ListPublisherAssociations` |
| `ListPublishers` | `agent-registry-control` | `agent-registry:ListPublishers` |
| `ListRegistries` | `agent-registry-control` | `agent-registry:ListRegistries` |
| `ListRegistryRecords` | `agent-registry-control` | `agent-registry:ListRegistryRecords` |
| `ListTagsForResource` | `agent-registry-control` | `agent-registry:ListTagsForResource` |
| `QuarantineRegisteredWorkload` | `agent-registry-control` | `agent-registry:QuarantineRegisteredWorkload` |
| `SubmitRegistryRecordForApproval` | `agent-registry-control` | `agent-registry:SubmitRegistryRecordForApproval` |
| `TagResource` | `agent-registry-control` | `agent-registry:TagResource` |
| `UnquarantineRegisteredWorkload` | `agent-registry-control` | `agent-registry:UnquarantineRegisteredWorkload` |
| `UntagResource` | `agent-registry-control` | `agent-registry:UntagResource` |
| `UpdatePublisherAssociationApprovalStatus` | `agent-registry-control` | `agent-registry:UpdatePublisherAssociationApprovalStatus` |
| `UpdateRegistry` | `agent-registry-control` | `agent-registry:PutRecordVisibilityConfiguration`, `agent-registry:UpdateRegistry` |
| `UpdateRegistryRecord` | `agent-registry-control` | `agent-registry:UpdateRegistryRecord`, `iam:PassRole` |
| `UpdateRegistryRecordStatus` | `agent-registry-control` | `agent-registry:UpdateRegistryRecordStatus` |
| `ValidatePublisher` | `agent-registry-control` | `agent-registry:ValidatePublisher` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_agent-registry.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/registry-record-visibility-examples.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/registry-record-visibility-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
