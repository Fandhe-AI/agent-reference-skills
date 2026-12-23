---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ec2/service/2016-11-15/ec2-2016-11-15.json
---

# Amazon Elastic Compute Cloud operations (ec2) (part 17/19)

## Signature / Usage

Operations of `ec2` (sdkId `EC2`, protocol `ec2Query`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `ModifyVerifiedAccessGroup`

- Modifies the specified Amazon Web Services Verified Access group configuration.
- HTTP: `POST /` with `Action=ModifyVerifiedAccessGroup`
- CLI: `aws ec2 modify-verified-access-group`
- boto3: `modify_verified_access_group` (client `ec2`)
- IAM actions: `ec2:ModifyVerifiedAccessGroup`

Request (`ModifyVerifiedAccessGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VerifiedAccessGroupId` | string | yes |  | The ID of the Verified Access group. |
| `VerifiedAccessInstanceId` | string | no |  | The ID of the Verified Access instance. |
| `Description` | string | no |  | A description for the Verified Access group. |
| `ClientToken` | string | no |  | A unique, case-sensitive token that you provide to ensure idempotency of your modification request. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`ModifyVerifiedAccessGroupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VerifiedAccessGroup` | [VerifiedAccessGroup](shapes-13.md#verifiedaccessgroup) |  | Details about the Verified Access group. |

### `ModifyVerifiedAccessGroupPolicy`

- Modifies the specified Amazon Web Services Verified Access group policy.
- HTTP: `POST /` with `Action=ModifyVerifiedAccessGroupPolicy`
- CLI: `aws ec2 modify-verified-access-group-policy`
- boto3: `modify_verified_access_group_policy` (client `ec2`)
- IAM actions: `ec2:ModifyVerifiedAccessGroupPolicy`

Request (`ModifyVerifiedAccessGroupPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VerifiedAccessGroupId` | string | yes |  | The ID of the Verified Access group. |
| `PolicyEnabled` | boolean | no |  | The status of the Verified Access policy. |
| `PolicyDocument` | string | no |  | The Verified Access policy document. |
| `ClientToken` | string | no |  | A unique, case-sensitive token that you provide to ensure idempotency of your modification request. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `SseSpecification` | [VerifiedAccessSseSpecificationRequest](shapes-13.md#verifiedaccessssespecificationrequest) | no |  | The options for server side encryption. |

Response (`ModifyVerifiedAccessGroupPolicyResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PolicyEnabled` | boolean |  | The status of the Verified Access policy. |
| `PolicyDocument` | string |  | The Verified Access policy document. |
| `SseSpecification` | [VerifiedAccessSseSpecificationResponse](shapes-13.md#verifiedaccessssespecificationresponse) |  | The options in use for server side encryption. |

### `ModifyVerifiedAccessInstance`

- Modifies the configuration of the specified Amazon Web Services Verified Access instance.
- HTTP: `POST /` with `Action=ModifyVerifiedAccessInstance`
- CLI: `aws ec2 modify-verified-access-instance`
- boto3: `modify_verified_access_instance` (client `ec2`)
- IAM actions: `ec2:ModifyVerifiedAccessInstance`

Request (`ModifyVerifiedAccessInstanceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VerifiedAccessInstanceId` | string | yes |  | The ID of the Verified Access instance. |
| `Description` | string | no |  | A description for the Verified Access instance. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `ClientToken` | string | no |  | A unique, case-sensitive token that you provide to ensure idempotency of your modification request. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |
| `CidrEndpointsCustomSubDomain` | string | no |  | The custom subdomain. |

Response (`ModifyVerifiedAccessInstanceResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VerifiedAccessInstance` | [VerifiedAccessInstance](shapes-13.md#verifiedaccessinstance) |  | Details about the Verified Access instance. |

### `ModifyVerifiedAccessInstanceLoggingConfiguration`

- Modifies the logging configuration for the specified Amazon Web Services Verified Access instance.
- HTTP: `POST /` with `Action=ModifyVerifiedAccessInstanceLoggingConfiguration`
- CLI: `aws ec2 modify-verified-access-instance-logging-configuration`
- boto3: `modify_verified_access_instance_logging_configuration` (client `ec2`)
- IAM actions: `ec2:ModifyVerifiedAccessInstanceLoggingConfiguration`

Request (`ModifyVerifiedAccessInstanceLoggingConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VerifiedAccessInstanceId` | string | yes |  | The ID of the Verified Access instance. |
| `AccessLogs` | [VerifiedAccessLogOptions](shapes-13.md#verifiedaccesslogoptions) | yes |  | The configuration options for Verified Access instances. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `ClientToken` | string | no |  | A unique, case-sensitive token that you provide to ensure idempotency of your modification request. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |

Response (`ModifyVerifiedAccessInstanceLoggingConfigurationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LoggingConfiguration` | [VerifiedAccessInstanceLoggingConfiguration](shapes-13.md#verifiedaccessinstanceloggingconfiguration) |  | The logging configuration for the Verified Access instance. |

### `ModifyVerifiedAccessTrustProvider`

- Modifies the configuration of the specified Amazon Web Services Verified Access trust provider.
- HTTP: `POST /` with `Action=ModifyVerifiedAccessTrustProvider`
- CLI: `aws ec2 modify-verified-access-trust-provider`
- boto3: `modify_verified_access_trust_provider` (client `ec2`)
- IAM actions: `ec2:ModifyVerifiedAccessTrustProvider`

Request (`ModifyVerifiedAccessTrustProviderRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VerifiedAccessTrustProviderId` | string | yes |  | The ID of the Verified Access trust provider. |
| `OidcOptions` | [ModifyVerifiedAccessTrustProviderOidcOptions](shapes-7.md#modifyverifiedaccesstrustprovideroidcoptions) | no |  | The options for an OpenID Connect-compatible user-identity trust provider. |
| `DeviceOptions` | [ModifyVerifiedAccessTrustProviderDeviceOptions](shapes-7.md#modifyverifiedaccesstrustproviderdeviceoptions) | no |  | The options for a device-based trust provider. This parameter is required when the provider type is `device`. |
| `Description` | string | no |  | A description for the Verified Access trust provider. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `ClientToken` | string | no |  | A unique, case-sensitive token that you provide to ensure idempotency of your modification request. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |
| `SseSpecification` | [VerifiedAccessSseSpecificationRequest](shapes-13.md#verifiedaccessssespecificationrequest) | no |  | The options for server side encryption. |
| `NativeApplicationOidcOptions` | [ModifyVerifiedAccessNativeApplicationOidcOptions](shapes-7.md#modifyverifiedaccessnativeapplicationoidcoptions) | no |  | The OpenID Connect (OIDC) options. |

Response (`ModifyVerifiedAccessTrustProviderResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VerifiedAccessTrustProvider` | [VerifiedAccessTrustProvider](shapes-13.md#verifiedaccesstrustprovider) |  | Details about the Verified Access trust provider. |

### `ModifyVolume`

- You can modify several parameters of an existing EBS volume, including volume size, volume type, and IOPS capacity. If your EBS volume is attached to a current-generation EC2 instance type, you might be able to apply these changes without stopping the instance or detaching the volume from it. For more information about modifying EBS volumes, see [Amazon EBS Elastic Volumes](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-modify-volume.html) in the Amazon EBS User Guide.<br>When you complete a resize operation on your volume, you need to extend the volume's file-system size to take advantage of the new storage capacity. For more information, see [Extend the file system](https://docs.aws.amazon.com/ebs/latest/userguide/recognize-expanded-volume-linux.html).<br>For more information, see [Monitor the progress of volume modifications](https://docs.aws.amazon.com/ebs/latest/userguide/monitoring-volume-modifications.html) in the Amazon EBS User Guide.<br>With previous-generation instance types, resizing an EBS volume might require detaching and reattaching the volume or stopping and restarting the instance.<br>After you initiate a volume modification, you must wait for that modification to reach the `completed` state before you can initiate another modification for the same volume. You can modify a volume up to four times within a rolling 24-hour period, as long as the volume is in the `in-use` or `available` state, and all previous modifications for that volume are `completed`. If you exceed this limit, you get an error message that indicates when you can perform your next modification.
- HTTP: `POST /` with `Action=ModifyVolume`
- CLI: `aws ec2 modify-volume`
- boto3: `modify_volume` (client `ec2`)
- IAM actions: `ec2:ModifyVolume`

Request (`ModifyVolumeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `VolumeId` | string | yes |  | The ID of the volume. |
| `Size` | integer | no |  | The target size of the volume, in GiB. The target volume size must be greater than or equal to the existing size of the volume.<br>The following are the supported volumes sizes for each volume type:<br>- `gp2`: 1 - 16,384 GiB<br>- `gp3`: 1 - 65,536 GiB<br>- `io1`: 4 - 16,384 GiB<br>- `io2`: 4 - 65,536 GiB<br>- `st1` and `sc1`: 125 - 16,384 GiB<br>- `standard`: 1 - 1024 GiB<br>Default: The existing size is retained. |
| `VolumeType` | [VolumeType](shapes-14.md#volumetype) | no |  | The target EBS volume type of the volume. For more information, see [Amazon EBS volume types](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-volume-types.html) in the Amazon EBS User Guide.<br>Default: The existing type is retained. |
| `Iops` | integer | no |  | The target IOPS rate of the volume. This parameter is valid only for `gp3`, `io1`, and `io2` volumes.<br>The following are the supported values for each volume type:<br>- `gp3`: 3,000 - 80,000 IOPS<br>- `io1`: 100 - 64,000 IOPS<br>- `io2`: 100 - 256,000 IOPS<br>Note:<br>[Instances built on the Nitro System](https://docs.aws.amazon.com/ec2/latest/instancetypes/ec2-nitro-instances.html) can support up to 256,000 IOPS. Other instances can support up to 32,000 IOPS.<br>Default: The existing value is retained if you keep the same volume type. If you change the volume type to `io1`, `io2`, or `gp3`, the default is 3,000. |
| `Throughput` | integer | no |  | The target throughput of the volume, in MiB/s. This parameter is valid only for `gp3` volumes. The maximum value is 2,000.<br>Default: The existing value is retained if the source and target volume type is `gp3`. Otherwise, the default value is 125.<br>Valid Range: Minimum value of 125. Maximum value of 2,000. |
| `MultiAttachEnabled` | boolean | no |  | Specifies whether to enable Amazon EBS Multi-Attach. If you enable Multi-Attach, you can attach the volume to up to 16 [Nitro-based instances](https://docs.aws.amazon.com/ec2/latest/instancetypes/ec2-nitro-instances.html) in the same Availability Zone. This parameter is supported with `io1` and `io2` volumes only. For more information, see [Amazon EBS Multi-Attach](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-volumes-multi.html) in the Amazon EBS User Guide. |

Response (`ModifyVolumeResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VolumeModification` | [VolumeModification](shapes-15.md#volumemodification) |  | Information about the volume modification. |

### `ModifyVolumeAttribute`

- Modifies a volume attribute.<br>By default, all I/O operations for the volume are suspended when the data on the volume is determined to be potentially inconsistent, to prevent undetectable, latent data corruption. The I/O access to the volume can be resumed by first enabling I/O access and then checking the data consistency on your volume.<br>You can change the default behavior to resume I/O operations. We recommend that you change this only for boot volumes or for volumes that are stateless or disposable.
- HTTP: `POST /` with `Action=ModifyVolumeAttribute`
- CLI: `aws ec2 modify-volume-attribute`
- boto3: `modify_volume_attribute` (client `ec2`)
- IAM actions: `ec2:ModifyVolumeAttribute`

Request (`ModifyVolumeAttributeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoEnableIO` | [AttributeBooleanValue](shapes-1.md#attributebooleanvalue) | no |  | Indicates whether the volume should be auto-enabled for I/O operations. |
| `VolumeId` | string | yes |  | The ID of the volume. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response: none

Example from the model (`smithy.api#examples` of `ModifyVolumeAttribute`, lines 117177-117188 of the model file, verbatim): To modify a volume attribute

```json
          {
            "title": "To modify a volume attribute",
            "documentation": "This example sets the ``autoEnableIo`` attribute of the volume with the ID ``vol-1234567890abcdef0`` to ``true``. If the command succeeds, no output is returned.",
            "input": {
              "DryRun": true,
              "VolumeId": "vol-1234567890abcdef0",
              "AutoEnableIO": {
                "Value": true
              }
            },
            "output": {}
          }
```

### `ModifyVpcAttribute`

- Modifies the specified attribute of the specified VPC.
- HTTP: `POST /` with `Action=ModifyVpcAttribute`
- CLI: `aws ec2 modify-vpc-attribute`
- boto3: `modify_vpc_attribute` (client `ec2`)
- IAM actions: `ec2:ModifyVpcAttribute`

Request (`ModifyVpcAttributeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnableDnsHostnames` | [AttributeBooleanValue](shapes-1.md#attributebooleanvalue) | no |  | Indicates whether the instances launched in the VPC get DNS hostnames. If enabled, instances in the VPC get DNS hostnames; otherwise, they do not.<br>You cannot modify the DNS resolution and DNS hostnames attributes in the same request. Use separate requests for each attribute. You can only enable DNS hostnames if you've enabled DNS support. |
| `EnableDnsSupport` | [AttributeBooleanValue](shapes-1.md#attributebooleanvalue) | no |  | Indicates whether the DNS resolution is supported for the VPC. If enabled, queries to the Amazon provided DNS server at the 169.254.169.253 IP address, or the reserved IP address at the base of the VPC network range "plus two" succeed. If disabled, the Amazon provided DNS service in the VPC that resolves public DNS hostnames to IP addresses is not enabled.<br>You cannot modify the DNS resolution and DNS hostnames attributes in the same request. Use separate requests for each attribute. |
| `VpcId` | string | yes |  | The ID of the VPC. |
| `EnableNetworkAddressUsageMetrics` | [AttributeBooleanValue](shapes-1.md#attributebooleanvalue) | no |  | Indicates whether Network Address Usage metrics are enabled for your VPC. |

Response: none

Example from the model (`smithy.api#examples` of `ModifyVpcAttribute`, lines 117301-117310 of the model file, verbatim): To modify the enableDnsSupport attribute

```json
          {
            "title": "To modify the enableDnsSupport attribute",
            "documentation": "This example modifies the enableDnsSupport attribute. This attribute indicates whether DNS resolution is enabled for the VPC. If this attribute is true, the Amazon DNS server resolves DNS hostnames for instances in the VPC to their corresponding IP addresses; otherwise, it does not.",
            "input": {
              "VpcId": "vpc-a01106c2",
              "EnableDnsSupport": {
                "Value": false
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `ModifyVpcAttribute`, lines 117311-117320 of the model file, verbatim): To modify the enableDnsHostnames attribute

```json
          {
            "title": "To modify the enableDnsHostnames attribute",
            "documentation": "This example modifies the enableDnsHostnames attribute. This attribute indicates whether instances launched in the VPC get DNS hostnames. If this attribute is true, instances in the VPC get DNS hostnames; otherwise, they do not.",
            "input": {
              "VpcId": "vpc-a01106c2",
              "EnableDnsHostnames": {
                "Value": false
              }
            }
          }
```

### `ModifyVpcBlockPublicAccessExclusion`

- Modify VPC Block Public Access (BPA) exclusions. A VPC BPA exclusion is a mode that can be applied to a single VPC or subnet that exempts it from the account’s BPA mode and will allow bidirectional or egress-only access. You can create BPA exclusions for VPCs and subnets even when BPA is not enabled on the account to ensure that there is no traffic disruption to the exclusions when VPC BPA is turned on.
- HTTP: `POST /` with `Action=ModifyVpcBlockPublicAccessExclusion`
- CLI: `aws ec2 modify-vpc-block-public-access-exclusion`
- boto3: `modify_vpc_block_public_access_exclusion` (client `ec2`)
- IAM actions: `ec2:ModifyVpcBlockPublicAccessExclusion`

Request (`ModifyVpcBlockPublicAccessExclusionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `ExclusionId` | string | yes |  | The ID of an exclusion. |
| `InternetGatewayExclusionMode` | [InternetGatewayExclusionMode](shapes-6.md#internetgatewayexclusionmode) | yes |  | The exclusion mode for internet gateway traffic.<br>- `allow-bidirectional`: Allow all internet traffic to and from the excluded VPCs and subnets.<br>- `allow-egress`: Allow outbound internet traffic from the excluded VPCs and subnets. Block inbound internet traffic to the excluded VPCs and subnets. Only applies when VPC Block Public Access is set to Bidirectional. |

Response (`ModifyVpcBlockPublicAccessExclusionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VpcBlockPublicAccessExclusion` | [VpcBlockPublicAccessExclusion](shapes-15.md#vpcblockpublicaccessexclusion) |  | Details related to the exclusion. |

### `ModifyVpcBlockPublicAccessOptions`

- Modify VPC Block Public Access (BPA) options. VPC Block Public Access (BPA) enables you to block resources in VPCs and subnets that you own in a Region from reaching or being reached from the internet through internet gateways and egress-only internet gateways. To learn more about VPC BPA, see [Block public access to VPCs and subnets](https://docs.aws.amazon.com/vpc/latest/userguide/security-vpc-bpa.html) in the Amazon VPC User Guide.
- HTTP: `POST /` with `Action=ModifyVpcBlockPublicAccessOptions`
- CLI: `aws ec2 modify-vpc-block-public-access-options`
- boto3: `modify_vpc_block_public_access_options` (client `ec2`)
- IAM actions: `ec2:ModifyVpcBlockPublicAccessOptions`

Request (`ModifyVpcBlockPublicAccessOptionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `InternetGatewayBlockMode` | [InternetGatewayBlockMode](shapes-6.md#internetgatewayblockmode) | yes |  | The mode of VPC BPA.<br>- `off`: VPC BPA is not enabled and traffic is allowed to and from internet gateways and egress-only internet gateways in this Region.<br>- `block-bidirectional`: Block all traffic to and from internet gateways and egress-only internet gateways in this Region (except for excluded VPCs and subnets).<br>- `block-ingress`: Block all internet traffic to the VPCs in this Region (except for VPCs or subnets which are excluded). Only traffic to and from NAT gateways and egress-only internet gateways is allowed because these gateways only allow outbound connections to be established. |

Response (`ModifyVpcBlockPublicAccessOptionsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VpcBlockPublicAccessOptions` | [VpcBlockPublicAccessOptions](shapes-15.md#vpcblockpublicaccessoptions) |  | Details related to the VPC Block Public Access (BPA) options. |

### `ModifyVpcEncryptionControl`

- Modifies the encryption control configuration for a VPC. You can update the encryption mode and exclusion settings for various gateway types and peering connections.<br>For more information, see [Enforce VPC encryption in transit](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-encryption-controls.html) in the Amazon VPC User Guide.
- HTTP: `POST /` with `Action=ModifyVpcEncryptionControl`
- CLI: `aws ec2 modify-vpc-encryption-control`
- boto3: `modify_vpc_encryption_control` (client `ec2`)
- IAM actions: `ec2:ModifyVpcEncryptionControl`

Request (`ModifyVpcEncryptionControlRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `VpcEncryptionControlId` | string | yes |  | The ID of the VPC Encryption Control resource to modify. |
| `Mode` | [VpcEncryptionControlMode](shapes-15.md#vpcencryptioncontrolmode) | no |  | The encryption mode for the VPC Encryption Control configuration. |
| `InternetGatewayExclusion` | [VpcEncryptionControlExclusionStateInput](shapes-15.md#vpcencryptioncontrolexclusionstateinput) | no |  | Specifies whether to exclude internet gateway traffic from encryption enforcement. |
| `EgressOnlyInternetGatewayExclusion` | [VpcEncryptionControlExclusionStateInput](shapes-15.md#vpcencryptioncontrolexclusionstateinput) | no |  | Specifies whether to exclude egress-only internet gateway traffic from encryption enforcement. |
| `NatGatewayExclusion` | [VpcEncryptionControlExclusionStateInput](shapes-15.md#vpcencryptioncontrolexclusionstateinput) | no |  | Specifies whether to exclude NAT gateway traffic from encryption enforcement. |
| `VirtualPrivateGatewayExclusion` | [VpcEncryptionControlExclusionStateInput](shapes-15.md#vpcencryptioncontrolexclusionstateinput) | no |  | Specifies whether to exclude virtual private gateway traffic from encryption enforcement. |
| `VpcPeeringExclusion` | [VpcEncryptionControlExclusionStateInput](shapes-15.md#vpcencryptioncontrolexclusionstateinput) | no |  | Specifies whether to exclude VPC peering connection traffic from encryption enforcement. |
| `LambdaExclusion` | [VpcEncryptionControlExclusionStateInput](shapes-15.md#vpcencryptioncontrolexclusionstateinput) | no |  | Specifies whether to exclude Lambda function traffic from encryption enforcement. |
| `VpcLatticeExclusion` | [VpcEncryptionControlExclusionStateInput](shapes-15.md#vpcencryptioncontrolexclusionstateinput) | no |  | Specifies whether to exclude VPC Lattice traffic from encryption enforcement. |
| `ElasticFileSystemExclusion` | [VpcEncryptionControlExclusionStateInput](shapes-15.md#vpcencryptioncontrolexclusionstateinput) | no |  | Specifies whether to exclude Elastic File System traffic from encryption enforcement. |
| `GlobalAcceleratorExclusion` | [VpcEncryptionControlExclusionStateInput](shapes-15.md#vpcencryptioncontrolexclusionstateinput) | no |  | Specifies whether to exclude Amazon Web Services Global Accelerator traffic from encryption enforcement. |
| `ApiGatewayV2Exclusion` | [VpcEncryptionControlExclusionStateInput](shapes-15.md#vpcencryptioncontrolexclusionstateinput) | no |  | Specifies whether to exclude Amazon API Gateway V2 traffic from encryption enforcement. |

Response (`ModifyVpcEncryptionControlResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VpcEncryptionControl` | [VpcEncryptionControl](shapes-15.md#vpcencryptioncontrol) |  | Information about the VPC Encryption Control configuration. |

### `ModifyVpcEndpoint`

- Modifies attributes of a specified VPC endpoint. The attributes that you can modify depend on the type of VPC endpoint (interface, gateway, or Gateway Load Balancer). For more information, see the [Amazon Web Services PrivateLink Guide](https://docs.aws.amazon.com/vpc/latest/privatelink/).
- HTTP: `POST /` with `Action=ModifyVpcEndpoint`
- CLI: `aws ec2 modify-vpc-endpoint`
- boto3: `modify_vpc_endpoint` (client `ec2`)
- IAM actions: `ec2:ModifyVpcEndpoint`

Request (`ModifyVpcEndpointRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `VpcEndpointId` | string | yes |  | The ID of the endpoint. |
| `ResetPolicy` | boolean | no |  | (Gateway endpoint) Specify `true` to reset the policy document to the default policy. The default policy allows full access to the service. |
| `PolicyDocument` | string | no |  | (Interface and gateway endpoints) A policy to attach to the endpoint that controls access to the service. The policy must be in valid JSON format. |
| `AddRouteTableIds` | list<string> | no |  | (Gateway endpoint) The IDs of the route tables to associate with the endpoint. |
| `RemoveRouteTableIds` | list<string> | no |  | (Gateway endpoint) The IDs of the route tables to disassociate from the endpoint. |
| `AddSubnetIds` | list<string> | no |  | (Interface and Gateway Load Balancer endpoints) The IDs of the subnets in which to serve the endpoint. For a Gateway Load Balancer endpoint, you can specify only one subnet. |
| `RemoveSubnetIds` | list<string> | no |  | (Interface endpoint) The IDs of the subnets from which to remove the endpoint. |
| `AddSecurityGroupIds` | list<string> | no |  | (Interface endpoint) The IDs of the security groups to associate with the endpoint network interfaces. |
| `RemoveSecurityGroupIds` | list<string> | no |  | (Interface endpoint) The IDs of the security groups to disassociate from the endpoint network interfaces. |
| `IpAddressType` | [IpAddressType](shapes-6.md#ipaddresstype) | no |  | The IP address type for the endpoint. |
| `DnsOptions` | [DnsOptionsSpecification](shapes-2.md#dnsoptionsspecification) | no |  | The DNS options for the endpoint. |
| `PrivateDnsEnabled` | boolean | no |  | (Interface endpoint) Indicates whether a private hosted zone is associated with the VPC. |
| `SubnetConfigurations` | list<[SubnetConfiguration](shapes-10.md#subnetconfiguration)> | no |  | The subnet configurations for the endpoint. |

Response (`ModifyVpcEndpointResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | boolean |  | Returns `true` if the request succeeds; otherwise, it returns an error. |

### `ModifyVpcEndpointConnectionNotification`

- Modifies a connection notification for VPC endpoint or VPC endpoint service. You can change the SNS topic for the notification, or the events for which to be notified.
- HTTP: `POST /` with `Action=ModifyVpcEndpointConnectionNotification`
- CLI: `aws ec2 modify-vpc-endpoint-connection-notification`
- boto3: `modify_vpc_endpoint_connection_notification` (client `ec2`)
- IAM actions: `ec2:ModifyVpcEndpointConnectionNotification`

Request (`ModifyVpcEndpointConnectionNotificationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `ConnectionNotificationId` | string | yes |  | The ID of the notification. |
| `ConnectionNotificationArn` | string | no |  | The ARN for the SNS topic for the notification. |
| `ConnectionEvents` | list<string> | no |  | The events for the endpoint. Valid values are `Accept`, `Connect`, `Delete`, and `Reject`. |

Response (`ModifyVpcEndpointConnectionNotificationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReturnValue` | boolean |  | Returns `true` if the request succeeds; otherwise, it returns an error. |

### `ModifyVpcEndpointPayerResponsibility`

- Modifies the billing account for VPC endpoint usage/charges.
- HTTP: `POST /` with `Action=ModifyVpcEndpointPayerResponsibility`
- CLI: `aws ec2 modify-vpc-endpoint-payer-responsibility`
- boto3: `modify_vpc_endpoint_payer_responsibility` (client `ec2`)
- IAM actions: `ec2:ModifyVpcEndpointPayerResponsibility`

Request (`ModifyVpcEndpointPayerResponsibilityRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `ServiceId` | string | no |  | The ID of the VPC endpoint service. |
| `VpcEndpointId` | string | yes |  | The ID of the VPC endpoint. |
| `PayerResponsibility` | [PayerResponsibilityType](shapes-8.md#payerresponsibilitytype) | yes |  | The Amazon Web Services account to which the usage of VPC endpoint is charged. |
| `Scope` | [PayerResponsibilityScope](shapes-8.md#payerresponsibilityscope) | yes |  | The scope of usage/charges for which the billing account is being modified. |

Response (`ModifyVpcEndpointPayerResponsibilityResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VpcEndpointId` | string |  | The ID of the VPC endpoint. |
| `PayerResponsibilities` | list<[PayerResponsibilityEntry](shapes-8.md#payerresponsibilityentry)> |  | The payer responsibility settings for the VPC endpoint. |

### `ModifyVpcEndpointServiceConfiguration`

- Modifies the attributes of the specified VPC endpoint service configuration.<br>If you set or modify the private DNS name, you must prove that you own the private DNS domain name.
- HTTP: `POST /` with `Action=ModifyVpcEndpointServiceConfiguration`
- CLI: `aws ec2 modify-vpc-endpoint-service-configuration`
- boto3: `modify_vpc_endpoint_service_configuration` (client `ec2`)
- IAM actions: `ec2:ModifyVpcEndpointServiceConfiguration`

Request (`ModifyVpcEndpointServiceConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `ServiceId` | string | yes |  | The ID of the service. |
| `PrivateDnsName` | string | no |  | (Interface endpoint configuration) The private DNS name to assign to the endpoint service. |
| `RemovePrivateDnsName` | boolean | no |  | (Interface endpoint configuration) Removes the private DNS name of the endpoint service. |
| `AcceptanceRequired` | boolean | no |  | Indicates whether requests to create an endpoint to the service must be accepted. |
| `AddNetworkLoadBalancerArns` | list<string> | no |  | The Amazon Resource Names (ARNs) of Network Load Balancers to add to the service configuration. |
| `RemoveNetworkLoadBalancerArns` | list<string> | no |  | The Amazon Resource Names (ARNs) of Network Load Balancers to remove from the service configuration. |
| `AddGatewayLoadBalancerArns` | list<string> | no |  | The Amazon Resource Names (ARNs) of Gateway Load Balancers to add to the service configuration. |
| `RemoveGatewayLoadBalancerArns` | list<string> | no |  | The Amazon Resource Names (ARNs) of Gateway Load Balancers to remove from the service configuration. |
| `AddSupportedIpAddressTypes` | list<string> | no |  | The IP address types to add to the service configuration. |
| `RemoveSupportedIpAddressTypes` | list<string> | no |  | The IP address types to remove from the service configuration. |
| `AddSupportedRegions` | list<string> | no |  | The supported Regions to add to the service configuration. |
| `RemoveSupportedRegions` | list<string> | no |  | The supported Regions to remove from the service configuration. |

Response (`ModifyVpcEndpointServiceConfigurationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | boolean |  | Returns `true` if the request succeeds; otherwise, it returns an error. |

### `ModifyVpcEndpointServicePayerResponsibility`

- Modifies the payer responsibility for your VPC endpoint service.
- HTTP: `POST /` with `Action=ModifyVpcEndpointServicePayerResponsibility`
- CLI: `aws ec2 modify-vpc-endpoint-service-payer-responsibility`
- boto3: `modify_vpc_endpoint_service_payer_responsibility` (client `ec2`)
- IAM actions: `ec2:ModifyVpcEndpointServicePayerResponsibility`

Request (`ModifyVpcEndpointServicePayerResponsibilityRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `ServiceId` | string | yes |  | The ID of the service. |
| `PayerResponsibility` | [PayerResponsibility](shapes-8.md#payerresponsibility) | yes |  | The entity that is responsible for the endpoint costs. The default is the endpoint owner. If you set the payer responsibility to the service owner, you cannot set it back to the endpoint owner. |

Response (`ModifyVpcEndpointServicePayerResponsibilityResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReturnValue` | boolean |  | Returns `true` if the request succeeds; otherwise, it returns an error. |

### `ModifyVpcEndpointServicePermissions`

- Modifies the permissions for your VPC endpoint service. You can add or remove permissions for service consumers (Amazon Web Services accounts, users, and IAM roles) to connect to your endpoint service. Principal ARNs with path components aren't supported.<br>If you grant permissions to all principals, the service is public. Any users who know the name of a public service can send a request to attach an endpoint. If the service does not require manual approval, attachments are automatically approved.<br>By default, principals that you grant permissions to can create VPC endpoints that connect to your endpoint service. For Gateway Load Balancer endpoint services, you can instead grant permissions so that principals can create transit gateway attachments that connect to your endpoint service. To do so, specify `transit-gateway-attachment` for `PermissionType`. The two permission types are independent. A principal can have either or both.
- HTTP: `POST /` with `Action=ModifyVpcEndpointServicePermissions`
- CLI: `aws ec2 modify-vpc-endpoint-service-permissions`
- boto3: `modify_vpc_endpoint_service_permissions` (client `ec2`)
- IAM actions: `ec2:ModifyVpcEndpointServicePermissions`

Request (`ModifyVpcEndpointServicePermissionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `ServiceId` | string | yes |  | The ID of the service. |
| `AddAllowedPrincipals` | list<string> | no |  | The Amazon Resource Names (ARN) of the principals. Permissions are granted to the principals in this list. To grant permissions to all principals, specify an asterisk (\*). |
| `RemoveAllowedPrincipals` | list<string> | no |  | The Amazon Resource Names (ARN) of the principals. Permissions are revoked for principals in this list. |
| `PermissionType` | [PermissionType](shapes-8.md#permissiontype) | no |  | The type of permission to add or remove. The permission type applies to all principals in `AddAllowedPrincipals` and `RemoveAllowedPrincipals`.<br>- `vpc-endpoint` - Principals can create VPC endpoints that connect to the endpoint service.<br>- `transit-gateway-attachment` - Principals can create transit gateway attachments that connect to the endpoint service. This permission type is supported only for Gateway Load Balancer endpoint services. You can grant it only to Amazon Web Services accounts (`arn:aws:iam::account-id:root`). You can't grant it to users, IAM roles, organizations, organizational units, or all principals (\*).<br>Default: `vpc-endpoint` |

Response (`ModifyVpcEndpointServicePermissionsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AddedPrincipals` | list<[AddedPrincipal](shapes-8.md#addedprincipal)> |  | Information about the added principals. |
| `ReturnValue` | boolean |  | Returns `true` if the request succeeds; otherwise, it returns an error. |

### `ModifyVpcPeeringConnectionOptions`

- Modifies the VPC peering connection options on one side of a VPC peering connection.<br>If the peered VPCs are in the same Amazon Web Services account, you can enable DNS resolution for queries from the local VPC. This ensures that queries from the local VPC resolve to private IP addresses in the peer VPC. This option is not available if the peered VPCs are in different Amazon Web Services accounts or different Regions. For peered VPCs in different Amazon Web Services accounts, each Amazon Web Services account owner must initiate a separate request to modify the peering connection options. For inter-region peering connections, you must use the Region for the requester VPC to modify the requester VPC peering options and the Region for the accepter VPC to modify the accepter VPC peering options. To verify which VPCs are the accepter and the requester for a VPC peering connection, use the DescribeVpcPeeringConnections command.<br>Multipath resilience replicates the traffic of an inter-Region VPC peering connection across multiple network paths. You can allow multipath resilience for your side of the connection if both of its Regions are supported. It takes effect only when both the requester and the accepter allow it. Additional charges apply when multipath resilience is in effect. For more information, see [Amazon VPC pricing](http://aws.amazon.com/vpc/pricing/). To check whether multipath resilience is in effect, use DescribeVpcPeeringConnections and check `multipathResilienceStatus`.
- HTTP: `POST /` with `Action=ModifyVpcPeeringConnectionOptions`
- CLI: `aws ec2 modify-vpc-peering-connection-options`
- boto3: `modify_vpc_peering_connection_options` (client `ec2`)
- IAM actions: `ec2:ModifyVpcPeeringConnectionOptions`

Request (`ModifyVpcPeeringConnectionOptionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccepterPeeringConnectionOptions` | [PeeringConnectionOptionsRequest](shapes-8.md#peeringconnectionoptionsrequest) | no |  | The VPC peering connection options for the accepter VPC. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `RequesterPeeringConnectionOptions` | [PeeringConnectionOptionsRequest](shapes-8.md#peeringconnectionoptionsrequest) | no |  | The VPC peering connection options for the requester VPC. |
| `VpcPeeringConnectionId` | string | yes |  | The ID of the VPC peering connection. |

Response (`ModifyVpcPeeringConnectionOptionsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AccepterPeeringConnectionOptions` | [PeeringConnectionOptions](shapes-8.md#peeringconnectionoptions) |  | Information about the VPC peering connection options for the accepter VPC. |
| `RequesterPeeringConnectionOptions` | [PeeringConnectionOptions](shapes-8.md#peeringconnectionoptions) |  | Information about the VPC peering connection options for the requester VPC. |

### `ModifyVpcTenancy`

- Modifies the instance tenancy attribute of the specified VPC. You can change the instance tenancy attribute of a VPC to `default` only. You cannot change the instance tenancy attribute to `dedicated`.<br>After you modify the tenancy of the VPC, any new instances that you launch into the VPC have a tenancy of `default`, unless you specify otherwise during launch. The tenancy of any existing instances in the VPC is not affected.<br>For more information, see [Dedicated Instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/dedicated-instance.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=ModifyVpcTenancy`
- CLI: `aws ec2 modify-vpc-tenancy`
- boto3: `modify_vpc_tenancy` (client `ec2`)
- IAM actions: `ec2:ModifyVpcTenancy`

Request (`ModifyVpcTenancyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcId` | string | yes |  | The ID of the VPC. |
| `InstanceTenancy` | [VpcTenancy](shapes-15.md#vpctenancy) | yes |  | The instance tenancy attribute for the VPC. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`ModifyVpcTenancyResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReturnValue` | boolean |  | Returns `true` if the request succeeds; otherwise, returns an error. |

### `ModifyVpnConnection`

- Modifies the customer gateway or the target gateway of an Amazon Web Services Site-to-Site VPN connection. To modify the target gateway, the following migration options are available:<br>- An existing virtual private gateway to a new virtual private gateway<br>- An existing virtual private gateway to a transit gateway<br>- An existing transit gateway to a new transit gateway<br>- An existing transit gateway to a virtual private gateway<br>Before you perform the migration to the new gateway, you must configure the new gateway. Use CreateVpnGateway to create a virtual private gateway, or CreateTransitGateway to create a transit gateway.<br>This step is required when you migrate from a virtual private gateway with static routes to a transit gateway.<br>You must delete the static routes before you migrate to the new gateway.<br>Keep a copy of the static route before you delete it. You will need to add back these routes to the transit gateway after the VPN connection migration is complete.<br>After you migrate to the new gateway, you might need to modify your VPC route table. Use CreateRoute and DeleteRoute to make the changes described in [Update VPC route tables](https://docs.aws.amazon.com/vpn/latest/s2svpn/modify-vpn-target.html#step-update-routing) in the Amazon Web Services Site-to-Site VPN User Guide.<br>When the new gateway is a transit gateway, modify the transit gateway route table to allow traffic between the VPC and the Amazon Web Services Site-to-Site VPN connection. Use CreateTransitGatewayRoute to add the routes.<br>If you deleted VPN static routes, you must add the static routes to the transit gateway route table.<br>After you perform this operation, the VPN endpoint's IP addresses on the Amazon Web Services side and the tunnel options remain intact. Your Amazon Web Services Site-to-Site VPN connection will be temporarily unavailable for a brief period while we provision the new endpoints.
- HTTP: `POST /` with `Action=ModifyVpnConnection`
- CLI: `aws ec2 modify-vpn-connection`
- boto3: `modify_vpn_connection` (client `ec2`)
- IAM actions: `ec2:ModifyVpnConnection`

Request (`ModifyVpnConnectionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpnConnectionId` | string | yes |  | The ID of the VPN connection. |
| `TransitGatewayId` | string | no |  | The ID of the transit gateway. |
| `CustomerGatewayId` | string | no |  | The ID of the customer gateway at your end of the VPN connection. |
| `VpnGatewayId` | string | no |  | The ID of the virtual private gateway at the Amazon Web Services side of the VPN connection. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`ModifyVpnConnectionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VpnConnection` | [VpnConnection](shapes-15.md#vpnconnection) |  | Information about the VPN connection. |

### `ModifyVpnConnectionOptions`

- Modifies the connection options for your Site-to-Site VPN connection.<br>When you modify the VPN connection options, the VPN endpoint IP addresses on the Amazon Web Services side do not change, and the tunnel options do not change. Your VPN connection will be temporarily unavailable for a brief period while the VPN connection is updated.
- HTTP: `POST /` with `Action=ModifyVpnConnectionOptions`
- CLI: `aws ec2 modify-vpn-connection-options`
- boto3: `modify_vpn_connection_options` (client `ec2`)
- IAM actions: `ec2:ModifyVpnConnectionOptions`

Request (`ModifyVpnConnectionOptionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpnConnectionId` | string | yes |  | The ID of the Site-to-Site VPN connection. |
| `LocalIpv4NetworkCidr` | string | no |  | The IPv4 CIDR on the customer gateway (on-premises) side of the VPN connection.<br>Default: `0.0.0.0/0` |
| `RemoteIpv4NetworkCidr` | string | no |  | The IPv4 CIDR on the Amazon Web Services side of the VPN connection.<br>Default: `0.0.0.0/0` |
| `LocalIpv6NetworkCidr` | string | no |  | The IPv6 CIDR on the customer gateway (on-premises) side of the VPN connection.<br>Default: `::/0` |
| `RemoteIpv6NetworkCidr` | string | no |  | The IPv6 CIDR on the Amazon Web Services side of the VPN connection.<br>Default: `::/0` |
| `TunnelBandwidth` | [VpnTunnelBandwidth](shapes-15.md#vpntunnelbandwidth) | no |  | The desired bandwidth specification for the VPN connection. `standard` supports up to 1.25 Gbps per tunnel, while `large` supports up to 5 Gbps per tunnel. Large bandwidth is only available for VPN connections attached to a transit gateway or to Cloud WAN. The default value is `standard`. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`ModifyVpnConnectionOptionsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VpnConnection` | [VpnConnection](shapes-15.md#vpnconnection) |  | Information about the VPN connection. |

### `ModifyVpnTunnelCertificate`

- Modifies the VPN tunnel endpoint certificate.
- HTTP: `POST /` with `Action=ModifyVpnTunnelCertificate`
- CLI: `aws ec2 modify-vpn-tunnel-certificate`
- boto3: `modify_vpn_tunnel_certificate` (client `ec2`)
- IAM actions: `ec2:ModifyVpnTunnelCertificate`

Request (`ModifyVpnTunnelCertificateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpnConnectionId` | string | yes |  | The ID of the Amazon Web Services Site-to-Site VPN connection. |
| `VpnTunnelOutsideIpAddress` | string | yes |  | The external IP address of the VPN tunnel. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`ModifyVpnTunnelCertificateResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VpnConnection` | [VpnConnection](shapes-15.md#vpnconnection) |  | Information about the VPN connection. |

### `ModifyVpnTunnelOptions`

- Modifies the options for a VPN tunnel in an Amazon Web Services Site-to-Site VPN connection. You can modify multiple options for a tunnel in a single request, but you can only modify one tunnel at a time. For more information, see [Site-to-Site VPN tunnel options for your Site-to-Site VPN connection](https://docs.aws.amazon.com/vpn/latest/s2svpn/VPNTunnels.html) in the Amazon Web Services Site-to-Site VPN User Guide.
- HTTP: `POST /` with `Action=ModifyVpnTunnelOptions`
- CLI: `aws ec2 modify-vpn-tunnel-options`
- boto3: `modify_vpn_tunnel_options` (client `ec2`)
- IAM actions: `ec2:ModifyVpnTunnelOptions`

Request (`ModifyVpnTunnelOptionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpnConnectionId` | string | yes |  | The ID of the Amazon Web Services Site-to-Site VPN connection. |
| `VpnTunnelOutsideIpAddress` | string | yes |  | The external IP address of the VPN tunnel. |
| `TunnelOptions` | [ModifyVpnTunnelOptionsSpecification](shapes-15.md#modifyvpntunneloptionsspecification) | yes | sensitive | The tunnel options to modify. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `SkipTunnelReplacement` | boolean | no |  | Choose whether or not to trigger immediate tunnel replacement. This is only applicable when turning on or off `EnableTunnelLifecycleControl`.<br>Valid values: `True` \| `False` |
| `PreSharedKeyStorage` | string | no |  | Specifies the storage mode for the pre-shared key (PSK). Valid values are `Standard` (stored in Site-to-Site VPN service) or `SecretsManager` (stored in Amazon Web Services Secrets Manager). |

Response (`ModifyVpnTunnelOptionsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VpnConnection` | [VpnConnection](shapes-15.md#vpnconnection) |  | Information about the VPN connection. |

### `MonitorInstances`

- Enables detailed monitoring for a running instance. Otherwise, basic monitoring is enabled. For more information, see [Monitor your instances using CloudWatch](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/using-cloudwatch.html) in the Amazon EC2 User Guide.<br>To disable detailed monitoring, see [UnmonitorInstances](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_UnmonitorInstances.html).
- HTTP: `POST /` with `Action=MonitorInstances`
- CLI: `aws ec2 monitor-instances`
- boto3: `monitor_instances` (client `ec2`)
- IAM actions: `ec2:MonitorInstances`

Request (`MonitorInstancesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceIds` | list<string> | yes |  | The IDs of the instances. |
| `MetricCategoryIds` | list<string> | no |  | The IDs of the metric categories to associate with the instances. The specified metric categories are added to any metric categories that are already associated with the instances. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`MonitorInstancesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InstanceMonitorings` | list<[InstanceMonitoring](shapes-7.md#instancemonitoring)> |  | The monitoring information. |

### `MoveAddressToVpc`

- Note:<br>This action is deprecated.<br>Moves an Elastic IP address from the EC2-Classic platform to the EC2-VPC platform. The Elastic IP address must be allocated to your account for more than 24 hours, and it must not be associated with an instance. After the Elastic IP address is moved, it is no longer available for use in the EC2-Classic platform. You cannot move an Elastic IP address that was originally allocated for use in the EC2-VPC platform to the EC2-Classic platform.
- HTTP: `POST /` with `Action=MoveAddressToVpc`
- CLI: `aws ec2 move-address-to-vpc`
- boto3: `move_address_to_vpc` (client `ec2`)
- IAM actions: `ec2:MoveAddressToVpc`

Request (`MoveAddressToVpcRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `PublicIp` | string | yes |  | The Elastic IP address. |

Response (`MoveAddressToVpcResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AllocationId` | string |  | The allocation ID for the Elastic IP address. |
| `Status` | [Status](shapes-10.md#status) |  | The status of the move of the IP address. |

Example from the model (`smithy.api#examples` of `MoveAddressToVpc`, lines 118799-118808 of the model file, verbatim): To move an address to EC2-VPC

```json
          {
            "title": "To move an address to EC2-VPC",
            "documentation": "This example moves the specified Elastic IP address to the EC2-VPC platform.",
            "input": {
              "PublicIp": "54.123.4.56"
            },
            "output": {
              "Status": "MoveInProgress"
            }
          }
```

### `MoveByoipCidrToIpam`

- Move a BYOIPv4 CIDR to IPAM from a public IPv4 pool.<br>If you already have a BYOIPv4 CIDR with Amazon Web Services, you can move the CIDR to IPAM from a public IPv4 pool. You cannot move an IPv6 CIDR to IPAM. If you are bringing a new IP address to Amazon Web Services for the first time, complete the steps in [Tutorial: BYOIP address CIDRs to IPAM](https://docs.aws.amazon.com/vpc/latest/ipam/tutorials-byoip-ipam.html).
- HTTP: `POST /` with `Action=MoveByoipCidrToIpam`
- CLI: `aws ec2 move-byoip-cidr-to-ipam`
- boto3: `move_byoip_cidr_to_ipam` (client `ec2`)
- IAM actions: `ec2:MoveByoipCidrToIpam`

Request (`MoveByoipCidrToIpamRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Cidr` | string | yes |  | The BYOIP CIDR. |
| `IpamPoolId` | string | yes |  | The IPAM pool ID. |
| `IpamPoolOwner` | string | yes |  | The Amazon Web Services account ID of the owner of the IPAM pool. |

Response (`MoveByoipCidrToIpamResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ByoipCidr` | [ByoipCidr](shapes-1.md#byoipcidr) |  | The BYOIP CIDR. |

### `MoveCapacityReservationInstances`

- Move available capacity from a source Capacity Reservation to a destination Capacity Reservation. The source Capacity Reservation and the destination Capacity Reservation must be `active`, owned by your Amazon Web Services account, and share the following:<br>- Instance type<br>- Platform<br>- Availability Zone<br>- Tenancy<br>- Placement group<br>- Capacity Reservation end time - `At specific time` or `Manually`.
- HTTP: `POST /` with `Action=MoveCapacityReservationInstances`
- CLI: `aws ec2 move-capacity-reservation-instances`
- boto3: `move_capacity_reservation_instances` (client `ec2`)
- IAM actions: `ec2:MoveCapacityReservationInstances`

Request (`MoveCapacityReservationInstancesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensure Idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `SourceCapacityReservationId` | string | yes |  | The ID of the Capacity Reservation from which you want to move capacity. |
| `DestinationCapacityReservationId` | string | yes |  | The ID of the Capacity Reservation that you want to move capacity into. |
| `InstanceCount` | integer | yes |  | The number of instances that you want to move from the source Capacity Reservation. |

Response (`MoveCapacityReservationInstancesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SourceCapacityReservation` | [CapacityReservation](shapes-15.md#capacityreservation) |  | Information about the source Capacity Reservation. |
| `DestinationCapacityReservation` | [CapacityReservation](shapes-15.md#capacityreservation) |  | Information about the destination Capacity Reservation. |
| `InstanceCount` | integer |  | The number of instances that were moved from the source Capacity Reservation to the destination Capacity Reservation. |

### `ProvisionByoipCidr`

- Provisions an IPv4 or IPv6 address range for use with your Amazon Web Services resources through bring your own IP addresses (BYOIP) and creates a corresponding address pool. After the address range is provisioned, it is ready to be advertised.<br>Amazon Web Services verifies that you own the address range and are authorized to advertise it. You must ensure that the address range is registered to you and that you created an RPKI ROA to authorize Amazon ASNs 16509 and 14618 to advertise the address range. For the Amazon Web Services GovCloud (US) Regions, authorize only ASN 8987. For the Amazon Web Services European Sovereign Cloud, authorize ASNs 16509 and 214101. For more information, see [Bring your own IP addresses (BYOIP)](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-byoip.html) in the Amazon EC2 User Guide.<br>Provisioning an address range is an asynchronous operation, so the call returns immediately, but the address range is not ready to use until its status changes from `pending-provision` to `provisioned`. For more information, see [Onboard your address range](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/byoip-onboard.html).
- HTTP: `POST /` with `Action=ProvisionByoipCidr`
- CLI: `aws ec2 provision-byoip-cidr`
- boto3: `provision_byoip_cidr` (client `ec2`)
- IAM actions: `ec2:ProvisionByoipCidr`

Request (`ProvisionByoipCidrRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Cidr` | string | yes |  | The public IPv4 or IPv6 address range, in CIDR notation. The most specific IPv4 prefix that you can specify is /24. The most specific IPv6 address range that you can bring is /48 for CIDRs that are publicly advertisable and /56 for CIDRs that are not publicly advertisable. The address range cannot overlap with another address range that you've brought to this or another Region. |
| `CidrAuthorizationContext` | [CidrAuthorizationContext](shapes-2.md#cidrauthorizationcontext) | no |  | A signed document that proves that you are authorized to bring the specified IP address range to Amazon using BYOIP. |
| `PubliclyAdvertisable` | boolean | no |  | (IPv6 only) Indicate whether the address range will be publicly advertised to the internet.<br>Default: true |
| `Description` | string | no |  | A description for the address range and the address pool. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `PoolTagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to apply to the address pool. |
| `MultiRegion` | boolean | no |  | Reserved. |
| `NetworkBorderGroup` | string | no |  | If you have [Local Zones](https://docs.aws.amazon.com/local-zones/latest/ug/how-local-zones-work.html) enabled, you can choose a network border group for Local Zones when you provision and advertise a BYOIPv4 CIDR. Choose the network border group carefully as the EIP and the Amazon Web Services resource it is associated with must reside in the same network border group.<br>You can provision BYOIP address ranges to and advertise them in the following Local Zone network border groups:<br>- us-east-1-dfw-2<br>- us-west-2-lax-1<br>- us-west-2-phx-2<br>Note:<br>You cannot provision or advertise BYOIPv6 address ranges in Local Zones at this time. |

Response (`ProvisionByoipCidrResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ByoipCidr` | [ByoipCidr](shapes-1.md#byoipcidr) |  | Information about the address range. |

### `ProvisionIpamByoasn`

- Provisions your Autonomous System Number (ASN) for use in your Amazon Web Services account. This action requires authorization context for Amazon to bring the ASN to an Amazon Web Services account. For more information, see [Tutorial: Bring your ASN to IPAM](https://docs.aws.amazon.com/vpc/latest/ipam/tutorials-byoasn.html) in the Amazon VPC IPAM guide.
- HTTP: `POST /` with `Action=ProvisionIpamByoasn`
- CLI: `aws ec2 provision-ipam-byoasn`
- boto3: `provision_ipam_byoasn` (client `ec2`)
- IAM actions: `ec2:ProvisionIpamByoasn`

Request (`ProvisionIpamByoasnRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `IpamId` | string | yes |  | An IPAM ID. |
| `Asn` | string | yes |  | A public 2-byte or 4-byte ASN. |
| `AsnAuthorizationContext` | [AsnAuthorizationContext](shapes-1.md#asnauthorizationcontext) | yes |  | An ASN authorization context. |

Response (`ProvisionIpamByoasnResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Byoasn` | [Byoasn](shapes-1.md#byoasn) |  | An ASN and BYOIP CIDR association. |

### `ProvisionIpamPoolCidr`

- Provision a CIDR to an IPAM pool. You can use this action to provision new CIDRs to a top-level pool or to transfer a CIDR from a top-level pool to a pool within it.<br>For more information, see [Provision CIDRs to pools](https://docs.aws.amazon.com/vpc/latest/ipam/prov-cidr-ipam.html) in the Amazon VPC IPAM User Guide.
- HTTP: `POST /` with `Action=ProvisionIpamPoolCidr`
- CLI: `aws ec2 provision-ipam-pool-cidr`
- boto3: `provision_ipam_pool_cidr` (client `ec2`)
- IAM actions: `ec2:ProvisionIpamPoolCidr`

Request (`ProvisionIpamPoolCidrRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `IpamPoolId` | string | yes |  | The ID of the IPAM pool to which you want to assign a CIDR. |
| `Cidr` | string | no |  | The CIDR you want to assign to the IPAM pool. Either "NetmaskLength" or "Cidr" is required. This value will be null if you specify "NetmaskLength" and will be filled in during the provisioning process. |
| `CidrAuthorizationContext` | [IpamCidrAuthorizationContext](shapes-6.md#ipamcidrauthorizationcontext) | no |  | A signed document that proves that you are authorized to bring a specified IP address range to Amazon using BYOIP. This option only applies to IPv4 and IPv6 pools in the public scope. |
| `NetmaskLength` | integer | no |  | The netmask length of the CIDR you'd like to provision to a pool. Can be used for provisioning Amazon-provided IPv6 CIDRs to top-level pools and for provisioning CIDRs to pools with source pools. Cannot be used to provision BYOIP CIDRs to top-level pools. Either "NetmaskLength" or "Cidr" is required. |
| `ClientToken` | string | no |  | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |
| `VerificationMethod` | [VerificationMethod](shapes-13.md#verificationmethod) | no |  | The method for verifying control of a public IP address range. Defaults to `remarks-x509` if not specified. This option only applies to IPv4 and IPv6 pools in the public scope. |
| `IpamExternalResourceVerificationTokenId` | string | no |  | Verification token ID. This option only applies to IPv4 and IPv6 pools in the public scope. |

Response (`ProvisionIpamPoolCidrResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IpamPoolCidr` | [IpamPoolCidr](shapes-6.md#ipampoolcidr) |  | Information about the provisioned CIDR. |

### `ProvisionPublicIpv4PoolCidr`

- Provision a CIDR to a public IPv4 pool.<br>For more information about IPAM, see [What is IPAM?](https://docs.aws.amazon.com/vpc/latest/ipam/what-is-it-ipam.html) in the Amazon VPC IPAM User Guide.
- HTTP: `POST /` with `Action=ProvisionPublicIpv4PoolCidr`
- CLI: `aws ec2 provision-public-ipv4-pool-cidr`
- boto3: `provision_public_ipv4_pool_cidr` (client `ec2`)
- IAM actions: `ec2:ProvisionPublicIpv4PoolCidr`

Request (`ProvisionPublicIpv4PoolCidrRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `IpamPoolId` | string | yes |  | The ID of the IPAM pool you would like to use to allocate this CIDR. |
| `PoolId` | string | yes |  | The ID of the public IPv4 pool you would like to use for this CIDR. |
| `NetmaskLength` | integer | yes |  | The netmask length of the CIDR you would like to allocate to the public IPv4 pool. The least specific netmask length you can define is 24. |
| `NetworkBorderGroup` | string | no |  | The Availability Zone (AZ) or Local Zone (LZ) network border group that the resource that the IP address is assigned to is in. Defaults to an AZ network border group. For more information on available Local Zones, see [Local Zone availability](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-byoip.html#byoip-zone-avail) in the Amazon EC2 User Guide. |

Response (`ProvisionPublicIpv4PoolCidrResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PoolId` | string |  | The ID of the pool that you want to provision the CIDR to. |
| `PoolAddressRange` | [PublicIpv4PoolRange](shapes-8.md#publicipv4poolrange) |  | Information about the address range of the public IPv4 pool. |

### `PurchaseCapacityBlock`

- Purchase the Capacity Block for use with your account. With Capacity Blocks you ensure GPU capacity is available for machine learning (ML) workloads. You must specify the ID of the Capacity Block offering you are purchasing.
- HTTP: `POST /` with `Action=PurchaseCapacityBlock`
- CLI: `aws ec2 purchase-capacity-block`
- boto3: `purchase_capacity_block` (client `ec2`)
- IAM actions: `ec2:CreateTags`, `ec2:PurchaseCapacityBlock`

Request (`PurchaseCapacityBlockRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to apply to the Capacity Block during launch. |
| `CapacityBlockOfferingId` | string | yes |  | The ID of the Capacity Block offering. |
| `InstancePlatform` | [CapacityReservationInstancePlatform](shapes-2.md#capacityreservationinstanceplatform) | yes |  | The type of operating system for which to reserve capacity. |

Response (`PurchaseCapacityBlockResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CapacityReservation` | [CapacityReservation](shapes-15.md#capacityreservation) |  | The Capacity Reservation. |
| `CapacityBlocks` | list<[CapacityBlock](shapes-11.md#capacityblock)> |  | The Capacity Block. |
| `CapacityReservations` | list<[CapacityReservation](shapes-15.md#capacityreservation)> |  | The Capacity Reservations created as a result of the Capacity Block purchase. When a Capacity Block offering contains multiple segments, a separate Capacity Reservation is created for each segment. |

### `PurchaseCapacityBlockExtension`

- Purchase the Capacity Block extension for use with your account. You must specify the ID of the Capacity Block extension offering you are purchasing.
- HTTP: `POST /` with `Action=PurchaseCapacityBlockExtension`
- CLI: `aws ec2 purchase-capacity-block-extension`
- boto3: `purchase_capacity_block_extension` (client `ec2`)
- IAM actions: `ec2:PurchaseCapacityBlockExtension`

Request (`PurchaseCapacityBlockExtensionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapacityBlockExtensionOfferingId` | string | yes |  | The ID of the Capacity Block extension offering to purchase. |
| `CapacityReservationId` | string | yes |  | The ID of the Capacity reservation to be extended. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`PurchaseCapacityBlockExtensionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CapacityBlockExtensions` | list<[CapacityBlockExtension](shapes-1.md#capacityblockextension)> |  | The purchased Capacity Block extensions. |

### `PurchaseHostReservation`

- Purchase a reservation with configurations that match those of your Dedicated Host. You must have active Dedicated Hosts in your account before you purchase a reservation. This action results in the specified reservation being purchased and charged to your account.
- HTTP: `POST /` with `Action=PurchaseHostReservation`
- CLI: `aws ec2 purchase-host-reservation`
- boto3: `purchase_host_reservation` (client `ec2`)
- IAM actions: `ec2:CreateTags`, `ec2:PurchaseHostReservation`

Request (`PurchaseHostReservationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensuring Idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `CurrencyCode` | [CurrencyCodeValues](shapes-2.md#currencycodevalues) | no |  | The currency in which the `totalUpfrontPrice`, `LimitPrice`, and `totalHourlyPrice` amounts are specified. At this time, the only supported currency is `USD`. |
| `HostIdSet` | list<string> | yes |  | The IDs of the Dedicated Hosts with which the reservation will be associated. |
| `LimitPrice` | string | no |  | The specified limit is checked against the total upfront cost of the reservation (calculated as the offering's upfront cost multiplied by the host count). If the total upfront cost is greater than the specified price limit, the request fails. This is used to ensure that the purchase does not exceed the expected upfront cost of the purchase. At this time, the only supported currency is `USD`. For example, to indicate a limit price of USD 100, specify 100.00. |
| `OfferingId` | string | yes |  | The ID of the offering. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to apply to the Dedicated Host Reservation during purchase. |

Response (`PurchaseHostReservationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ClientToken` | string |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensuring Idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `CurrencyCode` | [CurrencyCodeValues](shapes-2.md#currencycodevalues) |  | The currency in which the `totalUpfrontPrice` and `totalHourlyPrice` amounts are specified. At this time, the only supported currency is `USD`. |
| `Purchase` | list<[Purchase](shapes-8.md#purchase)> |  | Describes the details of the purchase. |
| `TotalHourlyPrice` | string |  | The total hourly price of the reservation calculated per hour. |
| `TotalUpfrontPrice` | string |  | The total amount charged to your account when you purchase the reservation. |

### `PurchaseReservedInstancesOffering`

- Purchases a Reserved Instance for use with your account. With Reserved Instances, you pay a lower hourly rate compared to On-Demand instance pricing.<br>Use DescribeReservedInstancesOfferings to get a list of Reserved Instance offerings that match your specifications. After you've purchased a Reserved Instance, you can check for your new Reserved Instance with DescribeReservedInstances.<br>To queue a purchase for a future date and time, specify a purchase time. If you do not specify a purchase time, the default is the current time.<br>For more information, see [Reserved Instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/concepts-on-demand-reserved-instances.html) and [Sell in the Reserved Instance Marketplace](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ri-market-general.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=PurchaseReservedInstancesOffering`
- CLI: `aws ec2 purchase-reserved-instances-offering`
- boto3: `purchase_reserved_instances_offering` (client `ec2`)
- IAM actions: `ec2:PurchaseReservedInstancesOffering`

Request (`PurchaseReservedInstancesOfferingRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceCount` | integer | yes |  | The number of Reserved Instances to purchase. |
| `ReservedInstancesOfferingId` | string | yes |  | The ID of the Reserved Instance offering to purchase. |
| `PurchaseTime` | timestamp | no |  | The time at which to purchase the Reserved Instance, in UTC format (for example, YYYY-MM-DDTHH:MM:SSZ). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `LimitPrice` | [ReservedInstanceLimitPrice](shapes-9.md#reservedinstancelimitprice) | no |  | Specified for Reserved Instance Marketplace offerings to limit the total order and ensure that the Reserved Instances are not purchased at unexpected prices. |

Response (`PurchaseReservedInstancesOfferingResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReservedInstancesId` | string |  | The IDs of the purchased Reserved Instances. If your purchase crosses into a discounted pricing tier, the final Reserved Instances IDs might change. For more information, see [Crossing pricing tiers](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/concepts-reserved-instances-application.html#crossing-pricing-tiers) in the Amazon EC2 User Guide. |

### `PurchaseScheduledInstances`

- Note:<br>You can no longer purchase Scheduled Instances.<br>Purchases the Scheduled Instances with the specified schedule.<br>Scheduled Instances enable you to purchase Amazon EC2 compute capacity by the hour for a one-year term. Before you can purchase a Scheduled Instance, you must call DescribeScheduledInstanceAvailability to check for available schedules and obtain a purchase token. After you purchase a Scheduled Instance, you must call RunScheduledInstances during each scheduled time period.<br>After you purchase a Scheduled Instance, you can't cancel, modify, or resell your purchase.
- HTTP: `POST /` with `Action=PurchaseScheduledInstances`
- CLI: `aws ec2 purchase-scheduled-instances`
- boto3: `purchase_scheduled_instances` (client `ec2`)
- IAM actions: `ec2:PurchaseScheduledInstances`

Request (`PurchaseScheduledInstancesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that ensures the idempotency of the request. For more information, see [Ensuring Idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `PurchaseRequests` | list<[PurchaseRequest](shapes-8.md#purchaserequest)> | yes | length 1.. | The purchase requests. |

Response (`PurchaseScheduledInstancesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ScheduledInstanceSet` | list<[ScheduledInstance](shapes-9.md#scheduledinstance)> |  | Information about the Scheduled Instances. |

### `RebootInstances`

- Requests a reboot of the specified instances. This operation is asynchronous; it only queues a request to reboot the specified instances. The operation succeeds if the instances are valid and belong to you. Requests to reboot terminated instances are ignored.<br>If an instance does not cleanly shut down within a few minutes, Amazon EC2 performs a hard reboot.<br>For more information about troubleshooting, see [Troubleshoot an unreachable instance](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-console.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=RebootInstances`
- CLI: `aws ec2 reboot-instances`
- boto3: `reboot_instances` (client `ec2`)
- IAM actions: `ec2:RebootInstances`

Request (`RebootInstancesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceIds` | list<string> | yes |  | The instance IDs. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response: none

Example from the model (`smithy.api#examples` of `RebootInstances`, lines 126323-126332 of the model file, verbatim): To reboot an EC2 instance

```json
          {
            "title": "To reboot an EC2 instance",
            "documentation": "This example reboots the specified EC2 instance.",
            "input": {
              "InstanceIds": [
                "i-1234567890abcdef5"
              ]
            },
            "output": {}
          }
```

### `RegisterImage`

- Registers an AMI. When you're creating an instance-store backed AMI, registering the AMI is the final step in the creation process. For more information about creating AMIs, see [Create an AMI from a snapshot](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/creating-an-ami-ebs.html#creating-launching-ami-from-snapshot) and [Create an instance-store backed AMI](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/creating-an-ami-instance-store.html) in the Amazon EC2 User Guide.<br>If needed, you can deregister an AMI at any time. Any modifications you make to an AMI backed by an instance store volume invalidates its registration. If you make changes to an image, deregister the previous image and register the new image.<br>Register a snapshot of a root device volume<br>You can use `RegisterImage` to create an Amazon EBS-backed Linux AMI from a snapshot of a root device volume. You specify the snapshot using a block device mapping. You can't set the encryption state of the volume using the block device mapping. If the snapshot is encrypted, or encryption by default is enabled, the root volume of an instance launched from the AMI is encrypted.<br>For more information, see [Create an AMI from a snapshot](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/creating-an-ami-ebs.html#creating-launching-ami-from-snapshot) and [Use encryption with EBS-backed AMIs](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/AMIEncryption.html) in the Amazon EC2 User Guide.<br>Amazon Web Services Marketplace product codes<br>If any snapshots have Amazon Web Services Marketplace product codes, they are copied to the new AMI.<br>In most cases, AMIs for Windows, RedHat, SUSE, and SQL Server require correct licensing information to be present on the AMI. For more information, see [Understand AMI billing information](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ami-billing-info.html) in the Amazon EC2 User Guide. When creating an AMI from a snapshot, the `RegisterImage` operation derives the correct billing information from the snapshot's metadata, but this requires the appropriate metadata to be present. To verify if the correct billing information was applied, check the `PlatformDetails` field on the new AMI. If the field is empty or doesn't match the expected operating system code (for example, Windows, RedHat, SUSE, or SQL), the AMI creation was unsuccessful, and you should discard the AMI and instead create the AMI from an instance. For more information, see [Create an AMI from an instance](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/creating-an-ami-ebs.html#how-to-create-ebs-ami) in the Amazon EC2 User Guide.<br>If you purchase a Reserved Instance to apply to an On-Demand Instance that was launched from an AMI with a billing product code, make sure that the Reserved Instance has the matching billing product code. If you purchase a Reserved Instance without the matching billing product code, the Reserved Instance is not applied to the On-Demand Instance. For information about how to obtain the platform details and billing information of an AMI, see [Understand AMI billing information](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ami-billing-info.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=RegisterImage`
- CLI: `aws ec2 register-image`
- boto3: `register_image` (client `ec2`)
- IAM actions: `ec2:CreateTags`, `ec2:RegisterImage`

Request (`RegisterImageRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImageLocation` | string | no |  | The full path to your AMI manifest in Amazon S3 storage. The specified bucket must have the `aws-exec-read` canned access control list (ACL) to ensure that it can be accessed by Amazon EC2. For more information, see [Canned ACL](https://docs.aws.amazon.com/AmazonS3/latest/dev/acl-overview.html#canned-acl) in the Amazon S3 Service Developer Guide. |
| `BillingProducts` | list<string> | no |  | The billing product codes. Your account must be authorized to specify billing product codes.<br>If your account is not authorized to specify billing product codes, you can publish AMIs that include billable software and list them on the Amazon Web Services Marketplace. You must first register as a seller on the Amazon Web Services Marketplace. For more information, see [Getting started as an Amazon Web Services Marketplace seller](https://docs.aws.amazon.com/marketplace/latest/userguide/user-guide-for-sellers.html) and [AMI-based products in Amazon Web Services Marketplace](https://docs.aws.amazon.com/marketplace/latest/userguide/ami-products.html) in the Amazon Web Services Marketplace Seller Guide. |
| `BootMode` | [BootModeValues](shapes-1.md#bootmodevalues) | no |  | The boot mode of the AMI. A value of `uefi-preferred` indicates that the AMI supports both UEFI and Legacy BIOS.<br>Note:<br>The operating system contained in the AMI must be configured to support the specified boot mode.<br>For more information, see [Instance launch behavior with Amazon EC2 boot modes](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ami-boot.html) in the Amazon EC2 User Guide. |
| `TpmSupport` | [TpmSupportValues](shapes-12.md#tpmsupportvalues) | no |  | Set to `v2.0` to enable Trusted Platform Module (TPM) support. For more information, see [NitroTPM](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/nitrotpm.html) in the Amazon EC2 User Guide. |
| `UefiData` | string | no | length 0..64000; sensitive | Base64 representation of the non-volatile UEFI variable store. To retrieve the UEFI data, use the [GetInstanceUefiData](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_GetInstanceUefiData) command. You can inspect and modify the UEFI data by using the [python-uefivars tool](https://github.com/awslabs/python-uefivars) on GitHub. For more information, see [UEFI Secure Boot for Amazon EC2 instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/uefi-secure-boot.html) in the Amazon EC2 User Guide. |
| `ImdsSupport` | [ImdsSupportValues](shapes-4.md#imdssupportvalues) | no |  | Set to `v2.0` to indicate that IMDSv2 is specified in the AMI. Instances launched from this AMI will have `HttpTokens` automatically set to `required` so that, by default, the instance requires that IMDSv2 is used when requesting instance metadata. In addition, `HttpPutResponseHopLimit` is set to `2`. For more information, see [Configure the AMI](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/configuring-IMDS-new-instances.html#configure-IMDS-new-instances-ami-configuration) in the Amazon EC2 User Guide.<br>Note:<br>If you set the value to `v2.0`, make sure that your AMI software can support IMDSv2. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to apply to the AMI.<br>To tag the AMI, the value for `ResourceType` must be `image`. If you specify another value for `ResourceType`, the request fails.<br>To tag an AMI after it has been registered, see [CreateTags](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateTags.html). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Name` | string | yes | length 3..128 | A name for your AMI.<br>Constraints: 3-128 alphanumeric characters, parentheses (()), square brackets ([]), spaces ( ), periods (.), slashes (/), dashes (-), single quotes ('), at-signs (@), or underscores(\_) |
| `Description` | string | no | length 0..255 | A description for your AMI. |
| `Architecture` | [ArchitectureValues](shapes-1.md#architecturevalues) | no |  | The architecture of the AMI.<br>Default: For Amazon EBS-backed AMIs, `i386`. For instance store-backed AMIs, the architecture specified in the manifest file. |
| `KernelId` | string | no |  | The ID of the kernel. |
| `RamdiskId` | string | no |  | The ID of the RAM disk. |
| `RootDeviceName` | string | no |  | The device name of the root device volume (for example, `/dev/sda1`). |
| `BlockDeviceMappings` | list<[BlockDeviceMapping](shapes-14.md#blockdevicemapping)> | no |  | The block device mapping entries.<br>If you specify an Amazon EBS volume using the ID of an Amazon EBS snapshot, you can't specify the encryption state of the volume.<br>If you create an AMI on an Outpost, then all backing snapshots must be on the same Outpost or in the Region of that Outpost. AMIs on an Outpost that include local snapshots can be used to launch instances on the same Outpost only. For more information, [Create AMIs from local snapshots](https://docs.aws.amazon.com/ebs/latest/userguide/snapshots-outposts.html#ami) in the Amazon EBS User Guide. |
| `VirtualizationType` | string | no |  | The type of virtualization (`hvm` \| `paravirtual`).<br>Default: `paravirtual` |
| `SriovNetSupport` | string | no |  | Set to `simple` to enable enhanced networking with the Intel 82599 Virtual Function interface for the AMI and any instances that you launch from the AMI.<br>There is no way to disable `sriovNetSupport` at this time.<br>This option is supported only for HVM AMIs. Specifying this option with a PV AMI can make instances launched from the AMI unreachable. |
| `EnaSupport` | boolean | no |  | Set to `true` to enable enhanced networking with ENA for the AMI and any instances that you launch from the AMI.<br>This option is supported only for HVM AMIs. Specifying this option with a PV AMI can make instances launched from the AMI unreachable. |

Response (`RegisterImageResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ImageId` | string |  | The ID of the newly registered AMI. |

### `RegisterInstanceEventNotificationAttributes`

- Registers a set of tag keys to include in scheduled event notifications for your resources.<br>To remove tags, use [DeregisterInstanceEventNotificationAttributes](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DeregisterInstanceEventNotificationAttributes.html).
- HTTP: `POST /` with `Action=RegisterInstanceEventNotificationAttributes`
- CLI: `aws ec2 register-instance-event-notification-attributes`
- boto3: `register_instance_event_notification_attributes` (client `ec2`)
- IAM actions: `ec2:RegisterInstanceEventNotificationAttributes`

Request (`RegisterInstanceEventNotificationAttributesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `InstanceTagAttribute` | [RegisterInstanceTagAttributeRequest](shapes-9.md#registerinstancetagattributerequest) | yes |  | Information about the tag keys to register. |

Response (`RegisterInstanceEventNotificationAttributesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InstanceTagAttribute` | [InstanceTagNotificationAttribute](shapes-4.md#instancetagnotificationattribute) |  | The resulting set of tag keys. |

### `RegisterTransitGatewayMulticastGroupMembers`

- Registers members (network interfaces) with the transit gateway multicast group. A member is a network interface associated with a supported EC2 instance that receives multicast traffic. For more information, see [Multicast on transit gateways](https://docs.aws.amazon.com/vpc/latest/tgw/tgw-multicast-overview.html) in the Amazon Web Services Transit Gateways Guide.<br>After you add the members, use [SearchTransitGatewayMulticastGroups](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_SearchTransitGatewayMulticastGroups.html) to verify that the members were added to the transit gateway multicast group.
- HTTP: `POST /` with `Action=RegisterTransitGatewayMulticastGroupMembers`
- CLI: `aws ec2 register-transit-gateway-multicast-group-members`
- boto3: `register_transit_gateway_multicast_group_members` (client `ec2`)
- IAM actions: `ec2:RegisterTransitGatewayMulticastGroupMembers`

Request (`RegisterTransitGatewayMulticastGroupMembersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayMulticastDomainId` | string | yes |  | The ID of the transit gateway multicast domain. |
| `GroupIpAddress` | string | no |  | The IP address assigned to the transit gateway multicast group. |
| `NetworkInterfaceIds` | list<string> | yes |  | The group members' network interface IDs to register with the transit gateway multicast group. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`RegisterTransitGatewayMulticastGroupMembersResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RegisteredMulticastGroupMembers` | [TransitGatewayMulticastRegisteredGroupMembers](shapes-12.md#transitgatewaymulticastregisteredgroupmembers) |  | Information about the registered transit gateway multicast group members. |

### `RegisterTransitGatewayMulticastGroupSources`

- Registers sources (network interfaces) with the specified transit gateway multicast group.<br>A multicast source is a network interface attached to a supported instance that sends multicast traffic. For more information about supported instances, see [Multicast on transit gateways](https://docs.aws.amazon.com/vpc/latest/tgw/tgw-multicast-overview.html) in the Amazon Web Services Transit Gateways Guide.<br>After you add the source, use [SearchTransitGatewayMulticastGroups](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_SearchTransitGatewayMulticastGroups.html) to verify that the source was added to the multicast group.
- HTTP: `POST /` with `Action=RegisterTransitGatewayMulticastGroupSources`
- CLI: `aws ec2 register-transit-gateway-multicast-group-sources`
- boto3: `register_transit_gateway_multicast_group_sources` (client `ec2`)
- IAM actions: `ec2:RegisterTransitGatewayMulticastGroupSources`

Request (`RegisterTransitGatewayMulticastGroupSourcesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayMulticastDomainId` | string | yes |  | The ID of the transit gateway multicast domain. |
| `GroupIpAddress` | string | no |  | The IP address assigned to the transit gateway multicast group. |
| `NetworkInterfaceIds` | list<string> | yes |  | The group sources' network interface IDs to register with the transit gateway multicast group. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`RegisterTransitGatewayMulticastGroupSourcesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RegisteredMulticastGroupSources` | [TransitGatewayMulticastRegisteredGroupSources](shapes-12.md#transitgatewaymulticastregisteredgroupsources) |  | Information about the transit gateway multicast group sources. |

### `RejectCapacityReservationBillingOwnership`

- Rejects a request to assign billing of the available capacity of a shared Capacity Reservation to your account. For more information, see [Billing assignment for shared Amazon EC2 Capacity Reservations](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/assign-billing.html).
- HTTP: `POST /` with `Action=RejectCapacityReservationBillingOwnership`
- CLI: `aws ec2 reject-capacity-reservation-billing-ownership`
- boto3: `reject_capacity_reservation_billing_ownership` (client `ec2`)
- IAM actions: `ec2:RejectCapacityReservationBillingOwnership`

Request (`RejectCapacityReservationBillingOwnershipRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `CapacityReservationId` | string | yes |  | The ID of the Capacity Reservation for which to reject the request. |

Response (`RejectCapacityReservationBillingOwnershipResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | boolean |  | Returns `true` if the request succeeds; otherwise, it returns an error. |

### `RejectTransitGatewayClientVpnAttachment`

- Rejects a Transit Gateway attachment request for a Client VPN endpoint. The Transit Gateway owner can reject the attachment request to prevent the Client VPN endpoint from routing traffic through the Transit Gateway.
- HTTP: `POST /` with `Action=RejectTransitGatewayClientVpnAttachment`
- CLI: `aws ec2 reject-transit-gateway-client-vpn-attachment`
- boto3: `reject_transit_gateway_client_vpn_attachment` (client `ec2`)
- IAM actions: `ec2:RejectTransitGatewayClientVpnAttachment`

Request (`RejectTransitGatewayClientVpnAttachmentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayAttachmentId` | string | yes |  | The ID of the Transit Gateway attachment. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`RejectTransitGatewayClientVpnAttachmentResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGatewayClientVpnAttachment` | [TransitGatewayClientVpnAttachment](shapes-12.md#transitgatewayclientvpnattachment) |  | Information about the Transit Gateway Client VPN attachment. |

### `RejectTransitGatewayMulticastDomainAssociations`

- Rejects a request to associate cross-account subnets with a transit gateway multicast domain.
- HTTP: `POST /` with `Action=RejectTransitGatewayMulticastDomainAssociations`
- CLI: `aws ec2 reject-transit-gateway-multicast-domain-associations`
- boto3: `reject_transit_gateway_multicast_domain_associations` (client `ec2`)
- IAM actions: `ec2:RejectTransitGatewayMulticastDomainAssociations`

Request (`RejectTransitGatewayMulticastDomainAssociationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayMulticastDomainId` | string | no |  | The ID of the transit gateway multicast domain. |
| `TransitGatewayAttachmentId` | string | no |  | The ID of the transit gateway attachment. |
| `SubnetIds` | list<string> | no |  | The IDs of the subnets to associate with the transit gateway multicast domain. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`RejectTransitGatewayMulticastDomainAssociationsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Associations` | [TransitGatewayMulticastDomainAssociations](shapes-12.md#transitgatewaymulticastdomainassociations) |  | Information about the multicast domain associations. |

### `RejectTransitGatewayPeeringAttachment`

- Rejects a transit gateway peering attachment request.
- HTTP: `POST /` with `Action=RejectTransitGatewayPeeringAttachment`
- CLI: `aws ec2 reject-transit-gateway-peering-attachment`
- boto3: `reject_transit_gateway_peering_attachment` (client `ec2`)
- IAM actions: `ec2:RejectTransitGatewayPeeringAttachment`

Request (`RejectTransitGatewayPeeringAttachmentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayAttachmentId` | string | yes |  | The ID of the transit gateway peering attachment. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`RejectTransitGatewayPeeringAttachmentResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGatewayPeeringAttachment` | [TransitGatewayPeeringAttachment](shapes-12.md#transitgatewaypeeringattachment) |  | The transit gateway peering attachment. |

### `RejectTransitGatewaySseConnectAttachment`

- Rejects an SSE Connect attachment to a transit gateway. To use this operation, you must have ownership of the transit gateway and must have shared it with the SSE Connect owner using Amazon Web Services Resource Access Manager (Amazon Web Services RAM).<br>The attachment must be in the `pendingAcceptance` state. To accept the attachment, use AcceptTransitGatewaySseConnectAttachment.
- HTTP: `POST /` with `Action=RejectTransitGatewaySseConnectAttachment`
- CLI: `aws ec2 reject-transit-gateway-sse-connect-attachment`
- boto3: `reject_transit_gateway_sse_connect_attachment` (client `ec2`)
- IAM actions: `ec2:RejectTransitGatewaySseConnectAttachment`

Request (`RejectTransitGatewaySseConnectAttachmentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayAttachmentId` | string | yes |  | The ID of the SSE Connect attachment to reject. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`RejectTransitGatewaySseConnectAttachmentResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGatewayAttachment` | [TransitGatewayAttachment](shapes-12.md#transitgatewayattachment) |  | The SSE Connect attachment that you rejected, including its state. |

### `RejectTransitGatewayVpcAttachment`

- Rejects a request to attach a VPC to a transit gateway.<br>The VPC attachment must be in the `pendingAcceptance` state. Use DescribeTransitGatewayVpcAttachments to view your pending VPC attachment requests. Use AcceptTransitGatewayVpcAttachment to accept a VPC attachment request.
- HTTP: `POST /` with `Action=RejectTransitGatewayVpcAttachment`
- CLI: `aws ec2 reject-transit-gateway-vpc-attachment`
- boto3: `reject_transit_gateway_vpc_attachment` (client `ec2`)
- IAM actions: `ec2:RejectTransitGatewayVpcAttachment`

Request (`RejectTransitGatewayVpcAttachmentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayAttachmentId` | string | yes |  | The ID of the attachment. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`RejectTransitGatewayVpcAttachmentResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGatewayVpcAttachment` | [TransitGatewayVpcAttachment](shapes-13.md#transitgatewayvpcattachment) |  | Information about the attachment. |

### `RejectVpcEndpointConnections`

- Rejects VPC endpoint connection requests to your VPC endpoint service.
- HTTP: `POST /` with `Action=RejectVpcEndpointConnections`
- CLI: `aws ec2 reject-vpc-endpoint-connections`
- boto3: `reject_vpc_endpoint_connections` (client `ec2`)
- IAM actions: `ec2:RejectVpcEndpointConnections`

Request (`RejectVpcEndpointConnectionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `ServiceId` | string | yes |  | The ID of the service. |
| `VpcEndpointIds` | list<string> | yes |  | The IDs of the VPC endpoints.<br>You must specify either `VpcEndpointIds` or `TransitGatewayAttachmentIds`, but not both. |
| `TransitGatewayAttachmentIds` | list<string> | no | length 0..50 | The IDs of the transit gateway attachments to reject. This parameter is supported only for Gateway Load Balancer endpoint services.<br>You must specify either `VpcEndpointIds` or `TransitGatewayAttachmentIds`, but not both. |

Response (`RejectVpcEndpointConnectionsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Unsuccessful` | list<[UnsuccessfulItem](shapes-13.md#unsuccessfulitem)> |  | Information about the endpoints that were not rejected, if applicable. |

### `RejectVpcPeeringConnection`

- Rejects a VPC peering connection request. The VPC peering connection must be in the `pending-acceptance` state. Use the DescribeVpcPeeringConnections request to view your outstanding VPC peering connection requests. To delete an active VPC peering connection, or to delete a VPC peering connection request that you initiated, use DeleteVpcPeeringConnection.
- HTTP: `POST /` with `Action=RejectVpcPeeringConnection`
- CLI: `aws ec2 reject-vpc-peering-connection`
- boto3: `reject_vpc_peering_connection` (client `ec2`)
- IAM actions: `ec2:RejectVpcPeeringConnection`

Request (`RejectVpcPeeringConnectionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `VpcPeeringConnectionId` | string | yes |  | The ID of the VPC peering connection. |

Response (`RejectVpcPeeringConnectionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | boolean |  | Returns `true` if the request succeeds; otherwise, it returns an error. |

### `ReleaseAddress`

- Releases the specified Elastic IP address.<br>[Default VPC] Releasing an Elastic IP address automatically disassociates it from any instance that it's associated with. Alternatively, you can disassociate an Elastic IP address without releasing it.<br>[Nondefault VPC] You must disassociate the Elastic IP address before you can release it. Otherwise, Amazon EC2 returns an error (`InvalidIPAddress.InUse`).<br>After releasing an Elastic IP address, it is released to the IP address pool. Be sure to update your DNS records and any servers or devices that communicate with the address. If you attempt to release an Elastic IP address that you already released, you'll get an `AuthFailure` error if the address is already allocated to another Amazon Web Services account.<br>After you release an Elastic IP address, you might be able to recover it. For more information, see [Release an Elastic IP address](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/using-instance-addressing-eips-releasing.html).
- HTTP: `POST /` with `Action=ReleaseAddress`
- CLI: `aws ec2 release-address`
- boto3: `release_address` (client `ec2`)
- IAM actions: `ec2:ReleaseAddress`

Request (`ReleaseAddressRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AllocationId` | string | no |  | The allocation ID. This parameter is required. |
| `PublicIp` | string | no |  | Deprecated. |
| `NetworkBorderGroup` | string | no |  | The set of Availability Zones, Local Zones, or Wavelength Zones from which Amazon Web Services advertises IP addresses.<br>If you provide an incorrect network border group, you receive an `InvalidAddress.NotFound` error. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response: none

Example from the model (`smithy.api#examples` of `ReleaseAddress`, lines 127490-127496 of the model file, verbatim): To release an Elastic IP address

```json
          {
            "title": "To release an Elastic IP address",
            "documentation": "This example releases the specified Elastic IP address.",
            "input": {
              "AllocationId": "eipalloc-64d5890a"
            }
          }
```

### `ReleaseHosts`

- When you no longer want to use an On-Demand Dedicated Host it can be released. On-Demand billing is stopped and the host goes into `released` state. The host ID of Dedicated Hosts that have been released can no longer be specified in another request, for example, to modify the host. You must stop or terminate all instances on a host before it can be released.<br>When Dedicated Hosts are released, it may take some time for them to stop counting toward your limit and you may receive capacity errors when trying to allocate new Dedicated Hosts. Wait a few minutes and then try again.<br>Released hosts still appear in a DescribeHosts response.
- HTTP: `POST /` with `Action=ReleaseHosts`
- CLI: `aws ec2 release-hosts`
- boto3: `release_hosts` (client `ec2`)
- IAM actions: `ec2:ReleaseHosts`

Request (`ReleaseHostsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HostIds` | list<string> | yes |  | The IDs of the Dedicated Hosts to release. |

Response (`ReleaseHostsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Successful` | list<string> |  | The IDs of the Dedicated Hosts that were successfully released. |
| `Unsuccessful` | list<[UnsuccessfulItem](shapes-13.md#unsuccessfulitem)> |  | The IDs of the Dedicated Hosts that could not be released, including an error message. |

### `ReleaseIpamPoolAllocation`

- Release an allocation within an IPAM pool. The Region you use should be the IPAM pool locale. The locale is the Amazon Web Services Region where this IPAM pool is available for allocations. You can only use this action to release manual allocations. To remove an allocation for a resource without deleting the resource, set its monitored state to false using [ModifyIpamResourceCidr](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_ModifyIpamResourceCidr.html). For more information, see [Release an allocation](https://docs.aws.amazon.com/vpc/latest/ipam/release-alloc-ipam.html) in the Amazon VPC IPAM User Guide.<br>Note:<br>All EC2 API actions follow an [eventual consistency](https://docs.aws.amazon.com/ec2/latest/devguide/eventual-consistency.html) model.
- HTTP: `POST /` with `Action=ReleaseIpamPoolAllocation`
- CLI: `aws ec2 release-ipam-pool-allocation`
- boto3: `release_ipam_pool_allocation` (client `ec2`)
- IAM actions: `ec2:ReleaseIpamPoolAllocation`

Request (`ReleaseIpamPoolAllocationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `IpamPoolId` | string | yes |  | The ID of the IPAM pool which contains the allocation you want to release. |
| `Cidr` | string | yes |  | The CIDR of the allocation you want to release. |
| `IpamPoolAllocationId` | string | yes |  | The ID of the allocation. |

Response (`ReleaseIpamPoolAllocationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Success` | boolean |  | Indicates if the release was successful. |

### `ReplaceIamInstanceProfileAssociation`

- Replaces an IAM instance profile for the specified running instance. You can use this action to change the IAM instance profile that's associated with an instance without having to disassociate the existing IAM instance profile first.<br>Use DescribeIamInstanceProfileAssociations to get the association ID.
- HTTP: `POST /` with `Action=ReplaceIamInstanceProfileAssociation`
- CLI: `aws ec2 replace-iam-instance-profile-association`
- boto3: `replace_iam_instance_profile_association` (client `ec2`)
- IAM actions: `ec2:ReplaceIamInstanceProfileAssociation`, `iam:PassRole`

Request (`ReplaceIamInstanceProfileAssociationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IamInstanceProfile` | [IamInstanceProfileSpecification](shapes-4.md#iaminstanceprofilespecification) | yes |  | The IAM instance profile. |
| `AssociationId` | string | yes |  | The ID of the existing IAM instance profile association. |

Response (`ReplaceIamInstanceProfileAssociationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IamInstanceProfileAssociation` | [IamInstanceProfileAssociation](shapes-4.md#iaminstanceprofileassociation) |  | Information about the IAM instance profile association. |

### `ReplaceImageCriteriaInAllowedImagesSettings`

- Sets or replaces the criteria for Allowed AMIs.<br>The `ImageCriteria` can include up to:<br>- 10 `ImageCriterion`<br>Note:<br>The Allowed AMIs feature does not restrict the AMIs owned by your account. Regardless of the criteria you set, the AMIs created by your account will always be discoverable and usable by users in your account.<br>For more information, see [Control the discovery and use of AMIs in Amazon EC2 with Allowed AMIs](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-allowed-amis.html) in Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=ReplaceImageCriteriaInAllowedImagesSettings`
- CLI: `aws ec2 replace-image-criteria-in-allowed-images-settings`
- boto3: `replace_image_criteria_in_allowed_images_settings` (client `ec2`)
- IAM actions: `ec2:ReplaceImageCriteriaInAllowedImagesSettings`

Request (`ReplaceImageCriteriaInAllowedImagesSettingsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImageCriteria` | list<[ImageCriterionRequest](shapes-10.md#imagecriterionrequest)> | no |  | The list of criteria that are evaluated to determine whether AMIs are discoverable and usable in the account in the specified Amazon Web Services Region. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`ReplaceImageCriteriaInAllowedImagesSettingsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReturnValue` | boolean |  | Returns `true` if the request succeeds; otherwise, it returns an error. |

### `ReplaceImageInstanceTypeSpecification`

- Replaces or removes the instance type specification for an AMI. The instance type specification defines which instance types are compatible with the AMI.<br>When you launch an instance using [RunInstances](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_RunInstances.html), Amazon EC2 validates the requested instance type against the AMI's instance type specification. If the instance type is not compatible, the request fails with an `InvalidParameterCombination` error.<br>You can specify supported instance types, unsupported instance types, or both. The evaluation logic is as follows:<br>- No specification set – all instance types are allowed.<br>- Only `UnsupportedInstanceTypes` set – All instance types are allowed except those that match the unsupported list.<br>- `SupportedInstanceTypes` set – The instance type must match the supported list and must not match the unsupported list.<br>Instance type entries support wildcard patterns using `*` (for example, `t3.*` matches all t3 sizes).<br>To remove an existing instance type specification, omit the `InstanceTypeSpecification` parameter or set it to `null`.<br>To set the instance type specification, you must be the AMI owner. You cannot set an instance type specification on an AMI that is listed in Amazon Web Services Marketplace, and you cannot list an AMI in Amazon Web Services Marketplace if it has an instance type specification set.
- HTTP: `POST /` with `Action=ReplaceImageInstanceTypeSpecification`
- CLI: `aws ec2 replace-image-instance-type-specification`
- boto3: `replace_image_instance_type_specification` (client `ec2`)
- IAM actions: `ec2:ReplaceImageInstanceTypeSpecification`

Request (`ReplaceImageInstanceTypeSpecificationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImageId` | string | yes |  | The ID of the AMI. |
| `InstanceTypeSpecification` | [InstanceTypeSpecificationRequest](shapes-6.md#instancetypespecificationrequest) | no |  | The instance type specification to set on the AMI. Omit this parameter to remove the existing instance type specification. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`ReplaceImageInstanceTypeSpecificationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReturnValue` | boolean |  | Returns `true` if the request succeeds; otherwise, it returns an error. |

### `ReplaceNetworkAclAssociation`

- Changes which network ACL a subnet is associated with. By default when you create a subnet, it's automatically associated with the default network ACL. For more information, see [Network ACLs](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-network-acls.html) in the Amazon VPC User Guide.<br>This is an idempotent operation.
- HTTP: `POST /` with `Action=ReplaceNetworkAclAssociation`
- CLI: `aws ec2 replace-network-acl-association`
- boto3: `replace_network_acl_association` (client `ec2`)
- IAM actions: `ec2:ReplaceNetworkAclAssociation`

Request (`ReplaceNetworkAclAssociationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `AssociationId` | string | yes |  | The ID of the current association between the original network ACL and the subnet. |
| `NetworkAclId` | string | yes |  | The ID of the new network ACL to associate with the subnet. |

Response (`ReplaceNetworkAclAssociationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NewAssociationId` | string |  | The ID of the new association. |

Example from the model (`smithy.api#examples` of `ReplaceNetworkAclAssociation`, lines 127902-127912 of the model file, verbatim): To replace the network ACL associated with a subnet

```json
          {
            "title": "To replace the network ACL associated with a subnet",
            "documentation": "This example associates the specified network ACL with the subnet for the specified network ACL association.",
            "input": {
              "AssociationId": "aclassoc-e5b95c8c",
              "NetworkAclId": "acl-5fb85d36"
            },
            "output": {
              "NewAssociationId": "aclassoc-3999875b"
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ec2/service/2016-11-15/ec2-2016-11-15.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: the model description of the operation `MoveAddressToVpc` says "This action is deprecated.".
- Deprecated: input members of the operation `ReleaseAddress`: the model description of `PublicIp` says "Deprecated.".
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ec2.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `MoveAddressToVpc`: `ec2:MoveAddressToVpc` (linked to https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_MoveAddressToVpc.html).
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/ec2/2016-11-15/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/ec2/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.
- Interim update: the section `RejectTransitGatewaySseConnectAttachment` on this page is generated from api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, the Service Authorization Reference retrieved 2026-12-23, botocore 1.45.7 and AWS CLI 2.44.7; the rest of this page is as described by the Source lines above.

## Related

- [README](README.md)
