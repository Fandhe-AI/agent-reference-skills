---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_storagegateway.html
---

# AWS Storage Gateway IAM actions, resources and condition keys (`storagegateway`)

## Signature / Usage

Use `storagegateway:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `storagegateway` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/storagegateway/latest/vgw/DeletingASnapshot.html (lines 174-199 of its Markdown twin https://docs.aws.amazon.com/storagegateway/latest/vgw/DeletingASnapshot.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
      "Version":"2012-10-17",
      "Statement": [
          {
              "Sid": "StmtEC2Snapshots",
              "Effect": "Allow",
              "Action": [
                  "ec2:DeleteSnapshot",
                  "ec2:DescribeSnapshots"
              ],
              "Resource": [
                  "*"
              ]
          },
          {
              "Sid": "StmtSgwListVolumes",
              "Effect": "Allow",
              "Action": [
                  "storagegateway:ListVolumes"
              ],
              "Resource": [
                  "*"
              ]
          }
      ]
  }
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `storagegateway:ActivateGateway` | Grants permission to activate the gateway you previously deployed on your host | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `storagegateway:AddCache` | Grants permission to configure one or more gateway local disks as cache for a cached-volume gateway | Write | gateway\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:AddTagsToResource` | Grants permission to add one or more tags to the specified resource | Tagging, Write | cache-report, fs-association, gateway, share, tape, tapepool, volume | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `storagegateway:AddUploadBuffer` | Grants permission to configure one or more gateway local disks as upload buffer for a specified gateway | Write | gateway\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:AddWorkingStorage` | Grants permission to configure one or more gateway local disks as working storage for a gateway | Write | gateway\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:AssignTapePool` | Grants permission to move a tape to the target pool specified | Write | tape\*, tapepool\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:AssociateFileSystem` | Grants permission to associate an Amazon FSx file system with the Amazon FSx file gateway | Write | gateway\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `storagegateway:AttachVolume` | Grants permission to connect a volume to an iSCSI connection and then attaches the volume to the specified gateway | Write | gateway\*, volume\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:BypassGovernanceRetention` | Grants permission to allow the governance retention lock on a pool to be bypassed | Write | tapepool\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:CancelArchival` | Grants permission to cancel archiving of a virtual tape to the virtual tape shelf (VTS) after the archiving process is initiated | Write | gateway\*, tape\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:CancelCacheReport` | Grants permission to cancel a cache report | Write | cache-report\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:CancelRetrieval` | Grants permission to cancel retrieval of a virtual tape from the virtual tape shelf (VTS) to a gateway after the retrieval process is initiated | Write | gateway\*, tape\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:CreateCachediSCSIVolume` | Grants permission to create a cached volume on a specified cached gateway. This operation is supported only for the gateway-cached volume architecture | Write | gateway\*, volume\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `storagegateway:CreateNFSFileShare` | Grants permission to create a NFS file share on an existing file gateway | Write | gateway\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `storagegateway:CreateSMBFileShare` | Grants permission to create a SMB file share on an existing file gateway | Write | gateway\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `storagegateway:CreateSnapshot` | Grants permission to initiate a snapshot of a volume | Write | volume\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `storagegateway:CreateSnapshotFromVolumeRecoveryPoint` | Grants permission to initiate a snapshot of a gateway from a volume recovery point | Write | volume\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `storagegateway:CreateStorediSCSIVolume` | Grants permission to create a volume on a specified gateway | Write | gateway\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `storagegateway:CreateTapePool` | Grants permission to create a tape pool | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `storagegateway:CreateTapeWithBarcode` | Grants permission to create a virtual tape by using your own barcode | Write | gateway\*, tapepool\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `storagegateway:CreateTapes` | Grants permission to create one or more virtual tapes. You write data to the virtual tapes and then archive the tapes | Write | gateway\*, tapepool\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `storagegateway:DeleteAutomaticTapeCreationPolicy` | Grants permission to delete the automatic tape creation policy configured on a gateway-VTL | Write | gateway\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:DeleteBandwidthRateLimit` | Grants permission to delete the bandwidth rate limits of a gateway | Write | gateway\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:DeleteCacheReport` | Grants permission to delete the metadata associated with a cache report | Write | cache-report\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:DeleteChapCredentials` | Grants permission to delete Challenge-Handshake Authentication Protocol (CHAP) credentials for a specified iSCSI target and initiator pair | Write | target\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:DeleteFileShare` | Grants permission to delete a file share from a file gateway | Write | share\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:DeleteGateway` | Grants permission to delete a gateway | Write | gateway\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:DeleteSnapshotSchedule` | Grants permission to delete a snapshot of a volume | Write | volume\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:DeleteTape` | Grants permission to delete the specified virtual tape | Write | gateway\*, tape\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:DeleteTapeArchive` | Grants permission to delete the specified virtual tape from the virtual tape shelf (VTS) | Write | not listed | not listed |
| `storagegateway:DeleteTapePool` | Grants permission to delete the specified tape pool | Write | tapepool\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:DeleteVolume` | Grants permission to delete the specified gateway volume that you previously created using the CreateCachediSCSIVolume or CreateStorediSCSIVolume API | Write | volume\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:DescribeAvailabilityMonitorTest` | Grants permission to get the information about the most recent high availability monitoring test that was performed on the gateway | Read | gateway\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:DescribeBandwidthRateLimit` | Grants permission to get the bandwidth rate limits of a gateway | Read | gateway\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:DescribeBandwidthRateLimitSchedule` | Grants permission to get the bandwidth rate limit schedule of a gateway | Read | gateway\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:DescribeCache` | Grants permission to get information about the cache of a gateway. This operation is supported only for the gateway-cached volume architecture | Read | gateway\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:DescribeCacheReport` | Grants permission to get a description of a cache report | Read | cache-report\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:DescribeCachediSCSIVolumes` | Grants permission to get a description of the gateway volumes specified in the request. This operation is supported only for the gateway-cached volume architecture | Read | volume\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:DescribeChapCredentials` | Grants permission to get an array of Challenge-Handshake Authentication Protocol (CHAP) credentials information for a specified iSCSI target, one for each target-initiator pair | Read | target\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:DescribeFileSystemAssociations` | Grants permission to get a description for one or more file system associations | Read | fs-association\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:DescribeGatewayInformation` | Grants permission to get metadata about a gateway such as its name, network interfaces, configured time zone, and the state (whether the gateway is running or not) | Read | gateway\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:DescribeMaintenanceStartTime` | Grants permission to get your gateway's weekly maintenance start time including the day and time of the week | Read | gateway\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:DescribeNFSFileShares` | Grants permission to get a description for one or more file shares from a file gateway | Read | share\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:DescribeSMBFileShares` | Grants permission to get a description for one or more file shares from a file gateway | Read | share\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:DescribeSMBSettings` | Grants permission to get a description of a Server Message Block (SMB) file share settings from a file gateway | Read | gateway\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:DescribeSnapshotSchedule` | Grants permission to describe the snapshot schedule for the specified gateway volume | Read | volume\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:DescribeStorediSCSIVolumes` | Grants permission to get the description of the gateway volumes specified in the request | Read | volume\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:DescribeTapeArchives` | Grants permission to get a description of specified virtual tapes in the virtual tape shelf (VTS) | Read | not listed | not listed |
| `storagegateway:DescribeTapeRecoveryPoints` | Grants permission to get a list of virtual tape recovery points that are available for the specified gateway-VTL | Read | gateway\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:DescribeTapes` | Grants permission to get a description of the specified Amazon Resource Name (ARN) of virtual tapes | Read | gateway\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:DescribeUploadBuffer` | Grants permission to get information about the upload buffer of a gateway | Read | gateway\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:DescribeVTLDevices` | Grants permission to get a description of virtual tape library (VTL) devices for the specified gateway | Read | gateway\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:DescribeWorkingStorage` | Grants permission to get information about the working storage of a gateway | Read | gateway\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:DetachVolume` | Grants permission to disconnect a volume from an iSCSI connection and then detaches the volume from the specified gateway | Write | volume\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:DisableGateway` | Grants permission to disable a gateway when the gateway is no longer functioning | Write | gateway\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:DisassociateFileSystem` | Grants permission to disassociate an Amazon FSx file system from an Amazon FSx file gateway | Write | fs-association\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:EvictFilesFailingUpload` | Grants permission to clean a share's cache of file entries that are failing upload to Amazon S3 | Write | share\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:JoinDomain` | Grants permission to enable you to join an Active Directory Domain | Write | gateway\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:ListAutomaticTapeCreationPolicies` | Grants permission to list the automatic tape creation policies configured on the specified gateway-VTL or all gateway-VTLs owned by your AWS account | List | not listed | not listed |
| `storagegateway:ListCacheReports` | Grants permission to get a list of the cache reports owned by your AWS account | List | not listed | not listed |
| `storagegateway:ListFileShares` | Grants permission to get a list of the file shares for a specific file gateway, or the list of file shares owned by your AWS account | List | not listed | not listed |
| `storagegateway:ListFileSystemAssociations` | Grants permission to get a list of the file system associations for the specified gateway | List | not listed | not listed |
| `storagegateway:ListGateways` | Grants permission to list gateways owned by an AWS account in a region specified in the request. The returned list is ordered by gateway Amazon Resource Name (ARN) | List | not listed | not listed |
| `storagegateway:ListLocalDisks` | Grants permission to get a list of the gateway's local disks | List | gateway\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:ListTagsForResource` | Grants permission to get the tags that have been added to the specified resource | List | gateway, share, tape, volume | `aws:ResourceTag/${TagKey}` |
| `storagegateway:ListTapePools` | Grants permission to list tape pools owned by your AWS account | List | not listed | not listed |
| `storagegateway:ListTapes` | Grants permission to list virtual tapes in your virtual tape library (VTL) and your virtual tape shelf (VTS) | List | not listed | not listed |
| `storagegateway:ListVolumeInitiators` | Grants permission to list iSCSI initiators that are connected to a volume | List | volume\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:ListVolumeRecoveryPoints` | Grants permission to list the recovery points for a specified gateway | List | gateway\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:ListVolumes` | Grants permission to list the iSCSI stored volumes of a gateway | List | not listed | not listed |
| `storagegateway:NotifyWhenUploaded` | Grants permission to send you a notification through CloudWatch Events when all files written to your NFS file share have been uploaded to Amazon S3 | Write | share\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:RefreshCache` | Grants permission to refresh the cache for the specified file share | Write | share\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:RemoveTagsFromResource` | Grants permission to remove one or more tags from the specified resource | Tagging, Write | cache-report, fs-association, gateway, share, tape, tapepool, volume | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `storagegateway:ResetCache` | Grants permission to reset all cache disks that have encountered a error and makes the disks available for reconfiguration as cache storage | Write | gateway\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:RetrieveTapeArchive` | Grants permission to retrieve an archived virtual tape from the virtual tape shelf (VTS) to a gateway-VTL | Write | gateway\*, tape\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:RetrieveTapeRecoveryPoint` | Grants permission to retrieve the recovery point for the specified virtual tape | Write | gateway\*, tape\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:SetLocalConsolePassword` | Grants permission to set the password for your VM local console | Write | gateway\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:SetSMBGuestPassword` | Grants permission to set the password for SMB Guest user | Write | gateway\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:ShutdownGateway` | Grants permission to shut down a gateway | Write | gateway\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:StartAvailabilityMonitorTest` | Grants permission to start a test that verifies that the specified gateway is configured for High Availability monitoring in your host environment | Write | gateway\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:StartCacheReport` | Grants permission to start a cache report for an existing file share | Write | share\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `storagegateway:StartGateway` | Grants permission to start a gateway that you previously shut down | Write | gateway\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:UpdateAutomaticTapeCreationPolicy` | Grants permission to update the automatic tape creation policy configured on a gateway-VTL | Write | gateway\*, tapepool\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:UpdateBandwidthRateLimit` | Grants permission to update the bandwidth rate limits of a gateway | Write | gateway\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:UpdateBandwidthRateLimitSchedule` | Grants permission to update the bandwidth rate limit schedule of a gateway | Write | gateway\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:UpdateChapCredentials` | Grants permission to update the Challenge-Handshake Authentication Protocol (CHAP) credentials for a specified iSCSI target | Write | target\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:UpdateFileSystemAssociation` | Grants permission to update a file system association | Write | fs-association\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:UpdateGatewayInformation` | Grants permission to update a gateway's metadata, which includes the gateway's name and time zone | Write | gateway\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:UpdateGatewaySoftwareNow` | Grants permission to update the gateway virtual machine (VM) software | Write | gateway\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:UpdateMaintenanceStartTime` | Grants permission to update a gateway's weekly maintenance start time information, including day and time of the week. The maintenance time is the time in your gateway's time zone | Write | gateway\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:UpdateNFSFileShare` | Grants permission to update a NFS file share | Write | share\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:UpdateSMBFileShare` | Grants permission to update a SMB file share | Write | share\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:UpdateSMBFileShareVisibility` | Grants permission to update whether the shares on a gateway are visible in a net view or browse list | Write | gateway\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:UpdateSMBLdapsSettings` | Grants permission to update the LDAP settings for Active Directory on a file gateway | Write | gateway\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:UpdateSMBLocalGroups` | Grants permission to update the list of Active Directory users and groups that have special permissions for SMB file shares on the gateway | Write | gateway\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:UpdateSMBSecurityStrategy` | Grants permission to update the SMB security strategy on a file gateway | Write | gateway\* | `aws:ResourceTag/${TagKey}` |
| `storagegateway:UpdateSnapshotSchedule` | Grants permission to update a snapshot schedule configured for a gateway volume | Write | volume\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `storagegateway:UpdateVTLDeviceType` | Grants permission to update the type of medium changer in a gateway-VTL | Write | device\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `cache-report` | `arn:${Partition}:storagegateway:${Region}:${Account}:share/${ShareId}/cache-report/${CacheReportId}` | `aws:ResourceTag/${TagKey}` |
| `device` | `arn:${Partition}:storagegateway:${Region}:${Account}:gateway/${GatewayId}/device/${Vtldevice}` | `aws:ResourceTag/${TagKey}` |
| `fs-association` | `arn:${Partition}:storagegateway:${Region}:${Account}:fs-association/${FsaId}` | `aws:ResourceTag/${TagKey}` |
| `gateway` | `arn:${Partition}:storagegateway:${Region}:${Account}:gateway/${GatewayId}` | `aws:ResourceTag/${TagKey}` |
| `share` | `arn:${Partition}:storagegateway:${Region}:${Account}:share/${ShareId}` | `aws:ResourceTag/${TagKey}` |
| `tape` | `arn:${Partition}:storagegateway:${Region}:${Account}:tape/${TapeBarcode}` | `aws:ResourceTag/${TagKey}` |
| `tapepool` | `arn:${Partition}:storagegateway:${Region}:${Account}:tapepool/${PoolId}` | `aws:ResourceTag/${TagKey}` |
| `target` | `arn:${Partition}:storagegateway:${Region}:${Account}:gateway/${GatewayId}/target/${IscsiTarget}` | `aws:ResourceTag/${TagKey}` |
| `volume` | `arn:${Partition}:storagegateway:${Region}:${Account}:gateway/${GatewayId}/volume/${VolumeId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the allowed set of values for each of the tags | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tag-value associated with the resource | String |
| `aws:TagKeys` | Filters access by the presence of mandatory tags in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `ActivateGateway` | not listed | `storagegateway:ActivateGateway`, `storagegateway:AddTagsToResource` |
| `AddCache` | not listed | `storagegateway:AddCache` |
| `AddTagsToResource` | not listed | `storagegateway:AddTagsToResource` |
| `AddUploadBuffer` | not listed | `storagegateway:AddUploadBuffer` |
| `AddWorkingStorage` | not listed | `storagegateway:AddWorkingStorage` |
| `AssignTapePool` | not listed | `storagegateway:AssignTapePool`, `storagegateway:BypassGovernanceRetention` |
| `AssociateFileSystem` | not listed | `storagegateway:AddTagsToResource`, `storagegateway:AssociateFileSystem` |
| `AttachVolume` | not listed | `storagegateway:AttachVolume` |
| `CancelArchival` | not listed | `storagegateway:CancelArchival` |
| `CancelCacheReport` | not listed | `storagegateway:CancelCacheReport` |
| `CancelRetrieval` | not listed | `storagegateway:CancelRetrieval` |
| `CreateCachediSCSIVolume` | not listed | `storagegateway:AddTagsToResource`, `storagegateway:CreateCachediSCSIVolume` |
| `CreateNFSFileShare` | not listed | `storagegateway:AddTagsToResource`, `storagegateway:CreateNFSFileShare`, `iam:PassRole` |
| `CreateSMBFileShare` | not listed | `storagegateway:AddTagsToResource`, `storagegateway:CreateSMBFileShare`, `iam:PassRole` |
| `CreateSnapshot` | not listed | `storagegateway:CreateSnapshot` |
| `CreateSnapshotFromVolumeRecoveryPoint` | not listed | `storagegateway:CreateSnapshotFromVolumeRecoveryPoint` |
| `CreateStorediSCSIVolume` | not listed | `storagegateway:AddTagsToResource`, `storagegateway:CreateStorediSCSIVolume` |
| `CreateTapePool` | not listed | `storagegateway:AddTagsToResource`, `storagegateway:CreateTapePool` |
| `CreateTapeWithBarcode` | not listed | `storagegateway:AddTagsToResource`, `storagegateway:CreateTapeWithBarcode` |
| `CreateTapes` | not listed | `storagegateway:AddTagsToResource`, `storagegateway:CreateTapes` |
| `DeleteAutomaticTapeCreationPolicy` | not listed | `storagegateway:DeleteAutomaticTapeCreationPolicy` |
| `DeleteBandwidthRateLimit` | not listed | `storagegateway:DeleteBandwidthRateLimit` |
| `DeleteCacheReport` | not listed | `storagegateway:DeleteCacheReport` |
| `DeleteChapCredentials` | not listed | `storagegateway:DeleteChapCredentials` |
| `DeleteFileShare` | not listed | `storagegateway:DeleteFileShare` |
| `DeleteGateway` | not listed | `storagegateway:DeleteGateway` |
| `DeleteSnapshotSchedule` | not listed | `storagegateway:DeleteSnapshotSchedule` |
| `DeleteTape` | not listed | `storagegateway:DeleteTape` |
| `DeleteTapeArchive` | not listed | `storagegateway:BypassGovernanceRetention`, `storagegateway:DeleteTapeArchive` |
| `DeleteTapePool` | not listed | `storagegateway:DeleteTapePool` |
| `DeleteVolume` | not listed | `storagegateway:DeleteVolume` |
| `DescribeAvailabilityMonitorTest` | not listed | `storagegateway:DescribeAvailabilityMonitorTest` |
| `DescribeBandwidthRateLimit` | not listed | `storagegateway:DescribeBandwidthRateLimit` |
| `DescribeBandwidthRateLimitSchedule` | not listed | `storagegateway:DescribeBandwidthRateLimitSchedule` |
| `DescribeCache` | not listed | `storagegateway:DescribeCache` |
| `DescribeCacheReport` | not listed | `storagegateway:DescribeCacheReport` |
| `DescribeCachediSCSIVolumes` | not listed | `storagegateway:DescribeCachediSCSIVolumes` |
| `DescribeChapCredentials` | not listed | `storagegateway:DescribeChapCredentials` |
| `DescribeFileSystemAssociations` | not listed | `storagegateway:DescribeFileSystemAssociations` |
| `DescribeGatewayInformation` | not listed | `storagegateway:DescribeGatewayInformation` |
| `DescribeMaintenanceStartTime` | not listed | `storagegateway:DescribeMaintenanceStartTime` |
| `DescribeNFSFileShares` | not listed | `storagegateway:DescribeNFSFileShares` |
| `DescribeSMBFileShares` | not listed | `storagegateway:DescribeSMBFileShares` |
| `DescribeSMBSettings` | not listed | `storagegateway:DescribeSMBSettings` |
| `DescribeSnapshotSchedule` | not listed | `storagegateway:DescribeSnapshotSchedule` |
| `DescribeStorediSCSIVolumes` | not listed | `storagegateway:DescribeStorediSCSIVolumes` |
| `DescribeTapeArchives` | not listed | `storagegateway:DescribeTapeArchives` |
| `DescribeTapeRecoveryPoints` | not listed | `storagegateway:DescribeTapeRecoveryPoints` |
| `DescribeTapes` | not listed | `storagegateway:DescribeTapes` |
| `DescribeUploadBuffer` | not listed | `storagegateway:DescribeUploadBuffer` |
| `DescribeVTLDevices` | not listed | `storagegateway:DescribeVTLDevices` |
| `DescribeWorkingStorage` | not listed | `storagegateway:DescribeWorkingStorage` |
| `DetachVolume` | not listed | `storagegateway:DetachVolume` |
| `DisableGateway` | not listed | `storagegateway:DisableGateway` |
| `DisassociateFileSystem` | not listed | `storagegateway:DisassociateFileSystem` |
| `EvictFilesFailingUpload` | not listed | `storagegateway:EvictFilesFailingUpload` |
| `JoinDomain` | not listed | `storagegateway:JoinDomain` |
| `ListAutomaticTapeCreationPolicies` | not listed | `storagegateway:ListAutomaticTapeCreationPolicies` |
| `ListCacheReports` | not listed | `storagegateway:ListCacheReports` |
| `ListFileShares` | not listed | `storagegateway:ListFileShares` |
| `ListFileSystemAssociations` | not listed | `storagegateway:ListFileSystemAssociations` |
| `ListGateways` | not listed | `storagegateway:ListGateways` |
| `ListLocalDisks` | not listed | `storagegateway:ListLocalDisks` |
| `ListTagsForResource` | not listed | `storagegateway:ListTagsForResource` |
| `ListTapePools` | not listed | `storagegateway:ListTapePools` |
| `ListTapes` | not listed | `storagegateway:ListTapes` |
| `ListVolumeInitiators` | not listed | `storagegateway:ListVolumeInitiators` |
| `ListVolumeRecoveryPoints` | not listed | `storagegateway:ListVolumeRecoveryPoints` |
| `ListVolumes` | not listed | `storagegateway:ListVolumes` |
| `NotifyWhenUploaded` | not listed | `storagegateway:NotifyWhenUploaded` |
| `RefreshCache` | not listed | `storagegateway:RefreshCache` |
| `RemoveTagsFromResource` | not listed | `storagegateway:RemoveTagsFromResource` |
| `ResetCache` | not listed | `storagegateway:ResetCache` |
| `RetrieveTapeArchive` | not listed | `storagegateway:RetrieveTapeArchive` |
| `RetrieveTapeRecoveryPoint` | not listed | `storagegateway:RetrieveTapeRecoveryPoint` |
| `SetLocalConsolePassword` | not listed | `storagegateway:SetLocalConsolePassword` |
| `SetSMBGuestPassword` | not listed | `storagegateway:SetSMBGuestPassword` |
| `ShutdownGateway` | not listed | `storagegateway:ShutdownGateway` |
| `StartAvailabilityMonitorTest` | not listed | `storagegateway:StartAvailabilityMonitorTest` |
| `StartCacheReport` | not listed | `storagegateway:AddTagsToResource`, `storagegateway:StartCacheReport`, `iam:PassRole` |
| `StartGateway` | not listed | `storagegateway:StartGateway` |
| `UpdateAutomaticTapeCreationPolicy` | not listed | `storagegateway:UpdateAutomaticTapeCreationPolicy` |
| `UpdateBandwidthRateLimit` | not listed | `storagegateway:UpdateBandwidthRateLimit` |
| `UpdateBandwidthRateLimitSchedule` | not listed | `storagegateway:UpdateBandwidthRateLimitSchedule` |
| `UpdateChapCredentials` | not listed | `storagegateway:UpdateChapCredentials` |
| `UpdateFileSystemAssociation` | not listed | `storagegateway:UpdateFileSystemAssociation` |
| `UpdateGatewayInformation` | not listed | `storagegateway:UpdateGatewayInformation` |
| `UpdateGatewaySoftwareNow` | not listed | `storagegateway:UpdateGatewaySoftwareNow` |
| `UpdateMaintenanceStartTime` | not listed | `storagegateway:UpdateMaintenanceStartTime` |
| `UpdateNFSFileShare` | not listed | `storagegateway:UpdateNFSFileShare` |
| `UpdateSMBFileShare` | not listed | `storagegateway:UpdateSMBFileShare` |
| `UpdateSMBFileShareVisibility` | not listed | `storagegateway:UpdateSMBFileShareVisibility` |
| `UpdateSMBLdapsSettings` | not listed | `storagegateway:UpdateSMBLdapsSettings` |
| `UpdateSMBLocalGroups` | not listed | `storagegateway:UpdateSMBLocalGroups` |
| `UpdateSMBSecurityStrategy` | not listed | `storagegateway:UpdateSMBSecurityStrategy` |
| `UpdateSnapshotSchedule` | not listed | `storagegateway:UpdateSnapshotSchedule` |
| `UpdateVTLDeviceType` | not listed | `storagegateway:UpdateVTLDeviceType` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_storagegateway.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/storagegateway/latest/vgw/DeletingASnapshot.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/storagegateway/latest/vgw/DeletingASnapshot.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Caution about the policy example above (https://docs.aws.amazon.com/storagegateway/latest/vgw/DeletingASnapshot.html): it allows `ec2:DeleteSnapshot` with `Resource` `"*"`, so it permits deleting any EBS snapshot that the other policies do not protect, not only snapshots of Storage Gateway volumes.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
