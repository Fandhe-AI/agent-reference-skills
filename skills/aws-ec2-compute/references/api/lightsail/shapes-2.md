---
source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/lightsail/service/2016-11-28/lightsail-2016-11-28.json
---

# Amazon Lightsail data types (lightsail) (part 2/3)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `lightsail`.

Snippet taken from https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/lightsail/service/2016-11-28/lightsail-2016-11-28.json#L21848-L21858 (shape `RelationalDatabaseEngine`, lines 21848-21858 of the model file, verbatim):

```json
    "com.amazonaws.lightsail#RelationalDatabaseEngine": {
      "type": "enum",
      "members": {
        "MYSQL": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "mysql"
          }
        }
      }
    },
```

## Options / Props

### AccessKey

- Kind: structure
- Describes an access key for an Amazon Lightsail bucket.<br>Access keys grant full programmatic access to the specified bucket and its objects. You can have a maximum of two access keys per bucket. Use the [CreateBucketAccessKey](https://docs.aws.amazon.com/lightsail/2016-11-28/api-reference/API_CreateBucketAccessKey.html) action to create an access key for a specific bucket. For more information about access keys, see [Creating access keys for a bucket in Amazon Lightsail](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-creating-bucket-access-keys) in the Amazon Lightsail Developer Guide.<br>Important:<br>The `secretAccessKey` value is returned only in response to the `CreateBucketAccessKey` action. You can get a secret access key only when you first create an access key; you cannot get the secret access key later. If you lose the secret access key, you must create a new access key.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accessKeyId` | string | no | length 20..20; pattern `^[A-Z0-9]{20}$`; sensitive | The ID of the access key. |
| `secretAccessKey` | string | no | pattern `\S`; sensitive | The secret access key used to sign requests.<br>You should store the secret access key in a safe location. We recommend that you delete the access key if the secret access key is compromised. |
| `status` | [StatusType](shapes-2.md#statustype) | no |  | The status of the access key.<br>A status of `Active` means that the key is valid, while `Inactive` means it is not. |
| `createdAt` | timestamp | no |  | The timestamp when the access key was created. |
| `lastUsed` | [AccessKeyLastUsed](shapes-1.md#accesskeylastused) | no |  | An object that describes the last time the access key was used.<br>Note:<br>This object does not include data in the response of a [CreateBucketAccessKey](https://docs.aws.amazon.com/lightsail/2016-11-28/api-reference/API_CreateBucketAccessKey.html) action. If the access key has not been used, the `region` and `serviceName` values are `N/A`, and the `lastUsedDate` value is null. |

### AddOnRequest

- Kind: structure
- Describes a request to enable, modify, or disable an add-on for an Amazon Lightsail resource.<br>Note:<br>An additional cost may be associated with enabling add-ons. For more information, see the [Lightsail pricing page](https://aws.amazon.com/lightsail/pricing/).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `addOnType` | [AddOnType](shapes-1.md#addontype) | yes |  | The add-on type. |
| `autoSnapshotAddOnRequest` | [AutoSnapshotAddOnRequest](shapes-1.md#autosnapshotaddonrequest) | no |  | An object that represents additional parameters when enabling or modifying the automatic snapshot add-on. |
| `stopInstanceOnIdleRequest` | [StopInstanceOnIdleRequest](shapes-2.md#stopinstanceonidlerequest) | no |  | An object that represents additional parameters when enabling or modifying the `StopInstanceOnIdle` add-on.<br>Important:<br>This object only applies to Lightsail for Research resources. |

### Bucket

- Kind: structure
- Describes an Amazon Lightsail bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceType` | string | no | pattern `\S` | The Lightsail resource type of the bucket. |
| `accessRules` | [AccessRules](shapes-1.md#accessrules) | no |  | An object that describes the access rules of the bucket. |
| `arn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the bucket. |
| `bundleId` | string | no | pattern `\S` | The ID of the bundle currently applied to the bucket.<br>A bucket bundle specifies the monthly cost, storage space, and data transfer quota for a bucket.<br>Use the [UpdateBucketBundle](https://docs.aws.amazon.com/lightsail/2016-11-28/api-reference/API_UpdateBucketBundle.html) action to change the bundle of a bucket. |
| `createdAt` | timestamp | no |  | The timestamp when the distribution was created. |
| `url` | string | no | pattern `\S` | The URL of the bucket. |
| `location` | [ResourceLocation](shapes-2.md#resourcelocation) | no |  | An object that describes the location of the bucket, such as the Amazon Web Services Region and Availability Zone. |
| `name` | string | no | length 3..54; pattern `^[a-z0-9][a-z0-9-]{1,52}[a-z0-9]$` | The name of the bucket. |
| `supportCode` | string | no | pattern `\S` | The support code for a bucket. Include this code in your email to support when you have questions about a Lightsail bucket. This code enables our support team to look up your Lightsail information more easily. |
| `tags` | list<[Tag](shapes-2.md#tag)> | no |  | The tag keys and optional values for the bucket. For more information, see [Tags in Amazon Lightsail](https://lightsail.aws.amazon.com/ls/docs/en/articles/amazon-lightsail-tags) in the Amazon Lightsail Developer Guide. |
| `objectVersioning` | string | no | pattern `\S` | Indicates whether object versioning is enabled for the bucket.<br>The following options can be configured:<br>- `Enabled` - Object versioning is enabled.<br>- `Suspended` - Object versioning was previously enabled but is currently suspended. Existing object versions are retained.<br>- `NeverEnabled` - Object versioning has never been enabled. |
| `ableToUpdateBundle` | boolean | no |  | Indicates whether the bundle that is currently applied to a bucket can be changed to another bundle.<br>You can update a bucket's bundle only one time within a monthly Amazon Web Services billing cycle.<br>Use the [UpdateBucketBundle](https://docs.aws.amazon.com/lightsail/2016-11-28/api-reference/API_UpdateBucketBundle.html) action to change a bucket's bundle. |
| `readonlyAccessAccounts` | list<string> | no | length 0..10 | An array of strings that specify the Amazon Web Services account IDs that have read-only access to the bucket. |
| `resourcesReceivingAccess` | list<[ResourceReceivingAccess](shapes-2.md#resourcereceivingaccess)> | no |  | An array of objects that describe Lightsail instances that have access to the bucket.<br>Use the [SetResourceAccessForBucket](https://docs.aws.amazon.com/lightsail/2016-11-28/api-reference/API_SetResourceAccessForBucket.html) action to update the instances that have access to a bucket. |
| `state` | [BucketState](shapes-1.md#bucketstate) | no |  | An object that describes the state of the bucket. |
| `accessLogConfig` | [BucketAccessLogConfig](shapes-1.md#bucketaccesslogconfig) | no |  | An object that describes the access log configuration for the bucket. |
| `cors` | [BucketCorsConfig](shapes-1.md#bucketcorsconfig) | no |  | An array of cross-origin resource sharing (CORS) rules that identify origins and the HTTP methods that can be executed on your bucket. This field is only included in the response when CORS configuration is requested or when updating CORS configuration. For more information, see [Configuring cross-origin resource sharing (CORS)](https://docs.aws.amazon.com/lightsail/latest/userguide/configure-cors.html). |

### CacheSettings

- Kind: structure
- Describes the cache settings of an Amazon Lightsail content delivery network (CDN) distribution.<br>These settings apply only to your distribution's `cacheBehaviors` (including the `defaultCacheBehavior`) that have a `behavior` of `cache`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `defaultTTL` | long | no |  | The default amount of time that objects stay in the distribution's cache before the distribution forwards another request to the origin to determine whether the content has been updated.<br>Note:<br>The value specified applies only when the origin does not add HTTP headers such as `Cache-Control max-age`, `Cache-Control s-maxage`, and `Expires` to objects. |
| `minimumTTL` | long | no |  | The minimum amount of time that objects stay in the distribution's cache before the distribution forwards another request to the origin to determine whether the object has been updated.<br>A value of `0` must be specified for `minimumTTL` if the distribution is configured to forward all headers to the origin. |
| `maximumTTL` | long | no |  | The maximum amount of time that objects stay in the distribution's cache before the distribution forwards another request to the origin to determine whether the object has been updated.<br>The value specified applies only when the origin adds HTTP headers such as `Cache-Control max-age`, `Cache-Control s-maxage`, and `Expires` to objects. |
| `allowedHTTPMethods` | string | no | pattern `\S` | The HTTP methods that are processed and forwarded to the distribution's origin.<br>You can specify the following options:<br>- `GET,HEAD` - The distribution forwards the `GET` and `HEAD` methods.<br>- `GET,HEAD,OPTIONS` - The distribution forwards the `GET`, `HEAD`, and `OPTIONS` methods.<br>- `GET,HEAD,OPTIONS,PUT,PATCH,POST,DELETE` - The distribution forwards the `GET`, `HEAD`, `OPTIONS`, `PUT`, `PATCH`, `POST`, and `DELETE` methods.<br>If you specify the third option, you might need to restrict access to your distribution's origin so users can't perform operations that you don't want them to. For example, you might not want users to have permission to delete objects from your origin. |
| `cachedHTTPMethods` | string | no | pattern `\S` | The HTTP method responses that are cached by your distribution.<br>You can specify the following options:<br>- `GET,HEAD` - The distribution caches responses to the `GET` and `HEAD` methods.<br>- `GET,HEAD,OPTIONS` - The distribution caches responses to the `GET`, `HEAD`, and `OPTIONS` methods. |
| `forwardedCookies` | [CookieObject](shapes-1.md#cookieobject) | no |  | An object that describes the cookies that are forwarded to the origin. Your content is cached based on the cookies that are forwarded. |
| `forwardedHeaders` | [HeaderObject](shapes-1.md#headerobject) | no |  | An object that describes the headers that are forwarded to the origin. Your content is cached based on the headers that are forwarded. |
| `forwardedQueryStrings` | [QueryStringObject](shapes-2.md#querystringobject) | no |  | An object that describes the query strings that are forwarded to the origin. Your content is cached based on the query strings that are forwarded. |

### Certificate

- Kind: structure
- Describes the full details of an Amazon Lightsail SSL/TLS certificate.<br>Note:<br>To get a summary of a certificate, use the `GetCertificates` action and omit `includeCertificateDetails` from your request. The response will include only the certificate Amazon Resource Name (ARN), certificate name, domain name, and tags.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the certificate. |
| `name` | string | no |  | The name of the certificate (`my-certificate`). |
| `domainName` | string | no |  | The domain name of the certificate. |
| `status` | [CertificateStatus](shapes-1.md#certificatestatus) | no |  | The validation status of the certificate. |
| `serialNumber` | string | no |  | The serial number of the certificate. |
| `subjectAlternativeNames` | list<string> | no |  | An array of strings that specify the alternate domains (`example2.com`) and subdomains (`blog.example.com`) of the certificate. |
| `domainValidationRecords` | list<[DomainValidationRecord](shapes-2.md#domainvalidationrecord)> | no |  | An array of objects that describe the domain validation records of the certificate. |
| `requestFailureReason` | string | no |  | The validation failure reason, if any, of the certificate.<br>The following failure reasons are possible:<br>- `NO_AVAILABLE_CONTACTS` - This failure applies to email validation, which is not available for Lightsail certificates.<br>- `ADDITIONAL_VERIFICATION_REQUIRED` - Lightsail requires additional information to process this certificate request. This can happen as a fraud-protection measure, such as when the domain ranks within the Alexa top 1000 websites. To provide the required information, use the [Amazon Web Services Support Center](https://console.aws.amazon.com/support/home) to contact Amazon Web Services Support.<br>Note:<br>You cannot request a certificate for Amazon-owned domain names such as those ending in amazonaws.com, cloudfront.net, or elasticbeanstalk.com.<br>- `DOMAIN_NOT_ALLOWED` - One or more of the domain names in the certificate request was reported as an unsafe domain by [VirusTotal](https://www.virustotal.com/gui/home/url). To correct the problem, search for your domain name on the [VirusTotal](https://www.virustotal.com/gui/home/url) website. If your domain is reported as suspicious, see [Google Help for Hacked Websites](https://developers.google.com/web/fundamentals/security/hacked) to learn what you can do.<br>If you believe that the result is a false positive, notify the organization that is reporting the domain. VirusTotal is an aggregate of several antivirus and URL scanners and cannot remove your domain from a block list itself. After you correct the problem and the VirusTotal registry has been updated, request a new certificate.<br>If you see this error and your domain is not included in the VirusTotal list, visit the [Amazon Web Services Support Center](https://console.aws.amazon.com/support/home) and create a case.<br>- `INVALID_PUBLIC_DOMAIN` - One or more of the domain names in the certificate request is not valid. Typically, this is because a domain name in the request is not a valid top-level domain. Try to request a certificate again, correcting any spelling errors or typos that were in the failed request, and ensure that all domain names in the request are for valid top-level domains. For example, you cannot request a certificate for `example.invalidpublicdomain` because `invalidpublicdomain` is not a valid top-level domain.<br>- `OTHER` - Typically, this failure occurs when there is a typographical error in one or more of the domain names in the certificate request. Try to request a certificate again, correcting any spelling errors or typos that were in the failed request. |
| `inUseResourceCount` | integer | no | model default `0` | The number of Lightsail resources that the certificate is attached to. |
| `keyAlgorithm` | string | no |  | The algorithm used to generate the key pair (the public and private key) of the certificate. |
| `createdAt` | timestamp | no |  | The timestamp when the certificate was created. |
| `issuedAt` | timestamp | no |  | The timestamp when the certificate was issued. |
| `issuerCA` | string | no |  | The certificate authority that issued the certificate. |
| `notBefore` | timestamp | no |  | The timestamp when the certificate is first valid. |
| `notAfter` | timestamp | no |  | The timestamp when the certificate expires. |
| `eligibleToRenew` | string | no |  | The renewal eligibility of the certificate. |
| `renewalSummary` | [RenewalSummary](shapes-2.md#renewalsummary) | no |  | An object that describes the status of the certificate renewal managed by Lightsail. |
| `revokedAt` | timestamp | no |  | The timestamp when the certificate was revoked. This value is present only when the certificate status is `REVOKED`. |
| `revocationReason` | string | no |  | The reason the certificate was revoked. This value is present only when the certificate status is `REVOKED`. |
| `tags` | list<[Tag](shapes-2.md#tag)> | no |  | The tag keys and optional values for the resource. For more information about tags in Lightsail, see the [Amazon Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-tags). |
| `supportCode` | string | no |  | The support code. Include this code in your email to support when you have questions about your Lightsail certificate. This code enables our support team to look up your Lightsail information more easily. |

### CertificateSummary

- Kind: structure
- Describes an Amazon Lightsail SSL/TLS certificate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `certificateArn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the certificate. |
| `certificateName` | string | no |  | The name of the certificate. |
| `domainName` | string | no |  | The domain name of the certificate. |
| `certificateDetail` | [Certificate](shapes-2.md#certificate) | no |  | An object that describes a certificate in detail. |
| `tags` | list<[Tag](shapes-2.md#tag)> | no |  | The tag keys and optional values for the resource. For more information about tags in Lightsail, see the [Amazon Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-tags). |

### CloudFormationStackRecord

- Kind: structure
- Describes a CloudFormation stack record created as a result of the `create cloud formation stack` action.<br>A CloudFormation stack record provides information about the AWS CloudFormation stack used to create a new Amazon Elastic Compute Cloud instance from an exported Lightsail instance snapshot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | pattern `^\w[\w\-]*\w$` | The name of the CloudFormation stack record. It starts with `CloudFormationStackRecord` followed by a GUID. |
| `arn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the CloudFormation stack record. |
| `createdAt` | timestamp | no |  | The date when the CloudFormation stack record was created. |
| `location` | [ResourceLocation](shapes-2.md#resourcelocation) | no |  | A list of objects describing the Availability Zone and Amazon Web Services Region of the CloudFormation stack record. |
| `resourceType` | [ResourceType](shapes-2.md#resourcetype) | no |  | The Lightsail resource type (`CloudFormationStackRecord`). |
| `state` | [RecordState](shapes-2.md#recordstate) | no |  | The current state of the CloudFormation stack record. |
| `sourceInfo` | list<[CloudFormationStackRecordSourceInfo](shapes-1.md#cloudformationstackrecordsourceinfo)> | no |  | A list of objects describing the source of the CloudFormation stack record. |
| `destinationInfo` | [DestinationInfo](shapes-1.md#destinationinfo) | no |  | A list of objects describing the destination service, which is AWS CloudFormation, and the Amazon Resource Name (ARN) of the AWS CloudFormation stack. |

### ContactMethod

- Kind: structure
- Describes a contact method.<br>A contact method is a way to send you notifications. For more information, see [Notifications in Amazon Lightsail](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-notifications).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `contactEndpoint` | string | no | pattern `\S` | The destination of the contact method, such as an email address or a mobile phone number. |
| `status` | [ContactMethodStatus](shapes-1.md#contactmethodstatus) | no |  | The current status of the contact method.<br>A contact method has the following possible status:<br>- `PendingVerification` - The contact method has not yet been verified, and the verification has not yet expired.<br>- `Valid` - The contact method has been verified.<br>- `InValid` - An attempt was made to verify the contact method, but the verification has expired. |
| `protocol` | [ContactProtocol](shapes-1.md#contactprotocol) | no |  | The protocol of the contact method, such as email or SMS (text messaging). |
| `name` | string | no | pattern `^\w[\w\-]*\w$` | The name of the contact method. |
| `arn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the contact method. |
| `createdAt` | timestamp | no |  | The timestamp when the contact method was created. |
| `location` | [ResourceLocation](shapes-2.md#resourcelocation) | no |  | An object that describes the location of the contact method, such as the Amazon Web Services Region and Availability Zone. |
| `resourceType` | [ResourceType](shapes-2.md#resourcetype) | no |  | The Lightsail resource type of the contact method. |
| `supportCode` | string | no |  | The support code. Include this code in your email to support when you have questions about your Lightsail contact method. This code enables our support team to look up your Lightsail information more easily. |
| `tags` | list<[Tag](shapes-2.md#tag)> | no |  | The tag keys and optional values for the resource. For more information about tags in Lightsail, see the [Amazon Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-tags). |

### ContainerService

- Kind: structure
- Describes an Amazon Lightsail container service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `containerServiceName` | string | no | length 1..63; pattern `^[a-z0-9]{1,2}\|[a-z0-9][a-z0-9-]+[a-z0-9]$` | The name of the container service. |
| `arn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the container service. |
| `createdAt` | timestamp | no |  | The timestamp when the container service was created. |
| `location` | [ResourceLocation](shapes-2.md#resourcelocation) | no |  | An object that describes the location of the container service, such as the Amazon Web Services Region and Availability Zone. |
| `resourceType` | [ResourceType](shapes-2.md#resourcetype) | no |  | The Lightsail resource type of the container service. |
| `tags` | list<[Tag](shapes-2.md#tag)> | no |  | The tag keys and optional values for the resource. For more information about tags in Lightsail, see the [Amazon Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-tags). |
| `power` | [ContainerServicePowerName](shapes-1.md#containerservicepowername) | no |  | The power specification of the container service.<br>The power specifies the amount of RAM, the number of vCPUs, and the base price of the container service. |
| `powerId` | string | no |  | The ID of the power of the container service. |
| `state` | [ContainerServiceState](shapes-1.md#containerservicestate) | no |  | The current state of the container service.<br>The following container service states are possible:<br>- `PENDING` - The container service is being created.<br>- `READY` - The container service is running but it does not have an active container deployment.<br>- `DEPLOYING` - The container service is launching a container deployment.<br>- `RUNNING` - The container service is running and it has an active container deployment.<br>- `UPDATING` - The container service capacity or its custom domains are being updated.<br>- `DELETING` - The container service is being deleted.<br>- `DISABLED` - The container service is disabled, and its active deployment and containers, if any, are shut down. |
| `stateDetail` | [ContainerServiceStateDetail](shapes-1.md#containerservicestatedetail) | no |  | An object that describes the current state of the container service.<br>Note:<br>The state detail is populated only when a container service is in a `PENDING`, `DEPLOYING`, or `UPDATING` state. |
| `scale` | integer | no | range 1..20 | The scale specification of the container service.<br>The scale specifies the allocated compute nodes of the container service. |
| `currentDeployment` | [ContainerServiceDeployment](shapes-1.md#containerservicedeployment) | no |  | An object that describes the current container deployment of the container service. |
| `nextDeployment` | [ContainerServiceDeployment](shapes-1.md#containerservicedeployment) | no |  | An object that describes the next deployment of the container service.<br>This value is `null` when there is no deployment in a `pending` state. |
| `isDisabled` | boolean | no |  | A Boolean value indicating whether the container service is disabled. |
| `principalArn` | string | no |  | The principal ARN of the container service.<br>The principal ARN can be used to create a trust relationship between your standard Amazon Web Services account and your Lightsail container service. This allows you to give your service permission to access resources in your standard Amazon Web Services account. |
| `privateDomainName` | string | no |  | The private domain name of the container service.<br>The private domain name is accessible only by other resources within the default virtual private cloud (VPC) of your Lightsail account. |
| `publicDomainNames` | map<string, list<string>> | no |  | The public domain name of the container service, such as `example.com` and `www.example.com`.<br>You can specify up to four public domain names for a container service. The domain names that you specify are used when you create a deployment with a container configured as the public endpoint of your container service.<br>If you don't specify public domain names, then you can use the default domain of the container service.<br>Important:<br>You must create and validate an SSL/TLS certificate before you can use public domain names with your container service. Use the `CreateCertificate` action to create a certificate for the public domain names you want to use with your container service.<br>See `CreateContainerService` or `UpdateContainerService` for information about how to specify public domain names for your Lightsail container service. |
| `url` | string | no |  | The publicly accessible URL of the container service.<br>If no public endpoint is specified in the `currentDeployment`, this URL returns a 404 response. |
| `privateRegistryAccess` | [PrivateRegistryAccess](shapes-2.md#privateregistryaccess) | no |  | An object that describes the configuration for the container service to access private container image repositories, such as Amazon Elastic Container Registry (Amazon ECR) private repositories.<br>For more information, see [Configuring access to an Amazon ECR private repository for an Amazon Lightsail container service](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-container-service-ecr-private-repo-access) in the Amazon Lightsail Developer Guide. |

### Disk

- Kind: structure
- Describes a block storage disk.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | pattern `^\w[\w\-]*\w$` | The unique name of the disk. |
| `arn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the disk. |
| `supportCode` | string | no |  | The support code. Include this code in your email to support when you have questions about an instance or another resource in Lightsail. This code enables our support team to look up your Lightsail information more easily. |
| `createdAt` | timestamp | no |  | The date when the disk was created. |
| `location` | [ResourceLocation](shapes-2.md#resourcelocation) | no |  | The AWS Region and Availability Zone where the disk is located. |
| `resourceType` | [ResourceType](shapes-2.md#resourcetype) | no |  | The Lightsail resource type (`Disk`). |
| `tags` | list<[Tag](shapes-2.md#tag)> | no |  | The tag keys and optional values for the resource. For more information about tags in Lightsail, see the [Amazon Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-tags). |
| `addOns` | list<[AddOn](shapes-1.md#addon)> | no |  | An array of objects representing the add-ons enabled on the disk. |
| `sizeInGb` | integer | no |  | The size of the disk in GB. |
| `isSystemDisk` | boolean | no |  | A Boolean value indicating whether this disk is a system disk (has an operating system loaded on it). |
| `iops` | integer | no |  | The input/output operations per second (IOPS) of the disk. |
| `path` | string | no |  | The disk path. |
| `state` | [DiskState](shapes-1.md#diskstate) | no |  | Describes the status of the disk. |
| `attachedTo` | string | no | pattern `^\w[\w\-]*\w$` | The resources to which the disk is attached. |
| `isAttached` | boolean | no |  | A Boolean value indicating whether the disk is attached. |
| `attachmentState` | string | no | deprecated | (Discontinued) The attachment state of the disk.<br>Note:<br>In releases prior to November 14, 2017, this parameter returned `attached` for system disks in the API response. It is now discontinued, but still included in the response. Use `isAttached` instead. |
| `gbInUse` | integer | no | deprecated | (Discontinued) The number of GB in use by the disk.<br>Note:<br>In releases prior to November 14, 2017, this parameter was not included in the API response. It is now discontinued. |
| `autoMountStatus` | [AutoMountStatus](shapes-1.md#automountstatus) | no |  | The status of automatically mounting a storage disk to a virtual computer.<br>Important:<br>This parameter only applies to Lightsail for Research resources. |

### DiskSnapshot

- Kind: structure
- Describes a block storage disk snapshot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | pattern `^\w[\w\-]*\w$` | The name of the disk snapshot (`my-disk-snapshot`). |
| `arn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the disk snapshot. |
| `supportCode` | string | no |  | The support code. Include this code in your email to support when you have questions about an instance or another resource in Lightsail. This code enables our support team to look up your Lightsail information more easily. |
| `createdAt` | timestamp | no |  | The date when the disk snapshot was created. |
| `location` | [ResourceLocation](shapes-2.md#resourcelocation) | no |  | The AWS Region and Availability Zone where the disk snapshot was created. |
| `resourceType` | [ResourceType](shapes-2.md#resourcetype) | no |  | The Lightsail resource type (`DiskSnapshot`). |
| `tags` | list<[Tag](shapes-2.md#tag)> | no |  | The tag keys and optional values for the resource. For more information about tags in Lightsail, see the [Amazon Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-tags). |
| `sizeInGb` | integer | no |  | The size of the disk in GB. |
| `state` | [DiskSnapshotState](shapes-1.md#disksnapshotstate) | no |  | The status of the disk snapshot operation. |
| `progress` | string | no |  | The progress of the snapshot. |
| `fromDiskName` | string | no | pattern `^\w[\w\-]*\w$` | The unique name of the source disk from which the disk snapshot was created. |
| `fromDiskArn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the source disk from which the disk snapshot was created. |
| `fromInstanceName` | string | no | pattern `^\w[\w\-]*\w$` | The unique name of the source instance from which the disk (system volume) snapshot was created. |
| `fromInstanceArn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the source instance from which the disk (system volume) snapshot was created. |
| `isFromAutoSnapshot` | boolean | no |  | A Boolean value indicating whether the snapshot was created from an automatic snapshot. |
| `fullSnapshotSizeInBytes` | long | no |  | The full size of the disk snapshot, in bytes. This is the total amount of data stored for the snapshot, including the data that it references from earlier snapshots of the same disk.<br>Important:<br>This is not the incremental size of the snapshot. This is the full snapshot size and represents the size of all the blocks that were written to the source volume at the time the snapshot was created.<br>This value is not returned while the snapshot is being created. |

### Domain

- Kind: structure
- Describes a domain where you are storing recordsets.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | pattern `^\w[\w\-]*\w$` | The name of the domain. |
| `arn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the domain recordset (`arn:aws:lightsail:global:123456789101:Domain/824cede0-abc7-4f84-8dbc-12345EXAMPLE`). |
| `supportCode` | string | no |  | The support code. Include this code in your email to support when you have questions about an instance or another resource in Lightsail. This code enables our support team to look up your Lightsail information more easily. |
| `createdAt` | timestamp | no |  | The date when the domain recordset was created. |
| `location` | [ResourceLocation](shapes-2.md#resourcelocation) | no |  | The AWS Region and Availability Zones where the domain recordset was created. |
| `resourceType` | [ResourceType](shapes-2.md#resourcetype) | no |  | The resource type. |
| `tags` | list<[Tag](shapes-2.md#tag)> | no |  | The tag keys and optional values for the resource. For more information about tags in Lightsail, see the [Amazon Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-tags). |
| `domainEntries` | list<[DomainEntry](shapes-1.md#domainentry)> | no |  | An array of key-value pairs containing information about the domain entries. |
| `registeredDomainDelegationInfo` | [RegisteredDomainDelegationInfo](shapes-2.md#registereddomaindelegationinfo) | no |  | An object that describes the state of the Route 53 domain delegation to a Lightsail DNS zone. |

### DomainValidationRecord

- Kind: structure
- Describes the domain name system (DNS) records that you must add to the DNS of your registered domain to validate ownership for an Amazon Lightsail SSL/TLS certificate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainName` | string | no |  | The domain name of the certificate validation record. For example, `example.com` or `www.example.com`. |
| `resourceRecord` | [ResourceRecord](shapes-2.md#resourcerecord) | no |  | An object that describes the DNS records to add to your domain's DNS to validate it for the certificate. |
| `dnsRecordCreationState` | [DnsRecordCreationState](shapes-1.md#dnsrecordcreationstate) | no |  | An object that describes the state of the canonical name (CNAME) records that are automatically added by Lightsail to the DNS of the domain to validate domain ownership. |
| `validationStatus` | [CertificateDomainValidationStatus](shapes-1.md#certificatedomainvalidationstatus) | no |  | The validation status of the record. |

### ExportSnapshotRecord

- Kind: structure
- Describes an export snapshot record.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | pattern `^\w[\w\-]*\w$` | The export snapshot record name. |
| `arn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the export snapshot record. |
| `createdAt` | timestamp | no |  | The date when the export snapshot record was created. |
| `location` | [ResourceLocation](shapes-2.md#resourcelocation) | no |  | The AWS Region and Availability Zone where the export snapshot record is located. |
| `resourceType` | [ResourceType](shapes-2.md#resourcetype) | no |  | The Lightsail resource type (`ExportSnapshotRecord`). |
| `state` | [RecordState](shapes-2.md#recordstate) | no |  | The state of the export snapshot record. |
| `sourceInfo` | [ExportSnapshotRecordSourceInfo](shapes-1.md#exportsnapshotrecordsourceinfo) | no |  | A list of objects describing the source of the export snapshot record. |
| `destinationInfo` | [DestinationInfo](shapes-1.md#destinationinfo) | no |  | A list of objects describing the destination of the export snapshot record. |

### InputOrigin

- Kind: structure
- Describes the origin resource of an Amazon Lightsail content delivery network (CDN) distribution.<br>An origin can be a Lightsail instance, bucket, container service, or load balancer. A distribution pulls content from an origin, caches it, and serves it to viewers via a worldwide network of edge servers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | pattern `^\w[\w\-]*\w$` | The name of the origin resource. |
| `regionName` | [RegionName](shapes-2.md#regionname) | no |  | The AWS Region name of the origin resource. |
| `protocolPolicy` | [OriginProtocolPolicyEnum](shapes-2.md#originprotocolpolicyenum) | no |  | The protocol that your Amazon Lightsail distribution uses when establishing a connection with your origin to pull content. |
| `responseTimeout` | integer | no |  | The amount of time, in seconds, that the distribution waits for a response after forwarding a request to the origin. The minimum timeout is 1 second, the maximum is 60 seconds, and the default (if you don't specify otherwise) is 30 seconds. |
| `ipAddressType` | [OriginIpAddressTypeEnum](shapes-2.md#originipaddresstypeenum) | no |  | The IP address type that the distribution uses when connecting to the origin.<br>The possible values are `ipv4` for IPv4 only, `ipv6` for IPv6 only, and `dualstack` for IPv4 and IPv6. |

### Instance

- Kind: structure
- Describes an instance (a virtual private server).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | pattern `^\w[\w\-]*\w$` | The name the user gave the instance (`Amazon_Linux_2023-1`). |
| `arn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the instance (`arn:aws:lightsail:us-east-2:123456789101:Instance/244ad76f-8aad-4741-809f-12345EXAMPLE`). |
| `supportCode` | string | no |  | The support code. Include this code in your email to support when you have questions about an instance or another resource in Lightsail. This code enables our support team to look up your Lightsail information more easily. |
| `createdAt` | timestamp | no |  | The timestamp when the instance was created (`1479734909.17`) in Unix time format. |
| `location` | [ResourceLocation](shapes-2.md#resourcelocation) | no |  | The region name and Availability Zone where the instance is located. |
| `resourceType` | [ResourceType](shapes-2.md#resourcetype) | no |  | The type of resource (usually `Instance`). |
| `tags` | list<[Tag](shapes-2.md#tag)> | no |  | The tag keys and optional values for the resource. For more information about tags in Lightsail, see the [Amazon Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-tags). |
| `blueprintId` | string | no | pattern `\S` | The blueprint ID (`amazon_linux_2023`). |
| `blueprintName` | string | no | pattern `\S` | The friendly name of the blueprint (`Amazon Linux 2023`). |
| `bundleId` | string | no | pattern `\S` | The bundle for the instance (`micro_x_x`). |
| `addOns` | list<[AddOn](shapes-1.md#addon)> | no |  | An array of objects representing the add-ons enabled on the instance. |
| `isStaticIp` | boolean | no |  | A Boolean value indicating whether this instance has a static IP assigned to it. |
| `privateIpAddress` | string | no | pattern `^([0-9]{1,3}\.){3}[0-9]{1,3}$` | The private IP address of the instance. |
| `publicIpAddress` | string | no | pattern `^([0-9]{1,3}\.){3}[0-9]{1,3}$` | The public IP address of the instance. |
| `ipv6Addresses` | list<string> | no |  | The IPv6 addresses of the instance. |
| `ipAddressType` | [IpAddressType](shapes-1.md#ipaddresstype) | no |  | The IP address type of the instance.<br>The possible values are `ipv4` for IPv4 only, `ipv6` for IPv6 only, and `dualstack` for IPv4 and IPv6. |
| `hardware` | [InstanceHardware](shapes-2.md#instancehardware) | no |  | The size of the vCPU and the amount of RAM for the instance. |
| `networking` | [InstanceNetworking](shapes-2.md#instancenetworking) | no |  | Information about the public ports and monthly data transfer rates for the instance. |
| `state` | [InstanceState](shapes-1.md#instancestate) | no |  | The status code and the state (`running`) for the instance. |
| `username` | string | no | pattern `\S` | The user name for connecting to the instance (`ec2-user`). |
| `sshKeyName` | string | no | pattern `^\w[\w\-]*\w$` | The name of the SSH key being used to connect to the instance (`LightsailDefaultKeyPair`). |
| `metadataOptions` | [InstanceMetadataOptions](shapes-1.md#instancemetadataoptions) | no |  | The metadata options for the Amazon Lightsail instance. |
| `instanceStatus` | [InstanceHealthStatus](shapes-1.md#instancehealthstatus) | no |  | Reports impaired functionality that stems from issues internal to the instance, such as impaired reachability.<br>This value is returned only when you set `includeHealthStatus` to `true` in your request. |
| `systemStatus` | [InstanceHealthStatus](shapes-1.md#instancehealthstatus) | no |  | Reports impaired functionality that stems from issues related to the systems that support an instance, such as hardware failures and network connectivity problems.<br>This value is returned only when you set `includeHealthStatus` to `true` in your request. |

### InstanceAccessDetails

- Kind: structure
- The parameters for gaining temporary access to one of your Amazon Lightsail instances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `certKey` | string | no |  | For SSH access, the public key to use when accessing your instance For OpenSSH clients (command line SSH), you should save this value to `tempkey-cert.pub`. |
| `expiresAt` | timestamp | no |  | For SSH access, the date on which the temporary keys expire. |
| `ipAddress` | string | no | pattern `^([0-9]{1,3}\.){3}[0-9]{1,3}$` | The public IP address of the Amazon Lightsail instance. |
| `ipv6Addresses` | list<string> | no |  | The IPv6 address of the Amazon Lightsail instance. |
| `password` | string | no | sensitive | For RDP access, the password for your Amazon Lightsail instance. Password will be an empty string if the password for your new instance is not ready yet. When you create an instance, it can take up to 15 minutes for the instance to be ready.<br>Note:<br>If you create an instance using any key pair other than the default (`LightsailDefaultKeyPair`), `password` will always be an empty string.<br>If you change the Administrator password on the instance, Lightsail will continue to return the original password value. When accessing the instance using RDP, you need to manually enter the Administrator password after changing it from the default. |
| `passwordData` | [PasswordData](shapes-2.md#passworddata) | no |  | For a Windows Server-based instance, an object with the data you can use to retrieve your password. This is only needed if `password` is empty and the instance is not new (and therefore the password is not ready yet). When you create an instance, it can take up to 15 minutes for the instance to be ready. |
| `privateKey` | string | no | sensitive | For SSH access, the temporary private key. For OpenSSH clients (command line SSH), you should save this value to `tempkey`). |
| `protocol` | [InstanceAccessProtocol](shapes-1.md#instanceaccessprotocol) | no |  | The protocol for these Amazon Lightsail instance access details. |
| `instanceName` | string | no | pattern `^\w[\w\-]*\w$` | The name of this Amazon Lightsail instance. |
| `username` | string | no |  | The user name to use when logging in to the Amazon Lightsail instance. |
| `hostKeys` | list<[HostKeyAttributes](shapes-1.md#hostkeyattributes)> | no |  | Describes the public SSH host keys or the RDP certificate. |

### InstanceEntry

- Kind: structure
- Describes the Amazon Elastic Compute Cloud instance and related resources to be created using the `create cloud formation stack` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourceName` | string | yes | pattern `^\w[\w\-]*\w$` | The name of the export snapshot record, which contains the exported Lightsail instance snapshot that will be used as the source of the new Amazon EC2 instance.<br>Use the `get export snapshot records` operation to get a list of export snapshot records that you can use to create a CloudFormation stack. |
| `instanceType` | string | yes | pattern `\S` | The instance type (`t2.micro`) to use for the new Amazon EC2 instance. |
| `portInfoSource` | [PortInfoSourceType](shapes-2.md#portinfosourcetype) | yes |  | The port configuration to use for the new Amazon EC2 instance.<br>The following configuration options are available:<br>- `DEFAULT` - Use the default firewall settings from the Lightsail instance blueprint. If this is specified, then IPv4 and IPv6 will be configured for the new instance that is created in Amazon EC2.<br>- `INSTANCE` - Use the configured firewall settings from the source Lightsail instance. If this is specified, the new instance that is created in Amazon EC2 will be configured to match the configuration of the source Lightsail instance. For example, if the source instance is configured for dual-stack (IPv4 and IPv6), then IPv4 and IPv6 will be configured for the new instance that is created in Amazon EC2. If the source instance is configured for IPv4 only, then only IPv4 will be configured for the new instance that is created in Amazon EC2.<br>- `NONE` - Use the default Amazon EC2 security group. If this is specified, then only IPv4 will be configured for the new instance that is created in Amazon EC2.<br>- `CLOSED` - All ports closed. If this is specified, then only IPv4 will be configured for the new instance that is created in Amazon EC2.<br>Note:<br>If you configured `lightsail-connect` as a `cidrListAliases` on your instance, or if you chose to allow the Lightsail browser-based SSH or RDP clients to connect to your instance, that configuration is not carried over to your new Amazon EC2 instance. |
| `userData` | string | no |  | A launch script you can create that configures a server with additional user data. For example, you might want to run `apt-get -y update`.<br>Note:<br>Depending on the machine image you choose, the command to get software on your instance varies. Amazon Linux and CentOS use `yum`, Debian and Ubuntu use `apt-get`, and FreeBSD uses `pkg`. |
| `availabilityZone` | string | yes |  | The Availability Zone for the new Amazon EC2 instance. |

### InstanceHardware

- Kind: structure
- Describes the hardware for the instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cpuCount` | integer | no |  | The number of vCPUs the instance has. |
| `disks` | list<[Disk](shapes-2.md#disk)> | no |  | The disks attached to the instance. |
| `ramSizeInGb` | float | no |  | The amount of RAM in GB on the instance (`1.0`). |

### InstanceNetworking

- Kind: structure
- Describes monthly data transfer rates and port information for an instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `monthlyTransfer` | [MonthlyTransfer](shapes-2.md#monthlytransfer) | no |  | The amount of data in GB allocated for monthly data transfers. |
| `ports` | list<[InstancePortInfo](shapes-2.md#instanceportinfo)> | no |  | An array of key-value pairs containing information about the ports on the instance. |

### InstancePortInfo

- Kind: structure
- Describes information about ports for an Amazon Lightsail instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `fromPort` | integer | no | range -1..65535; model default `0` | The first port in a range of open ports on an instance.<br>Allowed ports:<br>- TCP and UDP - `0` to `65535`<br>- ICMP - The ICMP type for IPv4 addresses. For example, specify `8` as the `fromPort` (ICMP type), and `-1` as the `toPort` (ICMP code), to enable ICMP Ping. For more information, see [Control Messages](https://en.wikipedia.org/wiki/Internet_Control_Message_Protocol#Control_messages) on Wikipedia.<br>- ICMPv6 - The ICMP type for IPv6 addresses. For example, specify `128` as the `fromPort` (ICMPv6 type), and `0` as `toPort` (ICMPv6 code). For more information, see [Internet Control Message Protocol for IPv6](https://en.wikipedia.org/wiki/Internet_Control_Message_Protocol_for_IPv6). |
| `toPort` | integer | no | range -1..65535; model default `0` | The last port in a range of open ports on an instance.<br>Allowed ports:<br>- TCP and UDP - `0` to `65535`<br>- ICMP - The ICMP code for IPv4 addresses. For example, specify `8` as the `fromPort` (ICMP type), and `-1` as the `toPort` (ICMP code), to enable ICMP Ping. For more information, see [Control Messages](https://en.wikipedia.org/wiki/Internet_Control_Message_Protocol#Control_messages) on Wikipedia.<br>- ICMPv6 - The ICMP code for IPv6 addresses. For example, specify `128` as the `fromPort` (ICMPv6 type), and `0` as `toPort` (ICMPv6 code). For more information, see [Internet Control Message Protocol for IPv6](https://en.wikipedia.org/wiki/Internet_Control_Message_Protocol_for_IPv6). |
| `protocol` | [NetworkProtocol](shapes-2.md#networkprotocol) | no |  | The IP protocol name.<br>The name can be one of the following:<br>- `tcp` - Transmission Control Protocol (TCP) provides reliable, ordered, and error-checked delivery of streamed data between applications running on hosts communicating by an IP network. If you have an application that doesn't require reliable data stream service, use UDP instead.<br>- `all` - All transport layer protocol types. For more general information, see [Transport layer](https://en.wikipedia.org/wiki/Transport_layer) on Wikipedia.<br>- `udp` - With User Datagram Protocol (UDP), computer applications can send messages (or datagrams) to other hosts on an Internet Protocol (IP) network. Prior communications are not required to set up transmission channels or data paths. Applications that don't require reliable data stream service can use UDP, which provides a connectionless datagram service that emphasizes reduced latency over reliability. If you do require reliable data stream service, use TCP instead.<br>- `icmp` - Internet Control Message Protocol (ICMP) is used to send error messages and operational information indicating success or failure when communicating with an instance. For example, an error is indicated when an instance could not be reached. When you specify `icmp` as the `protocol`, you must specify the ICMP type using the `fromPort` parameter, and ICMP code using the `toPort` parameter.<br>- `icmp6` - Internet Control Message Protocol (ICMP) for IPv6. When you specify `icmp6` as the `protocol`, you must specify the ICMP type using the `fromPort` parameter, and ICMP code using the `toPort` parameter. |
| `accessFrom` | string | no |  | The location from which access is allowed. For example, `Anywhere (0.0.0.0/0)`, or `Custom` if a specific IP address or range of IP addresses is allowed. |
| `accessType` | [PortAccessType](shapes-2.md#portaccesstype) | no |  | The type of access (`Public` or `Private`). |
| `commonName` | string | no |  | The common name of the port information. |
| `accessDirection` | [AccessDirection](shapes-1.md#accessdirection) | no |  | The access direction (`inbound` or `outbound`).<br>Note:<br>Lightsail currently supports only `inbound` access direction. |
| `cidrs` | list<string> | no |  | The IPv4 address, or range of IPv4 addresses (in CIDR notation) that are allowed to connect to an instance through the ports, and the protocol.<br>Note:<br>The `ipv6Cidrs` parameter lists the IPv6 addresses that are allowed to connect to an instance.<br>For more information about CIDR block notation, see [Classless Inter-Domain Routing](https://en.wikipedia.org/wiki/Classless_Inter-Domain_Routing#CIDR_notation) on Wikipedia. |
| `ipv6Cidrs` | list<string> | no |  | The IPv6 address, or range of IPv6 addresses (in CIDR notation) that are allowed to connect to an instance through the ports, and the protocol. Only devices with an IPv6 address can connect to an instance through IPv6; otherwise, IPv4 should be used.<br>Note:<br>The `cidrs` parameter lists the IPv4 addresses that are allowed to connect to an instance.<br>For more information about CIDR block notation, see [Classless Inter-Domain Routing](https://en.wikipedia.org/wiki/Classless_Inter-Domain_Routing#CIDR_notation) on Wikipedia. |
| `cidrListAliases` | list<string> | no |  | An alias that defines access for a preconfigured range of IP addresses.<br>The only alias currently supported is `lightsail-connect`, which allows IP addresses of the browser-based RDP/SSH client in the Lightsail console to connect to your instance. |

### InstancePortState

- Kind: structure
- Describes open ports on an instance, the IP addresses allowed to connect to the instance through the ports, and the protocol.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `fromPort` | integer | no | range -1..65535; model default `0` | The first port in a range of open ports on an instance.<br>Allowed ports:<br>- TCP and UDP - `0` to `65535`<br>- ICMP - The ICMP type for IPv4 addresses. For example, specify `8` as the `fromPort` (ICMP type), and `-1` as the `toPort` (ICMP code), to enable ICMP Ping. For more information, see [Control Messages](https://en.wikipedia.org/wiki/Internet_Control_Message_Protocol#Control_messages) on Wikipedia.<br>- ICMPv6 - The ICMP type for IPv6 addresses. For example, specify `128` as the `fromPort` (ICMPv6 type), and `0` as `toPort` (ICMPv6 code). For more information, see [Internet Control Message Protocol for IPv6](https://en.wikipedia.org/wiki/Internet_Control_Message_Protocol_for_IPv6). |
| `toPort` | integer | no | range -1..65535; model default `0` | The last port in a range of open ports on an instance.<br>Allowed ports:<br>- TCP and UDP - `0` to `65535`<br>- ICMP - The ICMP code for IPv4 addresses. For example, specify `8` as the `fromPort` (ICMP type), and `-1` as the `toPort` (ICMP code), to enable ICMP Ping. For more information, see [Control Messages](https://en.wikipedia.org/wiki/Internet_Control_Message_Protocol#Control_messages) on Wikipedia.<br>- ICMPv6 - The ICMP code for IPv6 addresses. For example, specify `128` as the `fromPort` (ICMPv6 type), and `0` as `toPort` (ICMPv6 code). For more information, see [Internet Control Message Protocol for IPv6](https://en.wikipedia.org/wiki/Internet_Control_Message_Protocol_for_IPv6). |
| `protocol` | [NetworkProtocol](shapes-2.md#networkprotocol) | no |  | The IP protocol name.<br>The name can be one of the following:<br>- `tcp` - Transmission Control Protocol (TCP) provides reliable, ordered, and error-checked delivery of streamed data between applications running on hosts communicating by an IP network. If you have an application that doesn't require reliable data stream service, use UDP instead.<br>- `all` - All transport layer protocol types. For more general information, see [Transport layer](https://en.wikipedia.org/wiki/Transport_layer) on Wikipedia.<br>- `udp` - With User Datagram Protocol (UDP), computer applications can send messages (or datagrams) to other hosts on an Internet Protocol (IP) network. Prior communications are not required to set up transmission channels or data paths. Applications that don't require reliable data stream service can use UDP, which provides a connectionless datagram service that emphasizes reduced latency over reliability. If you do require reliable data stream service, use TCP instead.<br>- `icmp` - Internet Control Message Protocol (ICMP) is used to send error messages and operational information indicating success or failure when communicating with an instance. For example, an error is indicated when an instance could not be reached. When you specify `icmp` as the `protocol`, you must specify the ICMP type using the `fromPort` parameter, and ICMP code using the `toPort` parameter.<br>- `icmp6` - Internet Control Message Protocol (ICMP) for IPv6. When you specify `icmp6` as the `protocol`, you must specify the ICMP type using the `fromPort` parameter, and ICMP code using the `toPort` parameter. |
| `state` | [PortState](shapes-2.md#portstate) | no |  | Specifies whether the instance port is `open` or `closed`.<br>Note:<br>The port state for Lightsail instances is always `open`. |
| `cidrs` | list<string> | no |  | The IPv4 address, or range of IPv4 addresses (in CIDR notation) that are allowed to connect to an instance through the ports, and the protocol.<br>Note:<br>The `ipv6Cidrs` parameter lists the IPv6 addresses that are allowed to connect to an instance.<br>For more information about CIDR block notation, see [Classless Inter-Domain Routing](https://en.wikipedia.org/wiki/Classless_Inter-Domain_Routing#CIDR_notation) on Wikipedia. |
| `ipv6Cidrs` | list<string> | no |  | The IPv6 address, or range of IPv6 addresses (in CIDR notation) that are allowed to connect to an instance through the ports, and the protocol. Only devices with an IPv6 address can connect to an instance through IPv6; otherwise, IPv4 should be used.<br>Note:<br>The `cidrs` parameter lists the IPv4 addresses that are allowed to connect to an instance.<br>For more information about CIDR block notation, see [Classless Inter-Domain Routing](https://en.wikipedia.org/wiki/Classless_Inter-Domain_Routing#CIDR_notation) on Wikipedia. |
| `cidrListAliases` | list<string> | no |  | An alias that defines access for a preconfigured range of IP addresses.<br>The only alias currently supported is `lightsail-connect`, which allows IP addresses of the browser-based RDP/SSH client in the Lightsail console to connect to your instance. |

### InstanceSnapshot

- Kind: structure
- Describes an instance snapshot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | pattern `^\w[\w\-]*\w$` | The name of the snapshot. |
| `arn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the snapshot (`arn:aws:lightsail:us-east-2:123456789101:InstanceSnapshot/d23b5706-3322-4d83-81e5-12345EXAMPLE`). |
| `supportCode` | string | no |  | The support code. Include this code in your email to support when you have questions about an instance or another resource in Lightsail. This code enables our support team to look up your Lightsail information more easily. |
| `createdAt` | timestamp | no |  | The timestamp when the snapshot was created (`1479907467.024`). |
| `location` | [ResourceLocation](shapes-2.md#resourcelocation) | no |  | The region name and Availability Zone where you created the snapshot. |
| `resourceType` | [ResourceType](shapes-2.md#resourcetype) | no |  | The type of resource (usually `InstanceSnapshot`). |
| `tags` | list<[Tag](shapes-2.md#tag)> | no |  | The tag keys and optional values for the resource. For more information about tags in Lightsail, see the [Amazon Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-tags). |
| `state` | [InstanceSnapshotState](shapes-1.md#instancesnapshotstate) | no |  | The state the snapshot is in. |
| `progress` | string | no |  | The progress of the snapshot.<br>Note:<br>This is populated only for disk snapshots, and is `null` for instance snapshots. |
| `fromAttachedDisks` | list<[Disk](shapes-2.md#disk)> | no |  | An array of disk objects containing information about all block storage disks. |
| `fromInstanceName` | string | no | pattern `^\w[\w\-]*\w$` | The instance from which the snapshot was created. |
| `fromInstanceArn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the instance from which the snapshot was created (`arn:aws:lightsail:us-east-2:123456789101:Instance/64b8404c-ccb1-430b-8daf-12345EXAMPLE`). |
| `fromBlueprintId` | string | no |  | The blueprint ID from which you created the snapshot (`amazon_linux_2023`). A blueprint is a virtual private server (or instance) image used to create instances quickly. |
| `fromBundleId` | string | no |  | The bundle ID from which you created the snapshot (`micro_x_x`). |
| `isFromAutoSnapshot` | boolean | no |  | A Boolean value indicating whether the snapshot was created from an automatic snapshot. |
| `sizeInGb` | integer | no |  | The size in GB of the SSD. |
| `fullSnapshotSizeInBytes` | long | no |  | The full size of the instance snapshot, in bytes. This is the sum of the full snapshot sizes of the instance's system disk and any attached disks included in the snapshot. Each full snapshot size includes the data that the snapshot references from earlier snapshots of the same disk.<br>Important:<br>This is not the incremental size of the snapshot. This is the full snapshot size and represents the size of all the blocks that were written to the source volume at the time the snapshot was created.<br>This value is not returned while the snapshot is being created. |

### KeyPair

- Kind: structure
- Describes an SSH key pair.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | pattern `^\w[\w\-]*\w$` | The friendly name of the SSH key pair. |
| `arn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the key pair (`arn:aws:lightsail:us-east-2:123456789101:KeyPair/05859e3d-331d-48ba-9034-12345EXAMPLE`). |
| `supportCode` | string | no |  | The support code. Include this code in your email to support when you have questions about an instance or another resource in Lightsail. This code enables our support team to look up your Lightsail information more easily. |
| `createdAt` | timestamp | no |  | The timestamp when the key pair was created (`1479816991.349`). |
| `location` | [ResourceLocation](shapes-2.md#resourcelocation) | no |  | The region name and Availability Zone where the key pair was created. |
| `resourceType` | [ResourceType](shapes-2.md#resourcetype) | no |  | The resource type (usually `KeyPair`). |
| `tags` | list<[Tag](shapes-2.md#tag)> | no |  | The tag keys and optional values for the resource. For more information about tags in Lightsail, see the [Amazon Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-tags). |
| `fingerprint` | string | no |  | The RSA fingerprint of the key pair. |

### LoadBalancer

- Kind: structure
- Describes a load balancer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | pattern `^\w[\w\-]*\w$` | The name of the load balancer (`my-load-balancer`). |
| `arn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the load balancer. |
| `supportCode` | string | no |  | The support code. Include this code in your email to support when you have questions about your Lightsail load balancer. This code enables our support team to look up your Lightsail information more easily. |
| `createdAt` | timestamp | no |  | The date when your load balancer was created. |
| `location` | [ResourceLocation](shapes-2.md#resourcelocation) | no |  | The AWS Region where your load balancer was created (`us-east-2a`). Lightsail automatically creates your load balancer across Availability Zones. |
| `resourceType` | [ResourceType](shapes-2.md#resourcetype) | no |  | The resource type (`LoadBalancer`. |
| `tags` | list<[Tag](shapes-2.md#tag)> | no |  | The tag keys and optional values for the resource. For more information about tags in Lightsail, see the [Amazon Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-tags). |
| `dnsName` | string | no | pattern `\S` | The DNS name of your Lightsail load balancer. |
| `state` | [LoadBalancerState](shapes-1.md#loadbalancerstate) | no |  | The status of your load balancer. Valid values are below. |
| `protocol` | [LoadBalancerProtocol](shapes-1.md#loadbalancerprotocol) | no |  | The protocol you have enabled for your load balancer. Valid values are below.<br>You can't just have `HTTP_HTTPS`, but you can have just `HTTP`. |
| `publicPorts` | list<integer> | no |  | An array of public port settings for your load balancer. For HTTP, use port 80. For HTTPS, use port 443. |
| `healthCheckPath` | string | no | pattern `\S` | The path you specified to perform your health checks. If no path is specified, the load balancer tries to make a request to the default (root) page. |
| `instancePort` | integer | no |  | The port where the load balancer will direct traffic to your Lightsail instances. For HTTP traffic, it's port 80. For HTTPS traffic, it's port 443. |
| `instanceHealthSummary` | list<[InstanceHealthSummary](shapes-1.md#instancehealthsummary)> | no |  | An array of InstanceHealthSummary objects describing the health of the load balancer. |
| `tlsCertificateSummaries` | list<[LoadBalancerTlsCertificateSummary](shapes-1.md#loadbalancertlscertificatesummary)> | no |  | An array of LoadBalancerTlsCertificateSummary objects that provide additional information about the SSL/TLS certificates. For example, if `true`, the certificate is attached to the load balancer. |
| `configurationOptions` | map<[LoadBalancerAttributeName](shapes-1.md#loadbalancerattributename), string> | no |  | A string to string map of the configuration options for your load balancer. Valid values are listed below. |
| `ipAddressType` | [IpAddressType](shapes-1.md#ipaddresstype) | no |  | The IP address type of the load balancer.<br>The possible values are `ipv4` for IPv4 only, `ipv6` for IPv6 only, and `dualstack` for IPv4 and IPv6. |
| `httpsRedirectionEnabled` | boolean | no |  | A Boolean value that indicates whether HTTPS redirection is enabled for the load balancer. |
| `tlsPolicyName` | string | no | pattern `^\w[\w\-]*\w$` | The name of the TLS security policy for the load balancer. |

### LoadBalancerTlsCertificate

- Kind: structure
- Describes a load balancer SSL/TLS certificate.<br>TLS is just an updated, more secure version of Secure Socket Layer (SSL).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | pattern `^\w[\w\-]*\w$` | The name of the SSL/TLS certificate (`my-certificate`). |
| `arn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the SSL/TLS certificate. |
| `supportCode` | string | no |  | The support code. Include this code in your email to support when you have questions about your Lightsail load balancer or SSL/TLS certificate. This code enables our support team to look up your Lightsail information more easily. |
| `createdAt` | timestamp | no |  | The time when you created your SSL/TLS certificate. |
| `location` | [ResourceLocation](shapes-2.md#resourcelocation) | no |  | The Amazon Web Services Region and Availability Zone where you created your certificate. |
| `resourceType` | [ResourceType](shapes-2.md#resourcetype) | no |  | The resource type (`LoadBalancerTlsCertificate`).<br>- `Instance` - A Lightsail instance (a virtual private server)<br>- `StaticIp` - A static IP address<br>- `KeyPair` - The key pair used to connect to a Lightsail instance<br>- `InstanceSnapshot` - A Lightsail instance snapshot<br>- `Domain` - A DNS zone<br>- `PeeredVpc` - A peered VPC<br>- `LoadBalancer` - A Lightsail load balancer<br>- `LoadBalancerTlsCertificate` - An SSL/TLS certificate associated with a Lightsail load balancer<br>- `Disk` - A Lightsail block storage disk<br>- `DiskSnapshot` - A block storage disk snapshot |
| `tags` | list<[Tag](shapes-2.md#tag)> | no |  | The tag keys and optional values for the resource. For more information about tags in Lightsail, see the [Amazon Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-tags). |
| `loadBalancerName` | string | no | pattern `^\w[\w\-]*\w$` | The load balancer name where your SSL/TLS certificate is attached. |
| `isAttached` | boolean | no |  | When `true`, the SSL/TLS certificate is attached to the Lightsail load balancer. |
| `status` | [LoadBalancerTlsCertificateStatus](shapes-1.md#loadbalancertlscertificatestatus) | no |  | The validation status of the SSL/TLS certificate. Valid values are below. |
| `domainName` | string | no |  | The domain name for your SSL/TLS certificate. |
| `domainValidationRecords` | list<[LoadBalancerTlsCertificateDomainValidationRecord](shapes-1.md#loadbalancertlscertificatedomainvalidationrecord)> | no |  | An array of LoadBalancerTlsCertificateDomainValidationRecord objects describing the records. |
| `failureReason` | [LoadBalancerTlsCertificateFailureReason](shapes-1.md#loadbalancertlscertificatefailurereason) | no |  | The validation failure reason, if any, of the certificate.<br>The following failure reasons are possible:<br>- `NO_AVAILABLE_CONTACTS` - This failure applies to email validation, which is not available for Lightsail certificates.<br>- `ADDITIONAL_VERIFICATION_REQUIRED` - Lightsail requires additional information to process this certificate request. This can happen as a fraud-protection measure, such as when the domain ranks within the Alexa top 1000 websites. To provide the required information, use the [AWS Support Center](https://console.aws.amazon.com/support/home) to contact AWS Support.<br>Note:<br>You cannot request a certificate for Amazon-owned domain names such as those ending in amazonaws.com, cloudfront.net, or elasticbeanstalk.com.<br>- `DOMAIN_NOT_ALLOWED` - One or more of the domain names in the certificate request was reported as an unsafe domain by [VirusTotal](https://www.virustotal.com/gui/home/url). To correct the problem, search for your domain name on the [VirusTotal](https://www.virustotal.com/gui/home/url) website. If your domain is reported as suspicious, see [Google Help for Hacked Websites](https://developers.google.com/web/fundamentals/security/hacked) to learn what you can do.<br>If you believe that the result is a false positive, notify the organization that is reporting the domain. VirusTotal is an aggregate of several antivirus and URL scanners and cannot remove your domain from a block list itself. After you correct the problem and the VirusTotal registry has been updated, request a new certificate.<br>If you see this error and your domain is not included in the VirusTotal list, visit the [AWS Support Center](https://console.aws.amazon.com/support/home) and create a case.<br>- `INVALID_PUBLIC_DOMAIN` - One or more of the domain names in the certificate request is not valid. Typically, this is because a domain name in the request is not a valid top-level domain. Try to request a certificate again, correcting any spelling errors or typos that were in the failed request, and ensure that all domain names in the request are for valid top-level domains. For example, you cannot request a certificate for `example.invalidpublicdomain` because `invalidpublicdomain` is not a valid top-level domain.<br>- `OTHER` - Typically, this failure occurs when there is a typographical error in one or more of the domain names in the certificate request. Try to request a certificate again, correcting any spelling errors or typos that were in the failed request. |
| `issuedAt` | timestamp | no |  | The time when the SSL/TLS certificate was issued. |
| `issuer` | string | no | pattern `\S` | The issuer of the certificate. |
| `keyAlgorithm` | string | no | pattern `\S` | The algorithm used to generate the key pair (the public and private key). |
| `notAfter` | timestamp | no |  | The timestamp when the SSL/TLS certificate expires. |
| `notBefore` | timestamp | no |  | The timestamp when the SSL/TLS certificate is first valid. |
| `renewalSummary` | [LoadBalancerTlsCertificateRenewalSummary](shapes-1.md#loadbalancertlscertificaterenewalsummary) | no |  | An object that describes the status of the certificate renewal managed by Lightsail. |
| `revocationReason` | [LoadBalancerTlsCertificateRevocationReason](shapes-1.md#loadbalancertlscertificaterevocationreason) | no |  | The reason the certificate was revoked. This value is present only when the certificate status is `REVOKED`. |
| `revokedAt` | timestamp | no |  | The timestamp when the certificate was revoked. This value is present only when the certificate status is `REVOKED`. |
| `serial` | string | no | pattern `\S` | The serial number of the certificate. |
| `signatureAlgorithm` | string | no | pattern `\S` | The algorithm that was used to sign the certificate. |
| `subject` | string | no | pattern `\S` | The name of the entity that is associated with the public key contained in the certificate. |
| `subjectAlternativeNames` | list<string> | no |  | An array of strings that specify the alternate domains (`example2.com`) and subdomains (`blog.example.com`) for the certificate. |

### MetricDatapoint

- Kind: structure
- Describes the metric data point.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `average` | double | no |  | The average. |
| `maximum` | double | no |  | The maximum. |
| `minimum` | double | no |  | The minimum. |
| `sampleCount` | double | no |  | The sample count. |
| `sum` | double | no |  | The sum. |
| `timestamp` | timestamp | no |  | The timestamp (`1479816991.349`). |
| `unit` | [MetricUnit](shapes-2.md#metricunit) | no |  | The unit. |

### MetricUnit

- Kind: enum

| Value | Description |
|---|---|
| `Seconds` |  |
| `Microseconds` |  |
| `Milliseconds` |  |
| `Bytes` |  |
| `Kilobytes` |  |
| `Megabytes` |  |
| `Gigabytes` |  |
| `Terabytes` |  |
| `Bits` |  |
| `Kilobits` |  |
| `Megabits` |  |
| `Gigabits` |  |
| `Terabits` |  |
| `Percent` |  |
| `Count` |  |
| `Bytes/Second` |  |
| `Kilobytes/Second` |  |
| `Megabytes/Second` |  |
| `Gigabytes/Second` |  |
| `Terabytes/Second` |  |
| `Bits/Second` |  |
| `Kilobits/Second` |  |
| `Megabits/Second` |  |
| `Gigabits/Second` |  |
| `Terabits/Second` |  |
| `Count/Second` |  |
| `None` |  |

### MonitoredResourceInfo

- Kind: structure
- Describes resource being monitored by an alarm.<br>An alarm is a way to monitor your Amazon Lightsail resource metrics. For more information, see [Alarms in Amazon Lightsail](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-alarms).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | pattern `^arn:(aws[^:]*):([a-zA-Z0-9-]+):([a-z0-9-]+):([0-9]+):([a-zA-Z]+)/([a-zA-Z0-9-]+)$` | The Amazon Resource Name (ARN) of the resource being monitored. |
| `name` | string | no | pattern `^\w[\w\-]*\w$` | The name of the Lightsail resource being monitored. |
| `resourceType` | [ResourceType](shapes-2.md#resourcetype) | no |  | The Lightsail resource type of the resource being monitored.<br>Instances, load balancers, and relational databases are the only Lightsail resources that can currently be monitored by alarms. |

### MonthlyTransfer

- Kind: structure
- Describes the monthly data transfer in and out of your virtual private server (or instance).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `gbPerMonthAllocated` | integer | no |  | The amount allocated per month (in GB). |

### NameServersUpdateState

- Kind: structure
- Describes the state of the name server records update made by Amazon Lightsail to an Amazon Route 53 registered domain.<br>For more information, see [DNS in Amazon Lightsail](https://docs.aws.amazon.com/lightsail/latest/userguide/understanding-dns-in-amazon-lightsail) in the Amazon Lightsail Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | [NameServersUpdateStateCode](shapes-2.md#nameserversupdatestatecode) | no |  | The status code for the name servers update.<br>Following are the possible values:<br>- `SUCCEEDED` - The name server records were successfully updated.<br>- `PENDING` - The name server record update is in progress.<br>- `FAILED` - The name server record update failed.<br>- `STARTED` - The automatic name server record update started. |
| `message` | string | no |  | The message that describes the reason for the status code. |

### NameServersUpdateStateCode

- Kind: enum

| Value | Description |
|---|---|
| `SUCCEEDED` |  |
| `PENDING` |  |
| `FAILED` |  |
| `STARTED` |  |

### NetworkProtocol

- Kind: enum

| Value | Description |
|---|---|
| `tcp` |  |
| `all` |  |
| `udp` |  |
| `icmp` |  |
| `icmpv6` |  |

### NotFoundException

- Kind: structure (error, client, HTTP 404)
- Lightsail throws this exception when it cannot find a resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | string | no |  |  |
| `docs` | string | no |  |  |
| `message` | string | no |  |  |
| `tip` | string | no |  |  |

### Operation

- Kind: structure
- Describes the API operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | pattern `\S` | The ID of the operation. |
| `resourceName` | string | no | pattern `^\w[\w\-]*\w$` | The resource name. |
| `resourceType` | [ResourceType](shapes-2.md#resourcetype) | no |  | The resource type. |
| `createdAt` | timestamp | no |  | The timestamp when the operation was initialized (`1479816991.349`). |
| `location` | [ResourceLocation](shapes-2.md#resourcelocation) | no |  | The Amazon Web Services Region and Availability Zone. |
| `isTerminal` | boolean | no |  | A Boolean value indicating whether the operation is terminal. |
| `operationDetails` | string | no |  | Details about the operation (`Debian-1GB-Ohio-1`). |
| `operationType` | [OperationType](shapes-2.md#operationtype) | no |  | The type of operation. |
| `status` | [OperationStatus](shapes-2.md#operationstatus) | no |  | The status of the operation. |
| `statusChangedAt` | timestamp | no |  | The timestamp when the status was changed (`1479816991.349`). |
| `errorCode` | string | no |  | The error code. |
| `errorDetails` | string | no |  | The error details. |

### OperationFailureException

- Kind: structure (error, client, HTTP 400)
- Lightsail throws this exception when an operation fails to execute.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | string | no |  |  |
| `docs` | string | no |  |  |
| `message` | string | no |  |  |
| `tip` | string | no |  |  |

### OperationStatus

- Kind: enum

| Value | Description |
|---|---|
| `NotStarted` |  |
| `Started` |  |
| `Failed` |  |
| `Completed` |  |
| `Succeeded` |  |

### OperationType

- Kind: enum

| Value | Description |
|---|---|
| `DeleteKnownHostKeys` |  |
| `DeleteInstance` |  |
| `CreateInstance` |  |
| `StopInstance` |  |
| `StartInstance` |  |
| `RebootInstance` |  |
| `OpenInstancePublicPorts` |  |
| `PutInstancePublicPorts` |  |
| `CloseInstancePublicPorts` |  |
| `AllocateStaticIp` |  |
| `ReleaseStaticIp` |  |
| `AttachStaticIp` |  |
| `DetachStaticIp` |  |
| `UpdateDomainEntry` |  |
| `DeleteDomainEntry` |  |
| `CreateDomain` |  |
| `DeleteDomain` |  |
| `CreateInstanceSnapshot` |  |
| `DeleteInstanceSnapshot` |  |
| `CreateInstancesFromSnapshot` |  |
| `CreateLoadBalancer` |  |
| `DeleteLoadBalancer` |  |
| `AttachInstancesToLoadBalancer` |  |
| `DetachInstancesFromLoadBalancer` |  |
| `UpdateLoadBalancerAttribute` |  |
| `CreateLoadBalancerTlsCertificate` |  |
| `DeleteLoadBalancerTlsCertificate` |  |
| `AttachLoadBalancerTlsCertificate` |  |
| `CreateDisk` |  |
| `DeleteDisk` |  |
| `AttachDisk` |  |
| `DetachDisk` |  |
| `CreateDiskSnapshot` |  |
| `DeleteDiskSnapshot` |  |
| `CreateDiskFromSnapshot` |  |
| `CreateRelationalDatabase` |  |
| `UpdateRelationalDatabase` |  |
| `DeleteRelationalDatabase` |  |
| `CreateRelationalDatabaseFromSnapshot` |  |
| `CreateRelationalDatabaseSnapshot` |  |
| `DeleteRelationalDatabaseSnapshot` |  |
| `UpdateRelationalDatabaseParameters` |  |
| `StartRelationalDatabase` |  |
| `RebootRelationalDatabase` |  |
| `StopRelationalDatabase` |  |
| `EnableAddOn` |  |
| `DisableAddOn` |  |
| `PutAlarm` |  |
| `GetAlarms` |  |
| `DeleteAlarm` |  |
| `TestAlarm` |  |
| `CreateContactMethod` |  |
| `GetContactMethods` |  |
| `SendContactMethodVerification` |  |
| `DeleteContactMethod` |  |
| `CreateDistribution` |  |
| `UpdateDistribution` |  |
| `DeleteDistribution` |  |
| `ResetDistributionCache` |  |
| `AttachCertificateToDistribution` |  |
| `DetachCertificateFromDistribution` |  |
| `UpdateDistributionBundle` |  |
| `SetIpAddressType` |  |
| `CreateCertificate` |  |
| `DeleteCertificate` |  |
| `CreateContainerService` |  |
| `UpdateContainerService` |  |
| `DeleteContainerService` |  |
| `CreateContainerServiceDeployment` |  |
| `CreateContainerServiceRegistryLogin` |  |
| `RegisterContainerImage` |  |
| `DeleteContainerImage` |  |
| `CreateBucket` |  |
| `DeleteBucket` |  |
| `CreateBucketAccessKey` |  |
| `DeleteBucketAccessKey` |  |
| `UpdateBucketBundle` |  |
| `UpdateBucket` |  |
| `SetResourceAccessForBucket` |  |
| `UpdateInstanceMetadataOptions` |  |
| `StartGUISession` |  |
| `StopGUISession` |  |
| `SetupInstanceHttps` |  |
| `GetProfile` |  |
| `CreateSubdomain` |  |
| `UpdateSubdomainAssociation` |  |
| `DeleteSubdomain` |  |

### Origin

- Kind: structure
- Describes the origin resource of an Amazon Lightsail content delivery network (CDN) distribution.<br>An origin can be a Lightsail instance, bucket, or load balancer. A distribution pulls content from an origin, caches it, and serves it to viewers via a worldwide network of edge servers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | pattern `^\w[\w\-]*\w$` | The name of the origin resource. |
| `resourceType` | [ResourceType](shapes-2.md#resourcetype) | no |  | The resource type of the origin resource (Instance). |
| `regionName` | [RegionName](shapes-2.md#regionname) | no |  | The AWS Region name of the origin resource. |
| `protocolPolicy` | [OriginProtocolPolicyEnum](shapes-2.md#originprotocolpolicyenum) | no |  | The protocol that your Amazon Lightsail distribution uses when establishing a connection with your origin to pull content. |
| `responseTimeout` | integer | no |  | The amount of time, in seconds, that the distribution waits for a response after forwarding a request to the origin. The minimum timeout is 1 second, the maximum is 60 seconds, and the default (if you don't specify otherwise) is 30 seconds. |
| `ipAddressType` | [OriginIpAddressTypeEnum](shapes-2.md#originipaddresstypeenum) | no |  | The IP address type that the distribution uses when connecting to the origin.<br>The possible values are `ipv4` for IPv4 only, `ipv6` for IPv6 only, and `dualstack` for IPv4 and IPv6. |
| `isPrivateOriginAccessEnabled` | boolean | no |  | Specifies whether private origin access is enabled for the distribution's origin. With private origin access, the distribution can serve objects that aren't publicly accessible from a Lightsail bucket.<br>This applies when you set the bucket's `getObject` access rule to `private`. It also applies when you set `getObject` to `public` but set individual objects to private. |

### OriginIpAddressTypeEnum

- Kind: enum

| Value | Description |
|---|---|
| `ipv4` |  |
| `ipv6` |  |
| `dualstack` |  |

### OriginProtocolPolicyEnum

- Kind: enum

| Value | Description |
|---|---|
| `http-only` |  |
| `https-only` |  |

### PartnerStatus

- Kind: enum

| Value | Description |
|---|---|
| `Active` |  |
| `Suspended` |  |

### PasswordData

- Kind: structure
- The password data for the Windows Server-based instance, including the ciphertext and the key pair name.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ciphertext` | string | no | sensitive | The encrypted password. Ciphertext will be an empty string if access to your new instance is not ready yet. When you create an instance, it can take up to 15 minutes for the instance to be ready.<br>Note:<br>If you use the default key pair (`LightsailDefaultKeyPair`), the decrypted password will be available in the password field.<br>If you are using a custom key pair, you need to use your own means of decryption.<br>If you change the Administrator password on the instance, Lightsail will continue to return the original ciphertext value. When accessing the instance using RDP, you need to manually enter the Administrator password after changing it from the default. |
| `keyPairName` | string | no | pattern `^\w[\w\-]*\w$` | The name of the key pair that you used when creating your instance. If no key pair name was specified when creating the instance, Lightsail uses the default key pair (`LightsailDefaultKeyPair`).<br>If you are using a custom key pair, you need to use your own means of decrypting your password using the `ciphertext`. Lightsail creates the ciphertext by encrypting your password with the public key part of this key pair. |

### PendingMaintenanceAction

- Kind: structure
- Describes a pending database maintenance action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `action` | string | no | pattern `\S` | The type of pending database maintenance action. |
| `description` | string | no | pattern `\S` | Additional detail about the pending database maintenance action. |
| `currentApplyDate` | timestamp | no |  | The effective date of the pending database maintenance action. |

### PendingModifiedRelationalDatabaseValues

- Kind: structure
- Describes a pending database value modification.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `masterUserPassword` | string | no | sensitive | The password for the master user of the database. |
| `engineVersion` | string | no |  | The database engine version. |
| `backupRetentionEnabled` | boolean | no |  | A Boolean value indicating whether automated backup retention is enabled. |

### PortAccessType

- Kind: enum

| Value | Description |
|---|---|
| `Public` |  |
| `Private` |  |

### PortInfo

- Kind: structure
- Describes ports to open on an instance, the IP addresses allowed to connect to the instance through the ports, and the protocol.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `fromPort` | integer | no | range -1..65535; model default `0` | The first port in a range of open ports on an instance.<br>Allowed ports:<br>- TCP and UDP - `0` to `65535`<br>- ICMP - The ICMP type for IPv4 addresses. For example, specify `8` as the `fromPort` (ICMP type), and `-1` as the `toPort` (ICMP code), to enable ICMP Ping. For more information, see [Control Messages](https://en.wikipedia.org/wiki/Internet_Control_Message_Protocol#Control_messages) on Wikipedia.<br>- ICMPv6 - The ICMP type for IPv6 addresses. For example, specify `128` as the `fromPort` (ICMPv6 type), and `0` as `toPort` (ICMPv6 code). For more information, see [Internet Control Message Protocol for IPv6](https://en.wikipedia.org/wiki/Internet_Control_Message_Protocol_for_IPv6). |
| `toPort` | integer | no | range -1..65535; model default `0` | The last port in a range of open ports on an instance.<br>Allowed ports:<br>- TCP and UDP - `0` to `65535`<br>- ICMP - The ICMP code for IPv4 addresses. For example, specify `8` as the `fromPort` (ICMP type), and `-1` as the `toPort` (ICMP code), to enable ICMP Ping. For more information, see [Control Messages](https://en.wikipedia.org/wiki/Internet_Control_Message_Protocol#Control_messages) on Wikipedia.<br>- ICMPv6 - The ICMP code for IPv6 addresses. For example, specify `128` as the `fromPort` (ICMPv6 type), and `0` as `toPort` (ICMPv6 code). For more information, see [Internet Control Message Protocol for IPv6](https://en.wikipedia.org/wiki/Internet_Control_Message_Protocol_for_IPv6). |
| `protocol` | [NetworkProtocol](shapes-2.md#networkprotocol) | no |  | The IP protocol name.<br>The name can be one of the following:<br>- `tcp` - Transmission Control Protocol (TCP) provides reliable, ordered, and error-checked delivery of streamed data between applications running on hosts communicating by an IP network. If you have an application that doesn't require reliable data stream service, use UDP instead.<br>- `all` - All transport layer protocol types. For more general information, see [Transport layer](https://en.wikipedia.org/wiki/Transport_layer) on Wikipedia.<br>- `udp` - With User Datagram Protocol (UDP), computer applications can send messages (or datagrams) to other hosts on an Internet Protocol (IP) network. Prior communications are not required to set up transmission channels or data paths. Applications that don't require reliable data stream service can use UDP, which provides a connectionless datagram service that emphasizes reduced latency over reliability. If you do require reliable data stream service, use TCP instead.<br>- `icmp` - Internet Control Message Protocol (ICMP) is used to send error messages and operational information indicating success or failure when communicating with an instance. For example, an error is indicated when an instance could not be reached. When you specify `icmp` as the `protocol`, you must specify the ICMP type using the `fromPort` parameter, and ICMP code using the `toPort` parameter.<br>- `icmp6` - Internet Control Message Protocol (ICMP) for IPv6. When you specify `icmp6` as the `protocol`, you must specify the ICMP type using the `fromPort` parameter, and ICMP code using the `toPort` parameter. |
| `cidrs` | list<string> | no |  | The IPv4 address, or range of IPv4 addresses (in CIDR notation) that are allowed to connect to an instance through the ports, and the protocol.<br>Note:<br>The `ipv6Cidrs` parameter lists the IPv6 addresses that are allowed to connect to an instance.<br>Examples:<br>- To allow the IP address `192.0.2.44`, specify `192.0.2.44` or `192.0.2.44/32`.<br>- To allow the IP addresses `192.0.2.0` to `192.0.2.255`, specify `192.0.2.0/24`.<br>For more information about CIDR block notation, see [Classless Inter-Domain Routing](https://en.wikipedia.org/wiki/Classless_Inter-Domain_Routing#CIDR_notation) on Wikipedia. |
| `ipv6Cidrs` | list<string> | no |  | The IPv6 address, or range of IPv6 addresses (in CIDR notation) that are allowed to connect to an instance through the ports, and the protocol. Only devices with an IPv6 address can connect to an instance through IPv6; otherwise, IPv4 should be used.<br>Note:<br>The `cidrs` parameter lists the IPv4 addresses that are allowed to connect to an instance.<br>For more information about CIDR block notation, see [Classless Inter-Domain Routing](https://en.wikipedia.org/wiki/Classless_Inter-Domain_Routing#CIDR_notation) on Wikipedia. |
| `cidrListAliases` | list<string> | no |  | An alias that defines access for a preconfigured range of IP addresses.<br>The only alias currently supported is `lightsail-connect`, which allows IP addresses of the browser-based RDP/SSH client in the Lightsail console to connect to your instance. |

### PortInfoSourceType

- Kind: enum

| Value | Description |
|---|---|
| `DEFAULT` |  |
| `INSTANCE` |  |
| `NONE` |  |
| `CLOSED` |  |

### PortState

- Kind: enum

| Value | Description |
|---|---|
| `open` |  |
| `closed` |  |

### PricingUnit

- Kind: enum

| Value | Description |
|---|---|
| `GB` |  |
| `Hrs` |  |
| `GB-Mo` |  |
| `Bundles` |  |
| `Queries` |  |

### PrivateRegistryAccess

- Kind: structure
- Describes the configuration for an Amazon Lightsail container service to access private container image repositories, such as Amazon Elastic Container Registry (Amazon ECR) private repositories.<br>For more information, see [Configuring access to an Amazon ECR private repository for an Amazon Lightsail container service](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-container-service-ecr-private-repo-access) in the Amazon Lightsail Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ecrImagePullerRole` | [ContainerServiceECRImagePullerRole](shapes-1.md#containerserviceecrimagepullerrole) | no |  | An object that describes the activation status of the role that you can use to grant a Lightsail container service access to Amazon ECR private repositories. If the role is activated, the Amazon Resource Name (ARN) of the role is also listed. |

### PrivateRegistryAccessRequest

- Kind: structure
- Describes a request to configure an Amazon Lightsail container service to access private container image repositories, such as Amazon Elastic Container Registry (Amazon ECR) private repositories.<br>For more information, see [Configuring access to an Amazon ECR private repository for an Amazon Lightsail container service](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-container-service-ecr-private-repo-access) in the Amazon Lightsail Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ecrImagePullerRole` | [ContainerServiceECRImagePullerRoleRequest](shapes-1.md#containerserviceecrimagepullerrolerequest) | no |  | An object to describe a request to activate or deactivate the role that you can use to grant an Amazon Lightsail container service access to Amazon Elastic Container Registry (Amazon ECR) private repositories. |

### ProfileType

- Kind: enum

| Value | Description |
|---|---|
| `Lightsailor` |  |
| `LightsailPartner` |  |

### QueryStringObject

- Kind: structure
- Describes the query string parameters that an Amazon Lightsail content delivery network (CDN) distribution to bases caching on.<br>For the query strings that you specify, your distribution caches separate versions of the specified content based on the query string values in viewer requests.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `option` | boolean | no |  | Indicates whether the distribution forwards and caches based on query strings. |
| `queryStringsAllowList` | list<string> | no |  | The specific query strings that the distribution forwards to the origin.<br>Your distribution will cache content based on the specified query strings.<br>If the `option` parameter is true, then your distribution forwards all query strings, regardless of what you specify using the `queryStringsAllowList` parameter. |

### R53HostedZoneDeletionState

- Kind: structure
- Describes the deletion state of an Amazon Route 53 hosted zone for a domain that is being automatically delegated to an Amazon Lightsail DNS zone.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | [R53HostedZoneDeletionStateCode](shapes-2.md#r53hostedzonedeletionstatecode) | no |  | The status code for the deletion state.<br>Following are the possible values:<br>- `SUCCEEDED` - The hosted zone was successfully deleted.<br>- `PENDING` - The hosted zone deletion is in progress.<br>- `FAILED` - The hosted zone deletion failed.<br>- `STARTED` - The hosted zone deletion started. |
| `message` | string | no |  | The message that describes the reason for the status code. |

### R53HostedZoneDeletionStateCode

- Kind: enum

| Value | Description |
|---|---|
| `SUCCEEDED` |  |
| `PENDING` |  |
| `FAILED` |  |
| `STARTED` |  |

### RecordState

- Kind: enum

| Value | Description |
|---|---|
| `Started` |  |
| `Succeeded` |  |
| `Failed` |  |

### Region

- Kind: structure
- Describes the Amazon Web Services Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `continentCode` | string | no |  | The continent code (`NA`, meaning North America). |
| `description` | string | no |  | The description of the Amazon Web Services Region (`This region is recommended to serve users in the eastern United States and eastern Canada`). |
| `displayName` | string | no |  | The display name (`Ohio`). |
| `name` | [RegionName](shapes-2.md#regionname) | no |  | The region name (`us-east-2`). |
| `availabilityZones` | list<[AvailabilityZone](shapes-1.md#availabilityzone)> | no |  | The Availability Zones. Follows the format `us-east-2a` (case-sensitive). |
| `relationalDatabaseAvailabilityZones` | list<[AvailabilityZone](shapes-1.md#availabilityzone)> | no |  | The Availability Zones for databases. Follows the format `us-east-2a` (case-sensitive). |

### RegionName

- Kind: enum

| Value | Description |
|---|---|
| `us-east-1` |  |
| `us-east-2` |  |
| `us-west-1` |  |
| `us-west-2` |  |
| `eu-west-1` |  |
| `eu-west-2` |  |
| `eu-west-3` |  |
| `eu-central-1` |  |
| `eu-north-1` |  |
| `eu-south-2` |  |
| `ca-central-1` |  |
| `ap-east-1` |  |
| `ap-south-1` |  |
| `ap-southeast-1` |  |
| `ap-southeast-2` |  |
| `ap-northeast-1` |  |
| `ap-northeast-2` |  |
| `ap-southeast-3` |  |
| `ap-southeast-5` |  |
| `sa-east-1` |  |

### RegionSetupInProgressException

- Kind: structure (error, client, HTTP 428)
- Lightsail throws this exception when an operation is performed on resources in an opt-in Region that is currently being set up.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | string | no |  |  |
| `docs` | string | no |  | [Regions and Availability Zones for Lightsail](https://docs.aws.amazon.com/lightsail/latest/userguide/understanding-regions-and-availability-zones-in-amazon-lightsail.html) |
| `message` | string | no |  |  |
| `tip` | string | no |  | Opt-in Regions typically take a few minutes to finish setting up before you can work with them. Wait a few minutes and try again. |

### RegisteredDomainDelegationInfo

- Kind: structure
- Describes the delegation state of an Amazon Route 53 registered domain to Amazon Lightsail.<br>When you delegate an Amazon Route 53 registered domain to Lightsail, you can manage the DNS of the domain using a Lightsail DNS zone. You no longer use the Route 53 hosted zone to manage the DNS of the domain. To delegate the domain, Lightsail automatically updates the domain's name servers in Route 53 to the name servers of the Lightsail DNS zone. Then, Lightsail automatically deletes the Route 53 hosted zone for the domain.<br>All of the following conditions must be true for automatic domain delegation to be successful:<br>- The registered domain must be in the same Amazon Web Services account as the Lightsail account making the request.<br>- The user or entity making the request must have permission to manage domains in Route 53.<br>- The Route 53 hosted zone for the domain must be empty. It cannot contain DNS records other than start of authority (SOA) and name server records.<br>If automatic domain delegation fails, or if you manage the DNS of your domain using a service other than Route 53, then you must manually add the Lightsail DNS zone name servers to your domain in order to delegate management of its DNS to Lightsail. For more information, see [Creating a DNS zone to manage your domain’s records in Amazon Lightsail](https://docs.aws.amazon.com/lightsail/latest/userguide/lightsail-how-to-create-dns-entry) in the Amazon Lightsail Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nameServersUpdateState` | [NameServersUpdateState](shapes-2.md#nameserversupdatestate) | no |  | An object that describes the state of the name server records that are automatically added to the Route 53 domain by Lightsail. |
| `r53HostedZoneDeletionState` | [R53HostedZoneDeletionState](shapes-2.md#r53hostedzonedeletionstate) | no |  | Describes the deletion state of an Amazon Route 53 hosted zone for a domain that is being automatically delegated to an Amazon Lightsail DNS zone. |

### RelationalDatabase

- Kind: structure
- Describes a database.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | pattern `^\w[\w\-]*\w$` | The unique name of the database resource in Lightsail. |
| `arn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the database. |
| `supportCode` | string | no |  | The support code for the database. Include this code in your email to support when you have questions about a database in Lightsail. This code enables our support team to look up your Lightsail information more easily. |
| `createdAt` | timestamp | no |  | The timestamp when the database was created. Formatted in Unix time. |
| `location` | [ResourceLocation](shapes-2.md#resourcelocation) | no |  | The Region name and Availability Zone where the database is located. |
| `resourceType` | [ResourceType](shapes-2.md#resourcetype) | no |  | The Lightsail resource type for the database (for example, `RelationalDatabase`). |
| `tags` | list<[Tag](shapes-2.md#tag)> | no |  | The tag keys and optional values for the resource. For more information about tags in Lightsail, see the [Amazon Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-tags). |
| `relationalDatabaseBlueprintId` | string | no | pattern `\S` | The blueprint ID for the database. A blueprint describes the major engine version of a database. |
| `relationalDatabaseBundleId` | string | no | pattern `\S` | The bundle ID for the database. A bundle describes the performance specifications for your database. |
| `masterDatabaseName` | string | no |  | The name of the master database created when the Lightsail database resource is created. |
| `hardware` | [RelationalDatabaseHardware](shapes-2.md#relationaldatabasehardware) | no |  | Describes the hardware of the database. |
| `state` | string | no | pattern `\S` | Describes the current state of the database. |
| `secondaryAvailabilityZone` | string | no |  | Describes the secondary Availability Zone of a high availability database.<br>The secondary database is used for failover support of a high availability database. |
| `backupRetentionEnabled` | boolean | no |  | A Boolean value indicating whether automated backup retention is enabled for the database. |
| `pendingModifiedValues` | [PendingModifiedRelationalDatabaseValues](shapes-2.md#pendingmodifiedrelationaldatabasevalues) | no |  | Describes pending database value modifications. |
| `engine` | string | no | pattern `\S` | The database software (for example, `MySQL`). |
| `engineVersion` | string | no | pattern `\S` | The database engine version (for example, `5.7.23`). |
| `latestRestorableTime` | timestamp | no |  | The latest point in time to which the database can be restored. Formatted in Unix time. |
| `masterUsername` | string | no | pattern `\S` | The master user name of the database. |
| `parameterApplyStatus` | string | no | pattern `\S` | The status of parameter updates for the database. |
| `preferredBackupWindow` | string | no | pattern `\S` | The daily time range during which automated backups are created for the database (for example, `16:00-16:30`). |
| `preferredMaintenanceWindow` | string | no | pattern `\S` | The weekly time range during which system maintenance can occur on the database.<br>In the format `ddd:hh24:mi-ddd:hh24:mi`. For example, `Tue:17:00-Tue:17:30`. |
| `publiclyAccessible` | boolean | no |  | A Boolean value indicating whether the database is publicly accessible. |
| `masterEndpoint` | [RelationalDatabaseEndpoint](shapes-2.md#relationaldatabaseendpoint) | no |  | The master endpoint for the database. |
| `pendingMaintenanceActions` | list<[PendingMaintenanceAction](shapes-2.md#pendingmaintenanceaction)> | no |  | Describes the pending maintenance actions for the database. |
| `caCertificateIdentifier` | string | no |  | The certificate associated with the database. |

### RelationalDatabaseBlueprint

- Kind: structure
- Describes a database image, or blueprint. A blueprint describes the major engine version of a database.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `blueprintId` | string | no |  | The ID for the database blueprint. |
| `engine` | [RelationalDatabaseEngine](shapes-2.md#relationaldatabaseengine) | no |  | The database software of the database blueprint (for example, `MySQL`). |
| `engineVersion` | string | no |  | The database engine version for the database blueprint (for example, `5.7.23`). |
| `engineDescription` | string | no |  | The description of the database engine for the database blueprint. |
| `engineVersionDescription` | string | no |  | The description of the database engine version for the database blueprint. |
| `isEngineDefault` | boolean | no |  | A Boolean value indicating whether the engine version is the default for the database blueprint. |

### RelationalDatabaseBundle

- Kind: structure
- Describes a database bundle. A bundle describes the performance specifications of the database.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bundleId` | string | no |  | The ID for the database bundle. |
| `name` | string | no |  | The name for the database bundle. |
| `price` | float | no |  | The cost of the database bundle in US currency. |
| `ramSizeInGb` | float | no |  | The amount of RAM in GB (for example, `2.0`) for the database bundle. |
| `diskSizeInGb` | integer | no |  | The size of the disk for the database bundle. |
| `transferPerMonthInGb` | integer | no |  | The data transfer rate per month in GB for the database bundle. |
| `cpuCount` | integer | no |  | The number of virtual CPUs (vCPUs) for the database bundle. |
| `isEncrypted` | boolean | no |  | A Boolean value indicating whether the database bundle is encrypted. |
| `isActive` | boolean | no |  | A Boolean value indicating whether the database bundle is active. |

### RelationalDatabaseEndpoint

- Kind: structure
- Describes an endpoint for a database.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `port` | integer | no |  | Specifies the port that the database is listening on. |
| `address` | string | no | pattern `\S` | Specifies the DNS address of the database. |

### RelationalDatabaseEngine

- Kind: enum

| Value | Description |
|---|---|
| `mysql` |  |

### RelationalDatabaseEvent

- Kind: structure
- Describes an event for a database.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resource` | string | no | pattern `^\w[\w\-]*\w$` | The database that the database event relates to. |
| `createdAt` | timestamp | no |  | The timestamp when the database event was created. |
| `message` | string | no |  | The message of the database event. |
| `eventCategories` | list<string> | no |  | The category that the database event belongs to. |

### RelationalDatabaseHardware

- Kind: structure
- Describes the hardware of a database.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cpuCount` | integer | no |  | The number of vCPUs for the database. |
| `diskSizeInGb` | integer | no |  | The size of the disk for the database. |
| `ramSizeInGb` | float | no |  | The amount of RAM in GB for the database. |

### RelationalDatabaseMetricName

- Kind: enum

| Value | Description |
|---|---|
| `CPUUtilization` |  |
| `DatabaseConnections` |  |
| `DiskQueueDepth` |  |
| `FreeStorageSpace` |  |
| `NetworkReceiveThroughput` |  |
| `NetworkTransmitThroughput` |  |
| `FreeableMemory` |  |
| `SwapUsage` |  |

### RelationalDatabaseParameter

- Kind: structure
- Describes the parameters of a database.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `allowedValues` | string | no |  | Specifies the valid range of values for the parameter. |
| `applyMethod` | string | no |  | Indicates when parameter updates are applied.<br>Can be `immediate` or `pending-reboot`. |
| `applyType` | string | no |  | Specifies the engine-specific parameter type. |
| `dataType` | string | no |  | Specifies the valid data type for the parameter. |
| `description` | string | no |  | Provides a description of the parameter. |
| `isModifiable` | boolean | no |  | A Boolean value indicating whether the parameter can be modified. |
| `parameterName` | string | no |  | Specifies the name of the parameter. |
| `parameterValue` | string | no |  | Specifies the value of the parameter. |

### RelationalDatabasePasswordVersion

- Kind: enum

| Value | Description |
|---|---|
| `CURRENT` |  |
| `PREVIOUS` |  |
| `PENDING` |  |

### RenewalStatus

- Kind: enum

| Value | Description |
|---|---|
| `PendingAutoRenewal` |  |
| `PendingValidation` |  |
| `Success` |  |
| `Failed` |  |

### RenewalSummary

- Kind: structure
- Describes the status of a SSL/TLS certificate renewal managed by Amazon Lightsail.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainValidationRecords` | list<[DomainValidationRecord](shapes-2.md#domainvalidationrecord)> | no |  | An array of objects that describe the domain validation records of the certificate. |
| `renewalStatus` | [RenewalStatus](shapes-2.md#renewalstatus) | no |  | The renewal status of the certificate.<br>The following renewal status are possible:<br>- `PendingAutoRenewal` - Lightsail is attempting to automatically validate the domain names of the certificate. No further action is required.<br>- `PendingValidation` - Lightsail couldn't automatically validate one or more domain names of the certificate. You must take action to validate these domain names or the certificate won't be renewed. Check to make sure your certificate's domain validation records exist in your domain's DNS, and that your certificate remains in use.<br>- `Success` - All domain names in the certificate are validated, and Lightsail renewed the certificate. No further action is required.<br>- `Failed` - One or more domain names were not validated before the certificate expired, and Lightsail did not renew the certificate. You can request a new certificate using the `CreateCertificate` action. |
| `renewalStatusReason` | string | no |  | The reason for the renewal status of the certificate. |
| `updatedAt` | timestamp | no |  | The timestamp when the certificate was last updated. |

### ResourceBucketAccess

- Kind: enum

| Value | Description |
|---|---|
| `allow` |  |
| `deny` |  |

### ResourceLocation

- Kind: structure
- Describes the resource location.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `availabilityZone` | string | no |  | The Availability Zone. Follows the format `us-east-2a` (case-sensitive). |
| `regionName` | [RegionName](shapes-2.md#regionname) | no |  | The Amazon Web Services Region name. |

### ResourceReceivingAccess

- Kind: structure
- Describes an Amazon Lightsail instance that has access to a Lightsail bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | pattern `\S` | The name of the Lightsail instance. |
| `resourceType` | string | no | pattern `\S` | The Lightsail resource type (for example, `Instance`). |

### ResourceRecord

- Kind: structure
- Describes the domain name system (DNS) records to add to your domain's DNS to validate it for an Amazon Lightsail certificate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The name of the record. |
| `type` | string | no |  | The DNS record type. |
| `value` | string | no |  | The value for the DNS record. |

### ResourceType

- Kind: enum

| Value | Description |
|---|---|
| `ContainerService` |  |
| `Instance` |  |
| `StaticIp` |  |
| `KeyPair` |  |
| `InstanceSnapshot` |  |
| `Domain` |  |
| `PeeredVpc` |  |
| `LoadBalancer` |  |
| `LoadBalancerTlsCertificate` |  |
| `Disk` |  |
| `DiskSnapshot` |  |
| `RelationalDatabase` |  |
| `RelationalDatabaseSnapshot` |  |
| `ExportSnapshotRecord` |  |
| `CloudFormationStackRecord` |  |
| `Alarm` |  |
| `ContactMethod` |  |
| `Distribution` |  |
| `Certificate` |  |
| `Bucket` |  |
| `Subdomain` |  |

### ServiceException

- Kind: structure (error, server, HTTP 500)
- A general service exception.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | string | no |  |  |
| `docs` | string | no |  |  |
| `message` | string | no |  |  |
| `tip` | string | no |  |  |

### Session

- Kind: structure
- Describes a web-based, remote graphical user interface (GUI), Amazon DCV session. The session is used to access a virtual computer’s operating system or application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | pattern `\S` | The session name. |
| `url` | string | no | pattern `\S`; sensitive | The session URL. |
| `isPrimary` | boolean | no |  | When true, this Boolean value indicates the primary session for the specified resource. |

### SetupExecutionDetails

- Kind: structure
- Returns details about the commands that were run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `command` | string | no |  | The command that was executed. |
| `dateTime` | timestamp | no |  | The timestamp for when the request was run. |
| `name` | string | no | pattern `\S` | The name of the target resource. |
| `status` | [SetupStatus](shapes-2.md#setupstatus) | no |  | The status of the `SetupInstanceHttps` request. |
| `standardError` | string | no |  | The text written by the command to stderr. |
| `standardOutput` | string | no |  | The text written by the command to stdout. |
| `version` | string | no |  | The current version of the script.. |

### SetupHistory

- Kind: structure
- Returns a list of the commands that were ran on the target resource.<br>The status of each command is also returned.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `operationId` | string | no | pattern `\S` | A GUID that's used to identify the operation. |
| `request` | [SetupRequest](shapes-2.md#setuprequest) | no |  | Information about the specified request. |
| `resource` | [SetupHistoryResource](shapes-2.md#setuphistoryresource) | no |  | The target resource name for the request. |
| `executionDetails` | list<[SetupExecutionDetails](shapes-2.md#setupexecutiondetails)> | no |  | Describes the full details of the request. |
| `status` | [SetupStatus](shapes-2.md#setupstatus) | no |  | The status of the request. |

### SetupHistoryResource

- Kind: structure
- The Lightsail resource that `SetupHistory` was ran on.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | pattern `^\w[\w\-]*\w$` | The name of the Lightsail resource. |
| `arn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the Lightsail resource. |
| `createdAt` | timestamp | no |  | The timestamp for when the resource was created. |
| `location` | [ResourceLocation](shapes-2.md#resourcelocation) | no |  |  |
| `resourceType` | [ResourceType](shapes-2.md#resourcetype) | no |  | The Lightsail resource type. For example, `Instance`. |

### SetupRequest

- Kind: structure
- Returns information that was submitted during the `SetupInstanceHttps` request. Email information is redacted for privacy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `instanceName` | string | no | pattern `^\w[\w\-]*\w$` | The name of the Lightsail instance. |
| `domainNames` | list<string> | no | length 1..10 | The name of the domain and subdomains that the SSL/TLS certificate secures. |
| `certificateProvider` | [CertificateProvider](shapes-1.md#certificateprovider) | no |  | The Certificate Authority (CA) that issues the SSL/TLS certificate. |

### SetupStatus

- Kind: enum

| Value | Description |
|---|---|
| `succeeded` |  |
| `failed` |  |
| `inProgress` |  |

### StaticIp

- Kind: structure
- Describes a static IP.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | pattern `^\w[\w\-]*\w$` | The name of the static IP (`StaticIP-Ohio-EXAMPLE`). |
| `arn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the static IP (`arn:aws:lightsail:us-east-2:123456789101:StaticIp/9cbb4a9e-f8e3-4dfe-b57e-12345EXAMPLE`). |
| `supportCode` | string | no |  | The support code. Include this code in your email to support when you have questions about an instance or another resource in Lightsail. This code enables our support team to look up your Lightsail information more easily. |
| `createdAt` | timestamp | no |  | The timestamp when the static IP was created (`1479735304.222`). |
| `location` | [ResourceLocation](shapes-2.md#resourcelocation) | no |  | The region and Availability Zone where the static IP was created. |
| `resourceType` | [ResourceType](shapes-2.md#resourcetype) | no |  | The resource type (usually `StaticIp`). |
| `ipAddress` | string | no | pattern `^([0-9]{1,3}\.){3}[0-9]{1,3}$` | The static IP address. |
| `attachedTo` | string | no | pattern `^\w[\w\-]*\w$` | The instance where the static IP is attached (`Amazon_Linux-1GB-Ohio-1`). |
| `isAttached` | boolean | no |  | A Boolean value indicating whether the static IP is attached. |

### Status

- Kind: enum

| Value | Description |
|---|---|
| `startExpired` |  |
| `notStarted` |  |
| `started` |  |
| `starting` |  |
| `stopped` |  |
| `stopping` |  |
| `settingUpInstance` |  |
| `failedInstanceCreation` |  |
| `failedStartingGUISession` |  |
| `failedStoppingGUISession` |  |

### StatusType

- Kind: enum

| Value | Description |
|---|---|
| `Active` |  |
| `Inactive` |  |

### StopInstanceOnIdleRequest

- Kind: structure
- Describes a request to create or edit the `StopInstanceOnIdle` add-on.<br>Important:<br>This add-on only applies to Lightsail for Research resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `threshold` | string | no |  | The value to compare with the duration. |
| `duration` | string | no |  | The amount of idle time in minutes after which your virtual computer will automatically stop. |

### SubdomainAssociationAction

- Kind: enum

| Value | Description |
|---|---|
| `ASSOCIATE` |  |
| `DISASSOCIATE` |  |
| `TRANSFER` |  |

### SubdomainAttachableResource

- Kind: structure
- Describes a Lightsail resource that a subdomain is associated with, or is being associated with.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the resource. |
| `name` | string | no | pattern `^\w[\w\-]*\w$` | The name of the resource. |
| `attachedAt` | timestamp | no |  | The timestamp when the subdomain was associated with the resource. |

### SubdomainState

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `CREATE_FAILED` |  |
| `UNATTACHED` |  |
| `ATTACHING` |  |
| `ATTACHED` |  |
| `DETACHING` |  |
| `TRANSFERRING` |  |
| `IMPLICIT` |  |

### Tag

- Kind: structure
- Describes a tag key and optional value assigned to an Amazon Lightsail resource.<br>For more information about tags in Lightsail, see the [Amazon Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-tags).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | no |  | The key of the tag.<br>Constraints: Tag keys accept a maximum of 128 letters, numbers, spaces in UTF-8, or the following characters: + - = . \_ : / @ |
| `value` | string | no |  | The value of the tag.<br>Constraints: Tag values accept a maximum of 256 letters, numbers, spaces in UTF-8, or the following characters: + - = . \_ : / @ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/lightsail/service/2016-11-28/lightsail-2016-11-28.json (api-models-aws commit `2db75858fb106a3570a7f936172e785c7b2f12c1`, 2026-12-23).
- Deprecated: members of the data type `Disk`: `attachmentState` is marked deprecated in the Smithy model (`smithy.api#deprecated`, no message); `gbInUse` is marked deprecated in the Smithy model (`smithy.api#deprecated`, no message).

## Related

- [README](README.md)
