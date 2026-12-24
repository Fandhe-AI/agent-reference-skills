---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_backup-gateway.html
---

# AWS Backup Gateway IAM actions, resources and condition keys (`backup-gateway`)

## Signature / Usage

Use `backup-gateway:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `backup-gateway` from the Service Authorization Reference.

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `backup-gateway:AssociateGatewayToServer` | Grants permission to AssociateGatewayToServer | Write | gateway\*, hypervisor\* | `aws:ResourceTag/${TagKey}` |
| `backup-gateway:Backup` | Grants permission to Backup | Write | virtualmachine\* | `aws:ResourceTag/${TagKey}` |
| `backup-gateway:CreateGateway` | Grants permission to to CreateGateway | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `backup-gateway:DeleteGateway` | Grants permission to DeleteGateway | Write | gateway\* | `aws:ResourceTag/${TagKey}` |
| `backup-gateway:DeleteHypervisor` | Grants permission to DeleteHypervisor | Write | hypervisor\* | `aws:ResourceTag/${TagKey}` |
| `backup-gateway:DisassociateGatewayFromServer` | Grants permission to DisassociateGatewayFromServer | Write | gateway\* | `aws:ResourceTag/${TagKey}` |
| `backup-gateway:GetBandwidthRateLimitSchedule` | Grants permission to GetBandwidthRateLimitSchedule | Read | gateway\* | `aws:ResourceTag/${TagKey}` |
| `backup-gateway:GetGateway` | Grants permission to GetGateway | Read | gateway\* | `aws:ResourceTag/${TagKey}` |
| `backup-gateway:GetHypervisor` | Grants permission to GetHypervisor | Read | hypervisor\* | `aws:ResourceTag/${TagKey}` |
| `backup-gateway:GetHypervisorPropertyMappings` | Grants permission to GetHypervisorPropertyMappings | Read | hypervisor\* | `aws:ResourceTag/${TagKey}` |
| `backup-gateway:GetVirtualMachine` | Grants permission to GetVirtualMachine | Read | virtualmachine\* | `aws:ResourceTag/${TagKey}` |
| `backup-gateway:ImportHypervisorConfiguration` | Grants permission to ImportHypervisorConfiguration | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `backup-gateway:ListGateways` | Grants permission to ListGateways | Read | not listed | not listed |
| `backup-gateway:ListHypervisors` | Grants permission to ListHypervisors | Read | not listed | not listed |
| `backup-gateway:ListTagsForResource` | Grants permission to ListTagsForResource | Read | gateway, hypervisor, virtualmachine | `aws:ResourceTag/${TagKey}` |
| `backup-gateway:ListVirtualMachines` | Grants permission to ListVirtualMachines | Read | not listed | not listed |
| `backup-gateway:PutBandwidthRateLimitSchedule` | Grants permission to PutBandwidthRateLimitSchedule | Write | gateway\* | `aws:ResourceTag/${TagKey}` |
| `backup-gateway:PutHypervisorPropertyMappings` | Grants permission to PutHypervisorPropertyMappings | Write | hypervisor\* | `aws:ResourceTag/${TagKey}` |
| `backup-gateway:PutMaintenanceStartTime` | Grants permission to PutMaintenanceStartTime | Write | gateway\* | `aws:ResourceTag/${TagKey}` |
| `backup-gateway:Restore` | Grants permission to Restore | Write | hypervisor\* | `aws:ResourceTag/${TagKey}` |
| `backup-gateway:StartVirtualMachinesMetadataSync` | Grants permission to StartVirtualMachinesMetadataSync | Write | hypervisor\* | `aws:ResourceTag/${TagKey}` |
| `backup-gateway:TagResource` | Grants permission to TagResource | Tagging, Write | gateway, hypervisor, virtualmachine | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `backup-gateway:TestHypervisorConfiguration` | Grants permission to TestHypervisorConfiguration | Write | gateway\* | `aws:ResourceTag/${TagKey}` |
| `backup-gateway:UntagResource` | Grants permission to UntagResource | Tagging, Write | gateway, hypervisor, virtualmachine | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `backup-gateway:UpdateGatewayInformation` | Grants permission to UpdateGatewayInformation | Write | gateway\* | `aws:ResourceTag/${TagKey}` |
| `backup-gateway:UpdateGatewaySoftwareNow` | Grants permission to UpdateGatewaySoftwareNow | Write | gateway\* | `aws:ResourceTag/${TagKey}` |
| `backup-gateway:UpdateHypervisor` | Grants permission to UpdateHypervisor | Write | gateway\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `gateway` | `arn:${Partition}:backup-gateway:${Region}:${Account}:gateway/${GatewayId}` | `aws:ResourceTag/${TagKey}` |
| `hypervisor` | `arn:${Partition}:backup-gateway:${Region}:${Account}:hypervisor/${HypervisorId}` | `aws:ResourceTag/${TagKey}` |
| `virtualmachine` | `arn:${Partition}:backup-gateway:${Region}:${Account}:vm/${VirtualmachineId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the allowed set of values for each of the tags | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tag-value associated with the resource | String |
| `aws:TagKeys` | Filters access by the presence of mandatory tags in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AssociateGatewayToServer` | not listed | `backup-gateway:AssociateGatewayToServer` |
| `CreateGateway` | not listed | `backup-gateway:CreateGateway`, `backup-gateway:TagResource` |
| `DeleteGateway` | not listed | `backup-gateway:DeleteGateway` |
| `DeleteHypervisor` | not listed | `backup-gateway:DeleteHypervisor` |
| `DisassociateGatewayFromServer` | not listed | `backup-gateway:DisassociateGatewayFromServer` |
| `GetBandwidthRateLimitSchedule` | not listed | `backup-gateway:GetBandwidthRateLimitSchedule` |
| `GetGateway` | not listed | `backup-gateway:GetGateway` |
| `GetHypervisor` | not listed | `backup-gateway:GetHypervisor` |
| `GetHypervisorPropertyMappings` | not listed | `backup-gateway:GetHypervisorPropertyMappings` |
| `GetVirtualMachine` | not listed | `backup-gateway:GetVirtualMachine` |
| `ImportHypervisorConfiguration` | not listed | `backup-gateway:ImportHypervisorConfiguration`, `backup-gateway:TagResource` |
| `ListGateways` | not listed | `backup-gateway:ListGateways` |
| `ListHypervisors` | not listed | `backup-gateway:ListHypervisors` |
| `ListTagsForResource` | not listed | `backup-gateway:ListTagsForResource` |
| `ListVirtualMachines` | not listed | `backup-gateway:ListVirtualMachines` |
| `PutBandwidthRateLimitSchedule` | not listed | `backup-gateway:PutBandwidthRateLimitSchedule` |
| `PutHypervisorPropertyMappings` | not listed | `backup-gateway:PutHypervisorPropertyMappings`, `iam:PassRole` |
| `PutMaintenanceStartTime` | not listed | `backup-gateway:PutMaintenanceStartTime` |
| `StartVirtualMachinesMetadataSync` | not listed | `backup-gateway:StartVirtualMachinesMetadataSync`, `iam:PassRole` |
| `TagResource` | not listed | `backup-gateway:TagResource` |
| `TestHypervisorConfiguration` | not listed | `backup-gateway:TestHypervisorConfiguration` |
| `UntagResource` | not listed | `backup-gateway:UntagResource` |
| `UpdateGatewayInformation` | not listed | `backup-gateway:UpdateGatewayInformation` |
| `UpdateGatewaySoftwareNow` | not listed | `backup-gateway:UpdateGatewaySoftwareNow` |
| `UpdateHypervisor` | not listed | `backup-gateway:UpdateHypervisor` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_backup-gateway.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: no page of the AWS Backup Developer Guide and the AWS Backup API Reference (all pages searched, retrieved 2026-12-24), and none of the 655 searched pages of the IAM User Guide (retrieved 2026-12-01), contains a JSON policy example whose `Action` or `NotAction` names `backup-gateway:`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
