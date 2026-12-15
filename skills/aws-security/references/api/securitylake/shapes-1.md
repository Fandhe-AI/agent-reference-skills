---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/securitylake/service/2018-05-10/securitylake-2018-05-10.json
---

# Amazon Security Lake data types (securitylake)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `securitylake`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/securitylake/service/2018-05-10/securitylake-2018-05-10.json#L4057-L4063 (shape `SqsNotificationConfiguration`, lines 4057-4063 of the model file, verbatim):

```json
    "com.amazonaws.securitylake#SqsNotificationConfiguration": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "<p>The configurations used for EventBridge subscriber notification.</p>"
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You do not have sufficient access to perform this action. Access denied errors appear when Amazon Security Lake explicitly or implicitly denies an authorization request. An explicit denial occurs when a policy contains a Deny statement for the specific Amazon Web Services action. An implicit denial occurs when there is no applicable Deny statement and also no applicable Allow statement.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |
| `errorCode` | string | no |  | A coded string to provide more information about the access denied exception. You can use the error code to check the exception type. |

### AccessType

- Kind: enum

| Value | Description |
|---|---|
| `LAKEFORMATION` |  |
| `S3` |  |

### AwsIdentity

- Kind: structure
- The Amazon Web Services identity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `principal` | string | yes | pattern `^([0-9]{12}\|[a-z0-9\.\-]*\.(amazonaws\|amazon)\.com)$` | The Amazon Web Services identity principal. |
| `externalId` | string | yes | length 2..1224; pattern `^[\w+=,.@:\/-]*$` | The external ID used to establish trust relationship with the Amazon Web Services identity. |

### AwsLogSourceConfiguration

- Kind: structure
- To add a natively-supported Amazon Web Services service as a log source, use these parameters to specify the configuration settings for the log source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accounts` | list<string> | no |  | Specify the Amazon Web Services account information where you want to enable Security Lake. |
| `regions` | list<string> | yes |  | Specify the Regions where you want to enable Security Lake. |
| `sourceName` | [AwsLogSourceName](shapes-1.md#awslogsourcename) | yes |  | The name for a Amazon Web Services source. |
| `sourceVersion` | string | no | pattern `^(latest\|[0-9]\.[0-9])$`; model default `"latest"` | The version for a Amazon Web Services source. |

### AwsLogSourceName

- Kind: enum

| Value | Description |
|---|---|
| `ROUTE53` |  |
| `VPC_FLOW` |  |
| `SH_FINDINGS` |  |
| `CLOUD_TRAIL_MGMT` |  |
| `LAMBDA_EXECUTION` |  |
| `S3_DATA` |  |
| `EKS_AUDIT` |  |
| `WAF` |  |

### AwsLogSourceResource

- Kind: structure
- Amazon Security Lake can collect logs and events from natively-supported Amazon Web Services services.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourceName` | [AwsLogSourceName](shapes-1.md#awslogsourcename) | no |  | The name for a Amazon Web Services source. This must be a Regionally unique value. |
| `sourceVersion` | string | no | pattern `^(latest\|[0-9]\.[0-9])$` | The version for a Amazon Web Services source. This must be a Regionally unique value. |

### BadRequestException

- Kind: structure (error, client, HTTP 400)
- The request is malformed or contains an error such as an invalid parameter value or a missing required parameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- Occurs when a conflict with a previous successful write is detected. This generally occurs when the previous write did not have time to propagate to the host serving the current request. A retry (with appropriate backoff logic) is the recommended response to this exception.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |
| `resourceName` | string | no |  | The resource name. |
| `resourceType` | string | no |  | The resource type. |

### CustomLogSourceAttributes

- Kind: structure
- The attributes of a third-party custom source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `crawlerArn` | string | no | length 1..1011; pattern `^arn:(aws\|aws-us-gov\|aws-cn):securitylake:[A-Za-z0-9_/.\-]{0,63}:[A-Za-z0-9_/.\-]{0,63}:[A-Za-z0-9][A-Za-z0-9_/.\-]{0,127}$` | The ARN of the Glue crawler. |
| `databaseArn` | string | no | length 1..1011; pattern `^arn:(aws\|aws-us-gov\|aws-cn):securitylake:[A-Za-z0-9_/.\-]{0,63}:[A-Za-z0-9_/.\-]{0,63}:[A-Za-z0-9][A-Za-z0-9_/.\-]{0,127}$` | The ARN of the Glue database where results are written, such as: `arn:aws:daylight:us-east-1::database/sometable/*`. |
| `tableArn` | string | no | length 1..1011; pattern `^arn:(aws\|aws-us-gov\|aws-cn):securitylake:[A-Za-z0-9_/.\-]{0,63}:[A-Za-z0-9_/.\-]{0,63}:[A-Za-z0-9][A-Za-z0-9_/.\-]{0,127}$` | The ARN of the Glue table. |

### CustomLogSourceConfiguration

- Kind: structure
- The configuration used for the third-party custom source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `crawlerConfiguration` | [CustomLogSourceCrawlerConfiguration](shapes-1.md#customlogsourcecrawlerconfiguration) | yes |  | The configuration used for the Glue Crawler for a third-party custom source. |
| `providerIdentity` | [AwsIdentity](shapes-1.md#awsidentity) | yes |  | The identity of the log provider for the third-party custom source. |

### CustomLogSourceCrawlerConfiguration

- Kind: structure
- The configuration used for the Glue Crawler for a third-party custom source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `roleArn` | string | yes | pattern `^arn:(aws[a-zA-Z-]*)?:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the Identity and Access Management (IAM) role to be used by the Glue crawler. The recommended IAM policies are:<br>- The managed policy `AWSGlueServiceRole`<br>- A custom policy granting access to your Amazon S3 Data Lake |

### CustomLogSourceProvider

- Kind: structure
- The details of the log provider for a third-party custom source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `roleArn` | string | no | pattern `^arn:(aws[a-zA-Z-]*)?:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the IAM role to be used by the entity putting logs into your custom source partition. Security Lake will apply the correct access policies to this role, but you must first manually create the trust policy for this role. The IAM role name must start with the text 'Security Lake'. The IAM role must trust the `logProviderAccountId` to assume the role. |
| `location` | string | no | length 0..1024; pattern `^s3[an]?://[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9](/[^/].*)+$` | The location of the partition in the Amazon S3 bucket for Security Lake. |

### CustomLogSourceResource

- Kind: structure
- Amazon Security Lake can collect logs and events from third-party custom sources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourceName` | string | no | length 1..64; pattern `^[\w\-\_\:\.]*$` | The name for a third-party custom source. This must be a Regionally unique value. |
| `sourceVersion` | string | no | length 1..32; pattern `^[A-Za-z0-9\-\.\_]*$` | The version for a third-party custom source. This must be a Regionally unique value. |
| `provider` | [CustomLogSourceProvider](shapes-1.md#customlogsourceprovider) | no |  | The details of the log provider for a third-party custom source. |
| `attributes` | [CustomLogSourceAttributes](shapes-1.md#customlogsourceattributes) | no |  | The attributes of a third-party custom source. |

### DataLakeAutoEnableNewAccountConfiguration

- Kind: structure
- Automatically enable new organization accounts as member accounts from an Amazon Security Lake administrator account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `region` | string | yes | pattern `^(us(-gov)?\|af\|ap\|ca\|eu\|me\|sa)-(central\|north\|(north(?:east\|west))\|south\|south(?:east\|west)\|east\|west)-\d+$` | The Amazon Web Services Regions where Security Lake is automatically enabled. |
| `sources` | list<[AwsLogSourceResource](shapes-1.md#awslogsourceresource)> | yes | length 1.. | The Amazon Web Services sources that are automatically enabled in Security Lake. |

### DataLakeConfiguration

- Kind: structure
- Provides details of Amazon Security Lake object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `region` | string | yes | pattern `^(us(-gov)?\|af\|ap\|ca\|eu\|me\|sa)-(central\|north\|(north(?:east\|west))\|south\|south(?:east\|west)\|east\|west)-\d+$` | The Amazon Web Services Regions where Security Lake is automatically enabled. |
| `encryptionConfiguration` | [DataLakeEncryptionConfiguration](shapes-1.md#datalakeencryptionconfiguration) | no |  | Provides encryption details of Amazon Security Lake object. |
| `lifecycleConfiguration` | [DataLakeLifecycleConfiguration](shapes-1.md#datalakelifecycleconfiguration) | no |  | Provides lifecycle details of Amazon Security Lake object. |
| `replicationConfiguration` | [DataLakeReplicationConfiguration](shapes-1.md#datalakereplicationconfiguration) | no |  | Provides replication details of Amazon Security Lake object. |

### DataLakeEncryptionConfiguration

- Kind: structure
- Provides encryption details of Amazon Security Lake object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `kmsKeyId` | string | no |  | The identifier of KMS encryption key used by Amazon Security Lake to encrypt the Security Lake object. |

### DataLakeException

- Kind: structure
- The details for an Amazon Security Lake exception.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `region` | string | no | pattern `^(us(-gov)?\|af\|ap\|ca\|eu\|me\|sa)-(central\|north\|(north(?:east\|west))\|south\|south(?:east\|west)\|east\|west)-\d+$` | The Amazon Web Services Regions where the exception occurred. |
| `exception` | string | no | pattern `^[\\\w\-_:/.@=+]*$` | The underlying exception of a Security Lake exception. |
| `remediation` | string | no | pattern `^[\\\w\-_:/.@=+]*$` | List of all remediation steps for a Security Lake exception. |
| `timestamp` | timestamp | no |  | This error can occur if you configure the wrong timestamp format, or if the subset of entries used for validation had errors or missing values. |

### DataLakeLifecycleConfiguration

- Kind: structure
- Provides lifecycle details of Amazon Security Lake object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `expiration` | [DataLakeLifecycleExpiration](shapes-1.md#datalakelifecycleexpiration) | no |  | Provides data expiration details of Amazon Security Lake object. |
| `transitions` | list<[DataLakeLifecycleTransition](shapes-1.md#datalakelifecycletransition)> | no |  | Provides data storage transition details of Amazon Security Lake object. |

### DataLakeLifecycleExpiration

- Kind: structure
- Provide expiration lifecycle details of Amazon Security Lake object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `days` | integer | no | range 1.. | Number of days before data expires in the Amazon Security Lake object. |

### DataLakeLifecycleTransition

- Kind: structure
- Provide transition lifecycle details of Amazon Security Lake object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `storageClass` | string | no |  | The range of storage classes that you can choose from based on the data access, resiliency, and cost requirements of your workloads. |
| `days` | integer | no | range 1.. | Number of days before data transitions to a different S3 Storage Class in the Amazon Security Lake object. |

### DataLakeReplicationConfiguration

- Kind: structure
- Provides replication details for objects stored in the Amazon Security Lake data lake.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `regions` | list<string> | no |  | Specifies one or more centralized rollup Regions. The Amazon Web Services Region specified in the `region` parameter of the [`CreateDataLake`](https://docs.aws.amazon.com/security-lake/latest/APIReference/API_CreateDataLake.html) or [`UpdateDataLake`](https://docs.aws.amazon.com/security-lake/latest/APIReference/API_UpdateDataLake.html) operations contributes data to the rollup Region or Regions specified in this parameter.<br>Replication enables automatic, asynchronous copying of objects across Amazon S3 buckets. S3 buckets that are configured for object replication can be owned by the same Amazon Web Services account or by different accounts. You can replicate objects to a single destination bucket or to multiple destination buckets. The destination buckets can be in different Regions or within the same Region as the source bucket. |
| `roleArn` | string | no | pattern `^arn:(aws[a-zA-Z-]*)?:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | Replication settings for the Amazon S3 buckets. This parameter uses the Identity and Access Management (IAM) role you created that is managed by Security Lake, to ensure the replication setting is correct. |

### DataLakeResource

- Kind: structure
- Provides details of Amazon Security Lake object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dataLakeArn` | string | yes | length 1..1011; pattern `^arn:(aws\|aws-us-gov\|aws-cn):securitylake:[A-Za-z0-9_/.\-]{0,63}:[A-Za-z0-9_/.\-]{0,63}:[A-Za-z0-9][A-Za-z0-9_/.\-]{0,127}$` | The Amazon Resource Name (ARN) created by you to provide to the subscriber. For more information about ARNs and how to use them in policies, see the [Amazon Security Lake User Guide](https://docs.aws.amazon.com/security-lake/latest/userguide/subscriber-management.html). |
| `region` | string | yes | pattern `^(us(-gov)?\|af\|ap\|ca\|eu\|me\|sa)-(central\|north\|(north(?:east\|west))\|south\|south(?:east\|west)\|east\|west)-\d+$` | The Amazon Web Services Regions where Security Lake is enabled. |
| `s3BucketArn` | string | no |  | The ARN for the Amazon Security Lake Amazon S3 bucket. |
| `encryptionConfiguration` | [DataLakeEncryptionConfiguration](shapes-1.md#datalakeencryptionconfiguration) | no |  | Provides encryption details of Amazon Security Lake object. |
| `lifecycleConfiguration` | [DataLakeLifecycleConfiguration](shapes-1.md#datalakelifecycleconfiguration) | no |  | Provides lifecycle details of Amazon Security Lake object. |
| `replicationConfiguration` | [DataLakeReplicationConfiguration](shapes-1.md#datalakereplicationconfiguration) | no |  | Provides replication details of Amazon Security Lake object. |
| `createStatus` | [DataLakeStatus](shapes-1.md#datalakestatus) | no |  | Retrieves the status of the `CreateDatalake` API call for an account in Amazon Security Lake. |
| `updateStatus` | [DataLakeUpdateStatus](shapes-1.md#datalakeupdatestatus) | no |  | The status of the last `UpdateDataLake`or `DeleteDataLake` API request. |

### DataLakeSource

- Kind: structure
- Amazon Security Lake collects logs and events from supported Amazon Web Services services and custom sources. For the list of supported Amazon Web Services services, see the [Amazon Security Lake User Guide](https://docs.aws.amazon.com/security-lake/latest/userguide/internal-sources.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `account` | string | no |  | The ID of the Security Lake account for which logs are collected. |
| `sourceName` | string | no |  | The supported Amazon Web Services services from which logs and events are collected. Amazon Security Lake supports log and event collection for natively supported Amazon Web Services services. |
| `eventClasses` | list<string> | no |  | The Open Cybersecurity Schema Framework (OCSF) event classes describes the type of data that the custom source will send to Security Lake. For the list of supported event classes, see [Supported OCSF Event classes](https://docs.aws.amazon.com/security-lake/latest/userguide/adding-custom-sources.html#ocsf-eventclass.html) in the Amazon Security Lake User Guide. |
| `sourceStatuses` | list<[DataLakeSourceStatus](shapes-1.md#datalakesourcestatus)> | no |  | The log status for the Security Lake account. |

### DataLakeSourceStatus

- Kind: structure
- Retrieves the Logs status for the Amazon Security Lake account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resource` | string | no |  | Defines path the stored logs are available which has information on your systems, applications, and services. |
| `status` | [SourceCollectionStatus](shapes-1.md#sourcecollectionstatus) | no |  | The health status of services, including error codes and patterns. |

### DataLakeStatus

- Kind: enum

| Value | Description |
|---|---|
| `INITIALIZED` |  |
| `PENDING` |  |
| `COMPLETED` |  |
| `FAILED` |  |

### DataLakeUpdateException

- Kind: structure
- The details of the last `UpdateDataLake` or `DeleteDataLake` API request which failed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `reason` | string | no |  | The reason for the exception of the last `UpdateDataLake`or `DeleteDataLake` API request. |
| `code` | string | no |  | The reason code for the exception of the last `UpdateDataLake` or `DeleteDataLake` API request. |

### DataLakeUpdateStatus

- Kind: structure
- The status of the last `UpdateDataLake` or `DeleteDataLake` API request. This is set to Completed after the configuration is updated, or removed if deletion of the data lake is successful.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `requestId` | string | no |  | The unique ID for the last `UpdateDataLake` or `DeleteDataLake` API request. |
| `status` | [DataLakeStatus](shapes-1.md#datalakestatus) | no |  | The status of the last `UpdateDataLake` or `DeleteDataLake` API request that was requested. |
| `exception` | [DataLakeUpdateException](shapes-1.md#datalakeupdateexception) | no |  | The details of the last `UpdateDataLake`or `DeleteDataLake` API request which failed. |

### HttpMethod

- Kind: enum

| Value | Description |
|---|---|
| `POST` |  |
| `PUT` |  |

### HttpsNotificationConfiguration

- Kind: structure
- The configurations used for HTTPS subscriber notification.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `endpoint` | string | yes | pattern `^https?://.+$` | The subscription endpoint in Security Lake. If you prefer notification with an HTTPs endpoint, populate this field. |
| `authorizationApiKeyName` | string | no |  | The key name for the notification subscription. |
| `authorizationApiKeyValue` | string | no |  | The key value for the notification subscription. |
| `httpMethod` | [HttpMethod](shapes-1.md#httpmethod) | no |  | The HTTPS method used for the notification subscription. |
| `targetRoleArn` | string | yes | pattern `^arn:(aws[a-zA-Z-]*)?:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the EventBridge API destinations IAM role that you created. For more information about ARNs and how to use them in policies, see [Managing data access](https://docs.aws.amazon.com//security-lake/latest/userguide/subscriber-data-access.html) and [Amazon Web Services Managed Policies](https://docs.aws.amazon.com/security-lake/latest/userguide/security-iam-awsmanpol.html) in the Amazon Security Lake User Guide. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- Internal service exceptions are sometimes caused by transient issues. Before you start troubleshooting, perform the operation again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### LogSource

- Kind: structure
- Amazon Security Lake can collect logs and events from natively-supported Amazon Web Services services and custom sources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `account` | string | no | length 12..12; pattern `^[0-9]{12}$` | Specify the account from which you want to collect logs. |
| `region` | string | no | pattern `^(us(-gov)?\|af\|ap\|ca\|eu\|me\|sa)-(central\|north\|(north(?:east\|west))\|south\|south(?:east\|west)\|east\|west)-\d+$` | Specify the Regions from which you want to collect logs. |
| `sources` | list<[LogSourceResource](shapes-1.md#logsourceresource)> | no |  | Specify the sources from which you want to collect logs. |

### LogSourceResource

- Kind: union
- The supported source types from which logs and events are collected in Amazon Security Lake. For a list of supported Amazon Web Services services, see the [Amazon Security Lake User Guide](https://docs.aws.amazon.com/security-lake/latest/userguide/internal-sources.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `awsLogSource` | [AwsLogSourceResource](shapes-1.md#awslogsourceresource) | no |  | Amazon Security Lake supports log and event collection for natively supported Amazon Web Services services. For more information, see the [Amazon Security Lake User Guide](https://docs.aws.amazon.com/security-lake/latest/userguide/internal-sources.html). |
| `customLogSource` | [CustomLogSourceResource](shapes-1.md#customlogsourceresource) | no |  | Amazon Security Lake supports custom source types. For more information, see the [Amazon Security Lake User Guide](https://docs.aws.amazon.com/security-lake/latest/userguide/custom-sources.html). |

### NotificationConfiguration

- Kind: union
- Specify the configurations you want to use for subscriber notification to notify the subscriber when new data is written to the data lake for sources that the subscriber consumes in Security Lake.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sqsNotificationConfiguration` | [SqsNotificationConfiguration](shapes-1.md#sqsnotificationconfiguration) | no |  | The configurations for SQS subscriber notification. |
| `httpsNotificationConfiguration` | [HttpsNotificationConfiguration](shapes-1.md#httpsnotificationconfiguration) | no |  | The configurations used for HTTPS subscriber notification. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The resource could not be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |
| `resourceName` | string | no |  | The name of the resource that could not be found. |
| `resourceType` | string | no |  | The type of the resource that could not be found. |

### SourceCollectionStatus

- Kind: enum

| Value | Description |
|---|---|
| `COLLECTING` |  |
| `MISCONFIGURED` |  |
| `NOT_COLLECTING` |  |

### SqsNotificationConfiguration

- Kind: structure
- The configurations used for EventBridge subscriber notification.

(no members)

### SubscriberResource

- Kind: structure
- Provides details about the Amazon Security Lake account subscription. Subscribers are notified of new objects for a source as the data is written to your Amazon S3 bucket for Security Lake.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `subscriberId` | string | yes | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The subscriber ID of the Amazon Security Lake subscriber account. |
| `subscriberArn` | string | yes | length 1..1011; pattern `^arn:(aws\|aws-us-gov\|aws-cn):securitylake:[A-Za-z0-9_/.\-]{0,63}:[A-Za-z0-9_/.\-]{0,63}:[A-Za-z0-9][A-Za-z0-9_/.\-]{0,127}$` | The subscriber ARN of the Amazon Security Lake subscriber account. |
| `subscriberIdentity` | [AwsIdentity](shapes-1.md#awsidentity) | yes |  | The Amazon Web Services identity used to access your data. |
| `subscriberName` | string | yes | pattern `^[\\\w\-_:/.@=+]*$` | The name of your Amazon Security Lake subscriber account. |
| `subscriberDescription` | string | no | pattern `^[\\\w\-_:/.@=+]*$` | The subscriber descriptions for a subscriber account. The description for a subscriber includes `subscriberName`, `accountID`, `externalID`, and `subscriberId`. |
| `sources` | list<[LogSourceResource](shapes-1.md#logsourceresource)> | yes |  | Amazon Security Lake supports log and event collection for natively supported Amazon Web Services services. For more information, see the [Amazon Security Lake User Guide](https://docs.aws.amazon.com/security-lake/latest/userguide/source-management.html). |
| `accessTypes` | list<[AccessType](shapes-1.md#accesstype)> | no |  | You can choose to notify subscribers of new objects with an Amazon Simple Queue Service (Amazon SQS) queue or through messaging to an HTTPS endpoint provided by the subscriber.<br>Subscribers can consume data by directly querying Lake Formation tables in your Amazon S3 bucket through services like Amazon Athena. This subscription type is defined as `LAKEFORMATION`. |
| `roleArn` | string | no | pattern `^arn:(aws[a-zA-Z-]*)?:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) specifying the role of the subscriber. |
| `s3BucketArn` | string | no |  | The ARN for the Amazon S3 bucket. |
| `subscriberEndpoint` | string | no | pattern `^[\\\w\-_:/.@=+]*$` | The subscriber endpoint to which exception messages are posted. |
| `subscriberStatus` | [SubscriberStatus](shapes-1.md#subscriberstatus) | no |  | The subscriber status of the Amazon Security Lake subscriber account. |
| `resourceShareArn` | string | no |  | The Amazon Resource Name (ARN) which uniquely defines the Amazon Web Services RAM resource share. Before accepting the RAM resource share invitation, you can view details related to the RAM resource share.<br>This field is available only for Lake Formation subscribers created after March 8, 2023. |
| `resourceShareName` | string | no | pattern `^LakeFormation(?:-V[0-9]+)-([a-zA-Z0-9]+)-([\\\w\-_:/.@=+]*)$` | The name of the resource share. |
| `createdAt` | timestamp | no |  | The date and time when the subscriber was created. |
| `updatedAt` | timestamp | no |  | The date and time when the subscriber was last updated. |

### SubscriberStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `DEACTIVATED` |  |
| `PENDING` |  |
| `READY` |  |

### Tag

- Kind: structure
- A tag is a label that you can define and associate with Amazon Web Services resources, including certain types of Amazon Security Lake resources. Tags can help you identify, categorize, and manage resources in different ways, such as by owner, environment, or other criteria. You can associate tags with the following types of Security Lake resources: subscribers, and the data lake configuration for your Amazon Web Services account in individual Amazon Web Services Regions.<br>A resource can have up to 50 tags. Each tag consists of a required tag key and an associated tag value. A tag key is a general label that acts as a category for a more specific tag value. Each tag key must be unique and it can have only one tag value. A tag value acts as a descriptor for a tag key. Tag keys and values are case sensitive. They can contain letters, numbers, spaces, or the following symbols: \_ . : / = + @ -<br>For more information, see [Tagging Amazon Security Lake resources](https://docs.aws.amazon.com/security-lake/latest/userguide/tagging-resources.html) in the Amazon Security Lake User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..128 | The name of the tag. This is a general label that acts as a category for a more specific tag value (`value`). |
| `value` | string | yes | length 0..256 | The value that’s associated with the specified tag key (`key`). This value acts as a descriptor for the tag key. A tag value cannot be null, but it can be an empty string. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The limit on the number of requests per second was exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |
| `serviceCode` | string | no |  | The code for the service in Service Quotas. |
| `quotaCode` | string | no |  | That the rate of requests to Security Lake is exceeding the request quotas for your Amazon Web Services account. |
| `retryAfterSeconds` | integer | no |  | Retry the request after the specified time. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/securitylake/service/2018-05-10/securitylake-2018-05-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
