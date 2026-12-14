---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ec2/service/2016-11-15/ec2-2016-11-15.json
---

# Amazon Elastic Compute Cloud operations (ec2) (part 2/19)

## Signature / Usage

Operations of `ec2` (sdkId `EC2`, protocol `ec2Query`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `AuthorizeSecurityGroupIngress`

- Adds the specified inbound (ingress) rules to a security group.<br>An inbound rule permits instances to receive traffic from the specified IPv4 or IPv6 address range, the IP address ranges that are specified by a prefix list, or the instances that are associated with a destination security group. For more information, see [Security group rules](https://docs.aws.amazon.com/vpc/latest/userguide/security-group-rules.html).<br>You must specify exactly one of the following sources: an IPv4 or IPv6 address range, a prefix list, or a security group. You must specify a protocol for each rule (for example, TCP). If the protocol is TCP or UDP, you must also specify a port or port range. If the protocol is ICMP or ICMPv6, you must also specify the ICMP/ICMPv6 type and code.<br>Rule changes are propagated to instances associated with the security group as quickly as possible. However, a small delay might occur.<br>For examples of rules that you can add to security groups for specific access scenarios, see [Security group rules for different use cases](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/security-group-rules-reference.html) in the Amazon EC2 User Guide.<br>For more information about security group quotas, see [Amazon VPC quotas](https://docs.aws.amazon.com/vpc/latest/userguide/amazon-vpc-limits.html) in the Amazon VPC User Guide.
- HTTP: `POST /` with `Action=AuthorizeSecurityGroupIngress`
- CLI: `aws ec2 authorize-security-group-ingress`
- boto3: `authorize_security_group_ingress` (client `ec2`)
- IAM actions: `ec2:AuthorizeSecurityGroupIngress`, `ec2:CreateTags`

Request (`AuthorizeSecurityGroupIngressRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CidrIp` | string | no |  | The IPv4 address range, in CIDR format.<br>Note:<br>Amazon Web Services [canonicalizes](https://en.wikipedia.org/wiki/Canonicalization) IPv4 and IPv6 CIDRs. For example, if you specify 100.68.0.18/18 for the CIDR block, Amazon Web Services canonicalizes the CIDR block to 100.68.0.0/18. Any subsequent DescribeSecurityGroups and DescribeSecurityGroupRules calls will return the canonicalized form of the CIDR block. Additionally, if you attempt to add another rule with the non-canonical form of the CIDR (such as 100.68.0.18/18) and there is already a rule for the canonicalized form of the CIDR block (such as 100.68.0.0/18), the API throws an duplicate rule error.<br>To specify an IPv6 address range, use IP permissions instead.<br>To specify multiple rules and descriptions for the rules, use IP permissions instead. |
| `FromPort` | integer | no |  | If the protocol is TCP or UDP, this is the start of the port range. If the protocol is ICMP, this is the ICMP type or -1 (all ICMP types).<br>To specify multiple rules and descriptions for the rules, use IP permissions instead. |
| `GroupId` | string | no |  | The ID of the security group. |
| `GroupName` | string | no |  | [Default VPC] The name of the security group. For security groups for a default VPC you can specify either the ID or the name of the security group. For security groups for a nondefault VPC, you must specify the ID of the security group. |
| `IpPermissions` | list<[IpPermission](shapes-13.md#ippermission)> | no |  | The permissions for the security group rules. |
| `IpProtocol` | string | no |  | The IP protocol name (`tcp`, `udp`, `icmp`) or number (see [Protocol Numbers](http://www.iana.org/assignments/protocol-numbers/protocol-numbers.xhtml)). To specify all protocols, use `-1`.<br>To specify `icmpv6`, use IP permissions instead.<br>If you specify a protocol other than one of the supported values, traffic is allowed on all ports, regardless of any ports that you specify.<br>To specify multiple rules and descriptions for the rules, use IP permissions instead. |
| `SourceSecurityGroupName` | string | no |  | [Default VPC] The name of the source security group.<br>The rule grants full ICMP, UDP, and TCP access. To create a rule with a specific protocol and port range, specify a set of IP permissions instead. |
| `SourceSecurityGroupOwnerId` | string | no |  | The Amazon Web Services account ID for the source security group, if the source security group is in a different account.<br>The rule grants full ICMP, UDP, and TCP access. To create a rule with a specific protocol and port range, use IP permissions instead. |
| `ToPort` | integer | no |  | If the protocol is TCP or UDP, this is the end of the port range. If the protocol is ICMP, this is the ICMP code or -1 (all ICMP codes). If the start port is -1 (all ICMP types), then the end port must be -1 (all ICMP codes).<br>To specify multiple rules and descriptions for the rules, use IP permissions instead. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags applied to the security group rule. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`AuthorizeSecurityGroupIngressResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | boolean |  | Returns `true` if the request succeeds; otherwise, returns an error. |
| `SecurityGroupRules` | list<[SecurityGroupRule](shapes-11.md#securitygrouprule)> |  | Information about the inbound (ingress) security group rules that were added. |

Example from the model (`smithy.api#examples` of `AuthorizeSecurityGroupIngress`, lines 11407-11427 of the model file, verbatim): To add a rule that allows inbound HTTP traffic from another security group

```json
          {
            "title": "To add a rule that allows inbound HTTP traffic from another security group",
            "documentation": "This example enables inbound traffic on TCP port 80 from the specified security group. The group must be in the same VPC or a peer VPC. Incoming traffic is allowed based on the private IP addresses of instances that are associated with the specified security group.",
            "input": {
              "GroupId": "sg-111aaa22",
              "IpPermissions": [
                {
                  "IpProtocol": "tcp",
                  "FromPort": 80,
                  "ToPort": 80,
                  "UserIdGroupPairs": [
                    {
                      "GroupId": "sg-1a2b3c4d",
                      "Description": "HTTP access from other instances"
                    }
                  ]
                }
              ]
            },
            "output": {}
          },
```

Example from the model (`smithy.api#examples` of `AuthorizeSecurityGroupIngress`, lines 11428-11448 of the model file, verbatim): To add a rule that allows inbound SSH traffic from an IPv4 address range

```json
          {
            "title": "To add a rule that allows inbound SSH traffic from an IPv4 address range",
            "documentation": "This example enables inbound traffic on TCP port 22 (SSH). The rule includes a description to help you identify it later.",
            "input": {
              "GroupId": "sg-903004f8",
              "IpPermissions": [
                {
                  "IpProtocol": "tcp",
                  "FromPort": 22,
                  "ToPort": 22,
                  "IpRanges": [
                    {
                      "CidrIp": "203.0.113.0/24",
                      "Description": "SSH access from the LA office"
                    }
                  ]
                }
              ]
            },
            "output": {}
          },
```

Example from the model (`smithy.api#examples` of `AuthorizeSecurityGroupIngress`, lines 11449-11469 of the model file, verbatim): To add a rule that allows inbound RDP traffic from an IPv6 address range

```json
          {
            "title": "To add a rule that allows inbound RDP traffic from an IPv6 address range",
            "documentation": "This example adds an inbound rule that allows RDP traffic from the specified IPv6 address range. The rule includes a description to help you identify it later.",
            "input": {
              "GroupId": "sg-123abc12 ",
              "IpPermissions": [
                {
                  "IpProtocol": "tcp",
                  "FromPort": 3389,
                  "ToPort": 3389,
                  "Ipv6Ranges": [
                    {
                      "CidrIpv6": "2001:db8:1234:1a00::/64",
                      "Description": "RDP access from the NY office"
                    }
                  ]
                }
              ]
            },
            "output": {}
          }
```

### `BatchModifyIpamRoutingPolicyRegistrations`

- Modifies multiple routing policy registrations in a single operation. You can create, update, or delete Route Origin Authorizations (ROAs) in batch.
- HTTP: `POST /` with `Action=BatchModifyIpamRoutingPolicyRegistrations`
- CLI: `aws ec2 batch-modify-ipam-routing-policy-registrations`
- boto3: `batch_modify_ipam_routing_policy_registrations` (client `ec2`)
- IAM actions: `ec2:BatchModifyIpamRoutingPolicyRegistrations`

Request (`BatchModifyIpamRoutingPolicyRegistrationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `IpamInternetRegistryAssociationId` | string | yes |  | The ID of the IPAM internet registry association. |
| `DeltaJson` | string | yes |  | The batch modifications to apply, in JSON format. |
| `Force` | boolean | no |  | Forces the batch modification even if individual changes conflict with announced routes. Default: `false`. |
| `ClientToken` | string | no |  | A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token matches a previous request, the operation ignores the request, but does not return an error. |

Response (`BatchModifyIpamRoutingPolicyRegistrationsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IpamRoutingPolicyRegistrationDelta` | [IpamRoutingPolicyRegistrationDelta](shapes-6.md#ipamroutingpolicyregistrationdelta) |  | Information about the routing policy registration delta created by this batch operation. |

### `BundleInstance`

- Bundles an Amazon instance store-backed Windows instance.<br>During bundling, only the root device volume (C:\) is bundled. Data on other instance store volumes is not preserved.<br>Note:<br>BundleInstance is no longer supported. To create an AMI, use [CreateImage](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateImage.html) instead. For more information about creating an Amazon EBS-backed AMI, see [Create an Amazon EBS-backed AMI](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/creating-an-ami-ebs.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=BundleInstance`
- CLI: `aws ec2 bundle-instance`
- boto3: `bundle_instance` (client `ec2`)
- IAM actions: `ec2:BundleInstance`

Request (`BundleInstanceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceId` | string | yes |  | The ID of the instance to bundle.<br>Default: None |
| `Storage` | [Storage](shapes-10.md#storage) | yes |  | The bucket in which to store the AMI. You can specify a bucket that you already own or a new bucket that Amazon EC2 creates on your behalf. If you specify a bucket that belongs to someone else, Amazon EC2 returns an error. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`BundleInstanceResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `BundleTask` | [BundleTask](shapes-10.md#bundletask) |  | Information about the bundle task. |

### `CancelBundleTask`

- Cancels a bundling operation for an instance store-backed Windows instance.<br>Note:<br>CancelBundleTask is no longer supported because [BundleInstance](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_BundleInstance.html), the operation it cancels, is no longer supported.
- HTTP: `POST /` with `Action=CancelBundleTask`
- CLI: `aws ec2 cancel-bundle-task`
- boto3: `cancel_bundle_task` (client `ec2`)
- IAM actions: `ec2:CancelBundleTask`

Request (`CancelBundleTaskRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BundleId` | string | yes |  | The ID of the bundle task. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`CancelBundleTaskResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `BundleTask` | [BundleTask](shapes-10.md#bundletask) |  | Information about the bundle task. |

### `CancelCapacityReservation`

- Cancels the specified Capacity Reservation, releases the reserved capacity, and changes the Capacity Reservation's state to `cancelled`.<br>You can cancel a Capacity Reservation that is in the following states:<br>- `assessing`<br>- `scheduled` — requires a cancellation quote. Use `CreateCapacityReservationCancellationQuote` to generate a quote, then pass the quote ID with `ApplyCancellationCharges` set to `commitment-wind-down`. The cancellation charge depends on how close the reservation is to its start date.<br>- `active` and there is no commitment duration or the commitment duration has elapsed.<br>- `active` during the commitment duration — requires a cancellation quote. Use `CreateCapacityReservationCancellationQuote` to generate a quote, then pass the quote ID with `ApplyCancellationCharges` set to `commitment-wind-down`. The Capacity Reservation transitions to `cancelling` while charges are applied.<br>- `delayed` — the commitment duration is waived, so no cancellation charge applies.<br>Note:<br>You can't modify or cancel a Capacity Block. For more information, see [Capacity Blocks for ML](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-capacity-blocks.html).<br>Instances running in the reserved capacity continue running until you stop them. Stopped instances that target the Capacity Reservation can no longer launch. Modify these instances to either target a different Capacity Reservation, launch On-Demand Instance capacity, or run in any open Capacity Reservation that has matching attributes and sufficient capacity.
- HTTP: `POST /` with `Action=CancelCapacityReservation`
- CLI: `aws ec2 cancel-capacity-reservation`
- boto3: `cancel_capacity_reservation` (client `ec2`)
- IAM actions: `ec2:CancelCapacityReservation`

Request (`CancelCapacityReservationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapacityReservationId` | string | yes |  | The ID of the Capacity Reservation to be cancelled. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `ApplyCancellationCharges` | [ApplyCancellationCharges](shapes-1.md#applycancellationcharges) | no |  | Specifies the cancellation charge type to apply when cancelling a future-dated Capacity Reservation during its commitment duration. Possible values include `commitment-wind-down`, which continues billing for the remaining commitment duration without delivering capacity. |
| `QuoteId` | string | no |  | The ID of the cancellation quote to use for the cancellation. You can generate a cancellation quote by using the `CreateCapacityReservationCancellationQuote` action. The cancellation quote must be in an `active` state. |

Response (`CancelCapacityReservationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | boolean |  | Returns `true` if the request succeeds; otherwise, it returns an error. |

### `CancelCapacityReservationFleets`

- Cancels one or more Capacity Reservation Fleets. When you cancel a Capacity Reservation Fleet, the following happens:<br>- The Capacity Reservation Fleet's status changes to `cancelled`.<br>- The individual Capacity Reservations in the Fleet are cancelled. Instances running in the Capacity Reservations at the time of cancelling the Fleet continue to run in shared capacity.<br>- The Fleet stops creating new Capacity Reservations.
- HTTP: `POST /` with `Action=CancelCapacityReservationFleets`
- CLI: `aws ec2 cancel-capacity-reservation-fleets`
- boto3: `cancel_capacity_reservation_fleets` (client `ec2`)
- IAM actions: `ec2:CancelCapacityReservationFleets`

Request (`CancelCapacityReservationFleetsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `CapacityReservationFleetIds` | list<string> | yes |  | The IDs of the Capacity Reservation Fleets to cancel. |

Response (`CancelCapacityReservationFleetsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SuccessfulFleetCancellations` | list<[CapacityReservationFleetCancellationState](shapes-1.md#capacityreservationfleetcancellationstate)> |  | Information about the Capacity Reservation Fleets that were successfully cancelled. |
| `FailedFleetCancellations` | list<[FailedCapacityReservationFleetCancellationResult](shapes-3.md#failedcapacityreservationfleetcancellationresult)> |  | Information about the Capacity Reservation Fleets that could not be cancelled. |

### `CancelConversionTask`

- Cancels an active conversion task. The task can be the import of an instance or volume. The action removes all artifacts of the conversion, including a partially uploaded volume or instance. If the conversion is complete or is in the process of transferring the final disk image, the command fails and returns an exception.
- HTTP: `POST /` with `Action=CancelConversionTask`
- CLI: `aws ec2 cancel-conversion-task`
- boto3: `cancel_conversion_task` (client `ec2`)
- IAM actions: `ec2:CancelConversionTask`

Request (`CancelConversionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `ConversionTaskId` | string | yes |  | The ID of the conversion task. |
| `ReasonMessage` | string | no |  | The reason for canceling the conversion task. |

Response: none

### `CancelDeclarativePoliciesReport`

- Cancels the generation of an account status report.<br>You can only cancel a report while it has the `running` status. Reports with other statuses (`complete`, `cancelled`, or `error`) can't be canceled.<br>For more information, see [Generating the account status report for declarative policies](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_declarative_status-report.html) in the Amazon Web Services Organizations User Guide.
- HTTP: `POST /` with `Action=CancelDeclarativePoliciesReport`
- CLI: `aws ec2 cancel-declarative-policies-report`
- boto3: `cancel_declarative_policies_report` (client `ec2`)
- IAM actions: `ec2:CancelDeclarativePoliciesReport`

Request (`CancelDeclarativePoliciesReportRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `ReportId` | string | yes |  | The ID of the report. |

Response (`CancelDeclarativePoliciesReportResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | boolean |  | Is `true` if the request succeeds, and an error otherwise. |

### `CancelExportTask`

- Cancels an active export task. The request removes all artifacts of the export, including any partially-created Amazon S3 objects. If the export task is complete or is in the process of transferring the final disk image, the command fails and returns an error.
- HTTP: `POST /` with `Action=CancelExportTask`
- CLI: `aws ec2 cancel-export-task`
- boto3: `cancel_export_task` (client `ec2`)
- IAM actions: `ec2:CancelExportTask`

Request (`CancelExportTaskRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExportTaskId` | string | yes |  | The ID of the export task. This is the ID returned by the `CreateInstanceExportTask` and `ExportImage` operations. |

Response: none

### `CancelImageLaunchPermission`

- Removes your Amazon Web Services account from the launch permissions for the specified AMI. For more information, see [Cancel having an AMI shared with your Amazon Web Services account](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/cancel-sharing-an-AMI.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=CancelImageLaunchPermission`
- CLI: `aws ec2 cancel-image-launch-permission`
- boto3: `cancel_image_launch_permission` (client `ec2`)
- IAM actions: `ec2:CancelImageLaunchPermission`

Request (`CancelImageLaunchPermissionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImageId` | string | yes |  | The ID of the AMI that was shared with your Amazon Web Services account. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`CancelImageLaunchPermissionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | boolean |  | Returns `true` if the request succeeds; otherwise, it returns an error. |

### `CancelImportTask`

- Cancels an in-process import virtual machine or import snapshot task.
- HTTP: `POST /` with `Action=CancelImportTask`
- CLI: `aws ec2 cancel-import-task`
- boto3: `cancel_import_task` (client `ec2`)
- IAM actions: `ec2:CancelImportTask`

Request (`CancelImportTaskRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CancelReason` | string | no |  | The reason for canceling the task. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `ImportTaskId` | string | no |  | The ID of the import image or import snapshot task to be canceled. |

Response (`CancelImportTaskResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ImportTaskId` | string |  | The ID of the task being canceled. |
| `PreviousState` | string |  | The current state of the task being canceled. |
| `State` | string |  | The current state of the task being canceled. |

### `CancelReservedInstancesListing`

- Cancels the specified Reserved Instance listing in the Reserved Instance Marketplace.<br>For more information, see [Sell in the Reserved Instance Marketplace](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ri-market-general.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=CancelReservedInstancesListing`
- CLI: `aws ec2 cancel-reserved-instances-listing`
- boto3: `cancel_reserved_instances_listing` (client `ec2`)
- IAM actions: `ec2:CancelReservedInstancesListing`

Request (`CancelReservedInstancesListingRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReservedInstancesListingId` | string | yes |  | The ID of the Reserved Instance listing. |

Response (`CancelReservedInstancesListingResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReservedInstancesListings` | list<[ReservedInstancesListing](shapes-11.md#reservedinstanceslisting)> |  | The Reserved Instance listing. |

### `CancelSpotFleetRequests`

- Cancels the specified Spot Fleet requests.<br>After you cancel a Spot Fleet request, the Spot Fleet launches no new instances.<br>You must also specify whether a canceled Spot Fleet request should terminate its instances. If you choose to terminate the instances, the Spot Fleet request enters the `cancelled_terminating` state. Otherwise, the Spot Fleet request enters the `cancelled_running` state and the instances continue to run until they are interrupted or you terminate them manually.<br>Important:<br>Terminating an instance is permanent and irreversible.<br>After you terminate an instance, you can no longer connect to it, and it can't be recovered. All attached Amazon EBS volumes that are configured to be deleted on termination are also permanently deleted and can't be recovered. All data stored on instance store volumes is permanently lost. For more information, see [How instance termination works](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/how-ec2-instance-termination-works.html).<br>Before you terminate an instance, ensure that you have backed up all data that you need to retain after the termination to persistent storage.<br>Restrictions<br>- You can delete up to 100 fleets in a single request. If you exceed the specified number, no fleets are deleted.
- HTTP: `POST /` with `Action=CancelSpotFleetRequests`
- CLI: `aws ec2 cancel-spot-fleet-requests`
- boto3: `cancel_spot_fleet_requests` (client `ec2`)
- IAM actions: `ec2:CancelSpotFleetRequests`

Request (`CancelSpotFleetRequestsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `SpotFleetRequestIds` | list<string> | yes |  | The IDs of the Spot Fleet requests.<br>Constraint: You can specify up to 100 IDs in a single request. |
| `TerminateInstances` | boolean | yes |  | Indicates whether to terminate the associated instances when the Spot Fleet request is canceled. The default is to terminate the instances.<br>To let the instances continue to run after the Spot Fleet request is canceled, specify `no-terminate-instances`. |

Response (`CancelSpotFleetRequestsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SuccessfulFleetRequests` | list<[CancelSpotFleetRequestsSuccessItem](shapes-1.md#cancelspotfleetrequestssuccessitem)> |  | Information about the Spot Fleet requests that are successfully canceled. |
| `UnsuccessfulFleetRequests` | list<[CancelSpotFleetRequestsErrorItem](shapes-1.md#cancelspotfleetrequestserroritem)> |  | Information about the Spot Fleet requests that are not successfully canceled. |

Example from the model (`smithy.api#examples` of `CancelSpotFleetRequests`, lines 13557-13575 of the model file, verbatim): To cancel a Spot fleet request

```json
          {
            "title": "To cancel a Spot fleet request",
            "documentation": "This example cancels the specified Spot fleet request and terminates its associated Spot Instances.",
            "input": {
              "SpotFleetRequestIds": [
                "sfr-73fbd2ce-aa30-494c-8788-1cee4EXAMPLE"
              ],
              "TerminateInstances": true
            },
            "output": {
              "SuccessfulFleetRequests": [
                {
                  "SpotFleetRequestId": "sfr-73fbd2ce-aa30-494c-8788-1cee4EXAMPLE",
                  "CurrentSpotFleetRequestState": "cancelled_running",
                  "PreviousSpotFleetRequestState": "active"
                }
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `CancelSpotFleetRequests`, lines 13576-13594 of the model file, verbatim): To cancel a Spot fleet request without terminating its Spot Instances

```json
          {
            "title": "To cancel a Spot fleet request without terminating its Spot Instances",
            "documentation": "This example cancels the specified Spot fleet request without terminating its associated Spot Instances.",
            "input": {
              "SpotFleetRequestIds": [
                "sfr-73fbd2ce-aa30-494c-8788-1cee4EXAMPLE"
              ],
              "TerminateInstances": false
            },
            "output": {
              "SuccessfulFleetRequests": [
                {
                  "SpotFleetRequestId": "sfr-73fbd2ce-aa30-494c-8788-1cee4EXAMPLE",
                  "CurrentSpotFleetRequestState": "cancelled_terminating",
                  "PreviousSpotFleetRequestState": "active"
                }
              ]
            }
          }
```

### `CancelSpotInstanceRequests`

- Cancels one or more Spot Instance requests.<br>Important:<br>Canceling a Spot Instance request does not terminate running Spot Instances associated with the request.
- HTTP: `POST /` with `Action=CancelSpotInstanceRequests`
- CLI: `aws ec2 cancel-spot-instance-requests`
- boto3: `cancel_spot_instance_requests` (client `ec2`)
- IAM actions: `ec2:CancelSpotInstanceRequests`

Request (`CancelSpotInstanceRequestsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `SpotInstanceRequestIds` | list<string> | yes |  | The IDs of the Spot Instance requests. |

Response (`CancelSpotInstanceRequestsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CancelledSpotInstanceRequests` | list<[CancelledSpotInstanceRequest](shapes-1.md#cancelledspotinstancerequest)> |  | The Spot Instance requests. |

Example from the model (`smithy.api#examples` of `CancelSpotInstanceRequests`, lines 13804-13820 of the model file, verbatim): To cancel Spot Instance requests

```json
          {
            "title": "To cancel Spot Instance requests",
            "documentation": "This example cancels a Spot Instance request.",
            "input": {
              "SpotInstanceRequestIds": [
                "sir-08b93456"
              ]
            },
            "output": {
              "CancelledSpotInstanceRequests": [
                {
                  "State": "cancelled",
                  "SpotInstanceRequestId": "sir-08b93456"
                }
              ]
            }
          }
```

### `ConfirmProductInstance`

- Determines whether a product code is associated with an instance. This action can only be used by the owner of the product code. It is useful when a product code owner must verify whether another user's instance is eligible for support.
- HTTP: `POST /` with `Action=ConfirmProductInstance`
- CLI: `aws ec2 confirm-product-instance`
- boto3: `confirm_product_instance` (client `ec2`)
- IAM actions: `ec2:ConfirmProductInstance`

Request (`ConfirmProductInstanceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceId` | string | yes |  | The ID of the instance. |
| `ProductCode` | string | yes |  | The product code. This must be a product code that you own. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`ConfirmProductInstanceResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | boolean |  | The return value of the request. Returns `true` if the specified product code is owned by the requester and associated with the specified instance. |
| `OwnerId` | string |  | The Amazon Web Services account ID of the instance owner. This is only present if the product code is attached to the instance. |

Example from the model (`smithy.api#examples` of `ConfirmProductInstance`, lines 18968-18978 of the model file, verbatim): To confirm the product instance

```json
          {
            "title": "To confirm the product instance",
            "documentation": "This example determines whether the specified product code is associated with the specified instance.",
            "input": {
              "ProductCode": "774F4FF8",
              "InstanceId": "i-1234567890abcdef0"
            },
            "output": {
              "OwnerId": "123456789012"
            }
          }
```

### `CopyFpgaImage`

- Copies the specified Amazon FPGA Image (AFI) to the current Region.
- HTTP: `POST /` with `Action=CopyFpgaImage`
- CLI: `aws ec2 copy-fpga-image`
- boto3: `copy_fpga_image` (client `ec2`)
- IAM actions: `ec2:CopyFpgaImage`

Request (`CopyFpgaImageRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `SourceFpgaImageId` | string | yes |  | The ID of the source AFI. |
| `Description` | string | no |  | The description for the new AFI. |
| `Name` | string | no |  | The name for the new AFI. The default is the name of the source AFI. |
| `SourceRegion` | string | yes |  | The Region that contains the source AFI. |
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |

Response (`CopyFpgaImageResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FpgaImageId` | string |  | The ID of the new AFI. |

### `CopyImage`

- Initiates an AMI copy operation. You must specify the source AMI ID and both the source and destination locations. The copy operation must be initiated in the destination Region.<br>CopyImage supports the following source to destination copies:<br>- Region to Region<br>- Region to Outpost<br>- Parent Region to Local Zone<br>- Local Zone to parent Region<br>- Between Local Zones with the same parent Region (only supported for certain Local Zones)<br>CopyImage does not support the following source to destination copies:<br>- Local Zone to non-parent Regions<br>- Between Local Zones with different parent Regions<br>- Local Zone to Outpost<br>- Outpost to Local Zone<br>- Outpost to Region<br>- Between Outposts<br>- Within same Outpost<br>- Cross-partition copies (use [CreateStoreImageTask](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateStoreImageTask.html) instead)<br>Destination specification<br>- Region to Region: The destination Region is the Region in which you initiate the copy operation.<br>- Region to Outpost: Specify the destination using the `DestinationOutpostArn` parameter (the ARN of the Outpost)<br>- Region to Local Zone, and Local Zone to Local Zone copies: Specify the destination using the `DestinationAvailabilityZone` parameter (the name of the destination Local Zone) or `DestinationAvailabilityZoneId` parameter (the ID of the destination Local Zone).<br>Snapshot encryption<br>- Region to Outpost: Backing snapshots copied to an Outpost are encrypted by default using the default encryption key for the Region or the key that you specify. Outposts do not support unencrypted snapshots.<br>- Region to Local Zone, and Local Zone to Local Zone: Not all Local Zones require encrypted snapshots. In Local Zones that require encrypted snapshots, backing snapshots are automatically encrypted during copy. In Local Zones where encryption is not required, snapshots retain their original encryption state (encrypted or unencrypted) by default.<br>For more information, including the required permissions for copying an AMI, see [Copy an Amazon EC2 AMI](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/CopyingAMIs.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=CopyImage`
- CLI: `aws ec2 copy-image`
- boto3: `copy_image` (client `ec2`)
- IAM actions: `ec2:CopyImage`, `ec2:CreateTags`

Request (`CopyImageRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | no | length 0..128 | Unique, case-sensitive identifier you provide to ensure idempotency of the request. For more information, see [Ensuring idempotency in Amazon EC2 API requests](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html) in the Amazon EC2 API Reference. |
| `Description` | string | no | length 0..255 | A description for the new AMI. |
| `Encrypted` | boolean | no |  | Specifies whether to encrypt the snapshots of the copied image.<br>You can encrypt a copy of an unencrypted snapshot, but you cannot create an unencrypted copy of an encrypted snapshot. The default KMS key for Amazon EBS is used unless you specify a non-default Key Management Service (KMS) KMS key using `KmsKeyId`. For more information, see [Use encryption with EBS-backed AMIs](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/AMIEncryption.html) in the Amazon EC2 User Guide. |
| `KmsKeyId` | string | no |  | The identifier of the symmetric Key Management Service (KMS) KMS key to use when creating encrypted volumes. If this parameter is not specified, your Amazon Web Services managed KMS key for Amazon EBS is used. If you specify a KMS key, you must also set the encrypted state to `true`.<br>You can specify a KMS key using any of the following:<br>- Key ID. For example, 1234abcd-12ab-34cd-56ef-1234567890ab.<br>- Key alias. For example, alias/ExampleAlias.<br>- Key ARN. For example, arn:aws:kms:us-east-1:012345678910:key/1234abcd-12ab-34cd-56ef-1234567890ab.<br>- Alias ARN. For example, arn:aws:kms:us-east-1:012345678910:alias/ExampleAlias.<br>Amazon Web Services authenticates the KMS key asynchronously. Therefore, if you specify an identifier that is not valid, the action can appear to complete, but eventually fails.<br>The specified KMS key must exist in the destination Region.<br>Amazon EBS does not support asymmetric KMS keys. |
| `Name` | string | yes | length 3..128 | The name of the new AMI. |
| `SourceImageId` | string | yes |  | The ID of the AMI to copy. |
| `SourceRegion` | string | yes |  | The name of the Region that contains the AMI to copy. |
| `DestinationOutpostArn` | string | no |  | The Amazon Resource Name (ARN) of the Outpost for the new AMI.<br>Only specify this parameter when copying an AMI from an Amazon Web Services Region to an Outpost. The AMI must be in the Region of the destination Outpost. You can't copy an AMI from an Outpost to a Region, from one Outpost to another, or within the same Outpost.<br>For more information, see [Copy AMIs from an Amazon Web Services Region to an Outpost](https://docs.aws.amazon.com/ebs/latest/userguide/snapshots-outposts.html#copy-amis) in the Amazon EBS User Guide.<br>Only one of `DestinationAvailabilityZone`, `DestinationAvailabilityZoneId`, or `DestinationOutpostArn` can be specified. |
| `CopyImageTags` | boolean | no |  | Specifies whether to copy your user-defined AMI tags to the new AMI.<br>The following tags are not be copied:<br>- System tags (prefixed with `aws:`)<br>- For public and shared AMIs, user-defined tags that are attached by other Amazon Web Services accounts, except tags with the `ec2:SharedTag/` prefix. For more information about tag sharing, see [Sharing tags](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Using_Tags.html#sharing-tags) in the Amazon EC2 User Guide.<br>Default: Your user-defined AMI tags are not copied. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to apply to the new AMI and new snapshots. You can tag the AMI, the snapshots, or both.<br>- To tag the new AMI, the value for `ResourceType` must be `image`.<br>- To tag the new snapshots, the value for `ResourceType` must be `snapshot`. The same tag is applied to all the new snapshots.<br>If you specify other values for `ResourceType`, the request fails.<br>To tag an AMI or snapshot after it has been created, see [CreateTags](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateTags.html). |
| `SnapshotCopyCompletionDurationMinutes` | long | no |  | Specify a completion duration, in 15 minute increments, to initiate a time-based AMI copy. The specified completion duration applies to each of the snapshots associated with the AMI. Each snapshot associated with the AMI will be completed within the specified completion duration, with copy throughput automatically adjusted for each snapshot based on its size to meet the timing target.<br>If you do not specify a value, the AMI copy operation is completed on a best-effort basis.<br>Note:<br>This parameter is not supported when copying an AMI to or from a Local Zone, or to an Outpost.<br>For more information, see [Time-based copies for Amazon EBS snapshots and EBS-backed AMIs](https://docs.aws.amazon.com/ebs/latest/userguide/time-based-copies.html). |
| `DestinationAvailabilityZone` | string | no |  | The Local Zone for the new AMI (for example, `cn-north-1-pkx-1a`).<br>Only one of `DestinationAvailabilityZone`, `DestinationAvailabilityZoneId`, or `DestinationOutpostArn` can be specified. |
| `DestinationAvailabilityZoneId` | string | no |  | The ID of the Local Zone for the new AMI (for example, `cnn1-pkx1-az1`).<br>Only one of `DestinationAvailabilityZone`, `DestinationAvailabilityZoneId`, or `DestinationOutpostArn` can be specified. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`CopyImageResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ImageId` | string |  | The ID of the new AMI. |

Example from the model (`smithy.api#examples` of `CopyImage`, lines 19577-19589 of the model file, verbatim): To copy an AMI to another region

```json
          {
            "title": "To copy an AMI to another region",
            "documentation": "This example copies the specified AMI from the us-east-1 region to the current region.",
            "input": {
              "Description": "",
              "Name": "My server",
              "SourceImageId": "ami-5731123e",
              "SourceRegion": "us-east-1"
            },
            "output": {
              "ImageId": "ami-438bea42"
            }
          }
```

### `CopySnapshot`

- Creates an exact copy of an Amazon EBS snapshot.<br>The location of the source snapshot determines whether you can copy it or not, and the allowed destinations for the snapshot copy.<br>- If the source snapshot is in a Region, you can copy it within that Region, to another Region, to an Outpost associated with that Region, or to a Local Zone in that Region.<br>- If the source snapshot is in a Local Zone, you can copy it within that Local Zone, to another Local Zone in the same zone group, or to the parent Region of the Local Zone.<br>- If the source snapshot is on an Outpost, you can't copy it.<br>When copying snapshots to a Region, the encryption outcome for the snapshot copy depends on the Amazon EBS encryption by default setting for the destination Region, the encryption status of the source snapshot, and the encryption parameters you specify in the request. For more information, see [Encryption and snapshot copying](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-copy-snapshot.html#creating-encrypted-snapshots).<br>Snapshots copied to an Outpost must be encrypted. Unencrypted snapshots are not supported on Outposts. For more information, [Amazon EBS local snapshots on Outposts](https://docs.aws.amazon.com/ebs/latest/userguide/snapshots-outposts.html#considerations).<br>Note:<br>Snapshots copies have an arbitrary source volume ID. Do not use this volume ID for any purpose.<br>For more information, see [Copy an Amazon EBS snapshot](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-copy-snapshot.html) in the Amazon EBS User Guide.
- HTTP: `POST /` with `Action=CopySnapshot`
- CLI: `aws ec2 copy-snapshot`
- boto3: `copy_snapshot` (client `ec2`)
- IAM actions: `ec2:CopySnapshot`, `ec2:CreateTags`

Request (`CopySnapshotRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no |  | A description for the EBS snapshot. |
| `DestinationOutpostArn` | string | no |  | The Amazon Resource Name (ARN) of the Outpost to which to copy the snapshot.<br>Note:<br>Only supported when copying a snapshot to an Outpost.<br>For more information, see [Copy snapshots from an Amazon Web Services Region to an Outpost](https://docs.aws.amazon.com/ebs/latest/userguide/snapshots-outposts.html#copy-snapshots) in the Amazon EBS User Guide. |
| `DestinationRegion` | string | no |  | Deprecated. |
| `Encrypted` | boolean | no |  | To encrypt a copy of an unencrypted snapshot if encryption by default is not enabled, enable encryption using this parameter. Otherwise, omit this parameter. Copies of encrypted snapshots are encrypted, even if you omit this parameter and encryption by default is not enabled. You cannot set this parameter to false. For more information, see [Amazon EBS encryption](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-encryption.html) in the Amazon EBS User Guide. |
| `KmsKeyId` | string | no |  | The identifier of the KMS key to use for Amazon EBS encryption. If this parameter is not specified, your KMS key for Amazon EBS is used. If `KmsKeyId` is specified, the encrypted state must be `true`.<br>You can specify the KMS key using any of the following:<br>- Key ID. For example, 1234abcd-12ab-34cd-56ef-1234567890ab.<br>- Key alias. For example, alias/ExampleAlias.<br>- Key ARN. For example, arn:aws:kms:us-east-1:012345678910:key/1234abcd-12ab-34cd-56ef-1234567890ab.<br>- Alias ARN. For example, arn:aws:kms:us-east-1:012345678910:alias/ExampleAlias.<br>Amazon Web Services authenticates the KMS key asynchronously. Therefore, if you specify an ID, alias, or ARN that is not valid, the action can appear to complete, but eventually fails. |
| `PresignedUrl` | string | no | sensitive | Deprecated. |
| `SourceRegion` | string | yes |  | The ID of the Region that contains the snapshot to be copied. |
| `SourceSnapshotId` | string | yes |  | The ID of the EBS snapshot to copy. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to apply to the new snapshot. |
| `CompletionDurationMinutes` | integer | no | range 1..2880 | Note:<br>Not supported when copying snapshots to or from Local Zones or Outposts.<br>Specify a completion duration, in 15 minute increments, to initiate a time-based snapshot copy. Time-based snapshot copy operations complete within the specified duration. For more information, see [Time-based copies](https://docs.aws.amazon.com/ebs/latest/userguide/time-based-copies.html).<br>If you do not specify a value, the snapshot copy operation is completed on a best-effort basis. |
| `DestinationAvailabilityZone` | string | no |  | The Local Zone, for example, `cn-north-1-pkx-1a` to which to copy the snapshot.<br>Note:<br>Only supported when copying a snapshot to a Local Zone. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`CopySnapshotResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | list<[Tag](shapes-10.md#tag)> |  | Any tags applied to the new snapshot. |
| `SnapshotId` | string |  | The ID of the new snapshot. |

Example from the model (`smithy.api#examples` of `CopySnapshot`, lines 19737-19749 of the model file, verbatim): To copy a snapshot

```json
          {
            "title": "To copy a snapshot",
            "documentation": "This example copies a snapshot with the snapshot ID of ``snap-066877671789bd71b`` from the ``us-west-2`` region to the ``us-east-1`` region and adds a short description to identify the snapshot.",
            "input": {
              "SourceRegion": "us-west-2",
              "SourceSnapshotId": "snap-066877671789bd71b",
              "Description": "This is my copied snapshot.",
              "DestinationRegion": "us-east-1"
            },
            "output": {
              "SnapshotId": "snap-066877671789bd71b"
            }
          }
```

### `CopyVolumes`

- Creates a crash-consistent, point-in-time copy of an existing Amazon EBS volume within the same Availability Zone. The volume copy can be attached to an Amazon EC2 instance once it reaches the `available` state. For more information, see [Copy an Amazon EBS volume](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-copying-volume.html).
- HTTP: `POST /` with `Action=CopyVolumes`
- CLI: `aws ec2 copy-volumes`
- boto3: `copy_volumes` (client `ec2`)
- IAM actions: `ec2:CopyVolumes`, `ec2:CreateTags`

Request (`CopyVolumesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceVolumeId` | string | yes |  | The ID of the source EBS volume to copy. |
| `Iops` | integer | no |  | The number of I/O operations per second (IOPS) to provision for the volume copy. Required for `io1` and `io2` volumes. Optional for `gp3` volumes. Omit for all other volume types. Full provisioned IOPS performance can be achieved only once the volume copy is fully initialized.<br>Valid ranges:<br>- gp3: `3,000`(default)`- 80,000` IOPS<br>- io1: `100 - 64,000` IOPS<br>- io2: `100 - 256,000` IOPS<br>Note:<br>[Instances built on the Nitro System](https://docs.aws.amazon.com/ec2/latest/instancetypes/ec2-nitro-instances.html) can support up to 256,000 IOPS. Other instances can support up to 32,000 IOPS. |
| `Size` | integer | no |  | The size of the volume copy, in GiBs. The size must be equal to or greater than the size of the source volume. If not specified, the size defaults to the size of the source volume.<br>Maximum supported sizes:<br>- gp2: `16,384` GiB<br>- gp3: `65,536` GiB<br>- io1: `16,384` GiB<br>- io2: `65,536` GiB<br>- st1 and sc1: `16,384` GiB<br>- standard: `1024` GiB |
| `VolumeType` | [VolumeType](shapes-14.md#volumetype) | no |  | The volume type for the volume copy. If not specified, the volume type defaults to `gp2`. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to apply to the volume copy during creation. |
| `MultiAttachEnabled` | boolean | no |  | Indicates whether to enable Amazon EBS Multi-Attach for the volume copy. If you enable Multi-Attach, you can attach the volume to up to 16 Nitro instances in the same Availability Zone simultaneously. Supported with `io1` and `io2` volumes only. For more information, see [Amazon EBS Multi-Attach](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-volumes-multi.html). |
| `Throughput` | integer | no |  | The throughput to provision for the volume copy, in MiB/s. Supported for `gp3` volumes only. Omit for all other volume types. Full provisioned throughput performance can be achieved only once the volume copy is fully initialized.<br>Valid Range: `125 - 2000` MiB/s |
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensure Idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |
| `Encrypted` | boolean | no |  | Indicates whether to encrypt the volume copy. If the source volume is encrypted, the service always encrypts the copy regardless of this value. Set to `true` to encrypt a copy of an unencrypted source volume during the copy operation. If you set `Encrypted` to `true` but do not specify `KmsKeyId`, the service uses the default KMS key for EBS encryption in your account. |
| `KmsKeyId` | string | no |  | The identifier of the KMS key to use for encryption of the volume copy. Specify a symmetric encryption KMS key. You can specify a KMS key using the key ID, key ARN, alias name, or alias ARN. If you set `Encrypted` to `true` but do not specify this parameter, the service uses the default KMS key for EBS encryption in your account. For cross-account volume copies, this must be a KMS key in the calling account. |

Response (`CopyVolumesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Volumes` | list<[Volume](shapes-14.md#volume)> |  | Information about the volume copy. |

### `CreateApplicationStatusCheck`

- Creates an application status check for monitoring the health of applications running on your instances. You can configure the protocol, port, path, and thresholds for the health check. The following rules apply:<br>- You can create a maximum of 50 application status checks for each account.<br>- You must associate the check with instances or tags using `AssociateApplicationStatusCheck` before health checks start.<br>- You must set the `Timeout` value to less than the `Interval` value.<br>- You must start the `Path` with a forward slash (`/`). Default: `/`.<br>- You can specify `Aggregation` as `included` or `excluded`. If you do not specify a value, it defaults to `included`, which means the check contributes to the instance-level application status.<br>- You can use the following default values: `Interval` is 60 seconds, `Timeout` is 6 seconds, `FailureThreshold` is 2, `SuccessThreshold` is 2, `StatusCodeMatcher` is `200`, `InitializationGracePeriodSeconds` is 300 seconds.<br>- You can tag the application status check during creation. For more information, see [Tag your Amazon EC2 resources](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Using_Tags.html).
- HTTP: `POST /` with `Action=CreateApplicationStatusCheck`
- CLI: `aws ec2 create-application-status-check`
- boto3: `create_application_status_check` (client `ec2`)
- IAM actions: `ec2:CreateApplicationStatusCheck`, `ec2:CreateTags`

Request (`CreateApplicationStatusCheckRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HealthCheckPaths` | list<[HealthCheckPathRequestObject](shapes-3.md#healthcheckpathrequestobject)> | no |  | The health check paths to use for the application status check. Health check paths define the network path from a source subnet to one or more destination subnets for cross-Availability Zone or Availability Zone to Local Zone health checking. If omitted, health checks are performed in the same subnet as the instance. |
| `Aggregation` | [AggregationStatusEnum](shapes-1.md#aggregationstatusenum) | no |  | The aggregation setting for the application status check. When set to `included`, the result of this check contributes to the instance-level application status reported by `DescribeApplicationStatus`. When set to `excluded`, the check runs independently and does not affect the instance-level status. Valid values: `included` \| `excluded`. |
| `Protocol` | [NetworkProtocolEnum](shapes-8.md#networkprotocolenum) | yes |  | The protocol to use for the health check. Valid values: `http` \| `https`. |
| `Port` | integer | yes | range 1..65535 | The port to use for the health check. Valid values: 1 to 65535. |
| `Path` | string | no |  | The URL path to use for the health check HTTP request (for example, `/health` or `/status`). |
| `DeviceIndex` | integer | no |  | The index of the network device to use for the health check. The value must be greater than or equal to 0. |
| `IpVersion` | [IpVersionEnum](shapes-6.md#ipversionenum) | no |  | The IP version to use for the health check. Valid values: `ipv4` and `ipv6`. |
| `IpScope` | [IpScopeEnum](shapes-6.md#ipscopeenum) | no |  | The IP scope to use for the health check. Valid value: `private`. |
| `Interval` | integer | no |  | The interval, in seconds, between health checks. Valid value: 60. |
| `Timeout` | integer | no |  | The amount of time, in seconds, to wait for a health check response before considering it failed. Valid values: 1 to 30. The value must be less than `Interval`. |
| `FailureThreshold` | integer | no |  | The number of consecutive failed health checks before the application status is considered impaired. The value must be greater than 0. |
| `SuccessThreshold` | integer | no |  | The number of consecutive successful health checks before the application status is considered healthy. The value must be greater than 0. |
| `StatusCodeMatcher` | string | no |  | The HTTP status codes that indicate a successful health check response. Specify a comma-separated list of individual status codes or ranges, for example, `200,202,300-399`. For a range, the first value must be less than the second value. Maximum length: 64 characters. Default: `200`. |
| `InitializationGracePeriodSeconds` | integer | no | range -1..600 | The number of seconds to wait before starting health checks after an instance is launched. Valid values: 1 to 600. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to apply to the application status check. |
| `ClientToken` | string | no |  | A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If you retry a request with the same token, the service ignores the request but does not return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`CreateApplicationStatusCheckResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ApplicationStatusCheck` | [ApplicationStatusCheckResponseObject](shapes-11.md#applicationstatuscheckresponseobject) |  | Information about the application status check. |

Example from the model (`smithy.api#examples` of `CreateApplicationStatusCheck`, lines 20165-20187 of the model file, verbatim): To create an application status check

```json
          {
            "title": "To create an application status check",
            "documentation": "This example creates an application status check that monitors HTTP health on port 80.",
            "input": {
              "Protocol": "http",
              "Port": 80,
              "Path": "/health",
              "Aggregation": "included"
            },
            "output": {
              "ApplicationStatusCheck": {
                "ApplicationStatusCheckId": "asc-0123456789abcdef0",
                "Protocol": "http",
                "Port": 80,
                "Path": "/health",
                "Aggregation": "included",
                "Interval": 60,
                "Timeout": 6,
                "FailureThreshold": 2,
                "SuccessThreshold": 2
              }
            }
          }
```

### `CreateCapacityManagerDataExport`

- Creates a new data export configuration for EC2 Capacity Manager. This allows you to automatically export capacity usage data to an S3 bucket on a scheduled basis. The exported data includes metrics for On-Demand, Spot, and Capacity Reservations usage across your organization.
- HTTP: `POST /` with `Action=CreateCapacityManagerDataExport`
- CLI: `aws ec2 create-capacity-manager-data-export`
- boto3: `create_capacity_manager_data_export` (client `ec2`)
- IAM actions: `ec2:CreateCapacityManagerDataExport`, `ec2:CreateTags`

Request (`CreateCapacityManagerDataExportRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3BucketName` | string | yes |  | The name of the S3 bucket where the capacity data export files will be delivered. The bucket must exist and you must have write permissions to it. |
| `S3BucketPrefix` | string | no |  | The S3 key prefix for the exported data files. This allows you to organize exports in a specific folder structure within your bucket. If not specified, files are placed at the bucket root. |
| `Schedule` | [Schedule](shapes-9.md#schedule) | yes |  | The frequency at which data exports are generated. |
| `OutputFormat` | [OutputFormat](shapes-8.md#outputformat) | yes |  | The file format for the exported data. Parquet format is recommended for large datasets and better compression. |
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see Ensure Idempotency. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to apply to the data export configuration. You can tag the export for organization and cost tracking purposes. |

Response (`CreateCapacityManagerDataExportResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CapacityManagerDataExportId` | string |  | The unique identifier for the created data export configuration. Use this ID to reference the export in other API calls. |

### `CreateCapacityReservation`

- Creates a new Capacity Reservation with the specified attributes. Capacity Reservations enable you to reserve capacity for your Amazon EC2 instances in a specific Availability Zone for any duration.<br>You can create a Capacity Reservation at any time, and you can choose when it starts. You can create a Capacity Reservation for immediate use or you can request a Capacity Reservation for a future date.<br>For more information, see [Reserve compute capacity with On-Demand Capacity Reservations](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-capacity-reservations.html) in the Amazon EC2 User Guide.<br>Your request to create a Capacity Reservation could fail if:<br>- Amazon EC2 does not have sufficient capacity. In this case, try again at a later time, try in a different Availability Zone, or request a smaller Capacity Reservation. If your workload is flexible across instance types and sizes, try with different instance attributes.<br>- The requested quantity exceeds your On-Demand Instance quota. In this case, increase your On-Demand Instance quota for the requested instance type and try again. For more information, see [Amazon EC2 Service Quotas](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-resource-limits.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=CreateCapacityReservation`
- CLI: `aws ec2 create-capacity-reservation`
- boto3: `create_capacity_reservation` (client `ec2`)
- IAM actions: `ec2:CreateCapacityReservation`, `ec2:CreateTags`

Request (`CreateCapacityReservationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensure Idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `InstanceType` | string | yes |  | The instance type for which to reserve capacity.<br>Note:<br>You can request future-dated Capacity Reservations for instance types in the C, M, R, I, T, and G instance families only.<br>For more information, see [Instance types](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-types.html) in the Amazon EC2 User Guide. |
| `InstancePlatform` | [CapacityReservationInstancePlatform](shapes-2.md#capacityreservationinstanceplatform) | yes |  | The type of operating system for which to reserve capacity. |
| `AvailabilityZone` | string | no |  | The Availability Zone in which to create the Capacity Reservation. |
| `AvailabilityZoneId` | string | no |  | The ID of the Availability Zone in which to create the Capacity Reservation. |
| `Tenancy` | [CapacityReservationTenancy](shapes-2.md#capacityreservationtenancy) | no |  | Indicates the tenancy of the Capacity Reservation. A Capacity Reservation can have one of the following tenancy settings:<br>- `default` - The Capacity Reservation is created on hardware that is shared with other Amazon Web Services accounts.<br>- `dedicated` - The Capacity Reservation is created on single-tenant hardware that is dedicated to a single Amazon Web Services account. |
| `InstanceCount` | integer | yes |  | The number of instances for which to reserve capacity.<br>Note:<br>You can request future-dated Capacity Reservations for an instance count with a minimum of 32 vCPUs. For example, if you request a future-dated Capacity Reservation for `m5.xlarge` instances, you must request at least 8 instances (8 \* m5.xlarge = 32 vCPUs).<br>Valid range: 1 - 1000 |
| `EbsOptimized` | boolean | no |  | Indicates whether the Capacity Reservation supports EBS-optimized instances. This optimization provides dedicated throughput to Amazon EBS and an optimized configuration stack to provide optimal I/O performance. This optimization isn't available with all instance types. Additional usage charges apply when using an EBS- optimized instance. |
| `EphemeralStorage` | boolean | no |  | Deprecated. |
| `EndDate` | timestamp | no |  | The date and time at which the Capacity Reservation expires. When a Capacity Reservation expires, the reserved capacity is released and you can no longer launch instances into it. The Capacity Reservation's state changes to `expired` when it reaches its end date and time.<br>You must provide an `EndDate` value if `EndDateType` is `limited`. Omit `EndDate` if `EndDateType` is `unlimited`.<br>If the `EndDateType` is `limited`, the Capacity Reservation is cancelled within an hour from the specified time. For example, if you specify 5/31/2019, 13:30:55, the Capacity Reservation is guaranteed to end between 13:30:55 and 14:30:55 on 5/31/2019.<br>If you are requesting a future-dated Capacity Reservation, you can't specify an end date and time that is within the commitment duration. |
| `EndDateType` | [EndDateType](shapes-3.md#enddatetype) | no |  | Indicates the way in which the Capacity Reservation ends. A Capacity Reservation can have one of the following end types:<br>- `unlimited` - The Capacity Reservation remains active until you explicitly cancel it. Do not provide an `EndDate` if the `EndDateType` is `unlimited`.<br>- `limited` - The Capacity Reservation expires automatically at a specified date and time. You must provide an `EndDate` value if the `EndDateType` value is `limited`. |
| `InstanceMatchCriteria` | [InstanceMatchCriteria](shapes-4.md#instancematchcriteria) | no |  | Indicates the type of instance launches that the Capacity Reservation accepts. The options include:<br>- `open` - The Capacity Reservation automatically matches all instances that have matching attributes (instance type, platform, and Availability Zone). Instances that have matching attributes run in the Capacity Reservation automatically without specifying any additional parameters.<br>- `targeted` - The Capacity Reservation only accepts instances that have matching attributes (instance type, platform, and Availability Zone), and explicitly target the Capacity Reservation. This ensures that only permitted instances can use the reserved capacity.<br>Note:<br>If you are requesting a future-dated Capacity Reservation, you must specify `targeted`.<br>Default: `open` |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to apply to the Capacity Reservation during launch. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `OutpostArn` | string | no | pattern `^arn:aws([a-z-]+)?:outposts:[a-z\d-]+:\d{12}:outpost/op-[a-f0-9]{17}$` | Note:<br>Not supported for future-dated Capacity Reservations.<br>The Amazon Resource Name (ARN) of the Outpost on which to create the Capacity Reservation. |
| `PlacementGroupArn` | string | no | pattern `^arn:aws([a-z-]+)?:ec2:[a-z\d-]+:\d{12}:placement-group/^.{1,255}$` | Note:<br>Not supported for future-dated Capacity Reservations.<br>The Amazon Resource Name (ARN) of the cluster placement group in which to create the Capacity Reservation. For more information, see [Capacity Reservations for cluster placement groups](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/cr-cpg.html) in the Amazon EC2 User Guide. |
| `StartDate` | timestamp | no |  | Note:<br>Required for future-dated Capacity Reservations only. To create a Capacity Reservation for immediate use, omit this parameter.<br>The date and time at which the future-dated Capacity Reservation should become available for use, in the ISO8601 format in the UTC time zone (`YYYY-MM-DDThh:mm:ss.sssZ`).<br>You can request a future-dated Capacity Reservation between 5 and 120 days in advance. |
| `CommitmentDuration` | long | no | range 1..200000000 | Note:<br>Required for future-dated Capacity Reservations only. To create a Capacity Reservation for immediate use, omit this parameter.<br>Specify a commitment duration, in seconds, for the future-dated Capacity Reservation.<br>The commitment duration is a minimum duration for which you commit to having the future-dated Capacity Reservation in the `active` state in your account after it has been delivered.<br>For more information, see [Commitment duration](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/cr-concepts.html#cr-commitment-duration). |
| `DeliveryPreference` | [CapacityReservationDeliveryPreference](shapes-1.md#capacityreservationdeliverypreference) | no |  | Note:<br>Required for future-dated Capacity Reservations only. To create a Capacity Reservation for immediate use, omit this parameter.<br>Indicates that the requested capacity will be delivered in addition to any running instances or reserved capacity that you have in your account at the requested date and time.<br>The only supported value is `incremental`. |

Response (`CreateCapacityReservationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CapacityReservation` | [CapacityReservation](shapes-15.md#capacityreservation) |  | Information about the Capacity Reservation. |

### `CreateCapacityReservationBySplitting`

- Create a new Capacity Reservation by splitting the capacity of the source Capacity Reservation. The new Capacity Reservation will have the same attributes as the source Capacity Reservation except for tags. The source Capacity Reservation must be `active` and owned by your Amazon Web Services account.
- HTTP: `POST /` with `Action=CreateCapacityReservationBySplitting`
- CLI: `aws ec2 create-capacity-reservation-by-splitting`
- boto3: `create_capacity_reservation_by_splitting` (client `ec2`)
- IAM actions: `ec2:CreateCapacityReservationBySplitting`, `ec2:CreateTags`

Request (`CreateCapacityReservationBySplittingRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensure Idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `SourceCapacityReservationId` | string | yes |  | The ID of the Capacity Reservation from which you want to split the capacity. |
| `InstanceCount` | integer | yes |  | The number of instances to split from the source Capacity Reservation. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to apply to the new Capacity Reservation. |

Response (`CreateCapacityReservationBySplittingResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SourceCapacityReservation` | [CapacityReservation](shapes-15.md#capacityreservation) |  | Information about the source Capacity Reservation. |
| `DestinationCapacityReservation` | [CapacityReservation](shapes-15.md#capacityreservation) |  | Information about the destination Capacity Reservation. |
| `InstanceCount` | integer |  | The number of instances in the new Capacity Reservation. The number of instances in the source Capacity Reservation was reduced by this amount. |

### `CreateCapacityReservationCancellationQuote`

- Generates a cancellation quote for a future-dated Capacity Reservation that is within its commitment duration. The quote includes the cancellation terms and a quote ID that you can pass to the `CancelCapacityReservation` action. Cancellation quotes are valid for 24 hours.
- HTTP: `POST /` with `Action=CreateCapacityReservationCancellationQuote`
- CLI: `aws ec2 create-capacity-reservation-cancellation-quote`
- boto3: `create_capacity_reservation_cancellation_quote` (client `ec2`)
- IAM actions: `ec2:CreateCapacityReservationCancellationQuote`, `ec2:CreateTags`

Request (`CreateCapacityReservationCancellationQuoteRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapacityReservationId` | string | yes |  | The ID of the Capacity Reservation. |
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensure Idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to apply to the cancellation quote. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`CreateCapacityReservationCancellationQuoteResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CapacityReservationCancellationQuote` | [CapacityReservationCancellationQuote](shapes-11.md#capacityreservationcancellationquote) |  | Information about the Capacity Reservation cancellation quote. |

### `CreateCapacityReservationDateChangeQuote`

- Generates a quote for changing the start date of a future-dated Capacity Reservation that has not yet been delivered. The quote includes the new start date, the resulting commitment end date, and a quote ID. Pass the quote ID to `ModifyCapacityReservation` to apply the change.<br>The cumulative pushout across all changes is limited to 30 days from the Capacity Reservation's original start date. Quotes are valid for 24 hours, and always expire at least one hour before the start date.
- HTTP: `POST /` with `Action=CreateCapacityReservationDateChangeQuote`
- CLI: `aws ec2 create-capacity-reservation-date-change-quote`
- boto3: `create_capacity_reservation_date_change_quote` (client `ec2`)
- IAM actions: `ec2:CreateCapacityReservationDateChangeQuote`, `ec2:CreateTags`

Request (`CreateCapacityReservationDateChangeQuoteRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapacityReservationId` | string | yes |  | The ID of the Capacity Reservation. |
| `NewStartDate` | timestamp | yes |  | The requested new start date for the Capacity Reservation, in the ISO8601 format in the UTC time zone (`YYYY-MM-DDThh:mm:ss.sssZ`). The new start date must be later than the current start date and within the cumulative 30-day pushout limit. |
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensure Idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to apply to the date change quote. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`CreateCapacityReservationDateChangeQuoteResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CapacityReservationModificationQuote` | [CapacityReservationModificationQuote](shapes-11.md#capacityreservationmodificationquote) |  | Information about the Capacity Reservation date change quote. |

### `CreateCapacityReservationFleet`

- Creates a Capacity Reservation Fleet. For more information, see [Create a Capacity Reservation Fleet](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/work-with-cr-fleets.html#create-crfleet) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=CreateCapacityReservationFleet`
- CLI: `aws ec2 create-capacity-reservation-fleet`
- boto3: `create_capacity_reservation_fleet` (client `ec2`)
- IAM actions: `ec2:CreateCapacityReservationFleet`, `ec2:CreateTags`

Request (`CreateCapacityReservationFleetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AllocationStrategy` | string | no |  | The strategy used by the Capacity Reservation Fleet to determine which of the specified instance types to use. Currently, only the `prioritized` allocation strategy is supported. For more information, see [Allocation strategy](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/crfleet-concepts.html#allocation-strategy) in the Amazon EC2 User Guide.<br>Valid values: `prioritized` |
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensure Idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `InstanceTypeSpecifications` | list<[ReservationFleetInstanceSpecification](shapes-9.md#reservationfleetinstancespecification)> | no |  | Information about the instance types for which to reserve the capacity. |
| `InstanceRequirements` | [InstanceRequirementsRequest](shapes-13.md#instancerequirementsrequest) | no |  | Reserved for internal use. |
| `AvailabilityZone` | string | no |  | Reserved for internal use. |
| `AvailabilityZoneId` | string | no |  | Reserved for internal use. |
| `Tenancy` | [FleetCapacityReservationTenancy](shapes-3.md#fleetcapacityreservationtenancy) | no |  | Indicates the tenancy of the Capacity Reservation Fleet. All Capacity Reservations in the Fleet inherit this tenancy. The Capacity Reservation Fleet can have one of the following tenancy settings:<br>- `default` - The Capacity Reservation Fleet is created on hardware that is shared with other Amazon Web Services accounts.<br>- `dedicated` - The Capacity Reservations are created on single-tenant hardware that is dedicated to a single Amazon Web Services account. |
| `TotalTargetCapacity` | integer | yes |  | The total number of capacity units to be reserved by the Capacity Reservation Fleet. This value, together with the instance type weights that you assign to each instance type used by the Fleet determine the number of instances for which the Fleet reserves capacity. Both values are based on units that make sense for your workload. For more information, see [Total target capacity](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/crfleet-concepts.html#target-capacity) in the Amazon EC2 User Guide. |
| `EndDate` | timestamp | no |  | The date and time at which the Capacity Reservation Fleet expires. When the Capacity Reservation Fleet expires, its state changes to `expired` and all of the Capacity Reservations in the Fleet expire.<br>The Capacity Reservation Fleet expires within an hour after the specified time. For example, if you specify `5/31/2019`, `13:30:55`, the Capacity Reservation Fleet is guaranteed to expire between `13:30:55` and `14:30:55` on `5/31/2019`. |
| `InstanceMatchCriteria` | [FleetInstanceMatchCriteria](shapes-3.md#fleetinstancematchcriteria) | no |  | Indicates the type of instance launches that the Capacity Reservation Fleet accepts. All Capacity Reservations in the Fleet inherit this instance matching criteria.<br>Currently, Capacity Reservation Fleets support `open` instance matching criteria only. This means that instances that have matching attributes (instance type, platform, and Availability Zone) run in the Capacity Reservations automatically. Instances do not need to explicitly target a Capacity Reservation Fleet to use its reserved capacity. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to assign to the Capacity Reservation Fleet. The tags are automatically assigned to the Capacity Reservations in the Fleet. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`CreateCapacityReservationFleetResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CapacityReservationFleetId` | string |  | The ID of the Capacity Reservation Fleet. |
| `State` | [CapacityReservationFleetState](shapes-1.md#capacityreservationfleetstate) |  | The status of the Capacity Reservation Fleet. |
| `TotalTargetCapacity` | integer |  | The total number of capacity units for which the Capacity Reservation Fleet reserves capacity. |
| `TotalFulfilledCapacity` | double |  | The requested capacity units that have been successfully reserved. |
| `InstanceMatchCriteria` | [FleetInstanceMatchCriteria](shapes-3.md#fleetinstancematchcriteria) |  | The instance matching criteria for the Capacity Reservation Fleet. |
| `AllocationStrategy` | string |  | The allocation strategy used by the Capacity Reservation Fleet. |
| `CreateTime` | timestamp |  | The date and time at which the Capacity Reservation Fleet was created. |
| `EndDate` | timestamp |  | The date and time at which the Capacity Reservation Fleet expires. |
| `Tenancy` | [FleetCapacityReservationTenancy](shapes-3.md#fleetcapacityreservationtenancy) |  | Indicates the tenancy of Capacity Reservation Fleet. |
| `FleetCapacityReservations` | list<[FleetCapacityReservation](shapes-6.md#fleetcapacityreservation)> |  | Information about the individual Capacity Reservations in the Capacity Reservation Fleet. |
| `Tags` | list<[Tag](shapes-10.md#tag)> |  | The tags assigned to the Capacity Reservation Fleet. |

### `CreateCarrierGateway`

- Creates a carrier gateway. For more information about carrier gateways, see [Carrier gateways](https://docs.aws.amazon.com/wavelength/latest/developerguide/how-wavelengths-work.html#wavelength-carrier-gateway) in the Amazon Web Services Wavelength Developer Guide.
- HTTP: `POST /` with `Action=CreateCarrierGateway`
- CLI: `aws ec2 create-carrier-gateway`
- boto3: `create_carrier_gateway` (client `ec2`)
- IAM actions: `ec2:CreateCarrierGateway`, `ec2:CreateTags`

Request (`CreateCarrierGatewayRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcId` | string | yes |  | The ID of the VPC to associate with the carrier gateway. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to associate with the carrier gateway. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [How to ensure idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |

Response (`CreateCarrierGatewayResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CarrierGateway` | [CarrierGateway](shapes-11.md#carriergateway) |  | Information about the carrier gateway. |

### `CreateClientVpnEndpoint`

- Creates a Client VPN endpoint. A Client VPN endpoint is the resource you create and configure to enable and manage client VPN sessions. It is the destination endpoint at which all client VPN sessions are terminated.
- HTTP: `POST /` with `Action=CreateClientVpnEndpoint`
- CLI: `aws ec2 create-client-vpn-endpoint`
- boto3: `create_client_vpn_endpoint` (client `ec2`)
- IAM actions: `ec2:CreateClientVpnEndpoint`, `ec2:CreateTags`

Request (`CreateClientVpnEndpointRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientCidrBlock` | string | no |  | The IPv4 address range, in CIDR notation, from which to assign client IP addresses. The address range cannot overlap with the local CIDR of the VPC in which the associated subnet is located, or the routes that you add manually. The address range cannot be changed after the Client VPN endpoint has been created. Client CIDR range must have a size of at least /22 and must not be greater than /12. |
| `ServerCertificateArn` | string | yes |  | The ARN of the server certificate. For more information, see the [Certificate Manager User Guide](https://docs.aws.amazon.com/acm/latest/userguide/). |
| `AuthenticationOptions` | list<[ClientVpnAuthenticationRequest](shapes-3.md#clientvpnauthenticationrequest)> | yes |  | Information about the authentication method to be used to authenticate clients. |
| `ConnectionLogOptions` | [ConnectionLogOptions](shapes-2.md#connectionlogoptions) | yes |  | Information about the client connection logging options.<br>If you enable client connection logging, data about client connections is sent to a Cloudwatch Logs log stream. The following information is logged:<br>- Client connection requests<br>- Client connection results (successful and unsuccessful)<br>- Reasons for unsuccessful client connection requests<br>- Client connection termination time |
| `DnsServers` | list<string> | no |  | Information about the DNS servers to be used for DNS resolution. A Client VPN endpoint can have up to two DNS servers. If no DNS server is specified, the DNS address configured on the device is used for the DNS server. |
| `TransportProtocol` | [TransportProtocol](shapes-13.md#transportprotocol) | no |  | The transport protocol to be used by the VPN session.<br>Default value: `udp` |
| `VpnPort` | integer | no |  | The port number to assign to the Client VPN endpoint for TCP and UDP traffic.<br>Valid Values: `443` \| `1194`<br>Default Value: `443` |
| `Description` | string | no |  | A brief description of the Client VPN endpoint. |
| `SplitTunnel` | boolean | no |  | Indicates whether split-tunnel is enabled on the Client VPN endpoint.<br>By default, split-tunnel on a VPN endpoint is disabled.<br>For information about split-tunnel VPN endpoints, see [Split-tunnel Client VPN endpoint](https://docs.aws.amazon.com/vpn/latest/clientvpn-admin/split-tunnel-vpn.html) in the Client VPN Administrator Guide. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to apply to the Client VPN endpoint during creation. |
| `SecurityGroupIds` | list<string> | no |  | The IDs of one or more security groups to apply to the target network. You must also specify the ID of the VPC that contains the security groups. |
| `VpcId` | string | no |  | The ID of the VPC to associate with the Client VPN endpoint. If no security group IDs are specified in the request, the default security group for the VPC is applied. |
| `SelfServicePortal` | [SelfServicePortal](shapes-10.md#selfserviceportal) | no |  | Specify whether to enable the self-service portal for the Client VPN endpoint.<br>Default Value: `enabled` |
| `ClientConnectOptions` | [ClientConnectOptions](shapes-2.md#clientconnectoptions) | no |  | The options for managing connection authorization for new client connections. |
| `SessionTimeoutHours` | integer | no |  | The maximum VPN session duration time in hours.<br>Valid values: `8 \| 10 \| 12 \| 24`<br>Default value: `24` |
| `ClientLoginBannerOptions` | [ClientLoginBannerOptions](shapes-2.md#clientloginbanneroptions) | no |  | Options for enabling a customizable text banner that will be displayed on Amazon Web Services provided clients when a VPN session is established. |
| `ClientRouteEnforcementOptions` | [ClientRouteEnforcementOptions](shapes-2.md#clientrouteenforcementoptions) | no |  | Client route enforcement is a feature of the Client VPN service that helps enforce administrator defined routes on devices connected through the VPN. T his feature helps improve your security posture by ensuring that network traffic originating from a connected client is not inadvertently sent outside the VPN tunnel.<br>Client route enforcement works by monitoring the route table of a connected device for routing policy changes to the VPN connection. If the feature detects any VPN routing policy modifications, it will automatically force an update to the route table, reverting it back to the expected route configurations. |
| `DisconnectOnSessionTimeout` | boolean | no |  | Indicates whether the client VPN session is disconnected after the maximum timeout specified in `SessionTimeoutHours` is reached. If `true`, users are prompted to reconnect client VPN. If `false`, client VPN attempts to reconnect automatically. The default value is `true`. |
| `EndpointIpAddressType` | [EndpointIpAddressType](shapes-3.md#endpointipaddresstype) | no |  | The IP address type for the Client VPN endpoint. Valid values are `ipv4` (default) for IPv4 addressing only, `ipv6` for IPv6 addressing only, or `dual-stack` for both IPv4 and IPv6 addressing. When set to `dual-stack,` clients can connect to the endpoint using either IPv4 or IPv6 addresses.. |
| `TrafficIpAddressType` | [TrafficIpAddressType](shapes-12.md#trafficipaddresstype) | no |  | The IP address type for traffic within the Client VPN tunnel. Valid values are `ipv4` (default) for IPv4 traffic only, `ipv6` for IPv6 addressing only, or `dual-stack` for both IPv4 and IPv6 traffic. When set to `dual-stack`, clients can access both IPv4 and IPv6 resources through the VPN . |
| `TransitGatewayConfiguration` | [TransitGatewayConfigurationInputStructure](shapes-12.md#transitgatewayconfigurationinputstructure) | no |  | The Transit Gateway configuration for the Client VPN endpoint. Use this parameter to associate the endpoint with a Transit Gateway instead of a VPC. You cannot specify both `TransitGatewayConfiguration` and `VpcId`/`SecurityGroupIds`. |
| `DevicePostureOptions` | [DevicePostureOptions](shapes-2.md#devicepostureoptions) | no |  | The device posture options for the Client VPN endpoint. Use this parameter to specify the device trust providers that the endpoint uses to evaluate the security posture of connecting devices. |

Response (`CreateClientVpnEndpointResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ClientVpnEndpointId` | string |  | The ID of the Client VPN endpoint. |
| `Status` | [ClientVpnEndpointStatus](shapes-2.md#clientvpnendpointstatus) |  | The current state of the Client VPN endpoint. |
| `DnsName` | string |  | The DNS name to be used by clients when establishing their VPN session. |

### `CreateClientVpnRoute`

- Adds a route to a network to a Client VPN endpoint. Each Client VPN endpoint has a route table that describes the available destination network routes. Each route in the route table specifies the path for traﬃc to speciﬁc resources or networks.
- HTTP: `POST /` with `Action=CreateClientVpnRoute`
- CLI: `aws ec2 create-client-vpn-route`
- boto3: `create_client_vpn_route` (client `ec2`)
- IAM actions: `ec2:CreateClientVpnRoute`

Request (`CreateClientVpnRouteRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientVpnEndpointId` | string | yes |  | The ID of the Client VPN endpoint to which to add the route. |
| `DestinationCidrBlock` | string | yes |  | The IPv4 address range, in CIDR notation, of the route destination. For example:<br>- To add a route for Internet access, enter `0.0.0.0/0`<br>- To add a route for a peered VPC, enter the peered VPC's IPv4 CIDR range<br>- To add a route for an on-premises network, enter the Amazon Web Services Site-to-Site VPN connection's IPv4 CIDR range<br>- To add a route for the local network, enter the client CIDR range |
| `TargetVpcSubnetId` | string | no |  | The ID of the subnet through which you want to route traffic. The specified subnet must be an existing target network of the Client VPN endpoint.<br>Alternatively, if you're adding a route for the local network, specify `local`.<br>This parameter is required for VPC-based Client VPN endpoints. For Transit Gateway-based endpoints, this parameter is not required. |
| `Description` | string | no |  | A brief description of the route. |
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`CreateClientVpnRouteResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Status` | [ClientVpnRouteStatus](shapes-2.md#clientvpnroutestatus) |  | The current state of the route. |

### `CreateCoipCidr`

- Creates a range of customer-owned IP addresses.
- HTTP: `POST /` with `Action=CreateCoipCidr`
- CLI: `aws ec2 create-coip-cidr`
- boto3: `create_coip_cidr` (client `ec2`)
- IAM actions: `ec2:CreateCoipCidr`

Request (`CreateCoipCidrRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Cidr` | string | yes |  | A customer-owned IP address range to create. |
| `CoipPoolId` | string | yes |  | The ID of the address pool. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`CreateCoipCidrResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CoipCidr` | [CoipCidr](shapes-2.md#coipcidr) |  | Information about a range of customer-owned IP addresses. |

### `CreateCoipPool`

- Creates a pool of customer-owned IP (CoIP) addresses.
- HTTP: `POST /` with `Action=CreateCoipPool`
- CLI: `aws ec2 create-coip-pool`
- boto3: `create_coip_pool` (client `ec2`)
- IAM actions: `ec2:CreateCoipPool`, `ec2:CreateTags`

Request (`CreateCoipPoolRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LocalGatewayRouteTableId` | string | yes |  | The ID of the local gateway route table. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to assign to the CoIP address pool. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`CreateCoipPoolResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CoipPool` | [CoipPool](shapes-11.md#coippool) |  | Information about the CoIP address pool. |

### `CreateCustomerGateway`

- Provides information to Amazon Web Services about your customer gateway device. The customer gateway device is the appliance at your end of the VPN connection. You must provide the IP address of the customer gateway device’s external interface. The IP address must be static and can be behind a device performing network address translation (NAT).<br>For devices that use Border Gateway Protocol (BGP), you can also provide the device's BGP Autonomous System Number (ASN). You can use an existing ASN assigned to your network. If you don't have an ASN already, you can use a private ASN. For more information, see [Customer gateway options for your Site-to-Site VPN connection](https://docs.aws.amazon.com/vpn/latest/s2svpn/cgw-options.html) in the Amazon Web Services Site-to-Site VPN User Guide.<br>To create more than one customer gateway with the same VPN type, IP address, and BGP ASN, specify a unique device name for each customer gateway. An identical request returns information about the existing customer gateway; it doesn't create a new customer gateway.
- HTTP: `POST /` with `Action=CreateCustomerGateway`
- CLI: `aws ec2 create-customer-gateway`
- boto3: `create_customer_gateway` (client `ec2`)
- IAM actions: `ec2:CreateCustomerGateway`, `ec2:CreateTags`

Request (`CreateCustomerGatewayRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BgpAsn` | integer | no |  | For customer gateway devices that support BGP, specify the device's ASN. You must specify either `BgpAsn` or `BgpAsnExtended` when creating the customer gateway. If the ASN is larger than `2,147,483,647`, you must use `BgpAsnExtended`.<br>Default: 65000<br>Valid values: `1` to `2,147,483,647` |
| `PublicIp` | string | no |  | This member has been deprecated. The Internet-routable IP address for the customer gateway's outside interface. The address must be static. |
| `CertificateArn` | string | no |  | The Amazon Resource Name (ARN) for the customer gateway certificate. |
| `Type` | [GatewayType](shapes-3.md#gatewaytype) | yes |  | The type of VPN connection that this customer gateway supports (`ipsec.1`). |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to apply to the customer gateway. |
| `DeviceName` | string | no |  | A name for the customer gateway device.<br>Length Constraints: Up to 255 characters. |
| `IpAddress` | string | no |  | The IP address for the customer gateway device's outside interface. The address must be static. If `OutsideIpAddressType` in your VPN connection options is set to `PrivateIpv4`, you can use an RFC6598 or RFC1918 private IPv4 address. If `OutsideIpAddressType` is set to `Ipv6`, you can use an IPv6 address. |
| `BgpAsnExtended` | long | no |  | For customer gateway devices that support BGP, specify the device's ASN. You must specify either `BgpAsn` or `BgpAsnExtended` when creating the customer gateway. If the ASN is larger than `2,147,483,647`, you must use `BgpAsnExtended`.<br>Valid values: `2,147,483,648` to `4,294,967,295` |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`CreateCustomerGatewayResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CustomerGateway` | [CustomerGateway](shapes-11.md#customergateway) |  | Information about the customer gateway. |

Example from the model (`smithy.api#examples` of `CreateCustomerGateway`, lines 21456-21473 of the model file, verbatim): To create a customer gateway

```json
          {
            "title": "To create a customer gateway",
            "documentation": "This example creates a customer gateway with the specified IP address for its outside interface.",
            "input": {
              "Type": "ipsec.1",
              "PublicIp": "12.1.2.3",
              "BgpAsn": 65534
            },
            "output": {
              "CustomerGateway": {
                "CustomerGatewayId": "cgw-0e11f167",
                "IpAddress": "12.1.2.3",
                "State": "available",
                "Type": "ipsec.1",
                "BgpAsn": "65534"
              }
            }
          }
```

### `CreateDefaultSubnet`

- Creates a default subnet with a size `/20` IPv4 CIDR block in the specified Availability Zone in your default VPC. You can have only one default subnet per Availability Zone. For more information, see [Create a default subnet](https://docs.aws.amazon.com/vpc/latest/userguide/work-with-default-vpc.html#create-default-subnet) in the Amazon VPC User Guide.
- HTTP: `POST /` with `Action=CreateDefaultSubnet`
- CLI: `aws ec2 create-default-subnet`
- boto3: `create_default_subnet` (client `ec2`)
- IAM actions: `ec2:CreateDefaultSubnet`

Request (`CreateDefaultSubnetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityZone` | string | no |  | The Availability Zone in which to create the default subnet.<br>Either `AvailabilityZone` or `AvailabilityZoneId` must be specified, but not both. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Ipv6Native` | boolean | no |  | Indicates whether to create an IPv6 only subnet. If you already have a default subnet for this Availability Zone, you must delete it before you can create an IPv6 only subnet. |
| `AvailabilityZoneId` | string | no |  | The ID of the Availability Zone.<br>Either `AvailabilityZone` or `AvailabilityZoneId` must be specified, but not both. |

Response (`CreateDefaultSubnetResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Subnet` | [Subnet](shapes-12.md#subnet) |  | Information about the subnet. |

### `CreateDefaultVpc`

- Creates a default VPC with a size `/16` IPv4 CIDR block and a default subnet in each Availability Zone. For more information about the components of a default VPC, see [Default VPCs](https://docs.aws.amazon.com/vpc/latest/userguide/default-vpc.html) in the Amazon VPC User Guide. You cannot specify the components of the default VPC yourself.<br>If you deleted your previous default VPC, you can create a default VPC. You cannot have more than one default VPC per Region.
- HTTP: `POST /` with `Action=CreateDefaultVpc`
- CLI: `aws ec2 create-default-vpc`
- boto3: `create_default_vpc` (client `ec2`)
- IAM actions: `ec2:CreateDefaultVpc`

Request (`CreateDefaultVpcRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`CreateDefaultVpcResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Vpc` | [Vpc](shapes-15.md#vpc) |  | Information about the VPC. |

### `CreateDelegateMacVolumeOwnershipTask`

- Delegates ownership of the Amazon EBS root volume for an Apple silicon Mac instance to an administrative user.
- HTTP: `POST /` with `Action=CreateDelegateMacVolumeOwnershipTask`
- CLI: `aws ec2 create-delegate-mac-volume-ownership-task`
- boto3: `create_delegate_mac_volume_ownership_task` (client `ec2`)
- IAM actions: `ec2:CreateDelegateMacVolumeOwnershipTask`, `ec2:CreateTags`

Request (`CreateDelegateMacVolumeOwnershipTaskRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensuring Idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `InstanceId` | string | yes |  | The ID of the Amazon EC2 Mac instance. |
| `MacCredentials` | string | yes | sensitive | Specifies the following credentials:<br>- Internal disk administrative user<br>- Username - Only the default administrative user (`aws-managed-user`) is supported and it is used by default. You can't specify a different administrative user.<br>- Password - If you did not change the default password for `aws-managed-user`, specify the default password, which is blank. Otherwise, specify your password.<br>- Amazon EBS root volume administrative user<br>- Username - If you did not change the default administrative user, specify `ec2-user`. Otherwise, specify the username for your administrative user.<br>- Password - Specify the password for the administrative user.<br>The credentials must be specified in the following JSON format:<br>`{ "internalDiskPassword":"internal-disk-admin_password", "rootVolumeUsername":"root-volume-admin_username", "rootVolumepassword":"root-volume-admin_password" }` |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to assign to the volume ownership delegation task. |

Response (`CreateDelegateMacVolumeOwnershipTaskResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MacModificationTask` | [MacModificationTask](shapes-11.md#macmodificationtask) |  | Information about the volume ownership delegation task. |

### `CreateDhcpOptions`

- Creates a custom set of DHCP options. After you create a DHCP option set, you associate it with a VPC. After you associate a DHCP option set with a VPC, all existing and newly launched instances in the VPC use this set of DHCP options.<br>The following are the individual DHCP options you can specify. For more information, see [DHCP option sets](https://docs.aws.amazon.com/vpc/latest/userguide/VPC_DHCP_Options.html) in the Amazon VPC User Guide.<br>- `domain-name` - If you're using AmazonProvidedDNS in `us-east-1`, specify `ec2.internal`. If you're using AmazonProvidedDNS in any other Region, specify `region.compute.internal`. Otherwise, specify a custom domain name. This value is used to complete unqualified DNS hostnames.<br>Some Linux operating systems accept multiple domain names separated by spaces. However, Windows and other Linux operating systems treat the value as a single domain, which results in unexpected behavior. If your DHCP option set is associated with a VPC that has instances running operating systems that treat the value as a single domain, specify only one domain name.<br>- `domain-name-servers` - The IP addresses of up to four DNS servers, or AmazonProvidedDNS. To specify multiple domain name servers in a single parameter, separate the IP addresses using commas. To have your instances receive custom DNS hostnames as specified in `domain-name`, you must specify a custom DNS server.<br>- `ntp-servers` - The IP addresses of up to eight Network Time Protocol (NTP) servers (four IPv4 addresses and four IPv6 addresses).<br>- `netbios-name-servers` - The IP addresses of up to four NetBIOS name servers.<br>- `netbios-node-type` - The NetBIOS node type (1, 2, 4, or 8). We recommend that you specify 2. Broadcast and multicast are not supported. For more information about NetBIOS node types, see [RFC 2132](https://www.ietf.org/rfc/rfc2132.txt).<br>- `ipv6-address-preferred-lease-time` - A value (in seconds, minutes, hours, or years) for how frequently a running instance with an IPv6 assigned to it goes through DHCPv6 lease renewal. Acceptable values are between 140 and 2147483647 seconds (approximately 68 years). If no value is entered, the default lease time is 140 seconds. If you use long-term addressing for EC2 instances, you can increase the lease time and avoid frequent lease renewal requests. Lease renewal typically occurs when half of the lease time has elapsed.
- HTTP: `POST /` with `Action=CreateDhcpOptions`
- CLI: `aws ec2 create-dhcp-options`
- boto3: `create_dhcp_options` (client `ec2`)
- IAM actions: `ec2:CreateDhcpOptions`, `ec2:CreateTags`

Request (`CreateDhcpOptionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DhcpConfigurations` | list<[NewDhcpConfiguration](shapes-8.md#newdhcpconfiguration)> | yes |  | A DHCP configuration option. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to assign to the DHCP option. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`CreateDhcpOptionsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DhcpOptions` | [DhcpOptions](shapes-11.md#dhcpoptions) |  | A set of DHCP options. |

Example from the model (`smithy.api#examples` of `CreateDhcpOptions`, lines 21747-21779 of the model file, verbatim): To create a DHCP options set

```json
          {
            "title": "To create a DHCP options set",
            "documentation": "This example creates a DHCP options set.",
            "input": {
              "DhcpConfigurations": [
                {
                  "Key": "domain-name-servers",
                  "Values": [
                    "10.2.5.1",
                    "10.2.5.2"
                  ]
                }
              ]
            },
            "output": {
              "DhcpOptions": {
                "DhcpConfigurations": [
                  {
                    "Values": [
                      {
                        "Value": "10.2.5.2"
                      },
                      {
                        "Value": "10.2.5.1"
                      }
                    ],
                    "Key": "domain-name-servers"
                  }
                ],
                "DhcpOptionsId": "dopt-d9070ebb"
              }
            }
          }
```

### `CreateEgressOnlyInternetGateway`

- [IPv6 only] Creates an egress-only internet gateway for your VPC. An egress-only internet gateway is used to enable outbound communication over IPv6 from instances in your VPC to the internet, and prevents hosts outside of your VPC from initiating an IPv6 connection with your instance.
- HTTP: `POST /` with `Action=CreateEgressOnlyInternetGateway`
- CLI: `aws ec2 create-egress-only-internet-gateway`
- boto3: `create_egress_only_internet_gateway` (client `ec2`)
- IAM actions: `ec2:CreateEgressOnlyInternetGateway`, `ec2:CreateTags`

Request (`CreateEgressOnlyInternetGatewayRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `VpcId` | string | yes |  | The ID of the VPC for which to create the egress-only internet gateway. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to assign to the egress-only internet gateway. |

Response (`CreateEgressOnlyInternetGatewayResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ClientToken` | string |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `EgressOnlyInternetGateway` | [EgressOnlyInternetGateway](shapes-11.md#egressonlyinternetgateway) |  | Information about the egress-only internet gateway. |

### `CreateFleet`

- Creates an EC2 Fleet that contains the configuration information for On-Demand Instances and Spot Instances. Instances are launched immediately if there is available capacity.<br>A single EC2 Fleet can include multiple launch specifications that vary by instance type, AMI, Availability Zone, or subnet.<br>For more information, see [EC2 Fleet](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-fleet.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=CreateFleet`
- CLI: `aws ec2 create-fleet`
- boto3: `create_fleet` (client `ec2`)
- IAM actions: `ec2:CreateFleet`, `ec2:CreateTags`

Request (`CreateFleetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you do not specify a client token, a randomly generated token is used for the request to ensure idempotency.<br>For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `SpotOptions` | [SpotOptionsRequest](shapes-10.md#spotoptionsrequest) | no |  | Describes the configuration of Spot Instances in an EC2 Fleet. |
| `OnDemandOptions` | [OnDemandOptionsRequest](shapes-8.md#ondemandoptionsrequest) | no |  | Describes the configuration of On-Demand Instances in an EC2 Fleet. |
| `ReservedCapacityOptions` | [ReservedCapacityOptionsRequest](shapes-9.md#reservedcapacityoptionsrequest) | no |  | Defines EC2 Fleet preferences for utilizing reserved capacity when DefaultTargetCapacityType is set to `reserved-capacity`.<br>Supported only for fleets of type `instant`. |
| `ExcessCapacityTerminationPolicy` | [FleetExcessCapacityTerminationPolicy](shapes-3.md#fleetexcesscapacityterminationpolicy) | no |  | Indicates whether running instances should be terminated if the total target capacity of the EC2 Fleet is decreased below the current size of the EC2 Fleet.<br>Supported only for fleets of type `maintain`. |
| `LaunchTemplateConfigs` | list<[FleetLaunchTemplateConfigRequest](shapes-14.md#fleetlaunchtemplateconfigrequest)> | yes | length 0..50 | The configuration for the EC2 Fleet. |
| `TargetCapacitySpecification` | [TargetCapacitySpecificationRequest](shapes-12.md#targetcapacityspecificationrequest) | yes |  | The number of units to request. |
| `TerminateInstancesWithExpiration` | boolean | no |  | Indicates whether running instances should be terminated when the EC2 Fleet expires. |
| `Type` | [FleetType](shapes-3.md#fleettype) | no |  | The fleet type. The default value is `maintain`.<br>- `maintain` - The EC2 Fleet places an asynchronous request for your desired capacity, and continues to maintain your desired Spot capacity by replenishing interrupted Spot Instances.<br>- `request` - The EC2 Fleet places an asynchronous one-time request for your desired capacity, but does submit Spot requests in alternative capacity pools if Spot capacity is unavailable, and does not maintain Spot capacity if Spot Instances are interrupted.<br>- `instant` - The EC2 Fleet places a synchronous one-time request for your desired capacity, and returns errors for any instances that could not be launched.<br>For more information, see [EC2 Fleet request types](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-fleet-request-type.html) in the Amazon EC2 User Guide. |
| `ValidFrom` | timestamp | no |  | The start date and time of the request, in UTC format (for example, YYYY-MM-DDTHH:MM:SSZ). The default is to start fulfilling the request immediately. |
| `ValidUntil` | timestamp | no |  | The end date and time of the request, in UTC format (for example, YYYY-MM-DDTHH:MM:SSZ). At this point, no new EC2 Fleet requests are placed or able to fulfill the request. If no value is specified, the request remains until you cancel it. |
| `ReplaceUnhealthyInstances` | boolean | no |  | Indicates whether EC2 Fleet should replace unhealthy Spot Instances. Supported only for fleets of type `maintain`. For more information, see [EC2 Fleet health checks](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/manage-ec2-fleet.html#ec2-fleet-health-checks) in the Amazon EC2 User Guide. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The key-value pair for tagging the EC2 Fleet request on creation. For more information, see [Tag your resources](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Using_Tags.html#tag-resources).<br>If the fleet type is `instant`, specify a resource type of `fleet` to tag the fleet, `instance` to tag the instances at launch, `volume` to tag the volumes at launch, or `network-interface` to tag the network interfaces at launch.<br>If the fleet type is `maintain` or `request`, specify a resource type of `fleet` to tag the fleet. You cannot specify a resource type of `instance`, `volume`, or `network-interface`. To tag instances at launch, specify the tags in a [launch template](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-launch-templates.html#create-launch-template). |
| `Context` | string | no |  | Reserved. |

Response (`CreateFleetResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FleetId` | string |  | The ID of the EC2 Fleet. |
| `Errors` | list<[CreateFleetError](shapes-14.md#createfleeterror)> |  | Information about the instances that could not be launched by the fleet. Supported only for fleets of type `instant`. |
| `Instances` | list<[CreateFleetInstance](shapes-14.md#createfleetinstance)> |  | Information about the instances that were launched by the fleet. Supported only for fleets of type `instant`. |

### `CreateFlowLogs`

- Creates one or more flow logs to capture information about IP traffic for a specific network interface, subnet, or VPC.<br>Flow log data for a monitored network interface is recorded as flow log records, which are log events consisting of fields that describe the traffic flow. For more information, see [Flow log records](https://docs.aws.amazon.com/vpc/latest/userguide/flow-log-records.html) in the Amazon VPC User Guide.<br>When publishing to CloudWatch Logs, flow log records are published to a log group, and each network interface has a unique log stream in the log group. When publishing to Amazon S3, flow log records for all of the monitored network interfaces are published to a single log file object that is stored in the specified bucket.<br>For more information, see [VPC Flow Logs](https://docs.aws.amazon.com/vpc/latest/userguide/flow-logs.html) in the Amazon VPC User Guide.
- HTTP: `POST /` with `Action=CreateFlowLogs`
- CLI: `aws ec2 create-flow-logs`
- boto3: `create_flow_logs` (client `ec2`)
- IAM actions: `ec2:CreateFlowLogs`, `ec2:CreateTags`, `iam:PassRole`

Request (`CreateFlowLogsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [How to ensure idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |
| `DeliverLogsPermissionArn` | string | no |  | The ARN of the IAM role that allows Amazon EC2 to publish flow logs to the log destination.<br>This parameter is required if the destination type is `cloud-watch-logs`, or if the destination type is `kinesis-data-firehose` and the delivery stream and the resources to monitor are in different accounts. |
| `DeliverCrossAccountRole` | string | no |  | The ARN of the IAM role that allows Amazon EC2 to publish flow logs across accounts. |
| `LogGroupName` | string | no |  | The name of a new or existing CloudWatch Logs log group where Amazon EC2 publishes your flow logs.<br>This parameter is valid only if the destination type is `cloud-watch-logs`. |
| `ResourceIds` | list<string> | yes |  | The IDs of the resources to monitor. For example, if the resource type is `VPC`, specify the IDs of the VPCs.<br>Constraints: Maximum of 25 for transit gateway resource types. Maximum of 300 for the other resource types. |
| `ResourceType` | [FlowLogsResourceType](shapes-3.md#flowlogsresourcetype) | yes |  | The type of resource to monitor. |
| `TrafficType` | [TrafficType](shapes-12.md#traffictype) | no |  | The type of traffic to monitor (accepted traffic, rejected traffic, or all traffic). This parameter is not supported for transit gateway or Cloud WAN resource types. It is required for the other resource types. |
| `LogDestinationType` | [LogDestinationType](shapes-7.md#logdestinationtype) | no |  | The type of destination for the flow log data.<br>Default: `cloud-watch-logs` |
| `LogDestination` | string | no |  | The destination for the flow log data. The meaning of this parameter depends on the destination type.<br>- If the destination type is `cloud-watch-logs`, specify the ARN of a CloudWatch Logs log group. For example:<br>arn:aws:logs:region:account_id:log-group:my_group<br>Alternatively, use the `LogGroupName` parameter.<br>- If the destination type is `s3`, specify the ARN of an S3 bucket. For example:<br>arn:aws:s3:::my_bucket/my_subfolder/<br>The subfolder is optional. Note that you can't use `AWSLogs` as a subfolder name.<br>- If the destination type is `kinesis-data-firehose`, specify the ARN of a Kinesis Data Firehose delivery stream. For example:<br>arn:aws:firehose:region:account_id:deliverystream:my_stream |
| `LogFormat` | string | no |  | The fields to include in the flow log record. List the fields in the order in which they should appear. If you omit this parameter, the flow log is created using the default format. If you specify this parameter, you must include at least one field. For more information about the available fields, see [Flow log records](https://docs.aws.amazon.com/vpc/latest/userguide/flow-log-records.html) in the Amazon VPC User Guide, [Transit Gateway Flow Log records](https://docs.aws.amazon.com/vpc/latest/tgw/tgw-flow-logs.html#flow-log-records) in the Amazon Web Services Transit Gateway Guide, or [Cloud WAN Flow Log records](https://docs.aws.amazon.com/network-manager/latest/cloudwan/cwan-flow-logs.html) in the Amazon Web Services Cloud WAN User Guide.<br>Specify the fields using the `${field-id}` format, separated by spaces. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to apply to the flow logs. |
| `MaxAggregationInterval` | integer | no |  | The maximum interval of time during which a flow of packets is captured and aggregated into a flow log record. The possible values are 60 seconds (1 minute) or 600 seconds (10 minutes). This parameter must be 60 seconds for transit gateway and Cloud WAN resource types.<br>When a network interface is attached to a [Nitro-based instance](https://docs.aws.amazon.com/ec2/latest/instancetypes/ec2-nitro-instances.html), the aggregation interval is always 60 seconds or less, regardless of the value that you specify.<br>Default: 600 |
| `DestinationOptions` | [DestinationOptionsRequest](shapes-2.md#destinationoptionsrequest) | no |  | The destination options. |
| `TagFieldSpecifications` | list<[TagFieldSpecificationRequest](shapes-12.md#tagfieldspecificationrequest)> | no | length 1..3 | The tag configuration associated with the Flow Logs Amazon EC2 Tags feature fields in your custom log format. |

Response (`CreateFlowLogsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ClientToken` | string |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `FlowLogIds` | list<string> |  | The IDs of the flow logs. |
| `Unsuccessful` | list<[UnsuccessfulItem](shapes-13.md#unsuccessfulitem)> |  | Information about the flow logs that could not be created successfully. |

### `CreateFpgaImage`

- Creates an Amazon FPGA Image (AFI) from the specified design checkpoint (DCP).<br>The create operation is asynchronous. To verify that the AFI was successfully created and is ready for use, check the output logs.<br>An AFI contains the FPGA bitstream that is ready to download to an FPGA. You can securely deploy an AFI on multiple FPGA-accelerated instances. For more information, see the [Amazon Web Services FPGA Hardware Development Kit](https://github.com/aws/aws-fpga/).
- HTTP: `POST /` with `Action=CreateFpgaImage`
- CLI: `aws ec2 create-fpga-image`
- boto3: `create_fpga_image` (client `ec2`)
- IAM actions: `ec2:CreateFpgaImage`, `ec2:CreateTags`

Request (`CreateFpgaImageRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `InputStorageLocation` | [StorageLocation](shapes-10.md#storagelocation) | yes |  | The location of the encrypted design checkpoint in Amazon S3. The input must be a tarball. |
| `LogsStorageLocation` | [StorageLocation](shapes-10.md#storagelocation) | no |  | The location in Amazon S3 for the output logs. |
| `Description` | string | no |  | A description for the AFI. |
| `Name` | string | no |  | A name for the AFI. |
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensuring Idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to apply to the FPGA image during creation. |

Response (`CreateFpgaImageResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FpgaImageId` | string |  | The FPGA image identifier (AFI ID). |
| `FpgaImageGlobalId` | string |  | The global FPGA image identifier (AGFI ID). |

### `CreateImage`

- Creates an Amazon EBS-backed AMI from an Amazon EBS-backed instance that is either running or stopped.<br>If you customized your instance with instance store volumes or Amazon EBS volumes in addition to the root device volume, the new AMI contains block device mapping information for those volumes. When you launch an instance from this new AMI, the instance automatically launches with those additional volumes.<br>The location of the source instance determines where you can create the snapshots of the AMI:<br>- If the source instance is in a Region, you must create the snapshots in the same Region as the instance.<br>- If the source instance is in a Local Zone, you can create the snapshots in the same Local Zone or in its parent Region.<br>- If the source instance is on an Outpost that supports local snapshots, you can create the snapshots on the same Outpost or in the parent Region of that Outpost. In this case, you must use the `SnapshotLocation` parameter to specify where to create the snapshots.<br>For more information, see [Create an Amazon EBS-backed AMI](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/creating-an-ami-ebs.html) in the Amazon Elastic Compute Cloud User Guide.
- HTTP: `POST /` with `Action=CreateImage`
- CLI: `aws ec2 create-image`
- boto3: `create_image` (client `ec2`)
- IAM actions: `ec2:CreateImage`, `ec2:CreateTags`

Request (`CreateImageRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to apply to the AMI and snapshots on creation. You can tag the AMI, the snapshots, or both.<br>- To tag the AMI, the value for `ResourceType` must be `image`.<br>- To tag the snapshots that are created of the root volume and of other Amazon EBS volumes that are attached to the instance, the value for `ResourceType` must be `snapshot`. The same tag is applied to all of the snapshots that are created.<br>If you specify other values for `ResourceType`, the request fails.<br>To tag an AMI or snapshot after it has been created, see [CreateTags](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateTags.html). |
| `SnapshotLocation` | [SnapshotLocationEnum](shapes-10.md#snapshotlocationenum) | no |  | Note:<br>Only supported for instances in Local Zones and for instances on Outposts that support local snapshots. If the source instance is not in one of these locations, omit this parameter.<br>The Amazon S3 location where the snapshots will be stored.<br>- To create local snapshots in the same Local Zone or on the same Outpost as the source instance, specify `local`.<br>- To create regional snapshots in the parent Region of the Local Zone or Outpost, specify `regional`.<br>If the source instance is in a Local Zone and you omit this parameter, regional snapshots are created in the parent Region of the Local Zone.<br>If the source instance is on an Outpost that supports local snapshots, this parameter is required. If you omit it, the request fails with an `InvalidParameterValue` error.<br>Default: `regional` (for instances in Local Zones only) |
| `BootModeOverride` | [BootModeOverrideValues](shapes-1.md#bootmodeoverridevalues) | no |  | The boot mode of the new image, which overrides the default boot mode. By default, if you do not specify this parameter, the new image inherits the `boot-mode` from the source instance.<br>A value of `uefi` indicates that the image only supports UEFI boot mode. You can specify this parameter only if the `current-instance-boot-mode` of the source instance is `uefi`. To find the `boot-mode` or `current-instance-boot-mode` of an instance, see [DescribeInstances](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DescribeInstances.html).<br>Note:<br>The operating system contained in the AMI must be configured to support the specified boot mode.<br>For more information, see [Instance launch behavior with Amazon EC2 boot modes](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ami-boot.html) in the Amazon EC2 User Guide. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `InstanceId` | string | yes |  | The ID of the instance. |
| `Name` | string | yes | length 3..128 | A name for the new image.<br>Constraints: 3-128 alphanumeric characters, parentheses (()), square brackets ([]), spaces ( ), periods (.), slashes (/), dashes (-), single quotes ('), at-signs (@), or underscores(\_) |
| `Description` | string | no | length 0..255 | A description for the new image. |
| `NoReboot` | boolean | no |  | Indicates whether or not the instance should be automatically rebooted before creating the image. Specify one of the following values:<br>- `true` - The instance is not rebooted before creating the image. This creates crash-consistent snapshots that include only the data that has been written to the volumes at the time the snapshots are created. Buffered data and data in memory that has not yet been written to the volumes is not included in the snapshots.<br>- `false` - The instance is rebooted before creating the image. This ensures that all buffered data and data in memory is written to the volumes before the snapshots are created.<br>Default: `false` |
| `BlockDeviceMappings` | list<[BlockDeviceMapping](shapes-14.md#blockdevicemapping)> | no |  | The block device mappings.<br>When using the CreateImage action:<br>- You can't change the volume size using the VolumeSize parameter. If you want a different volume size, you must first change the volume size of the source instance.<br>- You can't modify the encryption status of existing volumes or snapshots. To create an AMI with volumes or snapshots that have a different encryption status (for example, where the source volume and snapshots are unencrypted, and you want to create an AMI with encrypted volumes or snapshots), copy the image instead.<br>- The only option that can be changed for existing mappings or snapshots is `DeleteOnTermination`. |

Response (`CreateImageResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ImageId` | string |  | The ID of the new AMI. |

### `CreateImageUsageReport`

- Creates a report that shows how your image is used across other Amazon Web Services accounts. The report provides visibility into which accounts are using the specified image, and how many resources (EC2 instances, EC2 launch templates, Image Builder image recipes, or Image Builder container recipes) are referencing it.<br>For more information, see [View your AMI usage](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/your-ec2-ami-usage.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=CreateImageUsageReport`
- CLI: `aws ec2 create-image-usage-report`
- boto3: `create_image_usage_report` (client `ec2`)
- IAM actions: `ec2:CreateImageUsageReport`, `ec2:CreateTags`

Request (`CreateImageUsageReportRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImageId` | string | yes |  | The ID of the image to report on. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `ResourceTypes` | list<[ImageUsageResourceTypeRequest](shapes-4.md#imageusageresourcetyperequest)> | yes |  | The resource types to include in the report. |
| `AccountIds` | list<string> | no | length 0..200 | The Amazon Web Services account IDs to include in the report. To include all accounts, omit this parameter. |
| `ClientToken` | string | no | length 0..128 | A unique, case-sensitive identifier that you provide to ensure idempotency of the request. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to apply to the report on creation. The `ResourceType` must be set to `image-usage-report`; any other value will cause the report creation to fail.<br>To tag a report after it has been created, see [CreateTags](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateTags.html). |

Response (`CreateImageUsageReportResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReportId` | string |  | The ID of the report. |

### `CreateInstanceConnectEndpoint`

- Creates an EC2 Instance Connect Endpoint.<br>An EC2 Instance Connect Endpoint allows you to connect to an instance, without requiring the instance to have a public IPv4 or public IPv6 address. For more information, see [Connect to your instances using EC2 Instance Connect Endpoint](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Connect-using-EC2-Instance-Connect-Endpoint.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=CreateInstanceConnectEndpoint`
- CLI: `aws ec2 create-instance-connect-endpoint`
- boto3: `create_instance_connect_endpoint` (client `ec2`)
- IAM actions: `ec2:CreateInstanceConnectEndpoint`, `ec2:CreateTags`

Request (`CreateInstanceConnectEndpointRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `SubnetId` | string | yes |  | The ID of the subnet in which to create the EC2 Instance Connect Endpoint. |
| `SecurityGroupIds` | list<string> | no | length 0..16 | One or more security groups to associate with the endpoint. If you don't specify a security group, the default security group for your VPC will be associated with the endpoint. |
| `PreserveClientIp` | boolean | no |  | Indicates whether the client IP address is preserved as the source. The following are the possible values.<br>- `true` - Use the client IP address as the source.<br>- `false` - Use the network interface IP address as the source.<br>Note:<br>`PreserveClientIp` is only supported on IPv4 EC2 Instance Connect Endpoints. To use `PreserveClientIp`, the value for `IpAddressType` must be `ipv4`.<br>Default: `false` |
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to apply to the EC2 Instance Connect Endpoint during creation. |
| `IpAddressType` | [IpAddressType](shapes-6.md#ipaddresstype) | no |  | The IP address type of the endpoint.<br>If no value is specified, the default value is determined by the IP address type of the subnet:<br>- `dualstack` - If the subnet has both IPv4 and IPv6 CIDRs<br>- `ipv4` - If the subnet has only IPv4 CIDRs<br>- `ipv6` - If the subnet has only IPv6 CIDRs<br>Note:<br>`PreserveClientIp` is only supported on IPv4 EC2 Instance Connect Endpoints. To use `PreserveClientIp`, the value for `IpAddressType` must be `ipv4`. |

Response (`CreateInstanceConnectEndpointResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InstanceConnectEndpoint` | [Ec2InstanceConnectEndpoint](shapes-11.md#ec2instanceconnectendpoint) |  | Information about the EC2 Instance Connect Endpoint. |
| `ClientToken` | string |  | Unique, case-sensitive idempotency token provided by the client in the the request. |

### `CreateInstanceEventWindow`

- Creates an event window in which scheduled events for the associated Amazon EC2 instances can run.<br>You can define either a set of time ranges or a cron expression when creating the event window, but not both. All event window times are in UTC.<br>You can create up to 200 event windows per Amazon Web Services Region.<br>When you create the event window, targets (instance IDs, Dedicated Host IDs, or tags) are not yet associated with it. To ensure that the event window can be used, you must associate one or more targets with it by using the AssociateInstanceEventWindow API.<br>Important:<br>Event windows are applicable only for scheduled events that stop, reboot, or terminate instances.<br>Event windows are not applicable for:<br>- Expedited scheduled events and network maintenance events.<br>- Unscheduled maintenance such as AutoRecovery and unplanned reboots.<br>For more information, see [Define event windows for scheduled events](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/event-windows.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=CreateInstanceEventWindow`
- CLI: `aws ec2 create-instance-event-window`
- boto3: `create_instance_event_window` (client `ec2`)
- IAM actions: `ec2:CreateInstanceEventWindow`, `ec2:CreateTags`

Request (`CreateInstanceEventWindowRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Name` | string | no |  | The name of the event window. |
| `TimeRanges` | list<[InstanceEventWindowTimeRangeRequest](shapes-15.md#instanceeventwindowtimerangerequest)> | no |  | The time range for the event window. If you specify a time range, you can't specify a cron expression. |
| `CronExpression` | string | no |  | The cron expression for the event window, for example, `* 0-4,20-23 * * 1,5`. If you specify a cron expression, you can't specify a time range.<br>Constraints:<br>- Only hour and day of the week values are supported.<br>- For day of the week values, you can specify either integers `0` through `6`, or alternative single values `SUN` through `SAT`.<br>- The minute, month, and year must be specified by `*`.<br>- The hour value must be one or a multiple range, for example, `0-4` or `0-4,20-23`.<br>- Each hour range must be >= 2 hours, for example, `0-2` or `20-23`.<br>- The event window must be >= 4 hours. The combined total time ranges in the event window must be >= 4 hours.<br>For more information about cron expressions, see [cron](https://en.wikipedia.org/wiki/Cron) on the Wikipedia website. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to apply to the event window. |

Response (`CreateInstanceEventWindowResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InstanceEventWindow` | [InstanceEventWindow](shapes-15.md#instanceeventwindow) |  | Information about the event window. |

### `CreateInstanceExportTask`

- Exports a running or stopped instance to an Amazon S3 bucket.<br>For information about the prerequisites for your Amazon S3 bucket, supported operating systems, image formats, and known limitations for the types of instances you can export, see [Exporting an instance as a VM Using VM Import/Export](https://docs.aws.amazon.com/vm-import/latest/userguide/vmexport.html) in the VM Import/Export User Guide.
- HTTP: `POST /` with `Action=CreateInstanceExportTask`
- CLI: `aws ec2 create-instance-export-task`
- boto3: `create_instance_export_task` (client `ec2`)
- IAM actions: `ec2:CreateInstanceExportTask`, `ec2:CreateTags`

Request (`CreateInstanceExportTaskRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to apply to the export instance task during creation. |
| `Description` | string | no |  | A description for the conversion task or the resource being exported. The maximum length is 255 characters. |
| `InstanceId` | string | yes |  | The ID of the instance. |
| `TargetEnvironment` | [ExportEnvironment](shapes-3.md#exportenvironment) | yes |  | The target virtualization environment. |
| `ExportToS3Task` | [ExportToS3TaskSpecification](shapes-3.md#exporttos3taskspecification) | yes |  | The format and location for an export instance task. |

Response (`CreateInstanceExportTaskResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ExportTask` | [ExportTask](shapes-11.md#exporttask) |  | Information about the export instance task. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ec2/service/2016-11-15/ec2-2016-11-15.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ec2.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/ec2/2016-11-15/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Deprecated: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ec2/service/2016-11-15/ec2-2016-11-15.json (retrieved 2026-11-30) states for `BundleInstance` "BundleInstance is no longer supported. To create an AMI, use CreateImage instead." (replacement: `CreateImage`, https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateImage.html).
- Deprecated: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ec2/service/2016-11-15/ec2-2016-11-15.json (retrieved 2026-11-30) states for `CancelBundleTask` "CancelBundleTask is no longer supported because BundleInstance, the operation it cancels, is no longer supported."
- Deprecated: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ec2/service/2016-11-15/ec2-2016-11-15.json (retrieved 2026-11-30) states for `CopySnapshot` parameters `DestinationRegion` and `PresignedUrl` "Deprecated."
- Deprecated: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ec2/service/2016-11-15/ec2-2016-11-15.json (retrieved 2026-11-30) states for `CreateCapacityReservation` parameter `EphemeralStorage` "Deprecated."
- Deprecated: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ec2/service/2016-11-15/ec2-2016-11-15.json (retrieved 2026-11-30) states for `CreateCustomerGateway` parameter `PublicIp` "This member has been deprecated." (the model does not name a replacement).
- Source inconsistency: the two `smithy.api#examples` of `CancelSpotFleetRequests` in the model (lines 13557-13575 and 13576-13594 of the model file) pair `TerminateInstances` with `CurrentSpotFleetRequestState` the opposite way round from the operation description (terminating the instances gives `cancelled_terminating`, instances that keep running give `cancelled_running`): the `TerminateInstances: true` example shows `cancelled_running` and the `TerminateInstances: false` example shows `cancelled_terminating`. The examples are transcribed verbatim from api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`.
- Not published (counts for the whole service): the Service Authorization Reference JSON maps 5 operation(s) of this service to IAM actions that the documentation does not map (shown as "not listed"). The JSON states no license, so it is used only for a local cross-check and nothing from it is shown.
- Source: https://docs.aws.amazon.com/cli/latest/reference/ec2/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
