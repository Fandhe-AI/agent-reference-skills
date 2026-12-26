---
source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/ec2/service/2016-11-15/ec2-2016-11-15.json
---

# Amazon Elastic Compute Cloud data types (ec2) (part 2/15)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `ec2`.

Snippet taken from https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/ec2/service/2016-11-15/ec2-2016-11-15.json#L19282-L19292 (shape `ConnectionNotificationType`, lines 19282-19292 of the model file, verbatim):

```json
    "com.amazonaws.ec2#ConnectionNotificationType": {
      "type": "enum",
      "members": {
        "Topic": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "Topic"
          }
        }
      }
    },
```

## Options / Props

### AuthorizationRule

- Kind: structure
- Information about an authorization rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientVpnEndpointId` | string | no |  | The ID of the Client VPN endpoint with which the authorization rule is associated. |
| `Description` | string | no |  | A brief description of the authorization rule. |
| `GroupId` | string | no |  | The ID of the Active Directory group to which the authorization rule grants access. |
| `AccessAll` | boolean | no |  | Indicates whether the authorization rule grants access to all clients. |
| `DestinationCidr` | string | no |  | The IPv4 address range, in CIDR notation, of the network to which the authorization rule applies. |
| `Status` | [ClientVpnAuthorizationRuleStatus](shapes-2.md#clientvpnauthorizationrulestatus) | no |  | The current state of the authorization rule. |

### CapacityBlockExtensionOffering

- Kind: structure
- The recommended Capacity Block extension that fits your search requirements.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapacityBlockExtensionOfferingId` | string | no |  | The ID of the Capacity Block extension offering. |
| `InstanceType` | string | no |  | The instance type of the Capacity Block that will be extended. |
| `InstanceCount` | integer | no |  | The number of instances in the Capacity Block extension offering. |
| `AvailabilityZone` | string | no |  | The Availability Zone of the Capacity Block that will be extended. |
| `AvailabilityZoneId` | string | no |  | The Availability Zone ID of the Capacity Block that will be extended. |
| `StartDate` | timestamp | no |  | The start date of the Capacity Block that will be extended. |
| `CapacityBlockExtensionStartDate` | timestamp | no |  | The date and time at which the Capacity Block extension will start. This date is also the same as the end date of the Capacity Block that will be extended. |
| `CapacityBlockExtensionEndDate` | timestamp | no |  | The date and time at which the Capacity Block extension expires. When a Capacity Block expires, the reserved capacity is released and you can no longer launch instances into it. The Capacity Block's state changes to `expired` when it reaches its end date |
| `CapacityBlockExtensionDurationHours` | integer | no |  | The amount of time of the Capacity Block extension offering in hours. |
| `UpfrontFee` | string | no |  | The total price of the Capacity Block extension offering, to be paid up front. |
| `CurrencyCode` | string | no |  | The currency of the payment for the Capacity Block extension offering. |
| `Tenancy` | [CapacityReservationTenancy](shapes-2.md#capacityreservationtenancy) | no |  | Indicates the tenancy of the Capacity Block extension offering. A Capacity Block can have one of the following tenancy settings:<br>- `default` - The Capacity Block is created on hardware that is shared with other Amazon Web Services accounts.<br>- `dedicated` - The Capacity Block is created on single-tenant hardware that is dedicated to a single Amazon Web Services account. |
| `ZoneType` | string | no |  | The type of zone where the Capacity Block extension offering is available. |

### CapacityBlockOffering

- Kind: structure
- The recommended Capacity Block that fits your search requirements.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapacityBlockOfferingId` | string | no |  | The ID of the Capacity Block offering. |
| `InstanceType` | string | no |  | The instance type of the Capacity Block offering. |
| `AvailabilityZone` | string | no |  | The Availability Zone of the Capacity Block offering. |
| `InstanceCount` | integer | no |  | The number of instances in the Capacity Block offering. |
| `StartDate` | timestamp | no |  | The start date of the Capacity Block offering. |
| `EndDate` | timestamp | no |  | The end date of the Capacity Block offering. |
| `CapacityBlockDurationHours` | integer | no |  | The number of hours (in addition to `capacityBlockDurationMinutes`) for the duration of the Capacity Block reservation. For example, if a Capacity Block starts at 04:55 and ends at 11:30, the hours field would be 6. |
| `UpfrontFee` | string | no |  | The total price to be paid up front. |
| `CurrencyCode` | string | no |  | The currency of the payment for the Capacity Block. |
| `Tenancy` | [CapacityReservationTenancy](shapes-2.md#capacityreservationtenancy) | no |  | The tenancy of the Capacity Block. |
| `UltraserverType` | string | no |  | The EC2 UltraServer type of the Capacity Block offering. |
| `UltraserverCount` | integer | no |  | The number of EC2 UltraServers in the offering. |
| `CapacityBlockDurationMinutes` | integer | no |  | The number of minutes (in addition to `capacityBlockDurationHours`) for the duration of the Capacity Block reservation. For example, if a Capacity Block starts at 08:55 and ends at 11:30, the minutes field would be 35. |
| `ZoneType` | string | no |  | The type of zone where the Capacity Block offering is available. |
| `CapacityBlockOfferingSegments` | list<[CapacityBlockOfferingSegment](shapes-1.md#capacityblockofferingsegment)> | no | length 0..10 | The individual segments that compose the Capacity Block offering. Each segment describes a distinct block of capacity with its own Availability Zone, instance type, schedule, and pricing. |

### CapacityBlockStatus

- Kind: structure
- Describes the availability of capacity for a Capacity Block.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapacityBlockId` | string | no |  | The ID of the Capacity Block. |
| `InterconnectStatus` | [CapacityBlockInterconnectStatus](shapes-1.md#capacityblockinterconnectstatus) | no |  | The status of the high-bandwidth accelerator interconnect. Possible states include:<br>- `ok` the accelerator interconnect is healthy.<br>- `impaired` - accelerator interconnect communication is impaired.<br>- `insufficient-data` - insufficient data to determine accelerator interconnect status. |
| `TotalCapacity` | integer | no |  | The combined amount of `Available` and `Unavailable` capacity in the Capacity Block. |
| `TotalAvailableCapacity` | integer | no |  | The remaining capacity. Indicates the number of resources that can be launched into the Capacity Block. |
| `TotalUnavailableCapacity` | integer | no |  | The unavailable capacity. Indicates the instance capacity that is unavailable for use due to a system status check failure. |
| `CapacityReservationStatuses` | list<[CapacityReservationStatus](shapes-2.md#capacityreservationstatus)> | no |  | The availability of capacity for the Capacity Block reservations. |

### CapacityReservationBillingRequest

- Kind: structure
- Information about a request to assign billing of the unused capacity of a Capacity Reservation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapacityReservationId` | string | no |  | The ID of the Capacity Reservation. |
| `RequestedBy` | string | no |  | The ID of the Amazon Web Services account that initiated the request. |
| `UnusedReservationBillingOwnerId` | string | no | length 12..12; pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account to which the request was sent. |
| `LastUpdateTime` | timestamp | no |  | The date and time, in UTC time format, at which the request was initiated. |
| `Status` | [CapacityReservationBillingRequestStatus](shapes-1.md#capacityreservationbillingrequeststatus) | no |  | The status of the request. For more information, see [View billing assignment requests for a shared Amazon EC2 Capacity Reservation](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/view-billing-transfers.html). |
| `StatusMessage` | string | no |  | Information about the status. |
| `CapacityReservationInfo` | [CapacityReservationInfo](shapes-2.md#capacityreservationinfo) | no |  | Information about the Capacity Reservation. |

### CapacityReservationInfo

- Kind: structure
- Information about a Capacity Reservation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceType` | string | no |  | The instance type for the Capacity Reservation. |
| `AvailabilityZone` | string | no |  | The Availability Zone for the Capacity Reservation. |
| `Tenancy` | [CapacityReservationTenancy](shapes-2.md#capacityreservationtenancy) | no |  | The tenancy of the Capacity Reservation. |
| `AvailabilityZoneId` | string | no |  | The ID of the Availability Zone. |

### CapacityReservationInstancePlatform

- Kind: enum

| Value | Description |
|---|---|
| `Linux/UNIX` |  |
| `Red Hat Enterprise Linux` |  |
| `SUSE Linux` |  |
| `Windows` |  |
| `Windows with SQL Server` |  |
| `Windows with SQL Server Enterprise` |  |
| `Windows with SQL Server Standard` |  |
| `Windows with SQL Server Web` |  |
| `Linux with SQL Server Standard` |  |
| `Linux with SQL Server Web` |  |
| `Linux with SQL Server Enterprise` |  |
| `RHEL with SQL Server Standard` |  |
| `RHEL with SQL Server Enterprise` |  |
| `RHEL with SQL Server Web` |  |
| `RHEL with HA` |  |
| `RHEL with HA and SQL Server Standard` |  |
| `RHEL with HA and SQL Server Enterprise` |  |
| `Ubuntu Pro` |  |

### CapacityReservationLaunchStatus

- Kind: enum

| Value | Description |
|---|---|
| `launchable` |  |
| `unlaunchable` |  |

### CapacityReservationModificationQuoteState

- Kind: enum

| Value | Description |
|---|---|
| `active` |  |
| `expired` |  |

### CapacityReservationPreference

- Kind: enum

| Value | Description |
|---|---|
| `capacity-reservations-only` |  |
| `open` |  |
| `none` |  |

### CapacityReservationSpecification

- Kind: structure
- Describes an instance's Capacity Reservation targeting option.<br>Use the `CapacityReservationPreference` parameter to configure the instance to run as an On-Demand Instance, to run in any `open` Capacity Reservation that has matching attributes, or to run only in a Capacity Reservation or Capacity Reservation group. Use the `CapacityReservationTarget` parameter to explicitly target a specific Capacity Reservation or a Capacity Reservation group.<br>You can only specify `CapacityReservationPreference` and `CapacityReservationTarget` if the `CapacityReservationPreference` is `capacity-reservations-only`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapacityReservationPreference` | [CapacityReservationPreference](shapes-2.md#capacityreservationpreference) | no |  | Indicates the instance's Capacity Reservation preferences. Possible preferences include:<br>- `capacity-reservations-only` - The instance will only run in a Capacity Reservation or Capacity Reservation group. If capacity isn't available, the instance will fail to launch.<br>- `open` - The instance can run in any `open` Capacity Reservation that has matching attributes (instance type, platform, Availability Zone, and tenancy). If capacity isn't available, the instance runs as an On-Demand Instance.<br>- `none` - The instance doesn't run in a Capacity Reservation even if one is available. The instance runs as an On-Demand Instance. |
| `CapacityReservationTarget` | [CapacityReservationTarget](shapes-2.md#capacityreservationtarget) | no |  | Information about the target Capacity Reservation or Capacity Reservation group. |

### CapacityReservationSpecificationResponse

- Kind: structure
- Describes the instance's Capacity Reservation targeting preferences. The action returns the `capacityReservationPreference` response element if the instance is configured to run in On-Demand capacity, or if it is configured in run in any `open` Capacity Reservation that has matching attributes (instance type, platform, Availability Zone). The action returns the `capacityReservationTarget` response element if the instance explicily targets a specific Capacity Reservation or Capacity Reservation group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapacityReservationPreference` | [CapacityReservationPreference](shapes-2.md#capacityreservationpreference) | no |  | Describes the instance's Capacity Reservation preferences. Possible preferences include:<br>- `open` - The instance can run in any `open` Capacity Reservation that has matching attributes (instance type, platform, Availability Zone).<br>- `none` - The instance avoids running in a Capacity Reservation even if one is available. The instance runs in On-Demand capacity. |
| `CapacityReservationTarget` | [CapacityReservationTargetResponse](shapes-2.md#capacityreservationtargetresponse) | no |  | Information about the targeted Capacity Reservation or Capacity Reservation group. |

### CapacityReservationState

- Kind: enum

| Value | Description |
|---|---|
| `active` |  |
| `expired` |  |
| `cancelled` |  |
| `pending` |  |
| `failed` |  |
| `scheduled` |  |
| `payment-pending` |  |
| `payment-failed` |  |
| `assessing` |  |
| `delayed` |  |
| `unsupported` |  |
| `cancelling` |  |
| `unavailable` |  |

### CapacityReservationStatus

- Kind: structure
- Describes the availability of capacity for a Capacity Reservation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapacityReservationId` | string | no |  | The ID of the Capacity Reservation. |
| `TotalCapacity` | integer | no |  | The combined amount of `Available` and `Unavailable` capacity in the Capacity Reservation. |
| `TotalAvailableCapacity` | integer | no |  | The remaining capacity. Indicates the amount of resources that can be launched into the Capacity Reservation. |
| `TotalUnavailableCapacity` | integer | no |  | The used capacity. Indicates that the capacity is in use by resources that are running in the Capacity Reservation. |

### CapacityReservationTarget

- Kind: structure
- Describes a target Capacity Reservation or Capacity Reservation group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapacityReservationId` | string | no |  | The ID of the Capacity Reservation in which to run the instance. |
| `CapacityReservationResourceGroupArn` | string | no |  | The ARN of the Capacity Reservation resource group in which to run the instance. |

### CapacityReservationTargetResponse

- Kind: structure
- Describes a target Capacity Reservation or Capacity Reservation group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapacityReservationId` | string | no |  | The ID of the targeted Capacity Reservation. |
| `CapacityReservationResourceGroupArn` | string | no |  | The ARN of the targeted Capacity Reservation group. |

### CapacityReservationTenancy

- Kind: enum

| Value | Description |
|---|---|
| `default` |  |
| `dedicated` |  |

### CapacityReservationTopology

- Kind: structure
- Information about the Capacity Reservation topology.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapacityReservationId` | string | no |  | The ID of the Capacity Reservation. |
| `CapacityBlockId` | string | no |  | The ID of the Capacity Block. This parameter is only supported for UltraServer instances and identifies instances within the UltraServer domain. |
| `State` | string | no |  | The current state of the Capacity Reservation. For the list of possible states, see [DescribeCapacityReservations](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DescribeCapacityReservations.html). |
| `InstanceType` | string | no |  | The instance type. |
| `GroupName` | string | no |  | The name of the placement group that the Capacity Reservation is in. |
| `NetworkNodes` | list<string> | no |  | The network nodes. The nodes are hashed based on your account. Capacity Reservations from different accounts running under the same server will return a different hashed list of strings.<br>The value is `null` or empty if:<br>- The instance type is not supported.<br>- The Capacity Reservation is in a state other than `active` or `pending`. |
| `AvailabilityZoneId` | string | no |  | The ID of the Availability Zone or Local Zone that the Capacity Reservation is in. |
| `AvailabilityZone` | string | no |  | The name of the Availability Zone or Local Zone that the Capacity Reservation is in. |

### CapacityReservationType

- Kind: enum

| Value | Description |
|---|---|
| `default` |  |
| `capacity-block` |  |

### CapacityTenancy

- Kind: enum

| Value | Description |
|---|---|
| `default` |  |
| `dedicated` |  |

### CapacityUnit

- Kind: enum

| Value | Description |
|---|---|
| `vcpus` |  |
| `instances` |  |

### CarrierGatewayState

- Kind: enum

| Value | Description |
|---|---|
| `pending` |  |
| `available` |  |
| `deleting` |  |
| `deleted` |  |

### CertificateAuthentication

- Kind: structure
- Information about the client certificate used for authentication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientRootCertificateChain` | string | no |  | The ARN of the client certificate. |

### CertificateAuthenticationRequest

- Kind: structure
- Information about the client certificate to be used for authentication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientRootCertificateChainArn` | string | no |  | The ARN of the client certificate. The certificate must be signed by a certificate authority (CA) and it must be provisioned in Certificate Manager (ACM). |

### ChronologicalOrder

- Kind: enum
- The chronological order for returning results.

| Value | Description |
|---|---|
| `forward` |  |
| `reverse` |  |

### CidrAuthorizationContext

- Kind: structure
- Provides authorization for Amazon to bring a specific IP address range to a specific Amazon Web Services account using bring your own IP addresses (BYOIP). For more information, see [Configuring your BYOIP address range](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-byoip.html#prepare-for-byoip) in the Amazon EC2 User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  | The plain-text authorization message for the prefix and account. |
| `Signature` | string | yes |  | The signed authorization message for the prefix and account. |

### CidrBlock

- Kind: structure
- Describes an IPv4 CIDR block.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CidrBlock` | string | no |  | The IPv4 CIDR block. |

### ClassicLinkDnsSupport

- Kind: structure
- Note:<br>Deprecated.<br>Describes the ClassicLink DNS support status of a VPC.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClassicLinkDnsSupported` | boolean | no |  | Indicates whether ClassicLink DNS support is enabled for the VPC. |
| `VpcId` | string | no |  | The ID of the VPC. |

### ClassicLoadBalancer

- Kind: structure
- Describes a Classic Load Balancer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the load balancer. |

### ClassicLoadBalancersConfig

- Kind: structure
- Describes the Classic Load Balancers to attach to a Spot Fleet. Spot Fleet registers the running Spot Instances with these Classic Load Balancers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClassicLoadBalancers` | list<[ClassicLoadBalancer](shapes-2.md#classicloadbalancer)> | no | length 1..5 | One or more Classic Load Balancers. |

### ClientCertificateRevocationListStatus

- Kind: structure
- Describes the state of a client certificate revocation list.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | [ClientCertificateRevocationListStatusCode](shapes-2.md#clientcertificaterevocationliststatuscode) | no |  | The state of the client certificate revocation list. |
| `Message` | string | no |  | A message about the status of the client certificate revocation list, if applicable. |

### ClientCertificateRevocationListStatusCode

- Kind: enum

| Value | Description |
|---|---|
| `pending` |  |
| `active` |  |

### ClientConnectOptions

- Kind: structure
- The options for managing connection authorization for new client connections.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | Indicates whether client connect options are enabled. The default is `false` (not enabled). |
| `LambdaFunctionArn` | string | no |  | The Amazon Resource Name (ARN) of the Lambda function used for connection authorization. |

### ClientConnectResponseOptions

- Kind: structure
- The options for managing connection authorization for new client connections.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | Indicates whether client connect options are enabled. |
| `LambdaFunctionArn` | string | no |  | The Amazon Resource Name (ARN) of the Lambda function used for connection authorization. |
| `Status` | [ClientVpnEndpointAttributeStatus](shapes-2.md#clientvpnendpointattributestatus) | no |  | The status of any updates to the client connect options. |

### ClientData

- Kind: structure
- Describes the client-specific data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Comment` | string | no |  | A user-defined comment about the disk upload. |
| `UploadEnd` | timestamp | no |  | The time that the disk upload ends. |
| `UploadSize` | double | no |  | The size of the uploaded disk image, in GiB. |
| `UploadStart` | timestamp | no |  | The time that the disk upload starts. |

### ClientLoginBannerOptions

- Kind: structure
- Options for enabling a customizable text banner that will be displayed on Amazon Web Services provided clients when a VPN session is established.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | Enable or disable a customizable text banner that will be displayed on Amazon Web Services provided clients when a VPN session is established.<br>Valid values: `true \| false`<br>Default value: `false` |
| `BannerText` | string | no |  | Customizable text that will be displayed in a banner on Amazon Web Services provided clients when a VPN session is established. UTF-8 encoded characters only. Maximum of 1400 characters. |

### ClientLoginBannerResponseOptions

- Kind: structure
- Current state of options for customizable text banner that will be displayed on Amazon Web Services provided clients when a VPN session is established.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | Current state of text banner feature.<br>Valid values: `true \| false` |
| `BannerText` | string | no |  | Customizable text that will be displayed in a banner on Amazon Web Services provided clients when a VPN session is established. UTF-8 encoded characters only. Maximum of 1400 characters. |

### ClientRouteEnforcementOptions

- Kind: structure
- Client Route Enforcement is a feature of Client VPN that helps enforce administrator defined routes on devices connected through the VPN. This feature helps improve your security posture by ensuring that network traffic originating from a connected client is not inadvertently sent outside the VPN tunnel.<br>Client Route Enforcement works by monitoring the route table of a connected device for routing policy changes to the VPN connection. If the feature detects any VPN routing policy modifications, it will automatically force an update to the route table, reverting it back to the expected route configurations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enforced` | boolean | no |  | Enable or disable Client Route Enforcement. The state can either be `true` (enabled) or `false` (disabled). The default is `false`.<br>Valid values: `true \| false`<br>Default value: `false` |

### ClientRouteEnforcementResponseOptions

- Kind: structure
- The current status of Client Route Enforcement.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enforced` | boolean | no |  | Status of the client route enforcement feature, indicating whether Client Route Enforcement is `true` (enabled) or `false` (disabled).<br>Valid values: `true \| false`<br>Default value: `false` |

### ClientVpnAuthenticationType

- Kind: enum

| Value | Description |
|---|---|
| `certificate-authentication` |  |
| `directory-service-authentication` |  |
| `federated-authentication` |  |

### ClientVpnAuthorizationPolicyShadowMode

- Kind: enum
- Indicates whether the authorization policy for a Client VPN endpoint is evaluated in shadow mode. Possible values include:<br>- `enabled` - The authorization policy is evaluated and the results are logged, but access is not enforced.<br>- `disabled` - The authorization policy is enforced.

| Value | Description |
|---|---|
| `enabled` |  |
| `disabled` |  |

### ClientVpnAuthorizationPolicyStatus

- Kind: enum
- Describes the state of an authorization policy for a Client VPN endpoint. Possible states include:<br>- `creating` - The authorization policy is being created.<br>- `updating` - The authorization policy is being updated.<br>- `active` - The authorization policy has been applied to the Client VPN endpoint.<br>- `failed` - The authorization policy could not be applied to the Client VPN endpoint.<br>- `deleting` - The authorization policy is being deleted.

| Value | Description |
|---|---|
| `creating` |  |
| `updating` |  |
| `active` |  |
| `failed` |  |
| `deleting` |  |

### ClientVpnAuthorizationRuleStatus

- Kind: structure
- Describes the state of an authorization rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | [ClientVpnAuthorizationRuleStatusCode](shapes-2.md#clientvpnauthorizationrulestatuscode) | no |  | The state of the authorization rule. |
| `Message` | string | no |  | A message about the status of the authorization rule, if applicable. |

### ClientVpnAuthorizationRuleStatusCode

- Kind: enum

| Value | Description |
|---|---|
| `authorizing` |  |
| `active` |  |
| `failed` |  |
| `revoking` |  |

### ClientVpnConnection

- Kind: structure
- Describes a client connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientVpnEndpointId` | string | no |  | The ID of the Client VPN endpoint to which the client is connected. |
| `Timestamp` | string | no |  | The current date and time. |
| `ConnectionId` | string | no |  | The ID of the client connection. |
| `Username` | string | no |  | The username of the client who established the client connection. This information is only provided if Active Directory client authentication is used. |
| `ConnectionEstablishedTime` | string | no |  | The date and time the client connection was established. |
| `IngressBytes` | string | no |  | The number of bytes sent by the client. |
| `EgressBytes` | string | no |  | The number of bytes received by the client. |
| `IngressPackets` | string | no |  | The number of packets sent by the client. |
| `EgressPackets` | string | no |  | The number of packets received by the client. |
| `ClientIp` | string | no |  | The IP address of the client. |
| `ClientIpv6Address` | string | no |  | The IPv6 address assigned to the client connection when using a dual-stack Client VPN endpoint. This field is only populated when the endpoint is configured for dual-stack addressing, and the client is using IPv6 for connectivity. |
| `CommonName` | string | no |  | The common name associated with the client. This is either the name of the client certificate, or the Active Directory user name. |
| `Status` | [ClientVpnConnectionStatus](shapes-2.md#clientvpnconnectionstatus) | no |  | The current state of the client connection. |
| `ConnectionEndTime` | string | no |  | The date and time the client connection was terminated. |
| `PostureComplianceStatuses` | list<string> | no |  | The statuses returned by the client connect handler for posture compliance, if applicable. |
| `AuthorizationPolicyLastEvaluatedTime` | string | no |  | The date and time the authorization policy was last evaluated for the client connection, if applicable. |

### ClientVpnConnectionStatus

- Kind: structure
- Describes the status of a client connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | [ClientVpnConnectionStatusCode](shapes-2.md#clientvpnconnectionstatuscode) | no |  | The state of the client connection. |
| `Message` | string | no |  | A message about the status of the client connection, if applicable. |

### ClientVpnConnectionStatusCode

- Kind: enum

| Value | Description |
|---|---|
| `active` |  |
| `failed-to-terminate` |  |
| `terminating` |  |
| `terminated` |  |

### ClientVpnDeviceTrustProviderType

- Kind: enum

| Value | Description |
|---|---|
| `crowdstrike` |  |
| `jamf` |  |
| `jumpcloud` |  |

### ClientVpnEndpointAttributeStatus

- Kind: structure
- Describes the status of the Client VPN endpoint attribute.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | [ClientVpnEndpointAttributeStatusCode](shapes-2.md#clientvpnendpointattributestatuscode) | no |  | The status code. |
| `Message` | string | no |  | The status message. |

### ClientVpnEndpointAttributeStatusCode

- Kind: enum

| Value | Description |
|---|---|
| `applying` |  |
| `applied` |  |

### ClientVpnEndpointStatus

- Kind: structure
- Describes the state of a Client VPN endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | [ClientVpnEndpointStatusCode](shapes-2.md#clientvpnendpointstatuscode) | no |  | The state of the Client VPN endpoint. Possible states include:<br>- `pending-associate` - The Client VPN endpoint has been created but no target networks have been associated. The Client VPN endpoint cannot accept connections.<br>- `available` - The Client VPN endpoint has been created and a target network has been associated. The Client VPN endpoint can accept connections.<br>- `deleting` - The Client VPN endpoint is being deleted. The Client VPN endpoint cannot accept connections.<br>- `deleted` - The Client VPN endpoint has been deleted. The Client VPN endpoint cannot accept connections.<br>- `pending` - The Client VPN endpoint has been created with a Transit Gateway configuration and is waiting for the Transit Gateway attachment to be accepted. The Client VPN endpoint cannot accept connections. |
| `Message` | string | no |  | A message about the status of the Client VPN endpoint. |

### ClientVpnEndpointStatusCode

- Kind: enum

| Value | Description |
|---|---|
| `pending-associate` |  |
| `available` |  |
| `deleting` |  |
| `deleted` |  |
| `pending` |  |

### ClientVpnRoute

- Kind: structure
- Information about a Client VPN endpoint route.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientVpnEndpointId` | string | no |  | The ID of the Client VPN endpoint with which the route is associated. |
| `DestinationCidr` | string | no |  | The IPv4 address range, in CIDR notation, of the route destination. |
| `TargetSubnet` | string | no |  | The ID of the subnet through which traffic is routed. |
| `Type` | string | no |  | The route type. |
| `Origin` | string | no |  | Indicates how the route was associated with the Client VPN endpoint. `associate` indicates that the route was automatically added when the target network was associated with the Client VPN endpoint. `add-route` indicates that the route was manually added using the CreateClientVpnRoute action. |
| `Status` | [ClientVpnRouteStatus](shapes-2.md#clientvpnroutestatus) | no |  | The current state of the route. |
| `Description` | string | no |  | A brief description of the route. |
| `TransitGatewayAttachmentId` | string | no |  | The ID of the Transit Gateway attachment, if the route targets a Transit Gateway. |

### ClientVpnRouteStatus

- Kind: structure
- Describes the state of a Client VPN endpoint route.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | [ClientVpnRouteStatusCode](shapes-2.md#clientvpnroutestatuscode) | no |  | The state of the Client VPN endpoint route. |
| `Message` | string | no |  | A message about the status of the Client VPN endpoint route, if applicable. |

### ClientVpnRouteStatusCode

- Kind: enum

| Value | Description |
|---|---|
| `creating` |  |
| `active` |  |
| `failed` |  |
| `deleting` |  |

### ClientVpnTrustProvider

- Kind: structure
- Information about a device trust provider configured for a Client VPN endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrustProviderType` | [ClientVpnDeviceTrustProviderType](shapes-2.md#clientvpndevicetrustprovidertype) | no |  | The type of the device trust provider. Possible values include:<br>- `crowdstrike` - CrowdStrike device trust provider.<br>- `jamf` - Jamf device trust provider.<br>- `jumpcloud` - JumpCloud device trust provider. |
| `TenantId` | string | no |  | The tenant ID associated with your device trust provider account. |
| `PublicSigningKeyUrl` | string | no |  | The URL of the public signing key that is used to verify the identity token issued by the device trust provider. |

### ClientVpnTrustProviderRequest

- Kind: structure
- Describes a device trust provider to configure for a Client VPN endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrustProviderType` | [ClientVpnDeviceTrustProviderType](shapes-2.md#clientvpndevicetrustprovidertype) | no |  | The type of the device trust provider. Possible values include:<br>- `crowdstrike` - CrowdStrike device trust provider.<br>- `jamf` - Jamf device trust provider.<br>- `jumpcloud` - JumpCloud device trust provider. |
| `TenantId` | string | no |  | The tenant ID associated with your device trust provider account. |
| `PublicSigningKeyUrl` | string | no |  | The URL of the public signing key that is used to verify the identity token issued by the device trust provider. |

### CloudWatchLogOptions

- Kind: structure
- Options for sending VPN tunnel logs to CloudWatch.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LogEnabled` | boolean | no |  | Status of VPN tunnel logging feature. Default value is `False`.<br>Valid values: `True` \| `False` |
| `LogGroupArn` | string | no |  | The Amazon Resource Name (ARN) of the CloudWatch log group to send logs to. |
| `LogOutputFormat` | string | no |  | Configured log format. Default format is `json`.<br>Valid values: `json` \| `text` |
| `BgpLogEnabled` | boolean | no |  | Indicates whether Border Gateway Protocol (BGP) logging is enabled for the VPN connection. Default value is `False`.<br>Valid values: `True` \| `False` |
| `BgpLogGroupArn` | string | no |  | The Amazon Resource Name (ARN) of the CloudWatch log group for BGP logs. |
| `BgpLogOutputFormat` | string | no |  | The output format for BGP logs sent to CloudWatch. Default format is `json`.<br>Valid values: `json` \| `text` |

### CloudWatchLogOptionsSpecification

- Kind: structure
- Options for sending VPN tunnel logs to CloudWatch.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LogEnabled` | boolean | no |  | Enable or disable VPN tunnel logging feature. Default value is `False`.<br>Valid values: `True` \| `False` |
| `LogGroupArn` | string | no |  | The Amazon Resource Name (ARN) of the CloudWatch log group to send logs to. |
| `LogOutputFormat` | string | no |  | Set log format. Default format is `json`.<br>Valid values: `json` \| `text` |
| `BgpLogEnabled` | boolean | no |  | Specifies whether to enable BGP logging for the VPN connection. Default value is `False`.<br>Valid values: `True` \| `False` |
| `BgpLogGroupArn` | string | no |  | The Amazon Resource Name (ARN) of the CloudWatch log group where BGP logs will be sent. |
| `BgpLogOutputFormat` | string | no |  | The desired output format for BGP logs to be sent to CloudWatch. Default format is `json`.<br>Valid values: `json` \| `text` |

### CoipAddressUsage

- Kind: structure
- Describes address usage for a customer-owned address pool.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AllocationId` | string | no |  | The allocation ID of the address. |
| `AwsAccountId` | string | no |  | The Amazon Web Services account ID. |
| `AwsService` | string | no |  | The Amazon Web Services service. |
| `CoIp` | string | no |  | The customer-owned IP address. |

### CoipCidr

- Kind: structure
- Information about a customer-owned IP address range.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Cidr` | string | no |  | An address range in a customer-owned IP address space. |
| `CoipPoolId` | string | no |  | The ID of the address pool. |
| `LocalGatewayRouteTableId` | string | no |  | The ID of the local gateway route table. |

### Comparison

- Kind: enum

| Value | Description |
|---|---|
| `equals` |  |
| `in` |  |

### ConnectionLogOptions

- Kind: structure
- Describes the client connection logging options for the Client VPN endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | Indicates whether connection logging is enabled. |
| `CloudwatchLogGroup` | string | no |  | The name of the CloudWatch Logs log group. Required if connection logging is enabled. |
| `CloudwatchLogStream` | string | no |  | The name of the CloudWatch Logs log stream to which the connection data is published. |
| `IncludeAuthorizationPolicyContext` | boolean | no |  | Specifies whether to include the authorization policy evaluation context in the connection logs for the Client VPN endpoint. |

### ConnectionLogResponseOptions

- Kind: structure
- Information about the client connection logging options for a Client VPN endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | Indicates whether client connection logging is enabled for the Client VPN endpoint. |
| `CloudwatchLogGroup` | string | no |  | The name of the Amazon CloudWatch Logs log group to which connection logging data is published. |
| `CloudwatchLogStream` | string | no |  | The name of the Amazon CloudWatch Logs log stream to which connection logging data is published. |
| `IncludeAuthorizationPolicyContext` | boolean | no |  | Specifies whether the authorization policy evaluation context is included in the connection logs for the Client VPN endpoint. |

### ConnectionNotification

- Kind: structure
- Describes a connection notification for a VPC endpoint or VPC endpoint service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConnectionNotificationId` | string | no |  | The ID of the notification. |
| `ServiceId` | string | no |  | The ID of the endpoint service. |
| `VpcEndpointId` | string | no |  | The ID of the VPC endpoint. |
| `ConnectionNotificationType` | [ConnectionNotificationType](shapes-2.md#connectionnotificationtype) | no |  | The type of notification. |
| `ConnectionNotificationArn` | string | no |  | The ARN of the SNS topic for the notification. |
| `ConnectionEvents` | list<string> | no |  | The events for the notification. Valid values are `Accept`, `Connect`, `Delete`, and `Reject`. |
| `ConnectionNotificationState` | [ConnectionNotificationState](shapes-2.md#connectionnotificationstate) | no |  | The state of the notification. |
| `ServiceRegion` | string | no |  | The Region for the endpoint service. |

### ConnectionNotificationState

- Kind: enum

| Value | Description |
|---|---|
| `Enabled` |  |
| `Disabled` |  |

### ConnectionNotificationType

- Kind: enum

| Value | Description |
|---|---|
| `Topic` |  |

### ConnectionTrackingConfiguration

- Kind: structure
- A security group connection tracking configuration that enables you to set the idle timeout for connection tracking on an Elastic network interface. For more information, see [Connection tracking timeouts](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/security-group-connection-tracking.html#connection-tracking-timeouts) in the Amazon EC2 User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TcpEstablishedTimeout` | integer | no |  | Timeout (in seconds) for idle TCP connections in an established state. Min: 60 seconds. Max: 432000 seconds (5 days). Default: 350 seconds for Nitro v6 instance types (excluding P6e-GB200); 432000 seconds for all other instance types (including P6e-GB200). Recommended: Less than 432000 seconds. |
| `UdpStreamTimeout` | integer | no |  | Timeout (in seconds) for idle UDP flows classified as streams which have seen more than one request-response transaction. Min: 60 seconds. Max: 180 seconds (3 minutes). Default: 180 seconds. |
| `UdpTimeout` | integer | no |  | Timeout (in seconds) for idle UDP flows that have seen traffic only in a single direction or a single request-response transaction. Min: 30 seconds. Max: 60 seconds. Default: 30 seconds. |

### ConnectionTrackingSpecification

- Kind: structure
- A security group connection tracking specification that enables you to set the idle timeout for connection tracking on an Elastic network interface. For more information, see [Connection tracking timeouts](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/security-group-connection-tracking.html#connection-tracking-timeouts) in the Amazon EC2 User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TcpEstablishedTimeout` | integer | no |  | Timeout (in seconds) for idle TCP connections in an established state. Min: 60 seconds. Max: 432000 seconds (5 days). Default: 350 seconds for Nitro v6 instance types (excluding P6e-GB200); 432000 seconds for all other instance types (including P6e-GB200). Recommended: Less than 432000 seconds. |
| `UdpTimeout` | integer | no |  | Timeout (in seconds) for idle UDP flows that have seen traffic only in a single direction or a single request-response transaction. Min: 30 seconds. Max: 60 seconds. Default: 30 seconds. |
| `UdpStreamTimeout` | integer | no |  | Timeout (in seconds) for idle UDP flows classified as streams which have seen more than one request-response transaction. Min: 60 seconds. Max: 180 seconds (3 minutes). Default: 180 seconds. |

### ConnectionTrackingSpecificationRequest

- Kind: structure
- A security group connection tracking specification request that enables you to set the idle timeout for connection tracking on an Elastic network interface. For more information, see [Connection tracking timeouts](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/security-group-connection-tracking.html#connection-tracking-timeouts) in the Amazon EC2 User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TcpEstablishedTimeout` | integer | no |  | Timeout (in seconds) for idle TCP connections in an established state. Min: 60 seconds. Max: 432000 seconds (5 days). Default: 350 seconds for Nitro v6 instance types (excluding P6e-GB200); 432000 seconds for all other instance types (including P6e-GB200). Recommended: Less than 432000 seconds. |
| `UdpStreamTimeout` | integer | no |  | Timeout (in seconds) for idle UDP flows classified as streams which have seen more than one request-response transaction. Min: 60 seconds. Max: 180 seconds (3 minutes). Default: 180 seconds. |
| `UdpTimeout` | integer | no |  | Timeout (in seconds) for idle UDP flows that have seen traffic only in a single direction or a single request-response transaction. Min: 30 seconds. Max: 60 seconds. Default: 30 seconds. |

### ConnectionTrackingSpecificationResponse

- Kind: structure
- A security group connection tracking specification response that enables you to set the idle timeout for connection tracking on an Elastic network interface. For more information, see [Connection tracking timeouts](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/security-group-connection-tracking.html#connection-tracking-timeouts) in the Amazon EC2 User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TcpEstablishedTimeout` | integer | no |  | Timeout (in seconds) for idle TCP connections in an established state. Min: 60 seconds. Max: 432000 seconds (5 days). Default: 350 seconds for Nitro v6 instance types (excluding P6e-GB200); 432000 seconds for all other instance types (including P6e-GB200). Recommended: Less than 432000 seconds. |
| `UdpStreamTimeout` | integer | no |  | Timeout (in seconds) for idle UDP flows classified as streams which have seen more than one request-response transaction. Min: 60 seconds. Max: 180 seconds (3 minutes). Default: 180 seconds. |
| `UdpTimeout` | integer | no |  | Timeout (in seconds) for idle UDP flows that have seen traffic only in a single direction or a single request-response transaction. Min: 30 seconds. Max: 60 seconds. Default: 30 seconds. |

### ConnectivityType

- Kind: enum

| Value | Description |
|---|---|
| `private` |  |
| `public` |  |

### ContainerFormat

- Kind: enum

| Value | Description |
|---|---|
| `ova` |  |

### ConversionTaskState

- Kind: enum

| Value | Description |
|---|---|
| `active` |  |
| `cancelling` |  |
| `cancelled` |  |
| `completed` |  |

### CopyTagsFromSource

- Kind: enum

| Value | Description |
|---|---|
| `volume` |  |

### CpuManufacturer

- Kind: enum

| Value | Description |
|---|---|
| `intel` |  |
| `amd` |  |
| `amazon-web-services` |  |
| `apple` |  |

### CreateVerifiedAccessEndpointPortRange

- Kind: structure
- Describes the port range for a Verified Access endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FromPort` | integer | no | range 1..65535 | The start of the port range. |
| `ToPort` | integer | no | range 1..65535 | The end of the port range. |

### CreateVerifiedAccessNativeApplicationOidcOptions

- Kind: structure
- Describes the OpenID Connect (OIDC) options.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PublicSigningKeyEndpoint` | string | no |  | The public signing key endpoint. |
| `Issuer` | string | no |  | The OIDC issuer identifier of the IdP. |
| `AuthorizationEndpoint` | string | no |  | The authorization endpoint of the IdP. |
| `TokenEndpoint` | string | no |  | The token endpoint of the IdP. |
| `UserInfoEndpoint` | string | no |  | The user info endpoint of the IdP. |
| `ClientId` | string | no |  | The OAuth 2.0 client identifier. |
| `ClientSecret` | string | no | sensitive | The OAuth 2.0 client secret. |
| `Scope` | string | no |  | The set of user claims to be requested from the IdP. |

### CreateVerifiedAccessTrustProviderDeviceOptions

- Kind: structure
- Describes the options when creating an Amazon Web Services Verified Access trust provider using the `device` type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TenantId` | string | no |  | The ID of the tenant application with the device-identity provider. |
| `PublicSigningKeyUrl` | string | no |  | The URL Amazon Web Services Verified Access will use to verify the authenticity of the device tokens. |

### CreateVerifiedAccessTrustProviderOidcOptions

- Kind: structure
- Describes the options when creating an Amazon Web Services Verified Access trust provider using the `user` type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Issuer` | string | no |  | The OIDC issuer. |
| `AuthorizationEndpoint` | string | no |  | The OIDC authorization endpoint. |
| `TokenEndpoint` | string | no |  | The OIDC token endpoint. |
| `UserInfoEndpoint` | string | no |  | The OIDC user info endpoint. |
| `ClientId` | string | no |  | The client identifier. |
| `ClientSecret` | string | no | sensitive | The client secret. |
| `Scope` | string | no |  | OpenID Connect (OIDC) scopes are used by an application during authentication to authorize access to a user's details. Each scope returns a specific set of user attributes. |

### CreationDateCondition

- Kind: structure
- The maximum age for allowed images.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaximumDaysSinceCreated` | integer | no | range 0..2147483647 | The maximum number of days that have elapsed since the image was created. For example, a value of `300` allows images that were created within the last 300 days. |

### CreationDateConditionRequest

- Kind: structure
- The maximum age for allowed images.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaximumDaysSinceCreated` | integer | no | range 0..2147483647 | The maximum number of days that have elapsed since the image was created. For example, a value of `300` allows images that were created within the last 300 days. |

### CreditSpecification

- Kind: structure
- Describes the credit option for CPU usage of a T instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CpuCredits` | string | no |  | The credit option for CPU usage of a T instance.<br>Valid values: `standard` \| `unlimited` |

### CreditSpecificationRequest

- Kind: structure
- The credit option for CPU usage of a T instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CpuCredits` | string | yes |  | The credit option for CPU usage of a T instance.<br>Valid values: `standard` \| `unlimited` |

### CurrencyCodeValues

- Kind: enum

| Value | Description |
|---|---|
| `USD` |  |

### CustomTagKeyValueRequestPair

- Kind: structure
- Describes a tag key-value pair for an application status check association request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no |  | The key of the tag. |
| `Value` | string | no |  | The value of the tag. |

### CustomTagKeyValueResponsePair

- Kind: structure
- Describes a tag key-value pair for an application status check association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no |  | The key of the tag. |
| `Value` | string | no |  | The value of the tag. |

### DatafeedSubscriptionState

- Kind: enum

| Value | Description |
|---|---|
| `Active` |  |
| `Inactive` |  |

### DefaultConnectionTrackingConfiguration

- Kind: structure
- Indicates default conntrack information for the instance type. For more information, see [Connection tracking timeouts](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/security-group-connection-tracking.html#connection-tracking-timeouts) in the Amazon EC2 User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DefaultTcpEstablishedTimeout` | integer | no |  | Default timeout (in seconds) for idle TCP connections in an established state. |
| `DefaultUdpTimeout` | integer | no |  | Default timeout (in seconds) for idle UDP flows that have seen traffic only in a single direction or a single request-response transaction. |
| `DefaultUdpStreamTimeout` | integer | no |  | Default timeout (in seconds) for idle UDP flows classified as streams which have seen more than one request-response transaction. |

### DefaultHttpTokensEnforcedState

- Kind: enum

| Value | Description |
|---|---|
| `disabled` |  |
| `enabled` |  |
| `no-preference` |  |

### DefaultInstanceMetadataEndpointState

- Kind: enum

| Value | Description |
|---|---|
| `disabled` |  |
| `enabled` |  |
| `no-preference` |  |

### DefaultInstanceMetadataTagsState

- Kind: enum

| Value | Description |
|---|---|
| `disabled` |  |
| `enabled` |  |
| `no-preference` |  |

### DefaultRouteTableAssociationValue

- Kind: enum

| Value | Description |
|---|---|
| `enable` |  |
| `disable` |  |

### DefaultRouteTablePropagationValue

- Kind: enum

| Value | Description |
|---|---|
| `enable` |  |
| `disable` |  |

### DefaultTargetCapacityType

- Kind: enum

| Value | Description |
|---|---|
| `spot` |  |
| `on-demand` |  |
| `capacity-block` |  |
| `reserved-capacity` |  |

### DeleteFleetError

- Kind: structure
- Describes an EC2 Fleet error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | [DeleteFleetErrorCode](shapes-2.md#deletefleeterrorcode) | no |  | The error code. |
| `Message` | string | no |  | The description for the error code. |

### DeleteFleetErrorCode

- Kind: enum

| Value | Description |
|---|---|
| `fleetIdDoesNotExist` |  |
| `fleetIdMalformed` |  |
| `fleetNotInDeletableState` |  |
| `unexpectedError` |  |

### DeleteFleetErrorItem

- Kind: structure
- Describes an EC2 Fleet that was not successfully deleted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Error` | [DeleteFleetError](shapes-2.md#deletefleeterror) | no |  | The error. |
| `FleetId` | string | no |  | The ID of the EC2 Fleet. |

### DeleteLaunchTemplateVersionsResponseSuccessItem

- Kind: structure
- Describes a launch template version that was successfully deleted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LaunchTemplateId` | string | no |  | The ID of the launch template. |
| `LaunchTemplateName` | string | no |  | The name of the launch template. |
| `VersionNumber` | long | no |  | The version number of the launch template. |

### DeleteQueuedReservedInstancesError

- Kind: structure
- Describes the error for a Reserved Instance whose queued purchase could not be deleted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | [DeleteQueuedReservedInstancesErrorCode](shapes-2.md#deletequeuedreservedinstanceserrorcode) | no |  | The error code. |
| `Message` | string | no |  | The error message. |

### DeleteQueuedReservedInstancesErrorCode

- Kind: enum

| Value | Description |
|---|---|
| `reserved-instances-id-invalid` |  |
| `reserved-instances-not-in-queued-state` |  |
| `unexpected-error` |  |

### DeprecationTimeCondition

- Kind: structure
- The maximum period since deprecation for allowed images.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaximumDaysSinceDeprecated` | integer | no | range 0..2147483647 | The maximum number of days that have elapsed since the image was deprecated. When set to `0`, no deprecated images are allowed. |

### DeprecationTimeConditionRequest

- Kind: structure
- The maximum period since deprecation for allowed images.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaximumDaysSinceDeprecated` | integer | no | range 0..2147483647 | The maximum number of days that have elapsed since the image was deprecated. Set to `0` to exclude all deprecated images. |

### DeregisterInstanceTagAttributeRequest

- Kind: structure
- Information about the tag keys to deregister for the current Region. You can either specify individual tag keys or deregister all tag keys in the current Region. You must specify either `IncludeAllTagsOfInstance` or `InstanceTagKeys` in the request

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IncludeAllTagsOfInstance` | boolean | no |  | Indicates whether to deregister all tag keys in the current Region. Specify `false` to deregister all tag keys. |
| `InstanceTagKeys` | list<string> | no |  | Information about the tag keys to deregister. |

### DestinationFileFormat

- Kind: enum

| Value | Description |
|---|---|
| `plain-text` |  |
| `parquet` |  |

### DestinationOptionsRequest

- Kind: structure
- Describes the destination options for a flow log.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FileFormat` | [DestinationFileFormat](shapes-2.md#destinationfileformat) | no |  | The format for the flow log. The default is `plain-text`. |
| `HiveCompatiblePartitions` | boolean | no |  | Indicates whether to use Hive-compatible prefixes for flow logs stored in Amazon S3. The default is `false`. |
| `PerHourPartition` | boolean | no |  | Indicates whether to partition the flow log per hour. This reduces the cost and response time for queries. The default is `false`. |

### DestinationOptionsResponse

- Kind: structure
- Describes the destination options for a flow log.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FileFormat` | [DestinationFileFormat](shapes-2.md#destinationfileformat) | no |  | The format for the flow log. |
| `HiveCompatiblePartitions` | boolean | no |  | Indicates whether to use Hive-compatible prefixes for flow logs stored in Amazon S3. |
| `PerHourPartition` | boolean | no |  | Indicates whether to partition the flow log per hour. |

### DeviceOptions

- Kind: structure
- Describes the options for an Amazon Web Services Verified Access device-identity based trust provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TenantId` | string | no |  | The ID of the tenant application with the device-identity provider. |
| `PublicSigningKeyUrl` | string | no |  | The URL Amazon Web Services Verified Access will use to verify the authenticity of the device tokens. |

### DevicePostureOptions

- Kind: structure
- Describes the device posture options for a Client VPN endpoint. Device posture options specify the device trust providers that the endpoint uses to evaluate the security posture of connecting devices.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrustProviders` | list<[ClientVpnTrustProviderRequest](shapes-2.md#clientvpntrustproviderrequest)> | no |  | The device trust providers to configure for the Client VPN endpoint. |
| `Enabled` | boolean | no |  | Indicates whether device posture evaluation is enabled for the Client VPN endpoint. Specify `false` to disable device posture, which clears the configured device trust providers. |

### DevicePostureResponseOptions

- Kind: structure
- Information about the device posture options for a Client VPN endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrustProviders` | list<[ClientVpnTrustProvider](shapes-2.md#clientvpntrustprovider)> | no |  | The device trust providers configured for the Client VPN endpoint. |

### DeviceTrustProviderType

- Kind: enum

| Value | Description |
|---|---|
| `jamf` |  |
| `crowdstrike` |  |
| `jumpcloud` |  |

### DeviceType

- Kind: enum

| Value | Description |
|---|---|
| `ebs` |  |
| `instance-store` |  |

### DhcpConfiguration

- Kind: structure
- Describes a DHCP configuration option.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no |  | The name of a DHCP option. |
| `Values` | list<[AttributeValue](shapes-1.md#attributevalue)> | no |  | The values for the DHCP option. |

### DirectoryServiceAuthentication

- Kind: structure
- Describes an Active Directory.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | no |  | The ID of the Active Directory used for authentication. |

### DirectoryServiceAuthenticationRequest

- Kind: structure
- Describes the Active Directory to be used for client authentication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | no |  | The ID of the Active Directory to be used for authentication. |

### DisableFastSnapshotRestoreErrorItem

- Kind: structure
- Contains information about the errors that occurred when disabling fast snapshot restores.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnapshotId` | string | no |  | The ID of the snapshot. |
| `FastSnapshotRestoreStateErrors` | list<[DisableFastSnapshotRestoreStateErrorItem](shapes-2.md#disablefastsnapshotrestorestateerroritem)> | no |  | The errors. |

### DisableFastSnapshotRestoreStateError

- Kind: structure
- Describes an error that occurred when disabling fast snapshot restores.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | string | no |  | The error code. |
| `Message` | string | no |  | The error message. |

### DisableFastSnapshotRestoreStateErrorItem

- Kind: structure
- Contains information about an error that occurred when disabling fast snapshot restores.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityZone` | string | no |  | The Availability Zone. |
| `AvailabilityZoneId` | string | no |  | The ID of the Availability Zone. |
| `Error` | [DisableFastSnapshotRestoreStateError](shapes-2.md#disablefastsnapshotrestorestateerror) | no |  | The error. |

### DiskImageDescription

- Kind: structure
- Describes a disk image.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Checksum` | string | no |  | The checksum computed for the disk image. |
| `Format` | [DiskImageFormat](shapes-2.md#diskimageformat) | no |  | The disk image format. |
| `ImportManifestUrl` | string | no | sensitive | A presigned URL for the import manifest stored in Amazon S3. For information about creating a presigned URL for an Amazon S3 object, read the "Query String Request Authentication Alternative" section of the [Authenticating REST Requests](https://docs.aws.amazon.com/AmazonS3/latest/dev/RESTAuthentication.html) topic in the Amazon Simple Storage Service Developer Guide.<br>For information about the import manifest referenced by this API action, see [VM Import Manifest](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/manifest.html). |
| `Size` | long | no |  | The size of the disk image, in GiB. |

### DiskImageDetail

- Kind: structure
- Describes a disk image.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Format` | [DiskImageFormat](shapes-2.md#diskimageformat) | yes |  | The disk image format. |
| `Bytes` | long | yes |  | The size of the disk image, in GiB. |
| `ImportManifestUrl` | string | yes | sensitive | A presigned URL for the import manifest stored in Amazon S3 and presented here as an Amazon S3 presigned URL. For information about creating a presigned URL for an Amazon S3 object, read the "Query String Request Authentication Alternative" section of the [Authenticating REST Requests](https://docs.aws.amazon.com/AmazonS3/latest/dev/RESTAuthentication.html) topic in the Amazon Simple Storage Service Developer Guide.<br>For information about the import manifest referenced by this API action, see [VM Import Manifest](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/manifest.html). |

### DiskImageFormat

- Kind: enum

| Value | Description |
|---|---|
| `VMDK` |  |
| `RAW` |  |
| `VHD` |  |

### DiskImageVolumeDescription

- Kind: structure
- Describes a disk image volume.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no |  | The volume identifier. |
| `Size` | long | no |  | The size of the volume, in GiB. |

### DiskInfo

- Kind: structure
- Describes a disk.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SizeInGB` | long | no |  | The size of the disk in GB. |
| `Count` | integer | no |  | The number of disks with this configuration. |
| `Type` | [DiskType](shapes-2.md#disktype) | no |  | The type of disk. |

### DiskType

- Kind: enum

| Value | Description |
|---|---|
| `hdd` |  |
| `ssd` |  |

### DnsEntry

- Kind: structure
- Describes a DNS entry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DnsName` | string | no |  | The DNS name. |
| `HostedZoneId` | string | no |  | The ID of the private hosted zone. |

### DnsNameState

- Kind: enum

| Value | Description |
|---|---|
| `pendingVerification` |  |
| `verified` |  |
| `failed` |  |

### DnsOptions

- Kind: structure
- Describes the DNS options for an endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DnsRecordIpType` | [DnsRecordIpType](shapes-2.md#dnsrecordiptype) | no |  | The DNS records created for the endpoint. |
| `PrivateDnsOnlyForInboundResolverEndpoint` | boolean | no |  | Indicates whether to enable private DNS only for inbound endpoints. |
| `PrivateDnsPreference` | string | no |  | The preference for which private domains have a private hosted zone created for and associated with the specified VPC. Only supported when private DNS is enabled and when the VPC endpoint type is ServiceNetwork or Resource.<br>- `ALL_DOMAINS` - VPC Lattice provisions private hosted zones for all custom domain names.<br>- `VERIFIED_DOMAINS_ONLY` - VPC Lattice provisions a private hosted zone only if custom domain name has been verified by the provider.<br>- `VERIFIED_DOMAINS_AND_SPECIFIED_DOMAINS` - VPC Lattice provisions private hosted zones for all verified custom domain names and other domain names that the resource consumer specifies. The resource consumer specifies the domain names in the PrivateDnsSpecifiedDomains parameter.<br>- `SPECIFIED_DOMAINS_ONLY` - VPC Lattice provisions a private hosted zone for domain names specified by the resource consumer. The resource consumer specifies the domain names in the PrivateDnsSpecifiedDomains parameter. |
| `PrivateDnsSpecifiedDomains` | list<string> | no | length 0..10 | Indicates which of the private domains to create private hosted zones for and associate with the specified VPC. Only supported when private DNS is enabled and the private DNS preference is `VERIFIED_DOMAINS_AND_SPECIFIED_DOMAINS` or `SPECIFIED_DOMAINS_ONLY`. |

### DnsOptionsSpecification

- Kind: structure
- Describes the DNS options for an endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DnsRecordIpType` | [DnsRecordIpType](shapes-2.md#dnsrecordiptype) | no |  | The DNS records created for the endpoint. |
| `PrivateDnsOnlyForInboundResolverEndpoint` | boolean | no |  | Indicates whether to enable private DNS only for inbound endpoints. This option is available only for services that support both gateway and interface endpoints. It routes traffic that originates from the VPC to the gateway endpoint and traffic that originates from on-premises to the interface endpoint. |
| `PrivateDnsPreference` | string | no |  | The preference for which private domains have a private hosted zone created for and associated with the specified VPC. Only supported when private DNS is enabled and when the VPC endpoint type is ServiceNetwork or Resource.<br>- `ALL_DOMAINS` - VPC Lattice provisions private hosted zones for all custom domain names.<br>- `VERIFIED_DOMAINS_ONLY` - VPC Lattice provisions a private hosted zone only if custom domain name has been verified by the provider.<br>- `VERIFIED_DOMAINS_AND_SPECIFIED_DOMAINS` - VPC Lattice provisions private hosted zones for all verified custom domain names and other domain names that the resource consumer specifies. The resource consumer specifies the domain names in the PrivateDnsSpecifiedDomains parameter.<br>- `SPECIFIED_DOMAINS_ONLY` - VPC Lattice provisions a private hosted zone for domain names specified by the resource consumer. The resource consumer specifies the domain names in the PrivateDnsSpecifiedDomains parameter. |
| `PrivateDnsSpecifiedDomains` | list<string> | no | length 0..10 | Indicates which of the private domains to create private hosted zones for and associate with the specified VPC. Only supported when private DNS is enabled and the private DNS preference is verified-domains-and-specified-domains or specified-domains-only. |

### DnsRecordIpType

- Kind: enum

| Value | Description |
|---|---|
| `ipv4` |  |
| `dualstack` |  |
| `ipv6` |  |
| `service-defined` |  |

### DnsServersOptionsModifyStructure

- Kind: structure
- Information about the DNS server to be used.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CustomDnsServers` | list<string> | no |  | The IPv4 address range, in CIDR notation, of the DNS servers to be used. You can specify up to two DNS servers. Ensure that the DNS servers can be reached by the clients. The specified values overwrite the existing values. |
| `Enabled` | boolean | no |  | Indicates whether DNS servers should be used. Specify `False` to delete the existing DNS servers. |

### DnsSupportValue

- Kind: enum

| Value | Description |
|---|---|
| `enable` |  |
| `disable` |  |

### DomainType

- Kind: enum

| Value | Description |
|---|---|
| `vpc` |  |
| `standard` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/ec2/service/2016-11-15/ec2-2016-11-15.json (api-models-aws commit `2db75858fb106a3570a7f936172e785c7b2f12c1`, 2026-12-23).
- Deprecated: the model description of the data type `ClassicLinkDnsSupport` says "Deprecated.".

## Related

- [README](README.md)
