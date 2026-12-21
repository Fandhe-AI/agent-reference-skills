---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/macie2/service/2020-01-01/macie2-2020-01-01.json
---

# Amazon Macie 2 data types (macie2) (part 1/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `macie2`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/macie2/service/2020-01-01/macie2-2020-01-01.json#L2790-L2796 (shape `DailySchedule`, lines 2790-2796 of the model file, verbatim):

```json
    "com.amazonaws.macie2#DailySchedule": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "<p>Specifies that a classification job runs once a day, every day. This is an empty object.</p>"
      }
    },
```

## Options / Props

### AccessControlList

- Kind: structure
- Provides information about the permissions settings of the bucket-level access control list (ACL) for an S3 bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `allowsPublicReadAccess` | boolean | no |  | Specifies whether the ACL grants the general public with read access permissions for the bucket. |
| `allowsPublicWriteAccess` | boolean | no |  | Specifies whether the ACL grants the general public with write access permissions for the bucket. |

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- Provides information about an error that occurred due to insufficient access to a specified resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The explanation of the error that occurred. |

### AccountDetail

- Kind: structure
- Specifies the details of an account to associate with an Amazon Macie administrator account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | yes |  | The Amazon Web Services account ID for the account. |
| `email` | string | yes |  | The email address for the account. |

### AccountLevelPermissions

