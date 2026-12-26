---
source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/lightsail/service/2016-11-28/lightsail-2016-11-28.json
---

# Amazon Lightsail data types (lightsail) (part 1/3)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `lightsail`.

Snippet taken from https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/lightsail/service/2016-11-28/lightsail-2016-11-28.json#L602-L612 (shape `AppCategory`, lines 602-612 of the model file, verbatim):

```json
    "com.amazonaws.lightsail#AppCategory": {
      "type": "enum",
      "members": {
        "LfR": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "LfR"
          }
        }
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- Lightsail throws this exception when the user cannot be authenticated or uses invalid credentials to access a resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | string | no |  |  |
| `docs` | string | no |  |  |
| `message` | string | no |  |  |
| `tip` | string | no |  |  |

### AccessDirection

- Kind: enum

| Value | Description |
|---|---|
| `inbound` |  |
| `outbound` |  |

### AccessKeyLastUsed

- Kind: structure
- Describes the last time an access key was used.<br>Note:<br>This object does not include data in the response of a [CreateBucketAccessKey](https://docs.aws.amazon.com/lightsail/2016-11-28/api-reference/API_CreateBucketAccessKey.html) action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lastUsedDate` | timestamp | no |  | The date and time when the access key was most recently used.<br>This value is null if the access key has not been used. |
| `region` | string | no |  | The Amazon Web Services Region where this access key was most recently used.<br>This value is `N/A` if the access key has not been used. |
| `serviceName` | string | no |  | The name of the Amazon Web Services service with which this access key was most recently used.<br>This value is `N/A` if the access key has not been used. |

### AccessRules

