# Amazon Glacier API (glacier)

| Name | Description | Path |
|---|---|---|
| `AbortMultipartUpload` | This operation aborts a multipart upload identified by the upload ID. | [operations-1.md](operations-1.md#abortmultipartupload) |
| `AbortVaultLock` | This operation aborts the vault locking process if the vault lock is not in the `Locked` state. | [operations-1.md](operations-1.md#abortvaultlock) |
| `AddTagsToVault` | This operation adds the specified tags to a vault. | [operations-1.md](operations-1.md#addtagstovault) |
| `CompleteMultipartUpload` | You call this operation to inform Amazon Glacier (Glacier) that all the archive parts have been uploaded and that ... | [operations-1.md](operations-1.md#completemultipartupload) |
| `CompleteVaultLock` | This operation completes the vault locking process by transitioning the vault lock from the `InProgress` state to the ... | [operations-1.md](operations-1.md#completevaultlock) |
| `CreateVault` | This operation creates a new vault with the specified name. | [operations-1.md](operations-1.md#createvault) |
| `DeleteArchive` | This operation deletes an archive from a vault. | [operations-1.md](operations-1.md#deletearchive) |
| `DeleteVault` | This operation deletes a vault. | [operations-1.md](operations-1.md#deletevault) |
| `DeleteVaultAccessPolicy` | This operation deletes the access policy associated with the specified vault. | [operations-1.md](operations-1.md#deletevaultaccesspolicy) |
| `DeleteVaultNotifications` | This operation deletes the notification configuration set for a vault. | [operations-1.md](operations-1.md#deletevaultnotifications) |
| `DescribeJob` | This operation returns information about a job you previously initiated, including the job initiation date, the user ... | [operations-1.md](operations-1.md#describejob) |
| `DescribeVault` | This operation returns information about a vault, including the vault's Amazon Resource Name (ARN), the date the vault ... | [operations-1.md](operations-1.md#describevault) |
| `GetDataRetrievalPolicy` | This operation returns the current data retrieval policy for the account and region specified in the GET request. | [operations-1.md](operations-1.md#getdataretrievalpolicy) |
| `GetJobOutput` | This operation downloads the output of the job you initiated using InitiateJob. | [operations-1.md](operations-1.md#getjoboutput) |
| `GetVaultAccessPolicy` | This operation retrieves the `access-policy` subresource set on the vault; for more information on setting this ... | [operations-1.md](operations-1.md#getvaultaccesspolicy) |
| `GetVaultLock` | A vault lock is put into the `InProgress` state by calling InitiateVaultLock. | [operations-1.md](operations-1.md#getvaultlock) |
| `GetVaultNotifications` | This operation retrieves the `notification-configuration` subresource of the specified vault. | [operations-1.md](operations-1.md#getvaultnotifications) |
| `InitiateJob` | This operation initiates a job of the specified type, which can be a select, an archival retrieval, or a vault ... | [operations-1.md](operations-1.md#initiatejob) |
| `InitiateMultipartUpload` | This operation initiates a multipart upload. | [operations-1.md](operations-1.md#initiatemultipartupload) |
| `InitiateVaultLock` | You can set one vault lock policy for each vault and this policy can be up to 20 KB in size. | [operations-1.md](operations-1.md#initiatevaultlock) |
| `ListJobs` | This operation lists jobs for a vault, including jobs that are in-progress and jobs that have recently finished. | [operations-1.md](operations-1.md#listjobs) |
| `ListMultipartUploads` | This operation lists in-progress multipart uploads for the specified vault. | [operations-1.md](operations-1.md#listmultipartuploads) |
| `ListParts` | This operation lists the parts of an archive that have been uploaded in a specific multipart upload. | [operations-1.md](operations-1.md#listparts) |
| `ListProvisionedCapacity` | This operation lists the provisioned capacity units for the specified AWS account. | [operations-1.md](operations-1.md#listprovisionedcapacity) |
| `ListTagsForVault` | This operation lists all the tags attached to a vault. | [operations-1.md](operations-1.md#listtagsforvault) |
| `ListVaults` | This operation lists all vaults owned by the calling user's account. | [operations-1.md](operations-1.md#listvaults) |
| `PurchaseProvisionedCapacity` | This operation purchases a provisioned capacity unit for an AWS account. | [operations-1.md](operations-1.md#purchaseprovisionedcapacity) |
| `RemoveTagsFromVault` | This operation removes one or more tags from the set of tags attached to a vault. | [operations-1.md](operations-1.md#removetagsfromvault) |
| `SetDataRetrievalPolicy` | This operation sets and then enacts a data retrieval policy in the region specified in the PUT request. | [operations-1.md](operations-1.md#setdataretrievalpolicy) |
| `SetVaultAccessPolicy` | This operation configures an access policy for a vault and will overwrite an existing policy. | [operations-1.md](operations-1.md#setvaultaccesspolicy) |
| `SetVaultNotifications` | This operation configures notifications that will be sent when specific events happen to a vault. | [operations-1.md](operations-1.md#setvaultnotifications) |
| `UploadArchive` | This operation adds an archive to a vault. | [operations-1.md](operations-1.md#uploadarchive) |
| `UploadMultipartPart` | This operation uploads a part of an archive. | [operations-1.md](operations-1.md#uploadmultipartpart) |
| Data types | Structures, unions, enums and errors referenced by the operations of `glacier`. | [shapes-1.md](shapes-1.md) |

## Notes

- Availability: the model description of the error `NoLongerSupportedException`, which all 33 operations of this model list, says "Returned if the request was made by a customer with no Amazon Glacier storage. The request is denied as the API is no longer supported for new customers. Please use Amazon S3 Glacier storage classes instead." (Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/glacier/service/2012-06-01/glacier-2012-06-01.json).
