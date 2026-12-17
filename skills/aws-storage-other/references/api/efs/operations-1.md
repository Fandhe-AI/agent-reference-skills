---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/efs/service/2015-02-01/efs-2015-02-01.json
---

# Amazon Elastic File System operations (efs)

## Signature / Usage

Operations of `efs` (sdkId `EFS`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `CreateAccessPoint`

- Creates an EFS access point. An access point is an application-specific view into an EFS file system that applies an operating system user and group, and a file system path, to any file system request made through the access point. The operating system user and group override any identity information provided by the NFS client. The file system path is exposed as the access point's root directory. Applications using the access point can only access data in the application's own directory and any subdirectories. A file system can have a maximum of 10,000 access points unless you request an increase. To learn more, see [Mounting a file system using EFS access points](https://docs.aws.amazon.com/efs/latest/ug/efs-access-points.html).<br>Note:<br>If multiple requests to create access points on the same file system are sent in quick succession, and the file system is near the limit of access points, you may experience a throttling response for these requests. This is to ensure that the file system does not exceed the stated access point limit.<br>This operation requires permissions for the `elasticfilesystem:CreateAccessPoint` action.<br>Access points can be tagged on creation. If tags are specified in the creation action, IAM performs additional authorization on the `elasticfilesystem:TagResource` action to verify if users have permissions to create tags. Therefore, you must grant explicit permissions to use the `elasticfilesystem:TagResource` action. For more information, see [Granting permissions to tag resources during creation](https://docs.aws.amazon.com/efs/latest/ug/using-tags-efs.html#supported-iam-actions-tagging.html).
- HTTP: `POST /2015-02-01/access-points` (success 200)
- CLI: `aws efs create-access-point`
- boto3: `create_access_point` (client `efs`)
- IAM actions: `elasticfilesystem:CreateAccessPoint`, `elasticfilesystem:TagResource`

Request (`CreateAccessPointRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ClientToken` | string | body | yes | length 1..64; pattern `^.+$` | A string of up to 64 ASCII characters that Amazon EFS uses to ensure idempotent creation. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | body | no |  | Creates tags associated with the access point. Each tag is a key-value pair, each key must be unique. For more information, see [Tagging Amazon Web Services resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html) in the Amazon Web Services General Reference Guide. |
| `FileSystemId` | string | body | yes | length 0..128; pattern `^(arn:aws[-a-z]*:elasticfilesystem:[0-9a-z-:]+:file-system/fs-[0-9a-f]{8,40}\|fs-[0-9a-f]{8,40})$` | The ID of the EFS file system that the access point provides access to. |
| `PosixUser` | [PosixUser](shapes-1.md#posixuser) | body | no |  | The operating system user and group applied to all file system requests made using the access point. |
| `RootDirectory` | [RootDirectory](shapes-1.md#rootdirectory) | body | no |  | Specifies the directory on the EFS file system that the access point exposes as the root directory of your file system to NFS clients using the access point. The clients using the access point can only access the root directory and below. If the `RootDirectory` > `Path` specified does not exist, Amazon EFS creates it and applies the `CreationInfo` settings when a client connects to an access point. When specifying a `RootDirectory`, you must provide the `Path`, and the `CreationInfo`.<br>Amazon EFS creates a root directory only if you have provided the CreationInfo: OwnUid, OwnGID, and permissions for the directory. If you do not provide this information, Amazon EFS does not create the root directory. If the root directory does not exist, attempts to mount using the access point will fail. |

Response (`AccessPointDescription`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | body | length 1..64; pattern `^.+$` | The opaque string specified in the request to ensure idempotent creation. |
| `Name` | string | body |  | The name of the access point. This is the value of the `Name` tag. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | body |  | The tags associated with the access point, presented as an array of Tag objects. |
| `AccessPointId` | string | body | length 0..128; pattern `^(arn:aws[-a-z]*:elasticfilesystem:[0-9a-z-:]+:access-point/fsap-[0-9a-f]{8,40}\|fsap-[0-9a-f]{8,40})$` | The ID of the access point, assigned by Amazon EFS. |
| `AccessPointArn` | string | body | length 0..128; pattern `^arn:aws[-a-z]*:elasticfilesystem:[0-9a-z-:]+:access-point/fsap-[0-9a-f]{8,40}$` | The unique Amazon Resource Name (ARN) associated with the access point. |
| `FileSystemId` | string | body | length 0..128; pattern `^(arn:aws[-a-z]*:elasticfilesystem:[0-9a-z-:]+:file-system/fs-[0-9a-f]{8,40}\|fs-[0-9a-f]{8,40})$` | The ID of the EFS file system that the access point applies to. |
| `PosixUser` | [PosixUser](shapes-1.md#posixuser) | body |  | The full POSIX identity, including the user ID, group ID, and secondary group IDs on the access point that is used for all file operations by NFS clients using the access point. |
| `RootDirectory` | [RootDirectory](shapes-1.md#rootdirectory) | body |  | The directory on the EFS file system that the access point exposes as the root directory to NFS clients using the access point. |
| `OwnerId` | string | body | length 0..14; pattern `^(\d{12})\|(\d{4}-\d{4}-\d{4})$` | Identifies the Amazon Web Services account that owns the access point resource. |
| `LifeCycleState` | [LifeCycleState](shapes-1.md#lifecyclestate) | body |  | Identifies the lifecycle phase of the access point. |

Errors: [`AccessPointAlreadyExists`](shapes-1.md#accesspointalreadyexists), [`AccessPointLimitExceeded`](shapes-1.md#accesspointlimitexceeded), [`BadRequest`](shapes-1.md#badrequest), [`FileSystemNotFound`](shapes-1.md#filesystemnotfound), [`IncorrectFileSystemLifeCycleState`](shapes-1.md#incorrectfilesystemlifecyclestate), [`InternalServerError`](shapes-1.md#internalservererror), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `CreateFileSystem`

- Creates a new, empty file system. The operation requires a creation token in the request that Amazon EFS uses to ensure idempotent creation (calling the operation with same creation token has no effect). If a file system does not currently exist that is owned by the caller's Amazon Web Services account with the specified creation token, this operation does the following:<br>- Creates a new, empty file system. The file system will have an Amazon EFS assigned ID, and an initial lifecycle state `creating`.<br>- Returns with the description of the created file system.<br>Otherwise, this operation returns a `FileSystemAlreadyExists` error with the ID of the existing file system.<br>Note:<br>For basic use cases, you can use a randomly generated UUID for the creation token.<br>The idempotent operation allows you to retry a `CreateFileSystem` call without risk of creating an extra file system. This can happen when an initial call fails in a way that leaves it uncertain whether or not a file system was actually created. An example might be that a transport level timeout occurred or your connection was reset. As long as you use the same creation token, if the initial call had succeeded in creating a file system, the client can learn of its existence from the `FileSystemAlreadyExists` error.<br>For more information, see [Creating a file system](https://docs.aws.amazon.com/efs/latest/ug/creating-using-create-fs.html#creating-using-create-fs-part1) in the Amazon EFS User Guide.<br>Note:<br>The `CreateFileSystem` call returns while the file system's lifecycle state is still `creating`. You can check the file system creation status by calling the DescribeFileSystems operation, which among other things returns the file system state.<br>This operation accepts an optional `PerformanceMode` parameter that you choose for your file system. We recommend `generalPurpose` `PerformanceMode` for all file systems. The `maxIO` mode is a previous generation performance type that is designed for highly parallelized workloads that can tolerate higher latencies than the `generalPurpose` mode. `MaxIO` mode is not supported for One Zone file systems or file systems that use Elastic throughput.<br>The `PerformanceMode` can't be changed after the file system has been created. For more information, see [Amazon EFS performance modes](https://docs.aws.amazon.com/efs/latest/ug/performance.html#performancemodes.html).<br>You can set the throughput mode for the file system using the `ThroughputMode` parameter.<br>After the file system is fully created, Amazon EFS sets its lifecycle state to `available`, at which point you can create one or more mount targets for the file system in your VPC. For more information, see CreateMountTarget. You mount your Amazon EFS file system on an EC2 instances in your VPC by using the mount target. For more information, see [Amazon EFS: How it Works](https://docs.aws.amazon.com/efs/latest/ug/how-it-works.html).<br>This operation requires permissions for the `elasticfilesystem:CreateFileSystem` action.<br>File systems can be tagged on creation. If tags are specified in the creation action, IAM performs additional authorization on the `elasticfilesystem:TagResource` action to verify if users have permissions to create tags. Therefore, you must grant explicit permissions to use the `elasticfilesystem:TagResource` action. For more information, see [Granting permissions to tag resources during creation](https://docs.aws.amazon.com/efs/latest/ug/using-tags-efs.html#supported-iam-actions-tagging.html).
- HTTP: `POST /2015-02-01/file-systems` (success 201)
- CLI: `aws efs create-file-system`
- boto3: `create_file_system` (client `efs`)
- IAM actions: `elasticfilesystem:CreateFileSystem`, `elasticfilesystem:TagResource`

Request (`CreateFileSystemRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CreationToken` | string | body | yes | length 1..64; pattern `^.+$` | A string of up to 64 ASCII characters. Amazon EFS uses this to ensure idempotent creation. |
| `PerformanceMode` | [PerformanceMode](shapes-1.md#performancemode) | body | no |  | The performance mode of the file system. We recommend `generalPurpose` performance mode for all file systems. File systems using the `maxIO` performance mode can scale to higher levels of aggregate throughput and operations per second with a tradeoff of slightly higher latencies for most file operations. The performance mode can't be changed after the file system has been created. The `maxIO` mode is not supported on One Zone file systems.<br>Important:<br>Due to the higher per-operation latencies with Max I/O, we recommend using General Purpose performance mode for all file systems.<br>Default is `generalPurpose`. |
| `Encrypted` | boolean | body | no |  | Specifies whether the file system is encrypted. As of September 4, 2026, Amazon EFS encrypts all new file systems. The file system is encrypted even if you set this value to `false`. When creating a file system, you can specify an existing Key Management Service key (KMS key). If you don't specify a KMS key, then the default KMS key for Amazon EFS, `/aws/elasticfilesystem`, protects the file system. |
| `KmsKeyId` | string | body | no | length 0..2048; pattern `^([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\|mrk-[0-9a-f]{32}\|alias/[a-zA-Z0-9/_-]+\|(arn:aws[-a-z]*:kms:[a-z0-9-]+:\d{12}:((key/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})\|(key/mrk-[0-9a-f]{32})\|(alias/[a-zA-Z0-9/_-]+))))$` | The ID of the KMS key that you want to use to protect the encrypted file system. This parameter is required only if you want to use a non-default KMS key. If this parameter is not specified, the default KMS key for Amazon EFS is used. You can specify a KMS key ID using the following formats:<br>- Key ID - A unique identifier of the key, for example `1234abcd-12ab-34cd-56ef-1234567890ab`.<br>- ARN - An Amazon Resource Name (ARN) for the key, for example `arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`.<br>- Key alias - A previously created display name for a key, for example `alias/projectKey1`.<br>- Key alias ARN - An ARN for a key alias, for example `arn:aws:kms:us-west-2:444455556666:alias/projectKey1`.<br>Important:<br>EFS accepts only symmetric KMS keys. You cannot use asymmetric KMS keys with Amazon EFS file systems. |
| `ThroughputMode` | [ThroughputMode](shapes-1.md#throughputmode) | body | no |  | Specifies the throughput mode for the file system. The mode can be `bursting`, `provisioned`, or `elastic`. If you set `ThroughputMode` to `provisioned`, you must also set a value for `ProvisionedThroughputInMibps`. After you create the file system, you can decrease your file system's Provisioned throughput or change between the throughput modes, with certain time restrictions. For more information, see [Specifying throughput with provisioned mode](https://docs.aws.amazon.com/efs/latest/ug/performance.html#provisioned-throughput) in the Amazon EFS User Guide.<br>Default is `bursting`. |
| `ProvisionedThroughputInMibps` | double | body | no | range 1.0.. | The throughput, measured in mebibytes per second (MiBps), that you want to provision for a file system that you're creating. Required if `ThroughputMode` is set to `provisioned`. Valid values are 1-3414 MiBps, with the upper limit depending on Region. To increase this limit, contact Amazon Web Services Support. For more information, see [Amazon EFS quotas that you can increase](https://docs.aws.amazon.com/efs/latest/ug/limits.html#soft-limits) in the Amazon EFS User Guide. |
| `AvailabilityZoneName` | string | body | no | length 1..64; pattern `^.+$` | For One Zone file systems, specify the Amazon Web Services Availability Zone in which to create the file system. Use the format `us-east-1a` to specify the Availability Zone. For more information about One Zone file systems, see [EFS file system types](https://docs.aws.amazon.com/efs/latest/ug/availability-durability.html#file-system-type) in the Amazon EFS User Guide.<br>Note:<br>One Zone file systems are not available in all Availability Zones in Amazon Web Services Regions where Amazon EFS is available. |
| `Backup` | boolean | body | no |  | Specifies whether automatic backups are enabled on the file system that you are creating. Set the value to `true` to enable automatic backups. If you are creating a One Zone file system, automatic backups are enabled by default. For more information, see [Automatic backups](https://docs.aws.amazon.com/efs/latest/ug/awsbackup.html#automatic-backups) in the Amazon EFS User Guide.<br>Default is `false`. However, if you specify an `AvailabilityZoneName`, the default is `true`.<br>Note:<br>Backup is not available in all Amazon Web Services Regions where Amazon EFS is available. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | body | no |  | Use to create one or more tags associated with the file system. Each tag is a user-defined key-value pair. Name your file system on creation by including a `"Key":"Name","Value":"{value}"` key-value pair. Each key must be unique. For more information, see [Tagging Amazon Web Services resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html) in the Amazon Web Services General Reference Guide. |

Response (`FileSystemDescription`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `OwnerId` | string | body | length 0..14; pattern `^(\d{12})\|(\d{4}-\d{4}-\d{4})$` | The Amazon Web Services account that created the file system. |
| `CreationToken` | string | body | length 1..64; pattern `^.+$` | The opaque string specified in the request. |
| `FileSystemId` | string | body | length 0..128; pattern `^(arn:aws[-a-z]*:elasticfilesystem:[0-9a-z-:]+:file-system/fs-[0-9a-f]{8,40}\|fs-[0-9a-f]{8,40})$` | The ID of the file system, assigned by Amazon EFS. |
| `FileSystemArn` | string | body |  | The Amazon Resource Name (ARN) for the EFS file system, in the format `arn:aws:elasticfilesystem:region:account-id:file-system/file-system-id`. Example with sample data: `arn:aws:elasticfilesystem:us-west-2:1111333322228888:file-system/fs-01234567` |
| `CreationTime` | timestamp | body |  | The time that the file system was created, in seconds (since 1970-01-01T00:00:00Z). |
| `LifeCycleState` | [LifeCycleState](shapes-1.md#lifecyclestate) | body |  | The lifecycle phase of the file system. |
| `Name` | string | body | length 0..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | You can add tags to a file system, including a `Name` tag. For more information, see CreateFileSystem. If the file system has a `Name` tag, Amazon EFS returns the value in this field. |
| `NumberOfMountTargets` | integer | body | range 0..; model default `0` | The current number of mount targets that the file system has. For more information, see CreateMountTarget. |
| `SizeInBytes` | [FileSystemSize](shapes-1.md#filesystemsize) | body |  | The latest known metered size (in bytes) of data stored in the file system, in its `Value` field, and the time at which that size was determined in its `Timestamp` field. The `Timestamp` value is the integer number of seconds since 1970-01-01T00:00:00Z. The `SizeInBytes` value doesn't represent the size of a consistent snapshot of the file system, but it is eventually consistent when there are no writes to the file system. That is, `SizeInBytes` represents actual size only if the file system is not modified for a period longer than a couple of hours. Otherwise, the value is not the exact size that the file system was at any point in time. |
| `PerformanceMode` | [PerformanceMode](shapes-1.md#performancemode) | body |  | The performance mode of the file system. |
| `Encrypted` | boolean | body |  | Specifies whether the file system is encrypted. As of September 4, 2026, Amazon EFS encrypts all new file systems. |
| `KmsKeyId` | string | body | length 0..2048; pattern `^([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\|mrk-[0-9a-f]{32}\|alias/[a-zA-Z0-9/_-]+\|(arn:aws[-a-z]*:kms:[a-z0-9-]+:\d{12}:((key/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})\|(key/mrk-[0-9a-f]{32})\|(alias/[a-zA-Z0-9/_-]+))))$` | The ID of an KMS key used to protect the encrypted file system. |
| `ThroughputMode` | [ThroughputMode](shapes-1.md#throughputmode) | body |  | Displays the file system's throughput mode. For more information, see [Throughput modes](https://docs.aws.amazon.com/efs/latest/ug/performance.html#throughput-modes) in the Amazon EFS User Guide. |
| `ProvisionedThroughputInMibps` | double | body | range 1.0.. | The amount of provisioned throughput, measured in MiBps, for the file system. Valid for file systems using `ThroughputMode` set to `provisioned`. |
| `AvailabilityZoneName` | string | body | length 1..64; pattern `^.+$` | Describes the Amazon Web Services Availability Zone in which the file system is located, and is valid only for One Zone file systems. For more information, see [Using EFS storage classes](https://docs.aws.amazon.com/efs/latest/ug/storage-classes.html) in the Amazon EFS User Guide. |
| `AvailabilityZoneId` | string | body |  | The unique and consistent identifier of the Availability Zone in which the file system is located, and is valid only for One Zone file systems. For example, `use1-az1` is an Availability Zone ID for the us-east-1 Amazon Web Services Region, and it has the same location in every Amazon Web Services account. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | body |  | The tags associated with the file system, presented as an array of `Tag` objects. |
| `FileSystemProtection` | [FileSystemProtectionDescription](shapes-1.md#filesystemprotectiondescription) | body |  | Describes the protection on the file system. |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`FileSystemAlreadyExists`](shapes-1.md#filesystemalreadyexists), [`FileSystemLimitExceeded`](shapes-1.md#filesystemlimitexceeded), [`InsufficientThroughputCapacity`](shapes-1.md#insufficientthroughputcapacity), [`InternalServerError`](shapes-1.md#internalservererror), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ThroughputLimitExceeded`](shapes-1.md#throughputlimitexceeded), [`UnsupportedAvailabilityZone`](shapes-1.md#unsupportedavailabilityzone)

### `CreateMountSession`

- Creates a mount session for an Amazon EFS file system and returns a set of endpoints that you can use to mount the file system. Each endpoint includes an IP address, a port, and a mount token that a client presents when it connects to the endpoint.<br>To create a mount session, the file system's lifecycle state must be `available`. For more information, see DescribeFileSystems.<br>This operation requires permissions for the `elasticfilesystem:CreateMountSession` action.
- HTTP: `POST /2015-02-01/file-systems/{FileSystemId}/mount-sessions` (success 200)
- CLI: `aws efs create-mount-session`
- boto3: `create_mount_session` (client `efs`)
- IAM actions: not listed in the Service Authorization Reference

Request (`CreateMountSessionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FileSystemId` | string | uri | yes | length 0..128; pattern `^(arn:aws[-a-z]*:elasticfilesystem:[0-9a-z-:]+:file-system/fs-[0-9a-f]{8,40}\|fs-[0-9a-f]{8,40})$` | The ID of the file system for which to create the mount session. |
| `PreferredAvailabilityZoneId` | string | body | no |  | The ID of the Availability Zone (for example, `use1-az1`) in which you prefer the returned endpoints to be located. The Availability Zone must be in the same Amazon Web Services Region as the file system. This preference is best effort: if Amazon EFS can't provide an endpoint in the preferred Availability Zone, it returns endpoints in another Availability Zone instead of failing the request. If you don't specify a value, Amazon EFS returns endpoints without an Availability Zone preference. |
| `NetworkOrigin` | [NetworkOrigin](shapes-1.md#networkorigin) | body | no |  | Indicates whether the client connects to the file system from within the Amazon Web Services Cloud (`AWS_NETWORK`). External network (`EXTERNAL_NETWORK`) connections are not supported. |

Response (`CreateMountSessionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `FileSystemId` | string | body | length 0..128; pattern `^(arn:aws[-a-z]*:elasticfilesystem:[0-9a-z-:]+:file-system/fs-[0-9a-f]{8,40}\|fs-[0-9a-f]{8,40})$` | The ID of the file system that the mount session applies to. |
| `PreferredAvailabilityZoneId` | string | body |  | The ID of the preferred Availability Zone that was specified in the request, if any. The Availability Zone of an individual endpoint can differ from this value. |
| `Endpoints` | list<[MountSessionEndpoint](shapes-1.md#mountsessionendpoint)> | body |  | The endpoints that you can use to mount the file system. Each endpoint includes an IP address, a port, and a mount token. |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`FileSystemNotFound`](shapes-1.md#filesystemnotfound), [`IncorrectFileSystemLifeCycleState`](shapes-1.md#incorrectfilesystemlifecyclestate), [`InternalServerError`](shapes-1.md#internalservererror), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `CreateMountTarget`

- Creates a mount target for a file system. You can then mount the file system on EC2 instances by using the mount target. For more information about mount targets, see [Managing mount targets](https://docs.aws.amazon.com/efs/latest/ug/accessing-fs.html).<br>To create a mount target for an EFS file system, the file system's lifecycle state must be `available`. For more information, see DescribeFileSystems.<br>After creating the mount target, Amazon EFS returns a response that includes a `MountTargetId` and an IP address (`IpAddress` or `Ipv6Address`). You use this IP address when mounting the file system in an EC2 instance. You can also use the mount target's DNS name when mounting the file system. The EC2 instance on which you mount the file system by using the mount target can resolve the mount target's DNS name to its IP address. For more information, see [How Amazon EFS works](https://docs.aws.amazon.com/efs/latest/ug/how-it-works.html).<br>Note that you can create mount targets for a file system in only one VPC, and there can be only one mount target per Availability Zone. For more information, see [Creating mount targets](https://docs.aws.amazon.com/efs/latest/ug/manage-fs-access-create-delete-mount-targets.html).<br>If the request satisfies the requirements, Amazon EFS does the following:<br>- Creates a new mount target in the specified subnet.<br>- Creates a new network interface in the subnet with the folowing:<br>- The description `Mount target fsmt-id for file system fs-id` where `fsmt-id` is the mount target ID, and `fs-id` is the `FileSystemId`.<br>- The `requesterManaged` property of the network interface set to `true`, and the `requesterId` value set to `EFS`.<br>Each mount target has one corresponding requester-managed EC2 network interface. After the network interface is created, Amazon EFS sets the `NetworkInterfaceId` field in the mount target's description to the network interface ID, and the IP address to its address. If network interface creation fails, the entire `CreateMountTarget` operation fails.<br>Note:<br>The `CreateMountTarget` call returns only after creating the network interface, but while the mount target state is still `creating`, you can check the mount target creation status by calling the DescribeMountTargets operation, which among other things returns the mount target state.<br>This operation requires permissions for the following action on the file system:<br>- `elasticfilesystem:CreateMountTarget`<br>Unless you use the [Amazon EFS service-linked role](https://docs.aws.amazon.com/efs/latest/ug/using-service-linked-roles.html), which performs these actions on your behalf by default, this operation also requires permissions for the following Amazon EC2 actions:<br>- `ec2:DescribeSubnets`<br>- `ec2:DescribeNetworkInterfaces`<br>- `ec2:CreateNetworkInterface`
- HTTP: `POST /2015-02-01/mount-targets` (success 200)
- CLI: `aws efs create-mount-target`
- boto3: `create_mount_target` (client `efs`)
- IAM actions: `elasticfilesystem:CreateMountTarget`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `ec2:DescribeSubnets`, `ec2:DescribeNetworkInterfaces`, `ec2:CreateNetworkInterface`

Request (`CreateMountTargetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FileSystemId` | string | body | yes | length 0..128; pattern `^(arn:aws[-a-z]*:elasticfilesystem:[0-9a-z-:]+:file-system/fs-[0-9a-f]{8,40}\|fs-[0-9a-f]{8,40})$` | The ID of the file system for which to create the mount target. |
| `SubnetId` | string | body | yes | length 15..47; pattern `^subnet-[0-9a-f]{8,40}$` | The ID of the subnet to add the mount target in. For One Zone file systems, use the subnet that is associated with the file system's Availability Zone. The subnet type must be the same type as the `IpAddressType`. |
| `IpAddress` | string | body | no | length 7..15; pattern `^[0-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3}$` | If the `IpAddressType` for the mount target is IPv4 ( `IPV4_ONLY` or `DUAL_STACK`), then specify the IPv4 address to use. If you do not specify an `IpAddress`, then Amazon EFS selects an unused IP address from the subnet specified for `SubnetId`. |
| `Ipv6Address` | string | body | no | length 3..39 | If the `IPAddressType` for the mount target is IPv6 (`IPV6_ONLY` or `DUAL_STACK`), then specify the IPv6 address to use. If you do not specify an `Ipv6Address`, then Amazon EFS selects an unused IP address from the subnet specified for `SubnetId`. |
| `IpAddressType` | [IpAddressType](shapes-1.md#ipaddresstype) | body | no |  | The IP address type for the mount target. The possible values are `IPV4_ONLY` (only IPv4 addresses), `IPV6_ONLY` (only IPv6 addresses), and `DUAL_STACK` (dual-stack, both IPv4 and IPv6 addresses). If you don’t specify an `IpAddressType`, then `IPV4_ONLY` is used.<br>Note:<br>The `IPAddressType` must match the IP type of the subnet. Additionally, the `IPAddressType` parameter overrides the value set as the default IP address for the subnet in the VPC. For example, if the `IPAddressType` is `IPV4_ONLY` and `AssignIpv6AddressOnCreation` is `true`, then IPv4 is used for the mount target. For more information, see [Modify the IP addressing attributes of your subnet](https://docs.aws.amazon.com/vpc/latest/userguide/subnet-public-ip.html). |
| `SecurityGroups` | list<string> | body | no | length 0..100 | VPC security group IDs, of the form `sg-xxxxxxxx`. These must be for the same VPC as the subnet specified. The maximum number of security groups depends on account quota. For more information, see [Amazon VPC Quotas](https://docs.aws.amazon.com/vpc/latest/userguide/amazon-vpc-limits.html) in the Amazon VPC User Guide (see the Security Groups table). If you don't specify a security group, then Amazon EFS uses the default security group for the subnet's VPC. |

Response (`MountTargetDescription`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `OwnerId` | string | body | length 0..14; pattern `^(\d{12})\|(\d{4}-\d{4}-\d{4})$` | Amazon Web Services account ID that owns the resource. |
| `MountTargetId` | string | body | length 13..45; pattern `^fsmt-[0-9a-f]{8,40}$` | System-assigned mount target ID. |
| `FileSystemId` | string | body | length 0..128; pattern `^(arn:aws[-a-z]*:elasticfilesystem:[0-9a-z-:]+:file-system/fs-[0-9a-f]{8,40}\|fs-[0-9a-f]{8,40})$` | The ID of the file system for which the mount target is intended. |
| `SubnetId` | string | body | length 15..47; pattern `^subnet-[0-9a-f]{8,40}$` | The ID of the mount target's subnet. |
| `LifeCycleState` | [LifeCycleState](shapes-1.md#lifecyclestate) | body |  | Lifecycle state of the mount target. |
| `IpAddress` | string | body | length 7..15; pattern `^[0-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3}$` | The IPv4 address for the mount target. |
| `Ipv6Address` | string | body | length 3..39 | The IPv6 address for the mount target. |
| `NetworkInterfaceId` | string | body |  | The ID of the network interface that Amazon EFS created when it created the mount target. |
| `AvailabilityZoneId` | string | body |  | The unique and consistent identifier of the Availability Zone that the mount target resides in. For example, `use1-az1` is an AZ ID for the us-east-1 Region and it has the same location in every Amazon Web Services account. |
| `AvailabilityZoneName` | string | body | length 1..64; pattern `^.+$` | The name of the Availability Zone in which the mount target is located. Availability Zones are independently mapped to names for each Amazon Web Services account. For example, the Availability Zone `us-east-1a` for your Amazon Web Services account might not be the same location as `us-east-1a` for another Amazon Web Services account. |
| `VpcId` | string | body |  | The virtual private cloud (VPC) ID that the mount target is configured in. |
| `StatusMessage` | string | body |  | Message that provides details about the current lifecycle state of the mount target, such as the reason a mount target is in the `error` state. This field is returned only when a message is available. |

Errors: [`AvailabilityZonesMismatch`](shapes-1.md#availabilityzonesmismatch), [`BadRequest`](shapes-1.md#badrequest), [`FileSystemNotFound`](shapes-1.md#filesystemnotfound), [`IncorrectFileSystemLifeCycleState`](shapes-1.md#incorrectfilesystemlifecyclestate), [`InternalServerError`](shapes-1.md#internalservererror), [`IpAddressInUse`](shapes-1.md#ipaddressinuse), [`MountTargetConflict`](shapes-1.md#mounttargetconflict), [`NetworkInterfaceLimitExceeded`](shapes-1.md#networkinterfacelimitexceeded), [`NoFreeAddressesInSubnet`](shapes-1.md#nofreeaddressesinsubnet), [`SecurityGroupLimitExceeded`](shapes-1.md#securitygrouplimitexceeded), [`SecurityGroupNotFound`](shapes-1.md#securitygroupnotfound), [`SubnetNotFound`](shapes-1.md#subnetnotfound), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnsupportedAvailabilityZone`](shapes-1.md#unsupportedavailabilityzone)

Example from the model (`smithy.api#examples` of `CreateMountTarget`, lines 641-657 of the model file, verbatim): To create a new mount target

```json
          {
            "title": "To create a new mount target",
            "documentation": "This operation creates a new mount target for an EFS file system.",
            "input": {
              "FileSystemId": "fs-01234567",
              "SubnetId": "subnet-1234abcd"
            },
            "output": {
              "OwnerId": "012345678912",
              "MountTargetId": "fsmt-12340abc",
              "FileSystemId": "fs-01234567",
              "SubnetId": "subnet-1234abcd",
              "LifeCycleState": "creating",
              "IpAddress": "192.0.0.2",
              "NetworkInterfaceId": "eni-cedf6789"
            }
          }
```

### `CreateReplicationConfiguration`

- Creates a replication conﬁguration to either a new or existing EFS file system. For more information, see [Amazon EFS replication](https://docs.aws.amazon.com/efs/latest/ug/efs-replication.html) in the Amazon EFS User Guide. The replication configuration specifies the following:<br>- Source file system – The EFS file system that you want to replicate.<br>- Destination file system – The destination file system to which the source file system is replicated. There can only be one destination file system in a replication configuration.<br>Note:<br>A file system can be part of only one replication configuration.<br>The destination parameters for the replication configuration depend on whether you are replicating to a new file system or to an existing file system, and if you are replicating across Amazon Web Services accounts. See DestinationToCreate for more information.<br>This operation requires permissions for the `elasticfilesystem:CreateReplicationConfiguration` action. Additionally, other permissions are required depending on how you are replicating file systems. For more information, see [Required permissions for replication](https://docs.aws.amazon.com/efs/latest/ug/efs-replication.html#efs-replication-permissions) in the Amazon EFS User Guide.
- HTTP: `POST /2015-02-01/file-systems/{SourceFileSystemId}/replication-configuration` (success 200)
- CLI: `aws efs create-replication-configuration`
- boto3: `create_replication_configuration` (client `efs`)
- IAM actions: `elasticfilesystem:CreateReplicationConfiguration`, `iam:PassRole`

Request (`CreateReplicationConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SourceFileSystemId` | string | uri | yes | length 0..128; pattern `^(arn:aws[-a-z]*:elasticfilesystem:[0-9a-z-:]+:file-system/fs-[0-9a-f]{8,40}\|fs-[0-9a-f]{8,40})$` | Specifies the Amazon EFS file system that you want to replicate. This file system cannot already be a source or destination file system in another replication configuration. |
| `Destinations` | list<[DestinationToCreate](shapes-1.md#destinationtocreate)> | body | yes |  | An array of destination configuration objects. Only one destination configuration object is supported. |

Response (`ReplicationConfigurationDescription`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SourceFileSystemId` | string | body | length 0..128; pattern `^(arn:aws[-a-z]*:elasticfilesystem:[0-9a-z-:]+:file-system/fs-[0-9a-f]{8,40}\|fs-[0-9a-f]{8,40})$` | The ID of the source Amazon EFS file system that is being replicated. |
| `SourceFileSystemRegion` | string | body | length 1..64; pattern `^[a-z]{2,4}-((iso[a-z]{0,1}-)\|(gov-)\|(de-)){0,1}[a-z]+-{0,1}[0-9]{0,1}$` | The Amazon Web Services Region in which the source EFS file system is located. |
| `SourceFileSystemArn` | string | body |  | The Amazon Resource Name (ARN) of the current source file system in the replication configuration. |
| `OriginalSourceFileSystemArn` | string | body |  | The Amazon Resource Name (ARN) of the original source EFS file system in the replication configuration. |
| `CreationTime` | timestamp | body |  | Describes when the replication configuration was created. |
| `Destinations` | list<[Destination](shapes-1.md#destination)> | body |  | An array of destination objects. Only one destination object is supported. |
| `SourceFileSystemOwnerId` | string | body | length 0..14; pattern `^(\d{12})\|(\d{4}-\d{4}-\d{4})$` | ID of the Amazon Web Services account in which the source file system resides. |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`ConflictException`](shapes-1.md#conflictexception), [`FileSystemLimitExceeded`](shapes-1.md#filesystemlimitexceeded), [`FileSystemNotFound`](shapes-1.md#filesystemnotfound), [`IncorrectFileSystemLifeCycleState`](shapes-1.md#incorrectfilesystemlifecyclestate), [`InsufficientThroughputCapacity`](shapes-1.md#insufficientthroughputcapacity), [`InternalServerError`](shapes-1.md#internalservererror), [`ReplicationNotFound`](shapes-1.md#replicationnotfound), [`ThroughputLimitExceeded`](shapes-1.md#throughputlimitexceeded), [`UnsupportedAvailabilityZone`](shapes-1.md#unsupportedavailabilityzone), [`ValidationException`](shapes-1.md#validationexception)

### `CreateTags`

- Deprecated: Use TagResource.
- Note:<br>DEPRECATED - `CreateTags` is deprecated and not maintained. To create tags for EFS resources, use the API action.<br>Creates or overwrites tags associated with a file system. Each tag is a key-value pair. If a tag key specified in the request already exists on the file system, this operation overwrites its value with the value provided in the request. If you add the `Name` tag to your file system, Amazon EFS returns it in the response to the DescribeFileSystems operation.<br>This operation requires permission for the `elasticfilesystem:CreateTags` action.
- HTTP: `POST /2015-02-01/create-tags/{FileSystemId}` (success 204)
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `create_tags` (client `efs`)
- IAM actions: `elasticfilesystem:CreateTags`

Request (`CreateTagsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FileSystemId` | string | uri | yes | length 0..128; pattern `^(arn:aws[-a-z]*:elasticfilesystem:[0-9a-z-:]+:file-system/fs-[0-9a-f]{8,40}\|fs-[0-9a-f]{8,40})$` | The ID of the file system whose tags you want to modify (String). This operation modifies the tags only, not the file system. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | body | yes |  | An array of `Tag` objects to add. Each `Tag` object is a key-value pair. |

Response: none

Errors: [`BadRequest`](shapes-1.md#badrequest), [`FileSystemNotFound`](shapes-1.md#filesystemnotfound), [`InternalServerError`](shapes-1.md#internalservererror)

Example from the model (`smithy.api#examples` of `CreateTags`, lines 813-825 of the model file, verbatim): To create a new tag

```json
          {
            "title": "To create a new tag",
            "documentation": "This operation creates a new tag for an EFS file system.",
            "input": {
              "FileSystemId": "fs-01234567",
              "Tags": [
                {
                  "Key": "Name",
                  "Value": "MyFileSystem"
                }
              ]
            }
          }
```

### `DeleteAccessPoint`

- Deletes the specified access point. After deletion is complete, new clients can no longer connect to the access points. Clients connected to the access point at the time of deletion will continue to function until they terminate their connection.<br>This operation requires permissions for the `elasticfilesystem:DeleteAccessPoint` action.
- HTTP: `DELETE /2015-02-01/access-points/{AccessPointId}` (success 204)
- CLI: `aws efs delete-access-point`
- boto3: `delete_access_point` (client `efs`)
- IAM actions: `elasticfilesystem:DeleteAccessPoint`

Request (`DeleteAccessPointRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccessPointId` | string | uri | yes | length 0..128; pattern `^(arn:aws[-a-z]*:elasticfilesystem:[0-9a-z-:]+:access-point/fsap-[0-9a-f]{8,40}\|fsap-[0-9a-f]{8,40})$` | The ID of the access point that you want to delete. |

Response: none

Errors: [`AccessPointNotFound`](shapes-1.md#accesspointnotfound), [`BadRequest`](shapes-1.md#badrequest), [`InternalServerError`](shapes-1.md#internalservererror)

### `DeleteFileSystem`

- Deletes a file system, permanently severing access to its contents. Upon return, the file system no longer exists and you can't access any contents of the deleted file system.<br>You need to manually delete mount targets attached to a file system before you can delete an EFS file system. This step is performed for you when you use the Amazon Web Services console to delete a file system.<br>Note:<br>You cannot delete a file system that is part of an EFS replication configuration. You need to delete the replication configuration first.<br>You can't delete a file system that is in use. That is, if the file system has any mount targets, you must first delete them. For more information, see DescribeMountTargets and DeleteMountTarget.<br>Note:<br>The `DeleteFileSystem` call returns while the file system state is still `deleting`. You can check the file system deletion status by calling the DescribeFileSystems operation, which returns a list of file systems in your account. If you pass file system ID or creation token for the deleted file system, the DescribeFileSystems returns a `404 FileSystemNotFound` error.<br>This operation requires permissions for the `elasticfilesystem:DeleteFileSystem` action.
- HTTP: `DELETE /2015-02-01/file-systems/{FileSystemId}` (success 204)
- CLI: `aws efs delete-file-system`
- boto3: `delete_file_system` (client `efs`)
- IAM actions: `elasticfilesystem:DeleteFileSystem`

Request (`DeleteFileSystemRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FileSystemId` | string | uri | yes | length 0..128; pattern `^(arn:aws[-a-z]*:elasticfilesystem:[0-9a-z-:]+:file-system/fs-[0-9a-f]{8,40}\|fs-[0-9a-f]{8,40})$` | The ID of the file system you want to delete. |

Response: none

Errors: [`BadRequest`](shapes-1.md#badrequest), [`FileSystemInUse`](shapes-1.md#filesysteminuse), [`FileSystemNotFound`](shapes-1.md#filesystemnotfound), [`InternalServerError`](shapes-1.md#internalservererror)

Example from the model (`smithy.api#examples` of `DeleteFileSystem`, lines 966-972 of the model file, verbatim): To delete a file system

```json
          {
            "title": "To delete a file system",
            "documentation": "This operation deletes an EFS file system.",
            "input": {
              "FileSystemId": "fs-01234567"
            }
          }
```

### `DeleteFileSystemPolicy`

- Deletes the `FileSystemPolicy` for the specified file system. The default `FileSystemPolicy` goes into effect once the existing policy is deleted. For more information about the default file system policy, see [Using Resource-based Policies with EFS](https://docs.aws.amazon.com/efs/latest/ug/res-based-policies-efs.html).<br>This operation requires permissions for the `elasticfilesystem:DeleteFileSystemPolicy` action.
- HTTP: `DELETE /2015-02-01/file-systems/{FileSystemId}/policy` (success 200)
- CLI: `aws efs delete-file-system-policy`
- boto3: `delete_file_system_policy` (client `efs`)
- IAM actions: `elasticfilesystem:DeleteFileSystemPolicy`

Request (`DeleteFileSystemPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FileSystemId` | string | uri | yes | length 0..128; pattern `^(arn:aws[-a-z]*:elasticfilesystem:[0-9a-z-:]+:file-system/fs-[0-9a-f]{8,40}\|fs-[0-9a-f]{8,40})$` | Specifies the EFS file system for which to delete the `FileSystemPolicy`. |

Response: none

Errors: [`BadRequest`](shapes-1.md#badrequest), [`FileSystemNotFound`](shapes-1.md#filesystemnotfound), [`IncorrectFileSystemLifeCycleState`](shapes-1.md#incorrectfilesystemlifecyclestate), [`InternalServerError`](shapes-1.md#internalservererror)

### `DeleteMountTarget`

- Deletes the specified mount target.<br>This operation forcibly breaks any mounts of the file system by using the mount target that is being deleted, which might disrupt instances or applications using those mounts. To avoid applications getting cut off abruptly, you might consider unmounting any mounts of the mount target, if feasible. The operation also deletes the associated network interface. Uncommitted writes might be lost, but breaking a mount target using this operation does not corrupt the file system itself. The file system you created remains. You can mount an EC2 instance in your VPC by using another mount target.<br>This operation requires permissions for the following action on the file system:<br>- `elasticfilesystem:DeleteMountTarget`<br>Note:<br>The `DeleteMountTarget` call returns while the mount target state is still `deleting`. You can check the mount target deletion by calling the DescribeMountTargets operation, which returns a list of mount target descriptions for the given file system.<br>Unless you use the [Amazon EFS service-linked role](https://docs.aws.amazon.com/efs/latest/ug/using-service-linked-roles.html), which performs this action on your behalf by default, this operation also requires permissions for the following Amazon EC2 action on the mount target's network interface:<br>- `ec2:DeleteNetworkInterface`
- HTTP: `DELETE /2015-02-01/mount-targets/{MountTargetId}` (success 204)
- CLI: `aws efs delete-mount-target`
- boto3: `delete_mount_target` (client `efs`)
- IAM actions: `elasticfilesystem:DeleteMountTarget`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `ec2:DeleteNetworkInterface`

Request (`DeleteMountTargetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MountTargetId` | string | uri | yes | length 13..45; pattern `^fsmt-[0-9a-f]{8,40}$` | The ID of the mount target to delete (String). |

Response: none

Errors: [`BadRequest`](shapes-1.md#badrequest), [`DependencyTimeout`](shapes-1.md#dependencytimeout), [`InternalServerError`](shapes-1.md#internalservererror), [`MountTargetNotFound`](shapes-1.md#mounttargetnotfound), [`ThrottlingException`](shapes-1.md#throttlingexception)

Example from the model (`smithy.api#examples` of `DeleteMountTarget`, lines 1073-1079 of the model file, verbatim): To delete a mount target

```json
          {
            "title": "To delete a mount target",
            "documentation": "This operation deletes a mount target.",
            "input": {
              "MountTargetId": "fsmt-12340abc"
            }
          }
```

### `DeleteReplicationConfiguration`

- Deletes a replication configuration. Deleting a replication configuration ends the replication process. After a replication configuration is deleted, the destination file system becomes `Writeable` and its replication overwrite protection is re-enabled. For more information, see [Delete a replication configuration](https://docs.aws.amazon.com/efs/latest/ug/delete-replications.html).<br>This operation requires permissions for the `elasticfilesystem:DeleteReplicationConfiguration` action.
- HTTP: `DELETE /2015-02-01/file-systems/{SourceFileSystemId}/replication-configuration` (success 204)
- CLI: `aws efs delete-replication-configuration`
- boto3: `delete_replication_configuration` (client `efs`)
- IAM actions: `elasticfilesystem:DeleteReplicationConfiguration`

Request (`DeleteReplicationConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SourceFileSystemId` | string | uri | yes | length 0..128; pattern `^(arn:aws[-a-z]*:elasticfilesystem:[0-9a-z-:]+:file-system/fs-[0-9a-f]{8,40}\|fs-[0-9a-f]{8,40})$` | The ID of the source file system in the replication configuration. |
| `DeletionMode` | [DeletionMode](shapes-1.md#deletionmode) | query `deletionMode` | no |  | When replicating across Amazon Web Services accounts or across Amazon Web Services Regions, Amazon EFS deletes the replication configuration from both the source and destination account or Region (`ALL_CONFIGURATIONS`) by default. If there's a configuration or permissions issue that prevents Amazon EFS from deleting the replication configuration from both sides, you can use the `LOCAL_CONFIGURATION_ONLY` mode to delete the replication configuration from only the local side (the account or Region from which the delete is performed).<br>Note:<br>Only use the `LOCAL_CONFIGURATION_ONLY` mode in the case that Amazon EFS is unable to delete the replication configuration in both the source and destination account or Region. Deleting the local configuration leaves the configuration in the other account or Region unrecoverable.<br>Additionally, do not use this mode for same-account, same-region replication as doing so results in a BadRequest exception error. |

Response: none

Errors: [`BadRequest`](shapes-1.md#badrequest), [`FileSystemNotFound`](shapes-1.md#filesystemnotfound), [`InternalServerError`](shapes-1.md#internalservererror), [`ReplicationNotFound`](shapes-1.md#replicationnotfound), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `DeleteTags`

- Deprecated: Use UntagResource.
- Note:<br>DEPRECATED - `DeleteTags` is deprecated and not maintained. To remove tags from EFS resources, use the API action.<br>Deletes the specified tags from a file system. If the `DeleteTags` request includes a tag key that doesn't exist, Amazon EFS ignores it and doesn't cause an error. For more information about tags and related restrictions, see [Tag restrictions](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/cost-alloc-tags.html) in the Billing and Cost Management User Guide.<br>This operation requires permissions for the `elasticfilesystem:DeleteTags` action.
- HTTP: `POST /2015-02-01/delete-tags/{FileSystemId}` (success 204)
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `delete_tags` (client `efs`)
- IAM actions: `elasticfilesystem:DeleteTags`

Request (`DeleteTagsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FileSystemId` | string | uri | yes | length 0..128; pattern `^(arn:aws[-a-z]*:elasticfilesystem:[0-9a-z-:]+:file-system/fs-[0-9a-f]{8,40}\|fs-[0-9a-f]{8,40})$` | The ID of the file system whose tags you want to delete (String). |
| `TagKeys` | list<string> | body | yes | length 1..50 | A list of tag keys to delete. |

Response: none

Errors: [`BadRequest`](shapes-1.md#badrequest), [`FileSystemNotFound`](shapes-1.md#filesystemnotfound), [`InternalServerError`](shapes-1.md#internalservererror)

Example from the model (`smithy.api#examples` of `DeleteTags`, lines 1187-1196 of the model file, verbatim): To delete tags for an EFS file system

```json
          {
            "title": "To delete tags for an EFS file system",
            "documentation": "This operation deletes tags for an EFS file system.",
            "input": {
              "FileSystemId": "fs-01234567",
              "TagKeys": [
                "Name"
              ]
            }
          }
```

### `DescribeAccessPoints`

- Returns the description of a specific Amazon EFS access point if the `AccessPointId` is provided. If you provide an EFS `FileSystemId`, it returns descriptions of all access points for that file system. You can provide either an `AccessPointId` or a `FileSystemId` in the request, but not both.<br>This operation requires permissions for the `elasticfilesystem:DescribeAccessPoints` action.
- HTTP: `GET /2015-02-01/access-points` (success 200)
- CLI: `aws efs describe-access-points`
- boto3: `describe_access_points` (client `efs`)
- IAM actions: `elasticfilesystem:DescribeAccessPoints`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `AccessPoints`, pageSize `MaxResults`

Request (`DescribeAccessPointsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `MaxResults` | no | range 1.. | (Optional) When retrieving all access points for a file system, you can optionally specify the `MaxItems` parameter to limit the number of objects returned in a response. The default value is 100. |
| `NextToken` | string | query `NextToken` | no | length 1..128; pattern `^.+$` | `NextToken` is present if the response is paginated. You can use `NextMarker` in the subsequent request to fetch the next page of access point descriptions. |
| `AccessPointId` | string | query `AccessPointId` | no | length 0..128; pattern `^(arn:aws[-a-z]*:elasticfilesystem:[0-9a-z-:]+:access-point/fsap-[0-9a-f]{8,40}\|fsap-[0-9a-f]{8,40})$` | (Optional) Specifies an EFS access point to describe in the response; mutually exclusive with `FileSystemId`. |
| `FileSystemId` | string | query `FileSystemId` | no | length 0..128; pattern `^(arn:aws[-a-z]*:elasticfilesystem:[0-9a-z-:]+:file-system/fs-[0-9a-f]{8,40}\|fs-[0-9a-f]{8,40})$` | (Optional) If you provide a `FileSystemId`, EFS returns all access points for that file system; mutually exclusive with `AccessPointId`. |

Response (`DescribeAccessPointsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AccessPoints` | list<[AccessPointDescription](shapes-1.md#accesspointdescription)> | body |  | An array of access point descriptions. |
| `NextToken` | string | body | length 1..128; pattern `^.+$` | Present if there are more access points than returned in the response. You can use the NextMarker in the subsequent request to fetch the additional descriptions. |

Errors: [`AccessPointNotFound`](shapes-1.md#accesspointnotfound), [`BadRequest`](shapes-1.md#badrequest), [`FileSystemNotFound`](shapes-1.md#filesystemnotfound), [`InternalServerError`](shapes-1.md#internalservererror)

### `DescribeAccountPreferences`

- Returns the account preferences settings for the Amazon Web Services account associated with the user making the request, in the current Amazon Web Services Region.
- HTTP: `GET /2015-02-01/account-preferences` (success 200)
- CLI: `aws efs describe-account-preferences`
- boto3: `describe_account_preferences` (client `efs`)
- IAM actions: `elasticfilesystem:DescribeAccountPreferences`

Request (`DescribeAccountPreferencesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | query `NextToken` | no | length 1..128; pattern `^.+$` | (Optional) You can use `NextToken` in a subsequent request to fetch the next page of Amazon Web Services account preferences if the response payload was paginated. |
| `MaxResults` | integer | query `MaxResults` | no | range 1.. | (Optional) When retrieving account preferences, you can optionally specify the `MaxItems` parameter to limit the number of objects returned in a response. The default value is 100. |

Response (`DescribeAccountPreferencesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ResourceIdPreference` | [ResourceIdPreference](shapes-1.md#resourceidpreference) | body |  | Describes the resource ID preference setting for the Amazon Web Services account associated with the user making the request, in the current Amazon Web Services Region. |
| `NextToken` | string | body | length 1..128; pattern `^.+$` | Present if there are more records than returned in the response. You can use the `NextToken` in the subsequent request to fetch the additional descriptions. |

Errors: [`InternalServerError`](shapes-1.md#internalservererror)

### `DescribeBackupPolicy`

- Returns the backup policy for the specified EFS file system.
- HTTP: `GET /2015-02-01/file-systems/{FileSystemId}/backup-policy` (success 200)
- CLI: `aws efs describe-backup-policy`
- boto3: `describe_backup_policy` (client `efs`)
- IAM actions: `elasticfilesystem:DescribeBackupPolicy`

Request (`DescribeBackupPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FileSystemId` | string | uri | yes | length 0..128; pattern `^(arn:aws[-a-z]*:elasticfilesystem:[0-9a-z-:]+:file-system/fs-[0-9a-f]{8,40}\|fs-[0-9a-f]{8,40})$` | Specifies which EFS file system for which to retrieve the `BackupPolicy`. |

Response (`BackupPolicyDescription`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `BackupPolicy` | [BackupPolicy](shapes-1.md#backuppolicy) | body |  | Describes the file system's backup policy, indicating whether automatic backups are turned on or off. |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`FileSystemNotFound`](shapes-1.md#filesystemnotfound), [`InternalServerError`](shapes-1.md#internalservererror), [`PolicyNotFound`](shapes-1.md#policynotfound), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeFileSystemPolicy`

- Returns the `FileSystemPolicy` for the specified EFS file system.<br>This operation requires permissions for the `elasticfilesystem:DescribeFileSystemPolicy` action.
- HTTP: `GET /2015-02-01/file-systems/{FileSystemId}/policy` (success 200)
- CLI: `aws efs describe-file-system-policy`
- boto3: `describe_file_system_policy` (client `efs`)
- IAM actions: `elasticfilesystem:DescribeFileSystemPolicy`

Request (`DescribeFileSystemPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FileSystemId` | string | uri | yes | length 0..128; pattern `^(arn:aws[-a-z]*:elasticfilesystem:[0-9a-z-:]+:file-system/fs-[0-9a-f]{8,40}\|fs-[0-9a-f]{8,40})$` | Specifies which EFS file system to retrieve the `FileSystemPolicy` for. |

Response (`FileSystemPolicyDescription`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `FileSystemId` | string | body | length 0..128; pattern `^(arn:aws[-a-z]*:elasticfilesystem:[0-9a-z-:]+:file-system/fs-[0-9a-f]{8,40}\|fs-[0-9a-f]{8,40})$` | Specifies the EFS file system to which the `FileSystemPolicy` applies. |
| `Policy` | string | body | length 1..20000; pattern `^[\s\S]+$` | The JSON formatted `FileSystemPolicy` for the EFS file system. |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`FileSystemNotFound`](shapes-1.md#filesystemnotfound), [`InternalServerError`](shapes-1.md#internalservererror), [`PolicyNotFound`](shapes-1.md#policynotfound)

### `DescribeFileSystems`

- Returns the description of a specific Amazon EFS file system if either the file system `CreationToken` or the `FileSystemId` is provided. Otherwise, it returns descriptions of all file systems owned by the caller's Amazon Web Services account in the Amazon Web Services Region of the endpoint that you're calling.<br>When retrieving all file system descriptions, you can optionally specify the `MaxItems` parameter to limit the number of descriptions in a response. This number is automatically set to 100. If more file system descriptions remain, Amazon EFS returns a `NextMarker`, an opaque token, in the response. In this case, you should send a subsequent request with the `Marker` request parameter set to the value of `NextMarker`.<br>To retrieve a list of your file system descriptions, this operation is used in an iterative process, where `DescribeFileSystems` is called first without the `Marker` and then the operation continues to call it with the `Marker` parameter set to the value of the `NextMarker` from the previous response until the response has no `NextMarker`.<br>The order of file systems returned in the response of one `DescribeFileSystems` call and the order of file systems returned across the responses of a multi-call iteration is unspecified.<br>This operation requires permissions for the `elasticfilesystem:DescribeFileSystems` action.
- HTTP: `GET /2015-02-01/file-systems` (success 200)
- CLI: `aws efs describe-file-systems`
- boto3: `describe_file_systems` (client `efs`)
- IAM actions: `elasticfilesystem:DescribeFileSystems`
- Paginated: inputToken `Marker`, outputToken `NextMarker`, items `FileSystems`, pageSize `MaxItems`

Request (`DescribeFileSystemsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxItems` | integer | query `MaxItems` | no | range 1.. | (Optional) Specifies the maximum number of file systems to return in the response (integer). This number is automatically set to 100. The response is paginated at 100 per page if you have more than 100 file systems. |
| `Marker` | string | query `Marker` | no | length 1..128; pattern `^.+$` | (Optional) Opaque pagination token returned from a previous `DescribeFileSystems` operation (String). If present, specifies to continue the list from where the returning call had left off. |
| `CreationToken` | string | query `CreationToken` | no | length 1..64; pattern `^.+$` | (Optional) Restricts the list to the file system with this creation token (String). You specify a creation token when you create an Amazon EFS file system. |
| `FileSystemId` | string | query `FileSystemId` | no | length 0..128; pattern `^(arn:aws[-a-z]*:elasticfilesystem:[0-9a-z-:]+:file-system/fs-[0-9a-f]{8,40}\|fs-[0-9a-f]{8,40})$` | (Optional) ID of the file system whose description you want to retrieve (String). |

Response (`DescribeFileSystemsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Marker` | string | body | length 1..128; pattern `^.+$` | Present if provided by caller in the request (String). |
| `FileSystems` | list<[FileSystemDescription](shapes-1.md#filesystemdescription)> | body |  | An array of file system descriptions. |
| `NextMarker` | string | body | length 1..128; pattern `^.+$` | Present if there are more file systems than returned in the response (String). You can use the `NextMarker` in the subsequent request to fetch the descriptions. |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`FileSystemNotFound`](shapes-1.md#filesystemnotfound), [`InternalServerError`](shapes-1.md#internalservererror)

### `DescribeLifecycleConfiguration`

- Returns the current `LifecycleConfiguration` object for the specified EFS file system. Lifecycle management uses the `LifecycleConfiguration` object to identify when to move files between storage classes. For a file system without a `LifecycleConfiguration` object, the call returns an empty array in the response.<br>This operation requires permissions for the `elasticfilesystem:DescribeLifecycleConfiguration` operation.
- HTTP: `GET /2015-02-01/file-systems/{FileSystemId}/lifecycle-configuration` (success 200)
- CLI: `aws efs describe-lifecycle-configuration`
- boto3: `describe_lifecycle_configuration` (client `efs`)
- IAM actions: `elasticfilesystem:DescribeLifecycleConfiguration`

Request (`DescribeLifecycleConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FileSystemId` | string | uri | yes | length 0..128; pattern `^(arn:aws[-a-z]*:elasticfilesystem:[0-9a-z-:]+:file-system/fs-[0-9a-f]{8,40}\|fs-[0-9a-f]{8,40})$` | The ID of the file system whose `LifecycleConfiguration` object you want to retrieve (String). |

Response (`LifecycleConfigurationDescription`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `LifecyclePolicies` | list<[LifecyclePolicy](shapes-1.md#lifecyclepolicy)> | body | length 0..3 | An array of lifecycle management policies. EFS supports a maximum of one policy per file system. |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`FileSystemNotFound`](shapes-1.md#filesystemnotfound), [`InternalServerError`](shapes-1.md#internalservererror)

Example from the model (`smithy.api#examples` of `DescribeLifecycleConfiguration`, lines 1651-1664 of the model file, verbatim): To describe the lifecycle configuration for a file system

```json
          {
            "title": "To describe the lifecycle configuration for a file system",
            "documentation": "This operation describes a file system's LifecycleConfiguration. EFS lifecycle management uses the LifecycleConfiguration object to identify which files to move to the EFS Infrequent Access (IA) storage class. ",
            "input": {
              "FileSystemId": "fs-01234567"
            },
            "output": {
              "LifecyclePolicies": [
                {
                  "TransitionToIA": "AFTER_30_DAYS"
                }
              ]
            }
          }
```

### `DescribeMountTargetSecurityGroups`

- Returns the security groups currently in effect for a mount target. This operation requires that the network interface of the mount target has been created and the lifecycle state of the mount target is not `deleted`.<br>This operation requires permissions for the following actions:<br>- `elasticfilesystem:DescribeMountTargetSecurityGroups` action on the mount target's file system.<br>- `ec2:DescribeNetworkInterfaceAttribute` action on the mount target's network interface.
- HTTP: `GET /2015-02-01/mount-targets/{MountTargetId}/security-groups` (success 200)
- CLI: `aws efs describe-mount-target-security-groups`
- boto3: `describe_mount_target_security_groups` (client `efs`)
- IAM actions: `elasticfilesystem:DescribeMountTargetSecurityGroups`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `ec2:DescribeNetworkInterfaceAttribute`

Request (`DescribeMountTargetSecurityGroupsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MountTargetId` | string | uri | yes | length 13..45; pattern `^fsmt-[0-9a-f]{8,40}$` | The ID of the mount target whose security groups you want to retrieve. |

Response (`DescribeMountTargetSecurityGroupsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SecurityGroups` | list<string> | body | length 0..100 | An array of security groups. |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`IncorrectMountTargetState`](shapes-1.md#incorrectmounttargetstate), [`InternalServerError`](shapes-1.md#internalservererror), [`MountTargetNotFound`](shapes-1.md#mounttargetnotfound)

Example from the model (`smithy.api#examples` of `DescribeMountTargetSecurityGroups`, lines 1714-1725 of the model file, verbatim): To describe the security groups for a mount target

```json
          {
            "title": "To describe the security groups for a mount target",
            "documentation": "This operation describes all of the security groups for a file system's mount target.",
            "input": {
              "MountTargetId": "fsmt-12340abc"
            },
            "output": {
              "SecurityGroups": [
                "sg-4567abcd"
              ]
            }
          }
```

### `DescribeMountTargets`

- Returns the descriptions of all the current mount targets, or a specific mount target, for a file system. When requesting all of the current mount targets, the order of mount targets returned in the response is unspecified.<br>This operation requires permissions for the `elasticfilesystem:DescribeMountTargets` action, on either the file system ID that you specify in `FileSystemId`, or on the file system of the mount target that you specify in `MountTargetId`.<br>The corresponding CLI command is `describe-mount-targets`.
- HTTP: `GET /2015-02-01/mount-targets` (success 200)
- CLI: `aws efs describe-mount-targets`
- boto3: `describe_mount_targets` (client `efs`)
- IAM actions: `elasticfilesystem:DescribeMountTargets`
- Paginated: inputToken `Marker`, outputToken `NextMarker`, items `MountTargets`, pageSize `MaxItems`

Request (`DescribeMountTargetsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxItems` | integer | query `MaxItems` | no | range 1.. | (Optional) Maximum number of mount targets to return in the response. Currently, this number is automatically set to 10, and other values are ignored. The response is paginated at 100 per page if you have more than 100 mount targets. |
| `Marker` | string | query `Marker` | no | length 1..128; pattern `^.+$` | (Optional) Opaque pagination token returned from a previous `DescribeMountTargets` operation (String). If present, it specifies to continue the list from where the previous returning call left off. |
| `FileSystemId` | string | query `FileSystemId` | no | length 0..128; pattern `^(arn:aws[-a-z]*:elasticfilesystem:[0-9a-z-:]+:file-system/fs-[0-9a-f]{8,40}\|fs-[0-9a-f]{8,40})$` | (Optional) ID of the file system whose mount targets you want to list (String). It must be included in your request if an `AccessPointId` or `MountTargetId` is not included. Accepts either a file system ID or ARN as input. |
| `MountTargetId` | string | query `MountTargetId` | no | length 13..45; pattern `^fsmt-[0-9a-f]{8,40}$` | (Optional) ID of the mount target that you want to have described (String). It must be included in your request if `FileSystemId` is not included. Accepts either a mount target ID or ARN as input. |
| `AccessPointId` | string | query `AccessPointId` | no | length 0..128; pattern `^(arn:aws[-a-z]*:elasticfilesystem:[0-9a-z-:]+:access-point/fsap-[0-9a-f]{8,40}\|fsap-[0-9a-f]{8,40})$` | (Optional) The ID of the access point whose mount targets that you want to list. It must be included in your request if a `FileSystemId` or `MountTargetId` is not included in your request. Accepts either an access point ID or ARN as input. |

Response (`DescribeMountTargetsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Marker` | string | body | length 1..128; pattern `^.+$` | If the request included the `Marker`, the response returns that value in this field. |
| `MountTargets` | list<[MountTargetDescription](shapes-1.md#mounttargetdescription)> | body |  | Returns the file system's mount targets as an array of `MountTargetDescription` objects. |
| `NextMarker` | string | body | length 1..128; pattern `^.+$` | If a value is present, there are more mount targets to return. In a subsequent request, you can provide `Marker` in your request with this value to retrieve the next set of mount targets. |

Errors: [`AccessPointNotFound`](shapes-1.md#accesspointnotfound), [`BadRequest`](shapes-1.md#badrequest), [`FileSystemNotFound`](shapes-1.md#filesystemnotfound), [`InternalServerError`](shapes-1.md#internalservererror), [`MountTargetNotFound`](shapes-1.md#mounttargetnotfound)

Example from the model (`smithy.api#examples` of `DescribeMountTargets`, lines 1794-1813 of the model file, verbatim): To describe the mount targets for a file system

```json
          {
            "title": "To describe the mount targets for a file system",
            "documentation": "This operation describes all of a file system's mount targets.",
            "input": {
              "FileSystemId": "fs-01234567"
            },
            "output": {
              "MountTargets": [
                {
                  "MountTargetId": "fsmt-12340abc",
                  "NetworkInterfaceId": "eni-cedf6789",
                  "FileSystemId": "fs-01234567",
                  "LifeCycleState": "available",
                  "SubnetId": "subnet-1234abcd",
                  "OwnerId": "012345678912",
                  "IpAddress": "192.0.0.2"
                }
              ]
            }
          }
```

### `DescribeReplicationConfigurations`

- Retrieves the replication configuration for a specific file system. If a file system is not specified, all of the replication configurations for the Amazon Web Services account in an Amazon Web Services Region are retrieved.
- HTTP: `GET /2015-02-01/file-systems/replication-configurations` (success 200)
- CLI: `aws efs describe-replication-configurations`
- boto3: `describe_replication_configurations` (client `efs`)
- IAM actions: `elasticfilesystem:DescribeReplicationConfigurations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Replications`, pageSize `MaxResults`

Request (`DescribeReplicationConfigurationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FileSystemId` | string | query `FileSystemId` | no | length 0..128; pattern `^(arn:aws[-a-z]*:elasticfilesystem:[0-9a-z-:]+:file-system/fs-[0-9a-f]{8,40}\|fs-[0-9a-f]{8,40})$` | You can retrieve the replication configuration for a specific file system by providing its file system ID. For cross-account,cross-region replication, an account can only describe the replication configuration for a file system in its own Region. |
| `NextToken` | string | query `NextToken` | no | length 1..128; pattern `^.+$` | `NextToken` is present if the response is paginated. You can use `NextToken` in a subsequent request to fetch the next page of output. |
| `MaxResults` | integer | query `MaxResults` | no | range 1.. | (Optional) To limit the number of objects returned in a response, you can specify the `MaxItems` parameter. The default value is 100. |

Response (`DescribeReplicationConfigurationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Replications` | list<[ReplicationConfigurationDescription](shapes-1.md#replicationconfigurationdescription)> | body |  | The collection of replication configurations that is returned. |
| `NextToken` | string | body | length 1..128; pattern `^.+$` | You can use the `NextToken` from the previous response in a subsequent request to fetch the additional descriptions. |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`FileSystemNotFound`](shapes-1.md#filesystemnotfound), [`InternalServerError`](shapes-1.md#internalservererror), [`ReplicationNotFound`](shapes-1.md#replicationnotfound), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeTags`

- Deprecated: Use ListTagsForResource.
- Note:<br>DEPRECATED - The `DescribeTags` action is deprecated and not maintained. To view tags associated with EFS resources, use the `ListTagsForResource` API action.<br>Returns the tags associated with a file system. The order of tags returned in the response of one `DescribeTags` call and the order of tags returned across the responses of a multiple-call iteration (when using pagination) is unspecified.<br>This operation requires permissions for the `elasticfilesystem:DescribeTags` action.
- HTTP: `GET /2015-02-01/tags/{FileSystemId}` (success 200)
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `describe_tags` (client `efs`)
- IAM actions: `elasticfilesystem:DescribeTags`
- Paginated: inputToken `Marker`, outputToken `NextMarker`, items `Tags`, pageSize `MaxItems`

Request (`DescribeTagsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxItems` | integer | query `MaxItems` | no | range 1.. | (Optional) The maximum number of file system tags to return in the response. Currently, this number is automatically set to 100, and other values are ignored. The response is paginated at 100 per page if you have more than 100 tags. |
| `Marker` | string | query `Marker` | no | length 1..128; pattern `^.+$` | (Optional) An opaque pagination token returned from a previous `DescribeTags` operation (String). If present, it specifies to continue the list from where the previous call left off. |
| `FileSystemId` | string | uri | yes | length 0..128; pattern `^(arn:aws[-a-z]*:elasticfilesystem:[0-9a-z-:]+:file-system/fs-[0-9a-f]{8,40}\|fs-[0-9a-f]{8,40})$` | The ID of the file system whose tag set you want to retrieve. |

Response (`DescribeTagsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Marker` | string | body | length 1..128; pattern `^.+$` | If the request included a `Marker`, the response returns that value in this field. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | body |  | Returns tags associated with the file system as an array of `Tag` objects. |
| `NextMarker` | string | body | length 1..128; pattern `^.+$` | If a value is present, there are more tags to return. In a subsequent request, you can provide the value of `NextMarker` as the value of the `Marker` parameter in your next request to retrieve the next set of tags. |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`FileSystemNotFound`](shapes-1.md#filesystemnotfound), [`InternalServerError`](shapes-1.md#internalservererror)

Example from the model (`smithy.api#examples` of `DescribeTags`, lines 2013-2027 of the model file, verbatim): To describe the tags for a file system

```json
          {
            "title": "To describe the tags for a file system",
            "documentation": "This operation describes all of a file system's tags.",
            "input": {
              "FileSystemId": "fs-01234567"
            },
            "output": {
              "Tags": [
                {
                  "Key": "Name",
                  "Value": "MyFileSystem"
                }
              ]
            }
          }
```

### `ListTagsForResource`

- Lists all tags for a top-level EFS resource. You must provide the ID of the resource that you want to retrieve the tags for.<br>This operation requires permissions for the `elasticfilesystem:DescribeAccessPoints` action.
- HTTP: `GET /2015-02-01/resource-tags/{ResourceId}` (success 200)
- CLI: `aws efs list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `efs`)
- IAM actions: `elasticfilesystem:ListTagsForResource`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `elasticfilesystem:DescribeAccessPoints`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceId` | string | uri | yes | length 0..128; pattern `^(arn:aws[-a-z]*:elasticfilesystem:[0-9a-z-:]+:(access-point/fsap\|file-system/fs)-[0-9a-f]{8,40}\|fs(ap)?-[0-9a-f]{8,40})$` | Specifies the EFS resource you want to retrieve tags for. You can retrieve tags for EFS file systems and access points using this API endpoint. |
| `MaxResults` | integer | query `MaxResults` | no | range 1.. | (Optional) Specifies the maximum number of tag objects to return in the response. The default value is 100. |
| `NextToken` | string | query `NextToken` | no | length 1..128; pattern `^.+$` | (Optional) You can use `NextToken` in a subsequent request to fetch the next page of access point descriptions if the response payload was paginated. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Tags` | list<[Tag](shapes-1.md#tag)> | body |  | An array of the tags for the specified EFS resource. |
| `NextToken` | string | body | length 1..128; pattern `^.+$` | `NextToken` is present if the response payload is paginated. You can use `NextToken` in a subsequent request to fetch the next page of access point descriptions. |

Errors: [`AccessPointNotFound`](shapes-1.md#accesspointnotfound), [`BadRequest`](shapes-1.md#badrequest), [`FileSystemNotFound`](shapes-1.md#filesystemnotfound), [`InternalServerError`](shapes-1.md#internalservererror)

### `ModifyMountTargetSecurityGroups`

- Modifies the set of security groups in effect for a mount target.<br>When you create a mount target, Amazon EFS also creates a new network interface. For more information, see CreateMountTarget. This operation replaces the security groups in effect for the network interface associated with a mount target, with the `SecurityGroups` provided in the request. This operation requires that the network interface of the mount target has been created and the lifecycle state of the mount target is not `deleted`.<br>The operation requires permissions for the following actions:<br>- `elasticfilesystem:ModifyMountTargetSecurityGroups` action on the mount target's file system.<br>- `ec2:ModifyNetworkInterfaceAttribute` action on the mount target's network interface. Unless you use the [Amazon EFS service-linked role](https://docs.aws.amazon.com/efs/latest/ug/using-service-linked-roles.html), which performs this action on your behalf by default, you must have this permission.
- HTTP: `PUT /2015-02-01/mount-targets/{MountTargetId}/security-groups` (success 204)
- CLI: `aws efs modify-mount-target-security-groups`
- boto3: `modify_mount_target_security_groups` (client `efs`)
- IAM actions: `elasticfilesystem:ModifyMountTargetSecurityGroups`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `ec2:ModifyNetworkInterfaceAttribute`

Request (`ModifyMountTargetSecurityGroupsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MountTargetId` | string | uri | yes | length 13..45; pattern `^fsmt-[0-9a-f]{8,40}$` | The ID of the mount target whose security groups you want to modify. |
| `SecurityGroups` | list<string> | body | no | length 0..100 | An array of VPC security group IDs. |

Response: none

Errors: [`BadRequest`](shapes-1.md#badrequest), [`IncorrectMountTargetState`](shapes-1.md#incorrectmounttargetstate), [`InternalServerError`](shapes-1.md#internalservererror), [`MountTargetNotFound`](shapes-1.md#mounttargetnotfound), [`SecurityGroupLimitExceeded`](shapes-1.md#securitygrouplimitexceeded), [`SecurityGroupNotFound`](shapes-1.md#securitygroupnotfound), [`ThrottlingException`](shapes-1.md#throttlingexception)

Example from the model (`smithy.api#examples` of `ModifyMountTargetSecurityGroups`, lines 4247-4256 of the model file, verbatim): To modify the security groups associated with a mount target for a file system

```json
          {
            "title": "To modify the security groups associated with a mount target for a file system",
            "documentation": "This operation modifies the security groups associated with a mount target for a file system.",
            "input": {
              "MountTargetId": "fsmt-12340abc",
              "SecurityGroups": [
                "sg-abcd1234"
              ]
            }
          }
```

### `PutAccountPreferences`

- Use this operation to set the account preference in the current Amazon Web Services Region to use long 17 character (63 bit) or short 8 character (32 bit) resource IDs for new EFS file system and mount target resources. All existing resource IDs are not affected by any changes you make. You can set the ID preference during the opt-in period as EFS transitions to long resource IDs. For more information, see [Managing Amazon EFS resource IDs](https://docs.aws.amazon.com/efs/latest/ug/manage-efs-resource-ids.html).<br>Note:<br>Starting in October, 2021, you will receive an error if you try to set the account preference to use the short 8 character format resource ID. Contact Amazon Web Services support if you receive an error and must use short IDs for file system and mount target resources.
- HTTP: `PUT /2015-02-01/account-preferences` (success 200)
- CLI: `aws efs put-account-preferences`
- boto3: `put_account_preferences` (client `efs`)
- IAM actions: `elasticfilesystem:PutAccountPreferences`

Request (`PutAccountPreferencesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceIdType` | [ResourceIdType](shapes-1.md#resourceidtype) | body | yes |  | Specifies the EFS resource ID preference to set for the user's Amazon Web Services account, in the current Amazon Web Services Region, either `LONG_ID` (17 characters), or `SHORT_ID` (8 characters).<br>Note:<br>Starting in October, 2021, you will receive an error when setting the account preference to `SHORT_ID`. Contact Amazon Web Services support if you receive an error and must use short IDs for file system and mount target resources. |

Response (`PutAccountPreferencesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ResourceIdPreference` | [ResourceIdPreference](shapes-1.md#resourceidpreference) | body |  |  |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`InternalServerError`](shapes-1.md#internalservererror)

### `PutBackupPolicy`

- Updates the file system's backup policy. Use this action to start or stop automatic backups of the file system.
- HTTP: `PUT /2015-02-01/file-systems/{FileSystemId}/backup-policy` (success 200)
- CLI: `aws efs put-backup-policy`
- boto3: `put_backup_policy` (client `efs`)
- IAM actions: `elasticfilesystem:PutBackupPolicy`

Request (`PutBackupPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FileSystemId` | string | uri | yes | length 0..128; pattern `^(arn:aws[-a-z]*:elasticfilesystem:[0-9a-z-:]+:file-system/fs-[0-9a-f]{8,40}\|fs-[0-9a-f]{8,40})$` | Specifies which EFS file system to update the backup policy for. |
| `BackupPolicy` | [BackupPolicy](shapes-1.md#backuppolicy) | body | yes |  | The backup policy included in the `PutBackupPolicy` request. |

Response (`BackupPolicyDescription`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `BackupPolicy` | [BackupPolicy](shapes-1.md#backuppolicy) | body |  | Describes the file system's backup policy, indicating whether automatic backups are turned on or off. |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`FileSystemNotFound`](shapes-1.md#filesystemnotfound), [`IncorrectFileSystemLifeCycleState`](shapes-1.md#incorrectfilesystemlifecyclestate), [`InternalServerError`](shapes-1.md#internalservererror), [`ValidationException`](shapes-1.md#validationexception)

### `PutFileSystemPolicy`

- Applies an Amazon EFS `FileSystemPolicy` to an Amazon EFS file system. A file system policy is an IAM resource-based policy and can contain multiple policy statements. A file system always has exactly one file system policy, which can be the default policy or an explicit policy set or updated using this API operation. EFS file system policies have a 20,000 character limit. When an explicit policy is set, it overrides the default policy. For more information about the default file system policy, see [Default EFS file system policy](https://docs.aws.amazon.com/efs/latest/ug/iam-access-control-nfs-efs.html#default-filesystempolicy).<br>Note:<br>EFS file system policies have a 20,000 character limit.<br>This operation requires permissions for the `elasticfilesystem:PutFileSystemPolicy` action.
- HTTP: `PUT /2015-02-01/file-systems/{FileSystemId}/policy` (success 200)
- CLI: `aws efs put-file-system-policy`
- boto3: `put_file_system_policy` (client `efs`)
- IAM actions: `elasticfilesystem:PutFileSystemPolicy`

Request (`PutFileSystemPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FileSystemId` | string | uri | yes | length 0..128; pattern `^(arn:aws[-a-z]*:elasticfilesystem:[0-9a-z-:]+:file-system/fs-[0-9a-f]{8,40}\|fs-[0-9a-f]{8,40})$` | The ID of the EFS file system that you want to create or update the `FileSystemPolicy` for. |
| `Policy` | string | body | yes | length 1..20000; pattern `^[\s\S]+$` | The `FileSystemPolicy` that you're creating. Accepts a JSON formatted policy definition. EFS file system policies have a 20,000 character limit. To find out more about the elements that make up a file system policy, see [Resource-based policies within Amazon EFS](https://docs.aws.amazon.com/efs/latest/ug/security_iam_service-with-iam.html#security_iam_service-with-iam-resource-based-policies). |
| `BypassPolicyLockoutSafetyCheck` | boolean | body | no | model default `false` | (Optional) A boolean that specifies whether or not to bypass the `FileSystemPolicy` lockout safety check. The lockout safety check determines whether the policy in the request will lock out, or prevent, the IAM principal that is making the request from making future `PutFileSystemPolicy` requests on this file system. Set `BypassPolicyLockoutSafetyCheck` to `True` only when you intend to prevent the IAM principal that is making the request from making subsequent `PutFileSystemPolicy` requests on this file system. The default value is `False`. |

Response (`FileSystemPolicyDescription`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `FileSystemId` | string | body | length 0..128; pattern `^(arn:aws[-a-z]*:elasticfilesystem:[0-9a-z-:]+:file-system/fs-[0-9a-f]{8,40}\|fs-[0-9a-f]{8,40})$` | Specifies the EFS file system to which the `FileSystemPolicy` applies. |
| `Policy` | string | body | length 1..20000; pattern `^[\s\S]+$` | The JSON formatted `FileSystemPolicy` for the EFS file system. |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`FileSystemNotFound`](shapes-1.md#filesystemnotfound), [`IncorrectFileSystemLifeCycleState`](shapes-1.md#incorrectfilesystemlifecyclestate), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidPolicyException`](shapes-1.md#invalidpolicyexception)

### `PutLifecycleConfiguration`

- Use this action to manage storage for your file system. A `LifecycleConfiguration` consists of one or more `LifecyclePolicy` objects that define the following:<br>- `TransitionToIA` – When to move files in the file system from primary storage (Standard storage class) into the Infrequent Access (IA) storage.<br>- `TransitionToArchive` – When to move files in the file system from their current storage class (either IA or Standard storage) into the Archive storage.<br>File systems cannot transition into Archive storage before transitioning into IA storage. Therefore, TransitionToArchive must either not be set or must be later than TransitionToIA.<br>Note:<br>The Archive storage class is available only for file systems that use the Elastic throughput mode and the General Purpose performance mode.<br>- `TransitionToPrimaryStorageClass` – Whether to move files in the file system back to primary storage (Standard storage class) after they are accessed in IA or Archive storage.<br>For more information, see [Managing file system storage](https://docs.aws.amazon.com/efs/latest/ug/lifecycle-management-efs.html).<br>Each Amazon EFS file system supports one lifecycle configuration, which applies to all files in the file system. If a `LifecycleConfiguration` object already exists for the specified file system, a `PutLifecycleConfiguration` call modifies the existing configuration. A `PutLifecycleConfiguration` call with an empty `LifecyclePolicies` array in the request body deletes any existing `LifecycleConfiguration`. In the request, specify the following:<br>- The ID for the file system for which you are enabling, disabling, or modifying lifecycle management.<br>- A `LifecyclePolicies` array of `LifecyclePolicy` objects that define when to move files to IA storage, to Archive storage, and back to primary storage.<br>Note:<br>Amazon EFS requires that each `LifecyclePolicy` object have only have a single transition, so the `LifecyclePolicies` array needs to be structured with separate `LifecyclePolicy` objects. See the example requests in the following section for more information.<br>This operation requires permissions for the `elasticfilesystem:PutLifecycleConfiguration` operation.<br>To apply a `LifecycleConfiguration` object to an encrypted file system, you need the same Key Management Service permissions as when you created the encrypted file system.
- HTTP: `PUT /2015-02-01/file-systems/{FileSystemId}/lifecycle-configuration` (success 200)
- CLI: `aws efs put-lifecycle-configuration`
- boto3: `put_lifecycle_configuration` (client `efs`)
- IAM actions: `elasticfilesystem:PutLifecycleConfiguration`

Request (`PutLifecycleConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FileSystemId` | string | uri | yes | length 0..128; pattern `^(arn:aws[-a-z]*:elasticfilesystem:[0-9a-z-:]+:file-system/fs-[0-9a-f]{8,40}\|fs-[0-9a-f]{8,40})$` | The ID of the file system for which you are creating the `LifecycleConfiguration` object (String). |
| `LifecyclePolicies` | list<[LifecyclePolicy](shapes-1.md#lifecyclepolicy)> | body | yes | length 0..3 | An array of `LifecyclePolicy` objects that define the file system's `LifecycleConfiguration` object. A `LifecycleConfiguration` object informs lifecycle management of the following:<br>- `TransitionToIA` – When to move files in the file system from primary storage (Standard storage class) into the Infrequent Access (IA) storage.<br>- `TransitionToArchive` – When to move files in the file system from their current storage class (either IA or Standard storage) into the Archive storage.<br>File systems cannot transition into Archive storage before transitioning into IA storage. Therefore, TransitionToArchive must either not be set or must be later than TransitionToIA.<br>Note:<br>The Archive storage class is available only for file systems that use the Elastic throughput mode and the General Purpose performance mode.<br>- `TransitionToPrimaryStorageClass` – Whether to move files in the file system back to primary storage (Standard storage class) after they are accessed in IA or Archive storage.<br>Note:<br>When using the `put-lifecycle-configuration` CLI command or the `PutLifecycleConfiguration` API action, Amazon EFS requires that each `LifecyclePolicy` object have only a single transition. This means that in a request body, `LifecyclePolicies` must be structured as an array of `LifecyclePolicy` objects, one object for each storage transition. See the example requests in the following section for more information. |

Response (`LifecycleConfigurationDescription`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `LifecyclePolicies` | list<[LifecyclePolicy](shapes-1.md#lifecyclepolicy)> | body | length 0..3 | An array of lifecycle management policies. EFS supports a maximum of one policy per file system. |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`FileSystemNotFound`](shapes-1.md#filesystemnotfound), [`IncorrectFileSystemLifeCycleState`](shapes-1.md#incorrectfilesystemlifecyclestate), [`InternalServerError`](shapes-1.md#internalservererror)

Example from the model (`smithy.api#examples` of `PutLifecycleConfiguration`, lines 4885-4903 of the model file, verbatim): Creates a new lifecycleconfiguration object for a file system

```json
          {
            "title": "Creates a new lifecycleconfiguration object for a file system",
            "documentation": "This operation enables lifecycle management on a file system by creating a new LifecycleConfiguration object. A LifecycleConfiguration object defines when files in an Amazon EFS file system are automatically transitioned to the lower-cost EFS Infrequent Access (IA) storage class. A LifecycleConfiguration applies to all files in a file system.",
            "input": {
              "FileSystemId": "fs-01234567",
              "LifecyclePolicies": [
                {
                  "TransitionToIA": "AFTER_30_DAYS"
                }
              ]
            },
            "output": {
              "LifecyclePolicies": [
                {
                  "TransitionToIA": "AFTER_30_DAYS"
                }
              ]
            }
          }
```

### `TagResource`

- Creates a tag for an EFS resource. You can create tags for EFS file systems and access points using this API operation.<br>This operation requires permissions for the `elasticfilesystem:TagResource` action.
- HTTP: `POST /2015-02-01/resource-tags/{ResourceId}` (success 200)
- CLI: `aws efs tag-resource`
- boto3: `tag_resource` (client `efs`)
- IAM actions: `elasticfilesystem:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceId` | string | uri | yes | length 0..128; pattern `^(arn:aws[-a-z]*:elasticfilesystem:[0-9a-z-:]+:(access-point/fsap\|file-system/fs)-[0-9a-f]{8,40}\|fs(ap)?-[0-9a-f]{8,40})$` | The ID specifying the EFS resource that you want to create a tag for. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | body | yes |  | An array of `Tag` objects to add. Each `Tag` object is a key-value pair. |

Response: none

Errors: [`AccessPointNotFound`](shapes-1.md#accesspointnotfound), [`BadRequest`](shapes-1.md#badrequest), [`FileSystemNotFound`](shapes-1.md#filesystemnotfound), [`InternalServerError`](shapes-1.md#internalservererror)

### `UntagResource`

- Removes tags from an EFS resource. You can remove tags from EFS file systems and access points using this API operation.<br>This operation requires permissions for the `elasticfilesystem:UntagResource` action.
- HTTP: `DELETE /2015-02-01/resource-tags/{ResourceId}` (success 200)
- CLI: `aws efs untag-resource`
- boto3: `untag_resource` (client `efs`)
- IAM actions: `elasticfilesystem:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceId` | string | uri | yes | length 0..128; pattern `^(arn:aws[-a-z]*:elasticfilesystem:[0-9a-z-:]+:(access-point/fsap\|file-system/fs)-[0-9a-f]{8,40}\|fs(ap)?-[0-9a-f]{8,40})$` | Specifies the EFS resource that you want to remove tags from. |
| `TagKeys` | list<string> | query `tagKeys` | yes | length 1..50 | The keys of the key-value tag pairs that you want to remove from the specified EFS resource. |

Response: none

Errors: [`AccessPointNotFound`](shapes-1.md#accesspointnotfound), [`BadRequest`](shapes-1.md#badrequest), [`FileSystemNotFound`](shapes-1.md#filesystemnotfound), [`InternalServerError`](shapes-1.md#internalservererror)

### `UpdateFileSystem`

- Updates the throughput mode or the amount of provisioned throughput of an existing file system.
- HTTP: `PUT /2015-02-01/file-systems/{FileSystemId}` (success 202)
- CLI: `aws efs update-file-system`
- boto3: `update_file_system` (client `efs`)
- IAM actions: `elasticfilesystem:UpdateFileSystem`

Request (`UpdateFileSystemRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FileSystemId` | string | uri | yes | length 0..128; pattern `^(arn:aws[-a-z]*:elasticfilesystem:[0-9a-z-:]+:file-system/fs-[0-9a-f]{8,40}\|fs-[0-9a-f]{8,40})$` | The ID of the file system that you want to update. |
| `ThroughputMode` | [ThroughputMode](shapes-1.md#throughputmode) | body | no |  | (Optional) Updates the file system's throughput mode. If you're not updating your throughput mode, you don't need to provide this value in your request. If you are changing the `ThroughputMode` to `provisioned`, you must also set a value for `ProvisionedThroughputInMibps`. |
| `ProvisionedThroughputInMibps` | double | body | no | range 1.0.. | (Optional) The throughput, measured in mebibytes per second (MiBps), that you want to provision for a file system that you're creating. Required if `ThroughputMode` is set to `provisioned`. Valid values are 1-3414 MiBps, with the upper limit depending on Region. To increase this limit, contact Amazon Web Services Support. For more information, see [Amazon EFS quotas that you can increase](https://docs.aws.amazon.com/efs/latest/ug/limits.html#soft-limits) in the Amazon EFS User Guide. |

Response (`FileSystemDescription`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `OwnerId` | string | body | length 0..14; pattern `^(\d{12})\|(\d{4}-\d{4}-\d{4})$` | The Amazon Web Services account that created the file system. |
| `CreationToken` | string | body | length 1..64; pattern `^.+$` | The opaque string specified in the request. |
| `FileSystemId` | string | body | length 0..128; pattern `^(arn:aws[-a-z]*:elasticfilesystem:[0-9a-z-:]+:file-system/fs-[0-9a-f]{8,40}\|fs-[0-9a-f]{8,40})$` | The ID of the file system, assigned by Amazon EFS. |
| `FileSystemArn` | string | body |  | The Amazon Resource Name (ARN) for the EFS file system, in the format `arn:aws:elasticfilesystem:region:account-id:file-system/file-system-id`. Example with sample data: `arn:aws:elasticfilesystem:us-west-2:1111333322228888:file-system/fs-01234567` |
| `CreationTime` | timestamp | body |  | The time that the file system was created, in seconds (since 1970-01-01T00:00:00Z). |
| `LifeCycleState` | [LifeCycleState](shapes-1.md#lifecyclestate) | body |  | The lifecycle phase of the file system. |
| `Name` | string | body | length 0..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | You can add tags to a file system, including a `Name` tag. For more information, see CreateFileSystem. If the file system has a `Name` tag, Amazon EFS returns the value in this field. |
| `NumberOfMountTargets` | integer | body | range 0..; model default `0` | The current number of mount targets that the file system has. For more information, see CreateMountTarget. |
| `SizeInBytes` | [FileSystemSize](shapes-1.md#filesystemsize) | body |  | The latest known metered size (in bytes) of data stored in the file system, in its `Value` field, and the time at which that size was determined in its `Timestamp` field. The `Timestamp` value is the integer number of seconds since 1970-01-01T00:00:00Z. The `SizeInBytes` value doesn't represent the size of a consistent snapshot of the file system, but it is eventually consistent when there are no writes to the file system. That is, `SizeInBytes` represents actual size only if the file system is not modified for a period longer than a couple of hours. Otherwise, the value is not the exact size that the file system was at any point in time. |
| `PerformanceMode` | [PerformanceMode](shapes-1.md#performancemode) | body |  | The performance mode of the file system. |
| `Encrypted` | boolean | body |  | Specifies whether the file system is encrypted. As of September 4, 2026, Amazon EFS encrypts all new file systems. |
| `KmsKeyId` | string | body | length 0..2048; pattern `^([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\|mrk-[0-9a-f]{32}\|alias/[a-zA-Z0-9/_-]+\|(arn:aws[-a-z]*:kms:[a-z0-9-]+:\d{12}:((key/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})\|(key/mrk-[0-9a-f]{32})\|(alias/[a-zA-Z0-9/_-]+))))$` | The ID of an KMS key used to protect the encrypted file system. |
| `ThroughputMode` | [ThroughputMode](shapes-1.md#throughputmode) | body |  | Displays the file system's throughput mode. For more information, see [Throughput modes](https://docs.aws.amazon.com/efs/latest/ug/performance.html#throughput-modes) in the Amazon EFS User Guide. |
| `ProvisionedThroughputInMibps` | double | body | range 1.0.. | The amount of provisioned throughput, measured in MiBps, for the file system. Valid for file systems using `ThroughputMode` set to `provisioned`. |
| `AvailabilityZoneName` | string | body | length 1..64; pattern `^.+$` | Describes the Amazon Web Services Availability Zone in which the file system is located, and is valid only for One Zone file systems. For more information, see [Using EFS storage classes](https://docs.aws.amazon.com/efs/latest/ug/storage-classes.html) in the Amazon EFS User Guide. |
| `AvailabilityZoneId` | string | body |  | The unique and consistent identifier of the Availability Zone in which the file system is located, and is valid only for One Zone file systems. For example, `use1-az1` is an Availability Zone ID for the us-east-1 Amazon Web Services Region, and it has the same location in every Amazon Web Services account. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | body |  | The tags associated with the file system, presented as an array of `Tag` objects. |
| `FileSystemProtection` | [FileSystemProtectionDescription](shapes-1.md#filesystemprotectiondescription) | body |  | Describes the protection on the file system. |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`FileSystemNotFound`](shapes-1.md#filesystemnotfound), [`IncorrectFileSystemLifeCycleState`](shapes-1.md#incorrectfilesystemlifecyclestate), [`InsufficientThroughputCapacity`](shapes-1.md#insufficientthroughputcapacity), [`InternalServerError`](shapes-1.md#internalservererror), [`ThroughputLimitExceeded`](shapes-1.md#throughputlimitexceeded), [`TooManyRequests`](shapes-1.md#toomanyrequests)

### `UpdateFileSystemProtection`

- Updates protection on the file system.<br>This operation requires permissions for the `elasticfilesystem:UpdateFileSystemProtection` action.
- HTTP: `PUT /2015-02-01/file-systems/{FileSystemId}/protection` (success 200)
- CLI: `aws efs update-file-system-protection`
- boto3: `update_file_system_protection` (client `efs`)
- IAM actions: `elasticfilesystem:UpdateFileSystemProtection`
- Idempotent

Request (`UpdateFileSystemProtectionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FileSystemId` | string | uri | yes | length 0..128; pattern `^(arn:aws[-a-z]*:elasticfilesystem:[0-9a-z-:]+:file-system/fs-[0-9a-f]{8,40}\|fs-[0-9a-f]{8,40})$` | The ID of the file system to update. |
| `ReplicationOverwriteProtection` | [ReplicationOverwriteProtection](shapes-1.md#replicationoverwriteprotection) | body | no |  | The status of the file system's replication overwrite protection.<br>- `ENABLED` – The file system cannot be used as the destination file system in a replication configuration. The file system is writeable. Replication overwrite protection is `ENABLED` by default.<br>- `DISABLED` – The file system can be used as the destination file system in a replication configuration. The file system is read-only and can only be modified by EFS replication.<br>- `REPLICATING` – The file system is being used as the destination file system in a replication configuration. The file system is read-only and is only modified only by EFS replication.<br>If the replication configuration is deleted, the file system's replication overwrite protection is re-enabled and the file system becomes writeable. |

Response (`FileSystemProtectionDescription`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ReplicationOverwriteProtection` | [ReplicationOverwriteProtection](shapes-1.md#replicationoverwriteprotection) | body |  | The status of the file system's replication overwrite protection.<br>- `ENABLED` – The file system cannot be used as the destination file system in a replication configuration. The file system is writeable. Replication overwrite protection is `ENABLED` by default.<br>- `DISABLED` – The file system can be used as the destination file system in a replication configuration. The file system is read-only and can only be modified by EFS replication.<br>- `REPLICATING` – The file system is being used as the destination file system in a replication configuration. The file system is read-only and is modified only by EFS replication.<br>If the replication configuration is deleted, the file system's replication overwrite protection is re-enabled, the file system becomes writeable. |

Errors: [`BadRequest`](shapes-1.md#badrequest), [`FileSystemNotFound`](shapes-1.md#filesystemnotfound), [`IncorrectFileSystemLifeCycleState`](shapes-1.md#incorrectfilesystemlifecyclestate), [`InsufficientThroughputCapacity`](shapes-1.md#insufficientthroughputcapacity), [`InternalServerError`](shapes-1.md#internalservererror), [`ReplicationAlreadyExists`](shapes-1.md#replicationalreadyexists), [`ThroughputLimitExceeded`](shapes-1.md#throughputlimitexceeded), [`TooManyRequests`](shapes-1.md#toomanyrequests)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/efs/service/2015-02-01/efs-2015-02-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: the operation `CreateTags` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Use TagResource.").
- Deprecated: the operation `DeleteTags` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Use UntagResource.").
- Deprecated: the operation `DescribeTags` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Use ListTagsForResource.").
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_efs.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/efs/2015-02-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published (counts for the whole service): the Service Authorization Reference JSON maps 1 operation(s) of this service to IAM actions that the documentation does not map (shown as "not listed"); lists 3 action(s) under another IAM prefix related to this service (name not shown), which the documentation does not list yet. The JSON states no license, so it is used only for a local cross-check and nothing from it is shown.
- Source: https://docs.aws.amazon.com/cli/latest/reference/efs/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
