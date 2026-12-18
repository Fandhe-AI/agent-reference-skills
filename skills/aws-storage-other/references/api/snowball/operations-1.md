---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/snowball/service/2016-06-30/snowball-2016-06-30.json
---

# Amazon Import/Export Snowball operations (snowball)

## Signature / Usage

Operations of `snowball` (sdkId `Snowball`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `CancelCluster`

- Cancels a cluster job. You can only cancel a cluster job while it's in the `AwaitingQuorum` status. You'll have at least an hour after creating a cluster job to cancel it.
- HTTP: `POST /` with `X-Amz-Target: AWSIESnowballJobManagementService.CancelCluster`
- CLI: `aws snowball cancel-cluster`
- boto3: `cancel_cluster` (client `snowball`)
- IAM actions: `snowball:CancelCluster`

Request (`CancelClusterRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterId` | string | yes | length 39..39; pattern `^CID[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The 39-character ID for the cluster that you want to cancel, for example `CID123e4567-e89b-12d3-a456-426655440000`. |

Response (`CancelClusterResult`):

(no members)

Errors: [`InvalidJobStateException`](shapes-1.md#invalidjobstateexception), [`InvalidResourceException`](shapes-1.md#invalidresourceexception), [`KMSRequestFailedException`](shapes-1.md#kmsrequestfailedexception)

Example from the model (`smithy.api#examples` of `CancelCluster`, lines 1571-1577 of the model file, verbatim): To cancel a cluster job

```json
          {
            "title": "To cancel a cluster job",
            "documentation": "This operation cancels a cluster job. You can only cancel a cluster job while it's in the AwaitingQuorum status.",
            "input": {
              "ClusterId": "CID123e4567-e89b-12d3-a456-426655440000"
            }
          }
```

### `CancelJob`

- Cancels the specified job. You can only cancel a job before its `JobState` value changes to `PreparingAppliance`. Requesting the `ListJobs` or `DescribeJob` action returns a job's `JobState` as part of the response element data returned.
- HTTP: `POST /` with `X-Amz-Target: AWSIESnowballJobManagementService.CancelJob`
- CLI: `aws snowball cancel-job`
- boto3: `cancel_job` (client `snowball`)
- IAM actions: `snowball:CancelJob`

Request (`CancelJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | yes | length 39..39; pattern `^(M\|J)ID[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The 39-character job ID for the job that you want to cancel, for example `JID123e4567-e89b-12d3-a456-426655440000`. |

Response (`CancelJobResult`):

(no members)

Errors: [`InvalidJobStateException`](shapes-1.md#invalidjobstateexception), [`InvalidResourceException`](shapes-1.md#invalidresourceexception), [`KMSRequestFailedException`](shapes-1.md#kmsrequestfailedexception)

Example from the model (`smithy.api#examples` of `CancelJob`, lines 1625-1631 of the model file, verbatim): To cancel a job for a Snowball device

```json
          {
            "title": "To cancel a job for a Snowball device",
            "documentation": "This operation cancels a job. You can only cancel a job before its JobState value changes to PreparingAppliance.",
            "input": {
              "JobId": "JID123e4567-e89b-12d3-a456-426655440000"
            }
          }
```

### `CreateAddress`

- Creates an address for a Snow device to be shipped to. In most regions, addresses are validated at the time of creation. The address you provide must be located within the serviceable area of your region. If the address is invalid or unsupported, then an exception is thrown. If providing an address as a JSON file through the `cli-input-json` option, include the full file path. For example, `--cli-input-json file://create-address.json`.
- HTTP: `POST /` with `X-Amz-Target: AWSIESnowballJobManagementService.CreateAddress`
- CLI: `aws snowball create-address`
- boto3: `create_address` (client `snowball`)
- IAM actions: `snowball:CreateAddress`

Request (`CreateAddressRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Address` | [Address](shapes-1.md#address) | yes |  | The address that you want the Snow device shipped to. |

Response (`CreateAddressResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AddressId` | string | length 1..1024; pattern `.*` | The automatically generated ID for a specific address. You'll use this ID when you create a job to specify which address you want the Snow device for that job shipped to. |

Errors: [`InvalidAddressException`](shapes-1.md#invalidaddressexception), [`UnsupportedAddressException`](shapes-1.md#unsupportedaddressexception)

Example from the model (`smithy.api#examples` of `CreateAddress`, lines 1913-1931 of the model file, verbatim): To create an address for a job

```json
          {
            "title": "To create an address for a job",
            "documentation": "This operation creates an address for a job. Addresses are validated at the time of creation. The address you provide must be located within the serviceable area of your region. If the address is invalid or unsupported, then an exception is thrown.",
            "input": {
              "Address": {
                "City": "Seattle",
                "Company": "My Company's Name",
                "Country": "USA",
                "Name": "My Name",
                "PhoneNumber": "425-555-5555",
                "PostalCode": "98101",
                "StateOrProvince": "WA",
                "Street1": "123 Main Street"
              }
            },
            "output": {
              "AddressId": "ADID1234ab12-3eec-4eb3-9be6-9374c10eb51b"
            }
          }
```

### `CreateCluster`

- Creates an empty cluster. Each cluster supports five nodes. You use the CreateJob action separately to create the jobs for each of these nodes. The cluster does not ship until these five node jobs have been created.
- HTTP: `POST /` with `X-Amz-Target: AWSIESnowballJobManagementService.CreateCluster`
- CLI: `aws snowball create-cluster`
- boto3: `create_cluster` (client `snowball`)
- IAM actions: `snowball:CreateCluster`, `iam:PassRole`

Request (`CreateClusterRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobType` | [JobType](shapes-1.md#jobtype) | yes |  | The type of job for this cluster. Currently, the only job type supported for clusters is `LOCAL_USE`.<br>For more information, see "https://docs.aws.amazon.com/snowball/latest/snowcone-guide/snow-device-types.html" (Snow Family Devices and Capacity) in the Snowcone User Guide or "https://docs.aws.amazon.com/snowball/latest/developer-guide/snow-device-types.html" (Snow Family Devices and Capacity) in the Snowcone User Guide. |
| `Resources` | [JobResource](shapes-1.md#jobresource) | no |  | The resources associated with the cluster job. These resources include Amazon S3 buckets and optional Lambda functions written in the Python language. |
| `OnDeviceServiceConfiguration` | [OnDeviceServiceConfiguration](shapes-1.md#ondeviceserviceconfiguration) | no |  | Specifies the service or services on the Snow Family device that your transferred data will be exported from or imported into. Amazon Web Services Snow Family device clusters support Amazon S3 and NFS (Network File System). |
| `Description` | string | no | length 1..1024; pattern `.*` | An optional description of this specific cluster, for example `Environmental Data Cluster-01`. |
| `AddressId` | string | yes | length 40..40; pattern `^ADID[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID for the address that you want the cluster shipped to. |
| `KmsKeyARN` | string | no | length 0..255; pattern `^arn:aws.*:kms:.*:[0-9]{12}:key/` | The `KmsKeyARN` value that you want to associate with this cluster. `KmsKeyARN` values are created by using the [CreateKey](https://docs.aws.amazon.com/kms/latest/APIReference/API_CreateKey.html) API action in Key Management Service (KMS). |
| `RoleARN` | string | no | length 0..255; pattern `^arn:aws.*:iam::[0-9]{12}:role/` | The `RoleARN` that you want to associate with this cluster. `RoleArn` values are created by using the [CreateRole](https://docs.aws.amazon.com/IAM/latest/APIReference/API_CreateRole.html) API action in Identity and Access Management (IAM). |
| `SnowballType` | [SnowballType](shapes-1.md#snowballtype) | yes |  | The type of Snow Family devices to use for this cluster.<br>Note:<br>For cluster jobs, Amazon Web Services Snow Family currently supports only the `EDGE` device type.<br>For more information, see "https://docs.aws.amazon.com/snowball/latest/snowcone-guide/snow-device-types.html" (Snow Family Devices and Capacity) in the Snowcone User Guide or "https://docs.aws.amazon.com/snowball/latest/developer-guide/snow-device-types.html" (Snow Family Devices and Capacity) in the Snowcone User Guide. |
| `ShippingOption` | [ShippingOption](shapes-1.md#shippingoption) | yes |  | The shipping speed for each node in this cluster. This speed doesn't dictate how soon you'll get each Snowball Edge device, rather it represents how quickly each device moves to its destination while in transit. Regional shipping speeds are as follows:<br>- In Australia, you have access to express shipping. Typically, Snow devices shipped express are delivered in about a day.<br>- In the European Union (EU), you have access to express shipping. Typically, Snow devices shipped express are delivered in about a day. In addition, most countries in the EU have access to standard shipping, which typically takes less than a week, one way.<br>- In India, Snow devices are delivered in one to seven days.<br>- In the United States of America (US), you have access to one-day shipping and two-day shipping.<br>- In Australia, you have access to express shipping. Typically, devices shipped express are delivered in about a day.<br>- In the European Union (EU), you have access to express shipping. Typically, Snow devices shipped express are delivered in about a day. In addition, most countries in the EU have access to standard shipping, which typically takes less than a week, one way.<br>- In India, Snow devices are delivered in one to seven days.<br>- In the US, you have access to one-day shipping and two-day shipping. |
| `Notification` | [Notification](shapes-1.md#notification) | no |  | The Amazon Simple Notification Service (Amazon SNS) notification settings for this cluster. |
| `ForwardingAddressId` | string | no | length 40..40; pattern `^ADID[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The forwarding address ID for a cluster. This field is not supported in most regions. |
| `TaxDocuments` | [TaxDocuments](shapes-1.md#taxdocuments) | no |  | The tax documents required in your Amazon Web Services Region. |
| `RemoteManagement` | [RemoteManagement](shapes-1.md#remotemanagement) | no |  | Allows you to securely operate and manage Snow devices in a cluster remotely from outside of your internal network. When set to `INSTALLED_AUTOSTART`, remote management will automatically be available when the device arrives at your location. Otherwise, you need to use the Snowball Client to manage the device. |
| `InitialClusterSize` | integer | no | range 0..16 | If provided, each job will be automatically created and associated with the new cluster. If not provided, will be treated as 0. |
| `ForceCreateJobs` | boolean | no | model default `false` | Force to create cluster when user attempts to overprovision or underprovision a cluster. A cluster is overprovisioned or underprovisioned if the initial size of the cluster is more (overprovisioned) or less (underprovisioned) than what needed to meet capacity requirement specified with `OnDeviceServiceConfiguration`. |
| `LongTermPricingIds` | list<string> | no |  | Lists long-term pricing id that will be used to associate with jobs automatically created for the new cluster. |
| `SnowballCapacityPreference` | [SnowballCapacity](shapes-1.md#snowballcapacity) | no |  | If your job is being created in one of the US regions, you have the option of specifying what size Snow device you'd like for this job. In all other regions, Snowballs come with 80 TB in storage capacity.<br>For more information, see "https://docs.aws.amazon.com/snowball/latest/snowcone-guide/snow-device-types.html" (Snow Family Devices and Capacity) in the Snowcone User Guide or "https://docs.aws.amazon.com/snowball/latest/developer-guide/snow-device-types.html" (Snow Family Devices and Capacity) in the Snowcone User Guide. |

Response (`CreateClusterResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ClusterId` | string | length 39..39; pattern `^CID[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The automatically generated ID for a cluster. |
| `JobListEntries` | list<[JobListEntry](shapes-1.md#joblistentry)> |  | List of jobs created for this cluster. For syntax, see [ListJobsResult$JobListEntries](http://amazonaws.com/snowball/latest/api-reference/API_ListJobs.html#API_ListJobs_ResponseSyntax) in this guide. |

Errors: [`Ec2RequestFailedException`](shapes-1.md#ec2requestfailedexception), [`InvalidInputCombinationException`](shapes-1.md#invalidinputcombinationexception), [`InvalidResourceException`](shapes-1.md#invalidresourceexception), [`KMSRequestFailedException`](shapes-1.md#kmsrequestfailedexception)

Example from the model (`smithy.api#examples` of `CreateCluster`, lines 1989-2016 of the model file, verbatim): To create a cluster

```json
          {
            "title": "To create a cluster",
            "documentation": "Creates an empty cluster. Each cluster supports five nodes. You use the CreateJob action separately to create the jobs for each of these nodes. The cluster does not ship until these five node jobs have been created.",
            "input": {
              "JobType": "LOCAL_USE",
              "Resources": {
                "S3Resources": [
                  {
                    "BucketArn": "arn:aws:s3:::MyBucket",
                    "KeyRange": {}
                  }
                ]
              },
              "Description": "MyCluster",
              "AddressId": "ADID1234ab12-3eec-4eb3-9be6-9374c10eb51b",
              "KmsKeyARN": "arn:aws:kms:us-east-1:123456789012:key/abcd1234-12ab-34cd-56ef-123456123456",
              "RoleARN": "arn:aws:iam::123456789012:role/snowball-import-S3-role",
              "SnowballType": "EDGE",
              "ShippingOption": "SECOND_DAY",
              "Notification": {
                "NotifyAll": false,
                "JobStatesToNotify": []
              }
            },
            "output": {
              "ClusterId": "CID123e4567-e89b-12d3-a456-426655440000"
            }
          }
```

### `CreateJob`

- Creates a job to import or export data between Amazon S3 and your on-premises data center. Your Amazon Web Services account must have the right trust policies and permissions in place to create a job for a Snow device. If you're creating a job for a node in a cluster, you only need to provide the `clusterId` value; the other job attributes are inherited from the cluster.<br>Note:<br>Only the Snowball; Edge device type is supported when ordering clustered jobs.<br>The device capacity is optional.<br>Availability of device types differ by Amazon Web Services Region. For more information about Region availability, see [Amazon Web Services Regional Services](https://aws.amazon.com/about-aws/global-infrastructure/regional-product-services/?p=ngi&loc=4).<br>Snow Family devices and their capacities.<br>- Device type: SNC1_SSD<br>- Capacity: T14<br>- Description: Snowcone<br>- Device type: SNC1_HDD<br>- Capacity: T8<br>- Description: Snowcone<br>- Device type: EDGE_S<br>- Capacity: T98<br>- Description: Snowball Edge Storage Optimized for data transfer only<br>- Device type: EDGE_CG<br>- Capacity: T42<br>- Description: Snowball Edge Compute Optimized with GPU<br>- Device type: EDGE_C<br>- Capacity: T42<br>- Description: Snowball Edge Compute Optimized without GPU<br>- Device type: EDGE<br>- Capacity: T100<br>- Description: Snowball Edge Storage Optimized with EC2 Compute<br>Note:<br>This device is replaced with T98.<br>- Device type: STANDARD<br>- Capacity: T50<br>- Description: Original Snowball device<br>Note:<br>This device is only available in the Ningxia, Beijing, and Singapore Amazon Web Services Region<br>- Device type: STANDARD<br>- Capacity: T80<br>- Description: Original Snowball device<br>Note:<br>This device is only available in the Ningxia, Beijing, and Singapore Amazon Web Services Region.<br>- Snow Family device type: RACK_5U_C<br>- Capacity: T13<br>- Description: Snowblade.<br>- Device type: V3_5S<br>- Capacity: T240<br>- Description: Snowball Edge Storage Optimized 210TB
- HTTP: `POST /` with `X-Amz-Target: AWSIESnowballJobManagementService.CreateJob`
- CLI: `aws snowball create-job`
- boto3: `create_job` (client `snowball`)
- IAM actions: `snowball:CreateJob`, `iam:PassRole`

Request (`CreateJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobType` | [JobType](shapes-1.md#jobtype) | no |  | Defines the type of job that you're creating. |
| `Resources` | [JobResource](shapes-1.md#jobresource) | no |  | Defines the Amazon S3 buckets associated with this job.<br>With `IMPORT` jobs, you specify the bucket or buckets that your transferred data will be imported into.<br>With `EXPORT` jobs, you specify the bucket or buckets that your transferred data will be exported from. Optionally, you can also specify a `KeyRange` value. If you choose to export a range, you define the length of the range by providing either an inclusive `BeginMarker` value, an inclusive `EndMarker` value, or both. Ranges are UTF-8 binary sorted. |
| `OnDeviceServiceConfiguration` | [OnDeviceServiceConfiguration](shapes-1.md#ondeviceserviceconfiguration) | no |  | Specifies the service or services on the Snow Family device that your transferred data will be exported from or imported into. Amazon Web Services Snow Family supports Amazon S3 and NFS (Network File System) and the Amazon Web Services Storage Gateway service Tape Gateway type. |
| `Description` | string | no | length 1..1024; pattern `.*` | Defines an optional description of this specific job, for example `Important Photos 2016-08-11`. |
| `AddressId` | string | no | length 40..40; pattern `^ADID[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID for the address that you want the Snow device shipped to. |
| `KmsKeyARN` | string | no | length 0..255; pattern `^arn:aws.*:kms:.*:[0-9]{12}:key/` | The `KmsKeyARN` that you want to associate with this job. `KmsKeyARN`s are created using the [CreateKey](https://docs.aws.amazon.com/kms/latest/APIReference/API_CreateKey.html) Key Management Service (KMS) API action. |
| `RoleARN` | string | no | length 0..255; pattern `^arn:aws.*:iam::[0-9]{12}:role/` | The `RoleARN` that you want to associate with this job. `RoleArn`s are created using the [CreateRole](https://docs.aws.amazon.com/IAM/latest/APIReference/API_CreateRole.html) Identity and Access Management (IAM) API action. |
| `SnowballCapacityPreference` | [SnowballCapacity](shapes-1.md#snowballcapacity) | no |  | If your job is being created in one of the US regions, you have the option of specifying what size Snow device you'd like for this job. In all other regions, Snowballs come with 80 TB in storage capacity.<br>For more information, see "https://docs.aws.amazon.com/snowball/latest/snowcone-guide/snow-device-types.html" (Snow Family Devices and Capacity) in the Snowcone User Guide or "https://docs.aws.amazon.com/snowball/latest/developer-guide/snow-device-types.html" (Snow Family Devices and Capacity) in the Snowcone User Guide. |
| `ShippingOption` | [ShippingOption](shapes-1.md#shippingoption) | no |  | The shipping speed for this job. This speed doesn't dictate how soon you'll get the Snow device, rather it represents how quickly the Snow device moves to its destination while in transit. Regional shipping speeds are as follows:<br>- In Australia, you have access to express shipping. Typically, Snow devices shipped express are delivered in about a day.<br>- In the European Union (EU), you have access to express shipping. Typically, Snow devices shipped express are delivered in about a day. In addition, most countries in the EU have access to standard shipping, which typically takes less than a week, one way.<br>- In India, Snow devices are delivered in one to seven days.<br>- In the US, you have access to one-day shipping and two-day shipping. |
| `Notification` | [Notification](shapes-1.md#notification) | no |  | Defines the Amazon Simple Notification Service (Amazon SNS) notification settings for this job. |
| `ClusterId` | string | no | length 39..39; pattern `^CID[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of a cluster. If you're creating a job for a node in a cluster, you need to provide only this `clusterId` value. The other job attributes are inherited from the cluster. |
| `SnowballType` | [SnowballType](shapes-1.md#snowballtype) | no |  | The type of Snow Family devices to use for this job.<br>Note:<br>For cluster jobs, Amazon Web Services Snow Family currently supports only the `EDGE` device type.<br>The type of Amazon Web Services Snow device to use for this job. Currently, the only supported device type for cluster jobs is `EDGE`.<br>For more information, see [Snowball Edge Device Options](https://docs.aws.amazon.com/snowball/latest/developer-guide/device-differences.html) in the Snowball Edge Developer Guide.<br>For more information, see "https://docs.aws.amazon.com/snowball/latest/snowcone-guide/snow-device-types.html" (Snow Family Devices and Capacity) in the Snowcone User Guide or "https://docs.aws.amazon.com/snowball/latest/developer-guide/snow-device-types.html" (Snow Family Devices and Capacity) in the Snowcone User Guide. |
| `ForwardingAddressId` | string | no | length 40..40; pattern `^ADID[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The forwarding address ID for a job. This field is not supported in most Regions. |
| `TaxDocuments` | [TaxDocuments](shapes-1.md#taxdocuments) | no |  | The tax documents required in your Amazon Web Services Region. |
| `DeviceConfiguration` | [DeviceConfiguration](shapes-1.md#deviceconfiguration) | no |  | Defines the device configuration for an Snowball Edge job.<br>For more information, see "https://docs.aws.amazon.com/snowball/latest/snowcone-guide/snow-device-types.html" (Snow Family Devices and Capacity) in the Snowcone User Guide or "https://docs.aws.amazon.com/snowball/latest/developer-guide/snow-device-types.html" (Snow Family Devices and Capacity) in the Snowcone User Guide. |
| `RemoteManagement` | [RemoteManagement](shapes-1.md#remotemanagement) | no |  | Allows you to securely operate and manage Snowcone devices remotely from outside of your internal network. When set to `INSTALLED_AUTOSTART`, remote management will automatically be available when the device arrives at your location. Otherwise, you need to use the Snowball Edge client to manage the device. When set to `NOT_INSTALLED`, remote management will not be available on the device. |
| `LongTermPricingId` | string | no | length 41..41; pattern `^LTPID[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the long-term pricing type for the device. |
| `ImpactLevel` | [ImpactLevel](shapes-1.md#impactlevel) | no |  | The highest impact level of data that will be stored or processed on the device, provided at job creation. |
| `PickupDetails` | [PickupDetails](shapes-1.md#pickupdetails) | no |  | Information identifying the person picking up the device. |

Response (`CreateJobResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobId` | string | length 39..39; pattern `^(M\|J)ID[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The automatically generated ID for a job, for example `JID123e4567-e89b-12d3-a456-426655440000`. |

Errors: [`ClusterLimitExceededException`](shapes-1.md#clusterlimitexceededexception), [`Ec2RequestFailedException`](shapes-1.md#ec2requestfailedexception), [`InvalidInputCombinationException`](shapes-1.md#invalidinputcombinationexception), [`InvalidResourceException`](shapes-1.md#invalidresourceexception), [`KMSRequestFailedException`](shapes-1.md#kmsrequestfailedexception)

Example from the model (`smithy.api#examples` of `CreateJob`, lines 2183-2211 of the model file, verbatim): To create a job

```json
          {
            "title": "To create a job",
            "documentation": "Creates a job to import or export data between Amazon S3 and your on-premises data center. Your AWS account must have the right trust policies and permissions in place to create a job for Snowball. If you're creating a job for a node in a cluster, you only need to provide the clusterId value; the other job attributes are inherited from the cluster.",
            "input": {
              "JobType": "IMPORT",
              "Resources": {
                "S3Resources": [
                  {
                    "BucketArn": "arn:aws:s3:::MyBucket",
                    "KeyRange": {}
                  }
                ]
              },
              "Description": "My Job",
              "AddressId": "ADID1234ab12-3eec-4eb3-9be6-9374c10eb51b",
              "KmsKeyARN": "arn:aws:kms:us-east-1:123456789012:key/abcd1234-12ab-34cd-56ef-123456123456",
              "RoleARN": "arn:aws:iam::123456789012:role/snowball-import-S3-role",
              "SnowballCapacityPreference": "T80",
              "ShippingOption": "SECOND_DAY",
              "Notification": {
                "NotifyAll": false,
                "JobStatesToNotify": []
              },
              "SnowballType": "STANDARD"
            },
            "output": {
              "JobId": "JID123e4567-e89b-12d3-a456-426655440000"
            }
          }
```

### `CreateLongTermPricing`

- Creates a job with the long-term usage option for a device. The long-term usage is a 1-year or 3-year long-term pricing type for the device. You are billed upfront, and Amazon Web Services provides discounts for long-term pricing.
- HTTP: `POST /` with `X-Amz-Target: AWSIESnowballJobManagementService.CreateLongTermPricing`
- CLI: `aws snowball create-long-term-pricing`
- boto3: `create_long_term_pricing` (client `snowball`)
- IAM actions: `snowball:CreateLongTermPricing`

Request (`CreateLongTermPricingRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LongTermPricingType` | [LongTermPricingType](shapes-1.md#longtermpricingtype) | yes |  | The type of long-term pricing option you want for the device, either 1-year or 3-year long-term pricing. |
| `IsLongTermPricingAutoRenew` | boolean | no |  | Specifies whether the current long-term pricing type for the device should be renewed. |
| `SnowballType` | [SnowballType](shapes-1.md#snowballtype) | yes |  | The type of Snow Family devices to use for the long-term pricing job. |

Response (`CreateLongTermPricingResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LongTermPricingId` | string | length 41..41; pattern `^LTPID[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the long-term pricing type for the device. |

Errors: [`InvalidResourceException`](shapes-1.md#invalidresourceexception)

### `CreateReturnShippingLabel`

- Creates a shipping label that will be used to return the Snow device to Amazon Web Services.
- HTTP: `POST /` with `X-Amz-Target: AWSIESnowballJobManagementService.CreateReturnShippingLabel`
- CLI: `aws snowball create-return-shipping-label`
- boto3: `create_return_shipping_label` (client `snowball`)
- IAM actions: `snowball:CreateReturnShippingLabel`

Request (`CreateReturnShippingLabelRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | yes | length 39..39; pattern `^(M\|J)ID[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID for a job that you want to create the return shipping label for; for example, `JID123e4567-e89b-12d3-a456-426655440000`. |
| `ShippingOption` | [ShippingOption](shapes-1.md#shippingoption) | no |  | The shipping speed for a particular job. This speed doesn't dictate how soon the device is returned to Amazon Web Services. This speed represents how quickly it moves to its destination while in transit. Regional shipping speeds are as follows: |

Response (`CreateReturnShippingLabelResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Status` | [ShippingLabelStatus](shapes-1.md#shippinglabelstatus) |  | The status information of the task on a Snow device that is being returned to Amazon Web Services. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InvalidInputCombinationException`](shapes-1.md#invalidinputcombinationexception), [`InvalidJobStateException`](shapes-1.md#invalidjobstateexception), [`InvalidResourceException`](shapes-1.md#invalidresourceexception), [`ReturnShippingLabelAlreadyExistsException`](shapes-1.md#returnshippinglabelalreadyexistsexception)

### `DescribeAddress`

- Takes an `AddressId` and returns specific details about that address in the form of an `Address` object.
- HTTP: `POST /` with `X-Amz-Target: AWSIESnowballJobManagementService.DescribeAddress`
- CLI: `aws snowball describe-address`
- boto3: `describe_address` (client `snowball`)
- IAM actions: `snowball:DescribeAddress`

Request (`DescribeAddressRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AddressId` | string | yes | length 40..40; pattern `^ADID[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The automatically generated ID for a specific address. |

Response (`DescribeAddressResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Address` | [Address](shapes-1.md#address) |  | The address that you want the Snow device(s) associated with a specific job to be shipped to. |

Errors: [`InvalidResourceException`](shapes-1.md#invalidresourceexception)

Example from the model (`smithy.api#examples` of `DescribeAddress`, lines 2552-2571 of the model file, verbatim): To describe an address for a job

```json
          {
            "title": "To describe an address for a job",
            "documentation": "This operation describes an address for a job.",
            "input": {
              "AddressId": "ADID1234ab12-3eec-4eb3-9be6-9374c10eb51b"
            },
            "output": {
              "Address": {
                "City": "Seattle",
                "Name": "My Name",
                "AddressId": "ADID5643ec50-3eec-4eb3-9be6-9374c10eb51b",
                "Street1": "123 Main Street",
                "Company": "My Company",
                "PhoneNumber": "425-555-5555",
                "Country": "US",
                "PostalCode": "98101",
                "StateOrProvince": "WA"
              }
            }
          }
```

### `DescribeAddresses`

- Returns a specified number of `ADDRESS` objects. Calling this API in one of the US regions will return addresses from the list of all addresses associated with this account in all US regions.
- HTTP: `POST /` with `X-Amz-Target: AWSIESnowballJobManagementService.DescribeAddresses`
- CLI: `aws snowball describe-addresses`
- boto3: `describe_addresses` (client `snowball`)
- IAM actions: `snowball:DescribeAddresses`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Addresses`, pageSize `MaxResults`

Request (`DescribeAddressesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 0..100 | The number of `ADDRESS` objects to return. |
| `NextToken` | string | no | length 1..1024; pattern `.*` | HTTP requests are stateless. To identify what object comes "next" in the list of `ADDRESS` objects, you have the option of specifying a value for `NextToken` as the starting point for your list of returned addresses. |

Response (`DescribeAddressesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Addresses` | list<[Address](shapes-1.md#address)> |  | The Snow device shipping addresses that were created for this account. |
| `NextToken` | string | length 1..1024; pattern `.*` | HTTP requests are stateless. If you use the automatically generated `NextToken` value in your next `DescribeAddresses` call, your list of returned addresses will start from this point in the array. |

Errors: [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidResourceException`](shapes-1.md#invalidresourceexception)

Example from the model (`smithy.api#examples` of `DescribeAddresses`, lines 2623-2641 of the model file, verbatim): To describe all the addresses you've created for AWS Snowball

```json
          {
            "title": "To describe all the addresses you've created for AWS Snowball",
            "documentation": "This operation describes all the addresses that you've created for AWS Snowball. Calling this API in one of the US regions will return addresses from the list of all addresses associated with this account in all US regions.",
            "output": {
              "Addresses": [
                {
                  "City": "Seattle",
                  "Name": "My Name",
                  "AddressId": "ADID1234ab12-3eec-4eb3-9be6-9374c10eb51b",
                  "Street1": "123 Main Street",
                  "Company": "My Company",
                  "PhoneNumber": "425-555-5555",
                  "Country": "US",
                  "PostalCode": "98101",
                  "StateOrProvince": "WA"
                }
              ]
            }
          }
```

### `DescribeCluster`

- Returns information about a specific cluster including shipping information, cluster status, and other important metadata.
- HTTP: `POST /` with `X-Amz-Target: AWSIESnowballJobManagementService.DescribeCluster`
- CLI: `aws snowball describe-cluster`
- boto3: `describe_cluster` (client `snowball`)
- IAM actions: `snowball:DescribeCluster`

Request (`DescribeClusterRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterId` | string | yes | length 39..39; pattern `^CID[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The automatically generated ID for a cluster. |

Response (`DescribeClusterResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ClusterMetadata` | [ClusterMetadata](shapes-1.md#clustermetadata) |  | Information about a specific cluster, including shipping information, cluster status, and other important metadata. |

Errors: [`InvalidResourceException`](shapes-1.md#invalidresourceexception)

### `DescribeJob`

- Returns information about a specific job including shipping information, job status, and other important metadata.
- HTTP: `POST /` with `X-Amz-Target: AWSIESnowballJobManagementService.DescribeJob`
- CLI: `aws snowball describe-job`
- boto3: `describe_job` (client `snowball`)
- IAM actions: `snowball:DescribeJob`

Request (`DescribeJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | yes | length 39..39; pattern `^(M\|J)ID[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The automatically generated ID for a job, for example `JID123e4567-e89b-12d3-a456-426655440000`. |

Response (`DescribeJobResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobMetadata` | [JobMetadata](shapes-1.md#jobmetadata) |  | Information about a specific job, including shipping information, job status, and other important metadata. |
| `SubJobMetadata` | list<[JobMetadata](shapes-1.md#jobmetadata)> |  | Information about a specific job part (in the case of an export job), including shipping information, job status, and other important metadata. |

Errors: [`InvalidResourceException`](shapes-1.md#invalidresourceexception)

### `DescribeReturnShippingLabel`

- Information on the shipping label of a Snow device that is being returned to Amazon Web Services.
- HTTP: `POST /` with `X-Amz-Target: AWSIESnowballJobManagementService.DescribeReturnShippingLabel`
- CLI: `aws snowball describe-return-shipping-label`
- boto3: `describe_return_shipping_label` (client `snowball`)
- IAM actions: `snowball:DescribeReturnShippingLabel`

Request (`DescribeReturnShippingLabelRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | yes | length 39..39; pattern `^(M\|J)ID[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The automatically generated ID for a job, for example `JID123e4567-e89b-12d3-a456-426655440000`. |

Response (`DescribeReturnShippingLabelResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Status` | [ShippingLabelStatus](shapes-1.md#shippinglabelstatus) |  | The status information of the task on a Snow device that is being returned to Amazon Web Services. |
| `ExpirationDate` | timestamp |  | The expiration date of the current return shipping label. |
| `ReturnShippingLabelURI` | string | length 1..1024; pattern `.*` | The pre-signed Amazon S3 URI used to download the return shipping label. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InvalidJobStateException`](shapes-1.md#invalidjobstateexception), [`InvalidResourceException`](shapes-1.md#invalidresourceexception)

### `GetJobManifest`

- Returns a link to an Amazon S3 presigned URL for the manifest file associated with the specified `JobId` value. You can access the manifest file for up to 60 minutes after this request has been made. To access the manifest file after 60 minutes have passed, you'll have to make another call to the `GetJobManifest` action.<br>The manifest is an encrypted file that you can download after your job enters the `WithCustomer` status. This is the only valid status for calling this API as the manifest and `UnlockCode` code value are used for securing your device and should only be used when you have the device. The manifest is decrypted by using the `UnlockCode` code value, when you pass both values to the Snow device through the Snowball client when the client is started for the first time.<br>As a best practice, we recommend that you don't save a copy of an `UnlockCode` value in the same location as the manifest file for that job. Saving these separately helps prevent unauthorized parties from gaining access to the Snow device associated with that job.<br>The credentials of a given job, including its manifest file and unlock code, expire 360 days after the job is created.
- HTTP: `POST /` with `X-Amz-Target: AWSIESnowballJobManagementService.GetJobManifest`
- CLI: `aws snowball get-job-manifest`
- boto3: `get_job_manifest` (client `snowball`)
- IAM actions: `snowball:GetJobManifest`

Request (`GetJobManifestRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | yes | length 39..39; pattern `^(M\|J)ID[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID for a job that you want to get the manifest file for, for example `JID123e4567-e89b-12d3-a456-426655440000`. |

Response (`GetJobManifestResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ManifestURI` | string | length 1..1024; pattern `.*` | The Amazon S3 presigned URL for the manifest file associated with the specified `JobId` value. |

Errors: [`InvalidJobStateException`](shapes-1.md#invalidjobstateexception), [`InvalidResourceException`](shapes-1.md#invalidresourceexception)

Example from the model (`smithy.api#examples` of `GetJobManifest`, lines 3026-3035 of the model file, verbatim): To get the manifest for a job you've created for AWS Snowball

```json
          {
            "title": "To get the manifest for a job you've created for AWS Snowball",
            "documentation": "Returns a link to an Amazon S3 presigned URL for the manifest file associated with the specified JobId value. You can access the manifest file for up to 60 minutes after this request has been made. To access the manifest file after 60 minutes have passed, you'll have to make another call to the GetJobManifest action.\n\nThe manifest is an encrypted file that you can download after your job enters the WithCustomer status. The manifest is decrypted by using the UnlockCode code value, when you pass both values to the Snowball through the Snowball client when the client is started for the first time.\n\nAs a best practice, we recommend that you don't save a copy of an UnlockCode value in the same location as the manifest file for that job. Saving these separately helps prevent unauthorized parties from gaining access to the Snowball associated with that job.\n\nThe credentials of a given job, including its manifest file and unlock code, expire 90 days after the job is created.",
            "input": {
              "JobId": "JID123e4567-e89b-12d3-a456-426655440000"
            },
            "output": {
              "ManifestURI": "https://awsie-frosty-manifests-prod.s3.amazonaws.com/JID123e4567-e89b-12d3-a456-426655440000_manifest.bin?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Date=20161224T005115Z&X-Amz-SignedHeaders=..."
            }
          }
```

### `GetJobUnlockCode`

- Returns the `UnlockCode` code value for the specified job. A particular `UnlockCode` value can be accessed for up to 360 days after the associated job has been created.<br>The `UnlockCode` value is a 29-character code with 25 alphanumeric characters and 4 hyphens. This code is used to decrypt the manifest file when it is passed along with the manifest to the Snow device through the Snowball client when the client is started for the first time. The only valid status for calling this API is `WithCustomer` as the manifest and `Unlock` code values are used for securing your device and should only be used when you have the device.<br>As a best practice, we recommend that you don't save a copy of the `UnlockCode` in the same location as the manifest file for that job. Saving these separately helps prevent unauthorized parties from gaining access to the Snow device associated with that job.
- HTTP: `POST /` with `X-Amz-Target: AWSIESnowballJobManagementService.GetJobUnlockCode`
- CLI: `aws snowball get-job-unlock-code`
- boto3: `get_job_unlock_code` (client `snowball`)
- IAM actions: `snowball:GetJobUnlockCode`

Request (`GetJobUnlockCodeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | yes | length 39..39; pattern `^(M\|J)ID[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID for the job that you want to get the `UnlockCode` value for, for example `JID123e4567-e89b-12d3-a456-426655440000`. |

Response (`GetJobUnlockCodeResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UnlockCode` | string | length 1..1024; pattern `.*` | The `UnlockCode` value for the specified job. The `UnlockCode` value can be accessed for up to 360 days after the job has been created. |

Errors: [`InvalidJobStateException`](shapes-1.md#invalidjobstateexception), [`InvalidResourceException`](shapes-1.md#invalidresourceexception)

Example from the model (`smithy.api#examples` of `GetJobUnlockCode`, lines 3087-3096 of the model file, verbatim): To get the unlock code for a job you've created for AWS Snowball

```json
          {
            "title": "To get the unlock code for a job you've created for AWS Snowball",
            "documentation": "Returns the UnlockCode code value for the specified job. A particular UnlockCode value can be accessed for up to 90 days after the associated job has been created.\n\nThe UnlockCode value is a 29-character code with 25 alphanumeric characters and 4 hyphens. This code is used to decrypt the manifest file when it is passed along with the manifest to the Snowball through the Snowball client when the client is started for the first time.\n\nAs a best practice, we recommend that you don't save a copy of the UnlockCode in the same location as the manifest file for that job. Saving these separately helps prevent unauthorized parties from gaining access to the Snowball associated with that job.",
            "input": {
              "JobId": "JID123e4567-e89b-12d3-a456-426655440000"
            },
            "output": {
              "UnlockCode": "12345-abcde-56789-fghij-01234"
            }
          }
```

### `GetSnowballUsage`

- Returns information about the Snow Family service limit for your account, and also the number of Snow devices your account has in use.<br>The default service limit for the number of Snow devices that you can have at one time is 1. If you want to increase your service limit, contact Amazon Web Services Support.
- HTTP: `POST /` with `X-Amz-Target: AWSIESnowballJobManagementService.GetSnowballUsage`
- CLI: `aws snowball get-snowball-usage`
- boto3: `get_snowball_usage` (client `snowball`)
- IAM actions: `snowball:GetSnowballUsage`

Request (`GetSnowballUsageRequest`):

(no members)

Response (`GetSnowballUsageResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SnowballLimit` | integer |  | The service limit for number of Snow devices this account can have at once. The default service limit is 1 (one). |
| `SnowballsInUse` | integer |  | The number of Snow devices that this account is currently using. |

Example from the model (`smithy.api#examples` of `GetSnowballUsage`, lines 3140-3147 of the model file, verbatim): To see your Snowball service limit and the number of Snowballs you have in use

```json
          {
            "title": "To see your Snowball service limit and the number of Snowballs you have in use",
            "documentation": "Returns information about the Snowball service limit for your account, and also the number of Snowballs your account has in use.\n\nThe default service limit for the number of Snowballs that you can have at one time is 1. If you want to increase your service limit, contact AWS Support.",
            "output": {
              "SnowballLimit": 1,
              "SnowballsInUse": 0
            }
          }
```

### `GetSoftwareUpdates`

- Returns an Amazon S3 presigned URL for an update file associated with a specified `JobId`.
- HTTP: `POST /` with `X-Amz-Target: AWSIESnowballJobManagementService.GetSoftwareUpdates`
- CLI: `aws snowball get-software-updates`
- boto3: `get_software_updates` (client `snowball`)
- IAM actions: `snowball:GetSoftwareUpdates`

Request (`GetSoftwareUpdatesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | yes | length 39..39; pattern `^(M\|J)ID[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID for a job that you want to get the software update file for, for example `JID123e4567-e89b-12d3-a456-426655440000`. |

Response (`GetSoftwareUpdatesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UpdatesURI` | string | length 1..1024; pattern `.*` | The Amazon S3 presigned URL for the update file associated with the specified `JobId` value. The software update will be available for 2 days after this request is made. To access an update after the 2 days have passed, you'll have to make another call to `GetSoftwareUpdates`. |

Errors: [`InvalidJobStateException`](shapes-1.md#invalidjobstateexception), [`InvalidResourceException`](shapes-1.md#invalidresourceexception)

### `ListClusterJobs`

- Returns an array of `JobListEntry` objects of the specified length. Each `JobListEntry` object is for a job in the specified cluster and contains a job's state, a job's ID, and other information.
- HTTP: `POST /` with `X-Amz-Target: AWSIESnowballJobManagementService.ListClusterJobs`
- CLI: `aws snowball list-cluster-jobs`
- boto3: `list_cluster_jobs` (client `snowball`)
- IAM actions: `snowball:ListClusterJobs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `JobListEntries`, pageSize `MaxResults`

Request (`ListClusterJobsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterId` | string | yes | length 39..39; pattern `^CID[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The 39-character ID for the cluster that you want to list, for example `CID123e4567-e89b-12d3-a456-426655440000`. |
| `MaxResults` | integer | no | range 0..100 | The number of `JobListEntry` objects to return. |
| `NextToken` | string | no | length 1..1024; pattern `.*` | HTTP requests are stateless. To identify what object comes "next" in the list of `JobListEntry` objects, you have the option of specifying `NextToken` as the starting point for your returned list. |

Response (`ListClusterJobsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobListEntries` | list<[JobListEntry](shapes-1.md#joblistentry)> |  | Each `JobListEntry` object contains a job's state, a job's ID, and a value that indicates whether the job is a job part, in the case of export jobs. |
| `NextToken` | string | length 1..1024; pattern `.*` | HTTP requests are stateless. If you use the automatically generated `NextToken` value in your next `ListClusterJobsResult` call, your list of returned jobs will start from this point in the array. |

Errors: [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidResourceException`](shapes-1.md#invalidresourceexception)

### `ListClusters`

- Returns an array of `ClusterListEntry` objects of the specified length. Each `ClusterListEntry` object contains a cluster's state, a cluster's ID, and other important status information.
- HTTP: `POST /` with `X-Amz-Target: AWSIESnowballJobManagementService.ListClusters`
- CLI: `aws snowball list-clusters`
- boto3: `list_clusters` (client `snowball`)
- IAM actions: `snowball:ListClusters`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ClusterListEntries`, pageSize `MaxResults`

Request (`ListClustersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 0..100 | The number of `ClusterListEntry` objects to return. |
| `NextToken` | string | no | length 1..1024; pattern `.*` | HTTP requests are stateless. To identify what object comes "next" in the list of `ClusterListEntry` objects, you have the option of specifying `NextToken` as the starting point for your returned list. |

Response (`ListClustersResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ClusterListEntries` | list<[ClusterListEntry](shapes-1.md#clusterlistentry)> |  | Each `ClusterListEntry` object contains a cluster's state, a cluster's ID, and other important status information. |
| `NextToken` | string | length 1..1024; pattern `.*` | HTTP requests are stateless. If you use the automatically generated `NextToken` value in your next `ClusterListEntry` call, your list of returned clusters will start from this point in the array. |

Errors: [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception)

### `ListCompatibleImages`

- This action returns a list of the different Amazon EC2-compatible Amazon Machine Images (AMIs) that are owned by your Amazon Web Services accountthat would be supported for use on a Snow device. Currently, supported AMIs are based on the Amazon Linux-2, Ubuntu 20.04 LTS - Focal, or Ubuntu 22.04 LTS - Jammy images, available on the Amazon Web Services Marketplace. Ubuntu 16.04 LTS - Xenial (HVM) images are no longer supported in the Market, but still supported for use on devices through Amazon EC2 VM Import/Export and running locally in AMIs.
- HTTP: `POST /` with `X-Amz-Target: AWSIESnowballJobManagementService.ListCompatibleImages`
- CLI: `aws snowball list-compatible-images`
- boto3: `list_compatible_images` (client `snowball`)
- IAM actions: `snowball:ListCompatibleImages`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `CompatibleImages`, pageSize `MaxResults`

Request (`ListCompatibleImagesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 0..100 | The maximum number of results for the list of compatible images. Currently, a Snowball Edge device can store 10 AMIs. |
| `NextToken` | string | no | length 1..1024; pattern `.*` | HTTP requests are stateless. To identify what object comes "next" in the list of compatible images, you can specify a value for `NextToken` as the starting point for your list of returned images. |

Response (`ListCompatibleImagesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CompatibleImages` | list<[CompatibleImage](shapes-1.md#compatibleimage)> |  | A JSON-formatted object that describes a compatible AMI, including the ID and name for a Snow device AMI. |
| `NextToken` | string | length 1..1024; pattern `.*` | Because HTTP requests are stateless, this is the starting point for your next list of returned images. |

Errors: [`Ec2RequestFailedException`](shapes-1.md#ec2requestfailedexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception)

### `ListJobs`

- Returns an array of `JobListEntry` objects of the specified length. Each `JobListEntry` object contains a job's state, a job's ID, and a value that indicates whether the job is a job part, in the case of export jobs. Calling this API action in one of the US regions will return jobs from the list of all jobs associated with this account in all US regions.
- HTTP: `POST /` with `X-Amz-Target: AWSIESnowballJobManagementService.ListJobs`
- CLI: `aws snowball list-jobs`
- boto3: `list_jobs` (client `snowball`)
- IAM actions: `snowball:ListJobs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `JobListEntries`, pageSize `MaxResults`

Request (`ListJobsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 0..100 | The number of `JobListEntry` objects to return. |
| `NextToken` | string | no | length 1..1024; pattern `.*` | HTTP requests are stateless. To identify what object comes "next" in the list of `JobListEntry` objects, you have the option of specifying `NextToken` as the starting point for your returned list. |

Response (`ListJobsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobListEntries` | list<[JobListEntry](shapes-1.md#joblistentry)> |  | Each `JobListEntry` object contains a job's state, a job's ID, and a value that indicates whether the job is a job part, in the case of export jobs. |
| `NextToken` | string | length 1..1024; pattern `.*` | HTTP requests are stateless. If you use this automatically generated `NextToken` value in your next `ListJobs` call, your returned `JobListEntry` objects will start from this point in the array. |

Errors: [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception)

### `ListLongTermPricing`

- Lists all long-term pricing types.
- HTTP: `POST /` with `X-Amz-Target: AWSIESnowballJobManagementService.ListLongTermPricing`
- CLI: `aws snowball list-long-term-pricing`
- boto3: `list_long_term_pricing` (client `snowball`)
- IAM actions: `snowball:ListLongTermPricing`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `LongTermPricingEntries`, pageSize `MaxResults`

Request (`ListLongTermPricingRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 0..100 | The maximum number of `ListLongTermPricing` objects to return. |
| `NextToken` | string | no | length 1..1024; pattern `.*` | Because HTTP requests are stateless, this is the starting point for your next list of `ListLongTermPricing` to return. |

Response (`ListLongTermPricingResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LongTermPricingEntries` | list<[LongTermPricingListEntry](shapes-1.md#longtermpricinglistentry)> |  | Each `LongTermPricingEntry` object contains a status, ID, and other information about the `LongTermPricing` type. |
| `NextToken` | string | length 1..1024; pattern `.*` | Because HTTP requests are stateless, this is the starting point for your next list of returned `ListLongTermPricing` list. |

Errors: [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidResourceException`](shapes-1.md#invalidresourceexception)

### `ListPickupLocations`

- A list of locations from which the customer can choose to pickup a device.
- HTTP: `POST /` with `X-Amz-Target: AWSIESnowballJobManagementService.ListPickupLocations`
- CLI: `aws snowball list-pickup-locations`
- boto3: `list_pickup_locations` (client `snowball`)
- IAM actions: `snowball:ListPickupLocations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListPickupLocationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 0..100 | The maximum number of locations to list per page. |
| `NextToken` | string | no | length 1..1024; pattern `.*` | HTTP requests are stateless. To identify what object comes "next" in the list of `ListPickupLocationsRequest` objects, you have the option of specifying `NextToken` as the starting point for your returned list. |

Response (`ListPickupLocationsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Addresses` | list<[Address](shapes-1.md#address)> |  | Information about the address of pickup locations. |
| `NextToken` | string | length 1..1024; pattern `.*` | HTTP requests are stateless. To identify what object comes "next" in the list of `ListPickupLocationsResult` objects, you have the option of specifying `NextToken` as the starting point for your returned list. |

Errors: [`InvalidResourceException`](shapes-1.md#invalidresourceexception)

Example from the model (`smithy.api#examples` of `ListPickupLocations`, lines 4173-4191 of the model file, verbatim): To get a list of locations from which the customer can choose to pickup a device.

```json
          {
            "title": "To get a list of locations from which the customer can choose to pickup a device.",
            "documentation": "Returns a specified number of Address objects. Each Address is a pickup location address for Snow Family devices.",
            "output": {
              "Addresses": [
                {
                  "City": "Seattle",
                  "Name": "My Name",
                  "AddressId": "ADID1234ab12-3eec-4eb3-9be6-9374c10eb51b",
                  "Street1": "123 Main Street",
                  "Company": "My Company",
                  "PhoneNumber": "425-555-5555",
                  "Country": "US",
                  "PostalCode": "98101",
                  "StateOrProvince": "WA"
                }
              ]
            }
          }
```

### `ListServiceVersions`

- Lists all supported versions for Snow on-device services. Returns an array of `ServiceVersion` object containing the supported versions for a particular service.
- HTTP: `POST /` with `X-Amz-Target: AWSIESnowballJobManagementService.ListServiceVersions`
- CLI: `aws snowball list-service-versions`
- boto3: `list_service_versions` (client `snowball`)
- IAM actions: `snowball:ListServiceVersions`

Request (`ListServiceVersionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceName` | [ServiceName](shapes-1.md#servicename) | yes |  | The name of the service for which you're requesting supported versions. |
| `DependentServices` | list<[DependentService](shapes-1.md#dependentservice)> | no |  | A list of names and versions of dependant services of the requested service. |
| `MaxResults` | integer | no | range 0..100 | The maximum number of `ListServiceVersions` objects to return. |
| `NextToken` | string | no | length 1..1024; pattern `.*` | Because HTTP requests are stateless, this is the starting point for the next list of returned `ListServiceVersionsRequest` versions. |

Response (`ListServiceVersionsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ServiceVersions` | list<[ServiceVersion](shapes-1.md#serviceversion)> |  | A list of supported versions. |
| `ServiceName` | [ServiceName](shapes-1.md#servicename) |  | The name of the service for which the system provided supported versions. |
| `DependentServices` | list<[DependentService](shapes-1.md#dependentservice)> |  | A list of names and versions of dependant services of the service for which the system provided supported versions. |
| `NextToken` | string | length 1..1024; pattern `.*` | Because HTTP requests are stateless, this is the starting point of the next list of returned `ListServiceVersionsResult` results. |

Errors: [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidResourceException`](shapes-1.md#invalidresourceexception)

### `UpdateCluster`

- While a cluster's `ClusterState` value is in the `AwaitingQuorum` state, you can update some of the information associated with a cluster. Once the cluster changes to a different job state, usually 60 minutes after the cluster being created, this action is no longer available.
- HTTP: `POST /` with `X-Amz-Target: AWSIESnowballJobManagementService.UpdateCluster`
- CLI: `aws snowball update-cluster`
- boto3: `update_cluster` (client `snowball`)
- IAM actions: `snowball:UpdateCluster`, `iam:PassRole`

Request (`UpdateClusterRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterId` | string | yes | length 39..39; pattern `^CID[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The cluster ID of the cluster that you want to update, for example `CID123e4567-e89b-12d3-a456-426655440000`. |
| `RoleARN` | string | no | length 0..255; pattern `^arn:aws.*:iam::[0-9]{12}:role/` | The new role Amazon Resource Name (ARN) that you want to associate with this cluster. To create a role ARN, use the [CreateRole](https://docs.aws.amazon.com/IAM/latest/APIReference/API_CreateRole.html) API action in Identity and Access Management (IAM). |
| `Description` | string | no | length 1..1024; pattern `.*` | The updated description of this cluster. |
| `Resources` | [JobResource](shapes-1.md#jobresource) | no |  | The updated arrays of JobResource objects that can include updated S3Resource objects or LambdaResource objects. |
| `OnDeviceServiceConfiguration` | [OnDeviceServiceConfiguration](shapes-1.md#ondeviceserviceconfiguration) | no |  | Specifies the service or services on the Snow Family device that your transferred data will be exported from or imported into. Amazon Web Services Snow Family device clusters support Amazon S3 and NFS (Network File System). |
| `AddressId` | string | no | length 40..40; pattern `^ADID[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the updated Address object. |
| `ShippingOption` | [ShippingOption](shapes-1.md#shippingoption) | no |  | The updated shipping option value of this cluster's ShippingDetails object. |
| `Notification` | [Notification](shapes-1.md#notification) | no |  | The new or updated Notification object. |
| `ForwardingAddressId` | string | no | length 40..40; pattern `^ADID[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The updated ID for the forwarding address for a cluster. This field is not supported in most regions. |

Response (`UpdateClusterResult`):

(no members)

Errors: [`Ec2RequestFailedException`](shapes-1.md#ec2requestfailedexception), [`InvalidInputCombinationException`](shapes-1.md#invalidinputcombinationexception), [`InvalidJobStateException`](shapes-1.md#invalidjobstateexception), [`InvalidResourceException`](shapes-1.md#invalidresourceexception), [`KMSRequestFailedException`](shapes-1.md#kmsrequestfailedexception)

Example from the model (`smithy.api#examples` of `UpdateCluster`, lines 5216-5224 of the model file, verbatim): To update a cluster

```json
          {
            "title": "To update a cluster",
            "documentation": "This action allows you to update certain parameters for a cluster. Once the cluster changes to a different state, usually within 60 minutes of it being created, this action is no longer available.",
            "input": {
              "ClusterId": "CID123e4567-e89b-12d3-a456-426655440000",
              "Description": "updated-cluster-name",
              "AddressId": "ADID1234ab12-3eec-4eb3-9be6-9374c10eb51b"
            }
          }
```

### `UpdateJob`

- While a job's `JobState` value is `New`, you can update some of the information associated with a job. Once the job changes to a different job state, usually within 60 minutes of the job being created, this action is no longer available.
- HTTP: `POST /` with `X-Amz-Target: AWSIESnowballJobManagementService.UpdateJob`
- CLI: `aws snowball update-job`
- boto3: `update_job` (client `snowball`)
- IAM actions: `snowball:UpdateJob`, `iam:PassRole`

Request (`UpdateJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | yes | length 39..39; pattern `^(M\|J)ID[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The job ID of the job that you want to update, for example `JID123e4567-e89b-12d3-a456-426655440000`. |
| `RoleARN` | string | no | length 0..255; pattern `^arn:aws.*:iam::[0-9]{12}:role/` | The new role Amazon Resource Name (ARN) that you want to associate with this job. To create a role ARN, use the [CreateRole](https://docs.aws.amazon.com/IAM/latest/APIReference/API_CreateRole.html)Identity and Access Management (IAM) API action. |
| `Notification` | [Notification](shapes-1.md#notification) | no |  | The new or updated Notification object. |
| `Resources` | [JobResource](shapes-1.md#jobresource) | no |  | The updated `JobResource` object, or the updated JobResource object. |
| `OnDeviceServiceConfiguration` | [OnDeviceServiceConfiguration](shapes-1.md#ondeviceserviceconfiguration) | no |  | Specifies the service or services on the Snow Family device that your transferred data will be exported from or imported into. Amazon Web Services Snow Family supports Amazon S3 and NFS (Network File System) and the Amazon Web Services Storage Gateway service Tape Gateway type. |
| `AddressId` | string | no | length 40..40; pattern `^ADID[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the updated Address object. |
| `ShippingOption` | [ShippingOption](shapes-1.md#shippingoption) | no |  | The updated shipping option value of this job's ShippingDetails object. |
| `Description` | string | no | length 1..1024; pattern `.*` | The updated description of this job's JobMetadata object. |
| `SnowballCapacityPreference` | [SnowballCapacity](shapes-1.md#snowballcapacity) | no |  | The updated `SnowballCapacityPreference` of this job's JobMetadata object. The 50 TB Snowballs are only available in the US regions.<br>For more information, see "https://docs.aws.amazon.com/snowball/latest/snowcone-guide/snow-device-types.html" (Snow Family Devices and Capacity) in the Snowcone User Guide or "https://docs.aws.amazon.com/snowball/latest/developer-guide/snow-device-types.html" (Snow Family Devices and Capacity) in the Snowcone User Guide. |
| `ForwardingAddressId` | string | no | length 40..40; pattern `^ADID[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The updated ID for the forwarding address for a job. This field is not supported in most regions. |
| `PickupDetails` | [PickupDetails](shapes-1.md#pickupdetails) | no |  |  |

Response (`UpdateJobResult`):

(no members)

Errors: [`ClusterLimitExceededException`](shapes-1.md#clusterlimitexceededexception), [`Ec2RequestFailedException`](shapes-1.md#ec2requestfailedexception), [`InvalidInputCombinationException`](shapes-1.md#invalidinputcombinationexception), [`InvalidJobStateException`](shapes-1.md#invalidjobstateexception), [`InvalidResourceException`](shapes-1.md#invalidresourceexception), [`KMSRequestFailedException`](shapes-1.md#kmsrequestfailedexception)

Example from the model (`smithy.api#examples` of `UpdateJob`, lines 5329-5339 of the model file, verbatim): To update a job

```json
          {
            "title": "To update a job",
            "documentation": "This action allows you to update certain parameters for a job. Once the job changes to a different job state, usually within 60 minutes of the job being created, this action is no longer available.",
            "input": {
              "JobId": "JID123e4567-e89b-12d3-a456-426655440000",
              "AddressId": "ADID1234ab12-3eec-4eb3-9be6-9374c10eb51b",
              "ShippingOption": "NEXT_DAY",
              "Description": "updated-job-name",
              "SnowballCapacityPreference": "T100"
            }
          }
```

### `UpdateJobShipmentState`

- Updates the state when a shipment state changes to a different state.
- HTTP: `POST /` with `X-Amz-Target: AWSIESnowballJobManagementService.UpdateJobShipmentState`
- CLI: `aws snowball update-job-shipment-state`
- boto3: `update_job_shipment_state` (client `snowball`)
- IAM actions: `snowball:UpdateJobShipmentState`

Request (`UpdateJobShipmentStateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | yes | length 39..39; pattern `^(M\|J)ID[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The job ID of the job whose shipment date you want to update, for example `JID123e4567-e89b-12d3-a456-426655440000`. |
| `ShipmentState` | [ShipmentState](shapes-1.md#shipmentstate) | yes |  | The state of a device when it is being shipped.<br>Set to `RECEIVED` when the device arrives at your location.<br>Set to `RETURNED` when you have returned the device to Amazon Web Services. |

Response (`UpdateJobShipmentStateResult`):

(no members)

Errors: [`InvalidJobStateException`](shapes-1.md#invalidjobstateexception), [`InvalidResourceException`](shapes-1.md#invalidresourceexception)

### `UpdateLongTermPricing`

- Updates the long-term pricing type.
- HTTP: `POST /` with `X-Amz-Target: AWSIESnowballJobManagementService.UpdateLongTermPricing`
- CLI: `aws snowball update-long-term-pricing`
- boto3: `update_long_term_pricing` (client `snowball`)
- IAM actions: `snowball:UpdateLongTermPricing`

Request (`UpdateLongTermPricingRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LongTermPricingId` | string | yes | length 41..41; pattern `^LTPID[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the long-term pricing type for the device. |
| `ReplacementJob` | string | no | length 39..39; pattern `^(M\|J)ID[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | Specifies that a device that is ordered with long-term pricing should be replaced with a new device. |
| `IsLongTermPricingAutoRenew` | boolean | no |  | If set to `true`, specifies that the current long-term pricing type for the device should be automatically renewed before the long-term pricing contract expires. |

Response (`UpdateLongTermPricingResult`):

(no members)

Errors: [`InvalidResourceException`](shapes-1.md#invalidresourceexception)

## Notes

- Examples: the `smithy.api#examples` of `GetJobManifest` and `GetJobUnlockCode` on this page are transcribed verbatim from the model and say "The credentials of a given job, including its manifest file and unlock code, expire 90 days after the job is created." and "A particular UnlockCode value can be accessed for up to 90 days after the associated job has been created." The operation descriptions on this page and the AWS Snowball Edge API Reference pages "GetJobManifest" (https://docs.aws.amazon.com/snowball/latest/api-reference/API_GetJobManifest.html, retrieved 2026-12-18) and "GetJobUnlockCode" (https://docs.aws.amazon.com/snowball/latest/api-reference/API_GetJobUnlockCode.html, retrieved 2026-12-18) state "The credentials of a given job, including its manifest file and unlock code, expire 360 days after the job is created." and "A particular `UnlockCode` value can be accessed for up to 360 days after the associated job has been created."
- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/snowball/service/2016-06-30/snowball-2016-06-30.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_snowball.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/snowball/2016-06-30/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/snowball/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