- Kind: structure
- Describes the anonymous access permissions for an Amazon Lightsail bucket and its objects.<br>For more information about bucket access permissions, see [Understanding bucket permissions in Amazon Lightsail](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-understanding-bucket-permissions) in the<br>Amazon Lightsail Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `getObject` | [AccessType](shapes-1.md#accesstype) | no |  | Specifies the anonymous access to all objects in a bucket.<br>The following options can be specified:<br>- `public` - Sets all objects in the bucket to public (read-only), making them readable by anyone in the world.<br>If the `getObject` value is set to `public`, then all objects in the bucket default to public regardless of the `allowPublicOverrides` value.<br>- `private` - Sets all objects in the bucket to private, making them readable only by you or anyone you give access to.<br>If the `getObject` value is set to `private`, and the `allowPublicOverrides` value is set to `true`, then all objects in the bucket default to private unless they are configured with a `public-read` ACL. Individual objects with a `public-read` ACL are readable by anyone in the world. |
| `allowPublicOverrides` | boolean | no |  | A Boolean value that indicates whether the access control list (ACL) permissions that are applied to individual objects override the `getObject` option that is currently specified.<br>When this is true, you can use the [PutObjectAcl](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutObjectAcl.html) Amazon S3 API action to set individual objects to public (read-only) using the `public-read` ACL, or to private using the `private` ACL. |

### AccessType

- Kind: enum

| Value | Description |
|---|---|
| `public` |  |
| `private` |  |

### AccountLevelBpaSync

- Kind: structure
- Describes the synchronization status of the Amazon Simple Storage Service (Amazon S3) account-level block public access (BPA) feature for your Lightsail buckets.<br>The account-level BPA feature of Amazon S3 provides centralized controls to limit public access to all Amazon S3 buckets in an account. BPA can make all Amazon S3 buckets in an Amazon Web Services account private regardless of the individual bucket and object permissions that are configured. Lightsail buckets take into account the Amazon S3 account-level BPA configuration when allowing or denying public access. To do this, Lightsail periodically fetches the account-level BPA configuration from Amazon S3. When the account-level BPA status is `InSync`, the Amazon S3 account-level BPA configuration is synchronized and it applies to your Lightsail buckets. For more information about Amazon Simple Storage Service account-level BPA and how it affects Lightsail buckets, see [Block public access for buckets in Amazon Lightsail](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-block-public-access-for-buckets) in the Amazon Lightsail Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [AccountLevelBpaSyncStatus](shapes-1.md#accountlevelbpasyncstatus) | no |  | The status of the account-level BPA synchronization.<br>The following statuses are possible:<br>- `InSync` - Account-level BPA is synchronized. The Amazon S3 account-level BPA configuration applies to your Lightsail buckets.<br>- `NeverSynced` - Synchronization has not yet happened. The Amazon S3 account-level BPA configuration does not apply to your Lightsail buckets.<br>- `Failed` - Synchronization failed. The Amazon S3 account-level BPA configuration does not apply to your Lightsail buckets.<br>- `Defaulted` - Synchronization failed and account-level BPA for your Lightsail buckets is defaulted to active.<br>Note:<br>You might need to complete further actions if the status is `Failed` or `Defaulted`. The `message` parameter provides more information for those statuses. |
| `lastSyncedAt` | timestamp | no |  | The timestamp of when the account-level BPA configuration was last synchronized. This value is null when the account-level BPA configuration has not been synchronized. |
| `message` | [BPAStatusMessage](shapes-1.md#bpastatusmessage) | no |  | A message that provides a reason for a `Failed` or `Defaulted` synchronization status.<br>The following messages are possible:<br>- `SYNC_ON_HOLD` - The synchronization has not yet happened. This status message occurs immediately after you create your first Lightsail bucket. This status message should change after the first synchronization happens, approximately 1 hour after the first bucket is created.<br>- `DEFAULTED_FOR_SLR_MISSING` - The synchronization failed because the required service-linked role is missing from your Amazon Web Services account. The account-level BPA configuration for your Lightsail buckets is defaulted to active until the synchronization can occur. This means that all your buckets are private and not publicly accessible. For more information about how to create the required service-linked role to allow synchronization, see [Using Service-Linked Roles for Amazon Lightsail](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-using-service-linked-roles) in the Amazon Lightsail Developer Guide.<br>- `DEFAULTED_FOR_SLR_MISSING_ON_HOLD` - The synchronization failed because the required service-linked role is missing from your Amazon Web Services account. Account-level BPA is not yet configured for your Lightsail buckets. Therefore, only the bucket access permissions and individual object access permissions apply to your Lightsail buckets. For more information about how to create the required service-linked role to allow synchronization, see [Using Service-Linked Roles for Amazon Lightsail](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-using-service-linked-roles) in the Amazon Lightsail Developer Guide.<br>- `Unknown` - The reason that synchronization failed is unknown. Contact Amazon Web Services Support for more information. |
| `bpaImpactsLightsail` | boolean | no |  | A Boolean value that indicates whether account-level block public access is affecting your Lightsail buckets. |

### AccountLevelBpaSyncStatus

- Kind: enum

| Value | Description |
|---|---|
| `InSync` |  |
| `Failed` |  |
| `NeverSynced` |  |
| `Defaulted` |  |

### AccountSetupInProgressException

- Kind: structure (error, client, HTTP 428)
- Lightsail throws this exception when an account is still in the setup in progress state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | string | no |  |  |
| `docs` | string | no |  |  |
| `message` | string | no |  |  |
| `tip` | string | no |  |  |

### AddOn

- Kind: structure
- Describes an add-on that is enabled for an Amazon Lightsail resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The name of the add-on. |
| `status` | string | no |  | The status of the add-on. |
| `snapshotTimeOfDay` | string | no | pattern `^(0[0-9]\|1[0-9]\|2[0-3]):[0-5][0-9]$` | The daily time when an automatic snapshot is created.<br>The time shown is in `HH:00` format, and in Coordinated Universal Time (UTC).<br>The snapshot is automatically created between the time shown and up to 45 minutes after. |
| `nextSnapshotTimeOfDay` | string | no | pattern `^(0[0-9]\|1[0-9]\|2[0-3]):[0-5][0-9]$` | The next daily time an automatic snapshot will be created.<br>The time shown is in `HH:00` format, and in Coordinated Universal Time (UTC).<br>The snapshot is automatically created between the time shown and up to 45 minutes after. |
| `threshold` | string | no |  | The trigger threshold of the action.<br>Important:<br>This add-on only applies to Lightsail for Research resources. |
| `duration` | string | no |  | The amount of idle time in minutes after which your virtual computer will automatically stop.<br>Important:<br>This add-on only applies to Lightsail for Research resources. |

### AddOnType

- Kind: enum

| Value | Description |
|---|---|
| `AutoSnapshot` |  |
| `StopInstanceOnIdle` |  |

### AlarmState

- Kind: enum

| Value | Description |
|---|---|
| `OK` |  |
| `ALARM` |  |
| `INSUFFICIENT_DATA` |  |

### AppCategory

- Kind: enum

| Value | Description |
|---|---|
| `LfR` |  |

### AttachedDisk

- Kind: structure
- Describes a block storage disk that is attached to an instance, and is included in an automatic snapshot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `path` | string | no |  | The path of the disk (`/dev/xvdf`). |
| `sizeInGb` | integer | no |  | The size of the disk in GB. |

### AutoMountStatus

- Kind: enum

| Value | Description |
|---|---|
| `Failed` |  |
| `Pending` |  |
| `Mounted` |  |
| `NotMounted` |  |

### AutoSnapshotAddOnRequest

- Kind: structure
- Describes a request to enable or modify the automatic snapshot add-on for an Amazon Lightsail instance or disk.<br>When you modify the automatic snapshot time for a resource, it is typically effective immediately except under the following conditions:<br>- If an automatic snapshot has been created for the current day, and you change the snapshot time to a later time of day, then the new snapshot time will be effective the following day. This ensures that two snapshots are not created for the current day.<br>- If an automatic snapshot has not yet been created for the current day, and you change the snapshot time to an earlier time of day, then the new snapshot time will be effective the following day and a snapshot is automatically created at the previously set time for the current day. This ensures that a snapshot is created for the current day.<br>- If an automatic snapshot has not yet been created for the current day, and you change the snapshot time to a time that is within 30 minutes from your current time, then the new snapshot time will be effective the following day and a snapshot is automatically created at the previously set time for the current day. This ensures that a snapshot is created for the current day, because 30 minutes is required between your current time and the new snapshot time that you specify.<br>- If an automatic snapshot is scheduled to be created within 30 minutes from your current time and you change the snapshot time, then the new snapshot time will be effective the following day and a snapshot is automatically created at the previously set time for the current day. This ensures that a snapshot is created for the current day, because 30 minutes is required between your current time and the new snapshot time that you specify.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `snapshotTimeOfDay` | string | no | pattern `^(0[0-9]\|1[0-9]\|2[0-3]):[0-5][0-9]$` | The daily time when an automatic snapshot will be created.<br>Constraints:<br>- Must be in `HH:00` format, and in an hourly increment.<br>- Specified in Coordinated Universal Time (UTC).<br>- The snapshot will be automatically created between the time specified and up to 45 minutes after. |

### AutoSnapshotDetails

- Kind: structure
- Describes an automatic snapshot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `date` | string | no |  | The date of the automatic snapshot in `YYYY-MM-DD` format. |
| `createdAt` | timestamp | no |  | The timestamp when the automatic snapshot was created. |
| `status` | [AutoSnapshotStatus](shapes-1.md#autosnapshotstatus) | no |  | The status of the automatic snapshot. |
| `fromAttachedDisks` | list<[AttachedDisk](shapes-1.md#attacheddisk)> | no |  | An array of objects that describe the block storage disks attached to the instance when the automatic snapshot was created. |

### AutoSnapshotStatus

- Kind: enum

| Value | Description |
|---|---|
| `Success` |  |
| `Failed` |  |
| `InProgress` |  |
| `NotFound` |  |

### AvailabilityZone

- Kind: structure
- Describes an Availability Zone. This is returned only as part of a `GetRegions` request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `zoneName` | string | no | pattern `\S` | The name of the Availability Zone. The format is `us-east-2a` (case-sensitive). |
| `state` | string | no | pattern `\S` | The state of the Availability Zone. |

### BPAStatusMessage

- Kind: enum

| Value | Description |
|---|---|
| `DEFAULTED_FOR_SLR_MISSING` |  |
| `SYNC_ON_HOLD` |  |
| `DEFAULTED_FOR_SLR_MISSING_ON_HOLD` |  |
| `Unknown` |  |

### BehaviorEnum

- Kind: enum

| Value | Description |
|---|---|
| `dont-cache` |  |
| `cache` |  |

### Blueprint

- Kind: structure
- Describes a blueprint (a virtual private server image).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `blueprintId` | string | no | pattern `\S` | The ID for the virtual private server image (`app_wordpress_x_x` or `app_lamp_x_x`). |
| `name` | string | no | pattern `^\w[\w\-]*\w$` | The friendly name of the blueprint (`Amazon Linux`). |
| `group` | string | no | pattern `\S` | The group name of the blueprint (`amazon-linux`). |
| `type` | [BlueprintType](shapes-1.md#blueprinttype) | no |  | The type of the blueprint (`os` or `app`). |
| `description` | string | no |  | The description of the blueprint. |
| `isActive` | boolean | no |  | A Boolean value indicating whether the blueprint is active. Inactive blueprints are listed to support customers with existing instances but are not necessarily available for launch of new instances. Blueprints are marked inactive when they become outdated due to operating system updates or new application releases. |
| `minPower` | integer | no |  | The minimum bundle power required to run this blueprint. For example, you need a bundle with a power value of 500 or more to create an instance that uses a blueprint with a minimum power value of 500. `0` indicates that the blueprint runs on all instance sizes. |
| `version` | string | no |  | The version number of the operating system, application, or stack ( `2016.03.0`). |
| `versionCode` | string | no |  | The version code. |
| `productUrl` | string | no |  | The product URL to learn more about the image or blueprint. |
| `licenseUrl` | string | no |  | The end-user license agreement URL for the image or blueprint. |
| `platform` | [InstancePlatform](shapes-1.md#instanceplatform) | no |  | The operating system platform (either Linux/Unix-based or Windows Server-based) of the blueprint. |
| `appCategory` | [AppCategory](shapes-1.md#appcategory) | no |  | Virtual computer blueprints that are supported by Lightsail for Research.<br>Important:<br>This parameter only applies to Lightsail for Research resources. |

### BlueprintType

- Kind: enum

| Value | Description |
|---|---|
| `os` |  |
| `app` |  |

### BucketAccessLogConfig

- Kind: structure
- Describes the access log configuration for a bucket in the Amazon Lightsail object storage service.<br>For more information about bucket access logs, see [Logging bucket requests using access logging in Amazon Lightsail](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-bucket-access-logs) in the Amazon Lightsail Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enabled` | boolean | yes |  | A Boolean value that indicates whether bucket access logging is enabled for the bucket. |
| `destination` | string | no | length 3..54; pattern `^[a-z0-9][a-z0-9-]{1,52}[a-z0-9]$` | The name of the bucket where the access logs are saved. The destination can be a Lightsail bucket in the same account, and in the same Amazon Web Services Region as the source bucket.<br>Note:<br>This parameter is required when enabling the access log for a bucket, and should be omitted when disabling the access log. |
| `prefix` | string | no | length 1..100; pattern `^[\w/!.*')(-]+$` | The optional object prefix for the bucket access log.<br>The prefix is an optional addition to the object key that organizes your access log files in the destination bucket. For example, if you specify a `logs/` prefix, then each log object will begin with the `logs/` prefix in its key (for example, `logs/2021-11-01-21-32-16-E568B2907131C0C0`).<br>Note:<br>This parameter can be optionally specified when enabling the access log for a bucket, and should be omitted when disabling the access log. |

### BucketBundle

- Kind: structure
- Describes the specifications of a bundle that can be applied to an Amazon Lightsail bucket.<br>A bucket bundle specifies the monthly cost, storage space, and data transfer quota for a bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bundleId` | string | no | pattern `\S` | The ID of the bundle. |
| `name` | string | no | pattern `\S` | The name of the bundle. |
| `price` | float | no |  | The monthly price of the bundle, in US dollars. |
| `storagePerMonthInGb` | integer | no |  | The storage size of the bundle, in GB. |
| `transferPerMonthInGb` | integer | no |  | The monthly network transfer quota of the bundle. |
| `isActive` | boolean | no |  | Indicates whether the bundle is active. Use for a new or existing bucket. |

### BucketCorsConfig

- Kind: structure
- Describes the cross-origin resource sharing (CORS) configuration for a Lightsail bucket. CORS defines a way for client web applications that are loaded in one domain to interact with resources in a different domain. For more information, see [Configuring cross-origin resource sharing (CORS)](https://docs.aws.amazon.com/lightsail/latest/userguide/configure-cors.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `rules` | list<[BucketCorsRule](shapes-1.md#bucketcorsrule)> | no | length 0..20 | A set of origins and methods (cross-origin access that you want to allow). You can add up to 20 rules to the configuration. The total size is limited to 64 KB. |

### BucketCorsRule

- Kind: structure
- Describes a cross-origin resource sharing (CORS) rule for a Lightsail bucket. CORS rules specify which origins are allowed to access the bucket, which HTTP methods are allowed, and other access control information. For more information, see [Configuring cross-origin resource sharing (CORS)](https://docs.aws.amazon.com/lightsail/latest/userguide/configure-cors.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 0..255 | A unique identifier for the CORS rule. The ID value can be up to 255 characters long. The IDs help you find a rule in the configuration. |
| `allowedMethods` | list<string> | yes |  | The HTTP methods that are allowed when accessing the bucket from the specified origin. Each CORS rule must identify at least one origin and one method.<br>You can use the following HTTP methods:<br>- `GET` - Retrieves data from the server, such as downloading files or viewing content.<br>- `PUT` - Uploads or replaces data on the server, such as uploading new files.<br>- `POST` - Sends data to the server for processing, such as submitting forms or creating new resources.<br>- `DELETE` - Removes data from the server, such as deleting files or resources.<br>- `HEAD` - Retrieves only the headers from the server without the actual content, useful for checking if a resource exists. |
| `allowedOrigins` | list<string> | yes |  | One or more origins you want customers to be able to access the bucket from. Each CORS rule must identify at least one origin and one method. |
| `allowedHeaders` | list<string> | no |  | Headers that are specified in the `Access-Control-Request-Headers` header. These headers are allowed in a preflight `OPTIONS` request. In response to any preflight `OPTIONS` request, Amazon S3 returns any requested headers that are allowed. |
| `exposeHeaders` | list<string> | no |  | One or more headers in the response that you want customers to be able to access from their applications (for example, from a JavaScript `XMLHttpRequest` object). |
| `maxAgeSeconds` | integer | no |  | The time in seconds that your browser is to cache the preflight response for the specified resource. A CORS rule can have only one `maxAgeSeconds` element. |

### BucketMetricName

- Kind: enum

| Value | Description |
|---|---|
| `BucketSizeBytes` |  |
| `NumberOfObjects` |  |

### BucketState

- Kind: structure
- Describes the state of an Amazon Lightsail bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | string | no | pattern `\S` | The state code of the bucket.<br>The following codes are possible:<br>- `OK` - The bucket is in a running state.<br>- `Unknown` - Creation of the bucket might have timed-out. You might want to delete the bucket and create a new one. |
| `message` | string | no |  | A message that describes the state of the bucket. |

### Bundle

- Kind: structure
- Describes a bundle, which is a set of specs describing your virtual private server (or instance).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `price` | float | no |  | The price in US dollars (`5.0`) of the bundle. |
| `cpuCount` | integer | no |  | The number of vCPUs included in the bundle (`2`). |
| `diskSizeInGb` | integer | no |  | The size of the SSD (`30`). |
| `bundleId` | string | no | pattern `\S` | The bundle ID (`micro_x_x`). |
| `instanceType` | string | no |  | The instance type (`micro`). |
| `isActive` | boolean | no |  | A Boolean value indicating whether the bundle is active. |
| `name` | string | no |  | A friendly name for the bundle (`Micro`). |
| `power` | integer | no |  | A numeric value that represents the power of the bundle (`500`). You can use the bundle's power value in conjunction with a blueprint's minimum power value to determine whether the blueprint will run on the bundle. For example, you need a bundle with a power value of 500 or more to create an instance that uses a blueprint with a minimum power value of 500. |
| `ramSizeInGb` | float | no |  | The amount of RAM in GB (`2.0`). |
| `transferPerMonthInGb` | integer | no |  | The data transfer rate per month in GB (`2000`). |
| `supportedPlatforms` | list<[InstancePlatform](shapes-1.md#instanceplatform)> | no |  | The operating system platform (Linux/Unix-based or Windows Server-based) that the bundle supports. You can only launch a `WINDOWS` bundle on a blueprint that supports the `WINDOWS` platform. `LINUX_UNIX` blueprints require a `LINUX_UNIX` bundle. |
| `supportedAppCategories` | list<[AppCategory](shapes-1.md#appcategory)> | no |  | Virtual computer blueprints that are supported by a Lightsail for Research bundle.<br>Important:<br>This parameter only applies to Lightsail for Research resources. |
| `publicIpv4AddressCount` | integer | no |  | An integer that indicates the public ipv4 address count included in the bundle, the value is either 0 or 1. |

### CacheBehavior

- Kind: structure
- Describes the default cache behavior of an Amazon Lightsail content delivery network (CDN) distribution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `behavior` | [BehaviorEnum](shapes-1.md#behaviorenum) | no |  | The cache behavior of the distribution.<br>The following cache behaviors can be specified:<br>- `cache` - This option is best for static sites. When specified, your distribution caches and serves your entire website as static content. This behavior is ideal for websites with static content that doesn't change depending on who views it, or for websites that don't use cookies, headers, or query strings to personalize content.<br>- `dont-cache` - This option is best for sites that serve a mix of static and dynamic content. When specified, your distribution caches and serve only the content that is specified in the distribution's `CacheBehaviorPerPath` parameter. This behavior is ideal for websites or web applications that use cookies, headers, and query strings to personalize content for individual users. |

### CacheBehaviorPerPath

- Kind: structure
- Describes the per-path cache behavior of an Amazon Lightsail content delivery network (CDN) distribution.<br>A per-path cache behavior is used to override, or add an exception to, the default cache behavior of a distribution. For example, if the `cacheBehavior` is set to `cache`, then a per-path cache behavior can be used to specify a directory, file, or file type that your distribution will cache. Alternately, if the distribution's `cacheBehavior` is `dont-cache`, then a per-path cache behavior can be used to specify a directory, file, or file type that your distribution will not cache.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `path` | string | no |  | The path to a directory or file to cached, or not cache. Use an asterisk symbol to specify wildcard directories (`path/to/assets/*`), and file types (`*.html, *jpg, *js`). Directories and file paths are case-sensitive.<br>Examples:<br>- Specify the following to cache all files in the document root of an Apache web server running on a Lightsail instance.<br>`var/www/html/`<br>- Specify the following file to cache only the index page in the document root of an Apache web server.<br>`var/www/html/index.html`<br>- Specify the following to cache only the .html files in the document root of an Apache web server.<br>`var/www/html/*.html`<br>- Specify the following to cache only the .jpg, .png, and .gif files in the images sub-directory of the document root of an Apache web server.<br>`var/www/html/images/*.jpg`<br>`var/www/html/images/*.png`<br>`var/www/html/images/*.gif`<br>Specify the following to cache all files in the images sub-directory of the document root of an Apache web server.<br>`var/www/html/images/` |
| `behavior` | [BehaviorEnum](shapes-1.md#behaviorenum) | no |  | The cache behavior for the specified path.<br>You can specify one of the following per-path cache behaviors:<br>- `cache` - This behavior caches the specified path.<br>- `dont-cache` - This behavior doesn't cache the specified path. |

### CertificateDomainValidationStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING_VALIDATION` |  |
| `FAILED` |  |
| `SUCCESS` |  |

### CertificateProvider

- Kind: enum

| Value | Description |
|---|---|
| `LetsEncrypt` |  |

### CertificateStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING_VALIDATION` |  |
| `ISSUED` |  |
| `INACTIVE` |  |
| `EXPIRED` |  |
| `VALIDATION_TIMED_OUT` |  |
| `REVOKED` |  |
| `FAILED` |  |

### CloudFormationStackRecordSourceInfo

- Kind: structure
- Describes the source of a CloudFormation stack record (i.e., the export snapshot record).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceType` | [CloudFormationStackRecordSourceType](shapes-1.md#cloudformationstackrecordsourcetype) | no |  | The Lightsail resource type (`ExportSnapshotRecord`). |
| `name` | string | no | pattern `\S` | The name of the record. |
| `arn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the export snapshot record. |

### CloudFormationStackRecordSourceType

- Kind: enum

| Value | Description |
|---|---|
| `ExportSnapshotRecord` |  |

### ComparisonOperator

- Kind: enum

| Value | Description |
|---|---|
| `GreaterThanOrEqualToThreshold` |  |
| `GreaterThanThreshold` |  |
| `LessThanThreshold` |  |
| `LessThanOrEqualToThreshold` |  |

### ContactMethodStatus

- Kind: enum

| Value | Description |
|---|---|
| `PendingVerification` |  |
| `Valid` |  |
| `Invalid` |  |

### ContactMethodVerificationProtocol

- Kind: enum

| Value | Description |
|---|---|
| `Email` |  |

### ContactProtocol

- Kind: enum

| Value | Description |
|---|---|
| `Email` |  |
| `SMS` |  |

### Container

- Kind: structure
- Describes the settings of a container that will be launched, or that is launched, to an Amazon Lightsail container service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `image` | string | no |  | The name of the image used for the container.<br>Container images sourced from your Lightsail container service, that are registered and stored on your service, start with a colon (`:`). For example, if your container service name is `container-service-1`, the container image label is `mystaticsite`, and you want to use the third (`3`) version of the registered container image, then you should specify `:container-service-1.mystaticsite.3`. To use the latest version of a container image, specify `latest` instead of a version number (for example, `:container-service-1.mystaticsite.latest`). Lightsail will automatically use the highest numbered version of the registered container image.<br>Container images sourced from a public registry like Docker Hub don't start with a colon. For example, `nginx:latest` or `nginx`.<br>Important:<br>The container image must be built for the `linux/amd64` platform, because Amazon Lightsail container services run on the `x86_64` architecture. An image built for another platform fails to start, and the deployment fails. |
| `command` | list<string> | no |  | The launch command for the container. |
| `environment` | map<string, string> | no |  | The environment variables of the container. |
| `ports` | map<string, [ContainerServiceProtocol](shapes-1.md#containerserviceprotocol)> | no |  | The open firewall ports of the container. |

### ContainerImage

- Kind: structure
- Describes a container image that is registered to an Amazon Lightsail container service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `image` | string | no |  | The name of the container image. |
| `digest` | string | no |  | The digest of the container image. |
| `createdAt` | timestamp | no |  | The timestamp when the container image was created. |

### ContainerServiceDeployment

- Kind: structure
- Describes a container deployment configuration of an Amazon Lightsail container service.<br>A deployment specifies the settings, such as the ports and launch command, of containers that are deployed to your container service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `version` | integer | no |  | The version number of the deployment. |
| `state` | [ContainerServiceDeploymentState](shapes-1.md#containerservicedeploymentstate) | no |  | The state of the deployment.<br>A deployment can be in one of the following states:<br>- `ACTIVATING` - The deployment is being created.<br>- `ACTIVE` - The deployment was successfully created, and it's currently running on the container service. The container service can have only one deployment in an active state at a time.<br>- `INACTIVE` - The deployment was previously successfully created, but it is not currently running on the container service.<br>- `FAILED` - The deployment failed. Use the `GetContainerLog` action to view the log events for the containers in the deployment to try to determine the reason for the failure. |
| `containers` | map<string, [Container](shapes-1.md#container)> | no |  | An object that describes the configuration for the containers of the deployment. |
| `publicEndpoint` | [ContainerServiceEndpoint](shapes-1.md#containerserviceendpoint) | no |  | An object that describes the endpoint of the deployment. |
| `createdAt` | timestamp | no |  | The timestamp when the deployment was created. |

### ContainerServiceDeploymentRequest

- Kind: structure
- Describes a container deployment configuration of an Amazon Lightsail container service.<br>A deployment specifies the settings, such as the ports and launch command, of containers that are deployed to your container service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `containers` | map<string, [Container](shapes-1.md#container)> | no |  | An object that describes the configuration for the containers of the deployment. |
| `publicEndpoint` | [EndpointRequest](shapes-1.md#endpointrequest) | no |  | An object that describes the endpoint of the deployment. |

### ContainerServiceDeploymentState

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVATING` |  |
| `ACTIVE` |  |
| `INACTIVE` |  |
| `FAILED` |  |

### ContainerServiceECRImagePullerRole

- Kind: structure
- Describes the activation status of the role that you can use to grant an Amazon Lightsail container service access to Amazon Elastic Container Registry (Amazon ECR) private repositories.<br>When activated, Lightsail creates an Identity and Access Management (IAM) role for the specified Lightsail container service. You can use the ARN of the role to create a trust relationship between your Lightsail container service and an Amazon ECR private repository in your Amazon Web Services account. This allows your container service to pull images from Amazon ECR private repositories. For more information, see [Configuring access to an Amazon ECR private repository for an Amazon Lightsail container service](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-container-service-ecr-private-repo-access) in the Amazon Lightsail Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `isActive` | boolean | no |  | A Boolean value that indicates whether the role is activated. |
| `principalArn` | string | no |  | The Amazon Resource Name (ARN) of the role, if it is activated. |

### ContainerServiceECRImagePullerRoleRequest

- Kind: structure
- Describes a request to activate or deactivate the role that you can use to grant an Amazon Lightsail container service access to Amazon Elastic Container Registry (Amazon ECR) private repositories.<br>When activated, Lightsail creates an Identity and Access Management (IAM) role for the specified Lightsail container service. You can use the ARN of the role to create a trust relationship between your Lightsail container service and an Amazon ECR private repository in your Amazon Web Services account. This allows your container service to pull images from Amazon ECR private repositories. For more information, see [Configuring access to an Amazon ECR private repository for an Amazon Lightsail container service](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-container-service-ecr-private-repo-access) in the Amazon Lightsail Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `isActive` | boolean | no |  | A Boolean value that indicates whether to activate the role. |

### ContainerServiceEndpoint

- Kind: structure
- Describes the public endpoint configuration of a deployment of an Amazon Lightsail container service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `containerName` | string | no |  | The name of the container entry of the deployment that the endpoint configuration applies to. |
| `containerPort` | integer | no |  | The port of the specified container to which traffic is forwarded to. |
| `healthCheck` | [ContainerServiceHealthCheckConfig](shapes-1.md#containerservicehealthcheckconfig) | no |  | An object that describes the health check configuration of the container. |

### ContainerServiceHealthCheckConfig

- Kind: structure
- Describes the health check configuration of an Amazon Lightsail container service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `healthyThreshold` | integer | no |  | The number of consecutive health checks successes required before moving the container to the `Healthy` state. The default value is `2`. |
| `unhealthyThreshold` | integer | no |  | The number of consecutive health check failures required before moving the container to the `Unhealthy` state. The default value is `2`. |
| `timeoutSeconds` | integer | no |  | The amount of time, in seconds, during which no response means a failed health check. You can specify between 2 and 60 seconds. The default value is `2`. |
| `intervalSeconds` | integer | no |  | The approximate interval, in seconds, between health checks of an individual container. You can specify between 5 and 300 seconds. The default value is `5`. |
| `path` | string | no |  | The path on the container on which to perform the health check. The default value is `/`. |
| `successCodes` | string | no |  | The HTTP codes to use when checking for a successful response from a container. You can specify values between `200` and `499`. You can specify multiple values (for example, `200,202`) or a range of values (for example, `200-299`). |

### ContainerServiceLogEvent

- Kind: structure
- Describes the log events of a container of an Amazon Lightsail container service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `createdAt` | timestamp | no |  | The timestamp when the container service log event was created. |
| `message` | string | no |  | The message of the container service log event. |

### ContainerServiceMetricName

- Kind: enum

| Value | Description |
|---|---|
| `CPUUtilization` |  |
| `MemoryUtilization` |  |

### ContainerServicePower

- Kind: structure
- Describes the powers that can be specified for an Amazon Lightsail container service.<br>The power specifies the amount of RAM, the number of vCPUs, and the base price of the container service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `powerId` | string | no |  | The ID of the power (`nano-1`). |
| `price` | float | no |  | The monthly price of the power in USD. |
| `cpuCount` | float | no |  | The number of vCPUs included in the power. |
| `ramSizeInGb` | float | no |  | The amount of RAM (in GB) of the power. |
| `name` | string | no |  | The friendly name of the power (`nano`). |
| `isActive` | boolean | no |  | A Boolean value indicating whether the power is active and can be specified for container services. |

### ContainerServicePowerName

- Kind: enum

| Value | Description |
|---|---|
| `nano` |  |
| `micro` |  |
| `small` |  |
| `medium` |  |
| `large` |  |
| `xlarge` |  |

### ContainerServiceProtocol

- Kind: enum

| Value | Description |
|---|---|
| `HTTP` |  |
| `HTTPS` |  |
| `TCP` |  |
| `UDP` |  |

### ContainerServiceRegistryLogin

- Kind: structure
- Describes the sign-in credentials for the container image registry of an Amazon Lightsail account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `username` | string | no |  | The container service registry username to use to push container images to the container image registry of a Lightsail account. |
| `password` | string | no | sensitive | The container service registry password to use to push container images to the container image registry of a Lightsail account |
| `expiresAt` | timestamp | no |  | The timestamp of when the container image registry sign-in credentials expire.<br>The log in credentials expire 12 hours after they are created, at which point you will need to create a new set of log in credentials using the `CreateContainerServiceRegistryLogin` action. |
| `registry` | string | no |  | The address to use to push container images to the container image registry of a Lightsail account. |

### ContainerServiceState

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `READY` |  |
| `RUNNING` |  |
| `UPDATING` |  |
| `DELETING` |  |
| `DISABLED` |  |
| `DEPLOYING` |  |

### ContainerServiceStateDetail

- Kind: structure
- Describes the current state of a container service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | [ContainerServiceStateDetailCode](shapes-1.md#containerservicestatedetailcode) | no |  | The state code of the container service.<br>The following state codes are possible:<br>- The following state codes are possible if your container service is in a `DEPLOYING` or `UPDATING` state:<br>- `CREATING_SYSTEM_RESOURCES` - The system resources for your container service are being created.<br>- `CREATING_NETWORK_INFRASTRUCTURE` - The network infrastructure for your container service are being created.<br>- `PROVISIONING_CERTIFICATE` - The SSL/TLS certificate for your container service is being created.<br>- `PROVISIONING_SERVICE` - Your container service is being provisioned.<br>- `CREATING_DEPLOYMENT` - Your deployment is being created on your container service.<br>- `EVALUATING_HEALTH_CHECK` - The health of your deployment is being evaluated.<br>- `ACTIVATING_DEPLOYMENT` - Your deployment is being activated.<br>- The following state codes are possible if your container service is in a `PENDING` state:<br>- `CERTIFICATE_LIMIT_EXCEEDED` - The SSL/TLS certificate required for your container service exceeds the maximum number of certificates allowed for your account.<br>- `UNKNOWN_ERROR` - An error was experienced when your container service was being created. |
| `message` | string | no |  | A message that provides more information for the state code.<br>Note:<br>The state detail is populated only when a container service is in a `PENDING`, `DEPLOYING`, or `UPDATING` state. |

### ContainerServiceStateDetailCode

- Kind: enum

| Value | Description |
|---|---|
| `CREATING_SYSTEM_RESOURCES` |  |
| `CREATING_NETWORK_INFRASTRUCTURE` |  |
| `PROVISIONING_CERTIFICATE` |  |
| `PROVISIONING_SERVICE` |  |
| `CREATING_DEPLOYMENT` |  |
| `EVALUATING_HEALTH_CHECK` |  |
| `ACTIVATING_DEPLOYMENT` |  |
| `CERTIFICATE_LIMIT_EXCEEDED` |  |
| `UNKNOWN_ERROR` |  |

### CookieObject

- Kind: structure
- Describes whether an Amazon Lightsail content delivery network (CDN) distribution forwards cookies to the origin and, if so, which ones.<br>For the cookies that you specify, your distribution caches separate versions of the specified content based on the cookie values in viewer requests.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `option` | [ForwardValues](shapes-1.md#forwardvalues) | no |  | Specifies which cookies to forward to the distribution's origin for a cache behavior: `all`, `none`, or `allow-list` to forward only the cookies specified in the `cookiesAllowList` parameter. |
| `cookiesAllowList` | list<string> | no |  | The specific cookies to forward to your distribution's origin. |

### Currency

- Kind: enum

| Value | Description |
|---|---|
| `USD` |  |

### DestinationInfo

- Kind: structure
- Describes the destination of a record.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | pattern `\S` | The ID of the resource created at the destination. |
| `service` | string | no | pattern `\S` | The destination service of the record. |

### DiskInfo

- Kind: structure
- Describes a disk.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The disk name. |
| `path` | string | no | pattern `\S` | The disk path. |
| `sizeInGb` | integer | no |  | The size of the disk in GB (`32`). |
| `isSystemDisk` | boolean | no |  | A Boolean value indicating whether this disk is a system disk (has an operating system loaded on it). |

### DiskMap

- Kind: structure
- Describes a block storage disk mapping.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `originalDiskPath` | string | no | pattern `\S` | The original disk path exposed to the instance (for example, `/dev/sdh`). |
| `newDiskName` | string | no | pattern `^\w[\w\-]*\w$` | The new disk name (`my-new-disk`). |

### DiskSnapshotInfo

- Kind: structure
- Describes a disk snapshot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sizeInGb` | integer | no |  | The size of the disk in GB (`32`). |

### DiskSnapshotState

- Kind: enum

| Value | Description |
|---|---|
| `pending` |  |
| `completed` |  |
| `error` |  |
| `unknown` |  |

### DiskState

- Kind: enum

| Value | Description |
|---|---|
| `pending` |  |
| `error` |  |
| `available` |  |
| `in-use` |  |
| `unknown` |  |

### DistributionBundle

- Kind: structure
- Describes the specifications of a distribution bundle.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bundleId` | string | no |  | The ID of the bundle. |
| `name` | string | no |  | The name of the distribution bundle. |
| `price` | float | no |  | The monthly price, in US dollars, of the bundle. |
| `transferPerMonthInGb` | integer | no |  | The monthly network transfer quota of the bundle. |
| `isActive` | boolean | no |  | Indicates whether the bundle is active, and can be specified for a new or existing distribution. |

### DistributionCustomErrorResponse

- Kind: structure
- Describes a custom error response for a Lightsail distribution. A custom error response specifies the page that the distribution returns to the viewer. It also specifies the HTTP status code that the distribution sends when the origin responds with a given HTTP error code.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `errorCode` | integer | no |  | The HTTP error code from the origin that triggers the custom error response (for example, `403` or `404`). |
| `responseCode` | string | no |  | The HTTP status code that the distribution returns to the viewer for the custom error response. |
| `responsePagePath` | string | no |  | The path to the custom error page that the distribution returns to the viewer (for example, `/404.html`). The path must begin with a forward slash (`/`) and reference an object that is available from the origin. |
| `errorCachingMinTTL` | long | no |  | The minimum time, in seconds, that the distribution caches the custom error response before requesting the object again from the origin. If you don't specify a value, the default is `10` seconds. |

### DistributionMetricName

- Kind: enum

| Value | Description |
|---|---|
| `Requests` |  |
| `BytesDownloaded` |  |
| `BytesUploaded` |  |
| `TotalErrorRate` |  |
| `Http4xxErrorRate` |  |
| `Http5xxErrorRate` |  |
| `WafAllowedRequests` |  |
| `WafBlockedRequests` |  |

### DnsRecordCreationState

- Kind: structure
- Describes the creation state of the canonical name (CNAME) records that are automatically added by Amazon Lightsail to the DNS of a domain to validate domain ownership for an SSL/TLS certificate.<br>When you create an SSL/TLS certificate for a Lightsail resource, you must add a set of CNAME records to the DNS of the domains for the certificate to validate that you own the domains. Lightsail can automatically add the CNAME records to the DNS of the domain if the DNS zone for the domain exists within your Lightsail account. If automatic record addition fails, or if you manage the DNS of your domain using a third-party service, then you must manually add the CNAME records to the DNS of your domain. For more information, see [Verify an SSL/TLS certificate in Amazon Lightsail](https://docs.aws.amazon.com/lightsail/latest/userguide/verify-tls-ssl-certificate-using-dns-cname-https) in the Amazon Lightsail Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | [DnsRecordCreationStateCode](shapes-1.md#dnsrecordcreationstatecode) | no |  | The status code for the automated DNS record creation.<br>Following are the possible values:<br>- `SUCCEEDED` - The validation records were successfully added to the domain.<br>- `STARTED` - The automatic DNS record creation has started.<br>- `FAILED` - The validation records failed to be added to the domain. |
| `message` | string | no |  | The message that describes the reason for the status code. |

### DnsRecordCreationStateCode

- Kind: enum

| Value | Description |
|---|---|
| `SUCCEEDED` |  |
| `STARTED` |  |
| `FAILED` |  |

### DomainEntry

- Kind: structure
- Describes a domain recordset entry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | pattern `\S` | The ID of the domain recordset entry. |
| `name` | string | no |  | The name of the domain. |
| `target` | string | no |  | The target IP address (`192.0.2.0`), or AWS name server (`ns-111.awsdns-22.com.`).<br>For Lightsail load balancers, the value looks like `ab1234c56789c6b86aba6fb203d443bc-123456789.us-east-2.elb.amazonaws.com`. For Lightsail distributions, the value looks like `exampled1182ne.cloudfront.net`. For Lightsail container services, the value looks like `container-service-1.example23scljs.us-west-2.cs.amazonlightsail.com`. Be sure to also set `isAlias` to `true` when setting up an A record for a Lightsail load balancer, distribution, or container service. |
| `isAlias` | boolean | no |  | When `true`, specifies whether the domain entry is an alias used by the Lightsail load balancer, Lightsail container service, Lightsail content delivery network (CDN) distribution, or another Amazon Web Services resource. You can include an alias (A type) record in your request, which points to the DNS name of a load balancer, container service, CDN distribution, or other Amazon Web Services resource and routes traffic to that resource. |
| `type` | string | no |  | The type of domain entry, such as address for IPv4 (A), address for IPv6 (AAAA), canonical name (CNAME), mail exchanger (MX), name server (NS), start of authority (SOA), service locator (SRV), or text (TXT).<br>The following domain entry types can be used:<br>- `A`<br>- `AAAA`<br>- `CNAME`<br>- `MX`<br>- `NS`<br>- `SOA`<br>- `SRV`<br>- `TXT` |
| `options` | map<string, string> | no | deprecated | (Discontinued) The options for the domain entry.<br>Note:<br>In releases prior to November 29, 2017, this parameter was not included in the API response. It is now discontinued. |

### EndpointRequest

- Kind: structure
- Describes the settings of a public endpoint for an Amazon Lightsail container service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `containerName` | string | yes |  | The name of the container for the endpoint. |
| `containerPort` | integer | yes |  | The port of the container to which traffic is forwarded to. |
| `healthCheck` | [ContainerServiceHealthCheckConfig](shapes-1.md#containerservicehealthcheckconfig) | no |  | An object that describes the health check configuration of the container. |

### ExportSnapshotRecordSourceInfo

- Kind: structure
- Describes the source of an export snapshot record.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceType` | [ExportSnapshotRecordSourceType](shapes-1.md#exportsnapshotrecordsourcetype) | no |  | The Lightsail resource type (`InstanceSnapshot` or `DiskSnapshot`). |
| `createdAt` | timestamp | no |  | The date when the source instance or disk snapshot was created. |
| `name` | string | no | pattern `\S` | The name of the source instance or disk snapshot. |
| `arn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the source instance or disk snapshot. |
| `fromResourceName` | string | no | pattern `\S` | The name of the snapshot's source instance or disk. |
| `fromResourceArn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the snapshot's source instance or disk. |
| `instanceSnapshotInfo` | [InstanceSnapshotInfo](shapes-1.md#instancesnapshotinfo) | no |  | A list of objects describing an instance snapshot. |
| `diskSnapshotInfo` | [DiskSnapshotInfo](shapes-1.md#disksnapshotinfo) | no |  | A list of objects describing a disk snapshot. |

### ExportSnapshotRecordSourceType

- Kind: enum

| Value | Description |
|---|---|
| `InstanceSnapshot` |  |
| `DiskSnapshot` |  |

### ForwardValues

- Kind: enum

| Value | Description |
|---|---|
| `none` |  |
| `allow-list` |  |
| `all` |  |

### HeaderEnum

- Kind: enum

| Value | Description |
|---|---|
| `Accept` |  |
| `Accept-Charset` |  |
| `Accept-Datetime` |  |
| `Accept-Encoding` |  |
| `Accept-Language` |  |
| `Authorization` |  |
| `CloudFront-Forwarded-Proto` |  |
| `CloudFront-Is-Desktop-Viewer` |  |
| `CloudFront-Is-Mobile-Viewer` |  |
| `CloudFront-Is-SmartTV-Viewer` |  |
| `CloudFront-Is-Tablet-Viewer` |  |
| `CloudFront-Viewer-Country` |  |
| `Host` |  |
| `Origin` |  |
| `Referer` |  |

### HeaderObject

- Kind: structure
- Describes the request headers that a Lightsail distribution bases caching on.<br>For the headers that you specify, your distribution caches separate versions of the specified content based on the header values in viewer requests. For example, suppose viewer requests for `logo.jpg` contain a custom `product` header that has a value of either `acme` or `apex`, and you configure your distribution to cache your content based on values in the `product` header. Your distribution forwards the `product` header to the origin and caches the response from the origin once for each header value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `option` | [ForwardValues](shapes-1.md#forwardvalues) | no |  | The headers that you want your distribution to forward to your origin and base caching on.<br>You can configure your distribution to do one of the following:<br>- `all` - Forward all headers to your origin.<br>- `none` - Forward only the default headers.<br>- `allow-list` - Forward only the headers you specify using the `headersAllowList` parameter. |
| `headersAllowList` | list<[HeaderEnum](shapes-1.md#headerenum)> | no |  | The specific headers to forward to your distribution's origin. |

### HostKeyAttributes

- Kind: structure
- Describes the public SSH host keys or the RDP certificate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `algorithm` | string | no |  | The SSH host key algorithm or the RDP certificate format.<br>For SSH host keys, the algorithm may be `ssh-rsa`, `ecdsa-sha2-nistp256`, `ssh-ed25519`, etc. For RDP certificates, the algorithm is always `x509-cert`. |
| `publicKey` | string | no |  | The public SSH host key or the RDP certificate. |
| `witnessedAt` | timestamp | no |  | The time that the SSH host key or RDP certificate was recorded by Lightsail. |
| `fingerprintSHA1` | string | no |  | The SHA-1 fingerprint of the returned SSH host key or RDP certificate.<br>- Example of an SHA-1 SSH fingerprint:<br>`SHA1:1CHH6FaAaXjtFOsR/t83vf91SR0`<br>- Example of an SHA-1 RDP fingerprint:<br>`af:34:51:fe:09:f0:e0:da:b8:4e:56:ca:60:c2:10:ff:38:06:db:45` |
| `fingerprintSHA256` | string | no |  | The SHA-256 fingerprint of the returned SSH host key or RDP certificate.<br>- Example of an SHA-256 SSH fingerprint:<br>`SHA256:KTsMnRBh1IhD17HpdfsbzeGA4jOijm5tyXsMjKVbB8o`<br>- Example of an SHA-256 RDP fingerprint:<br>`03:9b:36:9f:4b:de:4e:61:70:fc:7c:c9:78:e7:d2:1a:1c:25:a8:0c:91:f6:7c:e4:d6:a0:85:c8:b4:53:99:68` |
| `notValidBefore` | timestamp | no |  | The returned RDP certificate is valid after this point in time.<br>This value is listed only for RDP certificates. |
| `notValidAfter` | timestamp | no |  | The returned RDP certificate is not valid after this point in time.<br>This value is listed only for RDP certificates. |

### HttpEndpoint

- Kind: enum

| Value | Description |
|---|---|
| `disabled` |  |
| `enabled` |  |

### HttpProtocolIpv6

- Kind: enum

| Value | Description |
|---|---|
| `disabled` |  |
| `enabled` |  |

### HttpTokens

- Kind: enum

| Value | Description |
|---|---|
| `optional` |  |
| `required` |  |

### InstanceAccessProtocol

- Kind: enum

| Value | Description |
|---|---|
| `ssh` |  |
| `rdp` |  |

### InstanceAttributeUpdates

- Kind: structure
- Describes the attributes to update on a Lightsail instance when it starts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bundleId` | string | no | pattern `\S` | The ID of the bundle to update the instance to.<br>Specify one of the following values for the bundle ID:<br>- `auto` – Updates an instance that runs on a previous-generation bundle to the newer-generation equivalent of that bundle. For example, specify `auto` to update an instance that runs on `small_2_0` to `small_3_0`.<br>- Newer-generation bundle ID – Updates an instance that runs on a previous-generation bundle to the specified bundle. For example, specify `small_3_0` to update an instance that runs on `small_2_0` to `small_3_0`.<br>- Original bundle ID – Updates an instance to the previous-generation bundle that it ran on before an earlier update. For example, specify `small_2_0` to return an instance that runs on `small_3_0` to `small_2_0`.<br>Note:<br>The instance must be in the `stopped` state to update its bundle.<br>There is no additional cost to update an instance to a newer-generation bundle. |

### InstanceHealthReason

- Kind: enum

| Value | Description |
|---|---|
| `Lb.RegistrationInProgress` |  |
| `Lb.InitialHealthChecking` |  |
| `Lb.InternalError` |  |
| `Instance.ResponseCodeMismatch` |  |
| `Instance.Timeout` |  |
| `Instance.FailedHealthChecks` |  |
| `Instance.NotRegistered` |  |
| `Instance.NotInUse` |  |
| `Instance.DeregistrationInProgress` |  |
| `Instance.InvalidState` |  |
| `Instance.IpUnusable` |  |

### InstanceHealthState

- Kind: enum

| Value | Description |
|---|---|
| `initial` |  |
| `healthy` |  |
| `unhealthy` |  |
| `unused` |  |
| `draining` |  |
| `unavailable` |  |

### InstanceHealthStatus

- Kind: structure
- Describes the status of an Amazon Lightsail instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [InstanceHealthStatusValue](shapes-1.md#instancehealthstatusvalue) | no |  | The status.<br>The following values are possible:<br>- `ok` - All checks are passing. The instance is reachable.<br>- `impaired` - One or more checks have failed.<br>- `initializing` - The instance was recently started, and the checks are in progress.<br>- `insufficient-data` - There isn't enough data yet to determine the result.<br>- `not-applicable` - The check doesn't apply because the instance isn't running. |
| `details` | list<[InstanceHealthStatusDetail](shapes-1.md#instancehealthstatusdetail)> | no |  | The system instance health or instance health. |

### InstanceHealthStatusDetail

- Kind: structure
- Describes the instance status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [InstanceHealthStatusDetailName](shapes-1.md#instancehealthstatusdetailname) | no |  | The type of instance status. The only possible value is `reachability`. |
| `status` | [InstanceHealthStatusDetailValue](shapes-1.md#instancehealthstatusdetailvalue) | no |  | The status.<br>The following values are possible:<br>- `passed` - The check passed.<br>- `failed` - The check failed.<br>- `initializing` - The check is in progress.<br>- `insufficient-data` - There isn't enough data yet to determine the result. |
| `impairedSince` | timestamp | no |  | The time when a status check failed. For an instance that was launched and impaired, this is the time when the instance was launched. |

### InstanceHealthStatusDetailName

- Kind: enum

| Value | Description |
|---|---|
| `reachability` |  |

### InstanceHealthStatusDetailValue

- Kind: enum

| Value | Description |
|---|---|
| `passed` |  |
| `failed` |  |
| `insufficient-data` |  |
| `initializing` |  |

### InstanceHealthStatusValue

- Kind: enum

| Value | Description |
|---|---|
| `ok` |  |
| `impaired` |  |
| `initializing` |  |
| `insufficient-data` |  |
| `not-applicable` |  |

### InstanceHealthSummary

- Kind: structure
- Describes information about the health of the instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `instanceName` | string | no | pattern `^\w[\w\-]*\w$` | The name of the Lightsail instance for which you are requesting health check data. |
| `instanceHealth` | [InstanceHealthState](shapes-1.md#instancehealthstate) | no |  | Describes the overall instance health. Valid values are below. |
| `instanceHealthReason` | [InstanceHealthReason](shapes-1.md#instancehealthreason) | no |  | More information about the instance health. If the `instanceHealth` is `healthy`, then an `instanceHealthReason` value is not provided.<br>If `instanceHealth` is `initial`, the `instanceHealthReason` value can be one of the following:<br>- `Lb.RegistrationInProgress` - The target instance is in the process of being registered with the load balancer.<br>- `Lb.InitialHealthChecking` - The Lightsail load balancer is still sending the target instance the minimum number of health checks required to determine its health status.<br>If `instanceHealth` is `unhealthy`, the `instanceHealthReason` value can be one of the following:<br>- `Instance.ResponseCodeMismatch` - The health checks did not return an expected HTTP code.<br>- `Instance.Timeout` - The health check requests timed out.<br>- `Instance.FailedHealthChecks` - The health checks failed because the connection to the target instance timed out, the target instance response was malformed, or the target instance failed the health check for an unknown reason.<br>- `Lb.InternalError` - The health checks failed due to an internal error.<br>If `instanceHealth` is `unused`, the `instanceHealthReason` value can be one of the following:<br>- `Instance.NotRegistered` - The target instance is not registered with the target group.<br>- `Instance.NotInUse` - The target group is not used by any load balancer, or the target instance is in an Availability Zone that is not enabled for its load balancer.<br>- `Instance.IpUnusable` - The target IP address is reserved for use by a Lightsail load balancer.<br>- `Instance.InvalidState` - The target is in the stopped or terminated state.<br>If `instanceHealth` is `draining`, the `instanceHealthReason` value can be one of the following:<br>- `Instance.DeregistrationInProgress` - The target instance is in the process of being deregistered and the deregistration delay period has not expired. |

### InstanceMetadataOptions

- Kind: structure
- The metadata options for the instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `state` | [InstanceMetadataState](shapes-1.md#instancemetadatastate) | no |  | The state of the metadata option changes.<br>The following states are possible:<br>- `pending` - The metadata options are being updated. The instance is not yet ready to process metadata traffic with the new selection.<br>- `applied` - The metadata options have been successfully applied to the instance. |
| `httpTokens` | [HttpTokens](shapes-1.md#httptokens) | no |  | The state of token usage for your instance metadata requests.<br>If the state is `optional`, you can choose whether to retrieve instance metadata with a signed token header on your request. If you retrieve the IAM role credentials without a token, the version 1.0 role credentials are returned. If you retrieve the IAM role credentials by using a valid signed token, the version 2.0 role credentials are returned.<br>If the state is `required`, you must send a signed token header with all instance metadata retrieval requests. In this state, retrieving the IAM role credential always returns the version 2.0 credentials. The version 1.0 credentials are not available.<br>Important:<br>Not all instance blueprints in Lightsail support version 2.0 credentials. Use the `MetadataNoToken` instance metric to track the number of calls to the instance metadata service that are using version 1.0 credentials. For more information, see [Viewing instance metrics in Amazon Lightsail](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-viewing-instance-health-metrics) in the Amazon Lightsail Developer Guide. |
| `httpEndpoint` | [HttpEndpoint](shapes-1.md#httpendpoint) | no |  | Indicates whether the HTTP metadata endpoint on your instances is enabled or disabled.<br>If the value is `disabled`, you cannot access your instance metadata. |
| `httpPutResponseHopLimit` | integer | no |  | The desired HTTP PUT response hop limit for instance metadata requests. A larger number means that the instance metadata requests can travel farther. |
| `httpProtocolIpv6` | [HttpProtocolIpv6](shapes-1.md#httpprotocolipv6) | no |  | Indicates whether the IPv6 endpoint for the instance metadata service is enabled or disabled. |

### InstanceMetadataState

- Kind: enum

| Value | Description |
|---|---|
| `pending` |  |
| `applied` |  |

### InstanceMetricName

- Kind: enum

| Value | Description |
|---|---|
| `CPUUtilization` |  |
| `NetworkIn` |  |
| `NetworkOut` |  |
| `StatusCheckFailed` |  |
| `StatusCheckFailed_Instance` |  |
| `StatusCheckFailed_System` |  |
| `BurstCapacityTime` |  |
| `BurstCapacityPercentage` |  |
| `MetadataNoToken` |  |
| `DiskReadOps` |  |
| `DiskWriteOps` |  |
| `DiskReadBytes` |  |
| `DiskWriteBytes` |  |
| `DiskTotalReadTime` |  |
| `DiskTotalWriteTime` |  |
| `DiskQueueLength` |  |

### InstancePlatform

- Kind: enum

| Value | Description |
|---|---|
| `LINUX_UNIX` |  |
| `WINDOWS` |  |

### InstanceSnapshotInfo

- Kind: structure
- Describes an instance snapshot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `fromBundleId` | string | no | pattern `\S` | The bundle ID from which the source instance was created (`micro_x_x`). |
| `fromBlueprintId` | string | no | pattern `\S` | The blueprint ID from which the source instance (`amazon_linux_2023`). |
| `fromDiskInfo` | list<[DiskInfo](shapes-1.md#diskinfo)> | no |  | A list of objects describing the disks that were attached to the source instance. |

### InstanceSnapshotState

- Kind: enum

| Value | Description |
|---|---|
| `pending` |  |
| `error` |  |
| `available` |  |

### InstanceState

- Kind: structure
- Describes the virtual private server (or instance) status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | integer | no |  | The status code for the instance. |
| `name` | string | no |  | The state of the instance (`running` or `pending`). |

### InvalidInputException

- Kind: structure (error, client, HTTP 400)
- Lightsail throws this exception when user input does not conform to the validation rules of an input field.<br>Note:<br>Domain and distribution APIs are only available in the N. Virginia (`us-east-1`) Amazon Web Services Region. Please set your Amazon Web Services Region configuration to `us-east-1` to create, view, or edit these resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | string | no |  |  |
| `docs` | string | no |  |  |
| `message` | string | no |  |  |
| `tip` | string | no |  |  |

### IpAddressType

- Kind: enum

| Value | Description |
|---|---|
| `dualstack` |  |
| `ipv4` |  |
| `ipv6` |  |

### LightsailDistributionSubdomain

- Kind: structure
- Describes the Lightsail subdomain of a distribution. The distribution is reachable at the subdomain's web address, which is the subdomain followed by `amazonlightsail.com`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The subdomain (for example, `mysite`), not its web address. |
| `state` | [LightsailDistributionSubdomainStateEnum](shapes-1.md#lightsaildistributionsubdomainstateenum) | yes |  | The state of the subdomain for the distribution.<br>The following states are possible:<br>- `Creating` – The subdomain is being created.<br>- `Attaching` – The subdomain is being associated with the distribution.<br>- `Attached` – The subdomain is associated with the distribution.<br>- `Error` – The subdomain couldn't be created or associated with the distribution. For more information, see the `errorCode` and `errorDetails` parameters. |
| `errorCode` | string | no |  | The error code that describes why the subdomain is in the `Error` state. |
| `errorDetails` | string | no |  | The details of the error that caused the subdomain to be in the `Error` state. |

### LightsailDistributionSubdomainStateEnum

- Kind: enum

| Value | Description |
|---|---|
| `Creating` |  |
| `Attaching` |  |
| `Attached` |  |
| `Error` |  |

### LoadBalancerAttributeName

- Kind: enum

| Value | Description |
|---|---|
| `HealthCheckPath` |  |
| `SessionStickinessEnabled` |  |
| `SessionStickiness_LB_CookieDurationSeconds` |  |
| `HttpsRedirectionEnabled` |  |
| `TlsPolicyName` |  |

### LoadBalancerMetricName

- Kind: enum

| Value | Description |
|---|---|
| `ClientTLSNegotiationErrorCount` |  |
| `HealthyHostCount` |  |
| `UnhealthyHostCount` |  |
| `HTTPCode_LB_4XX_Count` |  |
| `HTTPCode_LB_5XX_Count` |  |
| `HTTPCode_Instance_2XX_Count` |  |
| `HTTPCode_Instance_3XX_Count` |  |
| `HTTPCode_Instance_4XX_Count` |  |
| `HTTPCode_Instance_5XX_Count` |  |
| `InstanceResponseTime` |  |
| `RejectedConnectionCount` |  |
| `RequestCount` |  |

### LoadBalancerProtocol

- Kind: enum

| Value | Description |
|---|---|
| `HTTP_HTTPS` |  |
| `HTTP` |  |

### LoadBalancerState

- Kind: enum

| Value | Description |
|---|---|
| `active` |  |
| `provisioning` |  |
| `active_impaired` |  |
| `failed` |  |
| `unknown` |  |

### LoadBalancerTlsCertificateDnsRecordCreationState

- Kind: structure
- An object that describes the state of the canonical name (CNAME) records that are automatically added by Lightsail to the DNS of the domain to validate domain ownership.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | [LoadBalancerTlsCertificateDnsRecordCreationStateCode](shapes-1.md#loadbalancertlscertificatednsrecordcreationstatecode) | no |  | The status code for the automated DNS record creation.<br>Following are the possible values:<br>- `SUCCEEDED` - The validation records were successfully added.<br>- `STARTED` - The automatic DNS record creation has started.<br>- `FAILED` - The validation record addition failed. |
| `message` | string | no |  | The message that describes the reason for the status code. |

### LoadBalancerTlsCertificateDnsRecordCreationStateCode

- Kind: enum

| Value | Description |
|---|---|
| `SUCCEEDED` |  |
| `STARTED` |  |
| `FAILED` |  |

### LoadBalancerTlsCertificateDomainStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING_VALIDATION` |  |
| `FAILED` |  |
| `SUCCESS` |  |

### LoadBalancerTlsCertificateDomainValidationOption

- Kind: structure
- Contains information about the domain names on an SSL/TLS certificate that you will use to validate domain ownership.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainName` | string | no |  | The fully qualified domain name in the certificate request. |
| `validationStatus` | [LoadBalancerTlsCertificateDomainStatus](shapes-1.md#loadbalancertlscertificatedomainstatus) | no |  | The status of the domain validation. Valid values are listed below. |

### LoadBalancerTlsCertificateDomainValidationRecord

- Kind: structure
- Describes the validation record of each domain name in the SSL/TLS certificate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | pattern `\S` | A fully qualified domain name in the certificate. For example, `example.com`. |
| `type` | string | no | pattern `\S` | The type of validation record. For example, `CNAME` for domain validation. |
| `value` | string | no | pattern `\S` | The value for that type. |
| `validationStatus` | [LoadBalancerTlsCertificateDomainStatus](shapes-1.md#loadbalancertlscertificatedomainstatus) | no |  | The validation status. Valid values are listed below. |
| `domainName` | string | no |  | The domain name against which your SSL/TLS certificate was validated. |
| `dnsRecordCreationState` | [LoadBalancerTlsCertificateDnsRecordCreationState](shapes-1.md#loadbalancertlscertificatednsrecordcreationstate) | no |  | An object that describes the state of the canonical name (CNAME) records that are automatically added by Lightsail to the DNS of a domain to validate domain ownership. |

### LoadBalancerTlsCertificateFailureReason

- Kind: enum

| Value | Description |
|---|---|
| `NO_AVAILABLE_CONTACTS` |  |
| `ADDITIONAL_VERIFICATION_REQUIRED` |  |
| `DOMAIN_NOT_ALLOWED` |  |
| `INVALID_PUBLIC_DOMAIN` |  |
| `OTHER` |  |

### LoadBalancerTlsCertificateRenewalStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING_AUTO_RENEWAL` |  |
| `PENDING_VALIDATION` |  |
| `SUCCESS` |  |
| `FAILED` |  |

### LoadBalancerTlsCertificateRenewalSummary

- Kind: structure
- Contains information about the status of Lightsail's managed renewal for the certificate.<br>The renewal status of the certificate.<br>The following renewal status are possible:<br>- `PendingAutoRenewal` - Lightsail is attempting to automatically validate the domain names in the certificate. No further action is required.<br>- `PendingValidation` - Lightsail couldn't automatically validate one or more domain names in the certificate. You must take action to validate these domain names or the certificate won't be renewed. If you used DNS validation, check to make sure your certificate's domain validation records exist in your domain's DNS, and that your certificate remains in use.<br>- `Success` - All domain names in the certificate are validated, and Lightsail renewed the certificate. No further action is required.<br>- `Failed` - One or more domain names were not validated before the certificate expired, and Lightsail did not renew the certificate. You can request a new certificate using the `CreateCertificate` action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `renewalStatus` | [LoadBalancerTlsCertificateRenewalStatus](shapes-1.md#loadbalancertlscertificaterenewalstatus) | no |  | The renewal status of the certificate.<br>The following renewal status are possible:<br>- `PendingAutoRenewal` - Lightsail is attempting to automatically validate the domain names of the certificate. No further action is required.<br>- `PendingValidation` - Lightsail couldn't automatically validate one or more domain names of the certificate. You must take action to validate these domain names or the certificate won't be renewed. Check to make sure your certificate's domain validation records exist in your domain's DNS, and that your certificate remains in use.<br>- `Success` - All domain names in the certificate are validated, and Lightsail renewed the certificate. No further action is required.<br>- `Failed` - One or more domain names were not validated before the certificate expired, and Lightsail did not renew the certificate. You can request a new certificate using the `CreateCertificate` action. |
| `domainValidationOptions` | list<[LoadBalancerTlsCertificateDomainValidationOption](shapes-1.md#loadbalancertlscertificatedomainvalidationoption)> | no |  | Contains information about the validation of each domain name in the certificate, as it pertains to Lightsail's managed renewal. This is different from the initial validation that occurs as a result of the RequestCertificate request. |

### LoadBalancerTlsCertificateRevocationReason

- Kind: enum

| Value | Description |
|---|---|
| `UNSPECIFIED` |  |
| `KEY_COMPROMISE` |  |
| `CA_COMPROMISE` |  |
| `AFFILIATION_CHANGED` |  |
| `SUPERCEDED` |  |
| `CESSATION_OF_OPERATION` |  |
| `CERTIFICATE_HOLD` |  |
| `REMOVE_FROM_CRL` |  |
| `PRIVILEGE_WITHDRAWN` |  |
| `A_A_COMPROMISE` |  |

### LoadBalancerTlsCertificateStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING_VALIDATION` |  |
| `ISSUED` |  |
| `INACTIVE` |  |
| `EXPIRED` |  |
| `VALIDATION_TIMED_OUT` |  |
| `REVOKED` |  |
| `FAILED` |  |
| `UNKNOWN` |  |

### LoadBalancerTlsCertificateSummary

- Kind: structure
- Provides a summary of SSL/TLS certificate metadata.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | pattern `^\w[\w\-]*\w$` | The name of the SSL/TLS certificate. |
| `isAttached` | boolean | no |  | When `true`, the SSL/TLS certificate is attached to the Lightsail load balancer. |

### LoadBalancerTlsPolicy

- Kind: structure
- Describes the TLS security policies that are available for Lightsail load balancers.<br>For more information about load balancer TLS security policies, see [Configuring TLS security policies on your Amazon Lightsail load balancers](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-configure-load-balancer-tls-security-policy) in the Amazon Lightsail Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | pattern `^\w[\w\-]*\w$` | The name of the TLS security policy. |
| `isDefault` | boolean | no |  | A Boolean value that indicates whether the TLS security policy is the default. |
| `description` | string | no |  | The description of the TLS security policy. |
| `protocols` | list<string> | no |  | The protocols used in a given TLS security policy. |
| `ciphers` | list<string> | no |  | The ciphers used by the TLS security policy.<br>The ciphers are listed in order of preference. |

### LogEvent

- Kind: structure
- Describes a database log event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `createdAt` | timestamp | no |  | The timestamp when the database log event was created. |
| `message` | string | no |  | The message of the database log event. |

### MetricName

- Kind: enum

| Value | Description |
|---|---|
| `CPUUtilization` |  |
| `NetworkIn` |  |
| `NetworkOut` |  |
| `StatusCheckFailed` |  |
| `StatusCheckFailed_Instance` |  |
| `StatusCheckFailed_System` |  |
| `ClientTLSNegotiationErrorCount` |  |
| `HealthyHostCount` |  |
| `UnhealthyHostCount` |  |
| `HTTPCode_LB_4XX_Count` |  |
| `HTTPCode_LB_5XX_Count` |  |
| `HTTPCode_Instance_2XX_Count` |  |
| `HTTPCode_Instance_3XX_Count` |  |
| `HTTPCode_Instance_4XX_Count` |  |
| `HTTPCode_Instance_5XX_Count` |  |
| `InstanceResponseTime` |  |
| `RejectedConnectionCount` |  |
| `RequestCount` |  |
| `DatabaseConnections` |  |
| `DiskQueueDepth` |  |
| `FreeStorageSpace` |  |
| `NetworkReceiveThroughput` |  |
| `NetworkTransmitThroughput` |  |
| `FreeableMemory` |  |
| `SwapUsage` |  |
| `BurstCapacityTime` |  |
| `BurstCapacityPercentage` |  |
| `DiskReadOps` |  |
| `DiskWriteOps` |  |
| `DiskReadBytes` |  |
| `DiskWriteBytes` |  |
| `DiskTotalReadTime` |  |
| `DiskTotalWriteTime` |  |
| `DiskQueueLength` |  |

### MetricStatistic

- Kind: enum

| Value | Description |
|---|---|
| `Minimum` |  |
| `Maximum` |  |
| `Sum` |  |
| `Average` |  |
| `SampleCount` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/lightsail/service/2016-11-28/lightsail-2016-11-28.json (api-models-aws commit `2db75858fb106a3570a7f936172e785c7b2f12c1`, 2026-12-23).
- Deprecated: members of the data type `DomainEntry`: `options` is marked deprecated in the Smithy model (`smithy.api#deprecated`, no message).

## Related

- [README](README.md)
