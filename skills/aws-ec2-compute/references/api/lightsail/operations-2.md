---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lightsail/service/2016-11-28/lightsail-2016-11-28.json
---

# Amazon Lightsail operations (lightsail) (part 2/3)

## Signature / Usage

Operations of `lightsail` (sdkId `Lightsail`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `DetachStaticIp`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: Lightsail_20161128.DetachStaticIp
```

## Options / Props

### `DetachStaticIp`

- Detaches a static IP from the Amazon Lightsail instance to which it is attached.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.DetachStaticIp`
- CLI: `aws lightsail detach-static-ip`
- boto3: `detach_static_ip` (client `lightsail`)
- IAM actions: `lightsail:DetachStaticIp`

Request (`DetachStaticIpRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `staticIpName` | string | yes | pattern `^\w[\w\-]*\w$` | The name of the static IP to detach from the instance. |

Response (`DetachStaticIpResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `operations` | list<[Operation](shapes-2.md#operation)> |  | An array of objects that describe the result of the action, such as the status of the request, the timestamp of the request, and the resources affected by the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `DisableAddOn`

- Disables an add-on for an Amazon Lightsail resource. For more information, see the [Amazon Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-configuring-automatic-snapshots).
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.DisableAddOn`
- CLI: `aws lightsail disable-add-on`
- boto3: `disable_add_on` (client `lightsail`)
- IAM actions: `lightsail:DisableAddOn`

Request (`DisableAddOnRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `addOnType` | [AddOnType](shapes-1.md#addontype) | yes |  | The add-on type to disable. |
| `resourceName` | string | yes | pattern `^\w[\w\-]*\w$` | The name of the source resource for which to disable the add-on. |

Response (`DisableAddOnResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `operations` | list<[Operation](shapes-2.md#operation)> |  | An array of objects that describe the result of the action, such as the status of the request, the timestamp of the request, and the resources affected by the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `DownloadDefaultKeyPair`

- Downloads the regional Amazon Lightsail default key pair.<br>This action also creates a Lightsail default key pair if a default key pair does not currently exist in the Amazon Web Services Region.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.DownloadDefaultKeyPair`
- CLI: `aws lightsail download-default-key-pair`
- boto3: `download_default_key_pair` (client `lightsail`)
- IAM actions: `lightsail:DownloadDefaultKeyPair`

Request (`DownloadDefaultKeyPairRequest`):

(no members)

Response (`DownloadDefaultKeyPairResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `publicKeyBase64` | string |  | A base64-encoded public key of the `ssh-rsa` type. |
| `privateKeyBase64` | string | sensitive | A base64-encoded RSA private key. |
| `createdAt` | timestamp |  | The timestamp when the default key pair was created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `EnableAddOn`

- Enables or modifies an add-on for an Amazon Lightsail resource. For more information, see the [Amazon Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-configuring-automatic-snapshots).
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.EnableAddOn`
- CLI: `aws lightsail enable-add-on`
- boto3: `enable_add_on` (client `lightsail`)
- IAM actions: `lightsail:EnableAddOn`

Request (`EnableAddOnRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceName` | string | yes | pattern `^\w[\w\-]*\w$` | The name of the source resource for which to enable or modify the add-on. |
| `addOnRequest` | [AddOnRequest](shapes-2.md#addonrequest) | yes |  | An array of strings representing the add-on to enable or modify. |

Response (`EnableAddOnResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `operations` | list<[Operation](shapes-2.md#operation)> |  | An array of objects that describe the result of the action, such as the status of the request, the timestamp of the request, and the resources affected by the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `ExportSnapshot`

- Exports an Amazon Lightsail instance or block storage disk snapshot to Amazon Elastic Compute Cloud (Amazon EC2). This operation results in an export snapshot record that can be used with the `create cloud formation stack` operation to create new Amazon EC2 instances.<br>Exported instance snapshots appear in Amazon EC2 as Amazon Machine Images (AMIs), and the instance system disk appears as an Amazon Elastic Block Store (Amazon EBS) volume. Exported disk snapshots appear in Amazon EC2 as Amazon EBS volumes. Snapshots are exported to the same Amazon Web Services Region in Amazon EC2 as the source Lightsail snapshot.<br>The `export snapshot` operation supports tag-based access control via resource tags applied to the resource identified by `source snapshot name`. For more information, see the [Amazon Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-controlling-access-using-tags).<br>Note:<br>Use the `get instance snapshots` or `get disk snapshots` operations to get a list of snapshots that you can export to Amazon EC2.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.ExportSnapshot`
- CLI: `aws lightsail export-snapshot`
- boto3: `export_snapshot` (client `lightsail`)
- IAM actions: `lightsail:ExportSnapshot`

Request (`ExportSnapshotRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourceSnapshotName` | string | yes | pattern `^\w[\w\-]*\w$` | The name of the instance or disk snapshot to be exported to Amazon EC2. |

Response (`ExportSnapshotResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `operations` | list<[Operation](shapes-2.md#operation)> |  | An array of objects that describe the result of the action, such as the status of the request, the timestamp of the request, and the resources affected by the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `GetActiveNames`

- Returns the names of all active (not deleted) resources.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.GetActiveNames`
- CLI: `aws lightsail get-active-names`
- boto3: `get_active_names` (client `lightsail`)
- IAM actions: `lightsail:GetActiveNames`

Request (`GetActiveNamesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pageToken` | string | no |  | The token to advance to the next page of results from your request.<br>To get a page token, perform an initial `GetActiveNames` request. If your results are paginated, the response will return a next page token that you can specify as the page token in a subsequent request. |

Response (`GetActiveNamesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `activeNames` | list<string> |  | The list of active names returned by the get active names request. |
| `nextPageToken` | string |  | The token to advance to the next page of results from your request.<br>A next page token is not returned if there are no more results to display.<br>To get the next page of results, perform another `GetActiveNames` request and specify the next page token using the `pageToken` parameter. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `GetAlarms`

- Returns information about the configured alarms. Specify an alarm name in your request to return information about a specific alarm, or specify a monitored resource name to return information about all alarms for a specific resource.<br>An alarm is used to monitor a single metric for one of your resources. When a metric condition is met, the alarm can notify you by email, SMS text message, and a banner displayed on the Amazon Lightsail console. For more information, see [Alarms in Amazon Lightsail](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-alarms).
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.GetAlarms`
- CLI: `aws lightsail get-alarms`
- boto3: `get_alarms` (client `lightsail`)
- IAM actions: `lightsail:GetAlarms`

Request (`GetAlarmsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `alarmName` | string | no | pattern `^\w[\w\-]*\w$` | The name of the alarm.<br>Specify an alarm name to return information about a specific alarm. |
| `pageToken` | string | no |  | The token to advance to the next page of results from your request.<br>To get a page token, perform an initial `GetAlarms` request. If your results are paginated, the response will return a next page token that you can specify as the page token in a subsequent request. |
| `monitoredResourceName` | string | no | pattern `^\w[\w\-]*\w$` | The name of the Lightsail resource being monitored by the alarm.<br>Specify a monitored resource name to return information about all alarms for a specific resource. |

Response (`GetAlarmsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `alarms` | list<[Alarm](shapes-3.md#alarm)> |  | An array of objects that describe the alarms. |
| `nextPageToken` | string |  | The token to advance to the next page of results from your request.<br>A next page token is not returned if there are no more results to display.<br>To get the next page of results, perform another `GetAlarms` request and specify the next page token using the `pageToken` parameter. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `GetAutoSnapshots`

- Returns the available automatic snapshots for an instance or disk. For more information, see the [Amazon Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-configuring-automatic-snapshots).
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.GetAutoSnapshots`
- CLI: `aws lightsail get-auto-snapshots`
- boto3: `get_auto_snapshots` (client `lightsail`)
- IAM actions: `lightsail:GetAutoSnapshots`

Request (`GetAutoSnapshotsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceName` | string | yes | pattern `^\w[\w\-]*\w$` | The name of the source instance or disk from which to get automatic snapshot information. |

Response (`GetAutoSnapshotsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `resourceName` | string | pattern `^\w[\w\-]*\w$` | The name of the source instance or disk for the automatic snapshots. |
| `resourceType` | [ResourceType](shapes-2.md#resourcetype) |  | The resource type of the automatic snapshot. The possible values are `Instance`, and `Disk`. |
| `autoSnapshots` | list<[AutoSnapshotDetails](shapes-1.md#autosnapshotdetails)> |  | An array of objects that describe the automatic snapshots that are available for the specified source instance or disk. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `GetBlueprints`

- Returns the list of available instance images, or blueprints. You can use a blueprint to create a new instance already running a specific operating system, as well as a preinstalled app or development stack. The software each instance is running depends on the blueprint image you choose.<br>Note:<br>Use active blueprints when creating new instances. Inactive blueprints are listed to support customers with existing instances and are not necessarily available to create new instances. Blueprints are marked inactive when they become outdated due to operating system updates or new application releases.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.GetBlueprints`
- CLI: `aws lightsail get-blueprints`
- boto3: `get_blueprints` (client `lightsail`)
- IAM actions: `lightsail:GetBlueprints`

Request (`GetBlueprintsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `includeInactive` | boolean | no |  | A Boolean value that indicates whether to include inactive (unavailable) blueprints in the response of your request. |
| `pageToken` | string | no |  | The token to advance to the next page of results from your request.<br>To get a page token, perform an initial `GetBlueprints` request. If your results are paginated, the response will return a next page token that you can specify as the page token in a subsequent request. |
| `appCategory` | [AppCategory](shapes-1.md#appcategory) | no |  | Returns a list of blueprints that are specific to Lightsail for Research.<br>Important:<br>You must use this parameter to view Lightsail for Research blueprints. |

Response (`GetBlueprintsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `blueprints` | list<[Blueprint](shapes-1.md#blueprint)> |  | An array of key-value pairs that contains information about the available blueprints. |
| `nextPageToken` | string |  | The token to advance to the next page of results from your request.<br>A next page token is not returned if there are no more results to display.<br>To get the next page of results, perform another `GetBlueprints` request and specify the next page token using the `pageToken` parameter. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `GetBucketAccessKeys`

- Returns the existing access key IDs for the specified Amazon Lightsail bucket.<br>Important:<br>This action does not return the secret access key value of an access key. You can get a secret access key only when you create it from the response of the [CreateBucketAccessKey](https://docs.aws.amazon.com/lightsail/2016-11-28/api-reference/API_CreateBucketAccessKey.html) action. If you lose the secret access key, you must create a new access key.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.GetBucketAccessKeys`
- CLI: `aws lightsail get-bucket-access-keys`
- boto3: `get_bucket_access_keys` (client `lightsail`)
- IAM actions: `lightsail:GetBucketAccessKeys`

Request (`GetBucketAccessKeysRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucketName` | string | yes | length 3..54; pattern `^[a-z0-9][a-z0-9-]{1,52}[a-z0-9]$` | The name of the bucket for which to return access keys. |

Response (`GetBucketAccessKeysResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `accessKeys` | list<[AccessKey](shapes-2.md#accesskey)> |  | An object that describes the access keys for the specified bucket. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `GetBucketBundles`

- Returns the bundles that you can apply to a Amazon Lightsail bucket.<br>The bucket bundle specifies the monthly cost, storage quota, and data transfer quota for a bucket.<br>Use the [UpdateBucketBundle](https://docs.aws.amazon.com/lightsail/2016-11-28/api-reference/API_UpdateBucketBundle.html) action to update the bundle for a bucket.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.GetBucketBundles`
- CLI: `aws lightsail get-bucket-bundles`
- boto3: `get_bucket_bundles` (client `lightsail`)
- IAM actions: `lightsail:GetBucketBundles`

Request (`GetBucketBundlesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `includeInactive` | boolean | no |  | A Boolean value that indicates whether to include inactive (unavailable) bundles in the response of your request. |

Response (`GetBucketBundlesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `bundles` | list<[BucketBundle](shapes-1.md#bucketbundle)> |  | An object that describes bucket bundles. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `GetBucketMetricData`

- Returns the data points of a specific metric for an Amazon Lightsail bucket.<br>Metrics report the utilization of a bucket. View and collect metric data regularly to monitor the number of objects stored in a bucket (including object versions) and the storage space used by those objects.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.GetBucketMetricData`
- CLI: `aws lightsail get-bucket-metric-data`
- boto3: `get_bucket_metric_data` (client `lightsail`)
- IAM actions: `lightsail:GetBucketMetricData`

Request (`GetBucketMetricDataRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucketName` | string | yes | length 3..54; pattern `^[a-z0-9][a-z0-9-]{1,52}[a-z0-9]$` | The name of the bucket for which to get metric data. |
| `metricName` | [BucketMetricName](shapes-1.md#bucketmetricname) | yes |  | The metric for which you want to return information.<br>Valid bucket metric names are listed below, along with the most useful statistics to include in your request, and the published unit value.<br>Note:<br>These bucket metrics are reported once per day.<br>- `BucketSizeBytes` - The amount of data in bytes stored in a bucket. This value is calculated by summing the size of all objects in the bucket (including object versions), including the size of all parts for all incomplete multipart uploads to the bucket.<br>Statistics: The most useful statistic is `Maximum`.<br>Unit: The published unit is `Bytes`.<br>- `NumberOfObjects` - The total number of objects stored in a bucket. This value is calculated by counting all objects in the bucket (including object versions) and the total number of parts for all incomplete multipart uploads to the bucket.<br>Statistics: The most useful statistic is `Average`.<br>Unit: The published unit is `Count`. |
| `startTime` | timestamp | yes |  | The timestamp indicating the earliest data to be returned. |
| `endTime` | timestamp | yes |  | The timestamp indicating the latest data to be returned. |
| `period` | integer | yes | range 60..86400 | The granularity, in seconds, of the returned data points.<br>Note:<br>Bucket storage metrics are reported once per day. Therefore, you should specify a period of 86400 seconds, which is the number of seconds in a day. |
| `statistics` | list<[MetricStatistic](shapes-1.md#metricstatistic)> | yes |  | The statistic for the metric.<br>The following statistics are available:<br>- `Minimum` - The lowest value observed during the specified period. Use this value to determine low volumes of activity for your application.<br>- `Maximum` - The highest value observed during the specified period. Use this value to determine high volumes of activity for your application.<br>- `Sum` - The sum of all values submitted for the matching metric. You can use this statistic to determine the total volume of a metric.<br>- `Average` - The value of `Sum` / `SampleCount` during the specified period. By comparing this statistic with the `Minimum` and `Maximum` values, you can determine the full scope of a metric and how close the average use is to the `Minimum` and `Maximum` values. This comparison helps you to know when to increase or decrease your resources.<br>- `SampleCount` - The count, or number, of data points used for the statistical calculation. |
| `unit` | [MetricUnit](shapes-2.md#metricunit) | yes |  | The unit for the metric data request.<br>Valid units depend on the metric data being requested. For the valid units with each available metric, see the `metricName` parameter. |

Response (`GetBucketMetricDataResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `metricName` | [BucketMetricName](shapes-1.md#bucketmetricname) |  | The name of the metric returned. |
| `metricData` | list<[MetricDatapoint](shapes-2.md#metricdatapoint)> |  | An array of objects that describe the metric data returned. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `GetBuckets`

- Returns information about one or more Amazon Lightsail buckets. The information returned includes the synchronization status of the Amazon Simple Storage Service (Amazon S3) account-level block public access feature for your Lightsail buckets.<br>For more information about buckets, see [Buckets in Amazon Lightsail](https://docs.aws.amazon.com/lightsail/latest/userguide/buckets-in-amazon-lightsail) in the Amazon Lightsail Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.GetBuckets`
- CLI: `aws lightsail get-buckets`
- boto3: `get_buckets` (client `lightsail`)
- IAM actions: `lightsail:GetBuckets`

Request (`GetBucketsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucketName` | string | no | length 3..54; pattern `^[a-z0-9][a-z0-9-]{1,52}[a-z0-9]$` | The name of the bucket for which to return information.<br>When omitted, the response includes all of your buckets in the Amazon Web Services Region where the request is made. |
| `pageToken` | string | no |  | The token to advance to the next page of results from your request.<br>To get a page token, perform an initial `GetBuckets` request. If your results are paginated, the response will return a next page token that you can specify as the page token in a subsequent request. |
| `includeConnectedResources` | boolean | no |  | A Boolean value that indicates whether to include Lightsail instances that were given access to the bucket using the [SetResourceAccessForBucket](https://docs.aws.amazon.com/lightsail/2016-11-28/api-reference/API_SetResourceAccessForBucket.html) action. |
| `includeCors` | boolean | no |  | A Boolean value that indicates whether to include Lightsail bucket CORS configuration in the response. For more information, see [Configuring cross-origin resource sharing (CORS)](https://docs.aws.amazon.com/lightsail/latest/userguide/configure-cors.html).<br>Note:<br>This parameter is only supported when getting a single bucket with `bucketName` specified. The default value for this parameter is `False`. |

Response (`GetBucketsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `buckets` | list<[Bucket](shapes-2.md#bucket)> |  | An array of objects that describe buckets. |
| `nextPageToken` | string |  | The token to advance to the next page of results from your request.<br>A next page token is not returned if there are no more results to display.<br>To get the next page of results, perform another `GetBuckets` request and specify the next page token using the `pageToken` parameter. |
| `accountLevelBpaSync` | [AccountLevelBpaSync](shapes-1.md#accountlevelbpasync) |  | An object that describes the synchronization status of the Amazon S3 account-level block public access feature for your Lightsail buckets.<br>For more information about this feature and how it affects Lightsail buckets, see [Block public access for buckets in Amazon Lightsail](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-block-public-access-for-buckets). |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `GetBundles`

- Returns the bundles that you can apply to an Amazon Lightsail instance when you create it.<br>A bundle describes the specifications of an instance, such as the monthly cost, amount of memory, the number of vCPUs, amount of storage space, and monthly network data transfer quota.<br>Note:<br>Bundles are referred to as instance plans in the Lightsail console.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.GetBundles`
- CLI: `aws lightsail get-bundles`
- boto3: `get_bundles` (client `lightsail`)
- IAM actions: `lightsail:GetBundles`

Request (`GetBundlesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `includeInactive` | boolean | no |  | A Boolean value that indicates whether to include inactive (unavailable) bundles in the response of your request. |
| `pageToken` | string | no |  | The token to advance to the next page of results from your request.<br>To get a page token, perform an initial `GetBundles` request. If your results are paginated, the response will return a next page token that you can specify as the page token in a subsequent request. |
| `appCategory` | [AppCategory](shapes-1.md#appcategory) | no |  | Returns a list of bundles that are specific to Lightsail for Research.<br>Important:<br>You must use this parameter to view Lightsail for Research bundles. |

Response (`GetBundlesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `bundles` | list<[Bundle](shapes-1.md#bundle)> |  | An array of key-value pairs that contains information about the available bundles. |
| `nextPageToken` | string |  | The token to advance to the next page of results from your request.<br>A next page token is not returned if there are no more results to display.<br>To get the next page of results, perform another `GetBundles` request and specify the next page token using the `pageToken` parameter. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `GetCertificates`

- Returns information about one or more Amazon Lightsail SSL/TLS certificates.<br>Note:<br>To get a summary of a certificate, omit `includeCertificateDetails` from your request. The response will include only the certificate Amazon Resource Name (ARN), certificate name, domain name, and tags.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.GetCertificates`
- CLI: `aws lightsail get-certificates`
- boto3: `get_certificates` (client `lightsail`)
- IAM actions: `lightsail:GetCertificates`

Request (`GetCertificatesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `certificateStatuses` | list<[CertificateStatus](shapes-1.md#certificatestatus)> | no |  | The status of the certificates for which to return information.<br>For example, specify `ISSUED` to return only certificates with an `ISSUED` status.<br>When omitted, the response includes all of your certificates in the Amazon Web Services Region where the request is made, regardless of their current status. |
| `includeCertificateDetails` | boolean | no | model default `false` | Indicates whether to include detailed information about the certificates in the response.<br>When omitted, the response includes only the certificate names, Amazon Resource Names (ARNs), domain names, and tags. |
| `certificateName` | string | no |  | The name for the certificate for which to return information.<br>When omitted, the response includes all of your certificates in the Amazon Web Services Region where the request is made. |
| `pageToken` | string | no |  | The token to advance to the next page of results from your request.<br>To get a page token, perform an initial `GetCertificates` request. If your results are paginated, the response will return a next page token that you can specify as the page token in a subsequent request. |

Response (`GetCertificatesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `certificates` | list<[CertificateSummary](shapes-2.md#certificatesummary)> |  | An object that describes certificates. |
| `nextPageToken` | string |  | If `NextPageToken` is returned there are more results available. The value of `NextPageToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `GetCloudFormationStackRecords`

- Returns the CloudFormation stack record created as a result of the `create cloud formation stack` operation.<br>An AWS CloudFormation stack is used to create a new Amazon EC2 instance from an exported Lightsail snapshot.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.GetCloudFormationStackRecords`
- CLI: `aws lightsail get-cloud-formation-stack-records`
- boto3: `get_cloud_formation_stack_records` (client `lightsail`)
- IAM actions: `lightsail:GetCloudFormationStackRecords`

Request (`GetCloudFormationStackRecordsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pageToken` | string | no |  | The token to advance to the next page of results from your request.<br>To get a page token, perform an initial `GetClouFormationStackRecords` request. If your results are paginated, the response will return a next page token that you can specify as the page token in a subsequent request. |

Response (`GetCloudFormationStackRecordsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `cloudFormationStackRecords` | list<[CloudFormationStackRecord](shapes-2.md#cloudformationstackrecord)> |  | A list of objects describing the CloudFormation stack records. |
| `nextPageToken` | string |  | The token to advance to the next page of results from your request.<br>A next page token is not returned if there are no more results to display.<br>To get the next page of results, perform another `GetCloudFormationStackRecords` request and specify the next page token using the `pageToken` parameter. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `GetContactMethods`

- Returns information about the configured contact methods. Specify a protocol in your request to return information about a specific contact method.<br>A contact method is used to send you notifications about your Amazon Lightsail resources. You can add one email address and one mobile phone number contact method in each Amazon Web Services Region. However, SMS text messaging is not supported in some Amazon Web Services Regions, and SMS text messages cannot be sent to some countries/regions. For more information, see [Notifications in Amazon Lightsail](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-notifications).
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.GetContactMethods`
- CLI: `aws lightsail get-contact-methods`
- boto3: `get_contact_methods` (client `lightsail`)
- IAM actions: `lightsail:GetContactMethods`

Request (`GetContactMethodsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `protocols` | list<[ContactProtocol](shapes-1.md#contactprotocol)> | no |  | The protocols used to send notifications, such as `Email`, or `SMS` (text messaging).<br>Specify a protocol in your request to return information about a specific contact method protocol. |

Response (`GetContactMethodsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `contactMethods` | list<[ContactMethod](shapes-2.md#contactmethod)> |  | An array of objects that describe the contact methods. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `GetContainerAPIMetadata`

- Returns information about Amazon Lightsail containers, such as the current version of the Lightsail Control (lightsailctl) plugin.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.GetContainerAPIMetadata`
- CLI: `aws lightsail get-container-api-metadata`
- boto3: `get_container_api_metadata` (client `lightsail`)
- IAM actions: `lightsail:GetContainerAPIMetadata`

Request (`GetContainerAPIMetadataRequest`):

(no members)

Response (`GetContainerAPIMetadataResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `metadata` | list<map<string, string>> |  | Metadata about Lightsail containers, such as the current version of the Lightsail Control (lightsailctl) plugin. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `GetContainerImages`

- Returns the container images that are registered to your Amazon Lightsail container service.<br>Note:<br>If you created a deployment on your Lightsail container service that uses container images from a public registry like Docker Hub, those images are not returned as part of this action. Those images are not registered to your Lightsail container service.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.GetContainerImages`
- CLI: `aws lightsail get-container-images`
- boto3: `get_container_images` (client `lightsail`)
- IAM actions: `lightsail:GetContainerImages`

Request (`GetContainerImagesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceName` | string | yes | length 1..63; pattern `^[a-z0-9]{1,2}\|[a-z0-9][a-z0-9-]+[a-z0-9]$` | The name of the container service for which to return registered container images. |

Response (`GetContainerImagesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `containerImages` | list<[ContainerImage](shapes-1.md#containerimage)> |  | An array of objects that describe container images that are registered to the container service. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `GetContainerLog`

- Returns the log events of a container of your Amazon Lightsail container service.<br>If your container service has more than one node (i.e., a scale greater than 1), then the log events that are returned for the specified container are merged from all nodes on your container service.<br>Note:<br>Container logs are retained for a certain amount of time. For more information, see [Amazon Lightsail endpoints and quotas](https://docs.aws.amazon.com/general/latest/gr/lightsail.html) in the Amazon Web Services General Reference.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.GetContainerLog`
- CLI: `aws lightsail get-container-log`
- boto3: `get_container_log` (client `lightsail`)
- IAM actions: `lightsail:GetContainerLog`

Request (`GetContainerLogRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceName` | string | yes | length 1..63; pattern `^[a-z0-9]{1,2}\|[a-z0-9][a-z0-9-]+[a-z0-9]$` | The name of the container service for which to get a container log. |
| `containerName` | string | yes |  | The name of the container that is either running or previously ran on the container service for which to return a log. |
| `startTime` | timestamp | no |  | The start of the time interval for which to get log data.<br>Constraints:<br>- Specified in Coordinated Universal Time (UTC).<br>- Specified in the Unix time format.<br>For example, if you wish to use a start time of October 1, 2018, at 8 PM UTC, specify `1538424000` as the start time.<br>You can convert a human-friendly time to Unix time format using a converter like [Epoch converter](https://www.epochconverter.com/). |
| `endTime` | timestamp | no |  | The end of the time interval for which to get log data.<br>Constraints:<br>- Specified in Coordinated Universal Time (UTC).<br>- Specified in the Unix time format.<br>For example, if you wish to use an end time of October 1, 2018, at 9 PM UTC, specify `1538427600` as the end time.<br>You can convert a human-friendly time to Unix time format using a converter like [Epoch converter](https://www.epochconverter.com/). |
| `filterPattern` | string | no |  | The pattern to use to filter the returned log events to a specific term.<br>The following are a few examples of filter patterns that you can specify:<br>- To return all log events, specify a filter pattern of `""`.<br>- To exclude log events that contain the `ERROR` term, and return all other log events, specify a filter pattern of `"-ERROR"`.<br>- To return log events that contain the `ERROR` term, specify a filter pattern of `"ERROR"`.<br>- To return log events that contain both the `ERROR` and `Exception` terms, specify a filter pattern of `"ERROR Exception"`.<br>- To return log events that contain the `ERROR` or the `Exception` term, specify a filter pattern of `"?ERROR ?Exception"`. |
| `pageToken` | string | no |  | The token to advance to the next page of results from your request.<br>To get a page token, perform an initial `GetContainerLog` request. If your results are paginated, the response will return a next page token that you can specify as the page token in a subsequent request. |

Response (`GetContainerLogResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `logEvents` | list<[ContainerServiceLogEvent](shapes-1.md#containerservicelogevent)> |  | An array of objects that describe the log events of a container. |
| `nextPageToken` | string |  | The token to advance to the next page of results from your request.<br>A next page token is not returned if there are no more results to display.<br>To get the next page of results, perform another `GetContainerLog` request and specify the next page token using the `pageToken` parameter. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `GetContainerServiceDeployments`

- Returns the deployments for your Amazon Lightsail container service<br>A deployment specifies the settings, such as the ports and launch command, of containers that are deployed to your container service.<br>The deployments are ordered by version in ascending order. The newest version is listed at the top of the response.<br>Note:<br>A set number of deployments are kept before the oldest one is replaced with the newest one. For more information, see [Amazon Lightsail endpoints and quotas](https://docs.aws.amazon.com/general/latest/gr/lightsail.html) in the Amazon Web Services General Reference.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.GetContainerServiceDeployments`
- CLI: `aws lightsail get-container-service-deployments`
- boto3: `get_container_service_deployments` (client `lightsail`)
- IAM actions: `lightsail:GetContainerServiceDeployments`

Request (`GetContainerServiceDeploymentsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceName` | string | yes | length 1..63; pattern `^[a-z0-9]{1,2}\|[a-z0-9][a-z0-9-]+[a-z0-9]$` | The name of the container service for which to return deployments. |

Response (`GetContainerServiceDeploymentsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `deployments` | list<[ContainerServiceDeployment](shapes-1.md#containerservicedeployment)> |  | An array of objects that describe deployments for a container service. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `GetContainerServiceMetricData`

- Returns the data points of a specific metric of your Amazon Lightsail container service.<br>Metrics report the utilization of your resources. Monitor and collect metric data regularly to maintain the reliability, availability, and performance of your resources.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.GetContainerServiceMetricData`
- CLI: `aws lightsail get-container-service-metric-data`
- boto3: `get_container_service_metric_data` (client `lightsail`)
- IAM actions: `lightsail:GetContainerServiceMetricData`

Request (`GetContainerServiceMetricDataRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceName` | string | yes | length 1..63; pattern `^[a-z0-9]{1,2}\|[a-z0-9][a-z0-9-]+[a-z0-9]$` | The name of the container service for which to get metric data. |
| `metricName` | [ContainerServiceMetricName](shapes-1.md#containerservicemetricname) | yes |  | The metric for which you want to return information.<br>Valid container service metric names are listed below, along with the most useful statistics to include in your request, and the published unit value.<br>- `CPUUtilization` - The average percentage of compute units that are currently in use across all nodes of the container service. This metric identifies the processing power required to run containers on each node of the container service.<br>Statistics: The most useful statistics are `Maximum` and `Average`.<br>Unit: The published unit is `Percent`.<br>- `MemoryUtilization` - The average percentage of available memory that is currently in use across all nodes of the container service. This metric identifies the memory required to run containers on each node of the container service.<br>Statistics: The most useful statistics are `Maximum` and `Average`.<br>Unit: The published unit is `Percent`. |
| `startTime` | timestamp | yes |  | The start time of the time period. |
| `endTime` | timestamp | yes |  | The end time of the time period. |
| `period` | integer | yes | range 60..86400 | The granularity, in seconds, of the returned data points.<br>All container service metric data is available in 5-minute (300 seconds) granularity. |
| `statistics` | list<[MetricStatistic](shapes-1.md#metricstatistic)> | yes |  | The statistic for the metric.<br>The following statistics are available:<br>- `Minimum` - The lowest value observed during the specified period. Use this value to determine low volumes of activity for your application.<br>- `Maximum` - The highest value observed during the specified period. Use this value to determine high volumes of activity for your application.<br>- `Sum` - All values submitted for the matching metric added together. You can use this statistic to determine the total volume of a metric.<br>- `Average` - The value of `Sum` / `SampleCount` during the specified period. By comparing this statistic with the `Minimum` and `Maximum` values, you can determine the full scope of a metric and how close the average use is to the `Minimum` and `Maximum` values. This comparison helps you to know when to increase or decrease your resources.<br>- `SampleCount` - The count, or number, of data points used for the statistical calculation. |

Response (`GetContainerServiceMetricDataResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `metricName` | [ContainerServiceMetricName](shapes-1.md#containerservicemetricname) |  | The name of the metric returned. |
| `metricData` | list<[MetricDatapoint](shapes-2.md#metricdatapoint)> |  | An array of objects that describe the metric data returned. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `GetContainerServicePowers`

- Returns the list of powers that can be specified for your Amazon Lightsail container services.<br>The power specifies the amount of memory, the number of vCPUs, and the base price of the container service.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.GetContainerServicePowers`
- CLI: `aws lightsail get-container-service-powers`
- boto3: `get_container_service_powers` (client `lightsail`)
- IAM actions: `lightsail:GetContainerServicePowers`

Request (`GetContainerServicePowersRequest`):

(no members)

Response (`GetContainerServicePowersResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `powers` | list<[ContainerServicePower](shapes-1.md#containerservicepower)> |  | An array of objects that describe the powers that can be specified for a container service. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `GetContainerServices`

- Returns information about one or more of your Amazon Lightsail container services.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.GetContainerServices`
- CLI: `aws lightsail get-container-services`
- boto3: `get_container_services` (client `lightsail`)
- IAM actions: `lightsail:GetContainerServices`

Request (`GetContainerServicesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceName` | string | no | length 1..63; pattern `^[a-z0-9]{1,2}\|[a-z0-9][a-z0-9-]+[a-z0-9]$` | The name of the container service for which to return information.<br>When omitted, the response includes all of your container services in the Amazon Web Services Region where the request is made. |

Response (`ContainerServicesListResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `containerServices` | list<[ContainerService](shapes-2.md#containerservice)> |  | An array of objects that describe one or more container services. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `GetCostEstimate`

- Retrieves information about the cost estimate for a specified resource. A cost estimate will not generate for a resource that has been deleted.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.GetCostEstimate`
- CLI: `aws lightsail get-cost-estimate`
- boto3: `get_cost_estimate` (client `lightsail`)
- IAM actions: `lightsail:GetCostEstimate`

Request (`GetCostEstimateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceName` | string | yes | pattern `^\w[\w\-]*\w$` | The resource name. |
| `startTime` | timestamp | yes |  | The cost estimate start time.<br>Constraints:<br>- Specified in Coordinated Universal Time (UTC).<br>- Specified in the Unix time format.<br>For example, if you want to use a start time of October 1, 2018, at 8 PM UTC, specify `1538424000` as the start time.<br>You can convert a human-friendly time to Unix time format using a converter like [Epoch converter](https://www.epochconverter.com/). |
| `endTime` | timestamp | yes |  | The cost estimate end time.<br>Constraints:<br>- Specified in Coordinated Universal Time (UTC).<br>- Specified in the Unix time format.<br>For example, if you want to use an end time of October 1, 2018, at 9 PM UTC, specify `1538427600` as the end time.<br>You can convert a human-friendly time to Unix time format using a converter like [Epoch converter](https://www.epochconverter.com/). |

Response (`GetCostEstimateResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `resourcesBudgetEstimate` | list<[ResourceBudgetEstimate](shapes-3.md#resourcebudgetestimate)> |  | Returns the estimate's forecasted cost or usage. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `GetDisk`

- Returns information about a specific block storage disk.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.GetDisk`
- CLI: `aws lightsail get-disk`
- boto3: `get_disk` (client `lightsail`)
- IAM actions: `lightsail:GetDisk`

Request (`GetDiskRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `diskName` | string | yes | pattern `^\w[\w\-]*\w$` | The name of the disk (`my-disk`). |

Response (`GetDiskResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `disk` | [Disk](shapes-2.md#disk) |  | An object containing information about the disk. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `GetDiskSnapshot`

- Returns information about a specific block storage disk snapshot.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.GetDiskSnapshot`
- CLI: `aws lightsail get-disk-snapshot`
- boto3: `get_disk_snapshot` (client `lightsail`)
- IAM actions: `lightsail:GetDiskSnapshot`

Request (`GetDiskSnapshotRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `diskSnapshotName` | string | yes | pattern `^\w[\w\-]*\w$` | The name of the disk snapshot (`my-disk-snapshot`). |

Response (`GetDiskSnapshotResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `diskSnapshot` | [DiskSnapshot](shapes-2.md#disksnapshot) |  | An object containing information about the disk snapshot. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `GetDiskSnapshots`

- Returns information about all block storage disk snapshots in your AWS account and region.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.GetDiskSnapshots`
- CLI: `aws lightsail get-disk-snapshots`
- boto3: `get_disk_snapshots` (client `lightsail`)
- IAM actions: `lightsail:GetDiskSnapshots`

Request (`GetDiskSnapshotsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pageToken` | string | no |  | The token to advance to the next page of results from your request.<br>To get a page token, perform an initial `GetDiskSnapshots` request. If your results are paginated, the response will return a next page token that you can specify as the page token in a subsequent request. |

Response (`GetDiskSnapshotsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `diskSnapshots` | list<[DiskSnapshot](shapes-2.md#disksnapshot)> |  | An array of objects containing information about all block storage disk snapshots. |
| `nextPageToken` | string |  | The token to advance to the next page of results from your request.<br>A next page token is not returned if there are no more results to display.<br>To get the next page of results, perform another `GetDiskSnapshots` request and specify the next page token using the `pageToken` parameter. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `GetDisks`

- Returns information about all block storage disks in your AWS account and region.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.GetDisks`
- CLI: `aws lightsail get-disks`
- boto3: `get_disks` (client `lightsail`)
- IAM actions: `lightsail:GetDisks`

Request (`GetDisksRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pageToken` | string | no |  | The token to advance to the next page of results from your request.<br>To get a page token, perform an initial `GetDisks` request. If your results are paginated, the response will return a next page token that you can specify as the page token in a subsequent request. |

Response (`GetDisksResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `disks` | list<[Disk](shapes-2.md#disk)> |  | An array of objects containing information about all block storage disks. |
| `nextPageToken` | string |  | The token to advance to the next page of results from your request.<br>A next page token is not returned if there are no more results to display.<br>To get the next page of results, perform another `GetDisks` request and specify the next page token using the `pageToken` parameter. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `GetDistributionBundles`

- Returns the bundles that can be applied to your Amazon Lightsail content delivery network (CDN) distributions.<br>A distribution bundle specifies the monthly network transfer quota and monthly cost of your distribution.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.GetDistributionBundles`
- CLI: `aws lightsail get-distribution-bundles`
- boto3: `get_distribution_bundles` (client `lightsail`)
- IAM actions: `lightsail:GetDistributionBundles`

Request (`GetDistributionBundlesRequest`):

(no members)

Response (`GetDistributionBundlesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `bundles` | list<[DistributionBundle](shapes-1.md#distributionbundle)> |  | An object that describes a distribution bundle. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `GetDistributionLatestCacheReset`

- Returns the timestamp and status of the last cache reset of a specific Amazon Lightsail content delivery network (CDN) distribution.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.GetDistributionLatestCacheReset`
- CLI: `aws lightsail get-distribution-latest-cache-reset`
- boto3: `get_distribution_latest_cache_reset` (client `lightsail`)
- IAM actions: `lightsail:GetDistributionLatestCacheReset`

Request (`GetDistributionLatestCacheResetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `distributionName` | string | no | pattern `^\w[\w\-]*\w$` | The name of the distribution for which to return the timestamp of the last cache reset.<br>Use the `GetDistributions` action to get a list of distribution names that you can specify.<br>When omitted, the response includes the latest cache reset timestamp of all your distributions. |

Response (`GetDistributionLatestCacheResetResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `status` | string |  | The status of the last cache reset. |
| `createTime` | timestamp |  | The timestamp of the last cache reset (`1479734909.17`) in Unix time format. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `GetDistributionMetricData`

- Returns the data points of a specific metric for an Amazon Lightsail content delivery network (CDN) distribution.<br>Metrics report the utilization of your resources, and the error counts generated by them. Monitor and collect metric data regularly to maintain the reliability, availability, and performance of your resources.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.GetDistributionMetricData`
- CLI: `aws lightsail get-distribution-metric-data`
- boto3: `get_distribution_metric_data` (client `lightsail`)
- IAM actions: `lightsail:GetDistributionMetricData`

Request (`GetDistributionMetricDataRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `distributionName` | string | yes | pattern `^\w[\w\-]*\w$` | The name of the distribution for which to get metric data.<br>Use the `GetDistributions` action to get a list of distribution names that you can specify. |
| `metricName` | [DistributionMetricName](shapes-1.md#distributionmetricname) | yes |  | The metric for which you want to return information.<br>Valid distribution metric names are listed below, along with the most useful `statistics` to include in your request, and the published `unit` value.<br>- `Requests` - The total number of viewer requests received by your Lightsail distribution, for all HTTP methods, and for both HTTP and HTTPS requests.<br>`Statistics`: The most useful statistic is `Sum`.<br>`Unit`: The published unit is `None`.<br>- `BytesDownloaded` - The number of bytes downloaded by viewers for GET, HEAD, and OPTIONS requests.<br>`Statistics`: The most useful statistic is `Sum`.<br>`Unit`: The published unit is `None`.<br>- `BytesUploaded` - The number of bytes uploaded to your origin by your Lightsail distribution, using POST and PUT requests.<br>`Statistics`: The most useful statistic is `Sum`.<br>`Unit`: The published unit is `None`.<br>- `TotalErrorRate` - The percentage of all viewer requests for which the response's HTTP status code was 4xx or 5xx.<br>`Statistics`: The most useful statistic is `Average`.<br>`Unit`: The published unit is `Percent`.<br>- `4xxErrorRate` - The percentage of all viewer requests for which the response's HTTP status cod was 4xx. In these cases, the client or client viewer may have made an error. For example, a status code of 404 (Not Found) means that the client requested an object that could not be found.<br>`Statistics`: The most useful statistic is `Average`.<br>`Unit`: The published unit is `Percent`.<br>- `5xxErrorRate` - The percentage of all viewer requests for which the response's HTTP status code was 5xx. In these cases, the origin server did not satisfy the requests. For example, a status code of 503 (Service Unavailable) means that the origin server is currently unavailable.<br>`Statistics`: The most useful statistic is `Average`.<br>`Unit`: The published unit is `Percent`.<br>- `WafAllowedRequests` - The number of viewer requests that Web Application Firewall (WAF) allowed. This metric is available only when WAF is enabled for the distribution.<br>`Statistics`: The most useful statistic is `Sum`.<br>`Unit`: The published unit is `None`.<br>- `WafBlockedRequests` - The number of viewer requests that WAF blocked. This metric is available only when WAF is enabled for the distribution.<br>`Statistics`: The most useful statistic is `Sum`.<br>`Unit`: The published unit is `None`. |
| `startTime` | timestamp | yes |  | The start of the time interval for which to get metric data.<br>Constraints:<br>- Specified in Coordinated Universal Time (UTC).<br>- Specified in the Unix time format.<br>For example, if you wish to use a start time of October 1, 2018, at 8 PM UTC, specify `1538424000` as the start time.<br>You can convert a human-friendly time to Unix time format using a converter like [Epoch converter](https://www.epochconverter.com/). |
| `endTime` | timestamp | yes |  | The end of the time interval for which to get metric data.<br>Constraints:<br>- Specified in Coordinated Universal Time (UTC).<br>- Specified in the Unix time format.<br>For example, if you wish to use an end time of October 1, 2018, at 9 PM UTC, specify `1538427600` as the end time.<br>You can convert a human-friendly time to Unix time format using a converter like [Epoch converter](https://www.epochconverter.com/). |
| `period` | integer | yes | range 60..86400 | The granularity, in seconds, for the metric data points that will be returned. |
| `unit` | [MetricUnit](shapes-2.md#metricunit) | yes |  | The unit for the metric data request.<br>Valid units depend on the metric data being requested. For the valid units with each available metric, see the `metricName` parameter. |
| `statistics` | list<[MetricStatistic](shapes-1.md#metricstatistic)> | yes |  | The statistic for the metric.<br>The following statistics are available:<br>- `Minimum` - The lowest value observed during the specified period. Use this value to determine low volumes of activity for your application.<br>- `Maximum` - The highest value observed during the specified period. Use this value to determine high volumes of activity for your application.<br>- `Sum` - All values submitted for the matching metric added together. You can use this statistic to determine the total volume of a metric.<br>- `Average` - The value of Sum / SampleCount during the specified period. By comparing this statistic with the Minimum and Maximum values, you can determine the full scope of a metric and how close the average use is to the Minimum and Maximum values. This comparison helps you to know when to increase or decrease your resources.<br>- `SampleCount` - The count, or number, of data points used for the statistical calculation. |

Response (`GetDistributionMetricDataResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `metricName` | [DistributionMetricName](shapes-1.md#distributionmetricname) |  | The name of the metric returned. |
| `metricData` | list<[MetricDatapoint](shapes-2.md#metricdatapoint)> |  | An array of objects that describe the metric data returned. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `GetDistributions`

- Returns information about one or more of your Amazon Lightsail content delivery network (CDN) distributions.<br>Note:<br>The `defaultRootObject` and `customErrorResponses` values are returned only when you specify `distributionName` to retrieve a single distribution. When you call `GetDistributions` without a distribution name to list all distributions, these two fields aren't included in the response.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.GetDistributions`
- CLI: `aws lightsail get-distributions`
- boto3: `get_distributions` (client `lightsail`)
- IAM actions: `lightsail:GetDistributions`

Request (`GetDistributionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `distributionName` | string | no | pattern `^\w[\w\-]*\w$` | The name of the distribution for which to return information.<br>When omitted, the response includes all of your distributions in the Amazon Web Services Region where the request is made. |
| `pageToken` | string | no |  | The token to advance to the next page of results from your request.<br>To get a page token, perform an initial `GetDistributions` request. If your results are paginated, the response will return a next page token that you can specify as the page token in a subsequent request. |

Response (`GetDistributionsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `distributions` | list<[LightsailDistribution](shapes-3.md#lightsaildistribution)> |  | An array of objects that describe your distributions. |
| `nextPageToken` | string |  | The token to advance to the next page of results from your request.<br>A next page token is not returned if there are no more results to display.<br>To get the next page of results, perform another `GetDistributions` request and specify the next page token using the `pageToken` parameter. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `GetDomain`

- Returns information about a specific domain recordset.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.GetDomain`
- CLI: `aws lightsail get-domain`
- boto3: `get_domain` (client `lightsail`)
- IAM actions: `lightsail:GetDomain`

Request (`GetDomainRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainName` | string | yes |  | The domain name for which your want to return information about. |

Response (`GetDomainResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `domain` | [Domain](shapes-2.md#domain) |  | An array of key-value pairs containing information about your get domain request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `GetDomains`

- Returns a list of all domains in the user's account.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.GetDomains`
- CLI: `aws lightsail get-domains`
- boto3: `get_domains` (client `lightsail`)
- IAM actions: `lightsail:GetDomains`

Request (`GetDomainsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pageToken` | string | no |  | The token to advance to the next page of results from your request.<br>To get a page token, perform an initial `GetDomains` request. If your results are paginated, the response will return a next page token that you can specify as the page token in a subsequent request. |

Response (`GetDomainsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `domains` | list<[Domain](shapes-2.md#domain)> |  | An array of key-value pairs containing information about each of the domain entries in the user's account. |
| `nextPageToken` | string |  | The token to advance to the next page of results from your request.<br>A next page token is not returned if there are no more results to display.<br>To get the next page of results, perform another `GetDomains` request and specify the next page token using the `pageToken` parameter. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `GetExportSnapshotRecords`

- Returns all export snapshot records created as a result of the `export snapshot` operation.<br>An export snapshot record can be used to create a new Amazon EC2 instance and its related resources with the [CreateCloudFormationStack](https://docs.aws.amazon.com/lightsail/2016-11-28/api-reference/API_CreateCloudFormationStack.html) action.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.GetExportSnapshotRecords`
- CLI: `aws lightsail get-export-snapshot-records`
- boto3: `get_export_snapshot_records` (client `lightsail`)
- IAM actions: `lightsail:GetExportSnapshotRecords`

Request (`GetExportSnapshotRecordsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pageToken` | string | no |  | The token to advance to the next page of results from your request.<br>To get a page token, perform an initial `GetExportSnapshotRecords` request. If your results are paginated, the response will return a next page token that you can specify as the page token in a subsequent request. |

Response (`GetExportSnapshotRecordsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `exportSnapshotRecords` | list<[ExportSnapshotRecord](shapes-2.md#exportsnapshotrecord)> |  | A list of objects describing the export snapshot records. |
| `nextPageToken` | string |  | The token to advance to the next page of results from your request.<br>A next page token is not returned if there are no more results to display.<br>To get the next page of results, perform another `GetExportSnapshotRecords` request and specify the next page token using the `pageToken` parameter. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `GetInstance`

- Returns information about a specific Amazon Lightsail instance, which is a virtual private server.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.GetInstance`
- CLI: `aws lightsail get-instance`
- boto3: `get_instance` (client `lightsail`)
- IAM actions: `lightsail:GetInstance`

Request (`GetInstanceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `instanceName` | string | yes | pattern `^\w[\w\-]*\w$` | The name of the instance. |
| `includeHealthStatus` | boolean | no |  | Specifies whether to include the instance health status checks in the response of your request.<br>When set to `true`, the response includes the `instanceStatus` and `systemStatus` of the instance. When omitted or set to `false`, the response doesn't include them. |

Response (`GetInstanceResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `instance` | [Instance](shapes-2.md#instance) |  | An array of key-value pairs containing information about the specified instance. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `GetInstanceAccessDetails`

- Returns temporary SSH keys you can use to connect to a specific virtual private server, or instance.<br>The `get instance access details` operation supports tag-based access control via resource tags applied to the resource identified by `instance name`. For more information, see the [Amazon Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-controlling-access-using-tags).
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.GetInstanceAccessDetails`
- CLI: `aws lightsail get-instance-access-details`
- boto3: `get_instance_access_details` (client `lightsail`)
- IAM actions: `lightsail:GetInstanceAccessDetails`

Request (`GetInstanceAccessDetailsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `instanceName` | string | yes | pattern `^\w[\w\-]*\w$` | The name of the instance to access. |
| `protocol` | [InstanceAccessProtocol](shapes-1.md#instanceaccessprotocol) | no |  | The protocol to use to connect to your instance. Defaults to `ssh`. |

Response (`GetInstanceAccessDetailsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `accessDetails` | [InstanceAccessDetails](shapes-2.md#instanceaccessdetails) |  | An array of key-value pairs containing information about a get instance access request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `GetInstanceMetricData`

- Returns the data points for the specified Amazon Lightsail instance metric, given an instance name.<br>Metrics report the utilization of your resources, and the error counts generated by them. Monitor and collect metric data regularly to maintain the reliability, availability, and performance of your resources.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.GetInstanceMetricData`
- CLI: `aws lightsail get-instance-metric-data`
- boto3: `get_instance_metric_data` (client `lightsail`)
- IAM actions: `lightsail:GetInstanceMetricData`

Request (`GetInstanceMetricDataRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `instanceName` | string | yes | pattern `^\w[\w\-]*\w$` | The name of the instance for which you want to get metrics data. |
| `metricName` | [InstanceMetricName](shapes-1.md#instancemetricname) | yes |  | The metric for which you want to return information.<br>Valid instance metric names are listed below, along with the most useful `statistics` to include in your request, and the published `unit` value.<br>- `BurstCapacityPercentage` - The percentage of CPU performance available for your instance to burst above its baseline. Your instance continuously accrues and consumes burst capacity. Burst capacity stops accruing when your instance's `BurstCapacityPercentage` reaches 100%. For more information, see [Viewing instance burst capacity in Amazon Lightsail](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-viewing-instance-burst-capacity).<br>`Statistics`: The most useful statistics are `Maximum` and `Average`.<br>`Unit`: The published unit is `Percent`.<br>- `BurstCapacityTime` - The available amount of time for your instance to burst at 100% CPU utilization. Your instance continuously accrues and consumes burst capacity. Burst capacity time stops accruing when your instance's `BurstCapacityPercentage` metric reaches 100%.<br>Burst capacity time is consumed at the full rate only when your instance operates at 100% CPU utilization. For example, if your instance operates at 50% CPU utilization in the burstable zone for a 5-minute period, then it consumes CPU burst capacity minutes at a 50% rate in that period. Your instance consumed 2 minutes and 30 seconds of CPU burst capacity minutes in the 5-minute period. For more information, see [Viewing instance burst capacity in Amazon Lightsail](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-viewing-instance-burst-capacity).<br>`Statistics`: The most useful statistics are `Maximum` and `Average`.<br>`Unit`: The published unit is `Seconds`.<br>- `CPUUtilization` - The percentage of allocated compute units that are currently in use on the instance. This metric identifies the processing power to run the applications on the instance. Tools in your operating system can show a lower percentage than Lightsail when the instance is not allocated a full processor core.<br>`Statistics`: The most useful statistics are `Maximum` and `Average`.<br>`Unit`: The published unit is `Percent`.<br>- `NetworkIn` - The number of bytes received on all network interfaces by the instance. This metric identifies the volume of incoming network traffic to the instance. The number reported is the number of bytes received during the period. Because this metric is reported in 5-minute intervals, divide the reported number by 300 to find Bytes/second.<br>`Statistics`: The most useful statistic is `Sum`.<br>`Unit`: The published unit is `Bytes`.<br>- `NetworkOut` - The number of bytes sent out on all network interfaces by the instance. This metric identifies the volume of outgoing network traffic from the instance. The number reported is the number of bytes sent during the period. Because this metric is reported in 5-minute intervals, divide the reported number by 300 to find Bytes/second.<br>`Statistics`: The most useful statistic is `Sum`.<br>`Unit`: The published unit is `Bytes`.<br>- `StatusCheckFailed` - Reports whether the instance passed or failed both the instance status check and the system status check. This metric can be either 0 (passed) or 1 (failed). This metric data is available in 1-minute (60 seconds) granularity.<br>`Statistics`: The most useful statistic is `Sum`.<br>`Unit`: The published unit is `Count`.<br>- `StatusCheckFailed_Instance` - Reports whether the instance passed or failed the instance status check. This metric can be either 0 (passed) or 1 (failed). This metric data is available in 1-minute (60 seconds) granularity.<br>`Statistics`: The most useful statistic is `Sum`.<br>`Unit`: The published unit is `Count`.<br>- `StatusCheckFailed_System` - Reports whether the instance passed or failed the system status check. This metric can be either 0 (passed) or 1 (failed). This metric data is available in 1-minute (60 seconds) granularity.<br>`Statistics`: The most useful statistic is `Sum`.<br>`Unit`: The published unit is `Count`.<br>- `MetadataNoToken` - Reports the number of times that the instance metadata service was successfully accessed without a token. This metric determines if there are any processes accessing instance metadata by using Instance Metadata Service Version 1, which doesn't use a token. If all requests use token-backed sessions, such as Instance Metadata Service Version 2, then the value is 0.<br>`Statistics`: The most useful statistic is `Sum`.<br>`Unit`: The published unit is `Count`.<br>- `DiskReadOps` - The number of read operations completed on the system disk of the instance during the period. This metric doesn't include activity on additional disks that you attach to the instance.<br>`Statistics`: The most useful statistic is `Sum`.<br>`Unit`: The published unit is `Count`.<br>- `DiskWriteOps` - The number of write operations completed on the system disk of the instance during the period. This metric doesn't include activity on additional disks that you attach to the instance.<br>`Statistics`: The most useful statistic is `Sum`.<br>`Unit`: The published unit is `Count`.<br>- `DiskReadBytes` - The number of bytes read from the system disk of the instance during the period. This metric doesn't include activity on additional disks that you attach to the instance.<br>`Statistics`: The most useful statistic is `Sum`.<br>`Unit`: The published unit is `Bytes`.<br>- `DiskWriteBytes` - The number of bytes written to the system disk of the instance during the period. This metric doesn't include activity on additional disks that you attach to the instance.<br>`Statistics`: The most useful statistic is `Sum`.<br>`Unit`: The published unit is `Bytes`.<br>- `DiskTotalReadTime` - The total number of seconds spent by all read operations that completed on the system disk of the instance during the period. This metric doesn't include activity on additional disks that you attach to the instance.<br>`Statistics`: The most useful statistic is `Average`.<br>`Unit`: The published unit is `Seconds`.<br>- `DiskTotalWriteTime` - The total number of seconds spent by all write operations that completed on the system disk of the instance during the period. This metric doesn't include activity on additional disks that you attach to the instance.<br>`Statistics`: The most useful statistic is `Average`.<br>`Unit`: The published unit is `Seconds`.<br>- `DiskQueueLength` - The number of read and write requests that are waiting to access the system disk of the instance. This metric doesn't include activity on additional disks that you attach to the instance.<br>`Statistics`: The most useful statistic is `Average`.<br>`Unit`: The published unit is `Count`.<br>For more information about system disk performance metrics, see [View system disk performance metrics for your Lightsail instance](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-viewing-instance-disk-performance-metrics). |
| `period` | integer | yes | range 60..86400 | The granularity, in seconds, of the returned data points.<br>The `StatusCheckFailed`, `StatusCheckFailed_Instance`, and `StatusCheckFailed_System` instance metric data is available in 1-minute (60 seconds) granularity. All other instance metric data is available in 5-minute (300 seconds) granularity. |
| `startTime` | timestamp | yes |  | The start time of the time period. |
| `endTime` | timestamp | yes |  | The end time of the time period. |
| `unit` | [MetricUnit](shapes-2.md#metricunit) | yes |  | The unit for the metric data request. Valid units depend on the metric data being requested. For the valid units to specify with each available metric, see the `metricName` parameter. |
| `statistics` | list<[MetricStatistic](shapes-1.md#metricstatistic)> | yes |  | The statistic for the metric.<br>The following statistics are available:<br>- `Minimum` - The lowest value observed during the specified period. Use this value to determine low volumes of activity for your application.<br>- `Maximum` - The highest value observed during the specified period. Use this value to determine high volumes of activity for your application.<br>- `Sum` - All values submitted for the matching metric added together. You can use this statistic to determine the total volume of a metric.<br>- `Average` - The value of Sum / SampleCount during the specified period. By comparing this statistic with the Minimum and Maximum values, you can determine the full scope of a metric and how close the average use is to the Minimum and Maximum values. This comparison helps you to know when to increase or decrease your resources.<br>- `SampleCount` - The count, or number, of data points used for the statistical calculation. |

Response (`GetInstanceMetricDataResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `metricName` | [InstanceMetricName](shapes-1.md#instancemetricname) |  | The name of the metric returned. |
| `metricData` | list<[MetricDatapoint](shapes-2.md#metricdatapoint)> |  | An array of objects that describe the metric data returned. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `GetInstancePortStates`

- Returns the firewall port states for a specific Amazon Lightsail instance, the IP addresses allowed to connect to the instance through the ports, and the protocol.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.GetInstancePortStates`
- CLI: `aws lightsail get-instance-port-states`
- boto3: `get_instance_port_states` (client `lightsail`)
- IAM actions: `lightsail:GetInstancePortStates`

Request (`GetInstancePortStatesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `instanceName` | string | yes | pattern `^\w[\w\-]*\w$` | The name of the instance for which to return firewall port states. |

Response (`GetInstancePortStatesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `portStates` | list<[InstancePortState](shapes-2.md#instanceportstate)> |  | An array of objects that describe the firewall port states for the specified instance. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `GetInstanceSnapshot`

- Returns information about a specific instance snapshot.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.GetInstanceSnapshot`
- CLI: `aws lightsail get-instance-snapshot`
- boto3: `get_instance_snapshot` (client `lightsail`)
- IAM actions: `lightsail:GetInstanceSnapshot`

Request (`GetInstanceSnapshotRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `instanceSnapshotName` | string | yes | pattern `^\w[\w\-]*\w$` | The name of the snapshot for which you are requesting information. |

Response (`GetInstanceSnapshotResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `instanceSnapshot` | [InstanceSnapshot](shapes-2.md#instancesnapshot) |  | An array of key-value pairs containing information about the results of your get instance snapshot request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `GetInstanceSnapshots`

- Returns all instance snapshots for the user's account.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.GetInstanceSnapshots`
- CLI: `aws lightsail get-instance-snapshots`
- boto3: `get_instance_snapshots` (client `lightsail`)
- IAM actions: `lightsail:GetInstanceSnapshots`

Request (`GetInstanceSnapshotsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pageToken` | string | no |  | The token to advance to the next page of results from your request.<br>To get a page token, perform an initial `GetInstanceSnapshots` request. If your results are paginated, the response will return a next page token that you can specify as the page token in a subsequent request. |

Response (`GetInstanceSnapshotsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `instanceSnapshots` | list<[InstanceSnapshot](shapes-2.md#instancesnapshot)> |  | An array of key-value pairs containing information about the results of your get instance snapshots request. |
| `nextPageToken` | string |  | The token to advance to the next page of results from your request.<br>A next page token is not returned if there are no more results to display.<br>To get the next page of results, perform another `GetInstanceSnapshots` request and specify the next page token using the `pageToken` parameter. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `GetInstanceState`

- Returns the state of a specific instance. Works on one instance at a time.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.GetInstanceState`
- CLI: `aws lightsail get-instance-state`
- boto3: `get_instance_state` (client `lightsail`)
- IAM actions: `lightsail:GetInstanceState`

Request (`GetInstanceStateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `instanceName` | string | yes | pattern `^\w[\w\-]*\w$` | The name of the instance to get state information about. |

Response (`GetInstanceStateResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `state` | [InstanceState](shapes-1.md#instancestate) |  | The state of the instance. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `GetInstances`

- Returns information about all Amazon Lightsail virtual private servers, or instances.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.GetInstances`
- CLI: `aws lightsail get-instances`
- boto3: `get_instances` (client `lightsail`)
- IAM actions: `lightsail:GetInstances`

Request (`GetInstancesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pageToken` | string | no |  | The token to advance to the next page of results from your request.<br>To get a page token, perform an initial `GetInstances` request. If your results are paginated, the response will return a next page token that you can specify as the page token in a subsequent request. |
| `includeHealthStatus` | boolean | no |  | Specifies whether to include the instance health status checks of each instance in the response of your request.<br>When set to `true`, the response includes the `instanceStatus` and `systemStatus` of each instance. When omitted or set to `false`, the response doesn't include them. |

Response (`GetInstancesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `instances` | list<[Instance](shapes-2.md#instance)> |  | An array of key-value pairs containing information about your instances. |
| `nextPageToken` | string |  | The token to advance to the next page of results from your request.<br>A next page token is not returned if there are no more results to display.<br>To get the next page of results, perform another `GetInstances` request and specify the next page token using the `pageToken` parameter. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `GetKeyPair`

- Returns information about a specific key pair.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.GetKeyPair`
- CLI: `aws lightsail get-key-pair`
- boto3: `get_key_pair` (client `lightsail`)
- IAM actions: `lightsail:GetKeyPair`

Request (`GetKeyPairRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `keyPairName` | string | yes | pattern `^\w[\w\-]*\w$` | The name of the key pair for which you are requesting information. |

Response (`GetKeyPairResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `keyPair` | [KeyPair](shapes-2.md#keypair) |  | An array of key-value pairs containing information about the key pair. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `GetKeyPairs`

- Returns information about all key pairs in the user's account.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.GetKeyPairs`
- CLI: `aws lightsail get-key-pairs`
- boto3: `get_key_pairs` (client `lightsail`)
- IAM actions: `lightsail:GetKeyPairs`

Request (`GetKeyPairsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pageToken` | string | no |  | The token to advance to the next page of results from your request.<br>To get a page token, perform an initial `GetKeyPairs` request. If your results are paginated, the response will return a next page token that you can specify as the page token in a subsequent request. |
| `includeDefaultKeyPair` | boolean | no |  | A Boolean value that indicates whether to include the default key pair in the response of your request. |

Response (`GetKeyPairsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `keyPairs` | list<[KeyPair](shapes-2.md#keypair)> |  | An array of key-value pairs containing information about the key pairs. |
| `nextPageToken` | string |  | The token to advance to the next page of results from your request.<br>A next page token is not returned if there are no more results to display.<br>To get the next page of results, perform another `GetKeyPairs` request and specify the next page token using the `pageToken` parameter. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `GetLoadBalancer`

- Returns information about the specified Lightsail load balancer.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.GetLoadBalancer`
- CLI: `aws lightsail get-load-balancer`
- boto3: `get_load_balancer` (client `lightsail`)
- IAM actions: `lightsail:GetLoadBalancer`

Request (`GetLoadBalancerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `loadBalancerName` | string | yes | pattern `^\w[\w\-]*\w$` | The name of the load balancer. |

Response (`GetLoadBalancerResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `loadBalancer` | [LoadBalancer](shapes-2.md#loadbalancer) |  | An object containing information about your load balancer. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `GetLoadBalancerMetricData`

- Returns information about health metrics for your Lightsail load balancer.<br>Metrics report the utilization of your resources, and the error counts generated by them. Monitor and collect metric data regularly to maintain the reliability, availability, and performance of your resources.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.GetLoadBalancerMetricData`
- CLI: `aws lightsail get-load-balancer-metric-data`
- boto3: `get_load_balancer_metric_data` (client `lightsail`)
- IAM actions: `lightsail:GetLoadBalancerMetricData`

Request (`GetLoadBalancerMetricDataRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `loadBalancerName` | string | yes | pattern `^\w[\w\-]*\w$` | The name of the load balancer. |
| `metricName` | [LoadBalancerMetricName](shapes-1.md#loadbalancermetricname) | yes |  | The metric for which you want to return information.<br>Valid load balancer metric names are listed below, along with the most useful `statistics` to include in your request, and the published `unit` value.<br>- `ClientTLSNegotiationErrorCount` - The number of TLS connections initiated by the client that did not establish a session with the load balancer due to a TLS error generated by the load balancer. Possible causes include a mismatch of ciphers or protocols.<br>`Statistics`: The most useful statistic is `Sum`.<br>`Unit`: The published unit is `Count`.<br>- `HealthyHostCount` - The number of target instances that are considered healthy.<br>`Statistics`: The most useful statistic are `Average`, `Minimum`, and `Maximum`.<br>`Unit`: The published unit is `Count`.<br>- `HTTPCode_Instance_2XX_Count` - The number of HTTP 2XX response codes generated by the target instances. This does not include any response codes generated by the load balancer.<br>`Statistics`: The most useful statistic is `Sum`. Note that `Minimum`, `Maximum`, and `Average` all return `1`.<br>`Unit`: The published unit is `Count`.<br>- `HTTPCode_Instance_3XX_Count` - The number of HTTP 3XX response codes generated by the target instances. This does not include any response codes generated by the load balancer.<br>`Statistics`: The most useful statistic is `Sum`. Note that `Minimum`, `Maximum`, and `Average` all return `1`.<br>`Unit`: The published unit is `Count`.<br>- `HTTPCode_Instance_4XX_Count` - The number of HTTP 4XX response codes generated by the target instances. This does not include any response codes generated by the load balancer.<br>`Statistics`: The most useful statistic is `Sum`. Note that `Minimum`, `Maximum`, and `Average` all return `1`.<br>`Unit`: The published unit is `Count`.<br>- `HTTPCode_Instance_5XX_Count` - The number of HTTP 5XX response codes generated by the target instances. This does not include any response codes generated by the load balancer.<br>`Statistics`: The most useful statistic is `Sum`. Note that `Minimum`, `Maximum`, and `Average` all return `1`.<br>`Unit`: The published unit is `Count`.<br>- `HTTPCode_LB_4XX_Count` - The number of HTTP 4XX client error codes that originated from the load balancer. Client errors are generated when requests are malformed or incomplete. These requests were not received by the target instance. This count does not include response codes generated by the target instances.<br>`Statistics`: The most useful statistic is `Sum`. Note that `Minimum`, `Maximum`, and `Average` all return `1`.<br>`Unit`: The published unit is `Count`.<br>- `HTTPCode_LB_5XX_Count` - The number of HTTP 5XX server error codes that originated from the load balancer. This does not include any response codes generated by the target instance. This metric is reported if there are no healthy instances attached to the load balancer, or if the request rate exceeds the capacity of the instances (spillover) or the load balancer.<br>`Statistics`: The most useful statistic is `Sum`. Note that `Minimum`, `Maximum`, and `Average` all return `1`.<br>`Unit`: The published unit is `Count`.<br>- `InstanceResponseTime` - The time elapsed, in seconds, after the request leaves the load balancer until a response from the target instance is received.<br>`Statistics`: The most useful statistic is `Average`.<br>`Unit`: The published unit is `Seconds`.<br>- `RejectedConnectionCount` - The number of connections that were rejected because the load balancer had reached its maximum number of connections.<br>`Statistics`: The most useful statistic is `Sum`.<br>`Unit`: The published unit is `Count`.<br>- `RequestCount` - The number of requests processed over IPv4. This count includes only the requests with a response generated by a target instance of the load balancer.<br>`Statistics`: The most useful statistic is `Sum`. Note that `Minimum`, `Maximum`, and `Average` all return `1`.<br>`Unit`: The published unit is `Count`.<br>- `UnhealthyHostCount` - The number of target instances that are considered unhealthy.<br>`Statistics`: The most useful statistic are `Average`, `Minimum`, and `Maximum`.<br>`Unit`: The published unit is `Count`. |
| `period` | integer | yes | range 60..86400 | The granularity, in seconds, of the returned data points. |
| `startTime` | timestamp | yes |  | The start time of the period. |
| `endTime` | timestamp | yes |  | The end time of the period. |
| `unit` | [MetricUnit](shapes-2.md#metricunit) | yes |  | The unit for the metric data request. Valid units depend on the metric data being requested. For the valid units with each available metric, see the `metricName` parameter. |
| `statistics` | list<[MetricStatistic](shapes-1.md#metricstatistic)> | yes |  | The statistic for the metric.<br>The following statistics are available:<br>- `Minimum` - The lowest value observed during the specified period. Use this value to determine low volumes of activity for your application.<br>- `Maximum` - The highest value observed during the specified period. Use this value to determine high volumes of activity for your application.<br>- `Sum` - All values submitted for the matching metric added together. You can use this statistic to determine the total volume of a metric.<br>- `Average` - The value of Sum / SampleCount during the specified period. By comparing this statistic with the Minimum and Maximum values, you can determine the full scope of a metric and how close the average use is to the Minimum and Maximum values. This comparison helps you to know when to increase or decrease your resources.<br>- `SampleCount` - The count, or number, of data points used for the statistical calculation. |

Response (`GetLoadBalancerMetricDataResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `metricName` | [LoadBalancerMetricName](shapes-1.md#loadbalancermetricname) |  | The name of the metric returned. |
| `metricData` | list<[MetricDatapoint](shapes-2.md#metricdatapoint)> |  | An array of objects that describe the metric data returned. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `GetLoadBalancerTlsCertificates`

- Returns information about the TLS certificates that are associated with the specified Lightsail load balancer.<br>TLS is just an updated, more secure version of Secure Socket Layer (SSL).<br>You can have a maximum of 2 certificates associated with a Lightsail load balancer. One is active and the other is inactive.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.GetLoadBalancerTlsCertificates`
- CLI: `aws lightsail get-load-balancer-tls-certificates`
- boto3: `get_load_balancer_tls_certificates` (client `lightsail`)
- IAM actions: `lightsail:GetLoadBalancerTlsCertificates`

Request (`GetLoadBalancerTlsCertificatesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `loadBalancerName` | string | yes | pattern `^\w[\w\-]*\w$` | The name of the load balancer you associated with your SSL/TLS certificate. |

Response (`GetLoadBalancerTlsCertificatesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `tlsCertificates` | list<[LoadBalancerTlsCertificate](shapes-2.md#loadbalancertlscertificate)> |  | An array of LoadBalancerTlsCertificate objects describing your SSL/TLS certificates. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `GetLoadBalancerTlsPolicies`

- Returns a list of TLS security policies that you can apply to Lightsail load balancers.<br>For more information about load balancer TLS security policies, see [Configuring TLS security policies on your Amazon Lightsail load balancers](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-configure-load-balancer-tls-security-policy) in the Amazon Lightsail Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.GetLoadBalancerTlsPolicies`
- CLI: `aws lightsail get-load-balancer-tls-policies`
- boto3: `get_load_balancer_tls_policies` (client `lightsail`)
- IAM actions: `lightsail:GetLoadBalancerTlsPolicies`

Request (`GetLoadBalancerTlsPoliciesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pageToken` | string | no |  | The token to advance to the next page of results from your request.<br>To get a page token, perform an initial `GetLoadBalancerTlsPolicies` request. If your results are paginated, the response will return a next page token that you can specify as the page token in a subsequent request. |

Response (`GetLoadBalancerTlsPoliciesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `tlsPolicies` | list<[LoadBalancerTlsPolicy](shapes-1.md#loadbalancertlspolicy)> |  | An array of objects that describe the TLS security policies that are available. |
| `nextPageToken` | string |  | The token to advance to the next page of results from your request.<br>A next page token is not returned if there are no more results to display.<br>To get the next page of results, perform another `GetLoadBalancerTlsPolicies` request and specify the next page token using the `pageToken` parameter. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `GetLoadBalancers`

- Returns information about all load balancers in an account.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.GetLoadBalancers`
- CLI: `aws lightsail get-load-balancers`
- boto3: `get_load_balancers` (client `lightsail`)
- IAM actions: `lightsail:GetLoadBalancers`

Request (`GetLoadBalancersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pageToken` | string | no |  | The token to advance to the next page of results from your request.<br>To get a page token, perform an initial `GetLoadBalancers` request. If your results are paginated, the response will return a next page token that you can specify as the page token in a subsequent request. |

Response (`GetLoadBalancersResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `loadBalancers` | list<[LoadBalancer](shapes-2.md#loadbalancer)> |  | An array of LoadBalancer objects describing your load balancers. |
| `nextPageToken` | string |  | The token to advance to the next page of results from your request.<br>A next page token is not returned if there are no more results to display.<br>To get the next page of results, perform another `GetLoadBalancers` request and specify the next page token using the `pageToken` parameter. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `GetOperation`

- Returns information about a specific operation. Operations include events such as when you create an instance, allocate a static IP, attach a static IP, and so on.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.GetOperation`
- CLI: `aws lightsail get-operation`
- boto3: `get_operation` (client `lightsail`)
- IAM actions: `lightsail:GetOperation`

Request (`GetOperationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `operationId` | string | yes | pattern `\S` | A GUID used to identify the operation. |

Response (`GetOperationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `operation` | [Operation](shapes-2.md#operation) |  | An array of objects that describe the result of the action, such as the status of the request, the timestamp of the request, and the resources affected by the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `GetOperations`

- Returns information about all operations.<br>Results are returned from oldest to newest, up to a maximum of 200. Results can be paged by making each subsequent call to `GetOperations` use the maximum (last) `statusChangedAt` value from the previous request.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.GetOperations`
- CLI: `aws lightsail get-operations`
- boto3: `get_operations` (client `lightsail`)
- IAM actions: `lightsail:GetOperations`

Request (`GetOperationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pageToken` | string | no |  | The token to advance to the next page of results from your request.<br>To get a page token, perform an initial `GetOperations` request. If your results are paginated, the response will return a next page token that you can specify as the page token in a subsequent request. |

Response (`GetOperationsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `operations` | list<[Operation](shapes-2.md#operation)> |  | An array of objects that describe the result of the action, such as the status of the request, the timestamp of the request, and the resources affected by the request. |
| `nextPageToken` | string |  | The token to advance to the next page of results from your request.<br>A next page token is not returned if there are no more results to display.<br>To get the next page of results, perform another `GetOperations` request and specify the next page token using the `pageToken` parameter. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `GetOperationsForResource`

- Gets operations for a specific resource (an instance or a static IP).
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.GetOperationsForResource`
- CLI: `aws lightsail get-operations-for-resource`
- boto3: `get_operations_for_resource` (client `lightsail`)
- IAM actions: `lightsail:GetOperationsForResource`

Request (`GetOperationsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceName` | string | yes | pattern `^\w[\w\-]*\w$` | The name of the resource for which you are requesting information. |
| `pageToken` | string | no |  | The token to advance to the next page of results from your request.<br>To get a page token, perform an initial `GetOperationsForResource` request. If your results are paginated, the response will return a next page token that you can specify as the page token in a subsequent request. |

Response (`GetOperationsForResourceResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `operations` | list<[Operation](shapes-2.md#operation)> |  | An array of objects that describe the result of the action, such as the status of the request, the timestamp of the request, and the resources affected by the request. |
| `nextPageCount` | string | deprecated | (Discontinued) Returns the number of pages of results that remain.<br>Note:<br>In releases prior to June 12, 2017, this parameter returned `null` by the API. It is now discontinued, and the API returns the `next page token` parameter instead. |
| `nextPageToken` | string |  | The token to advance to the next page of results from your request.<br>A next page token is not returned if there are no more results to display.<br>To get the next page of results, perform another `GetOperationsForResource` request and specify the next page token using the `pageToken` parameter. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `GetProfile`

- Returns information about the profile of the Amazon Lightsail account that makes the request. The response includes the profile type and, for accounts enrolled in the Lightsail partner program, the partner membership details.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.GetProfile`
- CLI: `aws lightsail get-profile`
- boto3: `get_profile` (client `lightsail`)
- IAM actions: not listed in the Service Authorization Reference

Request (`GetProfileRequest`):

(no members)

Response (`GetProfileResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `profileType` | [ProfileType](shapes-2.md#profiletype) |  | The type of the profile.<br>The following profile types are possible:<br>- `Lightsailor` – The account is not enrolled in the Lightsail partner program.<br>- `LightsailPartner` – The account is enrolled in the Lightsail partner program. |
| `partner` | [PartnerInfo](shapes-3.md#partnerinfo) |  | An object that describes the partner membership of the account, such as the tier of the membership, its status, and when the account was enrolled.<br>This parameter is returned only for accounts that have a `profileType` of `LightsailPartner`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `GetRegions`

- Returns a list of all valid regions for Amazon Lightsail. Use the `include availability zones` parameter to also return the Availability Zones in a region.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.GetRegions`
- CLI: `aws lightsail get-regions`
- boto3: `get_regions` (client `lightsail`)
- IAM actions: `lightsail:GetRegions`

Request (`GetRegionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `includeAvailabilityZones` | boolean | no |  | A Boolean value indicating whether to also include Availability Zones in your get regions request. Availability Zones are indicated with a letter: `us-east-2a`. |
| `includeRelationalDatabaseAvailabilityZones` | boolean | no |  | A Boolean value indicating whether to also include Availability Zones for databases in your get regions request. Availability Zones are indicated with a letter (`us-east-2a`). |

Response (`GetRegionsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `regions` | list<[Region](shapes-2.md#region)> |  | An array of key-value pairs containing information about your get regions request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `GetRelationalDatabase`

- Returns information about a specific database in Amazon Lightsail.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.GetRelationalDatabase`
- CLI: `aws lightsail get-relational-database`
- boto3: `get_relational_database` (client `lightsail`)
- IAM actions: `lightsail:GetRelationalDatabase`

Request (`GetRelationalDatabaseRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `relationalDatabaseName` | string | yes | pattern `^\w[\w\-]*\w$` | The name of the database that you are looking up. |

Response (`GetRelationalDatabaseResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `relationalDatabase` | [RelationalDatabase](shapes-2.md#relationaldatabase) |  | An object describing the specified database. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `GetRelationalDatabaseBlueprints`

- Returns a list of available database blueprints in Amazon Lightsail. A blueprint describes the major engine version of a database.<br>You can use a blueprint ID to create a new database that runs a specific database engine.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.GetRelationalDatabaseBlueprints`
- CLI: `aws lightsail get-relational-database-blueprints`
- boto3: `get_relational_database_blueprints` (client `lightsail`)
- IAM actions: `lightsail:GetRelationalDatabaseBlueprints`

Request (`GetRelationalDatabaseBlueprintsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pageToken` | string | no |  | The token to advance to the next page of results from your request.<br>To get a page token, perform an initial `GetRelationalDatabaseBlueprints` request. If your results are paginated, the response will return a next page token that you can specify as the page token in a subsequent request. |

Response (`GetRelationalDatabaseBlueprintsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `blueprints` | list<[RelationalDatabaseBlueprint](shapes-2.md#relationaldatabaseblueprint)> |  | An object describing the result of your get relational database blueprints request. |
| `nextPageToken` | string |  | The token to advance to the next page of results from your request.<br>A next page token is not returned if there are no more results to display.<br>To get the next page of results, perform another `GetRelationalDatabaseBlueprints` request and specify the next page token using the `pageToken` parameter. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `GetRelationalDatabaseBundles`

- Returns the list of bundles that are available in Amazon Lightsail. A bundle describes the performance specifications for a database.<br>You can use a bundle ID to create a new database with explicit performance specifications.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.GetRelationalDatabaseBundles`
- CLI: `aws lightsail get-relational-database-bundles`
- boto3: `get_relational_database_bundles` (client `lightsail`)
- IAM actions: `lightsail:GetRelationalDatabaseBundles`

Request (`GetRelationalDatabaseBundlesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pageToken` | string | no |  | The token to advance to the next page of results from your request.<br>To get a page token, perform an initial `GetRelationalDatabaseBundles` request. If your results are paginated, the response will return a next page token that you can specify as the page token in a subsequent request. |
| `includeInactive` | boolean | no |  | A Boolean value that indicates whether to include inactive (unavailable) bundles in the response of your request. |

Response (`GetRelationalDatabaseBundlesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `bundles` | list<[RelationalDatabaseBundle](shapes-2.md#relationaldatabasebundle)> |  | An object describing the result of your get relational database bundles request. |
| `nextPageToken` | string |  | The token to advance to the next page of results from your request.<br>A next page token is not returned if there are no more results to display.<br>To get the next page of results, perform another `GetRelationalDatabaseBundles` request and specify the next page token using the `pageToken` parameter. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `GetRelationalDatabaseEvents`

- Returns a list of events for a specific database in Amazon Lightsail.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.GetRelationalDatabaseEvents`
- CLI: `aws lightsail get-relational-database-events`
- boto3: `get_relational_database_events` (client `lightsail`)
- IAM actions: `lightsail:GetRelationalDatabaseEvents`

Request (`GetRelationalDatabaseEventsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `relationalDatabaseName` | string | yes | pattern `^\w[\w\-]*\w$` | The name of the database from which to get events. |
| `durationInMinutes` | integer | no |  | The number of minutes in the past from which to retrieve events. For example, to get all events from the past 2 hours, enter 120.<br>Default: `60`<br>The minimum is 1 and the maximum is 14 days (20160 minutes). |
| `pageToken` | string | no |  | The token to advance to the next page of results from your request.<br>To get a page token, perform an initial `GetRelationalDatabaseEvents` request. If your results are paginated, the response will return a next page token that you can specify as the page token in a subsequent request. |

Response (`GetRelationalDatabaseEventsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `relationalDatabaseEvents` | list<[RelationalDatabaseEvent](shapes-2.md#relationaldatabaseevent)> |  | An object describing the result of your get relational database events request. |
| `nextPageToken` | string |  | The token to advance to the next page of results from your request.<br>A next page token is not returned if there are no more results to display.<br>To get the next page of results, perform another `GetRelationalDatabaseEvents` request and specify the next page token using the `pageToken` parameter. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `GetRelationalDatabaseLogEvents`

- Returns a list of log events for a database in Amazon Lightsail.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.GetRelationalDatabaseLogEvents`
- CLI: `aws lightsail get-relational-database-log-events`
- boto3: `get_relational_database_log_events` (client `lightsail`)
- IAM actions: `lightsail:GetRelationalDatabaseLogEvents`

Request (`GetRelationalDatabaseLogEventsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `relationalDatabaseName` | string | yes | pattern `^\w[\w\-]*\w$` | The name of your database for which to get log events. |
| `logStreamName` | string | yes |  | The name of the log stream.<br>Use the `get relational database log streams` operation to get a list of available log streams. |
| `startTime` | timestamp | no |  | The start of the time interval from which to get log events.<br>Constraints:<br>- Specified in Coordinated Universal Time (UTC).<br>- Specified in the Unix time format.<br>For example, if you wish to use a start time of October 1, 2018, at 8 PM UTC, then you input `1538424000` as the start time. |
| `endTime` | timestamp | no |  | The end of the time interval from which to get log events.<br>Constraints:<br>- Specified in Coordinated Universal Time (UTC).<br>- Specified in the Unix time format.<br>For example, if you wish to use an end time of October 1, 2018, at 8 PM UTC, then you input `1538424000` as the end time. |
| `startFromHead` | boolean | no |  | Parameter to specify if the log should start from head or tail. If `true` is specified, the log event starts from the head of the log. If `false` is specified, the log event starts from the tail of the log.<br>Note:<br>For PostgreSQL, the default value of `false` is the only option available. |
| `pageToken` | string | no |  | The token to advance to the next or previous page of results from your request.<br>To get a page token, perform an initial `GetRelationalDatabaseLogEvents` request. If your results are paginated, the response will return a next forward token and/or next backward token that you can specify as the page token in a subsequent request. |

Response (`GetRelationalDatabaseLogEventsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `resourceLogEvents` | list<[LogEvent](shapes-1.md#logevent)> |  | An object describing the result of your get relational database log events request. |
| `nextBackwardToken` | string |  | A token used for advancing to the previous page of results from your get relational database log events request. |
| `nextForwardToken` | string |  | A token used for advancing to the next page of results from your get relational database log events request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `GetRelationalDatabaseLogStreams`

- Returns a list of available log streams for a specific database in Amazon Lightsail.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.GetRelationalDatabaseLogStreams`
- CLI: `aws lightsail get-relational-database-log-streams`
- boto3: `get_relational_database_log_streams` (client `lightsail`)
- IAM actions: `lightsail:GetRelationalDatabaseLogStreams`

Request (`GetRelationalDatabaseLogStreamsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `relationalDatabaseName` | string | yes | pattern `^\w[\w\-]*\w$` | The name of your database for which to get log streams. |

Response (`GetRelationalDatabaseLogStreamsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `logStreams` | list<string> |  | An object describing the result of your get relational database log streams request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lightsail/service/2016-11-28/lightsail-2016-11-28.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: output members of the operation `GetOperationsForResource`: `nextPageCount` is marked deprecated in the Smithy model (`smithy.api#deprecated`, no message).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_lightsail.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/lightsail/2016-11-28/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Deprecated: output members of the operation `GetOperationsForResource`: `nextPageCount` is marked deprecated in the Smithy model (`smithy.api#deprecated`, no message).
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/lightsail/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
