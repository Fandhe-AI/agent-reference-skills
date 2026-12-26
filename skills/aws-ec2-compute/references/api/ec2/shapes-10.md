---
source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/ec2/service/2016-11-15/ec2-2016-11-15.json
---

# Amazon Elastic Compute Cloud data types (ec2) (part 10/15)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `ec2`.

Snippet taken from https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/ec2/service/2016-11-15/ec2-2016-11-15.json#L139628-L139638 (shape `SecondaryNetworkVlanMode`, lines 139628-139638 of the model file, verbatim):

```json
    "com.amazonaws.ec2#SecondaryNetworkVlanMode": {
      "type": "enum",
      "members": {
        "access": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "access"
          }
        }
      }
    },
```

## Options / Props

### Address

- Kind: structure
- Describes an Elastic IP address, or a carrier IP address.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AllocationId` | string | no |  | The ID representing the allocation of the address. |
| `AssociationId` | string | no |  | The ID representing the association of the address with an instance. |
| `Domain` | [DomainType](shapes-2.md#domaintype) | no |  | The network (`vpc`). |
| `NetworkInterfaceId` | string | no |  | The ID of the network interface. |
| `NetworkInterfaceOwnerId` | string | no |  | The ID of the Amazon Web Services account that owns the network interface. |
| `PrivateIpAddress` | string | no |  | The private IP address associated with the Elastic IP address. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | Any tags assigned to the Elastic IP address. |
| `PublicIpv4Pool` | string | no |  | The ID of an address pool. |
| `NetworkBorderGroup` | string | no |  | The name of the unique set of Availability Zones, Local Zones, or Wavelength Zones from which Amazon Web Services advertises IP addresses. |
| `CustomerOwnedIp` | string | no |  | The customer-owned IP address. |
| `CustomerOwnedIpv4Pool` | string | no |  | The ID of the customer-owned address pool. |
| `CarrierIp` | string | no |  | The carrier IP address associated. This option is only available for network interfaces which reside in a subnet in a Wavelength Zone (for example an EC2 instance). |
| `SubnetId` | string | no |  | The ID of the subnet where the IP address is allocated. |
| `ServiceManaged` | [ServiceManaged](shapes-10.md#servicemanaged) | no |  | The service that manages the elastic IP address. |
| `InstanceId` | string | no |  | The ID of the instance that the address is associated with (if any). |
| `PublicIp` | string | no |  | The Elastic IP address. |

### AllowedPrincipal

- Kind: structure
- Describes a principal.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PrincipalType` | [PrincipalType](shapes-8.md#principaltype) | no |  | The type of principal. |
| `Principal` | string | no |  | The Amazon Resource Name (ARN) of the principal. |
| `ServicePermissionId` | string | no |  | The ID of the service permission. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no |  | The tags. |
| `ServiceId` | string | no |  | The ID of the service. |
| `PermissionType` | [PermissionType](shapes-8.md#permissiontype) | no |  | The type of permission granted to the principal. |

### ApplicationStatusSummary

- Kind: structure
- Provides a summary of the application-level health status for an instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [SummaryStatus](shapes-10.md#summarystatus) | no |  | The current status. |
| `ImpairedSince` | timestamp | no |  | The date and time when the application status became impaired. |

### BundleTask

- Kind: structure
- Describes a bundle task.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceId` | string | no |  | The ID of the instance associated with this bundle task. |
| `BundleId` | string | no |  | The ID of the bundle task. |
| `State` | [BundleTaskState](shapes-1.md#bundletaskstate) | no |  | The state of the task. |
| `StartTime` | timestamp | no |  | The time this task started. |
| `UpdateTime` | timestamp | no |  | The time of the most recent update for the task. |
| `Storage` | [Storage](shapes-10.md#storage) | no |  | The Amazon S3 storage locations. |
| `Progress` | string | no |  | The level of task completion, as a percent (for example, 20%). |
| `BundleTaskError` | [BundleTaskError](shapes-1.md#bundletaskerror) | no |  | If the task fails, a description of the error. |

### CapacityManagerSupportabilityScore

- Kind: structure
- The supportability score for a single instance type and Availability Zone combination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceType` | string | no |  | The instance type. |
| `AvailabilityZoneId` | string | no |  | The ID of the Availability Zone. |
| `Score` | [SupportabilityScore](shapes-10.md#supportabilityscore) | no |  | How well the combination can support the requested capacity right now. `high` means that the combination holds several times the requested amount. `medium` means that it can cover the request with little to spare. `low` means that it holds less than the requested amount. |

### CreateTransitGatewayMulticastDomainRequestOptions

- Kind: structure
- The options for the transit gateway multicast domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Igmpv2Support` | [Igmpv2SupportValue](shapes-4.md#igmpv2supportvalue) | no |  | Specify whether to enable Internet Group Management Protocol (IGMP) version 2 for the transit gateway multicast domain. |
| `StaticSourcesSupport` | [StaticSourcesSupportValue](shapes-10.md#staticsourcessupportvalue) | no |  | Specify whether to enable support for statically configuring multicast group sources for a domain. |
| `AutoAcceptSharedAssociations` | [AutoAcceptSharedAssociationsValue](shapes-1.md#autoacceptsharedassociationsvalue) | no |  | Indicates whether to automatically accept cross-account subnet associations that are associated with the transit gateway multicast domain. |

### CreateTransitGatewayVpcAttachmentRequestOptions

- Kind: structure
- Describes the options for a VPC attachment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DnsSupport` | [DnsSupportValue](shapes-2.md#dnssupportvalue) | no |  | Enable or disable DNS support. The default is `enable`. |
| `SecurityGroupReferencingSupport` | [SecurityGroupReferencingSupportValue](shapes-10.md#securitygroupreferencingsupportvalue) | no |  | Enables you to reference a security group across VPCs attached to a transit gateway to simplify security group management.<br>This option is set to `enable` by default. However, at the transit gateway level the default is set to `disable`.<br>For more information about security group referencing, see [Security group referencing](https://docs.aws.amazon.com/vpc/latest/tgw/tgw-vpc-attachments.html#vpc-attachment-security) in the Amazon Web Services Transit Gateways Guide. |
| `Ipv6Support` | [Ipv6SupportValue](shapes-6.md#ipv6supportvalue) | no |  | Specifies whether IPv6 support is enabled for the attachment. When enabled, the transit gateway network interface receives an IPv6 address. When you enable route propagation, IPv6 VPC CIDRs propagate to the transit gateway route tables. When disabled, the network interface does not receive an IPv6 address, and IPv6 routes do not propagate. The setting does not filter IPv6 traffic. The default is `disable`. |
| `ApplianceModeSupport` | [ApplianceModeSupportValue](shapes-1.md#appliancemodesupportvalue) | no |  | Enable or disable support for appliance mode. If enabled, a traffic flow between a source and destination uses the same Availability Zone for the VPC attachment for the lifetime of that flow. The default is `disable`. |

### DataQuery

- Kind: structure
- A query used for retrieving network health data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no |  | A user-defined ID associated with a data query that's returned in the `dataResponse` identifying the query. For example, if you set the Id to `MyQuery01`in the query, the `dataResponse` identifies the query as `MyQuery01`. |
| `Source` | string | no |  | The Region or Availability Zone that's the source for the data query. For example, `us-east-1`. |
| `Destination` | string | no |  | The Region or Availability Zone that's the target for the data query. For example, `eu-north-1`. |
| `Metric` | [MetricType](shapes-7.md#metrictype) | no |  | The metric used for the network performance request. |
| `Statistic` | [StatisticType](shapes-10.md#statistictype) | no |  | The metric data aggregation period, `p50`, between the specified `startDate` and `endDate`. For example, a metric of `five_minutes` is the median of all the data points gathered within those five minutes. `p50` is the only supported metric. |
| `Period` | [PeriodType](shapes-8.md#periodtype) | no |  | The aggregation period used for the data query. |

### DataResponse

- Kind: structure
- The response to a `DataQuery`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no |  | The ID passed in the `DataQuery`. |
| `Source` | string | no |  | The Region or Availability Zone that's the source for the data query. For example, `us-east-1`. |
| `Destination` | string | no |  | The Region or Availability Zone that's the destination for the data query. For example, `eu-west-1`. |
| `Metric` | [MetricType](shapes-7.md#metrictype) | no |  | The metric used for the network performance request. |
| `Statistic` | [StatisticType](shapes-10.md#statistictype) | no |  | The statistic used for the network performance request. |
| `Period` | [PeriodType](shapes-8.md#periodtype) | no |  | The period used for the network performance request. |
| `MetricPoints` | list<[MetricPoint](shapes-7.md#metricpoint)> | no |  | A list of `MetricPoint` objects. |

### DeleteSnapshotReturnCode

- Kind: structure
- The snapshot ID and its deletion result code.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnapshotId` | string | no |  | The ID of the snapshot. |
| `ReturnCode` | [SnapshotReturnCodes](shapes-10.md#snapshotreturncodes) | no |  | The result code from the snapshot deletion attempt. Possible values:<br>- `success` - The snapshot was successfully deleted.<br>- `skipped` - The snapshot was not deleted because it's associated with other AMIs.<br>- `missing-permissions` - The snapshot was not deleted because the role lacks `DeleteSnapshot` permissions. For more information, see [How Amazon EBS works with IAM](https://docs.aws.amazon.com/ebs/latest/userguide/security_iam_service-with-iam.html).<br>- `internal-error` - The snapshot was not deleted due to a server error.<br>- `client-error` - The snapshot was not deleted due to a client configuration error.<br>For details about an error, check the `DeleteSnapshot` event in the CloudTrail event history. For more information, see [View event history](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/tutorial-event-history.html) in the Amazon Web Services CloudTrail User Guide. |

### EbsStatusDetails

- Kind: structure
- Describes the attached EBS status check for an instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImpairedSince` | timestamp | no |  | The date and time when the attached EBS status check failed. |
| `Name` | [StatusName](shapes-10.md#statusname) | no |  | The name of the attached EBS status check. |
| `Status` | [StatusType](shapes-10.md#statustype) | no |  | The result of the attached EBS status check. |

### EbsStatusSummary

- Kind: structure
- Provides a summary of the attached EBS volume status for an instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Details` | list<[EbsStatusDetails](shapes-10.md#ebsstatusdetails)> | no |  | Details about the attached EBS status check for an instance. |
| `Status` | [SummaryStatus](shapes-10.md#summarystatus) | no |  | The current status. |

### ImageCriterion

- Kind: structure
- The criteria that are evaluated to determine which AMIs are discoverable and usable in your account for the specified Amazon Web Services Region.<br>For more information, see [How Allowed AMIs works](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-allowed-amis.html#how-allowed-amis-works) in the Amazon EC2 User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImageProviders` | list<string> | no |  | The image providers whose images are allowed.<br>Possible values:<br>- `amazon`: Allow AMIs created by Amazon or verified providers.<br>- `aws-marketplace`: Allow AMIs created by verified providers in the Amazon Web Services Marketplace.<br>- `aws-backup-vault`: Allow AMIs created by Amazon Web Services Backup.<br>- 12-digit account ID: Allow AMIs created by this account. One or more account IDs can be specified.<br>- Organization path: Allow AMIs whose owning account is in the specified organization or organizational unit (OU). Use the format of the `aws:PrincipalOrgPaths` condition key, for example `o-123/*` for an organization or `o-123/r-xxx/ou-def/` for an OU. An AMI matches only if it has an organization path. For more information, see [Allow AMIs by organization path](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ami-organization-path.html#ami-organization-path-allowed-amis) in the Amazon EC2 User Guide.<br>- `none`: Allow AMIs created by your own account only.<br>Maximum: 200 values |
| `MarketplaceProductCodes` | list<string> | no |  | The Amazon Web Services Marketplace product codes for allowed images.<br>Length: 1-25 characters<br>Valid characters: Letters (`A–Z, a–z`) and numbers (`0–9`)<br>Maximum: 50 values |
| `ImageNames` | list<string> | no |  | The names of allowed images. Names can include wildcards (`?` and `*`).<br>Length: 1–128 characters. With `?`, the minimum is 3 characters.<br>Valid characters:<br>- Letters: `A–Z, a–z`<br>- Numbers: `0–9`<br>- Special characters: `( ) [ ] . / - ' @ _ * ?`<br>- Spaces<br>Maximum: 50 values |
| `DeprecationTimeCondition` | [DeprecationTimeCondition](shapes-2.md#deprecationtimecondition) | no |  | The maximum period since deprecation for allowed images. |
| `CreationDateCondition` | [CreationDateCondition](shapes-2.md#creationdatecondition) | no |  | The maximum age for allowed images. |
| `ImageWatermarks` | list<[ImageWatermarkFilterResponse](shapes-4.md#imagewatermarkfilterresponse)> | no |  | The watermark criteria that an AMI must match to be allowed. An AMI is allowed if it carries at least one watermark that satisfies an ImageWatermarkFilter. A watermark satisfies a filter when all specified fields in the ImageWatermarkFilter match the corresponding values on the watermark of the AMI.<br>Maximum: 50 values |
| `ScanResultCondition` | [ScanResultCondition](shapes-10.md#scanresultcondition) | no |  | The Amazon Inspector scan-result criteria that an AMI must meet to be allowed. The criteria can limit the highest finding severity, the number of days since Amazon Inspector last scanned the AMI, and the number of days since Amazon Inspector reported a fix as available. |

### ImageCriterionRequest

- Kind: structure
- The criteria that are evaluated to determine which AMIs are discoverable and usable in your account for the specified Amazon Web Services Region.<br>The `ImageCriteria` can include up to:<br>- 10 `ImageCriterion`<br>Each `ImageCriterion` can include up to:<br>- 200 values for `ImageProviders`<br>- 50 values for `ImageNames`<br>- 50 values for `MarketplaceProductCodes`<br>- 50 values for `ImageWatermarks`<br>For more information, see [How Allowed AMIs works](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-allowed-amis.html#how-allowed-amis-works) in the Amazon EC2 User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImageProviders` | list<string> | no |  | The image providers whose images are allowed.<br>Possible values:<br>- `amazon`: Allow AMIs created by Amazon or verified providers.<br>- `aws-marketplace`: Allow AMIs created by verified providers in the Amazon Web Services Marketplace.<br>- `aws-backup-vault`: Allow AMIs created by Amazon Web Services Backup.<br>- 12-digit account ID: Allow AMIs created by the specified accounts. One or more account IDs can be specified.<br>- Organization path: Allow AMIs whose owning account is in the specified organization or organizational unit (OU). Use the format of the `aws:PrincipalOrgPaths` condition key, for example `o-123/*` for an organization or `o-123/r-xxx/ou-def/` for an OU. An AMI matches only if it has an organization path. For more information, see [Allow AMIs by organization path](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ami-organization-path.html#ami-organization-path-allowed-amis) in the Amazon EC2 User Guide.<br>- `none`: Allow AMIs created by your own account only. When `none` is specified, no other values can be specified.<br>Maximum: 200 values |
| `MarketplaceProductCodes` | list<string> | no |  | The Amazon Web Services Marketplace product codes for allowed images.<br>Length: 1-25 characters<br>Valid characters: Letters (`A–Z, a–z`) and numbers (`0–9`)<br>Maximum: 50 values |
| `ImageNames` | list<string> | no |  | The names of allowed images. Names can include wildcards (`?` and `*`).<br>Length: 1–128 characters. With `?`, the minimum is 3 characters.<br>Valid characters:<br>- Letters: `A–Z, a–z`<br>- Numbers: `0–9`<br>- Special characters: `( ) [ ] . / - ' @ _ * ?`<br>- Spaces<br>Maximum: 50 values |
| `DeprecationTimeCondition` | [DeprecationTimeConditionRequest](shapes-2.md#deprecationtimeconditionrequest) | no |  | The maximum period since deprecation for allowed images. |
| `CreationDateCondition` | [CreationDateConditionRequest](shapes-2.md#creationdateconditionrequest) | no |  | The maximum age for allowed images. |
| `ImageWatermarks` | list<[ImageWatermarkFilterRequest](shapes-4.md#imagewatermarkfilterrequest)> | no |  | The watermark criteria that an AMI must match to be allowed. An AMI is allowed if it carries at least one watermark that satisfies an ImageWatermarkFilter. A watermark satisfies a filter when all specified fields in the ImageWatermarkFilter match the corresponding values on the watermark of the AMI.<br>Maximum: 50 values |
| `ScanResultCondition` | [ScanResultConditionRequest](shapes-10.md#scanresultconditionrequest) | no |  | The Amazon Inspector scan-result criteria that an AMI must meet to be allowed. The criteria can limit the highest finding severity, the number of days since Amazon Inspector last scanned the AMI, and the number of days since Amazon Inspector reported a fix as available. |

### ImageFinding

- Kind: structure
- Describes an Amazon Inspector vulnerability finding for an AMI.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FixAvailable` | boolean | no |  | Specifies whether a fix is available for the finding. This value is `true` when Amazon Inspector reports a full or partial fix for the finding. |
| `Score` | double | no |  | The Amazon Inspector score for the finding. |
| `FirstObservedAt` | timestamp | no |  | The date and time, in the ISO 8601 format in the UTC time zone (YYYY-MM-DDThh:mm:ss.sssZ), when Amazon Inspector first observed the finding. |
| `UpdatedAt` | timestamp | no |  | The date and time, in the ISO 8601 format in the UTC time zone (YYYY-MM-DDThh:mm:ss.sssZ), when Amazon Inspector last updated the finding. |
| `Title` | string | no |  | The title of the finding. |
| `Paths` | list<string> | no |  | The file paths in the AMI that are affected by the finding. Amazon EC2 returns up to 10 file paths for each finding. |
| `SeverityLabel` | [SeverityLabel](shapes-10.md#severitylabel) | no |  | The severity of the finding.<br>The valid values are the following Amazon Inspector severity levels, which correspond to CVSS score ranges:<br>- `informational` - CVSS score of 0.<br>- `low` - CVSS score of 0.1 to 3.9.<br>- `medium` - CVSS score of 4.0 to 6.9.<br>- `high` - CVSS score of 7.0 to 8.9.<br>- `critical` - CVSS score of 9.0 to 10.0.<br>For more information, see [Software package vulnerability severity](https://docs.aws.amazon.com/inspector/latest/user/findings-understanding-severity.html#findings-understanding-package-score) in the Amazon Inspector User Guide. |
| `SnapshotId` | string | no |  | The ID of the Amazon EBS snapshot of the AMI in which the finding was detected. |

### InstanceMarketOptionsRequest

- Kind: structure
- Describes the market (purchasing) option for the instances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MarketType` | [MarketType](shapes-7.md#markettype) | no |  | The market type. |
| `SpotOptions` | [SpotMarketOptions](shapes-10.md#spotmarketoptions) | no |  | The options for Spot Instances. |

### InstanceStatus

- Kind: structure
- Describes the status of an instance, including system status, instance status, attached EBS status, application status, and performance status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityZone` | string | no |  | The Availability Zone of the instance. |
| `AvailabilityZoneId` | string | no |  | The ID of the Availability Zone of the instance. |
| `OutpostArn` | string | no |  | The Amazon Resource Name (ARN) of the Outpost. |
| `Operator` | [OperatorResponse](shapes-8.md#operatorresponse) | no |  | The service provider that manages the instance. |
| `Events` | list<[InstanceStatusEvent](shapes-4.md#instancestatusevent)> | no |  | Any scheduled events associated with the instance. |
| `InstanceId` | string | no |  | The ID of the instance. |
| `InstanceState` | [InstanceState](shapes-4.md#instancestate) | no |  | The intended state of the instance. DescribeInstanceStatus requires that an instance be in the `running` state. |
| `InstanceStatus` | [InstanceStatusSummary](shapes-10.md#instancestatussummary) | no |  | Reports impaired functionality that stems from issues internal to the instance, such as impaired reachability. |
| `SystemStatus` | [InstanceStatusSummary](shapes-10.md#instancestatussummary) | no |  | Reports impaired functionality that stems from issues related to the systems that support an instance, such as hardware failures and network connectivity problems. |
| `AttachedEbsStatus` | [EbsStatusSummary](shapes-10.md#ebsstatussummary) | no |  | Reports impaired functionality that stems from an attached Amazon EBS volume that is unreachable and unable to complete I/O operations. |
| `ApplicationStatus` | [ApplicationStatusSummary](shapes-10.md#applicationstatussummary) | no |  | Reports the application-level health status for the instance. |
| `PerformanceStatus` | [PerformanceStatusSummary](shapes-10.md#performancestatussummary) | no |  | Reports the performance-related health status for the instance. This information is returned only when performance status checks are enabled for the instance. |

### InstanceStatusDetails

- Kind: structure
- Describes the instance status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImpairedSince` | timestamp | no |  | The time when a status check failed. For an instance that was launched and impaired, this is the time when the instance was launched. |
| `Name` | [StatusName](shapes-10.md#statusname) | no |  | The type of instance status. |
| `Status` | [StatusType](shapes-10.md#statustype) | no |  | The status. |

### InstanceStatusSummary

- Kind: structure
- Describes the status of an instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Details` | list<[InstanceStatusDetails](shapes-10.md#instancestatusdetails)> | no |  | The system instance health or application instance health. |
| `Status` | [SummaryStatus](shapes-10.md#summarystatus) | no |  | The status. |

### LaunchTemplateInstanceMarketOptions

- Kind: structure
- The market (purchasing) option for the instances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MarketType` | [MarketType](shapes-7.md#markettype) | no |  | The market type. |
| `SpotOptions` | [LaunchTemplateSpotMarketOptions](shapes-10.md#launchtemplatespotmarketoptions) | no |  | The options for Spot Instances. |

### LaunchTemplateInstanceMarketOptionsRequest

- Kind: structure
- The market (purchasing) option for the instances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MarketType` | [MarketType](shapes-7.md#markettype) | no |  | The market type. |
| `SpotOptions` | [LaunchTemplateSpotMarketOptionsRequest](shapes-10.md#launchtemplatespotmarketoptionsrequest) | no |  | The options for Spot Instances. |

### LaunchTemplateSpotMarketOptions

- Kind: structure
- The options for Spot Instances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxPrice` | string | no |  | The maximum hourly price you're willing to pay for a Spot Instance. We do not recommend using this parameter because it can lead to increased interruptions. If you do not specify this parameter, you will pay the current Spot price. If you do specify this parameter, it must be more than USD $0.001. Specifying a value below USD $0.001 will result in an `InvalidParameterValue` error message when the launch template is used to launch an instance. |
| `SpotInstanceType` | [SpotInstanceType](shapes-10.md#spotinstancetype) | no |  | The Spot Instance request type. |
| `BlockDurationMinutes` | integer | no |  | The required duration for the Spot Instances (also known as Spot blocks), in minutes. This value must be a multiple of 60 (60, 120, 180, 240, 300, or 360). |
| `ValidUntil` | timestamp | no |  | The end date of the request. For a one-time request, the request remains active until all instances launch, the request is canceled, or this date is reached. If the request is persistent, it remains active until it is canceled or this date and time is reached. |
| `InstanceInterruptionBehavior` | [InstanceInterruptionBehavior](shapes-4.md#instanceinterruptionbehavior) | no |  | The behavior when a Spot Instance is interrupted. |

### LaunchTemplateSpotMarketOptionsRequest

- Kind: structure
- The options for Spot Instances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxPrice` | string | no |  | The maximum hourly price you're willing to pay for a Spot Instance. We do not recommend using this parameter because it can lead to increased interruptions. If you do not specify this parameter, you will pay the current Spot price. If you do specify this parameter, it must be more than USD $0.001. Specifying a value below USD $0.001 will result in an `InvalidParameterValue` error message when the launch template is used to launch an instance.<br>Important:<br>If you specify a maximum price, your Spot Instances will be interrupted more frequently than if you do not specify this parameter. |
| `SpotInstanceType` | [SpotInstanceType](shapes-10.md#spotinstancetype) | no |  | The Spot Instance request type. |
| `BlockDurationMinutes` | integer | no |  | Deprecated. |
| `ValidUntil` | timestamp | no |  | The end date of the request, in UTC format (YYYY-MM-DDTHH:MM:SSZ). Supported only for persistent requests.<br>- For a persistent request, the request remains active until the `ValidUntil` date and time is reached. Otherwise, the request remains active until you cancel it.<br>- For a one-time request, `ValidUntil` is not supported. The request remains active until all instances launch or you cancel the request.<br>Default: 7 days from the current date |
| `InstanceInterruptionBehavior` | [InstanceInterruptionBehavior](shapes-4.md#instanceinterruptionbehavior) | no |  | The behavior when a Spot Instance is interrupted. The default is `terminate`. |

### ModifyTransitGatewayVpcAttachmentRequestOptions

- Kind: structure
- Describes the options for a VPC attachment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DnsSupport` | [DnsSupportValue](shapes-2.md#dnssupportvalue) | no |  | Enable or disable DNS support. The default is `enable`. |
| `SecurityGroupReferencingSupport` | [SecurityGroupReferencingSupportValue](shapes-10.md#securitygroupreferencingsupportvalue) | no |  | Enables you to reference a security group across VPCs attached to a transit gateway to simplify security group management.<br>This option is disabled by default.<br>For more information about security group referencing, see [Security group referencing](https://docs.aws.amazon.com/vpc/latest/tgw/tgw-vpc-attachments.html#vpc-attachment-security) in the Amazon Web Services Transit Gateways Guide. |
| `Ipv6Support` | [Ipv6SupportValue](shapes-6.md#ipv6supportvalue) | no |  | Specifies whether IPv6 support is enabled for the attachment. When enabled, the transit gateway network interface receives an IPv6 address. When you enable route propagation, IPv6 VPC CIDRs propagate to the transit gateway route tables. When disabled, the network interface does not receive an IPv6 address, and IPv6 routes do not propagate. The setting does not filter IPv6 traffic. |
| `ApplianceModeSupport` | [ApplianceModeSupportValue](shapes-1.md#appliancemodesupportvalue) | no |  | Enable or disable support for appliance mode. If enabled, a traffic flow between a source and destination uses the same Availability Zone for the VPC attachment for the lifetime of that flow. The default is `disable`. |

### PerformanceStatusSummary

- Kind: structure
- Provides a summary of the performance status check results for an instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [SummaryStatus](shapes-10.md#summarystatus) | no |  | The current status. |
| `ImpairedSince` | timestamp | no |  | The date and time when the performance status became impaired. |
| `Remediation` | string | no |  | The recommended action to remediate the impaired instance, if one is available. This value is returned only when the instance is impaired. |

### ProcessorInfo

- Kind: structure
- Describes the processor used by the instance type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SupportedArchitectures` | list<[ArchitectureType](shapes-1.md#architecturetype)> | no |  | The architectures supported by the instance type. |
| `SustainedClockSpeedInGhz` | double | no |  | The speed of the processor, in GHz. |
| `SupportedFeatures` | list<[SupportedAdditionalProcessorFeature](shapes-10.md#supportedadditionalprocessorfeature)> | no |  | Indicates whether the instance type supports AMD SEV-SNP. If the request returns `amd-sev-snp`, AMD SEV-SNP is supported. Otherwise, it is not supported. For more information, see [AMD SEV-SNP](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/sev-snp.html). |
| `Manufacturer` | string | no |  | The manufacturer of the processor. |

### ScanResultCondition

- Kind: structure
- The Amazon Inspector scan-result criteria that an AMI must meet to be allowed. The criteria can limit the highest finding severity. They can also limit, for each severity, the days since Amazon Inspector reported a fix as available.<br>The severity limit applies to all findings, whether or not a fix is available. The day limits for each severity apply only to findings that have a fix available. A scanned AMI that has no fix-available finding of a given severity meets that severity's day limit. AMIs that Amazon Inspector has not scanned are not allowed when you specify this condition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxDaysSinceLastFindingScan` | integer | no | range 0..2147483647 | The maximum number of days that have elapsed since Amazon Inspector last scanned the AMI. For example, a value of `7` allows AMIs that were scanned within the last 7 days. AMIs that Amazon Inspector has not scanned are not allowed.<br>Constraints: Minimum value of 0. Maximum value of 2147483647. |
| `MaximumSeverityLabel` | [SeverityLabel](shapes-10.md#severitylabel) | no |  | The maximum severity that an AMI's Amazon Inspector findings can have for the AMI to be allowed. Findings count whether or not a fix is available. For example, a value of `medium` allows AMIs whose highest severity is `informational`, `low`, or `medium`.<br>The valid values are the following Amazon Inspector severity levels, which correspond to CVSS score ranges:<br>- `informational` - CVSS score of 0.<br>- `low` - CVSS score of 0.1 to 3.9.<br>- `medium` - CVSS score of 4.0 to 6.9.<br>- `high` - CVSS score of 7.0 to 8.9.<br>- `critical` - CVSS score of 9.0 to 10.0.<br>For more information, see [Software package vulnerability severity](https://docs.aws.amazon.com/inspector/latest/user/findings-understanding-severity.html#findings-understanding-package-score) in the Amazon Inspector User Guide.<br>A scanned AMI that has no findings meets this limit.<br>AMIs that Amazon Inspector has not scanned are not allowed when you specify this condition. |
| `MaxDaysSinceInformationalFixAvailable` | integer | no | range 0..2147483647 | The maximum number of days since Amazon Inspector reported a fix as available for an `informational` severity finding on the AMI. For example, a value of `7` does not allow an AMI if Amazon Inspector reported such a fix more than 7 days ago.<br>A scanned AMI that has no `informational` severity finding with a fix available meets this limit. AMIs that Amazon Inspector has not scanned are not allowed.<br>Constraints: Minimum value of 0. Maximum value of 2147483647. |
| `MaxDaysSinceLowFixAvailable` | integer | no | range 0..2147483647 | The maximum number of days since Amazon Inspector reported a fix as available for a `low` severity finding on the AMI. For example, a value of `7` does not allow an AMI if Amazon Inspector reported such a fix more than 7 days ago.<br>A scanned AMI that has no `low` severity finding with a fix available meets this limit. AMIs that Amazon Inspector has not scanned are not allowed.<br>Constraints: Minimum value of 0. Maximum value of 2147483647. |
| `MaxDaysSinceMediumFixAvailable` | integer | no | range 0..2147483647 | The maximum number of days since Amazon Inspector reported a fix as available for a `medium` severity finding on the AMI. For example, a value of `7` does not allow an AMI if Amazon Inspector reported such a fix more than 7 days ago.<br>A scanned AMI that has no `medium` severity finding with a fix available meets this limit. AMIs that Amazon Inspector has not scanned are not allowed.<br>Constraints: Minimum value of 0. Maximum value of 2147483647. |
| `MaxDaysSinceHighFixAvailable` | integer | no | range 0..2147483647 | The maximum number of days since Amazon Inspector reported a fix as available for a `high` severity finding on the AMI. For example, a value of `7` does not allow an AMI if Amazon Inspector reported such a fix more than 7 days ago.<br>A scanned AMI that has no `high` severity finding with a fix available meets this limit. AMIs that Amazon Inspector has not scanned are not allowed.<br>Constraints: Minimum value of 0. Maximum value of 2147483647. |
| `MaxDaysSinceCriticalFixAvailable` | integer | no | range 0..2147483647 | The maximum number of days since Amazon Inspector reported a fix as available for a `critical` severity finding on the AMI. For example, a value of `7` does not allow an AMI if Amazon Inspector reported such a fix more than 7 days ago.<br>A scanned AMI that has no `critical` severity finding with a fix available meets this limit. AMIs that Amazon Inspector has not scanned are not allowed.<br>Constraints: Minimum value of 0. Maximum value of 2147483647. |

### ScanResultConditionRequest

- Kind: structure
- The Amazon Inspector scan-result criteria that an AMI must meet to be allowed. The criteria can limit the highest finding severity. They can also limit, for each severity, the days since Amazon Inspector reported a fix as available.<br>The severity limit applies to all findings, whether or not a fix is available. The day limits for each severity apply only to findings that have a fix available. A scanned AMI that has no fix-available finding of a given severity meets that severity's day limit. AMIs that Amazon Inspector has not scanned are not allowed when you specify this condition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxDaysSinceLastFindingScan` | integer | no | range 0..2147483647 | The maximum number of days that have elapsed since Amazon Inspector last scanned the AMI. For example, a value of `7` allows AMIs that were scanned within the last 7 days. AMIs that Amazon Inspector has not scanned are not allowed.<br>Constraints: Minimum value of 0. Maximum value of 2147483647. |
| `MaximumSeverityLabel` | [SeverityLabel](shapes-10.md#severitylabel) | no |  | The maximum severity that an AMI's Amazon Inspector findings can have for the AMI to be allowed. Findings count whether or not a fix is available. For example, a value of `medium` allows AMIs whose highest severity is `informational`, `low`, or `medium`.<br>The valid values are the following Amazon Inspector severity levels, which correspond to CVSS score ranges:<br>- `informational` - CVSS score of 0.<br>- `low` - CVSS score of 0.1 to 3.9.<br>- `medium` - CVSS score of 4.0 to 6.9.<br>- `high` - CVSS score of 7.0 to 8.9.<br>- `critical` - CVSS score of 9.0 to 10.0.<br>For more information, see [Software package vulnerability severity](https://docs.aws.amazon.com/inspector/latest/user/findings-understanding-severity.html#findings-understanding-package-score) in the Amazon Inspector User Guide.<br>A scanned AMI that has no findings meets this limit.<br>AMIs that Amazon Inspector has not scanned are not allowed when you specify this condition. |
| `MaxDaysSinceInformationalFixAvailable` | integer | no | range 0..2147483647 | The maximum number of days since Amazon Inspector reported a fix as available for an `informational` severity finding on the AMI. For example, a value of `7` does not allow an AMI if Amazon Inspector reported such a fix more than 7 days ago.<br>A scanned AMI that has no `informational` severity finding with a fix available meets this limit. AMIs that Amazon Inspector has not scanned are not allowed.<br>Constraints: Minimum value of 0. Maximum value of 2147483647. |
| `MaxDaysSinceLowFixAvailable` | integer | no | range 0..2147483647 | The maximum number of days since Amazon Inspector reported a fix as available for a `low` severity finding on the AMI. For example, a value of `7` does not allow an AMI if Amazon Inspector reported such a fix more than 7 days ago.<br>A scanned AMI that has no `low` severity finding with a fix available meets this limit. AMIs that Amazon Inspector has not scanned are not allowed.<br>Constraints: Minimum value of 0. Maximum value of 2147483647. |
| `MaxDaysSinceMediumFixAvailable` | integer | no | range 0..2147483647 | The maximum number of days since Amazon Inspector reported a fix as available for a `medium` severity finding on the AMI. For example, a value of `7` does not allow an AMI if Amazon Inspector reported such a fix more than 7 days ago.<br>A scanned AMI that has no `medium` severity finding with a fix available meets this limit. AMIs that Amazon Inspector has not scanned are not allowed.<br>Constraints: Minimum value of 0. Maximum value of 2147483647. |
| `MaxDaysSinceHighFixAvailable` | integer | no | range 0..2147483647 | The maximum number of days since Amazon Inspector reported a fix as available for a `high` severity finding on the AMI. For example, a value of `7` does not allow an AMI if Amazon Inspector reported such a fix more than 7 days ago.<br>A scanned AMI that has no `high` severity finding with a fix available meets this limit. AMIs that Amazon Inspector has not scanned are not allowed.<br>Constraints: Minimum value of 0. Maximum value of 2147483647. |
| `MaxDaysSinceCriticalFixAvailable` | integer | no | range 0..2147483647 | The maximum number of days since Amazon Inspector reported a fix as available for a `critical` severity finding on the AMI. For example, a value of `7` does not allow an AMI if Amazon Inspector reported such a fix more than 7 days ago.<br>A scanned AMI that has no `critical` severity finding with a fix available meets this limit. AMIs that Amazon Inspector has not scanned are not allowed.<br>Constraints: Minimum value of 0. Maximum value of 2147483647. |

### ScanResults

- Kind: structure
- The Amazon Inspector scan results for an AMI. This information is present only for AMIs that Amazon Inspector has scanned.<br>When you share an AMI with other accounts, organizations, or organizational units (OUs), or make it public, its scan results are available to the accounts that can use the AMI.<br>The fix-available dates are specific to the AMI. Each date reflects when a fix became available for a finding on that AMI, not when the vendor released the fix. As a result, a date can be later than the vendor's release date, and AMIs with the same vulnerability can have different dates.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HighestFindingSeverityLabel` | [SeverityLabel](shapes-10.md#severitylabel) | no |  | The highest severity among the AMI's Amazon Inspector findings, whether or not a fix is available.<br>The valid values are the following Amazon Inspector severity levels, which correspond to CVSS score ranges:<br>- `informational` - CVSS score of 0.<br>- `low` - CVSS score of 0.1 to 3.9.<br>- `medium` - CVSS score of 4.0 to 6.9.<br>- `high` - CVSS score of 7.0 to 8.9.<br>- `critical` - CVSS score of 9.0 to 10.0.<br>For more information, see [Software package vulnerability severity](https://docs.aws.amazon.com/inspector/latest/user/findings-understanding-severity.html#findings-understanding-package-score) in the Amazon Inspector User Guide.<br>This value is present only if the AMI has at least one finding. |
| `FindingScanDate` | timestamp | no |  | The date and time, in the ISO 8601 format in the UTC time zone (YYYY-MM-DDThh:mm:ss.sssZ), of the most recent Amazon Inspector scan of the AMI. |
| `InformationalFixAvailableSince` | timestamp | no |  | The earliest date and time, in the ISO 8601 format in the UTC time zone (YYYY-MM-DDThh:mm:ss.sssZ), at which Amazon Inspector reported a fix as available for an `informational` severity finding on the AMI. This value is present only if the AMI has at least one `informational` severity finding with a fix available. Amazon Inspector recomputes this value on each scan. |
| `LowFixAvailableSince` | timestamp | no |  | The earliest date and time, in the ISO 8601 format in the UTC time zone (YYYY-MM-DDThh:mm:ss.sssZ), at which Amazon Inspector reported a fix as available for a `low` severity finding on the AMI. This value is present only if the AMI has at least one `low` severity finding with a fix available. Amazon Inspector recomputes this value on each scan. |
| `MediumFixAvailableSince` | timestamp | no |  | The earliest date and time, in the ISO 8601 format in the UTC time zone (YYYY-MM-DDThh:mm:ss.sssZ), at which Amazon Inspector reported a fix as available for a `medium` severity finding on the AMI. This value is present only if the AMI has at least one `medium` severity finding with a fix available. Amazon Inspector recomputes this value on each scan. |
| `HighFixAvailableSince` | timestamp | no |  | The earliest date and time, in the ISO 8601 format in the UTC time zone (YYYY-MM-DDThh:mm:ss.sssZ), at which Amazon Inspector reported a fix as available for a `high` severity finding on the AMI. This value is present only if the AMI has at least one `high` severity finding with a fix available. Amazon Inspector recomputes this value on each scan. |
| `CriticalFixAvailableSince` | timestamp | no |  | The earliest date and time, in the ISO 8601 format in the UTC time zone (YYYY-MM-DDThh:mm:ss.sssZ), at which Amazon Inspector reported a fix as available for a `critical` severity finding on the AMI. This value is present only if the AMI has at least one `critical` severity finding with a fix available. Amazon Inspector recomputes this value on each scan. |

### SecondaryNetworkAclAddressType

- Kind: enum

| Value | Description |
|---|---|
| `ipv4` |  |
| `ipv6` |  |

### SecondaryNetworkAclAssociationState

- Kind: enum

| Value | Description |
|---|---|
| `create-in-progress` |  |
| `create-complete` |  |
| `create-failed` |  |
| `update-in-progress` |  |
| `update-complete` |  |
| `update-failed` |  |
| `delete-in-progress` |  |
| `delete-complete` |  |
| `delete-failed` |  |

### SecondaryNetworkAclEntry

- Kind: structure
- Describes an entry in a secondary network ACL.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecondaryNetworkAclId` | string | no |  | The ID of the secondary network ACL. |
| `RuleNumber` | integer | no |  | The rule number of the entry. Entries are evaluated in order, starting with the lowest rule number. |
| `Protocol` | integer | no |  | The protocol number that the entry applies to. |
| `PortRange` | [SecondaryNetworkAclEntryPortRange](shapes-10.md#secondarynetworkaclentryportrange) | no |  | The range of ports that the entry applies to. For a protocol other than TCP (protocol 6) or UDP (protocol 17), `from` and `to` are both `-1`. |
| `IcmpTypeCode` | [SecondaryNetworkAclEntryIcmpTypeCode](shapes-10.md#secondarynetworkaclentryicmptypecode) | no |  | The ICMP type and code that the entry applies to. Returned only for entries that specify the ICMP (protocol 1) or ICMPv6 (protocol 58) protocol. |
| `Ipv4CidrBlock` | string | no |  | The IPv4 CIDR block that the entry matches. |
| `Ipv6CidrBlock` | string | no |  | The IPv6 CIDR block that the entry matches. |
| `Direction` | [SecondaryNetworkAclEntryDirection](shapes-10.md#secondarynetworkaclentrydirection) | no |  | The direction of traffic that the entry applies to. |
| `Action` | [SecondaryNetworkAclEntryAction](shapes-10.md#secondarynetworkaclentryaction) | no |  | The action to take on traffic that matches the entry. |
| `OwnerId` | string | no |  | The ID of the Amazon Web Services account that owns the secondary network ACL. |

### SecondaryNetworkAclEntryAction

- Kind: enum

| Value | Description |
|---|---|
| `allow` |  |
| `deny` |  |

### SecondaryNetworkAclEntryDirection

- Kind: enum

| Value | Description |
|---|---|
| `ingress` |  |
| `egress` |  |

### SecondaryNetworkAclEntryIcmpTypeCode

- Kind: structure
- Describes the ICMP type and code that a secondary network ACL entry applies to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | integer | no |  | The ICMP code. `-1` indicates all codes for the ICMP type. |
| `Type` | integer | no |  | The ICMP type. `-1` indicates all types. |

### SecondaryNetworkAclEntryIcmpTypeCodeRequest

- Kind: structure
- Describes the ICMP type and code that a secondary network ACL entry applies to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | integer | no |  | The ICMP code. Specify `-1` for all codes for the ICMP type, or a code from 0 to 255. `Code` is required when you specify `IcmpTypeCode`. |
| `Type` | integer | no |  | The ICMP type. Specify `-1` for all types, or a type from 0 to 255. `Type` is required when you specify `IcmpTypeCode`. |

### SecondaryNetworkAclEntryKeyRequest

- Kind: structure
- Describes the direction and rule number that identify an entry in a secondary network ACL.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Direction` | [SecondaryNetworkAclEntryDirection](shapes-10.md#secondarynetworkaclentrydirection) | no |  | The direction of traffic that the entry applies to. |
| `RuleNumber` | integer | no |  | The rule number of the entry.<br>Constraints: Positive integer from 1 to 32766. |

### SecondaryNetworkAclEntryPortRange

- Kind: structure
- Describes a range of ports for a secondary network ACL entry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `From` | integer | no |  | The first port in the range, or `-1` (all ports) for a protocol other than TCP (protocol 6) or UDP (protocol 17). |
| `To` | integer | no |  | The last port in the range, or `-1` (all ports) for a protocol other than TCP (protocol 6) or UDP (protocol 17). |

### SecondaryNetworkAclEntryPortRangeRequest

- Kind: structure
- Describes a range of ports for a secondary network ACL entry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `From` | integer | no |  | The first port in the range. Valid values are from 0 to 65535. The value must be less than or equal to `To`. |
| `To` | integer | no |  | The last port in the range. Valid values are from 0 to 65535. |

### SecondaryNetworkAclEntryRequest

- Kind: structure
- Describes an entry to add to a secondary network ACL.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Action` | [SecondaryNetworkAclEntryAction](shapes-10.md#secondarynetworkaclentryaction) | no |  | The action to take on traffic that matches the entry. |
| `Direction` | [SecondaryNetworkAclEntryDirection](shapes-10.md#secondarynetworkaclentrydirection) | no |  | The direction of traffic that the entry applies to. |
| `IcmpTypeCode` | [SecondaryNetworkAclEntryIcmpTypeCodeRequest](shapes-10.md#secondarynetworkaclentryicmptypecoderequest) | no |  | The ICMP type and code that the entry applies to. An ICMP type and code is required for ICMP (protocol 1) and ICMPv6 (protocol 58), and isn't accepted for any other protocol. |
| `Ipv4CidrBlock` | string | no |  | The IPv4 CIDR block that the entry matches. You must specify either `Ipv4CidrBlock` or `Ipv6CidrBlock`, but not both, and it must match the address family of the secondary network ACL. |
| `Ipv6CidrBlock` | string | no |  | The IPv6 CIDR block that the entry matches. You must specify either `Ipv4CidrBlock` or `Ipv6CidrBlock`, but not both, and it must match the address family of the secondary network ACL. |
| `PortRange` | [SecondaryNetworkAclEntryPortRangeRequest](shapes-10.md#secondarynetworkaclentryportrangerequest) | no |  | The range of ports that the entry applies to. A port range is required for TCP (protocol 6) and UDP (protocol 17), and isn't accepted for any other protocol. |
| `Protocol` | integer | no |  | The protocol number that the entry applies to. Specify `-1` for all protocols, or a protocol number from 0 to 255. |
| `RuleNumber` | integer | no |  | The rule number of the entry. Entries are evaluated in order, starting with the lowest rule number.<br>Constraints: Positive integer from 1 to 32766. |

### SecondaryNetworkAclState

- Kind: enum

| Value | Description |
|---|---|
| `create-in-progress` |  |
| `create-complete` |  |
| `create-failed` |  |
| `update-in-progress` |  |
| `update-complete` |  |
| `update-failed` |  |
| `delete-in-progress` |  |
| `delete-complete` |  |
| `delete-failed` |  |

### SecondaryNetworkCidrBlockAssociationState

- Kind: enum

| Value | Description |
|---|---|
| `associating` |  |
| `associated` |  |
| `association-failed` |  |
| `disassociating` |  |
| `disassociated` |  |
| `disassociation-failed` |  |

### SecondaryNetworkIpv4CidrBlockAssociation

- Kind: structure
- Describes an IPv4 CIDR block associated with a secondary network.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssociationId` | string | no |  | The association ID for the IPv4 CIDR block. |
| `CidrBlock` | string | no |  | The IPv4 CIDR block. |
| `State` | [SecondaryNetworkCidrBlockAssociationState](shapes-10.md#secondarynetworkcidrblockassociationstate) | no |  | The state of the CIDR block association. |
| `StateReason` | string | no |  | The reason for the current state of the CIDR block association. |

### SecondaryNetworkState

- Kind: enum

| Value | Description |
|---|---|
| `create-in-progress` |  |
| `create-complete` |  |
| `create-failed` |  |
| `delete-in-progress` |  |
| `delete-complete` |  |
| `delete-failed` |  |

### SecondaryNetworkType

- Kind: enum

| Value | Description |
|---|---|
| `rdma` |  |
| `virtual-edge` |  |

### SecondaryNetworkVlanMode

- Kind: enum

| Value | Description |
|---|---|
| `access` |  |

### SecondarySubnetCidrBlockAssociationState

- Kind: enum

| Value | Description |
|---|---|
| `associating` |  |
| `associated` |  |
| `association-failed` |  |
| `disassociating` |  |
| `disassociated` |  |
| `disassociation-failed` |  |

### SecondarySubnetIpv4CidrBlockAssociation

- Kind: structure
- Describes an IPv4 CIDR block associated with a secondary subnet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssociationId` | string | no |  | The association ID for the IPv4 CIDR block. |
| `CidrBlock` | string | no |  | The IPv4 CIDR block. |
| `State` | [SecondarySubnetCidrBlockAssociationState](shapes-10.md#secondarysubnetcidrblockassociationstate) | no |  | The state of the CIDR block association. |
| `StateReason` | string | no |  | The reason for the current state of the CIDR block association. |

### SecondarySubnetIpv6CidrBlockAssociation

- Kind: structure
- Describes an IPv6 CIDR block associated with a secondary subnet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssociationId` | string | no |  | The association ID for the IPv6 CIDR block. |
| `Ipv6CidrBlock` | string | no |  | The IPv6 CIDR block. |
| `State` | [SecondarySubnetCidrBlockAssociationState](shapes-10.md#secondarysubnetcidrblockassociationstate) | no |  | The state of the CIDR block association. |
| `StateReason` | string | no |  | The reason for the current state of the CIDR block association. |

### SecondarySubnetState

- Kind: enum

| Value | Description |
|---|---|
| `create-in-progress` |  |
| `create-complete` |  |
| `create-failed` |  |
| `delete-in-progress` |  |
| `delete-complete` |  |
| `delete-failed` |  |

### SecureBlobAttributeValue

- Kind: structure
- Describes a value for a resource attribute that is a Base64-encoded binary data object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | blob | no | sensitive | The attribute value. |

### SecurityGroupIdentifier

- Kind: structure
- Describes a security group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupId` | string | no |  | The ID of the security group. |
| `GroupName` | string | no |  | The name of the security group. |

### SecurityGroupReference

- Kind: structure
- Describes a VPC with a security group that references your security group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupId` | string | no |  | The ID of your security group. |
| `ReferencingVpcId` | string | no |  | The ID of the VPC with the referencing security group. |
| `VpcPeeringConnectionId` | string | no |  | The ID of the VPC peering connection (if applicable). For more information about security group referencing for peering connections, see [Update your security groups to reference peer security groups](https://docs.aws.amazon.com/vpc/latest/peering/vpc-peering-security-groups.html) in the VPC Peering Guide. |
| `TransitGatewayId` | string | no |  | The ID of the transit gateway (if applicable). |

### SecurityGroupReferencingSupportValue

- Kind: enum

| Value | Description |
|---|---|
| `enable` |  |
| `disable` |  |

### SecurityGroupRuleDescription

- Kind: structure
- Describes the description of a security group rule.<br>You can use this when you want to update the security group rule description for either an inbound or outbound rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecurityGroupRuleId` | string | no |  | The ID of the security group rule. |
| `Description` | string | no |  | The description of the security group rule. |

### SecurityGroupRuleRequest

- Kind: structure
- Describes a security group rule.<br>You must specify exactly one of the following parameters, based on the rule type:<br>- CidrIpv4<br>- CidrIpv6<br>- PrefixListId<br>- ReferencedGroupId<br>Note:<br>Amazon Web Services [canonicalizes](https://en.wikipedia.org/wiki/Canonicalization) IPv4 and IPv6 CIDRs. For example, if you specify 100.68.0.18/18 for the CIDR block, Amazon Web Services canonicalizes the CIDR block to 100.68.0.0/18. Any subsequent DescribeSecurityGroups and DescribeSecurityGroupRules calls will return the canonicalized form of the CIDR block. Additionally, if you attempt to add another rule with the non-canonical form of the CIDR (such as 100.68.0.18/18) and there is already a rule for the canonicalized form of the CIDR block (such as 100.68.0.0/18), the API throws an duplicate rule error.<br>When you modify a rule, you cannot change the rule type. For example, if the rule uses an IPv4 address range, you must use `CidrIpv4` to specify a new IPv4 address range.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IpProtocol` | string | no |  | The IP protocol name (`tcp`, `udp`, `icmp`, `icmpv6`) or number (see [Protocol Numbers](http://www.iana.org/assignments/protocol-numbers/protocol-numbers.xhtml)).<br>Use `-1` to specify all protocols. |
| `FromPort` | integer | no |  | If the protocol is TCP or UDP, this is the start of the port range. If the protocol is ICMP or ICMPv6, this is the ICMP type or -1 (all ICMP types). |
| `ToPort` | integer | no |  | If the protocol is TCP or UDP, this is the end of the port range. If the protocol is ICMP or ICMPv6, this is the ICMP code or -1 (all ICMP codes). If the start port is -1 (all ICMP types), then the end port must be -1 (all ICMP codes). |
| `CidrIpv4` | string | no |  | The IPv4 CIDR range. To specify a single IPv4 address, use the /32 prefix length. |
| `CidrIpv6` | string | no |  | The IPv6 CIDR range. To specify a single IPv6 address, use the /128 prefix length. |
| `PrefixListId` | string | no |  | The ID of the prefix list. |
| `ReferencedGroupId` | string | no |  | The ID of the security group that is referenced in the security group rule. |
| `Description` | string | no |  | The description of the security group rule. |

### SecurityGroupRuleUpdate

- Kind: structure
- Describes an update to a security group rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecurityGroupRuleId` | string | yes |  | The ID of the security group rule. |
| `SecurityGroupRule` | [SecurityGroupRuleRequest](shapes-10.md#securitygrouprulerequest) | no |  | Information about the security group rule. |

### SecurityGroupVpcAssociation

- Kind: structure
- A security group association with a VPC that you made with [AssociateSecurityGroupVpc](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_AssociateSecurityGroupVpc.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupId` | string | no |  | The association's security group ID. |
| `VpcId` | string | no |  | The association's VPC ID. |
| `VpcOwnerId` | string | no |  | The Amazon Web Services account ID of the owner of the VPC. |
| `State` | [SecurityGroupVpcAssociationState](shapes-10.md#securitygroupvpcassociationstate) | no |  | The association's state. |
| `StateReason` | string | no |  | The association's state reason. |
| `GroupOwnerId` | string | no |  | The Amazon Web Services account ID of the owner of the security group. |

### SecurityGroupVpcAssociationState

- Kind: enum

| Value | Description |
|---|---|
| `associating` |  |
| `associated` |  |
| `association-failed` |  |
| `disassociating` |  |
| `disassociated` |  |
| `disassociation-failed` |  |

### SelfServicePortal

- Kind: enum

| Value | Description |
|---|---|
| `enabled` |  |
| `disabled` |  |

### ServiceConnectivityType

- Kind: enum

| Value | Description |
|---|---|
| `ipv4` |  |
| `ipv6` |  |

### ServiceLinkVirtualInterfaceConfigurationState

- Kind: enum

| Value | Description |
|---|---|
| `pending` |  |
| `available` |  |
| `deleting` |  |
| `deleted` |  |

### ServiceManaged

- Kind: enum

| Value | Description |
|---|---|
| `alb` |  |
| `nlb` |  |
| `rnat` |  |
| `rds` |  |
| `lambda-network-connector` |  |
| `igw-firewall` |  |

### ServiceState

- Kind: enum

| Value | Description |
|---|---|
| `Pending` |  |
| `Available` |  |
| `Deleting` |  |
| `Deleted` |  |
| `Failed` |  |

### ServiceType

- Kind: enum

| Value | Description |
|---|---|
| `Interface` |  |
| `Gateway` |  |
| `GatewayLoadBalancer` |  |

### ServiceTypeDetail

- Kind: structure
- Describes the type of service for a VPC endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceType` | [ServiceType](shapes-10.md#servicetype) | no |  | The type of service. |

### SeverityLabel

- Kind: enum

| Value | Description |
|---|---|
| `informational` |  |
| `low` |  |
| `medium` |  |
| `high` |  |
| `critical` |  |

### ShutdownBehavior

- Kind: enum

| Value | Description |
|---|---|
| `stop` |  |
| `terminate` |  |

### SlotDateTimeRangeRequest

- Kind: structure
- Describes the time period for a Scheduled Instance to start its first schedule. The time period must span less than one day.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EarliestTime` | timestamp | yes |  | The earliest date and time, in UTC, for the Scheduled Instance to start. |
| `LatestTime` | timestamp | yes |  | The latest date and time, in UTC, for the Scheduled Instance to start. This value must be later than or equal to the earliest date and at most three months in the future. |

### SlotStartTimeRangeRequest

- Kind: structure
- Describes the time period for a Scheduled Instance to start its first schedule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EarliestTime` | timestamp | no |  | The earliest date and time, in UTC, for the Scheduled Instance to start. |
| `LatestTime` | timestamp | no |  | The latest date and time, in UTC, for the Scheduled Instance to start. |

### SnapshotAttributeName

- Kind: enum

| Value | Description |
|---|---|
| `productCodes` |  |
| `createVolumePermission` |  |

### SnapshotBlockPublicAccessState

- Kind: enum

| Value | Description |
|---|---|
| `block-all-sharing` |  |
| `block-new-sharing` |  |
| `unblocked` |  |

### SnapshotLocationEnum

- Kind: enum

| Value | Description |
|---|---|
| `regional` |  |
| `local` |  |

### SnapshotRecycleBinInfo

- Kind: structure
- Information about a snapshot that is currently in the Recycle Bin.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnapshotId` | string | no |  | The ID of the snapshot. |
| `RecycleBinEnterTime` | timestamp | no |  | The date and time when the snapshot entered the Recycle Bin. |
| `RecycleBinExitTime` | timestamp | no |  | The date and time when the snapshot is to be permanently deleted from the Recycle Bin. |
| `Description` | string | no |  | The description for the snapshot. |
| `VolumeId` | string | no |  | The ID of the volume from which the snapshot was created. |

### SnapshotReturnCodes

- Kind: enum

| Value | Description |
|---|---|
| `success` |  |
| `skipped` |  |
| `missing-permissions` |  |
| `internal-error` |  |
| `client-error` |  |

### SnapshotState

- Kind: enum

| Value | Description |
|---|---|
| `pending` |  |
| `completed` |  |
| `error` |  |
| `recoverable` |  |
| `recovering` |  |

### SpotAllocationStrategy

- Kind: enum

| Value | Description |
|---|---|
| `lowest-price` |  |
| `diversified` |  |
| `capacity-optimized` |  |
| `capacity-optimized-prioritized` |  |
| `price-capacity-optimized` |  |

### SpotCapacityRebalance

- Kind: structure
- The Spot Instance replacement strategy to use when Amazon EC2 emits a signal that your Spot Instance is at an elevated risk of being interrupted. For more information, see [Capacity rebalancing](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/spot-fleet-capacity-rebalance.html) in the Amazon EC2 User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplacementStrategy` | [ReplacementStrategy](shapes-9.md#replacementstrategy) | no |  | The replacement strategy to use. Only available for fleets of type `maintain`.<br>`launch` - Spot Fleet launches a new replacement Spot Instance when a rebalance notification is emitted for an existing Spot Instance in the fleet. Spot Fleet does not terminate the instances that receive a rebalance notification. You can terminate the old instances, or you can leave them running. You are charged for all instances while they are running.<br>`launch-before-terminate` - Spot Fleet launches a new replacement Spot Instance when a rebalance notification is emitted for an existing Spot Instance in the fleet, and then, after a delay that you specify (in `TerminationDelay`), terminates the instances that received a rebalance notification. |
| `TerminationDelay` | integer | no |  | The amount of time (in seconds) that Amazon EC2 waits before terminating the old Spot Instance after launching a new replacement Spot Instance.<br>Required when `ReplacementStrategy` is set to `launch-before-terminate`.<br>Not valid when `ReplacementStrategy` is set to `launch`.<br>Valid values: Minimum value of `120` seconds. Maximum value of `7200` seconds. |

### SpotDatafeedSubscription

- Kind: structure
- Describes the data feed for a Spot Instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Bucket` | string | no |  | The name of the Amazon S3 bucket where the Spot Instance data feed is located. |
| `Fault` | [SpotInstanceStateFault](shapes-10.md#spotinstancestatefault) | no |  | The fault codes for the Spot Instance request, if any. |
| `OwnerId` | string | no |  | The Amazon Web Services account ID of the account. |
| `Prefix` | string | no |  | The prefix for the data feed files. |
| `State` | [DatafeedSubscriptionState](shapes-2.md#datafeedsubscriptionstate) | no |  | The state of the Spot Instance data feed subscription. |

### SpotFleetMonitoring

- Kind: structure
- Describes whether monitoring is enabled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | Enables monitoring for the instance.<br>Default: `false` |

### SpotInstanceInterruptionBehavior

- Kind: enum

| Value | Description |
|---|---|
| `hibernate` |  |
| `stop` |  |
| `terminate` |  |

### SpotInstanceState

- Kind: enum

| Value | Description |
|---|---|
| `open` |  |
| `active` |  |
| `closed` |  |
| `cancelled` |  |
| `failed` |  |
| `disabled` |  |

### SpotInstanceStateFault

- Kind: structure
- Describes a Spot Instance state change.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | string | no |  | The reason code for the Spot Instance state change. |
| `Message` | string | no |  | The message for the Spot Instance state change. |

### SpotInstanceStatus

- Kind: structure
- Describes the status of a Spot Instance request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | string | no |  | The status code. For a list of status codes, see [Spot request status codes](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/spot-request-status.html#spot-instance-request-status-understand) in the Amazon EC2 User Guide. |
| `Message` | string | no |  | The description for the status code. |
| `UpdateTime` | timestamp | no |  | The date and time of the most recent status update, in UTC format (for example, YYYY-MM-DDTHH:MM:SSZ). |

### SpotInstanceType

- Kind: enum

| Value | Description |
|---|---|
| `one-time` |  |
| `persistent` |  |

### SpotMaintenanceStrategies

- Kind: structure
- The strategies for managing your Spot Instances that are at an elevated risk of being interrupted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapacityRebalance` | [SpotCapacityRebalance](shapes-10.md#spotcapacityrebalance) | no |  | The Spot Instance replacement strategy to use when Amazon EC2 emits a signal that your Spot Instance is at an elevated risk of being interrupted. For more information, see [Capacity rebalancing](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/spot-fleet-capacity-rebalance.html) in the Amazon EC2 User Guide. |

### SpotMarketOptions

- Kind: structure
- The options for Spot Instances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxPrice` | string | no |  | The maximum hourly price that you're willing to pay for a Spot Instance. We do not recommend using this parameter because it can lead to increased interruptions. If you do not specify this parameter, you will pay the current Spot price.<br>Important:<br>If you specify a maximum price, your Spot Instances will be interrupted more frequently than if you do not specify this parameter.<br>If you specify a maximum price, it must be more than USD $0.001. Specifying a value below USD $0.001 will result in an `InvalidParameterValue` error message. |
| `SpotInstanceType` | [SpotInstanceType](shapes-10.md#spotinstancetype) | no |  | The Spot Instance request type. For [RunInstances](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_RunInstances), persistent Spot Instance requests are only supported when the instance interruption behavior is either `hibernate` or `stop`. |
| `BlockDurationMinutes` | integer | no |  | Deprecated. |
| `ValidUntil` | timestamp | no |  | The end date of the request, in UTC format (YYYY-MM-DDTHH:MM:SSZ). Supported only for persistent requests.<br>- For a persistent request, the request remains active until the `ValidUntil` date and time is reached. Otherwise, the request remains active until you cancel it.<br>- For a one-time request, `ValidUntil` is not supported. The request remains active until all instances launch or you cancel the request. |
| `InstanceInterruptionBehavior` | [InstanceInterruptionBehavior](shapes-4.md#instanceinterruptionbehavior) | no |  | The behavior when a Spot Instance is interrupted.<br>If `Configured` (for [`HibernationOptions`](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_HibernationOptionsRequest.html)) is set to `true`, the `InstanceInterruptionBehavior` parameter is automatically set to `hibernate`. If you set it to `stop` or `terminate`, you'll get an error.<br>If `Configured` (for [`HibernationOptions`](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_HibernationOptionsRequest.html)) is set to `false` or `null`, the `InstanceInterruptionBehavior` parameter is automatically set to `terminate`. You can also set it to `stop` or `hibernate`.<br>For more information, see [Interruption behavior](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/interruption-behavior.html) in the Amazon EC2 User Guide. |

### SpotOptions

- Kind: structure
- Describes the configuration of Spot Instances in an EC2 Fleet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AllocationStrategy` | [SpotAllocationStrategy](shapes-10.md#spotallocationstrategy) | no |  | The strategy that determines how to allocate the target Spot Instance capacity across the Spot Instance pools specified by the EC2 Fleet launch configuration. For more information, see [Allocation strategies for Spot Instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-fleet-allocation-strategy.html) in the Amazon EC2 User Guide.<br>price-capacity-optimized (recommended)<br>EC2 Fleet identifies the pools with the highest capacity availability for the number of instances that are launching. This means that we will request Spot Instances from the pools that we believe have the lowest chance of interruption in the near term. EC2 Fleet then requests Spot Instances from the lowest priced of these pools.<br>capacity-optimized<br>EC2 Fleet identifies the pools with the highest capacity availability for the number of instances that are launching. This means that we will request Spot Instances from the pools that we believe have the lowest chance of interruption in the near term. To give certain instance types a higher chance of launching first, use `capacity-optimized-prioritized`. Set a priority for each instance type by using the `Priority` parameter for `LaunchTemplateOverrides`. You can assign the same priority to different `LaunchTemplateOverrides`. EC2 implements the priorities on a best-effort basis, but optimizes for capacity first. `capacity-optimized-prioritized` is supported only if your EC2 Fleet uses a launch template. Note that if the On-Demand `AllocationStrategy` is set to `prioritized`, the same priority is applied when fulfilling On-Demand capacity.<br>diversified<br>EC2 Fleet requests instances from all of the Spot Instance pools that you specify.<br>lowest-price (not recommended)<br>Important:<br>We don't recommend the `lowest-price` allocation strategy because it has the highest risk of interruption for your Spot Instances.<br>EC2 Fleet requests instances from the lowest priced Spot Instance pool that has available capacity. If the lowest priced pool doesn't have available capacity, the Spot Instances come from the next lowest priced pool that has available capacity. If a pool runs out of capacity before fulfilling your desired capacity, EC2 Fleet will continue to fulfill your request by drawing from the next lowest priced pool. To ensure that your desired capacity is met, you might receive Spot Instances from several pools. Because this strategy only considers instance price and not capacity availability, it might lead to high interruption rates.<br>Default: `lowest-price` |
| `MaintenanceStrategies` | [FleetSpotMaintenanceStrategies](shapes-3.md#fleetspotmaintenancestrategies) | no |  | The strategies for managing your workloads on your Spot Instances that will be interrupted. Currently only the capacity rebalance strategy is available. |
| `InstanceInterruptionBehavior` | [SpotInstanceInterruptionBehavior](shapes-10.md#spotinstanceinterruptionbehavior) | no |  | The behavior when a Spot Instance is interrupted.<br>Default: `terminate` |
| `InstancePoolsToUseCount` | integer | no |  | The number of Spot pools across which to allocate your target Spot capacity. Supported only when `AllocationStrategy` is set to `lowest-price`. EC2 Fleet selects the cheapest Spot pools and evenly allocates your target Spot capacity across the number of Spot pools that you specify.<br>Note that EC2 Fleet attempts to draw Spot Instances from the number of pools that you specify on a best effort basis. If a pool runs out of Spot capacity before fulfilling your target capacity, EC2 Fleet will continue to fulfill your request by drawing from the next cheapest pool. To ensure that your target capacity is met, you might receive Spot Instances from more than the number of pools that you specified. Similarly, if most of the pools have no Spot capacity, you might receive your full target capacity from fewer than the number of pools that you specified. |
| `SingleInstanceType` | boolean | no |  | Indicates that the fleet uses a single instance type to launch all Spot Instances in the fleet.<br>Supported only for fleets of type `instant`. |
| `SingleAvailabilityZone` | boolean | no |  | Indicates that the fleet launches all Spot Instances into a single Availability Zone.<br>Supported only for fleets of type `instant`. |
| `MinTargetCapacity` | integer | no |  | The minimum target capacity for Spot Instances in the fleet. If this minimum capacity isn't reached, no instances are launched.<br>Constraints: Maximum value of `1000`. Supported only for fleets of type `instant`.<br>At least one of the following must be specified: `SingleAvailabilityZone` \| `SingleInstanceType` |
| `MaxTotalPrice` | string | no |  | The maximum amount per hour for Spot Instances that you're willing to pay. We do not recommend using this parameter because it can lead to increased interruptions. If you do not specify this parameter, you will pay the current Spot price.<br>Important:<br>If you specify a maximum price, your Spot Instances will be interrupted more frequently than if you do not specify this parameter.<br>Note:<br>If your fleet includes T instances that are configured as `unlimited`, and if their average CPU usage exceeds the baseline utilization, you will incur a charge for surplus credits. The `maxTotalPrice` does not account for surplus credits, and, if you use surplus credits, your final cost might be higher than what you specified for `maxTotalPrice`. For more information, see [Surplus credits can incur charges](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/burstable-performance-instances-unlimited-mode-concepts.html#unlimited-mode-surplus-credits) in the Amazon EC2 User Guide. |

### SpotOptionsRequest

- Kind: structure
- Describes the configuration of Spot Instances in an EC2 Fleet request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AllocationStrategy` | [SpotAllocationStrategy](shapes-10.md#spotallocationstrategy) | no |  | The strategy that determines how to allocate the target Spot Instance capacity across the Spot Instance pools specified by the EC2 Fleet launch configuration. For more information, see [Allocation strategies for Spot Instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-fleet-allocation-strategy.html) in the Amazon EC2 User Guide.<br>price-capacity-optimized (recommended)<br>EC2 Fleet identifies the pools with the highest capacity availability for the number of instances that are launching. This means that we will request Spot Instances from the pools that we believe have the lowest chance of interruption in the near term. EC2 Fleet then requests Spot Instances from the lowest priced of these pools.<br>capacity-optimized<br>EC2 Fleet identifies the pools with the highest capacity availability for the number of instances that are launching. This means that we will request Spot Instances from the pools that we believe have the lowest chance of interruption in the near term. To give certain instance types a higher chance of launching first, use `capacity-optimized-prioritized`. Set a priority for each instance type by using the `Priority` parameter for `LaunchTemplateOverrides`. You can assign the same priority to different `LaunchTemplateOverrides`. EC2 implements the priorities on a best-effort basis, but optimizes for capacity first. `capacity-optimized-prioritized` is supported only if your EC2 Fleet uses a launch template. Note that if the On-Demand `AllocationStrategy` is set to `prioritized`, the same priority is applied when fulfilling On-Demand capacity.<br>diversified<br>EC2 Fleet requests instances from all of the Spot Instance pools that you specify.<br>lowest-price (not recommended)<br>Important:<br>We don't recommend the `lowest-price` allocation strategy because it has the highest risk of interruption for your Spot Instances.<br>EC2 Fleet requests instances from the lowest priced Spot Instance pool that has available capacity. If the lowest priced pool doesn't have available capacity, the Spot Instances come from the next lowest priced pool that has available capacity. If a pool runs out of capacity before fulfilling your desired capacity, EC2 Fleet will continue to fulfill your request by drawing from the next lowest priced pool. To ensure that your desired capacity is met, you might receive Spot Instances from several pools. Because this strategy only considers instance price and not capacity availability, it might lead to high interruption rates.<br>Default: `lowest-price` |
| `MaintenanceStrategies` | [FleetSpotMaintenanceStrategiesRequest](shapes-3.md#fleetspotmaintenancestrategiesrequest) | no |  | The strategies for managing your Spot Instances that are at an elevated risk of being interrupted. |
| `InstanceInterruptionBehavior` | [SpotInstanceInterruptionBehavior](shapes-10.md#spotinstanceinterruptionbehavior) | no |  | The behavior when a Spot Instance is interrupted.<br>Default: `terminate` |
| `InstancePoolsToUseCount` | integer | no |  | The number of Spot pools across which to allocate your target Spot capacity. Supported only when Spot `AllocationStrategy` is set to `lowest-price`. EC2 Fleet selects the cheapest Spot pools and evenly allocates your target Spot capacity across the number of Spot pools that you specify.<br>Note that EC2 Fleet attempts to draw Spot Instances from the number of pools that you specify on a best effort basis. If a pool runs out of Spot capacity before fulfilling your target capacity, EC2 Fleet will continue to fulfill your request by drawing from the next cheapest pool. To ensure that your target capacity is met, you might receive Spot Instances from more than the number of pools that you specified. Similarly, if most of the pools have no Spot capacity, you might receive your full target capacity from fewer than the number of pools that you specified. |
| `SingleInstanceType` | boolean | no |  | Indicates that the fleet uses a single instance type to launch all Spot Instances in the fleet.<br>Supported only for fleets of type `instant`. |
| `SingleAvailabilityZone` | boolean | no |  | Indicates that the fleet launches all Spot Instances into a single Availability Zone.<br>Supported only for fleets of type `instant`. |
| `MinTargetCapacity` | integer | no |  | The minimum target capacity for Spot Instances in the fleet. If this minimum capacity isn't reached, no instances are launched.<br>Constraints: Maximum value of `1000`. Supported only for fleets of type `instant`.<br>At least one of the following must be specified: `SingleAvailabilityZone` \| `SingleInstanceType` |
| `MaxTotalPrice` | string | no |  | The maximum amount per hour for Spot Instances that you're willing to pay. We do not recommend using this parameter because it can lead to increased interruptions. If you do not specify this parameter, you will pay the current Spot price.<br>Important:<br>If you specify a maximum price, your Spot Instances will be interrupted more frequently than if you do not specify this parameter.<br>Note:<br>If your fleet includes T instances that are configured as `unlimited`, and if their average CPU usage exceeds the baseline utilization, you will incur a charge for surplus credits. The `MaxTotalPrice` does not account for surplus credits, and, if you use surplus credits, your final cost might be higher than what you specified for `MaxTotalPrice`. For more information, see [Surplus credits can incur charges](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/burstable-performance-instances-unlimited-mode-concepts.html#unlimited-mode-surplus-credits) in the Amazon EC2 User Guide. |

### SpotPlacementScore

- Kind: structure
- The Spot placement score for this Region or Availability Zone. The score is calculated based on the assumption that the `capacity-optimized` allocation strategy is used and that all of the Availability Zones in the Region can be used.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Region` | string | no |  | The Region. |
| `AvailabilityZoneId` | string | no |  | The Availability Zone. |
| `Score` | integer | no |  | The placement score, on a scale from `1` to `10`. A score of `10` indicates that your Spot request is highly likely to succeed in this Region or Availability Zone. A score of `1` indicates that your Spot request is not likely to succeed. |

### SpotPrice

- Kind: structure
- The maximum price per unit hour that you are willing to pay for a Spot Instance. We do not recommend using this parameter because it can lead to increased interruptions. If you do not specify this parameter, you will pay the current Spot price.<br>Important:<br>If you specify a maximum price, your instances will be interrupted more frequently than if you do not specify this parameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityZone` | string | no |  | The Availability Zone. |
| `AvailabilityZoneId` | string | no |  | The ID of the Availability Zone. |
| `InstanceType` | [InstanceType](shapes-5.md#instancetype) | no |  | The instance type. |
| `ProductDescription` | [RIProductDescription](shapes-8.md#riproductdescription) | no |  | A general description of the AMI. |
| `SpotPrice` | string | no |  | The maximum price per unit hour that you are willing to pay for a Spot Instance. We do not recommend using this parameter because it can lead to increased interruptions. If you do not specify this parameter, you will pay the current Spot price.<br>Important:<br>If you specify a maximum price, your instances will be interrupted more frequently than if you do not specify this parameter. |
| `Timestamp` | timestamp | no |  | The date and time the request was created, in UTC format (for example, YYYY-MM-DDTHH:MM:SSZ). |

### SpreadLevel

- Kind: enum

| Value | Description |
|---|---|
| `host` |  |
| `rack` |  |

### SqlServerLicenseUsage

- Kind: enum

| Value | Description |
|---|---|
| `full` |  |
| `waived` |  |

### State

- Kind: enum

| Value | Description |
|---|---|
| `PendingAcceptance` |  |
| `Pending` |  |
| `Available` |  |
| `Deleting` |  |
| `Deleted` |  |
| `Rejected` |  |
| `Failed` |  |
| `Expired` |  |
| `Partial` |  |

### StateReason

- Kind: structure
- Describes a state change.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | string | no |  | The reason code for the state change. |
| `Message` | string | no |  | The message for the state change.<br>- `Server.InsufficientInstanceCapacity`: There was insufficient capacity available to satisfy the launch request.<br>- `Server.InternalError`: An internal error caused the instance to terminate during launch.<br>- `Server.ScheduledStop`: The instance was stopped due to a scheduled retirement.<br>- `Server.SpotInstanceShutdown`: The instance was stopped because the number of Spot requests with a maximum price equal to or higher than the Spot price exceeded available capacity or because of an increase in the Spot price.<br>- `Server.SpotInstanceTermination`: The instance was terminated because the number of Spot requests with a maximum price equal to or higher than the Spot price exceeded available capacity or because of an increase in the Spot price.<br>- `Client.InstanceInitiatedShutdown`: The instance was shut down from the operating system of the instance.<br>- `Client.InstanceTerminated`: The instance was terminated or rebooted during AMI creation.<br>- `Client.InternalError`: A client error caused the instance to terminate during launch.<br>- `Client.InvalidSnapshot.NotFound`: The specified snapshot was not found.<br>- `Client.UserInitiatedHibernate`: Hibernation was initiated on the instance.<br>- `Client.UserInitiatedShutdown`: The instance was shut down using the Amazon EC2 API.<br>- `Client.VolumeLimitExceeded`: The limit on the number of EBS volumes or total storage was exceeded. Decrease usage or request an increase in your account limits. |

### StaticSourcesSupportValue

- Kind: enum

| Value | Description |
|---|---|
| `enable` |  |
| `disable` |  |

### StatisticType

- Kind: enum

| Value | Description |
|---|---|
| `p50` |  |

### Status

- Kind: enum

| Value | Description |
|---|---|
| `MoveInProgress` |  |
| `InVpc` |  |
| `InClassic` |  |

### StatusName

- Kind: enum

| Value | Description |
|---|---|
| `reachability` |  |

### StatusType

- Kind: enum

| Value | Description |
|---|---|
| `passed` |  |
| `failed` |  |
| `insufficient-data` |  |
| `initializing` |  |

### Storage

- Kind: structure
- Describes the storage location for an instance store-backed AMI.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3` | [S3Storage](shapes-9.md#s3storage) | no |  | An Amazon S3 storage location. |

### StorageLocation

- Kind: structure
- Describes a storage location in Amazon S3.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Bucket` | string | no |  | The name of the S3 bucket. |
| `Key` | string | no |  | The key. |

### StorageTier

- Kind: enum

| Value | Description |
|---|---|
| `archive` |  |
| `standard` |  |

### StoreImageTaskResult

- Kind: structure
- The information about the AMI store task, including the progress of the task.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AmiId` | string | no |  | The ID of the AMI that is being stored. |
| `TaskStartTime` | timestamp | no |  | The time the task started. |
| `Bucket` | string | no |  | The name of the Amazon S3 bucket that contains the stored AMI object. |
| `S3objectKey` | string | no |  | The name of the stored AMI object in the bucket. |
| `ProgressPercentage` | integer | no |  | The progress of the task as a percentage. |
| `StoreTaskState` | string | no |  | The state of the store task (`InProgress`, `Completed`, or `Failed`). |
| `StoreTaskFailureReason` | string | no |  | If the tasks fails, the reason for the failure is returned. If the task succeeds, `null` is returned. |

### SubnetCidrBlockState

- Kind: structure
- Describes the state of a CIDR block.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `State` | [SubnetCidrBlockStateCode](shapes-10.md#subnetcidrblockstatecode) | no |  | The state of a CIDR block. |
| `StatusMessage` | string | no |  | A message about the status of the CIDR block, if applicable. |

### SubnetCidrBlockStateCode

- Kind: enum

| Value | Description |
|---|---|
| `associating` |  |
| `associated` |  |
| `disassociating` |  |
| `disassociated` |  |
| `failing` |  |
| `failed` |  |

### SubnetCidrReservationType

- Kind: enum

| Value | Description |
|---|---|
| `prefix` |  |
| `explicit` |  |

### SubnetConfiguration

- Kind: structure
- Describes the configuration of a subnet for a VPC endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubnetId` | string | no |  | The ID of the subnet. |
| `Ipv4` | string | no |  | The IPv4 address to assign to the endpoint network interface in the subnet. You must provide an IPv4 address if the VPC endpoint supports IPv4.<br>If you specify an IPv4 address when modifying a VPC endpoint, we replace the existing endpoint network interface with a new endpoint network interface with this IP address. This process temporarily disconnects the subnet and the VPC endpoint. |
| `Ipv6` | string | no |  | The IPv6 address to assign to the endpoint network interface in the subnet. You must provide an IPv6 address if the VPC endpoint supports IPv6.<br>If you specify an IPv6 address when modifying a VPC endpoint, we replace the existing endpoint network interface with a new endpoint network interface with this IP address. This process temporarily disconnects the subnet and the VPC endpoint. |

### SubnetIpPrefixes

- Kind: structure
- Prefixes of the subnet IP.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubnetId` | string | no |  | ID of the subnet. |
| `IpPrefixes` | list<string> | no |  | Array of SubnetIpPrefixes objects. |

### SubnetIpv6CidrBlockAssociation

- Kind: structure
- Describes an association between a subnet and an IPv6 CIDR block.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssociationId` | string | no |  | The ID of the association. |
| `Ipv6CidrBlock` | string | no |  | The IPv6 CIDR block. |
| `Ipv6CidrBlockState` | [SubnetCidrBlockState](shapes-10.md#subnetcidrblockstate) | no |  | The state of the CIDR block. |
| `Ipv6AddressAttribute` | [Ipv6AddressAttribute](shapes-6.md#ipv6addressattribute) | no |  | Public IPv6 addresses are those advertised on the internet from Amazon Web Services. Private IP addresses are not and cannot be advertised on the internet from Amazon Web Services. |
| `IpSource` | [IpSource](shapes-6.md#ipsource) | no |  | The source that allocated the IP address space. `byoip` or `amazon` indicates public IP address space allocated by Amazon or space that you have allocated with Bring your own IP (BYOIP). `none` indicates private space. |

### SubnetState

- Kind: enum

| Value | Description |
|---|---|
| `pending` |  |
| `available` |  |
| `unavailable` |  |
| `failed` |  |
| `failed-insufficient-capacity` |  |

### Subscription

- Kind: structure
- Describes an Infrastructure Performance subscription.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Source` | string | no |  | The Region or Availability Zone that's the source for the subscription. For example, `us-east-1`. |
| `Destination` | string | no |  | The Region or Availability Zone that's the target for the subscription. For example, `eu-west-1`. |
| `Metric` | [MetricType](shapes-7.md#metrictype) | no |  | The metric used for the subscription. |
| `Statistic` | [StatisticType](shapes-10.md#statistictype) | no |  | The statistic used for the subscription. |
| `Period` | [PeriodType](shapes-8.md#periodtype) | no |  | The data aggregation time for the subscription. |

### SuccessfulAssociationResponseObject

- Kind: structure
- Describes a successful application status check association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationStatusCheckId` | string | no |  | The ID of the application status check. |
| `AssociationType` | string | no |  | The type of association. Valid values: `EC2TAG` and `INSTANCE_ID`. |
| `AssociationValue` | string | no |  | The association value. For `EC2TAG`, the value is formatted as `key=value`. For `INSTANCE_ID`, the value is the instance ID. |

### SuccessfulInstanceCreditSpecificationItem

- Kind: structure
- Describes the burstable performance instance whose credit option for CPU usage was successfully modified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceId` | string | no |  | The ID of the instance. |

### SuccessfulQueuedPurchaseDeletion

- Kind: structure
- Describes a Reserved Instance whose queued purchase was successfully deleted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReservedInstancesId` | string | no |  | The ID of the Reserved Instance. |

### SuccessfulSuppressionResponseObject

- Kind: structure
- Describes a successful application status check suppression.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceId` | string | no |  | The ID of the instance. |
| `SuppressAt` | timestamp | no |  | The date and time when suppression started. |
| `ResumeAt` | timestamp | no |  | The date and time when suppression ends and health checks resume. |

### SummaryStatus

- Kind: enum

| Value | Description |
|---|---|
| `ok` |  |
| `impaired` |  |
| `insufficient-data` |  |
| `not-applicable` |  |
| `initializing` |  |

### SupportabilityMarketType

- Kind: enum

| Value | Description |
|---|---|
| `on-demand` |  |
| `spot` |  |

### SupportabilityScore

- Kind: enum

| Value | Description |
|---|---|
| `high` |  |
| `medium` |  |
| `low` |  |
| `unsupported` |  |

### SupportedAdditionalProcessorFeature

- Kind: enum

| Value | Description |
|---|---|
| `amd-sev-snp` |  |
| `nested-virtualization` |  |

### SupportedRegionDetail

- Kind: structure
- Describes a supported Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Region` | string | no |  | The Region code. |
| `ServiceState` | string | no |  | The service state. The possible values are `Pending`, `Available`, `Deleting`, `Deleted`, `Failed`, and `Closed`. |

### Tag

- Kind: structure
- Describes a tag.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no |  | The key of the tag.<br>Constraints: Tag keys are case-sensitive and accept a maximum of 127 Unicode characters. May not begin with `aws:`. |
| `Value` | string | no |  | The value of the tag.<br>Constraints: Tag values are case-sensitive and accept a maximum of 256 Unicode characters. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/ec2/service/2016-11-15/ec2-2016-11-15.json (api-models-aws commit `2db75858fb106a3570a7f936172e785c7b2f12c1`, 2026-12-23).
- Deprecated: members of the data type `LaunchTemplateSpotMarketOptionsRequest`: the model description of `BlockDurationMinutes` says "Deprecated.".
- Deprecated: members of the data type `SpotMarketOptions`: the model description of `BlockDurationMinutes` says "Deprecated.".

## Related

- [README](README.md)
