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
| Data types | Structures, unions, enums and errors referenced by the operations of `storage-gateway`. | [shapes-1.md](shapes-1.md) |

## Notes

- Availability: the model description of the service `StorageGateway_20130630` says "Amazon FSx File Gateway is no longer available to new customers. Existing customers of FSx File Gateway can continue to use the service normally. For capabilities similar to FSx File Gateway, visit [this blog post](https://aws.amazon.com/blogs/storage/switch-your-file-share-access-from-amazon-fsx-file-gateway-to-amazon-fsx-for-windows-file-server/).".
- Source: the pages in this directory are generated from `https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/storage-gateway/service/2013-06-30/storage-gateway-2013-06-30` (commit `5f67801665323ce243c208079783ed895324e99a`).
