---
source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/lightsail/service/2016-11-28/lightsail-2016-11-28.json
---

# Amazon Lightsail operations (lightsail) (part 1/3)

## Signature / Usage

Operations of `lightsail` (sdkId `Lightsail`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AllocateStaticIp`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: Lightsail_20161128.AllocateStaticIp
```

## Options / Props

### `AllocateStaticIp`

- Allocates a static IP address.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.AllocateStaticIp`
- CLI: `aws lightsail allocate-static-ip`
- boto3: `allocate_static_ip` (client `lightsail`)
- IAM actions: `lightsail:AllocateStaticIp`

Request (`AllocateStaticIpRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `staticIpName` | string | yes | pattern `^\w[\w\-]*\w$` | The name of the static IP address. |

Response (`AllocateStaticIpResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `operations` | list<[Operation](shapes-2.md#operation)> |  | An array of objects that describe the result of the action, such as the status of the request, the timestamp of the request, and the resources affected by the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `AttachCertificateToDistribution`

- Attaches an SSL/TLS certificate to your Amazon Lightsail content delivery network (CDN) distribution.<br>After the certificate is attached, your distribution accepts HTTPS traffic for all of the domains that are associated with the certificate.<br>Use the `CreateCertificate` action to create a certificate that you can attach to your distribution.<br>Important:<br>Only certificates created in the `us-east-1` Amazon Web Services Region can be attached to Lightsail distributions. Lightsail distributions are global resources that can reference an origin in any Amazon Web Services Region, and distribute its content globally. However, all distributions are located in the `us-east-1` Region.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.AttachCertificateToDistribution`
- CLI: `aws lightsail attach-certificate-to-distribution`
- boto3: `attach_certificate_to_distribution` (client `lightsail`)
- IAM actions: `lightsail:AttachCertificateToDistribution`

Request (`AttachCertificateToDistributionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `distributionName` | string | yes | pattern `^\w[\w\-]*\w$` | The name of the distribution that the certificate will be attached to.<br>Use the `GetDistributions` action to get a list of distribution names that you can specify. |
| `certificateName` | string | yes | pattern `^\w[\w\-]*\w$` | The name of the certificate to attach to a distribution.<br>Only certificates with a status of `ISSUED` can be attached to a distribution.<br>Use the `GetCertificates` action to get a list of certificate names that you can specify.<br>Note:<br>This is the name of the certificate resource type and is used only to reference the certificate in other API actions. It can be different than the domain name of the certificate. For example, your certificate name might be `WordPress-Blog-Certificate` and the domain name of the certificate might be `example.com`. |

Response (`AttachCertificateToDistributionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `operation` | [Operation](shapes-2.md#operation) |  | An object that describes the result of the action, such as the status of the request, the timestamp of the request, and the resources affected by the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `AttachDisk`

- Attaches a block storage disk to a running or stopped Lightsail instance and exposes it to the instance with the specified disk name.<br>The `attach disk` operation supports tag-based access control via resource tags applied to the resource identified by `disk name`. For more information, see the [Amazon Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-controlling-access-using-tags).
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.AttachDisk`
- CLI: `aws lightsail attach-disk`
- boto3: `attach_disk` (client `lightsail`)
- IAM actions: `lightsail:AttachDisk`

Request (`AttachDiskRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `diskName` | string | yes | pattern `^\w[\w\-]*\w$` | The unique Lightsail disk name (`my-disk`). |
| `instanceName` | string | yes | pattern `^\w[\w\-]*\w$` | The name of the Lightsail instance where you want to utilize the storage disk. |
| `diskPath` | string | yes | pattern `\S` | The disk path to expose to the instance (`/dev/xvdf`). |
| `autoMounting` | boolean | no |  | A Boolean value used to determine the automatic mounting of a storage volume to a virtual computer. The default value is `False`.<br>Important:<br>This value only applies to Lightsail for Research resources. |

Response (`AttachDiskResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `operations` | list<[Operation](shapes-2.md#operation)> |  | An array of objects that describe the result of the action, such as the status of the request, the timestamp of the request, and the resources affected by the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `AttachInstancesToLoadBalancer`

- Attaches one or more Lightsail instances to a load balancer.<br>After some time, the instances are attached to the load balancer and the health check status is available.<br>The `attach instances to load balancer` operation supports tag-based access control via resource tags applied to the resource identified by `load balancer name`. For more information, see the [Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-controlling-access-using-tags).
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.AttachInstancesToLoadBalancer`
- CLI: `aws lightsail attach-instances-to-load-balancer`
- boto3: `attach_instances_to_load_balancer` (client `lightsail`)
- IAM actions: `lightsail:AttachInstancesToLoadBalancer`

Request (`AttachInstancesToLoadBalancerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `loadBalancerName` | string | yes | pattern `^\w[\w\-]*\w$` | The name of the load balancer. |
| `instanceNames` | list<string> | yes |  | An array of strings representing the instance name(s) you want to attach to your load balancer.<br>An instance must be `running` before you can attach it to your load balancer.<br>There are no additional limits on the number of instances you can attach to your load balancer, aside from the limit of Lightsail instances you can create in your account (20). |

Response (`AttachInstancesToLoadBalancerResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `operations` | list<[Operation](shapes-2.md#operation)> |  | An array of objects that describe the result of the action, such as the status of the request, the timestamp of the request, and the resources affected by the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `AttachLoadBalancerTlsCertificate`

- Attaches a Transport Layer Security (TLS) certificate to your load balancer. TLS is just an updated, more secure version of Secure Socket Layer (SSL).<br>Once you create and validate your certificate, you can attach it to your load balancer. You can also use this API to rotate the certificates on your account. Use the `AttachLoadBalancerTlsCertificate` action with the non-attached certificate, and it will replace the existing one and become the attached certificate.<br>The `AttachLoadBalancerTlsCertificate` operation supports tag-based access control via resource tags applied to the resource identified by `load balancer name`. For more information, see the [Amazon Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-controlling-access-using-tags).
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.AttachLoadBalancerTlsCertificate`
- CLI: `aws lightsail attach-load-balancer-tls-certificate`
- boto3: `attach_load_balancer_tls_certificate` (client `lightsail`)
- IAM actions: `lightsail:AttachLoadBalancerTlsCertificate`

Request (`AttachLoadBalancerTlsCertificateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `loadBalancerName` | string | yes | pattern `^\w[\w\-]*\w$` | The name of the load balancer to which you want to associate the SSL/TLS certificate. |
| `certificateName` | string | yes | pattern `^\w[\w\-]*\w$` | The name of your SSL/TLS certificate. |

Response (`AttachLoadBalancerTlsCertificateResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `operations` | list<[Operation](shapes-2.md#operation)> |  | An array of objects that describe the result of the action, such as the status of the request, the timestamp of the request, and the resources affected by the request.<br>These SSL/TLS certificates are only usable by Lightsail load balancers. You can't get the certificate and use it for another purpose. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `AttachStaticIp`

- Attaches a static IP address to a specific Amazon Lightsail instance.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.AttachStaticIp`
- CLI: `aws lightsail attach-static-ip`
- boto3: `attach_static_ip` (client `lightsail`)
- IAM actions: `lightsail:AttachStaticIp`

Request (`AttachStaticIpRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `staticIpName` | string | yes | pattern `^\w[\w\-]*\w$` | The name of the static IP. |
| `instanceName` | string | yes | pattern `^\w[\w\-]*\w$` | The instance name to which you want to attach the static IP address. |

Response (`AttachStaticIpResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `operations` | list<[Operation](shapes-2.md#operation)> |  | An array of objects that describe the result of the action, such as the status of the request, the timestamp of the request, and the resources affected by the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `CheckSubdomainAvailability`

- Checks whether a Lightsail subdomain is available to create. Optionally, reserves the subdomain for your account for 15 minutes.<br>If you don't reserve the subdomain, another account can create it before you do.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.CheckSubdomainAvailability`
- CLI: `aws lightsail check-subdomain-availability`
- boto3: `check_subdomain_availability` (client `lightsail`)
- IAM actions: not listed in the Service Authorization Reference

Request (`CheckSubdomainAvailabilityRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `subdomainName` | string | yes |  | The subdomain to check (for example, `mysite` or `blog.mysite`).<br>A subdomain can contain one or two labels separated by a period (`.`). Each label must start and end with a lowercase letter or a number, and can contain only lowercase letters, numbers, and hyphens (`-`). The name can be up to 39 characters long, including periods. Labels that start with `xn--` aren't supported, and some names are reserved.<br>Specify only the subdomain. A web address, such as `mysite.amazonlightsail.com`, isn't accepted. |
| `reserve` | boolean | no |  | Specifies whether to reserve the subdomain for your account if it's available. A reservation holds the subdomain for 15 minutes so that other accounts can't create it. Checking the subdomain again doesn't extend the reservation.<br>For a nested subdomain, such as `blog.mysite`, the top-level subdomain (`mysite`) is reserved.<br>You can have up to 5 active reservations at a time. |

Response (`CheckSubdomainAvailabilityResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `available` | boolean |  | A Boolean value that indicates whether the subdomain is available to create. |
| `reservationExpiresAt` | timestamp |  | The timestamp when the reservation of the subdomain expires.<br>The expiry is returned only when your account holds an active reservation for the subdomain. |
| `subdomainName` | string |  | The subdomain that was checked. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `CloseInstancePublicPorts`

- Closes ports for a specific Amazon Lightsail instance.<br>The `CloseInstancePublicPorts` action supports tag-based access control via resource tags applied to the resource identified by `instanceName`. For more information, see the [Amazon Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-controlling-access-using-tags).
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.CloseInstancePublicPorts`
- CLI: `aws lightsail close-instance-public-ports`
- boto3: `close_instance_public_ports` (client `lightsail`)
- IAM actions: `lightsail:CloseInstancePublicPorts`

Request (`CloseInstancePublicPortsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `portInfo` | [PortInfo](shapes-2.md#portinfo) | yes |  | An object to describe the ports to close for the specified instance. |
| `instanceName` | string | yes | pattern `^\w[\w\-]*\w$` | The name of the instance for which to close ports. |

Response (`CloseInstancePublicPortsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `operation` | [Operation](shapes-2.md#operation) |  | An object that describes the result of the action, such as the status of the request, the timestamp of the request, and the resources affected by the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `CopySnapshot`

- Copies a manual snapshot of an instance or disk as another manual snapshot, or copies an automatic snapshot of an instance or disk as a manual snapshot. This operation can also be used to copy a manual or automatic snapshot of an instance or a disk from one Amazon Web Services Region to another in Amazon Lightsail.<br>When copying a manual snapshot, be sure to define the `source region`, `source snapshot name`, and `target snapshot name` parameters.<br>When copying an automatic snapshot, be sure to define the `source region`, `source resource name`, `target snapshot name`, and either the `restore date` or the `use latest restorable auto snapshot` parameters.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.CopySnapshot`
- CLI: `aws lightsail copy-snapshot`
- boto3: `copy_snapshot` (client `lightsail`)
- IAM actions: `lightsail:CopySnapshot`

Request (`CopySnapshotRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourceSnapshotName` | string | no | pattern `^\w[\w\-]*\w$` | The name of the source manual snapshot to copy.<br>Constraint:<br>- Define this parameter only when copying a manual snapshot as another manual snapshot. |
| `sourceResourceName` | string | no |  | The name of the source instance or disk from which the source automatic snapshot was created.<br>Constraint:<br>- Define this parameter only when copying an automatic snapshot as a manual snapshot. For more information, see the [Amazon Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-keeping-automatic-snapshots). |
| `restoreDate` | string | no |  | The date of the source automatic snapshot to copy. Use the `get auto snapshots` operation to identify the dates of the available automatic snapshots.<br>Constraints:<br>- Must be specified in `YYYY-MM-DD` format.<br>- This parameter cannot be defined together with the `use latest restorable auto snapshot` parameter. The `restore date` and `use latest restorable auto snapshot` parameters are mutually exclusive.<br>- Define this parameter only when copying an automatic snapshot as a manual snapshot. For more information, see the [Amazon Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-keeping-automatic-snapshots). |
| `useLatestRestorableAutoSnapshot` | boolean | no |  | A Boolean value to indicate whether to use the latest available automatic snapshot of the specified source instance or disk.<br>Constraints:<br>- This parameter cannot be defined together with the `restore date` parameter. The `use latest restorable auto snapshot` and `restore date` parameters are mutually exclusive.<br>- Define this parameter only when copying an automatic snapshot as a manual snapshot. For more information, see the [Amazon Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-keeping-automatic-snapshots). |
| `targetSnapshotName` | string | yes | pattern `^\w[\w\-]*\w$` | The name of the new manual snapshot to be created as a copy. |
| `sourceRegion` | [RegionName](shapes-2.md#regionname) | yes |  | The Amazon Web Services Region where the source manual or automatic snapshot is located. |

Response (`CopySnapshotResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `operations` | list<[Operation](shapes-2.md#operation)> |  | An array of objects that describe the result of the action, such as the status of the request, the timestamp of the request, and the resources affected by the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `CreateBucket`

- Creates an Amazon Lightsail bucket.<br>A bucket is a cloud storage resource available in the Lightsail object storage service. Use buckets to store objects such as data and its descriptive metadata. For more information about buckets, see [Buckets in Amazon Lightsail](https://docs.aws.amazon.com/lightsail/latest/userguide/buckets-in-amazon-lightsail) in the Amazon Lightsail Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.CreateBucket`
- CLI: `aws lightsail create-bucket`
- boto3: `create_bucket` (client `lightsail`)
- IAM actions: `lightsail:CreateBucket`, `lightsail:TagResource`

Request (`CreateBucketRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucketName` | string | yes | length 3..54; pattern `^[a-z0-9][a-z0-9-]{1,52}[a-z0-9]$` | The name for the bucket.<br>For more information about bucket names, see [Bucket naming rules in Amazon Lightsail](https://docs.aws.amazon.com/lightsail/latest/userguide/bucket-naming-rules-in-amazon-lightsail) in the Amazon Lightsail Developer Guide. |
| `bundleId` | string | yes | pattern `\S` | The ID of the bundle to use for the bucket.<br>A bucket bundle specifies the monthly cost, storage space, and data transfer quota for a bucket.<br>Use the [GetBucketBundles](https://docs.aws.amazon.com/lightsail/2016-11-28/api-reference/API_GetBucketBundles.html) action to get a list of bundle IDs that you can specify.<br>Use the [UpdateBucketBundle](https://docs.aws.amazon.com/lightsail/2016-11-28/api-reference/API_UpdateBucketBundle.html) action to change the bundle after the bucket is created. |
| `tags` | list<[Tag](shapes-2.md#tag)> | no |  | The tag keys and optional values to add to the bucket during creation.<br>Use the [TagResource](https://docs.aws.amazon.com/lightsail/2016-11-28/api-reference/API_TagResource.html) action to tag the bucket after it's created. |
| `enableObjectVersioning` | boolean | no |  | A Boolean value that indicates whether to enable versioning of objects in the bucket.<br>For more information about versioning, see [Enabling and suspending object versioning in a bucket in Amazon Lightsail](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-managing-bucket-object-versioning) in the Amazon Lightsail Developer Guide. |

Response (`CreateBucketResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `bucket` | [Bucket](shapes-2.md#bucket) |  | An object that describes the bucket that is created. |
| `operations` | list<[Operation](shapes-2.md#operation)> |  | An array of objects that describe the result of the action, such as the status of the request, the timestamp of the request, and the resources affected by the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `CreateBucketAccessKey`

- Creates a new access key for the specified Amazon Lightsail bucket. Access keys consist of an access key ID and corresponding secret access key.<br>Access keys grant full programmatic access to the specified bucket and its objects. You can have a maximum of two access keys per bucket. Use the [GetBucketAccessKeys](https://docs.aws.amazon.com/lightsail/2016-11-28/api-reference/API_GetBucketAccessKeys.html) action to get a list of current access keys for a specific bucket. For more information about access keys, see [Creating access keys for a bucket in Amazon Lightsail](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-creating-bucket-access-keys) in the Amazon Lightsail Developer Guide.<br>Important:<br>The `secretAccessKey` value is returned only in response to the `CreateBucketAccessKey` action. You can get a secret access key only when you first create an access key; you cannot get the secret access key later. If you lose the secret access key, you must create a new access key.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.CreateBucketAccessKey`
- CLI: `aws lightsail create-bucket-access-key`
- boto3: `create_bucket_access_key` (client `lightsail`)
- IAM actions: `lightsail:CreateBucketAccessKey`

Request (`CreateBucketAccessKeyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucketName` | string | yes | length 3..54; pattern `^[a-z0-9][a-z0-9-]{1,52}[a-z0-9]$` | The name of the bucket that the new access key will belong to, and grant access to. |

Response (`CreateBucketAccessKeyResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `accessKey` | [AccessKey](shapes-2.md#accesskey) |  | An object that describes the access key that is created. |
| `operations` | list<[Operation](shapes-2.md#operation)> |  | An array of objects that describe the result of the action, such as the status of the request, the timestamp of the request, and the resources affected by the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `CreateCertificate`

- Creates an SSL/TLS certificate for an Amazon Lightsail content delivery network (CDN) distribution and a container service.<br>After the certificate is valid, use the `AttachCertificateToDistribution` action to use the certificate and its domains with your distribution. Or use the `UpdateContainerService` action to use the certificate and its domains with your container service.<br>Important:<br>Only certificates created in the `us-east-1` Amazon Web Services Region can be attached to Lightsail distributions. Lightsail distributions are global resources that can reference an origin in any Amazon Web Services Region, and distribute its content globally. However, all distributions are located in the `us-east-1` Region.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.CreateCertificate`
- CLI: `aws lightsail create-certificate`
- boto3: `create_certificate` (client `lightsail`)
- IAM actions: `lightsail:CreateCertificate`, `lightsail:TagResource`

Request (`CreateCertificateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `certificateName` | string | yes |  | The name for the certificate. |
| `domainName` | string | yes |  | The domain name (`example.com`) for the certificate. |
| `subjectAlternativeNames` | list<string> | no |  | An array of strings that specify the alternate domains (`example2.com`) and subdomains (`blog.example.com`) for the certificate.<br>You can specify a maximum of nine alternate domains (in addition to the primary domain name).<br>Wildcard domain entries (`*.example.com`) are not supported. |
| `tags` | list<[Tag](shapes-2.md#tag)> | no |  | The tag keys and optional values to add to the certificate during create.<br>Use the `TagResource` action to tag a resource after it's created. |

Response (`CreateCertificateResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `certificate` | [CertificateSummary](shapes-2.md#certificatesummary) |  | An object that describes the certificate created. |
| `operations` | list<[Operation](shapes-2.md#operation)> |  | An array of objects that describe the result of the action, such as the status of the request, the timestamp of the request, and the resources affected by the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `CreateCloudFormationStack`

- Creates an AWS CloudFormation stack, which creates a new Amazon EC2 instance from an exported Amazon Lightsail snapshot. This operation results in a CloudFormation stack record that can be used to track the AWS CloudFormation stack created. Use the `get cloud formation stack records` operation to get a list of the CloudFormation stacks created.<br>Important:<br>Wait until after your new Amazon EC2 instance is created before running the `create cloud formation stack` operation again with the same export snapshot record.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.CreateCloudFormationStack`
- CLI: `aws lightsail create-cloud-formation-stack`
- boto3: `create_cloud_formation_stack` (client `lightsail`)
- IAM actions: `lightsail:CreateCloudFormationStack`

Request (`CreateCloudFormationStackRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `instances` | list<[InstanceEntry](shapes-2.md#instanceentry)> | yes |  | An array of parameters that will be used to create the new Amazon EC2 instance. You can only pass one instance entry at a time in this array. You will get an invalid parameter error if you pass more than one instance entry in this array. |

Response (`CreateCloudFormationStackResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `operations` | list<[Operation](shapes-2.md#operation)> |  | An array of objects that describe the result of the action, such as the status of the request, the timestamp of the request, and the resources affected by the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `CreateContactMethod`

- Creates an email or SMS text message contact method.<br>A contact method is used to send you notifications about your Amazon Lightsail resources. You can add one email address and one mobile phone number contact method in each Amazon Web Services Region. However, SMS text messaging is not supported in some Amazon Web Services Regions, and SMS text messages cannot be sent to some countries/regions. For more information, see [Notifications in Amazon Lightsail](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-notifications).<br>The `create contact method` operation supports tag-based access control via request tags. For more information, see the [Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-controlling-access-using-tags).
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.CreateContactMethod`
- CLI: `aws lightsail create-contact-method`
- boto3: `create_contact_method` (client `lightsail`)
- IAM actions: `lightsail:CreateContactMethod`, `lightsail:TagResource`

Request (`CreateContactMethodRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `protocol` | [ContactProtocol](shapes-1.md#contactprotocol) | yes |  | The protocol of the contact method, such as `Email` or `SMS` (text messaging).<br>The `SMS` protocol is supported only in the following Amazon Web Services Regions.<br>- US East (N. Virginia) (`us-east-1`)<br>- US West (Oregon) (`us-west-2`)<br>- Europe (Ireland) (`eu-west-1`)<br>- Asia Pacific (Tokyo) (`ap-northeast-1`)<br>- Asia Pacific (Singapore) (`ap-southeast-1`)<br>- Asia Pacific (Sydney) (`ap-southeast-2`)<br>For a list of countries/regions where SMS text messages can be sent, and the latest Amazon Web Services Regions where SMS text messaging is supported, see [Supported Regions and Countries](https://docs.aws.amazon.com/sns/latest/dg/sns-supported-regions-countries.html) in the Amazon SNS Developer Guide.<br>For more information about notifications in Amazon Lightsail, see [Notifications in Amazon Lightsail](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-notifications). |
| `contactEndpoint` | string | yes | length 1..256 | The destination of the contact method, such as an email address or a mobile phone number.<br>Use the E.164 format when specifying a mobile phone number. E.164 is a standard for the phone number structure used for international telecommunication. Phone numbers that follow this format can have a maximum of 15 digits, and they are prefixed with the plus character (+) and the country code. For example, a U.S. phone number in E.164 format would be specified as +1XXX5550100. For more information, see [E.164](https://en.wikipedia.org/wiki/E.164) on Wikipedia. |
| `tags` | list<[Tag](shapes-2.md#tag)> | no |  | The tag keys and optional values to add to the contact method during create.<br>Use the `TagResource` action to tag a resource after it's created. |

Response (`CreateContactMethodResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `operations` | list<[Operation](shapes-2.md#operation)> |  | An array of objects that describe the result of the action, such as the status of the request, the timestamp of the request, and the resources affected by the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `CreateContainerService`

- Creates an Amazon Lightsail container service.<br>A Lightsail container service is a compute resource to which you can deploy containers. For more information, see [Container services in Amazon Lightsail](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-container-services) in the Lightsail Dev Guide.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.CreateContainerService`
- CLI: `aws lightsail create-container-service`
- boto3: `create_container_service` (client `lightsail`)
- IAM actions: `lightsail:CreateContainerService`, `lightsail:TagResource`

Request (`CreateContainerServiceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceName` | string | yes | length 1..63; pattern `^[a-z0-9]{1,2}\|[a-z0-9][a-z0-9-]+[a-z0-9]$` | The name for the container service.<br>The name that you specify for your container service will make up part of its default domain. The default domain of a container service is typically `https://<ServiceName>.<RandomGUID>.<AWSRegion>.cs.amazonlightsail.com`. If the name of your container service is `container-service-1`, and it's located in the US East (Ohio) Amazon Web Services Region (`us-east-2`), then the domain for your container service will be like the following example: `https://container-service-1.ur4EXAMPLE2uq.us-east-2.cs.amazonlightsail.com`<br>The following are the requirements for container service names:<br>- Must be unique within each Amazon Web Services Region in your Lightsail account.<br>- Must contain 1 to 63 characters.<br>- Must contain only alphanumeric characters and hyphens.<br>- A hyphen (-) can separate words but cannot be at the start or end of the name. |
| `power` | [ContainerServicePowerName](shapes-1.md#containerservicepowername) | yes |  | The power specification for the container service.<br>The power specifies the amount of memory, vCPUs, and base monthly cost of each node of the container service. The `power` and `scale` of a container service makes up its configured capacity. To determine the monthly price of your container service, multiply the base price of the `power` with the `scale` (the number of nodes) of the service.<br>Use the `GetContainerServicePowers` action to get a list of power options that you can specify using this parameter, and their base monthly cost. |
| `scale` | integer | yes | range 1..20 | The scale specification for the container service.<br>The scale specifies the allocated compute nodes of the container service. The `power` and `scale` of a container service makes up its configured capacity. To determine the monthly price of your container service, multiply the base price of the `power` with the `scale` (the number of nodes) of the service. |
| `tags` | list<[Tag](shapes-2.md#tag)> | no |  | The tag keys and optional values to add to the container service during create.<br>Use the `TagResource` action to tag a resource after it's created.<br>For more information about tags in Lightsail, see the [Amazon Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-tags). |
| `publicDomainNames` | map<string, list<string>> | no |  | The public domain names to use with the container service, such as `example.com` and `www.example.com`.<br>You can specify up to four public domain names for a container service. The domain names that you specify are used when you create a deployment with a container configured as the public endpoint of your container service.<br>If you don't specify public domain names, then you can use the default domain of the container service.<br>Important:<br>You must create and validate an SSL/TLS certificate before you can use public domain names with your container service. Use the `CreateCertificate` action to create a certificate for the public domain names you want to use with your container service.<br>You can specify public domain names using a string to array map as shown in the example later on this page. |
| `deployment` | [ContainerServiceDeploymentRequest](shapes-1.md#containerservicedeploymentrequest) | no |  | An object that describes a deployment for the container service.<br>A deployment specifies the containers that will be launched on the container service and their settings, such as the ports to open, the environment variables to apply, and the launch command to run. It also specifies the container that will serve as the public endpoint of the deployment and its settings, such as the HTTP or HTTPS port to use, and the health check configuration. |
| `privateRegistryAccess` | [PrivateRegistryAccessRequest](shapes-2.md#privateregistryaccessrequest) | no |  | An object to describe the configuration for the container service to access private container image repositories, such as Amazon Elastic Container Registry (Amazon ECR) private repositories.<br>For more information, see [Configuring access to an Amazon ECR private repository for an Amazon Lightsail container service](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-container-service-ecr-private-repo-access) in the Amazon Lightsail Developer Guide. |

Response (`CreateContainerServiceResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `containerService` | [ContainerService](shapes-2.md#containerservice) |  | An object that describes a container service. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `CreateContainerServiceDeployment`

- Creates a deployment for your Amazon Lightsail container service.<br>A deployment specifies the containers that will be launched on the container service and their settings, such as the ports to open, the environment variables to apply, and the launch command to run. It also specifies the container that will serve as the public endpoint of the deployment and its settings, such as the HTTP or HTTPS port to use, and the health check configuration.<br>You can deploy containers to your container service using container images from a public registry such as Amazon ECR Public, or from your local machine. For more information, see [Creating container images for your Amazon Lightsail container services](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-creating-container-images) in the Amazon Lightsail Developer Guide.<br>Important:<br>Amazon Lightsail container services run on the `x86_64` architecture. The container images you deploy must be built for the `linux/amd64` platform. This matters most if you build on an `arm64` machine, such as a Mac with Apple silicon or a Graviton instance. Add the `--platform linux/amd64` option to your `docker build` command. Containers built for another platform fail to start, and the deployment fails.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.CreateContainerServiceDeployment`
- CLI: `aws lightsail create-container-service-deployment`
- boto3: `create_container_service_deployment` (client `lightsail`)
- IAM actions: `lightsail:CreateContainerServiceDeployment`

Request (`CreateContainerServiceDeploymentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceName` | string | yes | length 1..63; pattern `^[a-z0-9]{1,2}\|[a-z0-9][a-z0-9-]+[a-z0-9]$` | The name of the container service for which to create the deployment. |
| `containers` | map<string, [Container](shapes-1.md#container)> | no |  | An object that describes the settings of the containers that will be launched on the container service. |
| `publicEndpoint` | [EndpointRequest](shapes-1.md#endpointrequest) | no |  | An object that describes the settings of the public endpoint for the container service. |

Response (`CreateContainerServiceDeploymentResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `containerService` | [ContainerService](shapes-2.md#containerservice) |  | An object that describes a container service. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `CreateContainerServiceRegistryLogin`

- Creates a temporary set of log in credentials that you can use to log in to the Docker process on your local machine. After you're logged in, you can use the native Docker commands to push your local container images to the container image registry of your Amazon Lightsail account so that you can use them with your Lightsail container service. The log in credentials expire 12 hours after they are created, at which point you will need to create a new set of log in credentials.<br>Note:<br>You can only push container images to the container service registry of your Lightsail account. You cannot pull container images or perform any other container image management actions on the container service registry.<br>After you push your container images to the container image registry of your Lightsail account, use the `RegisterContainerImage` action to register the pushed images to a specific Lightsail container service.<br>Note:<br>This action is not required if you install and use the Lightsail Control (lightsailctl) plugin to push container images to your Lightsail container service. For more information, see [Pushing and managing container images on your Amazon Lightsail container services](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-pushing-container-images) in the Amazon Lightsail Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.CreateContainerServiceRegistryLogin`
- CLI: `aws lightsail create-container-service-registry-login`
- boto3: `create_container_service_registry_login` (client `lightsail`)
- IAM actions: `lightsail:CreateContainerServiceRegistryLogin`

Request (`CreateContainerServiceRegistryLoginRequest`):

(no members)

Response (`CreateContainerServiceRegistryLoginResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `registryLogin` | [ContainerServiceRegistryLogin](shapes-1.md#containerserviceregistrylogin) |  | An object that describes the log in information for the container service registry of your Lightsail account. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `CreateDisk`

- Creates a block storage disk that can be attached to an Amazon Lightsail instance in the same Availability Zone (`us-east-2a`).<br>The `create disk` operation supports tag-based access control via request tags. For more information, see the [Amazon Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-controlling-access-using-tags).
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.CreateDisk`
- CLI: `aws lightsail create-disk`
- boto3: `create_disk` (client `lightsail`)
- IAM actions: `lightsail:CreateDisk`, `lightsail:TagResource`

Request (`CreateDiskRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `diskName` | string | yes | pattern `^\w[\w\-]*\w$` | The unique Lightsail disk name (`my-disk`). |
| `availabilityZone` | string | yes | pattern `\S` | The Availability Zone where you want to create the disk (`us-east-2a`). Use the same Availability Zone as the Lightsail instance to which you want to attach the disk.<br>Use the `get regions` operation to list the Availability Zones where Lightsail is currently available. |
| `sizeInGb` | integer | yes |  | The size of the disk in GB (`32`). |
| `tags` | list<[Tag](shapes-2.md#tag)> | no |  | The tag keys and optional values to add to the resource during create.<br>Use the `TagResource` action to tag a resource after it's created. |
| `addOns` | list<[AddOnRequest](shapes-2.md#addonrequest)> | no |  | An array of objects that represent the add-ons to enable for the new disk. |

Response (`CreateDiskResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `operations` | list<[Operation](shapes-2.md#operation)> |  | An array of objects that describe the result of the action, such as the status of the request, the timestamp of the request, and the resources affected by the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `CreateDiskFromSnapshot`

- Creates a block storage disk from a manual or automatic snapshot of a disk. The resulting disk can be attached to an Amazon Lightsail instance in the same Availability Zone (`us-east-2a`).<br>The `create disk from snapshot` operation supports tag-based access control via request tags and resource tags applied to the resource identified by `disk snapshot name`. For more information, see the [Amazon Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-controlling-access-using-tags).
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.CreateDiskFromSnapshot`
- CLI: `aws lightsail create-disk-from-snapshot`
- boto3: `create_disk_from_snapshot` (client `lightsail`)
- IAM actions: `lightsail:CreateDiskFromSnapshot`, `lightsail:TagResource`

Request (`CreateDiskFromSnapshotRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `diskName` | string | yes | pattern `^\w[\w\-]*\w$` | The unique Lightsail disk name (`my-disk`). |
| `diskSnapshotName` | string | no | pattern `^\w[\w\-]*\w$` | The name of the disk snapshot (`my-snapshot`) from which to create the new storage disk.<br>Constraint:<br>- This parameter cannot be defined together with the `source disk name` parameter. The `disk snapshot name` and `source disk name` parameters are mutually exclusive. |
| `availabilityZone` | string | yes | pattern `\S` | The Availability Zone where you want to create the disk (`us-east-2a`). Choose the same Availability Zone as the Lightsail instance where you want to create the disk.<br>Use the GetRegions operation to list the Availability Zones where Lightsail is currently available. |
| `sizeInGb` | integer | yes |  | The size of the disk in GB (`32`). |
| `tags` | list<[Tag](shapes-2.md#tag)> | no |  | The tag keys and optional values to add to the resource during create.<br>Use the `TagResource` action to tag a resource after it's created. |
| `addOns` | list<[AddOnRequest](shapes-2.md#addonrequest)> | no |  | An array of objects that represent the add-ons to enable for the new disk. |
| `sourceDiskName` | string | no |  | The name of the source disk from which the source automatic snapshot was created.<br>Constraints:<br>- This parameter cannot be defined together with the `disk snapshot name` parameter. The `source disk name` and `disk snapshot name` parameters are mutually exclusive.<br>- Define this parameter only when creating a new disk from an automatic snapshot. For more information, see the [Amazon Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-configuring-automatic-snapshots). |
| `restoreDate` | string | no |  | The date of the automatic snapshot to use for the new disk. Use the `get auto snapshots` operation to identify the dates of the available automatic snapshots.<br>Constraints:<br>- Must be specified in `YYYY-MM-DD` format.<br>- This parameter cannot be defined together with the `use latest restorable auto snapshot` parameter. The `restore date` and `use latest restorable auto snapshot` parameters are mutually exclusive.<br>- Define this parameter only when creating a new disk from an automatic snapshot. For more information, see the [Amazon Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-configuring-automatic-snapshots). |
| `useLatestRestorableAutoSnapshot` | boolean | no |  | A Boolean value to indicate whether to use the latest available automatic snapshot.<br>Constraints:<br>- This parameter cannot be defined together with the `restore date` parameter. The `use latest restorable auto snapshot` and `restore date` parameters are mutually exclusive.<br>- Define this parameter only when creating a new disk from an automatic snapshot. For more information, see the [Amazon Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-configuring-automatic-snapshots). |

Response (`CreateDiskFromSnapshotResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `operations` | list<[Operation](shapes-2.md#operation)> |  | An array of objects that describe the result of the action, such as the status of the request, the timestamp of the request, and the resources affected by the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `CreateDiskSnapshot`

- Creates a snapshot of a block storage disk. You can use snapshots for backups, to make copies of disks, and to save data before shutting down a Lightsail instance.<br>You can take a snapshot of an attached disk that is in use; however, snapshots only capture data that has been written to your disk at the time the snapshot command is issued. This may exclude any data that has been cached by any applications or the operating system. If you can pause any file systems on the disk long enough to take a snapshot, your snapshot should be complete. Nevertheless, if you cannot pause all file writes to the disk, you should unmount the disk from within the Lightsail instance, issue the create disk snapshot command, and then remount the disk to ensure a consistent and complete snapshot. You may remount and use your disk while the snapshot status is pending.<br>You can also use this operation to create a snapshot of an instance's system volume. You might want to do this, for example, to recover data from the system volume of a botched instance or to create a backup of the system volume like you would for a block storage disk. To create a snapshot of a system volume, just define the `instance name` parameter when issuing the snapshot command, and a snapshot of the defined instance's system volume will be created. After the snapshot is available, you can create a block storage disk from the snapshot and attach it to a running instance to access the data on the disk.<br>The `create disk snapshot` operation supports tag-based access control via request tags. For more information, see the [Amazon Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-controlling-access-using-tags).
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.CreateDiskSnapshot`
- CLI: `aws lightsail create-disk-snapshot`
- boto3: `create_disk_snapshot` (client `lightsail`)
- IAM actions: `lightsail:CreateDiskSnapshot`, `lightsail:TagResource`

Request (`CreateDiskSnapshotRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `diskName` | string | no | pattern `^\w[\w\-]*\w$` | The unique name of the source disk (`Disk-Virginia-1`).<br>Note:<br>This parameter cannot be defined together with the `instance name` parameter. The `disk name` and `instance name` parameters are mutually exclusive. |
| `diskSnapshotName` | string | yes | pattern `^\w[\w\-]*\w$` | The name of the destination disk snapshot (`my-disk-snapshot`) based on the source disk. |
| `instanceName` | string | no | pattern `^\w[\w\-]*\w$` | The unique name of the source instance (`Amazon_Linux-512MB-Virginia-1`). When this is defined, a snapshot of the instance's system volume is created.<br>Note:<br>This parameter cannot be defined together with the `disk name` parameter. The `instance name` and `disk name` parameters are mutually exclusive. |
| `tags` | list<[Tag](shapes-2.md#tag)> | no |  | The tag keys and optional values to add to the resource during create.<br>Use the `TagResource` action to tag a resource after it's created. |

Response (`CreateDiskSnapshotResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `operations` | list<[Operation](shapes-2.md#operation)> |  | An array of objects that describe the result of the action, such as the status of the request, the timestamp of the request, and the resources affected by the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `CreateDistribution`

- Creates an Amazon Lightsail content delivery network (CDN) distribution.<br>A distribution is a globally distributed network of caching servers that improve the performance of your website or web application hosted on a Lightsail instance. For more information, see [Content delivery networks in Amazon Lightsail](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-content-delivery-network-distributions).
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.CreateDistribution`
- CLI: `aws lightsail create-distribution`
- boto3: `create_distribution` (client `lightsail`)
- IAM actions: `lightsail:AttachCertificateToDistribution`, `lightsail:CreateDistribution`, `lightsail:TagResource`

Request (`CreateDistributionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `distributionName` | string | yes | pattern `^\w[\w\-]*\w$` | The name for the distribution. |
| `origin` | [InputOrigin](shapes-2.md#inputorigin) | yes |  | An object that describes the origin resource for the distribution, such as a Lightsail instance, bucket, or load balancer.<br>The distribution pulls, caches, and serves content from the origin. |
| `defaultCacheBehavior` | [CacheBehavior](shapes-1.md#cachebehavior) | yes |  | An object that describes the default cache behavior for the distribution. |
| `cacheBehaviorSettings` | [CacheSettings](shapes-2.md#cachesettings) | no |  | An object that describes the cache behavior settings for the distribution. |
| `cacheBehaviors` | list<[CacheBehaviorPerPath](shapes-1.md#cachebehaviorperpath)> | no |  | An array of objects that describe the per-path cache behavior for the distribution. |
| `bundleId` | string | yes |  | The bundle ID to use for the distribution.<br>A distribution bundle describes the specifications of your distribution, such as the monthly cost and monthly network transfer quota.<br>Use the `GetDistributionBundles` action to get a list of distribution bundle IDs that you can specify. |
| `ipAddressType` | [IpAddressType](shapes-1.md#ipaddresstype) | no |  | The IP address type for the distribution.<br>The possible values are `ipv4` for IPv4 only, and `dualstack` for IPv4 and IPv6.<br>The default value is `dualstack`. |
| `tags` | list<[Tag](shapes-2.md#tag)> | no |  | The tag keys and optional values to add to the distribution during create.<br>Use the `TagResource` action to tag a resource after it's created. |
| `certificateName` | string | no | pattern `^\w[\w\-]*\w$` | The name of the SSL/TLS certificate that you want to attach to the distribution.<br>Use the [GetCertificates](https://docs.aws.amazon.com/lightsail/2016-11-28/api-reference/API_GetCertificates.html) action to get a list of certificate names that you can specify. |
| `viewerMinimumTlsProtocolVersion` | [ViewerMinimumTlsProtocolVersionEnum](shapes-3.md#viewerminimumtlsprotocolversionenum) | no |  | The minimum TLS protocol version for the SSL/TLS certificate. |
| `enablePrivateOriginAccess` | boolean | no |  | Specifies whether to enable private origin access for the distribution. With private origin access, the distribution can serve objects that aren't publicly accessible from a Lightsail bucket.<br>Lightsail grants the distribution permission to read the bucket's objects. Enabling private origin access doesn't change the bucket's access settings, and you can still retrieve publicly accessible objects directly from the bucket's endpoint.<br>Note:<br>You can enable private origin access only when the distribution's origin is a Lightsail bucket. If the origin is another resource type, the request fails. |
| `defaultRootObject` | string | no |  | The object (for example, `index.html`) that the distribution returns when a viewer requests the root URL of the distribution (`/`) instead of a specific object. The object that you specify must be available from the origin. |
| `customErrorResponses` | list<[DistributionCustomErrorResponse](shapes-1.md#distributioncustomerrorresponse)> | no |  | An array of objects that describe the custom error responses for the distribution. With a custom error response, you can specify the page to return when the origin responds with a given HTTP error code. You can also specify the HTTP status code to send to the viewer. |
| `enableWaf` | boolean | no |  | Specifies whether to enable Web Application Firewall (WAF) for the distribution. WAF inspects viewer requests and blocks requests that match the WAF rule groups that you enable.<br>When you enable WAF without specifying the `wafRules` parameter, the distribution has no WAF rule groups enabled and doesn't block any requests.<br>Note:<br>WAF is available only for distributions that use the `medium_1_0` or `large_1_0` bundle. |
| `wafRules` | list<[WafRule](shapes-3.md#wafrule)> | no |  | An array of objects that describe the WAF rule groups to enable for the distribution.<br>The WAF rule groups that you can specify depend on the bundle of the distribution:<br>- `medium_1_0` – Supports the `AWSManagedRulesCommonRuleSet`, `AWSManagedRulesKnownBadInputsRuleSet`, and `AWSManagedRulesAnonymousIpList` rule groups.<br>- `large_1_0` – Supports the rule groups for `medium_1_0`, plus `AWSManagedRulesAdminProtectionRuleSet`, `AWSManagedRulesSQLiRuleSet`, `AWSManagedRulesLinuxRuleSet`, `AWSManagedRulesUnixRuleSet`, `AWSManagedRulesWindowsRuleSet`, `AWSManagedRulesPHPRuleSet`, `AWSManagedRulesWordPressRuleSet`, `AWSManagedRulesAmazonIpReputationList`, `AWSManagedRulesATPRuleSet`, `AWSManagedRulesACFPRuleSet`, and `AWSManagedRulesBotControlRuleSet` rule groups. |
| `subdomainName` | string | no |  | The Lightsail subdomain to create and associate with the distribution (for example, `mysite`, for the web address `mysite.amazonlightsail.com`).<br>After the distribution is deployed, Lightsail creates the subdomain and associates it with the distribution. If Lightsail can't create or associate the subdomain, it still creates the distribution, but the `CreateDistribution` operation fails and the `state` of the distribution's `subdomain` is `Error`. To check the status, use the `subdomain` parameter of the distribution. |

Response (`CreateDistributionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `distribution` | [LightsailDistribution](shapes-3.md#lightsaildistribution) |  | An object that describes the distribution created. |
| `operation` | [Operation](shapes-2.md#operation) |  | An array of objects that describe the result of the action, such as the status of the request, the timestamp of the request, and the resources affected by the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `CreateDomain`

- Creates a domain resource for the specified domain (example.com).<br>The `create domain` operation supports tag-based access control via request tags. For more information, see the [Amazon Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-controlling-access-using-tags).
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.CreateDomain`
- CLI: `aws lightsail create-domain`
- boto3: `create_domain` (client `lightsail`)
- IAM actions: `lightsail:CreateDomain`, `lightsail:TagResource`

Request (`CreateDomainRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainName` | string | yes |  | The domain name to manage (`example.com`). |
| `tags` | list<[Tag](shapes-2.md#tag)> | no |  | The tag keys and optional values to add to the resource during create.<br>Use the `TagResource` action to tag a resource after it's created. |

Response (`CreateDomainResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `operation` | [Operation](shapes-2.md#operation) |  | An array of objects that describe the result of the action, such as the status of the request, the timestamp of the request, and the resources affected by the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `CreateDomainEntry`

- Creates one of the following domain name system (DNS) records in a domain DNS zone: Address (A), canonical name (CNAME), mail exchanger (MX), name server (NS), start of authority (SOA), service locator (SRV), or text (TXT).<br>The `create domain entry` operation supports tag-based access control via resource tags applied to the resource identified by `domain name`. For more information, see the [Amazon Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-controlling-access-using-tags).
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.CreateDomainEntry`
- CLI: `aws lightsail create-domain-entry`
- boto3: `create_domain_entry` (client `lightsail`)
- IAM actions: `lightsail:CreateDomainEntry`

Request (`CreateDomainEntryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainName` | string | yes |  | The domain name (`example.com`) for which you want to create the domain entry. |
| `domainEntry` | [DomainEntry](shapes-1.md#domainentry) | yes |  | An array of key-value pairs containing information about the domain entry request. |

Response (`CreateDomainEntryResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `operation` | [Operation](shapes-2.md#operation) |  | An array of objects that describe the result of the action, such as the status of the request, the timestamp of the request, and the resources affected by the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `CreateGUISessionAccessDetails`

- Creates two URLs that are used to access a virtual computer’s graphical user interface (GUI) session. The primary URL initiates a web-based Amazon DCV session to the virtual computer's application. The secondary URL initiates a web-based Amazon DCV session to the virtual computer's operating session.<br>Use `StartGUISession` to open the session.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.CreateGUISessionAccessDetails`
- CLI: `aws lightsail create-gui-session-access-details`
- boto3: `create_gui_session_access_details` (client `lightsail`)
- IAM actions: `lightsail:CreateGUISessionAccessDetails`

Request (`CreateGUISessionAccessDetailsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceName` | string | yes | pattern `^\w[\w\-]*\w$` | The resource name. |

Response (`CreateGUISessionAccessDetailsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `resourceName` | string | pattern `^\w[\w\-]*\w$` | The resource name. |
| `status` | [Status](shapes-2.md#status) |  | The status of the operation. |
| `percentageComplete` | integer |  | The percentage of completion for the operation. |
| `failureReason` | string |  | The reason the operation failed. |
| `sessions` | list<[Session](shapes-2.md#session)> |  | Returns information about the specified Amazon DCV GUI session. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `CreateInstanceSnapshot`

- Creates a snapshot of a specific virtual private server, or instance. You can use a snapshot to create a new instance that is based on that snapshot.<br>The `create instance snapshot` operation supports tag-based access control via request tags. For more information, see the [Amazon Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-controlling-access-using-tags).
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.CreateInstanceSnapshot`
- CLI: `aws lightsail create-instance-snapshot`
- boto3: `create_instance_snapshot` (client `lightsail`)
- IAM actions: `lightsail:CreateInstanceSnapshot`, `lightsail:TagResource`

Request (`CreateInstanceSnapshotRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `instanceSnapshotName` | string | yes | pattern `^\w[\w\-]*\w$` | The name for your new snapshot. |
| `instanceName` | string | yes | pattern `^\w[\w\-]*\w$` | The Lightsail instance on which to base your snapshot. |
| `tags` | list<[Tag](shapes-2.md#tag)> | no |  | The tag keys and optional values to add to the resource during create.<br>Use the `TagResource` action to tag a resource after it's created. |

Response (`CreateInstanceSnapshotResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `operations` | list<[Operation](shapes-2.md#operation)> |  | An array of objects that describe the result of the action, such as the status of the request, the timestamp of the request, and the resources affected by the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `CreateInstances`

- Creates one or more Amazon Lightsail instances.<br>The `create instances` operation supports tag-based access control via request tags. For more information, see the [Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-controlling-access-using-tags).
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.CreateInstances`
- CLI: `aws lightsail create-instances`
- boto3: `create_instances` (client `lightsail`)
- IAM actions: `lightsail:CreateInstances`, `lightsail:TagResource`

Request (`CreateInstancesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `instanceNames` | list<string> | yes |  | The names to use for your new Lightsail instances. Separate multiple values using quotation marks and commas, for example: `["MyFirstInstance","MySecondInstance"]` |
| `availabilityZone` | string | yes |  | The Availability Zone in which to create your instance. Use the following format: `us-east-2a` (case sensitive). You can get a list of Availability Zones by using the [get regions](http://docs.aws.amazon.com/lightsail/2016-11-28/api-reference/API_GetRegions.html) operation. Be sure to add the `include Availability Zones` parameter to your request. |
| `customImageName` | string | no | pattern `^\w[\w\-]*\w$`; deprecated | (Discontinued) The name for your custom image.<br>Note:<br>In releases prior to June 12, 2017, this parameter was ignored by the API. It is now discontinued. |
| `blueprintId` | string | yes | pattern `\S` | The ID for a virtual private server image (`app_wordpress_x_x` or `app_lamp_x_x`). Use the `get blueprints` operation to return a list of available images (or blueprints).<br>Note:<br>Use active blueprints when creating new instances. Inactive blueprints are listed to support customers with existing instances and are not necessarily available to create new instances. Blueprints are marked inactive when they become outdated due to operating system updates or new application releases. |
| `bundleId` | string | yes | pattern `\S` | The bundle of specification information for your virtual private server (or instance), including the pricing plan (`medium_x_x`). |
| `userData` | string | no |  | A launch script you can create that configures a server with additional user data. For example, you might want to run `apt-get -y update`.<br>Note:<br>Depending on the machine image you choose, the command to get software on your instance varies. Amazon Linux and CentOS use `yum`, Debian and Ubuntu use `apt-get`, and FreeBSD uses `pkg`. For a complete list, see the [Amazon Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/compare-options-choose-lightsail-instance-image). |
| `keyPairName` | string | no | pattern `^\w[\w\-]*\w$` | The name of your key pair. |
| `tags` | list<[Tag](shapes-2.md#tag)> | no |  | The tag keys and optional values to add to the resource during create.<br>Use the `TagResource` action to tag a resource after it's created. |
| `addOns` | list<[AddOnRequest](shapes-2.md#addonrequest)> | no |  | An array of objects representing the add-ons to enable for the new instance. |
| `ipAddressType` | [IpAddressType](shapes-1.md#ipaddresstype) | no |  | The IP address type for the instance.<br>The possible values are `ipv4` for IPv4 only, `ipv6` for IPv6 only, and `dualstack` for IPv4 and IPv6.<br>The default value is `dualstack`. |

Response (`CreateInstancesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `operations` | list<[Operation](shapes-2.md#operation)> |  | An array of objects that describe the result of the action, such as the status of the request, the timestamp of the request, and the resources affected by the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `CreateInstancesFromSnapshot`

- Creates one or more new instances from a manual or automatic snapshot of an instance.<br>The `create instances from snapshot` operation supports tag-based access control via request tags and resource tags applied to the resource identified by `instance snapshot name`. For more information, see the [Amazon Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-controlling-access-using-tags).
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.CreateInstancesFromSnapshot`
- CLI: `aws lightsail create-instances-from-snapshot`
- boto3: `create_instances_from_snapshot` (client `lightsail`)
- IAM actions: `lightsail:CreateInstancesFromSnapshot`, `lightsail:TagResource`

Request (`CreateInstancesFromSnapshotRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `instanceNames` | list<string> | yes |  | The names for your new instances. |
| `attachedDiskMapping` | map<string, list<[DiskMap](shapes-1.md#diskmap)>> | no |  | An object containing information about one or more disk mappings. |
| `availabilityZone` | string | yes |  | The Availability Zone where you want to create your instances. Use the following formatting: `us-east-2a` (case sensitive). You can get a list of Availability Zones by using the [get regions](http://docs.aws.amazon.com/lightsail/2016-11-28/api-reference/API_GetRegions.html) operation. Be sure to add the `include Availability Zones` parameter to your request. |
| `instanceSnapshotName` | string | no | pattern `^\w[\w\-]*\w$` | The name of the instance snapshot on which you are basing your new instances. Use the get instance snapshots operation to return information about your existing snapshots.<br>Constraint:<br>- This parameter cannot be defined together with the `source instance name` parameter. The `instance snapshot name` and `source instance name` parameters are mutually exclusive. |
| `bundleId` | string | yes | pattern `\S` | The bundle of specification information for your virtual private server (or instance), including the pricing plan (`micro_x_x`). |
| `userData` | string | no |  | You can create a launch script that configures a server with additional user data. For example, `apt-get -y update`.<br>Note:<br>Depending on the machine image you choose, the command to get software on your instance varies. Amazon Linux and CentOS use `yum`, Debian and Ubuntu use `apt-get`, and FreeBSD uses `pkg`. For a complete list, see the [Amazon Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/compare-options-choose-lightsail-instance-image). |
| `keyPairName` | string | no | pattern `^\w[\w\-]*\w$` | The name for your key pair. |
| `tags` | list<[Tag](shapes-2.md#tag)> | no |  | The tag keys and optional values to add to the resource during create.<br>Use the `TagResource` action to tag a resource after it's created. |
| `addOns` | list<[AddOnRequest](shapes-2.md#addonrequest)> | no |  | An array of objects representing the add-ons to enable for the new instance. |
| `ipAddressType` | [IpAddressType](shapes-1.md#ipaddresstype) | no |  | The IP address type for the instance.<br>The possible values are `ipv4` for IPv4 only, `ipv6` for IPv6 only, and `dualstack` for IPv4 and IPv6.<br>The default value is `dualstack`. |
| `sourceInstanceName` | string | no |  | The name of the source instance from which the source automatic snapshot was created.<br>Constraints:<br>- This parameter cannot be defined together with the `instance snapshot name` parameter. The `source instance name` and `instance snapshot name` parameters are mutually exclusive.<br>- Define this parameter only when creating a new instance from an automatic snapshot. For more information, see the [Amazon Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-configuring-automatic-snapshots). |
| `restoreDate` | string | no |  | The date of the automatic snapshot to use for the new instance. Use the `get auto snapshots` operation to identify the dates of the available automatic snapshots.<br>Constraints:<br>- Must be specified in `YYYY-MM-DD` format.<br>- This parameter cannot be defined together with the `use latest restorable auto snapshot` parameter. The `restore date` and `use latest restorable auto snapshot` parameters are mutually exclusive.<br>- Define this parameter only when creating a new instance from an automatic snapshot. For more information, see the [Amazon Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-configuring-automatic-snapshots). |
| `useLatestRestorableAutoSnapshot` | boolean | no |  | A Boolean value to indicate whether to use the latest available automatic snapshot.<br>Constraints:<br>- This parameter cannot be defined together with the `restore date` parameter. The `use latest restorable auto snapshot` and `restore date` parameters are mutually exclusive.<br>- Define this parameter only when creating a new instance from an automatic snapshot. For more information, see the [Amazon Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-configuring-automatic-snapshots). |

Response (`CreateInstancesFromSnapshotResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `operations` | list<[Operation](shapes-2.md#operation)> |  | An array of objects that describe the result of the action, such as the status of the request, the timestamp of the request, and the resources affected by the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `CreateKeyPair`

- Creates a custom SSH key pair that you can use with an Amazon Lightsail instance.<br>Note:<br>Use the [DownloadDefaultKeyPair](https://docs.aws.amazon.com/lightsail/2016-11-28/api-reference/API_DownloadDefaultKeyPair.html) action to create a Lightsail default key pair in an Amazon Web Services Region where a default key pair does not currently exist.<br>The `create key pair` operation supports tag-based access control via request tags. For more information, see the [Amazon Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-controlling-access-using-tags).
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.CreateKeyPair`
- CLI: `aws lightsail create-key-pair`
- boto3: `create_key_pair` (client `lightsail`)
- IAM actions: `lightsail:CreateKeyPair`, `lightsail:TagResource`

Request (`CreateKeyPairRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `keyPairName` | string | yes | pattern `^\w[\w\-]*\w$` | The name for your new key pair. |
| `tags` | list<[Tag](shapes-2.md#tag)> | no |  | The tag keys and optional values to add to the resource during create.<br>Use the `TagResource` action to tag a resource after it's created. |

Response (`CreateKeyPairResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `keyPair` | [KeyPair](shapes-2.md#keypair) |  | An array of key-value pairs containing information about the new key pair you just created. |
| `publicKeyBase64` | string |  | A base64-encoded public key of the `ssh-rsa` type. |
| `privateKeyBase64` | string | sensitive | A base64-encoded RSA private key. |
| `operation` | [Operation](shapes-2.md#operation) |  | An array of objects that describe the result of the action, such as the status of the request, the timestamp of the request, and the resources affected by the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `CreateLoadBalancer`

- Creates a Lightsail load balancer. To learn more about deciding whether to load balance your application, see [Configure your Lightsail instances for load balancing](https://docs.aws.amazon.com/lightsail/latest/userguide/configure-lightsail-instances-for-load-balancing). You can create up to 10 load balancers per AWS Region in your account.<br>When you create a load balancer, you can specify a unique name and port settings. To change additional load balancer settings, use the `UpdateLoadBalancerAttribute` operation.<br>The `create load balancer` operation supports tag-based access control via request tags. For more information, see the [Amazon Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-controlling-access-using-tags).
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.CreateLoadBalancer`
- CLI: `aws lightsail create-load-balancer`
- boto3: `create_load_balancer` (client `lightsail`)
- IAM actions: `lightsail:CreateLoadBalancer`, `lightsail:TagResource`

Request (`CreateLoadBalancerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `loadBalancerName` | string | yes | pattern `^\w[\w\-]*\w$` | The name of your load balancer. |
| `instancePort` | integer | yes | range -1..65535; model default `0` | The instance port where you're creating your load balancer. |
| `healthCheckPath` | string | no |  | The path you provided to perform the load balancer health check. If you didn't specify a health check path, Lightsail uses the root path of your website (`"/"`).<br>You may want to specify a custom health check path other than the root of your application if your home page loads slowly or has a lot of media or scripting on it. |
| `certificateName` | string | no | pattern `^\w[\w\-]*\w$` | The name of the SSL/TLS certificate.<br>If you specify `certificateName`, then `certificateDomainName` is required (and vice-versa). |
| `certificateDomainName` | string | no |  | The domain name with which your certificate is associated (`example.com`).<br>If you specify `certificateDomainName`, then `certificateName` is required (and vice-versa). |
| `certificateAlternativeNames` | list<string> | no |  | The optional alternative domains and subdomains to use with your SSL/TLS certificate (`www.example.com`, `example.com`, `m.example.com`, `blog.example.com`). |
| `tags` | list<[Tag](shapes-2.md#tag)> | no |  | The tag keys and optional values to add to the resource during create.<br>Use the `TagResource` action to tag a resource after it's created. |
| `ipAddressType` | [IpAddressType](shapes-1.md#ipaddresstype) | no |  | The IP address type for the load balancer.<br>The possible values are `ipv4` for IPv4 only, `ipv6` for IPv6 only, and `dualstack` for IPv4 and IPv6.<br>The default value is `dualstack`. |
| `tlsPolicyName` | string | no |  | The name of the TLS policy to apply to the load balancer.<br>Use the [GetLoadBalancerTlsPolicies](https://docs.aws.amazon.com/lightsail/2016-11-28/api-reference/API_GetLoadBalancerTlsPolicies.html) action to get a list of TLS policy names that you can specify.<br>For more information about load balancer TLS policies, see [Configuring TLS security policies on your Amazon Lightsail load balancers](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-configure-load-balancer-tls-security-policy) in the Amazon Lightsail Developer Guide. |

Response (`CreateLoadBalancerResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `operations` | list<[Operation](shapes-2.md#operation)> |  | An array of objects that describe the result of the action, such as the status of the request, the timestamp of the request, and the resources affected by the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `CreateLoadBalancerTlsCertificate`

- Creates an SSL/TLS certificate for an Amazon Lightsail load balancer.<br>TLS is just an updated, more secure version of Secure Socket Layer (SSL).<br>The `CreateLoadBalancerTlsCertificate` operation supports tag-based access control via resource tags applied to the resource identified by `load balancer name`. For more information, see the [Amazon Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-controlling-access-using-tags).
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.CreateLoadBalancerTlsCertificate`
- CLI: `aws lightsail create-load-balancer-tls-certificate`
- boto3: `create_load_balancer_tls_certificate` (client `lightsail`)
- IAM actions: `lightsail:CreateLoadBalancerTlsCertificate`

Request (`CreateLoadBalancerTlsCertificateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `loadBalancerName` | string | yes | pattern `^\w[\w\-]*\w$` | The load balancer name where you want to create the SSL/TLS certificate. |
| `certificateName` | string | yes | pattern `^\w[\w\-]*\w$` | The SSL/TLS certificate name.<br>You can have up to 10 certificates in your account at one time. Each Lightsail load balancer can have up to 2 certificates associated with it at one time. There is also an overall limit to the number of certificates that can be issue in a 365-day period. For more information, see [Limits](http://docs.aws.amazon.com/acm/latest/userguide/acm-limits.html). |
| `certificateDomainName` | string | yes |  | The domain name (`example.com`) for your SSL/TLS certificate. |
| `certificateAlternativeNames` | list<string> | no |  | An array of strings listing alternative domains and subdomains for your SSL/TLS certificate. Lightsail will de-dupe the names for you. You can have a maximum of 9 alternative names (in addition to the 1 primary domain). We do not support wildcards (`*.example.com`). |
| `tags` | list<[Tag](shapes-2.md#tag)> | no |  | The tag keys and optional values to add to the resource during create.<br>Use the `TagResource` action to tag a resource after it's created. |

Response (`CreateLoadBalancerTlsCertificateResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `operations` | list<[Operation](shapes-2.md#operation)> |  | An array of objects that describe the result of the action, such as the status of the request, the timestamp of the request, and the resources affected by the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `CreateRelationalDatabase`

- Creates a new database in Amazon Lightsail.<br>The `create relational database` operation supports tag-based access control via request tags. For more information, see the [Amazon Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-controlling-access-using-tags).
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.CreateRelationalDatabase`
- CLI: `aws lightsail create-relational-database`
- boto3: `create_relational_database` (client `lightsail`)
- IAM actions: `lightsail:CreateRelationalDatabase`, `lightsail:TagResource`

Request (`CreateRelationalDatabaseRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `relationalDatabaseName` | string | yes | pattern `^\w[\w\-]*\w$` | The name to use for your new Lightsail database resource.<br>Constraints:<br>- Must contain from 2 to 255 alphanumeric characters, or hyphens.<br>- The first and last character must be a letter or number. |
| `availabilityZone` | string | no |  | The Availability Zone in which to create your new database. Use the `us-east-2a` case-sensitive format.<br>You can get a list of Availability Zones by using the `get regions` operation. Be sure to add the `include relational database Availability Zones` parameter to your request. |
| `relationalDatabaseBlueprintId` | string | yes |  | The blueprint ID for your new database. A blueprint describes the major engine version of a database.<br>You can get a list of database blueprints IDs by using the `get relational database blueprints` operation. |
| `relationalDatabaseBundleId` | string | yes |  | The bundle ID for your new database. A bundle describes the performance specifications for your database.<br>You can get a list of database bundle IDs by using the `get relational database bundles` operation. |
| `masterDatabaseName` | string | yes |  | The meaning of this parameter differs according to the database engine you use.<br>MySQL<br>The name of the database to create when the Lightsail database resource is created. If this parameter isn't specified, no database is created in the database resource.<br>Constraints:<br>- Must contain 1 to 64 letters or numbers.<br>- Must begin with a letter. Subsequent characters can be letters, underscores, or digits (0- 9).<br>- Can't be a word reserved by the specified database engine.<br>For more information about reserved words in MySQL, see the Keywords and Reserved Words articles for [MySQL 5.6](https://dev.mysql.com/doc/refman/5.6/en/keywords.html), [MySQL 5.7](https://dev.mysql.com/doc/refman/5.7/en/keywords.html), and [MySQL 8.0](https://dev.mysql.com/doc/refman/8.0/en/keywords.html).<br>PostgreSQL<br>The name of the database to create when the Lightsail database resource is created. If this parameter isn't specified, a database named `postgres` is created in the database resource.<br>Constraints:<br>- Must contain 1 to 63 letters or numbers.<br>- Must begin with a letter. Subsequent characters can be letters, underscores, or digits (0- 9).<br>- Can't be a word reserved by the specified database engine.<br>For more information about reserved words in PostgreSQL, see the SQL Key Words articles for [PostgreSQL 9.6](https://www.postgresql.org/docs/9.6/sql-keywords-appendix.html), [PostgreSQL 10](https://www.postgresql.org/docs/10/sql-keywords-appendix.html), [PostgreSQL 11](https://www.postgresql.org/docs/11/sql-keywords-appendix.html), and [PostgreSQL 12](https://www.postgresql.org/docs/12/sql-keywords-appendix.html). |
| `masterUsername` | string | yes |  | The name for the master user.<br>MySQL<br>Constraints:<br>- Required for MySQL.<br>- Must be 1 to 16 letters or numbers. Can contain underscores.<br>- First character must be a letter.<br>- Can't be a reserved word for the chosen database engine.<br>For more information about reserved words in MySQL 5.6 or 5.7, see the Keywords and Reserved Words articles for [MySQL 5.6](https://dev.mysql.com/doc/refman/5.6/en/keywords.html), [MySQL 5.7](https://dev.mysql.com/doc/refman/5.7/en/keywords.html), or [MySQL 8.0](https://dev.mysql.com/doc/refman/8.0/en/keywords.html).<br>PostgreSQL<br>Constraints:<br>- Required for PostgreSQL.<br>- Must be 1 to 63 letters or numbers. Can contain underscores.<br>- First character must be a letter.<br>- Can't be a reserved word for the chosen database engine.<br>For more information about reserved words in MySQL 5.6 or 5.7, see the Keywords and Reserved Words articles for [PostgreSQL 9.6](https://www.postgresql.org/docs/9.6/sql-keywords-appendix.html), [PostgreSQL 10](https://www.postgresql.org/docs/10/sql-keywords-appendix.html), [PostgreSQL 11](https://www.postgresql.org/docs/11/sql-keywords-appendix.html), and [PostgreSQL 12](https://www.postgresql.org/docs/12/sql-keywords-appendix.html). |
| `masterUserPassword` | string | no | sensitive | The password for the master user. The password can include any printable ASCII character except "/", """, or "@". It cannot contain spaces.<br>MySQL<br>Constraints: Must contain from 8 to 41 characters.<br>PostgreSQL<br>Constraints: Must contain from 8 to 128 characters. |
| `preferredBackupWindow` | string | no |  | The daily time range during which automated backups are created for your new database if automated backups are enabled.<br>The default is a 30-minute window selected at random from an 8-hour block of time for each AWS Region. For more information about the preferred backup window time blocks for each region, see the [Working With Backups](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_WorkingWithAutomatedBackups.html#USER_WorkingWithAutomatedBackups.BackupWindow) guide in the Amazon Relational Database Service documentation.<br>Constraints:<br>- Must be in the `hh24:mi-hh24:mi` format.<br>Example: `16:00-16:30`<br>- Specified in Coordinated Universal Time (UTC).<br>- Must not conflict with the preferred maintenance window.<br>- Must be at least 30 minutes. |
| `preferredMaintenanceWindow` | string | no |  | The weekly time range during which system maintenance can occur on your new database.<br>The default is a 30-minute window selected at random from an 8-hour block of time for each AWS Region, occurring on a random day of the week.<br>Constraints:<br>- Must be in the `ddd:hh24:mi-ddd:hh24:mi` format.<br>- Valid days: Mon, Tue, Wed, Thu, Fri, Sat, Sun.<br>- Must be at least 30 minutes.<br>- Specified in Coordinated Universal Time (UTC).<br>- Example: `Tue:17:00-Tue:17:30` |
| `publiclyAccessible` | boolean | no |  | Specifies the accessibility options for your new database. A value of `true` specifies a database that is available to resources outside of your Lightsail account. A value of `false` specifies a database that is available only to your Lightsail resources in the same region as your database. |
| `tags` | list<[Tag](shapes-2.md#tag)> | no |  | The tag keys and optional values to add to the resource during create.<br>Use the `TagResource` action to tag a resource after it's created. |

Response (`CreateRelationalDatabaseResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `operations` | list<[Operation](shapes-2.md#operation)> |  | An array of objects that describe the result of the action, such as the status of the request, the timestamp of the request, and the resources affected by the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `CreateRelationalDatabaseFromSnapshot`

- Creates a new database from an existing database snapshot in Amazon Lightsail.<br>You can create a new database from a snapshot in if something goes wrong with your original database, or to change it to a different plan, such as a high availability or standard plan.<br>The `create relational database from snapshot` operation supports tag-based access control via request tags and resource tags applied to the resource identified by relationalDatabaseSnapshotName. For more information, see the [Amazon Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-controlling-access-using-tags).
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.CreateRelationalDatabaseFromSnapshot`
- CLI: `aws lightsail create-relational-database-from-snapshot`
- boto3: `create_relational_database_from_snapshot` (client `lightsail`)
- IAM actions: `lightsail:CreateRelationalDatabaseFromSnapshot`, `lightsail:TagResource`

Request (`CreateRelationalDatabaseFromSnapshotRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `relationalDatabaseName` | string | yes | pattern `^\w[\w\-]*\w$` | The name to use for your new Lightsail database resource.<br>Constraints:<br>- Must contain from 2 to 255 alphanumeric characters, or hyphens.<br>- The first and last character must be a letter or number. |
| `availabilityZone` | string | no |  | The Availability Zone in which to create your new database. Use the `us-east-2a` case-sensitive format.<br>You can get a list of Availability Zones by using the `get regions` operation. Be sure to add the `include relational database Availability Zones` parameter to your request. |
| `publiclyAccessible` | boolean | no |  | Specifies the accessibility options for your new database. A value of `true` specifies a database that is available to resources outside of your Lightsail account. A value of `false` specifies a database that is available only to your Lightsail resources in the same region as your database. |
| `relationalDatabaseSnapshotName` | string | no | pattern `^\w[\w\-]*\w$` | The name of the database snapshot from which to create your new database. |
| `relationalDatabaseBundleId` | string | no |  | The bundle ID for your new database. A bundle describes the performance specifications for your database.<br>You can get a list of database bundle IDs by using the `get relational database bundles` operation.<br>When creating a new database from a snapshot, you cannot choose a bundle that is smaller than the bundle of the source database. |
| `sourceRelationalDatabaseName` | string | no | pattern `^\w[\w\-]*\w$` | The name of the source database. |
| `restoreTime` | timestamp | no |  | The date and time to restore your database from.<br>Constraints:<br>- Must be before the latest restorable time for the database.<br>- Cannot be specified if the `use latest restorable time` parameter is `true`.<br>- Specified in Coordinated Universal Time (UTC).<br>- Specified in the Unix time format.<br>For example, if you wish to use a restore time of October 1, 2018, at 8 PM UTC, then you input `1538424000` as the restore time. |
| `useLatestRestorableTime` | boolean | no |  | Specifies whether your database is restored from the latest backup time. A value of `true` restores from the latest backup time.<br>Default: `false`<br>Constraints: Cannot be specified if the `restore time` parameter is provided. |
| `tags` | list<[Tag](shapes-2.md#tag)> | no |  | The tag keys and optional values to add to the resource during create.<br>Use the `TagResource` action to tag a resource after it's created. |

Response (`CreateRelationalDatabaseFromSnapshotResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `operations` | list<[Operation](shapes-2.md#operation)> |  | An array of objects that describe the result of the action, such as the status of the request, the timestamp of the request, and the resources affected by the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `CreateRelationalDatabaseSnapshot`

- Creates a snapshot of your database in Amazon Lightsail. You can use snapshots for backups, to make copies of a database, and to save data before deleting a database.<br>The `create relational database snapshot` operation supports tag-based access control via request tags. For more information, see the [Amazon Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-controlling-access-using-tags).
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.CreateRelationalDatabaseSnapshot`
- CLI: `aws lightsail create-relational-database-snapshot`
- boto3: `create_relational_database_snapshot` (client `lightsail`)
- IAM actions: `lightsail:CreateRelationalDatabaseSnapshot`, `lightsail:TagResource`

Request (`CreateRelationalDatabaseSnapshotRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `relationalDatabaseName` | string | yes | pattern `^\w[\w\-]*\w$` | The name of the database on which to base your new snapshot. |
| `relationalDatabaseSnapshotName` | string | yes | pattern `^\w[\w\-]*\w$` | The name for your new database snapshot.<br>Constraints:<br>- Must contain from 2 to 255 alphanumeric characters, or hyphens.<br>- The first and last character must be a letter or number. |
| `tags` | list<[Tag](shapes-2.md#tag)> | no |  | The tag keys and optional values to add to the resource during create.<br>Use the `TagResource` action to tag a resource after it's created. |

Response (`CreateRelationalDatabaseSnapshotResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `operations` | list<[Operation](shapes-2.md#operation)> |  | An array of objects that describe the result of the action, such as the status of the request, the timestamp of the request, and the resources affected by the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `CreateSubdomain`

- Creates a Lightsail subdomain, such as `mysite`, with the web address `mysite.amazonlightsail.com`. After the subdomain is created, use the `UpdateSubdomainAssociation` action to associate it with a Lightsail resource.<br>When you create a nested subdomain, such as `blog.mysite`, and you don't already have the top-level subdomain (`mysite`), Lightsail adds the top-level subdomain to your account in the `IMPLICIT` state.<br>You can have up to 30 subdomains in your account. Nested subdomains, subdomains in the `CREATE_FAILED` state, and deleted subdomains that other accounts can't create yet count toward this quota. Subdomains in the `IMPLICIT` state don't count toward this quota.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.CreateSubdomain`
- CLI: `aws lightsail create-subdomain`
- boto3: `create_subdomain` (client `lightsail`)
- IAM actions: `lightsail:TagResource`

Request (`CreateSubdomainRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `subdomainName` | string | yes |  | The subdomain to create (for example, `mysite` or `blog.mysite`).<br>A subdomain can contain one or two labels separated by a period (`.`). Each label must start and end with a lowercase letter or a number, and can contain only lowercase letters, numbers, and hyphens (`-`). The name can be up to 39 characters long, including periods. Labels that start with `xn--` aren't supported, and some names are reserved.<br>Specify only the subdomain. A web address, such as `mysite.amazonlightsail.com`, isn't accepted.<br>To create a nested subdomain, you must own the top-level subdomain or be able to create it. |
| `tags` | list<[Tag](shapes-2.md#tag)> | no |  | The tag keys and optional values to add to the subdomain during create.<br>Use the `TagResource` action to tag a resource after it's created. |

Response (`CreateSubdomainResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `subdomain` | [Subdomain](shapes-3.md#subdomain) |  | An object that describes the subdomain that was created. |
| `operation` | [Operation](shapes-2.md#operation) |  | An object that describes the result of the action, such as the status of the request, the timestamp of the request, and the resources affected by the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `DeleteAlarm`

- Deletes an alarm.<br>An alarm is used to monitor a single metric for one of your resources. When a metric condition is met, the alarm can notify you by email, SMS text message, and a banner displayed on the Amazon Lightsail console. For more information, see [Alarms in Amazon Lightsail](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-alarms).
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.DeleteAlarm`
- CLI: `aws lightsail delete-alarm`
- boto3: `delete_alarm` (client `lightsail`)
- IAM actions: `lightsail:DeleteAlarm`

Request (`DeleteAlarmRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `alarmName` | string | yes | pattern `^\w[\w\-]*\w$` | The name of the alarm to delete. |

Response (`DeleteAlarmResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `operations` | list<[Operation](shapes-2.md#operation)> |  | An array of objects that describe the result of the action, such as the status of the request, the timestamp of the request, and the resources affected by the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `DeleteAutoSnapshot`

- Deletes an automatic snapshot of an instance or disk. For more information, see the [Amazon Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-configuring-automatic-snapshots).
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.DeleteAutoSnapshot`
- CLI: `aws lightsail delete-auto-snapshot`
- boto3: `delete_auto_snapshot` (client `lightsail`)
- IAM actions: `lightsail:DeleteAutoSnapshot`

Request (`DeleteAutoSnapshotRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceName` | string | yes | pattern `^\w[\w\-]*\w$` | The name of the source instance or disk from which to delete the automatic snapshot. |
| `date` | string | yes | pattern `^[0-9]{4}-[0-9]{2}-[0-9]{2}$` | The date of the automatic snapshot to delete in `YYYY-MM-DD` format. Use the `get auto snapshots` operation to get the available automatic snapshots for a resource. |

Response (`DeleteAutoSnapshotResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `operations` | list<[Operation](shapes-2.md#operation)> |  | An array of objects that describe the result of the action, such as the status of the request, the timestamp of the request, and the resources affected by the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `DeleteBucket`

- Deletes a Amazon Lightsail bucket.<br>Note:<br>When you delete your bucket, the bucket name is released and can be reused for a new bucket in your account or another Amazon Web Services account.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.DeleteBucket`
- CLI: `aws lightsail delete-bucket`
- boto3: `delete_bucket` (client `lightsail`)
- IAM actions: `lightsail:DeleteBucket`

Request (`DeleteBucketRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucketName` | string | yes | length 3..54; pattern `^[a-z0-9][a-z0-9-]{1,52}[a-z0-9]$` | The name of the bucket to delete.<br>Use the [GetBuckets](https://docs.aws.amazon.com/lightsail/2016-11-28/api-reference/API_GetBuckets.html) action to get a list of bucket names that you can specify. |
| `forceDelete` | boolean | no |  | A Boolean value that indicates whether to force delete the bucket.<br>You must force delete the bucket if it has one of the following conditions:<br>- The bucket is the origin of a distribution.<br>- The bucket has instances that were granted access to it using the [SetResourceAccessForBucket](https://docs.aws.amazon.com/lightsail/2016-11-28/api-reference/API_SetResourceAccessForBucket.html) action.<br>- The bucket has objects.<br>- The bucket has access keys.<br>Important:<br>Force deleting a bucket might impact other resources that rely on the bucket, such as instances, distributions, or software that use the issued access keys. |

Response (`DeleteBucketResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `operations` | list<[Operation](shapes-2.md#operation)> |  | An array of objects that describe the result of the action, such as the status of the request, the timestamp of the request, and the resources affected by the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `DeleteBucketAccessKey`

- Deletes an access key for the specified Amazon Lightsail bucket.<br>We recommend that you delete an access key if the secret access key is compromised.<br>For more information about access keys, see [Creating access keys for a bucket in Amazon Lightsail](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-creating-bucket-access-keys) in the Amazon Lightsail Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.DeleteBucketAccessKey`
- CLI: `aws lightsail delete-bucket-access-key`
- boto3: `delete_bucket_access_key` (client `lightsail`)
- IAM actions: `lightsail:DeleteBucketAccessKey`

Request (`DeleteBucketAccessKeyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucketName` | string | yes | length 3..54; pattern `^[a-z0-9][a-z0-9-]{1,52}[a-z0-9]$` | The name of the bucket that the access key belongs to. |
| `accessKeyId` | string | yes | pattern `\S` | The ID of the access key to delete.<br>Use the [GetBucketAccessKeys](https://docs.aws.amazon.com/lightsail/2016-11-28/api-reference/API_GetBucketAccessKeys.html) action to get a list of access key IDs that you can specify. |

Response (`DeleteBucketAccessKeyResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `operations` | list<[Operation](shapes-2.md#operation)> |  | An array of objects that describe the result of the action, such as the status of the request, the timestamp of the request, and the resources affected by the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `DeleteCertificate`

- Deletes an SSL/TLS certificate for your Amazon Lightsail content delivery network (CDN) distribution.<br>Certificates that are currently attached to a distribution cannot be deleted. Use the `DetachCertificateFromDistribution` action to detach a certificate from a distribution.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.DeleteCertificate`
- CLI: `aws lightsail delete-certificate`
- boto3: `delete_certificate` (client `lightsail`)
- IAM actions: `lightsail:DeleteCertificate`

Request (`DeleteCertificateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `certificateName` | string | yes |  | The name of the certificate to delete.<br>Use the `GetCertificates` action to get a list of certificate names that you can specify. |

Response (`DeleteCertificateResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `operations` | list<[Operation](shapes-2.md#operation)> |  | An array of objects that describe the result of the action, such as the status of the request, the timestamp of the request, and the resources affected by the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `DeleteContactMethod`

- Deletes a contact method.<br>A contact method is used to send you notifications about your Amazon Lightsail resources. You can add one email address and one mobile phone number contact method in each Amazon Web Services Region. However, SMS text messaging is not supported in some Amazon Web Services Regions, and SMS text messages cannot be sent to some countries/regions. For more information, see [Notifications in Amazon Lightsail](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-notifications).
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.DeleteContactMethod`
- CLI: `aws lightsail delete-contact-method`
- boto3: `delete_contact_method` (client `lightsail`)
- IAM actions: `lightsail:DeleteContactMethod`

Request (`DeleteContactMethodRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `protocol` | [ContactProtocol](shapes-1.md#contactprotocol) | yes |  | The protocol that will be deleted, such as `Email` or `SMS` (text messaging).<br>Note:<br>To delete an `Email` and an `SMS` contact method if you added both, you must run separate `DeleteContactMethod` actions to delete each protocol. |

Response (`DeleteContactMethodResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `operations` | list<[Operation](shapes-2.md#operation)> |  | An array of objects that describe the result of the action, such as the status of the request, the timestamp of the request, and the resources affected by the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `DeleteContainerImage`

- Deletes a container image that is registered to your Amazon Lightsail container service.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.DeleteContainerImage`
- CLI: `aws lightsail delete-container-image`
- boto3: `delete_container_image` (client `lightsail`)
- IAM actions: `lightsail:DeleteContainerImage`

Request (`DeleteContainerImageRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceName` | string | yes | length 1..63; pattern `^[a-z0-9]{1,2}\|[a-z0-9][a-z0-9-]+[a-z0-9]$` | The name of the container service for which to delete a registered container image. |
| `image` | string | yes |  | The name of the container image to delete from the container service.<br>Use the `GetContainerImages` action to get the name of the container images that are registered to a container service.<br>Note:<br>Container images sourced from your Lightsail container service, that are registered and stored on your service, start with a colon (`:`). For example, `:container-service-1.mystaticwebsite.1`. Container images sourced from a public registry like Docker Hub don't start with a colon. For example, `nginx:latest` or `nginx`. |

Response (`DeleteContainerImageResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `DeleteContainerService`

- Deletes your Amazon Lightsail container service.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.DeleteContainerService`
- CLI: `aws lightsail delete-container-service`
- boto3: `delete_container_service` (client `lightsail`)
- IAM actions: `lightsail:DeleteContainerService`

Request (`DeleteContainerServiceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceName` | string | yes | length 1..63; pattern `^[a-z0-9]{1,2}\|[a-z0-9][a-z0-9-]+[a-z0-9]$` | The name of the container service to delete. |

Response (`DeleteContainerServiceResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `DeleteDisk`

- Deletes the specified block storage disk. The disk must be in the `available` state (not attached to a Lightsail instance).<br>Note:<br>The disk may remain in the `deleting` state for several minutes.<br>The `delete disk` operation supports tag-based access control via resource tags applied to the resource identified by `disk name`. For more information, see the [Amazon Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-controlling-access-using-tags).
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.DeleteDisk`
- CLI: `aws lightsail delete-disk`
- boto3: `delete_disk` (client `lightsail`)
- IAM actions: `lightsail:DeleteDisk`

Request (`DeleteDiskRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `diskName` | string | yes | pattern `^\w[\w\-]*\w$` | The unique name of the disk you want to delete (`my-disk`). |
| `forceDeleteAddOns` | boolean | no |  | A Boolean value to indicate whether to delete all add-ons for the disk. |

Response (`DeleteDiskResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `operations` | list<[Operation](shapes-2.md#operation)> |  | An array of objects that describe the result of the action, such as the status of the request, the timestamp of the request, and the resources affected by the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `DeleteDiskSnapshot`

- Deletes the specified disk snapshot.<br>When you make periodic snapshots of a disk, the snapshots are incremental, and only the blocks on the device that have changed since your last snapshot are saved in the new snapshot. When you delete a snapshot, only the data not needed for any other snapshot is removed. So regardless of which prior snapshots have been deleted, all active snapshots will have access to all the information needed to restore the disk.<br>The `delete disk snapshot` operation supports tag-based access control via resource tags applied to the resource identified by `disk snapshot name`. For more information, see the [Amazon Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-controlling-access-using-tags).
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.DeleteDiskSnapshot`
- CLI: `aws lightsail delete-disk-snapshot`
- boto3: `delete_disk_snapshot` (client `lightsail`)
- IAM actions: `lightsail:DeleteDiskSnapshot`

Request (`DeleteDiskSnapshotRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `diskSnapshotName` | string | yes | pattern `^\w[\w\-]*\w$` | The name of the disk snapshot you want to delete (`my-disk-snapshot`). |

Response (`DeleteDiskSnapshotResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `operations` | list<[Operation](shapes-2.md#operation)> |  | An array of objects that describe the result of the action, such as the status of the request, the timestamp of the request, and the resources affected by the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `DeleteDistribution`

- Deletes your Amazon Lightsail content delivery network (CDN) distribution.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.DeleteDistribution`
- CLI: `aws lightsail delete-distribution`
- boto3: `delete_distribution` (client `lightsail`)
- IAM actions: `lightsail:DeleteDistribution`

Request (`DeleteDistributionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `distributionName` | string | no | pattern `^\w[\w\-]*\w$` | The name of the distribution to delete.<br>Use the `GetDistributions` action to get a list of distribution names that you can specify. |

Response (`DeleteDistributionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `operation` | [Operation](shapes-2.md#operation) |  | An object that describes the result of the action, such as the status of the request, the timestamp of the request, and the resources affected by the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `DeleteDomain`

- Deletes the specified domain recordset and all of its domain records.<br>The `delete domain` operation supports tag-based access control via resource tags applied to the resource identified by `domain name`. For more information, see the [Amazon Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-controlling-access-using-tags).
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.DeleteDomain`
- CLI: `aws lightsail delete-domain`
- boto3: `delete_domain` (client `lightsail`)
- IAM actions: `lightsail:DeleteDomain`

Request (`DeleteDomainRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainName` | string | yes |  | The specific domain name to delete. |

Response (`DeleteDomainResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `operation` | [Operation](shapes-2.md#operation) |  | An array of objects that describe the result of the action, such as the status of the request, the timestamp of the request, and the resources affected by the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `DeleteDomainEntry`

- Deletes a specific domain entry.<br>The `delete domain entry` operation supports tag-based access control via resource tags applied to the resource identified by `domain name`. For more information, see the [Amazon Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-controlling-access-using-tags).
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.DeleteDomainEntry`
- CLI: `aws lightsail delete-domain-entry`
- boto3: `delete_domain_entry` (client `lightsail`)
- IAM actions: `lightsail:DeleteDomainEntry`

Request (`DeleteDomainEntryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainName` | string | yes |  | The name of the domain entry to delete. |
| `domainEntry` | [DomainEntry](shapes-1.md#domainentry) | yes |  | An array of key-value pairs containing information about your domain entries. |

Response (`DeleteDomainEntryResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `operation` | [Operation](shapes-2.md#operation) |  | An array of objects that describe the result of the action, such as the status of the request, the timestamp of the request, and the resources affected by the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `DeleteInstance`

- Deletes an Amazon Lightsail instance.<br>The `delete instance` operation supports tag-based access control via resource tags applied to the resource identified by `instance name`. For more information, see the [Amazon Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-controlling-access-using-tags).
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.DeleteInstance`
- CLI: `aws lightsail delete-instance`
- boto3: `delete_instance` (client `lightsail`)
- IAM actions: `lightsail:DeleteInstance`

Request (`DeleteInstanceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `instanceName` | string | yes | pattern `^\w[\w\-]*\w$` | The name of the instance to delete. |
| `forceDeleteAddOns` | boolean | no |  | A Boolean value to indicate whether to delete all add-ons for the instance. |

Response (`DeleteInstanceResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `operations` | list<[Operation](shapes-2.md#operation)> |  | An array of objects that describe the result of the action, such as the status of the request, the timestamp of the request, and the resources affected by the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `DeleteInstanceSnapshot`

- Deletes a specific snapshot of a virtual private server (or instance).<br>The `delete instance snapshot` operation supports tag-based access control via resource tags applied to the resource identified by `instance snapshot name`. For more information, see the [Amazon Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-controlling-access-using-tags).
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.DeleteInstanceSnapshot`
- CLI: `aws lightsail delete-instance-snapshot`
- boto3: `delete_instance_snapshot` (client `lightsail`)
- IAM actions: `lightsail:DeleteInstanceSnapshot`

Request (`DeleteInstanceSnapshotRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `instanceSnapshotName` | string | yes | pattern `^\w[\w\-]*\w$` | The name of the snapshot to delete. |

Response (`DeleteInstanceSnapshotResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `operations` | list<[Operation](shapes-2.md#operation)> |  | An array of objects that describe the result of the action, such as the status of the request, the timestamp of the request, and the resources affected by the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `DeleteKeyPair`

- Deletes the specified key pair by removing the public key from Amazon Lightsail.<br>You can delete key pairs that were created using the [ImportKeyPair](https://docs.aws.amazon.com/lightsail/2016-11-28/api-reference/API_ImportKeyPair.html) and [CreateKeyPair](https://docs.aws.amazon.com/lightsail/2016-11-28/api-reference/API_CreateKeyPair.html) actions, as well as the Lightsail default key pair. A new default key pair will not be created unless you launch an instance without specifying a custom key pair, or you call the [DownloadDefaultKeyPair](https://docs.aws.amazon.com/lightsail/2016-11-28/api-reference/API_DownloadDefaultKeyPair.html) API.<br>The `delete key pair` operation supports tag-based access control via resource tags applied to the resource identified by `key pair name`. For more information, see the [Amazon Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-controlling-access-using-tags).
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.DeleteKeyPair`
- CLI: `aws lightsail delete-key-pair`
- boto3: `delete_key_pair` (client `lightsail`)
- IAM actions: `lightsail:DeleteKeyPair`

Request (`DeleteKeyPairRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `keyPairName` | string | yes | pattern `^\w[\w\-]*\w$` | The name of the key pair to delete. |
| `expectedFingerprint` | string | no |  | The RSA fingerprint of the Lightsail default key pair to delete.<br>Note:<br>The `expectedFingerprint` parameter is required only when specifying to delete a Lightsail default key pair. |

Response (`DeleteKeyPairResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `operation` | [Operation](shapes-2.md#operation) |  | An array of objects that describe the result of the action, such as the status of the request, the timestamp of the request, and the resources affected by the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `DeleteKnownHostKeys`

- Deletes the known host key or certificate used by the Amazon Lightsail browser-based SSH or RDP clients to authenticate an instance. This operation enables the Lightsail browser-based SSH or RDP clients to connect to the instance after a host key mismatch.<br>Important:<br>Perform this operation only if you were expecting the host key or certificate mismatch or if you are familiar with the new host key or certificate on the instance. For more information, see [Troubleshooting connection issues when using the Amazon Lightsail browser-based SSH or RDP client](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-troubleshooting-browser-based-ssh-rdp-client-connection).
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.DeleteKnownHostKeys`
- CLI: `aws lightsail delete-known-host-keys`
- boto3: `delete_known_host_keys` (client `lightsail`)
- IAM actions: `lightsail:DeleteKnownHostKeys`

Request (`DeleteKnownHostKeysRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `instanceName` | string | yes | pattern `^\w[\w\-]*\w$` | The name of the instance for which you want to reset the host key or certificate. |

Response (`DeleteKnownHostKeysResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `operations` | list<[Operation](shapes-2.md#operation)> |  | An array of objects that describe the result of the action, such as the status of the request, the timestamp of the request, and the resources affected by the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `DeleteLoadBalancer`

- Deletes a Lightsail load balancer and all its associated SSL/TLS certificates. Once the load balancer is deleted, you will need to create a new load balancer, create a new certificate, and verify domain ownership again.<br>The `delete load balancer` operation supports tag-based access control via resource tags applied to the resource identified by `load balancer name`. For more information, see the [Amazon Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-controlling-access-using-tags).
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.DeleteLoadBalancer`
- CLI: `aws lightsail delete-load-balancer`
- boto3: `delete_load_balancer` (client `lightsail`)
- IAM actions: `lightsail:DeleteLoadBalancer`

Request (`DeleteLoadBalancerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `loadBalancerName` | string | yes | pattern `^\w[\w\-]*\w$` | The name of the load balancer you want to delete. |

Response (`DeleteLoadBalancerResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `operations` | list<[Operation](shapes-2.md#operation)> |  | An array of objects that describe the result of the action, such as the status of the request, the timestamp of the request, and the resources affected by the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `DeleteLoadBalancerTlsCertificate`

- Deletes an SSL/TLS certificate associated with a Lightsail load balancer.<br>The `DeleteLoadBalancerTlsCertificate` operation supports tag-based access control via resource tags applied to the resource identified by `load balancer name`. For more information, see the [Amazon Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-controlling-access-using-tags).
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.DeleteLoadBalancerTlsCertificate`
- CLI: `aws lightsail delete-load-balancer-tls-certificate`
- boto3: `delete_load_balancer_tls_certificate` (client `lightsail`)
- IAM actions: `lightsail:DeleteLoadBalancerTlsCertificate`

Request (`DeleteLoadBalancerTlsCertificateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `loadBalancerName` | string | yes | pattern `^\w[\w\-]*\w$` | The load balancer name. |
| `certificateName` | string | yes | pattern `^\w[\w\-]*\w$` | The SSL/TLS certificate name. |
| `force` | boolean | no |  | When `true`, forces the deletion of an SSL/TLS certificate.<br>There can be two certificates associated with a Lightsail load balancer: the primary and the backup. The `force` parameter is required when the primary SSL/TLS certificate is in use by an instance attached to the load balancer. |

Response (`DeleteLoadBalancerTlsCertificateResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `operations` | list<[Operation](shapes-2.md#operation)> |  | An array of objects that describe the result of the action, such as the status of the request, the timestamp of the request, and the resources affected by the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `DeleteRelationalDatabase`

- Deletes a database in Amazon Lightsail.<br>The `delete relational database` operation supports tag-based access control via resource tags applied to the resource identified by relationalDatabaseName. For more information, see the [Amazon Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-controlling-access-using-tags).
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.DeleteRelationalDatabase`
- CLI: `aws lightsail delete-relational-database`
- boto3: `delete_relational_database` (client `lightsail`)
- IAM actions: `lightsail:DeleteRelationalDatabase`

Request (`DeleteRelationalDatabaseRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `relationalDatabaseName` | string | yes | pattern `^\w[\w\-]*\w$` | The name of the database that you are deleting. |
| `skipFinalSnapshot` | boolean | no |  | Determines whether a final database snapshot is created before your database is deleted. If `true` is specified, no database snapshot is created. If `false` is specified, a database snapshot is created before your database is deleted.<br>You must specify the `final relational database snapshot name` parameter if the `skip final snapshot` parameter is `false`.<br>Default: `false` |
| `finalRelationalDatabaseSnapshotName` | string | no | pattern `^\w[\w\-]*\w$` | The name of the database snapshot created if `skip final snapshot` is `false`, which is the default value for that parameter.<br>Note:<br>Specifying this parameter and also specifying the `skip final snapshot` parameter to `true` results in an error.<br>Constraints:<br>- Must contain from 2 to 255 alphanumeric characters, or hyphens.<br>- The first and last character must be a letter or number. |

Response (`DeleteRelationalDatabaseResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `operations` | list<[Operation](shapes-2.md#operation)> |  | An array of objects that describe the result of the action, such as the status of the request, the timestamp of the request, and the resources affected by the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `DeleteRelationalDatabaseSnapshot`

- Deletes a database snapshot in Amazon Lightsail.<br>The `delete relational database snapshot` operation supports tag-based access control via resource tags applied to the resource identified by relationalDatabaseName. For more information, see the [Amazon Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-controlling-access-using-tags).
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.DeleteRelationalDatabaseSnapshot`
- CLI: `aws lightsail delete-relational-database-snapshot`
- boto3: `delete_relational_database_snapshot` (client `lightsail`)
- IAM actions: `lightsail:DeleteRelationalDatabaseSnapshot`

Request (`DeleteRelationalDatabaseSnapshotRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `relationalDatabaseSnapshotName` | string | yes | pattern `^\w[\w\-]*\w$` | The name of the database snapshot that you are deleting. |

Response (`DeleteRelationalDatabaseSnapshotResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `operations` | list<[Operation](shapes-2.md#operation)> |  | An array of objects that describe the result of the action, such as the status of the request, the timestamp of the request, and the resources affected by the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `DeleteSubdomain`

- Deletes a Lightsail subdomain.<br>The subdomain must be in the `UNATTACHED` or `CREATE_FAILED` state. To delete a subdomain that's associated with a resource, first disassociate it by using the `UpdateSubdomainAssociation` action.<br>When you delete a top-level subdomain that has nested subdomains, the nested subdomains continue to work, and the top-level subdomain changes to the `IMPLICIT` state.<br>Note:<br>After you delete a subdomain that was associated with a resource, the subdomain isn't available to other accounts for at least 30 days.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.DeleteSubdomain`
- CLI: `aws lightsail delete-subdomain`
- boto3: `delete_subdomain` (client `lightsail`)
- IAM actions: not listed in the Service Authorization Reference

Request (`DeleteSubdomainRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `subdomainName` | string | yes |  | The subdomain to delete (for example, `mysite` or `blog.mysite`), not its web address. |

Response (`DeleteSubdomainResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `subdomain` | [Subdomain](shapes-3.md#subdomain) |  | An object that describes the top-level subdomain in the `IMPLICIT` state.<br>This parameter is returned only when you delete a top-level subdomain that has nested subdomains. |
| `operation` | [Operation](shapes-2.md#operation) |  | An object that describes the result of the action, such as the status of the request, the timestamp of the request, and the resources affected by the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `DetachCertificateFromDistribution`

- Detaches an SSL/TLS certificate from your Amazon Lightsail content delivery network (CDN) distribution.<br>After the certificate is detached, your distribution stops accepting traffic for all of the domains that are associated with the certificate.
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.DetachCertificateFromDistribution`
- CLI: `aws lightsail detach-certificate-from-distribution`
- boto3: `detach_certificate_from_distribution` (client `lightsail`)
- IAM actions: `lightsail:DetachCertificateFromDistribution`

Request (`DetachCertificateFromDistributionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `distributionName` | string | yes | pattern `^\w[\w\-]*\w$` | The name of the distribution from which to detach the certificate.<br>Use the `GetDistributions` action to get a list of distribution names that you can specify. |

Response (`DetachCertificateFromDistributionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `operation` | [Operation](shapes-2.md#operation) |  | An object that describes the result of the action, such as the status of the request, the timestamp of the request, and the resources affected by the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `DetachDisk`

- Detaches a stopped block storage disk from a Lightsail instance. Make sure to unmount any file systems on the device within your operating system before stopping the instance and detaching the disk.<br>The `detach disk` operation supports tag-based access control via resource tags applied to the resource identified by `disk name`. For more information, see the [Amazon Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-controlling-access-using-tags).
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.DetachDisk`
- CLI: `aws lightsail detach-disk`
- boto3: `detach_disk` (client `lightsail`)
- IAM actions: `lightsail:DetachDisk`

Request (`DetachDiskRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `diskName` | string | yes | pattern `^\w[\w\-]*\w$` | The unique name of the disk you want to detach from your instance (`my-disk`). |

Response (`DetachDiskResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `operations` | list<[Operation](shapes-2.md#operation)> |  | An array of objects that describe the result of the action, such as the status of the request, the timestamp of the request, and the resources affected by the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

### `DetachInstancesFromLoadBalancer`

- Detaches the specified instances from a Lightsail load balancer.<br>This operation waits until the instances are no longer needed before they are detached from the load balancer.<br>The `detach instances from load balancer` operation supports tag-based access control via resource tags applied to the resource identified by `load balancer name`. For more information, see the [Amazon Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-controlling-access-using-tags).
- HTTP: `POST /` with `X-Amz-Target: Lightsail_20161128.DetachInstancesFromLoadBalancer`
- CLI: `aws lightsail detach-instances-from-load-balancer`
- boto3: `detach_instances_from_load_balancer` (client `lightsail`)
- IAM actions: `lightsail:DetachInstancesFromLoadBalancer`

Request (`DetachInstancesFromLoadBalancerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `loadBalancerName` | string | yes | pattern `^\w[\w\-]*\w$` | The name of the Lightsail load balancer. |
| `instanceNames` | list<string> | yes |  | An array of strings containing the names of the instances you want to detach from the load balancer. |

Response (`DetachInstancesFromLoadBalancerResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `operations` | list<[Operation](shapes-2.md#operation)> |  | An array of objects that describe the result of the action, such as the status of the request, the timestamp of the request, and the resources affected by the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountSetupInProgressException`](shapes-1.md#accountsetupinprogressexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NotFoundException`](shapes-2.md#notfoundexception), [`OperationFailureException`](shapes-2.md#operationfailureexception), [`RegionSetupInProgressException`](shapes-2.md#regionsetupinprogressexception), [`ServiceException`](shapes-2.md#serviceexception), [`UnauthenticatedException`](shapes-3.md#unauthenticatedexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/lightsail/service/2016-11-28/lightsail-2016-11-28.json (api-models-aws commit `2db75858fb106a3570a7f936172e785c7b2f12c1`, 2026-12-23). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: input members of the operation `CreateInstances`: `customImageName` is marked deprecated in the Smithy model (`smithy.api#deprecated`, no message).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_lightsail.html (Service Authorization Reference, retrieved 2026-12-26 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/93adfcc4416bbc214dd719b54710844bd8b16394/botocore/data/lightsail/2016-11-28/service-2.json (botocore 1.45.8: tag object `8b3527426eb0010989a84c5932a38b68700aa79c`, commit `93adfcc4416bbc214dd719b54710844bd8b16394`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/lightsail/index.html (AWS CLI v2 command reference 2.44.8, retrieved 2026-12-26). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
