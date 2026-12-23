---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/ec2/service/2016-11-15/ec2-2016-11-15.json
---

# Amazon Elastic Compute Cloud data types (ec2) (part 7/15)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `ec2`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/ec2/service/2016-11-15/ec2-2016-11-15.json#L111689-L111699 (shape `MetricType`, lines 111689-111699 of the model file, verbatim):

```json
    "com.amazonaws.ec2#MetricType": {
      "type": "enum",
      "members": {
        "aggregate_latency": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "aggregate-latency"
          }
        }
      }
    },
```

## Options / Props

### CpuOptions

- Kind: structure
- The CPU options for the instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CoreCount` | integer | no |  | The number of CPU cores for the instance. |
| `ThreadsPerCore` | integer | no |  | The number of threads per CPU core. |
| `AmdSevSnp` | [AmdSevSnpSpecification](shapes-1.md#amdsevsnpspecification) | no |  | Indicates whether the instance is enabled for AMD SEV-SNP. For more information, see [AMD SEV-SNP](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/sev-snp.html). |
| `NestedVirtualization` | [NestedVirtualizationSpecification](shapes-7.md#nestedvirtualizationspecification) | no |  | Indicates whether the instance is enabled for nested virtualization. |

### CpuOptionsRequest

- Kind: structure
- The CPU options for the instance. Both the core count and threads per core must be specified in the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CoreCount` | integer | no |  | The number of CPU cores for the instance. |
| `ThreadsPerCore` | integer | no |  | The number of threads per CPU core. To disable multithreading for the instance, specify a value of `1`. Otherwise, specify the default value of `2`. |
| `AmdSevSnp` | [AmdSevSnpSpecification](shapes-1.md#amdsevsnpspecification) | no |  | Indicates whether to enable the instance for AMD SEV-SNP. AMD SEV-SNP is supported with M6a, R6a, and C6a instance types only. For more information, see [AMD SEV-SNP](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/sev-snp.html). |
| `NestedVirtualization` | [NestedVirtualizationSpecification](shapes-7.md#nestedvirtualizationspecification) | no |  | Indicates whether to enable the instance for nested virtualization. Nested virtualization is supported only on 8th generation Intel-based instance types (c8i, m8i, r8i, and their flex variants). When nested virtualization is enabled, Virtual Secure Mode (VSM) is automatically disabled for the instance. |

### CreatePeeringConnectionOptionsRequest

- Kind: structure
- The VPC peering connection options to apply to the requester VPC when you create a VPC peering connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AllowMultipathResilience` | boolean | no |  | Specifies whether you allow multipath resilience for the requester VPC. Multipath resilience is supported only for inter-Region VPC peering connections between supported Regions. It takes effect only when both the requester and the accepter allow it. Accepting the VPC peering connection request also allows multipath resilience for the accepter VPC. If you don't specify this parameter, the default is `false`. |
| `MultipathResilienceMode` | [MultipathResilienceMode](shapes-7.md#multipathresiliencemode) | no |  | The multipath resilience mode. You can specify this parameter only if `AllowMultipathResilience` is `true`.<br>The following value is valid:<br>- `always-on` – Replicates traffic across multiple network paths while multipath resilience is in effect.<br>If `AllowMultipathResilience` is `true` and you don't specify a mode, the default is `always-on`. |

### FlexCostAllocationPolicyAssociationDescription

- Kind: structure
- Describes an association between a flex cost allocation policy and a network resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FcaPolicyAssociationId` | string | no | length 27..27; pattern `^fcapassoc-[a-f0-9]{17}$` | The ID of the policy association. |
| `FcaPolicyId` | string | no | length 22..22; pattern `^fcap-[a-f0-9]{17}$` | The ID of the policy. |
| `NetworkResourceId` | string | no |  | The ID of the associated network resource. |
| `OwnerAccount` | string | no |  | The ID of the account that owns the association. |
| `AssociatedAt` | timestamp | no |  | The date and time when the association was created. |
| `ExpectedEffectiveAt` | timestamp | no |  | The date and time when the association is expected to apply to network traffic. |
| `AssociationMode` | [FlexCostAllocationAssociationMode](shapes-3.md#flexcostallocationassociationmode) | no |  | The mode of the association. Valid values:<br>- `direct` - The policy is associated with specific resources by resource ID.<br>- `scope` - The policy is associated with a scope of resources in an account, Amazon VPC, or subnet. |
| `ManagedBy` | [ManagedBy](shapes-7.md#managedby) | no |  | The entity that manages the association. Valid values are:<br>- `account` - The account that owns the association created it.<br>- `declarative-policy` - An Amazon Web Services Organizations declarative policy created the association. You can't remove the association. |

### InstanceCount

- Kind: structure
- Describes a Reserved Instance listing state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceCount` | integer | no |  | The number of listed Reserved Instances in the state specified by the `state`. |
| `State` | [ListingState](shapes-7.md#listingstate) | no |  | The states of the listed Reserved Instances. |

### InstanceMetadataDefaultsResponse

- Kind: structure
- The default instance metadata service (IMDS) settings that were set at the account level in the specified Amazon Web Services Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HttpTokens` | [HttpTokensState](shapes-4.md#httptokensstate) | no |  | Indicates whether IMDSv2 is required.<br>- `optional` – IMDSv2 is optional, which means that you can use either IMDSv2 or IMDSv1.<br>- `required` – IMDSv2 is required, which means that IMDSv1 is disabled, and you must use IMDSv2. |
| `HttpPutResponseHopLimit` | integer | no |  | The maximum number of hops that the metadata token can travel. |
| `HttpEndpoint` | [InstanceMetadataEndpointState](shapes-4.md#instancemetadataendpointstate) | no |  | Indicates whether the IMDS endpoint for an instance is enabled or disabled. When disabled, the instance metadata can't be accessed. |
| `InstanceMetadataTags` | [InstanceMetadataTagsState](shapes-4.md#instancemetadatatagsstate) | no |  | Indicates whether access to instance tags from the instance metadata is enabled or disabled. For more information, see [View tags for your EC2 instances using instance metadata](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/work-with-tags-in-IMDS.html) in the Amazon EC2 User Guide. |
| `ManagedBy` | [ManagedBy](shapes-7.md#managedby) | no |  | The entity that manages the IMDS default settings. Possible values include:<br>- `account` - The IMDS default settings are managed by the account.<br>- `declarative-policy` - The IMDS default settings are managed by a declarative policy and can't be modified by the account. |
| `ManagedExceptionMessage` | string | no |  | The customized exception message that is specified in the declarative policy. |
| `HttpTokensEnforced` | [HttpTokensEnforcedState](shapes-4.md#httptokensenforcedstate) | no |  | Indicates whether to enforce the requirement of IMDSv2 on an instance at the time of launch. When enforcement is enabled, the instance can't launch unless IMDSv2 (`HttpTokens`) is set to `required`. |

### InstanceMonitoring

- Kind: structure
- Describes the monitoring of an instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceId` | string | no |  | The ID of the instance. |
| `Monitoring` | [Monitoring](shapes-7.md#monitoring) | no |  | The monitoring for the instance. |

### InstanceTypeOffering

- Kind: structure
- The instance types offered.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceType` | [InstanceType](shapes-5.md#instancetype) | no |  | The instance type. For more information, see [Instance types](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-types.html) in the Amazon EC2 User Guide. |
| `LocationType` | [LocationType](shapes-7.md#locationtype) | no |  | The location type. |
| `Location` | string | no |  | The identifier for the location. This depends on the location type. For example, if the location type is `region`, the location is the Region code (for example, `us-east-2`.) |

### LaunchTemplateCpuOptions

- Kind: structure
- The CPU options for the instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CoreCount` | integer | no |  | The number of CPU cores for the instance. |
| `ThreadsPerCore` | integer | no |  | The number of threads per CPU core. |
| `AmdSevSnp` | [AmdSevSnpSpecification](shapes-1.md#amdsevsnpspecification) | no |  | Indicates whether the instance is enabled for AMD SEV-SNP. For more information, see [AMD SEV-SNP for Amazon EC2 instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/sev-snp.html). |
| `NestedVirtualization` | [NestedVirtualizationSpecification](shapes-7.md#nestedvirtualizationspecification) | no |  | Indicates whether the instance is enabled for nested virtualization. |

### LaunchTemplateCpuOptionsRequest

- Kind: structure
- The CPU options for the instance. Both the core count and threads per core must be specified in the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CoreCount` | integer | no |  | The number of CPU cores for the instance. |
| `ThreadsPerCore` | integer | no |  | The number of threads per CPU core. To disable multithreading for the instance, specify a value of `1`. Otherwise, specify the default value of `2`. |
| `AmdSevSnp` | [AmdSevSnpSpecification](shapes-1.md#amdsevsnpspecification) | no |  | Indicates whether to enable the instance for AMD SEV-SNP. AMD SEV-SNP is supported with M6a, R6a, and C6a instance types only. For more information, see [AMD SEV-SNP for Amazon EC2 instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/sev-snp.html). |
| `NestedVirtualization` | [NestedVirtualizationSpecification](shapes-7.md#nestedvirtualizationspecification) | no |  | Indicates whether to enable the instance for nested virtualization. Nested virtualization is supported only on 8th generation Intel-based instance types (c8i, m8i, r8i, and their flex variants). When nested virtualization is enabled, Virtual Secure Mode (VSM) is automatically disabled for the instance. |

### LaunchTemplateHibernationOptions

- Kind: structure
- Indicates whether an instance is configured for hibernation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Configured` | boolean | no |  | If this parameter is set to `true`, the instance is enabled for hibernation; otherwise, it is not enabled for hibernation. |

### LaunchTemplateHibernationOptionsRequest

- Kind: structure
- Indicates whether the instance is configured for hibernation. This parameter is valid only if the instance meets the [hibernation prerequisites](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/hibernating-prerequisites.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Configured` | boolean | no |  | If you set this parameter to `true`, the instance is enabled for hibernation.<br>Default: `false` |

### LaunchTemplateHttpTokensState

- Kind: enum

| Value | Description |
|---|---|
| `optional` |  |
| `required` |  |

### LaunchTemplateIamInstanceProfileSpecification

- Kind: structure
- Describes an IAM instance profile.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no |  | The Amazon Resource Name (ARN) of the instance profile. |
| `Name` | string | no |  | The name of the instance profile. |

### LaunchTemplateIamInstanceProfileSpecificationRequest

- Kind: structure
- An IAM instance profile.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no |  | The Amazon Resource Name (ARN) of the instance profile. |
| `Name` | string | no |  | The name of the instance profile. |

### LaunchTemplateInstanceMaintenanceOptions

- Kind: structure
- The maintenance options of your instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoRecovery` | [LaunchTemplateAutoRecoveryState](shapes-6.md#launchtemplateautorecoverystate) | no |  | Disables the automatic recovery behavior of your instance or sets it to default. |

### LaunchTemplateInstanceMaintenanceOptionsRequest

- Kind: structure
- The maintenance options of your instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoRecovery` | [LaunchTemplateAutoRecoveryState](shapes-6.md#launchtemplateautorecoverystate) | no |  | Disables the automatic recovery behavior of your instance or sets it to default. For more information, see [Simplified automatic recovery](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-recover.html#instance-configuration-recovery). |

### LaunchTemplateInstanceMetadataEndpointState

- Kind: enum

| Value | Description |
|---|---|
| `disabled` |  |
| `enabled` |  |

### LaunchTemplateInstanceMetadataOptions

- Kind: structure
- The metadata options for the instance. For more information, see [Use instance metadata to manage your EC2 instance](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-metadata.html) in the Amazon EC2 User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `State` | [LaunchTemplateInstanceMetadataOptionsState](shapes-7.md#launchtemplateinstancemetadataoptionsstate) | no |  | The state of the metadata option changes.<br>`pending` - The metadata options are being updated and the instance is not ready to process metadata traffic with the new selection.<br>`applied` - The metadata options have been successfully applied on the instance. |
| `HttpTokens` | [LaunchTemplateHttpTokensState](shapes-7.md#launchtemplatehttptokensstate) | no |  | Indicates whether IMDSv2 is required.<br>- `optional` - IMDSv2 is optional. You can choose whether to send a session token in your instance metadata retrieval requests. If you retrieve IAM role credentials without a session token, you receive the IMDSv1 role credentials. If you retrieve IAM role credentials using a valid session token, you receive the IMDSv2 role credentials.<br>- `required` - IMDSv2 is required. You must send a session token in your instance metadata retrieval requests. With this option, retrieving the IAM role credentials always returns IMDSv2 credentials; IMDSv1 credentials are not available. |
| `HttpPutResponseHopLimit` | integer | no |  | The desired HTTP PUT response hop limit for instance metadata requests. The larger the number, the further instance metadata requests can travel.<br>Possible values: Integers from 1 to 64 |
| `HttpEndpoint` | [LaunchTemplateInstanceMetadataEndpointState](shapes-7.md#launchtemplateinstancemetadataendpointstate) | no |  | Enables or disables the HTTP metadata endpoint on your instances. If the parameter is not specified, the default state is `enabled`.<br>Note:<br>If you specify a value of `disabled`, you will not be able to access your instance metadata. |
| `HttpProtocolIpv6` | [LaunchTemplateInstanceMetadataProtocolIpv6](shapes-7.md#launchtemplateinstancemetadataprotocolipv6) | no |  | Enables or disables the IPv6 endpoint for the instance metadata service.<br>Default: `disabled` |
| `InstanceMetadataTags` | [LaunchTemplateInstanceMetadataTagsState](shapes-7.md#launchtemplateinstancemetadatatagsstate) | no |  | Set to `enabled` to allow access to instance tags from the instance metadata. Set to `disabled` to turn off access to instance tags from the instance metadata. For more information, see [View tags for your EC2 instances using instance metadata](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/work-with-tags-in-IMDS.html).<br>Default: `disabled` |

### LaunchTemplateInstanceMetadataOptionsRequest

- Kind: structure
- The metadata options for the instance. For more information, see [Use instance metadata to manage your EC2 instance](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-metadata.html) in the Amazon EC2 User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HttpTokens` | [LaunchTemplateHttpTokensState](shapes-7.md#launchtemplatehttptokensstate) | no |  | Indicates whether IMDSv2 is required.<br>- `optional` - IMDSv2 is optional. You can choose whether to send a session token in your instance metadata retrieval requests. If you retrieve IAM role credentials without a session token, you receive the IMDSv1 role credentials. If you retrieve IAM role credentials using a valid session token, you receive the IMDSv2 role credentials.<br>- `required` - IMDSv2 is required. You must send a session token in your instance metadata retrieval requests. With this option, retrieving the IAM role credentials always returns IMDSv2 credentials; IMDSv1 credentials are not available.<br>Default: If the value of `ImdsSupport` for the Amazon Machine Image (AMI) for your instance is `v2.0`, the default is `required`. |
| `HttpPutResponseHopLimit` | integer | no |  | The desired HTTP PUT response hop limit for instance metadata requests. The larger the number, the further instance metadata requests can travel.<br>Default: `1`<br>Possible values: Integers from 1 to 64 |
| `HttpEndpoint` | [LaunchTemplateInstanceMetadataEndpointState](shapes-7.md#launchtemplateinstancemetadataendpointstate) | no |  | Enables or disables the HTTP metadata endpoint on your instances. If the parameter is not specified, the default state is `enabled`.<br>Note:<br>If you specify a value of `disabled`, you will not be able to access your instance metadata. |
| `HttpProtocolIpv6` | [LaunchTemplateInstanceMetadataProtocolIpv6](shapes-7.md#launchtemplateinstancemetadataprotocolipv6) | no |  | Enables or disables the IPv6 endpoint for the instance metadata service.<br>Default: `disabled` |
| `InstanceMetadataTags` | [LaunchTemplateInstanceMetadataTagsState](shapes-7.md#launchtemplateinstancemetadatatagsstate) | no |  | Set to `enabled` to allow access to instance tags from the instance metadata. Set to `disabled` to turn off access to instance tags from the instance metadata. For more information, see [View tags for your EC2 instances using instance metadata](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/work-with-tags-in-IMDS.html).<br>Default: `disabled` |

### LaunchTemplateInstanceMetadataOptionsState

- Kind: enum

| Value | Description |
|---|---|
| `pending` |  |
| `applied` |  |

### LaunchTemplateInstanceMetadataProtocolIpv6

- Kind: enum

| Value | Description |
|---|---|
| `disabled` |  |
| `enabled` |  |

### LaunchTemplateInstanceMetadataTagsState

- Kind: enum

| Value | Description |
|---|---|
| `disabled` |  |
| `enabled` |  |

### LaunchTemplateLicenseConfiguration

- Kind: structure
- Describes a license configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LicenseConfigurationArn` | string | no |  | The Amazon Resource Name (ARN) of the license configuration. |

### LaunchTemplateLicenseConfigurationRequest

- Kind: structure
- Describes a license configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LicenseConfigurationArn` | string | no |  | The Amazon Resource Name (ARN) of the license configuration. |

### LaunchTemplateNetworkPerformanceOptions

- Kind: structure
- With network performance options, you can adjust your bandwidth preferences to meet the needs of the workload that runs on your instance at launch.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BandwidthWeighting` | [InstanceBandwidthWeighting](shapes-4.md#instancebandwidthweighting) | no |  | When you configure network bandwidth weighting, you can boost baseline bandwidth for either networking or EBS by up to 25%. The total available baseline bandwidth for your instance remains the same. The default option uses the standard bandwidth configuration for your instance type. |

### LaunchTemplateNetworkPerformanceOptionsRequest

- Kind: structure
- When you configure network performance options in your launch template, your instance is geared for performance improvements based on the workload that it runs as soon as it's available.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BandwidthWeighting` | [InstanceBandwidthWeighting](shapes-4.md#instancebandwidthweighting) | no |  | Specify the bandwidth weighting option to boost the associated type of baseline bandwidth, as follows:<br>default<br>This option uses the standard bandwidth configuration for your instance type.<br>vpc-1<br>This option boosts your networking baseline bandwidth and reduces your EBS baseline bandwidth.<br>ebs-1<br>This option boosts your EBS baseline bandwidth and reduces your networking baseline bandwidth. |

### LaunchTemplatePrivateDnsNameOptions

- Kind: structure
- Describes the options for instance hostnames.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HostnameType` | [HostnameType](shapes-4.md#hostnametype) | no |  | The type of hostname to assign to an instance. |
| `EnableResourceNameDnsARecord` | boolean | no |  | Indicates whether to respond to DNS queries for instance hostnames with DNS A records. |
| `EnableResourceNameDnsAAAARecord` | boolean | no |  | Indicates whether to respond to DNS queries for instance hostnames with DNS AAAA records. |

### LaunchTemplatePrivateDnsNameOptionsRequest

- Kind: structure
- Describes the options for instance hostnames.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HostnameType` | [HostnameType](shapes-4.md#hostnametype) | no |  | The type of hostname for Amazon EC2 instances. For IPv4 only subnets, an instance DNS name must be based on the instance IPv4 address. For IPv6 native subnets, an instance DNS name must be based on the instance ID. For dual-stack subnets, you can specify whether DNS names use the instance IPv4 address or the instance ID. |
| `EnableResourceNameDnsARecord` | boolean | no |  | Indicates whether to respond to DNS queries for instance hostnames with DNS A records. |
| `EnableResourceNameDnsAAAARecord` | boolean | no |  | Indicates whether to respond to DNS queries for instance hostnames with DNS AAAA records. |

### LaunchTemplateSecondaryInterfaceIpv6Address

- Kind: structure
- Describes an IPv6 address assigned to a secondary interface in a launch template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Ipv6Address` | string | no |  | The IPv6 address. |

### LaunchTemplateSecondaryInterfaceIpv6AddressRequest

- Kind: structure
- Describes an IPv6 address to assign to a secondary interface in a launch template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Ipv6Address` | string | no |  | The IPv6 address. |

### LaunchTemplateSpecification

- Kind: structure
- Describes the launch template to use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LaunchTemplateId` | string | no |  | The ID of the launch template.<br>You must specify either the launch template ID or the launch template name, but not both. |
| `LaunchTemplateName` | string | no |  | The name of the launch template.<br>You must specify either the launch template ID or the launch template name, but not both. |
| `Version` | string | no |  | The launch template version number, `$Latest`, or `$Default`.<br>A value of `$Latest` uses the latest version of the launch template.<br>A value of `$Default` uses the default version of the launch template.<br>Default: The default version of the launch template. |

### LaunchTemplatesMonitoring

- Kind: structure
- Describes the monitoring for the instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | Indicates whether detailed monitoring is enabled. Otherwise, basic monitoring is enabled. |
| `MetricCategoryIds` | list<string> | no |  | The IDs of the metric categories to associate with the instance. |

### LaunchTemplatesMonitoringRequest

- Kind: structure
- Describes the monitoring for the instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | Specify `true` to enable detailed monitoring. Otherwise, basic monitoring is enabled. |
| `MetricCategoryIds` | list<string> | no |  | The IDs of the metric categories to associate with the instance. To specify metric categories, you must also enable detailed monitoring. |

### LicenseConfiguration

- Kind: structure
- Describes a license configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LicenseConfigurationArn` | string | no |  | The Amazon Resource Name (ARN) of the license configuration. |

### LicenseConfigurationRequest

- Kind: structure
- Describes a license configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LicenseConfigurationArn` | string | no |  | The Amazon Resource Name (ARN) of the license configuration. |

### ListingState

- Kind: enum

| Value | Description |
|---|---|
| `available` |  |
| `sold` |  |
| `cancelled` |  |
| `pending` |  |

### ListingStatus

- Kind: enum

| Value | Description |
|---|---|
| `active` |  |
| `pending` |  |
| `cancelled` |  |
| `closed` |  |

### LocalGatewayRoute

- Kind: structure
- Describes a route for a local gateway route table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DestinationCidrBlock` | string | no |  | The CIDR block used for destination matches. |
| `LocalGatewayVirtualInterfaceGroupId` | string | no |  | The ID of the virtual interface group. |
| `Type` | [LocalGatewayRouteType](shapes-7.md#localgatewayroutetype) | no |  | The route type. |
| `State` | [LocalGatewayRouteState](shapes-7.md#localgatewayroutestate) | no |  | The state of the route. |
| `LocalGatewayRouteTableId` | string | no |  | The ID of the local gateway route table. |
| `LocalGatewayRouteTableArn` | string | no | length 1..1283 | The Amazon Resource Name (ARN) of the local gateway route table. |
| `OwnerId` | string | no |  | The ID of the Amazon Web Services account that owns the local gateway route. |
| `SubnetId` | string | no |  | The ID of the subnet. |
| `CoipPoolId` | string | no |  | The ID of the customer-owned address pool. |
| `NetworkInterfaceId` | string | no |  | The ID of the network interface. |
| `DestinationPrefixListId` | string | no |  | The ID of the prefix list. |

### LocalGatewayRouteState

- Kind: enum

| Value | Description |
|---|---|
| `pending` |  |
| `active` |  |
| `blackhole` |  |
| `deleting` |  |
| `deleted` |  |

### LocalGatewayRouteTableMode

- Kind: enum

| Value | Description |
|---|---|
| `direct-vpc-routing` |  |
| `coip` |  |

### LocalGatewayRouteType

- Kind: enum

| Value | Description |
|---|---|
| `static` |  |
| `propagated` |  |

### LocalGatewayVirtualInterfaceConfigurationState

- Kind: enum

| Value | Description |
|---|---|
| `pending` |  |
| `available` |  |
| `deleting` |  |
| `deleted` |  |

### LocalGatewayVirtualInterfaceGroupConfigurationState

- Kind: enum

| Value | Description |
|---|---|
| `pending` |  |
| `incomplete` |  |
| `available` |  |
| `deleting` |  |
| `deleted` |  |

### LocalStorage

- Kind: enum

| Value | Description |
|---|---|
| `included` |  |
| `required` |  |
| `excluded` |  |

### LocalStorageType

- Kind: enum

| Value | Description |
|---|---|
| `hdd` |  |
| `ssd` |  |

### LocationType

- Kind: enum

| Value | Description |
|---|---|
| `region` |  |
| `availability-zone` |  |
| `availability-zone-id` |  |
| `outpost` |  |

### LockMode

- Kind: enum

| Value | Description |
|---|---|
| `compliance` |  |
| `governance` |  |

### LockState

- Kind: enum

| Value | Description |
|---|---|
| `compliance` |  |
| `governance` |  |
| `compliance-cooloff` |  |
| `expired` |  |

### LockedSnapshotsInfo

- Kind: structure
- Information about a locked snapshot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OwnerId` | string | no |  | The account ID of the Amazon Web Services account that owns the snapshot. |
| `SnapshotId` | string | no |  | The ID of the snapshot. |
| `LockState` | [LockState](shapes-7.md#lockstate) | no |  | The state of the snapshot lock. Valid states include:<br>- `compliance-cooloff` - The snapshot has been locked in compliance mode but it is still within the cooling-off period. The snapshot can't be deleted, but it can be unlocked and the lock settings can be modified by users with appropriate permissions.<br>- `governance` - The snapshot is locked in governance mode. The snapshot can't be deleted, but it can be unlocked and the lock settings can be modified by users with appropriate permissions.<br>- `compliance` - The snapshot is locked in compliance mode and the cooling-off period has expired. The snapshot can't be unlocked or deleted. The lock duration can only be increased by users with appropriate permissions.<br>- `expired` - The snapshot was locked in compliance or governance mode but the lock duration has expired. The snapshot is not locked and can be deleted. |
| `LockDuration` | integer | no |  | The period of time for which the snapshot is locked, in days. |
| `CoolOffPeriod` | integer | no |  | The compliance mode cooling-off period, in hours. |
| `CoolOffPeriodExpiresOn` | timestamp | no |  | The date and time at which the compliance mode cooling-off period expires, in the UTC time zone (`YYYY-MM-DDThh:mm:ss.sssZ`). |
| `LockCreatedOn` | timestamp | no |  | The date and time at which the snapshot was locked, in the UTC time zone (`YYYY-MM-DDThh:mm:ss.sssZ`). |
| `LockDurationStartTime` | timestamp | no |  | The date and time at which the lock duration started, in the UTC time zone (`YYYY-MM-DDThh:mm:ss.sssZ`).<br>If you lock a snapshot that is in the `pending` state, the lock duration starts only once the snapshot enters the `completed` state. |
| `LockExpiresOn` | timestamp | no |  | The date and time at which the lock will expire, in the UTC time zone (`YYYY-MM-DDThh:mm:ss.sssZ`). |

### LogDestinationType

- Kind: enum

| Value | Description |
|---|---|
| `cloud-watch-logs` |  |
| `s3` |  |
| `kinesis-data-firehose` |  |

### MacHost

- Kind: structure
- Information about the EC2 Mac Dedicated Host.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HostId` | string | no |  | The EC2 Mac Dedicated Host ID. |
| `MacOSLatestSupportedVersions` | list<string> | no |  | The latest macOS versions that the EC2 Mac Dedicated Host can launch without being upgraded. |

### MacModificationTaskState

- Kind: enum

| Value | Description |
|---|---|
| `successful` |  |
| `failed` |  |
| `in-progress` |  |
| `pending` |  |

### MacModificationTaskType

- Kind: enum

| Value | Description |
|---|---|
| `sip-modification` |  |
| `volume-ownership-delegation` |  |

### MacSystemIntegrityProtectionConfiguration

- Kind: structure
- Describes the configuration for a System Integrity Protection (SIP) modification task.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AppleInternal` | [MacSystemIntegrityProtectionSettingStatus](shapes-7.md#macsystemintegrityprotectionsettingstatus) | no |  | Indicates whether Apple Internal was enabled or disabled by the task. |
| `BaseSystem` | [MacSystemIntegrityProtectionSettingStatus](shapes-7.md#macsystemintegrityprotectionsettingstatus) | no |  | Indicates whether Base System was enabled or disabled by the task. |
| `DebuggingRestrictions` | [MacSystemIntegrityProtectionSettingStatus](shapes-7.md#macsystemintegrityprotectionsettingstatus) | no |  | Indicates whether Debugging Restrictions was enabled or disabled by the task. |
| `DTraceRestrictions` | [MacSystemIntegrityProtectionSettingStatus](shapes-7.md#macsystemintegrityprotectionsettingstatus) | no |  | Indicates whether Dtrace Restrictions was enabled or disabled by the task. |
| `FilesystemProtections` | [MacSystemIntegrityProtectionSettingStatus](shapes-7.md#macsystemintegrityprotectionsettingstatus) | no |  | Indicates whether Filesystem Protections was enabled or disabled by the task. |
| `KextSigning` | [MacSystemIntegrityProtectionSettingStatus](shapes-7.md#macsystemintegrityprotectionsettingstatus) | no |  | Indicates whether Kext Signing was enabled or disabled by the task. |
| `NvramProtections` | [MacSystemIntegrityProtectionSettingStatus](shapes-7.md#macsystemintegrityprotectionsettingstatus) | no |  | Indicates whether NVRAM Protections was enabled or disabled by the task. |
| `Status` | [MacSystemIntegrityProtectionSettingStatus](shapes-7.md#macsystemintegrityprotectionsettingstatus) | no |  | Indicates SIP was enabled or disabled by the task. |

### MacSystemIntegrityProtectionConfigurationRequest

- Kind: structure
- Describes a custom configuration for a System Integrity Protection (SIP) modification task.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AppleInternal` | [MacSystemIntegrityProtectionSettingStatus](shapes-7.md#macsystemintegrityprotectionsettingstatus) | no |  | Enables or disables Apple Internal. |
| `BaseSystem` | [MacSystemIntegrityProtectionSettingStatus](shapes-7.md#macsystemintegrityprotectionsettingstatus) | no |  | Enables or disables Base System. |
| `DebuggingRestrictions` | [MacSystemIntegrityProtectionSettingStatus](shapes-7.md#macsystemintegrityprotectionsettingstatus) | no |  | Enables or disables Debugging Restrictions. |
| `DTraceRestrictions` | [MacSystemIntegrityProtectionSettingStatus](shapes-7.md#macsystemintegrityprotectionsettingstatus) | no |  | Enables or disables Dtrace Restrictions. |
| `FilesystemProtections` | [MacSystemIntegrityProtectionSettingStatus](shapes-7.md#macsystemintegrityprotectionsettingstatus) | no |  | Enables or disables Filesystem Protections. |
| `KextSigning` | [MacSystemIntegrityProtectionSettingStatus](shapes-7.md#macsystemintegrityprotectionsettingstatus) | no |  | Enables or disables Kext Signing. |
| `NvramProtections` | [MacSystemIntegrityProtectionSettingStatus](shapes-7.md#macsystemintegrityprotectionsettingstatus) | no |  | Enables or disables Nvram Protections. |

### MacSystemIntegrityProtectionSettingStatus

- Kind: enum

| Value | Description |
|---|---|
| `enabled` |  |
| `disabled` |  |

### MaintenanceDetails

- Kind: structure
- Details for Site-to-Site VPN tunnel endpoint maintenance events.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PendingMaintenance` | string | no |  | Verify existence of a pending maintenance. |
| `MaintenanceAutoAppliedAfter` | timestamp | no |  | The timestamp after which Amazon Web Services will automatically apply maintenance. |
| `LastMaintenanceApplied` | timestamp | no |  | Timestamp of last applied maintenance. |

### ManagedBy

- Kind: enum

| Value | Description |
|---|---|
| `account` |  |
| `declarative-policy` |  |

### ManagedResourceDefaultVisibility

- Kind: enum

| Value | Description |
|---|---|
| `hidden` |  |
| `visible` |  |

### ManagedResourceVisibilitySettings

- Kind: structure
- Describes the managed resource visibility settings for the account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DefaultVisibility` | [ManagedResourceDefaultVisibility](shapes-7.md#managedresourcedefaultvisibility) | no |  | The default visibility setting for managed resources. A value of `hidden` indicates that managed resources are not included in Describe operation responses by default. A value of `visible` indicates that managed resources are included by default. |

### MarketType

- Kind: enum

| Value | Description |
|---|---|
| `spot` |  |
| `capacity-block` |  |
| `interruptible-capacity-reservation` |  |
| `on-demand` |  |

### MediaAcceleratorInfo

- Kind: structure
- Describes the media accelerators for the instance type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Accelerators` | list<[MediaDeviceInfo](shapes-7.md#mediadeviceinfo)> | no |  | Describes the media accelerators for the instance type. |
| `TotalMediaMemoryInMiB` | integer | no |  | The total size of the memory for the media accelerators for the instance type, in MiB. |

### MediaDeviceInfo

- Kind: structure
- Describes the media accelerators for the instance type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Count` | integer | no |  | The number of media accelerators for the instance type. |
| `Name` | string | no |  | The name of the media accelerator. |
| `Manufacturer` | string | no |  | The manufacturer of the media accelerator. |
| `MemoryInfo` | [MediaDeviceMemoryInfo](shapes-7.md#mediadevicememoryinfo) | no |  | Describes the memory available to the media accelerator. |

### MediaDeviceMemoryInfo

- Kind: structure
- Describes the memory available to the media accelerator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SizeInMiB` | integer | no |  | The size of the memory available to each media accelerator, in MiB. |

### MembershipType

- Kind: enum

| Value | Description |
|---|---|
| `static` |  |
| `igmp` |  |

### MemoryGiBPerVCpu

- Kind: structure
- The minimum and maximum amount of memory per vCPU, in GiB.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Min` | double | no |  | The minimum amount of memory per vCPU, in GiB. If this parameter is not specified, there is no minimum limit. |
| `Max` | double | no |  | The maximum amount of memory per vCPU, in GiB. If this parameter is not specified, there is no maximum limit. |

### MemoryGiBPerVCpuRequest

- Kind: structure
- The minimum and maximum amount of memory per vCPU, in GiB.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Min` | double | no |  | The minimum amount of memory per vCPU, in GiB. To specify no minimum limit, omit this parameter. |
| `Max` | double | no |  | The maximum amount of memory per vCPU, in GiB. To specify no maximum limit, omit this parameter. |

### MemoryInfo

- Kind: structure
- Describes the memory for the instance type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SizeInMiB` | long | no |  | The size of the memory, in MiB. |

### MemoryMiB

- Kind: structure
- The minimum and maximum amount of memory, in MiB.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Min` | integer | no |  | The minimum amount of memory, in MiB. If this parameter is not specified, there is no minimum limit. |
| `Max` | integer | no |  | The maximum amount of memory, in MiB. If this parameter is not specified, there is no maximum limit. |

### MemoryMiBRequest

- Kind: structure
- The minimum and maximum amount of memory, in MiB.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Min` | integer | yes |  | The minimum amount of memory, in MiB. To specify no minimum limit, specify `0`. |
| `Max` | integer | no |  | The maximum amount of memory, in MiB. To specify no maximum limit, omit this parameter. |

### MetadataDefaultHttpTokensState

- Kind: enum

| Value | Description |
|---|---|
| `optional` |  |
| `required` |  |
| `no-preference` |  |

### Metric

- Kind: enum

| Value | Description |
|---|---|
| `reservation-total-capacity-hrs-vcpu` |  |
| `reservation-total-capacity-hrs-inst` |  |
| `reservation-max-size-vcpu` |  |
| `reservation-max-size-inst` |  |
| `reservation-min-size-vcpu` |  |
| `reservation-min-size-inst` |  |
| `reservation-unused-total-capacity-hrs-vcpu` |  |
| `reservation-unused-total-capacity-hrs-inst` |  |
| `reservation-unused-total-estimated-cost` |  |
| `reservation-max-unused-size-vcpu` |  |
| `reservation-max-unused-size-inst` |  |
| `reservation-min-unused-size-vcpu` |  |
| `reservation-min-unused-size-inst` |  |
| `reservation-max-utilization` |  |
| `reservation-min-utilization` |  |
| `reservation-avg-utilization-vcpu` |  |
| `reservation-avg-utilization-inst` |  |
| `reservation-total-count` |  |
| `reservation-total-estimated-cost` |  |
| `reservation-avg-future-size-vcpu` |  |
| `reservation-avg-future-size-inst` |  |
| `reservation-min-future-size-vcpu` |  |
| `reservation-min-future-size-inst` |  |
| `reservation-max-future-size-vcpu` |  |
| `reservation-max-future-size-inst` |  |
| `reservation-avg-committed-size-vcpu` |  |
| `reservation-avg-committed-size-inst` |  |
| `reservation-max-committed-size-vcpu` |  |
| `reservation-max-committed-size-inst` |  |
| `reservation-min-committed-size-vcpu` |  |
| `reservation-min-committed-size-inst` |  |
| `reserved-total-usage-hrs-vcpu` |  |
| `reserved-total-usage-hrs-inst` |  |
| `reserved-total-estimated-cost` |  |
| `unreserved-total-usage-hrs-vcpu` |  |
| `unreserved-total-usage-hrs-inst` |  |
| `unreserved-total-estimated-cost` |  |
| `spot-total-usage-hrs-vcpu` |  |
| `spot-total-usage-hrs-inst` |  |
| `spot-total-estimated-cost` |  |
| `spot-avg-run-time-before-interruption-inst` |  |
| `spot-max-run-time-before-interruption-inst` |  |
| `spot-min-run-time-before-interruption-inst` |  |
| `spot-total-interruptions-inst` |  |
| `spot-total-interruptions-vcpu` |  |
| `spot-total-count-inst` |  |
| `spot-total-count-vcpu` |  |
| `spot-interruption-rate-inst` |  |
| `spot-interruption-rate-vcpu` |  |
| `capacity-total-requested-vcpu` |  |
| `capacity-total-fulfilled-vcpu` |  |
| `spot-capacity-total-requested-vcpu` |  |
| `spot-capacity-total-fulfilled-vcpu` |  |
| `capacity-request-fulfillment-rate` |  |
| `avg-inst-az-count-per-requested-vcpu` |  |
| `inst-az-fulfillment-rate` |  |
| `spot-capacity-request-fulfillment-rate` |  |
| `spot-avg-inst-az-count-per-requested-vcpu` |  |
| `spot-inst-az-fulfillment-rate` |  |

### MetricPoint

- Kind: structure
- Indicates whether the network was healthy or degraded at a particular point. The value is aggregated from the `startDate` to the `endDate`. Currently only `five_minutes` is supported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StartDate` | timestamp | no |  | The start date for the metric point. The starting date for the metric point. The starting time must be formatted as `yyyy-mm-ddThh:mm:ss`. For example, `2022-06-10T12:00:00.000Z`. |
| `EndDate` | timestamp | no |  | The end date for the metric point. The ending time must be formatted as `yyyy-mm-ddThh:mm:ss`. For example, `2022-06-12T12:00:00.000Z`. |
| `Value` | float | no |  |  |
| `Status` | string | no |  | The status of the metric point. |

### MetricType

- Kind: enum

| Value | Description |
|---|---|
| `aggregate-latency` |  |

### MetricValue

- Kind: structure
- Represents a single metric value with its associated statistic, such as the sum or average of unused capacity hours.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Metric` | [Metric](shapes-7.md#metric) | no |  | The name of the metric. |
| `Value` | double | no |  | The numerical value of the metric for the specified statistic and time period. |

### ModificationQuoteCurrentConfiguration

- Kind: structure
- Describes the configuration that a Capacity Reservation has at the time a modification quote is generated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceCount` | integer | no |  | The number of instances in the Capacity Reservation. |
| `ReservationState` | string | no |  | The current state of the Capacity Reservation. |
| `StartDate` | timestamp | no |  | The start date that the Capacity Reservation has before the quoted modification is applied. |
| `OriginalStartDate` | timestamp | no |  | The start date that the Capacity Reservation was originally requested with. This value does not change when you push out the start date. |

### ModificationReservationUpdate

- Kind: structure
- Describes the changes that a Capacity Reservation modification quote will apply to a Capacity Reservation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NewCommitmentEndDate` | timestamp | no |  | The date and time at which the commitment duration will expire after the modification, in the ISO8601 format in the UTC time zone (`YYYY-MM-DDThh:mm:ss.sssZ`). |
| `NewStartDate` | timestamp | no |  | The start date that the Capacity Reservation will have after the modification, in the ISO8601 format in the UTC time zone (`YYYY-MM-DDThh:mm:ss.sssZ`). |
| `NewCommitmentDuration` | integer | no |  | The commitment duration, in seconds, that the Capacity Reservation will have after the modification. |

### ModificationTerms

- Kind: structure
- Describes the terms of a Capacity Reservation modification quote.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReservationUpdate` | [ModificationReservationUpdate](shapes-7.md#modificationreservationupdate) | no |  | The changes that will be applied to the Capacity Reservation if you accept the modification terms. |

### ModifyAvailabilityZoneOptInStatus

- Kind: enum

| Value | Description |
|---|---|
| `opted-in` |  |
| `not-opted-in` |  |

### ModifyVerifiedAccessEndpointCidrOptions

- Kind: structure
- The CIDR options for a Verified Access endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PortRanges` | list<[ModifyVerifiedAccessEndpointPortRange](shapes-7.md#modifyverifiedaccessendpointportrange)> | no |  | The port ranges. |

### ModifyVerifiedAccessEndpointPortRange

- Kind: structure
- Describes the port range for a Verified Access endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FromPort` | integer | no | range 1..65535 | The start of the port range. |
| `ToPort` | integer | no | range 1..65535 | The end of the port range. |

### ModifyVerifiedAccessEndpointRdsOptions

- Kind: structure
- The RDS options for a Verified Access endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubnetIds` | list<string> | no |  | The IDs of the subnets. |
| `Port` | integer | no | range 1..65535 | The port. |
| `RdsEndpoint` | string | no |  | The RDS endpoint. |

### ModifyVerifiedAccessNativeApplicationOidcOptions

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

### ModifyVerifiedAccessTrustProviderDeviceOptions

- Kind: structure
- Modifies the configuration of the specified device-based Amazon Web Services Verified Access trust provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PublicSigningKeyUrl` | string | no |  | The URL Amazon Web Services Verified Access will use to verify the authenticity of the device tokens. |

### ModifyVerifiedAccessTrustProviderOidcOptions

- Kind: structure
- Options for an OpenID Connect-compatible user-identity trust provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Issuer` | string | no |  | The OIDC issuer. |
| `AuthorizationEndpoint` | string | no |  | The OIDC authorization endpoint. |
| `TokenEndpoint` | string | no |  | The OIDC token endpoint. |
| `UserInfoEndpoint` | string | no |  | The OIDC user info endpoint. |
| `ClientId` | string | no |  | The client identifier. |
| `ClientSecret` | string | no | sensitive | The client secret. |
| `Scope` | string | no |  | OpenID Connect (OIDC) scopes are used by an application during authentication to authorize access to a user's details. Each scope returns a specific set of user attributes. |

### Monitoring

- Kind: structure
- Describes the monitoring of an instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetricCategoryIds` | list<string> | no |  | The IDs of the metric categories that are associated with the instance. |
| `State` | [MonitoringState](shapes-7.md#monitoringstate) | no |  | Indicates whether detailed monitoring is enabled. Otherwise, basic monitoring is enabled. |

### MonitoringState

- Kind: enum

| Value | Description |
|---|---|
| `disabled` |  |
| `disabling` |  |
| `enabled` |  |
| `pending` |  |

### MoveStatus

- Kind: enum

| Value | Description |
|---|---|
| `movingToVpc` |  |
| `restoringToClassic` |  |

### MovingAddressStatus

- Kind: structure
- Note:<br>This action is deprecated.<br>Describes the status of a moving Elastic IP address.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MoveStatus` | [MoveStatus](shapes-7.md#movestatus) | no |  | The status of the Elastic IP address that's being moved or restored. |
| `PublicIp` | string | no |  | The Elastic IP address. |

### MulticastSupportValue

- Kind: enum

| Value | Description |
|---|---|
| `enable` |  |
| `disable` |  |

### MultipathResilienceMode

- Kind: enum

| Value | Description |
|---|---|
| `always-on` |  |

### MultipathResilienceStatus

- Kind: enum

| Value | Description |
|---|---|
| `pending` |  |
| `enabled` |  |
| `disabled` |  |

### NatFlexCostAllocationPolicyDocument

- Kind: structure
- Describes the cost allocation policy document for NAT gateways.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReportingGranularity` | list<[FlexCostAllocationReportingGranularity](shapes-3.md#flexcostallocationreportinggranularity)> | yes | length 1..1 | The resource granularity level at which networking costs are allocated. This parameter is required. Specify exactly one value. Valid values are `eni`, `ec2`, `subnet`, `vpc`, `account`, and `cidr`. |
| `Dimensions` | list<[FlexCostAllocationCostDimension](shapes-3.md#flexcostallocationcostdimension)> | yes | length 1..2 | The cost dimensions to report. This parameter is required. Valid values are `data-transfer` and `data-processing`. |
| `CidrRangeSpecifications` | [FlexCostAllocationCidrRangeSpecifications](shapes-3.md#flexcostallocationcidrrangespecifications) | no |  | The CIDR range mappings to use for cost allocation. Specify this value when `ReportingGranularity` is `cidr`, and omit it otherwise. |

### NatGatewayAddress

- Kind: structure
- Describes the IP addresses and network interface associated with a NAT gateway.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AllocationId` | string | no |  | [Public NAT gateway only] The allocation ID of the Elastic IP address that's associated with the NAT gateway. |
| `NetworkInterfaceId` | string | no |  | The ID of the network interface associated with the NAT gateway. |
| `PrivateIp` | string | no |  | The private IP address associated with the NAT gateway. |
| `PublicIp` | string | no |  | [Public NAT gateway only] The Elastic IP address associated with the NAT gateway. |
| `AssociationId` | string | no |  | [Public NAT gateway only] The association ID of the Elastic IP address that's associated with the NAT gateway. |
| `IsPrimary` | boolean | no |  | Defines if the IP address is the primary address. |
| `FailureMessage` | string | no |  | The address failure message. |
| `Status` | [NatGatewayAddressStatus](shapes-7.md#natgatewayaddressstatus) | no |  | The address status. |
| `AvailabilityZone` | string | no |  | The Availability Zone where this Elastic IP address (EIP) is being used to handle outbound NAT traffic. |
| `AvailabilityZoneId` | string | no |  | The ID of the Availability Zone where this Elastic IP address (EIP) is being used to handle outbound NAT traffic. Use this instead of AvailabilityZone for consistent identification of AZs across Amazon Web Services Regions. |

### NatGatewayAddressStatus

- Kind: enum

| Value | Description |
|---|---|
| `assigning` |  |
| `unassigning` |  |
| `associating` |  |
| `disassociating` |  |
| `succeeded` |  |
| `failed` |  |

### NatGatewayApplianceModifyState

- Kind: enum

| Value | Description |
|---|---|
| `modifying` |  |
| `completed` |  |
| `failed` |  |

### NatGatewayApplianceState

- Kind: enum

| Value | Description |
|---|---|
| `attaching` |  |
| `attached` |  |
| `detaching` |  |
| `detached` |  |
| `attach-failed` |  |
| `detach-failed` |  |

### NatGatewayApplianceType

- Kind: enum

| Value | Description |
|---|---|
| `network-firewall-proxy` |  |

### NatGatewayAttachedAppliance

- Kind: structure
- Information about an appliance attached to a NAT Gateway, providing managed security solutions for traffic filtering and inspection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [NatGatewayApplianceType](shapes-7.md#natgatewayappliancetype) | no |  | The type of appliance attached to the NAT Gateway. For network firewall proxy functionality, this will be "network-firewall-proxy". |
| `ApplianceArn` | string | no |  | The Amazon Resource Name (ARN) of the attached appliance, identifying the specific proxy or security appliance resource. |
| `VpcEndpointId` | string | no |  | The VPC endpoint ID used to route traffic from application VPCs to the proxy for inspection and filtering. |
| `AttachmentState` | [NatGatewayApplianceState](shapes-7.md#natgatewayappliancestate) | no |  | The current attachment state of the appliance. |
| `ModificationState` | [NatGatewayApplianceModifyState](shapes-7.md#natgatewayappliancemodifystate) | no |  | The current modification state of the appliance. |
| `FailureCode` | string | no |  | The failure code if the appliance attachment or modification operation failed. |
| `FailureMessage` | string | no |  | A descriptive message explaining the failure if the appliance attachment or modification operation failed. |

### NatGatewayState

- Kind: enum

| Value | Description |
|---|---|
| `pending` |  |
| `failed` |  |
| `available` |  |
| `deleting` |  |
| `deleted` |  |

### NativeApplicationOidcOptions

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
| `Scope` | string | no |  | The set of user claims to be requested from the IdP. |

### NestedVirtualizationSpecification

- Kind: enum

| Value | Description |
|---|---|
| `enabled` |  |
| `disabled` |  |

### NetworkAclAssociation

- Kind: structure
- Describes an association between a network ACL and a subnet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NetworkAclAssociationId` | string | no |  | The ID of the association between a network ACL and a subnet. |
| `NetworkAclId` | string | no |  | The ID of the network ACL. |
| `SubnetId` | string | no |  | The ID of the subnet. |

### NetworkBandwidthGbps

- Kind: structure
- The minimum and maximum amount of network bandwidth, in gigabits per second (Gbps).<br>Note:<br>Setting the minimum bandwidth does not guarantee that your instance will achieve the minimum bandwidth. Amazon EC2 will identify instance types that support the specified minimum bandwidth, but the actual bandwidth of your instance might go below the specified minimum at times. For more information, see [Available instance bandwidth](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-network-bandwidth.html#available-instance-bandwidth) in the Amazon EC2 User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Min` | double | no |  | The minimum amount of network bandwidth, in Gbps. If this parameter is not specified, there is no minimum limit. |
| `Max` | double | no |  | The maximum amount of network bandwidth, in Gbps. If this parameter is not specified, there is no maximum limit. |

### NetworkBandwidthGbpsRequest

- Kind: structure
- The minimum and maximum amount of network bandwidth, in gigabits per second (Gbps).<br>Note:<br>Setting the minimum bandwidth does not guarantee that your instance will achieve the minimum bandwidth. Amazon EC2 will identify instance types that support the specified minimum bandwidth, but the actual bandwidth of your instance might go below the specified minimum at times. For more information, see [Available instance bandwidth](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-network-bandwidth.html#available-instance-bandwidth) in the Amazon EC2 User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Min` | double | no |  | The minimum amount of network bandwidth, in Gbps. To specify no minimum limit, omit this parameter. |
| `Max` | double | no |  | The maximum amount of network bandwidth, in Gbps. To specify no maximum limit, omit this parameter. |

### NetworkCardInfo

- Kind: structure
- Describes the network card support of the instance type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NetworkCardIndex` | integer | no |  | The index of the network card. |
| `NetworkPerformance` | string | no |  | The network performance of the network card. |
| `MaximumNetworkInterfaces` | integer | no |  | The maximum number of network interfaces for the network card. |
| `AdditionalFlexibleNetworkInterfaces` | integer | no |  | The number of additional network interfaces that can be attached to an instance when using flexible Elastic Network Adapter (ENA) queues. This number is in addition to the base number specified by `maximumNetworkInterfaces`. |
| `BaselineBandwidthInGbps` | double | no |  | The baseline network performance of the network card, in Gbps. |
| `PeakBandwidthInGbps` | double | no |  | The peak (burst) network performance of the network card, in Gbps. |
| `DefaultEnaQueueCountPerInterface` | integer | no |  | The default number of the ENA queues for each interface. |
| `MaximumEnaQueueCount` | integer | no |  | The maximum number of the ENA queues. |
| `MaximumEnaQueueCountPerInterface` | integer | no |  | The maximum number of the ENA queues for each interface. |
| `InterfaceTypes` | list<[NetworkCardInterfaceType](shapes-7.md#networkcardinterfacetype)> | no |  | The supported interface types for the network card. |

### NetworkCardInterfaceType

- Kind: enum

| Value | Description |
|---|---|
| `interface` |  |
| `efa` |  |
| `efa-only` |  |
| `secondary` |  |

### NetworkFirewallAssociation

- Kind: structure
- Describes an Automated Internet Firewall that inspects traffic between a VPC and its internet gateway or egress-only internet gateway.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FirewallArn` | string | no |  | The Amazon Resource Name (ARN) of the firewall. |
| `FirewallOnboardingStatus` | [FirewallOnboardingStatus](shapes-3.md#firewallonboardingstatus) | no |  | The status of the firewall for the VPC. Possible values:<br>- `active`: The firewall inspects traffic for the VPC.<br>- `disabling`: Amazon Web Services is removing the firewall from the VPC.<br>- `pending`: Amazon Web Services is setting up the firewall for the VPC. The firewall might not inspect traffic yet. |
| `FirewallMode` | [FirewallMode](shapes-3.md#firewallmode) | no |  | The mode of the firewall. Possible values:<br>- `enforce`: The firewall applies its policy to traffic.<br>- `monitor`: The firewall logs traffic that its policy would act on, but doesn't block it. |

### NetworkFirewallConnectivityType

- Kind: enum

| Value | Description |
|---|---|
| `flexible` |  |
| `outbound-only` |  |
| `bidirectional` |  |
| `exclude` |  |
| `az-unsupported` |  |

### NetworkInfo

- Kind: structure
- Describes the networking features of the instance type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NetworkPerformance` | string | no |  | The network performance. |
| `MaximumNetworkInterfaces` | integer | no |  | The maximum number of network interfaces for the instance type. |
| `MaximumNetworkCards` | integer | no |  | The maximum number of physical network cards that can be allocated to the instance. |
| `DefaultNetworkCardIndex` | integer | no |  | The index of the default network card, starting at 0. |
| `NetworkCards` | list<[NetworkCardInfo](shapes-7.md#networkcardinfo)> | no |  | Describes the network cards for the instance type. |
| `Ipv4AddressesPerInterface` | integer | no |  | The maximum number of IPv4 addresses per network interface. |
| `Ipv6AddressesPerInterface` | integer | no |  | The maximum number of IPv6 addresses per network interface. |
| `Ipv6Supported` | boolean | no |  | Indicates whether IPv6 is supported. |
| `EnaSupport` | [EnaSupport](shapes-3.md#enasupport) | no |  | Indicates whether Elastic Network Adapter (ENA) is supported. |
| `EfaSupported` | boolean | no |  | Indicates whether Elastic Fabric Adapter (EFA) is supported. |
| `EfaInfo` | [EfaInfo](shapes-3.md#efainfo) | no |  | Describes the Elastic Fabric Adapters for the instance type. |
| `EncryptionInTransitSupported` | boolean | no |  | Indicates whether the instance type automatically encrypts in-transit traffic between instances. |
| `EnaSrdSupported` | boolean | no |  | Indicates whether the instance type supports ENA Express. ENA Express uses Amazon Web Services Scalable Reliable Datagram (SRD) technology to increase the maximum bandwidth used per stream and minimize tail latency of network traffic between EC2 instances. |
| `BandwidthWeightings` | list<[BandwidthWeightingType](shapes-1.md#bandwidthweightingtype)> | no |  | A list of valid settings for configurable bandwidth weighting for the instance type, if supported. |
| `FlexibleEnaQueuesSupport` | [FlexibleEnaQueuesSupport](shapes-3.md#flexibleenaqueuessupport) | no |  | Indicates whether changing the number of ENA queues is supported. |
| `ConnectionTrackingConfiguration` | [DefaultConnectionTrackingConfiguration](shapes-2.md#defaultconnectiontrackingconfiguration) | no |  | Indicates conntrack information for the instance type |
| `SecondaryNetworkSupported` | boolean | no |  | Indicates whether secondary interface attachments from secondary network are supported. |
| `MaximumSecondaryNetworkInterfaces` | integer | no |  | The maximum number of secondary interfaces for the instance type. |
| `Ipv4AddressesPerSecondaryInterface` | integer | no |  | The maximum number of IPv4 addresses per secondary interface. |

### NetworkInterfaceAssociation

- Kind: structure
- Describes association information for an Elastic IP address (IPv4 only), or a Carrier IP address (for a network interface which resides in a subnet in a Wavelength Zone).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AllocationId` | string | no |  | The allocation ID. |
| `AssociationId` | string | no |  | The association ID. |
| `IpOwnerId` | string | no |  | The ID of the Elastic IP address owner. |
| `PublicDnsName` | string | no |  | The public DNS name. |
| `PublicIp` | string | no |  | The address of the Elastic IP address bound to the network interface. |
| `CustomerOwnedIp` | string | no |  | The customer-owned IP address associated with the network interface. |
| `CarrierIp` | string | no |  | The carrier IP address associated with the network interface.<br>This option is only available when the network interface is in a subnet which is associated with a Wavelength Zone. |

### NetworkInterfaceAttachment

- Kind: structure
- Describes a network interface attachment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttachTime` | timestamp | no |  | The timestamp indicating when the attachment initiated. |
| `AttachmentId` | string | no |  | The ID of the network interface attachment. |
| `DeleteOnTermination` | boolean | no |  | Indicates whether the network interface is deleted when the instance is terminated. |
| `DeviceIndex` | integer | no |  | The device index of the network interface attachment on the instance. |
| `NetworkCardIndex` | integer | no |  | The index of the network card. |
| `InstanceId` | string | no |  | The ID of the instance. |
| `InstanceOwnerId` | string | no |  | The Amazon Web Services account ID of the owner of the instance. |
| `Status` | [AttachmentStatus](shapes-1.md#attachmentstatus) | no |  | The attachment state. |
| `EnaSrdSpecification` | [AttachmentEnaSrdSpecification](shapes-1.md#attachmentenasrdspecification) | no |  | Configures ENA Express for the network interface that this action attaches to the instance. |
| `EnaQueueCount` | integer | no |  | The number of ENA queues created with the instance. |

### NetworkInterfaceAttachmentChanges

- Kind: structure
- Describes an attachment change.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DefaultEnaQueueCount` | boolean | no |  | The default number of the ENA queues. |
| `EnaQueueCount` | integer | no |  | The number of ENA queues to be created with the instance. |
| `AttachmentId` | string | no |  | The ID of the network interface attachment. |
| `DeleteOnTermination` | boolean | no |  | Indicates whether the network interface is deleted when the instance is terminated. |

### NetworkInterfaceAttribute

- Kind: enum

| Value | Description |
|---|---|
| `description` |  |
| `groupSet` |  |
| `sourceDestCheck` |  |
| `attachment` |  |
| `associatePublicIpAddress` |  |

### NetworkInterfaceCount

- Kind: structure
- The minimum and maximum number of network interfaces.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Min` | integer | no |  | The minimum number of network interfaces. If this parameter is not specified, there is no minimum limit. |
| `Max` | integer | no |  | The maximum number of network interfaces. If this parameter is not specified, there is no maximum limit. |

### NetworkInterfaceCountRequest

- Kind: structure
- The minimum and maximum number of network interfaces.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Min` | integer | no |  | The minimum number of network interfaces. To specify no minimum limit, omit this parameter. |
| `Max` | integer | no |  | The maximum number of network interfaces. To specify no maximum limit, omit this parameter. |

### NetworkInterfaceCreationType

- Kind: enum

| Value | Description |
|---|---|
| `efa` |  |
| `efa-only` |  |
| `branch` |  |
| `trunk` |  |

### NetworkInterfaceIpv6Address

- Kind: structure
- Describes an IPv6 address associated with a network interface.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Ipv6Address` | string | no |  | The IPv6 address. |
| `PublicIpv6DnsName` | string | no |  | An IPv6-enabled public hostname for a network interface. Requests from within the VPC or from the internet resolve to the IPv6 GUA of the network interface. For more information, see [EC2 instance hostnames, DNS names, and domains](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-naming.html) in the Amazon EC2 User Guide. |
| `IsPrimaryIpv6` | boolean | no |  | Determines if an IPv6 address associated with a network interface is the primary IPv6 address. When you enable an IPv6 GUA address to be a primary IPv6, the first IPv6 GUA will be made the primary IPv6 address until the instance is terminated or the network interface is detached. For more information, see [ModifyNetworkInterfaceAttribute](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_ModifyNetworkInterfaceAttribute.html). |

### NetworkInterfacePermission

- Kind: structure
- Describes a permission for a network interface.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NetworkInterfacePermissionId` | string | no |  | The ID of the network interface permission. |
| `NetworkInterfaceId` | string | no |  | The ID of the network interface. |
| `AwsAccountId` | string | no |  | The Amazon Web Services account ID. |
| `AwsService` | string | no |  | The Amazon Web Services service. |
| `Permission` | [InterfacePermissionType](shapes-6.md#interfacepermissiontype) | no |  | The type of permission. |
| `PermissionState` | [NetworkInterfacePermissionState](shapes-7.md#networkinterfacepermissionstate) | no |  | Information about the state of the permission. |

### NetworkInterfacePermissionState

- Kind: structure
- Describes the state of a network interface permission.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `State` | [NetworkInterfacePermissionStateCode](shapes-7.md#networkinterfacepermissionstatecode) | no |  | The state of the permission. |
| `StatusMessage` | string | no |  | A status message, if applicable. |

### NetworkInterfacePermissionStateCode

- Kind: enum

| Value | Description |
|---|---|
| `pending` |  |
| `granted` |  |
| `revoking` |  |
| `revoked` |  |

### NetworkInterfacePrivateIpAddress

- Kind: structure
- Describes the private IPv4 address of a network interface.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Association` | [NetworkInterfaceAssociation](shapes-7.md#networkinterfaceassociation) | no |  | The association information for an Elastic IP address (IPv4) associated with the network interface. |
| `Primary` | boolean | no |  | Indicates whether this IPv4 address is the primary private IPv4 address of the network interface. |
| `PrivateDnsName` | string | no |  | The private DNS name. |
| `PrivateIpAddress` | string | no |  | The private IPv4 address. |

### NetworkInterfaceStatus

- Kind: enum

| Value | Description |
|---|---|
| `available` |  |
| `associated` |  |
| `attaching` |  |
| `in-use` |  |
| `detaching` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/ec2/service/2016-11-15/ec2-2016-11-15.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).
- Deprecated: the model description of the data type `MovingAddressStatus` says "This action is deprecated.".

## Related

- [README](README.md)
