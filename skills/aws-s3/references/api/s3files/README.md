# Amazon S3 Files API (s3files)

| Name | Description | Path |
|---|---|---|
| `CreateAccessPoint` | Creates an S3 File System Access Point for application-specific access with POSIX user identity and root directory ... | [operations-1.md](operations-1.md#createaccesspoint) |
| `CreateFileSystem` | Creates an S3 File System resource scoped to a bucket or prefix within a bucket, enabling file system access to S3 data. | [operations-1.md](operations-1.md#createfilesystem) |
| `CreateMountSession` | Creates a mount session for an S3 File System and returns a set of endpoints that you can use to mount the file system. | [operations-1.md](operations-1.md#createmountsession) |
| `CreateMountTarget` | Creates a mount target resource as an endpoint for mounting the S3 File System from compute resources in a specific ... | [operations-1.md](operations-1.md#createmounttarget) |
| `DeleteAccessPoint` | Deletes an S3 File System Access Point. | [operations-1.md](operations-1.md#deleteaccesspoint) |
| `DeleteFileSystem` | Deletes an S3 File System. | [operations-1.md](operations-1.md#deletefilesystem) |
| `DeleteFileSystemPolicy` | Deletes the IAM resource policy of an S3 File System. | [operations-1.md](operations-1.md#deletefilesystempolicy) |
| `DeleteMountTarget` | Deletes the specified mount target. | [operations-1.md](operations-1.md#deletemounttarget) |
| `GetAccessPoint` | Returns resource information for an S3 File System Access Point. | [operations-1.md](operations-1.md#getaccesspoint) |
| `GetFileSystem` | Returns resource information for the specified S3 File System including status, configuration, and metadata. | [operations-1.md](operations-1.md#getfilesystem) |
| `GetFileSystemPolicy` | Returns the IAM resource policy of an S3 File System. | [operations-1.md](operations-1.md#getfilesystempolicy) |
| `GetMountTarget` | Returns detailed resource information for the specified mount target including network configuration. | [operations-1.md](operations-1.md#getmounttarget) |
| `GetSynchronizationConfiguration` | Returns the synchronization configuration for the specified S3 File System, including import data rules and expiration ... | [operations-1.md](operations-1.md#getsynchronizationconfiguration) |
| `ListAccessPoints` | Returns resource information for all S3 File System Access Points associated with the specified S3 File System. | [operations-1.md](operations-1.md#listaccesspoints) |
| `ListFileSystems` | Returns a list of all S3 File Systems owned by the account with optional filtering by bucket. | [operations-1.md](operations-1.md#listfilesystems) |
| `ListMountTargets` | Returns resource information for all mount targets with optional filtering by file system, access point, and VPC. | [operations-1.md](operations-1.md#listmounttargets) |
| `ListTagsForResource` | Lists all tags for S3 Files resources. | [operations-1.md](operations-1.md#listtagsforresource) |
| `PutFileSystemPolicy` | Creates or replaces the IAM resource policy for an S3 File System to control access permissions. | [operations-1.md](operations-1.md#putfilesystempolicy) |
| `PutSynchronizationConfiguration` | Creates or updates the synchronization configuration for the specified S3 File System, including import data rules and ... | [operations-1.md](operations-1.md#putsynchronizationconfiguration) |
| `TagResource` | Creates tags for S3 Files resources using standard Amazon Web Services tagging APIs. | [operations-1.md](operations-1.md#tagresource) |
| `UntagResource` | Removes tags from S3 Files resources. | [operations-1.md](operations-1.md#untagresource) |
| `UpdateMountTarget` | Updates the mount target resource, specifically security group configurations. | [operations-1.md](operations-1.md#updatemounttarget) |
| Data types | Structures, unions, enums and errors referenced by the operations of `s3files`. | [shapes-1.md](shapes-1.md) |
