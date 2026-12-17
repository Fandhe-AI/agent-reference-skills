# Amazon FSx API (fsx)

| Name | Description | Path |
|---|---|---|
| `AssociateFileSystemAliases` | Use this action to associate one or more Domain Name Server (DNS) aliases with an existing Amazon FSx for Windows File ... | [operations-1.md](operations-1.md#associatefilesystemaliases) |
| `CancelDataRepositoryTask` | Cancels an existing Amazon FSx for Lustre data repository task if that task is in either the `PENDING` or `EXECUTING` ... | [operations-1.md](operations-1.md#canceldatarepositorytask) |
| `CopyBackup` | Copies an existing backup within the same Amazon Web Services account to another Amazon Web Services Region ... | [operations-1.md](operations-1.md#copybackup) |
| `CopySnapshotAndUpdateVolume` | Updates an existing volume by using a snapshot from another Amazon FSx for OpenZFS file system. | [operations-1.md](operations-1.md#copysnapshotandupdatevolume) |
| `CreateAndAttachS3AccessPoint` | Creates an S3 access point and attaches it to an Amazon FSx volume. | [operations-1.md](operations-1.md#createandattachs3accesspoint) |
| `CreateBackup` | Creates a backup of an existing Amazon FSx for Windows File Server file system, Amazon FSx for Lustre file system, ... | [operations-1.md](operations-1.md#createbackup) |
| `CreateClusterPeer` | Creates a cluster peer relationship between an Amazon FSx for NetApp ONTAP file system and another ONTAP cluster. | [operations-1.md](operations-1.md#createclusterpeer) |
| `CreateDataRepositoryAssociation` | Creates an Amazon FSx for Lustre data repository association (DRA). | [operations-1.md](operations-1.md#createdatarepositoryassociation) |
| `CreateDataRepositoryTask` | Creates an Amazon FSx for Lustre data repository task. | [operations-1.md](operations-1.md#createdatarepositorytask) |
| `CreateFileCache` | Creates a new Amazon File Cache resource. | [operations-1.md](operations-1.md#createfilecache) |
| `CreateFileSystem` | Creates a new, empty Amazon FSx file system. | [operations-1.md](operations-1.md#createfilesystem) |
| `CreateFileSystemFromBackup` | Creates a new Amazon FSx for Lustre, Amazon FSx for Windows File Server, or Amazon FSx for OpenZFS file system from an ... | [operations-1.md](operations-1.md#createfilesystemfrombackup) |
| `CreateSnapmirrorPolicy` | Creates a SnapMirror policy for an Amazon FSx for NetApp ONTAP file system or storage virtual machine (SVM). | [operations-1.md](operations-1.md#createsnapmirrorpolicy) |
| `CreateSnapmirrorRelationship` | Creates a SnapMirror relationship that replicates data from a source volume to a destination volume on an Amazon FSx ... | [operations-1.md](operations-1.md#createsnapmirrorrelationship) |
| `CreateSnapshot` | Creates a snapshot of an existing Amazon FSx for OpenZFS or Amazon FSx for NetApp ONTAP volume. | [operations-1.md](operations-1.md#createsnapshot) |
| `CreateSnapshotPolicy` | Creates a snapshot policy for an Amazon FSx for NetApp ONTAP file system or storage virtual machine (SVM). | [operations-1.md](operations-1.md#createsnapshotpolicy) |
| `CreateStorageVirtualMachine` | Creates a storage virtual machine (SVM) for an Amazon FSx for ONTAP file system. | [operations-1.md](operations-1.md#createstoragevirtualmachine) |
| `CreateStorageVirtualMachinePeer` | Creates a storage virtual machine (SVM) peer relationship between an SVM on an Amazon FSx for NetApp ONTAP file system ... | [operations-1.md](operations-1.md#createstoragevirtualmachinepeer) |
| `CreateVolume` | Creates an FSx for ONTAP or Amazon FSx for OpenZFS storage volume. | [operations-1.md](operations-1.md#createvolume) |
| `CreateVolumeFromBackup` | Creates a new Amazon FSx for NetApp ONTAP volume from an existing Amazon FSx volume backup. | [operations-1.md](operations-1.md#createvolumefrombackup) |
| `DeleteBackup` | Deletes an Amazon FSx backup. | [operations-1.md](operations-1.md#deletebackup) |
| `DeleteClusterPeer` | Deletes an Amazon FSx for NetApp ONTAP cluster peer relationship. | [operations-1.md](operations-1.md#deleteclusterpeer) |
| `DeleteDataRepositoryAssociation` | Deletes a data repository association on an Amazon FSx for Lustre file system. | [operations-1.md](operations-1.md#deletedatarepositoryassociation) |
| `DeleteFileCache` | Deletes an Amazon File Cache resource. | [operations-1.md](operations-1.md#deletefilecache) |
| `DeleteFileSystem` | Deletes a file system. | [operations-1.md](operations-1.md#deletefilesystem) |
| `DeleteSnapmirrorPolicy` | Deletes an Amazon FSx for NetApp ONTAP SnapMirror policy. | [operations-1.md](operations-1.md#deletesnapmirrorpolicy) |
| `DeleteSnapmirrorRelationship` | Deletes an Amazon FSx for NetApp ONTAP SnapMirror relationship. | [operations-1.md](operations-1.md#deletesnapmirrorrelationship) |
| `DeleteSnapshot` | Deletes an Amazon FSx for OpenZFS or Amazon FSx for NetApp ONTAP snapshot. | [operations-1.md](operations-1.md#deletesnapshot) |
| `DeleteSnapshotPolicy` | Deletes an Amazon FSx for NetApp ONTAP snapshot policy. | [operations-1.md](operations-1.md#deletesnapshotpolicy) |
| `DeleteStorageVirtualMachine` | Deletes an existing Amazon FSx for ONTAP storage virtual machine (SVM). | [operations-1.md](operations-1.md#deletestoragevirtualmachine) |
| `DeleteStorageVirtualMachinePeer` | Deletes an Amazon FSx for NetApp ONTAP storage virtual machine (SVM) peer relationship. | [operations-1.md](operations-1.md#deletestoragevirtualmachinepeer) |
| `DeleteVolume` | Deletes an Amazon FSx for NetApp ONTAP or Amazon FSx for OpenZFS volume. | [operations-1.md](operations-1.md#deletevolume) |
| `DescribeBackups` | Returns the description of a specific Amazon FSx backup, if a `BackupIds` value is provided for that backup. | [operations-1.md](operations-1.md#describebackups) |
| `DescribeClusterPeers` | Returns the description of specific Amazon FSx for NetApp ONTAP cluster peers, if a `ClusterPeerIds` value is provided. | [operations-1.md](operations-1.md#describeclusterpeers) |
| `DescribeDataRepositoryAssociations` | Returns the description of specific Amazon FSx for Lustre or Amazon File Cache data repository associations, if one or ... | [operations-1.md](operations-1.md#describedatarepositoryassociations) |
| `DescribeDataRepositoryTasks` | Returns the description of specific Amazon FSx for Lustre or Amazon File Cache data repository tasks, if one or more ... | [operations-1.md](operations-1.md#describedatarepositorytasks) |
| `DescribeFileCaches` | Returns the description of a specific Amazon File Cache resource, if a `FileCacheIds` value is provided for that cache. | [operations-1.md](operations-1.md#describefilecaches) |
| `DescribeFileSystemAliases` | Returns the DNS aliases that are associated with the specified Amazon FSx for Windows File Server file system. | [operations-1.md](operations-1.md#describefilesystemaliases) |
| `DescribeFileSystems` | Returns the description of specific Amazon FSx file systems, if a `FileSystemIds` value is provided for that file ... | [operations-1.md](operations-1.md#describefilesystems) |
| `DescribeS3AccessPointAttachments` | Describes one or more S3 access points attached to Amazon FSx volumes. | [operations-1.md](operations-1.md#describes3accesspointattachments) |
| `DescribeSharedVpcConfiguration` | Indicates whether participant accounts in your organization can create Amazon FSx for NetApp ONTAP Multi-AZ file ... | [operations-1.md](operations-1.md#describesharedvpcconfiguration) |
| `DescribeSnapmirrorPolicies` | Returns the description of specific Amazon FSx for NetApp ONTAP SnapMirror policies, if a `SnapmirrorPolicyIds` value ... | [operations-1.md](operations-1.md#describesnapmirrorpolicies) |
| `DescribeSnapmirrorRelationships` | Returns the description of specific Amazon FSx for NetApp ONTAP SnapMirror relationships, if a ... | [operations-1.md](operations-1.md#describesnapmirrorrelationships) |
| `DescribeSnapshotPolicies` | Returns the description of specific Amazon FSx for NetApp ONTAP snapshot policies, if a `SnapshotPolicyIds` value is ... | [operations-1.md](operations-1.md#describesnapshotpolicies) |
| `DescribeSnapshots` | Returns the description of specific Amazon FSx for OpenZFS and Amazon FSx for NetApp ONTAP snapshots, if a ... | [operations-1.md](operations-1.md#describesnapshots) |
| `DescribeStorageVirtualMachinePeers` | Returns the description of specific Amazon FSx for NetApp ONTAP storage virtual machine (SVM) peers, if a ... | [operations-1.md](operations-1.md#describestoragevirtualmachinepeers) |
| `DescribeStorageVirtualMachines` | Describes one or more Amazon FSx for NetApp ONTAP storage virtual machines (SVMs). | [operations-1.md](operations-1.md#describestoragevirtualmachines) |
| `DescribeVolumes` | Describes one or more Amazon FSx for NetApp ONTAP or Amazon FSx for OpenZFS volumes. | [operations-1.md](operations-1.md#describevolumes) |
| `DetachAndDeleteS3AccessPoint` | Detaches an S3 access point from an Amazon FSx volume and deletes the S3 access point. | [operations-1.md](operations-1.md#detachanddeletes3accesspoint) |
| `DisassociateFileSystemAliases` | Use this action to disassociate, or remove, one or more Domain Name Service (DNS) aliases from an Amazon FSx for ... | [operations-1.md](operations-1.md#disassociatefilesystemaliases) |
| `ListTagsForResource` | Lists tags for Amazon FSx resources. | [operations-2.md](operations-2.md#listtagsforresource) |
| `ReleaseFileSystemNfsV3Locks` | Releases the file system lock from an Amazon FSx for OpenZFS file system. | [operations-2.md](operations-2.md#releasefilesystemnfsv3locks) |
| `RestoreVolumeFromSnapshot` | Returns an Amazon FSx for OpenZFS volume to the state saved by the specified snapshot. | [operations-2.md](operations-2.md#restorevolumefromsnapshot) |
| `StartMisconfiguredStateRecovery` | After performing steps to repair the Active Directory configuration of an FSx for Windows File Server file system, use ... | [operations-2.md](operations-2.md#startmisconfiguredstaterecovery) |
| `TagResource` | Tags an Amazon FSx resource. | [operations-2.md](operations-2.md#tagresource) |
| `UntagResource` | This action removes a tag from an Amazon FSx resource. | [operations-2.md](operations-2.md#untagresource) |
| `UpdateClusterPeer` | Updates an Amazon FSx for NetApp ONTAP cluster peer relationship. | [operations-2.md](operations-2.md#updateclusterpeer) |
| `UpdateDataRepositoryAssociation` | Updates the configuration of an existing data repository association on an Amazon FSx for Lustre file system. | [operations-2.md](operations-2.md#updatedatarepositoryassociation) |
| `UpdateFileCache` | Updates the configuration of an existing Amazon File Cache resource. | [operations-2.md](operations-2.md#updatefilecache) |
| `UpdateFileSystem` | Use this operation to update the configuration of an existing Amazon FSx file system. | [operations-2.md](operations-2.md#updatefilesystem) |
| `UpdateSharedVpcConfiguration` | Configures whether participant accounts in your organization can create Amazon FSx for NetApp ONTAP Multi-AZ file ... | [operations-2.md](operations-2.md#updatesharedvpcconfiguration) |
| `UpdateSnapmirrorPolicy` | Updates an Amazon FSx for NetApp ONTAP SnapMirror policy. | [operations-2.md](operations-2.md#updatesnapmirrorpolicy) |
| `UpdateSnapmirrorRelationship` | Updates an Amazon FSx for NetApp ONTAP SnapMirror relationship. | [operations-2.md](operations-2.md#updatesnapmirrorrelationship) |
| `UpdateSnapshot` | Updates an Amazon FSx for OpenZFS or Amazon FSx for NetApp ONTAP snapshot. | [operations-2.md](operations-2.md#updatesnapshot) |
| `UpdateSnapshotPolicy` | Updates an Amazon FSx for NetApp ONTAP snapshot policy. | [operations-2.md](operations-2.md#updatesnapshotpolicy) |
| `UpdateStorageVirtualMachine` | Updates an FSx for ONTAP storage virtual machine (SVM). | [operations-2.md](operations-2.md#updatestoragevirtualmachine) |
| `UpdateStorageVirtualMachinePeer` | Updates an Amazon FSx for NetApp ONTAP storage virtual machine (SVM) peer relationship. | [operations-2.md](operations-2.md#updatestoragevirtualmachinepeer) |
| `UpdateVolume` | Updates the configuration of an Amazon FSx for NetApp ONTAP or Amazon FSx for OpenZFS volume. | [operations-2.md](operations-2.md#updatevolume) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `fsx`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `fsx`. | [shapes-2.md](shapes-2.md) |
| Data types (shapes-3) | Structures, unions, enums and errors referenced by the operations of `fsx`. | [shapes-3.md](shapes-3.md) |
