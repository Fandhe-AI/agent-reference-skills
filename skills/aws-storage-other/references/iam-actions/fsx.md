---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_fsx.html
---

# Amazon FSx IAM actions, resources and condition keys (`fsx`)

## Signature / Usage

Use `fsx:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `fsx` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/fsx/latest/ONTAPGuide/copy-backups.html (lines 42-51 of its Markdown twin https://docs.aws.amazon.com/fsx/latest/ONTAPGuide/copy-backups.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": "fsx:CopyBackup",
            "Resource": "arn:aws:fsx:*:111122223333:backup/*"
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `fsx:AssociateFileSystemAliases` | Grants permission to associate DNS aliases with an Amazon FSx for Windows File Server file system | Write | file-system\* | `aws:ResourceTag/${TagKey}` |
| `fsx:CancelDataRepositoryTask` | Grants permission to cancel a data repository task | Write | task\* | `aws:ResourceTag/${TagKey}` |
| `fsx:CopyBackup` | Grants permission to copy a backup | Write | backup\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `fsx:CopySnapshotAndUpdateVolume` | Grants permission to update an existing volume by using a snapshot from another Amazon FSx for OpenZFS file system | Write | snapshot\*, volume\* | `aws:ResourceTag/${TagKey}` |
| `fsx:CreateAndAttachS3AccessPoint` | Grants permission to create and attach a S3 Access Point to a FSx File System | Write | volume | `aws:ResourceTag/${TagKey}` |
| `fsx:CreateBackup` | Grants permission to create a new backup of an Amazon FSx file system or an Amazon FSx volume | Write | backup\*, file-system, volume | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `fsx:CreateClusterPeer` | Grants permission to create a cluster peer relationship between an Amazon FSx for Ontap file system and another Amazon FSx for Ontap file system or ONTAP cluster | Write | cluster-peer\*, file-system\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `fsx:CreateDataRepositoryAssociation` | Grants permission to create a new data respository association for an Amazon FSx for Lustre file system | Write | association\*, file-system\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `fsx:NfsDataRepositoryAuthenticationEnabled`, `fsx:NfsDataRepositoryEncryptionInTransitEnabled` |
| `fsx:CreateDataRepositoryTask` | Grants permission to create a new data respository task for an Amazon FSx for Lustre file system | Write | file-system\*, task\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `fsx:CreateFileCache` | Grants permission to create a new, empty, Amazon file cache | Write | association, file-cache\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `fsx:NfsDataRepositoryAuthenticationEnabled`, `fsx:NfsDataRepositoryEncryptionInTransitEnabled` |
| `fsx:CreateFileSystem` | Grants permission to create a new, empty, Amazon FSx file system | Write | file-system\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `fsx:CreateFileSystemFromBackup` | Grants permission to create a new Amazon FSx file system from an existing backup | Write | backup\*, file-system\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `fsx:CreateSnapmirrorPolicy` | Grants permission to create a SnapMirror policy for an Amazon FSx for Ontap file system or storage virtual machine | Write | file-system, snapmirror-policy\*, storage-virtual-machine | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `fsx:CreateSnapmirrorRelationship` | Grants permission to create a SnapMirror relationship that replicates data from a source volume to a destination volume | Write | snapmirror-policy, snapmirror-relationship\*, volume\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `fsx:SnapmirrorSourcePath` |
| `fsx:CreateSnapshot` | Grants permission to create a new snapshot on a volume | Write | snapshot\*, volume\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `fsx:CreateSnapshotPolicy` | Grants permission to create a snapshot policy for an Amazon FSx for Ontap file system or storage virtual machine | Write | file-system, snapshot-policy\*, storage-virtual-machine | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `fsx:CreateStorageVirtualMachine` | Grants permission to create a new storage virtual machine in an Amazon FSx for Ontap file system | Write | file-system\*, storage-virtual-machine\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `fsx:CreateStorageVirtualMachinePeer` | Grants permission to create a peer relationship between a storage virtual machine and a storage virtual machine on another Amazon FSx for Ontap file system or ONTAP cluster | Write | storage-virtual-machine\*, svm-peer\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `fsx:CreateVolume` | Grants permission to create a new volume | Write | snapshot, storage-virtual-machine, volume\* | `aws:ResourceTag/${TagKey}`, `aws:RequestTag/${TagKey}`, `aws:TagKeys`, `fsx:ParentVolumeId`, `fsx:StorageVirtualMachineId` |
| `fsx:CreateVolumeFromBackup` | Grants permission to create a new volume from backup | Write | backup\*, storage-virtual-machine\*, volume\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `fsx:StorageVirtualMachineId` |
| `fsx:DeleteBackup` | Grants permission to delete a backup, deleting its contents. After deletion, the backup no longer exists, and its data is no longer available | Write | backup\* | `aws:ResourceTag/${TagKey}` |
| `fsx:DeleteClusterPeer` | Grants permission to delete a cluster peer | Write | cluster-peer\* | `aws:ResourceTag/${TagKey}` |
| `fsx:DeleteDataRepositoryAssociation` | Grants permission to delete a data repository association | Write | association\* | `aws:ResourceTag/${TagKey}` |
| `fsx:DeleteFileCache` | Grants permission to delete a file cache, deleting its contents | Write | association, file-cache\* | `aws:ResourceTag/${TagKey}` |
| `fsx:DeleteFileSystem` | Grants permission to delete a file system, deleting its contents and any existing automatic backups of the file system | Write | backup, file-system\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `fsx:DeleteSnapmirrorPolicy` | Grants permission to delete a SnapMirror policy | Write | snapmirror-policy\* | `aws:ResourceTag/${TagKey}` |
| `fsx:DeleteSnapmirrorRelationship` | Grants permission to delete a SnapMirror relationship | Write | snapmirror-relationship\* | `aws:ResourceTag/${TagKey}` |
| `fsx:DeleteSnapshot` | Grants permission to delete a snapshot on a volume | Write | snapshot\* | `aws:ResourceTag/${TagKey}` |
| `fsx:DeleteSnapshotPolicy` | Grants permission to delete a snapshot policy | Write | snapshot-policy\* | `aws:ResourceTag/${TagKey}` |
| `fsx:DeleteStorageVirtualMachine` | Grants permission to delete a storage virtual machine, deleting its contents | Write | storage-virtual-machine\* | `aws:ResourceTag/${TagKey}` |
| `fsx:DeleteStorageVirtualMachinePeer` | Grants permission to delete a storage virtual machine peer | Write | svm-peer\* | `aws:ResourceTag/${TagKey}` |
| `fsx:DeleteVolume` | Grants permission to delete a volume, deleting its contents and any existing automatic backups of the volume | Write | backup, volume\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `fsx:ParentVolumeId`, `fsx:StorageVirtualMachineId` |
| `fsx:DescribeBackups` | Grants permission to return the descriptions of all backups owned by your AWS account in the AWS Region of the endpoint that you're calling | Read | not listed | not listed |
| `fsx:DescribeClusterPeers` | Grants permission to return the descriptions of all cluster peers owned by your AWS account in the AWS Region of the endpoint that you're calling | Read | not listed | not listed |
| `fsx:DescribeDataRepositoryAssociations` | Grants permission to return the descriptions of all data repository associations owned by your AWS account in the AWS Region of the endpoint that you're calling | Read | not listed | not listed |
| `fsx:DescribeDataRepositoryTasks` | Grants permission to return the descriptions of all data repository tasks owned by your AWS account in the AWS Region of the endpoint that you're calling | Read | not listed | not listed |
| `fsx:DescribeFileCaches` | Grants permission to return the descriptions of all file caches owned by your AWS account in the AWS Region of the endpoint that you're calling | Read | not listed | not listed |
| `fsx:DescribeFileSystemAliases` | Grants permission to return the description of all DNS aliases owned by your Amazon FSx for Windows File Server file system | Read | file-system\* | `aws:ResourceTag/${TagKey}` |
| `fsx:DescribeFileSystems` | Grants permission to return the descriptions of all file systems owned by your AWS account in the AWS Region of the endpoint that you're calling | Read | not listed | not listed |
| `fsx:DescribeS3AccessPointAttachments` | Grants permission to return the descriptions of S3 Access Point Attachments | Read | not listed | not listed |
| `fsx:DescribeSharedVpcConfiguration` | Grants permission to return the descriptions of whether FSx route table updates from participant accounts are allowed in your account | Read | not listed | not listed |
| `fsx:DescribeSnapmirrorPolicies` | Grants permission to return the descriptions of all SnapMirror policies owned by your AWS account in the AWS Region of the endpoint that you're calling | Read | not listed | not listed |
| `fsx:DescribeSnapmirrorRelationships` | Grants permission to return the descriptions of all SnapMirror relationships owned by your AWS account in the AWS Region of the endpoint that you're calling | Read | not listed | not listed |
| `fsx:DescribeSnapshotPolicies` | Grants permission to return the descriptions of all snapshot policies owned by your AWS account in the AWS Region of the endpoint that you're calling | Read | not listed | not listed |
| `fsx:DescribeSnapshots` | Grants permission to return the descriptions of all snapshots owned by your AWS account in the AWS Region of the endpoint you're calling | Read | not listed | not listed |
| `fsx:DescribeStorageVirtualMachinePeers` | Grants permission to return the descriptions of all storage virtual machine peers owned by your AWS account in the AWS Region of the endpoint that you're calling | Read | not listed | not listed |
| `fsx:DescribeStorageVirtualMachines` | Grants permission to return the descriptions of all storage virtual machines owned by your AWS account in the AWS Region of the endpoint that you're calling | Read | not listed | not listed |
| `fsx:DescribeVolumes` | Grants permission to return the descriptions of all volumes owned by your AWS account in the AWS Region of the endpoint that you're calling | Read | not listed | not listed |
| `fsx:DetachAndDeleteS3AccessPoint` | Grants permission to detach an S3 Access Point from an Amazon FSx File System and delete the S3 Access Point | Write | volume | `aws:ResourceTag/${TagKey}` |
| `fsx:DisassociateFileSystemAliases` | Grants permission to disassociate file system aliases with an Amazon FSx for Windows File Server file system | Write | file-system\* | `aws:ResourceTag/${TagKey}` |
| `fsx:ListTagsForResource` | Grants permission to list tags for an Amazon FSx resource | Read | association, backup, cluster-peer, file-cache, file-system, snapmirror-policy, snapmirror-relationship, snapshot, snapshot-policy, storage-virtual-machine, svm-peer, task, volume | `aws:ResourceTag/${TagKey}` |
| `fsx:ReleaseFileSystemNfsV3Locks` | Grants permission to release file system NFS V3 locks | Write | file-system\* | `aws:ResourceTag/${TagKey}` |
| `fsx:RestoreVolumeFromSnapshot` | Grants permission to restore volume state from a snapshot | Write | snapshot\*, volume\* | `aws:ResourceTag/${TagKey}` |
| `fsx:StartMisconfiguredStateRecovery` | Grants permission to start misconfigured state recovery | Write | file-system\* | `aws:ResourceTag/${TagKey}` |
| `fsx:TagResource` | Grants permission to tag an Amazon FSx resource | Tagging, Write | association, backup, cluster-peer, file-cache, file-system, snapmirror-policy, snapmirror-relationship, snapshot, snapshot-policy, storage-virtual-machine, svm-peer, task, volume | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `fsx:NfsDataRepositoryAuthenticationEnabled`, `fsx:NfsDataRepositoryEncryptionInTransitEnabled`, `fsx:ParentVolumeId`, `fsx:StorageVirtualMachineId` |
| `fsx:UntagResource` | Grants permission to remove a tag from an Amazon FSx resource | Tagging, Write | association, backup, cluster-peer, file-cache, file-system, snapmirror-policy, snapmirror-relationship, snapshot, snapshot-policy, storage-virtual-machine, svm-peer, task, volume | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `fsx:UpdateClusterPeer` | Grants permission to update a cluster peer | Write | cluster-peer\* | `aws:ResourceTag/${TagKey}` |
| `fsx:UpdateDataRepositoryAssociation` | Grants permission to update data repository association configuration | Write | association\* | `aws:ResourceTag/${TagKey}` |
| `fsx:UpdateFileCache` | Grants permission to update file cache configuration | Write | file-cache\* | `aws:ResourceTag/${TagKey}` |
| `fsx:UpdateFileSystem` | Grants permission to update file system configuration | Write | file-system\* | `aws:ResourceTag/${TagKey}` |
| `fsx:UpdateSharedVpcConfiguration` | Grants permission to enable or disable FSx route table updates from participant accounts in your account | Write | not listed | not listed |
| `fsx:UpdateSnapmirrorPolicy` | Grants permission to update a SnapMirror policy | Write | snapmirror-policy\* | `aws:ResourceTag/${TagKey}` |
| `fsx:UpdateSnapmirrorRelationship` | Grants permission to update a SnapMirror relationship | Write | snapmirror-policy, snapmirror-relationship\* | `aws:ResourceTag/${TagKey}` |
| `fsx:UpdateSnapshot` | Grants permission to update snapshot configuration | Write | snapshot\* | `aws:ResourceTag/${TagKey}` |
| `fsx:UpdateSnapshotPolicy` | Grants permission to update a snapshot policy | Write | snapshot-policy\* | `aws:ResourceTag/${TagKey}` |
| `fsx:UpdateStorageVirtualMachine` | Grants permission to update storage virtual machine configuration | Write | storage-virtual-machine\* | `aws:ResourceTag/${TagKey}` |
| `fsx:UpdateStorageVirtualMachinePeer` | Grants permission to update a storage virtual machine peer | Write | svm-peer\* | `aws:ResourceTag/${TagKey}` |
| `fsx:UpdateVolume` | Grants permission to update volume configuration | Write | volume\* | `aws:ResourceTag/${TagKey}`, `fsx:ParentVolumeId`, `fsx:StorageVirtualMachineId` |
| `fsx:AssociateFileGateway` | Grants permission to associate a File Gateway instance with an Amazon FSx for Windows File Server file system | Write | file-system\* | `aws:ResourceTag/${TagKey}` |
| `fsx:BypassSnaplockEnterpriseRetention` | Grants permission to allow deletion of an FSx for ONTAP SnapLock Enterprise volume that contains WORM (write once, read many) files with active retention periods | Permissions management, Write | volume\* | `aws:ResourceTag/${TagKey}` |
| `fsx:DeleteResourcePolicy` | Grants permission to manage cross-account sharing of FSx volumes through AWS Resource Access Manager (RAM). PutResourcePolicy and GetResourcePolicy are also required | Permissions management, Write | volume\* | `aws:ResourceTag/${TagKey}` |
| `fsx:DescribeAssociatedFileGateways` | Grants permission to describe the File Gateway instances associated with an Amazon FSx for Windows File Server file system | Read | file-system\* | `aws:ResourceTag/${TagKey}` |
| `fsx:DisassociateFileGateway` | Grants permission to disassociate a File Gateway instance from an Amazon FSx for Windows File Server file system | Write | file-system\* | `aws:ResourceTag/${TagKey}` |
| `fsx:GetResourcePolicy` | Grants permission to manage cross-account sharing of FSx volumes through AWS Resource Access Manager (RAM). PutResourcePolicy and DeleteResourcePolicy are also required | Permissions management, Write | volume\* | `aws:ResourceTag/${TagKey}` |
| `fsx:ManageBackupPrincipalAssociations` | Grants permission to manage backup principal associations through AWS Backup | Permissions management, Write | backup\* | `aws:ResourceTag/${TagKey}` |
| `fsx:PutResourcePolicy` | Grants permission to manage cross-account sharing of FSx volumes through AWS Resource Access Manager (RAM). DeleteResourcePolicy and GetResourcePolicy are also required | Permissions management, Write | volume\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `association` | `arn:${Partition}:fsx:${Region}:${Account}:association/${FileSystemIdOrFileCacheId}/${DataRepositoryAssociationId}` | `aws:ResourceTag/${TagKey}` |
| `backup` | `arn:${Partition}:fsx:${Region}:${Account}:backup/${BackupId}` | `aws:ResourceTag/${TagKey}` |
| `cluster-peer` | `arn:${Partition}:fsx:${Region}:${Account}:cluster-peer/${FileSystemId}/${ClusterPeerId}` | `aws:ResourceTag/${TagKey}` |
| `file-cache` | `arn:${Partition}:fsx:${Region}:${Account}:file-cache/${FileCacheId}` | `aws:ResourceTag/${TagKey}` |
| `file-system` | `arn:${Partition}:fsx:${Region}:${Account}:file-system/${FileSystemId}` | `aws:ResourceTag/${TagKey}` |
| `snapmirror-policy` | `arn:${Partition}:fsx:${Region}:${Account}:snapmirror-policy/${FileSystemIdOrStorageVirtualMachineId}/${SnapmirrorPolicyId}` | `aws:ResourceTag/${TagKey}` |
| `snapmirror-relationship` | `arn:${Partition}:fsx:${Region}:${Account}:snapmirror-relationship/${FileSystemId}/${VolumeId}/${SnapmirrorRelationshipId}` | `aws:ResourceTag/${TagKey}` |
| `snapshot` | `arn:${Partition}:fsx:${Region}:${Account}:snapshot/${VolumeId}/${SnapshotId}` | `aws:ResourceTag/${TagKey}` |
| `snapshot-policy` | `arn:${Partition}:fsx:${Region}:${Account}:snapshot-policy/${FileSystemIdOrStorageVirtualMachineId}/${SnapshotPolicyId}` | `aws:ResourceTag/${TagKey}` |
| `storage-virtual-machine` | `arn:${Partition}:fsx:${Region}:${Account}:storage-virtual-machine/${FileSystemId}/${StorageVirtualMachineId}` | `aws:ResourceTag/${TagKey}` |
| `svm-peer` | `arn:${Partition}:fsx:${Region}:${Account}:svm-peer/${FileSystemId}/${StorageVirtualMachineId}/${StorageVirtualMachinePeerId}` | `aws:ResourceTag/${TagKey}` |
| `task` | `arn:${Partition}:fsx:${Region}:${Account}:task/${TaskId}` | `aws:ResourceTag/${TagKey}` |
| `volume` | `arn:${Partition}:fsx:${Region}:${Account}:volume/${FileSystemId}/${VolumeId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |
| `fsx:IsBackupCopyDestination` | Filters access by whether the backup is a destination backup for a CopyBackup operation | Bool |
| `fsx:IsBackupCopySource` | Filters access by whether the backup is a source backup for a CopyBackup operation | Bool |
| `fsx:NfsDataRepositoryAuthenticationEnabled` | Filters access by NFS data repositories which support authentication | Bool |
| `fsx:NfsDataRepositoryEncryptionInTransitEnabled` | Filters access by NFS data repositories which support encryption-in-transit | Bool |
| `fsx:ParentVolumeId` | Filters access by the containing parent volume for mutating volume operations | String |
| `fsx:SnapmirrorSourcePath` | Filters access by the source path of a SnapMirror relationship | String |
| `fsx:StorageVirtualMachineId` | Filters access by the containing storage virtual machine for a volume for mutating volume operations | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AssociateFileSystemAliases` | not listed | `fsx:AssociateFileSystemAliases` |
| `CancelDataRepositoryTask` | not listed | `fsx:CancelDataRepositoryTask` |
| `CopyBackup` | not listed | `fsx:CopyBackup`, `fsx:TagResource` |
| `CopySnapshotAndUpdateVolume` | not listed | `fsx:CopySnapshotAndUpdateVolume` |
| `CreateAndAttachS3AccessPoint` | not listed | `fsx:CreateAndAttachS3AccessPoint` |
| `CreateBackup` | not listed | `fsx:CreateBackup`, `fsx:TagResource` |
| `CreateClusterPeer` | not listed | `fsx:CreateClusterPeer`, `fsx:TagResource` |
| `CreateDataRepositoryAssociation` | not listed | `fsx:CreateDataRepositoryAssociation`, `fsx:TagResource` |
| `CreateDataRepositoryTask` | not listed | `fsx:CreateDataRepositoryTask`, `fsx:TagResource` |
| `CreateFileCache` | not listed | `fsx:CreateDataRepositoryAssociation`, `fsx:CreateFileCache`, `fsx:TagResource` |
| `CreateFileSystem` | not listed | `fsx:CreateFileSystem`, `fsx:TagResource` |
| `CreateFileSystemFromBackup` | not listed | `fsx:CreateFileSystemFromBackup`, `fsx:TagResource` |
| `CreateSnapmirrorPolicy` | not listed | `fsx:CreateSnapmirrorPolicy`, `fsx:TagResource` |
| `CreateSnapmirrorRelationship` | not listed | `fsx:CreateSnapmirrorRelationship`, `fsx:TagResource` |
| `CreateSnapshot` | not listed | `fsx:CreateSnapshot`, `fsx:TagResource` |
| `CreateSnapshotPolicy` | not listed | `fsx:CreateSnapshotPolicy`, `fsx:TagResource` |
| `CreateStorageVirtualMachine` | not listed | `fsx:CreateStorageVirtualMachine`, `fsx:TagResource` |
| `CreateStorageVirtualMachinePeer` | not listed | `fsx:CreateStorageVirtualMachinePeer`, `fsx:TagResource` |
| `CreateVolume` | not listed | `fsx:CreateVolume`, `fsx:TagResource` |
| `CreateVolumeFromBackup` | not listed | `fsx:CreateVolumeFromBackup`, `fsx:TagResource` |
| `DeleteBackup` | not listed | `fsx:DeleteBackup` |
| `DeleteClusterPeer` | not listed | `fsx:DeleteClusterPeer` |
| `DeleteDataRepositoryAssociation` | not listed | `fsx:DeleteDataRepositoryAssociation` |
| `DeleteFileCache` | not listed | `fsx:DeleteDataRepositoryAssociation`, `fsx:DeleteFileCache` |
| `DeleteFileSystem` | not listed | `fsx:CreateBackup`, `fsx:DeleteFileSystem`, `fsx:TagResource` |
| `DeleteSnapmirrorPolicy` | not listed | `fsx:DeleteSnapmirrorPolicy` |
| `DeleteSnapmirrorRelationship` | not listed | `fsx:DeleteSnapmirrorRelationship` |
| `DeleteSnapshot` | not listed | `fsx:DeleteSnapshot` |
| `DeleteSnapshotPolicy` | not listed | `fsx:DeleteSnapshotPolicy` |
| `DeleteStorageVirtualMachine` | not listed | `fsx:DeleteStorageVirtualMachine` |
| `DeleteStorageVirtualMachinePeer` | not listed | `fsx:DeleteStorageVirtualMachinePeer` |
| `DeleteVolume` | not listed | `fsx:BypassSnaplockEnterpriseRetention`, `fsx:DeleteVolume`, `fsx:TagResource` |
| `DescribeBackups` | not listed | `fsx:DescribeBackups` |
| `DescribeClusterPeers` | not listed | `fsx:DescribeClusterPeers` |
| `DescribeDataRepositoryAssociations` | not listed | `fsx:DescribeDataRepositoryAssociations` |
| `DescribeDataRepositoryTasks` | not listed | `fsx:DescribeDataRepositoryTasks` |
| `DescribeFileCaches` | not listed | `fsx:DescribeFileCaches` |
| `DescribeFileSystemAliases` | not listed | `fsx:DescribeFileSystemAliases` |
| `DescribeFileSystems` | not listed | `fsx:DescribeFileSystems` |
| `DescribeS3AccessPointAttachments` | not listed | `fsx:DescribeS3AccessPointAttachments` |
| `DescribeSharedVpcConfiguration` | not listed | `fsx:DescribeSharedVpcConfiguration` |
| `DescribeSnapmirrorPolicies` | not listed | `fsx:DescribeSnapmirrorPolicies` |
| `DescribeSnapmirrorRelationships` | not listed | `fsx:DescribeSnapmirrorRelationships` |
| `DescribeSnapshotPolicies` | not listed | `fsx:DescribeSnapshotPolicies` |
| `DescribeSnapshots` | not listed | `fsx:DescribeSnapshots` |
| `DescribeStorageVirtualMachinePeers` | not listed | `fsx:DescribeStorageVirtualMachinePeers` |
| `DescribeStorageVirtualMachines` | not listed | `fsx:DescribeStorageVirtualMachines` |
| `DescribeVolumes` | not listed | `fsx:DescribeVolumes` |
| `DetachAndDeleteS3AccessPoint` | not listed | `fsx:DetachAndDeleteS3AccessPoint` |
| `DisassociateFileSystemAliases` | not listed | `fsx:DisassociateFileSystemAliases` |
| `ListTagsForResource` | not listed | `fsx:ListTagsForResource` |
| `ReleaseFileSystemNfsV3Locks` | not listed | `fsx:ReleaseFileSystemNfsV3Locks` |
| `RestoreVolumeFromSnapshot` | not listed | `fsx:RestoreVolumeFromSnapshot` |
| `StartMisconfiguredStateRecovery` | not listed | `fsx:StartMisconfiguredStateRecovery` |
| `TagResource` | not listed | `fsx:TagResource` |
| `UntagResource` | not listed | `fsx:UntagResource` |
| `UpdateClusterPeer` | not listed | `fsx:UpdateClusterPeer` |
| `UpdateDataRepositoryAssociation` | not listed | `fsx:UpdateDataRepositoryAssociation` |
| `UpdateFileCache` | not listed | `fsx:UpdateFileCache` |
| `UpdateFileSystem` | not listed | `fsx:UpdateFileSystem` |
| `UpdateSharedVpcConfiguration` | not listed | `fsx:UpdateSharedVpcConfiguration` |
| `UpdateSnapmirrorPolicy` | not listed | `fsx:UpdateSnapmirrorPolicy` |
| `UpdateSnapmirrorRelationship` | not listed | `fsx:UpdateSnapmirrorRelationship` |
| `UpdateSnapshot` | not listed | `fsx:UpdateSnapshot` |
| `UpdateSnapshotPolicy` | not listed | `fsx:UpdateSnapshotPolicy` |
| `UpdateStorageVirtualMachine` | not listed | `fsx:UpdateStorageVirtualMachine` |
| `UpdateStorageVirtualMachinePeer` | not listed | `fsx:UpdateStorageVirtualMachinePeer` |
| `UpdateVolume` | not listed | `fsx:UpdateVolume` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_fsx.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/fsx/latest/ONTAPGuide/copy-backups.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/fsx/latest/ONTAPGuide/copy-backups.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
