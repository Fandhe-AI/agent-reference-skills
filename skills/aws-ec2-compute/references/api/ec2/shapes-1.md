---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/ec2/service/2016-11-15/ec2-2016-11-15.json
---

# Amazon Elastic Compute Cloud data types (ec2) (part 1/15)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `ec2`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/ec2/service/2016-11-15/ec2-2016-11-15.json#L1993-L2003 (shape `AddressAttributeName`, lines 1993-2003 of the model file, verbatim):

```json
    "com.amazonaws.ec2#AddressAttributeName": {
      "type": "enum",
      "members": {
        "domain_name": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "domain-name"
          }
        }
      }
    },
```

## Options / Props

### AcceleratorCount

- Kind: structure
- The minimum and maximum number of accelerators (GPUs, FPGAs, or Amazon Web Services Inferentia chips) on an instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Min` | integer | no |  | The minimum number of accelerators. If this parameter is not specified, there is no minimum limit. |
| `Max` | integer | no |  | The maximum number of accelerators. If this parameter is not specified, there is no maximum limit. |

### AcceleratorCountRequest

- Kind: structure
- The minimum and maximum number of accelerators (GPUs, FPGAs, or Amazon Web Services Inferentia chips) on an instance. To exclude accelerator-enabled instance types, set `Max` to `0`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Min` | integer | no |  | The minimum number of accelerators. To specify no minimum limit, omit this parameter. |
| `Max` | integer | no |  | The maximum number of accelerators. To specify no maximum limit, omit this parameter. To exclude accelerator-enabled instance types, set `Max` to `0`. |

### AcceleratorManufacturer

- Kind: enum

| Value | Description |
|---|---|
| `amazon-web-services` |  |
| `amd` |  |
| `nvidia` |  |
| `xilinx` |  |
| `habana` |  |

### AcceleratorName

- Kind: enum

| Value | Description |
|---|---|
| `a100` |  |
| `inferentia` |  |
| `k520` |  |
| `k80` |  |
| `m60` |  |
| `radeon-pro-v520` |  |
| `t4` |  |
| `vu9p` |  |
| `v100` |  |
| `a10g` |  |
| `h100` |  |
| `t4g` |  |
| `l40s` |  |
| `l4` |  |
| `gaudi-hl-205` |  |
| `inferentia2` |  |
| `trainium` |  |
| `trainium2` |  |
| `u30` |  |

### AcceleratorTotalMemoryMiB

- Kind: structure
- The minimum and maximum amount of total accelerator memory, in MiB.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Min` | integer | no |  | The minimum amount of accelerator memory, in MiB. If this parameter is not specified, there is no minimum limit. |
| `Max` | integer | no |  | The maximum amount of accelerator memory, in MiB. If this parameter is not specified, there is no maximum limit. |

### AcceleratorTotalMemoryMiBRequest

- Kind: structure
- The minimum and maximum amount of total accelerator memory, in MiB.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Min` | integer | no |  | The minimum amount of accelerator memory, in MiB. To specify no minimum limit, omit this parameter. |
| `Max` | integer | no |  | The maximum amount of accelerator memory, in MiB. To specify no maximum limit, omit this parameter. |

### AcceleratorType

- Kind: enum

| Value | Description |
|---|---|
| `gpu` |  |
| `fpga` |  |
| `inference` |  |
| `media` |  |

### AccountAttribute

- Kind: structure
- Describes an account attribute.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttributeName` | string | no |  | The name of the account attribute. |
| `AttributeValues` | list<[AccountAttributeValue](shapes-1.md#accountattributevalue)> | no |  | The values for the account attribute. |

### AccountAttributeName

- Kind: enum

| Value | Description |
|---|---|
| `supported-platforms` |  |
| `default-vpc` |  |

### AccountAttributeValue

- Kind: structure
- Describes a value of an account attribute.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttributeValue` | string | no |  | The value of the attribute. |

### AccountVpcEncryptionControlMode

- Kind: enum

| Value | Description |
|---|---|
| `unmanaged` |  |
| `attempt-monitor` |  |
| `attempt-enforce` |  |

### AccountVpcEncryptionControlState

- Kind: enum

| Value | Description |
|---|---|
| `default-state` |  |
| `transitions-in-progress` |  |
| `transitions-partially-successful` |  |
| `transitions-successful` |  |
| `transitions-failed` |  |

### ActiveVpnTunnelAdditionalKeyExchange

- Kind: structure
- Describes an additional key exchange round negotiated for an active VPN tunnel.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AdditionalKeyExchangeRound` | integer | no |  | The additional key exchange round number. |
| `KeyExchangeMethod` | integer | no |  | The key exchange method number negotiated for this round. |

### ActivityStatus

- Kind: enum

| Value | Description |
|---|---|
| `error` |  |
| `pending_fulfillment` |  |
| `pending_termination` |  |
| `fulfilled` |  |

### AddIpamOperatingRegion

- Kind: structure
- Add an operating Region to an IPAM. Operating Regions are Amazon Web Services Regions where the IPAM is allowed to manage IP address CIDRs. IPAM only discovers and monitors resources in the Amazon Web Services Regions you select as operating Regions.<br>For more information about operating Regions, see [Create an IPAM](https://docs.aws.amazon.com/vpc/latest/ipam/create-ipam.html) in the Amazon VPC IPAM User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RegionName` | string | no |  | The name of the operating Region. |

### AddIpamOrganizationalUnitExclusion

