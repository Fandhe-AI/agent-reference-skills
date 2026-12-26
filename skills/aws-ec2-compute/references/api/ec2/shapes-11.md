---
source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/ec2/service/2016-11-15/ec2-2016-11-15.json
---

# Amazon Elastic Compute Cloud data types (ec2) (part 11/15)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `ec2`.

Snippet taken from https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/ec2/service/2016-11-15/ec2-2016-11-15.json#L7822-L7837 (shape `ApplicationStatusesResponseType`, lines 7822-7837 of the model file, verbatim):

```json
    "com.amazonaws.ec2#ApplicationStatusesResponseType": {
      "type": "structure",
      "members": {
        "Instances": {
          "target": "com.amazonaws.ec2#InstanceApplicationStatusSet",
          "traits": {
            "aws.protocols#ec2QueryName": "InstanceSet",
            "smithy.api#documentation": "<p>The application status information for the instances.</p>",
            "smithy.api#xmlName": "instanceSet"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>Describes the application statuses for instances.</p>"
      }
    },
```

## Options / Props

### ApplicationStatusCheckResponseObject

- Kind: structure
- Describes an application status check.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationStatusCheckId` | string | no |  | The ID of the application status check. |
| `Aggregation` | [AggregationStatusEnum](shapes-1.md#aggregationstatusenum) | no |  | The aggregation setting for the application status check. When set to `included`, the result of this check contributes to the instance-level application status. When set to `excluded`, the check runs independently and does not affect the instance-level status. |
| `HealthCheckPaths` | list<[HealthCheckPathResponseObject](shapes-3.md#healthcheckpathresponseobject)> | no |  | The health check paths for the application status check. |
| `Protocol` | [NetworkProtocolEnum](shapes-8.md#networkprotocolenum) | no |  | The protocol used for the health check. |
| `Port` | integer | no |  | The port used for the health check. |
| `Path` | string | no |  | The URL path used for the health check HTTP request. |
| `DeviceIndex` | integer | no |  | The index of the network device used for the health check. The value is greater than or equal to 0. |
| `IpVersion` | [IpVersionEnum](shapes-6.md#ipversionenum) | no |  | The IP version used for the health check. |
| `IpScope` | [IpScopeEnum](shapes-6.md#ipscopeenum) | no |  | The IP scope used for the health check. |
| `Interval` | integer | no |  | The interval, in seconds, between health checks. Valid value: 60. |
| `Timeout` | integer | no |  | The amount of time, in seconds, to wait for a health check response. Valid values: 1 to 30. |
| `FailureThreshold` | integer | no |  | The number of consecutive failed health checks before the application status is considered impaired. The value must be greater than 0. |
| `SuccessThreshold` | integer | no |  | The number of consecutive successful health checks before the application status is considered healthy. The value must be greater than 0. |
| `StatusCodeMatcher` | string | no |  | The comma-separated list of individual HTTP status codes or ranges that indicate a successful health check response. |
| `InitializationGracePeriodSeconds` | integer | no | range -1..600 | The number of seconds to wait before starting health checks after an instance is launched. Valid values: 1 to 600. |
| `LastUpdatedAt` | timestamp | no |  | The date and time when the application status check was last updated. |
| `TargetTagAssociations` | list<[CustomTagKeyValueResponsePair](shapes-2.md#customtagkeyvalueresponsepair)> | no |  | The [tags](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Using_Tags.html) associated with the application status check. Instances with these tags are automatically monitored by this check. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags assigned to the application status check. |
| `CreationTime` | timestamp | no |  | The date and time when the application status check was created. |
| `ModifyTime` | timestamp | no |  | The date and time when the application status check was last modified. |
| `DeletionTime` | timestamp | no |  | The date and time when the application status check was deleted. |

### ApplicationStatusesResponseType

- Kind: structure
- Describes the application statuses for instances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Instances` | list<[InstanceApplicationStatus](shapes-11.md#instanceapplicationstatus)> | no |  | The application status information for the instances. |

### CapacityBlock

- Kind: structure
- Reserve powerful GPU instances on a future date to support your short duration machine learning (ML) workloads. Instances that run inside a Capacity Block are automatically placed close together inside [Amazon EC2 UltraClusters](http://aws.amazon.com/ec2/ultraclusters/), for low-latency, petabit-scale, non-blocking networking.<br>You can also reserve Amazon EC2 UltraServers. UltraServers connect multiple EC2 instances using a low-latency, high-bandwidth accelerator interconnect (NeuronLink). They are built to tackle very large-scale AI/ML workloads that require significant processing power. For more information, see Amazon EC2 UltraServers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapacityBlockId` | string | no |  | The ID of the Capacity Block. |
| `UltraserverType` | string | no |  | The EC2 UltraServer type of the Capacity Block. |
| `AvailabilityZone` | string | no |  | The Availability Zone of the Capacity Block. |
| `AvailabilityZoneId` | string | no |  | The Availability Zone ID of the Capacity Block. |
| `CapacityReservationIds` | list<string> | no |  | The ID of the Capacity Reservation. |
| `StartDate` | timestamp | no |  | The date and time at which the Capacity Block was started. |
| `EndDate` | timestamp | no |  | The date and time at which the Capacity Block expires. When a Capacity Block expires, all instances in the Capacity Block are terminated. |
| `CreateDate` | timestamp | no |  | The date and time at which the Capacity Block was created. |
| `State` | [CapacityBlockResourceState](shapes-1.md#capacityblockresourcestate) | no |  | The state of the Capacity Block. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags assigned to the Capacity Block. |

### CapacityManagerDataExportResponse

- Kind: structure
- Contains information about a Capacity Manager data export configuration, including export settings, delivery status, and recent export activity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapacityManagerDataExportId` | string | no |  | The unique identifier for the data export configuration. |
| `S3BucketName` | string | no |  | The name of the S3 bucket where export files are delivered. |
| `S3BucketPrefix` | string | no |  | The S3 key prefix used for organizing export files within the bucket. |
| `Schedule` | [Schedule](shapes-9.md#schedule) | no |  | The frequency at which data exports are generated. |
| `OutputFormat` | [OutputFormat](shapes-8.md#outputformat) | no |  | The file format of the exported data. |
| `CreateTime` | timestamp | no |  | The timestamp when the data export configuration was created. |
| `LatestDeliveryStatus` | [CapacityManagerDataExportStatus](shapes-1.md#capacitymanagerdataexportstatus) | no |  | The status of the most recent export delivery. |
| `LatestDeliveryStatusMessage` | string | no |  | A message describing the status of the most recent export delivery, including any error details if the delivery failed. |
| `LatestDeliveryS3LocationUri` | string | no |  | The S3 URI of the most recently delivered export file. |
| `LatestDeliveryTime` | timestamp | no |  | The timestamp when the most recent export was delivered to S3. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags associated with the data export configuration. |

### CapacityReservationCancellationQuote

- Kind: structure
- Describes a Capacity Reservation cancellation quote, which provides the cancellation terms for cancelling a future-dated Capacity Reservation during its commitment duration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapacityReservationCancellationQuoteId` | string | no |  | The ID of the cancellation quote. |
| `CapacityReservationId` | string | no |  | The ID of the Capacity Reservation associated with the cancellation quote. |
| `CreateTime` | timestamp | no |  | The date and time at which the cancellation quote was created. |
| `ExpirationTime` | timestamp | no |  | The date and time at which the cancellation quote expires. |
| `QuoteState` | [CapacityReservationCancellationQuoteState](shapes-1.md#capacityreservationcancellationquotestate) | no |  | The state of the cancellation quote. Possible values include `pending`, `active`, and `expired`. |
| `CurrentConfiguration` | [CapacityReservationConfiguration](shapes-1.md#capacityreservationconfiguration) | no |  | The current configuration of the Capacity Reservation. |
| `CancellationTerms` | list<[CancellationTerms](shapes-1.md#cancellationterms)> | no |  | The cancellation terms associated with the quote, including the fee type and charge details. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags assigned to the cancellation quote. |

### CapacityReservationModificationQuote

- Kind: structure
- Describes a Capacity Reservation modification quote, which provides the terms for changing the start date or the commitment of a future-dated Capacity Reservation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapacityReservationModificationQuoteId` | string | no |  | The ID of the modification quote. |
| `CapacityReservationId` | string | no |  | The ID of the Capacity Reservation associated with the modification quote. |
| `CreateTime` | timestamp | no |  | The date and time at which the modification quote was created. |
| `ExpirationTime` | timestamp | no |  | The date and time at which the modification quote expires. |
| `QuoteState` | [CapacityReservationModificationQuoteState](shapes-2.md#capacityreservationmodificationquotestate) | no |  | The state of the modification quote itself. Possible values are:<br>- `active` - The quote can still be used.<br>- `expired` - The quote can no longer be used. A quote becomes `expired` at its `expirationTime`. |
| `CurrentConfiguration` | [ModificationQuoteCurrentConfiguration](shapes-7.md#modificationquotecurrentconfiguration) | no |  | The configuration that the Capacity Reservation has at the time the quote was generated. |
| `ModificationTerms` | [ModificationTerms](shapes-7.md#modificationterms) | no |  | The terms of the modification, including the configuration that the Capacity Reservation will have if you accept them by using `ModifyCapacityReservation`. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags assigned to the modification quote. |

### CarrierGateway

- Kind: structure
- Describes a carrier gateway.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CarrierGatewayId` | string | no |  | The ID of the carrier gateway. |
| `VpcId` | string | no |  | The ID of the VPC associated with the carrier gateway. |
| `State` | [CarrierGatewayState](shapes-2.md#carriergatewaystate) | no |  | The state of the carrier gateway. |
| `OwnerId` | string | no |  | The Amazon Web Services account ID of the owner of the carrier gateway. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags assigned to the carrier gateway. |

### ClassicLinkInstance

- Kind: structure
- Note:<br>Deprecated.<br>Describes a linked EC2-Classic instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Groups` | list<[GroupIdentifier](shapes-3.md#groupidentifier)> | no |  | The security groups. |
| `InstanceId` | string | no |  | The ID of the instance. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | Any tags assigned to the instance. |
| `VpcId` | string | no |  | The ID of the VPC. |

### CoipPool

- Kind: structure
- Describes a customer-owned address pool.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PoolId` | string | no |  | The ID of the address pool. |
| `PoolCidrs` | list<string> | no |  | The address ranges of the address pool. |
| `LocalGatewayRouteTableId` | string | no |  | The ID of the local gateway route table. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags. |
| `PoolArn` | string | no | length 1..1283 | The ARN of the address pool. |

### ConversionTask

- Kind: structure
- Describes a conversion task.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConversionTaskId` | string | no |  | The ID of the conversion task. |
| `ExpirationTime` | string | no |  | The time when the task expires. If the upload isn't complete before the expiration time, we automatically cancel the task. |
| `ImportInstance` | [ImportInstanceTaskDetails](shapes-8.md#importinstancetaskdetails) | no |  | If the task is for importing an instance, this contains information about the import instance task. |
| `ImportVolume` | [ImportVolumeTaskDetails](shapes-4.md#importvolumetaskdetails) | no |  | If the task is for importing a volume, this contains information about the import volume task. |
| `State` | [ConversionTaskState](shapes-2.md#conversiontaskstate) | no |  | The state of the conversion task. |
| `StatusMessage` | string | no |  | The status message related to the conversion task. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | Any tags assigned to the task. |

### CustomerGateway

- Kind: structure
- Describes a customer gateway.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateArn` | string | no |  | The Amazon Resource Name (ARN) for the customer gateway certificate. |
| `DeviceName` | string | no |  | The name of customer gateway device. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | Any tags assigned to the customer gateway. |
| `BgpAsnExtended` | string | no |  | The customer gateway device's Border Gateway Protocol (BGP) Autonomous System Number (ASN).<br>Valid values: `2,147,483,648` to `4,294,967,295` |
| `CustomerGatewayId` | string | no |  | The ID of the customer gateway. |
| `State` | string | no |  | The current state of the customer gateway (`pending \| available \| deleting \| deleted`). |
| `Type` | string | no |  | The type of VPN connection the customer gateway supports (`ipsec.1`). |
| `IpAddress` | string | no |  | The IP address for the customer gateway device's outside interface. The address must be static. If `OutsideIpAddressType` in your VPN connection options is set to `PrivateIpv4`, you can use an RFC6598 or RFC1918 private IPv4 address. If `OutsideIpAddressType` is set to `PublicIpv4`, you can use a public IPv4 address. If `OutsideIpAddressType` is set to `Ipv6`, you can use a public IPv6 address. |
| `BgpAsn` | string | no |  | The customer gateway device's Border Gateway Protocol (BGP) Autonomous System Number (ASN).<br>Valid values: `1` to `2,147,483,647` |

### DeclarativePoliciesReport

- Kind: structure
- Describes the metadata of the account status report.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReportId` | string | no |  | The ID of the report. |
| `S3Bucket` | string | no |  | The name of the Amazon S3 bucket where the report is located. |
| `S3Prefix` | string | no |  | The prefix for your S3 object. |
| `TargetId` | string | no |  | The root ID, organizational unit ID, or account ID.<br>Format:<br>- For root: `r-ab12`<br>- For OU: `ou-ab12-cdef1234`<br>- For account: `123456789012` |
| `StartTime` | timestamp | no |  | The time when the report generation started. |
| `EndTime` | timestamp | no |  | The time when the report generation ended. |
| `Status` | [ReportState](shapes-9.md#reportstate) | no |  | The current status of the report. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | Any tags assigned to the report. |

### DhcpOptions

- Kind: structure
- The set of DHCP options.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OwnerId` | string | no |  | The ID of the Amazon Web Services account that owns the DHCP options set. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | Any tags assigned to the DHCP options set. |
| `DhcpOptionsId` | string | no |  | The ID of the set of DHCP options. |
| `DhcpConfigurations` | list<[DhcpConfiguration](shapes-2.md#dhcpconfiguration)> | no |  | The DHCP options in the set. |

### Ec2InstanceConnectEndpoint

- Kind: structure
- Describes an EC2 Instance Connect Endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OwnerId` | string | no |  | The ID of the Amazon Web Services account that created the EC2 Instance Connect Endpoint. |
| `InstanceConnectEndpointId` | string | no |  | The ID of the EC2 Instance Connect Endpoint. |
| `InstanceConnectEndpointArn` | string | no | length 1..1283 | The Amazon Resource Name (ARN) of the EC2 Instance Connect Endpoint. |
| `State` | [Ec2InstanceConnectEndpointState](shapes-3.md#ec2instanceconnectendpointstate) | no |  | The current state of the EC2 Instance Connect Endpoint. |
| `StateMessage` | string | no |  | The message for the current state of the EC2 Instance Connect Endpoint. Can include a failure message. |
| `DnsName` | string | no |  | The DNS name of the EC2 Instance Connect Endpoint. |
| `FipsDnsName` | string | no |  | The Federal Information Processing Standards (FIPS) compliant DNS name of the EC2 Instance Connect Endpoint. |
| `NetworkInterfaceIds` | list<string> | no |  | The ID of the elastic network interface that Amazon EC2 automatically created when creating the EC2 Instance Connect Endpoint. |
| `VpcId` | string | no |  | The ID of the VPC in which the EC2 Instance Connect Endpoint was created. |
| `AvailabilityZone` | string | no |  | The Availability Zone of the EC2 Instance Connect Endpoint. |
| `CreatedAt` | timestamp | no |  | The date and time that the EC2 Instance Connect Endpoint was created. |
| `SubnetId` | string | no |  | The ID of the subnet in which the EC2 Instance Connect Endpoint was created. |
| `PreserveClientIp` | boolean | no |  | Indicates whether your client's IP address is preserved as the source when you connect to a resource. The following are the possible values.<br>- `true` - Use the IP address of the client. Your instance must have an IPv4 address.<br>- `false` - Use the IP address of the network interface.<br>Default: `false` |
| `SecurityGroupIds` | list<string> | no |  | The security groups associated with the endpoint. If you didn't specify a security group, the default security group for your VPC is associated with the endpoint. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags assigned to the EC2 Instance Connect Endpoint. |
| `IpAddressType` | [IpAddressType](shapes-6.md#ipaddresstype) | no |  | The IP address type of the endpoint. |
| `PublicDnsNames` | [InstanceConnectEndpointPublicDnsNames](shapes-4.md#instanceconnectendpointpublicdnsnames) | no |  | The public DNS names of the endpoint. |
| `AvailabilityZoneId` | string | no |  | The ID of the Availability Zone of the EC2 Instance Connect Endpoint. |

### EgressOnlyInternetGateway

- Kind: structure
- Describes an egress-only internet gateway.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Attachments` | list<[InternetGatewayAttachment](shapes-6.md#internetgatewayattachment)> | no |  | Information about the attachment of the egress-only internet gateway. |
| `EgressOnlyInternetGatewayId` | string | no |  | The ID of the egress-only internet gateway. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags assigned to the egress-only internet gateway. |

### ElasticGpus

- Kind: structure
- Note:<br>Amazon Elastic Graphics reached end of life on January 8, 2024.<br>Describes an Elastic Graphics accelerator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ElasticGpuId` | string | no |  | The ID of the Elastic Graphics accelerator. |
| `AvailabilityZone` | string | no |  | The Availability Zone in the which the Elastic Graphics accelerator resides. |
| `ElasticGpuType` | string | no |  | The type of Elastic Graphics accelerator. |
| `ElasticGpuHealth` | [ElasticGpuHealth](shapes-3.md#elasticgpuhealth) | no |  | The status of the Elastic Graphics accelerator. |
| `ElasticGpuState` | [ElasticGpuState](shapes-3.md#elasticgpustate) | no |  | The state of the Elastic Graphics accelerator. |
| `InstanceId` | string | no |  | The ID of the instance to which the Elastic Graphics accelerator is attached. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags assigned to the Elastic Graphics accelerator. |

### ExportImageTask

- Kind: structure
- Describes an export image task.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no |  | A description of the image being exported. |
| `ExportImageTaskId` | string | no |  | The ID of the export image task. |
| `ImageId` | string | no |  | The ID of the image. |
| `Progress` | string | no |  | The percent complete of the export image task. |
| `S3ExportLocation` | [ExportTaskS3Location](shapes-3.md#exporttasks3location) | no |  | Information about the destination Amazon S3 bucket. |
| `Status` | string | no |  | The status of the export image task. The possible values are `active`, `completed`, `deleting`, and `deleted`. |
| `StatusMessage` | string | no |  | The status message for the export image task. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | Any tags assigned to the export image task. |

### ExportTask

- Kind: structure
- Describes an export instance task.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no |  | A description of the resource being exported. |
| `ExportTaskId` | string | no |  | The ID of the export task. |
| `ExportToS3Task` | [ExportToS3Task](shapes-3.md#exporttos3task) | no |  | Information about the export task. |
| `InstanceExportDetails` | [InstanceExportDetails](shapes-4.md#instanceexportdetails) | no |  | Information about the instance to export. |
| `State` | [ExportTaskState](shapes-3.md#exporttaskstate) | no |  | The state of the export task. |
| `StatusMessage` | string | no |  | The status message related to the export task. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags for the export task. |

### FlexCostAllocationPolicyDescription

- Kind: structure
- Describes a flex cost allocation policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FcaPolicyId` | string | no | length 22..22; pattern `^fcap-[a-f0-9]{17}$` | The ID of the policy. |
| `FcaPolicyArn` | string | no | length 1..1024 | The Amazon Resource Name (ARN) of the policy. |
| `NetworkResourceType` | [FlexCostAllocationNetworkResourceType](shapes-3.md#flexcostallocationnetworkresourcetype) | no |  | The type of network resource that the policy applies to. |
| `NatFcaPolicyDocument` | [NatFlexCostAllocationPolicyDocument](shapes-7.md#natflexcostallocationpolicydocument) | no |  | The policy document that defines cost allocation for NAT gateways. |
| `InstanceFcaPolicyDocument` | [InstanceFlexCostAllocationPolicyDocument](shapes-4.md#instanceflexcostallocationpolicydocument) | no |  | The policy document that defines cost allocation for EC2 instances. |
| `PcxFcaPolicyDocument` | [PcxFlexCostAllocationPolicyDocument](shapes-8.md#pcxflexcostallocationpolicydocument) | no |  | The policy document that defines cost allocation for Amazon VPC peering connections. |
| `ShowBackEnabled` | boolean | no |  | Indicates whether showback reporting is enabled for the policy. |
| `OwnerAccount` | string | no |  | The ID of the account that owns the policy. |
| `Description` | string | no |  | The description of the policy. |
| `LatestVersion` | integer | no | range 1..2147483647 | The number of the latest version of the policy. |
| `VersionExpectedEffectiveAt` | timestamp | no |  | The date and time when the latest version of the policy is expected to apply to network traffic. The policy configuration in this response is from the latest version. |
| `PolicyCreatedAt` | timestamp | no |  | The date and time when the policy was created. |
| `UpdatedAt` | timestamp | no |  | The date and time when the policy was last updated. |
| `ManagedBy` | [ManagedBy](shapes-7.md#managedby) | no |  | The entity that manages the policy. Valid values are:<br>- `account` - The account that owns the policy created it.<br>- `declarative-policy` - An Amazon Web Services Organizations declarative policy created the policy. You can't modify or delete the policy. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags assigned to the policy. |

### FpgaImage

- Kind: structure
- Describes an Amazon FPGA image (AFI).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FpgaImageId` | string | no |  | The FPGA image identifier (AFI ID). |
| `FpgaImageGlobalId` | string | no |  | The global FPGA image identifier (AGFI ID). |
| `Name` | string | no |  | The name of the AFI. |
| `Description` | string | no |  | The description of the AFI. |
| `ShellVersion` | string | no |  | The version of the Amazon Web Services Shell that was used to create the bitstream. |
| `PciId` | [PciId](shapes-8.md#pciid) | no |  | Information about the PCI bus. |
| `State` | [FpgaImageState](shapes-3.md#fpgaimagestate) | no |  | Information about the state of the AFI. |
| `CreateTime` | timestamp | no |  | The date and time the AFI was created. |
| `UpdateTime` | timestamp | no |  | The time of the most recent update to the AFI. |
| `OwnerId` | string | no |  | The ID of the Amazon Web Services account that owns the AFI. |
| `OwnerAlias` | string | no |  | The alias of the AFI owner. Possible values include `self`, `amazon`, and `aws-marketplace`. |
| `ProductCodes` | list<[ProductCode](shapes-8.md#productcode)> | no |  | The product codes for the AFI. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | Any tags assigned to the AFI. |
| `Public` | boolean | no |  | Indicates whether the AFI is public. |
| `DataRetentionSupport` | boolean | no |  | Indicates whether data retention support is enabled for the AFI. |
| `InstanceTypes` | list<string> | no |  | The instance types supported by the AFI. |

### Host

- Kind: structure
- Describes the properties of the Dedicated Host.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoPlacement` | [AutoPlacement](shapes-1.md#autoplacement) | no |  | Whether auto-placement is on or off. |
| `AvailabilityZone` | string | no |  | The Availability Zone of the Dedicated Host. |
| `AvailableCapacity` | [AvailableCapacity](shapes-4.md#availablecapacity) | no |  | Information about the instances running on the Dedicated Host. |
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensuring Idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `HostId` | string | no |  | The ID of the Dedicated Host. |
| `HostProperties` | [HostProperties](shapes-4.md#hostproperties) | no |  | The hardware specifications of the Dedicated Host. |
| `HostReservationId` | string | no |  | The reservation ID of the Dedicated Host. This returns a `null` response if the Dedicated Host doesn't have an associated reservation. |
| `Instances` | list<[HostInstance](shapes-4.md#hostinstance)> | no |  | The IDs and instance type that are currently running on the Dedicated Host. |
| `State` | [AllocationState](shapes-1.md#allocationstate) | no |  | The Dedicated Host's state. |
| `AllocationTime` | timestamp | no |  | The time that the Dedicated Host was allocated. |
| `ReleaseTime` | timestamp | no |  | The time that the Dedicated Host was released. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | Any tags assigned to the Dedicated Host. |
| `HostRecovery` | [HostRecovery](shapes-4.md#hostrecovery) | no |  | Indicates whether host recovery is enabled or disabled for the Dedicated Host. |
| `AllowsMultipleInstanceTypes` | [AllowsMultipleInstanceTypes](shapes-1.md#allowsmultipleinstancetypes) | no |  | Indicates whether the Dedicated Host supports multiple instance types of the same instance family. If the value is `on`, the Dedicated Host supports multiple instance types in the instance family. If the value is `off`, the Dedicated Host supports a single instance type only. |
| `OwnerId` | string | no |  | The ID of the Amazon Web Services account that owns the Dedicated Host. |
| `AvailabilityZoneId` | string | no |  | The ID of the Availability Zone in which the Dedicated Host is allocated. |
| `MemberOfServiceLinkedResourceGroup` | boolean | no |  | Indicates whether the Dedicated Host is in a host resource group. If memberOfServiceLinkedResourceGroup is `true`, the host is in a host resource group; otherwise, it is not. |
| `OutpostArn` | string | no |  | The Amazon Resource Name (ARN) of the Amazon Web Services Outpost on which the Dedicated Host is allocated. |
| `HostMaintenance` | [HostMaintenance](shapes-4.md#hostmaintenance) | no |  | Indicates whether host maintenance is enabled or disabled for the Dedicated Host. |
| `AssetId` | string | no |  | The ID of the Outpost hardware asset on which the Dedicated Host is allocated. |
| `CpuOptions` | [HostCpuOptions](shapes-3.md#hostcpuoptions) | no |  | The CPU options for the Dedicated Host, including AMD Secure Encrypted Virtualization-Secure Nested Paging (AMD SEV-SNP) settings. |

### HostReservation

- Kind: structure
- Details about the Dedicated Host Reservation and associated Dedicated Hosts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Count` | integer | no |  | The number of Dedicated Hosts the reservation is associated with. |
| `CurrencyCode` | [CurrencyCodeValues](shapes-2.md#currencycodevalues) | no |  | The currency in which the `upfrontPrice` and `hourlyPrice` amounts are specified. At this time, the only supported currency is `USD`. |
| `Duration` | integer | no |  | The length of the reservation's term, specified in seconds. Can be `31536000 (1 year)` \| `94608000 (3 years)`. |
| `End` | timestamp | no |  | The date and time that the reservation ends. |
| `HostIdSet` | list<string> | no |  | The IDs of the Dedicated Hosts associated with the reservation. |
| `HostReservationId` | string | no |  | The ID of the reservation that specifies the associated Dedicated Hosts. |
| `HourlyPrice` | string | no |  | The hourly price of the reservation. |
| `InstanceFamily` | string | no |  | The instance family of the Dedicated Host Reservation. The instance family on the Dedicated Host must be the same in order for it to benefit from the reservation. |
| `OfferingId` | string | no |  | The ID of the reservation. This remains the same regardless of which Dedicated Hosts are associated with it. |
| `PaymentOption` | [PaymentOption](shapes-8.md#paymentoption) | no |  | The payment option selected for this reservation. |
| `Start` | timestamp | no |  | The date and time that the reservation started. |
| `State` | [ReservationState](shapes-9.md#reservationstate) | no |  | The state of the reservation. |
| `UpfrontPrice` | string | no |  | The upfront price of the reservation. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | Any tags assigned to the Dedicated Host Reservation. |

### ImageUsageReport

- Kind: structure
- The configuration and status of an image usage report.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImageId` | string | no |  | The ID of the image that was specified when the report was created. |
| `ReportId` | string | no |  | The ID of the report. |
| `ResourceTypes` | list<[ImageUsageResourceType](shapes-4.md#imageusageresourcetype)> | no |  | The resource types that were specified when the report was created. |
| `AccountIds` | list<string> | no |  | The IDs of the Amazon Web Services accounts that were specified when the report was created. |
| `State` | string | no |  | The current state of the report. Possible values:<br>- `available` - The report is available to view.<br>- `pending` - The report is being created and not available to view.<br>- `error` - The report could not be created. |
| `StateReason` | string | no |  | Provides additional details when the report is in an `error` state. |
| `CreationTime` | timestamp | no |  | The date and time when the report was created. |
| `ExpirationTime` | timestamp | no |  | The date and time when Amazon EC2 will delete the report (30 days after the report was created). |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | Any tags assigned to the report. |

### InstanceApplicationStatus

- Kind: structure
- Describes the application status for an instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceId` | string | no |  | The ID of the instance. |
| `AvailabilityZone` | string | no |  | The Availability Zone of the instance. |
| `AvailabilityZoneId` | string | no |  | The ID of the Availability Zone of the instance. |
| `ApplicationStatus` | [ApplicationStatus](shapes-1.md#applicationstatus) | no |  | The application status for the instance. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags assigned to the instance. |

### InstanceEventWindowAssociationRequest

- Kind: structure
- One or more targets associated with the specified event window. Only one type of target (instance ID, instance tag, or Dedicated Host ID) can be associated with an event window.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceIds` | list<string> | no |  | The IDs of the instances to associate with the event window. If the instance is on a Dedicated Host, you can't specify the Instance ID parameter; you must use the Dedicated Host ID parameter. |
| `InstanceTags` | list<[Tag](shapes-10.md#tag)> | no |  | The instance tags to associate with the event window. Any instances associated with the tags will be associated with the event window.<br>Note that while you can't create tag keys beginning with `aws:`, you can specify existing Amazon Web Services managed tag keys (with the `aws:` prefix) when specifying them as targets to associate with the event window. |
| `DedicatedHostIds` | list<string> | no |  | The IDs of the Dedicated Hosts to associate with the event window. |

### InstanceEventWindowAssociationTarget

- Kind: structure
- One or more targets associated with the event window.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceIds` | list<string> | no |  | The IDs of the instances associated with the event window. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The instance tags associated with the event window. Any instances associated with the tags will be associated with the event window.<br>Note that while you can't create tag keys beginning with `aws:`, you can specify existing Amazon Web Services managed tag keys (with the `aws:` prefix) when specifying them as targets to associate with the event window. |
| `DedicatedHostIds` | list<string> | no |  | The IDs of the Dedicated Hosts associated with the event window. |

### InstanceEventWindowDisassociationRequest

- Kind: structure
- The targets to disassociate from the specified event window.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceIds` | list<string> | no |  | The IDs of the instances to disassociate from the event window. |
| `InstanceTags` | list<[Tag](shapes-10.md#tag)> | no |  | The instance tags to disassociate from the event window. Any instances associated with the tags will be disassociated from the event window. |
| `DedicatedHostIds` | list<string> | no |  | The IDs of the Dedicated Hosts to disassociate from the event window. |

### InstanceImageMetadata

- Kind: structure
- Information about the instance and the AMI used to launch the instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceId` | string | no |  | The ID of the instance. |
| `InstanceType` | [InstanceType](shapes-5.md#instancetype) | no |  | The instance type. |
| `LaunchTime` | timestamp | no |  | The time the instance was launched. |
| `AvailabilityZone` | string | no |  | The Availability Zone or Local Zone of the instance. |
| `ZoneId` | string | no |  | The ID of the Availability Zone or Local Zone of the instance. |
| `State` | [InstanceState](shapes-4.md#instancestate) | no |  | The current state of the instance. |
| `OwnerId` | string | no |  | The ID of the Amazon Web Services account that owns the instance. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | Any tags assigned to the instance. |
| `ImageMetadata` | [ImageMetadata](shapes-4.md#imagemetadata) | no |  | Information about the AMI used to launch the instance. |
| `Operator` | [OperatorResponse](shapes-8.md#operatorresponse) | no |  | The entity that manages the instance. |

### InternetGateway

- Kind: structure
- Describes an internet gateway.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Attachments` | list<[InternetGatewayAttachment](shapes-6.md#internetgatewayattachment)> | no |  | Any VPCs attached to the internet gateway. |
| `InternetGatewayId` | string | no |  | The ID of the internet gateway. |
| `OwnerId` | string | no |  | The ID of the Amazon Web Services account that owns the internet gateway. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | Any tags assigned to the internet gateway. |

### Ipam

- Kind: structure
- IPAM is a VPC feature that you can use to automate your IP address management workflows including assigning, tracking, troubleshooting, and auditing IP addresses across Amazon Web Services Regions and accounts throughout your Amazon Web Services Organization. For more information, see [What is IPAM?](https://docs.aws.amazon.com/vpc/latest/ipam/what-is-it-ipam.html) in the Amazon VPC IPAM User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OwnerId` | string | no |  | The Amazon Web Services account ID of the owner of the IPAM. |
| `IpamId` | string | no |  | The ID of the IPAM. |
| `IpamArn` | string | no | length 1..1283 | The Amazon Resource Name (ARN) of the IPAM. |
| `IpamRegion` | string | no |  | The Amazon Web Services Region of the IPAM. |
| `PublicDefaultScopeId` | string | no |  | The ID of the IPAM's default public scope. |
| `PrivateDefaultScopeId` | string | no |  | The ID of the IPAM's default private scope. |
| `ScopeCount` | integer | no |  | The number of scopes in the IPAM. The scope quota is 5. For more information on quotas, see [Quotas in IPAM](https://docs.aws.amazon.com/vpc/latest/ipam/quotas-ipam.html) in the Amazon VPC IPAM User Guide. |
| `Description` | string | no |  | The description for the IPAM. |
| `OperatingRegions` | list<[IpamOperatingRegion](shapes-6.md#ipamoperatingregion)> | no |  | The operating Regions for an IPAM. Operating Regions are Amazon Web Services Regions where the IPAM is allowed to manage IP address CIDRs. IPAM only discovers and monitors resources in the Amazon Web Services Regions you select as operating Regions.<br>For more information about operating Regions, see [Create an IPAM](https://docs.aws.amazon.com/vpc/latest/ipam/create-ipam.html) in the Amazon VPC IPAM User Guide. |
| `State` | [IpamState](shapes-6.md#ipamstate) | no |  | The state of the IPAM. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value. |
| `DefaultResourceDiscoveryId` | string | no |  | The IPAM's default resource discovery ID. |
| `DefaultResourceDiscoveryAssociationId` | string | no |  | The IPAM's default resource discovery association ID. |
| `ResourceDiscoveryAssociationCount` | integer | no |  | The IPAM's resource discovery association count. |
| `StateMessage` | string | no |  | The state message. |
| `Tier` | [IpamTier](shapes-6.md#ipamtier) | no |  | IPAM is offered in a Free Tier and an Advanced Tier. For more information about the features available in each tier and the costs associated with the tiers, see [Amazon VPC pricing > IPAM tab](http://aws.amazon.com/vpc/pricing/). |
| `EnablePrivateGua` | boolean | no |  | Enable this option to use your own GUA ranges as private IPv6 addresses. This option is disabled by default. |
| `MeteredAccount` | [IpamMeteredAccount](shapes-6.md#ipammeteredaccount) | no |  | A metered account is an Amazon Web Services account that is charged for active IP addresses managed in IPAM. For more information, see [Enable cost distribution](https://docs.aws.amazon.com/vpc/latest/ipam/ipam-enable-cost-distro.html) in the Amazon VPC IPAM User Guide.<br>Possible values:<br>- `ipam-owner` (default): The Amazon Web Services account which owns the IPAM is charged for all active IP addresses managed in IPAM.<br>- `resource-owner`: The Amazon Web Services account that owns the IP address is charged for the active IP address. |

### IpamInternetRegistryAssociation

- Kind: structure
- Contains information about an association between an IPAM and a Regional Internet Registry (RIR) for delegated RPKI management.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OwnerId` | string | no |  | The ID of the Amazon Web Services account that owns the internet registry association. |
| `IpamInternetRegistryAssociationId` | string | no |  | The ID of the internet registry association. |
| `IpamInternetRegistryAssociationArn` | string | no | length 1..1283 | The Amazon Resource Name (ARN) of the internet registry association. |
| `IpamId` | string | no |  | The ID of the associated IPAM. |
| `IpamRegion` | string | no |  | The Amazon Web Services Region of the IPAM. |
| `Rir` | [Rir](shapes-9.md#rir) | no |  | The internet registry. Possible values:<br>- `ripe` - RIPE NCC (Europe, the Middle East, and Central Asia).<br>- `apnic` - APNIC (Asia Pacific).<br>- `arin` - ARIN (North America).<br>- `lacnic` - LACNIC (Latin America and the Caribbean).<br>- `nicbr` - NIC.br (Brazil). |
| `OrganizationHandle` | string | no |  | The organization handle at the internet registry. |
| `Description` | string | no |  | The description of the internet registry association. |
| `State` | [IpamInternetRegistryAssociationState](shapes-6.md#ipaminternetregistryassociationstate) | no |  | The state of the internet registry association. Valid values: `pending-enable` \| `create-in-progress` \| `create-failed` \| `enable-in-progress` \| `enable-complete` \| `enable-failed` \| `disable-in-progress` \| `disable-complete` \| `disable-failed` \| `delete-in-progress` \| `delete-complete` \| `delete-failed`. |
| `StateMessage` | string | no |  | A message describing the current state of the internet registry association, including additional details such as the reason for a failure. |
| `ChildRequestXml` | string | no |  | The XML content for the child request to be submitted to the internet registry to complete the BPKI setup. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags assigned to the internet registry association. |

### IpamPolicy

- Kind: structure
- Information about an IPAM policy.<br>An IPAM policy is a set of rules that define how public IPv4 addresses from IPAM pools are allocated to Amazon Web Services resources. Each rule maps an Amazon Web Services service to IPAM pools that the service will use to get IP addresses. A single policy can have multiple rules and be applied to multiple Amazon Web Services Regions. If the IPAM pool run out of addresses then the services fallback to Amazon-provided IP addresses. A policy can be applied to an individual Amazon Web Services account or an entity within Amazon Web Services Organizations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OwnerId` | string | no |  | The account ID that owns the IPAM policy. |
| `IpamPolicyId` | string | no |  | The ID of the IPAM policy. |
| `IpamPolicyArn` | string | no | length 1..1283 | The Amazon Resource Name (ARN) of the IPAM policy. |
| `IpamPolicyRegion` | string | no |  | The Region of the IPAM policy. |
| `State` | [IpamPolicyState](shapes-6.md#ipampolicystate) | no |  | The state of the IPAM policy. |
| `StateMessage` | string | no |  | A message about the state of the IPAM policy. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags assigned to the IPAM policy. |
| `IpamId` | string | no |  | The ID of the IPAM this policy belongs to. |

### IpamPool

- Kind: structure
- In IPAM, a pool is a collection of contiguous IP addresses CIDRs. Pools enable you to organize your IP addresses according to your routing and security needs. For example, if you have separate routing and security needs for development and production applications, you can create a pool for each.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OwnerId` | string | no |  | The Amazon Web Services account ID of the owner of the IPAM pool. |
| `IpamPoolId` | string | no |  | The ID of the IPAM pool. |
| `SourceIpamPoolId` | string | no |  | The ID of the source IPAM pool. You can use this option to create an IPAM pool within an existing source pool. |
| `IpamPoolArn` | string | no | length 1..1283 | The Amazon Resource Name (ARN) of the IPAM pool. |
| `IpamScopeArn` | string | no | length 1..1283 | The ARN of the scope of the IPAM pool. |
| `IpamScopeType` | [IpamScopeType](shapes-6.md#ipamscopetype) | no |  | In IPAM, a scope is the highest-level container within IPAM. An IPAM contains two default scopes. Each scope represents the IP space for a single network. The private scope is intended for all private IP address space. The public scope is intended for all public IP address space. Scopes enable you to reuse IP addresses across multiple unconnected networks without causing IP address overlap or conflict. |
| `IpamArn` | string | no | length 1..1283 | The ARN of the IPAM. |
| `IpamRegion` | string | no |  | The Amazon Web Services Region of the IPAM pool. |
| `Locale` | string | no |  | The locale of the IPAM pool.<br>The locale for the pool should be one of the following:<br>- An Amazon Web Services Region where you want this IPAM pool to be available for allocations.<br>- The network border group for an Amazon Web Services Local Zone where you want this IPAM pool to be available for allocations ([supported Local Zones](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-byoip.html#byoip-zone-avail)). This option is only available for IPAM IPv4 pools in the public scope.<br>If you choose an Amazon Web Services Region for locale that has not been configured as an operating Region for the IPAM, you'll get an error. |
| `PoolDepth` | integer | no |  | The depth of pools in your IPAM pool. The pool depth quota is 10. For more information, see [Quotas in IPAM](https://docs.aws.amazon.com/vpc/latest/ipam/quotas-ipam.html) in the Amazon VPC IPAM User Guide. |
| `State` | [IpamPoolState](shapes-6.md#ipampoolstate) | no |  | The state of the IPAM pool. |
| `StateMessage` | string | no |  | The state message. |
| `Description` | string | no |  | The description of the IPAM pool. |
| `AutoImport` | boolean | no |  | If selected, IPAM will continuously look for resources within the CIDR range of this pool and automatically import them as allocations into your IPAM. The CIDRs that will be allocated for these resources must not already be allocated to other resources in order for the import to succeed. IPAM will import a CIDR regardless of its compliance with the pool's allocation rules, so a resource might be imported and subsequently marked as noncompliant. If IPAM discovers multiple CIDRs that overlap, IPAM will import the largest CIDR only. If IPAM discovers multiple CIDRs with matching CIDRs, IPAM will randomly import one of them only.<br>A locale must be set on the pool for this feature to work. |
| `PubliclyAdvertisable` | boolean | no |  | Determines if a pool is publicly advertisable. This option is not available for pools with AddressFamily set to `ipv4`. |
| `AddressFamily` | [AddressFamily](shapes-1.md#addressfamily) | no |  | The address family of the pool. |
| `AllocationMinNetmaskLength` | integer | no | range 0..128 | The minimum netmask length required for CIDR allocations in this IPAM pool to be compliant. The minimum netmask length must be less than the maximum netmask length. Possible netmask lengths for IPv4 addresses are 0 - 32. Possible netmask lengths for IPv6 addresses are 0 - 128. |
| `AllocationMaxNetmaskLength` | integer | no | range 0..128 | The maximum netmask length possible for CIDR allocations in this IPAM pool to be compliant. The maximum netmask length must be greater than the minimum netmask length. Possible netmask lengths for IPv4 addresses are 0 - 32. Possible netmask lengths for IPv6 addresses are 0 - 128. |
| `AllocationDefaultNetmaskLength` | integer | no | range 0..128 | The default netmask length for allocations added to this pool. If, for example, the CIDR assigned to this pool is 10.0.0.0/8 and you enter 16 here, new allocations will default to 10.0.0.0/16. |
| `AllocationResourceTags` | list<[IpamResourceTag](shapes-6.md#ipamresourcetag)> | no |  | Tags that are required for resources that use CIDRs from this IPAM pool. Resources that do not have these tags will not be allowed to allocate space from the pool. If the resources have their tags changed after they have allocated space or if the allocation tagging requirements are changed on the pool, the resource may be marked as noncompliant. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value. |
| `AwsService` | [IpamPoolAwsService](shapes-6.md#ipampoolawsservice) | no |  | Limits which service in Amazon Web Services that the pool can be used in. "ec2", for example, allows users to use space for Elastic IP addresses and VPCs. |
| `PublicIpSource` | [IpamPoolPublicIpSource](shapes-6.md#ipampoolpublicipsource) | no |  | The IP address source for pools in the public scope. Only used for provisioning IP address CIDRs to pools in the public scope. Default is `BYOIP`. For more information, see [Create IPv6 pools](https://docs.aws.amazon.com/vpc/latest/ipam/intro-create-ipv6-pools.html) in the Amazon VPC IPAM User Guide. By default, you can add only one Amazon-provided IPv6 CIDR block to a top-level IPv6 pool. For information on increasing the default limit, see [Quotas for your IPAM](https://docs.aws.amazon.com/vpc/latest/ipam/quotas-ipam.html) in the Amazon VPC IPAM User Guide. |
| `SourceResource` | [IpamPoolSourceResource](shapes-6.md#ipampoolsourceresource) | no |  | The resource used to provision CIDRs to a resource planning pool. |

### IpamPoolAllocation

- Kind: structure
- In IPAM, an allocation is a CIDR assignment from an IPAM pool to another IPAM pool or to a resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Cidr` | string | no |  | The CIDR for the allocation. A CIDR is a representation of an IP address and its associated network mask (or netmask) and refers to a range of IP addresses. An IPv4 CIDR example is `10.24.34.0/23`. An IPv6 CIDR example is `2001:DB8::/32`. |
| `IpamPoolAllocationId` | string | no |  | The ID of an allocation. |
| `Description` | string | no |  | A description of the pool allocation. |
| `ResourceId` | string | no |  | The ID of the resource. |
| `ResourceType` | [IpamPoolAllocationResourceType](shapes-6.md#ipampoolallocationresourcetype) | no |  | The type of the resource. |
| `ResourceRegion` | string | no |  | The Amazon Web Services Region of the resource. |
| `ResourceOwner` | string | no |  | The owner of the resource. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags for the IPAM pool allocation. |

### IpamPrefixListResolver

- Kind: structure
- Describes an IPAM prefix list resolver.<br>An IPAM prefix list resolver is a component that manages the synchronization between IPAM's CIDR selection rules and customer-managed prefix lists. It automates connectivity configurations by selecting CIDRs from IPAM's database based on your business logic and synchronizing them with prefix lists used in resources such as VPC route tables and security groups.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OwnerId` | string | no |  | The ID of the Amazon Web Services account that owns the IPAM prefix list resolver. |
| `IpamPrefixListResolverId` | string | no |  | The ID of the IPAM prefix list resolver. |
| `IpamPrefixListResolverArn` | string | no | length 1..1283 | The Amazon Resource Name (ARN) of the IPAM prefix list resolver. |
| `IpamArn` | string | no | length 1..1283 | The Amazon Resource Name (ARN) of the IPAM associated with this resolver. |
| `IpamRegion` | string | no |  | The Amazon Web Services Region where the associated IPAM is located. |
| `Description` | string | no |  | The description of the IPAM prefix list resolver. |
| `AddressFamily` | [AddressFamily](shapes-1.md#addressfamily) | no |  | The address family (IPv4 or IPv6) for the IPAM prefix list resolver. |
| `State` | [IpamPrefixListResolverState](shapes-6.md#ipamprefixlistresolverstate) | no |  | The current state of the IPAM prefix list resolver. Valid values include `create-in-progress`, `create-complete`, `create-failed`, `modify-in-progress`, `modify-complete`, `modify-failed`, `delete-in-progress`, `delete-complete`, and `delete-failed`. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags assigned to the IPAM prefix list resolver. |
| `LastVersionCreationStatus` | [IpamPrefixListResolverVersionCreationStatus](shapes-6.md#ipamprefixlistresolverversioncreationstatus) | no |  | The status for the last time a version was created.<br>Each version is a snapshot of what CIDRs matched your rules at that moment in time. The version number increments every time the CIDR list changes due to infrastructure changes. |
| `LastVersionCreationStatusMessage` | string | no |  | The status message for the last time a version was created.<br>Each version is a snapshot of what CIDRs matched your rules at that moment in time. The version number increments every time the CIDR list changes due to infrastructure changes. |

### IpamPrefixListResolverTarget

- Kind: structure
- Describes an IPAM prefix list resolver target.<br>An IPAM prefix list resolver target is an association between a specific customer-managed prefix list and an IPAM prefix list resolver. The target enables the resolver to synchronize CIDRs selected by its rules into the specified prefix list, which can then be referenced in Amazon Web Services resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IpamPrefixListResolverTargetId` | string | no |  | The ID of the IPAM prefix list resolver target. |
| `IpamPrefixListResolverTargetArn` | string | no | length 1..1283 | The Amazon Resource Name (ARN) of the IPAM prefix list resolver target. |
| `IpamPrefixListResolverId` | string | no |  | The ID of the IPAM prefix list resolver associated with this target. |
| `OwnerId` | string | no |  | The ID of the Amazon Web Services account that owns the IPAM prefix list resolver target. |
| `PrefixListId` | string | no |  | The ID of the managed prefix list associated with this target. |
| `PrefixListRegion` | string | no |  | The Amazon Web Services Region where the prefix list associated with this target is located. |
| `DesiredVersion` | long | no |  | The desired version of the prefix list that this target should synchronize with. |
| `LastSyncedVersion` | long | no |  | The version of the prefix list that was last successfully synchronized by this target. |
| `TrackLatestVersion` | boolean | no |  | Indicates whether this target automatically tracks the latest version of the prefix list. |
| `StateMessage` | string | no |  | A message describing the current state of the IPAM prefix list resolver target, including any error information. |
| `State` | [IpamPrefixListResolverTargetState](shapes-6.md#ipamprefixlistresolvertargetstate) | no |  | The current state of the IPAM prefix list resolver target. Valid values include `create-in-progress`, `create-complete`, `create-failed`, `modify-in-progress`, `modify-complete`, `modify-failed`, `delete-in-progress`, `delete-complete`, and `delete-failed`. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags assigned to the IPAM prefix list resolver target. |

### IpamResourceDiscovery

- Kind: structure
- A resource discovery is an IPAM component that enables IPAM to manage and monitor resources that belong to the owning account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OwnerId` | string | no |  | The ID of the owner. |
| `IpamResourceDiscoveryId` | string | no |  | The resource discovery ID. |
| `IpamResourceDiscoveryArn` | string | no |  | The resource discovery Amazon Resource Name (ARN). |
| `IpamResourceDiscoveryRegion` | string | no |  | The resource discovery Region. |
| `Description` | string | no |  | The resource discovery description. |
| `OperatingRegions` | list<[IpamOperatingRegion](shapes-6.md#ipamoperatingregion)> | no |  | The operating Regions for the resource discovery. Operating Regions are Amazon Web Services Regions where the IPAM is allowed to manage IP address CIDRs. IPAM only discovers and monitors resources in the Amazon Web Services Regions you select as operating Regions. |
| `IsDefault` | boolean | no |  | Defines if the resource discovery is the default. The default resource discovery is the resource discovery automatically created when you create an IPAM. |
| `State` | [IpamResourceDiscoveryState](shapes-6.md#ipamresourcediscoverystate) | no |  | The lifecycle state of the resource discovery.<br>- `create-in-progress` - Resource discovery is being created.<br>- `create-complete` - Resource discovery creation is complete.<br>- `create-failed` - Resource discovery creation has failed.<br>- `modify-in-progress` - Resource discovery is being modified.<br>- `modify-complete` - Resource discovery modification is complete.<br>- `modify-failed` - Resource discovery modification has failed.<br>- `delete-in-progress` - Resource discovery is being deleted.<br>- `delete-complete` - Resource discovery deletion is complete.<br>- `delete-failed` - Resource discovery deletion has failed.<br>- `isolate-in-progress` - Amazon Web Services account that created the resource discovery has been removed and the resource discovery is being isolated.<br>- `isolate-complete` - Resource discovery isolation is complete.<br>- `restore-in-progress` - Amazon Web Services account that created the resource discovery and was isolated has been restored. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | A tag is a label that you assign to an Amazon Web Services resource. Each tag consists of a key and an optional value. You can use tags to search and filter your resources or track your Amazon Web Services costs. |
| `OrganizationalUnitExclusions` | list<[IpamOrganizationalUnitExclusion](shapes-6.md#ipamorganizationalunitexclusion)> | no |  | If your IPAM is integrated with Amazon Web Services Organizations and you add an organizational unit (OU) exclusion, IPAM will not manage the IP addresses in accounts in that OU exclusion. |

### IpamResourceDiscoveryAssociation

- Kind: structure
- An IPAM resource discovery association. An associated resource discovery is a resource discovery that has been associated with an IPAM. IPAM aggregates the resource CIDRs discovered by the associated resource discovery.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OwnerId` | string | no |  | The Amazon Web Services account ID of the resource discovery owner. |
| `IpamResourceDiscoveryAssociationId` | string | no |  | The resource discovery association ID. |
| `IpamResourceDiscoveryAssociationArn` | string | no |  | The resource discovery association Amazon Resource Name (ARN). |
| `IpamResourceDiscoveryId` | string | no |  | The resource discovery ID. |
| `IpamId` | string | no |  | The IPAM ID. |
| `IpamArn` | string | no | length 1..1283 | The IPAM ARN. |
| `IpamRegion` | string | no |  | The IPAM home Region. |
| `IsDefault` | boolean | no |  | Defines if the resource discovery is the default. When you create an IPAM, a default resource discovery is created for your IPAM and it's associated with your IPAM. |
| `ResourceDiscoveryStatus` | [IpamAssociatedResourceDiscoveryStatus](shapes-6.md#ipamassociatedresourcediscoverystatus) | no |  | The resource discovery status.<br>- `active` - Connection or permissions required to read the results of the resource discovery are intact.<br>- `not-found` - Connection or permissions required to read the results of the resource discovery are broken. This may happen if the owner of the resource discovery stopped sharing it or deleted the resource discovery. Verify the resource discovery still exists and the Amazon Web Services RAM resource share is still intact. |
| `State` | [IpamResourceDiscoveryAssociationState](shapes-6.md#ipamresourcediscoveryassociationstate) | no |  | The lifecycle state of the association when you associate or disassociate a resource discovery.<br>- `associate-in-progress` - Resource discovery is being associated.<br>- `associate-complete` - Resource discovery association is complete.<br>- `associate-failed` - Resource discovery association has failed.<br>- `disassociate-in-progress` - Resource discovery is being disassociated.<br>- `disassociate-complete` - Resource discovery disassociation is complete.<br>- `disassociate-failed` - Resource discovery disassociation has failed.<br>- `isolate-in-progress` - Amazon Web Services account that created the resource discovery association has been removed and the resource discovery association is being isolated.<br>- `isolate-complete` - Resource discovery isolation is complete.<br>- `restore-in-progress` - Resource discovery is being restored. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | A tag is a label that you assign to an Amazon Web Services resource. Each tag consists of a key and an optional value. You can use tags to search and filter your resources or track your Amazon Web Services costs. |

### IpamScope

- Kind: structure
- In IPAM, a scope is the highest-level container within IPAM. An IPAM contains two default scopes. Each scope represents the IP space for a single network. The private scope is intended for all private IP address space. The public scope is intended for all public IP address space. Scopes enable you to reuse IP addresses across multiple unconnected networks without causing IP address overlap or conflict.<br>For more information, see [How IPAM works](https://docs.aws.amazon.com/vpc/latest/ipam/how-it-works-ipam.html) in the Amazon VPC IPAM User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OwnerId` | string | no |  | The Amazon Web Services account ID of the owner of the scope. |
| `IpamScopeId` | string | no |  | The ID of the scope. |
| `IpamScopeArn` | string | no | length 1..1283 | The Amazon Resource Name (ARN) of the scope. |
| `IpamArn` | string | no | length 1..1283 | The ARN of the IPAM. |
| `IpamRegion` | string | no |  | The Amazon Web Services Region of the IPAM scope. |
| `IpamScopeType` | [IpamScopeType](shapes-6.md#ipamscopetype) | no |  | The type of the scope. |
| `IsDefault` | boolean | no |  | Defines if the scope is the default scope or not. |
| `Description` | string | no |  | The description of the scope. |
| `PoolCount` | integer | no |  | The number of pools in the scope. |
| `State` | [IpamScopeState](shapes-6.md#ipamscopestate) | no |  | The state of the IPAM scope. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value. |
| `ExternalAuthorityConfiguration` | [IpamScopeExternalAuthorityConfiguration](shapes-6.md#ipamscopeexternalauthorityconfiguration) | no |  | The external authority configuration for this IPAM scope, if configured.<br>The configuration that links an Amazon VPC IPAM scope to an external authority system. It specifies the type of external system and the external resource identifier that identifies your account or instance in that system.<br>In IPAM, an external authority is a third-party IP address management system that provides CIDR blocks when you provision address space for top-level IPAM pools. This allows you to use your existing IP management system to control which address ranges are allocated to Amazon Web Services while using Amazon VPC IPAM to manage subnets within those ranges. |

### Ipv6Pool

- Kind: structure
- Describes an IPv6 address pool.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PoolId` | string | no |  | The ID of the address pool. |
| `Description` | string | no |  | The description for the address pool. |
| `PoolCidrBlocks` | list<[PoolCidrBlock](shapes-8.md#poolcidrblock)> | no |  | The CIDR blocks for the address pool. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | Any tags for the address pool. |

### KeyPairInfo

- Kind: structure
- Describes a key pair.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyPairId` | string | no |  | The ID of the key pair. |
| `KeyType` | [KeyType](shapes-6.md#keytype) | no |  | The type of key pair. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | Any tags applied to the key pair. |
| `PublicKey` | string | no |  | The public key material. |
| `CreateTime` | timestamp | no |  | If you used Amazon EC2 to create the key pair, this is the date and time when the key was created, in [ISO 8601 date-time format](https://www.iso.org/iso-8601-date-and-time-format.html), in the UTC time zone.<br>If you imported an existing key pair to Amazon EC2, this is the date and time the key was imported, in [ISO 8601 date-time format](https://www.iso.org/iso-8601-date-and-time-format.html), in the UTC time zone. |
| `KeyName` | string | no |  | The name of the key pair. |
| `KeyFingerprint` | string | no |  | If you used CreateKeyPair to create the key pair:<br>- For RSA key pairs, the key fingerprint is the SHA-1 digest of the DER encoded private key.<br>- For ED25519 key pairs, the key fingerprint is the base64-encoded SHA-256 digest, which is the default for OpenSSH, starting with [OpenSSH 6.8](http://www.openssh.com/txt/release-6.8).<br>If you used ImportKeyPair to provide Amazon Web Services the public key:<br>- For RSA key pairs, the key fingerprint is the MD5 public key fingerprint as specified in section 4 of RFC4716.<br>- For ED25519 key pairs, the key fingerprint is the base64-encoded SHA-256 digest, which is the default for OpenSSH, starting with [OpenSSH 6.8](http://www.openssh.com/txt/release-6.8). |

### LaunchTemplate

- Kind: structure
- Describes a launch template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LaunchTemplateId` | string | no |  | The ID of the launch template. |
| `LaunchTemplateName` | string | no | length 3..128; pattern `^[a-zA-Z0-9\(\)\.\-/_]+$` | The name of the launch template. |
| `CreateTime` | timestamp | no |  | The time launch template was created. |
| `CreatedBy` | string | no |  | The principal that created the launch template. |
| `DefaultVersionNumber` | long | no |  | The version number of the default version of the launch template. |
| `LatestVersionNumber` | long | no |  | The version number of the latest version of the launch template. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags for the launch template. |
| `Operator` | [OperatorResponse](shapes-8.md#operatorresponse) | no |  | The entity that manages the launch template. |

### LaunchTemplateTagSpecification

- Kind: structure
- The tags specification for the launch template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceType` | [ResourceType](shapes-9.md#resourcetype) | no |  | The type of resource to tag. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags for the resource. |

### LaunchTemplateTagSpecificationRequest

- Kind: structure
- The tags specification for the resources that are created during instance launch.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceType` | [ResourceType](shapes-9.md#resourcetype) | no |  | The type of resource to tag.<br>Valid Values lists all resource types for Amazon EC2 that can be tagged. When you create a launch template, you can specify tags for the following resource types only: `instance` \| `volume` \| `network-interface` \| `spot-instances-request`. If the instance does not include the resource type that you specify, the instance launch fails. For example, not all instance types include a volume.<br>To tag a resource after it has been created, see [CreateTags](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateTags.html). |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags to apply to the resource. |

### LocalGateway

- Kind: structure
- Describes a local gateway.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LocalGatewayId` | string | no |  | The ID of the local gateway. |
| `OutpostArn` | string | no |  | The Amazon Resource Name (ARN) of the Outpost. |
| `OwnerId` | string | no |  | The ID of the Amazon Web Services account that owns the local gateway. |
| `State` | string | no |  | The state of the local gateway. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags assigned to the local gateway. |

### LocalGatewayRouteTable

- Kind: structure
- Describes a local gateway route table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LocalGatewayRouteTableId` | string | no |  | The ID of the local gateway route table. |
| `LocalGatewayRouteTableArn` | string | no | length 1..1283 | The Amazon Resource Name (ARN) of the local gateway route table. |
| `LocalGatewayId` | string | no |  | The ID of the local gateway. |
| `OutpostArn` | string | no |  | The Amazon Resource Name (ARN) of the Outpost. |
| `OwnerId` | string | no |  | The ID of the Amazon Web Services account that owns the local gateway route table. |
| `State` | string | no |  | The state of the local gateway route table. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags assigned to the local gateway route table. |
| `Mode` | [LocalGatewayRouteTableMode](shapes-7.md#localgatewayroutetablemode) | no |  | The mode of the local gateway route table. |
| `StateReason` | [StateReason](shapes-10.md#statereason) | no |  | Information about the state change. |

### LocalGatewayRouteTableVirtualInterfaceGroupAssociation

- Kind: structure
- Describes an association between a local gateway route table and a virtual interface group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LocalGatewayRouteTableVirtualInterfaceGroupAssociationId` | string | no |  | The ID of the association. |
| `LocalGatewayVirtualInterfaceGroupId` | string | no |  | The ID of the virtual interface group. |
| `LocalGatewayId` | string | no |  | The ID of the local gateway. |
| `LocalGatewayRouteTableId` | string | no |  | The ID of the local gateway route table. |
| `LocalGatewayRouteTableArn` | string | no | length 1..1283 | The Amazon Resource Name (ARN) of the local gateway route table for the virtual interface group. |
| `OwnerId` | string | no |  | The ID of the Amazon Web Services account that owns the local gateway virtual interface group association. |
| `State` | string | no |  | The state of the association. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags assigned to the association. |

### LocalGatewayRouteTableVpcAssociation

- Kind: structure
- Describes an association between a local gateway route table and a VPC.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LocalGatewayRouteTableVpcAssociationId` | string | no |  | The ID of the association. |
| `LocalGatewayRouteTableId` | string | no |  | The ID of the local gateway route table. |
| `LocalGatewayRouteTableArn` | string | no | length 1..1283 | The Amazon Resource Name (ARN) of the local gateway route table for the association. |
| `LocalGatewayId` | string | no |  | The ID of the local gateway. |
| `VpcId` | string | no |  | The ID of the VPC. |
| `OwnerId` | string | no |  | The ID of the Amazon Web Services account that owns the local gateway route table for the association. |
| `State` | string | no |  | The state of the association. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags assigned to the association. |

### LocalGatewayVirtualInterface

- Kind: structure
- Describes a local gateway virtual interface.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LocalGatewayVirtualInterfaceId` | string | no |  | The ID of the virtual interface. |
| `LocalGatewayId` | string | no |  | The ID of the local gateway. |
| `LocalGatewayVirtualInterfaceGroupId` | string | no |  | The ID of the local gateway virtual interface group. |
| `LocalGatewayVirtualInterfaceArn` | string | no | length 1..1283 | The Amazon Resource Number (ARN) of the local gateway virtual interface. |
| `OutpostLagId` | string | no |  | The Outpost LAG ID. |
| `Vlan` | integer | no |  | The ID of the VLAN. |
| `LocalAddress` | string | no |  | The local address. |
| `PeerAddress` | string | no |  | The peer address. |
| `LocalBgpAsn` | integer | no |  | The Border Gateway Protocol (BGP) Autonomous System Number (ASN) of the local gateway. |
| `PeerBgpAsn` | integer | no |  | The peer BGP ASN. |
| `PeerBgpAsnExtended` | long | no |  | The extended 32-bit ASN of the BGP peer for use with larger ASN values. |
| `OwnerId` | string | no |  | The ID of the Amazon Web Services account that owns the local gateway virtual interface. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags assigned to the virtual interface. |
| `ConfigurationState` | [LocalGatewayVirtualInterfaceConfigurationState](shapes-7.md#localgatewayvirtualinterfaceconfigurationstate) | no |  | The current state of the local gateway virtual interface. |

### LocalGatewayVirtualInterfaceGroup

- Kind: structure
- Describes a local gateway virtual interface group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LocalGatewayVirtualInterfaceGroupId` | string | no |  | The ID of the virtual interface group. |
| `LocalGatewayVirtualInterfaceIds` | list<string> | no |  | The IDs of the virtual interfaces. |
| `LocalGatewayId` | string | no |  | The ID of the local gateway. |
| `OwnerId` | string | no |  | The ID of the Amazon Web Services account that owns the local gateway virtual interface group. |
| `LocalBgpAsn` | integer | no |  | The Autonomous System Number(ASN) for the local Border Gateway Protocol (BGP). |
| `LocalBgpAsnExtended` | long | no |  | The extended 32-bit ASN for the local BGP configuration. |
| `LocalGatewayVirtualInterfaceGroupArn` | string | no | length 1..1283 | The Amazon Resource Number (ARN) of the local gateway virtual interface group. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags assigned to the virtual interface group. |
| `ConfigurationState` | [LocalGatewayVirtualInterfaceGroupConfigurationState](shapes-7.md#localgatewayvirtualinterfacegroupconfigurationstate) | no |  | The current state of the local gateway virtual interface group. |

### MacModificationTask

- Kind: structure
- Information about a System Integrity Protection (SIP) modification task or volume ownership delegation task for an Amazon EC2 Mac instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceId` | string | no |  | The ID of the Amazon EC2 Mac instance. |
| `MacModificationTaskId` | string | no |  | The ID of task. |
| `MacSystemIntegrityProtectionConfig` | [MacSystemIntegrityProtectionConfiguration](shapes-7.md#macsystemintegrityprotectionconfiguration) | no |  | [SIP modification tasks only] Information about the SIP configuration. |
| `StartTime` | timestamp | no |  | The date and time the task was created, in the UTC timezone (`YYYY-MM-DDThh:mm:ss.sssZ`). |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags assigned to the task. |
| `TaskState` | [MacModificationTaskState](shapes-7.md#macmodificationtaskstate) | no |  | The state of the task. |
| `TaskType` | [MacModificationTaskType](shapes-7.md#macmodificationtasktype) | no |  | The type of task. |

### ManagedPrefixList

- Kind: structure
- Describes a managed prefix list.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PrefixListId` | string | no |  | The ID of the prefix list. |
| `AddressFamily` | string | no |  | The IP address version. |
| `State` | [PrefixListState](shapes-8.md#prefixliststate) | no |  | The current state of the prefix list. |
| `StateMessage` | string | no |  | The state message. |
| `PrefixListArn` | string | no | length 1..1283 | The Amazon Resource Name (ARN) for the prefix list. |
| `PrefixListName` | string | no |  | The name of the prefix list. |
| `MaxEntries` | integer | no |  | The maximum number of entries for the prefix list. |
| `Version` | long | no |  | The version of the prefix list. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags for the prefix list. |
| `OwnerId` | string | no |  | The ID of the owner of the prefix list. |
| `IpamPrefixListResolverTargetId` | string | no |  | The ID of the IPAM prefix list resolver target associated with this managed prefix list. When set, this prefix list becomes an IPAM managed prefix list.<br>An IPAM-managed prefix list is a customer-managed prefix list that has been associated with an IPAM prefix list resolver target. When a prefix list becomes IPAM managed, its CIDRs are automatically synchronized based on the IPAM prefix list resolver's CIDR selection rules, and direct CIDR modifications are restricted. |
| `IpamPrefixListResolverSyncEnabled` | boolean | no |  | Indicates whether synchronization with an IPAM prefix list resolver is enabled for this managed prefix list. When enabled, the prefix list CIDRs are automatically updated based on the resolver's CIDR selection rules. |

### MetricCategory

- Kind: structure
- Describes a metric category. A metric category is a set of additional metrics that you can associate with an instance that has detailed monitoring enabled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetricCategoryId` | string | no |  | The ID of the metric category. |
| `Metrics` | list<string> | no |  | The names of the metrics in the metric category. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | Any tags assigned to the metric category. |

### NatGateway

- Kind: structure
- Describes a NAT gateway.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreateTime` | timestamp | no |  | The date and time the NAT gateway was created. |
| `DeleteTime` | timestamp | no |  | The date and time the NAT gateway was deleted, if applicable. |
| `FailureCode` | string | no |  | If the NAT gateway could not be created, specifies the error code for the failure. (`InsufficientFreeAddressesInSubnet` \| `Gateway.NotAttached` \| `InvalidAllocationID.NotFound` \| `Resource.AlreadyAssociated` \| `InternalError` \| `InvalidSubnetID.NotFound`) |
| `FailureMessage` | string | no |  | If the NAT gateway could not be created, specifies the error message for the failure, that corresponds to the error code.<br>- For InsufficientFreeAddressesInSubnet: "Subnet has insufficient free addresses to create this NAT gateway"<br>- For Gateway.NotAttached: "Network vpc-xxxxxxxx has no Internet gateway attached"<br>- For InvalidAllocationID.NotFound: "Elastic IP address eipalloc-xxxxxxxx could not be associated with this NAT gateway"<br>- For Resource.AlreadyAssociated: "Elastic IP address eipalloc-xxxxxxxx is already associated"<br>- For InternalError: "Network interface eni-xxxxxxxx, created and used internally by this NAT gateway is in an invalid state. Please try again."<br>- For InvalidSubnetID.NotFound: "The specified subnet subnet-xxxxxxxx does not exist or could not be found." |
| `NatGatewayAddresses` | list<[NatGatewayAddress](shapes-7.md#natgatewayaddress)> | no |  | Information about the IP addresses and network interface associated with the NAT gateway. |
| `NatGatewayId` | string | no |  | The ID of the NAT gateway. |
| `ProvisionedBandwidth` | [ProvisionedBandwidth](shapes-8.md#provisionedbandwidth) | no |  | Reserved. If you need to sustain traffic greater than the [documented limits](https://docs.aws.amazon.com/vpc/latest/userguide/amazon-vpc-limits.html#vpc-limits-gateways), contact Amazon Web Services Support. |
| `State` | [NatGatewayState](shapes-7.md#natgatewaystate) | no |  | The state of the NAT gateway.<br>- `pending`: The NAT gateway is being created and is not ready to process traffic.<br>- `failed`: The NAT gateway could not be created. Check the `failureCode` and `failureMessage` fields for the reason.<br>- `available`: The NAT gateway is able to process traffic. This status remains until you delete the NAT gateway, and does not indicate the health of the NAT gateway.<br>- `deleting`: The NAT gateway is in the process of being terminated and may still be processing traffic.<br>- `deleted`: The NAT gateway has been terminated and is no longer processing traffic. |
| `SubnetId` | string | no |  | The ID of the subnet in which the NAT gateway is located. |
| `VpcId` | string | no |  | The ID of the VPC in which the NAT gateway is located. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags for the NAT gateway. |
| `ConnectivityType` | [ConnectivityType](shapes-2.md#connectivitytype) | no |  | Indicates whether the NAT gateway supports public or private connectivity. |
| `AvailabilityMode` | [AvailabilityMode](shapes-1.md#availabilitymode) | no |  | Indicates whether this is a zonal (single-AZ) or regional (multi-AZ) NAT gateway.<br>A zonal NAT gateway is a NAT Gateway that provides redundancy and scalability within a single availability zone. A regional NAT gateway is a single NAT Gateway that works across multiple availability zones (AZs) in your VPC, providing redundancy, scalability and availability across all the AZs in a Region.<br>For more information, see [Regional NAT gateways for automatic multi-AZ expansion](https://docs.aws.amazon.com/vpc/latest/userguide/nat-gateways-regional.html) in the Amazon VPC User Guide. |
| `AutoScalingIps` | [AutoScalingIpsState](shapes-1.md#autoscalingipsstate) | no |  | For regional NAT gateways only: Indicates whether Amazon Web Services automatically allocates additional Elastic IP addresses (EIPs) in an AZ when the NAT gateway needs more ports due to increased concurrent connections to a single destination from that AZ.<br>For more information, see [Regional NAT gateways for automatic multi-AZ expansion](https://docs.aws.amazon.com/vpc/latest/userguide/nat-gateways-regional.html) in the Amazon VPC User Guide. |
| `AutoProvisionZones` | [AutoProvisionZonesState](shapes-1.md#autoprovisionzonesstate) | no |  | For regional NAT gateways only: Indicates whether Amazon Web Services automatically manages AZ coverage. When enabled, the NAT gateway associates EIPs in all AZs where your VPC has subnets to handle outbound NAT traffic, expands to new AZs when you create subnets there, and retracts from AZs where you've removed all subnets. When disabled, you must manually manage which AZs the NAT gateway supports and their corresponding EIPs.<br>A regional NAT gateway is a single NAT Gateway that works across multiple availability zones (AZs) in your VPC, providing redundancy, scalability and availability across all the AZs in a Region.<br>For more information, see [Regional NAT gateways for automatic multi-AZ expansion](https://docs.aws.amazon.com/vpc/latest/userguide/nat-gateways-regional.html) in the Amazon VPC User Guide. |
| `AttachedAppliances` | list<[NatGatewayAttachedAppliance](shapes-7.md#natgatewayattachedappliance)> | no |  | The proxy appliances attached to the NAT Gateway for filtering and inspecting traffic to prevent data exfiltration. |
| `RouteTableId` | string | no |  | For regional NAT gateways only, this is the ID of the NAT gateway. |

### NetworkAcl

- Kind: structure
- Describes a network ACL.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Associations` | list<[NetworkAclAssociation](shapes-7.md#networkaclassociation)> | no |  | Any associations between the network ACL and your subnets |
| `Entries` | list<[NetworkAclEntry](shapes-9.md#networkaclentry)> | no |  | The entries (rules) in the network ACL. |
| `IsDefault` | boolean | no |  | Indicates whether this is the default network ACL for the VPC. |
| `NetworkAclId` | string | no |  | The ID of the network ACL. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | Any tags assigned to the network ACL. |
| `VpcId` | string | no |  | The ID of the VPC for the network ACL. |
| `OwnerId` | string | no |  | The ID of the Amazon Web Services account that owns the network ACL. |

### NetworkInsightsAccessScope

- Kind: structure
- Describes a Network Access Scope.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NetworkInsightsAccessScopeId` | string | no |  | The ID of the Network Access Scope. |
| `NetworkInsightsAccessScopeArn` | string | no | length 1..1283 | The Amazon Resource Name (ARN) of the Network Access Scope. |
| `CreatedDate` | timestamp | no |  | The creation date. |
| `UpdatedDate` | timestamp | no |  | The last updated date. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags. |

### NetworkInsightsAccessScopeAnalysis

- Kind: structure
- Describes a Network Access Scope analysis.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NetworkInsightsAccessScopeAnalysisId` | string | no |  | The ID of the Network Access Scope analysis. |
| `NetworkInsightsAccessScopeAnalysisArn` | string | no | length 1..1283 | The Amazon Resource Name (ARN) of the Network Access Scope analysis. |
| `NetworkInsightsAccessScopeId` | string | no |  | The ID of the Network Access Scope. |
| `Status` | [AnalysisStatus](shapes-1.md#analysisstatus) | no |  | The status. |
| `StatusMessage` | string | no |  | The status message. |
| `WarningMessage` | string | no |  | The warning message. |
| `StartDate` | timestamp | no |  | The analysis start date. |
| `EndDate` | timestamp | no |  | The analysis end date. |
| `FindingsFound` | [FindingsFound](shapes-3.md#findingsfound) | no |  | Indicates whether there are findings. |
| `AnalyzedEniCount` | integer | no |  | The number of network interfaces analyzed. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags. |

### NetworkInsightsPath

- Kind: structure
- Describes a path.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NetworkInsightsPathId` | string | no |  | The ID of the path. |
| `NetworkInsightsPathArn` | string | no | length 1..1283 | The Amazon Resource Name (ARN) of the path. |
| `CreatedDate` | timestamp | no |  | The time stamp when the path was created. |
| `Source` | string | no |  | The ID of the source. |
| `Destination` | string | no |  | The ID of the destination. |
| `SourceArn` | string | no | length 1..1283 | The Amazon Resource Name (ARN) of the source. |
| `DestinationArn` | string | no | length 1..1283 | The Amazon Resource Name (ARN) of the destination. |
| `SourceIp` | string | no | length 0..15; pattern `^([0-9]{1,3}.){3}[0-9]{1,3}$` | The IP address of the source. |
| `DestinationIp` | string | no | length 0..15; pattern `^([0-9]{1,3}.){3}[0-9]{1,3}$` | The IP address of the destination. |
| `Protocol` | [Protocol](shapes-8.md#protocol) | no |  | The protocol. |
| `DestinationPort` | integer | no |  | The destination port. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags associated with the path. |
| `FilterAtSource` | [PathFilter](shapes-8.md#pathfilter) | no |  | Scopes the analysis to network paths that match specific filters at the source. |
| `FilterAtDestination` | [PathFilter](shapes-8.md#pathfilter) | no |  | Scopes the analysis to network paths that match specific filters at the destination. |

### NetworkInterface

- Kind: structure
- Describes a network interface.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Association` | [NetworkInterfaceAssociation](shapes-7.md#networkinterfaceassociation) | no |  | The association information for an Elastic IP address (IPv4) associated with the network interface. |
| `Attachment` | [NetworkInterfaceAttachment](shapes-7.md#networkinterfaceattachment) | no |  | The network interface attachment. |
| `AvailabilityZone` | string | no |  | The Availability Zone. |
| `ConnectionTrackingConfiguration` | [ConnectionTrackingConfiguration](shapes-2.md#connectiontrackingconfiguration) | no |  | A security group connection tracking configuration that enables you to set the timeout for connection tracking on an Elastic network interface. For more information, see [Connection tracking timeouts](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/security-group-connection-tracking.html#connection-tracking-timeouts) in the Amazon EC2 User Guide. |
| `Description` | string | no |  | A description. |
| `Groups` | list<[GroupIdentifier](shapes-3.md#groupidentifier)> | no |  | Any security groups for the network interface. |
| `InterfaceType` | [NetworkInterfaceType](shapes-8.md#networkinterfacetype) | no |  | The type of network interface. |
| `Ipv6Addresses` | list<[NetworkInterfaceIpv6Address](shapes-7.md#networkinterfaceipv6address)> | no |  | The IPv6 addresses associated with the network interface. |
| `MacAddress` | string | no |  | The MAC address. |
| `NetworkInterfaceId` | string | no |  | The ID of the network interface. |
| `OutpostArn` | string | no |  | The Amazon Resource Name (ARN) of the Outpost. |
| `OwnerId` | string | no |  | The Amazon Web Services account ID of the owner of the network interface. |
| `PrivateDnsName` | string | no |  | The private hostname. For more information, see [EC2 instance hostnames, DNS names, and domains](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-naming.html) in the Amazon EC2 User Guide. |
| `PublicDnsName` | string | no |  | A public hostname. For more information, see [EC2 instance hostnames, DNS names, and domains](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-naming.html) in the Amazon EC2 User Guide. |
| `PublicIpDnsNameOptions` | [PublicIpDnsNameOptions](shapes-8.md#publicipdnsnameoptions) | no |  | Public hostname type options. For more information, see [EC2 instance hostnames, DNS names, and domains](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-naming.html) in the Amazon EC2 User Guide. |
| `PrivateIpAddress` | string | no |  | The IPv4 address of the network interface within the subnet. |
| `PrivateIpAddresses` | list<[NetworkInterfacePrivateIpAddress](shapes-7.md#networkinterfaceprivateipaddress)> | no |  | The private IPv4 addresses associated with the network interface. |
| `Ipv4Prefixes` | list<[Ipv4PrefixSpecification](shapes-6.md#ipv4prefixspecification)> | no |  | The IPv4 prefixes that are assigned to the network interface. |
| `Ipv6Prefixes` | list<[Ipv6PrefixSpecification](shapes-6.md#ipv6prefixspecification)> | no |  | The IPv6 prefixes that are assigned to the network interface. |
| `RequesterId` | string | no |  | The alias or Amazon Web Services account ID of the principal or service that created the network interface. |
| `RequesterManaged` | boolean | no |  | Indicates whether the network interface is being managed by Amazon Web Services. |
| `SourceDestCheck` | boolean | no |  | Indicates whether source/destination checking is enabled. |
| `Status` | [NetworkInterfaceStatus](shapes-7.md#networkinterfacestatus) | no |  | The status of the network interface. |
| `SubnetId` | string | no |  | The ID of the subnet. |
| `TagSet` | list<[Tag](shapes-10.md#tag)> | no |  | Any tags assigned to the network interface. |
| `VpcId` | string | no |  | The ID of the VPC. |
| `DenyAllIgwTraffic` | boolean | no |  | Indicates whether a network interface with an IPv6 address is unreachable from the public internet. If the value is `true`, inbound traffic from the internet is dropped and you cannot assign an elastic IP address to the network interface. The network interface is reachable from peered VPCs and resources connected through a transit gateway, including on-premises networks. |
| `Ipv6Native` | boolean | no |  | Indicates whether this is an IPv6 only network interface. |
| `Ipv6Address` | string | no |  | The IPv6 globally unique address associated with the network interface. |
| `Operator` | [OperatorResponse](shapes-8.md#operatorresponse) | no |  | The service provider that manages the network interface. |
| `AssociatedSubnets` | list<string> | no |  | The subnets associated with this network interface. |
| `AvailabilityZoneId` | string | no |  | The ID of the Availability Zone. |

### OutpostLag

- Kind: structure
- Describes an Outpost link aggregation group (LAG).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OutpostArn` | string | no |  | The Amazon Resource Number (ARN) of the Outpost LAG. |
| `OwnerId` | string | no |  | The ID of the Outpost LAG owner. |
| `State` | string | no |  | The current state of the Outpost LAG. |
| `OutpostLagId` | string | no |  | The ID of the Outpost LAG. |
| `LocalGatewayVirtualInterfaceIds` | list<string> | no |  | The IDs of the local gateway virtual interfaces associated with the Outpost LAG. |
| `ServiceLinkVirtualInterfaceIds` | list<string> | no |  | The service link virtual interface IDs associated with the Outpost LAG. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags associated with the Outpost LAG. |

### PlacementGroup

- Kind: structure
- Describes a placement group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupName` | string | no |  | The name of the placement group. |
| `State` | [PlacementGroupState](shapes-8.md#placementgroupstate) | no |  | The state of the placement group. |
| `Strategy` | [PlacementStrategy](shapes-8.md#placementstrategy) | no |  | The placement strategy. |
| `PartitionCount` | integer | no |  | The number of partitions. Valid only if strategy is set to `partition`. |
| `GroupId` | string | no |  | The ID of the placement group. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | Any tags applied to the placement group. |
| `GroupArn` | string | no |  | The Amazon Resource Name (ARN) of the placement group. |
| `SpreadLevel` | [SpreadLevel](shapes-10.md#spreadlevel) | no |  | The spread level for the placement group. Only Outpost placement groups can be spread across hosts. |
| `LinkedGroupId` | string | no |  | Reserved for future use. |
| `Operator` | [OperatorResponse](shapes-8.md#operatorresponse) | no |  | The service provider that manages the Placement Group. |
| `ParentGroupId` | string | no |  | The ID of the parent placement group. |

### PublicIpv4Pool

- Kind: structure
- Describes an IPv4 address pool.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PoolId` | string | no |  | The ID of the address pool. |
| `Description` | string | no |  | A description of the address pool. |
| `PoolAddressRanges` | list<[PublicIpv4PoolRange](shapes-8.md#publicipv4poolrange)> | no |  | The address ranges. |
| `TotalAddressCount` | integer | no |  | The total number of addresses. |
| `TotalAvailableAddressCount` | integer | no |  | The total number of available addresses. |
| `NetworkBorderGroup` | string | no |  | The name of the location from which the address pool is advertised. A network border group is a unique set of Availability Zones or Local Zones from where Amazon Web Services advertises public IP addresses. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | Any tags for the address pool. |

### RegisteredInstance

- Kind: structure
- Describes an Amazon EC2 instance that is enabled for SQL Server High Availability standby detection monitoring.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceId` | string | no |  | The ID of the SQL Server High Availability instance. |
| `SqlServerLicenseUsage` | [SqlServerLicenseUsage](shapes-10.md#sqlserverlicenseusage) | no |  | The license type for the SQL Server license. Valid values include:<br>- `full` - The SQL Server High Availability instance is using a full SQL Server license.<br>- `waived` - The SQL Server High Availability instance is waived from the SQL Server license. |
| `HaStatus` | [HaStatus](shapes-3.md#hastatus) | no |  | The SQL Server High Availability status of the instance. Valid values are:<br>- `processing` - The SQL Server High Availability status for the SQL Server High Availability instance is being updated.<br>- `active` - The SQL Server High Availability instance is an active node in an SQL Server High Availability cluster.<br>- `standby` - The SQL Server High Availability instance is a standby failover node in an SQL Server High Availability cluster.<br>- `invalid` - An error occurred due to misconfigured permissions, or unable to dertemine SQL Server High Availability status for the SQL Server High Availability instance. |
| `ProcessingStatus` | string | no |  | A brief description of the SQL Server High Availability status. If the instance is in the `invalid` High Availability status, this parameter includes the error message. |
| `LastUpdatedTime` | timestamp | no |  | The date and time when the instance's SQL Server High Availability status was last updated, in the ISO 8601 format in the UTC time zone (`YYYY-MM-DDThh:mm:ss.sssZ`). |
| `SqlServerCredentials` | string | no |  | The ARN of the Secrets Manager secret containing the SQL Server access credentials for the SQL Server High Availability instance. If not specified, deafult local user credentials will be used by the Amazon Web Services Systems Manager agent. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags assigned to the SQL Server High Availability instance. |

### ReplaceRootVolumeTask

- Kind: structure
- Information about a root volume replacement task.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplaceRootVolumeTaskId` | string | no |  | The ID of the root volume replacement task. |
| `InstanceId` | string | no |  | The ID of the instance for which the root volume replacement task was created. |
| `TaskState` | [ReplaceRootVolumeTaskState](shapes-9.md#replacerootvolumetaskstate) | no |  | The state of the task. The task can be in one of the following states:<br>- `pending` - the replacement volume is being created.<br>- `in-progress` - the original volume is being detached and the replacement volume is being attached.<br>- `succeeded` - the replacement volume has been successfully attached to the instance and the instance is available.<br>- `failing` - the replacement task is in the process of failing.<br>- `failed` - the replacement task has failed but the original root volume is still attached.<br>- `failing-detached` - the replacement task is in the process of failing. The instance might have no root volume attached.<br>- `failed-detached` - the replacement task has failed and the instance has no root volume attached. |
| `StartTime` | string | no |  | The time the task was started. |
| `CompleteTime` | string | no |  | The time the task completed. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags assigned to the task. |
| `ImageId` | string | no |  | The ID of the AMI used to create the replacement root volume. |
| `SnapshotId` | string | no |  | The ID of the snapshot used to create the replacement root volume. |
| `DeleteReplacedRootVolume` | boolean | no |  | Indicates whether the original root volume is to be deleted after the root volume replacement task completes. |

### ReservedInstancesListing

- Kind: structure
- Describes a Reserved Instance listing.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | no |  | A unique, case-sensitive key supplied by the client to ensure that the request is idempotent. For more information, see [Ensuring Idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `CreateDate` | timestamp | no |  | The time the listing was created. |
| `InstanceCounts` | list<[InstanceCount](shapes-7.md#instancecount)> | no |  | The number of instances in this state. |
| `PriceSchedules` | list<[PriceSchedule](shapes-8.md#priceschedule)> | no |  | The price of the Reserved Instance listing. |
| `ReservedInstancesId` | string | no |  | The ID of the Reserved Instance. |
| `ReservedInstancesListingId` | string | no |  | The ID of the Reserved Instance listing. |
| `Status` | [ListingStatus](shapes-7.md#listingstatus) | no |  | The status of the Reserved Instance listing. |
| `StatusMessage` | string | no |  | The reason for the current status of the Reserved Instance listing. The response can be blank. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | Any tags assigned to the resource. |
| `UpdateDate` | timestamp | no |  | The last modified timestamp of the listing. |

### RouteServer

- Kind: structure
- Describes a route server and its configuration.<br>Amazon VPC Route Server simplifies routing for traffic between workloads that are deployed within a VPC and its internet gateways. With this feature, VPC Route Server dynamically updates VPC and internet gateway route tables with your preferred IPv4 or IPv6 routes to achieve routing fault tolerance for those workloads. This enables you to automatically reroute traffic within a VPC, which increases the manageability of VPC routing and interoperability with third-party workloads.<br>Route server supports the follow route table types:<br>- VPC route tables not associated with subnets<br>- Subnet route tables<br>- Internet gateway route tables<br>Route server does not support route tables associated with virtual private gateways. To propagate routes into a transit gateway route table, use [Transit Gateway Connect](https://docs.aws.amazon.com/vpc/latest/tgw/tgw-connect.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RouteServerId` | string | no |  | The unique identifier of the route server. |
| `AmazonSideAsn` | long | no |  | The Border Gateway Protocol (BGP) Autonomous System Number (ASN) for the appliance. Valid values are from 1 to 4294967295. We recommend using a private ASN in the 64512–65534 (16-bit ASN) or 4200000000–4294967294 (32-bit ASN) range. |
| `State` | [RouteServerState](shapes-9.md#routeserverstate) | no |  | The current state of the route server. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | Any tags assigned to the route server. |
| `PersistRoutesState` | [RouteServerPersistRoutesState](shapes-9.md#routeserverpersistroutesstate) | no |  | The current state of route persistence for the route server. |
| `PersistRoutesDuration` | long | no |  | The number of minutes a route server will wait after BGP is re-established to unpersist the routes in the FIB and RIB. Value must be in the range of 1-5. The default value is 1. Only valid if `persistRoutesState` is 'enabled'.<br>If you set the duration to 1 minute, then when your network appliance re-establishes BGP with route server, it has 1 minute to relearn it's adjacent network and advertise those routes to route server before route server resumes normal functionality. In most cases, 1 minute is probably sufficient. If, however, you have concerns that your BGP network may not be capable of fully re-establishing and re-learning everything in 1 minute, you can increase the duration up to 5 minutes. |
| `SnsNotificationsEnabled` | boolean | no |  | Indicates whether SNS notifications are enabled for the route server. Enabling SNS notifications persists BGP status changes to an SNS topic provisioned by Amazon Web Services. |
| `SnsTopicArn` | string | no |  | The ARN of the SNS topic where notifications are published. |

### RouteServerEndpoint

- Kind: structure
- Describes a route server endpoint and its properties.<br>A route server endpoint is an Amazon Web Services-managed component inside a subnet that facilitates [BGP (Border Gateway Protocol)](https://en.wikipedia.org/wiki/Border_Gateway_Protocol) connections between your route server and your BGP peers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RouteServerId` | string | no |  | The ID of the route server associated with this endpoint. |
| `RouteServerEndpointId` | string | no |  | The unique identifier of the route server endpoint. |
| `VpcId` | string | no |  | The ID of the VPC containing the endpoint. |
| `SubnetId` | string | no |  | The ID of the subnet to place the route server endpoint into. |
| `EniId` | string | no |  | The ID of the Elastic network interface for the endpoint. |
| `EniAddress` | string | no |  | The IP address of the Elastic network interface for the endpoint. |
| `State` | [RouteServerEndpointState](shapes-9.md#routeserverendpointstate) | no |  | The current state of the route server endpoint. |
| `FailureReason` | string | no |  | The reason for any failure in endpoint creation or operation. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | Any tags assigned to the route server endpoint. |

### RouteServerPeer

- Kind: structure
- Describes a BGP peer configuration for a route server endpoint.<br>A route server peer is a session between a route server endpoint and the device deployed in Amazon Web Services (such as a firewall appliance or other network security function running on an EC2 instance). The device must meet these requirements:<br>- Have an elastic network interface in the VPC<br>- Support BGP (Border Gateway Protocol)<br>- Can initiate BGP sessions

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RouteServerPeerId` | string | no |  | The unique identifier of the route server peer. |
| `RouteServerEndpointId` | string | no |  | The ID of the route server endpoint associated with this peer. |
| `RouteServerId` | string | no |  | The ID of the route server associated with this peer. |
| `VpcId` | string | no |  | The ID of the VPC containing the route server peer. |
| `SubnetId` | string | no |  | The ID of the subnet containing the route server peer. |
| `State` | [RouteServerPeerState](shapes-9.md#routeserverpeerstate) | no |  | The current state of the route server peer. |
| `FailureReason` | string | no |  | The reason for any failure in peer creation or operation. |
| `EndpointEniId` | string | no |  | The ID of the Elastic network interface for the route server endpoint. |
| `EndpointEniAddress` | string | no |  | The IP address of the Elastic network interface for the route server endpoint. |
| `PeerAddress` | string | no |  | The IPv4 address of the peer device. |
| `BgpOptions` | [RouteServerBgpOptions](shapes-9.md#routeserverbgpoptions) | no |  | The BGP configuration options for this peer, including ASN (Autonomous System Number) and BFD (Bidrectional Forwarding Detection) settings. |
| `BgpStatus` | [RouteServerBgpStatus](shapes-9.md#routeserverbgpstatus) | no |  | The current status of the BGP session with this peer. |
| `BfdStatus` | [RouteServerBfdStatus](shapes-9.md#routeserverbfdstatus) | no |  | The current status of the BFD session with this peer. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | Any tags assigned to the route server peer. |

### RouteTable

- Kind: structure
- Describes a route table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Associations` | list<[RouteTableAssociation](shapes-9.md#routetableassociation)> | no |  | The associations between the route table and your subnets or gateways. |
| `PropagatingVgws` | list<[PropagatingVgw](shapes-8.md#propagatingvgw)> | no |  | Any virtual private gateway (VGW) propagating routes. |
| `RouteTableId` | string | no |  | The ID of the route table. |
| `Routes` | list<[Route](shapes-9.md#route)> | no |  | The routes in the route table. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | Any tags assigned to the route table. |
| `VpcId` | string | no |  | The ID of the VPC. |
| `OwnerId` | string | no |  | The ID of the Amazon Web Services account that owns the route table. |

### SecondaryInterface

- Kind: structure
- Describes a secondary interface.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityZone` | string | no |  | The Availability Zone of the secondary interface. |
| `AvailabilityZoneId` | string | no |  | The ID of the Availability Zone of the secondary interface. |
| `Attachment` | [SecondaryInterfaceAttachment](shapes-9.md#secondaryinterfaceattachment) | no |  | The attachment information for the secondary interface. |
| `MacAddress` | string | no |  | The MAC address of the secondary interface. |
| `OwnerId` | string | no |  | The ID of the Amazon Web Services account that owns the secondary interface. |
| `PrivateIpv4Addresses` | list<[SecondaryInterfaceIpv4Address](shapes-9.md#secondaryinterfaceipv4address)> | no |  | The private IPv4 addresses associated with the secondary interface. |
| `SecondaryInterfaceId` | string | no |  | The ID of the secondary interface. |
| `SecondaryInterfaceArn` | string | no |  | The Amazon Resource Name (ARN) of the secondary interface. |
| `SecondaryInterfaceType` | [SecondaryInterfaceType](shapes-9.md#secondaryinterfacetype) | no |  | The type of secondary interface. |
| `SecondarySubnetId` | string | no |  | The ID of the secondary subnet. |
| `SecondaryNetworkId` | string | no |  | The ID of the secondary network. |
| `SecondaryNetworkType` | [SecondaryNetworkType](shapes-10.md#secondarynetworktype) | no |  | The type of the secondary network. |
| `SourceDestCheck` | boolean | no |  | Indicates whether source/destination checking is enabled. |
| `Status` | [SecondaryInterfaceStatus](shapes-9.md#secondaryinterfacestatus) | no |  | The status of the secondary interface. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags assigned to the secondary interface. |
| `Ipv6Addresses` | list<[SecondaryInterfaceIpv6Address](shapes-9.md#secondaryinterfaceipv6address)> | no |  | The IPv6 addresses associated with the secondary interface. This value is returned only for secondary interfaces in `virtual-edge` secondary networks. A secondary interface in an IPv6 secondary subnet has only IPv6 addresses. |
| `VlanMode` | [SecondaryInterfaceVlanMode](shapes-9.md#secondaryinterfacevlanmode) | no |  | The VLAN mode of the secondary interface. This value is returned only for secondary interfaces in `virtual-edge` secondary networks. |

### SecondaryNetwork

- Kind: structure
- Describes a secondary network.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecondaryNetworkId` | string | no |  | The ID of the secondary network. |
| `SecondaryNetworkArn` | string | no |  | The Amazon Resource Name (ARN) of the secondary network. |
| `OwnerId` | string | no |  | The ID of the Amazon Web Services account that owns the secondary network. |
| `Type` | [SecondaryNetworkType](shapes-10.md#secondarynetworktype) | no |  | The type of the secondary network. |
| `VlanMode` | [SecondaryNetworkVlanMode](shapes-10.md#secondarynetworkvlanmode) | no |  | The VLAN mode of the secondary network. This value is returned only for `virtual-edge` secondary networks. |
| `State` | [SecondaryNetworkState](shapes-10.md#secondarynetworkstate) | no |  | The state of the secondary network. |
| `StateReason` | string | no |  | The reason for the current state of the secondary network. |
| `Ipv4CidrBlockAssociations` | list<[SecondaryNetworkIpv4CidrBlockAssociation](shapes-10.md#secondarynetworkipv4cidrblockassociation)> | no |  | Information about the IPv4 CIDR blocks associated with the secondary network. This value is returned only for `rdma` secondary networks. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags assigned to the secondary network. |
| `AvailabilityZone` | string | no |  | The Availability Zone of the secondary network. This value is returned only for `virtual-edge` secondary networks. |
| `AvailabilityZoneId` | string | no |  | The ID of the Availability Zone of the secondary network. This value is returned only for `virtual-edge` secondary networks. |
| `DefaultNativeVlan` | integer | no |  | The default native VLAN ID for the secondary network. This value is returned only for `virtual-edge` secondary networks. |

### SecondaryNetworkAcl

- Kind: structure
- Describes a secondary network ACL.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecondaryNetworkAclId` | string | no |  | The ID of the secondary network ACL. |
| `SecondaryNetworkAclArn` | string | no |  | The Amazon Resource Name (ARN) of the secondary network ACL. |
| `SecondaryNetworkId` | string | no |  | The ID of the secondary network that contains the secondary network ACL. |
| `OwnerId` | string | no |  | The ID of the Amazon Web Services account that owns the secondary network ACL. |
| `AvailabilityZoneId` | string | no |  | The ID of the Availability Zone of the secondary network ACL. |
| `AvailabilityZone` | string | no |  | The Availability Zone of the secondary network ACL. |
| `AddressType` | [SecondaryNetworkAclAddressType](shapes-10.md#secondarynetworkacladdresstype) | no |  | The address family of the secondary network ACL. |
| `State` | [SecondaryNetworkAclState](shapes-10.md#secondarynetworkaclstate) | no |  | The state of the secondary network ACL. |
| `StateReason` | string | no |  | The reason for the current state of the secondary network ACL. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags assigned to the secondary network ACL. |

### SecondaryNetworkAclAssociation

- Kind: structure
- Describes an association between a secondary network ACL and a secondary subnet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecondaryNetworkAclAssociationId` | string | no |  | The ID of the association. |
| `SecondaryNetworkAclAssociationArn` | string | no |  | The Amazon Resource Name (ARN) of the association. |
| `SecondaryNetworkAclId` | string | no |  | The ID of the secondary network ACL. |
| `SecondarySubnetId` | string | no |  | The ID of the secondary subnet. |
| `OwnerId` | string | no |  | The ID of the Amazon Web Services account that owns the association. |
| `AvailabilityZoneId` | string | no |  | The ID of the Availability Zone of the association. |
| `AvailabilityZone` | string | no |  | The Availability Zone of the association. |
| `State` | [SecondaryNetworkAclAssociationState](shapes-10.md#secondarynetworkaclassociationstate) | no |  | The state of the association. |
| `StateReason` | string | no |  | The reason for the current state of the association. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags assigned to the association. |

### SecondarySubnet

- Kind: structure
- Describes a secondary subnet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecondarySubnetId` | string | no |  | The ID of the secondary subnet. |
| `SecondarySubnetArn` | string | no |  | The Amazon Resource Name (ARN) of the secondary subnet. |
| `SecondaryNetworkId` | string | no |  | The ID of the secondary network. |
| `SecondaryNetworkType` | [SecondaryNetworkType](shapes-10.md#secondarynetworktype) | no |  | The type of the secondary network. |
| `OwnerId` | string | no |  | The ID of the Amazon Web Services account that owns the secondary subnet. |
| `AvailabilityZoneId` | string | no |  | The ID of the Availability Zone of the secondary subnet. |
| `AvailabilityZone` | string | no |  | The Availability Zone of the secondary subnet. |
| `Ipv4CidrBlockAssociations` | list<[SecondarySubnetIpv4CidrBlockAssociation](shapes-10.md#secondarysubnetipv4cidrblockassociation)> | no |  | Information about the IPv4 CIDR blocks associated with the secondary subnet. |
| `State` | [SecondarySubnetState](shapes-10.md#secondarysubnetstate) | no |  | The state of the secondary subnet. |
| `StateReason` | string | no |  | The reason for the current state of the secondary subnet. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags assigned to the secondary subnet. |
| `Ipv6CidrBlockAssociations` | list<[SecondarySubnetIpv6CidrBlockAssociation](shapes-10.md#secondarysubnetipv6cidrblockassociation)> | no |  | Information about the IPv6 CIDR blocks associated with the secondary subnet. This value is returned only for secondary subnets in `virtual-edge` secondary networks. |

### SecurityGroupForVpc

- Kind: structure
- A security group that can be used by interfaces in the VPC.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no |  | The security group's description. |
| `GroupName` | string | no |  | The security group name. |
| `OwnerId` | string | no |  | The security group owner ID. |
| `GroupId` | string | no |  | The security group ID. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The security group tags. |
| `PrimaryVpcId` | string | no |  | The VPC ID in which the security group was created. |
| `MaxRules` | integer | no |  | The maximum number of inbound or outbound rules for the security group. |

### SecurityGroupRule

- Kind: structure
- Describes a security group rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecurityGroupRuleId` | string | no |  | The ID of the security group rule. |
| `GroupId` | string | no |  | The ID of the security group. |
| `GroupOwnerId` | string | no |  | The ID of the Amazon Web Services account that owns the security group. |
| `IsEgress` | boolean | no |  | Indicates whether the security group rule is an outbound rule. |
| `IpProtocol` | string | no |  | The IP protocol name (`tcp`, `udp`, `icmp`, `icmpv6`) or number (see [Protocol Numbers](http://www.iana.org/assignments/protocol-numbers/protocol-numbers.xhtml)).<br>Use `-1` to specify all protocols. |
| `FromPort` | integer | no |  | If the protocol is TCP or UDP, this is the start of the port range. If the protocol is ICMP or ICMPv6, this is the ICMP type or -1 (all ICMP types). |
| `ToPort` | integer | no |  | If the protocol is TCP or UDP, this is the end of the port range. If the protocol is ICMP or ICMPv6, this is the ICMP code or -1 (all ICMP codes). If the start port is -1 (all ICMP types), then the end port must be -1 (all ICMP codes). |
| `CidrIpv4` | string | no |  | The IPv4 CIDR range. |
| `CidrIpv6` | string | no |  | The IPv6 CIDR range. |
| `PrefixListId` | string | no |  | The ID of the prefix list. |
| `ReferencedGroupInfo` | [ReferencedSecurityGroup](shapes-9.md#referencedsecuritygroup) | no |  | Describes the security group that is referenced in the rule. |
| `Description` | string | no |  | The security group rule description. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags applied to the security group rule. |
| `SecurityGroupRuleArn` | string | no |  | The ARN of the security group rule. |

### ServiceConfiguration

- Kind: structure
- Describes a service configuration for a VPC endpoint service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceType` | list<[ServiceTypeDetail](shapes-10.md#servicetypedetail)> | no |  | The type of service. |
| `ServiceId` | string | no |  | The ID of the service. |
| `ServiceName` | string | no |  | The name of the service. |
| `ServiceState` | [ServiceState](shapes-10.md#servicestate) | no |  | The service state. |
| `AvailabilityZoneIds` | list<string> | no |  | The IDs of the Availability Zones in which the service is available.<br>Either `AvailabilityZone` or `AvailabilityZoneId` can be specified, but not both |
| `AvailabilityZones` | list<string> | no |  | The Availability Zones in which the service is available.<br>Either `AvailabilityZone` or `AvailabilityZoneId` can be specified, but not both |
| `AcceptanceRequired` | boolean | no |  | Indicates whether requests from other Amazon Web Services accounts to create an endpoint to the service must first be accepted. |
| `ManagesVpcEndpoints` | boolean | no |  | Indicates whether the service manages its VPC endpoints. Management of the service VPC endpoints using the VPC endpoint API is restricted. |
| `NetworkLoadBalancerArns` | list<string> | no |  | The Amazon Resource Names (ARNs) of the Network Load Balancers for the service. |
| `GatewayLoadBalancerArns` | list<string> | no |  | The Amazon Resource Names (ARNs) of the Gateway Load Balancers for the service. |
| `SupportedIpAddressTypes` | list<[ServiceConnectivityType](shapes-10.md#serviceconnectivitytype)> | no | length 0..2 | The supported IP address types. |
| `BaseEndpointDnsNames` | list<string> | no |  | The DNS names for the service. |
| `PrivateDnsName` | string | no |  | The private DNS name for the service. |
| `PrivateDnsNameConfiguration` | [PrivateDnsNameConfiguration](shapes-8.md#privatednsnameconfiguration) | no |  | Information about the endpoint service private DNS name configuration. |
| `PayerResponsibility` | [PayerResponsibility](shapes-8.md#payerresponsibility) | no |  | The payer responsibility. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags assigned to the service. |
| `SupportedRegions` | list<[SupportedRegionDetail](shapes-10.md#supportedregiondetail)> | no |  | The supported Regions. |
| `RemoteAccessEnabled` | boolean | no |  | Indicates whether consumers can access the service from a Region other than the Region where the service is hosted. |

### ServiceDetail

- Kind: structure
- Describes a VPC endpoint service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceName` | string | no |  | The name of the service. |
| `ServiceId` | string | no |  | The ID of the endpoint service. |
| `ServiceType` | list<[ServiceTypeDetail](shapes-10.md#servicetypedetail)> | no |  | The type of service. |
| `ServiceRegion` | string | no |  | The Region where the service is hosted. |
| `AvailabilityZoneIds` | list<string> | no |  | The IDs of the Availability Zones in which the service is available.<br>Either `AvailabilityZone` or `AvailabilityZoneId` can be specified, but not both |
| `AvailabilityZones` | list<string> | no |  | The Availability Zones in which the service is available.<br>Either `AvailabilityZone` or `AvailabilityZoneId` can be specified, but not both |
| `Owner` | string | no |  | The Amazon Web Services account ID of the service owner. |
| `BaseEndpointDnsNames` | list<string> | no |  | The DNS names for the service. |
| `PrivateDnsName` | string | no |  | The private DNS name for the service. |
| `PrivateDnsNames` | list<[PrivateDnsDetails](shapes-8.md#privatednsdetails)> | no |  | The private DNS names assigned to the VPC endpoint service. |
| `VpcEndpointPolicySupported` | boolean | no |  | Indicates whether the service supports endpoint policies. |
| `AcceptanceRequired` | boolean | no |  | Indicates whether VPC endpoint connection requests to the service must be accepted by the service owner. |
| `ManagesVpcEndpoints` | boolean | no |  | Indicates whether the service manages its VPC endpoints. Management of the service VPC endpoints using the VPC endpoint API is restricted. |
| `PayerResponsibility` | [PayerResponsibility](shapes-8.md#payerresponsibility) | no |  | The payer responsibility. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags assigned to the service. |
| `PrivateDnsNameVerificationState` | [DnsNameState](shapes-2.md#dnsnamestate) | no |  | The verification state of the VPC endpoint service.<br>Consumers of the endpoint service cannot use the private name when the state is not `verified`. |
| `SupportedIpAddressTypes` | list<[ServiceConnectivityType](shapes-10.md#serviceconnectivitytype)> | no | length 0..2 | The supported IP address types. |

### ServiceLinkVirtualInterface

- Kind: structure
- Describes the service link virtual interfaces that establish connectivity between Amazon Web Services Outpost and on-premises networks.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceLinkVirtualInterfaceId` | string | no |  | The ID of the service link virtual interface. |
| `ServiceLinkVirtualInterfaceArn` | string | no | length 1..1283 | The Amazon Resource Number (ARN) for the service link virtual interface. |
| `OutpostId` | string | no |  | The Outpost ID for the service link virtual interface. |
| `OutpostArn` | string | no |  | The Outpost Amazon Resource Number (ARN) for the service link virtual interface. |
| `OwnerId` | string | no |  | The ID of the Amazon Web Services account that owns the service link virtual interface.. |
| `LocalAddress` | string | no |  | The IPv4 address assigned to the local gateway virtual interface on the Outpost side. |
| `PeerAddress` | string | no |  | The IPv4 peer address for the service link virtual interface. |
| `PeerBgpAsn` | long | no |  | The ASN for the Border Gateway Protocol (BGP) associated with the service link virtual interface. |
| `Vlan` | integer | no |  | The virtual local area network for the service link virtual interface. |
| `OutpostLagId` | string | no |  | The link aggregation group (LAG) ID for the service link virtual interface. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags associated with the service link virtual interface. |
| `ConfigurationState` | [ServiceLinkVirtualInterfaceConfigurationState](shapes-10.md#servicelinkvirtualinterfaceconfigurationstate) | no |  | The current state of the service link virtual interface. |

### SnapshotInfo

- Kind: structure
- Information about a snapshot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no |  | Description specified by the CreateSnapshotRequest that has been applied to all snapshots. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | Tags associated with this snapshot. |
| `Encrypted` | boolean | no |  | Indicates whether the snapshot is encrypted. |
| `VolumeId` | string | no |  | Source volume from which this snapshot was created. |
| `State` | [SnapshotState](shapes-10.md#snapshotstate) | no |  | Current state of the snapshot. |
| `VolumeSize` | integer | no |  | Size of the volume from which this snapshot was created. |
| `StartTime` | timestamp | no |  | Time this snapshot was started. This is the same for all snapshots initiated by the same request. |
| `Progress` | string | no |  | Progress this snapshot has made towards completing. |
| `OwnerId` | string | no |  | Account id used when creating this snapshot. |
| `SnapshotId` | string | no |  | Snapshot id that can be used to describe this snapshot. |
| `OutpostArn` | string | no |  | The ARN of the Outpost on which the snapshot is stored. For more information, see [Amazon EBS local snapshots on Outposts](https://docs.aws.amazon.com/ebs/latest/userguide/snapshots-outposts.html) in the Amazon EBS User Guide. |
| `SseType` | [SSEType](shapes-9.md#ssetype) | no |  | Reserved for future use. |
| `AvailabilityZone` | string | no |  | The Availability Zone or Local Zone of the snapshots. For example, `us-west-1a` (Availability Zone) or `us-west-2-lax-1a` (Local Zone). |

### SpotFleetTagSpecification

- Kind: structure
- The tags for a Spot Fleet resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceType` | [ResourceType](shapes-9.md#resourcetype) | no |  | The type of resource. Currently, the only resource type that is supported is `instance`. To tag the Spot Fleet request on creation, use the `TagSpecifications` parameter in `[SpotFleetRequestConfigData](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_SpotFleetRequestConfigData.html)`. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/ec2/service/2016-11-15/ec2-2016-11-15.json (api-models-aws commit `2db75858fb106a3570a7f936172e785c7b2f12c1`, 2026-12-23).
- Deprecated: the model description of the data type `ClassicLinkInstance` says "Deprecated.".

## Related

- [README](README.md)
