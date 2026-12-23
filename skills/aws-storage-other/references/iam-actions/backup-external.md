---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_backup-external.html
---

# AWS Backup External IAM actions, resources and condition keys (`backup-external`)

## Signature / Usage

Use `backup-external:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `backup-external` from the Service Authorization Reference.

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `backup-external:AssociateDisk` | Grants permission to associate a disk with a node of an appliance | Write | Appliance\*, ApplianceNode\* | `aws:ResourceTag/${TagKey}` |
| `backup-external:CreateAppliance` | Grants permission to create an appliance, optionally tagging it on create | Write | Appliance\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `backup-external:CreateResourceProvider` | Grants permission to create a resource provider, optionally tagging it on create | Write | Appliance\*, ResourceProvider\*, ResourceTarget | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `backup-external:DeleteAppliance` | Grants permission to delete an appliance | Write | Appliance\* | `aws:ResourceTag/${TagKey}` |
| `backup-external:DeleteNode` | Grants permission to delete a node from an appliance | Write | Appliance\*, ApplianceNode\* | `aws:ResourceTag/${TagKey}` |
| `backup-external:DeleteResourceProvider` | Grants permission to delete a resource provider | Write | ResourceProvider\* | `aws:ResourceTag/${TagKey}` |
| `backup-external:DeleteResourceTarget` | Grants permission to delete a resource target | Write | ResourceTarget\* | `aws:ResourceTag/${TagKey}` |
| `backup-external:GetActivationCredentials` | Grants permission to retrieve activation credentials for an appliance | Read | Appliance\* | `aws:ResourceTag/${TagKey}` |
| `backup-external:GetAgentDownload` | Grants permission to retrieve the agent installer download for an appliance | Read | Appliance\* | `aws:ResourceTag/${TagKey}` |
| `backup-external:GetAgentUpgradeSettings` | Grants permission to retrieve agent auto-upgrade settings for an appliance | Read | Appliance\* | `aws:ResourceTag/${TagKey}` |
| `backup-external:GetAppliance` | Grants permission to retrieve an appliance | Read | Appliance\* | `aws:ResourceTag/${TagKey}` |
| `backup-external:GetApplianceSizingRecommendation` | Grants permission to calculate appliance sizing for a set of workloads | Read | not listed | not listed |
| `backup-external:GetNode` | Grants permission to retrieve a node of an appliance | Read | Appliance\*, ApplianceNode\* | `aws:ResourceTag/${TagKey}` |
| `backup-external:GetResourceProvider` | Grants permission to retrieve a resource provider | Read | ResourceProvider\* | `aws:ResourceTag/${TagKey}` |
| `backup-external:GetResourceTarget` | Grants permission to retrieve a resource target | Read | ResourceTarget\* | `aws:ResourceTag/${TagKey}` |
| `backup-external:ListAppliances` | Grants permission to list the appliances in the account | Read | not listed | not listed |
| `backup-external:ListDisks` | Grants permission to list the disks attached to a node of an appliance | Read | Appliance\*, ApplianceNode\* | `aws:ResourceTag/${TagKey}` |
| `backup-external:ListNodes` | Grants permission to list the nodes belonging to an appliance | Read | Appliance\* | `aws:ResourceTag/${TagKey}` |
| `backup-external:ListResourceProviders` | Grants permission to list the resource providers in the account | Read | not listed | not listed |
| `backup-external:ListResourceTargets` | Grants permission to list the resource targets in the account | Read | not listed | not listed |
| `backup-external:ListTags` | Grants permission to list the tags on a resource | Read | Appliance, ApplianceNode, ResourceProvider, ResourceTarget | `aws:ResourceTag/${TagKey}` |
| `backup-external:PutAgentUpgradeSettings` | Grants permission to configure agent auto-upgrade settings for an appliance | Write | Appliance\* | `aws:ResourceTag/${TagKey}` |
| `backup-external:StartResourceProviderAgentUpgrade` | Grants permission to start an agent upgrade for a resource provider | Write | ResourceProvider\* | `aws:ResourceTag/${TagKey}` |
| `backup-external:StartResourceProviderMigration` | Grants permission to migrate a resource provider to another appliance | Write | Appliance\*, ResourceProvider\* | `aws:ResourceTag/${TagKey}` |
| `backup-external:StartResourceProviderSync` | Grants permission to start a sync of the resources under a resource provider | Write | ResourceProvider\* | `aws:ResourceTag/${TagKey}` |
| `backup-external:TagResource` | Grants permission to add or overwrite tags on a resource | Tagging, Write | Appliance, ApplianceNode, ResourceProvider, ResourceTarget | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `backup-external:UntagResource` | Grants permission to remove tags from a resource | Tagging, Write | Appliance, ApplianceNode, ResourceProvider, ResourceTarget | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `backup-external:UpdateAppliance` | Grants permission to update an appliance | Write | Appliance\* | `aws:ResourceTag/${TagKey}` |
| `backup-external:UpdateResourceProvider` | Grants permission to update a resource provider | Write | ResourceProvider\*, ResourceTarget | `aws:ResourceTag/${TagKey}` |
| `backup-external:UpdateResourceTarget` | Grants permission to update a resource target | Write | ResourceTarget\* | `aws:ResourceTag/${TagKey}` |
| `backup-external:VerifyNodes` | Grants permission to verify the nodes of an appliance | Write | Appliance\*, ApplianceNode\* | `aws:ResourceTag/${TagKey}` |
| `backup-external:AppliancePlatform` | Grants permission to a backup appliance to call appliance platform operations | Write | not listed | not listed |
| `backup-external:StartBackupJob` | Grants permission to start a backup job for a resource target | Write | ResourceTarget\* | `aws:ResourceTag/${TagKey}` |
| `backup-external:StartCopyJob` | Grants permission to copy a recovery point | Write | not listed | not listed |
| `backup-external:StartRestoreJob` | Grants permission to restore a recovery point | Write | not listed | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `Appliance` | `arn:${Partition}:backup-external:${Region}:${Account}:appliance:${ApplianceId}` | `aws:ResourceTag/${TagKey}` |
| `ApplianceNode` | `arn:${Partition}:backup-external:${Region}:${Account}:appliance-node:${ApplianceNodeId}` | `aws:ResourceTag/${TagKey}` |
| `ResourceProvider` | `arn:${Partition}:backup-external:${Region}:${Account}:resource-provider:${ResourceProviderId}` | `aws:ResourceTag/${TagKey}` |
| `ResourceTarget` | `arn:${Partition}:backup-external:${Region}:${Account}:resource-target:${ResourceTargetId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags attached to the resource | String |
| `aws:TagKeys` | Filters access by the tag keys passed in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AssociateDisk` | not listed | `backup-external:AssociateDisk` |
| `CreateAppliance` | not listed | `backup-external:CreateAppliance`, `backup-external:TagResource`, `iam:PassRole` |
| `CreateResourceProvider` | not listed | `backup-external:CreateResourceProvider`, `backup-external:TagResource` |
| `DeleteAppliance` | not listed | `backup-external:DeleteAppliance` |
| `DeleteNode` | not listed | `backup-external:DeleteNode` |
| `DeleteResourceProvider` | not listed | `backup-external:DeleteResourceProvider` |
| `DeleteResourceTarget` | not listed | `backup-external:DeleteResourceTarget` |
| `GetActivationCredentials` | not listed | `backup-external:GetActivationCredentials` |
| `GetAgentDownload` | not listed | `backup-external:GetAgentDownload` |
| `GetAgentUpgradeSettings` | not listed | `backup-external:GetAgentUpgradeSettings` |
| `GetAppliance` | not listed | `backup-external:GetAppliance` |
| `GetApplianceSizingRecommendation` | not listed | `backup-external:GetApplianceSizingRecommendation` |
| `GetNode` | not listed | `backup-external:GetNode` |
| `GetResourceProvider` | not listed | `backup-external:GetResourceProvider` |
| `GetResourceTarget` | not listed | `backup-external:GetResourceTarget` |
| `ListAppliances` | not listed | `backup-external:ListAppliances` |
| `ListDisks` | not listed | `backup-external:ListDisks` |
| `ListNodes` | not listed | `backup-external:ListNodes` |
| `ListResourceProviders` | not listed | `backup-external:ListResourceProviders` |
| `ListResourceTargets` | not listed | `backup-external:ListResourceTargets` |
| `ListTags` | not listed | `backup-external:ListTags` |
| `PutAgentUpgradeSettings` | not listed | `backup-external:PutAgentUpgradeSettings` |
| `StartResourceProviderAgentUpgrade` | not listed | `backup-external:StartResourceProviderAgentUpgrade` |
| `StartResourceProviderMigration` | not listed | `backup-external:StartResourceProviderMigration` |
| `StartResourceProviderSync` | not listed | `backup-external:StartResourceProviderSync` |
| `TagResource` | not listed | `backup-external:TagResource` |
| `UntagResource` | not listed | `backup-external:UntagResource` |
| `UpdateAppliance` | not listed | `backup-external:UpdateAppliance`, `iam:PassRole` |
| `UpdateResourceProvider` | not listed | `backup-external:TagResource`, `backup-external:UpdateResourceProvider` |
| `UpdateResourceTarget` | not listed | `backup-external:UpdateResourceTarget` |
| `VerifyNodes` | not listed | `backup-external:VerifyNodes` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_backup-external.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: the service's own guide is not published at the address that the Service Authorization Reference links: that IAM page (https://docs.aws.amazon.com/backup-external/latest/userguide/security-iam.html), its Markdown twin, the guide's index and its table of contents all return HTTP 404 (checked 2026-12-23), so no page of the service's own guide could be searched; none of the 655 pages of the IAM User Guide searched (Markdown twins retrieved 2026-12-01) contains a JSON policy example whose `Action` or `NotAction` names `backup-external:`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
