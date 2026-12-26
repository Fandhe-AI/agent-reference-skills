---
source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/ec2/service/2016-11-15/ec2-2016-11-15.json
---

# Amazon Elastic Compute Cloud operations (ec2) (part 19/19)

## Signature / Usage

Operations of `ec2` (sdkId `EC2`, protocol `ec2Query`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `CreateVolume`

- Creates an EBS volume that can be attached to an instance in the same Availability Zone.<br>You can create a new empty volume or restore a volume from an EBS snapshot. Any Amazon Web Services Marketplace product codes from the snapshot are propagated to the volume.<br>You can create encrypted volumes. Encrypted volumes must be attached to instances that support Amazon EBS encryption. Volumes that are created from encrypted snapshots are also automatically encrypted. For more information, see [Amazon EBS encryption](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-encryption.html) in the Amazon EBS User Guide.<br>You can tag your volumes during creation. For more information, see [Tag your Amazon EC2 resources](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Using_Tags.html) in the Amazon EC2 User Guide.<br>For more information, see [Create an Amazon EBS volume](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-creating-volume.html) in the Amazon EBS User Guide.
- HTTP: `POST /` with `Action=CreateVolume`
- CLI: `aws ec2 create-volume`
- boto3: `create_volume` (client `ec2`)
- IAM actions: `ec2:CreateTags`, `ec2:CreateVolume`

Request (`CreateVolumeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityZone` | string | no |  | The name of the Availability Zone in which to create the volume. For example, `us-east-1a`.<br>Either `AvailabilityZone` or `AvailabilityZoneId` must be specified, but not both. |
| `AvailabilityZoneId` | string | no |  | The ID of the Availability Zone in which to create the volume. For example, `use1-az1`.<br>Either `AvailabilityZone` or `AvailabilityZoneId` must be specified, but not both. |
| `Encrypted` | boolean | no |  | Indicates whether the volume should be encrypted. The effect of setting the encryption state to `true` depends on the volume origin (new or from a snapshot), starting encryption state, ownership, and whether encryption by default is enabled. For more information, see [Encryption by default](https://docs.aws.amazon.com/ebs/latest/userguide/work-with-ebs-encr.html#encryption-by-default) in the Amazon EBS User Guide.<br>Encrypted Amazon EBS volumes must be attached to instances that support Amazon EBS encryption. For more information, see [Supported instance types](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-encryption-requirements.html#ebs-encryption_supported_instances). |
| `Iops` | integer | no |  | The number of I/O operations per second (IOPS) to provision for the volume. Required for `io1`, `io2`, and `io2a` volumes. Optional for `gp3` and `gp3a` volumes. Omit for all other volume types.<br>Valid ranges:<br>- gp3: `3,000`(default)`- 80,000` IOPS<br>- gp3a: `1,000 - 80,000` IOPS. Default: `3,000`<br>- io1: `100 - 64,000` IOPS<br>- io2: `100 - 256,000` IOPS<br>- io2a: `100 - 256,000` IOPS<br>Note:<br>[Instances built on the Nitro System](https://docs.aws.amazon.com/ec2/latest/instancetypes/ec2-nitro-instances.html) can support up to 256,000 IOPS. Other instances can support up to 32,000 IOPS. |
| `KmsKeyId` | string | no |  | The identifier of the KMS key to use for Amazon EBS encryption. If this parameter is not specified, your KMS key for Amazon EBS is used. If `KmsKeyId` is specified, the encrypted state must be `true`.<br>You can specify the KMS key using any of the following:<br>- Key ID. For example, 1234abcd-12ab-34cd-56ef-1234567890ab.<br>- Key alias. For example, alias/ExampleAlias.<br>- Key ARN. For example, arn:aws:kms:us-east-1:012345678910:key/1234abcd-12ab-34cd-56ef-1234567890ab.<br>- Alias ARN. For example, arn:aws:kms:us-east-1:012345678910:alias/ExampleAlias.<br>Amazon Web Services authenticates the KMS key asynchronously. Therefore, if you specify an ID, alias, or ARN that is not valid, the action can appear to complete, but eventually fails. |
| `OutpostArn` | string | no |  | The Amazon Resource Name (ARN) of the Outpost on which to create the volume.<br>If you intend to use a volume with an instance running on an outpost, then you must create the volume on the same outpost as the instance. You can't use a volume created in an Amazon Web Services Region with an instance on an Amazon Web Services outpost, or the other way around. |
| `Size` | integer | no |  | The size of the volume, in GiBs. You must specify either a snapshot ID or a volume size. If you specify a snapshot, the default is the snapshot size, and you can specify a volume size that is equal to or larger than the snapshot size.<br>Valid sizes:<br>- gp2: `1 - 16,384` GiB<br>- gp3: `1 - 65,536` GiB<br>- gp3a: `1 - 65,536` GiB<br>- io1: `4 - 16,384` GiB<br>- io2: `4 - 65,536` GiB<br>- io2a: `4 - 65,536` GiB<br>- st1 and sc1: `125 - 16,384` GiB<br>- standard: `1 - 1024` GiB |
| `SnapshotId` | string | no |  | The snapshot from which to create the volume. You must specify either a snapshot ID or a volume size. |
| `VolumeType` | [VolumeType](shapes-14.md#volumetype) | no |  | The volume type. This parameter can be one of the following values:<br>- General Purpose SSD: `gp2` \| `gp3`<br>- General Purpose Adaptive SSD: `gp3a`<br>- Provisioned IOPS SSD: `io1` \| `io2`<br>- Provisioned IOPS Adaptive SSD: `io2a`<br>- Throughput Optimized HDD: `st1`<br>- Cold HDD: `sc1`<br>- Magnetic: `standard`<br>Important:<br>Throughput Optimized HDD (`st1`) and Cold HDD (`sc1`) volumes can't be used as boot volumes.<br>For more information, see [Amazon EBS volume types](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-volume-types.html) in the Amazon EBS User Guide.<br>Default: `gp2` |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to apply to the volume during creation. |
| `MultiAttachEnabled` | boolean | no |  | Indicates whether to enable Amazon EBS Multi-Attach. If you enable Multi-Attach, you can attach the volume to up to 16 [Instances built on the Nitro System](https://docs.aws.amazon.com/ec2/latest/instancetypes/ec2-nitro-instances.html) in the same Availability Zone. This parameter is supported with `io1`, `io2`, and `io2a` volumes only. For more information, see [Amazon EBS Multi-Attach](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-volumes-multi.html) in the Amazon EBS User Guide. |
| `Throughput` | integer | no |  | The throughput to provision for the volume, in MiB/s. Supported for `gp3` and `gp3a` volumes only. Omit for all other volume types.<br>Valid Range: `125 - 2000` MiB/s |
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensure Idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |
| `VolumePlacement` | [VolumePlacement](shapes-15.md#volumeplacement) | no |  | Reserved for future use. |
| `VolumeInitializationRate` | integer | no |  | Specifies the Amazon EBS Provisioned Rate for Volume Initialization (volume initialization rate), in MiB/s, at which to download the snapshot blocks from Amazon S3 to the volume. This is also known as volume initialization. Specifying a volume initialization rate ensures that the volume is initialized at a predictable and consistent rate after creation.<br>This parameter is supported only for volumes created from snapshots. Omit this parameter if:<br>- You want to create the volume using fast snapshot restore. You must specify a snapshot that is enabled for fast snapshot restore. In this case, the volume is fully initialized at creation.<br>Note:<br>If you specify a snapshot that is enabled for fast snapshot restore and a volume initialization rate, the volume will be initialized at the specified rate instead of fast snapshot restore.<br>- You want to create a volume that is initialized at the default rate.<br>For more information, see [Initialize Amazon EBS volumes](https://docs.aws.amazon.com/ebs/latest/userguide/initalize-volume.html) in the Amazon EC2 User Guide.<br>Valid range: 100 - 300 MiB/s |
| `Operator` | [OperatorRequest](shapes-8.md#operatorrequest) | no |  | Reserved for internal use. |
| `MultiAvailabilityZoneConfiguration` | [MultiAvailabilityZoneVolumeConfigurationRequest](shapes-15.md#multiavailabilityzonevolumeconfigurationrequest) | no |  | The Multi-Availability Zone configuration for the volume. To create a Multi-Availability Zone volume, specify the configuration type and the standby Availability Zone. |
| `TrimOnAttach` | [TrimOnAttach](shapes-15.md#trimonattach) | no |  | Specifies whether the volume reports TRIM support to the operating system when the volume is attached to an EC2 instance. Amazon EBS applies this intent only when the volume attaches to an EC2 instance, and TRIM support on the volume stays the same for the life of the attachment. To check whether an attached volume is reporting TRIM support, use `TrimState` in the attachments of the volume using `DescribeVolumes`. Volumes created from a snapshot don't inherit the source volume's setting. For more information, see [Amazon EBS TRIM](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-trim.html) in the Amazon EBS User Guide.<br>If you omit this parameter, the default is `enabled` for `gp3a` and `io2a` volumes, and `disabled` for `gp2`, `gp3`, `io1`, `io2`, `sc1`, and `st1` volumes.<br>Valid values:<br>- `enabled`: The volume reports TRIM support to the operating system.<br>- `disabled`: The volume does not report TRIM support to the operating system. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`Volume`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AvailabilityZoneId` | string |  | The ID of the Availability Zone for the volume. |
| `OutpostArn` | string |  | The Amazon Resource Name (ARN) of the Outpost. |
| `SourceVolumeId` | string |  | The ID of the source volume from which the volume copy was created. Only for volume copies. |
| `Iops` | integer |  | The number of I/O operations per second (IOPS). For `gp3`, `gp3a`, `io1`, `io2`, and `io2a` volumes, this represents the number of IOPS that are provisioned for the volume. For `gp2` volumes, this represents the baseline performance of the volume and the rate at which the volume accumulates I/O credits for bursting. |
| `Tags` | list<[Tag](shapes-10.md#tag)> |  | Any tags assigned to the volume. |
| `VolumeType` | [VolumeType](shapes-14.md#volumetype) |  | The volume type. |
| `FastRestored` | boolean |  | Note:<br>This parameter is not returned by CreateVolume.<br>Indicates whether the volume was created using fast snapshot restore. |
| `MultiAttachEnabled` | boolean |  | Indicates whether Amazon EBS Multi-Attach is enabled. |
| `Throughput` | integer |  | The throughput that the volume supports, in MiB/s. |
| `SseType` | [SSEType](shapes-9.md#ssetype) |  | Note:<br>This parameter is not returned by CreateVolume.<br>Reserved for future use. |
| `Operator` | [OperatorResponse](shapes-8.md#operatorresponse) |  | The service provider that manages the volume. |
| `VolumeInitializationRate` | integer |  | The Amazon EBS Provisioned Rate for Volume Initialization (volume initialization rate) specified for the volume during creation, in MiB/s. If no volume initialization rate was specified, the value is `null`. |
| `VolumePlacement` | [VolumePlacementResponse](shapes-15.md#volumeplacementresponse) |  | Reserved for future use. |
| `VolumeArn` | string |  | The Amazon Resource Name (ARN) of the volume. |
| `OwnerId` | string |  | The ID of the Amazon Web Services account that owns the volume. |
| `MultiAvailabilityZoneConfiguration` | [MultiAvailabilityZoneVolumeConfiguration](shapes-15.md#multiavailabilityzonevolumeconfiguration) |  | The Multi-Availability Zone configuration of the volume. Returned only for Multi-Availability Zone volumes. |
| `TrimOnAttach` | [TrimOnAttach](shapes-15.md#trimonattach) |  | Specifies whether the volume reports TRIM support to the operating system when the volume is attached to an EC2 instance. Amazon EBS applies this intent only when the volume attaches to an EC2 instance, and TRIM support on the volume stays the same for the life of the attachment. To check whether an attached volume is reporting TRIM support, use `TrimState` in the attachments of the volume. Volumes created from a snapshot don't inherit the source volume's setting. For more information, see [Amazon EBS TRIM](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-trim.html) in the Amazon EBS User Guide.<br>Valid values:<br>- `enabled`: The volume reports TRIM support to the operating system.<br>- `disabled`: The volume does not report TRIM support to the operating system. |
| `VolumeId` | string |  | The ID of the volume. |
| `Size` | integer |  | The size of the volume, in GiBs. |
| `SnapshotId` | string |  | The snapshot from which the volume was created, if applicable. |
| `AvailabilityZone` | string |  | The Availability Zone for the volume. |
| `State` | [VolumeState](shapes-14.md#volumestate) |  | The volume state. |
| `CreateTime` | timestamp |  | The time stamp when volume creation was initiated. |
| `Attachments` | list<[VolumeAttachment](shapes-14.md#volumeattachment)> |  | Note:<br>This parameter is not returned by CreateVolume.<br>Information about the volume attachments. |
| `Encrypted` | boolean |  | Indicates whether the volume is encrypted. |
| `KmsKeyId` | string |  | The Amazon Resource Name (ARN) of the KMS key that was used to protect the volume encryption key for the volume. |

Example from the model (`smithy.api#examples` of `CreateVolume`, lines 31371-31394 of the model file, verbatim): To create a volume that reports TRIM support

```json
          {
            "title": "To create a volume that reports TRIM support",
            "documentation": "This example creates a 100 GiB General Purpose SSD (gp3a) volume in the Availability Zone ``us-east-1a`` that reports TRIM support to the operating system when it is attached to an instance.",
            "input": {
              "AvailabilityZone": "us-east-1a",
              "Size": 100,
              "VolumeType": "gp3a",
              "TrimOnAttach": "enabled"
            },
            "output": {
              "AvailabilityZone": "us-east-1a",
              "AvailabilityZoneId": "use1-az1",
              "VolumeType": "gp3a",
              "VolumeId": "vol-1234567890abcdef0",
              "State": "creating",
              "Iops": 3000,
              "Throughput": 125,
              "MultiAttachEnabled": false,
              "SnapshotId": "",
              "CreateTime": "2026-11-23T18:52:32.724Z",
              "Size": 100,
              "TrimOnAttach": "enabled"
            }
          },
```

Example from the model (`smithy.api#examples` of `CreateVolume`, lines 31395-31433 of the model file, verbatim): To create a Multi-AZ volume

```json
          {
            "title": "To create a Multi-AZ volume",
            "documentation": "This example creates a 100 GiB General Purpose SSD (gp3) Multi-AZ volume with its active replica in the Availability Zone ``us-east-1a`` and its standby replica in the Availability Zone ``us-east-1b``.",
            "input": {
              "AvailabilityZone": "us-east-1a",
              "Size": 100,
              "VolumeType": "gp3",
              "MultiAvailabilityZoneConfiguration": {
                "ConfigurationType": "multi-az-1",
                "StandbyAvailabilityZones": [
                  {
                    "AvailabilityZone": "us-east-1b"
                  }
                ]
              }
            },
            "output": {
              "AvailabilityZone": "us-east-1a",
              "AvailabilityZoneId": "use1-az1",
              "VolumeType": "gp3",
              "VolumeId": "vol-1234567890abcdef0",
              "State": "creating",
              "Iops": 3000,
              "Throughput": 125,
              "MultiAttachEnabled": false,
              "SnapshotId": "",
              "CreateTime": "2026-11-11T18:52:32.724Z",
              "Size": 100,
              "MultiAvailabilityZoneConfiguration": {
                "ConfigurationType": "multi-az-1",
                "StandbyAvailabilityZones": [
                  {
                    "AvailabilityZone": "us-east-1b",
                    "AvailabilityZoneId": "use1-az2"
                  }
                ]
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `CreateVolume`, lines 31434-31455 of the model file, verbatim): To create a new Provisioned IOPS (SSD) volume from a snapshot

```json
          {
            "title": "To create a new Provisioned IOPS (SSD) volume from a snapshot",
            "documentation": "This example creates a new Provisioned IOPS (SSD) volume with 1000 provisioned IOPS from a snapshot in the Availability Zone ``us-east-1a``.",
            "input": {
              "AvailabilityZone": "us-east-1a",
              "Iops": 1000,
              "VolumeType": "io1",
              "SnapshotId": "snap-066877671789bd71b"
            },
            "output": {
              "AvailabilityZone": "us-east-1a",
              "Attachments": [],
              "Tags": [],
              "VolumeType": "io1",
              "VolumeId": "vol-1234567890abcdef0",
              "State": "creating",
              "Iops": 1000,
              "SnapshotId": "snap-066877671789bd71b",
              "CreateTime": "2016-08-29T18:52:32.724Z",
              "Size": 500
            }
          },
```

Example from the model (`smithy.api#examples` of `CreateVolume`, lines 31456-31475 of the model file, verbatim): To create a new volume

```json
          {
            "title": "To create a new volume",
            "documentation": "This example creates an 80 GiB General Purpose (SSD) volume in the Availability Zone ``us-east-1a``.",
            "input": {
              "AvailabilityZone": "us-east-1a",
              "Size": 80,
              "VolumeType": "gp2"
            },
            "output": {
              "AvailabilityZone": "us-east-1a",
              "Encrypted": false,
              "VolumeType": "gp2",
              "VolumeId": "vol-6b60b7c7",
              "State": "creating",
              "Iops": 240,
              "SnapshotId": "",
              "CreateTime": "2016-08-29T18:52:32.724Z",
              "Size": 80
            }
          }
```

### `CreateVpc`

- Creates a VPC with the specified CIDR blocks.<br>A VPC must have an associated IPv4 CIDR block. You can choose an IPv4 CIDR block or an IPAM-allocated IPv4 CIDR block. You can optionally associate an IPv6 CIDR block with a VPC. You can choose an IPv6 CIDR block, an Amazon-provided IPv6 CIDR block, an IPAM-allocated IPv6 CIDR block, or an IPv6 CIDR block that you brought to Amazon Web Services. For more information, see [IP addressing for your VPCs and subnets](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-ip-addressing.html) in the Amazon VPC User Guide.<br>By default, each instance that you launch in the VPC has the default DHCP options, which include only a default DNS server that we provide (AmazonProvidedDNS). For more information, see [DHCP option sets](https://docs.aws.amazon.com/vpc/latest/userguide/VPC_DHCP_Options.html) in the Amazon VPC User Guide.<br>You can specify DNS options and tenancy for a VPC when you create it. You can't change the tenancy of a VPC after you create it. For more information, see [VPC configuration options](https://docs.aws.amazon.com/vpc/latest/userguide/create-vpc-options.html) in the Amazon VPC User Guide.
- HTTP: `POST /` with `Action=CreateVpc`
- CLI: `aws ec2 create-vpc`
- boto3: `create_vpc` (client `ec2`)
- IAM actions: `ec2:CreateTags`, `ec2:CreateVpc`

Request (`CreateVpcRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CidrBlock` | string | no |  | The IPv4 network range for the VPC, in CIDR notation. For example, `10.0.0.0/16`. We modify the specified CIDR block to its canonical form; for example, if you specify `100.68.0.18/18`, we modify it to `100.68.0.0/18`. |
| `Ipv6Pool` | string | no |  | The ID of an IPv6 address pool from which to allocate the IPv6 CIDR block. |
| `Ipv6CidrBlock` | string | no |  | The IPv6 CIDR block from the IPv6 address pool. You must also specify `Ipv6Pool` in the request.<br>To let Amazon choose the IPv6 CIDR block for you, omit this parameter. |
| `Ipv4IpamPoolId` | string | no |  | The ID of an IPv4 IPAM pool you want to use for allocating this VPC's CIDR. For more information, see [What is IPAM?](https://docs.aws.amazon.com/vpc/latest/ipam/what-is-it-ipam.html) in the Amazon VPC IPAM User Guide. |
| `Ipv4NetmaskLength` | integer | no |  | The netmask length of the IPv4 CIDR you want to allocate to this VPC from an Amazon VPC IP Address Manager (IPAM) pool. For more information about IPAM, see [What is IPAM?](https://docs.aws.amazon.com/vpc/latest/ipam/what-is-it-ipam.html) in the Amazon VPC IPAM User Guide. |
| `Ipv6IpamPoolId` | string | no |  | The ID of an IPv6 IPAM pool which will be used to allocate this VPC an IPv6 CIDR. IPAM is a VPC feature that you can use to automate your IP address management workflows including assigning, tracking, troubleshooting, and auditing IP addresses across Amazon Web Services Regions and accounts throughout your Amazon Web Services Organization. For more information, see [What is IPAM?](https://docs.aws.amazon.com/vpc/latest/ipam/what-is-it-ipam.html) in the Amazon VPC IPAM User Guide. |
| `Ipv6NetmaskLength` | integer | no |  | The netmask length of the IPv6 CIDR you want to allocate to this VPC from an Amazon VPC IP Address Manager (IPAM) pool. For more information about IPAM, see [What is IPAM?](https://docs.aws.amazon.com/vpc/latest/ipam/what-is-it-ipam.html) in the Amazon VPC IPAM User Guide. |
| `Ipv6CidrBlockNetworkBorderGroup` | string | no |  | The name of the location from which we advertise the IPV6 CIDR block. Use this parameter to limit the address to this location.<br>You must set `AmazonProvidedIpv6CidrBlock` to `true` to use this parameter. |
| `VpcEncryptionControl` | [VpcEncryptionControlConfiguration](shapes-15.md#vpcencryptioncontrolconfiguration) | no |  | Specifies the encryption control configuration to apply to the VPC during creation. VPC Encryption Control enables you to enforce encryption for all data in transit within and between VPCs to meet compliance requirements.<br>For more information, see [Enforce VPC encryption in transit](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-encryption-controls.html) in the Amazon VPC User Guide. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to assign to the VPC. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `InstanceTenancy` | [Tenancy](shapes-12.md#tenancy) | no |  | The tenancy options for instances launched into the VPC. For `default`, instances are launched with shared tenancy by default. You can launch instances with any tenancy into a shared tenancy VPC. For `dedicated`, instances are launched as dedicated tenancy instances by default. You can only launch instances with a tenancy of `dedicated` or `host` into a dedicated tenancy VPC.<br>Important: The `host` value cannot be used with this parameter. Use the `default` or `dedicated` values only.<br>Default: `default` |
| `AmazonProvidedIpv6CidrBlock` | boolean | no |  | Requests an Amazon-provided IPv6 CIDR block with a /56 prefix length for the VPC. You cannot specify the range of IP addresses, or the size of the CIDR block. |

Response (`CreateVpcResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Vpc` | [Vpc](shapes-15.md#vpc) |  | Information about the VPC. |

Example from the model (`smithy.api#examples` of `CreateVpc`, lines 31671-31686 of the model file, verbatim): To create a VPC

```json
          {
            "title": "To create a VPC",
            "documentation": "This example creates a VPC with the specified CIDR block.",
            "input": {
              "CidrBlock": "10.0.0.0/16"
            },
            "output": {
              "Vpc": {
                "InstanceTenancy": "default",
                "State": "pending",
                "VpcId": "vpc-a01106c2",
                "CidrBlock": "10.0.0.0/16",
                "DhcpOptionsId": "dopt-7a8b9c2d"
              }
            }
          }
```

### `DisableApplicationStatusCheckSuppression`

- Disables suppression of application status checks for the specified instances. After suppression is disabled, health check results resume affecting the instance-level application status. You can specify a maximum of 100 instance IDs for each request.
- HTTP: `POST /` with `Action=DisableApplicationStatusCheckSuppression`
- CLI: `aws ec2 disable-application-status-check-suppression`
- boto3: `disable_application_status_check_suppression` (client `ec2`)
- IAM actions: `ec2:DisableApplicationStatusCheckSuppression`

Request (`DisableApplicationStatusCheckSuppressionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceIds` | list<string> | no |  | The IDs of the instances for which to disable application status check suppression. |
| `ClientToken` | string | no |  | A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If you retry a request with the same token, the service ignores the request but does not return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DisableApplicationStatusCheckSuppressionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SuccessfulResults` | list<[SuccessfulSuppressionResponseObject](shapes-10.md#successfulsuppressionresponseobject)> |  | The instances for which suppression was successfully disabled. |
| `UnsuccessfulResults` | list<[UnsuccessfulSuppressionResponseObject](shapes-13.md#unsuccessfulsuppressionresponseobject)> |  | The instances for which suppression failed to be disabled. |

Example from the model (`smithy.api#examples` of `DisableApplicationStatusCheckSuppression`, lines 63507-63523 of the model file, verbatim): To disable application status check suppression

```json
          {
            "title": "To disable application status check suppression",
            "documentation": "This example disables application status check suppression for the specified instance, resuming normal status reporting.",
            "input": {
              "InstanceIds": [
                "i-0123456789abcdef0"
              ]
            },
            "output": {
              "SuccessfulResults": [
                {
                  "InstanceId": "i-0123456789abcdef0"
                }
              ],
              "UnsuccessfulResults": []
            }
          }
```

### `DisableAwsNetworkPerformanceMetricSubscription`

- Disables Infrastructure Performance metric subscriptions.
- HTTP: `POST /` with `Action=DisableAwsNetworkPerformanceMetricSubscription`
- CLI: `aws ec2 disable-aws-network-performance-metric-subscription`
- boto3: `disable_aws_network_performance_metric_subscription` (client `ec2`)
- IAM actions: `ec2:DisableAwsNetworkPerformanceMetricSubscription`

Request (`DisableAwsNetworkPerformanceMetricSubscriptionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Source` | string | no |  | The source Region or Availability Zone that the metric subscription is disabled for. For example, `us-east-1`. |
| `Destination` | string | no |  | The target Region or Availability Zone that the metric subscription is disabled for. For example, `eu-north-1`. |
| `Metric` | [MetricType](shapes-7.md#metrictype) | no |  | The metric used for the disabled subscription. |
| `Statistic` | [StatisticType](shapes-10.md#statistictype) | no |  | The statistic used for the disabled subscription. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DisableAwsNetworkPerformanceMetricSubscriptionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Output` | boolean |  | Indicates whether the unsubscribe action was successful. |

### `DisableAwsOrganizationsFeature`

- Disables the specified feature of the Amazon EC2 integration with Amazon Web Services Organizations for your organization in the specified Amazon Web Services Region. Call this operation from the management account or the delegated administrator for Amazon EC2.<br>Disabling image organization path stamping stops Amazon EC2 from recording the organization path on new AMIs. AMIs that already have an organization path keep it.<br>For more information, see [Manage image organization path stamping](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-organizations-enable.html#ec2-organizations-manage-features) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=DisableAwsOrganizationsFeature`
- CLI: `aws ec2 disable-aws-organizations-feature`
- boto3: `disable_aws_organizations_feature` (client `ec2`)
- IAM actions: not listed in the Service Authorization Reference

Request (`DisableAwsOrganizationsFeatureRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Feature` | [AwsOrganizationsFeature](shapes-15.md#awsorganizationsfeature) | yes |  | The feature to disable, for example `image-organization-path-stamping`. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DisableAwsOrganizationsFeatureResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | boolean |  | Returns `true` if the request succeeds; otherwise, it returns an error. |

Example from the model (`smithy.api#examples` of `DisableAwsOrganizationsFeature`, lines 63656-63665 of the model file, verbatim): To disable a feature of the EC2 integration with AWS Organizations

```json
          {
            "title": "To disable a feature of the EC2 integration with AWS Organizations",
            "documentation": "This example disables image organization path stamping for the organization in the current Region.",
            "input": {
              "Feature": "image-organization-path-stamping"
            },
            "output": {
              "Return": true
            }
          }
```

### `DisableAwsOrganizationsManagement`

- Disables the Amazon EC2 integration with Amazon Web Services Organizations for your organization in the specified Amazon Web Services Region. Call this operation from the management account. You must first disable every feature of the integration with [DisableAwsOrganizationsFeature](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DisableAwsOrganizationsFeature.html). While any feature is enabled, this operation returns `OperationNotPermitted`.<br>After you turn off the integration, Amazon EC2 no longer reads your organization's structure in that Region. AMIs that already have an organization path keep it.<br>For more information, see [Turn off the integration](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-organizations-enable.html#ec2-organizations-disable) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=DisableAwsOrganizationsManagement`
- CLI: `aws ec2 disable-aws-organizations-management`
- boto3: `disable_aws_organizations_management` (client `ec2`)
- IAM actions: not listed in the Service Authorization Reference

Request (`DisableAwsOrganizationsManagementRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DisableAwsOrganizationsManagementResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | boolean |  | Returns `true` if the request succeeds; otherwise, it returns an error. |

Example from the model (`smithy.api#examples` of `DisableAwsOrganizationsManagement`, lines 63718-63724 of the model file, verbatim): To turn off the EC2 integration with AWS Organizations

```json
          {
            "title": "To turn off the EC2 integration with AWS Organizations",
            "documentation": "This example turns off the Amazon EC2 integration with AWS Organizations for the organization.",
            "output": {
              "Return": true
            }
          }
```

### `DisableCapacityManager`

- Disables EC2 Capacity Manager for your account. This stops data ingestion and removes access to capacity analytics and optimization recommendations. Previously collected data is retained but no new data will be processed.
- HTTP: `POST /` with `Action=DisableCapacityManager`
- CLI: `aws ec2 disable-capacity-manager`
- boto3: `disable_capacity_manager` (client `ec2`)
- IAM actions: `ec2:DisableCapacityManager`

Request (`DisableCapacityManagerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |

Response (`DisableCapacityManagerResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CapacityManagerStatus` | [CapacityManagerStatus](shapes-1.md#capacitymanagerstatus) |  | The current status of Capacity Manager after the disable operation. |
| `OrganizationsAccess` | boolean |  | Indicates whether Organizations access is enabled. This will be `false` after disabling Capacity Manager. |

### `DisableEbsEncryptionByDefault`

- Disables EBS encryption by default for your account in the current Region.<br>After you disable encryption by default, you can still create encrypted volumes by enabling encryption when you create each volume.<br>Disabling encryption by default does not change the encryption status of your existing volumes.<br>For more information, see [Amazon EBS encryption](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-encryption.html) in the Amazon EBS User Guide.
- HTTP: `POST /` with `Action=DisableEbsEncryptionByDefault`
- CLI: `aws ec2 disable-ebs-encryption-by-default`
- boto3: `disable_ebs_encryption_by_default` (client `ec2`)
- IAM actions: `ec2:DisableEbsEncryptionByDefault`

Request (`DisableEbsEncryptionByDefaultRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DisableEbsEncryptionByDefaultResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EbsEncryptionByDefault` | boolean |  | The updated status of encryption by default. |

### `DisableFastLaunch`

- Discontinue Windows fast launch for a Windows AMI, and clean up existing pre-provisioned snapshots. After you disable Windows fast launch, the AMI uses the standard launch process for each new instance. Amazon EC2 must remove all pre-provisioned snapshots before you can enable Windows fast launch again.<br>Note:<br>You can only change these settings for Windows AMIs that you own or that have been shared with you.
- HTTP: `POST /` with `Action=DisableFastLaunch`
- CLI: `aws ec2 disable-fast-launch`
- boto3: `disable_fast_launch` (client `ec2`)
- IAM actions: `ec2:DisableFastLaunch`

Request (`DisableFastLaunchRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImageId` | string | yes |  | Specify the ID of the image for which to disable Windows fast launch. |
| `Force` | boolean | no |  | Forces the image settings to turn off Windows fast launch for your Windows AMI. This parameter overrides any errors that are encountered while cleaning up resources in your account. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DisableFastLaunchResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ImageId` | string |  | The ID of the image for which Windows fast launch was disabled. |
| `ResourceType` | [FastLaunchResourceType](shapes-3.md#fastlaunchresourcetype) |  | The pre-provisioning resource type that must be cleaned after turning off Windows fast launch for the Windows AMI. Supported values include: `snapshot`. |
| `SnapshotConfiguration` | [FastLaunchSnapshotConfigurationResponse](shapes-3.md#fastlaunchsnapshotconfigurationresponse) |  | Parameters that were used for Windows fast launch for the Windows AMI before Windows fast launch was disabled. This informs the clean-up process. |
| `LaunchTemplate` | [FastLaunchLaunchTemplateSpecificationResponse](shapes-3.md#fastlaunchlaunchtemplatespecificationresponse) |  | The launch template that was used to launch Windows instances from pre-provisioned snapshots. |
| `MaxParallelLaunches` | integer |  | The maximum number of instances that Amazon EC2 can launch at the same time to create pre-provisioned snapshots for Windows fast launch. |
| `OwnerId` | string |  | The owner of the Windows AMI for which Windows fast launch was disabled. |
| `State` | [FastLaunchStateCode](shapes-3.md#fastlaunchstatecode) |  | The current state of Windows fast launch for the specified Windows AMI. |
| `StateTransitionReason` | string |  | The reason that the state changed for Windows fast launch for the Windows AMI. |
| `StateTransitionTime` | timestamp |  | The time that the state changed for Windows fast launch for the Windows AMI. |

### `DisableFastSnapshotRestores`

- Disables fast snapshot restores for the specified snapshots in the specified Availability Zones.
- HTTP: `POST /` with `Action=DisableFastSnapshotRestores`
- CLI: `aws ec2 disable-fast-snapshot-restores`
- boto3: `disable_fast_snapshot_restores` (client `ec2`)
- IAM actions: `ec2:DisableFastSnapshotRestores`

Request (`DisableFastSnapshotRestoresRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityZones` | list<string> | no |  | One or more Availability Zones. For example, `us-east-2a`.<br>Either `AvailabilityZone` or `AvailabilityZoneId` must be specified in the request, but not both. |
| `AvailabilityZoneIds` | list<string> | no |  | One or more Availability Zone IDs. For example, `use2-az1`.<br>Either `AvailabilityZone` or `AvailabilityZoneId` must be specified in the request, but not both. |
| `SourceSnapshotIds` | list<string> | yes |  | The IDs of one or more snapshots. For example, `snap-1234567890abcdef0`. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DisableFastSnapshotRestoresResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Successful` | list<[DisableFastSnapshotRestoreSuccessItem](shapes-3.md#disablefastsnapshotrestoresuccessitem)> |  | Information about the snapshots for which fast snapshot restores were successfully disabled. |
| `Unsuccessful` | list<[DisableFastSnapshotRestoreErrorItem](shapes-2.md#disablefastsnapshotrestoreerroritem)> |  | Information about the snapshots for which fast snapshot restores could not be disabled. |

### `DisableImage`

- Sets the AMI state to `disabled` and removes all launch permissions from the AMI. A disabled AMI can't be used for instance launches.<br>A disabled AMI can't be shared. If an AMI was public or previously shared, it is made private. If an AMI was shared with an Amazon Web Services account, organization, or Organizational Unit, they lose access to the disabled AMI.<br>A disabled AMI does not appear in [DescribeImages](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DescribeImages.html) API calls by default.<br>Only the AMI owner can disable an AMI.<br>You can re-enable a disabled AMI using [EnableImage](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_EnableImage.html).<br>For more information, see [Disable an AMI](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/disable-an-ami.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=DisableImage`
- CLI: `aws ec2 disable-image`
- boto3: `disable_image` (client `ec2`)
- IAM actions: `ec2:DisableImage`

Request (`DisableImageRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImageId` | string | yes |  | The ID of the AMI. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DisableImageResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | boolean |  | Returns `true` if the request succeeds; otherwise, it returns an error. |

### `DisableImageBlockPublicAccess`

- Disables block public access for AMIs at the account level in the specified Amazon Web Services Region. This removes the block public access restriction from your account. With the restriction removed, you can publicly share your AMIs in the specified Amazon Web Services Region.<br>For more information, see [Block public access to your AMIs](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/block-public-access-to-amis.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=DisableImageBlockPublicAccess`
- CLI: `aws ec2 disable-image-block-public-access`
- boto3: `disable_image_block_public_access` (client `ec2`)
- IAM actions: `ec2:DisableImageBlockPublicAccess`

Request (`DisableImageBlockPublicAccessRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DisableImageBlockPublicAccessResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ImageBlockPublicAccessState` | [ImageBlockPublicAccessDisabledState](shapes-5.md#imageblockpublicaccessdisabledstate) |  | Returns `unblocked` if the request succeeds; otherwise, it returns an error. |

### `DisableImageDeprecation`

- Cancels the deprecation of the specified AMI.<br>For more information, see [Deprecate an Amazon EC2 AMI](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ami-deprecate.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=DisableImageDeprecation`
- CLI: `aws ec2 disable-image-deprecation`
- boto3: `disable_image_deprecation` (client `ec2`)
- IAM actions: `ec2:DisableImageDeprecation`

Request (`DisableImageDeprecationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImageId` | string | yes |  | The ID of the AMI. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DisableImageDeprecationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | boolean |  | Returns `true` if the request succeeds; otherwise, it returns an error. |

### `DisableImageDeregistrationProtection`

- Disables deregistration protection for an AMI. When deregistration protection is disabled, the AMI can be deregistered.<br>If you chose to include a 24-hour cooldown period when you enabled deregistration protection for the AMI, then, when you disable deregistration protection, you won’t immediately be able to deregister the AMI.<br>For more information, see [Protect an Amazon EC2 AMI from deregistration](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ami-deregistration-protection.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=DisableImageDeregistrationProtection`
- CLI: `aws ec2 disable-image-deregistration-protection`
- boto3: `disable_image_deregistration_protection` (client `ec2`)
- IAM actions: `ec2:DisableImageDeregistrationProtection`

Request (`DisableImageDeregistrationProtectionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImageId` | string | yes |  | The ID of the AMI. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DisableImageDeregistrationProtectionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | string |  | Returns `true` if the request succeeds; otherwise, it returns an error. |

### `DisableInstanceSqlHaStandbyDetections`

- Disable Amazon EC2 instances running in an SQL Server High Availability cluster from SQL Server High Availability instance standby detection monitoring. Once disabled, Amazon Web Services no longer monitors the metadata for the instances to determine whether they are active or standby nodes in the SQL Server High Availability cluster.
- HTTP: `POST /` with `Action=DisableInstanceSqlHaStandbyDetections`
- CLI: `aws ec2 disable-instance-sql-ha-standby-detections`
- boto3: `disable_instance_sql_ha_standby_detections` (client `ec2`)
- IAM actions: `ec2:DisableInstanceSqlHaStandbyDetections`

Request (`DisableInstanceSqlHaStandbyDetectionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceIds` | list<string> | yes | length 1..30 | The IDs of the instances to disable from SQL Server High Availability standby detection monitoring. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`DisableInstanceSqlHaStandbyDetectionsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Instances` | list<[RegisteredInstance](shapes-11.md#registeredinstance)> |  | Information about the instances that were disabled from SQL Server High Availability standby detection monitoring. |

### `EnableAwsOrganizationsFeature`

- Enables the specified feature of the Amazon EC2 integration with Amazon Web Services Organizations for your organization in the specified Amazon Web Services Region. Feature enablement is per Region, so enable the feature in each Region where you want it to apply. Call this operation from the management account or the delegated administrator for Amazon EC2. You must first turn on the integration with [EnableAwsOrganizationsManagement](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_EnableAwsOrganizationsManagement.html).<br>After you enable image organization path stamping, you can see the organization path of the owning account on AMIs that accounts in your organization create in that Region.<br>For more information, see [Manage image organization path stamping](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-organizations-enable.html#ec2-organizations-manage-features) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=EnableAwsOrganizationsFeature`
- CLI: `aws ec2 enable-aws-organizations-feature`
- boto3: `enable_aws_organizations_feature` (client `ec2`)
- IAM actions: not listed in the Service Authorization Reference

Request (`EnableAwsOrganizationsFeatureRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Feature` | [AwsOrganizationsFeature](shapes-15.md#awsorganizationsfeature) | yes |  | The feature to enable, for example `image-organization-path-stamping`. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`EnableAwsOrganizationsFeatureResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | boolean |  | Returns `true` if the request succeeds; otherwise, it returns an error. |

Example from the model (`smithy.api#examples` of `EnableAwsOrganizationsFeature`, lines 68393-68402 of the model file, verbatim): To enable a feature of the EC2 integration with AWS Organizations

```json
          {
            "title": "To enable a feature of the EC2 integration with AWS Organizations",
            "documentation": "This example enables image organization path stamping for the organization in the current Region.",
            "input": {
              "Feature": "image-organization-path-stamping"
            },
            "output": {
              "Return": true
            }
          }
```

### `EnableAwsOrganizationsManagement`

- Enables the Amazon EC2 integration with Amazon Web Services Organizations for your organization in the specified Amazon Web Services Region. Call this operation from the management account, after you enable trusted access for the service principal `organizations.ec2.amazonaws.com` in Amazon Web Services Organizations.<br>This operation creates the service-linked role `AWSServiceRoleForEC2Organizations` in the management account if it doesn't exist yet. No feature is enabled by default. To enable image organization path stamping in the same call, pass `image-organization-path-stamping` in the `Features` parameter.<br>For more information, see [Set up the Amazon EC2 integration with Amazon Web Services Organizations](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-organizations-enable.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=EnableAwsOrganizationsManagement`
- CLI: `aws ec2 enable-aws-organizations-management`
- boto3: `enable_aws_organizations_management` (client `ec2`)
- IAM actions: not listed in the Service Authorization Reference

Request (`EnableAwsOrganizationsManagementRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Features` | list<[AwsOrganizationsFeature](shapes-15.md#awsorganizationsfeature)> | no |  | The features to enable in the specified Amazon Web Services Region when you turn on the integration. Features that you pass here need no further enablement in that Region. To enable a feature later in the same Region, use [EnableAwsOrganizationsFeature](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_EnableAwsOrganizationsFeature.html). |

Response (`EnableAwsOrganizationsManagementResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Return` | boolean |  | Returns `true` if the request succeeds; otherwise, it returns an error. |

Example from the model (`smithy.api#examples` of `EnableAwsOrganizationsManagement`, lines 68455-68466 of the model file, verbatim): To turn on the EC2 integration with AWS Organizations and enable a feature

```json
          {
            "title": "To turn on the EC2 integration with AWS Organizations and enable a feature",
            "documentation": "This example turns on the Amazon EC2 integration with AWS Organizations and enables image organization path stamping in the current Region in the same call.",
            "input": {
              "Features": [
                "image-organization-path-stamping"
              ]
            },
            "output": {
              "Return": true
            }
          }
```

### `FailoverVolumes`

- Initiates a failover for a single Multi-Availability Zone (Multi-AZ) EBS volume, or fails over all Multi-AZ volumes that are attached to an instance and have their active replica in the instance's Availability Zone. During a failover, EBS promotes the standby replica to the active replica. After the failover, the volume's active and standby Availability Zones are swapped.<br>Specify either a `VolumeId` or an `InstanceId`:<br>- `VolumeId`: Fails over the specified volume.<br>- `InstanceId`: Fails over all Multi-AZ volumes that are attached to the instance and have their active replica in the instance's Availability Zone. The following attached volumes are not failed over:<br>- Volumes that are not Multi-AZ volumes.<br>- Multi-AZ volumes whose standby replica is in the instance's Availability Zone.<br>When you specify `InstanceId`, all of the volumes fail over together, and the failover is crash-consistent across all of the volumes. The failover is atomic: either all of the volumes fail over, or none of them do.
- HTTP: `POST /` with `Action=FailoverVolumes`
- CLI: `aws ec2 failover-volumes`
- boto3: `failover_volumes` (client `ec2`)
- IAM actions: `ec2:FailoverVolumes`

Request (`FailoverVolumesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VolumeId` | string | no |  | The ID of the Multi-AZ volume to fail over. The Multi-AZ volume's active replica must be in the Availability Zone specified by `SourceActiveAvailabilityZone` or `SourceActiveAvailabilityZoneId`.<br>Either `VolumeId` or `InstanceId` must be specified, but not both. |
| `InstanceId` | string | no |  | The ID of the instance. The instance must be in the Availability Zone specified by `SourceActiveAvailabilityZone` or `SourceActiveAvailabilityZoneId`. EBS fails over all Multi-AZ volumes that are attached to the instance and have their active replica in the specified Availability Zone.<br>Either `VolumeId` or `InstanceId` must be specified, but not both. |
| `SourceActiveAvailabilityZone` | string | no |  | The name of the Availability Zone that the volume's active replica is in, or that the instance is in. For example, `us-east-1a`.<br>Either `SourceActiveAvailabilityZone` or `SourceActiveAvailabilityZoneId` must be specified, but not both. |
| `SourceActiveAvailabilityZoneId` | string | no |  | The ID of the Availability Zone that the volume's active replica is in, or that the instance is in. For example, `use1-az1`.<br>Either `SourceActiveAvailabilityZone` or `SourceActiveAvailabilityZoneId` must be specified, but not both. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`FailoverVolumesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VolumeFailovers` | list<[VolumeFailoverInfo](shapes-15.md#volumefailoverinfo)> | length 0..64 | The failover details for each volume that was failed over, including its volume ID and the Availability Zones that it failed over from and to. |

### `GetAwsOrganizationsFeatureState`

- Gets the state of the specified feature of the Amazon EC2 integration with Amazon Web Services Organizations for your organization in the specified Amazon Web Services Region. Call this operation from the management account or the delegated administrator for Amazon EC2.<br>For more information, see [Manage image organization path stamping](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-organizations-enable.html#ec2-organizations-manage-features) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=GetAwsOrganizationsFeatureState`
- CLI: `aws ec2 get-aws-organizations-feature-state`
- boto3: `get_aws_organizations_feature_state` (client `ec2`)
- IAM actions: not listed in the Service Authorization Reference

Request (`GetAwsOrganizationsFeatureStateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Feature` | [AwsOrganizationsFeature](shapes-15.md#awsorganizationsfeature) | yes |  | The feature to check, for example `image-organization-path-stamping`. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`GetAwsOrganizationsFeatureStateResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Feature` | [AwsOrganizationsFeature](shapes-15.md#awsorganizationsfeature) |  | The feature whose state is returned. |
| `State` | [AwsOrganizationsFeatureStateValue](shapes-15.md#awsorganizationsfeaturestatevalue) |  | The state of the feature in the specified Amazon Web Services Region. |

Example from the model (`smithy.api#examples` of `GetAwsOrganizationsFeatureState`, lines 75338-75348 of the model file, verbatim): To check the state of a feature of the EC2 integration with AWS Organizations

```json
          {
            "title": "To check the state of a feature of the EC2 integration with AWS Organizations",
            "documentation": "This example checks whether image organization path stamping is enabled for the organization in the current Region.",
            "input": {
              "Feature": "image-organization-path-stamping"
            },
            "output": {
              "Feature": "image-organization-path-stamping",
              "State": "enabled"
            }
          }
```

### `ModifySecurityGroupAttribute`

- Modifies an attribute of the specified security group. To modify the maximum number of inbound or outbound rules, specify `MaxRules`. If you don't specify an attribute, the request fails. Use `MaxRules` to set a limit for one security group that differs from your quota for inbound or outbound rules per security group. The value applies separately to IPv4 inbound, IPv4 outbound, IPv6 inbound, and IPv6 outbound rules.<br>The update is asynchronous. The operation returns `maxRulesUpdate` with a status of `modify-in-progress`. To check the result, use DescribeSecurityGroups. The update fails if the security group has more rules than the new value, or if a network interface that uses the security group would exceed its quota for security group rules per network interface. If another update is in progress, the request fails with an `IncorrectState` error. To remove `MaxRules`, use ResetSecurityGroupAttribute.<br>For more information about `MaxRules` and security group quotas, see [Amazon VPC quotas](https://docs.aws.amazon.com/vpc/latest/userguide/amazon-vpc-limits.html#vpc-limits-security-groups) in the Amazon VPC User Guide.
- HTTP: `POST /` with `Action=ModifySecurityGroupAttribute`
- CLI: `aws ec2 modify-security-group-attribute`
- boto3: `modify_security_group_attribute` (client `ec2`)
- IAM actions: not listed in the Service Authorization Reference

Request (`ModifySecurityGroupAttributeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupId` | string | yes |  | The ID of the security group. |
| `MaxRules` | integer | no |  | The maximum number of inbound or outbound rules for the security group. The value must be at least 1 and can't exceed your quota for security group rules per network interface. If the security group has a `MaxRules` value, the new value must differ from it. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`ModifySecurityGroupAttributeResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GroupId` | string |  | The ID of the security group. |
| `MaxRulesUpdate` | [MaxRulesUpdate](shapes-15.md#maxrulesupdate) |  | The status and requested value of the update. |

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

Example from the model (`smithy.api#examples` of `ReplaceNetworkAclAssociation`, lines 129490-129500 of the model file, verbatim): To replace the network ACL associated with a subnet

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

### `ResetSecurityGroupAttribute`

- Resets an attribute of the specified security group to its default value. To reset `MaxRules` and use your account-level quota for inbound or outbound rules per security group, specify `maxRules` for `Attribute`.<br>The reset is asynchronous. To check the result, use DescribeSecurityGroups. The reset fails if the security group has more rules than that quota, or if a network interface that uses the security group would exceed one of its security group quotas. If another update is in progress, the request fails with an `IncorrectState` error.<br>For more information about `MaxRules` and security group quotas, see [Amazon VPC quotas](https://docs.aws.amazon.com/vpc/latest/userguide/amazon-vpc-limits.html#vpc-limits-security-groups) in the Amazon VPC User Guide.
- HTTP: `POST /` with `Action=ResetSecurityGroupAttribute`
- CLI: `aws ec2 reset-security-group-attribute`
- boto3: `reset_security_group_attribute` (client `ec2`)
- IAM actions: not listed in the Service Authorization Reference

Request (`ResetSecurityGroupAttributeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupId` | string | yes |  | The ID of the security group. |
| `Attribute` | [SecurityGroupAttributeName](shapes-15.md#securitygroupattributename) | yes |  | The name of the attribute to reset. Specify `maxRules`. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`ResetSecurityGroupAttributeResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GroupId` | string |  | The ID of the security group. |
| `MaxRulesUpdate` | [MaxRulesUpdate](shapes-15.md#maxrulesupdate) |  | The status of the update. |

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

Example from the model (`smithy.api#examples` of `UpdateSecurityGroupRuleDescriptionsEgress`, lines 152405-152425 of the model file, verbatim): To update an outbound security group rule description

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

Example from the model (`smithy.api#examples` of `UpdateSecurityGroupRuleDescriptionsIngress`, lines 152495-152515 of the model file, verbatim): To update an inbound security group rule description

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

- Source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/ec2/service/2016-11-15/ec2-2016-11-15.json (api-models-aws commit `2db75858fb106a3570a7f936172e785c7b2f12c1`, 2026-12-23). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ec2.html (Service Authorization Reference, retrieved 2026-12-26 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/93adfcc4416bbc214dd719b54710844bd8b16394/botocore/data/ec2/2016-11-15/service-2.json (botocore 1.45.8: tag object `8b3527426eb0010989a84c5932a38b68700aa79c`, commit `93adfcc4416bbc214dd719b54710844bd8b16394`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/ec2/index.html (AWS CLI v2 command reference 2.44.8, retrieved 2026-12-26). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
