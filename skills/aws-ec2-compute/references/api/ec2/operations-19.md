---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ec2/service/2016-11-15/ec2-2016-11-15.json
---

# Amazon Elastic Compute Cloud operations (ec2) (part 19/19)

## Signature / Usage

Operations of `ec2` (sdkId `EC2`, protocol `ec2Query`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `UnlockSnapshot`

- Unlocks a snapshot that is locked in governance mode or that is locked in compliance mode but still in the cooling-off period. You can't unlock a snapshot that is locked in compliance mode after the cooling-off period has expired.
- HTTP: `POST /` with `Action=UnlockSnapshot`
- CLI: `aws ec2 unlock-snapshot`
- boto3: `unlock_snapshot` (client `ec2`)
- IAM actions: `ec2:UnlockSnapshot`

Request (`UnlockSnapshotRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnapshotId` | string | yes |  | The ID of the snapshot to unlock. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`UnlockSnapshotResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SnapshotId` | string |  | The ID of the snapshot. |

### `UnmonitorInstances`

- Disables detailed monitoring for a running instance. For more information, see [Monitoring your instances and volumes](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/using-cloudwatch.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=UnmonitorInstances`
- CLI: `aws ec2 unmonitor-instances`
- boto3: `unmonitor_instances` (client `ec2`)
- IAM actions: `ec2:UnmonitorInstances`

Request (`UnmonitorInstancesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceIds` | list<string> | yes |  | The IDs of the instances. |
| `MetricCategoryIds` | list<string> | no |  | The IDs of the metric categories to remove from the instances. If you specify metric categories, only those metric categories are removed and detailed monitoring remains enabled. If you don't specify metric categories, detailed monitoring and all metric categories are turned off. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`UnmonitorInstancesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InstanceMonitorings` | list<[InstanceMonitoring](shapes-7.md#instancemonitoring)> |  | The monitoring information. |

### `UpdateCapacityManagerMonitoredTagKeys`

- Activates or deactivates tag keys for monitoring by EC2 Capacity Manager. Activated tag keys are included as dimensions in capacity metric data, enabling you to group and filter metrics by tag values.
- HTTP: `POST /` with `Action=UpdateCapacityManagerMonitoredTagKeys`
- CLI: `aws ec2 update-capacity-manager-monitored-tag-keys`
- boto3: `update_capacity_manager_monitored_tag_keys` (client `ec2`)
- IAM actions: `ec2:UpdateCapacityManagerMonitoredTagKeys`

Request (`UpdateCapacityManagerMonitoredTagKeysRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ActivateTagKeys` | list<string> | no |  | The tag keys to activate for monitoring. Once activated, these tag keys will be included as dimensions in capacity metric data. |
| `DeactivateTagKeys` | list<string> | no |  | The tag keys to deactivate. Deactivated tag keys will no longer be included as dimensions in capacity metric data. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |

Response (`UpdateCapacityManagerMonitoredTagKeysResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CapacityManagerTagKeys` | list<[CapacityManagerMonitoredTagKey](shapes-1.md#capacitymanagermonitoredtagkey)> |  | The list of tag keys affected by the update, including their current status and metadata. |

### `UpdateCapacityManagerOrganizationsAccess`

- Updates the Organizations access setting for EC2 Capacity Manager. This controls whether Capacity Manager can aggregate data from all accounts in your Amazon Web Services Organization or only from the current account.
- HTTP: `POST /` with `Action=UpdateCapacityManagerOrganizationsAccess`
- CLI: `aws ec2 update-capacity-manager-organizations-access`
- boto3: `update_capacity_manager_organizations_access` (client `ec2`)
- IAM actions: `ec2:UpdateCapacityManagerOrganizationsAccess`

Request (`UpdateCapacityManagerOrganizationsAccessRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OrganizationsAccess` | boolean | yes |  | Specifies whether to enable or disable cross-account access for Amazon Web Services Organizations. When enabled, Capacity Manager aggregates data from all accounts in your organization. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |

Response (`UpdateCapacityManagerOrganizationsAccessResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CapacityManagerStatus` | [CapacityManagerStatus](shapes-1.md#capacitymanagerstatus) |  | The current status of Capacity Manager after the update operation. |
| `OrganizationsAccess` | boolean |  | The updated Organizations access setting indicating whether cross-account data aggregation is enabled. |

### `UpdateInterruptibleCapacityReservationAllocation`

- Modifies the number of instances allocated to an interruptible reservation, allowing you to add more capacity or reclaim capacity to your source Capacity Reservation.
- HTTP: `POST /` with `Action=UpdateInterruptibleCapacityReservationAllocation`
- CLI: `aws ec2 update-interruptible-capacity-reservation-allocation`
- boto3: `update_interruptible_capacity_reservation_allocation` (client `ec2`)
- IAM actions: `ec2:UpdateInterruptibleCapacityReservationAllocation`

Request (`UpdateInterruptibleCapacityReservationAllocationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapacityReservationId` | string | yes |  | The ID of the source Capacity Reservation containing the interruptible allocation to modify. |
| `TargetInstanceCount` | integer | no |  | The new number of instances to allocate. Enter a higher number to add more capacity to share, or a lower number to reclaim capacity to your source Capacity Reservation. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. |
| `ZeroSizePreference` | [ZeroSizePreference](shapes-15.md#zerosizepreference) | no |  | Specifies the updated behavior for the interruptible Capacity Reservation when you reduce its allocation to zero instances. Specify `retain` to keep the interruptible Capacity Reservation active at zero capacity so that you can allocate instances to it again later. Specify `default` to cancel the interruptible Capacity Reservation and return the capacity to your source Capacity Reservation. |

Response (`UpdateInterruptibleCapacityReservationAllocationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InterruptibleCapacityReservationId` | string |  | The ID of the interruptible Capacity Reservation that was modified. |
| `SourceCapacityReservationId` | string |  | The ID of the source Capacity Reservation to which capacity was reclaimed or from which capacity was allocated. |
| `InstanceCount` | integer |  | The current number of instances allocated to the interruptible reservation. |
| `TargetInstanceCount` | integer |  | The requested number of instances for the interruptible Capacity Reservation. |
| `Status` | [InterruptibleCapacityReservationAllocationStatus](shapes-6.md#interruptiblecapacityreservationallocationstatus) |  | The current status of the allocation (updating during reclamation, active when complete). |
| `InterruptionType` | [InterruptionType](shapes-6.md#interruptiontype) |  | The interruption type for the interruptible reservation. |

### `UpdateSecurityGroupRuleDescriptionsEgress`

- Updates the description of an egress (outbound) security group rule. You can replace an existing description, or add a description to a rule that did not have one previously. You can remove a description for a security group rule by omitting the description parameter in the request.
- HTTP: `POST /` with `Action=UpdateSecurityGroupRuleDescriptionsEgress`
- CLI: `aws ec2 update-security-group-rule-descriptions-egress`
- boto3: `update_security_group_rule_descriptions_egress` (client `ec2`)
- IAM actions: `ec2:UpdateSecurityGroupRuleDescriptionsEgress`

Request (`UpdateSecurityGroupRuleDescriptionsEgressRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `GroupId` | string | no |  | The ID of the security group. You must specify either the security group ID or the security group name in the request. For security groups in a nondefault VPC, you must specify the security group ID. |
| `GroupName` | string | no |  | [Default VPC] The name of the security group. You must specify either the security group ID or the security group name. |
| `IpPermissions` | list<[IpPermission](shapes-13.md#ippermission)> | no |  | The IP permissions for the security group rule. You must specify either the IP permissions or the description. |
| `SecurityGroupRuleDescriptions` | list<[SecurityGroupRuleDescription](shapes-10.md#securitygroupruledescription)> | no |  | The description for the egress security group rules. You must specify either the description or the IP permissions. |

Response (`UpdateSecurityGroupRuleDescriptionsEgressResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | boolean |  | Returns `true` if the request succeeds; otherwise, returns an error. |

Example from the model (`smithy.api#examples` of `UpdateSecurityGroupRuleDescriptionsEgress`, lines 150585-150605 of the model file, verbatim): To update an outbound security group rule description

```json
          {
            "title": "To update an outbound security group rule description",
            "documentation": "This example updates the description for the specified security group rule.",
            "input": {
              "GroupId": "sg-123abc12",
              "IpPermissions": [
                {
                  "IpProtocol": "tcp",
                  "FromPort": 80,
                  "ToPort": 80,
                  "IpRanges": [
                    {
                      "CidrIp": "203.0.113.0/24",
                      "Description": "Outbound HTTP access to server 2"
                    }
                  ]
                }
              ]
            },
            "output": {}
          }
```

### `UpdateSecurityGroupRuleDescriptionsIngress`

- Updates the description of an ingress (inbound) security group rule. You can replace an existing description, or add a description to a rule that did not have one previously. You can remove a description for a security group rule by omitting the description parameter in the request.
- HTTP: `POST /` with `Action=UpdateSecurityGroupRuleDescriptionsIngress`
- CLI: `aws ec2 update-security-group-rule-descriptions-ingress`
- boto3: `update_security_group_rule_descriptions_ingress` (client `ec2`)
- IAM actions: `ec2:UpdateSecurityGroupRuleDescriptionsIngress`

Request (`UpdateSecurityGroupRuleDescriptionsIngressRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `GroupId` | string | no |  | The ID of the security group. You must specify either the security group ID or the security group name in the request. For security groups in a nondefault VPC, you must specify the security group ID. |
| `GroupName` | string | no |  | [Default VPC] The name of the security group. You must specify either the security group ID or the security group name. For security groups in a nondefault VPC, you must specify the security group ID. |
| `IpPermissions` | list<[IpPermission](shapes-13.md#ippermission)> | no |  | The IP permissions for the security group rule. You must specify either IP permissions or a description. |
| `SecurityGroupRuleDescriptions` | list<[SecurityGroupRuleDescription](shapes-10.md#securitygroupruledescription)> | no |  | The description for the ingress security group rules. You must specify either a description or IP permissions. |

Response (`UpdateSecurityGroupRuleDescriptionsIngressResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | boolean |  | Returns `true` if the request succeeds; otherwise, returns an error. |

Example from the model (`smithy.api#examples` of `UpdateSecurityGroupRuleDescriptionsIngress`, lines 150675-150695 of the model file, verbatim): To update an inbound security group rule description

```json
          {
            "title": "To update an inbound security group rule description",
            "documentation": "This example updates the description for the specified security group rule.",
            "input": {
              "GroupId": "sg-123abc12",
              "IpPermissions": [
                {
                  "IpProtocol": "tcp",
                  "FromPort": 22,
                  "ToPort": 22,
                  "IpRanges": [
                    {
                      "CidrIp": "203.0.113.0/16",
                      "Description": "SSH access from the LA office"
                    }
                  ]
                }
              ]
            },
            "output": {}
          }
```

### `ValidateSecurityGroupQuotasForInterface`

- Validates whether the specified security groups can be associated with a single network interface. The operation checks Amazon Virtual Private Cloud (Amazon VPC) quotas. It checks inbound or outbound rules per security group and security groups per network interface. Only authorized Amazon Web Services services can call this operation.<br>For more information about security group quotas, see [Amazon VPC quotas](https://docs.aws.amazon.com/vpc/latest/userguide/amazon-vpc-limits.html#vpc-limits-security-groups) in the Amazon VPC User Guide.
- HTTP: `POST /` with `Action=ValidateSecurityGroupQuotasForInterface`
- CLI: `aws ec2 validate-security-group-quotas-for-interface`
- boto3: `validate_security_group_quotas_for_interface` (client `ec2`)
- IAM actions: `ec2:ValidateSecurityGroupQuotasForInterface`

Request (`ValidateSecurityGroupQuotasForInterfaceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecurityGroupIds` | list<string> | yes |  | The IDs of the security groups to validate for association with a single network interface. You must specify at least one ID, and each ID must be unique. The number of IDs cannot exceed the maximum number of security groups allowed per network interface. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`ValidateSecurityGroupQuotasForInterfaceResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Valid` | boolean |  | Specifies whether the specified security groups can be associated with a single network interface without exceeding the quotas. If associating the security groups would exceed a quota, the operation returns an error. |

### `WithdrawByoipCidr`

- Stops advertising an address range that is provisioned as an address pool.<br>You can perform this operation at most once every 10 seconds, even if you specify different address ranges each time.<br>It can take a few minutes before traffic to the specified addresses stops routing to Amazon Web Services because of BGP propagation delays.
- HTTP: `POST /` with `Action=WithdrawByoipCidr`
- CLI: `aws ec2 withdraw-byoip-cidr`
- boto3: `withdraw_byoip_cidr` (client `ec2`)
- IAM actions: `ec2:WithdrawByoipCidr`

Request (`WithdrawByoipCidrRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Cidr` | string | yes |  | The address range, in CIDR notation. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`WithdrawByoipCidrResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ByoipCidr` | [ByoipCidr](shapes-1.md#byoipcidr) |  | Information about the address pool. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ec2/service/2016-11-15/ec2-2016-11-15.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ec2.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/ec2/2016-11-15/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published (counts for the whole service): the Service Authorization Reference JSON maps 5 operation(s) of this service to IAM actions that the documentation does not map (shown as "not listed"). The JSON states no license, so it is used only for a local cross-check and nothing from it is shown.
- Source: https://docs.aws.amazon.com/cli/latest/reference/ec2/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
