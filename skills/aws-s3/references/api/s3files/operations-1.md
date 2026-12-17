---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3files/service/2025-05-05/s3files-2025-05-05.json
---

# Amazon S3 Files operations (s3files)

## Signature / Usage

Operations of `s3files` (sdkId `S3Files`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateAccessPoint`, built from the `smithy.api#http` trait; no values or body.

```http
PUT /access-points HTTP/1.1
```

## Options / Props

### `CreateAccessPoint`

- Creates an S3 File System Access Point for application-specific access with POSIX user identity and root directory enforcement. Access points provide a way to manage access to shared datasets in multi-tenant scenarios.
- HTTP: `PUT /access-points` (success 200)
- CLI: `aws s3files create-access-point`
- boto3: `create_access_point` (client `s3files`)
- IAM actions: `s3files:CreateAccessPoint`, `s3files:TagResource`
- Idempotent

Request (`CreateAccessPointRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientToken` | string | body | no | length 1..64; pattern `^(.+)$` | A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token matches a previous request, Amazon Web Services ignores the request, but does not return an error. |
| `tags` | list<[Tag](shapes-1.md#tag)> | body | no | length 1..50 | An array of key-value pairs to apply to the access point for resource tagging. |
| `fileSystemId` | string | body | yes | length ..128; pattern `^(arn:aws[-a-z]*:s3files:[0-9a-z-:]+:file-system/fs-[0-9a-f]{17,40}\|fs-[0-9a-f]{17,40})$` | The ID or Amazon Resource Name (ARN) of the S3 File System. |
| `posixUser` | [PosixUser](shapes-1.md#posixuser) | body | no |  | The POSIX identity with uid, gid, and secondary group IDs for user enforcement when accessing the file system through this access point. |
| `rootDirectory` | [RootDirectory](shapes-1.md#rootdirectory) | body | no |  | The root directory path for the access point, with optional creation permissions for newly created directories. |

Response (`CreateAccessPointResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `accessPointArn` | string | body | length ..256; pattern `^arn:aws[-a-z]*:s3files:[0-9a-z-:]+:file-system/fs-[0-9a-f]{17,40}/access-point/fsap-[0-9a-f]{17,40}$` | The Amazon Resource Name (ARN) of the access point. |
| `accessPointId` | string | body | length ..256; pattern `^(arn:aws[-a-z]*:s3files:[0-9a-z-:]+:file-system/fs-[0-9a-f]{17,40}/access-point/fsap-[0-9a-f]{17,40}\|fsap-[0-9a-f]{17,40})$` | The ID of the access point. |
| `clientToken` | string | body | length 1..64; pattern `^(.+)$` | The client token that was provided in the request. |
| `fileSystemId` | string | body | length ..128; pattern `^(arn:aws[-a-z]*:s3files:[0-9a-z-:]+:file-system/fs-[0-9a-f]{17,40}\|fs-[0-9a-f]{17,40})$` | The ID of the S3 File System. |
| `status` | [LifeCycleState](shapes-1.md#lifecyclestate) | body |  | The current status of the access point. |
| `ownerId` | string | body | length ..12; pattern `^(\d{12})\|(\d{4}-{4}-\d{4})$` | The Amazon Web Services account ID of the access point owner. |
| `posixUser` | [PosixUser](shapes-1.md#posixuser) | body |  | The POSIX identity configured for this access point. |
| `rootDirectory` | [RootDirectory](shapes-1.md#rootdirectory) | body |  | The root directory configuration for this access point. |
| `tags` | list<[Tag](shapes-1.md#tag)> | body | length 1..50 | The tags associated with the access point. |
| `name` | string | body | length ..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The name of the access point. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateFileSystem`

- Creates an S3 File System resource scoped to a bucket or prefix within a bucket, enabling file system access to S3 data. To create a file system, you need an S3 bucket and an IAM role that grants the service permission to access the bucket.
- HTTP: `PUT /file-systems` (success 201)
- CLI: `aws s3files create-file-system`
- boto3: `create_file_system` (client `s3files`)
- IAM actions: `s3files:CreateFileSystem`, `s3files:TagResource`, `iam:PassRole`
- Idempotent

Request (`CreateFileSystemRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `bucket` | string | body | yes | pattern `^(arn:aws[a-zA-Z0-9-]*:s3:::.+)$` | The Amazon Resource Name (ARN) of the S3 bucket that will be accessible through the file system. The bucket must exist and be in the same Amazon Web Services Region as the file system. |
| `prefix` | string | body | no | length 0..1024; pattern `^(\|.*/)$` | An optional prefix within the S3 bucket to scope the file system access. If specified, the file system provides access only to objects with keys that begin with this prefix. If not specified, the file system provides access to the entire bucket. |
| `clientToken` | string | body | no | length 1..64; pattern `^(.+)$` | A unique, case-sensitive identifier that you provide to ensure idempotent creation. Up to 64 ASCII characters are allowed. If you don't specify a client token, the Amazon Web Services SDK automatically generates one. |
| `kmsKeyId` | string | body | no | length ..2048; pattern `^([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\|mrk-[0-9a-f]{32}\|alias/[a-zA-Z0-9/_-]+\|(arn:aws[-a-z]*:kms:[a-z0-9-]+:\d{12}:((key/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})\|(key/mrk-[0-9a-f]{32})\|(alias/[a-zA-Z0-9/_-]+))))$` | The ARN, key ID, or alias of the KMS key to use for encryption. If not specified, the service uses a service-owned key for encryption. You can specify a KMS key using the following formats: key ID, ARN, key alias, or key alias ARN. If you use `KmsKeyId`, the file system will be encrypted. |
| `roleArn` | string | body | yes | length ..2048; pattern `^arn:(aws[a-zA-Z-]*)?:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the IAM role that grants the S3 Files service permission to read and write data between the file system and the S3 bucket. This role must have the necessary permissions to access the specified bucket and prefix. |
| `tags` | list<[Tag](shapes-1.md#tag)> | body | no | length 1..50 | An array of key-value pairs to apply as tags to the file system resource. Each tag is a user-defined key-value pair. You can use tags to categorize and manage your file systems. Each key must be unique for the resource. |
| `acceptBucketWarning` | boolean | body | no |  | Set to true to acknowledge and accept any warnings about the bucket configuration. If not specified, the operation may fail if there are bucket configuration warnings. |

Response (`CreateFileSystemResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `creationTime` | timestamp | body |  | The time when the file system was created, in seconds since 1970-01-01T00:00:00Z (Unix epoch time). |
| `fileSystemArn` | string | body | pattern `^(arn:aws[-a-z]*:s3files:[0-9a-z-:]+:file-system/fs-[0-9a-f]{17,40})$` | The ARN for the S3 file system, in the format `arn:aws:s3files:region:account-id:file-system/file-system-id`. |
| `fileSystemId` | string | body | length ..128; pattern `^(arn:aws[-a-z]*:s3files:[0-9a-z-:]+:file-system/fs-[0-9a-f]{17,40}\|fs-[0-9a-f]{17,40})$` | The ID of the file system, assigned by S3 Files. This ID is used to reference the file system in subsequent API calls. |
| `bucket` | string | body | pattern `^(arn:aws[a-zA-Z0-9-]*:s3:::.+)$` | The Amazon Resource Name (ARN) of the S3 bucket associated with the file system. |
| `prefix` | string | body | model default `""` | The prefix within the S3 bucket that scopes the file system access. |
| `clientToken` | string | body | length 1..64; pattern `^(.+)$` | The client token used for idempotency. |
| `kmsKeyId` | string | body | length ..2048; pattern `^([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\|mrk-[0-9a-f]{32}\|alias/[a-zA-Z0-9/_-]+\|(arn:aws[-a-z]*:kms:[a-z0-9-]+:\d{12}:((key/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})\|(key/mrk-[0-9a-f]{32})\|(alias/[a-zA-Z0-9/_-]+))))$` | The ARN or alias of the KMS key used for encryption. |
| `status` | [LifeCycleState](shapes-1.md#lifecyclestate) | body |  | The lifecycle state of the file system. Valid values are: `AVAILABLE` (the file system is available for use), `CREATING` (the file system is being created), `DELETING` (the file system is being deleted), `DELETED` (the file system has been deleted), `ERROR` (the file system is in an error state), `MISCONFIGURED` (the file system has a misconfiguration), or `UPDATING` (the file system is being updated). |
| `statusMessage` | string | body |  | Additional information about the file system status. This field provides more details when the status is `ERROR`, or during state transitions. |
| `roleArn` | string | body | length ..2048; pattern `^arn:(aws[a-zA-Z-]*)?:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the IAM role used for S3 access. |
| `ownerId` | string | body | length ..12; pattern `^(\d{12})\|(\d{4}-{4}-\d{4})$` | The Amazon Web Services account ID of the file system owner. |
| `tags` | list<[Tag](shapes-1.md#tag)> | body | length 1..50 | The tags associated with the file system. |
| `name` | string | body | length ..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The name of the file system, derived from the `Name` tag if present. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateMountSession`

- Creates a mount session for an S3 File System and returns a set of endpoints that you can use to mount the file system. Each endpoint includes an IP address, a port, and a mount token that a client presents when it connects to the endpoint.
- HTTP: `POST /file-systems/{fileSystemId}/mount-sessions` (success 200)
- CLI: `aws s3files create-mount-session`
- boto3: `create_mount_session` (client `s3files`)
- IAM actions: not listed in the Service Authorization Reference

Request (`CreateMountSessionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `fileSystemId` | string | uri | yes | length ..128; pattern `^(arn:aws[-a-z]*:s3files:[0-9a-z-:]+:file-system/fs-[0-9a-f]{17,40}\|fs-[0-9a-f]{17,40})$` | The ID of the S3 File System for which to create the mount session. |
| `preferredAvailabilityZoneId` | string | body | no |  | The ID of the Availability Zone (for example, `use1-az1`) in which you prefer the returned endpoints to be located. The Availability Zone must be in the same Amazon Web Services Region as the file system. This preference is best effort: if an endpoint in the preferred Availability Zone isn't available, endpoints in another Availability Zone are returned instead of failing the request. If you don't specify a value, endpoints are returned without an Availability Zone preference. |
| `networkOrigin` | [NetworkOrigin](shapes-1.md#networkorigin) | body | no |  | Indicates whether the client connects to the file system from within the Amazon Web Services Cloud (`AWS_NETWORK`). External network (`EXTERNAL_NETWORK`) connections are not supported. |

Response (`CreateMountSessionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `fileSystemId` | string | body | length ..128; pattern `^(arn:aws[-a-z]*:s3files:[0-9a-z-:]+:file-system/fs-[0-9a-f]{17,40}\|fs-[0-9a-f]{17,40})$` | The ID of the S3 File System that the mount session applies to. |
| `preferredAvailabilityZoneId` | string | body |  | The ID of the preferred Availability Zone that was specified in the request, if any. The Availability Zone of an individual endpoint can differ from this value. |
| `endpoints` | list<[MountSessionEndpoint](shapes-1.md#mountsessionendpoint)> | body |  | The endpoints that you can use to mount the file system. Each endpoint includes an IP address, a port, and a mount token. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateMountTarget`

- Creates a mount target resource as an endpoint for mounting the S3 File System from compute resources in a specific Availability Zone and VPC. Mount targets provide network access to the file system.
- HTTP: `PUT /mount-targets` (success 200)
- CLI: `aws s3files create-mount-target`
- boto3: `create_mount_target` (client `s3files`)
- IAM actions: `s3files:CreateMountTarget`
- Idempotent

Request (`CreateMountTargetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `fileSystemId` | string | body | yes | length ..128; pattern `^(arn:aws[-a-z]*:s3files:[0-9a-z-:]+:file-system/fs-[0-9a-f]{17,40}\|fs-[0-9a-f]{17,40})$` | The ID or Amazon Resource Name (ARN) of the S3 File System to create the mount target for. |
| `subnetId` | string | body | yes | length 15..47; pattern `^subnet-[0-9a-f]{8,40}$` | The ID of the subnet where the mount target will be created. The subnet must be in the same Amazon Web Services Region as the file system. For file systems with regional availability, you can create mount targets in any subnet within the Region. The subnet determines the Availability Zone where the mount target will be located. |
| `ipv4Address` | string | body | no | length 7..15; pattern `^[0-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3}$` | A specific IPv4 address to assign to the mount target. If not specified and the IP address type supports IPv4, an address is automatically assigned from the subnet's available IPv4 address range. The address must be within the subnet's CIDR block and not already in use. |
| `ipv6Address` | string | body | no | length 3..39 | A specific IPv6 address to assign to the mount target. If not specified and the IP address type supports IPv6, an address is automatically assigned from the subnet's available IPv6 address range. The address must be within the subnet's IPv6 CIDR block and not already in use. |
| `ipAddressType` | [IpAddressType](shapes-1.md#ipaddresstype) | body | no |  | The IP address type for the mount target. If not specified, `IPV4_ONLY` is used. The IP address type must match the IP configuration of the specified subnet. |
| `securityGroups` | list<string> | body | no | length ..100 | An array of VPC security group IDs to associate with the mount target's network interface. These security groups control network access to the mount target. If not specified, the default security group for the subnet's VPC is used. All security groups must belong to the same VPC as the subnet. |

Response (`CreateMountTargetResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `availabilityZoneId` | string | body |  | The unique and consistent identifier of the Availability Zone where the mount target is located. For example, `use1-az1` is an Availability Zone ID for the `us-east-1` Amazon Web Services Region, and it has the same location in every Amazon Web Services account. |
| `ownerId` | string | body | length ..12; pattern `^(\d{12})\|(\d{4}-{4}-\d{4})$` | The Amazon Web Services account ID of the mount target owner. |
| `mountTargetId` | string | body | length 22..45; pattern `^fsmt-[0-9a-f]{17,40}$` | The ID of the mount target, assigned by S3 Files. This ID is used to reference the mount target in subsequent API calls. |
| `fileSystemId` | string | body | length ..128; pattern `^(arn:aws[-a-z]*:s3files:[0-9a-z-:]+:file-system/fs-[0-9a-f]{17,40}\|fs-[0-9a-f]{17,40})$` | The ID of the S3 File System associated with the mount target. |
| `subnetId` | string | body | length 15..47; pattern `^subnet-[0-9a-f]{8,40}$` | The ID of the subnet where the mount target is located. |
| `ipv4Address` | string | body | length 7..15; pattern `^[0-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3}$` | The IPv4 address assigned to the mount target. |
| `ipv6Address` | string | body | length 3..39 | The IPv6 address assigned to the mount target. |
| `networkInterfaceId` | string | body |  | The ID of the network interface that S3 Files created when it created the mount target. This network interface is managed by the service. |
| `vpcId` | string | body |  | The ID of the VPC where the mount target is located. |
| `securityGroups` | list<string> | body | length ..100 | The security groups associated with the mount target's network interface. |
| `status` | [LifeCycleState](shapes-1.md#lifecyclestate) | body |  | The lifecycle state of the mount target. Valid values are: `AVAILABLE` (the mount target is available for use), `CREATING` (the mount target is being created), `DELETING` (the mount target is being deleted), `DELETED` (the mount target has been deleted), or `ERROR` (the mount target is in an error state), or `UPDATING` (the mount target is being updated). |
| `statusMessage` | string | body |  | Additional information about the mount target status. This field provides more details when the status is `ERROR`, or during state transitions. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteAccessPoint`

- Deletes an S3 File System Access Point. This operation is irreversible.
- HTTP: `DELETE /access-points/{accessPointId}` (success 204)
- CLI: `aws s3files delete-access-point`
- boto3: `delete_access_point` (client `s3files`)
- IAM actions: `s3files:DeleteAccessPoint`
- Idempotent

Request (`DeleteAccessPointRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accessPointId` | string | uri | yes | length ..256; pattern `^(arn:aws[-a-z]*:s3files:[0-9a-z-:]+:file-system/fs-[0-9a-f]{17,40}/access-point/fsap-[0-9a-f]{17,40}\|fsap-[0-9a-f]{17,40})$` | The ID or Amazon Resource Name (ARN) of the access point to delete. |

Response: none

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteFileSystem`

- Deletes an S3 File System. You can optionally force deletion of a file system that has pending export data.
- HTTP: `DELETE /file-systems/{fileSystemId}` (success 204)
- CLI: `aws s3files delete-file-system`
- boto3: `delete_file_system` (client `s3files`)
- IAM actions: `s3files:DeleteFileSystem`
- Idempotent

Request (`DeleteFileSystemRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `fileSystemId` | string | uri | yes | length ..128; pattern `^(arn:aws[-a-z]*:s3files:[0-9a-z-:]+:file-system/fs-[0-9a-f]{17,40}\|fs-[0-9a-f]{17,40})$` | The ID or Amazon Resource Name (ARN) of the S3 File System to delete. |
| `forceDelete` | boolean | query `forceDelete` | no |  | If true, allows deletion of a file system that contains data pending export to S3. If false (the default), the deletion will fail if there is data that has not yet been exported to the S3 bucket. Use this parameter with caution as it may result in data loss. |

Response: none

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteFileSystemPolicy`

- Deletes the IAM resource policy of an S3 File System.
- HTTP: `DELETE /file-systems/{fileSystemId}/policy` (success 204)
- CLI: `aws s3files delete-file-system-policy`
- boto3: `delete_file_system_policy` (client `s3files`)
- IAM actions: `s3files:DeleteFileSystemPolicy`
- Idempotent

Request (`DeleteFileSystemPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `fileSystemId` | string | uri | yes | length ..128; pattern `^(arn:aws[-a-z]*:s3files:[0-9a-z-:]+:file-system/fs-[0-9a-f]{17,40}\|fs-[0-9a-f]{17,40})$` | The ID or Amazon Resource Name (ARN) of the S3 File System whose resource policy to delete. |

Response: none

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteMountTarget`

- Deletes the specified mount target. This operation is irreversible.
- HTTP: `DELETE /mount-targets/{mountTargetId}` (success 204)
- CLI: `aws s3files delete-mount-target`
- boto3: `delete_mount_target` (client `s3files`)
- IAM actions: `s3files:DeleteMountTarget`
- Idempotent

Request (`DeleteMountTargetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `mountTargetId` | string | uri | yes | length 22..45; pattern `^fsmt-[0-9a-f]{17,40}$` | The ID of the mount target to delete. |

Response: none

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetAccessPoint`

- Returns resource information for an S3 File System Access Point.
- HTTP: `GET /access-points/{accessPointId}` (success 200)
- CLI: `aws s3files get-access-point`
- boto3: `get_access_point` (client `s3files`)
- IAM actions: `s3files:GetAccessPoint`
- Read-only

Request (`GetAccessPointRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accessPointId` | string | uri | yes | length ..256; pattern `^(arn:aws[-a-z]*:s3files:[0-9a-z-:]+:file-system/fs-[0-9a-f]{17,40}/access-point/fsap-[0-9a-f]{17,40}\|fsap-[0-9a-f]{17,40})$` | The ID or Amazon Resource Name (ARN) of the access point to retrieve information for. |

Response (`GetAccessPointResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `accessPointArn` | string | body | length ..256; pattern `^arn:aws[-a-z]*:s3files:[0-9a-z-:]+:file-system/fs-[0-9a-f]{17,40}/access-point/fsap-[0-9a-f]{17,40}$` | The ARN of the access point. |
| `accessPointId` | string | body | length ..256; pattern `^(arn:aws[-a-z]*:s3files:[0-9a-z-:]+:file-system/fs-[0-9a-f]{17,40}/access-point/fsap-[0-9a-f]{17,40}\|fsap-[0-9a-f]{17,40})$` | The ID of the access point. |
| `clientToken` | string | body | length 1..64; pattern `^(.+)$` | The client token used for idempotency when the access point was created. |
| `fileSystemId` | string | body | length ..128; pattern `^(arn:aws[-a-z]*:s3files:[0-9a-z-:]+:file-system/fs-[0-9a-f]{17,40}\|fs-[0-9a-f]{17,40})$` | The ID of the S3 File System. |
| `status` | [LifeCycleState](shapes-1.md#lifecyclestate) | body |  | The current status of the access point. |
| `ownerId` | string | body | length ..12; pattern `^(\d{12})\|(\d{4}-{4}-\d{4})$` | The Amazon Web Services account ID of the access point owner. |
| `posixUser` | [PosixUser](shapes-1.md#posixuser) | body |  | The POSIX identity configured for this access point. |
| `rootDirectory` | [RootDirectory](shapes-1.md#rootdirectory) | body |  | The root directory configuration for this access point. |
| `tags` | list<[Tag](shapes-1.md#tag)> | body | length 1..50 | The tags associated with the access point. |
| `name` | string | body | length ..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The name of the access point. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetFileSystem`

- Returns resource information for the specified S3 File System including status, configuration, and metadata.
- HTTP: `GET /file-systems/{fileSystemId}` (success 200)
- CLI: `aws s3files get-file-system`
- boto3: `get_file_system` (client `s3files`)
- IAM actions: `s3files:GetFileSystem`
- Read-only

Request (`GetFileSystemRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `fileSystemId` | string | uri | yes | length ..128; pattern `^(arn:aws[-a-z]*:s3files:[0-9a-z-:]+:file-system/fs-[0-9a-f]{17,40}\|fs-[0-9a-f]{17,40})$` | The ID or Amazon Resource Name (ARN) of the S3 File System to retrieve information for. |

Response (`GetFileSystemResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `creationTime` | timestamp | body |  | The time when the file system was created. |
| `fileSystemArn` | string | body | pattern `^(arn:aws[-a-z]*:s3files:[0-9a-z-:]+:file-system/fs-[0-9a-f]{17,40})$` | The Amazon Resource Name (ARN) of the file system. |
| `fileSystemId` | string | body | length ..128; pattern `^(arn:aws[-a-z]*:s3files:[0-9a-z-:]+:file-system/fs-[0-9a-f]{17,40}\|fs-[0-9a-f]{17,40})$` | The ID of the file system. |
| `bucket` | string | body | pattern `^(arn:aws[a-zA-Z0-9-]*:s3:::.+)$` | The Amazon Resource Name (ARN) of the S3 bucket. |
| `prefix` | string | body | model default `""` | The prefix in the S3 bucket that the file system provides access to. |
| `clientToken` | string | body | length 1..64; pattern `^(.+)$` | The client token used for idempotency when the file system was created. |
| `kmsKeyId` | string | body | length ..2048; pattern `^([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\|mrk-[0-9a-f]{32}\|alias/[a-zA-Z0-9/_-]+\|(arn:aws[-a-z]*:kms:[a-z0-9-]+:\d{12}:((key/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})\|(key/mrk-[0-9a-f]{32})\|(alias/[a-zA-Z0-9/_-]+))))$` | The Amazon Resource Name (ARN) of the Amazon Web Services KMS key used for encryption. |
| `status` | [LifeCycleState](shapes-1.md#lifecyclestate) | body |  | The current status of the file system. |
| `statusMessage` | string | body |  | Additional information about the file system status. |
| `roleArn` | string | body | length ..2048; pattern `^arn:(aws[a-zA-Z-]*)?:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the IAM role used for S3 access. |
| `ownerId` | string | body | length ..12; pattern `^(\d{12})\|(\d{4}-{4}-\d{4})$` | The Amazon Web Services account ID of the file system owner. |
| `tags` | list<[Tag](shapes-1.md#tag)> | body | length 1..50 | The tags associated with the file system. |
| `name` | string | body | length ..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The name of the file system. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetFileSystemPolicy`

- Returns the IAM resource policy of an S3 File System.
- HTTP: `GET /file-systems/{fileSystemId}/policy` (success 200)
- CLI: `aws s3files get-file-system-policy`
- boto3: `get_file_system_policy` (client `s3files`)
- IAM actions: `s3files:GetFileSystemPolicy`
- Read-only

Request (`GetFileSystemPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `fileSystemId` | string | uri | yes | length ..128; pattern `^(arn:aws[-a-z]*:s3files:[0-9a-z-:]+:file-system/fs-[0-9a-f]{17,40}\|fs-[0-9a-f]{17,40})$` | The ID or Amazon Resource Name (ARN) of the S3 File System whose resource policy to retrieve. |

Response (`GetFileSystemPolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `fileSystemId` | string | body | length ..128; pattern `^(arn:aws[-a-z]*:s3files:[0-9a-z-:]+:file-system/fs-[0-9a-f]{17,40}\|fs-[0-9a-f]{17,40})$` | The ID of the file system. |
| `policy` | string | body |  | The JSON-formatted resource policy for the file system. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetMountTarget`

- Returns detailed resource information for the specified mount target including network configuration.
- HTTP: `GET /mount-targets/{mountTargetId}` (success 200)
- CLI: `aws s3files get-mount-target`
- boto3: `get_mount_target` (client `s3files`)
- IAM actions: `s3files:GetMountTarget`
- Read-only

Request (`GetMountTargetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `mountTargetId` | string | uri | yes | length 22..45; pattern `^fsmt-[0-9a-f]{17,40}$` | The ID of the mount target to retrieve information for. |

Response (`GetMountTargetResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `availabilityZoneId` | string | body |  | The Availability Zone ID where the mount target is located. |
| `ownerId` | string | body | length ..12; pattern `^(\d{12})\|(\d{4}-{4}-\d{4})$` | The Amazon Web Services account ID of the mount target owner. |
| `mountTargetId` | string | body | length 22..45; pattern `^fsmt-[0-9a-f]{17,40}$` | The ID of the mount target. |
| `fileSystemId` | string | body | length ..128; pattern `^(arn:aws[-a-z]*:s3files:[0-9a-z-:]+:file-system/fs-[0-9a-f]{17,40}\|fs-[0-9a-f]{17,40})$` | The ID of the file system. |
| `subnetId` | string | body | length 15..47; pattern `^subnet-[0-9a-f]{8,40}$` | The ID of the subnet where the mount target is located. |
| `ipv4Address` | string | body | length 7..15; pattern `^[0-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3}$` | The IPv4 address of the mount target. |
| `ipv6Address` | string | body | length 3..39 | The IPv6 address of the mount target. |
| `networkInterfaceId` | string | body |  | The ID of the network interface associated with the mount target. |
| `vpcId` | string | body |  | The ID of the VPC where the mount target is located. |
| `securityGroups` | list<string> | body | length ..100 | The security groups associated with the mount target. |
| `status` | [LifeCycleState](shapes-1.md#lifecyclestate) | body |  | The current status of the mount target. |
| `statusMessage` | string | body |  | Additional information about the mount target status. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetSynchronizationConfiguration`

- Returns the synchronization configuration for the specified S3 File System, including import data rules and expiration data rules.
- HTTP: `GET /file-systems/{fileSystemId}/synchronization-configuration` (success 200)
- CLI: `aws s3files get-synchronization-configuration`
- boto3: `get_synchronization_configuration` (client `s3files`)
- IAM actions: `s3files:GetSynchronizationConfiguration`
- Read-only

Request (`GetSynchronizationConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `fileSystemId` | string | uri | yes | length ..128; pattern `^(arn:aws[-a-z]*:s3files:[0-9a-z-:]+:file-system/fs-[0-9a-f]{17,40}\|fs-[0-9a-f]{17,40})$` | The ID or Amazon Resource Name (ARN) of the S3 File System to retrieve the synchronization configuration for. |

Response (`GetSynchronizationConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `latestVersionNumber` | integer | body |  | The version number of the synchronization configuration. Use this value with `PutSynchronizationConfiguration` to ensure optimistic concurrency control. |
| `importDataRules` | list<[ImportDataRule](shapes-1.md#importdatarule)> | body | length 1..10 | An array of import data rules that control how data is imported from S3 into the file system. |
| `expirationDataRules` | list<[ExpirationDataRule](shapes-1.md#expirationdatarule)> | body | length 1..1 | An array of expiration data rules that control when cached data expires from the file system. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListAccessPoints`

- Returns resource information for all S3 File System Access Points associated with the specified S3 File System.
- HTTP: `GET /access-points` (success 200)
- CLI: `aws s3files list-access-points`
- boto3: `list_access_points` (client `s3files`)
- IAM actions: `s3files:ListAccessPoints`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `accessPoints`
- Read-only

Request (`ListAccessPointsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `fileSystemId` | string | query `fileSystemId` | yes | length ..128; pattern `^(arn:aws[-a-z]*:s3files:[0-9a-z-:]+:file-system/fs-[0-9a-f]{17,40}\|fs-[0-9a-f]{17,40})$` | The ID or Amazon Resource Name (ARN) of the S3 File System to list access points for. |
| `maxResults` | integer | query `maxResults` | no | range 1..1000; model default `100` | The maximum number of access points to return in a single response. |
| `nextToken` | string | query `nextToken` | no |  | A pagination token returned from a previous call to continue listing access points. |

Response (`ListAccessPointsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body |  | A pagination token to use in a subsequent request if more results are available. |
| `accessPoints` | list<[ListAccessPointsDescription](shapes-1.md#listaccesspointsdescription)> | body |  | An array of access point descriptions. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListFileSystems`

- Returns a list of all S3 File Systems owned by the account with optional filtering by bucket.
- HTTP: `GET /file-systems` (success 200)
- CLI: `aws s3files list-file-systems`
- boto3: `list_file_systems` (client `s3files`)
- IAM actions: `s3files:ListFileSystems`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `fileSystems`
- Read-only

Request (`ListFileSystemsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `bucket` | string | query `bucket` | no | pattern `^(arn:aws[a-zA-Z0-9-]*:s3:::.+)$` | Optional filter to list only file systems associated with the specified S3 bucket Amazon Resource Name (ARN). If provided, only file systems that provide access to this bucket will be returned in the response. |
| `maxResults` | integer | query `maxResults` | no | range 1..100; model default `100` | The maximum number of file systems to return in a single response. If not specified, up to 100 file systems are returned. |
| `nextToken` | string | query `nextToken` | no |  | A pagination token returned from a previous call to continue listing file systems. |

Response (`ListFileSystemsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body |  | A pagination token to use in a subsequent request if more results are available. |
| `fileSystems` | list<[ListFileSystemsDescription](shapes-1.md#listfilesystemsdescription)> | body |  | An array of file system descriptions. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListMountTargets`

- Returns resource information for all mount targets with optional filtering by file system, access point, and VPC.
- HTTP: `GET /mount-targets` (success 200)
- CLI: `aws s3files list-mount-targets`
- boto3: `list_mount_targets` (client `s3files`)
- IAM actions: `s3files:ListMountTargets`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `mountTargets`
- Read-only

Request (`ListMountTargetsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `fileSystemId` | string | query `fileSystemId` | no | length ..128; pattern `^(arn:aws[-a-z]*:s3files:[0-9a-z-:]+:file-system/fs-[0-9a-f]{17,40}\|fs-[0-9a-f]{17,40})$` | Optional filter to list only mount targets associated with the specified S3 File System ID or Amazon Resource Name (ARN). If provided, only mount targets for this file system will be returned in the response. |
| `accessPointId` | string | query `accessPointId` | no | length ..256; pattern `^(arn:aws[-a-z]*:s3files:[0-9a-z-:]+:file-system/fs-[0-9a-f]{17,40}/access-point/fsap-[0-9a-f]{17,40}\|fsap-[0-9a-f]{17,40})$` | Optional filter to list only mount targets associated with the specified access point ID or Amazon Resource Name (ARN). |
| `maxResults` | integer | query `maxResults` | no | range 1..100; model default `100` | The maximum number of mount targets to return in a single response. |
| `nextToken` | string | query `nextToken` | no |  | A pagination token returned from a previous call to continue listing mount targets. |

Response (`ListMountTargetsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body |  | A pagination token to use in a subsequent request if more results are available. |
| `mountTargets` | list<[ListMountTargetsDescription](shapes-1.md#listmounttargetsdescription)> | body |  | An array of mount target descriptions. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Lists all tags for S3 Files resources.
- HTTP: `GET /resource-tags/{resourceId}` (success 200)
- CLI: `aws s3files list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `s3files`)
- IAM actions: `s3files:ListTagsForResource`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `tags`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceId` | string | uri | yes | length ..256; pattern `^(arn:aws[-a-z]*:s3files:[0-9a-z-:]+:file-system/fs-[0-9a-f]{17,40}(/access-point/fsap-[0-9a-f]{17,40})?\|fs(ap)?-[0-9a-f]{17,40})$` | The ID or Amazon Resource Name (ARN) of the resource to list tags for. |
| `maxResults` | integer | query `MaxResults` | no | range 1..50 | The maximum number of tags to return in a single response. |
| `nextToken` | string | query `NextToken` | no |  | A pagination token returned from a previous call to continue listing tags. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | list<[Tag](shapes-1.md#tag)> | body | length 1..50 | An array of tags associated with the resource. |
| `nextToken` | string | body |  | A pagination token to use in a subsequent request if more results are available. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutFileSystemPolicy`

- Creates or replaces the IAM resource policy for an S3 File System to control access permissions.
- HTTP: `PUT /file-systems/{fileSystemId}/policy` (success 200)
- CLI: `aws s3files put-file-system-policy`
- boto3: `put_file_system_policy` (client `s3files`)
- IAM actions: `s3files:PutFileSystemPolicy`
- Idempotent

Request (`PutFileSystemPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `fileSystemId` | string | uri | yes | length ..128; pattern `^(arn:aws[-a-z]*:s3files:[0-9a-z-:]+:file-system/fs-[0-9a-f]{17,40}\|fs-[0-9a-f]{17,40})$` | The ID or Amazon Resource Name (ARN) of the S3 File System to apply the resource policy to. |
| `policy` | string | body | yes |  | The JSON-formatted resource policy to apply to the file system. The policy defines the permissions for accessing the file system. The policy must be a valid JSON document that follows IAM policy syntax. |

Response (`PutFileSystemPolicyResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutSynchronizationConfiguration`

- Creates or updates the synchronization configuration for the specified S3 File System, including import data rules and expiration data rules.
- HTTP: `PUT /file-systems/{fileSystemId}/synchronization-configuration` (success 200)
- CLI: `aws s3files put-synchronization-configuration`
- boto3: `put_synchronization_configuration` (client `s3files`)
- IAM actions: `s3files:PutSynchronizationConfiguration`
- Idempotent

Request (`PutSynchronizationConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `fileSystemId` | string | uri | yes | length ..128; pattern `^(arn:aws[-a-z]*:s3files:[0-9a-z-:]+:file-system/fs-[0-9a-f]{17,40}\|fs-[0-9a-f]{17,40})$` | The ID or Amazon Resource Name (ARN) of the S3 File System to configure synchronization for. |
| `latestVersionNumber` | integer | body | no |  | The version number of the current synchronization configuration. Omit this value when creating a synchronization configuration for the first time. For subsequent updates, provide this value for optimistic concurrency control. If the version number does not match the current configuration, the request fails with a `ConflictException`. |
| `importDataRules` | list<[ImportDataRule](shapes-1.md#importdatarule)> | body | yes | length 1..10 | An array of import data rules that control how data is imported from S3 into the file system. |
| `expirationDataRules` | list<[ExpirationDataRule](shapes-1.md#expirationdatarule)> | body | yes | length 1..1 | An array of expiration data rules that control when cached data expires from the file system. |

Response (`PutSynchronizationConfigurationResponse`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Creates tags for S3 Files resources using standard Amazon Web Services tagging APIs.
- HTTP: `POST /resource-tags/{resourceId}` (success 200)
- CLI: `aws s3files tag-resource`
- boto3: `tag_resource` (client `s3files`)
- IAM actions: `s3files:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceId` | string | uri | yes | length ..256; pattern `^(arn:aws[-a-z]*:s3files:[0-9a-z-:]+:file-system/fs-[0-9a-f]{17,40}(/access-point/fsap-[0-9a-f]{17,40})?\|fs(ap)?-[0-9a-f]{17,40})$` | The ID or Amazon Resource Name (ARN) of the resource to add tags to. |
| `tags` | list<[Tag](shapes-1.md#tag)> | body | yes | length 1..50 | An array of key-value pairs to add as tags to the resource. |

Response: none

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Removes tags from S3 Files resources.
- HTTP: `DELETE /resource-tags/{resourceId}` (success 200)
- CLI: `aws s3files untag-resource`
- boto3: `untag_resource` (client `s3files`)
- IAM actions: `s3files:UntagResource`
- Idempotent

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceId` | string | uri | yes | length ..256; pattern `^(arn:aws[-a-z]*:s3files:[0-9a-z-:]+:file-system/fs-[0-9a-f]{17,40}(/access-point/fsap-[0-9a-f]{17,40})?\|fs(ap)?-[0-9a-f]{17,40})$` | The ID or Amazon Resource Name (ARN) of the resource to remove tags from. |
| `tagKeys` | list<string> | query `tagKeys` | yes | length 1..50 | An array of tag keys to remove from the resource. |

Response: none

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateMountTarget`

- Updates the mount target resource, specifically security group configurations.
- HTTP: `PUT /mount-targets/{mountTargetId}` (success 200)
- CLI: `aws s3files update-mount-target`
- boto3: `update_mount_target` (client `s3files`)
- IAM actions: `s3files:UpdateMountTarget`
- Idempotent

Request (`UpdateMountTargetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `mountTargetId` | string | uri | yes | length 22..45; pattern `^fsmt-[0-9a-f]{17,40}$` | The ID of the mount target to update. |
| `securityGroups` | list<string> | body | yes | length ..100 | An array of VPC security group IDs to associate with the mount target's network interface. This replaces the existing security groups. All security groups must belong to the same VPC as the mount target's subnet. |

Response (`UpdateMountTargetResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `availabilityZoneId` | string | body |  | The Availability Zone ID where the mount target is located. |
| `ownerId` | string | body | length ..12; pattern `^(\d{12})\|(\d{4}-{4}-\d{4})$` | The Amazon Web Services account ID of the mount target owner. |
| `mountTargetId` | string | body | length 22..45; pattern `^fsmt-[0-9a-f]{17,40}$` | The ID of the mount target. |
| `fileSystemId` | string | body | length ..128; pattern `^(arn:aws[-a-z]*:s3files:[0-9a-z-:]+:file-system/fs-[0-9a-f]{17,40}\|fs-[0-9a-f]{17,40})$` | The ID of the S3 File System. |
| `subnetId` | string | body | length 15..47; pattern `^subnet-[0-9a-f]{8,40}$` | The ID of the subnet where the mount target is located. |
| `ipv4Address` | string | body | length 7..15; pattern `^[0-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3}$` | The IPv4 address of the mount target. |
| `ipv6Address` | string | body | length 3..39 | The IPv6 address of the mount target. |
| `networkInterfaceId` | string | body |  | The ID of the network interface associated with the mount target. |
| `vpcId` | string | body |  | The ID of the VPC where the mount target is located. |
| `securityGroups` | list<string> | body | length ..100 | The security groups associated with the mount target. |
| `status` | [LifeCycleState](shapes-1.md#lifecyclestate) | body |  | The current status of the mount target. |
| `statusMessage` | string | body |  | Additional information about the mount target status. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3files/service/2025-05-05/s3files-2025-05-05.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3files.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/s3files/2025-05-05/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published (counts for the whole service): the Service Authorization Reference JSON maps 1 operation(s) of this service to IAM actions that the documentation does not map (shown as "not listed"); lists 3 action(s) under another IAM prefix related to this service (name not shown), which the documentation does not list yet. The JSON states no license, so it is used only for a local cross-check and nothing from it is shown.
- Source inconsistency: the model documentation of `CreateFileSystemResponse.status` says "Valid values are: AVAILABLE (the"; the Amazon S3 API Reference (S3 Files CreateFileSystem, `status`) (https://docs.aws.amazon.com/AmazonS3/latest/API/API_S3Files_CreateFileSystem.html, retrieved 2026-12-02) states "Valid Values: `available | creating | deleting | deleted | error | updating | misconfigured`"; the values of the enum `LifeCycleState` are lowercase (`available`, `creating`, `deleting`, `deleted`, `error`, `updating`, `misconfigured`); the API Reference page repeats the uppercase list in the description. The table keeps the model text.
- Source inconsistency: the model documentation of `CreateMountTargetResponse.status` says "Valid values are: AVAILABLE (the"; the Amazon S3 API Reference (S3 Files CreateFileSystem, `status`) (https://docs.aws.amazon.com/AmazonS3/latest/API/API_S3Files_CreateFileSystem.html, retrieved 2026-12-02) states "Valid Values: `available | creating | deleting | deleted | error | updating | misconfigured`"; the values of the enum `LifeCycleState` are lowercase (`available`, `creating`, `deleting`, `deleted`, `error`, `updating`, `misconfigured`); the API Reference page repeats the uppercase list in the description. The table keeps the model text.
- Source: https://docs.aws.amazon.com/cli/latest/reference/s3files/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
