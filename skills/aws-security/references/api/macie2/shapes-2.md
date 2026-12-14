---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/macie2/service/2020-01-01/macie2-2020-01-01.json
---

# Amazon Macie 2 data types (macie2) (part 2/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `macie2`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/macie2/service/2020-01-01/macie2-2020-01-01.json#L13314-L13324 (shape `Unit`, lines 13314-13324 of the model file, verbatim):

```json
    "com.amazonaws.macie2#Unit": {
      "type": "enum",
      "members": {
        "TERABYTES": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "TERABYTES"
          }
        }
      }
    },
```

## Options / Props

### AssumedRole

- Kind: structure
- Provides information about an identity that performed an action on an affected resource by using temporary security credentials. The credentials were obtained using the AssumeRole operation of the Security Token Service (STS) API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accessKeyId` | string | no |  | The Amazon Web Services access key ID that identifies the credentials. |
| `accountId` | string | no |  | The unique identifier for the Amazon Web Services account that owns the entity that was used to get the credentials. |
| `arn` | string | no |  | The Amazon Resource Name (ARN) of the entity that was used to get the credentials. |
| `principalId` | string | no |  | The unique identifier for the entity that was used to get the credentials. |
| `sessionContext` | [SessionContext](shapes-2.md#sessioncontext) | no |  | The details of the session that was created for the credentials, including the entity that issued the session. |

### BucketMetadata

- Kind: structure
- Provides statistical data and other information about an S3 bucket that Amazon Macie monitors and analyzes for your account. By default, object count and storage size values include data for object parts that are the result of incomplete multipart uploads. For more information, see [How Macie monitors Amazon S3 data security](https://docs.aws.amazon.com/macie/latest/user/monitoring-s3-how-it-works.html) in the Amazon Macie User Guide.<br>If an error or issue prevents Macie from retrieving and processing metadata from Amazon S3 for the bucket or the bucket's objects, the value for the versioning property is false and the value for most other properties is null or UNKNOWN. Key exceptions are accountId, bucketArn, bucketCreatedAt, bucketName, lastUpdated, and region. To identify the cause, refer to the errorCode and errorMessage values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | no |  | The unique identifier for the Amazon Web Services account that owns the bucket. |
| `allowsUnencryptedObjectUploads` | [AllowsUnencryptedObjectUploads](shapes-1.md#allowsunencryptedobjectuploads) | no |  | Specifies whether the bucket policy for the bucket requires server-side encryption of objects when objects are added to the bucket. Possible values are:<br>- FALSE - The bucket policy requires server-side encryption of new objects. PutObject requests must include a valid server-side encryption header.<br>- TRUE - The bucket doesn't have a bucket policy or it has a bucket policy that doesn't require server-side encryption of new objects. If a bucket policy exists, it doesn't require PutObject requests to include a valid server-side encryption header.<br>- UNKNOWN - Amazon Macie can't determine whether the bucket policy requires server-side encryption of new objects.<br>Valid server-side encryption headers are: x-amz-server-side-encryption with a value of AES256 or aws:kms, and x-amz-server-side-encryption-customer-algorithm with a value of AES256. |
| `automatedDiscoveryMonitoringStatus` | [AutomatedDiscoveryMonitoringStatus](shapes-1.md#automateddiscoverymonitoringstatus) | no |  | Specifies whether automated sensitive data discovery is currently configured to analyze objects in the bucket. Possible values are: MONITORED, the bucket is included in analyses; and, NOT_MONITORED, the bucket is excluded from analyses. If automated sensitive data discovery is disabled for your account, this value is NOT_MONITORED. |
| `bucketArn` | string | no |  | The Amazon Resource Name (ARN) of the bucket. |
| `bucketCreatedAt` | timestamp | no |  | The date and time, in UTC and extended ISO 8601 format, when the bucket was created. This value can also indicate when changes such as edits to the bucket's policy were most recently made to the bucket. |
| `bucketName` | string | no |  | The name of the bucket. |
| `classifiableObjectCount` | long | no |  | The total number of objects that Amazon Macie can analyze in the bucket. These objects use a supported storage class and have a file name extension for a supported file or storage format. |
| `classifiableSizeInBytes` | long | no |  | The total storage size, in bytes, of the objects that Amazon Macie can analyze in the bucket. These objects use a supported storage class and have a file name extension for a supported file or storage format.<br>If versioning is enabled for the bucket, Macie calculates this value based on the size of the latest version of each applicable object in the bucket. This value doesn't reflect the storage size of all versions of each applicable object in the bucket. |
| `errorCode` | [BucketMetadataErrorCode](shapes-1.md#bucketmetadataerrorcode) | no |  | The code for an error or issue that prevented Amazon Macie from retrieving and processing information about the bucket and the bucket's objects. Possible values are:<br>- ACCESS_DENIED - Macie doesn't have permission to retrieve the information. For example, the bucket has a restrictive bucket policy and Amazon S3 denied the request.<br>- BUCKET_COUNT_EXCEEDS_QUOTA - Retrieving and processing the information would exceed the quota for the number of buckets that Macie monitors for an account (10,000).<br>If this value is null, Macie was able to retrieve and process the information. |
| `errorMessage` | string | no |  | A brief description of the error or issue (errorCode) that prevented Amazon Macie from retrieving and processing information about the bucket and the bucket's objects. This value is null if Macie was able to retrieve and process the information. |
| `jobDetails` | [JobDetails](shapes-1.md#jobdetails) | no |  | Specifies whether any one-time or recurring classification jobs are configured to analyze objects in the bucket, and, if so, the details of the job that ran most recently. |
| `lastAutomatedDiscoveryTime` | timestamp | no |  | The date and time, in UTC and extended ISO 8601 format, when Amazon Macie most recently analyzed objects in the bucket while performing automated sensitive data discovery. This value is null if this analysis hasn't occurred. |
| `lastUpdated` | timestamp | no |  | The date and time, in UTC and extended ISO 8601 format, when Amazon Macie most recently retrieved bucket or object metadata from Amazon S3 for the bucket. |
| `objectCount` | long | no |  | The total number of objects in the bucket. |
| `objectCountByEncryptionType` | [ObjectCountByEncryptionType](shapes-1.md#objectcountbyencryptiontype) | no |  | The total number of objects in the bucket, grouped by server-side encryption type. This includes a grouping that reports the total number of objects that aren't encrypted or use client-side encryption. |
| `publicAccess` | [BucketPublicAccess](shapes-1.md#bucketpublicaccess) | no |  | Specifies whether the bucket is publicly accessible due to the combination of permissions settings that apply to the bucket, and provides information about those settings. |
| `region` | string | no |  | The Amazon Web Services Region that hosts the bucket. |
| `replicationDetails` | [ReplicationDetails](shapes-1.md#replicationdetails) | no |  | Specifies whether the bucket is configured to replicate one or more objects to buckets for other Amazon Web Services accounts and, if so, which accounts. |
| `sensitivityScore` | integer | no |  | The sensitivity score for the bucket, ranging from -1 (classification error) to 100 (sensitive).<br>If automated sensitive data discovery has never been enabled for your account or it's been disabled for your organization or standalone account for more than 30 days, possible values are: 1, the bucket is empty; or, 50, the bucket stores objects but it's been excluded from recent analyses. |
| `serverSideEncryption` | [BucketServerSideEncryption](shapes-2.md#bucketserversideencryption) | no |  | The default server-side encryption settings for the bucket. |
| `sharedAccess` | [SharedAccess](shapes-2.md#sharedaccess) | no |  | Specifies whether the bucket is shared with another Amazon Web Services account, an Amazon CloudFront origin access identity (OAI), or a CloudFront origin access control (OAC). Possible values are:<br>- EXTERNAL - The bucket is shared with one or more of the following or any combination of the following: a CloudFront OAI, a CloudFront OAC, or an Amazon Web Services account that isn't part of your Amazon Macie organization.<br>- INTERNAL - The bucket is shared with one or more Amazon Web Services accounts that are part of your Amazon Macie organization. It isn't shared with a CloudFront OAI or OAC.<br>- NOT_SHARED - The bucket isn't shared with another Amazon Web Services account, a CloudFront OAI, or a CloudFront OAC.<br>- UNKNOWN - Amazon Macie wasn't able to evaluate the shared access settings for the bucket.<br>An Amazon Macie organization is a set of Macie accounts that are centrally managed as a group of related accounts through Organizations or by Macie invitation. |
| `sizeInBytes` | long | no |  | The total storage size, in bytes, of the bucket.<br>If versioning is enabled for the bucket, Amazon Macie calculates this value based on the size of the latest version of each object in the bucket. This value doesn't reflect the storage size of all versions of each object in the bucket. |
| `sizeInBytesCompressed` | long | no |  | The total storage size, in bytes, of the objects that are compressed (.gz, .gzip, .zip) files in the bucket.<br>If versioning is enabled for the bucket, Amazon Macie calculates this value based on the size of the latest version of each applicable object in the bucket. This value doesn't reflect the storage size of all versions of each applicable object in the bucket. |
| `tags` | list<[KeyValuePair](shapes-1.md#keyvaluepair)> | no |  | An array that specifies the tags (keys and values) that are associated with the bucket. |
| `unclassifiableObjectCount` | [ObjectLevelStatistics](shapes-1.md#objectlevelstatistics) | no |  | The total number of objects that Amazon Macie can't analyze in the bucket. These objects don't use a supported storage class or don't have a file name extension for a supported file or storage format. |
| `unclassifiableObjectSizeInBytes` | [ObjectLevelStatistics](shapes-1.md#objectlevelstatistics) | no |  | The total storage size, in bytes, of the objects that Amazon Macie can't analyze in the bucket. These objects don't use a supported storage class or don't have a file name extension for a supported file or storage format. |
| `versioning` | boolean | no |  | Specifies whether versioning is enabled for the bucket. |

### BucketServerSideEncryption

- Kind: structure
- Provides information about the default server-side encryption settings for an S3 bucket. For detailed information about these settings, see [Setting default server-side encryption behavior for Amazon S3 buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucket-encryption.html) in the Amazon Simple Storage Service User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `kmsMasterKeyId` | string | no |  | The Amazon Resource Name (ARN) or unique identifier (key ID) for the KMS key that's used by default to encrypt objects that are added to the bucket. This value is null if the bucket is configured to use an Amazon S3 managed key to encrypt new objects. |
| `type` | [Type](shapes-2.md#type) | no |  | The server-side encryption algorithm that's used by default to encrypt objects that are added to the bucket. Possible values are:<br>- AES256 - New objects use SSE-S3 encryption. They're encrypted with an Amazon S3 managed key.<br>- aws:kms - New objects use SSE-KMS encryption. They're encrypted with an KMS key (kmsMasterKeyId), either an Amazon Web Services managed key or a customer managed key.<br>- aws:kms:dsse - New objects use DSSE-KMS encryption. They're encrypted with an KMS key (kmsMasterKeyId), either an Amazon Web Services managed key or a customer managed key.<br>- NONE - The bucket's default encryption settings don't specify server-side encryption behavior for new objects. |

### BucketStatisticsBySensitivity

- Kind: structure
- Provides aggregated statistical data for sensitive data discovery metrics that apply to S3 buckets, grouped by bucket sensitivity score (sensitivityScore). If automated sensitive data discovery is currently disabled for your account, the value for most of these metrics is 0.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `classificationError` | [SensitivityAggregations](shapes-2.md#sensitivityaggregations) | no |  | The aggregated statistical data for all buckets that have a sensitivity score of -1. |
| `notClassified` | [SensitivityAggregations](shapes-2.md#sensitivityaggregations) | no |  | The aggregated statistical data for all buckets that have a sensitivity score of 50. |
| `notSensitive` | [SensitivityAggregations](shapes-2.md#sensitivityaggregations) | no |  | The aggregated statistical data for all buckets that have a sensitivity score of 1-49. |
| `sensitive` | [SensitivityAggregations](shapes-2.md#sensitivityaggregations) | no |  | The aggregated statistical data for all buckets that have a sensitivity score of 51-100. |

### ClassificationDetails

- Kind: structure
- Provides information about a sensitive data finding and the details of the finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `detailedResultsLocation` | string | no |  | The path to the folder or file in Amazon S3 that contains the corresponding sensitive data discovery result for the finding. If a finding applies to a large archive or compressed file, this value is the path to a folder. Otherwise, this value is the path to a file. |
| `jobArn` | string | no |  | The Amazon Resource Name (ARN) of the classification job that produced the finding. This value is null if the origin of the finding (originType) is AUTOMATED_SENSITIVE_DATA_DISCOVERY. |
| `jobId` | string | no |  | The unique identifier for the classification job that produced the finding. This value is null if the origin of the finding (originType) is AUTOMATED_SENSITIVE_DATA_DISCOVERY. |
| `originType` | [OriginType](shapes-1.md#origintype) | no |  | Specifies how Amazon Macie found the sensitive data that produced the finding. Possible values are: SENSITIVE_DATA_DISCOVERY_JOB, for a classification job; and, AUTOMATED_SENSITIVE_DATA_DISCOVERY, for automated sensitive data discovery. |
| `result` | [ClassificationResult](shapes-2.md#classificationresult) | no |  | The status and other details of the finding. |

### ClassificationResult

- Kind: structure
- Provides the details of a sensitive data finding, including the types, number of occurrences, and locations of the sensitive data that was detected.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `additionalOccurrences` | boolean | no |  | Specifies whether Amazon Macie detected additional occurrences of sensitive data in the S3 object. A finding includes location data for a maximum of 15 occurrences of sensitive data.<br>This value can help you determine whether to investigate additional occurrences of sensitive data in an object. You can do this by referring to the corresponding sensitive data discovery result for the finding (classificationDetails.detailedResultsLocation). |
| `customDataIdentifiers` | [CustomDataIdentifiers](shapes-1.md#customdataidentifiers) | no |  | The custom data identifiers that detected the sensitive data and the number of occurrences of the data that they detected. |
| `mimeType` | string | no |  | The type of content, as a MIME type, that the finding applies to. For example, application/gzip, for a GNU Gzip compressed archive file, or application/pdf, for an Adobe Portable Document Format file. |
| `sensitiveData` | list<[SensitiveDataItem](shapes-2.md#sensitivedataitem)> | no |  | The category, types, and number of occurrences of the sensitive data that produced the finding. |
| `sizeClassified` | long | no |  | The total size, in bytes, of the data that the finding applies to. |
| `status` | [ClassificationResultStatus](shapes-1.md#classificationresultstatus) | no |  | The status of the finding. |

### CriteriaBlockForJob

- Kind: structure
- Specifies one or more property- and tag-based conditions that define criteria for including or excluding S3 buckets from a classification job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `and` | list<[CriteriaForJob](shapes-2.md#criteriaforjob)> | no |  | An array of conditions, one for each condition that determines which buckets to include or exclude from the job. If you specify more than one condition, Amazon Macie uses AND logic to join the conditions. |

### CriteriaForJob

- Kind: structure
- Specifies a property- or tag-based condition that defines criteria for including or excluding S3 buckets from a classification job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `simpleCriterion` | [SimpleCriterionForJob](shapes-2.md#simplecriterionforjob) | no |  | A property-based condition that defines a property, operator, and one or more values for including or excluding buckets from the job. |
| `tagCriterion` | [TagCriterionForJob](shapes-2.md#tagcriterionforjob) | no |  | A tag-based condition that defines an operator and tag keys, tag values, or tag key and value pairs for including or excluding buckets from the job. |

### FederatedUser

- Kind: structure
- Provides information about an identity that performed an action on an affected resource by using temporary security credentials. The credentials were obtained using the GetFederationToken operation of the Security Token Service (STS) API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accessKeyId` | string | no |  | The Amazon Web Services access key ID that identifies the credentials. |
| `accountId` | string | no |  | The unique identifier for the Amazon Web Services account that owns the entity that was used to get the credentials. |
| `arn` | string | no |  | The Amazon Resource Name (ARN) of the entity that was used to get the credentials. |
| `principalId` | string | no |  | The unique identifier for the entity that was used to get the credentials. |
| `sessionContext` | [SessionContext](shapes-2.md#sessioncontext) | no |  | The details of the session that was created for the credentials, including the entity that issued the session. |

### Finding

- Kind: structure
- Provides the details of a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | no |  | The unique identifier for the Amazon Web Services account that the finding applies to. This is typically the account that owns the affected resource. |
| `archived` | boolean | no |  | Specifies whether the finding is archived (suppressed). |
| `category` | [FindingCategory](shapes-1.md#findingcategory) | no |  | The category of the finding. Possible values are: CLASSIFICATION, for a sensitive data finding; and, POLICY, for a policy finding. |
| `classificationDetails` | [ClassificationDetails](shapes-2.md#classificationdetails) | no |  | The details of a sensitive data finding. This value is null for a policy finding. |
| `count` | long | no |  | The total number of occurrences of the finding. For sensitive data findings, this value is always 1. All sensitive data findings are considered unique. |
| `createdAt` | timestamp | no |  | The date and time, in UTC and extended ISO 8601 format, when Amazon Macie created the finding. |
| `description` | string | no |  | The description of the finding. |
| `id` | string | no |  | The unique identifier for the finding. This is a random string that Amazon Macie generates and assigns to a finding when it creates the finding. |
| `partition` | string | no |  | The Amazon Web Services partition that Amazon Macie created the finding in. |
| `policyDetails` | [PolicyDetails](shapes-2.md#policydetails) | no |  | The details of a policy finding. This value is null for a sensitive data finding. |
| `region` | string | no |  | The Amazon Web Services Region that Amazon Macie created the finding in. |
| `resourcesAffected` | [ResourcesAffected](shapes-2.md#resourcesaffected) | no |  | The resources that the finding applies to. |
| `sample` | boolean | no |  | Specifies whether the finding is a sample finding. A sample finding is a finding that uses example data to demonstrate what a finding might contain. |
| `schemaVersion` | string | no |  | The version of the schema that was used to define the data structures in the finding. |
| `severity` | [Severity](shapes-2.md#severity) | no |  | The severity level and score for the finding. |
| `title` | string | no |  | The brief description of the finding. |
| `type` | [FindingType](shapes-1.md#findingtype) | no |  | The type of the finding. |
| `updatedAt` | timestamp | no |  | The date and time, in UTC and extended ISO 8601 format, when Amazon Macie last updated the finding. For sensitive data findings, this value is the same as the value for the createdAt property. All sensitive data findings are considered new. |

### FindingActor

- Kind: structure
- Provides information about an entity that performed an action that produced a policy finding for a resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainDetails` | [DomainDetails](shapes-1.md#domaindetails) | no |  | The domain name of the device that the entity used to perform the action on the affected resource. |
| `ipAddressDetails` | [IpAddressDetails](shapes-1.md#ipaddressdetails) | no |  | The IP address and related details about the device that the entity used to perform the action on the affected resource. The details can include information such as the owner and geographic location of the IP address. |
| `userIdentity` | [UserIdentity](shapes-2.md#useridentity) | no |  | The type and other characteristics of the entity that performed the action on the affected resource. This value is null if the action was performed by an anonymous (unauthenticated) entity. |

### JobScheduleFrequency

- Kind: structure
- Specifies the recurrence pattern for running a classification job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dailySchedule` | [DailySchedule](shapes-1.md#dailyschedule) | no |  | Specifies a daily recurrence pattern for running the job. |
| `monthlySchedule` | [MonthlySchedule](shapes-1.md#monthlyschedule) | no |  | Specifies a monthly recurrence pattern for running the job. |
| `weeklySchedule` | [WeeklySchedule](shapes-2.md#weeklyschedule) | no |  | Specifies a weekly recurrence pattern for running the job. |

### JobScopeTerm

- Kind: structure
- Specifies a property- or tag-based condition that defines criteria for including or excluding S3 objects from a classification job. A JobScopeTerm object can contain only one simpleScopeTerm object or one tagScopeTerm object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `simpleScopeTerm` | [SimpleScopeTerm](shapes-2.md#simplescopeterm) | no |  | A property-based condition that defines a property, operator, and one or more values for including or excluding objects from the job. |
| `tagScopeTerm` | [TagScopeTerm](shapes-2.md#tagscopeterm) | no |  | A tag-based condition that defines the operator and tag keys or tag key and value pairs for including or excluding objects from the job. |

### JobScopingBlock

- Kind: structure
- Specifies one or more property- and tag-based conditions that define criteria for including or excluding S3 objects from a classification job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `and` | list<[JobScopeTerm](shapes-2.md#jobscopeterm)> | no |  | An array of conditions, one for each property- or tag-based condition that determines which objects to include or exclude from the job. If you specify more than one condition, Amazon Macie uses AND logic to join the conditions. |

### JobSummary

- Kind: structure
- Provides information about a classification job, including the current status of the job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucketCriteria` | [S3BucketCriteriaForJob](shapes-2.md#s3bucketcriteriaforjob) | no |  | The property- and tag-based conditions that determine which S3 buckets are included or excluded from the job's analysis. Each time the job runs, the job uses these criteria to determine which buckets to analyze. A job's definition can contain a bucketCriteria object or a bucketDefinitions array, not both. |
| `bucketDefinitions` | list<[S3BucketDefinitionForJob](shapes-1.md#s3bucketdefinitionforjob)> | no |  | An array of objects, one for each Amazon Web Services account that owns specific S3 buckets for the job to analyze. Each object specifies the account ID for an account and one or more buckets to analyze for that account. A job's definition can contain a bucketDefinitions array or a bucketCriteria object, not both. |
| `createdAt` | timestamp | no |  | The date and time, in UTC and extended ISO 8601 format, when the job was created. |
| `jobId` | string | no |  | The unique identifier for the job. |
| `jobStatus` | [JobStatus](shapes-1.md#jobstatus) | no |  | The current status of the job. Possible values are:<br>- CANCELLED - You cancelled the job or, if it's a one-time job, you paused the job and didn't resume it within 30 days.<br>- COMPLETE - For a one-time job, Amazon Macie finished processing the data specified for the job. This value doesn't apply to recurring jobs.<br>- IDLE - For a recurring job, the previous scheduled run is complete and the next scheduled run is pending. This value doesn't apply to one-time jobs.<br>- PAUSED - Macie started running the job but additional processing would exceed the monthly sensitive data discovery quota for your account or one or more member accounts that the job analyzes data for.<br>- RUNNING - For a one-time job, the job is in progress. For a recurring job, a scheduled run is in progress.<br>- USER_PAUSED - You paused the job. If you paused the job while it had a status of RUNNING and you don't resume it within 30 days of pausing it, the job or job run will expire and be cancelled, depending on the job's type. To check the expiration date, refer to the UserPausedDetails.jobExpiresAt property. |
| `jobType` | [JobType](shapes-1.md#jobtype) | no |  | The schedule for running the job. Possible values are:<br>- ONE_TIME - The job runs only once.<br>- SCHEDULED - The job runs on a daily, weekly, or monthly basis. |
| `lastRunErrorStatus` | [LastRunErrorStatus](shapes-1.md#lastrunerrorstatus) | no |  | Specifies whether any account- or bucket-level access errors occurred when the job ran. For a recurring job, this value indicates the error status of the job's most recent run. |
| `name` | string | no |  | The custom name of the job. |
| `userPausedDetails` | [UserPausedDetails](shapes-2.md#userpauseddetails) | no |  | If the current status of the job is USER_PAUSED, specifies when the job was paused and when the job or job run will expire and be cancelled if it isn't resumed. This value is present only if the value for jobStatus is USER_PAUSED. |

### ManagedDataIdentifierSummary

- Kind: structure
- Provides information about a managed data identifier. For additional information, see [Using managed data identifiers](https://docs.aws.amazon.com/macie/latest/user/managed-data-identifiers.html) in the Amazon Macie User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `category` | [SensitiveDataItemCategory](shapes-2.md#sensitivedataitemcategory) | no |  | The category of sensitive data that the managed data identifier detects: CREDENTIALS, for credentials data such as private keys or Amazon Web Services secret access keys; FINANCIAL_INFORMATION, for financial data such as credit card numbers; or, PERSONAL_INFORMATION, for personal health information, such as health insurance identification numbers, or personally identifiable information, such as passport numbers. |
| `id` | string | no |  | The unique identifier for the managed data identifier. This is a string that describes the type of sensitive data that the managed data identifier detects. For example: OPENSSH_PRIVATE_KEY for OpenSSH private keys, CREDIT_CARD_NUMBER for credit card numbers, or USA_PASSPORT_NUMBER for US passport numbers. |

### PolicyDetails

- Kind: structure
- Provides the details of a policy finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `action` | [FindingAction](shapes-1.md#findingaction) | no |  | The action that produced the finding. |
| `actor` | [FindingActor](shapes-2.md#findingactor) | no |  | The entity that performed the action that produced the finding. |

### ResourcesAffected

- Kind: structure
- Provides information about the resources that a finding applies to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3Bucket` | [S3Bucket](shapes-2.md#s3bucket) | no |  | The details of the S3 bucket that the finding applies to. |
| `s3Object` | [S3Object](shapes-2.md#s3object) | no |  | The details of the S3 object that the finding applies to. |

### S3Bucket

- Kind: structure
- Provides information about the S3 bucket that a finding applies to. If a quota prevented Amazon Macie from retrieving and processing all the bucket's information prior to generating the finding, the following values are UNKNOWN or null: allowsUnencryptedObjectUploads, defaultServerSideEncryption, publicAccess, and tags.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `allowsUnencryptedObjectUploads` | [AllowsUnencryptedObjectUploads](shapes-1.md#allowsunencryptedobjectuploads) | no |  | Specifies whether the bucket policy for the bucket requires server-side encryption of objects when objects are added to the bucket. Possible values are:<br>- FALSE - The bucket policy requires server-side encryption of new objects. PutObject requests must include a valid server-side encryption header.<br>- TRUE - The bucket doesn't have a bucket policy or it has a bucket policy that doesn't require server-side encryption of new objects. If a bucket policy exists, it doesn't require PutObject requests to include a valid server-side encryption header.<br>- UNKNOWN - Amazon Macie can't determine whether the bucket policy requires server-side encryption of new objects.<br>Valid server-side encryption headers are: x-amz-server-side-encryption with a value of AES256 or aws:kms, and x-amz-server-side-encryption-customer-algorithm with a value of AES256. |
| `arn` | string | no |  | The Amazon Resource Name (ARN) of the bucket. |
| `createdAt` | timestamp | no |  | The date and time, in UTC and extended ISO 8601 format, when the bucket was created. This value can also indicate when changes such as edits to the bucket's policy were most recently made to the bucket, relative to when the finding was created or last updated. |
| `defaultServerSideEncryption` | [ServerSideEncryption](shapes-2.md#serversideencryption) | no |  | The default server-side encryption settings for the bucket. |
| `name` | string | no |  | The name of the bucket. |
| `owner` | [S3BucketOwner](shapes-1.md#s3bucketowner) | no |  | The display name and canonical user ID for the Amazon Web Services account that owns the bucket. |
| `publicAccess` | [BucketPublicAccess](shapes-1.md#bucketpublicaccess) | no |  | The permissions settings that determine whether the bucket is publicly accessible. |
| `tags` | list<[KeyValuePair](shapes-1.md#keyvaluepair)> | no |  | The tags that are associated with the bucket. |

### S3BucketCriteriaForJob

- Kind: structure
- Specifies property- and tag-based conditions that define criteria for including or excluding S3 buckets from a classification job. Exclude conditions take precedence over include conditions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `excludes` | [CriteriaBlockForJob](shapes-2.md#criteriablockforjob) | no |  | The property- and tag-based conditions that determine which buckets to exclude from the job. |
| `includes` | [CriteriaBlockForJob](shapes-2.md#criteriablockforjob) | no |  | The property- and tag-based conditions that determine which buckets to include in the job. |

### S3JobDefinition

- Kind: structure
- Specifies which S3 buckets contain the objects that a classification job analyzes, and the scope of that analysis. The bucket specification can be static (bucketDefinitions) or dynamic (bucketCriteria). If it's static, the job analyzes objects in the same predefined set of buckets each time the job runs. If it's dynamic, the job analyzes objects in any buckets that match the specified criteria each time the job starts to run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucketCriteria` | [S3BucketCriteriaForJob](shapes-2.md#s3bucketcriteriaforjob) | no |  | The property- and tag-based conditions that determine which S3 buckets to include or exclude from the analysis. Each time the job runs, the job uses these criteria to determine which buckets contain objects to analyze. A job's definition can contain a bucketCriteria object or a bucketDefinitions array, not both. |
| `bucketDefinitions` | list<[S3BucketDefinitionForJob](shapes-1.md#s3bucketdefinitionforjob)> | no |  | An array of objects, one for each Amazon Web Services account that owns specific S3 buckets to analyze. Each object specifies the account ID for an account and one or more buckets to analyze for that account. A job's definition can contain a bucketDefinitions array or a bucketCriteria object, not both. |
| `scoping` | [Scoping](shapes-2.md#scoping) | no |  | The property- and tag-based conditions that determine which S3 objects to include or exclude from the analysis. Each time the job runs, the job uses these criteria to determine which objects to analyze. |

### S3Object

- Kind: structure
- Provides information about the S3 object that a finding applies to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucketArn` | string | no |  | The Amazon Resource Name (ARN) of the bucket that contains the object. |
| `eTag` | string | no |  | The entity tag (ETag) that identifies the affected version of the object. If the object was overwritten or changed after Amazon Macie produced the finding, this value might be different from the current ETag for the object. |
| `extension` | string | no |  | The file name extension of the object. If the object doesn't have a file name extension, this value is "". |
| `key` | string | no |  | The full name (key) of the object, including the object's prefix if applicable. |
| `lastModified` | timestamp | no |  | The date and time, in UTC and extended ISO 8601 format, when the object was last modified. |
| `path` | string | no |  | The full path to the affected object, including the name of the affected bucket and the object's name (key). |
| `publicAccess` | boolean | no |  | Specifies whether the object is publicly accessible due to the combination of permissions settings that apply to the object. |
| `serverSideEncryption` | [ServerSideEncryption](shapes-2.md#serversideencryption) | no |  | The type of server-side encryption that was used to encrypt the object. |
| `size` | long | no |  | The total storage size, in bytes, of the object. |
| `storageClass` | [StorageClass](shapes-2.md#storageclass) | no |  | The storage class of the object. |
| `tags` | list<[KeyValuePair](shapes-1.md#keyvaluepair)> | no |  | The tags that are associated with the object. |
| `versionId` | string | no |  | The identifier for the affected version of the object. |

### Scoping

- Kind: structure
- Specifies one or more property- and tag-based conditions that define criteria for including or excluding S3 objects from a classification job. Exclude conditions take precedence over include conditions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `excludes` | [JobScopingBlock](shapes-2.md#jobscopingblock) | no |  | The property- and tag-based conditions that determine which objects to exclude from the analysis. |
| `includes` | [JobScopingBlock](shapes-2.md#jobscopingblock) | no |  | The property- and tag-based conditions that determine which objects to include in the analysis. |

### SearchResourcesBucketCriteria

- Kind: structure
- Specifies property- and tag-based conditions that define filter criteria for including or excluding S3 buckets from the query results. Exclude conditions take precedence over include conditions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `excludes` | [SearchResourcesCriteriaBlock](shapes-2.md#searchresourcescriteriablock) | no |  | The property- and tag-based conditions that determine which buckets to exclude from the results. |
| `includes` | [SearchResourcesCriteriaBlock](shapes-2.md#searchresourcescriteriablock) | no |  | The property- and tag-based conditions that determine which buckets to include in the results. |

### SearchResourcesCriteria

- Kind: structure
- Specifies a property- or tag-based filter condition for including or excluding Amazon Web Services resources from the query results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `simpleCriterion` | [SearchResourcesSimpleCriterion](shapes-1.md#searchresourcessimplecriterion) | no |  | A property-based condition that defines a property, operator, and one or more values for including or excluding resources from the results. |
| `tagCriterion` | [SearchResourcesTagCriterion](shapes-2.md#searchresourcestagcriterion) | no |  | A tag-based condition that defines an operator and tag keys, tag values, or tag key and value pairs for including or excluding resources from the results. |

### SearchResourcesCriteriaBlock

- Kind: structure
- Specifies property- and tag-based conditions that define filter criteria for including or excluding Amazon Web Services resources from the query results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `and` | list<[SearchResourcesCriteria](shapes-2.md#searchresourcescriteria)> | no |  | An array of objects, one for each property- or tag-based condition that includes or excludes resources from the query results. If you specify more than one condition, Amazon Macie uses AND logic to join the conditions. |

### SearchResourcesTagCriterion

- Kind: structure
- Specifies a tag-based filter condition that determines which Amazon Web Services resources are included or excluded from the query results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `comparator` | [SearchResourcesComparator](shapes-1.md#searchresourcescomparator) | no |  | The operator to use in the condition. Valid values are EQ (equals) and NE (not equals). |
| `tagValues` | list<[SearchResourcesTagCriterionPair](shapes-2.md#searchresourcestagcriterionpair)> | no |  | The tag keys, tag values, or tag key and value pairs to use in the condition. |

### SearchResourcesTagCriterionPair

- Kind: structure
- Specifies a tag key, a tag value, or a tag key and value (as a pair) to use in a tag-based filter condition for a query. Tag keys and values are case sensitive. Also, Amazon Macie doesn't support use of partial values or wildcard characters in tag-based filter conditions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | no |  | The value for the tag key to use in the condition. |
| `value` | string | no |  | The tag value to use in the condition. |

### SecurityHubConfiguration

- Kind: structure
- Specifies configuration settings that determine which findings are published to Security Hub automatically. For information about how Macie publishes findings to Security Hub, see [Evaluating findings with Security Hub](https://docs.aws.amazon.com/macie/latest/user/securityhub-integration.html) in the Amazon Macie User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `publishClassificationFindings` | boolean | yes |  | Specifies whether to publish sensitive data findings to Security Hub. If you set this value to true, Amazon Macie automatically publishes all sensitive data findings that weren't suppressed by a findings filter. The default value is false. |
| `publishPolicyFindings` | boolean | yes |  | Specifies whether to publish policy findings to Security Hub. If you set this value to true, Amazon Macie automatically publishes all new and updated policy findings that weren't suppressed by a findings filter. The default value is true. |

### SensitiveDataItem

- Kind: structure
- Provides information about the category, types, and occurrences of sensitive data that produced a sensitive data finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `category` | [SensitiveDataItemCategory](shapes-2.md#sensitivedataitemcategory) | no |  | The category of sensitive data that was detected. For example: CREDENTIALS, for credentials data such as private keys or Amazon Web Services secret access keys; FINANCIAL_INFORMATION, for financial data such as credit card numbers; or, PERSONAL_INFORMATION, for personal health information, such as health insurance identification numbers, or personally identifiable information, such as passport numbers. |
| `detections` | list<[DefaultDetection](shapes-1.md#defaultdetection)> | no |  | An array of objects, one for each type of sensitive data that was detected. Each object reports the number of occurrences of a specific type of sensitive data that was detected, and the location of up to 15 of those occurrences. |
| `totalCount` | long | no |  | The total number of occurrences of the sensitive data that was detected. |

### SensitiveDataItemCategory

- Kind: enum
- For a finding, the category of sensitive data that was detected and produced the finding. For a managed data identifier, the category of sensitive data that the managed data identifier detects. Possible values are:

| Value | Description |
|---|---|
| `FINANCIAL_INFORMATION` |  |
| `PERSONAL_INFORMATION` |  |
| `CREDENTIALS` |  |
| `CUSTOM_IDENTIFIER` |  |

### SensitivityAggregations

- Kind: structure
- Provides aggregated statistical data for sensitive data discovery metrics that apply to S3 buckets. Each field contains aggregated data for all the buckets that have a sensitivity score (sensitivityScore) of a specified value or within a specified range (BucketStatisticsBySensitivity). If automated sensitive data discovery is currently disabled for your account, the value for most fields is 0.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `classifiableSizeInBytes` | long | no |  | The total storage size, in bytes, of all the objects that Amazon Macie can analyze in the buckets. These objects use a supported storage class and have a file name extension for a supported file or storage format.<br>If versioning is enabled for any of the buckets, this value is based on the size of the latest version of each applicable object in the buckets. This value doesn't reflect the storage size of all versions of all applicable objects in the buckets. |
| `publiclyAccessibleCount` | long | no |  | The total number of buckets that are publicly accessible due to a combination of permissions settings for each bucket. |
| `totalCount` | long | no |  | The total number of buckets. |
| `totalSizeInBytes` | long | no |  | The total storage size, in bytes, of the buckets.<br>If versioning is enabled for any of the buckets, this value is based on the size of the latest version of each object in the buckets. This value doesn't reflect the storage size of all versions of the objects in the buckets. |

### SensitivityInspectionTemplateExcludes

- Kind: structure
- Specifies managed data identifiers to exclude (not use) when performing automated sensitive data discovery. For information about the managed data identifiers that Amazon Macie currently provides, see [Using managed data identifiers](https://docs.aws.amazon.com/macie/latest/user/managed-data-identifiers.html) in the Amazon Macie User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `managedDataIdentifierIds` | list<string> | no |  | An array of unique identifiers, one for each managed data identifier to exclude. To retrieve a list of valid values, use the ListManagedDataIdentifiers operation. |

### SensitivityInspectionTemplateIncludes

- Kind: structure
- Specifies the allow lists, custom data identifiers, and managed data identifiers to include (use) when performing automated sensitive data discovery. The configuration must specify at least one custom data identifier or managed data identifier. For information about the managed data identifiers that Amazon Macie currently provides, see [Using managed data identifiers](https://docs.aws.amazon.com/macie/latest/user/managed-data-identifiers.html) in the Amazon Macie User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `allowListIds` | list<string> | no |  | An array of unique identifiers, one for each allow list to include. |
| `customDataIdentifierIds` | list<string> | no |  | An array of unique identifiers, one for each custom data identifier to include. |
| `managedDataIdentifierIds` | list<string> | no |  | An array of unique identifiers, one for each managed data identifier to include.<br>Amazon Macie uses these managed data identifiers in addition to managed data identifiers that are subsequently released and recommended for automated sensitive data discovery. To retrieve a list of valid values for the managed data identifiers that are currently available, use the ListManagedDataIdentifiers operation.<br>\<para/> |

### SensitivityInspectionTemplatesEntry

- Kind: structure
- Provides information about the sensitivity inspection template for an Amazon Macie account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no |  | The unique identifier for the sensitivity inspection template. |
| `name` | string | no |  | The name of the sensitivity inspection template: automated-sensitive-data-discovery. |

### ServerSideEncryption

- Kind: structure
- Provides information about the default server-side encryption settings for an S3 bucket or the encryption settings for an S3 object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `encryptionType` | [EncryptionType](shapes-1.md#encryptiontype) | no |  | The server-side encryption algorithm that's used when storing data in the bucket or object. If default encryption settings aren't configured for the bucket or the object isn't encrypted using server-side encryption, this value is NONE. |
| `kmsMasterKeyId` | string | no |  | The Amazon Resource Name (ARN) or unique identifier (key ID) for the KMS key that's used to encrypt data in the bucket or the object. This value is null if an KMS key isn't used to encrypt the data. |

### ServiceLimit

- Kind: structure
- Specifies a current quota for an Amazon Macie account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `isServiceLimited` | boolean | no |  | Specifies whether the account has met the quota that corresponds to the metric specified by the UsageByAccount.type field in the response. |
| `unit` | [Unit](shapes-2.md#unit) | no |  | The unit of measurement for the value specified by the value field. |
| `value` | long | no |  | The value for the metric specified by the UsageByAccount.type field in the response. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- Provides information about an error that occurred due to one or more service quotas for an account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The explanation of the error that occurred. |

### SessionContext

- Kind: structure
- Provides information about a session that was created for an entity that performed an action by using temporary security credentials.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attributes` | [SessionContextAttributes](shapes-2.md#sessioncontextattributes) | no |  | The date and time when the credentials were issued, and whether the credentials were authenticated with a multi-factor authentication (MFA) device. |
| `sessionIssuer` | [SessionIssuer](shapes-2.md#sessionissuer) | no |  | The source and type of credentials that were issued to the entity. |

### SessionContextAttributes

- Kind: structure
- Provides information about the context in which temporary security credentials were issued to an entity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `creationDate` | timestamp | no |  | The date and time, in UTC and ISO 8601 format, when the credentials were issued. |
| `mfaAuthenticated` | boolean | no |  | Specifies whether the credentials were authenticated with a multi-factor authentication (MFA) device. |

### SessionIssuer

- Kind: structure
- Provides information about the source and type of temporary security credentials that were issued to an entity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | no |  | The unique identifier for the Amazon Web Services account that owns the entity that was used to get the credentials. |
| `arn` | string | no |  | The Amazon Resource Name (ARN) of the source account, Identity and Access Management (IAM) user, or role that was used to get the credentials. |
| `principalId` | string | no |  | The unique identifier for the entity that was used to get the credentials. |
| `type` | string | no |  | The source of the temporary security credentials, such as Root, IAMUser, or Role. |
| `userName` | string | no |  | The name or alias of the user or role that issued the session. This value is null if the credentials were obtained from a root account that doesn't have an alias. |

### Severity

- Kind: structure
- Provides the numerical and qualitative representations of a finding's severity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `description` | [SeverityDescription](shapes-2.md#severitydescription) | no |  | The qualitative representation of the finding's severity, ranging from Low (least severe) to High (most severe). |
| `score` | long | no |  | The numerical representation of the finding's severity, ranging from 1 (least severe) to 3 (most severe). |

### SeverityDescription

- Kind: enum
- The qualitative representation of the finding's severity. Possible values are:

| Value | Description |
|---|---|
| `Low` |  |
| `Medium` |  |
| `High` |  |

### SeverityLevel

- Kind: structure
- Specifies a severity level for findings that a custom data identifier produces. A severity level determines which severity is assigned to the findings, based on the number of occurrences of text that match the custom data identifier's detection criteria.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `occurrencesThreshold` | long | yes |  | The minimum number of occurrences of text that must match the custom data identifier's detection criteria in order to produce a finding with the specified severity (severity). |
| `severity` | [DataIdentifierSeverity](shapes-1.md#dataidentifierseverity) | yes |  | The severity to assign to a finding: if the number of occurrences is greater than or equal to the specified threshold (occurrencesThreshold); and, if applicable, the number of occurrences is less than the threshold for the next consecutive severity level for the custom data identifier, moving from LOW to HIGH. |

### SharedAccess

- Kind: enum

| Value | Description |
|---|---|
| `EXTERNAL` |  |
| `INTERNAL` |  |
| `NOT_SHARED` |  |
| `UNKNOWN` |  |

### SimpleCriterionForJob

- Kind: structure
- Specifies a property-based condition that determines whether an S3 bucket is included or excluded from a classification job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `comparator` | [JobComparator](shapes-1.md#jobcomparator) | no |  | The operator to use in the condition. Valid values are EQ (equals) and NE (not equals). |
| `key` | [SimpleCriterionKeyForJob](shapes-2.md#simplecriterionkeyforjob) | no |  | The property to use in the condition. |
| `values` | list<string> | no |  | An array that lists one or more values to use in the condition. If you specify multiple values, Amazon Macie uses OR logic to join the values. Valid values for each supported property (key) are:<br>- ACCOUNT_ID - A string that represents the unique identifier for the Amazon Web Services account that owns the bucket.<br>- S3_BUCKET_EFFECTIVE_PERMISSION - A string that represents an enumerated value that Macie defines for the [BucketPublicAccess.effectivePermission](https://docs.aws.amazon.com/macie/latest/APIReference/datasources-s3.html#datasources-s3-prop-bucketpublicaccess-effectivepermission) property of a bucket.<br>- S3_BUCKET_NAME - A string that represents the name of a bucket.<br>- S3_BUCKET_SHARED_ACCESS - A string that represents an enumerated value that Macie defines for the [BucketMetadata.sharedAccess](https://docs.aws.amazon.com/macie/latest/APIReference/datasources-s3.html#datasources-s3-prop-bucketmetadata-sharedaccess) property of a bucket.<br>Values are case sensitive. Also, Macie doesn't support use of partial values or wildcard characters in these values. |

### SimpleCriterionKeyForJob

- Kind: enum
- The property to use in a condition that determines whether an S3 bucket is included or excluded from a classification job. Valid values are:

| Value | Description |
|---|---|
| `ACCOUNT_ID` |  |
| `S3_BUCKET_NAME` |  |
| `S3_BUCKET_EFFECTIVE_PERMISSION` |  |
| `S3_BUCKET_SHARED_ACCESS` |  |

### SimpleScopeTerm

- Kind: structure
- Specifies a property-based condition that determines whether an S3 object is included or excluded from a classification job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `comparator` | [JobComparator](shapes-1.md#jobcomparator) | no |  | The operator to use in the condition. Valid values for each supported property (key) are:<br>- OBJECT_EXTENSION - EQ (equals) or NE (not equals)<br>- OBJECT_KEY - STARTS_WITH<br>- OBJECT_LAST_MODIFIED_DATE - EQ (equals), GT (greater than), GTE (greater than or equals), LT (less than), LTE (less than or equals), or NE (not equals)<br>- OBJECT_SIZE - EQ (equals), GT (greater than), GTE (greater than or equals), LT (less than), LTE (less than or equals), or NE (not equals) |
| `key` | [ScopeFilterKey](shapes-1.md#scopefilterkey) | no |  | The object property to use in the condition. |
| `values` | list<string> | no |  | An array that lists the values to use in the condition. If the value for the key property is OBJECT_EXTENSION or OBJECT_KEY, this array can specify multiple values and Amazon Macie uses OR logic to join the values. Otherwise, this array can specify only one value.<br>Valid values for each supported property (key) are:<br>- OBJECT_EXTENSION - A string that represents the file name extension of an object. For example: docx or pdf<br>- OBJECT_KEY - A string that represents the key prefix (folder name or path) of an object. For example: logs or awslogs/eventlogs. This value applies a condition to objects whose keys (names) begin with the specified value.<br>- OBJECT_LAST_MODIFIED_DATE - The date and time (in UTC and extended ISO 8601 format) when an object was created or last changed, whichever is latest. For example: 2023-09-24T14:31:13Z<br>- OBJECT_SIZE - An integer that represents the storage size (in bytes) of an object.<br>Macie doesn't support use of wildcard characters in these values. Also, string values are case sensitive. |

### SortCriteria

- Kind: structure
- Specifies criteria for sorting the results of a request for findings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attributeName` | string | no |  | The name of the property to sort the results by. Valid values are: count, createdAt, policyDetails.action.apiCallDetails.firstSeen, policyDetails.action.apiCallDetails.lastSeen, resourcesAffected, severity.score, type, and updatedAt. |
| `orderBy` | [OrderBy](shapes-1.md#orderby) | no |  | The sort order to apply to the results, based on the value for the property specified by the attributeName property. Valid values are: ASC, sort the results in ascending order; and, DESC, sort the results in descending order. |

### Statistics

- Kind: structure
- Provides processing statistics for a classification job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `approximateNumberOfObjectsToProcess` | double | no |  | The approximate number of objects that the job has yet to process during its current run. |
| `numberOfRuns` | double | no |  | The number of times that the job has run. |

### StorageClass

- Kind: enum
- The storage class of the S3 object. Possible values are:

| Value | Description |
|---|---|
| `STANDARD` |  |
| `REDUCED_REDUNDANCY` |  |
| `STANDARD_IA` |  |
| `INTELLIGENT_TIERING` |  |
| `DEEP_ARCHIVE` |  |
| `ONEZONE_IA` |  |
| `GLACIER` |  |
| `GLACIER_IR` |  |
| `OUTPOSTS` |  |

### SuppressDataIdentifier

- Kind: structure
- Specifies a custom data identifier or managed data identifier that detected a type of sensitive data to exclude from an S3 bucket's sensitivity score.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no |  | The unique identifier for the custom data identifier or managed data identifier that detected the type of sensitive data to exclude from the score. |
| `type` | [DataIdentifierType](shapes-1.md#dataidentifiertype) | no |  | The type of data identifier that detected the sensitive data. Possible values are: CUSTOM, for a custom data identifier; and, MANAGED, for a managed data identifier. |

### TagCriterionForJob

- Kind: structure
- Specifies a tag-based condition that determines whether an S3 bucket is included or excluded from a classification job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `comparator` | [JobComparator](shapes-1.md#jobcomparator) | no |  | The operator to use in the condition. Valid values are EQ (equals) and NE (not equals). |
| `tagValues` | list<[TagCriterionPairForJob](shapes-2.md#tagcriterionpairforjob)> | no |  | The tag keys, tag values, or tag key and value pairs to use in the condition. |

### TagCriterionPairForJob

- Kind: structure
- Specifies a tag key, a tag value, or a tag key and value (as a pair) to use in a tag-based condition that determines whether an S3 bucket is included or excluded from a classification job. Tag keys and values are case sensitive. Also, Amazon Macie doesn't support use of partial values or wildcard characters in tag-based conditions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | no |  | The value for the tag key to use in the condition. |
| `value` | string | no |  | The tag value to use in the condition. |

### TagScopeTerm

- Kind: structure
- Specifies a tag-based condition that determines whether an S3 object is included or excluded from a classification job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `comparator` | [JobComparator](shapes-1.md#jobcomparator) | no |  | The operator to use in the condition. Valid values are EQ (equals) or NE (not equals). |
| `key` | string | no |  | The object property to use in the condition. The only valid value is TAG. |
| `tagValues` | list<[TagValuePair](shapes-2.md#tagvaluepair)> | no |  | The tag keys or tag key and value pairs to use in the condition. To specify only tag keys in a condition, specify the keys in this array and set the value for each associated tag value to an empty string. |
| `target` | [TagTarget](shapes-2.md#tagtarget) | no |  | The type of object to apply the condition to. |

### TagTarget

- Kind: enum
- The type of object to apply a tag-based condition to. Valid values are:

| Value | Description |
|---|---|
| `S3_OBJECT` |  |

### TagValuePair

- Kind: structure
- Specifies a tag key or tag key and value pair to use in a tag-based condition that determines whether an S3 object is included or excluded from a classification job. Tag keys and values are case sensitive. Also, Amazon Macie doesn't support use of partial values or wildcard characters in tag-based conditions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | no |  | The value for the tag key to use in the condition. |
| `value` | string | no |  | The tag value, associated with the specified tag key (key), to use in the condition. To specify only a tag key for a condition, specify the tag key for the key property and set this value to an empty string. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- Provides information about an error that occurred because too many requests were sent during a certain amount of time.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The explanation of the error that occurred. |

### TimeRange

- Kind: enum
- An inclusive time period that Amazon Macie usage data applies to. Possible values are:

| Value | Description |
|---|---|
| `MONTH_TO_DATE` |  |
| `PAST_30_DAYS` |  |

### Type

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |
| `AES256` |  |
| `aws:kms` |  |
| `aws:kms:dsse` |  |

### UnavailabilityReasonCode

- Kind: enum
- Specifies why occurrences of sensitive data can't be retrieved for a finding. Possible values are:

| Value | Description |
|---|---|
| `OBJECT_EXCEEDS_SIZE_QUOTA` |  |
| `UNSUPPORTED_OBJECT_TYPE` |  |
| `UNSUPPORTED_FINDING_TYPE` |  |
| `INVALID_CLASSIFICATION_RESULT` |  |
| `OBJECT_UNAVAILABLE` |  |
| `ACCOUNT_NOT_IN_ORGANIZATION` |  |
| `MISSING_GET_MEMBER_PERMISSION` |  |
| `ROLE_TOO_PERMISSIVE` |  |
| `MEMBER_ROLE_TOO_PERMISSIVE` |  |
| `INVALID_RESULT_SIGNATURE` |  |
| `RESULT_NOT_SIGNED` |  |

### Unit

- Kind: enum

| Value | Description |
|---|---|
| `TERABYTES` |  |

### UnprocessableEntityException

- Kind: structure (error, client, HTTP 422)
- Provides information about an error that occurred due to an unprocessable entity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | The type of error that occurred and prevented Amazon Macie from retrieving occurrences of sensitive data reported by the finding. Possible values are:<br>- ACCOUNT_NOT_IN_ORGANIZATION - The affected account isn't currently part of your organization. Or the account is part of your organization but Macie isn't currently enabled for the account. You're not allowed to access the affected S3 object by using Macie.<br>- INVALID_CLASSIFICATION_RESULT - There isn't a corresponding sensitive data discovery result for the finding. Or the corresponding sensitive data discovery result isn't available in the current Amazon Web Services Region, is malformed or corrupted, or uses an unsupported storage format. Macie can't verify the location of the sensitive data to retrieve.<br>- INVALID_RESULT_SIGNATURE - The corresponding sensitive data discovery result is stored in an S3 object that wasn't signed by Macie. Macie can't verify the integrity and authenticity of the sensitive data discovery result. Therefore, Macie can't verify the location of the sensitive data to retrieve.<br>- MEMBER_ROLE_TOO_PERMISSIVE - The trust or permissions policy for the IAM role in the affected member account doesn't meet Macie requirements for restricting access to the role. Or the role's trust policy doesn't specify the correct external ID for your organization. Macie can't assume the role to retrieve the sensitive data.<br>- MISSING_GET_MEMBER_PERMISSION - You're not allowed to retrieve information about the association between your account and the affected account. Macie can't determine whether you’re allowed to access the affected S3 object as the delegated Macie administrator for the affected account.<br>- OBJECT_EXCEEDS_SIZE_QUOTA - The storage size of the affected S3 object exceeds the size quota for retrieving occurrences of sensitive data from this type of file.<br>- OBJECT_UNAVAILABLE - The affected S3 object isn't available. The object was renamed, moved, deleted, or changed after Macie created the finding. Or the object is encrypted with an KMS key that isn’t available. For example, the key is disabled, is scheduled for deletion, or was deleted.<br>- RESULT_NOT_SIGNED - The corresponding sensitive data discovery result is stored in an S3 object that hasn't been signed. Macie can't verify the integrity and authenticity of the sensitive data discovery result. Therefore, Macie can't verify the location of the sensitive data to retrieve.<br>- ROLE_TOO_PERMISSIVE - Your account is configured to retrieve occurrences of sensitive data by using an IAM role whose trust or permissions policy doesn't meet Macie requirements for restricting access to the role. Macie can’t assume the role to retrieve the sensitive data.<br>- UNSUPPORTED_FINDING_TYPE - The specified finding isn't a sensitive data finding.<br>- UNSUPPORTED_OBJECT_TYPE - The affected S3 object uses a file or storage format that Macie doesn't support for retrieving occurrences of sensitive data. |

### UnprocessedAccount

- Kind: structure
- Provides information about an account-related request that hasn't been processed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | no |  | The Amazon Web Services account ID for the account that the request applies to. |
| `errorCode` | [ErrorCode](shapes-1.md#errorcode) | no |  | The source of the issue or delay in processing the request. |
| `errorMessage` | string | no |  | The reason why the request hasn't been processed. |

### UpdateRetrievalConfiguration

- Kind: structure
- Specifies the access method and settings to use when retrieving occurrences of sensitive data reported by findings. If your request specifies an Identity and Access Management (IAM) role to assume, Amazon Macie verifies that the role exists and the attached policies are configured correctly. If there's an issue, Macie returns an error. For information about addressing the issue, see [Configuration options for retrieving sensitive data samples](https://docs.aws.amazon.com/macie/latest/user/findings-retrieve-sd-options.html) in the Amazon Macie User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `retrievalMode` | [RetrievalMode](shapes-1.md#retrievalmode) | yes |  | The access method to use when retrieving sensitive data from affected S3 objects. Valid values are: ASSUME_ROLE, assume an IAM role that is in the affected Amazon Web Services account and delegates access to Amazon Macie; and, CALLER_CREDENTIALS, use the credentials of the IAM user who requests the sensitive data. If you specify ASSUME_ROLE, also specify the name of an existing IAM role for Macie to assume (roleName).<br>Important:<br>If you change this value from ASSUME_ROLE to CALLER_CREDENTIALS for an existing configuration, Macie permanently deletes the external ID and role name currently specified for the configuration. These settings can't be recovered after they're deleted. |
| `roleName` | string | no | length 1..64; pattern `^[\w+=,.@-]*$` | The name of the IAM role that is in the affected Amazon Web Services account and Amazon Macie is allowed to assume when retrieving sensitive data from affected S3 objects for the account. The trust and permissions policies for the role must meet all requirements for Macie to assume the role. |

### UsageByAccount

- Kind: structure
- Provides data for a specific usage metric and the corresponding quota for an Amazon Macie account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `currency` | [Currency](shapes-1.md#currency) | no |  | The type of currency that the value for the metric (estimatedCost) is reported in. |
| `estimatedCost` | string | no |  | The estimated value for the metric. |
| `serviceLimit` | [ServiceLimit](shapes-2.md#servicelimit) | no |  | The current value for the quota that corresponds to the metric specified by the type field. |
| `type` | [UsageType](shapes-2.md#usagetype) | no |  | The name of the metric. Possible values are: AUTOMATED_OBJECT_MONITORING, to monitor S3 objects for automated sensitive data discovery; AUTOMATED_SENSITIVE_DATA_DISCOVERY, to analyze S3 objects for automated sensitive data discovery; DATA_INVENTORY_EVALUATION, to monitor S3 buckets; and, SENSITIVE_DATA_DISCOVERY, to run classification jobs. |

### UsageRecord

- Kind: structure
- Provides quota and aggregated usage data for an Amazon Macie account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | no |  | The unique identifier for the Amazon Web Services account that the data applies to. |
| `automatedDiscoveryFreeTrialStartDate` | timestamp | no |  | The date and time, in UTC and extended ISO 8601 format, when the free trial of automated sensitive data discovery started for the account. This value is null if automated sensitive data discovery hasn't been enabled for the account. |
| `freeTrialStartDate` | timestamp | no |  | The date and time, in UTC and extended ISO 8601 format, when the Amazon Macie free trial started for the account. |
| `usage` | list<[UsageByAccount](shapes-2.md#usagebyaccount)> | no |  | An array of objects that contains usage data and quotas for the account. Each object contains the data for a specific usage metric and the corresponding quota. |

### UsageStatisticsFilter

- Kind: structure
- Specifies a condition for filtering the results of a query for quota and usage data for one or more Amazon Macie accounts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `comparator` | [UsageStatisticsFilterComparator](shapes-2.md#usagestatisticsfiltercomparator) | no |  | The operator to use in the condition. If the value for the key property is accountId, this value must be CONTAINS. If the value for the key property is any other supported field, this value can be EQ, GT, GTE, LT, LTE, or NE. |
| `key` | [UsageStatisticsFilterKey](shapes-2.md#usagestatisticsfilterkey) | no |  | The field to use in the condition. |
| `values` | list<string> | no |  | An array that lists values to use in the condition, based on the value for the field specified by the key property. If the value for the key property is accountId, this array can specify multiple values. Otherwise, this array can specify only one value.<br>Valid values for each supported field are:<br>- accountId - The unique identifier for an Amazon Web Services account.<br>- freeTrialStartDate - The date and time, in UTC and extended ISO 8601 format, when the Amazon Macie free trial started for an account.<br>- serviceLimit - A Boolean (true or false) value that indicates whether an account has reached its monthly quota.<br>- total - A string that represents the current estimated cost for an account. |

### UsageStatisticsFilterComparator

- Kind: enum
- The operator to use in a condition that filters the results of a query for Amazon Macie account quotas and usage data. Valid values are:

| Value | Description |
|---|---|
| `GT` |  |
| `GTE` |  |
| `LT` |  |
| `LTE` |  |
| `EQ` |  |
| `NE` |  |
| `CONTAINS` |  |

### UsageStatisticsFilterKey

- Kind: enum
- The field to use in a condition that filters the results of a query for Amazon Macie account quotas and usage data. Valid values are:

| Value | Description |
|---|---|
| `accountId` |  |
| `serviceLimit` |  |
| `freeTrialStartDate` |  |
| `total` |  |

### UsageStatisticsSortBy

- Kind: structure
- Specifies criteria for sorting the results of a query for Amazon Macie account quotas and usage data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | [UsageStatisticsSortKey](shapes-2.md#usagestatisticssortkey) | no |  | The field to sort the results by. |
| `orderBy` | [OrderBy](shapes-1.md#orderby) | no |  | The sort order to apply to the results, based on the value for the field specified by the key property. Valid values are: ASC, sort the results in ascending order; and, DESC, sort the results in descending order. |

### UsageStatisticsSortKey

- Kind: enum
- The field to use to sort the results of a query for Amazon Macie account quotas and usage data. Valid values are:

| Value | Description |
|---|---|
| `accountId` |  |
| `total` |  |
| `serviceLimitValue` |  |
| `freeTrialStartDate` |  |

### UsageTotal

- Kind: structure
- Provides aggregated data for an Amazon Macie usage metric. The value for the metric reports estimated usage data for an account for the preceding 30 days or the current calendar month to date, depending on the time period (timeRange) specified in the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `currency` | [Currency](shapes-1.md#currency) | no |  | The type of currency that the value for the metric (estimatedCost) is reported in. |
| `estimatedCost` | string | no |  | The estimated value for the metric. |
| `type` | [UsageType](shapes-2.md#usagetype) | no |  | The name of the metric. Possible values are: AUTOMATED_OBJECT_MONITORING, to monitor S3 objects for automated sensitive data discovery; AUTOMATED_SENSITIVE_DATA_DISCOVERY, to analyze S3 objects for automated sensitive data discovery; DATA_INVENTORY_EVALUATION, to monitor S3 buckets; and, SENSITIVE_DATA_DISCOVERY, to run classification jobs. |

### UsageType

- Kind: enum
- The name of an Amazon Macie usage metric for an account. Possible values are:

| Value | Description |
|---|---|
| `DATA_INVENTORY_EVALUATION` |  |
| `SENSITIVE_DATA_DISCOVERY` |  |
| `AUTOMATED_SENSITIVE_DATA_DISCOVERY` |  |
| `AUTOMATED_OBJECT_MONITORING` |  |

### UserIdentity

- Kind: structure
- Provides information about the type and other characteristics of an entity that performed an action on an affected resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `assumedRole` | [AssumedRole](shapes-2.md#assumedrole) | no |  | If the action was performed with temporary security credentials that were obtained using the AssumeRole operation of the Security Token Service (STS) API, the identifiers, session context, and other details about the identity. |
| `awsAccount` | [AwsAccount](shapes-1.md#awsaccount) | no |  | If the action was performed using the credentials for another Amazon Web Services account, the details of that account. |
| `awsService` | [AwsService](shapes-1.md#awsservice) | no |  | If the action was performed by an Amazon Web Services account that belongs to an Amazon Web Services service, the name of the service. |
| `federatedUser` | [FederatedUser](shapes-2.md#federateduser) | no |  | If the action was performed with temporary security credentials that were obtained using the GetFederationToken operation of the Security Token Service (STS) API, the identifiers, session context, and other details about the identity. |
| `iamUser` | [IamUser](shapes-1.md#iamuser) | no |  | If the action was performed using the credentials for an Identity and Access Management (IAM) user, the name and other details about the user. |
| `root` | [UserIdentityRoot](shapes-2.md#useridentityroot) | no |  | If the action was performed using the credentials for your Amazon Web Services account, the details of your account. |
| `type` | [UserIdentityType](shapes-2.md#useridentitytype) | no |  | The type of entity that performed the action. |

### UserIdentityRoot

- Kind: structure
- Provides information about an Amazon Web Services account and entity that performed an action on an affected resource. The action was performed using the credentials for your Amazon Web Services account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | no |  | The unique identifier for the Amazon Web Services account. |
| `arn` | string | no |  | The Amazon Resource Name (ARN) of the principal that performed the action. The last section of the ARN contains the name of the user or role that performed the action. |
| `principalId` | string | no |  | The unique identifier for the entity that performed the action. |

### UserIdentityType

- Kind: enum
- The type of entity that performed the action on the affected resource. Possible values are:

| Value | Description |
|---|---|
| `AssumedRole` |  |
| `IAMUser` |  |
| `FederatedUser` |  |
| `Root` |  |
| `AWSAccount` |  |
| `AWSService` |  |

### UserPausedDetails

- Kind: structure
- Provides information about when a classification job was paused. For a one-time job, this object also specifies when the job will expire and be cancelled if it isn't resumed. For a recurring job, this object also specifies when the paused job run will expire and be cancelled if it isn't resumed. This object is present only if a job's current status (jobStatus) is USER_PAUSED. The information in this object applies only to a job that was paused while it had a status of RUNNING.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jobExpiresAt` | timestamp | no |  | The date and time, in UTC and extended ISO 8601 format, when the job or job run will expire and be cancelled if you don't resume it first. |
| `jobImminentExpirationHealthEventArn` | string | no |  | The Amazon Resource Name (ARN) of the Health event that Amazon Macie sent to notify you of the job or job run's pending expiration and cancellation. This value is null if a job has been paused for less than 23 days. |
| `jobPausedAt` | timestamp | no |  | The date and time, in UTC and extended ISO 8601 format, when you paused the job. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- Provides information about an error that occurred due to a syntax error in a request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The explanation of the error that occurred. |

### WeeklySchedule

- Kind: structure
- Specifies a weekly recurrence pattern for running a classification job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dayOfWeek` | [DayOfWeek](shapes-1.md#dayofweek) | no |  | The day of the week when Amazon Macie runs the job. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/macie2/service/2020-01-01/macie2-2020-01-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
