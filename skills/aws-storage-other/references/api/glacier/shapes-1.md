---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/glacier/service/2012-06-01/glacier-2012-06-01.json
---

# Amazon Glacier data types (glacier)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `glacier`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/glacier/service/2012-06-01/glacier-2012-06-01.json#L1331-L1341 (shape `ExpressionType`, lines 1331-1341 of the model file, verbatim):

```json
    "com.amazonaws.glacier#ExpressionType": {
      "type": "enum",
      "members": {
        "SQL": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "SQL"
          }
        }
      }
    },
```

## Options / Props

### ActionCode

- Kind: enum

| Value | Description |
|---|---|
| `ArchiveRetrieval` |  |
| `InventoryRetrieval` |  |
| `Select` |  |

### CSVInput

- Kind: structure
- Contains information about the comma-separated value (CSV) file to select from.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FileHeaderInfo` | [FileHeaderInfo](shapes-1.md#fileheaderinfo) | no |  | Describes the first line of input. Valid values are `None`, `Ignore`, and `Use`. |
| `Comments` | string | no |  | A single character used to indicate that a row should be ignored when the character is present at the start of that row. |
| `QuoteEscapeCharacter` | string | no |  | A single character used for escaping the quotation-mark character inside an already escaped value. |
| `RecordDelimiter` | string | no |  | A value used to separate individual records from each other. |
| `FieldDelimiter` | string | no |  | A value used to separate individual fields from each other within a record. |
| `QuoteCharacter` | string | no |  | A value used as an escape character where the field delimiter is part of the value. |

### CSVOutput

- Kind: structure
- Contains information about the comma-separated value (CSV) file that the job results are stored in.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QuoteFields` | [QuoteFields](shapes-1.md#quotefields) | no |  | A value that indicates whether all output fields should be contained within quotation marks. |
| `QuoteEscapeCharacter` | string | no |  | A single character used for escaping the quotation-mark character inside an already escaped value. |
| `RecordDelimiter` | string | no |  | A value used to separate individual records from each other. |
| `FieldDelimiter` | string | no |  | A value used to separate individual fields from each other within a record. |
| `QuoteCharacter` | string | no |  | A value used as an escape character where the field delimiter is part of the value. |

### CannedACL

- Kind: enum

| Value | Description |
|---|---|
| `private` |  |
| `public-read` |  |
| `public-read-write` |  |
| `aws-exec-read` |  |
| `authenticated-read` |  |
| `bucket-owner-read` |  |
| `bucket-owner-full-control` |  |

### DataRetrievalPolicy

- Kind: structure
- Data retrieval policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Rules` | list<[DataRetrievalRule](shapes-1.md#dataretrievalrule)> | no |  | The policy rule. Although this is a list type, currently there must be only one rule, which contains a Strategy field and optionally a BytesPerHour field. |

### DataRetrievalRule

- Kind: structure
- Data retrieval policy rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Strategy` | string | no |  | The type of data retrieval policy to set.<br>Valid values: BytesPerHour\|FreeTier\|None |
| `BytesPerHour` | long | no |  | The maximum number of bytes that can be retrieved in an hour.<br>This field is required only if the value of the Strategy field is `BytesPerHour`. Your PUT operation will be rejected if the Strategy field is not set to `BytesPerHour` and you set this field. |

### DescribeVaultOutput

- Kind: structure
- Contains the Amazon Glacier response to your request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VaultARN` | string | no |  | The Amazon Resource Name (ARN) of the vault. |
| `VaultName` | string | no |  | The name of the vault. |
| `CreationDate` | string | no |  | The Universal Coordinated Time (UTC) date when the vault was created. This value should be a string in the ISO 8601 date format, for example `2012-03-20T17:03:43.221Z`. |
| `LastInventoryDate` | string | no |  | The Universal Coordinated Time (UTC) date when Amazon Glacier completed the last vault inventory. This value should be a string in the ISO 8601 date format, for example `2012-03-20T17:03:43.221Z`. |
| `NumberOfArchives` | long | no | model default `0` | The number of archives in the vault as of the last inventory date. This field will return `null` if an inventory has not yet run on the vault, for example if you just created the vault. |
| `SizeInBytes` | long | no | model default `0` | Total size, in bytes, of the archives in the vault as of the last inventory date. This field will return null if an inventory has not yet run on the vault, for example if you just created the vault. |

### Encryption

- Kind: structure
- Contains information about the encryption used to store the job results in Amazon S3.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EncryptionType` | [EncryptionType](shapes-1.md#encryptiontype) | no |  | The server-side encryption algorithm used when storing job results in Amazon S3, for example `AES256` or `aws:kms`. |
| `KMSKeyId` | string | no |  | The AWS KMS key ID to use for object encryption. All GET and PUT requests for an object protected by AWS KMS fail if not made by using Secure Sockets Layer (SSL) or Signature Version 4. |
| `KMSContext` | string | no |  | Optional. If the encryption type is `aws:kms`, you can use this value to specify the encryption context for the job results. |

### EncryptionType

- Kind: enum

| Value | Description |
|---|---|
| `aws:kms` |  |
| `AES256` |  |

### ExpressionType

- Kind: enum

| Value | Description |
|---|---|
| `SQL` |  |

### FileHeaderInfo

- Kind: enum

| Value | Description |
|---|---|
| `USE` |  |
| `IGNORE` |  |
| `NONE` |  |

### GlacierJobDescription

- Kind: structure
- Contains the description of an Amazon S3 Glacier job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | no |  | An opaque string that identifies an Amazon S3 Glacier job. |
| `JobDescription` | string | no |  | The job description provided when initiating the job. |
| `Action` | [ActionCode](shapes-1.md#actioncode) | no |  | The job type. This value is either `ArchiveRetrieval`, `InventoryRetrieval`, or `Select`. |
| `ArchiveId` | string | no |  | The archive ID requested for a select job or archive retrieval. Otherwise, this field is null. |
| `VaultARN` | string | no |  | The Amazon Resource Name (ARN) of the vault from which an archive retrieval was requested. |
| `CreationDate` | string | no |  | The UTC date when the job was created. This value is a string representation of ISO 8601 date format, for example `"2012-03-20T17:03:43.221Z"`. |
| `Completed` | boolean | no | model default `false` | The job status. When a job is completed, you get the job's output using Get Job Output (GET output). |
| `StatusCode` | [StatusCode](shapes-1.md#statuscode) | no |  | The status code can be `InProgress`, `Succeeded`, or `Failed`, and indicates the status of the job. |
| `StatusMessage` | string | no |  | A friendly message that describes the job status. |
| `ArchiveSizeInBytes` | long | no |  | For an archive retrieval job, this value is the size in bytes of the archive being requested for download. For an inventory retrieval or select job, this value is null. |
| `InventorySizeInBytes` | long | no |  | For an inventory retrieval job, this value is the size in bytes of the inventory requested for download. For an archive retrieval or select job, this value is null. |
| `SNSTopic` | string | no |  | An Amazon SNS topic that receives notification. |
| `CompletionDate` | string | no |  | The UTC time that the job request completed. While the job is in progress, the value is null. |
| `SHA256TreeHash` | string | no |  | For an archive retrieval job, this value is the checksum of the archive. Otherwise, this value is null.<br>The SHA256 tree hash value for the requested range of an archive. If the InitiateJob request for an archive specified a tree-hash aligned range, then this field returns a value.<br>If the whole archive is retrieved, this value is the same as the ArchiveSHA256TreeHash value.<br>This field is null for the following:<br>- Archive retrieval jobs that specify a range that is not tree-hash aligned<br>- Archival jobs that specify a range that is equal to the whole archive, when the job status is `InProgress`<br>- Inventory jobs<br>- Select jobs |
| `ArchiveSHA256TreeHash` | string | no |  | The SHA256 tree hash of the entire archive for an archive retrieval. For inventory retrieval or select jobs, this field is null. |
| `RetrievalByteRange` | string | no |  | The retrieved byte range for archive retrieval jobs in the form StartByteValue-EndByteValue. If no range was specified in the archive retrieval, then the whole archive is retrieved. In this case, StartByteValue equals 0 and EndByteValue equals the size of the archive minus 1. For inventory retrieval or select jobs, this field is null. |
| `Tier` | string | no |  | The tier to use for a select or an archive retrieval. Valid values are `Expedited`, `Standard`, or `Bulk`. `Standard` is the default. |
| `InventoryRetrievalParameters` | [InventoryRetrievalJobDescription](shapes-1.md#inventoryretrievaljobdescription) | no |  | Parameters used for range inventory retrieval. |
| `JobOutputPath` | string | no |  | Contains the job output location. |
| `SelectParameters` | [SelectParameters](shapes-1.md#selectparameters) | no |  | Contains the parameters used for a select. |
| `OutputLocation` | [OutputLocation](shapes-1.md#outputlocation) | no |  | Contains the location where the data from the select job is stored. |

### Grant

- Kind: structure
- Contains information about a grant.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Grantee` | [Grantee](shapes-1.md#grantee) | no |  | The grantee. |
| `Permission` | [Permission](shapes-1.md#permission) | no |  | Specifies the permission given to the grantee. |

### Grantee

- Kind: structure
- Contains information about the grantee.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [Type](shapes-1.md#type) | yes |  | Type of grantee |
| `DisplayName` | string | no |  | Screen name of the grantee. |
| `URI` | string | no |  | URI of the grantee group. |
| `ID` | string | no |  | The canonical user ID of the grantee. |
| `EmailAddress` | string | no |  | Email address of the grantee. |

### InputSerialization

- Kind: structure
- Describes how the archive is serialized.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `csv` | [CSVInput](shapes-1.md#csvinput) | no |  | Describes the serialization of a CSV-encoded object. |

### InsufficientCapacityException

- Kind: structure (error, client, HTTP 400)
- Returned if there is insufficient capacity to process this expedited request. This error only applies to expedited retrievals and not to standard or bulk retrievals.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | no |  |  |
| `code` | string | no |  |  |
| `message` | string | no |  |  |

### InvalidParameterValueException

- Kind: structure (error, client, HTTP 400)
- Returned if a parameter of the request is incorrectly specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | no |  | Client |
| `code` | string | no |  | 400 Bad Request |
| `message` | string | no |  | Returned if a parameter of the request is incorrectly specified. |

### InventoryRetrievalJobDescription

- Kind: structure
- Describes the options for a range inventory retrieval job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Format` | string | no |  | The output format for the vault inventory list, which is set by the InitiateJob request when initiating a job to retrieve a vault inventory. Valid values are `CSV` and `JSON`. |
| `StartDate` | string | no |  | The start of the date range in Universal Coordinated Time (UTC) for vault inventory retrieval that includes archives created on or after this date. This value should be a string in the ISO 8601 date format, for example `2013-03-20T17:03:43Z`. |
| `EndDate` | string | no |  | The end of the date range in UTC for vault inventory retrieval that includes archives created before this date. This value should be a string in the ISO 8601 date format, for example `2013-03-20T17:03:43Z`. |
| `Limit` | string | no |  | The maximum number of inventory items returned per vault inventory retrieval request. This limit is set when initiating the job with the a InitiateJob request. |
| `Marker` | string | no |  | An opaque string that represents where to continue pagination of the vault inventory retrieval results. You use the marker in a new InitiateJob request to obtain additional inventory items. If there are no more inventory items, this value is `null`. For more information, see [Range Inventory Retrieval](https://docs.aws.amazon.com/amazonglacier/latest/dev/api-initiate-job-post.html#api-initiate-job-post-vault-inventory-list-filtering). |

### InventoryRetrievalJobInput

- Kind: structure
- Provides options for specifying a range inventory retrieval job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StartDate` | string | no |  | The start of the date range in UTC for vault inventory retrieval that includes archives created on or after this date. This value should be a string in the ISO 8601 date format, for example `2013-03-20T17:03:43Z`. |
| `EndDate` | string | no |  | The end of the date range in UTC for vault inventory retrieval that includes archives created before this date. This value should be a string in the ISO 8601 date format, for example `2013-03-20T17:03:43Z`. |
| `Limit` | string | no |  | Specifies the maximum number of inventory items returned per vault inventory retrieval request. Valid values are greater than or equal to 1. |
| `Marker` | string | no |  | An opaque string that represents where to continue pagination of the vault inventory retrieval results. You use the marker in a new InitiateJob request to obtain additional inventory items. If there are no more inventory items, this value is `null`. |

### JobParameters

- Kind: structure
- Provides options for defining a job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Format` | string | no |  | When initiating a job to retrieve a vault inventory, you can optionally add this parameter to your request to specify the output format. If you are initiating an inventory job and do not specify a Format field, JSON is the default format. Valid values are "CSV" and "JSON". |
| `Type` | string | no |  | The job type. You can initiate a job to perform a select query on an archive, retrieve an archive, or get an inventory of a vault. Valid values are "select", "archive-retrieval" and "inventory-retrieval". |
| `ArchiveId` | string | no |  | The ID of the archive that you want to retrieve. This field is required only if `Type` is set to `select` or `archive-retrieval`code>. An error occurs if you specify this request parameter for an inventory retrieval job request. |
| `Description` | string | no |  | The optional description for the job. The description must be less than or equal to 1,024 bytes. The allowable characters are 7-bit ASCII without control codes-specifically, ASCII values 32-126 decimal or 0x20-0x7E hexadecimal. |
| `SNSTopic` | string | no |  | The Amazon SNS topic ARN to which Amazon Glacier sends a notification when the job is completed and the output is ready for you to download. The specified topic publishes the notification to its subscribers. The SNS topic must exist. |
| `RetrievalByteRange` | string | no |  | The byte range to retrieve for an archive retrieval. in the form "StartByteValue-EndByteValue" If not specified, the whole archive is retrieved. If specified, the byte range must be megabyte (1024\*1024) aligned which means that StartByteValue must be divisible by 1 MB and EndByteValue plus 1 must be divisible by 1 MB or be the end of the archive specified as the archive byte size value minus 1. If RetrievalByteRange is not megabyte aligned, this operation returns a 400 response.<br>An error occurs if you specify this field for an inventory retrieval job request. |
| `Tier` | string | no |  | The tier to use for a select or an archive retrieval job. Valid values are `Expedited`, `Standard`, or `Bulk`. `Standard` is the default. |
| `InventoryRetrievalParameters` | [InventoryRetrievalJobInput](shapes-1.md#inventoryretrievaljobinput) | no |  | Input parameters used for range inventory retrieval. |
| `SelectParameters` | [SelectParameters](shapes-1.md#selectparameters) | no |  | Contains the parameters that define a job. |
| `OutputLocation` | [OutputLocation](shapes-1.md#outputlocation) | no |  | Contains information about the location where the select job results are stored. |

### LimitExceededException

- Kind: structure (error, client, HTTP 400)
- Returned if the request results in a vault or account limit being exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | no |  | Client |
| `code` | string | no |  | 400 Bad Request |
| `message` | string | no |  | Returned if the request results in a vault limit or tags limit being exceeded. |

### MissingParameterValueException

- Kind: structure (error, client, HTTP 400)
- Returned if a required header or parameter is missing from the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | no |  | Client. |
| `code` | string | no |  | 400 Bad Request |
| `message` | string | no |  | Returned if no authentication data is found for the request. |

### NoLongerSupportedException

- Kind: structure (error, client, HTTP 400)
- Returned if the request was made by a customer with no Amazon Glacier storage. The request is denied as the API is no longer supported for new customers. Please use Amazon S3 Glacier storage classes instead.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | no |  | Client |
| `code` | string | no |  | 400 Bad Request |
| `message` | string | no |  | This API is no longer supported for new accounts. Please use Amazon S3 Glacier storage classes instead. |

### OutputLocation

- Kind: structure
- Contains information about the location where the select job results are stored.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3` | [S3Location](shapes-1.md#s3location) | no |  | Describes an S3 location that will receive the results of the job request. |

### OutputSerialization

- Kind: structure
- Describes how the select output is serialized.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `csv` | [CSVOutput](shapes-1.md#csvoutput) | no |  | Describes the serialization of CSV-encoded query results. |

### PartListElement

- Kind: structure
- A list of the part sizes of the multipart upload.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RangeInBytes` | string | no |  | The byte range of a part, inclusive of the upper value of the range. |
| `SHA256TreeHash` | string | no |  | The SHA256 tree hash value that Amazon Glacier calculated for the part. This field is never `null`. |

### Permission

- Kind: enum

| Value | Description |
|---|---|
| `FULL_CONTROL` |  |
| `WRITE` |  |
| `WRITE_ACP` |  |
| `READ` |  |
| `READ_ACP` |  |

### PolicyEnforcedException

- Kind: structure (error, client, HTTP 400)
- Returned if a retrieval job would exceed the current data policy's retrieval rate limit. For more information about data retrieval policies,

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | no |  | Client |
| `code` | string | no |  | PolicyEnforcedException |
| `message` | string | no |  | InitiateJob request denied by current data retrieval policy. |

### ProvisionedCapacityDescription

- Kind: structure
- The definition for a provisioned capacity unit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapacityId` | string | no |  | The ID that identifies the provisioned capacity unit. |
| `StartDate` | string | no |  | The date that the provisioned capacity unit was purchased, in Universal Coordinated Time (UTC). |
| `ExpirationDate` | string | no |  | The date that the provisioned capacity unit expires, in Universal Coordinated Time (UTC). |

### QuoteFields

- Kind: enum

| Value | Description |
|---|---|
| `ALWAYS` |  |
| `ASNEEDED` |  |

### RequestTimeoutException

- Kind: structure (error, client, HTTP 408)
- Returned if, when uploading an archive, Amazon Glacier times out while receiving the upload.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | no |  | Client |
| `code` | string | no |  | 408 Request Timeout |
| `message` | string | no |  | Returned if, when uploading an archive, Amazon Glacier times out while receiving the upload. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- Returned if the specified resource (such as a vault, upload ID, or job ID) doesn't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | no |  | Client |
| `code` | string | no |  | 404 Not Found |
| `message` | string | no |  | Returned if the specified resource (such as a vault, upload ID, or job ID) doesn't exist. |

### S3Location

- Kind: structure
- Contains information about the location in Amazon S3 where the select job results are stored.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BucketName` | string | no |  | The name of the Amazon S3 bucket where the job results are stored. |
| `Prefix` | string | no |  | The prefix that is prepended to the results for this request. |
| `Encryption` | [Encryption](shapes-1.md#encryption) | no |  | Contains information about the encryption used to store the job results in Amazon S3. |
| `CannedACL` | [CannedACL](shapes-1.md#cannedacl) | no |  | The canned access control list (ACL) to apply to the job results. |
| `AccessControlList` | list<[Grant](shapes-1.md#grant)> | no |  | A list of grants that control access to the staged results. |
| `Tagging` | map<string, string> | no |  | The tag-set that is applied to the job results. |
| `UserMetadata` | map<string, string> | no |  | A map of metadata to store with the job results in Amazon S3. |
| `StorageClass` | [StorageClass](shapes-1.md#storageclass) | no |  | The storage class used to store the job results. |

### SelectParameters

- Kind: structure
- Contains information about the parameters used for a select.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InputSerialization` | [InputSerialization](shapes-1.md#inputserialization) | no |  | Describes the serialization format of the object. |
| `ExpressionType` | [ExpressionType](shapes-1.md#expressiontype) | no |  | The type of the provided expression, for example `SQL`. |
| `Expression` | string | no |  | The expression that is used to select the object. |
| `OutputSerialization` | [OutputSerialization](shapes-1.md#outputserialization) | no |  | Describes how the results of the select job are serialized. |

### ServiceUnavailableException

- Kind: structure (error, server, HTTP 500)
- Returned if the service cannot complete the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | no |  | Server |
| `code` | string | no |  | 500 Internal Server Error |
| `message` | string | no |  | Returned if the service cannot complete the request. |

### StatusCode

- Kind: enum

| Value | Description |
|---|---|
| `InProgress` |  |
| `Succeeded` |  |
| `Failed` |  |

### StorageClass

- Kind: enum

| Value | Description |
|---|---|
| `STANDARD` |  |
| `REDUCED_REDUNDANCY` |  |
| `STANDARD_IA` |  |

### Type

- Kind: enum

| Value | Description |
|---|---|
| `AmazonCustomerByEmail` |  |
| `CanonicalUser` |  |
| `Group` |  |

### UploadListElement

- Kind: structure
- A list of in-progress multipart uploads for a vault.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MultipartUploadId` | string | no |  | The ID of a multipart upload. |
| `VaultARN` | string | no |  | The Amazon Resource Name (ARN) of the vault that contains the archive. |
| `ArchiveDescription` | string | no |  | The description of the archive that was specified in the Initiate Multipart Upload request. |
| `PartSizeInBytes` | long | no | model default `0` | The part size, in bytes, specified in the Initiate Multipart Upload request. This is the size of all the parts in the upload except the last part, which may be smaller than this size. |
| `CreationDate` | string | no |  | The UTC time at which the multipart upload was initiated. |

### VaultAccessPolicy

- Kind: structure
- Contains the vault access policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Policy` | string | no |  | The vault access policy. |

### VaultLockPolicy

- Kind: structure
- Contains the vault lock policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Policy` | string | no |  | The vault lock policy. |

### VaultNotificationConfig

- Kind: structure
- Represents a vault's notification configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SNSTopic` | string | no |  | The Amazon Simple Notification Service (Amazon SNS) topic Amazon Resource Name (ARN). |
| `Events` | list<string> | no |  | A list of one or more events for which Amazon Glacier will send a notification to the specified Amazon SNS topic. |

## Notes

- Availability: the model description of the error `NoLongerSupportedException`, which all 33 operations of this model list, says "Returned if the request was made by a customer with no Amazon Glacier storage. The request is denied as the API is no longer supported for new customers. Please use Amazon S3 Glacier storage classes instead.".
- Availability: the Amazon Glacier Developer Guide page "API Reference for Amazon Glacier" (https://docs.aws.amazon.com/amazonglacier/latest/dev/amazon-glacier-api.html, retrieved 2026-12-18) states "Amazon Glacier (original standalone vault-based service) is no longer accepting new customers." and "Your existing data will remain secure and accessible in Amazon Glacier indefinitely. No migration is required."
- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/glacier/service/2012-06-01/glacier-2012-06-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