- Kind: structure
- Provides information about the account-level permissions settings that apply to an S3 bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `blockPublicAccess` | [BlockPublicAccess](shapes-1.md#blockpublicaccess) | no |  | The block public access settings for the Amazon Web Services account that owns the bucket. |

### AdminAccount

- Kind: structure
- Provides information about the delegated Amazon Macie administrator account for an organization in Organizations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | no |  | The Amazon Web Services account ID for the account. |
| `status` | [AdminStatus](shapes-1.md#adminstatus) | no |  | The current status of the account as the delegated Amazon Macie administrator account for the organization. |

### AdminStatus

- Kind: enum
- The current status of an account as the delegated Amazon Macie administrator account for an organization in Organizations. Possible values are:

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLING_IN_PROGRESS` |  |

### AllowListCriteria

- Kind: structure
- Specifies the criteria for an allow list. The criteria must specify a regular expression (regex) or an S3 object (s3WordsList). It can't specify both.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `regex` | string | no | length 1..512; pattern `^[\s\S]+$` | The regular expression (regex) that defines the text pattern to ignore. The expression can contain as many as 512 characters. |
| `s3WordsList` | [S3WordsList](shapes-1.md#s3wordslist) | no |  | The location and name of the S3 object that lists specific text to ignore. |

### AllowListStatus

- Kind: structure
- Provides information about the current status of an allow list, which indicates whether Amazon Macie can access and use the list's criteria.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | [AllowListStatusCode](shapes-1.md#allowliststatuscode) | yes |  | The current status of the allow list. If the list's criteria specify a regular expression (regex), this value is typically OK. Amazon Macie can compile the expression.<br>If the list's criteria specify an S3 object, possible values are:<br>- OK - Macie can retrieve and parse the contents of the object.<br>- S3_OBJECT_ACCESS_DENIED - Macie isn't allowed to access the object or the object is encrypted with a customer managed KMS key that Macie isn't allowed to use. Check the bucket policy and other permissions settings for the bucket and the object. If the object is encrypted, also ensure that it's encrypted with a key that Macie is allowed to use.<br>- S3_OBJECT_EMPTY - Macie can retrieve the object but the object doesn't contain any content. Ensure that the object contains the correct entries. Also ensure that the list's criteria specify the correct bucket and object names.<br>- S3_OBJECT_NOT_FOUND - The object doesn't exist in Amazon S3. Ensure that the list's criteria specify the correct bucket and object names.<br>- S3_OBJECT_OVERSIZE - Macie can retrieve the object. However, the object contains too many entries or its storage size exceeds the quota for an allow list. Try breaking the list into multiple files and ensure that each file doesn't exceed any quotas. Then configure list settings in Macie for each file.<br>- S3_THROTTLED - Amazon S3 throttled the request to retrieve the object. Wait a few minutes and then try again.<br>- S3_USER_ACCESS_DENIED - Amazon S3 denied the request to retrieve the object. If the specified object exists, you're not allowed to access it or it's encrypted with an KMS key that you're not allowed to use. Work with your Amazon Web Services administrator to ensure that the list's criteria specify the correct bucket and object names, and you have read access to the bucket and the object. If the object is encrypted, also ensure that it's encrypted with a key that you're allowed to use.<br>- UNKNOWN_ERROR - A transient or internal error occurred when Macie attempted to retrieve or parse the object. Wait a few minutes and then try again. A list can also have this status if it's encrypted with a key that Amazon S3 and Macie can't access or use. |
| `description` | string | no | length 1..1024; pattern `^[\s\S]+$` | A brief description of the status of the allow list. Amazon Macie uses this value to provide additional information about an error that occurred when Macie tried to access and use the list's criteria. |

### AllowListStatusCode

- Kind: enum
- Indicates the current status of an allow list. Depending on the type of criteria that the list specifies, possible values are:

| Value | Description |
|---|---|
| `OK` |  |
| `S3_OBJECT_NOT_FOUND` |  |
| `S3_USER_ACCESS_DENIED` |  |
| `S3_OBJECT_ACCESS_DENIED` |  |
| `S3_THROTTLED` |  |
| `S3_OBJECT_OVERSIZE` |  |
| `S3_OBJECT_EMPTY` |  |
| `UNKNOWN_ERROR` |  |

### AllowListSummary

- Kind: structure
- Provides a subset of information about an allow list.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | length 71..89; pattern `^arn:(aws\|aws-cn\|aws-us-gov):macie2:[a-z1-9-]{9,20}:\d{12}:allow-list\/[a-z0-9]{22}$` | The Amazon Resource Name (ARN) of the allow list. |
| `createdAt` | timestamp | no |  | The date and time, in UTC and extended ISO 8601 format, when the allow list was created in Amazon Macie. |
| `description` | string | no | length 1..512; pattern `^[\s\S]+$` | The custom description of the allow list. |
| `id` | string | no | length 22..22; pattern `^[a-z0-9]{22}$` | The unique identifier for the allow list. |
| `name` | string | no | length 1..128; pattern `^.+$` | The custom name of the allow list. |
| `updatedAt` | timestamp | no |  | The date and time, in UTC and extended ISO 8601 format, when the allow list's settings were most recently changed in Amazon Macie. |

### AllowsUnencryptedObjectUploads

- Kind: enum

| Value | Description |
|---|---|
| `TRUE` |  |
| `FALSE` |  |
| `UNKNOWN` |  |

### ApiCallDetails

- Kind: structure
- Provides information about an API operation that an entity invoked for an affected resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `api` | string | no |  | The name of the operation that was invoked most recently and produced the finding. |
| `apiServiceName` | string | no |  | The URL of the Amazon Web Services service that provides the operation, for example: s3.amazonaws.com. |
| `firstSeen` | timestamp | no |  | The first date and time, in UTC and extended ISO 8601 format, when any operation was invoked and produced the finding. |
| `lastSeen` | timestamp | no |  | The most recent date and time, in UTC and extended ISO 8601 format, when the specified operation (api) was invoked and produced the finding. |

### AutoEnableMode

- Kind: enum
- Specifies whether to automatically enable automated sensitive data discovery for accounts that are part of an organization in Amazon Macie. Valid values are:

| Value | Description |
|---|---|
| `ALL` |  |
| `NEW` |  |
| `NONE` |  |

### AutomatedDiscoveryAccount

- Kind: structure
- Provides information about the status of automated sensitive data discovery for an Amazon Macie account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | no |  | The Amazon Web Services account ID for the account. |
| `status` | [AutomatedDiscoveryAccountStatus](shapes-1.md#automateddiscoveryaccountstatus) | no |  | The current status of automated sensitive data discovery for the account. Possible values are: ENABLED, perform automated sensitive data discovery activities for the account; and, DISABLED, don't perform automated sensitive data discovery activities for the account. |

### AutomatedDiscoveryAccountStatus

- Kind: enum
- The status of automated sensitive data discovery for an Amazon Macie account. Valid values are:

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### AutomatedDiscoveryAccountUpdate

- Kind: structure
- Changes the status of automated sensitive data discovery for an Amazon Macie account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | no |  | The Amazon Web Services account ID for the account. |
| `status` | [AutomatedDiscoveryAccountStatus](shapes-1.md#automateddiscoveryaccountstatus) | no |  | The new status of automated sensitive data discovery for the account. Valid values are: ENABLED, perform automated sensitive data discovery activities for the account; and, DISABLED, don't perform automated sensitive data discovery activities for the account. |

### AutomatedDiscoveryAccountUpdateError

- Kind: structure
- Provides information about a request that failed to change the status of automated sensitive data discovery for an Amazon Macie account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | no |  | The Amazon Web Services account ID for the account that the request applied to. |
| `errorCode` | [AutomatedDiscoveryAccountUpdateErrorCode](shapes-1.md#automateddiscoveryaccountupdateerrorcode) | no |  | The error code for the error that caused the request to fail for the account (accountId). Possible values are: ACCOUNT_NOT_FOUND, the account doesn't exist or you're not the Amazon Macie administrator for the account; and, ACCOUNT_PAUSED, Macie isn't enabled for the account in the current Amazon Web Services Region. |

### AutomatedDiscoveryAccountUpdateErrorCode

- Kind: enum
- The error code that indicates why a request failed to change the status of automated sensitive data discovery for an Amazon Macie account. Possible values are:

| Value | Description |
|---|---|
| `ACCOUNT_PAUSED` |  |
| `ACCOUNT_NOT_FOUND` |  |

### AutomatedDiscoveryMonitoringStatus

- Kind: enum
- Specifies whether automated sensitive data discovery is currently configured to analyze objects in an S3 bucket. Possible values are:

| Value | Description |
|---|---|
| `MONITORED` |  |
| `NOT_MONITORED` |  |

### AutomatedDiscoveryStatus

- Kind: enum
- The status of the automated sensitive data discovery configuration for an organization in Amazon Macie or a standalone Macie account. Valid values are:

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### AvailabilityCode

- Kind: enum
- Specifies whether occurrences of sensitive data can be retrieved for a finding. Possible values are:

| Value | Description |
|---|---|
| `AVAILABLE` |  |
| `UNAVAILABLE` |  |

### AwsAccount

- Kind: structure
- Provides information about an Amazon Web Services account and entity that performed an action on an affected resource. The action was performed using the credentials for an Amazon Web Services account other than your own account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | no |  | The unique identifier for the Amazon Web Services account. |
| `principalId` | string | no |  | The unique identifier for the entity that performed the action. |

### AwsService

- Kind: structure
- Provides information about an Amazon Web Service that performed an action on an affected resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `invokedBy` | string | no |  | The name of the Amazon Web Service that performed the action. |

### BatchGetCustomDataIdentifierSummary

- Kind: structure
- Provides information about a custom data identifier.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no |  | The Amazon Resource Name (ARN) of the custom data identifier. |
| `createdAt` | timestamp | no |  | The date and time, in UTC and extended ISO 8601 format, when the custom data identifier was created. |
| `deleted` | boolean | no |  | Specifies whether the custom data identifier was deleted. If you delete a custom data identifier, Amazon Macie doesn't delete it permanently. Instead, it soft deletes the identifier. |
| `description` | string | no |  | The custom description of the custom data identifier. |
| `id` | string | no |  | The unique identifier for the custom data identifier. |
| `name` | string | no |  | The custom name of the custom data identifier. |

### BlockPublicAccess

- Kind: structure
- Provides information about the block public access settings for an S3 bucket. These settings can apply to a bucket at the account or bucket level. For detailed information about each setting, see [Blocking public access to your Amazon S3 storage](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-control-block-public-access.html) in the Amazon Simple Storage Service User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `blockPublicAcls` | boolean | no |  | Specifies whether Amazon S3 blocks public access control lists (ACLs) for the bucket and objects in the bucket. |
| `blockPublicPolicy` | boolean | no |  | Specifies whether Amazon S3 blocks public bucket policies for the bucket. |
| `ignorePublicAcls` | boolean | no |  | Specifies whether Amazon S3 ignores public ACLs for the bucket and objects in the bucket. |
| `restrictPublicBuckets` | boolean | no |  | Specifies whether Amazon S3 restricts public bucket policies for the bucket. |

### BucketCountByEffectivePermission

- Kind: structure
- Provides information about the number of S3 buckets that are publicly accessible due to a combination of permissions settings for each bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `publiclyAccessible` | long | no |  | The total number of buckets that allow the general public to have read or write access to the bucket. |
| `publiclyReadable` | long | no |  | The total number of buckets that allow the general public to have read access to the bucket. |
| `publiclyWritable` | long | no |  | The total number of buckets that allow the general public to have write access to the bucket. |
| `unknown` | long | no |  | The total number of buckets that Amazon Macie wasn't able to evaluate permissions settings for. For example, the buckets' policies or a quota prevented Macie from retrieving the requisite data. Macie can't determine whether the buckets are publicly accessible. |

### BucketCountByEncryptionType

- Kind: structure
- Provides information about the number of S3 buckets whose settings do or don't specify default server-side encryption behavior for objects that are added to the buckets. For detailed information about these settings, see [Setting default server-side encryption behavior for Amazon S3 buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucket-encryption.html) in the Amazon Simple Storage Service User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `kmsManaged` | long | no |  | The total number of buckets whose default encryption settings are configured to encrypt new objects with an KMS key, either an Amazon Web Services managed key or a customer managed key. By default, these buckets encrypt new objects automatically using DSSE-KMS or SSE-KMS encryption. |
| `s3Managed` | long | no |  | The total number of buckets whose default encryption settings are configured to encrypt new objects with an Amazon S3 managed key. By default, these buckets encrypt new objects automatically using SSE-S3 encryption. |
| `unencrypted` | long | no |  | The total number of buckets that don't specify default server-side encryption behavior for new objects. Default encryption settings aren't configured for these buckets. |
| `unknown` | long | no |  | The total number of buckets that Amazon Macie doesn't have current encryption metadata for. For example, the buckets' permissions settings or a quota prevented Macie from retrieving the default encryption settings for the buckets. |

### BucketCountBySharedAccessType

- Kind: structure
- Provides information about the number of S3 buckets that are or aren't shared with other Amazon Web Services accounts, Amazon CloudFront origin access identities (OAIs), or CloudFront origin access controls (OACs). In this data, an Amazon Macie organization is defined as a set of Macie accounts that are centrally managed as a group of related accounts through Organizations or by Macie invitation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `external` | long | no |  | The total number of buckets that are shared with one or more of the following or any combination of the following: an Amazon CloudFront OAI, a CloudFront OAC, or an Amazon Web Services account that isn't in the same Amazon Macie organization. |
| `internal` | long | no |  | The total number of buckets that are shared with one or more Amazon Web Services accounts in the same Amazon Macie organization. These buckets aren't shared with Amazon CloudFront OAIs or OACs. |
| `notShared` | long | no |  | The total number of buckets that aren't shared with other Amazon Web Services accounts, Amazon CloudFront OAIs, or CloudFront OACs. |
| `unknown` | long | no |  | The total number of buckets that Amazon Macie wasn't able to evaluate shared access settings for. For example, the buckets' permissions settings or a quota prevented Macie from retrieving the requisite data. Macie can't determine whether the buckets are shared with other Amazon Web Services accounts, Amazon CloudFront OAIs, or CloudFront OACs. |

### BucketCountPolicyAllowsUnencryptedObjectUploads

- Kind: structure
- Provides information about the number of S3 buckets whose bucket policies do or don't require server-side encryption of objects when objects are added to the buckets.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `allowsUnencryptedObjectUploads` | long | no |  | The total number of buckets that don't have a bucket policy or have a bucket policy that doesn't require server-side encryption of new objects. If a bucket policy exists, the policy doesn't require PutObject requests to include a valid server-side encryption header: the x-amz-server-side-encryption header with a value of AES256 or aws:kms, or the x-amz-server-side-encryption-customer-algorithm header with a value of AES256. |
| `deniesUnencryptedObjectUploads` | long | no |  | The total number of buckets whose bucket policies require server-side encryption of new objects. PutObject requests for these buckets must include a valid server-side encryption header: the x-amz-server-side-encryption header with a value of AES256 or aws:kms, or the x-amz-server-side-encryption-customer-algorithm header with a value of AES256. |
| `unknown` | long | no |  | The total number of buckets that Amazon Macie wasn't able to evaluate server-side encryption requirements for. For example, the buckets' permissions settings or a quota prevented Macie from retrieving the requisite data. Macie can't determine whether bucket policies for the buckets require server-side encryption of new objects. |

### BucketCriteriaAdditionalProperties

- Kind: structure
- Specifies the operator to use in a property-based condition that filters the results of a query for information about S3 buckets.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eq` | list<string> | no |  | The value for the property matches (equals) the specified value. If you specify multiple values, Amazon Macie uses OR logic to join the values. |
| `gt` | long | no |  | The value for the property is greater than the specified value. |
| `gte` | long | no |  | The value for the property is greater than or equal to the specified value. |
| `lt` | long | no |  | The value for the property is less than the specified value. |
| `lte` | long | no |  | The value for the property is less than or equal to the specified value. |
| `neq` | list<string> | no |  | The value for the property doesn't match (doesn't equal) the specified value. If you specify multiple values, Amazon Macie uses OR logic to join the values. |
| `prefix` | string | no |  | The name of the bucket begins with the specified value. |

### BucketLevelPermissions

- Kind: structure
- Provides information about the bucket-level permissions settings for an S3 bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accessControlList` | [AccessControlList](shapes-1.md#accesscontrollist) | no |  | The permissions settings of the access control list (ACL) for the bucket. This value is null if an ACL hasn't been defined for the bucket. |
| `blockPublicAccess` | [BlockPublicAccess](shapes-1.md#blockpublicaccess) | no |  | The block public access settings for the bucket. |
| `bucketPolicy` | [BucketPolicy](shapes-1.md#bucketpolicy) | no |  | The permissions settings of the bucket policy for the bucket. This value is null if a bucket policy hasn't been defined for the bucket. |

### BucketMetadataErrorCode

- Kind: enum
- The code for an error or issue that prevented Amazon Macie from retrieving and processing information about an S3 bucket and the bucket's objects.

| Value | Description |
|---|---|
| `ACCESS_DENIED` |  |
| `BUCKET_COUNT_EXCEEDS_QUOTA` |  |

### BucketPermissionConfiguration

- Kind: structure
- Provides information about the account-level and bucket-level permissions settings for an S3 bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountLevelPermissions` | [AccountLevelPermissions](shapes-1.md#accountlevelpermissions) | no |  | The account-level permissions settings that apply to the bucket. |
| `bucketLevelPermissions` | [BucketLevelPermissions](shapes-1.md#bucketlevelpermissions) | no |  | The bucket-level permissions settings for the bucket. |

### BucketPolicy

- Kind: structure
- Provides information about the permissions settings of the bucket policy for an S3 bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `allowsPublicReadAccess` | boolean | no |  | Specifies whether the bucket policy allows the general public to have read access to the bucket. |
| `allowsPublicWriteAccess` | boolean | no |  | Specifies whether the bucket policy allows the general public to have write access to the bucket. |

### BucketPublicAccess

- Kind: structure
- Provides information about the permissions settings that determine whether an S3 bucket is publicly accessible.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `effectivePermission` | [EffectivePermission](shapes-1.md#effectivepermission) | no |  | Specifies whether the bucket is publicly accessible due to the combination of permissions settings that apply to the bucket. Possible values are:<br>- NOT_PUBLIC - The bucket isn't publicly accessible.<br>- PUBLIC - The bucket is publicly accessible.<br>- UNKNOWN - Amazon Macie can't determine whether the bucket is publicly accessible. |
| `permissionConfiguration` | [BucketPermissionConfiguration](shapes-1.md#bucketpermissionconfiguration) | no |  | The account-level and bucket-level permissions settings for the bucket. |

### BucketSortCriteria

- Kind: structure
- Specifies criteria for sorting the results of a query for information about S3 buckets.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attributeName` | string | no |  | The name of the bucket property to sort the results by. This value can be one of the following properties that Amazon Macie defines as bucket metadata: accountId, bucketName, classifiableObjectCount, classifiableSizeInBytes, objectCount, sensitivityScore, or sizeInBytes. |
| `orderBy` | [OrderBy](shapes-1.md#orderby) | no |  | The sort order to apply to the results, based on the value specified by the attributeName property. Valid values are: ASC, sort the results in ascending order; and, DESC, sort the results in descending order. |

### Cell

- Kind: structure
- Specifies the location of an occurrence of sensitive data in a Microsoft Excel workbook, CSV file, or TSV file.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cellReference` | string | no |  | The location of the cell, as an absolute cell reference, that contains the sensitive data, for example Sheet2!C5 for cell C5 on Sheet2 in a Microsoft Excel workbook. This value is null for CSV and TSV files. |
| `column` | long | no |  | The column number of the column that contains the sensitive data. For a Microsoft Excel workbook, this value correlates to the alphabetical character(s) for a column identifier, for example: 1 for column A, 2 for column B, and so on. |
| `columnName` | string | no |  | The name of the column that contains the sensitive data, if available. |
| `row` | long | no |  | The row number of the row that contains the sensitive data. |

### ClassificationExportConfiguration

- Kind: structure
- Specifies where to store data classification results, and the encryption settings to use when storing results in that location. The location must be an S3 general purpose bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3Destination` | [S3Destination](shapes-1.md#s3destination) | no |  | The S3 bucket to store data classification results in, and the encryption settings to use when storing results in that bucket. |

### ClassificationResultStatus

- Kind: structure
- Provides information about the status of a sensitive data finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | string | no |  | The status of the finding. Possible values are:<br>- COMPLETE - Amazon Macie successfully completed its analysis of the S3 object that the finding applies to.<br>- PARTIAL - Macie analyzed only a subset of the data in the S3 object that the finding applies to. For example, the object is an archive file that contains files in an unsupported format.<br>- SKIPPED - Macie wasn't able to analyze the S3 object that the finding applies to. For example, the object is a file that uses an unsupported format. |
| `reason` | string | no |  | A brief description of the status of the finding. This value is null if the status (code) of the finding is COMPLETE.<br>Amazon Macie uses this value to notify you of any errors, warnings, or considerations that might impact your analysis of the finding and the affected S3 object. Possible values are:<br>- ARCHIVE_CONTAINS_UNPROCESSED_FILES - The object is an archive file and Macie extracted and analyzed only some or none of the files in the archive. To determine which files Macie analyzed, if any, refer to the corresponding sensitive data discovery result for the finding (classificationDetails.detailedResultsLocation).<br>- ARCHIVE_EXCEEDS_SIZE_LIMIT - The object is an archive file whose total storage size exceeds the size quota for this type of archive.<br>- ARCHIVE_NESTING_LEVEL_OVER_LIMIT - The object is an archive file whose nested depth exceeds the quota for the maximum number of nested levels that Macie analyzes for this type of archive.<br>- ARCHIVE_TOTAL_BYTES_EXTRACTED_OVER_LIMIT - The object is an archive file that exceeds the quota for the maximum amount of data that Macie extracts and analyzes for this type of archive.<br>- ARCHIVE_TOTAL_DOCUMENTS_PROCESSED_OVER_LIMIT - The object is an archive file that contains more than the maximum number of files that Macie extracts and analyzes for this type of archive.<br>- FILE_EXCEEDS_SIZE_LIMIT - The storage size of the object exceeds the size quota for this type of file.<br>- INVALID_ENCRYPTION - The object is encrypted using server-side encryption but Macie isn't allowed to use the key. Macie can't decrypt and analyze the object.<br>- INVALID_KMS_KEY - The object is encrypted with an KMS key that was disabled or is being deleted. Macie can't decrypt and analyze the object.<br>- INVALID_OBJECT_STATE - The object doesn't use a supported Amazon S3 storage class.<br>- JSON_NESTING_LEVEL_OVER_LIMIT - The object contains JSON data and the nested depth of the data exceeds the quota for the number of nested levels that Macie analyzes for this type of file.<br>- MALFORMED_FILE - The object is a malformed or corrupted file. An error occurred when Macie attempted to detect the file's type or extract data from the file.<br>- MALFORMED_OR_FILE_SIZE_EXCEEDS_LIMIT - The object is a Microsoft Office file that is malformed or exceeds the size quota for this type of file. If the file is malformed, an error occurred when Macie attempted to extract data from the file.<br>- NO_SUCH_BUCKET_AVAILABLE - The object was in a bucket that was deleted shortly before or when Macie attempted to analyze the object.<br>- OBJECT_VERSION_MISMATCH - The object was changed while Macie was analyzing it.<br>- OOXML_UNCOMPRESSED_RATIO_EXCEEDS_LIMIT - The object is an Office Open XML file whose compression ratio exceeds the compression quota for this type of file.<br>- OOXML_UNCOMPRESSED_SIZE_EXCEEDS_LIMIT - The object is an Office Open XML file that exceeds the size quota for this type of file.<br>- PERMISSION_DENIED - Macie isn't allowed to access the object. The object's permissions settings prevent Macie from analyzing the object.<br>- SOURCE_OBJECT_NO_LONGER_AVAILABLE - The object was deleted shortly before or when Macie attempted to analyze it.<br>- TIME_CUT_OFF_REACHED - Macie started analyzing the object but additional analysis would exceed the time quota for analyzing an object.<br>- UNABLE_TO_PARSE_FILE - The object is a file that contains structured data and an error occurred when Macie attempted to parse the data.<br>- UNSUPPORTED_FILE_TYPE_EXCEPTION - The object is a file that uses an unsupported file or storage format.<br>For information about quotas, supported storage classes, and supported file and storage formats, see [Quotas](https://docs.aws.amazon.com/macie/latest/user/macie-quotas.html) and [Supported storage classes and formats](https://docs.aws.amazon.com/macie/latest/user/discovery-supported-storage.html) in the Amazon Macie User Guide. |

### ClassificationScopeSummary

- Kind: structure
- Provides information about the classification scope for an Amazon Macie account. Macie uses the scope's settings when it performs automated sensitive data discovery for the account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | pattern `^[0-9a-z]*$` | The unique identifier for the classification scope. |
| `name` | string | no | pattern `^[0-9a-zA-Z_\\-]*$` | The name of the classification scope: automated-sensitive-data-discovery. |

### ClassificationScopeUpdateOperation

- Kind: enum
- Specifies how to apply changes to the S3 bucket exclusion list defined by the classification scope for an Amazon Macie account. Valid values are:

| Value | Description |
|---|---|
| `ADD` |  |
| `REPLACE` |  |
| `REMOVE` |  |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- Provides information about an error that occurred due to a versioning conflict for a specified resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The explanation of the error that occurred. |

### CriterionAdditionalProperties

- Kind: structure
- Specifies the operator to use in a property-based condition that filters the results of a query for findings. For detailed information and examples of each operator, see [Fundamentals of filtering findings](https://docs.aws.amazon.com/macie/latest/user/findings-filter-basics.html) in the Amazon Macie User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eq` | list<string> | no |  | The value for the property matches (equals) the specified value. If you specify multiple values, Macie uses OR logic to join the values. |
| `eqExactMatch` | list<string> | no |  | The value for the property exclusively matches (equals an exact match for) all the specified values. If you specify multiple values, Amazon Macie uses AND logic to join the values.<br>You can use this operator with the following properties: customDataIdentifiers.detections.arn, customDataIdentifiers.detections.name, resourcesAffected.s3Bucket.tags.key, resourcesAffected.s3Bucket.tags.value, resourcesAffected.s3Object.tags.key, resourcesAffected.s3Object.tags.value, sensitiveData.category, and sensitiveData.detections.type. |
| `gt` | long | no |  | The value for the property is greater than the specified value. |
| `gte` | long | no |  | The value for the property is greater than or equal to the specified value. |
| `lt` | long | no |  | The value for the property is less than the specified value. |
| `lte` | long | no |  | The value for the property is less than or equal to the specified value. |
| `neq` | list<string> | no |  | The value for the property doesn't match (doesn't equal) the specified value. If you specify multiple values, Macie uses OR logic to join the values. |

### Currency

- Kind: enum
- The type of currency that the data for an Amazon Macie usage metric is reported in. Possible values are:

| Value | Description |
|---|---|
| `USD` |  |

### CustomDataIdentifierSummary

- Kind: structure
- Provides information about a custom data identifier.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no |  | The Amazon Resource Name (ARN) of the custom data identifier. |
| `createdAt` | timestamp | no |  | The date and time, in UTC and extended ISO 8601 format, when the custom data identifier was created. |
| `description` | string | no |  | The custom description of the custom data identifier. |
| `id` | string | no |  | The unique identifier for the custom data identifier. |
| `name` | string | no |  | The custom name of the custom data identifier. |

### CustomDataIdentifiers

- Kind: structure
- Provides information about custom data identifiers that produced a sensitive data finding, and the number of occurrences of the data that they detected for the finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `detections` | list<[CustomDetection](shapes-1.md#customdetection)> | no |  | The custom data identifiers that detected the data, and the number of occurrences of the data that each identifier detected. |
| `totalCount` | long | no |  | The total number of occurrences of the data that was detected by the custom data identifiers and produced the finding. |

### CustomDetection

- Kind: structure
- Provides information about a custom data identifier that produced a sensitive data finding, and the sensitive data that it detected for the finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no |  | The unique identifier for the custom data identifier. |
| `count` | long | no |  | The total number of occurrences of the sensitive data that the custom data identifier detected. |
| `name` | string | no |  | The name of the custom data identifier. |
| `occurrences` | [Occurrences](shapes-1.md#occurrences) | no |  | The location of 1-15 occurrences of the sensitive data that the custom data identifier detected. A finding includes location data for a maximum of 15 occurrences of sensitive data. |

### DailySchedule

- Kind: structure
- Specifies that a classification job runs once a day, every day. This is an empty object.

(no members)

### DataIdentifierSeverity

- Kind: enum
- The severity of a finding, ranging from LOW, for least severe, to HIGH, for most severe. Valid values are:

| Value | Description |
|---|---|
| `LOW` |  |
| `MEDIUM` |  |
| `HIGH` |  |

### DataIdentifierType

- Kind: enum
- The type of data identifier that detected a specific type of sensitive data in an S3 bucket. Possible values are:

| Value | Description |
|---|---|
| `CUSTOM` |  |
| `MANAGED` |  |

### DayOfWeek

- Kind: enum

| Value | Description |
|---|---|
| `SUNDAY` |  |
| `MONDAY` |  |
| `TUESDAY` |  |
| `WEDNESDAY` |  |
| `THURSDAY` |  |
| `FRIDAY` |  |
| `SATURDAY` |  |

### DefaultDetection

- Kind: structure
- Provides information about a type of sensitive data that was detected by a managed data identifier and produced a sensitive data finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `count` | long | no |  | The total number of occurrences of the type of sensitive data that was detected. |
| `occurrences` | [Occurrences](shapes-1.md#occurrences) | no |  | The location of 1-15 occurrences of the sensitive data that was detected. A finding includes location data for a maximum of 15 occurrences of sensitive data. |
| `type` | string | no |  | The type of sensitive data that was detected. For example, AWS_CREDENTIALS, PHONE_NUMBER, or ADDRESS. |

### DetectedDataDetails

- Kind: structure
- Specifies 1-10 occurrences of a specific type of sensitive data reported by a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `value` | string | yes | length 1..128 | An occurrence of the specified type of sensitive data. Each occurrence contains 1-128 characters. |

### Detection

- Kind: structure
- Provides information about a type of sensitive data that Amazon Macie found in an S3 bucket while performing automated sensitive data discovery for an account. The information also specifies the custom or managed data identifier that detected the data. This information is available only if automated sensitive data discovery has been enabled for the account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no |  | If the sensitive data was detected by a custom data identifier, the Amazon Resource Name (ARN) of the custom data identifier that detected the data. Otherwise, this value is null. |
| `count` | long | no |  | The total number of occurrences of the sensitive data. |
| `id` | string | no |  | The unique identifier for the custom data identifier or managed data identifier that detected the sensitive data. For additional details about a specified managed data identifier, see [Using managed data identifiers](https://docs.aws.amazon.com/macie/latest/user/managed-data-identifiers.html) in the Amazon Macie User Guide. |
| `name` | string | no |  | The name of the custom data identifier or managed data identifier that detected the sensitive data. For a managed data identifier, this value is the same as the unique identifier (id). |
| `suppressed` | boolean | no |  | Specifies whether occurrences of this type of sensitive data are excluded (true) or included (false) in the bucket's sensitivity score, if the score is calculated by Amazon Macie. |
| `type` | [DataIdentifierType](shapes-1.md#dataidentifiertype) | no |  | The type of data identifier that detected the sensitive data. Possible values are: CUSTOM, for a custom data identifier; and, MANAGED, for a managed data identifier. |

### DomainDetails

- Kind: structure
- Provides information about the domain name of the device that an entity used to perform an action on an affected resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainName` | string | no |  | The name of the domain. |

### EffectivePermission

- Kind: enum

| Value | Description |
|---|---|
| `PUBLIC` |  |
| `NOT_PUBLIC` |  |
| `UNKNOWN` |  |

### EncryptionType

- Kind: enum
- The server-side encryption algorithm that was used to encrypt an S3 object or is used by default to encrypt objects that are added to an S3 bucket. Possible values are:

| Value | Description |
|---|---|
| `NONE` |  |
| `AES256` |  |
| `aws:kms` |  |
| `UNKNOWN` |  |
| `aws:kms:dsse` |  |

### ErrorCode

- Kind: enum
- The source of an issue or delay. Possible values are:

| Value | Description |
|---|---|
| `ClientError` |  |
| `InternalError` |  |

### FindingAction

- Kind: structure
- Provides information about an action that occurred for a resource and produced a policy finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `actionType` | [FindingActionType](shapes-1.md#findingactiontype) | no |  | The type of action that occurred for the affected resource. This value is typically AWS_API_CALL, which indicates that an entity invoked an API operation for the resource. |
| `apiCallDetails` | [ApiCallDetails](shapes-1.md#apicalldetails) | no |  | The invocation details of the API operation that an entity invoked for the affected resource, if the value for the actionType property is AWS_API_CALL. |

### FindingActionType

- Kind: enum
- The type of action that occurred for the resource and produced the policy finding:

| Value | Description |
|---|---|
| `AWS_API_CALL` |  |

### FindingCategory

- Kind: enum
- The category of the finding. Possible values are:

| Value | Description |
|---|---|
| `CLASSIFICATION` |  |
| `POLICY` |  |

### FindingCriteria

- Kind: structure
- Specifies, as a map, one or more property-based conditions that filter the results of a query for findings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `criterion` | map<string, [CriterionAdditionalProperties](shapes-1.md#criterionadditionalproperties)> | no |  | A condition that specifies the property, operator, and one or more values to use to filter the results. |

### FindingPublishingFrequency

- Kind: enum
- The frequency with which Amazon Macie publishes updates to policy findings for an account. This includes publishing updates to Security Hub and Amazon EventBridge (formerly Amazon CloudWatch Events). For more information, see [Monitoring and processing findings](https://docs.aws.amazon.com/macie/latest/user/findings-monitor.html) in the Amazon Macie User Guide. Valid values are:

| Value | Description |
|---|---|
| `FIFTEEN_MINUTES` |  |
| `ONE_HOUR` |  |
| `SIX_HOURS` |  |

### FindingStatisticsSortAttributeName

- Kind: enum
- The grouping to sort the results by. Valid values are:

| Value | Description |
|---|---|
| `groupKey` |  |
| `count` |  |

### FindingStatisticsSortCriteria

- Kind: structure
- Specifies criteria for sorting the results of a query that retrieves aggregated statistical data about findings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attributeName` | [FindingStatisticsSortAttributeName](shapes-1.md#findingstatisticssortattributename) | no |  | The grouping to sort the results by. Valid values are: count, sort the results by the number of findings in each group of results; and, groupKey, sort the results by the name of each group of results. |
| `orderBy` | [OrderBy](shapes-1.md#orderby) | no |  | The sort order to apply to the results, based on the value for the property specified by the attributeName property. Valid values are: ASC, sort the results in ascending order; and, DESC, sort the results in descending order. |

### FindingType

- Kind: enum
- The type of finding. For details about each type, see [Types of findings](https://docs.aws.amazon.com/macie/latest/user/findings-types.html) in the Amazon Macie User Guide. Possible values are:

| Value | Description |
|---|---|
| `SensitiveData:S3Object/Multiple` |  |
| `SensitiveData:S3Object/Financial` |  |
| `SensitiveData:S3Object/Personal` |  |
| `SensitiveData:S3Object/Credentials` |  |
| `SensitiveData:S3Object/CustomIdentifier` |  |
| `Policy:IAMUser/S3BucketPublic` |  |
| `Policy:IAMUser/S3BucketSharedExternally` |  |
| `Policy:IAMUser/S3BucketReplicatedExternally` |  |
| `Policy:IAMUser/S3BucketEncryptionDisabled` |  |
| `Policy:IAMUser/S3BlockPublicAccessDisabled` |  |
| `Policy:IAMUser/S3BucketSharedWithCloudFront` |  |

### FindingsFilterAction

- Kind: enum
- The action to perform on findings that match the filter criteria. To suppress (automatically archive) findings that match the criteria, set this value to ARCHIVE. Valid values are:

| Value | Description |
|---|---|
| `ARCHIVE` |  |
| `NOOP` |  |

### FindingsFilterListItem

- Kind: structure
- Provides information about a findings filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `action` | [FindingsFilterAction](shapes-1.md#findingsfilteraction) | no |  | The action that's performed on findings that match the filter criteria. Possible values are: ARCHIVE, suppress (automatically archive) the findings; and, NOOP, don't perform any action on the findings. |
| `arn` | string | no |  | The Amazon Resource Name (ARN) of the filter. |
| `id` | string | no |  | The unique identifier for the filter. |
| `name` | string | no |  | The custom name of the filter. |
| `tags` | map<string, string> | no |  | A map of key-value pairs that specifies which tags (keys and values) are associated with the filter. |

### GroupBy

- Kind: enum

| Value | Description |
|---|---|
| `resourcesAffected.s3Bucket.name` |  |
| `type` |  |
| `classificationDetails.jobId` |  |
| `severity.description` |  |

### GroupCount

- Kind: structure
- Provides a group of results for a query that retrieved aggregated statistical data about findings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `count` | long | no |  | The total number of findings in the group of query results. |
| `groupKey` | string | no |  | The name of the property that defines the group in the query results, as specified by the groupBy property in the query request. |

### IamUser

- Kind: structure
- Provides information about an Identity and Access Management (IAM) user who performed an action on an affected resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | no |  | The unique identifier for the Amazon Web Services account that's associated with the IAM user who performed the action. |
| `arn` | string | no |  | The Amazon Resource Name (ARN) of the principal that performed the action. The last section of the ARN contains the name of the user who performed the action. |
| `principalId` | string | no |  | The unique identifier for the IAM user who performed the action. |
| `userName` | string | no |  | The username of the IAM user who performed the action. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- Provides information about an error that occurred due to an unknown internal server error, exception, or failure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The explanation of the error that occurred. |

### Invitation

- Kind: structure
- Provides information about an Amazon Macie membership invitation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | no |  | The Amazon Web Services account ID for the account that sent the invitation. |
| `invitationId` | string | no |  | The unique identifier for the invitation. |
| `invitedAt` | timestamp | no |  | The date and time, in UTC and extended ISO 8601 format, when the invitation was sent. |
| `relationshipStatus` | [RelationshipStatus](shapes-1.md#relationshipstatus) | no |  | The status of the relationship between the account that sent the invitation and the account that received the invitation. |

### IpAddressDetails

- Kind: structure
- Provides information about the IP address of the device that an entity used to perform an action on an affected resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ipAddressV4` | string | no |  | The Internet Protocol version 4 (IPv4) address of the device. |
| `ipCity` | [IpCity](shapes-1.md#ipcity) | no |  | The city that the IP address originated from. |
| `ipCountry` | [IpCountry](shapes-1.md#ipcountry) | no |  | The country that the IP address originated from. |
| `ipGeoLocation` | [IpGeoLocation](shapes-1.md#ipgeolocation) | no |  | The geographic coordinates of the location that the IP address originated from. |
| `ipOwner` | [IpOwner](shapes-1.md#ipowner) | no |  | The registered owner of the IP address. |

### IpCity

- Kind: structure
- Provides information about the city that an IP address originated from.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The name of the city. |

### IpCountry

- Kind: structure
- Provides information about the country that an IP address originated from.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | string | no |  | The two-character code, in ISO 3166-1 alpha-2 format, for the country that the IP address originated from. For example, US for the United States. |
| `name` | string | no |  | The name of the country that the IP address originated from. |

### IpGeoLocation

- Kind: structure
- Provides geographic coordinates that indicate where a specified IP address originated from.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lat` | double | no |  | The latitude coordinate of the location, rounded to four decimal places. |
| `lon` | double | no |  | The longitude coordinate of the location, rounded to four decimal places. |

### IpOwner

- Kind: structure
- Provides information about the registered owner of an IP address.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `asn` | string | no |  | The autonomous system number (ASN) for the autonomous system that included the IP address. |
| `asnOrg` | string | no |  | The organization identifier that's associated with the autonomous system number (ASN) for the autonomous system that included the IP address. |
| `isp` | string | no |  | The name of the internet service provider (ISP) that owned the IP address. |
| `org` | string | no |  | The name of the organization that owned the IP address. |

### IsDefinedInJob

- Kind: enum

| Value | Description |
|---|---|
| `TRUE` |  |
| `FALSE` |  |
| `UNKNOWN` |  |

### IsMonitoredByJob

- Kind: enum

| Value | Description |
|---|---|
| `TRUE` |  |
| `FALSE` |  |
| `UNKNOWN` |  |

### JobComparator

- Kind: enum
- The operator to use in a condition. Depending on the type of condition, possible values are:

| Value | Description |
|---|---|
| `EQ` |  |
| `GT` |  |
| `GTE` |  |
| `LT` |  |
| `LTE` |  |
| `NE` |  |
| `CONTAINS` |  |
| `STARTS_WITH` |  |

### JobDetails

- Kind: structure
- Specifies whether any one-time or recurring classification jobs are configured to analyze objects in an S3 bucket, and, if so, the details of the job that ran most recently.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `isDefinedInJob` | [IsDefinedInJob](shapes-1.md#isdefinedinjob) | no |  | Specifies whether any one-time or recurring jobs are configured to analyze objects in the bucket. Possible values are:<br>- TRUE - The bucket is explicitly included in the bucket definition (S3BucketDefinitionForJob) for one or more jobs and at least one of those jobs has a status other than CANCELLED. Or the bucket matched the bucket criteria (S3BucketCriteriaForJob) for at least one job that previously ran.<br>- FALSE - The bucket isn't explicitly included in the bucket definition (S3BucketDefinitionForJob) for any jobs, all the jobs that explicitly include the bucket in their bucket definitions have a status of CANCELLED, or the bucket didn't match the bucket criteria (S3BucketCriteriaForJob) for any jobs that previously ran.<br>- UNKNOWN - An exception occurred when Amazon Macie attempted to retrieve job data for the bucket. |
| `isMonitoredByJob` | [IsMonitoredByJob](shapes-1.md#ismonitoredbyjob) | no |  | Specifies whether any recurring jobs are configured to analyze objects in the bucket. Possible values are:<br>- TRUE - The bucket is explicitly included in the bucket definition (S3BucketDefinitionForJob) for one or more recurring jobs or the bucket matches the bucket criteria (S3BucketCriteriaForJob) for one or more recurring jobs. At least one of those jobs has a status other than CANCELLED.<br>- FALSE - The bucket isn't explicitly included in the bucket definition (S3BucketDefinitionForJob) for any recurring jobs, the bucket doesn't match the bucket criteria (S3BucketCriteriaForJob) for any recurring jobs, or all the recurring jobs that are configured to analyze data in the bucket have a status of CANCELLED.<br>- UNKNOWN - An exception occurred when Amazon Macie attempted to retrieve job data for the bucket. |
| `lastJobId` | string | no |  | The unique identifier for the job that ran most recently and is configured to analyze objects in the bucket, either the latest run of a recurring job or the only run of a one-time job.<br>This value is typically null if the value for the isDefinedInJob property is FALSE or UNKNOWN. |
| `lastJobRunTime` | timestamp | no |  | The date and time, in UTC and extended ISO 8601 format, when the job (lastJobId) started. If the job is a recurring job, this value indicates when the most recent run started.<br>This value is typically null if the value for the isDefinedInJob property is FALSE or UNKNOWN. |

### JobStatus

- Kind: enum
- The status of a classification job. Possible values are:

| Value | Description |
|---|---|
| `RUNNING` |  |
| `PAUSED` |  |
| `CANCELLED` |  |
| `COMPLETE` |  |
| `IDLE` |  |
| `USER_PAUSED` |  |

### JobType

- Kind: enum
- The schedule for running a classification job. Valid values are:

| Value | Description |
|---|---|
| `ONE_TIME` |  |
| `SCHEDULED` |  |

### KeyValuePair

- Kind: structure
- Provides information about the tags that are associated with an S3 bucket or object. Each tag consists of a required tag key and an associated tag value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | no |  | One part of a key-value pair that comprises a tag. A tag key is a general label that acts as a category for more specific tag values. |
| `value` | string | no |  | One part of a key-value pair that comprises a tag. A tag value acts as a descriptor for a tag key. A tag value can be an empty string. |

### LastRunErrorStatus

- Kind: structure
- Specifies whether any account- or bucket-level access errors occurred when a classification job ran. For information about using logging data to investigate these errors, see [Monitoring sensitive data discovery jobs](https://docs.aws.amazon.com/macie/latest/user/discovery-jobs-monitor-cw-logs.html) in the Amazon Macie User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | [LastRunErrorStatusCode](shapes-1.md#lastrunerrorstatuscode) | no |  | Specifies whether any account- or bucket-level access errors occurred when the job ran. For a recurring job, this value indicates the error status of the job's most recent run. Possible values are:<br>- ERROR - One or more errors occurred. Amazon Macie didn't process all the data specified for the job.<br>- NONE - No errors occurred. Macie processed all the data specified for the job. |

### LastRunErrorStatusCode

- Kind: enum
- Specifies whether any account- or bucket-level access errors occurred during the run of a one-time classification job or the most recent run of a recurring classification job. Possible values are:

| Value | Description |
|---|---|
| `NONE` |  |
| `ERROR` |  |

### ListJobsFilterCriteria

- Kind: structure
- Specifies criteria for filtering the results of a request for information about classification jobs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `excludes` | list<[ListJobsFilterTerm](shapes-1.md#listjobsfilterterm)> | no |  | An array of objects, one for each condition that determines which jobs to exclude from the results. |
| `includes` | list<[ListJobsFilterTerm](shapes-1.md#listjobsfilterterm)> | no |  | An array of objects, one for each condition that determines which jobs to include in the results. |

### ListJobsFilterKey

- Kind: enum
- The property to use to filter the results. Valid values are:

| Value | Description |
|---|---|
| `jobType` |  |
| `jobStatus` |  |
| `createdAt` |  |
| `name` |  |

### ListJobsFilterTerm

- Kind: structure
- Specifies a condition that filters the results of a request for information about classification jobs. Each condition consists of a property, an operator, and one or more values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `comparator` | [JobComparator](shapes-1.md#jobcomparator) | no |  | The operator to use to filter the results. |
| `key` | [ListJobsFilterKey](shapes-1.md#listjobsfilterkey) | no |  | The property to use to filter the results. |
| `values` | list<string> | no |  | An array that lists one or more values to use to filter the results. |

### ListJobsSortAttributeName

- Kind: enum
- The property to sort the results by. Valid values are:

| Value | Description |
|---|---|
| `createdAt` |  |
| `jobStatus` |  |
| `name` |  |
| `jobType` |  |

### ListJobsSortCriteria

- Kind: structure
- Specifies criteria for sorting the results of a request for information about classification jobs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attributeName` | [ListJobsSortAttributeName](shapes-1.md#listjobssortattributename) | no |  | The property to sort the results by. |
| `orderBy` | [OrderBy](shapes-1.md#orderby) | no |  | The sort order to apply to the results, based on the value for the property specified by the attributeName property. Valid values are: ASC, sort the results in ascending order; and, DESC, sort the results in descending order. |

### MacieStatus

- Kind: enum
- The status of an Amazon Macie account. Valid values are:

| Value | Description |
|---|---|
| `PAUSED` |  |
| `ENABLED` |  |

### ManagedDataIdentifierSelector

- Kind: enum
- The selection type that determines which managed data identifiers a classification job uses to analyze data. Valid values are:

| Value | Description |
|---|---|
| `ALL` |  |
| `EXCLUDE` |  |
| `INCLUDE` |  |
| `NONE` |  |
| `RECOMMENDED` |  |

### MatchingBucket

- Kind: structure
- Provides statistical data and other information about an S3 bucket that Amazon Macie monitors and analyzes for your account. By default, object count and storage size values include data for object parts that are the result of incomplete multipart uploads. For more information, see [How Macie monitors Amazon S3 data security](https://docs.aws.amazon.com/macie/latest/user/monitoring-s3-how-it-works.html) in the Amazon Macie User Guide.<br>If an error or issue prevents Macie from retrieving and processing information about the bucket or the bucket's objects, the value for many of these properties is null. Key exceptions are accountId and bucketName. To identify the cause, refer to the errorCode and errorMessage values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | no |  | The unique identifier for the Amazon Web Services account that owns the bucket. |
| `automatedDiscoveryMonitoringStatus` | [AutomatedDiscoveryMonitoringStatus](shapes-1.md#automateddiscoverymonitoringstatus) | no |  | Specifies whether automated sensitive data discovery is currently configured to analyze objects in the bucket. Possible values are: MONITORED, the bucket is included in analyses; and, NOT_MONITORED, the bucket is excluded from analyses. If automated sensitive data discovery is disabled for your account, this value is NOT_MONITORED. |
| `bucketName` | string | no |  | The name of the bucket. |
| `classifiableObjectCount` | long | no |  | The total number of objects that Amazon Macie can analyze in the bucket. These objects use a supported storage class and have a file name extension for a supported file or storage format. |
| `classifiableSizeInBytes` | long | no |  | The total storage size, in bytes, of the objects that Amazon Macie can analyze in the bucket. These objects use a supported storage class and have a file name extension for a supported file or storage format.<br>If versioning is enabled for the bucket, Macie calculates this value based on the size of the latest version of each applicable object in the bucket. This value doesn't reflect the storage size of all versions of each applicable object in the bucket. |
| `errorCode` | [BucketMetadataErrorCode](shapes-1.md#bucketmetadataerrorcode) | no |  | The code for an error or issue that prevented Amazon Macie from retrieving and processing information about the bucket and the bucket's objects. Possible values are:<br>- ACCESS_DENIED - Macie doesn't have permission to retrieve the information. For example, the bucket has a restrictive bucket policy and Amazon S3 denied the request.<br>- BUCKET_COUNT_EXCEEDS_QUOTA - Retrieving and processing the information would exceed the quota for the number of buckets that Macie monitors for an account (10,000).<br>If this value is null, Macie was able to retrieve and process the information. |
| `errorMessage` | string | no |  | A brief description of the error or issue (errorCode) that prevented Amazon Macie from retrieving and processing information about the bucket and the bucket's objects. This value is null if Macie was able to retrieve and process the information. |
| `jobDetails` | [JobDetails](shapes-1.md#jobdetails) | no |  | Specifies whether any one-time or recurring classification jobs are configured to analyze objects in the bucket, and, if so, the details of the job that ran most recently. |
| `lastAutomatedDiscoveryTime` | timestamp | no |  | The date and time, in UTC and extended ISO 8601 format, when Amazon Macie most recently analyzed objects in the bucket while performing automated sensitive data discovery. This value is null if this analysis hasn't occurred. |
| `objectCount` | long | no |  | The total number of objects in the bucket. |
| `objectCountByEncryptionType` | [ObjectCountByEncryptionType](shapes-1.md#objectcountbyencryptiontype) | no |  | The total number of objects in the bucket, grouped by server-side encryption type. This includes a grouping that reports the total number of objects that aren't encrypted or use client-side encryption. |
| `sensitivityScore` | integer | no |  | The sensitivity score for the bucket, ranging from -1 (classification error) to 100 (sensitive).<br>If automated sensitive data discovery has never been enabled for your account or it's been disabled for your organization or standalone account for more than 30 days, possible values are: 1, the bucket is empty; or, 50, the bucket stores objects but it's been excluded from recent analyses. |
| `sizeInBytes` | long | no |  | The total storage size, in bytes, of the bucket.<br>If versioning is enabled for the bucket, Amazon Macie calculates this value based on the size of the latest version of each object in the bucket. This value doesn't reflect the storage size of all versions of each object in the bucket. |
| `sizeInBytesCompressed` | long | no |  | The total storage size, in bytes, of the objects that are compressed (.gz, .gzip, .zip) files in the bucket.<br>If versioning is enabled for the bucket, Amazon Macie calculates this value based on the size of the latest version of each applicable object in the bucket. This value doesn't reflect the storage size of all versions of each applicable object in the bucket. |
| `unclassifiableObjectCount` | [ObjectLevelStatistics](shapes-1.md#objectlevelstatistics) | no |  | The total number of objects that Amazon Macie can't analyze in the bucket. These objects don't use a supported storage class or don't have a file name extension for a supported file or storage format. |
| `unclassifiableObjectSizeInBytes` | [ObjectLevelStatistics](shapes-1.md#objectlevelstatistics) | no |  | The total storage size, in bytes, of the objects that Amazon Macie can't analyze in the bucket. These objects don't use a supported storage class or don't have a file name extension for a supported file or storage format. |

### MatchingResource

- Kind: structure
- Provides statistical data and other information about an Amazon Web Services resource that Amazon Macie monitors and analyzes for your account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `matchingBucket` | [MatchingBucket](shapes-1.md#matchingbucket) | no |  | The details of an S3 bucket that Amazon Macie monitors and analyzes for your account. |

### Member

- Kind: structure
- Provides information about an account that's associated with an Amazon Macie administrator account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | no |  | The Amazon Web Services account ID for the account. |
| `administratorAccountId` | string | no |  | The Amazon Web Services account ID for the administrator account. |
| `arn` | string | no |  | The Amazon Resource Name (ARN) of the account. |
| `email` | string | no |  | The email address for the account. This value is null if the account is associated with the administrator account through Organizations. |
| `invitedAt` | timestamp | no |  | The date and time, in UTC and extended ISO 8601 format, when an Amazon Macie membership invitation was last sent to the account. This value is null if a Macie membership invitation hasn't been sent to the account. |
| `masterAccountId` | string | no |  | (Deprecated) The Amazon Web Services account ID for the administrator account. This property has been replaced by the administratorAccountId property and is retained only for backward compatibility. |
| `relationshipStatus` | [RelationshipStatus](shapes-1.md#relationshipstatus) | no |  | The current status of the relationship between the account and the administrator account. |
| `tags` | map<string, string> | no |  | A map of key-value pairs that specifies which tags (keys and values) are associated with the account in Amazon Macie. |
| `updatedAt` | timestamp | no |  | The date and time, in UTC and extended ISO 8601 format, of the most recent change to the status of the relationship between the account and the administrator account. |

### MonthlySchedule

- Kind: structure
- Specifies a monthly recurrence pattern for running a classification job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dayOfMonth` | integer | no |  | The numeric day of the month when Amazon Macie runs the job. This value can be an integer from 1 through 31.<br>If this value exceeds the number of days in a certain month, Macie doesn't run the job that month. Macie runs the job only during months that have the specified day. For example, if this value is 31 and a month has only 30 days, Macie doesn't run the job that month. To run the job every month, specify a value that's less than 29. |

### ObjectCountByEncryptionType

- Kind: structure
- Provides information about the number of objects that are in an S3 bucket and use certain types of server-side encryption, use client-side encryption, or aren't encrypted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `customerManaged` | long | no |  | The total number of objects that are encrypted with customer-provided keys. The objects use server-side encryption with customer-provided keys (SSE-C). |
| `kmsManaged` | long | no |  | The total number of objects that are encrypted with KMS keys, either Amazon Web Services managed keys or customer managed keys. The objects use dual-layer server-side encryption or server-side encryption with KMS keys (DSSE-KMS or SSE-KMS). |
| `s3Managed` | long | no |  | The total number of objects that are encrypted with Amazon S3 managed keys. The objects use server-side encryption with Amazon S3 managed keys (SSE-S3). |
| `unencrypted` | long | no |  | The total number of objects that use client-side encryption or aren't encrypted. |
| `unknown` | long | no |  | The total number of objects that Amazon Macie doesn't have current encryption metadata for. Macie can't provide current data about the encryption settings for these objects. |

### ObjectLevelStatistics

- Kind: structure
- Provides information about the total storage size (in bytes) or number of objects that Amazon Macie can't analyze in one or more S3 buckets. In a BucketMetadata or MatchingBucket object, this data is for a specific bucket. In a GetBucketStatisticsResponse object, this data is aggregated for all the buckets in the query results. If versioning is enabled for a bucket, storage size values are based on the size of the latest version of each applicable object in the bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `fileType` | long | no |  | The total storage size (in bytes) or number of objects that Amazon Macie can't analyze because the objects don't have a file name extension for a supported file or storage format. |
| `storageClass` | long | no |  | The total storage size (in bytes) or number of objects that Amazon Macie can't analyze because the objects use an unsupported storage class. |
| `total` | long | no |  | The total storage size (in bytes) or number of objects that Amazon Macie can't analyze because the objects use an unsupported storage class or don't have a file name extension for a supported file or storage format. |

### Occurrences

- Kind: structure
- Specifies the location of 1-15 occurrences of sensitive data that was detected by a managed data identifier or a custom data identifier and produced a sensitive data finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cells` | list<[Cell](shapes-1.md#cell)> | no |  | An array of objects, one for each occurrence of sensitive data in a Microsoft Excel workbook, CSV file, or TSV file. This value is null for all other types of files.<br>Each Cell object specifies a cell or field that contains the sensitive data. |
| `lineRanges` | list<[Range](shapes-1.md#range)> | no |  | An array of objects, one for each occurrence of sensitive data in an email message or a non-binary text file such as an HTML, TXT, or XML file. Each Range object specifies a line or inclusive range of lines that contains the sensitive data, and the position of the data on the specified line or lines.<br>This value is often null for file types that are supported by Cell, Page, or Record objects. Exceptions are the location of sensitive data in: unstructured sections of an otherwise structured file, such as a comment in a file; a malformed file that Amazon Macie analyzes as plain text; and, a CSV or TSV file that has any column names that contain sensitive data. |
| `offsetRanges` | list<[Range](shapes-1.md#range)> | no |  | Reserved for future use. |
| `pages` | list<[Page](shapes-1.md#page)> | no |  | An array of objects, one for each occurrence of sensitive data in an Adobe Portable Document Format file. This value is null for all other types of files.<br>Each Page object specifies a page that contains the sensitive data. |
| `records` | list<[Record](shapes-1.md#record)> | no |  | An array of objects, one for each occurrence of sensitive data in an Apache Avro object container, Apache Parquet file, JSON file, or JSON Lines file. This value is null for all other types of files.<br>For an Avro object container or Parquet file, each Record object specifies a record index and the path to a field in a record that contains the sensitive data. For a JSON or JSON Lines file, each Record object specifies the path to a field or array that contains the sensitive data. For a JSON Lines file, it also specifies the index of the line that contains the data. |

### OrderBy

- Kind: enum

| Value | Description |
|---|---|
| `ASC` |  |
| `DESC` |  |

### OriginType

- Kind: enum
- Specifies how Amazon Macie found the sensitive data that produced a finding. Possible values are:

| Value | Description |
|---|---|
| `SENSITIVE_DATA_DISCOVERY_JOB` |  |
| `AUTOMATED_SENSITIVE_DATA_DISCOVERY` |  |

### Page

- Kind: structure
- Specifies the location of an occurrence of sensitive data in an Adobe Portable Document Format file.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lineRange` | [Range](shapes-1.md#range) | no |  | Reserved for future use. |
| `offsetRange` | [Range](shapes-1.md#range) | no |  | Reserved for future use. |
| `pageNumber` | long | no |  | The page number of the page that contains the sensitive data. |

### Range

- Kind: structure
- Specifies the location of an occurrence of sensitive data in an email message or a non-binary text file such as an HTML, TXT, or XML file.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `end` | long | no |  | The number of lines from the beginning of the file to the end of the sensitive data. |
| `start` | long | no |  | The number of lines from the beginning of the file to the beginning of the sensitive data. |
| `startColumn` | long | no |  | The number of characters, with spaces and starting from 1, from the beginning of the first line that contains the sensitive data (start) to the beginning of the sensitive data. |

### Record

- Kind: structure
- Specifies the location of an occurrence of sensitive data in an Apache Avro object container, Apache Parquet file, JSON file, or JSON Lines file.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jsonPath` | string | no |  | The path, as a JSONPath expression, to the sensitive data. For an Avro object container or Parquet file, this is the path to the field in the record (recordIndex) that contains the data. For a JSON or JSON Lines file, this is the path to the field or array that contains the data. If the data is a value in an array, the path also indicates which value contains the data.<br>If Amazon Macie detects sensitive data in the name of any element in the path, Macie omits this field. If the name of an element exceeds 240 characters, Macie truncates the name by removing characters from the beginning of the name. If the resulting full path exceeds 250 characters, Macie also truncates the path, starting with the first element in the path, until the path contains 250 or fewer characters. |
| `recordIndex` | long | no |  | For an Avro object container or Parquet file, the record index, starting from 0, for the record that contains the sensitive data. For a JSON Lines file, the line index, starting from 0, for the line that contains the sensitive data. This value is always 0 for JSON files. |

### RelationshipStatus

- Kind: enum
- The current status of the relationship between an account and an associated Amazon Macie administrator account. Possible values are:

| Value | Description |
|---|---|
| `Enabled` |  |
| `Paused` |  |
| `Invited` |  |
| `Created` |  |
| `Removed` |  |
| `Resigned` |  |
| `EmailVerificationInProgress` |  |
| `EmailVerificationFailed` |  |
| `RegionDisabled` |  |
| `AccountSuspended` |  |

### ReplicationDetails

- Kind: structure
- Provides information about settings that define whether one or more objects in an S3 bucket are replicated to S3 buckets for other Amazon Web Services accounts and, if so, which accounts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `replicated` | boolean | no |  | Specifies whether the bucket is configured to replicate one or more objects to any destination. |
| `replicatedExternally` | boolean | no |  | Specifies whether the bucket is configured to replicate one or more objects to a bucket for an Amazon Web Services account that isn't part of your Amazon Macie organization. An Amazon Macie organization is a set of Macie accounts that are centrally managed as a group of related accounts through Organizations or by Macie invitation. |
| `replicationAccounts` | list<string> | no |  | An array of Amazon Web Services account IDs, one for each Amazon Web Services account that owns a bucket that the bucket is configured to replicate one or more objects to. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- Provides information about an error that occurred because a specified resource wasn't found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The explanation of the error that occurred. |

### ResourceProfileArtifact

- Kind: structure
- Provides information about an S3 object that Amazon Macie selected for analysis while performing automated sensitive data discovery for an account, and the status and results of the analysis. This information is available only if automated sensitive data discovery has been enabled for the account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes |  | The Amazon Resource Name (ARN) of the object. |
| `classificationResultStatus` | string | yes |  | The status of the analysis. Possible values are:<br>- COMPLETE - Amazon Macie successfully completed its analysis of the object.<br>- PARTIAL - Macie analyzed only a subset of data in the object. For example, the object is an archive file that contains files in an unsupported format.<br>- SKIPPED - Macie wasn't able to analyze the object. For example, the object is a malformed file. |
| `sensitive` | boolean | no |  | Specifies whether Amazon Macie found sensitive data in the object. |

### ResourceStatistics

- Kind: structure
- Provides statistical data for sensitive data discovery metrics that apply to an S3 bucket that Amazon Macie monitors and analyzes for an account, if automated sensitive data discovery has been enabled for the account. The data captures the results of automated sensitive data discovery activities that Macie has performed for the bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `totalBytesClassified` | long | no |  | The total amount of data, in bytes, that Amazon Macie has analyzed in the bucket. |
| `totalDetections` | long | no |  | The total number of occurrences of sensitive data that Amazon Macie has found in the bucket's objects. This includes occurrences that are currently suppressed by the sensitivity scoring settings for the bucket (totalDetectionsSuppressed). |
| `totalDetectionsSuppressed` | long | no |  | The total number of occurrences of sensitive data that are currently suppressed by the sensitivity scoring settings for the bucket. These represent occurrences of sensitive data that Amazon Macie found in the bucket's objects, but the occurrences were manually suppressed. By default, suppressed occurrences are excluded from the bucket's sensitivity score. |
| `totalItemsClassified` | long | no |  | The total number of objects that Amazon Macie has analyzed in the bucket. |
| `totalItemsSensitive` | long | no |  | The total number of the bucket's objects that Amazon Macie has found sensitive data in. |
| `totalItemsSkipped` | long | no |  | The total number of objects that Amazon Macie wasn't able to analyze in the bucket due to an object-level issue or error. For example, an object is a malformed file. This value includes objects that Macie wasn't able to analyze for reasons reported by other statistics in the ResourceStatistics object. |
| `totalItemsSkippedInvalidEncryption` | long | no |  | The total number of objects that Amazon Macie wasn't able to analyze in the bucket because the objects are encrypted with a key that Macie can't access. The objects use server-side encryption with customer-provided keys (SSE-C). |
| `totalItemsSkippedInvalidKms` | long | no |  | The total number of objects that Amazon Macie wasn't able to analyze in the bucket because the objects are encrypted with KMS keys that were disabled, are scheduled for deletion, or were deleted. |
| `totalItemsSkippedPermissionDenied` | long | no |  | The total number of objects that Amazon Macie wasn't able to analyze in the bucket due to the permissions settings for the objects or the permissions settings for the keys that were used to encrypt the objects. |

### RetrievalConfiguration

- Kind: structure
- Provides information about the access method and settings that are used to retrieve occurrences of sensitive data reported by findings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `externalId` | string | no |  | The external ID to specify in the trust policy for the IAM role to assume when retrieving sensitive data from affected S3 objects (roleName). This value is null if the value for retrievalMode is CALLER_CREDENTIALS.<br>This ID is a unique alphanumeric string that Amazon Macie generates automatically after you configure it to assume an IAM role. For a Macie administrator to retrieve sensitive data from an affected S3 object for a member account, the trust policy for the role in the member account must include an sts:ExternalId condition that requires this ID. |
| `retrievalMode` | [RetrievalMode](shapes-1.md#retrievalmode) | yes |  | The access method that's used to retrieve sensitive data from affected S3 objects. Valid values are: ASSUME_ROLE, assume an IAM role that is in the affected Amazon Web Services account and delegates access to Amazon Macie (roleName); and, CALLER_CREDENTIALS, use the credentials of the IAM user who requests the sensitive data. |
| `roleName` | string | no | length 1..64; pattern `^[\w+=,.@-]*$` | The name of the IAM role that is in the affected Amazon Web Services account and Amazon Macie is allowed to assume when retrieving sensitive data from affected S3 objects for the account. This value is null if the value for retrievalMode is CALLER_CREDENTIALS. |

### RetrievalMode

- Kind: enum
- The access method to use when retrieving occurrences of sensitive data reported by findings. Valid values are:

| Value | Description |
|---|---|
| `CALLER_CREDENTIALS` |  |
| `ASSUME_ROLE` |  |

### RevealConfiguration

- Kind: structure
- Specifies the status of the Amazon Macie configuration for retrieving occurrences of sensitive data reported by findings, and the Key Management Service (KMS) key to use to encrypt sensitive data that's retrieved. When you enable the configuration for the first time, your request must specify an KMS key. Otherwise, an error occurs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `kmsKeyId` | string | no | length 1..2048 | The Amazon Resource Name (ARN), ID, or alias of the KMS key to use to encrypt sensitive data that's retrieved. The key must be an existing, customer managed, symmetric encryption key that's enabled in the same Amazon Web Services Region as the Amazon Macie account.<br>If this value specifies an alias, it must include the following prefix: alias/. If this value specifies a key that's owned by another Amazon Web Services account, it must specify the ARN of the key or the ARN of the key's alias. |
| `status` | [RevealStatus](shapes-1.md#revealstatus) | yes |  | The status of the configuration for the Amazon Macie account. In a response, possible values are: ENABLED, the configuration is currently enabled for the account; and, DISABLED, the configuration is currently disabled for the account. In a request, valid values are: ENABLED, enable the configuration for the account; and, DISABLED, disable the configuration for the account.<br>Important:<br>If you disable the configuration, you also permanently delete current settings that specify how to access affected S3 objects. If your current access method is ASSUME_ROLE, Macie also deletes the external ID and role name currently specified for the configuration. These settings can't be recovered after they're deleted. |

### RevealRequestStatus

- Kind: enum
- The status of a request to retrieve occurrences of sensitive data reported by a finding. Possible values are:

| Value | Description |
|---|---|
| `SUCCESS` |  |
| `PROCESSING` |  |
| `ERROR` |  |

### RevealStatus

- Kind: enum
- The status of the configuration for retrieving occurrences of sensitive data reported by findings. Valid values are:

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### S3BucketDefinitionForJob

- Kind: structure
- Specifies an Amazon Web Services account that owns S3 buckets for a classification job to analyze, and one or more specific buckets to analyze for that account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | yes |  | The unique identifier for the Amazon Web Services account that owns the buckets. |
| `buckets` | list<string> | yes |  | An array that lists the names of the buckets. |

### S3BucketOwner

- Kind: structure
- Provides information about the Amazon Web Services account that owns an S3 bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `displayName` | string | no |  | The display name of the account that owns the bucket. |
| `id` | string | no |  | The canonical user ID for the account that owns the bucket. |

### S3ClassificationScope

- Kind: structure
- Specifies the S3 buckets that are excluded from automated sensitive data discovery for an Amazon Macie account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `excludes` | [S3ClassificationScopeExclusion](shapes-1.md#s3classificationscopeexclusion) | yes |  | The S3 buckets that are excluded. |

### S3ClassificationScopeExclusion

- Kind: structure
- Specifies the names of the S3 buckets that are excluded from automated sensitive data discovery.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucketNames` | list<string> | yes |  | An array of strings, one for each S3 bucket that is excluded. Each string is the full name of an excluded bucket. |

### S3ClassificationScopeExclusionUpdate

- Kind: structure
- Specifies S3 buckets to add or remove from the exclusion list defined by the classification scope for an Amazon Macie account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucketNames` | list<string> | yes |  | Depending on the value specified for the update operation (ClassificationScopeUpdateOperation), an array of strings that: lists the names of buckets to add or remove from the list, or specifies a new set of bucket names that overwrites all existing names in the list. Each string must be the full name of an existing S3 bucket. Values are case sensitive. |
| `operation` | [ClassificationScopeUpdateOperation](shapes-1.md#classificationscopeupdateoperation) | yes |  | Specifies how to apply the changes to the exclusion list. Valid values are:<br>- ADD - Append the specified bucket names to the current list.<br>- REMOVE - Remove the specified bucket names from the current list.<br>- REPLACE - Overwrite the current list with the specified list of bucket names. If you specify this value, Amazon Macie removes all existing names from the list and adds all the specified names to the list. |

### S3ClassificationScopeUpdate

- Kind: structure
- Specifies changes to the list of S3 buckets that are excluded from automated sensitive data discovery for an Amazon Macie account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `excludes` | [S3ClassificationScopeExclusionUpdate](shapes-1.md#s3classificationscopeexclusionupdate) | yes |  | The names of the S3 buckets to add or remove from the list. |

### S3Destination

- Kind: structure
- Specifies an S3 bucket to store data classification results in, and the encryption settings to use when storing results in that bucket. The bucket must be an existing general purpose bucket. It can be a bucket in your own account or a bucket that another account owns. If another account owns the bucket, you must specify both the unique identifier for the account and the name of the bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucketName` | string | yes |  | The name of the bucket. This must be the name of an existing general purpose bucket. |
| `expectedBucketOwner` | string | no |  | The unique identifier (ID) for the Amazon Web Services account that owns the bucket. This must be the ID for the account that owns the specified bucket. |
| `keyPrefix` | string | no |  | The path prefix to use in the path to the location in the bucket. This prefix specifies where to store classification results in the bucket. |
| `kmsKeyArn` | string | yes |  | The Amazon Resource Name (ARN) of the customer managed KMS key to use for encryption of the results. This must be the ARN of an existing, symmetric encryption KMS key that's enabled in the same Amazon Web Services Region as the bucket. |

### S3WordsList

- Kind: structure
- Provides information about an S3 object that lists specific text to ignore.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucketName` | string | yes | length 3..255; pattern `^[A-Za-z0-9.\-_]{3,255}$` | The full name of the S3 bucket that contains the object. |
| `objectKey` | string | yes | length 1..1024; pattern `^[\s\S]+$` | The full name (key) of the object. |

### ScopeFilterKey

- Kind: enum
- The property to use in a condition that determines whether an S3 object is included or excluded from a classification job. Valid values are:

| Value | Description |
|---|---|
| `OBJECT_EXTENSION` |  |
| `OBJECT_LAST_MODIFIED_DATE` |  |
| `OBJECT_SIZE` |  |
| `OBJECT_KEY` |  |

### SearchResourcesComparator

- Kind: enum
- The operator to use in a condition that filters the results of a query. Valid values are:

| Value | Description |
|---|---|
| `EQ` |  |
| `NE` |  |

### SearchResourcesSimpleCriterion

- Kind: structure
- Specifies a property-based filter condition that determines which Amazon Web Services resources are included or excluded from the query results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `comparator` | [SearchResourcesComparator](shapes-1.md#searchresourcescomparator) | no |  | The operator to use in the condition. Valid values are EQ (equals) and NE (not equals). |
| `key` | [SearchResourcesSimpleCriterionKey](shapes-1.md#searchresourcessimplecriterionkey) | no |  | The property to use in the condition. |
| `values` | list<string> | no |  | An array that lists one or more values to use in the condition. If you specify multiple values, Amazon Macie uses OR logic to join the values. Valid values for each supported property (key) are:<br>- ACCOUNT_ID - A string that represents the unique identifier for the Amazon Web Services account that owns the resource.<br>- AUTOMATED_DISCOVERY_MONITORING_STATUS - A string that represents an enumerated value that Macie defines for the [BucketMetadata.automatedDiscoveryMonitoringStatus](https://docs.aws.amazon.com/macie/latest/APIReference/datasources-s3.html#datasources-s3-prop-bucketmetadata-automateddiscoverymonitoringstatus) property of an S3 bucket.<br>- S3_BUCKET_EFFECTIVE_PERMISSION - A string that represents an enumerated value that Macie defines for the [BucketPublicAccess.effectivePermission](https://docs.aws.amazon.com/macie/latest/APIReference/datasources-s3.html#datasources-s3-prop-bucketpublicaccess-effectivepermission) property of an S3 bucket.<br>- S3_BUCKET_NAME - A string that represents the name of an S3 bucket.<br>- S3_BUCKET_SHARED_ACCESS - A string that represents an enumerated value that Macie defines for the [BucketMetadata.sharedAccess](https://docs.aws.amazon.com/macie/latest/APIReference/datasources-s3.html#datasources-s3-prop-bucketmetadata-sharedaccess) property of an S3 bucket.<br>Values are case sensitive. Also, Macie doesn't support use of partial values or wildcard characters in values. |

### SearchResourcesSimpleCriterionKey

- Kind: enum
- The property to use in a condition that filters the query results. Valid values are:

| Value | Description |
|---|---|
| `ACCOUNT_ID` |  |
| `S3_BUCKET_NAME` |  |
| `S3_BUCKET_EFFECTIVE_PERMISSION` |  |
| `S3_BUCKET_SHARED_ACCESS` |  |
| `AUTOMATED_DISCOVERY_MONITORING_STATUS` |  |

### SearchResourcesSortAttributeName

- Kind: enum
- The property to sort the query results by. Valid values are:

| Value | Description |
|---|---|
| `ACCOUNT_ID` |  |
| `RESOURCE_NAME` |  |
| `S3_CLASSIFIABLE_OBJECT_COUNT` |  |
| `S3_CLASSIFIABLE_SIZE_IN_BYTES` |  |

### SearchResourcesSortCriteria

- Kind: structure
- Specifies criteria for sorting the results of a query for information about Amazon Web Services resources that Amazon Macie monitors and analyzes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attributeName` | [SearchResourcesSortAttributeName](shapes-1.md#searchresourcessortattributename) | no |  | The property to sort the results by. |
| `orderBy` | [OrderBy](shapes-1.md#orderby) | no |  | The sort order to apply to the results, based on the value for the property specified by the attributeName property. Valid values are: ASC, sort the results in ascending order; and, DESC, sort the results in descending order. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/macie2/service/2020-01-01/macie2-2020-01-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Deprecated: members of the data type `Member`: the model description of `masterAccountId` says "(Deprecated) The Amazon Web Services account ID for the administrator account. This property has been replaced by the administratorAccountId property and is retained only for backward compatibility.".

## Related

- [README](README.md)