- Kind: structure
- Add an Organizational Unit (OU) exclusion to your IPAM. If your IPAM is integrated with Amazon Web Services Organizations and you add an organizational unit (OU) exclusion, IPAM will not manage the IP addresses in accounts in that OU exclusion. There is a limit on the number of exclusions you can create. For more information, see [Quotas for your IPAM](https://docs.aws.amazon.com/vpc/latest/ipam/quotas-ipam.html) in the Amazon VPC IPAM User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OrganizationsEntityPath` | string | no |  | An Amazon Web Services Organizations entity path. Build the path for the OU(s) using Amazon Web Services Organizations IDs separated by a `/`. Include all child OUs by ending the path with `/*`.<br>- Example 1<br>- Path to a child OU: `o-a1b2c3d4e5/r-f6g7h8i9j0example/ou-ghi0-awsccccc/ou-jkl0-awsddddd/`<br>- In this example, `o-a1b2c3d4e5` is the organization ID, `r-f6g7h8i9j0example` is the root ID , `ou-ghi0-awsccccc` is an OU ID, and `ou-jkl0-awsddddd` is a child OU ID.<br>- IPAM will not manage the IP addresses in accounts in the child OU.<br>- Example 2<br>- Path where all child OUs will be part of the exclusion: `o-a1b2c3d4e5/r-f6g7h8i9j0example/ou-ghi0-awsccccc/*`<br>- In this example, IPAM will not manage the IP addresses in accounts in the OU (`ou-ghi0-awsccccc`) or in accounts in any OUs that are children of the OU.<br>For more information on how to construct an entity path, see [Understand the Amazon Web Services Organizations entity path](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_last-accessed-view-data-orgs.html#access_policies_access-advisor-viewing-orgs-entity-path) in the Amazon Web Services Identity and Access Management User Guide. |

### AddPrefixListEntry

- Kind: structure
- An entry for a prefix list.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Cidr` | string | yes |  | The CIDR block. |
| `Description` | string | no |  | A description for the entry.<br>Constraints: Up to 255 characters in length. |

### AdditionalKeyExchangeMethodsListValue

- Kind: structure
- The key exchange method number that is permitted for an additional key exchange round.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | integer | no |  | The key exchange method number. |

### AdditionalKeyExchangeMethodsRequestListValue

- Kind: structure
- Specifies a key exchange method number that is permitted for an additional key exchange round.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | integer | no |  | The key exchange method number. |

### AdditionalKeyExchangeRequirement

- Kind: enum

| Value | Description |
|---|---|
| `required` |  |
| `optional` |  |

### AddressAttributeName

- Kind: enum

| Value | Description |
|---|---|
| `domain-name` |  |

### AddressFamily

- Kind: enum

| Value | Description |
|---|---|
| `ipv4` |  |
| `ipv6` |  |

### AddressTransfer

- Kind: structure
- Details on the Elastic IP address transfer. For more information, see [Transfer Elastic IP addresses](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-eips.html#transfer-EIPs-intro) in the Amazon VPC User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PublicIp` | string | no |  | The Elastic IP address being transferred. |
| `AllocationId` | string | no |  | The allocation ID of an Elastic IP address. |
| `TransferAccountId` | string | no |  | The ID of the account that you want to transfer the Elastic IP address to. |
| `TransferOfferExpirationTimestamp` | timestamp | no |  | The timestamp when the Elastic IP address transfer expired. When the source account starts the transfer, the transfer account has seven hours to allocate the Elastic IP address to complete the transfer, or the Elastic IP address will return to its original owner. |
| `TransferOfferAcceptedTimestamp` | timestamp | no |  | The timestamp when the Elastic IP address transfer was accepted. |
| `AddressTransferStatus` | [AddressTransferStatus](shapes-1.md#addresstransferstatus) | no |  | The Elastic IP address transfer status. |

### AddressTransferStatus

- Kind: enum

| Value | Description |
|---|---|
| `pending` |  |
| `disabled` |  |
| `accepted` |  |

### Affinity

- Kind: enum

| Value | Description |
|---|---|
| `default` |  |
| `host` |  |

### AggregationStatusEnum

- Kind: enum

| Value | Description |
|---|---|
| `included` |  |
| `excluded` |  |

### AllocationState

- Kind: enum

| Value | Description |
|---|---|
| `available` |  |
| `under-assessment` |  |
| `permanent-failure` |  |
| `released` |  |
| `released-permanent-failure` |  |
| `pending` |  |
| `configuring` |  |

### AllocationStrategy

- Kind: enum

| Value | Description |
|---|---|
| `lowestPrice` |  |
| `diversified` |  |
| `capacityOptimized` |  |
| `capacityOptimizedPrioritized` |  |
| `priceCapacityOptimized` |  |

### AllocationType

- Kind: enum

| Value | Description |
|---|---|
| `used` |  |
| `future` |  |
| `cancelling` |  |

### AllowedImagesSettingsDisabledState

- Kind: enum

| Value | Description |
|---|---|
| `disabled` |  |

### AllowedImagesSettingsEnabledState

- Kind: enum

| Value | Description |
|---|---|
| `enabled` |  |
| `audit-mode` |  |

### AllowsMultipleInstanceTypes

- Kind: enum

| Value | Description |
|---|---|
| `on` |  |
| `off` |  |

### AlternatePathHint

- Kind: structure
- Describes an potential intermediate component of a feasible path.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ComponentId` | string | no |  | The ID of the component. |
| `ComponentArn` | string | no |  | The Amazon Resource Name (ARN) of the component. |

### AmdSevSnp

- Kind: enum

| Value | Description |
|---|---|
| `enabled` |  |
| `disabled` |  |

### AmdSevSnpSpecification

- Kind: enum

| Value | Description |
|---|---|
| `enabled` |  |
| `disabled` |  |

### AnalysisComponent

- Kind: structure
- Describes a path component.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no |  | The ID of the component. |
| `Arn` | string | no |  | The Amazon Resource Name (ARN) of the component. |
| `Name` | string | no |  | The name of the analysis component. |

### AnalysisLoadBalancerListener

- Kind: structure
- Describes a load balancer listener.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LoadBalancerPort` | integer | no | range 0..65535 | The port on which the load balancer is listening. |
| `InstancePort` | integer | no | range 0..65535 | [Classic Load Balancers] The back-end port for the listener. |

### AnalysisLoadBalancerTarget

- Kind: structure
- Describes a load balancer target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Address` | string | no | length 0..15; pattern `^([0-9]{1,3}.){3}[0-9]{1,3}$` | The IP address. |
| `AvailabilityZone` | string | no |  | The Availability Zone. |
| `AvailabilityZoneId` | string | no |  | The ID of the Availability Zone. |
| `Instance` | [AnalysisComponent](shapes-1.md#analysiscomponent) | no |  | Information about the instance. |
| `Port` | integer | no | range 0..65535 | The port on which the target is listening. |

### AnalysisRouteTableRoute

- Kind: structure
- Describes a route table route.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DestinationCidr` | string | no |  | The destination IPv4 address, in CIDR notation. |
| `DestinationPrefixListId` | string | no |  | The prefix of the Amazon Web Services service. |
| `EgressOnlyInternetGatewayId` | string | no |  | The ID of an egress-only internet gateway. |
| `GatewayId` | string | no |  | The ID of the gateway, such as an internet gateway or virtual private gateway. |
| `InstanceId` | string | no |  | The ID of the instance, such as a NAT instance. |
| `NatGatewayId` | string | no |  | The ID of a NAT gateway. |
| `NetworkInterfaceId` | string | no |  | The ID of a network interface. |
| `Origin` | string | no |  | Describes how the route was created. The following are the possible values:<br>- CreateRouteTable - The route was automatically created when the route table was created.<br>- CreateRoute - The route was manually added to the route table.<br>- EnableVgwRoutePropagation - The route was propagated by route propagation. |
| `TransitGatewayId` | string | no |  | The ID of a transit gateway. |
| `VpcPeeringConnectionId` | string | no |  | The ID of a VPC peering connection. |
| `State` | string | no |  | The state. The following are the possible values:<br>- active<br>- blackhole |
| `CarrierGatewayId` | string | no |  | The ID of a carrier gateway. |
| `CoreNetworkArn` | string | no | length 1..1283 | The Amazon Resource Name (ARN) of a core network. |
| `LocalGatewayId` | string | no |  | The ID of a local gateway. |

### AnalysisStatus

- Kind: enum

| Value | Description |
|---|---|
| `running` |  |
| `succeeded` |  |
| `failed` |  |

### ApplianceModeSupportValue

- Kind: enum

| Value | Description |
|---|---|
| `enable` |  |
| `disable` |  |

### ApplicationStatus

- Kind: structure
- Describes the application-level health status for an instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [ApplicationStatusEnum](shapes-1.md#applicationstatusenum) | no |  | The current instance-level application status. This status is derived from application status checks with `Aggregation` set to `included`. Possible values:<br>- `ok` – All included checks passed.<br>- `impaired` – At least one included check failed.<br>- `initializing` – At least one included check is initializing, and no included check is impaired.<br>- `insufficient-data` – At least one included check has insufficient data, and no included check is impaired or initializing.<br>- `not-applicable` – No checks with `Aggregation` set to `included` apply to the instance.<br>- `suppressed` – Application status reporting is suppressed for the instance.<br>Checks with `Aggregation` set to `excluded` do not affect this value. |
| `StatusTimeStamp` | timestamp | no |  | The date and time of the last status update. |
| `StatusSince` | timestamp | no |  | The date and time when the current status started. |
| `ResumeAt` | timestamp | no |  | The date and time when application status reporting resumes after suppression. |
| `Details` | list<[ApplicationStatusDetail](shapes-1.md#applicationstatusdetail)> | no |  | Details about the application status checks for the instance. |

### ApplicationStatusCheckAssociationObject

- Kind: structure
- Information about an application status check association. Each item in the `associationSet` of a `DescribeApplicationStatusCheckAssociations` response is of this type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationStatusCheckId` | string | no |  | The ID of the application status check. |
| `AssociationType` | [AssociationTypeEnum](shapes-1.md#associationtypeenum) | no |  | The type of target that the application status check is associated with. Possible values:<br>- `tag` – The check applies to current and future instances with a matching tag key-value pair.<br>- `instance-id` – The check applies to a specific instance. |
| `Key` | string | no |  | The key for the association. This value is present only for tag-based associations, where it contains the tag key. For instance-based associations, this value is absent. |
| `Value` | string | no |  | The value for the association target. For tag-based associations, this is the tag value. For instance-based associations, this is the instance ID (for example, `i-0123456789abcdef0`). |

### ApplicationStatusCheckEnum

- Kind: enum

| Value | Description |
|---|---|
| `passed` |  |
| `failed` |  |
| `initializing` |  |
| `insufficient-data` |  |
| `not-applicable` |  |

### ApplicationStatusDetail

- Kind: structure
- Describes the details of an application status check for an instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationStatusCheckId` | string | no |  | The ID of the application status check. |
| `CheckUpdateTime` | timestamp | no |  | The date and time when the check was last updated. |
| `Aggregation` | [AggregationStatusEnum](shapes-1.md#aggregationstatusenum) | no |  | The aggregation setting for the application status check. When set to `included`, the result of this check contributes to the instance-level application status. When set to `excluded`, the check runs independently and does not affect the instance-level status. |
| `Status` | [ApplicationStatusCheckEnum](shapes-1.md#applicationstatuscheckenum) | no |  | The status of the individual application status check. Possible values:<br>- `passed` – The check reached its success threshold.<br>- `failed` – The check reached its failure threshold.<br>- `initializing` – The check is initializing or has not reached a success or failure threshold.<br>- `insufficient-data` – The check does not have enough data to determine a result.<br>- `not-applicable` – The check does not apply to the instance.<br>This value reflects the check result and is not affected by aggregation or suppression. |
| `StatusTimeStamp` | timestamp | no |  | The date and time of the last status update for this check. |
| `StatusSince` | timestamp | no |  | The date and time when the current status started for this check. |
| `Reason` | [ApplicationStatusReason](shapes-1.md#applicationstatusreason) | no |  | The reason for the current status. |

### ApplicationStatusEnum

- Kind: enum

| Value | Description |
|---|---|
| `ok` |  |
| `impaired` |  |
| `initializing` |  |
| `insufficient-data` |  |
| `not-applicable` |  |
| `suppressed` |  |

### ApplicationStatusReason

- Kind: structure
- Describes the reason for an application status check result.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | string | no |  | The reason code for the application status check result. Possible values:<br>- `ResponseCodeMatched` – The HTTP status code returned by the health check matched the configured `StatusCodeMatcher`.<br>- `ResponseCodeMismatch` – The HTTP status code returned by the health check did not match the configured `StatusCodeMatcher`.<br>- `ConnectionTimeout` – The connection to the target timed out.<br>- `ResponseTimeout` – The health check timed out while waiting for a response from the target.<br>- `ConnectionRefused` – The target refused the health check connection.<br>- `ConnectionReset` – The target reset the health check connection before returning a response.<br>Current health check results use the values in the preceding list. Legacy results that do not contain structured reason metadata can instead contain a producer error type, such as `Http Status Code` or `HttpConnectTimeoutException`.<br>For `ResponseCodeMatched` and `ResponseCodeMismatch`, the `statusCode` field contains the returned HTTP status code. The `protocol` field contains the protocol used for the health check. |
| `StatusCode` | integer | no |  | The HTTP status code returned by the health check. |
| `Protocol` | string | no |  | The protocol used for the health check. Possible values: `HTTP` and `HTTPS`. |

### ApplyCancellationCharges

- Kind: enum

| Value | Description |
|---|---|
| `commitment-wind-down` |  |

### ArchitectureType

- Kind: enum

| Value | Description |
|---|---|
| `i386` |  |
| `x86_64` |  |
| `arm64` |  |
| `x86_64_mac` |  |
| `arm64_mac` |  |

### ArchitectureValues

- Kind: enum

| Value | Description |
|---|---|
| `i386` |  |
| `x86_64` |  |
| `arm64` |  |
| `x86_64_mac` |  |
| `arm64_mac` |  |

### AsnAssociation

- Kind: structure
- An Autonomous System Number (ASN) and BYOIP CIDR association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Asn` | string | no |  | The association's ASN. |
| `Cidr` | string | no |  | The association's CIDR. |
| `StatusMessage` | string | no |  | The association's status message. |
| `State` | [AsnAssociationState](shapes-1.md#asnassociationstate) | no |  | The association's state. |

### AsnAssociationState

- Kind: enum

| Value | Description |
|---|---|
| `disassociated` |  |
| `failed-disassociation` |  |
| `failed-association` |  |
| `pending-disassociation` |  |
| `pending-association` |  |
| `associated` |  |

### AsnAuthorizationContext

- Kind: structure
- Provides authorization for Amazon to bring an Autonomous System Number (ASN) to a specific Amazon Web Services account using bring your own ASN (BYOASN). For details on the format of the message and signature, see [Tutorial: Bring your ASN to IPAM](https://docs.aws.amazon.com/vpc/latest/ipam/tutorials-byoasn.html) in the Amazon VPC IPAM guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  | The authorization context's message. |
| `Signature` | string | yes |  | The authorization context's signature. |

### AsnState

- Kind: enum

| Value | Description |
|---|---|
| `deprovisioned` |  |
| `failed-deprovision` |  |
| `failed-provision` |  |
| `pending-deprovision` |  |
| `pending-provision` |  |
| `provisioned` |  |

### AssignedPrivateIpAddress

- Kind: structure
- Describes the private IP addresses assigned to a network interface.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PrivateIpAddress` | string | no |  | The private IP address assigned to the network interface. |

### AssociatedKmsKey

- Kind: structure
- Describes an KMS key that is associated with an Amazon EBS snapshot, in addition to the key the snapshot is encrypted under. An associated key provides a second way to access the snapshot's data for cross-account sharing and copying.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KmsKeyId` | string | no |  | The Amazon Resource Name (ARN) of the associated KMS key. |

### AssociatedNetworkType

- Kind: enum

| Value | Description |
|---|---|
| `vpc` |  |

### AssociatedRole

- Kind: structure
- Information about the associated IAM roles.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssociatedRoleArn` | string | no | length 1..1283 | The ARN of the associated IAM role. |
| `CertificateS3BucketName` | string | no |  | The name of the Amazon S3 bucket in which the Amazon S3 object is stored. |
| `CertificateS3ObjectKey` | string | no |  | The key of the Amazon S3 object where the certificate, certificate chain, and encrypted private key bundle are stored. The object key is formatted as follows: `role_arn`/`certificate_arn`. |
| `EncryptionKmsKeyId` | string | no |  | The ID of the KMS key used to encrypt the private key. |

### AssociatedTargetNetwork

- Kind: structure
- Describes a target network that is associated with a Client VPN endpoint. A target network is a subnet in a VPC.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NetworkId` | string | no |  | The ID of the subnet. |
| `NetworkType` | [AssociatedNetworkType](shapes-1.md#associatednetworktype) | no |  | The target network type. |

### AssociationStatus

- Kind: structure
- Describes the state of a target network association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | [AssociationStatusCode](shapes-1.md#associationstatuscode) | no |  | The state of the target network association. |
| `Message` | string | no |  | A message about the status of the target network association, if applicable. |

### AssociationStatusCode

- Kind: enum

| Value | Description |
|---|---|
| `associating` |  |
| `associated` |  |
| `association-failed` |  |
| `disassociating` |  |
| `disassociated` |  |

### AssociationTypeEnum

- Kind: enum

| Value | Description |
|---|---|
| `tag` |  |
| `instance-id` |  |

### AttachmentEnaSrdSpecification

- Kind: structure
- ENA Express uses Amazon Web Services Scalable Reliable Datagram (SRD) technology to increase the maximum bandwidth used per stream and minimize tail latency of network traffic between EC2 instances. With ENA Express, you can communicate between two EC2 instances in the same subnet within the same account, or in different accounts. Both sending and receiving instances must have ENA Express enabled.<br>To improve the reliability of network packet delivery, ENA Express reorders network packets on the receiving end by default. However, some UDP-based applications are designed to handle network packets that are out of order to reduce the overhead for packet delivery at the network layer. When ENA Express is enabled, you can specify whether UDP network traffic uses it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnaSrdEnabled` | boolean | no |  | Indicates whether ENA Express is enabled for the network interface. |
| `EnaSrdUdpSpecification` | [AttachmentEnaSrdUdpSpecification](shapes-1.md#attachmentenasrdudpspecification) | no |  | Configures ENA Express for UDP network traffic. |

### AttachmentEnaSrdUdpSpecification

- Kind: structure
- ENA Express is compatible with both TCP and UDP transport protocols. When it's enabled, TCP traffic automatically uses it. However, some UDP-based applications are designed to handle network packets that are out of order, without a need for retransmission, such as live video broadcasting or other near-real-time applications. For UDP traffic, you can specify whether to use ENA Express, based on your application environment needs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnaSrdUdpEnabled` | boolean | no |  | Indicates whether UDP traffic to and from the instance uses ENA Express. To specify this setting, you must first enable ENA Express. |

### AttachmentLimitType

- Kind: enum

| Value | Description |
|---|---|
| `shared` |  |
| `dedicated` |  |

### AttachmentStatus

- Kind: enum

| Value | Description |
|---|---|
| `attaching` |  |
| `attached` |  |
| `detaching` |  |
| `detached` |  |

### AttributeBooleanValue

- Kind: structure
- Describes a value for a resource attribute that is a Boolean value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | boolean | no |  | The attribute value. The valid values are `true` or `false`. |

### AttributeValue

- Kind: structure
- Describes a value for a resource attribute that is a String.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | string | no |  | The attribute value. The value is case-sensitive. |

### AutoAcceptSharedAssociationsValue

- Kind: enum

| Value | Description |
|---|---|
| `enable` |  |
| `disable` |  |

### AutoAcceptSharedAttachmentsValue

- Kind: enum

| Value | Description |
|---|---|
| `enable` |  |
| `disable` |  |

### AutoPlacement

- Kind: enum

| Value | Description |
|---|---|
| `on` |  |
| `off` |  |

### AutoProvisionZonesState

- Kind: enum

| Value | Description |
|---|---|
| `enabled` |  |
| `disabled` |  |

### AutoScalingIpsState

- Kind: enum

| Value | Description |
|---|---|
| `enabled` |  |
| `disabled` |  |

### AvailabilityMode

- Kind: enum

| Value | Description |
|---|---|
| `zonal` |  |
| `regional` |  |

### AvailabilityZone

- Kind: structure
- Describes Availability Zones, Local Zones, and Wavelength Zones.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OptInStatus` | [AvailabilityZoneOptInStatus](shapes-1.md#availabilityzoneoptinstatus) | no |  | For Availability Zones, this parameter always has the value of `opt-in-not-required`.<br>For Local Zones and Wavelength Zones, this parameter is the opt-in status. The possible values are `opted-in` and `not-opted-in`. |
| `Messages` | list<[AvailabilityZoneMessage](shapes-1.md#availabilityzonemessage)> | no |  | Any messages about the Availability Zone, Local Zone, or Wavelength Zone. |
| `RegionName` | string | no |  | The name of the Region. |
| `ZoneName` | string | no |  | The name of the Availability Zone, Local Zone, or Wavelength Zone. |
| `ZoneId` | string | no |  | The ID of the Availability Zone, Local Zone, or Wavelength Zone. |
| `GroupName` | string | no |  | The name of the zone group. For example:<br>- Availability Zones - `us-east-1-zg-1`<br>- Local Zones - `us-west-2-lax-1`<br>- Wavelength Zones - `us-east-1-wl1-bos-wlz-1` |
| `NetworkBorderGroup` | string | no |  | The name of the network border group. |
| `ZoneType` | string | no |  | The type of zone.<br>Valid values: `availability-zone` \| `local-zone` \| `wavelength-zone` |
| `ParentZoneName` | string | no |  | The name of the zone that handles some of the Local Zone or Wavelength Zone control plane operations, such as API calls. |
| `ParentZoneId` | string | no |  | The ID of the zone that handles some of the Local Zone or Wavelength Zone control plane operations, such as API calls. |
| `GroupLongName` | string | no |  | The long name of the Availability Zone group, Local Zone group, or Wavelength Zone group. |
| `Geography` | list<[AvailabilityZoneGeography](shapes-1.md#availabilityzonegeography)> | no |  | The geography information for the Availability Zone or Local Zone. The geography is returned as a list. |
| `SubGeography` | list<[AvailabilityZoneSubGeography](shapes-1.md#availabilityzonesubgeography)> | no |  | The sub-geography information for the Availability Zone or Local Zone. The sub-geography is returned as a list. |
| `State` | [AvailabilityZoneState](shapes-1.md#availabilityzonestate) | no |  | The state of the Availability Zone, Local Zone, or Wavelength Zone. The possible values are `available`, `unavailable`, and `constrained`. |

### AvailabilityZoneAddress

- Kind: structure
- For regional NAT gateways only: The configuration specifying which Elastic IP address (EIP) to use for handling outbound NAT traffic from a specific Availability Zone.<br>A regional NAT gateway is a single NAT Gateway that works across multiple availability zones (AZs) in your VPC, providing redundancy, scalability and availability across all the AZs in a Region.<br>For more information, see [Regional NAT gateways for automatic multi-AZ expansion](https://docs.aws.amazon.com/vpc/latest/userguide/nat-gateways-regional.html) in the Amazon VPC User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityZone` | string | no |  | For regional NAT gateways only: The Availability Zone where this specific NAT gateway configuration will be active. Each AZ in a regional NAT gateway has its own configuration to handle outbound NAT traffic from that AZ.<br>A regional NAT gateway is a single NAT Gateway that works across multiple availability zones (AZs) in your VPC, providing redundancy, scalability and availability across all the AZs in a Region. |
| `AvailabilityZoneId` | string | no |  | For regional NAT gateways only: The ID of the Availability Zone where this specific NAT gateway configuration will be active. Each AZ in a regional NAT gateway has its own configuration to handle outbound NAT traffic from that AZ. Use this instead of AvailabilityZone for consistent identification of AZs across Amazon Web Services Regions.<br>A regional NAT gateway is a single NAT Gateway that works across multiple availability zones (AZs) in your VPC, providing redundancy, scalability and availability across all the AZs in a Region. |
| `AllocationIds` | list<string> | no |  | The allocation IDs of the Elastic IP addresses (EIPs) to be used for handling outbound NAT traffic in this specific Availability Zone. |

### AvailabilityZoneGeography

- Kind: structure
- Describes the geography information for an Availability Zone or Local Zone.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the geography, for example, `United States of America`. |

### AvailabilityZoneMessage

- Kind: structure
- Describes a message about an Availability Zone, Local Zone, or Wavelength Zone.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | The message about the Availability Zone, Local Zone, or Wavelength Zone. |

### AvailabilityZoneOptInStatus

- Kind: enum

| Value | Description |
|---|---|
| `opt-in-not-required` |  |
| `opted-in` |  |
| `not-opted-in` |  |

### AvailabilityZoneState

- Kind: enum

| Value | Description |
|---|---|
| `available` |  |
| `information` |  |
| `impaired` |  |
| `unavailable` |  |
| `constrained` |  |

### AvailabilityZoneSubGeography

- Kind: structure
- Describes the sub-geography information for an Availability Zone or Local Zone.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the sub-geography, for example, `Oregon.` |

### BandwidthWeightingType

- Kind: enum

| Value | Description |
|---|---|
| `default` |  |
| `vpc-1` |  |
| `ebs-1` |  |

### BareMetal

- Kind: enum

| Value | Description |
|---|---|
| `included` |  |
| `required` |  |
| `excluded` |  |

### BaselineEbsBandwidthMbps

- Kind: structure
- The minimum and maximum baseline bandwidth to Amazon EBS, in Mbps. For more information, see [Amazon EBS–optimized instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ebs-optimized.html) in the Amazon EC2 User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Min` | integer | no |  | The minimum baseline bandwidth, in Mbps. If this parameter is not specified, there is no minimum limit. |
| `Max` | integer | no |  | The maximum baseline bandwidth, in Mbps. If this parameter is not specified, there is no maximum limit. |

### BaselineEbsBandwidthMbpsRequest

- Kind: structure
- The minimum and maximum baseline bandwidth to Amazon EBS, in Mbps. For more information, see [Amazon EBS–optimized instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ebs-optimized.html) in the Amazon EC2 User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Min` | integer | no |  | The minimum baseline bandwidth, in Mbps. To specify no minimum limit, omit this parameter. |
| `Max` | integer | no |  | The maximum baseline bandwidth, in Mbps. To specify no maximum limit, omit this parameter. |

### BatchState

- Kind: enum

| Value | Description |
|---|---|
| `submitted` |  |
| `active` |  |
| `cancelled` |  |
| `failed` |  |
| `cancelled_running` |  |
| `cancelled_terminating` |  |
| `modifying` |  |

### BgpStatus

- Kind: enum

| Value | Description |
|---|---|
| `up` |  |
| `down` |  |

### BlockPublicAccessMode

- Kind: enum

| Value | Description |
|---|---|
| `off` |  |
| `block-bidirectional` |  |
| `block-ingress` |  |

### BlockPublicAccessStates

- Kind: structure
- The state of VPC Block Public Access (BPA).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InternetGatewayBlockMode` | [BlockPublicAccessMode](shapes-1.md#blockpublicaccessmode) | no |  | The mode of VPC BPA.<br>- `off`: VPC BPA is not enabled and traffic is allowed to and from internet gateways and egress-only internet gateways in this Region.<br>- `block-bidirectional`: Block all traffic to and from internet gateways and egress-only internet gateways in this Region (except for excluded VPCs and subnets).<br>- `block-ingress`: Block all internet traffic to the VPCs in this Region (except for VPCs or subnets which are excluded). Only traffic to and from NAT gateways and egress-only internet gateways is allowed because these gateways only allow outbound connections to be established. |

### BootModeOverrideValues

- Kind: enum

| Value | Description |
|---|---|
| `uefi` |  |

### BootModeType

- Kind: enum

| Value | Description |
|---|---|
| `legacy-bios` |  |
| `uefi` |  |

### BootModeValues

- Kind: enum

| Value | Description |
|---|---|
| `legacy-bios` |  |
| `uefi` |  |
| `uefi-preferred` |  |

### BundleTaskError

- Kind: structure
- Describes an error for BundleInstance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | string | no |  | The error code. |
| `Message` | string | no |  | The error message. |

### BundleTaskState

- Kind: enum

| Value | Description |
|---|---|
| `pending` |  |
| `waiting-for-shutdown` |  |
| `bundling` |  |
| `storing` |  |
| `cancelling` |  |
| `complete` |  |
| `failed` |  |

### BurstablePerformance

- Kind: enum

| Value | Description |
|---|---|
| `included` |  |
| `required` |  |
| `excluded` |  |

### Byoasn

- Kind: structure
- The Autonomous System Number (ASN) and BYOIP CIDR association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Asn` | string | no |  | A public 2-byte or 4-byte ASN. |
| `IpamId` | string | no |  | An IPAM ID. |
| `StatusMessage` | string | no |  | The status message. |
| `State` | [AsnState](shapes-1.md#asnstate) | no |  | The provisioning state of the BYOASN. |

### ByoipCidr

- Kind: structure
- Information about an address range that is provisioned for use with your Amazon Web Services resources through bring your own IP addresses (BYOIP).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Cidr` | string | no |  | The address range, in CIDR notation. |
| `Description` | string | no |  | The description of the address range. |
| `AsnAssociations` | list<[AsnAssociation](shapes-1.md#asnassociation)> | no |  | The BYOIP CIDR associations with ASNs. |
| `StatusMessage` | string | no |  | Upon success, contains the ID of the address pool. Otherwise, contains an error message. |
| `State` | [ByoipCidrState](shapes-1.md#byoipcidrstate) | no |  | The state of the address range.<br>- `advertised`: The address range is being advertised to the internet by Amazon Web Services.<br>- `deprovisioned`: The address range is deprovisioned.<br>- `failed-deprovision`: The request to deprovision the address range was unsuccessful. Ensure that all EIPs from the range have been deallocated and try again.<br>- `failed-provision`: The request to provision the address range was unsuccessful.<br>- `pending-deprovision`: You’ve submitted a request to deprovision an address range and it's pending.<br>- `pending-provision`: You’ve submitted a request to provision an address range and it's pending.<br>- `provisioned`: The address range is provisioned and can be advertised. The range is not currently advertised.<br>- `provisioned-not-publicly-advertisable`: The address range is provisioned and cannot be advertised. |
| `NetworkBorderGroup` | string | no |  | If you have [Local Zones](https://docs.aws.amazon.com/local-zones/latest/ug/how-local-zones-work.html) enabled, you can choose a network border group for Local Zones when you provision and advertise a BYOIPv4 CIDR. Choose the network border group carefully as the EIP and the Amazon Web Services resource it is associated with must reside in the same network border group.<br>You can provision BYOIP address ranges to and advertise them in the following Local Zone network border groups:<br>- us-east-1-dfw-2<br>- us-west-2-lax-1<br>- us-west-2-phx-2<br>Note:<br>You cannot provision or advertise BYOIPv6 address ranges in Local Zones at this time. |
| `AdvertisementType` | string | no |  | Specifies the advertisement method for the BYOIP CIDR. Valid values are:<br>- `unicast`: IP is advertised from a single location (regional services like EC2)<br>- `anycast`: IP is advertised from multiple global locations simultaneously (global services like CloudFront)<br>For more information, see [Bring your own IP to CloudFront using IPAM](https://docs.aws.amazon.com/vpc/latest/ipam/tutorials-byoip-cloudfront.html) in the Amazon VPC IPAM User Guide. |
| `PoolId` | string | no |  | The ID of the address pool associated with the CIDR. |
| `IpamPoolId` | string | no |  | The ID of the IPAM pool associated with the CIDR. |

### ByoipCidrState

- Kind: enum

| Value | Description |
|---|---|
| `advertised` |  |
| `deprovisioned` |  |
| `failed-deprovision` |  |
| `failed-provision` |  |
| `pending-advertising` |  |
| `pending-deprovision` |  |
| `pending-provision` |  |
| `pending-withdrawal` |  |
| `provisioned` |  |
| `provisioned-not-publicly-advertisable` |  |

### CallerRole

- Kind: enum

| Value | Description |
|---|---|
| `odcr-owner` |  |
| `unused-reservation-billing-owner` |  |

### CancelBatchErrorCode

- Kind: enum

| Value | Description |
|---|---|
| `fleetRequestIdDoesNotExist` |  |
| `fleetRequestIdMalformed` |  |
| `fleetRequestNotInCancellableState` |  |
| `unexpectedError` |  |

### CancelCapacityReservationFleetError

- Kind: structure
- Describes a Capacity Reservation Fleet cancellation error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | string | no |  | The error code. |
| `Message` | string | no |  | The error message. |

### CancelSpotFleetRequestsError

- Kind: structure
- Describes a Spot Fleet error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | [CancelBatchErrorCode](shapes-1.md#cancelbatcherrorcode) | no |  | The error code. |
| `Message` | string | no |  | The description for the error code. |

### CancelSpotFleetRequestsErrorItem

- Kind: structure
- Describes a Spot Fleet request that was not successfully canceled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Error` | [CancelSpotFleetRequestsError](shapes-1.md#cancelspotfleetrequestserror) | no |  | The error. |
| `SpotFleetRequestId` | string | no |  | The ID of the Spot Fleet request. |

### CancelSpotFleetRequestsSuccessItem

- Kind: structure
- Describes a Spot Fleet request that was successfully canceled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CurrentSpotFleetRequestState` | [BatchState](shapes-1.md#batchstate) | no |  | The current state of the Spot Fleet request. |
| `PreviousSpotFleetRequestState` | [BatchState](shapes-1.md#batchstate) | no |  | The previous state of the Spot Fleet request. |
| `SpotFleetRequestId` | string | no |  | The ID of the Spot Fleet request. |

### CancelSpotInstanceRequestState

- Kind: enum

| Value | Description |
|---|---|
| `active` |  |
| `open` |  |
| `closed` |  |
| `cancelled` |  |
| `completed` |  |

### CancellationTerms

- Kind: structure
- Describes the cancellation terms for cancelling a future-dated Capacity Reservation during its commitment duration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CancellationType` | [ApplyCancellationCharges](shapes-1.md#applycancellationcharges) | no |  | The type of cancellation charge. Possible values include `commitment-wind-down`. |
| `ReservationState` | string | no |  | The state that the Capacity Reservation will transition to after cancellation. |
| `CommittedInstanceCount` | integer | no |  | The number of instances under commitment after cancellation. |
| `ChargeCommitmentDurationHours` | long | no |  | The number of hours for which cancellation charges will apply. |
| `ChargeEndDate` | timestamp | no |  | The date and time at which cancellation charges will stop. |

### CancelledSpotInstanceRequest

- Kind: structure
- Describes a request to cancel a Spot Instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SpotInstanceRequestId` | string | no |  | The ID of the Spot Instance request. |
| `State` | [CancelSpotInstanceRequestState](shapes-1.md#cancelspotinstancerequeststate) | no |  | The state of the Spot Instance request. |

### CapacityAllocation

- Kind: structure
- Information about instance capacity usage for a Capacity Reservation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AllocationType` | [AllocationType](shapes-1.md#allocationtype) | no |  | The usage type. `used` indicates that the instance capacity is in use by instances that are running in the Capacity Reservation. |
| `Count` | integer | no |  | The amount of instance capacity associated with the usage. For example a value of `4` indicates that instance capacity for 4 instances is currently in use. |
| `AllocationMetadata` | list<[CapacityAllocationMetadataEntry](shapes-1.md#capacityallocationmetadataentry)> | no |  | Additional metadata associated with the capacity allocation. Each entry contains a key-value pair providing context about the allocation. |

### CapacityAllocationMetadataEntry

- Kind: structure
- A key-value pair that provides additional metadata about a capacity allocation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no |  | The key of the metadata entry. |
| `Value` | string | no |  | The value of the metadata entry. |

### CapacityBlockExtension

- Kind: structure
- Describes a Capacity Block extension. With an extension, you can extend the duration of time for an existing Capacity Block.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapacityReservationId` | string | no |  | The reservation ID of the Capacity Block extension. |
| `InstanceType` | string | no |  | The instance type of the Capacity Block extension. |
| `InstanceCount` | integer | no |  | The number of instances in the Capacity Block extension. |
| `AvailabilityZone` | string | no |  | The Availability Zone of the Capacity Block extension. |
| `AvailabilityZoneId` | string | no |  | The Availability Zone ID of the Capacity Block extension. |
| `CapacityBlockExtensionOfferingId` | string | no |  | The ID of the Capacity Block extension offering. |
| `CapacityBlockExtensionDurationHours` | integer | no |  | The duration of the Capacity Block extension in hours. |
| `CapacityBlockExtensionStatus` | [CapacityBlockExtensionStatus](shapes-1.md#capacityblockextensionstatus) | no |  | The status of the Capacity Block extension. A Capacity Block extension can have one of the following statuses:<br>- `payment-pending` - The Capacity Block extension payment is processing. If your payment can't be processed within 12 hours, the Capacity Block extension is failed.<br>- `payment-failed` - Payment for the Capacity Block extension request was not successful.<br>- `payment-succeeded` - Payment for the Capacity Block extension request was successful. You receive an invoice that reflects the one-time upfront payment. In the invoice, you can associate the paid amount with the Capacity Block reservation ID. |
| `CapacityBlockExtensionPurchaseDate` | timestamp | no |  | The date when the Capacity Block extension was purchased. |
| `CapacityBlockExtensionStartDate` | timestamp | no |  | The start date of the Capacity Block extension. |
| `CapacityBlockExtensionEndDate` | timestamp | no |  | The end date of the Capacity Block extension. |
| `UpfrontFee` | string | no |  | The total price to be paid up front. |
| `CurrencyCode` | string | no |  | The currency of the payment for the Capacity Block extension. |
| `ZoneType` | string | no |  | The type of zone where the Capacity Block extension is located. |

### CapacityBlockExtensionStatus

- Kind: enum

| Value | Description |
|---|---|
| `payment-pending` |  |
| `payment-failed` |  |
| `payment-succeeded` |  |

### CapacityBlockInstanceTypePreference

- Kind: structure
- Instance type preference for a Capacity Block search. Specifies one or more instance types to evaluate when searching for available Capacity Blocks.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceType` | string | no |  | The instance type to consider in the Capacity Block search. |

### CapacityBlockInterconnectStatus

- Kind: enum

| Value | Description |
|---|---|
| `ok` |  |
| `impaired` |  |
| `insufficient-data` |  |

### CapacityBlockOfferingSegment

- Kind: structure
- Describes an individual segment within a Capacity Block offering. Each segment represents a distinct block of capacity with its own Availability Zone, instance type, duration, pricing, and schedule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceType` | string | no |  | The instance type of the Capacity Block offering segment. |
| `AvailabilityZone` | string | no |  | The Availability Zone of the Capacity Block offering segment. |
| `AvailabilityZoneId` | string | no |  | The ID of the Availability Zone for the Capacity Block offering segment. |
| `InstanceCount` | integer | no |  | The number of instances in the Capacity Block offering segment. |
| `StartDate` | timestamp | no |  | The start date of the Capacity Block offering segment. |
| `EndDate` | timestamp | no |  | The end date of the Capacity Block offering segment. |
| `CapacityBlockDurationHours` | integer | no |  | The number of hours for the duration of the Capacity Block offering segment. |
| `CapacityBlockDurationMinutes` | integer | no |  | The number of minutes for the duration of the Capacity Block offering segment. |
| `UpfrontFee` | string | no |  | The total price to be paid up front for the Capacity Block offering segment. |
| `CurrencyCode` | string | no |  | The currency of the payment for the Capacity Block offering segment. |
| `ZoneType` | string | no |  | The type of zone where the Capacity Block offering segment is available. |

### CapacityBlockResourceState

- Kind: enum

| Value | Description |
|---|---|
| `active` |  |
| `expired` |  |
| `unavailable` |  |
| `cancelled` |  |
| `failed` |  |
| `scheduled` |  |
| `payment-pending` |  |
| `payment-failed` |  |

### CapacityManagerDataExportStatus

- Kind: enum

| Value | Description |
|---|---|
| `pending` |  |
| `in-progress` |  |
| `delivered` |  |
| `failed` |  |

### CapacityManagerMonitoredTagKey

- Kind: structure
- Describes a tag key that is being monitored by Capacity Manager, including its activation status and the earliest available data point.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TagKey` | string | no |  | The tag key being monitored. |
| `Status` | [CapacityManagerMonitoredTagKeyStatus](shapes-1.md#capacitymanagermonitoredtagkeystatus) | no |  | The current status of the monitored tag key. Valid values are `activating`, `activated`, `deactivating`, and `suspended`. |
| `StatusMessage` | string | no |  | A message providing additional details about the current status of the monitored tag key. |
| `CapacityManagerProvided` | boolean | no |  | Indicates whether this tag key is provided by Capacity Manager by default, rather than being user-activated. |
| `EarliestDatapointTimestamp` | timestamp | no |  | The earliest timestamp from which tag data is available for queries, in UTC ISO 8601 format. |

### CapacityManagerMonitoredTagKeyStatus

- Kind: enum

| Value | Description |
|---|---|
| `activating` |  |
| `activated` |  |
| `deactivating` |  |
| `suspended` |  |

### CapacityManagerStatus

- Kind: enum

| Value | Description |
|---|---|
| `enabled` |  |
| `disabled` |  |

### CapacityManagerTagDimension

- Kind: structure
- A key-value pair representing a tag associated with a capacity resource in Capacity Manager.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no |  | The tag key. |
| `Value` | string | no |  | The tag value. |

### CapacityReservationAdjustmentDetails

- Kind: structure
- Describes the configuration that a Capacity Reservation will have after a pending adjustment is applied.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StartDate` | timestamp | no |  | The start date that the Capacity Reservation will have after the adjustment. |
| `EndDate` | timestamp | no |  | The end date that the Capacity Reservation will have after the adjustment. |
| `CommitmentEndDate` | timestamp | no |  | The date and time at which the commitment duration will expire after the adjustment. |
| `EndDateType` | string | no |  | Indicates the way in which the Capacity Reservation will end after the adjustment. Possible values are:<br>- `unlimited` - The Capacity Reservation remains active until you explicitly cancel it.<br>- `limited` - The Capacity Reservation expires automatically at the date and time given by `endDate`. |
| `CommitmentDuration` | long | no |  | The commitment duration, in seconds, that the Capacity Reservation will have after the adjustment. |

### CapacityReservationAdjustmentStatus

- Kind: enum

| Value | Description |
|---|---|
| `requested` |  |
| `applied` |  |
| `rejected` |  |

### CapacityReservationBillingRequestStatus

- Kind: enum

| Value | Description |
|---|---|
| `pending` |  |
| `accepted` |  |
| `rejected` |  |
| `cancelled` |  |
| `revoked` |  |
| `expired` |  |

### CapacityReservationCancellationQuoteState

- Kind: enum

| Value | Description |
|---|---|
| `pending` |  |
| `active` |  |
| `expired` |  |

### CapacityReservationCommitmentInfo

- Kind: structure
- Information about your commitment for a future-dated Capacity Reservation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CommittedInstanceCount` | integer | no |  | The instance capacity that you committed to when you requested the future-dated Capacity Reservation. |
| `CommitmentEndDate` | timestamp | no |  | The date and time at which the commitment duration expires, in the ISO8601 format in the UTC time zone (`YYYY-MM-DDThh:mm:ss.sssZ`). You can't decrease the instance count or cancel the Capacity Reservation before this date and time. |
| `CommitmentDuration` | long | no |  | The commitment duration, in seconds, for the future-dated Capacity Reservation. This is the minimum duration for which you commit to having the Capacity Reservation in the `active` state in your account after it has been delivered. |

### CapacityReservationConfiguration

- Kind: structure
- Describes the configuration of a Capacity Reservation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceCount` | integer | no |  | The number of instances in the Capacity Reservation. |
| `ReservationState` | string | no |  | The current state of the Capacity Reservation. |

### CapacityReservationDeliveryPreference

- Kind: enum

| Value | Description |
|---|---|
| `fixed` |  |
| `incremental` |  |

### CapacityReservationFleetCancellationState

- Kind: structure
- Describes a Capacity Reservation Fleet that was successfully cancelled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CurrentFleetState` | [CapacityReservationFleetState](shapes-1.md#capacityreservationfleetstate) | no |  | The current state of the Capacity Reservation Fleet. |
| `PreviousFleetState` | [CapacityReservationFleetState](shapes-1.md#capacityreservationfleetstate) | no |  | The previous state of the Capacity Reservation Fleet. |
| `CapacityReservationFleetId` | string | no |  | The ID of the Capacity Reservation Fleet that was successfully cancelled. |

### CapacityReservationFleetState

- Kind: enum

| Value | Description |
|---|---|
| `submitted` |  |
| `modifying` |  |
| `active` |  |
| `partially_fulfilled` |  |
| `expiring` |  |
| `expired` |  |
| `cancelling` |  |
| `cancelled` |  |
| `failed` |  |

### CapacityReservationGroup

- Kind: structure
- Describes a resource group to which a Capacity Reservation has been added.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupArn` | string | no |  | The ARN of the resource group. |
| `OwnerId` | string | no |  | The ID of the Amazon Web Services account that owns the resource group. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/ec2/service/2016-11-15/ec2-2016-11-15.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
