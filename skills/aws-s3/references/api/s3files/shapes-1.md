---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/s3files/service/2025-05-05/s3files-2025-05-05.json
---

# Amazon S3 Files data types (s3files)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `s3files`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/s3files/service/2025-05-05/s3files-2025-05-05.json#L1558-L1574 (shape `ImportTrigger`, lines 1558-1574 of the model file, verbatim):

```json
    "com.amazonaws.s3files#ImportTrigger": {
      "type": "enum",
      "members": {
        "ON_DIRECTORY_FIRST_ACCESS": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "ON_DIRECTORY_FIRST_ACCESS"
          }
        },
        "ON_FILE_ACCESS": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "ON_FILE_ACCESS"
          }
        }
      }
    },
```

## Options / Props

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The request conflicts with the current state of the resource. This can occur when trying to create a resource that already exists or delete a resource that is in use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `errorCode` | string | yes | length 1.. | The error code associated with the exception. |
| `message` | string | no |  |  |
| `resourceId` | string | no |  | The identifier of the resource that caused the conflict. |
| `resourceType` | string | no |  | The type of the resource that caused the conflict. |

### CreationPermissions

- Kind: structure
- Specifies the permissions to set on newly created directories within the file system.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ownerUid` | long | yes | range 0..4294967295 | The POSIX user ID to assign to newly created directories. |
| `ownerGid` | long | yes | range 0..4294967295 | The POSIX group ID to assign to newly created directories. |
| `permissions` | string | yes | length 3..4; pattern `^[0-7]{3,4}$` | The octal permissions to assign to newly created directories. |

### ExpirationDataRule

- Kind: structure
- Specifies a rule that controls when cached data expires from the file system based on last access time.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `daysAfterLastAccess` | integer | yes | range 1..365 | The number of days after last access before cached data expires from the file system. |

### ImportDataRule

- Kind: structure
- Specifies a rule that controls how data is imported from S3 into the file system.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `prefix` | string | yes | pattern `^(\|.*/)$` | The S3 key prefix that scopes this import rule. Only objects with keys beginning with this prefix are subject to the rule. |
| `trigger` | [ImportTrigger](shapes-1.md#importtrigger) | yes |  | The event that triggers data import. Valid values are `ON_DIRECTORY_FIRST_ACCESS` (import when a directory is first accessed) and `ON_FILE_ACCESS` (import when a file is accessed). |
| `sizeLessThan` | long | yes | range 0..52673613135872 | The upper size limit in bytes for this import rule. Only objects with a size strictly less than this value will have data imported into the file system. |

### ImportTrigger

- Kind: enum

| Value | Description |
|---|---|
| `ON_DIRECTORY_FIRST_ACCESS` |  |
| `ON_FILE_ACCESS` |  |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An internal server error occurred. Retry your request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `errorCode` | string | yes | length 1.. | The error code associated with the exception. |
| `message` | string | no |  |  |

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
| `available` |  |
| `creating` |  |
| `deleting` |  |
| `deleted` |  |
| `error` |  |
| `updating` |  |
| `misconfigured` |  |

### ListAccessPointsDescription

- Kind: structure
- Contains information about an S3 File System Access Point returned in list operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accessPointArn` | string | yes | length ..256; pattern `^arn:aws[-a-z]*:s3files:[0-9a-z-:]+:file-system/fs-[0-9a-f]{17,40}/access-point/fsap-[0-9a-f]{17,40}$` | The Amazon Resource Name (ARN) of the access point. |
| `accessPointId` | string | yes | length ..256; pattern `^(arn:aws[-a-z]*:s3files:[0-9a-z-:]+:file-system/fs-[0-9a-f]{17,40}/access-point/fsap-[0-9a-f]{17,40}\|fsap-[0-9a-f]{17,40})$` | The ID of the access point. |
| `fileSystemId` | string | yes | length ..128; pattern `^(arn:aws[-a-z]*:s3files:[0-9a-z-:]+:file-system/fs-[0-9a-f]{17,40}\|fs-[0-9a-f]{17,40})$` | The ID of the S3 File System. |
| `status` | [LifeCycleState](shapes-1.md#lifecyclestate) | yes |  | The current status of the access point. |
| `ownerId` | string | yes | length ..12; pattern `^(\d{12})\|(\d{4}-{4}-\d{4})$` | The Amazon Web Services account ID of the access point owner. |
| `posixUser` | [PosixUser](shapes-1.md#posixuser) | no |  | The POSIX identity configured for this access point. |
| `rootDirectory` | [RootDirectory](shapes-1.md#rootdirectory) | no |  | The root directory configuration for this access point. |
| `name` | string | no | length ..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The name of the access point. |

### ListFileSystemsDescription

- Kind: structure
- Contains information about an S3 File System returned in list operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `creationTime` | timestamp | yes |  | The time when the file system was created. |
| `fileSystemArn` | string | yes | pattern `^(arn:aws[-a-z]*:s3files:[0-9a-z-:]+:file-system/fs-[0-9a-f]{17,40})$` | The Amazon Resource Name (ARN) of the file system. |
| `fileSystemId` | string | yes | length ..128; pattern `^(arn:aws[-a-z]*:s3files:[0-9a-z-:]+:file-system/fs-[0-9a-f]{17,40}\|fs-[0-9a-f]{17,40})$` | The ID of the file system. |
| `name` | string | no | length ..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The name of the file system. |
| `bucket` | string | yes | pattern `^(arn:aws[a-zA-Z0-9-]*:s3:::.+)$` | The Amazon Resource Name (ARN) of the S3 bucket. |
| `status` | [LifeCycleState](shapes-1.md#lifecyclestate) | yes |  | The current status of the file system. |
| `statusMessage` | string | no |  | Additional information about the file system status. |
| `roleArn` | string | yes | length ..2048; pattern `^arn:(aws[a-zA-Z-]*)?:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the IAM role used for S3 access. |
| `ownerId` | string | yes | length ..12; pattern `^(\d{12})\|(\d{4}-{4}-\d{4})$` | The Amazon Web Services account ID of the file system owner. |

### ListMountTargetsDescription

- Kind: structure
- Contains information about a mount target returned in list operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `availabilityZoneId` | string | no |  | The Availability Zone ID where the mount target is located. |
| `fileSystemId` | string | no | length ..128; pattern `^(arn:aws[-a-z]*:s3files:[0-9a-z-:]+:file-system/fs-[0-9a-f]{17,40}\|fs-[0-9a-f]{17,40})$` | The ID of the S3 File System. |
| `ipv4Address` | string | no | length 7..15; pattern `^[0-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3}$` | The IPv4 address of the mount target. |
| `ipv6Address` | string | no | length 3..39 | The IPv6 address of the mount target. |
| `status` | [LifeCycleState](shapes-1.md#lifecyclestate) | no |  | The current status of the mount target. |
| `statusMessage` | string | no |  | Additional information about the mount target status. |
| `mountTargetId` | string | yes | length 22..45; pattern `^fsmt-[0-9a-f]{17,40}$` | The ID of the mount target. |
| `networkInterfaceId` | string | no |  | The ID of the network interface associated with the mount target. |
| `ownerId` | string | yes | length ..12; pattern `^(\d{12})\|(\d{4}-{4}-\d{4})$` | The Amazon Web Services account ID of the mount target owner. |
| `subnetId` | string | yes | length 15..47; pattern `^subnet-[0-9a-f]{8,40}$` | The ID of the subnet where the mount target is located. |
| `vpcId` | string | no |  | The ID of the VPC where the mount target is located. |

### MountSessionEndpoint

- Kind: structure
- Describes a single endpoint that a client can use to mount an S3 File System. An endpoint includes the network address, port, and mount token for the connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `availabilityZoneId` | string | no |  | The ID of the Availability Zone in which the endpoint is located. |
| `ipv4Address` | string | no | length 7..15; pattern `^[0-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3}$` | The IPv4 address to connect to for this endpoint. |
| `ipv6Address` | string | no | length 3..39 | The IPv6 address to connect to for this endpoint. |
| `port` | integer | no |  | The port to connect to for this endpoint. |
| `mountToken` | string | no | length ..4096; sensitive | An opaque token that the client presents when it connects to this endpoint to mount the file system. Treat the mount token as a credential and keep it secret. |
| `issuedAt` | timestamp | no |  | The time at which this endpoint was issued. |

### NetworkOrigin

- Kind: enum
- Indicates whether the client connects to the file system from within the Amazon Web Services Cloud (`AWS_NETWORK`). External network (`EXTERNAL_NETWORK`) connections are not supported.

| Value | Description |
|---|---|
| `AWS_NETWORK` |  |
| `EXTERNAL_NETWORK` |  |

### PosixUser

- Kind: structure
- Specifies the POSIX identity with uid, gid, and secondary group IDs for user enforcement.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `uid` | long | yes | range 0..4294967295 | The POSIX user ID. |
| `gid` | long | yes | range 0..4294967295 | The POSIX group ID. |
| `secondaryGids` | list<long> | no | length 0..16 | An array of secondary POSIX group IDs. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified resource was not found. Verify that the resource exists and that you have permission to access it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `errorCode` | string | yes | length 1.. | The error code associated with the exception. |
| `message` | string | no |  |  |

### RootDirectory

- Kind: structure
- Specifies the root directory path and optional creation permissions for newly created directories.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `path` | string | no | length 1..100; pattern `` ^(\/\|(\/(?!\.)+[^$#<>;;`\|&?{}^*/\n]+){1,4})$ `` | The path to use as the root directory for the access point. |
| `creationPermissions` | [CreationPermissions](shapes-1.md#creationpermissions) | no |  | The permissions to set on newly created directories. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- The request would exceed a service quota. Review your service quotas and either delete resources or request a quota increase.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `errorCode` | string | yes | length 1.. | The error code associated with the exception. |
| `message` | string | no |  |  |

### Tag

- Kind: structure
- A key-value pair for resource tagging.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]+)$` | The tag key. The key can't start with `aws:`. |
| `value` | string | yes | length ..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The tag value. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was throttled. Retry your request using exponential backoff.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `errorCode` | string | yes | length 1.. | The error code associated with the exception. |
| `message` | string | no |  |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The input parameters are not valid. Check the parameter values and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `errorCode` | string | yes | length 1.. | The error code associated with the exception. |
| `message` | string | no |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/s3files/service/2025-05-05/s3files-2025-05-05.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
