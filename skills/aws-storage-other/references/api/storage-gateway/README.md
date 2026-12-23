# AWS Storage Gateway API (storage-gateway)

| Name | Description | Path |
|---|---|---|
| `ActivateGateway` | Activates the gateway you previously deployed on your host. | [operations-1.md](operations-1.md#activategateway) |
| `AddCache` | Configures one or more gateway local disks as cache for a gateway. | [operations-1.md](operations-1.md#addcache) |
| `AddTagsToResource` | Adds one or more tags to the specified resource. | [operations-1.md](operations-1.md#addtagstoresource) |
| `AddUploadBuffer` | Configures one or more gateway local disks as upload buffer for a specified gateway. | [operations-1.md](operations-1.md#adduploadbuffer) |
| `AddWorkingStorage` | Configures one or more gateway local disks as working storage for a gateway. | [operations-1.md](operations-1.md#addworkingstorage) |
| `AssignTapePool` | Assigns a tape to a tape pool for archiving. | [operations-1.md](operations-1.md#assigntapepool) |
| `AssociateFileSystem` | Associate an Amazon FSx file system with the FSx File Gateway. | [operations-1.md](operations-1.md#associatefilesystem) |
| `AttachVolume` | Connects a volume to an iSCSI connection and then attaches the volume to the specified gateway. | [operations-1.md](operations-1.md#attachvolume) |
| `CancelArchival` | Cancels archiving of a virtual tape to the virtual tape shelf (VTS) after the archiving process is initiated. | [operations-1.md](operations-1.md#cancelarchival) |
| `CancelCacheReport` | Cancels generation of a specified cache report. | [operations-1.md](operations-1.md#cancelcachereport) |
| `CancelRetrieval` | Cancels retrieval of a virtual tape from the virtual tape shelf (VTS) to a gateway after the retrieval process is ... | [operations-1.md](operations-1.md#cancelretrieval) |
| `CreateCachediSCSIVolume` | Creates a cached volume on a specified cached volume gateway. | [operations-1.md](operations-1.md#createcachediscsivolume) |
| `CreateNFSFileShare` | Creates a Network File System (NFS) file share on an existing S3 File Gateway. | [operations-1.md](operations-1.md#createnfsfileshare) |
| `CreateSMBFileShare` | Creates a Server Message Block (SMB) file share on an existing S3 File Gateway. | [operations-1.md](operations-1.md#createsmbfileshare) |
| `CreateSnapshot` | Initiates a snapshot of a volume. | [operations-1.md](operations-1.md#createsnapshot) |
| `CreateSnapshotFromVolumeRecoveryPoint` | Initiates a snapshot of a gateway from a volume recovery point. | [operations-1.md](operations-1.md#createsnapshotfromvolumerecoverypoint) |
| `CreateStorediSCSIVolume` | Creates a volume on a specified gateway. | [operations-1.md](operations-1.md#createstorediscsivolume) |
| `CreateTapePool` | Creates a new custom tape pool. | [operations-1.md](operations-1.md#createtapepool) |
| `CreateTapeWithBarcode` | Creates a virtual tape by using your own barcode. | [operations-1.md](operations-1.md#createtapewithbarcode) |
| `CreateTapes` | Creates one or more virtual tapes. | [operations-1.md](operations-1.md#createtapes) |
| `DeleteAutomaticTapeCreationPolicy` | Deletes the automatic tape creation policy of a gateway. | [operations-1.md](operations-1.md#deleteautomatictapecreationpolicy) |
| `DeleteBandwidthRateLimit` | Deletes the bandwidth rate limits of a gateway. | [operations-1.md](operations-1.md#deletebandwidthratelimit) |
| `DeleteCacheReport` | Deletes the specified cache report and any associated tags from the Storage Gateway database. | [operations-1.md](operations-1.md#deletecachereport) |
| `DeleteChapCredentials` | Deletes Challenge-Handshake Authentication Protocol (CHAP) credentials for a specified iSCSI target and initiator pair. | [operations-1.md](operations-1.md#deletechapcredentials) |
| `DeleteFileShare` | Deletes a file share from an S3 File Gateway. | [operations-1.md](operations-1.md#deletefileshare) |
| `DeleteGateway` | Deletes a gateway. | [operations-1.md](operations-1.md#deletegateway) |
| `DeleteSnapshotSchedule` | Deletes a snapshot of a volume. | [operations-1.md](operations-1.md#deletesnapshotschedule) |
| `DeleteTape` | Deletes the specified virtual tape. | [operations-1.md](operations-1.md#deletetape) |
| `DeleteTapeArchive` | Deletes the specified virtual tape from the virtual tape shelf (VTS). | [operations-1.md](operations-1.md#deletetapearchive) |
| `DeleteTapePool` | Delete a custom tape pool. | [operations-1.md](operations-1.md#deletetapepool) |
| `DeleteVolume` | Deletes the specified storage volume that you previously created using the CreateCachediSCSIVolume or ... | [operations-1.md](operations-1.md#deletevolume) |
| `DescribeAvailabilityMonitorTest` | Returns information about the most recent high availability monitoring test that was performed on the host in a cluster. | [operations-1.md](operations-1.md#describeavailabilitymonitortest) |
| `DescribeBandwidthRateLimit` | Returns the bandwidth rate limits of a gateway. | [operations-1.md](operations-1.md#describebandwidthratelimit) |
| `DescribeBandwidthRateLimitSchedule` | Returns information about the bandwidth rate limit schedule of a gateway. | [operations-1.md](operations-1.md#describebandwidthratelimitschedule) |
| `DescribeCache` | Returns information about the cache of a gateway. | [operations-1.md](operations-1.md#describecache) |
| `DescribeCacheReport` | Returns information about the specified cache report, including completion status and generation progress. | [operations-1.md](operations-1.md#describecachereport) |
| `DescribeCachediSCSIVolumes` | Returns a description of the gateway volumes specified in the request. | [operations-1.md](operations-1.md#describecachediscsivolumes) |
| `DescribeChapCredentials` | Returns an array of Challenge-Handshake Authentication Protocol (CHAP) credentials information for a specified iSCSI ... | [operations-1.md](operations-1.md#describechapcredentials) |
| `DescribeFileSystemAssociations` | Gets the file system association information. | [operations-1.md](operations-1.md#describefilesystemassociations) |
| `DescribeGatewayInformation` | Returns metadata about a gateway such as its name, network interfaces, time zone, status, and software version. | [operations-2.md](operations-2.md#describegatewayinformation) |
| `DescribeMaintenanceStartTime` | Returns your gateway's maintenance window schedule information, with values for monthly or weekly cadence, specific day ... | [operations-2.md](operations-2.md#describemaintenancestarttime) |
| `DescribeNFSFileShares` | Gets a description for one or more Network File System (NFS) file shares from an S3 File Gateway. | [operations-2.md](operations-2.md#describenfsfileshares) |
| `DescribeSMBFileShares` | Gets a description for one or more Server Message Block (SMB) file shares from a S3 File Gateway. | [operations-2.md](operations-2.md#describesmbfileshares) |
| `DescribeSMBSettings` | Gets a description of a Server Message Block (SMB) file share settings from a file gateway. | [operations-2.md](operations-2.md#describesmbsettings) |
| `DescribeSnapshotSchedule` | Describes the snapshot schedule for the specified gateway volume. | [operations-2.md](operations-2.md#describesnapshotschedule) |
| `DescribeStorediSCSIVolumes` | Returns the description of the gateway volumes specified in the request. | [operations-2.md](operations-2.md#describestorediscsivolumes) |
| `DescribeTapeArchives` | Returns a description of specified virtual tapes in the virtual tape shelf (VTS). | [operations-2.md](operations-2.md#describetapearchives) |
| `DescribeTapeRecoveryPoints` | Returns a list of virtual tape recovery points that are available for the specified tape gateway. | [operations-2.md](operations-2.md#describetaperecoverypoints) |
| `DescribeTapes` | Returns a description of virtual tapes that correspond to the specified Amazon Resource Names (ARNs). | [operations-2.md](operations-2.md#describetapes) |
| `DescribeUploadBuffer` | Returns information about the upload buffer of a gateway. | [operations-2.md](operations-2.md#describeuploadbuffer) |
| `DescribeVTLDevices` | Returns a description of virtual tape library (VTL) devices for the specified tape gateway. | [operations-2.md](operations-2.md#describevtldevices) |
| `DescribeWorkingStorage` | Returns information about the working storage of a gateway. | [operations-2.md](operations-2.md#describeworkingstorage) |
| `DetachVolume` | Disconnects a volume from an iSCSI connection and then detaches the volume from the specified gateway. | [operations-2.md](operations-2.md#detachvolume) |
| `DisableGateway` | Disables a tape gateway when the gateway is no longer functioning. | [operations-2.md](operations-2.md#disablegateway) |
| `DisassociateFileSystem` | Disassociates an Amazon FSx file system from the specified gateway. | [operations-2.md](operations-2.md#disassociatefilesystem) |
| `EvictFilesFailingUpload` | Starts a process that cleans the specified file share's cache of file entries that are failing upload to Amazon S3. | [operations-2.md](operations-2.md#evictfilesfailingupload) |
| `JoinDomain` | Adds a file gateway to an Active Directory domain. | [operations-2.md](operations-2.md#joindomain) |
| `ListAutomaticTapeCreationPolicies` | Lists the automatic tape creation policies for a gateway. | [operations-2.md](operations-2.md#listautomatictapecreationpolicies) |
| `ListCacheReports` | Returns a list of existing cache reports for all file shares associated with your Amazon Web Services account. | [operations-2.md](operations-2.md#listcachereports) |
| `ListFileShares` | Gets a list of the file shares for a specific S3 File Gateway, or the list of file shares that belong to the calling ... | [operations-2.md](operations-2.md#listfileshares) |
| `ListFileSystemAssociations` | Gets a list of `FileSystemAssociationSummary` objects. | [operations-2.md](operations-2.md#listfilesystemassociations) |
| `ListGateways` | Lists gateways owned by an Amazon Web Services account in an Amazon Web Services Region specified in the request. | [operations-2.md](operations-2.md#listgateways) |
| `ListLocalDisks` | Returns a list of the gateway's local disks. | [operations-2.md](operations-2.md#listlocaldisks) |
| `ListTagsForResource` | Lists the tags that have been added to the specified resource. | [operations-2.md](operations-2.md#listtagsforresource) |
| `ListTapePools` | Lists custom tape pools. | [operations-2.md](operations-2.md#listtapepools) |
| `ListTapes` | Lists virtual tapes in your virtual tape library (VTL) and your virtual tape shelf (VTS). | [operations-2.md](operations-2.md#listtapes) |
| `ListVolumeInitiators` | Lists iSCSI initiators that are connected to a volume. | [operations-2.md](operations-2.md#listvolumeinitiators) |
| `ListVolumeRecoveryPoints` | Lists the recovery points for a specified gateway. | [operations-2.md](operations-2.md#listvolumerecoverypoints) |
| `ListVolumes` | Lists the iSCSI stored volumes of a gateway. | [operations-2.md](operations-2.md#listvolumes) |
| `NotifyWhenUploaded` | Sends you notification through Amazon EventBridge when all files written to your file share have been uploaded to ... | [operations-2.md](operations-2.md#notifywhenuploaded) |
| `RefreshCache` | Refreshes the cached inventory of objects for the specified file share. | [operations-2.md](operations-2.md#refreshcache) |
| `RemoveTagsFromResource` | Removes one or more tags from the specified resource. | [operations-2.md](operations-2.md#removetagsfromresource) |
| `ResetCache` | Resets all cache disks that have encountered an error and makes the disks available for reconfiguration as cache ... | [operations-2.md](operations-2.md#resetcache) |
| `RetrieveTapeArchive` | Retrieves an archived virtual tape from the virtual tape shelf (VTS) to a tape gateway. | [operations-2.md](operations-2.md#retrievetapearchive) |
| `RetrieveTapeRecoveryPoint` | Retrieves the recovery point for the specified virtual tape. | [operations-2.md](operations-2.md#retrievetaperecoverypoint) |
| `SetLocalConsolePassword` | Sets the password for your VM local console. | [operations-2.md](operations-2.md#setlocalconsolepassword) |
| `SetSMBGuestPassword` | Sets the password for the guest user `smbguest`. | [operations-2.md](operations-2.md#setsmbguestpassword) |
| `ShutdownGateway` | Shuts down a Tape Gateway or Volume Gateway. | [operations-3.md](operations-3.md#shutdowngateway) |
| `StartAvailabilityMonitorTest` | Start a test that verifies that the specified gateway is configured for High Availability monitoring in your host ... | [operations-3.md](operations-3.md#startavailabilitymonitortest) |
| `StartCacheReport` | Starts generating a report of the file metadata currently cached by an S3 File Gateway for a specific file share. | [operations-3.md](operations-3.md#startcachereport) |
| `StartGateway` | Starts a gateway that you previously shut down (see ShutdownGateway). | [operations-3.md](operations-3.md#startgateway) |
| `UpdateAutomaticTapeCreationPolicy` | Updates the automatic tape creation policy of a gateway. | [operations-3.md](operations-3.md#updateautomatictapecreationpolicy) |
| `UpdateBandwidthRateLimit` | Updates the bandwidth rate limits of a gateway. | [operations-3.md](operations-3.md#updatebandwidthratelimit) |
| `UpdateBandwidthRateLimitSchedule` | Updates the bandwidth rate limit schedule for a specified gateway. | [operations-3.md](operations-3.md#updatebandwidthratelimitschedule) |
| `UpdateChapCredentials` | Updates the Challenge-Handshake Authentication Protocol (CHAP) credentials for a specified iSCSI target. | [operations-3.md](operations-3.md#updatechapcredentials) |
| `UpdateFileSystemAssociation` | Updates a file system association. | [operations-3.md](operations-3.md#updatefilesystemassociation) |
| `UpdateGatewayInformation` | Updates a gateway's metadata, which includes the gateway's name, time zone, and metadata cache size. | [operations-3.md](operations-3.md#updategatewayinformation) |
| `UpdateGatewaySoftwareNow` | Updates the gateway virtual machine (VM) software. | [operations-3.md](operations-3.md#updategatewaysoftwarenow) |
| `UpdateMaintenanceStartTime` | Updates a gateway's maintenance window schedule, with settings for monthly or weekly cadence, specific day and time to ... | [operations-3.md](operations-3.md#updatemaintenancestarttime) |
| `UpdateNFSFileShare` | Updates a Network File System (NFS) file share. | [operations-3.md](operations-3.md#updatenfsfileshare) |
| `UpdateSMBFileShare` | Updates a Server Message Block (SMB) file share. | [operations-3.md](operations-3.md#updatesmbfileshare) |
| `UpdateSMBFileShareVisibility` | Controls whether the shares on an S3 File Gateway are visible in a net view or browse list. | [operations-3.md](operations-3.md#updatesmbfilesharevisibility) |
| `UpdateSMBLdapsSettings` | Sets the transport that an Amazon S3 file gateway uses to communicate with your Active Directory domain controllers, ... | [operations-3.md](operations-3.md#updatesmbldapssettings) |
| `UpdateSMBLocalGroups` | Updates the list of Active Directory users and groups that have special permissions for SMB file shares on the gateway. | [operations-3.md](operations-3.md#updatesmblocalgroups) |
| `UpdateSMBSecurityStrategy` | Updates the SMB security strategy level for an Amazon S3 file gateway. | [operations-3.md](operations-3.md#updatesmbsecuritystrategy) |
| `UpdateSnapshotSchedule` | Updates a snapshot schedule configured for a gateway volume. | [operations-3.md](operations-3.md#updatesnapshotschedule) |
| `UpdateVTLDeviceType` | Updates the type of medium changer in a tape gateway. | [operations-3.md](operations-3.md#updatevtldevicetype) |
| Data types | Structures, unions, enums and errors referenced by the operations of `storage-gateway`. | [shapes-1.md](shapes-1.md) |

## Notes

- Availability: the model description of the service `StorageGateway_20130630` says "Amazon FSx File Gateway is no longer available to new customers. Existing customers of FSx File Gateway can continue to use the service normally. For capabilities similar to FSx File Gateway, visit [this blog post](https://aws.amazon.com/blogs/storage/switch-your-file-share-access-from-amazon-fsx-file-gateway-to-amazon-fsx-for-windows-file-server/)." (Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/storage-gateway/service/2013-06-30/storage-gateway-2013-06-30.json).
