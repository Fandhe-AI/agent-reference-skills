---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/efs/service/2015-02-01/efs-2015-02-01.json
---

# Amazon Elastic File System data types (efs)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `efs`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/efs/service/2015-02-01/efs-2015-02-01.json#L5671-L5681 (shape `TransitionToPrimaryStorageClassRules`, lines 5671-5681 of the model file, verbatim):

```json
    "com.amazonaws.efs#TransitionToPrimaryStorageClassRules": {
      "type": "enum",
      "members": {
        "AFTER_1_ACCESS": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "AFTER_1_ACCESS"
          }
        }
      }
    },
```

## Options / Props

### AccessPointAlreadyExists

- Kind: structure (error, client, HTTP 409)
- Returned if the access point that you are trying to create already exists, with the creation token you provided in the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | yes | length 1.. |  |
| `Message` | string | no |  |  |
| `AccessPointId` | string | yes | length 0..128; pattern `^(arn:aws[-a-z]*:elasticfilesystem:[0-9a-z-:]+:access-point/fsap-[0-9a-f]{8,40}\|fsap-[0-9a-f]{8,40})$` |  |

### AccessPointDescription

- Kind: structure
- Provides a description of an EFS file system access point.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | no | length 1..64; pattern `^.+$` | The opaque string specified in the request to ensure idempotent creation. |
| `Name` | string | no |  | The name of the access point. This is the value of the `Name` tag. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | The tags associated with the access point, presented as an array of Tag objects. |
| `AccessPointId` | string | no | length 0..128; pattern `^(arn:aws[-a-z]*:elasticfilesystem:[0-9a-z-:]+:access-point/fsap-[0-9a-f]{8,40}\|fsap-[0-9a-f]{8,40})$` | The ID of the access point, assigned by Amazon EFS. |
| `AccessPointArn` | string | no | length 0..128; pattern `^arn:aws[-a-z]*:elasticfilesystem:[0-9a-z-:]+:access-point/fsap-[0-9a-f]{8,40}$` | The unique Amazon Resource Name (ARN) associated with the access point. |
| `FileSystemId` | string | no | length 0..128; pattern `^(arn:aws[-a-z]*:elasticfilesystem:[0-9a-z-:]+:file-system/fs-[0-9a-f]{8,40}\|fs-[0-9a-f]{8,40})$` | The ID of the EFS file system that the access point applies to. |
| `PosixUser` | [PosixUser](shapes-1.md#posixuser) | no |  | The full POSIX identity, including the user ID, group ID, and secondary group IDs on the access point that is used for all file operations by NFS clients using the access point. |
| `RootDirectory` | [RootDirectory](shapes-1.md#rootdirectory) | no |  | The directory on the EFS file system that the access point exposes as the root directory to NFS clients using the access point. |
| `OwnerId` | string | no | length 0..14; pattern `^(\d{12})\|(\d{4}-\d{4}-\d{4})$` | Identifies the Amazon Web Services account that owns the access point resource. |
| `LifeCycleState` | [LifeCycleState](shapes-1.md#lifecyclestate) | no |  | Identifies the lifecycle phase of the access point. |

### AccessPointLimitExceeded

- Kind: structure (error, client, HTTP 403)
- Returned if the Amazon Web Services account has already created the maximum number of access points allowed per file system. For more informaton, see [https://docs.aws.amazon.com/efs/latest/ug/limits.html#limits-efs-resources-per-account-per-region](https://docs.aws.amazon.com/efs/latest/ug/limits.html#limits-efs-resources-per-account-per-region).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | yes | length 1.. |  |
| `Message` | string | no |  |  |

### AccessPointNotFound

- Kind: structure (error, client, HTTP 404)
- Returned if the specified `AccessPointId` value doesn't exist in the requester's Amazon Web Services account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | yes | length 1.. |  |
| `Message` | string | no |  |  |

### AvailabilityZonesMismatch

- Kind: structure (error, client, HTTP 400)
- Returned if the Availability Zone that was specified for the mount target is different from the file system's Availability Zone. For more information, see [Regional and One Zone storage redundancy](https://docs.aws.amazon.com/efs/latest/ug/accessing-fs).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | no | length 1.. |  |
| `Message` | string | no |  |  |

### BackupPolicy

- Kind: structure
- The backup policy for the file system used to create automatic daily backups. If status has a value of `ENABLED`, the file system is being automatically backed up. For more information, see [Automatic backups](https://docs.aws.amazon.com/efs/latest/ug/awsbackup.html#automatic-backups).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [Status](shapes-1.md#status) | yes |  | Describes the status of the file system's backup policy.<br>- `ENABLED` – EFS is automatically backing up the file system.<br>- `ENABLING` – EFS is turning on automatic backups for the file system.<br>- `DISABLED` – Automatic back ups are turned off for the file system.<br>- `DISABLING` – EFS is turning off automatic backups for the file system. |

### BadRequest

- Kind: structure (error, client, HTTP 400)
- Returned if the request is malformed or contains an error such as an invalid parameter value or a missing required parameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | yes | length 1.. |  |
| `Message` | string | no |  |  |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- Returned if the source file system in a replication is encrypted but the destination file system is unencrypted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | no | length 1.. |  |
| `Message` | string | no |  |  |

### CreationInfo

- Kind: structure
- Required if the `RootDirectory` > `Path` specified does not exist. Specifies the POSIX IDs and permissions to apply to the access point's `RootDirectory` > `Path`. If the access point root directory does not exist, EFS creates it with these settings when a client connects to the access point. When specifying `CreationInfo`, you must include values for all properties.<br>Amazon EFS creates a root directory only if you have provided the CreationInfo: OwnUid, OwnGID, and permissions for the directory. If you do not provide this information, Amazon EFS does not create the root directory. If the root directory does not exist, attempts to mount using the access point will fail.<br>Important:<br>If you do not provide `CreationInfo` and the specified `RootDirectory` does not exist, attempts to mount the file system using the access point will fail.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OwnerUid` | long | yes | range 0..4294967295 | Specifies the POSIX user ID to apply to the `RootDirectory`. Accepts values from 0 to 2^32 (4294967295). |
| `OwnerGid` | long | yes | range 0..4294967295 | Specifies the POSIX group ID to apply to the `RootDirectory`. Accepts values from 0 to 2^32 (4294967295). |
| `Permissions` | string | yes | length 3..4; pattern `^[0-7]{3,4}$` | Specifies the POSIX permissions to apply to the `RootDirectory`, in the format of an octal number representing the file's mode bits. |

### DeletionMode

- Kind: enum

| Value | Description |
|---|---|
| `ALL_CONFIGURATIONS` |  |
| `LOCAL_CONFIGURATION_ONLY` |  |

### DependencyTimeout

- Kind: structure (error, server, HTTP 504)
- The service timed out trying to fulfill the request, and the client should try the call again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | yes | length 1.. |  |
| `Message` | string | no |  |  |

### Destination

- Kind: structure
- Describes the destination file system in the replication configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [ReplicationStatus](shapes-1.md#replicationstatus) | yes |  | Describes the status of the replication configuration. For more information about replication status, see [Viewing replication details](https://docs.aws.amazon.com/efs/latest/ug/awsbackup.html#restoring-backup-efsmonitoring-replication-status.html) in the Amazon EFS User Guide. |
| `FileSystemId` | string | yes | length 0..128; pattern `^(arn:aws[-a-z]*:elasticfilesystem:[0-9a-z-:]+:file-system/fs-[0-9a-f]{8,40}\|fs-[0-9a-f]{8,40})$` | The ID of the destination Amazon EFS file system. |
| `Region` | string | yes | length 1..64; pattern `^[a-z]{2,4}-((iso[a-z]{0,1}-)\|(gov-)\|(de-)){0,1}[a-z]+-{0,1}[0-9]{0,1}$` | The Amazon Web Services Region in which the destination file system is located. |
| `LastReplicatedTimestamp` | timestamp | no |  | The time when the most recent sync was successfully completed on the destination file system. Any changes to data on the source file system that occurred before this time have been successfully replicated to the destination file system. Any changes that occurred after this time might not be fully replicated. |
| `OwnerId` | string | no | length 0..14; pattern `^(\d{12})\|(\d{4}-\d{4}-\d{4})$` | ID of the Amazon Web Services account in which the destination file system resides. |
| `StatusMessage` | string | no |  | Message that provides details about the `PAUSED` or `ERRROR` state of the replication destination configuration. For more information about replication status messages, see [Viewing replication details](https://docs.aws.amazon.com/efs/latest/ug/awsbackup.html#restoring-backup-efsmonitoring-replication-status.html) in the Amazon EFS User Guide. |
| `RoleArn` | string | no | length 0..2048; pattern `^arn:(aws[a-zA-Z-]*)?:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | Amazon Resource Name (ARN) of the IAM role in the source account that allows Amazon EFS to perform replication on its behalf. This is optional for same-account replication and required for cross-account replication. |

### DestinationToCreate

- Kind: structure
- Describes the new or existing destination file system for the replication configuration.<br>- If you want to replicate to a new file system, do not specify the File System ID for the destination file system. Amazon EFS creates a new, empty file system. For One Zone storage, specify the Availability Zone to create the file system in. To use an Key Management Service key other than the default KMS key, then specify it. For more information, see [Configuring replication to new Amazon EFS file system](https://docs.aws.amazon.com/efs/latest/ug/create-replication.html) in the Amazon EFS User Guide.<br>Note:<br>After the file system is created, you cannot change the KMS key or the performance mode.<br>- If you want to replicate to an existing file system that's in the same account as the source file system, then you need to provide the ID or Amazon Resource Name (ARN) of the file system to which to replicate. The file system's replication overwrite protection must be disabled. For more information, see [Replicating to an existing file system](https://docs.aws.amazon.com/efs/latest/ug/efs-replication#replicate-existing-destination) in the Amazon EFS User Guide.<br>- If you are replicating the file system to a file system that's in a different account than the source file system (cross-account replication), you need to provide the ARN for the file system and the IAM role that allows Amazon EFS to perform replication on the destination account. The file system's replication overwrite protection must be disabled. For more information, see [Replicating across Amazon Web Services accounts](https://docs.aws.amazon.com/efs/latest/ug/cross-account-replication.html) in the Amazon EFS User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Region` | string | no | length 1..64; pattern `^[a-z]{2,4}-((iso[a-z]{0,1}-)\|(gov-)\|(de-)){0,1}[a-z]+-{0,1}[0-9]{0,1}$` | To create a file system that uses Regional storage, specify the Amazon Web Services Region in which to create the destination file system. The Region must be enabled for the Amazon Web Services account that owns the source file system. For more information, see [Managing Amazon Web Services Regions](https://docs.aws.amazon.com/general/latest/gr/rande-manage.html#rande-manage-enable) in the Amazon Web Services General Reference Reference Guide. |
| `AvailabilityZoneName` | string | no | length 1..64; pattern `^.+$` | To create a file system that uses One Zone storage, specify the name of the Availability Zone in which to create the destination file system. |
| `KmsKeyId` | string | no | length 0..2048; pattern `^([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\|mrk-[0-9a-f]{32}\|alias/[a-zA-Z0-9/_-]+\|(arn:aws[-a-z]*:kms:[a-z0-9-]+:\d{12}:((key/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})\|(key/mrk-[0-9a-f]{32})\|(alias/[a-zA-Z0-9/_-]+))))$` | Specify the Key Management Service (KMS) key that you want to use to encrypt the destination file system. If you do not specify a KMS key, Amazon EFS uses your default KMS key for Amazon EFS, `/aws/elasticfilesystem`. This ID can be in one of the following formats:<br>- Key ID - The unique identifier of the key, for example `1234abcd-12ab-34cd-56ef-1234567890ab`.<br>- ARN - The ARN for the key, for example `arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`.<br>- Key alias - A previously created display name for a key, for example `alias/projectKey1`.<br>- Key alias ARN - The ARN for a key alias, for example `arn:aws:kms:us-west-2:444455556666:alias/projectKey1`. |
| `FileSystemId` | string | no | length 0..128; pattern `^(arn:aws[-a-z]*:elasticfilesystem:[0-9a-z-:]+:file-system/fs-[0-9a-f]{8,40}\|fs-[0-9a-f]{8,40})$` | The ID or ARN of the file system to use for the destination. For cross-account replication, this must be an ARN. The file system's replication overwrite replication must be disabled. If no ID or ARN is specified, then a new file system is created.<br>Note:<br>When you initially configure replication to an existing file system, Amazon EFS writes data to or removes existing data from the destination file system to match data in the source file system. If you don't want to change data in the destination file system, then you should replicate to a new file system instead. For more information, see [https://docs.aws.amazon.com/efs/latest/ug/create-replication.html](https://docs.aws.amazon.com/efs/latest/ug/create-replication.html). |
| `RoleArn` | string | no | length 0..2048; pattern `^arn:(aws[a-zA-Z-]*)?:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | Amazon Resource Name (ARN) of the IAM role in the source account that allows Amazon EFS to perform replication on its behalf. This is optional for same-account replication and required for cross-account replication. |

### FileSystemAlreadyExists

- Kind: structure (error, client, HTTP 409)
- Returned if the file system you are trying to create already exists, with the creation token you provided.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | yes | length 1.. |  |
| `Message` | string | no |  |  |
| `FileSystemId` | string | yes | length 0..128; pattern `^(arn:aws[-a-z]*:elasticfilesystem:[0-9a-z-:]+:file-system/fs-[0-9a-f]{8,40}\|fs-[0-9a-f]{8,40})$` |  |

### FileSystemDescription

- Kind: structure
- A description of the file system.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OwnerId` | string | yes | length 0..14; pattern `^(\d{12})\|(\d{4}-\d{4}-\d{4})$` | The Amazon Web Services account that created the file system. |
| `CreationToken` | string | yes | length 1..64; pattern `^.+$` | The opaque string specified in the request. |
| `FileSystemId` | string | yes | length 0..128; pattern `^(arn:aws[-a-z]*:elasticfilesystem:[0-9a-z-:]+:file-system/fs-[0-9a-f]{8,40}\|fs-[0-9a-f]{8,40})$` | The ID of the file system, assigned by Amazon EFS. |
| `FileSystemArn` | string | no |  | The Amazon Resource Name (ARN) for the EFS file system, in the format `arn:aws:elasticfilesystem:region:account-id:file-system/file-system-id`. Example with sample data: `arn:aws:elasticfilesystem:us-west-2:1111333322228888:file-system/fs-01234567` |
| `CreationTime` | timestamp | yes |  | The time that the file system was created, in seconds (since 1970-01-01T00:00:00Z). |
| `LifeCycleState` | [LifeCycleState](shapes-1.md#lifecyclestate) | yes |  | The lifecycle phase of the file system. |
| `Name` | string | no | length 0..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | You can add tags to a file system, including a `Name` tag. For more information, see CreateFileSystem. If the file system has a `Name` tag, Amazon EFS returns the value in this field. |
| `NumberOfMountTargets` | integer | yes | range 0..; model default `0` | The current number of mount targets that the file system has. For more information, see CreateMountTarget. |
| `SizeInBytes` | [FileSystemSize](shapes-1.md#filesystemsize) | yes |  | The latest known metered size (in bytes) of data stored in the file system, in its `Value` field, and the time at which that size was determined in its `Timestamp` field. The `Timestamp` value is the integer number of seconds since 1970-01-01T00:00:00Z. The `SizeInBytes` value doesn't represent the size of a consistent snapshot of the file system, but it is eventually consistent when there are no writes to the file system. That is, `SizeInBytes` represents actual size only if the file system is not modified for a period longer than a couple of hours. Otherwise, the value is not the exact size that the file system was at any point in time. |
| `PerformanceMode` | [PerformanceMode](shapes-1.md#performancemode) | yes |  | The performance mode of the file system. |
| `Encrypted` | boolean | no |  | Specifies whether the file system is encrypted. Starting in December 2026, Amazon EFS encrypts all new file systems. |
| `KmsKeyId` | string | no | length 0..2048; pattern `^([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\|mrk-[0-9a-f]{32}\|alias/[a-zA-Z0-9/_-]+\|(arn:aws[-a-z]*:kms:[a-z0-9-]+:\d{12}:((key/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})\|(key/mrk-[0-9a-f]{32})\|(alias/[a-zA-Z0-9/_-]+))))$` | The ID of an KMS key used to protect the encrypted file system. |
| `ThroughputMode` | [ThroughputMode](shapes-1.md#throughputmode) | no |  | Displays the file system's throughput mode. For more information, see [Throughput modes](https://docs.aws.amazon.com/efs/latest/ug/performance.html#throughput-modes) in the Amazon EFS User Guide. |
| `ProvisionedThroughputInMibps` | double | no | range 1.0.. | The amount of provisioned throughput, measured in MiBps, for the file system. Valid for file systems using `ThroughputMode` set to `provisioned`. |
| `AvailabilityZoneName` | string | no | length 1..64; pattern `^.+$` | Describes the Amazon Web Services Availability Zone in which the file system is located, and is valid only for One Zone file systems. For more information, see [Using EFS storage classes](https://docs.aws.amazon.com/efs/latest/ug/storage-classes.html) in the Amazon EFS User Guide. |
| `AvailabilityZoneId` | string | no |  | The unique and consistent identifier of the Availability Zone in which the file system is located, and is valid only for One Zone file systems. For example, `use1-az1` is an Availability Zone ID for the us-east-1 Amazon Web Services Region, and it has the same location in every Amazon Web Services account. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | yes |  | The tags associated with the file system, presented as an array of `Tag` objects. |
| `FileSystemProtection` | [FileSystemProtectionDescription](shapes-1.md#filesystemprotectiondescription) | no |  | Describes the protection on the file system. |

### FileSystemInUse

- Kind: structure (error, client, HTTP 409)
- Returned if a file system has mount targets.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | yes | length 1.. |  |
| `Message` | string | no |  |  |

### FileSystemLimitExceeded

- Kind: structure (error, client, HTTP 403)
- Returned if the Amazon Web Services account has already created the maximum number of file systems allowed per account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | yes | length 1.. |  |
| `Message` | string | no |  |  |

### FileSystemNotFound

- Kind: structure (error, client, HTTP 404)
- Returned if the specified `FileSystemId` value doesn't exist in the requester's Amazon Web Services account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | yes | length 1.. |  |
| `Message` | string | no |  |  |

### FileSystemProtectionDescription

- Kind: structure
- Describes the protection on a file system.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationOverwriteProtection` | [ReplicationOverwriteProtection](shapes-1.md#replicationoverwriteprotection) | no |  | The status of the file system's replication overwrite protection.<br>- `ENABLED` – The file system cannot be used as the destination file system in a replication configuration. The file system is writeable. Replication overwrite protection is `ENABLED` by default.<br>- `DISABLED` – The file system can be used as the destination file system in a replication configuration. The file system is read-only and can only be modified by EFS replication.<br>- `REPLICATING` – The file system is being used as the destination file system in a replication configuration. The file system is read-only and is modified only by EFS replication.<br>If the replication configuration is deleted, the file system's replication overwrite protection is re-enabled, the file system becomes writeable. |

### FileSystemSize

- Kind: structure
- The latest known metered size (in bytes) of data stored in the file system, in its `Value` field, and the time at which that size was determined in its `Timestamp` field. The value doesn't represent the size of a consistent snapshot of the file system, but it is eventually consistent when there are no writes to the file system. That is, the value represents the actual size only if the file system is not modified for a period longer than a couple of hours. Otherwise, the value is not necessarily the exact size the file system was at any instant in time.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | long | yes | range 0..; model default `0` | The latest known metered size (in bytes) of data stored in the file system. |
| `Timestamp` | timestamp | no |  | The time at which the size of data, returned in the `Value` field, was determined. The value is the integer number of seconds since 1970-01-01T00:00:00Z. |
| `ValueInIA` | long | no | range 0.. | The latest known metered size (in bytes) of data stored in the Infrequent Access storage class. |
| `ValueInStandard` | long | no | range 0.. | The latest known metered size (in bytes) of data stored in the Standard storage class. |
| `ValueInArchive` | long | no | range 0.. | The latest known metered size (in bytes) of data stored in the Archive storage class. |

### IncorrectFileSystemLifeCycleState

- Kind: structure (error, client, HTTP 409)
- Returned if the file system's lifecycle state is not "available".

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | yes | length 1.. |  |
| `Message` | string | no |  |  |

### IncorrectMountTargetState

- Kind: structure (error, client, HTTP 409)
- Returned if the mount target is not in the correct state for the operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | yes | length 1.. |  |
| `Message` | string | no |  |  |

### InsufficientThroughputCapacity

- Kind: structure (error, server, HTTP 503)
- Returned if there's not enough capacity to provision additional throughput. This value might be returned when you try to create a file system in provisioned throughput mode, when you attempt to increase the provisioned throughput of an existing file system, or when you attempt to change an existing file system from Bursting Throughput to Provisioned Throughput mode. Try again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | yes | length 1.. |  |
| `Message` | string | no |  |  |

### InternalServerError

- Kind: structure (error, server, HTTP 500)
- Returned if an error occurred on the server side.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | yes | length 1.. |  |
| `Message` | string | no |  |  |

### InvalidPolicyException

- Kind: structure (error, client, HTTP 400)
- Returned if the `FileSystemPolicy` is malformed or contains an error such as a parameter value that is not valid or a missing required parameter. Returned in the case of a policy lockout safety check error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | no | length 1.. |  |
| `Message` | string | no |  |  |

### IpAddressInUse

- Kind: structure (error, client, HTTP 409)
- Returned if the request specified an IP address (`IpAddress` or `Ipv6Address`) that is already in use in the subnet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | yes | length 1.. |  |
| `Message` | string | no |  |  |

### IpAddressType

- Kind: enum

| Value | Description |
|---|---|
| `IPV4_ONLY` |  |
| `IPV6_ONLY` |  |
| `DUAL_STACK` |  |

### LifeCycleState

- Kind: enum

| Value | Description |
|---|---|
| `creating` |  |
| `available` |  |
| `updating` |  |
| `deleting` |  |
| `deleted` |  |
| `error` |  |

### LifecyclePolicy

- Kind: structure
- Describes a policy used by lifecycle management that specifies when to transition files into and out of storage classes. For more information, see [Managing file system storage](https://docs.aws.amazon.com/efs/latest/ug/lifecycle-management-efs.html).<br>Note:<br>When using the `put-lifecycle-configuration` CLI command or the `PutLifecycleConfiguration` API action, Amazon EFS requires that each `LifecyclePolicy` object have only a single transition. This means that in a request body, `LifecyclePolicies` must be structured as an array of `LifecyclePolicy` objects, one object for each transition. For more information, see the request examples in PutLifecycleConfiguration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransitionToIA` | [TransitionToIARules](shapes-1.md#transitiontoiarules) | no |  | The number of days after files were last accessed in primary storage (the Standard storage class) at which to move them to Infrequent Access (IA) storage. Metadata operations such as listing the contents of a directory don't count as file access events. |
| `TransitionToPrimaryStorageClass` | [TransitionToPrimaryStorageClassRules](shapes-1.md#transitiontoprimarystorageclassrules) | no |  | Whether to move files back to primary (Standard) storage after they are accessed in IA or Archive storage. Metadata operations such as listing the contents of a directory don't count as file access events. |
| `TransitionToArchive` | [TransitionToArchiveRules](shapes-1.md#transitiontoarchiverules) | no |  | The number of days after files were last accessed in primary storage (the Standard storage class) at which to move them to Archive storage. Metadata operations such as listing the contents of a directory don't count as file access events. |

### MountSessionEndpoint

- Kind: structure
- Describes a single endpoint that a client can use to mount an Amazon EFS file system. An endpoint includes the network address, port, and mount token for the connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityZoneId` | string | no |  | The ID of the Availability Zone in which the endpoint is located. |
| `Ipv4Address` | string | no | length 7..15; pattern `^[0-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3}$` | The IPv4 address to connect to for this endpoint. |
| `Ipv6Address` | string | no | length 3..39 | The IPv6 address to connect to for this endpoint. |
| `Port` | integer | no | model default `0` | The port to connect to for this endpoint. |
| `MountToken` | string | no | length 0..4096; sensitive | An opaque token that the client presents when it connects to this endpoint to mount the file system. Treat the mount token as a credential and keep it secret. |
| `IssuedAt` | timestamp | no |  | The time at which this endpoint was issued. |

### MountTargetConflict

- Kind: structure (error, client, HTTP 409)
- Returned if the mount target would violate one of the specified restrictions based on the file system's existing mount targets.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | yes | length 1.. |  |
| `Message` | string | no |  |  |

### MountTargetDescription

- Kind: structure
- Provides a description of a mount target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OwnerId` | string | no | length 0..14; pattern `^(\d{12})\|(\d{4}-\d{4}-\d{4})$` | Amazon Web Services account ID that owns the resource. |
| `MountTargetId` | string | yes | length 13..45; pattern `^fsmt-[0-9a-f]{8,40}$` | System-assigned mount target ID. |
| `FileSystemId` | string | yes | length 0..128; pattern `^(arn:aws[-a-z]*:elasticfilesystem:[0-9a-z-:]+:file-system/fs-[0-9a-f]{8,40}\|fs-[0-9a-f]{8,40})$` | The ID of the file system for which the mount target is intended. |
| `SubnetId` | string | yes | length 15..47; pattern `^subnet-[0-9a-f]{8,40}$` | The ID of the mount target's subnet. |
| `LifeCycleState` | [LifeCycleState](shapes-1.md#lifecyclestate) | yes |  | Lifecycle state of the mount target. |
| `IpAddress` | string | no | length 7..15; pattern `^[0-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3}$` | The IPv4 address for the mount target. |
| `Ipv6Address` | string | no | length 3..39 | The IPv6 address for the mount target. |
| `NetworkInterfaceId` | string | no |  | The ID of the network interface that Amazon EFS created when it created the mount target. |
| `AvailabilityZoneId` | string | no |  | The unique and consistent identifier of the Availability Zone that the mount target resides in. For example, `use1-az1` is an AZ ID for the us-east-1 Region and it has the same location in every Amazon Web Services account. |
| `AvailabilityZoneName` | string | no | length 1..64; pattern `^.+$` | The name of the Availability Zone in which the mount target is located. Availability Zones are independently mapped to names for each Amazon Web Services account. For example, the Availability Zone `us-east-1a` for your Amazon Web Services account might not be the same location as `us-east-1a` for another Amazon Web Services account. |
| `VpcId` | string | no |  | The virtual private cloud (VPC) ID that the mount target is configured in. |
| `StatusMessage` | string | no |  | Message that provides details about the current lifecycle state of the mount target, such as the reason a mount target is in the `error` state. This field is returned only when a message is available. |

### MountTargetNotFound

- Kind: structure (error, client, HTTP 404)
- Returned if there is no mount target with the specified ID found in the caller's Amazon Web Services account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | yes | length 1.. |  |
| `Message` | string | no |  |  |

### NetworkInterfaceLimitExceeded

- Kind: structure (error, client, HTTP 409)
- The calling account has reached the limit for elastic network interfaces for the specific Amazon Web Services Region. Either delete some network interfaces or request that the account quota be raised. For more information, see [Amazon VPC Quotas](https://docs.aws.amazon.com/vpc/latest/userguide/amazon-vpc-limits.html) in the Amazon VPC User Guide (see the Network interfaces per Region entry in the Network interfaces table).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | yes | length 1.. |  |
| `Message` | string | no |  |  |

### NetworkOrigin

- Kind: enum
- Indicates whether the client connects to the file system from within the Amazon Web Services Cloud (`AWS_NETWORK`). External network (`EXTERNAL_NETWORK`) connections are not supported.

| Value | Description |
|---|---|
| `AWS_NETWORK` |  |
| `EXTERNAL_NETWORK` |  |

### NoFreeAddressesInSubnet

- Kind: structure (error, client, HTTP 409)
- Returned no `IpAddress` or `Ipv6Address` was provided in the request and there are no free IP addresses in the specified subnet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | yes | length 1.. |  |
| `Message` | string | no |  |  |

### PerformanceMode

- Kind: enum

| Value | Description |
|---|---|
| `generalPurpose` |  |
| `maxIO` |  |

### PolicyNotFound

- Kind: structure (error, client, HTTP 404)
- Returned if the specified IAM policy or resource policy cannot be located or accessed. Depending on the action being performed, the error may also be returned if the default file system policy is in effect for the EFS file system or if no backup policy is specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | no | length 1.. |  |
| `Message` | string | no |  |  |

### PosixUser

- Kind: structure
- The full POSIX identity, including the user ID, group ID, and any secondary group IDs, on the access point that is used for all file system operations performed by NFS clients using the access point.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Uid` | long | yes | range 0..4294967295 | The POSIX user ID used for all file system operations using this access point. |
| `Gid` | long | yes | range 0..4294967295 | The POSIX group ID used for all file system operations using this access point. |
| `SecondaryGids` | list<long> | no | length 0..16 | Secondary POSIX group IDs used for all file system operations using this access point. |

### ReplicationAlreadyExists

- Kind: structure (error, client, HTTP 409)
- Returned if the file system is already included in a replication configuration.>

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | no | length 1.. |  |
| `Message` | string | no |  |  |

### ReplicationConfigurationDescription

- Kind: structure
- Describes the replication configuration for a specific file system.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceFileSystemId` | string | yes | length 0..128; pattern `^(arn:aws[-a-z]*:elasticfilesystem:[0-9a-z-:]+:file-system/fs-[0-9a-f]{8,40}\|fs-[0-9a-f]{8,40})$` | The ID of the source Amazon EFS file system that is being replicated. |
| `SourceFileSystemRegion` | string | yes | length 1..64; pattern `^[a-z]{2,4}-((iso[a-z]{0,1}-)\|(gov-)\|(de-)){0,1}[a-z]+-{0,1}[0-9]{0,1}$` | The Amazon Web Services Region in which the source EFS file system is located. |
| `SourceFileSystemArn` | string | yes |  | The Amazon Resource Name (ARN) of the current source file system in the replication configuration. |
| `OriginalSourceFileSystemArn` | string | yes |  | The Amazon Resource Name (ARN) of the original source EFS file system in the replication configuration. |
| `CreationTime` | timestamp | yes |  | Describes when the replication configuration was created. |
| `Destinations` | list<[Destination](shapes-1.md#destination)> | yes |  | An array of destination objects. Only one destination object is supported. |
| `SourceFileSystemOwnerId` | string | no | length 0..14; pattern `^(\d{12})\|(\d{4}-\d{4}-\d{4})$` | ID of the Amazon Web Services account in which the source file system resides. |

### ReplicationNotFound

- Kind: structure (error, client, HTTP 404)
- Returned if the specified file system does not have a replication configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | no | length 1.. | ReplicationNotFound |
| `Message` | string | no |  |  |

### ReplicationOverwriteProtection

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |
| `REPLICATING` |  |

### ReplicationStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `ENABLING` |  |
| `DELETING` |  |
| `ERROR` |  |
| `PAUSED` |  |
| `PAUSING` |  |

### Resource

- Kind: enum
- An EFS resource, for example a file system or a mount target.

| Value | Description |
|---|---|
| `FILE_SYSTEM` |  |
| `MOUNT_TARGET` |  |

### ResourceIdPreference

- Kind: structure
- Describes the resource type and its ID preference for the user's Amazon Web Services account, in the current Amazon Web Services Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceIdType` | [ResourceIdType](shapes-1.md#resourceidtype) | no |  | Identifies the EFS resource ID preference, either `LONG_ID` (17 characters) or `SHORT_ID` (8 characters). |
| `Resources` | list<[Resource](shapes-1.md#resource)> | no |  | Identifies the Amazon EFS resources to which the ID preference setting applies, `FILE_SYSTEM` and `MOUNT_TARGET`. |

### ResourceIdType

- Kind: enum
- A preference indicating a choice to use 63bit/32bit IDs for all applicable resources.

| Value | Description |
|---|---|
| `LONG_ID` |  |
| `SHORT_ID` |  |

### RootDirectory

- Kind: structure
- Specifies the directory on the Amazon EFS file system that the access point provides access to. The access point exposes the specified file system path as the root directory of your file system to applications using the access point. NFS clients using the access point can only access data in the access point's `RootDirectory` and its subdirectories.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Path` | string | no | length 1..100; pattern `` ^(\/\|(\/(?!\.)+[^$#<>;`\|&?{}^*/\n]+){1,4})$ `` | Specifies the path on the EFS file system to expose as the root directory to NFS clients using the access point to access the EFS file system. A path can have up to four subdirectories. If the specified path does not exist, you are required to provide the `CreationInfo`. |
| `CreationInfo` | [CreationInfo](shapes-1.md#creationinfo) | no |  | (Optional) Specifies the POSIX IDs and permissions to apply to the access point's `RootDirectory`. If the `RootDirectory` > `Path` specified does not exist, EFS creates the root directory using the `CreationInfo` settings when a client connects to an access point. When specifying the `CreationInfo`, you must provide values for all properties.<br>Important:<br>If you do not provide `CreationInfo` and the specified `RootDirectory` > `Path` does not exist, attempts to mount the file system using the access point will fail. |

### SecurityGroupLimitExceeded

- Kind: structure (error, client, HTTP 400)
- Returned if the number of `SecurityGroups` specified in the request is greater than the limit, which is based on account quota. Either delete some security groups or request that the account quota be raised. For more information, see [Amazon VPC Quotas](https://docs.aws.amazon.com/vpc/latest/userguide/amazon-vpc-limits.html) in the Amazon VPC User Guide (see the Security Groups table).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | yes | length 1.. |  |
| `Message` | string | no |  |  |

### SecurityGroupNotFound

- Kind: structure (error, client, HTTP 400)
- Returned if one of the specified security groups doesn't exist in the subnet's virtual private cloud (VPC).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | yes | length 1.. |  |
| `Message` | string | no |  |  |

### Status

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `ENABLING` |  |
| `DISABLED` |  |
| `DISABLING` |  |

### SubnetNotFound

- Kind: structure (error, client, HTTP 400)
- Returned if there is no subnet with ID `SubnetId` provided in the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | yes | length 1.. |  |
| `Message` | string | no |  |  |

### Tag

- Kind: structure
- A tag is a key-value pair. Allowed characters are letters, white space, and numbers that can be represented in UTF-8, and the following characters:`+ - = . _ : /`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]+)$` | The tag key (String). The key can't start with `aws:`. |
| `Value` | string | yes | length 0..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The value of the tag key. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- Returned when the `CreateAccessPoint` API action is called too quickly and the number of Access Points on the file system is nearing the [limit of 120](https://docs.aws.amazon.com/efs/latest/ug/limits.html#limits-efs-resources-per-account-per-region).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | no | length 1.. |  |
| `Message` | string | no |  |  |

### ThroughputLimitExceeded

- Kind: structure (error, client, HTTP 400)
- Returned if the throughput mode or amount of provisioned throughput can't be changed because the throughput limit of 1024 MiB/s has been reached.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | yes | length 1.. |  |
| `Message` | string | no |  |  |

### ThroughputMode

- Kind: enum

| Value | Description |
|---|---|
| `bursting` |  |
| `provisioned` |  |
| `elastic` |  |

### TooManyRequests

- Kind: structure (error, client, HTTP 429)
- Returned if you don’t wait at least 24 hours before either changing the throughput mode, or decreasing the Provisioned Throughput value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | yes | length 1.. |  |
| `Message` | string | no |  |  |

### TransitionToArchiveRules

- Kind: enum

| Value | Description |
|---|---|
| `AFTER_1_DAY` |  |
| `AFTER_7_DAYS` |  |
| `AFTER_14_DAYS` |  |
| `AFTER_30_DAYS` |  |
| `AFTER_60_DAYS` |  |
| `AFTER_90_DAYS` |  |
| `AFTER_180_DAYS` |  |
| `AFTER_270_DAYS` |  |
| `AFTER_365_DAYS` |  |

### TransitionToIARules

- Kind: enum

| Value | Description |
|---|---|
| `AFTER_7_DAYS` |  |
| `AFTER_14_DAYS` |  |
| `AFTER_30_DAYS` |  |
| `AFTER_60_DAYS` |  |
| `AFTER_90_DAYS` |  |
| `AFTER_1_DAY` |  |
| `AFTER_180_DAYS` |  |
| `AFTER_270_DAYS` |  |
| `AFTER_365_DAYS` |  |

### TransitionToPrimaryStorageClassRules

- Kind: enum

| Value | Description |
|---|---|
| `AFTER_1_ACCESS` |  |

### UnsupportedAvailabilityZone

- Kind: structure (error, client, HTTP 400)
- Returned if the requested Amazon EFS functionality is not available in the specified Availability Zone.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | yes | length 1.. |  |
| `Message` | string | no |  |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- Returned if the Backup service is not available in the Amazon Web Services Region in which the request was made.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | yes | length 1.. |  |
| `Message` | string | no |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/efs/service/2015-02-01/efs-2015-02-01.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
