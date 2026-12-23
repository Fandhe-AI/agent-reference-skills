---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ec2/service/2016-11-15/ec2-2016-11-15.json
---

# Amazon Elastic Compute Cloud operations (ec2) (part 4/19)

## Signature / Usage

Operations of `ec2` (sdkId `EC2`, protocol `ec2Query`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `CreateSecondaryNetworkAclEntries`

- Creates one or more entries in a secondary network ACL.<br>Each secondary network ACL has a set of numbered ingress entries and a separate set of numbered egress entries. When determining whether a packet is allowed in or out of a secondary subnet that is associated with the secondary network ACL, we process the entries in ascending order by rule number. Each entry must have a unique combination of direction and rule number in the secondary network ACL.
- HTTP: `POST /` with `Action=CreateSecondaryNetworkAclEntries`
- CLI: `aws ec2 create-secondary-network-acl-entries`
- boto3: `create_secondary_network_acl_entries` (client `ec2`)
- IAM actions: not listed in the Service Authorization Reference

Request (`CreateSecondaryNetworkAclEntriesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Entries` | list<[SecondaryNetworkAclEntryRequest](shapes-10.md#secondarynetworkaclentryrequest)> | yes |  | The entries to create. |
| `SecondaryNetworkAclId` | string | yes |  | The ID of the secondary network ACL. |

Response (`CreateSecondaryNetworkAclEntriesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SecondaryNetworkAclEntries` | list<[SecondaryNetworkAclEntry](shapes-10.md#secondarynetworkaclentry)> |  | Information about the entries that were created. |

Example from the model (`smithy.api#examples` of `CreateSecondaryNetworkAclEntries`, lines 27028-27088 of the model file, verbatim): To create entries in a secondary network ACL

```json
          {
            "title": "To create entries in a secondary network ACL",
            "documentation": "This example creates two inbound entries: one that allows HTTPS from anywhere, and one that allows BGP (TCP port 179) from the secondary subnet.",
            "input": {
              "SecondaryNetworkAclId": "snacl-1234567890abcdef0",
              "Entries": [
                {
                  "RuleNumber": 100,
                  "Direction": "ingress",
                  "Action": "allow",
                  "Protocol": 6,
                  "PortRange": {
                    "From": 443,
                    "To": 443
                  },
                  "Ipv4CidrBlock": "0.0.0.0/0"
                },
                {
                  "RuleNumber": 110,
                  "Direction": "ingress",
                  "Action": "allow",
                  "Protocol": 6,
                  "PortRange": {
                    "From": 179,
                    "To": 179
                  },
                  "Ipv4CidrBlock": "10.0.0.0/24"
                }
              ]
            },
            "output": {
              "SecondaryNetworkAclEntries": [
                {
                  "SecondaryNetworkAclId": "snacl-1234567890abcdef0",
                  "RuleNumber": 100,
                  "Protocol": 6,
                  "PortRange": {
                    "From": 443,
                    "To": 443
                  },
                  "Ipv4CidrBlock": "0.0.0.0/0",
                  "Direction": "ingress",
                  "Action": "allow",
                  "OwnerId": "111122223333"
                },
                {
                  "SecondaryNetworkAclId": "snacl-1234567890abcdef0",
                  "RuleNumber": 110,
                  "Protocol": 6,
                  "PortRange": {
                    "From": 179,
                    "To": 179
                  },
                  "Ipv4CidrBlock": "10.0.0.0/24",
                  "Direction": "ingress",
                  "Action": "allow",
                  "OwnerId": "111122223333"
                }
              ]
            }
          }
```

### `CreateSecondarySubnet`

- Creates a secondary subnet in a secondary network.<br>A secondary subnet CIDR block must not overlap with the CIDR block of an existing secondary subnet in the secondary network. After you create a secondary subnet, you can't change its CIDR block.<br>For an IPv4 CIDR block, the allowed size is between /28 netmask and /12 netmask. For an IPv6 CIDR block, the allowed size is between /44 netmask and /64 netmask. Amazon Web Services reserves IP addresses in each secondary subnet for internal use. In an `rdma` secondary subnet, Amazon Web Services reserves the first four IP addresses and the last IP address. In a `virtual-edge` secondary subnet, Amazon Web Services reserves the first five IP addresses and the last IP address.
- HTTP: `POST /` with `Action=CreateSecondarySubnet`
- CLI: `aws ec2 create-secondary-subnet`
- boto3: `create_secondary_subnet` (client `ec2`)
- IAM actions: `ec2:CreateSecondarySubnet`, `ec2:CreateTags`

Request (`CreateSecondarySubnetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensure Idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |
| `AvailabilityZone` | string | no |  | The Availability Zone for the secondary subnet. You must specify either `AvailabilityZone` or `AvailabilityZoneId`, but not both. For a secondary subnet in a `virtual-edge` secondary network, specify the Availability Zone that you specified when you created the secondary network. |
| `AvailabilityZoneId` | string | no |  | The ID of the Availability Zone for the secondary subnet. You must specify either `AvailabilityZone` or `AvailabilityZoneId`, but not both. For a secondary subnet in a `virtual-edge` secondary network, specify the Availability Zone that you specified when you created the secondary network. This option is preferred over `AvailabilityZone` because it provides a consistent identifier across Amazon Web Services accounts. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Ipv4CidrBlock` | string | no |  | The IPv4 CIDR block for the secondary subnet. The allowed size for the CIDR block is between /28 netmask and /12 netmask. |
| `SecondaryNetworkId` | string | yes |  | The ID of the secondary network in which to create the secondary subnet. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to assign to the secondary subnet. |
| `Ipv6CidrBlock` | string | no |  | The IPv6 CIDR block for the secondary subnet. The CIDR block size must be between /44 and /64. Supported only for `virtual-edge` secondary networks. |

Response (`CreateSecondarySubnetResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SecondarySubnet` | [SecondarySubnet](shapes-11.md#secondarysubnet) |  | Information about the secondary subnet. |
| `ClientToken` | string |  | Unique, case-sensitive identifier to ensure the idempotency of the request. Only returned if a client token was provided in the request. |

### `CreateSecurityGroup`

- Creates a security group.<br>A security group acts as a virtual firewall for your instance to control inbound and outbound traffic. For more information, see [Amazon EC2 security groups](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/using-network-security.html) in the Amazon EC2 User Guide and [Security groups for your VPC](https://docs.aws.amazon.com/AmazonVPC/latest/UserGuide/VPC_SecurityGroups.html) in the Amazon VPC User Guide.<br>When you create a security group, you specify a friendly name of your choice. You can't have two security groups for the same VPC with the same name.<br>You have a default security group for use in your VPC. If you don't specify a security group when you launch an instance, the instance is launched into the appropriate default security group. A default security group includes a default rule that grants instances unrestricted network access to each other.<br>You can add or remove rules from your security groups using AuthorizeSecurityGroupIngress, AuthorizeSecurityGroupEgress, RevokeSecurityGroupIngress, and RevokeSecurityGroupEgress.<br>For more information about VPC security group limits, see [Amazon VPC Limits](https://docs.aws.amazon.com/vpc/latest/userguide/amazon-vpc-limits.html).
- HTTP: `POST /` with `Action=CreateSecurityGroup`
- CLI: `aws ec2 create-security-group`
- boto3: `create_security_group` (client `ec2`)
- IAM actions: `ec2:CreateSecurityGroup`, `ec2:CreateTags`

Request (`CreateSecurityGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | yes |  | A description for the security group.<br>Constraints: Up to 255 characters in length<br>Valid characters: a-z, A-Z, 0-9, spaces, and .\_-:/()#,@[]+=&;{}!$\* |
| `GroupName` | string | yes |  | The name of the security group. Names are case-insensitive and must be unique within the VPC.<br>Constraints: Up to 255 characters in length. Can't start with `sg-`.<br>Valid characters: a-z, A-Z, 0-9, spaces, and .\_-:/()#,@[]+=&;{}!$\* |
| `VpcId` | string | no |  | The ID of the VPC. Required for a nondefault VPC. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to assign to the security group. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`CreateSecurityGroupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GroupId` | string |  | The ID of the security group. |
| `Tags` | list<[Tag](shapes-10.md#tag)> |  | The tags assigned to the security group. |
| `SecurityGroupArn` | string |  | The security group ARN. |

Example from the model (`smithy.api#examples` of `CreateSecurityGroup`, lines 27459-27470 of the model file, verbatim): To create a security group for a VPC

```json
          {
            "title": "To create a security group for a VPC",
            "documentation": "This example creates a security group for the specified VPC.",
            "input": {
              "Description": "My security group",
              "GroupName": "my-security-group",
              "VpcId": "vpc-1a2b3c4d"
            },
            "output": {
              "GroupId": "sg-903004f8"
            }
          }
```

### `CreateSnapshot`

- Creates a snapshot of an EBS volume and stores it in Amazon S3. You can use snapshots for backups, to make copies of EBS volumes, and to save data before shutting down an instance.<br>The location of the source EBS volume determines where you can create the snapshot.<br>- If the source volume is in a Region, you must create the snapshot in the same Region as the volume.<br>- If the source volume is in a Local Zone, you can create the snapshot in the same Local Zone or in its parent Amazon Web Services Region.<br>- If the source volume is on an Outpost, you can create the snapshot on the same Outpost or in its parent Amazon Web Services Region.<br>When a snapshot is created, any Amazon Web Services Marketplace product codes that are associated with the source volume are propagated to the snapshot.<br>You can take a snapshot of an attached volume that is in use. However, snapshots only capture data that has been written to your Amazon EBS volume at the time the snapshot command is issued; this might exclude any data that has been cached by any applications or the operating system. If you can pause any file systems on the volume long enough to take a snapshot, your snapshot should be complete. However, if you cannot pause all file writes to the volume, you should unmount the volume from within the instance, issue the snapshot command, and then remount the volume to ensure a consistent and complete snapshot. You may remount and use your volume while the snapshot status is `pending`.<br>When you create a snapshot for an EBS volume that serves as a root device, we recommend that you stop the instance before taking the snapshot.<br>Snapshots that are taken from encrypted volumes are automatically encrypted. Volumes that are created from encrypted snapshots are also automatically encrypted. Your encrypted volumes and any associated snapshots always remain protected. For more information, see [Amazon EBS encryption](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-encryption.html) in the Amazon EBS User Guide.
- HTTP: `POST /` with `Action=CreateSnapshot`
- CLI: `aws ec2 create-snapshot`
- boto3: `create_snapshot` (client `ec2`)
- IAM actions: `ec2:CreateSnapshot`, `ec2:CreateTags`

Request (`CreateSnapshotRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no |  | A description for the snapshot. |
| `OutpostArn` | string | no |  | Note:<br>Only supported for volumes on Outposts. If the source volume is not on an Outpost, omit this parameter.<br>- To create the snapshot on the same Outpost as the source volume, specify the ARN of that Outpost. The snapshot must be created on the same Outpost as the volume.<br>- To create the snapshot in the parent Region of the Outpost, omit this parameter.<br>For more information, see [Create local snapshots from volumes on an Outpost](https://docs.aws.amazon.com/ebs/latest/userguide/snapshots-outposts.html#create-snapshot) in the Amazon EBS User Guide. |
| `VolumeId` | string | yes |  | The ID of the Amazon EBS volume. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to apply to the snapshot during creation. |
| `Location` | [SnapshotLocationEnum](shapes-10.md#snapshotlocationenum) | no |  | Note:<br>Only supported for volumes in Local Zones. If the source volume is not in a Local Zone, omit this parameter.<br>- To create a local snapshot in the same Local Zone as the source volume, specify `local`.<br>- To create a regional snapshot in the parent Region of the Local Zone, specify `regional` or omit this parameter.<br>Default value: `regional` |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`Snapshot`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OwnerAlias` | string |  | The Amazon Web Services owner alias, from an Amazon-maintained list (`amazon`). This is not the user-configured Amazon Web Services account alias set using the IAM console. |
| `OutpostArn` | string |  | The ARN of the Outpost on which the snapshot is stored. For more information, see [Amazon EBS local snapshots on Outposts](https://docs.aws.amazon.com/ebs/latest/userguide/snapshots-outposts.html) in the Amazon EBS User Guide. |
| `Tags` | list<[Tag](shapes-10.md#tag)> |  | Any tags assigned to the snapshot. |
| `StorageTier` | [StorageTier](shapes-10.md#storagetier) |  | The storage tier in which the snapshot is stored. `standard` indicates that the snapshot is stored in the standard snapshot storage tier and that it is ready for use. `archive` indicates that the snapshot is currently archived and that it must be restored before it can be used. |
| `RestoreExpiryTime` | timestamp |  | Only for archived snapshots that are temporarily restored. Indicates the date and time when a temporarily restored snapshot will be automatically re-archived. |
| `SseType` | [SSEType](shapes-9.md#ssetype) |  | Reserved for future use. |
| `AvailabilityZone` | string |  | The Availability Zone or Local Zone of the snapshot. For example, `us-west-1a` (Availability Zone) or `us-west-2-lax-1a` (Local Zone). |
| `TransferType` | [TransferType](shapes-12.md#transfertype) |  | Note:<br>Only for snapshot copies.<br>Indicates whether the snapshot copy was created with a standard or time-based snapshot copy operation. Time-based snapshot copy operations complete within the completion duration specified in the request. Standard snapshot copy operations are completed on a best-effort basis.<br>- `standard` - The snapshot copy was created with a standard snapshot copy operation.<br>- `time-based` - The snapshot copy was created with a time-based snapshot copy operation. |
| `CompletionDurationMinutes` | integer |  | Note:<br>Only for snapshot copies created with time-based snapshot copy operations.<br>The completion duration requested for the time-based snapshot copy operation. |
| `CompletionTime` | timestamp |  | The time stamp when the snapshot was completed. |
| `FullSnapshotSizeInBytes` | long |  | The full size of the snapshot, in bytes.<br>Important:<br>This is not the incremental size of the snapshot. This is the full snapshot size and represents the size of all the blocks that were written to the source volume at the time the snapshot was created. |
| `AssociatedKmsKeys` | list<[AssociatedKmsKey](shapes-1.md#associatedkmskey)> |  | The additional KMS keys that are associated with the snapshot. |
| `SnapshotId` | string |  | The ID of the snapshot. Each snapshot receives a unique identifier when it is created. |
| `VolumeId` | string |  | The ID of the volume that was used to create the snapshot. Snapshots created by a copy snapshot operation have an arbitrary volume ID that you should not use for any purpose. |
| `State` | [SnapshotState](shapes-10.md#snapshotstate) |  | The snapshot state. |
| `StateMessage` | string |  | Encrypted Amazon EBS snapshots are copied asynchronously. If a snapshot copy operation fails (for example, if the proper KMS permissions are not obtained) this field displays error state details to help you diagnose why the error occurred. This parameter is only returned by DescribeSnapshots. |
| `StartTime` | timestamp |  | The time stamp when the snapshot was initiated. |
| `Progress` | string |  | The progress of the snapshot, as a percentage. |
| `OwnerId` | string |  | The ID of the Amazon Web Services account that owns the EBS snapshot. |
| `Description` | string |  | The description for the snapshot. |
| `VolumeSize` | integer |  | The size of the volume, in GiB. |
| `Encrypted` | boolean |  | Indicates whether the snapshot is encrypted. |
| `KmsKeyId` | string |  | The Amazon Resource Name (ARN) of the KMS key that was used to protect the volume encryption key for the parent volume. |
| `DataEncryptionKeyId` | string |  | The data encryption key identifier for the snapshot. This value is a unique identifier that corresponds to the data encryption key that was used to encrypt the original volume or snapshot copy. Because data encryption keys are inherited by volumes created from snapshots, and vice versa, if snapshots share the same data encryption key identifier, then they belong to the same volume/snapshot lineage. This parameter is only returned by DescribeSnapshots. |

Example from the model (`smithy.api#examples` of `CreateSnapshot`, lines 27563-27580 of the model file, verbatim): To create a snapshot

```json
          {
            "title": "To create a snapshot",
            "documentation": "This example creates a snapshot of the volume with a volume ID of ``vol-1234567890abcdef0`` and a short description to identify the snapshot.",
            "input": {
              "VolumeId": "vol-1234567890abcdef0",
              "Description": "This is my root volume snapshot."
            },
            "output": {
              "Description": "This is my root volume snapshot.",
              "Tags": [],
              "VolumeId": "vol-1234567890abcdef0",
              "State": "pending",
              "VolumeSize": 8,
              "StartTime": "2014-02-28T21:06:01.000Z",
              "OwnerId": "012345678910",
              "SnapshotId": "snap-066877671789bd71b"
            }
          }
```

### `CreateSnapshots`

- Creates crash-consistent snapshots of multiple EBS volumes attached to an Amazon EC2 instance. Volumes are chosen by specifying an instance. Each volume attached to the specified instance will produce one snapshot that is crash-consistent across the instance. You can include all of the volumes currently attached to the instance, or you can exclude the root volume or specific data (non-root) volumes from the multi-volume snapshot set.<br>The location of the source instance determines where you can create the snapshots.<br>- If the source instance is in a Region, you must create the snapshots in the same Region as the instance.<br>- If the source instance is in a Local Zone, you can create the snapshots in the same Local Zone or in its parent Amazon Web Services Region.<br>- If the source instance is on an Outpost, you can create the snapshots on the same Outpost or in its parent Amazon Web Services Region.
- HTTP: `POST /` with `Action=CreateSnapshots`
- CLI: `aws ec2 create-snapshots`
- boto3: `create_snapshots` (client `ec2`)
- IAM actions: `ec2:CreateSnapshots`, `ec2:CreateTags`

Request (`CreateSnapshotsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no |  | A description propagated to every snapshot specified by the instance. |
| `InstanceSpecification` | [InstanceSpecification](shapes-4.md#instancespecification) | yes |  | The instance to specify which volumes should be included in the snapshots. |
| `OutpostArn` | string | no |  | Note:<br>Only supported for instances on Outposts. If the source instance is not on an Outpost, omit this parameter.<br>- To create the snapshots on the same Outpost as the source instance, specify the ARN of that Outpost. The snapshots must be created on the same Outpost as the instance.<br>- To create the snapshots in the parent Region of the Outpost, omit this parameter.<br>For more information, see [Create local snapshots from volumes on an Outpost](https://docs.aws.amazon.com/ebs/latest/userguide/snapshots-outposts.html#create-snapshot) in the Amazon EBS User Guide. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | Tags to apply to every snapshot specified by the instance. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `CopyTagsFromSource` | [CopyTagsFromSource](shapes-2.md#copytagsfromsource) | no |  | Copies the tags from the specified volume to corresponding snapshot. |
| `Location` | [SnapshotLocationEnum](shapes-10.md#snapshotlocationenum) | no |  | Note:<br>Only supported for instances in Local Zones. If the source instance is not in a Local Zone, omit this parameter.<br>- To create local snapshots in the same Local Zone as the source instance, specify `local`.<br>- To create regional snapshots in the parent Region of the Local Zone, specify `regional` or omit this parameter.<br>Default value: `regional` |

Response (`CreateSnapshotsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Snapshots` | list<[SnapshotInfo](shapes-11.md#snapshotinfo)> |  | List of snapshots. |

### `CreateSpotDatafeedSubscription`

- Creates a data feed for Spot Instances, enabling you to view Spot Instance usage logs. You can create one data feed per Amazon Web Services account. For more information, see [Spot Instance data feed](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/spot-data-feeds.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=CreateSpotDatafeedSubscription`
- CLI: `aws ec2 create-spot-datafeed-subscription`
- boto3: `create_spot_datafeed_subscription` (client `ec2`)
- IAM actions: `ec2:CreateSpotDatafeedSubscription`

Request (`CreateSpotDatafeedSubscriptionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Bucket` | string | yes |  | The name of the Amazon S3 bucket in which to store the Spot Instance data feed. For more information about bucket names, see [Bucket naming rules](https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucketnamingrules.html) in the Amazon S3 User Guide. |
| `Prefix` | string | no |  | The prefix for the data feed file names. |

Response (`CreateSpotDatafeedSubscriptionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SpotDatafeedSubscription` | [SpotDatafeedSubscription](shapes-10.md#spotdatafeedsubscription) |  | The Spot Instance data feed subscription. |

Example from the model (`smithy.api#examples` of `CreateSpotDatafeedSubscription`, lines 27725-27740 of the model file, verbatim): To create a Spot Instance datafeed

```json
          {
            "title": "To create a Spot Instance datafeed",
            "documentation": "This example creates a Spot Instance data feed for your AWS account.",
            "input": {
              "Bucket": "my-s3-bucket",
              "Prefix": "spotdata"
            },
            "output": {
              "SpotDatafeedSubscription": {
                "OwnerId": "123456789012",
                "Prefix": "spotdata",
                "Bucket": "my-s3-bucket",
                "State": "Active"
              }
            }
          }
```

### `CreateStoreImageTask`

- Stores an AMI as a single object in an Amazon S3 bucket.<br>To use this API, you must have the required permissions. For more information, see [Permissions for storing and restoring AMIs using S3](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/work-with-ami-store-restore.html#ami-s3-permissions) in the Amazon EC2 User Guide.<br>For more information, see [Store and restore an AMI using S3](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ami-store-restore.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=CreateStoreImageTask`
- CLI: `aws ec2 create-store-image-task`
- boto3: `create_store_image_task` (client `ec2`)
- IAM actions: `ec2:CreateStoreImageTask`

Request (`CreateStoreImageTaskRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImageId` | string | yes |  | The ID of the AMI. |
| `Bucket` | string | yes |  | The name of the Amazon S3 bucket in which the AMI object will be stored. The bucket must be in the Region in which the request is being made. The AMI object appears in the bucket only after the upload task has completed. |
| `S3ObjectTags` | list<[S3ObjectTag](shapes-9.md#s3objecttag)> | no |  | The tags to apply to the AMI object that will be stored in the Amazon S3 bucket. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`CreateStoreImageTaskResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ObjectKey` | string |  | The name of the stored AMI object in the S3 bucket. |

### `CreateSubnet`

- Creates a subnet in the specified VPC. For an IPv4 only subnet, specify an IPv4 CIDR block. If the VPC has an IPv6 CIDR block, you can create an IPv6 only subnet or a dual stack subnet instead. For an IPv6 only subnet, specify an IPv6 CIDR block. For a dual stack subnet, specify both an IPv4 CIDR block and an IPv6 CIDR block.<br>A subnet CIDR block must not overlap the CIDR block of an existing subnet in the VPC. After you create a subnet, you can't change its CIDR block.<br>The allowed size for an IPv4 subnet is between a /28 netmask (16 IP addresses) and a /16 netmask (65,536 IP addresses). Amazon Web Services reserves both the first four and the last IPv4 address in each subnet's CIDR block. They're not available for your use.<br>If you've associated an IPv6 CIDR block with your VPC, you can associate an IPv6 CIDR block with a subnet when you create it.<br>If you add more than one subnet to a VPC, they're set up in a star topology with a logical router in the middle.<br>When you stop an instance in a subnet, it retains its private IPv4 address. It's therefore possible to have a subnet with no running instances (they're all stopped), but no remaining IP addresses available.<br>For more information, see [Subnets](https://docs.aws.amazon.com/vpc/latest/userguide/configure-subnets.html) in the Amazon VPC User Guide.
- HTTP: `POST /` with `Action=CreateSubnet`
- CLI: `aws ec2 create-subnet`
- boto3: `create_subnet` (client `ec2`)
- IAM actions: `ec2:CreateSubnet`, `ec2:CreateTags`

Request (`CreateSubnetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to assign to the subnet. |
| `AvailabilityZone` | string | no |  | The Availability Zone or Local Zone for the subnet.<br>Default: Amazon Web Services selects one for you. If you create more than one subnet in your VPC, we do not necessarily select a different zone for each subnet.<br>To create a subnet in a Local Zone, set this value to the Local Zone ID, for example `us-west-2-lax-1a`. For information about the Regions that support Local Zones, see [Available Local Zones](https://docs.aws.amazon.com/local-zones/latest/ug/available-local-zones.html).<br>To create a subnet in an Outpost, set this value to the Availability Zone for the Outpost and specify the Outpost ARN. |
| `AvailabilityZoneId` | string | no |  | The AZ ID or the Local Zone ID of the subnet. |
| `CidrBlock` | string | no |  | The IPv4 network range for the subnet, in CIDR notation. For example, `10.0.0.0/24`. We modify the specified CIDR block to its canonical form; for example, if you specify `100.68.0.18/18`, we modify it to `100.68.0.0/18`.<br>This parameter is not supported for an IPv6 only subnet. |
| `Ipv6CidrBlock` | string | no |  | The IPv6 network range for the subnet, in CIDR notation. This parameter is required for an IPv6 only subnet. |
| `OutpostArn` | string | no |  | The Amazon Resource Name (ARN) of the Outpost. If you specify an Outpost ARN, you must also specify the Availability Zone of the Outpost subnet. |
| `VpcId` | string | yes |  | The ID of the VPC. |
| `Ipv6Native` | boolean | no |  | Indicates whether to create an IPv6 only subnet. |
| `Ipv4IpamPoolId` | string | no |  | An IPv4 IPAM pool ID for the subnet. |
| `Ipv4NetmaskLength` | integer | no |  | An IPv4 netmask length for the subnet. |
| `Ipv6IpamPoolId` | string | no |  | An IPv6 IPAM pool ID for the subnet. |
| `Ipv6NetmaskLength` | integer | no |  | An IPv6 netmask length for the subnet. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`CreateSubnetResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Subnet` | [Subnet](shapes-12.md#subnet) |  | Information about the subnet. |

Example from the model (`smithy.api#examples` of `CreateSubnet`, lines 27872-27889 of the model file, verbatim): To create a subnet

```json
          {
            "title": "To create a subnet",
            "documentation": "This example creates a subnet in the specified VPC with the specified CIDR block. We recommend that you let us select an Availability Zone for you.",
            "input": {
              "VpcId": "vpc-a01106c2",
              "CidrBlock": "10.0.1.0/24"
            },
            "output": {
              "Subnet": {
                "VpcId": "vpc-a01106c2",
                "CidrBlock": "10.0.1.0/24",
                "State": "pending",
                "AvailabilityZone": "us-west-2c",
                "SubnetId": "subnet-9d4a7b6c",
                "AvailableIpAddressCount": 251
              }
            }
          }
```

### `CreateSubnetCidrReservation`

- Creates a subnet CIDR reservation. For more information, see [Subnet CIDR reservations](https://docs.aws.amazon.com/vpc/latest/userguide/subnet-cidr-reservation.html) in the Amazon VPC User Guide and [Manage prefixes for your network interfaces](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/work-with-prefixes.html) in the Amazon EC2 User Guide.
- HTTP: `POST /` with `Action=CreateSubnetCidrReservation`
- CLI: `aws ec2 create-subnet-cidr-reservation`
- boto3: `create_subnet_cidr_reservation` (client `ec2`)
- IAM actions: `ec2:CreateSubnetCidrReservation`, `ec2:CreateTags`

Request (`CreateSubnetCidrReservationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubnetId` | string | yes |  | The ID of the subnet. |
| `Cidr` | string | yes |  | The IPv4 or IPV6 CIDR range to reserve. |
| `ReservationType` | [SubnetCidrReservationType](shapes-10.md#subnetcidrreservationtype) | yes |  | The type of reservation. The reservation type determines how the reserved IP addresses are assigned to resources.<br>- `prefix` - Amazon Web Services assigns the reserved IP addresses to network interfaces.<br>- `explicit` - You assign the reserved IP addresses to network interfaces. |
| `Description` | string | no |  | The description to assign to the subnet CIDR reservation. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to assign to the subnet CIDR reservation. |

Response (`CreateSubnetCidrReservationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SubnetCidrReservation` | [SubnetCidrReservation](shapes-12.md#subnetcidrreservation) |  | Information about the created subnet CIDR reservation. |

### `CreateTags`

- Adds or overwrites only the specified tags for the specified Amazon EC2 resource or resources. When you specify an existing tag key, the value is overwritten with the new value. Each resource can have a maximum of 50 tags. Each tag consists of a key and optional value. Tag keys must be unique per resource.<br>For more information about tags, see [Tag your Amazon EC2 resources](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Using_Tags.html) in the Amazon Elastic Compute Cloud User Guide. For more information about creating IAM policies that control users' access to resources based on tags, see [Supported resource-level permissions for Amazon EC2 API actions](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-supported-iam-actions-resources.html) in the Amazon Elastic Compute Cloud User Guide.
- HTTP: `POST /` with `Action=CreateTags`
- CLI: `aws ec2 create-tags`
- boto3: `create_tags` (client `ec2`)
- IAM actions: `ec2:CreateTags`

Request (`CreateTagsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Resources` | list<string> | yes |  | The IDs of the resources, separated by spaces.<br>Constraints: Up to 1000 resource IDs. We recommend breaking up this request into smaller batches. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | yes |  | The tags. The `value` parameter is required, but if you don't want the tag to have a value, specify the parameter with no value, and we set the value to an empty string. |

Response: none

Example from the model (`smithy.api#examples` of `CreateTags`, lines 28090-28104 of the model file, verbatim): To add a tag to a resource

```json
          {
            "title": "To add a tag to a resource",
            "documentation": "This example adds the tag Stack=production to the specified image, or overwrites an existing tag for the AMI where the tag key is Stack.",
            "input": {
              "Resources": [
                "ami-78a54011"
              ],
              "Tags": [
                {
                  "Key": "Stack",
                  "Value": "production"
                }
              ]
            }
          }
```

### `CreateTrafficMirrorFilter`

- Creates a Traffic Mirror filter.<br>A Traffic Mirror filter is a set of rules that defines the traffic to mirror.<br>By default, no traffic is mirrored. To mirror traffic, use [CreateTrafficMirrorFilterRule](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateTrafficMirrorFilterRule.htm) to add Traffic Mirror rules to the filter. The rules you add define what traffic gets mirrored. You can also use [ModifyTrafficMirrorFilterNetworkServices](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_ModifyTrafficMirrorFilterNetworkServices.html) to mirror supported network services.
- HTTP: `POST /` with `Action=CreateTrafficMirrorFilter`
- CLI: `aws ec2 create-traffic-mirror-filter`
- boto3: `create_traffic_mirror_filter` (client `ec2`)
- IAM actions: `ec2:CreateTags`, `ec2:CreateTrafficMirrorFilter`

Request (`CreateTrafficMirrorFilterRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no |  | The description of the Traffic Mirror filter. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to assign to a Traffic Mirror filter. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [How to ensure idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |

Response (`CreateTrafficMirrorFilterResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrafficMirrorFilter` | [TrafficMirrorFilter](shapes-12.md#trafficmirrorfilter) |  | Information about the Traffic Mirror filter. |
| `ClientToken` | string |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [How to ensure idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |

### `CreateTrafficMirrorFilterRule`

- Creates a Traffic Mirror filter rule.<br>A Traffic Mirror rule defines the Traffic Mirror source traffic to mirror.<br>You need the Traffic Mirror filter ID when you create the rule.
- HTTP: `POST /` with `Action=CreateTrafficMirrorFilterRule`
- CLI: `aws ec2 create-traffic-mirror-filter-rule`
- boto3: `create_traffic_mirror_filter_rule` (client `ec2`)
- IAM actions: `ec2:CreateTags`, `ec2:CreateTrafficMirrorFilterRule`

Request (`CreateTrafficMirrorFilterRuleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrafficMirrorFilterId` | string | yes |  | The ID of the filter that this rule is associated with. |
| `TrafficDirection` | [TrafficDirection](shapes-12.md#trafficdirection) | yes |  | The type of traffic. |
| `RuleNumber` | integer | yes |  | The number of the Traffic Mirror rule. This number must be unique for each Traffic Mirror rule in a given direction. The rules are processed in ascending order by rule number. |
| `RuleAction` | [TrafficMirrorRuleAction](shapes-12.md#trafficmirrorruleaction) | yes |  | The action to take on the filtered traffic. |
| `DestinationPortRange` | [TrafficMirrorPortRangeRequest](shapes-12.md#trafficmirrorportrangerequest) | no |  | The destination port range. |
| `SourcePortRange` | [TrafficMirrorPortRangeRequest](shapes-12.md#trafficmirrorportrangerequest) | no |  | The source port range. |
| `Protocol` | integer | no |  | The protocol, for example UDP, to assign to the Traffic Mirror rule.<br>For information about the protocol value, see [Protocol Numbers](https://www.iana.org/assignments/protocol-numbers/protocol-numbers.xhtml) on the Internet Assigned Numbers Authority (IANA) website. |
| `DestinationCidrBlock` | string | yes |  | The destination CIDR block to assign to the Traffic Mirror rule. |
| `SourceCidrBlock` | string | yes |  | The source CIDR block to assign to the Traffic Mirror rule. |
| `Description` | string | no |  | The description of the Traffic Mirror rule. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [How to ensure idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | Traffic Mirroring tags specifications. |

Response (`CreateTrafficMirrorFilterRuleResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrafficMirrorFilterRule` | [TrafficMirrorFilterRule](shapes-12.md#trafficmirrorfilterrule) |  | The Traffic Mirror rule. |
| `ClientToken` | string |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [How to ensure idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |

### `CreateTrafficMirrorSession`

- Creates a Traffic Mirror session.<br>A Traffic Mirror session actively copies packets from a Traffic Mirror source to a Traffic Mirror target. Create a filter, and then assign it to the session to define a subset of the traffic to mirror, for example all TCP traffic.<br>The Traffic Mirror source and the Traffic Mirror target (monitoring appliances) can be in the same VPC, or in a different VPC connected via VPC peering or a transit gateway.<br>By default, no traffic is mirrored. Use [CreateTrafficMirrorFilter](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateTrafficMirrorFilter.html) to create filter rules that specify the traffic to mirror.
- HTTP: `POST /` with `Action=CreateTrafficMirrorSession`
- CLI: `aws ec2 create-traffic-mirror-session`
- boto3: `create_traffic_mirror_session` (client `ec2`)
- IAM actions: `ec2:CreateTags`, `ec2:CreateTrafficMirrorSession`

Request (`CreateTrafficMirrorSessionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NetworkInterfaceId` | string | yes |  | The ID of the source network interface. |
| `TrafficMirrorTargetId` | string | yes |  | The ID of the Traffic Mirror target. |
| `TrafficMirrorFilterId` | string | yes |  | The ID of the Traffic Mirror filter. |
| `PacketLength` | integer | no |  | The number of bytes in each packet to mirror. These are bytes after the VXLAN header. Do not specify this parameter when you want to mirror the entire packet. To mirror a subset of the packet, set this to the length (in bytes) that you want to mirror. For example, if you set this value to 100, then the first 100 bytes that meet the filter criteria are copied to the target.<br>If you do not want to mirror the entire packet, use the `PacketLength` parameter to specify the number of bytes in each packet to mirror.<br>For sessions with Network Load Balancer (NLB) Traffic Mirror targets the default `PacketLength` will be set to 8500. Valid values are 1-8500. Setting a `PacketLength` greater than 8500 will result in an error response. |
| `SessionNumber` | integer | yes |  | The session number determines the order in which sessions are evaluated when an interface is used by multiple sessions. The first session with a matching filter is the one that mirrors the packets.<br>Valid values are 1-32766. |
| `VirtualNetworkId` | integer | no |  | The VXLAN ID for the Traffic Mirror session. For more information about the VXLAN protocol, see [RFC 7348](https://datatracker.ietf.org/doc/html/rfc7348). If you do not specify a `VirtualNetworkId`, an account-wide unique ID is chosen at random. |
| `Description` | string | no |  | The description of the Traffic Mirror session. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to assign to a Traffic Mirror session. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [How to ensure idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |

Response (`CreateTrafficMirrorSessionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrafficMirrorSession` | [TrafficMirrorSession](shapes-12.md#trafficmirrorsession) |  | Information about the Traffic Mirror session. |
| `ClientToken` | string |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [How to ensure idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |

### `CreateTrafficMirrorTarget`

- Creates a target for your Traffic Mirror session.<br>A Traffic Mirror target is the destination for mirrored traffic. The Traffic Mirror source and the Traffic Mirror target (monitoring appliances) can be in the same VPC, or in different VPCs connected via VPC peering or a transit gateway.<br>A Traffic Mirror target can be a network interface, a Network Load Balancer, or a Gateway Load Balancer endpoint.<br>To use the target in a Traffic Mirror session, use [CreateTrafficMirrorSession](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateTrafficMirrorSession.htm).
- HTTP: `POST /` with `Action=CreateTrafficMirrorTarget`
- CLI: `aws ec2 create-traffic-mirror-target`
- boto3: `create_traffic_mirror_target` (client `ec2`)
- IAM actions: `ec2:CreateTags`, `ec2:CreateTrafficMirrorTarget`

Request (`CreateTrafficMirrorTargetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NetworkInterfaceId` | string | no |  | The network interface ID that is associated with the target. |
| `NetworkLoadBalancerArn` | string | no |  | The Amazon Resource Name (ARN) of the Network Load Balancer that is associated with the target. |
| `Description` | string | no |  | The description of the Traffic Mirror target. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to assign to the Traffic Mirror target. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [How to ensure idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |
| `GatewayLoadBalancerEndpointId` | string | no |  | The ID of the Gateway Load Balancer endpoint. |

Response (`CreateTrafficMirrorTargetResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrafficMirrorTarget` | [TrafficMirrorTarget](shapes-12.md#trafficmirrortarget) |  | Information about the Traffic Mirror target. |
| `ClientToken` | string |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [How to ensure idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |

### `CreateTransitGateway`

- Creates a transit gateway.<br>You can use a transit gateway to interconnect your virtual private clouds (VPC) and on-premises networks. After the transit gateway enters the `available` state, you can attach your VPCs and VPN connections to the transit gateway.<br>To attach your VPCs, use CreateTransitGatewayVpcAttachment.<br>To attach a VPN connection, use CreateCustomerGateway to create a customer gateway and specify the ID of the customer gateway and the ID of the transit gateway in a call to CreateVpnConnection.<br>When you create a transit gateway, we create a default transit gateway route table and use it as the default association route table and the default propagation route table. You can use CreateTransitGatewayRouteTable to create additional transit gateway route tables. If you disable automatic route propagation, we do not create a default transit gateway route table. You can use EnableTransitGatewayRouteTablePropagation to propagate routes from a resource attachment to a transit gateway route table. If you disable automatic associations, you can use AssociateTransitGatewayRouteTable to associate a resource attachment with a transit gateway route table.
- HTTP: `POST /` with `Action=CreateTransitGateway`
- CLI: `aws ec2 create-transit-gateway`
- boto3: `create_transit_gateway` (client `ec2`)
- IAM actions: `ec2:CreateTags`, `ec2:CreateTransitGateway`

Request (`CreateTransitGatewayRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no |  | A description of the transit gateway. |
| `Options` | [TransitGatewayRequestOptions](shapes-15.md#transitgatewayrequestoptions) | no |  | The transit gateway options. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to apply to the transit gateway. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`CreateTransitGatewayResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGateway` | [TransitGateway](shapes-15.md#transitgateway) |  | Information about the transit gateway. |

### `CreateTransitGatewayConnect`

- Creates a Connect attachment from a specified transit gateway attachment. A Connect attachment is a GRE-based tunnel attachment that you can use to establish a connection between a transit gateway and an appliance.<br>A Connect attachment uses an existing VPC or Amazon Web Services Direct Connect attachment as the underlying transport mechanism.
- HTTP: `POST /` with `Action=CreateTransitGatewayConnect`
- CLI: `aws ec2 create-transit-gateway-connect`
- boto3: `create_transit_gateway_connect` (client `ec2`)
- IAM actions: `ec2:CreateTags`, `ec2:CreateTransitGatewayConnect`

Request (`CreateTransitGatewayConnectRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransportTransitGatewayAttachmentId` | string | yes |  | The ID of the transit gateway attachment. You can specify a VPC attachment or Amazon Web Services Direct Connect attachment. |
| `Options` | [CreateTransitGatewayConnectRequestOptions](shapes-8.md#createtransitgatewayconnectrequestoptions) | yes |  | The Connect attachment options. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to apply to the Connect attachment. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`CreateTransitGatewayConnectResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGatewayConnect` | [TransitGatewayConnect](shapes-12.md#transitgatewayconnect) |  | Information about the Connect attachment. |

### `CreateTransitGatewayConnectPeer`

- Creates a Connect peer for a specified transit gateway Connect attachment between a transit gateway and an appliance.<br>The peer address and transit gateway address must be the same IP address family (IPv4 or IPv6).<br>For more information, see [Connect peers](https://docs.aws.amazon.com/vpc/latest/tgw/tgw-connect.html#tgw-connect-peer) in the Amazon Web Services Transit Gateways Guide.
- HTTP: `POST /` with `Action=CreateTransitGatewayConnectPeer`
- CLI: `aws ec2 create-transit-gateway-connect-peer`
- boto3: `create_transit_gateway_connect_peer` (client `ec2`)
- IAM actions: `ec2:CreateTags`, `ec2:CreateTransitGatewayConnectPeer`

Request (`CreateTransitGatewayConnectPeerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayAttachmentId` | string | yes |  | The ID of the Connect attachment. |
| `TransitGatewayAddress` | string | no |  | The peer IP address (GRE outer IP address) on the transit gateway side of the Connect peer, which must be specified from a transit gateway CIDR block. If not specified, Amazon automatically assigns the first available IP address from the transit gateway CIDR block. |
| `PeerAddress` | string | yes |  | The peer IP address (GRE outer IP address) on the appliance side of the Connect peer. |
| `BgpOptions` | [TransitGatewayConnectRequestBgpOptions](shapes-12.md#transitgatewayconnectrequestbgpoptions) | no |  | The BGP options for the Connect peer. |
| `InsideCidrBlocks` | list<string> | yes |  | The range of inside IP addresses that are used for BGP peering. You must specify a size /29 IPv4 CIDR block from the `169.254.0.0/16` range. The first address from the range must be configured on the appliance as the BGP IP address. You can also optionally specify a size /125 IPv6 CIDR block from the `fd00::/8` range. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to apply to the Connect peer. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`CreateTransitGatewayConnectPeerResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGatewayConnectPeer` | [TransitGatewayConnectPeer](shapes-12.md#transitgatewayconnectpeer) |  | Information about the Connect peer. |

### `CreateTransitGatewayMeteringPolicy`

- Creates a metering policy for a transit gateway to track and measure network traffic.
- HTTP: `POST /` with `Action=CreateTransitGatewayMeteringPolicy`
- CLI: `aws ec2 create-transit-gateway-metering-policy`
- boto3: `create_transit_gateway_metering_policy` (client `ec2`)
- IAM actions: `ec2:CreateTags`, `ec2:CreateTransitGatewayMeteringPolicy`

Request (`CreateTransitGatewayMeteringPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayId` | string | yes |  | The ID of the transit gateway for which to create the metering policy. |
| `MiddleboxAttachmentIds` | list<string> | no |  | The IDs of the middlebox attachments to include in the metering policy. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to assign to the metering policy. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`CreateTransitGatewayMeteringPolicyResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGatewayMeteringPolicy` | [TransitGatewayMeteringPolicy](shapes-12.md#transitgatewaymeteringpolicy) |  | Information about the created transit gateway metering policy. |

### `CreateTransitGatewayMeteringPolicyEntry`

- Creates an entry in a transit gateway metering policy to define traffic measurement rules.
- HTTP: `POST /` with `Action=CreateTransitGatewayMeteringPolicyEntry`
- CLI: `aws ec2 create-transit-gateway-metering-policy-entry`
- boto3: `create_transit_gateway_metering_policy_entry` (client `ec2`)
- IAM actions: `ec2:CreateTransitGatewayMeteringPolicyEntry`

Request (`CreateTransitGatewayMeteringPolicyEntryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayMeteringPolicyId` | string | yes |  | The ID of the transit gateway metering policy to add the entry to. |
| `PolicyRuleNumber` | integer | yes |  | The rule number for the metering policy entry. Rules are processed in order from lowest to highest number. |
| `SourceTransitGatewayAttachmentId` | string | no |  | The ID of the source transit gateway attachment for traffic matching. |
| `SourceTransitGatewayAttachmentType` | [TransitGatewayAttachmentResourceType](shapes-12.md#transitgatewayattachmentresourcetype) | no |  | The type of the source transit gateway attachment for traffic matching. Note that the `tgw-peering` resource type has been deprecated. To configure metering policies for Connect, use the transport attachment type. |
| `SourceCidrBlock` | string | no |  | The source CIDR block for traffic matching. |
| `SourcePortRange` | string | no |  | The source port range for traffic matching. |
| `DestinationTransitGatewayAttachmentId` | string | no |  | The ID of the destination transit gateway attachment for traffic matching. |
| `DestinationTransitGatewayAttachmentType` | [TransitGatewayAttachmentResourceType](shapes-12.md#transitgatewayattachmentresourcetype) | no |  | The type of the destination transit gateway attachment for traffic matching. Note that the `tgw-peering` resource type has been deprecated. To configure metering policies for Connect, use the transport attachment type. |
| `DestinationCidrBlock` | string | no |  | The destination CIDR block for traffic matching. |
| `DestinationPortRange` | string | no |  | The destination port range for traffic matching. |
| `Protocol` | string | no |  | The protocol for traffic matching (1, 6, 17, etc.). |
| `MeteredAccount` | [TransitGatewayMeteringPayerType](shapes-12.md#transitgatewaymeteringpayertype) | yes |  | The Amazon Web Services account ID to which the metered traffic should be attributed. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`CreateTransitGatewayMeteringPolicyEntryResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGatewayMeteringPolicyEntry` | [TransitGatewayMeteringPolicyEntry](shapes-12.md#transitgatewaymeteringpolicyentry) |  | Information about the created transit gateway metering policy entry. |

### `CreateTransitGatewayMulticastDomain`

- Creates a multicast domain using the specified transit gateway.<br>The transit gateway must be in the available state before you create a domain. Use [DescribeTransitGateways](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DescribeTransitGateways.html) to see the state of transit gateway.
- HTTP: `POST /` with `Action=CreateTransitGatewayMulticastDomain`
- CLI: `aws ec2 create-transit-gateway-multicast-domain`
- boto3: `create_transit_gateway_multicast_domain` (client `ec2`)
- IAM actions: `ec2:CreateTags`, `ec2:CreateTransitGatewayMulticastDomain`

Request (`CreateTransitGatewayMulticastDomainRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayId` | string | yes |  | The ID of the transit gateway. |
| `Options` | [CreateTransitGatewayMulticastDomainRequestOptions](shapes-10.md#createtransitgatewaymulticastdomainrequestoptions) | no |  | The options for the transit gateway multicast domain. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags for the transit gateway multicast domain. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`CreateTransitGatewayMulticastDomainResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGatewayMulticastDomain` | [TransitGatewayMulticastDomain](shapes-12.md#transitgatewaymulticastdomain) |  | Information about the transit gateway multicast domain. |

### `CreateTransitGatewayNetworkFunctionAttachment`

- Creates a network function attachment that connects the specified transit gateway to a Gateway Load Balancer endpoint service. Traffic that you route to the attachment is sent to the network function appliances behind the endpoint service. To use this operation, you must be the owner of the transit gateway.<br>You can create one network function attachment for each combination of transit gateway and endpoint service. The attachment remains in the `pendingAcceptance` state until the endpoint service owner accepts the endpoint connection.
- HTTP: `POST /` with `Action=CreateTransitGatewayNetworkFunctionAttachment`
- CLI: `aws ec2 create-transit-gateway-network-function-attachment`
- boto3: `create_transit_gateway_network_function_attachment` (client `ec2`)
- IAM actions: `ec2:CreateTags`, `ec2:CreateTransitGatewayNetworkFunctionAttachment`

Request (`CreateTransitGatewayNetworkFunctionAttachmentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayId` | string | yes |  | The ID of the transit gateway. The transit gateway must be in the `available` state. |
| `ServiceName` | string | yes |  | The name of the Gateway Load Balancer endpoint service. |
| `AvailabilityZones` | list<string> | no |  | The names of the Availability Zones for the attachment. You must specify at least one Availability Zone, using this parameter, `AvailabilityZoneIds`, or both. Each Availability Zone must be supported by both the transit gateway and the endpoint service. |
| `AvailabilityZoneIds` | list<string> | no |  | The IDs of the Availability Zones for the attachment. You must specify at least one Availability Zone, using this parameter, `AvailabilityZones`, or both. Each Availability Zone must be supported by both the transit gateway and the endpoint service. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to apply to the network function attachment. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`CreateTransitGatewayNetworkFunctionAttachmentResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGatewayNetworkFunctionAttachment` | [TransitGatewayNetworkFunctionAttachment](shapes-12.md#transitgatewaynetworkfunctionattachment) |  | Information about the network function attachment. |

### `CreateTransitGatewayPeeringAttachment`

- Requests a transit gateway peering attachment between the specified transit gateway (requester) and a peer transit gateway (accepter). The peer transit gateway can be in your account or a different Amazon Web Services account.<br>After you create the peering attachment, the owner of the accepter transit gateway must accept the attachment request.
- HTTP: `POST /` with `Action=CreateTransitGatewayPeeringAttachment`
- CLI: `aws ec2 create-transit-gateway-peering-attachment`
- boto3: `create_transit_gateway_peering_attachment` (client `ec2`)
- IAM actions: `ec2:CreateTags`, `ec2:CreateTransitGatewayPeeringAttachment`

Request (`CreateTransitGatewayPeeringAttachmentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayId` | string | yes |  | The ID of the transit gateway. |
| `PeerTransitGatewayId` | string | yes |  | The ID of the peer transit gateway with which to create the peering attachment. |
| `PeerAccountId` | string | yes |  | The ID of the Amazon Web Services account that owns the peer transit gateway. |
| `PeerRegion` | string | yes |  | The Region where the peer transit gateway is located. |
| `Options` | [CreateTransitGatewayPeeringAttachmentRequestOptions](shapes-12.md#createtransitgatewaypeeringattachmentrequestoptions) | no |  | Requests a transit gateway peering attachment. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to apply to the transit gateway peering attachment. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`CreateTransitGatewayPeeringAttachmentResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGatewayPeeringAttachment` | [TransitGatewayPeeringAttachment](shapes-12.md#transitgatewaypeeringattachment) |  | The transit gateway peering attachment. |

### `CreateTransitGatewayPolicyTable`

- Creates a transit gateway policy table.
- HTTP: `POST /` with `Action=CreateTransitGatewayPolicyTable`
- CLI: `aws ec2 create-transit-gateway-policy-table`
- boto3: `create_transit_gateway_policy_table` (client `ec2`)
- IAM actions: `ec2:CreateTags`, `ec2:CreateTransitGatewayPolicyTable`

Request (`CreateTransitGatewayPolicyTableRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayId` | string | yes |  | The ID of the transit gateway used for the policy table. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags specification for the transit gateway policy table created during the request. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`CreateTransitGatewayPolicyTableResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGatewayPolicyTable` | [TransitGatewayPolicyTable](shapes-12.md#transitgatewaypolicytable) |  | Describes the created transit gateway policy table. |

### `CreateTransitGatewayPolicyTableEntry`

- Creates an entry in a transit gateway policy table to route matching traffic to a specified route table.
- HTTP: `POST /` with `Action=CreateTransitGatewayPolicyTableEntry`
- CLI: `aws ec2 create-transit-gateway-policy-table-entry`
- boto3: `create_transit_gateway_policy_table_entry` (client `ec2`)
- IAM actions: `ec2:CreateTransitGatewayPolicyTableEntry`

Request (`CreateTransitGatewayPolicyTableEntryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayPolicyTableId` | string | yes |  | The ID of the transit gateway policy table. |
| `PolicyRuleNumber` | string | yes |  | The rule number for the policy table entry. Lower rule numbers are evaluated first and take precedence. |
| `PolicyRule` | [TransitGatewayRequestPolicyRule](shapes-13.md#transitgatewayrequestpolicyrule) | no |  | The matching criteria for the policy table entry. |
| `TargetRouteTableId` | string | yes |  | The ID of the transit gateway route table to use for traffic matching this rule. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`CreateTransitGatewayPolicyTableEntryResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGatewayPolicyTableEntry` | [TransitGatewayPolicyTableEntry](shapes-12.md#transitgatewaypolicytableentry) |  | Describes a transit gateway policy table entry |

### `CreateTransitGatewayPrefixListReference`

- Creates a reference (route) to a prefix list in a specified transit gateway route table.
- HTTP: `POST /` with `Action=CreateTransitGatewayPrefixListReference`
- CLI: `aws ec2 create-transit-gateway-prefix-list-reference`
- boto3: `create_transit_gateway_prefix_list_reference` (client `ec2`)
- IAM actions: `ec2:CreateTransitGatewayPrefixListReference`

Request (`CreateTransitGatewayPrefixListReferenceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayRouteTableId` | string | yes |  | The ID of the transit gateway route table. |
| `PrefixListId` | string | yes |  | The ID of the prefix list that is used for destination matches. |
| `TransitGatewayAttachmentId` | string | no |  | The ID of the attachment to which traffic is routed. |
| `Blackhole` | boolean | no |  | Indicates whether to drop traffic that matches this route. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`CreateTransitGatewayPrefixListReferenceResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGatewayPrefixListReference` | [TransitGatewayPrefixListReference](shapes-12.md#transitgatewayprefixlistreference) |  | Information about the prefix list reference. |

### `CreateTransitGatewayRoute`

- Creates a static route for the specified transit gateway route table.
- HTTP: `POST /` with `Action=CreateTransitGatewayRoute`
- CLI: `aws ec2 create-transit-gateway-route`
- boto3: `create_transit_gateway_route` (client `ec2`)
- IAM actions: `ec2:CreateTransitGatewayRoute`

Request (`CreateTransitGatewayRouteRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DestinationCidrBlock` | string | yes |  | The CIDR range used for destination matches. Routing decisions are based on the most specific match. |
| `TransitGatewayRouteTableId` | string | yes |  | The ID of the transit gateway route table. |
| `TransitGatewayAttachmentId` | string | no |  | The ID of the attachment. |
| `Blackhole` | boolean | no |  | Indicates whether to drop traffic that matches this route. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`CreateTransitGatewayRouteResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Route` | [TransitGatewayRoute](shapes-13.md#transitgatewayroute) |  | Information about the route. |

### `CreateTransitGatewayRouteTable`

- Creates a route table for the specified transit gateway.
- HTTP: `POST /` with `Action=CreateTransitGatewayRouteTable`
- CLI: `aws ec2 create-transit-gateway-route-table`
- boto3: `create_transit_gateway_route_table` (client `ec2`)
- IAM actions: `ec2:CreateTags`, `ec2:CreateTransitGatewayRouteTable`

Request (`CreateTransitGatewayRouteTableRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayId` | string | yes |  | The ID of the transit gateway. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to apply to the transit gateway route table. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`CreateTransitGatewayRouteTableResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGatewayRouteTable` | [TransitGatewayRouteTable](shapes-13.md#transitgatewayroutetable) |  | Information about the transit gateway route table. |

### `CreateTransitGatewayRouteTableAnnouncement`

- Advertises a new transit gateway route table.
- HTTP: `POST /` with `Action=CreateTransitGatewayRouteTableAnnouncement`
- CLI: `aws ec2 create-transit-gateway-route-table-announcement`
- boto3: `create_transit_gateway_route_table_announcement` (client `ec2`)
- IAM actions: `ec2:CreateTags`, `ec2:CreateTransitGatewayRouteTableAnnouncement`

Request (`CreateTransitGatewayRouteTableAnnouncementRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayRouteTableId` | string | yes |  | The ID of the transit gateway route table. |
| `PeeringAttachmentId` | string | yes |  | The ID of the peering attachment. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags specifications applied to the transit gateway route table announcement. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`CreateTransitGatewayRouteTableAnnouncementResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGatewayRouteTableAnnouncement` | [TransitGatewayRouteTableAnnouncement](shapes-13.md#transitgatewayroutetableannouncement) |  | Provides details about the transit gateway route table announcement. |

### `CreateTransitGatewayVpcAttachment`

- Attaches the specified VPC to the specified transit gateway.<br>If you attach a VPC with a CIDR range that overlaps the CIDR range of a VPC that is already attached, the new VPC CIDR range is not propagated to the default propagation route table.<br>To send VPC traffic to an attached transit gateway, add a route to the VPC route table using CreateRoute.
- HTTP: `POST /` with `Action=CreateTransitGatewayVpcAttachment`
- CLI: `aws ec2 create-transit-gateway-vpc-attachment`
- boto3: `create_transit_gateway_vpc_attachment` (client `ec2`)
- IAM actions: `ec2:CreateTags`, `ec2:CreateTransitGatewayVpcAttachment`

Request (`CreateTransitGatewayVpcAttachmentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitGatewayId` | string | yes |  | The ID of the transit gateway. |
| `VpcId` | string | yes |  | The ID of the VPC. |
| `SubnetIds` | list<string> | yes |  | The IDs of one or more subnets. You can specify only one subnet per Availability Zone. You must specify at least one subnet, but we recommend that you specify two subnets for better availability. The transit gateway uses one IP address from each specified subnet. |
| `Options` | [CreateTransitGatewayVpcAttachmentRequestOptions](shapes-10.md#createtransitgatewayvpcattachmentrequestoptions) | no |  | The VPC attachment options. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to apply to the VPC attachment. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`CreateTransitGatewayVpcAttachmentResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransitGatewayVpcAttachment` | [TransitGatewayVpcAttachment](shapes-13.md#transitgatewayvpcattachment) |  | Information about the VPC attachment. |

### `CreateVerifiedAccessEndpoint`

- An Amazon Web Services Verified Access endpoint is where you define your application along with an optional endpoint-level access policy.
- HTTP: `POST /` with `Action=CreateVerifiedAccessEndpoint`
- CLI: `aws ec2 create-verified-access-endpoint`
- boto3: `create_verified_access_endpoint` (client `ec2`)
- IAM actions: `ec2:CreateTags`, `ec2:CreateVerifiedAccessEndpoint`

Request (`CreateVerifiedAccessEndpointRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VerifiedAccessGroupId` | string | yes |  | The ID of the Verified Access group to associate the endpoint with. |
| `EndpointType` | [VerifiedAccessEndpointType](shapes-13.md#verifiedaccessendpointtype) | yes |  | The type of Verified Access endpoint to create. |
| `AttachmentType` | [VerifiedAccessEndpointAttachmentType](shapes-13.md#verifiedaccessendpointattachmenttype) | yes |  | The type of attachment. |
| `DomainCertificateArn` | string | no |  | The ARN of the public TLS/SSL certificate in Amazon Web Services Certificate Manager to associate with the endpoint. The CN in the certificate must match the DNS name your end users will use to reach your application. |
| `ApplicationDomain` | string | no |  | The DNS name for users to reach your application. |
| `EndpointDomainPrefix` | string | no |  | A custom identifier that is prepended to the DNS name that is generated for the endpoint. |
| `SecurityGroupIds` | list<string> | no |  | The IDs of the security groups to associate with the Verified Access endpoint. Required if `AttachmentType` is set to `vpc`. |
| `LoadBalancerOptions` | [CreateVerifiedAccessEndpointLoadBalancerOptions](shapes-13.md#createverifiedaccessendpointloadbalanceroptions) | no |  | The load balancer details. This parameter is required if the endpoint type is `load-balancer`. |
| `NetworkInterfaceOptions` | [CreateVerifiedAccessEndpointEniOptions](shapes-13.md#createverifiedaccessendpointenioptions) | no |  | The network interface details. This parameter is required if the endpoint type is `network-interface`. |
| `Description` | string | no |  | A description for the Verified Access endpoint. |
| `PolicyDocument` | string | no |  | The Verified Access policy document. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to assign to the Verified Access endpoint. |
| `ClientToken` | string | no |  | A unique, case-sensitive token that you provide to ensure idempotency of your modification request. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `SseSpecification` | [VerifiedAccessSseSpecificationRequest](shapes-13.md#verifiedaccessssespecificationrequest) | no |  | The options for server side encryption. |
| `RdsOptions` | [CreateVerifiedAccessEndpointRdsOptions](shapes-13.md#createverifiedaccessendpointrdsoptions) | no |  | The RDS details. This parameter is required if the endpoint type is `rds`. |
| `CidrOptions` | [CreateVerifiedAccessEndpointCidrOptions](shapes-13.md#createverifiedaccessendpointcidroptions) | no |  | The CIDR options. This parameter is required if the endpoint type is `cidr`. |

Response (`CreateVerifiedAccessEndpointResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VerifiedAccessEndpoint` | [VerifiedAccessEndpoint](shapes-13.md#verifiedaccessendpoint) |  | Details about the Verified Access endpoint. |

### `CreateVerifiedAccessGroup`

- An Amazon Web Services Verified Access group is a collection of Amazon Web Services Verified Access endpoints who's associated applications have similar security requirements. Each instance within a Verified Access group shares an Verified Access policy. For example, you can group all Verified Access instances associated with "sales" applications together and use one common Verified Access policy.
- HTTP: `POST /` with `Action=CreateVerifiedAccessGroup`
- CLI: `aws ec2 create-verified-access-group`
- boto3: `create_verified_access_group` (client `ec2`)
- IAM actions: `ec2:CreateTags`, `ec2:CreateVerifiedAccessGroup`

Request (`CreateVerifiedAccessGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VerifiedAccessInstanceId` | string | yes |  | The ID of the Verified Access instance. |
| `Description` | string | no |  | A description for the Verified Access group. |
| `PolicyDocument` | string | no |  | The Verified Access policy document. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to assign to the Verified Access group. |
| `ClientToken` | string | no |  | A unique, case-sensitive token that you provide to ensure idempotency of your modification request. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `SseSpecification` | [VerifiedAccessSseSpecificationRequest](shapes-13.md#verifiedaccessssespecificationrequest) | no |  | The options for server side encryption. |

Response (`CreateVerifiedAccessGroupResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VerifiedAccessGroup` | [VerifiedAccessGroup](shapes-13.md#verifiedaccessgroup) |  | Details about the Verified Access group. |

### `CreateVerifiedAccessInstance`

- An Amazon Web Services Verified Access instance is a regional entity that evaluates application requests and grants access only when your security requirements are met.
- HTTP: `POST /` with `Action=CreateVerifiedAccessInstance`
- CLI: `aws ec2 create-verified-access-instance`
- boto3: `create_verified_access_instance` (client `ec2`)
- IAM actions: `ec2:CreateTags`, `ec2:CreateVerifiedAccessInstance`

Request (`CreateVerifiedAccessInstanceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no |  | A description for the Verified Access instance. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to assign to the Verified Access instance. |
| `ClientToken` | string | no |  | A unique, case-sensitive token that you provide to ensure idempotency of your modification request. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `FIPSEnabled` | boolean | no |  | Enable or disable support for Federal Information Processing Standards (FIPS) on the instance. |
| `CidrEndpointsCustomSubDomain` | string | no |  | The custom subdomain. |

Response (`CreateVerifiedAccessInstanceResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VerifiedAccessInstance` | [VerifiedAccessInstance](shapes-13.md#verifiedaccessinstance) |  | Details about the Verified Access instance. |

### `CreateVerifiedAccessTrustProvider`

- A trust provider is a third-party entity that creates, maintains, and manages identity information for users and devices. When an application request is made, the identity information sent by the trust provider is evaluated by Verified Access before allowing or denying the application request.
- HTTP: `POST /` with `Action=CreateVerifiedAccessTrustProvider`
- CLI: `aws ec2 create-verified-access-trust-provider`
- boto3: `create_verified_access_trust_provider` (client `ec2`)
- IAM actions: `ec2:CreateTags`, `ec2:CreateVerifiedAccessTrustProvider`

Request (`CreateVerifiedAccessTrustProviderRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrustProviderType` | [TrustProviderType](shapes-13.md#trustprovidertype) | yes |  | The type of trust provider. |
| `UserTrustProviderType` | [UserTrustProviderType](shapes-13.md#usertrustprovidertype) | no |  | The type of user-based trust provider. This parameter is required when the provider type is `user`. |
| `DeviceTrustProviderType` | [DeviceTrustProviderType](shapes-2.md#devicetrustprovidertype) | no |  | The type of device-based trust provider. This parameter is required when the provider type is `device`. |
| `OidcOptions` | [CreateVerifiedAccessTrustProviderOidcOptions](shapes-2.md#createverifiedaccesstrustprovideroidcoptions) | no |  | The options for a OpenID Connect-compatible user-identity trust provider. This parameter is required when the provider type is `user`. |
| `DeviceOptions` | [CreateVerifiedAccessTrustProviderDeviceOptions](shapes-2.md#createverifiedaccesstrustproviderdeviceoptions) | no |  | The options for a device-based trust provider. This parameter is required when the provider type is `device`. |
| `PolicyReferenceName` | string | yes |  | The identifier to be used when working with policy rules. |
| `Description` | string | no |  | A description for the Verified Access trust provider. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to assign to the Verified Access trust provider. |
| `ClientToken` | string | no |  | A unique, case-sensitive token that you provide to ensure idempotency of your modification request. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `SseSpecification` | [VerifiedAccessSseSpecificationRequest](shapes-13.md#verifiedaccessssespecificationrequest) | no |  | The options for server side encryption. |
| `NativeApplicationOidcOptions` | [CreateVerifiedAccessNativeApplicationOidcOptions](shapes-2.md#createverifiedaccessnativeapplicationoidcoptions) | no |  | The OpenID Connect (OIDC) options. |

Response (`CreateVerifiedAccessTrustProviderResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VerifiedAccessTrustProvider` | [VerifiedAccessTrustProvider](shapes-13.md#verifiedaccesstrustprovider) |  | Details about the Verified Access trust provider. |

### `CreateVirtualEdgeNetworkGateway`

- Creates a virtual edge network gateway in a secondary network.<br>The secondary network must have the network type `virtual-edge`. The virtual edge network gateway is in the same Availability Zone as the secondary network.
- HTTP: `POST /` with `Action=CreateVirtualEdgeNetworkGateway`
- CLI: `aws ec2 create-virtual-edge-network-gateway`
- boto3: `create_virtual_edge_network_gateway` (client `ec2`)
- IAM actions: `ec2:CreateTags`

Request (`CreateVirtualEdgeNetworkGatewayRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensure Idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `SecondaryNetworkId` | string | yes |  | The ID of the secondary network in which to create the virtual edge network gateway. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to assign to the virtual edge network gateway. |

Response (`CreateVirtualEdgeNetworkGatewayResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VirtualEdgeNetworkGateway` | [VirtualEdgeNetworkGateway](shapes-14.md#virtualedgenetworkgateway) |  | Information about the virtual edge network gateway. |
| `ClientToken` | string |  | Unique, case-sensitive identifier to ensure the idempotency of the request. Only returned if a client token was provided in the request. |

### `CreateVirtualEdgeNetworkGatewayAllowedAdvertisement`

- Creates an allowed advertisement for a virtual edge network gateway.<br>An allowed advertisement specifies a CIDR block that the virtual edge network gateway is allowed to advertise, and where the CIDR block can be advertised.<br>Specify one of the following combinations:<br>- `IpamPoolId` and exactly one of `Ipv4CidrBlock` or `Ipv6CidrBlock`, to allow a CIDR block from an IPAM pool.<br>- Exactly one of `Ipv4NetmaskLength` or `Ipv6NetmaskLength`, without `IpamPoolId` or a CIDR block, to have Amazon allocate a CIDR block of that size for you.
- HTTP: `POST /` with `Action=CreateVirtualEdgeNetworkGatewayAllowedAdvertisement`
- CLI: `aws ec2 create-virtual-edge-network-gateway-allowed-advertisement`
- boto3: `create_virtual_edge_network_gateway_allowed_advertisement` (client `ec2`)
- IAM actions: not listed in the Service Authorization Reference

Request (`CreateVirtualEdgeNetworkGatewayAllowedAdvertisementRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VirtualEdgeNetworkGatewayId` | string | yes |  | The ID of the virtual edge network gateway. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `IpamPoolId` | string | no |  | The ID of the IPAM pool that manages the CIDR block to advertise. If you specify `IpamPoolId`, you must also specify `Ipv4CidrBlock` or `Ipv6CidrBlock`. |
| `Ipv4CidrBlock` | string | no |  | The IPv4 CIDR block that the virtual edge network gateway is allowed to advertise. The CIDR block must be within a CIDR provisioned to the IPAM pool that you specify in `IpamPoolId`, and its prefix length must be /24 or shorter. The CIDR block must not overlap with an existing allowed advertisement from the same IPAM pool in the same Availability Zone. |
| `Ipv4NetmaskLength` | integer | no |  | The netmask length of the IPv4 CIDR block for Amazon to allocate. Valid values are from 28 to 30. You can't specify `Ipv4NetmaskLength` with `IpamPoolId` or a CIDR block. When you specify a netmask length, the only supported type is `internet`. |
| `Ipv6CidrBlock` | string | no |  | The IPv6 CIDR block that the virtual edge network gateway is allowed to advertise. The CIDR block must be within a CIDR provisioned to the IPAM pool that you specify in `IpamPoolId`, and its prefix length must be /48 or shorter. The CIDR block must not overlap with an existing allowed advertisement from the same IPAM pool in the same Availability Zone. |
| `Ipv6NetmaskLength` | integer | no |  | The netmask length of the IPv6 CIDR block for Amazon to allocate. Valid values are from 52 to 64. You can't specify `Ipv6NetmaskLength` with `IpamPoolId` or a CIDR block. When you specify a netmask length, the only supported type is `internet`. |
| `Types` | list<[VirtualEdgeNetworkGatewayAllowedAdvertisementType](shapes-14.md#virtualedgenetworkgatewayallowedadvertisementtype)> | no |  | The locations where the CIDR block can be advertised. `internet` also includes `aws-global-network`, so you can't specify both.<br>If you specify a netmask length instead of an IPAM pool and CIDR block, the only supported type is `internet`. The type defaults to `internet` if you omit this parameter. Otherwise, you must specify at least one type. |

Response (`CreateVirtualEdgeNetworkGatewayAllowedAdvertisementResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VirtualEdgeNetworkGatewayAllowedAdvertisement` | [VirtualEdgeNetworkGatewayAllowedAdvertisement](shapes-14.md#virtualedgenetworkgatewayallowedadvertisement) |  | Information about the allowed advertisement. |

Example from the model (`smithy.api#examples` of `CreateVirtualEdgeNetworkGatewayAllowedAdvertisement`, lines 30549-30572 of the model file, verbatim): To allow a CIDR block from an IPAM pool to be advertised

```json
          {
            "title": "To allow a CIDR block from an IPAM pool to be advertised",
            "documentation": "This example allows the virtual edge network gateway to advertise a CIDR block from an IPAM pool to the internet.",
            "input": {
              "VirtualEdgeNetworkGatewayId": "vengw-1234567890abcdef0",
              "IpamPoolId": "ipam-pool-1234567890abcdef0",
              "Ipv4CidrBlock": "203.0.113.0/24",
              "Types": [
                "internet"
              ]
            },
            "output": {
              "VirtualEdgeNetworkGatewayAllowedAdvertisement": {
                "VirtualEdgeNetworkGatewayId": "vengw-1234567890abcdef0",
                "IpamPoolId": "ipam-pool-1234567890abcdef0",
                "Ipv4CidrBlock": "203.0.113.0/24",
                "OwnerId": "111122223333",
                "State": "create-in-progress",
                "Types": [
                  "internet"
                ]
              }
            }
          }
```

### `CreateVirtualEdgeNetworkGatewayRouteTable`

- Creates a route table for a virtual edge network gateway.
- HTTP: `POST /` with `Action=CreateVirtualEdgeNetworkGatewayRouteTable`
- CLI: `aws ec2 create-virtual-edge-network-gateway-route-table`
- boto3: `create_virtual_edge_network_gateway_route_table` (client `ec2`)
- IAM actions: `ec2:CreateTags`

Request (`CreateVirtualEdgeNetworkGatewayRouteTableRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensure Idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |
| `VirtualEdgeNetworkGatewayId` | string | yes |  | The ID of the virtual edge network gateway in which to create the route table. |
| `AddressType` | [VirtualEdgeNetworkGatewayRouteTableAddressType](shapes-14.md#virtualedgenetworkgatewayroutetableaddresstype) | no |  | The address family of the route table. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to assign to the virtual edge network gateway route table. |

Response (`CreateVirtualEdgeNetworkGatewayRouteTableResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VirtualEdgeNetworkGatewayRouteTable` | [VirtualEdgeNetworkGatewayRouteTable](shapes-14.md#virtualedgenetworkgatewayroutetable) |  | Information about the virtual edge network gateway route table. |
| `ClientToken` | string |  | Unique, case-sensitive identifier to ensure the idempotency of the request. Only returned if a client token was provided in the request. |

### `CreateVirtualEdgeNetworkGatewayRouteTableAssociation`

- Associates a virtual edge network gateway route table with a secondary subnet.<br>The secondary subnet must be in the same secondary network as the route table. The address family of the route table must match the address family of the secondary subnet CIDR block.
- HTTP: `POST /` with `Action=CreateVirtualEdgeNetworkGatewayRouteTableAssociation`
- CLI: `aws ec2 create-virtual-edge-network-gateway-route-table-association`
- boto3: `create_virtual_edge_network_gateway_route_table_association` (client `ec2`)
- IAM actions: `ec2:CreateTags`

Request (`CreateVirtualEdgeNetworkGatewayRouteTableAssociationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BgpOptions` | [VirtualEdgeNetworkGatewayRouteTableAssociationBgpOptionsRequest](shapes-14.md#virtualedgenetworkgatewayroutetableassociationbgpoptionsrequest) | no |  | The BGP options for routes advertised by route server peers in the secondary subnet. |
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensure Idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |
| `VirtualEdgeNetworkGatewayRouteTableId` | string | yes |  | The ID of the virtual edge network gateway route table. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `SecondarySubnetId` | string | yes |  | The ID of the secondary subnet. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to assign to the virtual edge network gateway route table association. |

Response (`CreateVirtualEdgeNetworkGatewayRouteTableAssociationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VirtualEdgeNetworkGatewayRouteTableAssociation` | [VirtualEdgeNetworkGatewayRouteTableAssociation](shapes-14.md#virtualedgenetworkgatewayroutetableassociation) |  | Information about the virtual edge network gateway route table association. |
| `ClientToken` | string |  | Unique, case-sensitive identifier to ensure the idempotency of the request. Only returned if a client token was provided in the request. |

### `CreateVirtualEdgeNetworkGatewayRoutes`

- Creates one or more static routes in a virtual edge network gateway route table.<br>The request creates all of the specified routes or none of them. Each destination CIDR block must be unique in the request and must not already exist in the route table.
- HTTP: `POST /` with `Action=CreateVirtualEdgeNetworkGatewayRoutes`
- CLI: `aws ec2 create-virtual-edge-network-gateway-routes`
- boto3: `create_virtual_edge_network_gateway_routes` (client `ec2`)
- IAM actions: not listed in the Service Authorization Reference

Request (`CreateVirtualEdgeNetworkGatewayRoutesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VirtualEdgeNetworkGatewayRouteTableId` | string | yes |  | The ID of the virtual edge network gateway route table. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Routes` | list<[VirtualEdgeNetworkGatewayRouteRequest](shapes-14.md#virtualedgenetworkgatewayrouterequest)> | yes |  | The routes to create. |

Response (`CreateVirtualEdgeNetworkGatewayRoutesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VirtualEdgeNetworkGatewayRoutes` | list<[VirtualEdgeNetworkGatewayRoute](shapes-14.md#virtualedgenetworkgatewayroute)> |  | Information about the routes that were created. |

Example from the model (`smithy.api#examples` of `CreateVirtualEdgeNetworkGatewayRoutes`, lines 30996-31050 of the model file, verbatim): To create routes in a route table

```json
          {
            "title": "To create routes in a route table",
            "documentation": "This example creates two routes in a route table. The first sends a public prefix to a secondary interface and announces it to the internet. The second is a default route to the internet.",
            "input": {
              "VirtualEdgeNetworkGatewayRouteTableId": "vengw-rtb-1234567890abcdef0",
              "Routes": [
                {
                  "Ipv4DestinationCidrBlock": "203.0.113.0/24",
                  "TargetType": "subnet",
                  "Targets": [
                    {
                      "SecondaryInterfaceId": "si-1234567890abcdef0",
                      "Weight": 1
                    }
                  ],
                  "ReachabilityScopes": [
                    "internet"
                  ]
                },
                {
                  "Ipv4DestinationCidrBlock": "0.0.0.0/0",
                  "TargetType": "internet"
                }
              ]
            },
            "output": {
              "VirtualEdgeNetworkGatewayRoutes": [
                {
                  "VirtualEdgeNetworkGatewayRouteTableId": "vengw-rtb-1234567890abcdef0",
                  "Ipv4DestinationCidrBlock": "203.0.113.0/24",
                  "TargetType": "subnet",
                  "Targets": [
                    {
                      "SecondaryInterfaceId": "si-1234567890abcdef0",
                      "Weight": 1
                    }
                  ],
                  "ReachabilityScopes": [
                    "internet"
                  ],
                  "RoutePreference": 1,
                  "Mtu": 8500,
                  "OwnerId": "111122223333"
                },
                {
                  "VirtualEdgeNetworkGatewayRouteTableId": "vengw-rtb-1234567890abcdef0",
                  "Ipv4DestinationCidrBlock": "0.0.0.0/0",
                  "TargetType": "internet",
                  "RoutePreference": 1,
                  "Mtu": 1500,
                  "OwnerId": "111122223333"
                }
              ]
            }
          }
```

### `CreateVirtualEdgeNetworkRouteServerPeer`

- Creates a virtual edge network route server peer in a secondary subnet.<br>A route server peer authorizes Border Gateway Protocol (BGP) sessions between a route server endpoint and your instances that run a BGP daemon in the secondary subnet.<br>Each secondary subnet has two route server endpoints, `endpoint-1` and `endpoint-2`. Each route server peer connects to one endpoint, so for redundancy, create a route server peer for each endpoint with the same settings.
- HTTP: `POST /` with `Action=CreateVirtualEdgeNetworkRouteServerPeer`
- CLI: `aws ec2 create-virtual-edge-network-route-server-peer`
- boto3: `create_virtual_edge_network_route_server_peer` (client `ec2`)
- IAM actions: `ec2:CreateTags`

Request (`CreateVirtualEdgeNetworkRouteServerPeerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensure Idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |
| `AmazonSideAsn` | long | yes |  | The autonomous system number (ASN) for the Amazon side of the BGP session. The ASN must be a private ASN in the range 64512-65534 or 4200000000-4294967294. |
| `BgpOptions` | [VirtualEdgeNetworkRouteServerPeerBgpOptionsRequest](shapes-14.md#virtualedgenetworkrouteserverpeerbgpoptionsrequest) | yes |  | The BGP options for the route server peer. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |
| `Ipv4PeerAddressRange` | string | no |  | The IPv4 CIDR block of the instance IP addresses that are authorized to establish BGP sessions with the route server endpoint. Specify `Ipv4PeerAddressRange` for an IPv4 secondary subnet or `Ipv6PeerAddressRange` for an IPv6 secondary subnet, but not both. The range must be within the CIDR block of the secondary subnet and must not include the subnet's reserved IP addresses. It must not overlap the peer address range of another route server peer on the same route server endpoint. Route server peers on different endpoints can use the same range, which is the expected configuration for a redundant pair. |
| `Ipv6PeerAddressRange` | string | no |  | The IPv6 CIDR block of the instance IP addresses that are authorized to establish BGP sessions with the route server endpoint. Specify `Ipv4PeerAddressRange` for an IPv4 secondary subnet or `Ipv6PeerAddressRange` for an IPv6 secondary subnet, but not both. The range must be within the CIDR block of the secondary subnet and must not include the subnet's reserved IP addresses. It must not overlap the peer address range of another route server peer on the same route server endpoint. Route server peers on different endpoints can use the same range, which is the expected configuration for a redundant pair. |
| `SecondarySubnetId` | string | yes |  | The ID of the secondary subnet in which to create the route server peer. |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to assign to the route server peer. |
| `RouteServerEndpoint` | [VirtualEdgeNetworkRouteServerPeerEndpoint](shapes-14.md#virtualedgenetworkrouteserverpeerendpoint) | no |  | The route server endpoint in the secondary subnet to peer with. Each route server peer connects to one endpoint, and each endpoint is an independent BGP speaker.<br>For redundancy, create a route server peer for each endpoint, with the same peer address range, ASNs, and BGP options. If you create a peer for only one endpoint, BGP sessions to the other endpoint don't come up and you have no route server redundancy. |

Response (`CreateVirtualEdgeNetworkRouteServerPeerResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VirtualEdgeNetworkRouteServerPeer` | [VirtualEdgeNetworkRouteServerPeer](shapes-14.md#virtualedgenetworkrouteserverpeer) |  | Information about the route server peer. |
| `ClientToken` | string |  | Unique, case-sensitive identifier to ensure the idempotency of the request. Only returned if a client token was provided in the request. |

### `CreateVolume`

- Creates an EBS volume that can be attached to an instance in the same Availability Zone.<br>You can create a new empty volume or restore a volume from an EBS snapshot. Any Amazon Web Services Marketplace product codes from the snapshot are propagated to the volume.<br>You can create encrypted volumes. Encrypted volumes must be attached to instances that support Amazon EBS encryption. Volumes that are created from encrypted snapshots are also automatically encrypted. For more information, see [Amazon EBS encryption](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-encryption.html) in the Amazon EBS User Guide.<br>You can tag your volumes during creation. For more information, see [Tag your Amazon EC2 resources](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Using_Tags.html) in the Amazon EC2 User Guide.<br>For more information, see [Create an Amazon EBS volume](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-creating-volume.html) in the Amazon EBS User Guide.
- HTTP: `POST /` with `Action=CreateVolume`
- CLI: `aws ec2 create-volume`
- boto3: `create_volume` (client `ec2`)
- IAM actions: `ec2:CreateTags`, `ec2:CreateVolume`

Request (`CreateVolumeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityZone` | string | no |  | The ID of the Availability Zone in which to create the volume. For example, `us-east-1a`.<br>Either `AvailabilityZone` or `AvailabilityZoneId` must be specified, but not both. |
| `AvailabilityZoneId` | string | no |  | The ID of the Availability Zone in which to create the volume. For example, `use1-az1`.<br>Either `AvailabilityZone` or `AvailabilityZoneId` must be specified, but not both. |
| `Encrypted` | boolean | no |  | Indicates whether the volume should be encrypted. The effect of setting the encryption state to `true` depends on the volume origin (new or from a snapshot), starting encryption state, ownership, and whether encryption by default is enabled. For more information, see [Encryption by default](https://docs.aws.amazon.com/ebs/latest/userguide/work-with-ebs-encr.html#encryption-by-default) in the Amazon EBS User Guide.<br>Encrypted Amazon EBS volumes must be attached to instances that support Amazon EBS encryption. For more information, see [Supported instance types](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-encryption-requirements.html#ebs-encryption_supported_instances). |
| `Iops` | integer | no |  | The number of I/O operations per second (IOPS) to provision for the volume. Required for `io1` and `io2` volumes. Optional for `gp3` volumes. Omit for all other volume types.<br>Valid ranges:<br>- gp3: `3,000`(default)`- 80,000` IOPS<br>- io1: `100 - 64,000` IOPS<br>- io2: `100 - 256,000` IOPS<br>Note:<br>[Instances built on the Nitro System](https://docs.aws.amazon.com/ec2/latest/instancetypes/ec2-nitro-instances.html) can support up to 256,000 IOPS. Other instances can support up to 32,000 IOPS. |
| `KmsKeyId` | string | no |  | The identifier of the KMS key to use for Amazon EBS encryption. If this parameter is not specified, your KMS key for Amazon EBS is used. If `KmsKeyId` is specified, the encrypted state must be `true`.<br>You can specify the KMS key using any of the following:<br>- Key ID. For example, 1234abcd-12ab-34cd-56ef-1234567890ab.<br>- Key alias. For example, alias/ExampleAlias.<br>- Key ARN. For example, arn:aws:kms:us-east-1:012345678910:key/1234abcd-12ab-34cd-56ef-1234567890ab.<br>- Alias ARN. For example, arn:aws:kms:us-east-1:012345678910:alias/ExampleAlias.<br>Amazon Web Services authenticates the KMS key asynchronously. Therefore, if you specify an ID, alias, or ARN that is not valid, the action can appear to complete, but eventually fails. |
| `OutpostArn` | string | no |  | The Amazon Resource Name (ARN) of the Outpost on which to create the volume.<br>If you intend to use a volume with an instance running on an outpost, then you must create the volume on the same outpost as the instance. You can't use a volume created in an Amazon Web Services Region with an instance on an Amazon Web Services outpost, or the other way around. |
| `Size` | integer | no |  | The size of the volume, in GiBs. You must specify either a snapshot ID or a volume size. If you specify a snapshot, the default is the snapshot size, and you can specify a volume size that is equal to or larger than the snapshot size.<br>Valid sizes:<br>- gp2: `1 - 16,384` GiB<br>- gp3: `1 - 65,536` GiB<br>- io1: `4 - 16,384` GiB<br>- io2: `4 - 65,536` GiB<br>- st1 and sc1: `125 - 16,384` GiB<br>- standard: `1 - 1024` GiB |
| `SnapshotId` | string | no |  | The snapshot from which to create the volume. You must specify either a snapshot ID or a volume size. |
| `VolumeType` | [VolumeType](shapes-14.md#volumetype) | no |  | The volume type. This parameter can be one of the following values:<br>- General Purpose SSD: `gp2` \| `gp3`<br>- Provisioned IOPS SSD: `io1` \| `io2`<br>- Throughput Optimized HDD: `st1`<br>- Cold HDD: `sc1`<br>- Magnetic: `standard`<br>Important:<br>Throughput Optimized HDD (`st1`) and Cold HDD (`sc1`) volumes can't be used as boot volumes.<br>For more information, see [Amazon EBS volume types](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-volume-types.html) in the Amazon EBS User Guide.<br>Default: `gp2` |
| `TagSpecifications` | list<[TagSpecification](shapes-12.md#tagspecification)> | no |  | The tags to apply to the volume during creation. |
| `MultiAttachEnabled` | boolean | no |  | Indicates whether to enable Amazon EBS Multi-Attach. If you enable Multi-Attach, you can attach the volume to up to 16 [Instances built on the Nitro System](https://docs.aws.amazon.com/ec2/latest/instancetypes/ec2-nitro-instances.html) in the same Availability Zone. This parameter is supported with `io1` and `io2` volumes only. For more information, see [Amazon EBS Multi-Attach](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-volumes-multi.html) in the Amazon EBS User Guide. |
| `Throughput` | integer | no |  | The throughput to provision for the volume, in MiB/s. Supported for `gp3` volumes only. Omit for all other volume types.<br>Valid Range: `125 - 2000` MiB/s |
| `ClientToken` | string | no |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensure Idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html). |
| `VolumeInitializationRate` | integer | no |  | Specifies the Amazon EBS Provisioned Rate for Volume Initialization (volume initialization rate), in MiB/s, at which to download the snapshot blocks from Amazon S3 to the volume. This is also known as volume initialization. Specifying a volume initialization rate ensures that the volume is initialized at a predictable and consistent rate after creation.<br>This parameter is supported only for volumes created from snapshots. Omit this parameter if:<br>- You want to create the volume using fast snapshot restore. You must specify a snapshot that is enabled for fast snapshot restore. In this case, the volume is fully initialized at creation.<br>Note:<br>If you specify a snapshot that is enabled for fast snapshot restore and a volume initialization rate, the volume will be initialized at the specified rate instead of fast snapshot restore.<br>- You want to create a volume that is initialized at the default rate.<br>For more information, see [Initialize Amazon EBS volumes](https://docs.aws.amazon.com/ebs/latest/userguide/initalize-volume.html) in the Amazon EC2 User Guide.<br>Valid range: 100 - 300 MiB/s |
| `Operator` | [OperatorRequest](shapes-8.md#operatorrequest) | no |  | Reserved for internal use. |
| `DryRun` | boolean | no |  | Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`. |

Response (`Volume`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AvailabilityZoneId` | string |  | The ID of the Availability Zone for the volume. |
| `OutpostArn` | string |  | The Amazon Resource Name (ARN) of the Outpost. |
| `SourceVolumeId` | string |  | The ID of the source volume from which the volume copy was created. Only for volume copies. |
| `Iops` | integer |  | The number of I/O operations per second (IOPS). For `gp3`, `io1`, and `io2` volumes, this represents the number of IOPS that are provisioned for the volume. For `gp2` volumes, this represents the baseline performance of the volume and the rate at which the volume accumulates I/O credits for bursting. |
| `Tags` | list<[Tag](shapes-10.md#tag)> |  | Any tags assigned to the volume. |
| `VolumeType` | [VolumeType](shapes-14.md#volumetype) |  | The volume type. |
| `FastRestored` | boolean |  | Note:<br>This parameter is not returned by CreateVolume.<br>Indicates whether the volume was created using fast snapshot restore. |
| `MultiAttachEnabled` | boolean |  | Indicates whether Amazon EBS Multi-Attach is enabled. |
| `Throughput` | integer |  | The throughput that the volume supports, in MiB/s. |
| `SseType` | [SSEType](shapes-9.md#ssetype) |  | Note:<br>This parameter is not returned by CreateVolume.<br>Reserved for future use. |
| `Operator` | [OperatorResponse](shapes-8.md#operatorresponse) |  | The service provider that manages the volume. |
| `VolumeInitializationRate` | integer |  | The Amazon EBS Provisioned Rate for Volume Initialization (volume initialization rate) specified for the volume during creation, in MiB/s. If no volume initialization rate was specified, the value is `null`. |
| `VolumeArn` | string |  | The Amazon Resource Name (ARN) of the volume. |
| `OwnerId` | string |  | The ID of the Amazon Web Services account that owns the volume. |
| `VolumeId` | string |  | The ID of the volume. |
| `Size` | integer |  | The size of the volume, in GiBs. |
| `SnapshotId` | string |  | The snapshot from which the volume was created, if applicable. |
| `AvailabilityZone` | string |  | The Availability Zone for the volume. |
| `State` | [VolumeState](shapes-14.md#volumestate) |  | The volume state. |
| `CreateTime` | timestamp |  | The time stamp when volume creation was initiated. |
| `Attachments` | list<[VolumeAttachment](shapes-14.md#volumeattachment)> |  | Note:<br>This parameter is not returned by CreateVolume.<br>Information about the volume attachments. |
| `Encrypted` | boolean |  | Indicates whether the volume is encrypted. |
| `KmsKeyId` | string |  | The Amazon Resource Name (ARN) of the KMS key that was used to protect the volume encryption key for the volume. |

Example from the model (`smithy.api#examples` of `CreateVolume`, lines 31287-31308 of the model file, verbatim): To create a new Provisioned IOPS (SSD) volume from a snapshot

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

Example from the model (`smithy.api#examples` of `CreateVolume`, lines 31309-31328 of the model file, verbatim): To create a new volume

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

Example from the model (`smithy.api#examples` of `CreateVpc`, lines 31506-31521 of the model file, verbatim): To create a VPC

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

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ec2/service/2016-11-15/ec2-2016-11-15.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Mentions deprecation: input members of the operation `CreateTransitGatewayMeteringPolicyEntry`: the model description of `SourceTransitGatewayAttachmentType` says "The type of the source transit gateway attachment for traffic matching. Note that the tgw-peering resource type has been deprecated. To configure metering policies for Connect, use the transport attachment type."; the model description of `DestinationTransitGatewayAttachmentType` says "The type of the destination transit gateway attachment for traffic matching. Note that the tgw-peering resource type has been deprecated. To configure metering policies for Connect, use the transport attachment type." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ec2.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/ec2/2016-11-15/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- 5 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/ec2/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.
- Interim update: the sections `CreateTransitGatewayNetworkFunctionAttachment`, `CreateVirtualEdgeNetworkGateway`, `CreateVirtualEdgeNetworkGatewayRouteTable`, `CreateVirtualEdgeNetworkGatewayRouteTableAssociation`, `CreateVirtualEdgeNetworkRouteServerPeer` on this page are generated from api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, the Service Authorization Reference retrieved 2026-12-23, botocore 1.45.7 and AWS CLI 2.44.7; the rest of this page is as described by the Source lines above.

## Related

- [README](README.md)
