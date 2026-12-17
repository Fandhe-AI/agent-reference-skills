---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/snowball/service/2016-06-30/snowball-2016-06-30.json
---

# Amazon Import/Export Snowball data types (snowball)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `snowball`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/snowball/service/2016-06-30/snowball-2016-06-30.json#L5071-L5081 (shape `StorageUnit`, lines 5071-5081 of the model file, verbatim):

```json
    "com.amazonaws.snowball#StorageUnit": {
      "type": "enum",
      "members": {
        "TB": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "TB"
          }
        }
      }
    },
```

## Options / Props

### Address

- Kind: structure
- The address that you want the Snow device(s) associated with a specific job to be shipped to. Addresses are validated at the time of creation. The address you provide must be located within the serviceable area of your region. Although no individual elements of the `Address` are required, if the address is invalid or unsupported, then an exception is thrown.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AddressId` | string | no | length 40..40; pattern `^ADID[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID for an address. |
| `Name` | string | no | length 1..1024; pattern `.*` | The name of a person to receive a Snow device at an address. |
| `Company` | string | no | length 1..1024; pattern `.*` | The name of the company to receive a Snow device at an address. |
| `Street1` | string | no | length 1..1024; pattern `.*` | The first line in a street address that a Snow device is to be delivered to. |
| `Street2` | string | no | length 1..1024; pattern `.*` | The second line in a street address that a Snow device is to be delivered to. |
| `Street3` | string | no | length 1..1024; pattern `.*` | The third line in a street address that a Snow device is to be delivered to. |
| `City` | string | no | length 1..1024; pattern `.*` | The city in an address that a Snow device is to be delivered to. |
| `StateOrProvince` | string | no | length 1..1024; pattern `.*` | The state or province in an address that a Snow device is to be delivered to. |
| `PrefectureOrDistrict` | string | no | length 1..1024; pattern `.*` | This field is no longer used and the value is ignored. |
| `Landmark` | string | no | length 1..1024; pattern `.*` | This field is no longer used and the value is ignored. |
| `Country` | string | no | length 1..1024; pattern `.*` | The country in an address that a Snow device is to be delivered to. |
| `PostalCode` | string | no | length 1..1024; pattern `.*` | The postal code in an address that a Snow device is to be delivered to. |
| `PhoneNumber` | string | no | length 1..1024; pattern `.*` | The phone number associated with an address that a Snow device is to be delivered to. |
| `IsRestricted` | boolean | no | model default `false` | If the address you are creating is a primary address, then set this option to true. This field is not supported in most regions. |
| `Type` | [AddressType](shapes-1.md#addresstype) | no |  | Differentiates between delivery address and pickup address in the customer account. Provided at job creation. |

### AddressType

- Kind: enum

| Value | Description |
|---|---|
| `CUST_PICKUP` |  |
| `AWS_SHIP` |  |

### ClusterLimitExceededException

- Kind: structure (error, client)
- Job creation failed. Currently, clusters support five nodes. If you have fewer than five nodes for your cluster and you have more nodes to create for this cluster, try again and create jobs until your cluster has exactly five nodes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..1024; pattern `.*` |  |

### ClusterListEntry

- Kind: structure
- Contains a cluster's state, a cluster's ID, and other important information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterId` | string | no | length 1..1024; pattern `.*` | The 39-character ID for the cluster that you want to list, for example `CID123e4567-e89b-12d3-a456-426655440000`. |
| `ClusterState` | [ClusterState](shapes-1.md#clusterstate) | no |  | The current state of this cluster. For information about the state of a specific node, see JobListEntry$JobState. |
| `CreationDate` | timestamp | no |  | The creation date for this cluster. |
| `Description` | string | no | length 1..1024; pattern `.*` | Defines an optional description of the cluster, for example `Environmental Data Cluster-01`. |

### ClusterMetadata

- Kind: structure
- Contains metadata about a specific cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterId` | string | no | length 1..1024; pattern `.*` | The automatically generated ID for a cluster. |
| `Description` | string | no | length 1..1024; pattern `.*` | The optional description of the cluster. |
| `KmsKeyARN` | string | no | length 0..255; pattern `^arn:aws.*:kms:.*:[0-9]{12}:key/` | The `KmsKeyARN` Amazon Resource Name (ARN) associated with this cluster. This ARN was created using the [CreateKey](https://docs.aws.amazon.com/kms/latest/APIReference/API_CreateKey.html) API action in Key Management Service (KMS. |
| `RoleARN` | string | no | length 0..255; pattern `^arn:aws.*:iam::[0-9]{12}:role/` | The role ARN associated with this cluster. This ARN was created using the [CreateRole](https://docs.aws.amazon.com/IAM/latest/APIReference/API_CreateRole.html) API action in Identity and Access Management (IAM). |
| `ClusterState` | [ClusterState](shapes-1.md#clusterstate) | no |  | The current status of the cluster. |
| `JobType` | [JobType](shapes-1.md#jobtype) | no |  | The type of job for this cluster. Currently, the only job type supported for clusters is `LOCAL_USE`. |
| `SnowballType` | [SnowballType](shapes-1.md#snowballtype) | no |  | The type of Snowball Edge device to use for this cluster.<br>Note:<br>For cluster jobs, Amazon Web Services Snow Family currently supports only the `EDGE` device type. |
| `CreationDate` | timestamp | no |  | The creation date for this cluster. |
| `Resources` | [JobResource](shapes-1.md#jobresource) | no |  | The arrays of JobResource objects that can include updated S3Resource objects or LambdaResource objects. |
| `AddressId` | string | no | length 40..40; pattern `^ADID[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The automatically generated ID for a specific address. |
| `ShippingOption` | [ShippingOption](shapes-1.md#shippingoption) | no |  | The shipping speed for each node in this cluster. This speed doesn't dictate how soon you'll get each device, rather it represents how quickly each device moves to its destination while in transit. Regional shipping speeds are as follows:<br>- In Australia, you have access to express shipping. Typically, devices shipped express are delivered in about a day.<br>- In the European Union (EU), you have access to express shipping. Typically, Snow devices shipped express are delivered in about a day. In addition, most countries in the EU have access to standard shipping, which typically takes less than a week, one way.<br>- In India, Snow devices are delivered in one to seven days.<br>- In the US, you have access to one-day shipping and two-day shipping. |
| `Notification` | [Notification](shapes-1.md#notification) | no |  | The Amazon Simple Notification Service (Amazon SNS) notification settings for this cluster. |
| `ForwardingAddressId` | string | no | length 40..40; pattern `^ADID[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the address that you want a cluster shipped to, after it will be shipped to its primary address. This field is not supported in most regions. |
| `TaxDocuments` | [TaxDocuments](shapes-1.md#taxdocuments) | no |  | The tax documents required in your Amazon Web Services Region. |
| `OnDeviceServiceConfiguration` | [OnDeviceServiceConfiguration](shapes-1.md#ondeviceserviceconfiguration) | no |  | Represents metadata and configuration settings for services on an Amazon Web Services Snow Family device. |

### ClusterState

- Kind: enum

| Value | Description |
|---|---|
| `AwaitingQuorum` |  |
| `Pending` |  |
| `InUse` |  |
| `Complete` |  |
| `Cancelled` |  |

### CompatibleImage

- Kind: structure
- A JSON-formatted object that describes a compatible Amazon Machine Image (AMI), including the ID and name for a Snow device AMI. This AMI is compatible with the device's physical hardware requirements, and it should be able to be run in an SBE1 instance on the device.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AmiId` | string | no | length 1..1024; pattern `.*` | The unique identifier for an individual Snow device AMI. |
| `Name` | string | no | length 1..1024; pattern `.*` | The optional name of a compatible image. |

### ConflictException

- Kind: structure (error, client)
- You get this exception when you call `CreateReturnShippingLabel` more than once when other requests are not completed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConflictResource` | string | no | length 1..1024; pattern `.*` | You get this resource when you call `CreateReturnShippingLabel` more than once when other requests are not completed. . |
| `Message` | string | no | length 1..1024; pattern `.*` |  |

### DataTransfer

- Kind: structure
- Defines the real-time status of a Snow device's data transfer while the device is at Amazon Web Services. This data is only available while a job has a `JobState` value of `InProgress`, for both import and export jobs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BytesTransferred` | long | no | model default `0` | The number of bytes transferred between a Snow device and Amazon S3. |
| `ObjectsTransferred` | long | no | model default `0` | The number of objects transferred between a Snow device and Amazon S3. |
| `TotalBytes` | long | no | model default `0` | The total bytes of data for a transfer between a Snow device and Amazon S3. This value is set to 0 (zero) until all the keys that will be transferred have been listed. |
| `TotalObjects` | long | no | model default `0` | The total number of objects for a transfer between a Snow device and Amazon S3. This value is set to 0 (zero) until all the keys that will be transferred have been listed. |

### DependentService

- Kind: structure
- The name and version of the service dependant on the requested service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceName` | [ServiceName](shapes-1.md#servicename) | no |  | The name of the dependent service. |
| `ServiceVersion` | [ServiceVersion](shapes-1.md#serviceversion) | no |  | The version of the dependent service. |

### DeviceConfiguration

- Kind: structure
- The container for `SnowconeDeviceConfiguration`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnowconeDeviceConfiguration` | [SnowconeDeviceConfiguration](shapes-1.md#snowconedeviceconfiguration) | no |  | Returns information about the device configuration for an Snowball Edge job. |

### DeviceServiceName

- Kind: enum

| Value | Description |
|---|---|
| `NFS_ON_DEVICE_SERVICE` |  |
| `S3_ON_DEVICE_SERVICE` |  |

### EKSOnDeviceServiceConfiguration

- Kind: structure
- An object representing the metadata and configuration settings of EKS Anywhere on the Snow Family device.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KubernetesVersion` | string | no | length 1..1024; pattern `.*` | The Kubernetes version for EKS Anywhere on the Snow Family device. |
| `EKSAnywhereVersion` | string | no | length 1..1024; pattern `.*` | The optional version of EKS Anywhere on the Snow Family device. |

### Ec2AmiResource

- Kind: structure
- A JSON-formatted object that contains the IDs for an Amazon Machine Image (AMI), including the Amazon EC2-compatible AMI ID and the Snow device AMI ID. Each AMI has these two IDs to simplify identifying the AMI in both the Amazon Web Services Cloud and on the device.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AmiId` | string | yes | length 12..21; pattern `^(ami-[0-9a-f]{8})\|(ami-[0-9a-f]{17})$` | The ID of the AMI in Amazon EC2. |
| `SnowballAmiId` | string | no | length 1..1024; pattern `.*` | The ID of the AMI on the Snow device. |

### Ec2RequestFailedException

- Kind: structure (error, client)
- Your user lacks the necessary Amazon EC2 permissions to perform the attempted action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..1024; pattern `.*` |  |

### EventTriggerDefinition

- Kind: structure
- The container for the EventTriggerDefinition$EventResourceARN.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventResourceARN` | string | no | length 0..255; pattern `^arn:aws.*:*$` | The Amazon Resource Name (ARN) for any local Amazon S3 resource that is an Lambda function's event trigger associated with this job. |

### INDTaxDocuments

- Kind: structure
- The tax documents required in Amazon Web Services Region in India.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GSTIN` | string | no | length 15..15; pattern `^\d{2}[A-Z]{5}\d{4}[A-Z]{1}[A-Z\d]{1}[Z]{1}[A-Z\d]{1}$` | The Goods and Services Tax (GST) documents required in Amazon Web Services Region in India. |

### ImpactLevel

- Kind: enum

| Value | Description |
|---|---|
| `IL2` |  |
| `IL4` |  |
| `IL5` |  |
| `IL6` |  |
| `IL99` |  |

### InvalidAddressException

- Kind: structure (error, client)
- The address provided was invalid. Check the address with your region's carrier, and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..1024; pattern `.*` |  |

### InvalidInputCombinationException

- Kind: structure (error, client)
- Job or cluster creation failed. One or more inputs were invalid. Confirm that the CreateClusterRequest$SnowballType value supports your CreateJobRequest$JobType, and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..1024; pattern `.*` |  |

### InvalidJobStateException

- Kind: structure (error, client)
- The action can't be performed because the job's current state doesn't allow that action to be performed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..1024; pattern `.*` |  |

### InvalidNextTokenException

- Kind: structure (error, client)
- The `NextToken` string was altered unexpectedly, and the operation has stopped. Run the operation without changing the `NextToken` string, and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..1024; pattern `.*` |  |

### InvalidResourceException

- Kind: structure (error, client)
- The specified resource can't be found. Check the information you provided in your last request, and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..1024; pattern `.*` |  |
| `ResourceType` | string | no | length 1..1024; pattern `.*` | The provided resource value is invalid. |

### JobListEntry

- Kind: structure
- Each `JobListEntry` object contains a job's state, a job's ID, and a value that indicates whether the job is a job part, in the case of an export job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | no | length 1..1024; pattern `.*` | The automatically generated ID for a job, for example `JID123e4567-e89b-12d3-a456-426655440000`. |
| `JobState` | [JobState](shapes-1.md#jobstate) | no |  | The current state of this job. |
| `IsMaster` | boolean | no | model default `false` | A value that indicates that this job is a main job. A main job represents a successful request to create an export job. Main jobs aren't associated with any Snowballs. Instead, each main job will have at least one job part, and each job part is associated with a Snowball. It might take some time before the job parts associated with a particular main job are listed, because they are created after the main job is created. |
| `JobType` | [JobType](shapes-1.md#jobtype) | no |  | The type of job. |
| `SnowballType` | [SnowballType](shapes-1.md#snowballtype) | no |  | The type of device used with this job. |
| `CreationDate` | timestamp | no |  | The creation date for this job. |
| `Description` | string | no | length 1..1024; pattern `.*` | The optional description of this specific job, for example `Important Photos 2016-08-11`. |

### JobLogs

- Kind: structure
- Contains job logs. Whenever a Snow device is used to import data into or export data out of Amazon S3, you'll have the option of downloading a PDF job report. Job logs are returned as a part of the response syntax of the `DescribeJob` action in the `JobMetadata` data type. The job logs can be accessed for up to 60 minutes after this request has been made. To access any of the job logs after 60 minutes have passed, you'll have to make another call to the `DescribeJob` action.<br>For import jobs, the PDF job report becomes available at the end of the import process. For export jobs, your job report typically becomes available while the Snow device for your job part is being delivered to you.<br>The job report provides you insight into the state of your Amazon S3 data transfer. The report includes details about your job or job part for your records.<br>For deeper visibility into the status of your transferred objects, you can look at the two associated logs: a success log and a failure log. The logs are saved in comma-separated value (CSV) format, and the name of each log includes the ID of the job or job part that the log describes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobCompletionReportURI` | string | no | length 1..1024; pattern `.*` | A link to an Amazon S3 presigned URL where the job completion report is located. |
| `JobSuccessLogURI` | string | no | length 1..1024; pattern `.*` | A link to an Amazon S3 presigned URL where the job success log is located. |
| `JobFailureLogURI` | string | no | length 1..1024; pattern `.*` | A link to an Amazon S3 presigned URL where the job failure log is located. |

### JobMetadata

- Kind: structure
- Contains information about a specific job including shipping information, job status, and other important metadata. This information is returned as a part of the response syntax of the `DescribeJob` action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | no | length 1..1024; pattern `.*` | The automatically generated ID for a job, for example `JID123e4567-e89b-12d3-a456-426655440000`. |
| `JobState` | [JobState](shapes-1.md#jobstate) | no |  | The current status of the jobs. |
| `JobType` | [JobType](shapes-1.md#jobtype) | no |  | The type of job. |
| `SnowballType` | [SnowballType](shapes-1.md#snowballtype) | no |  | The type of device used with this job. |
| `CreationDate` | timestamp | no |  | The creation date for this job. |
| `Resources` | [JobResource](shapes-1.md#jobresource) | no |  | An array of `S3Resource` objects. Each `S3Resource` object represents an Amazon S3 bucket that your transferred data will be exported from or imported into. |
| `Description` | string | no | length 1..1024; pattern `.*` | The description of the job, provided at job creation. |
| `KmsKeyARN` | string | no | length 0..255; pattern `^arn:aws.*:kms:.*:[0-9]{12}:key/` | The Amazon Resource Name (ARN) for the Key Management Service (KMS) key associated with this job. This ARN was created using the [CreateKey](https://docs.aws.amazon.com/kms/latest/APIReference/API_CreateKey.html) API action in KMS. |
| `RoleARN` | string | no | length 0..255; pattern `^arn:aws.*:iam::[0-9]{12}:role/` | The role ARN associated with this job. This ARN was created using the [CreateRole](https://docs.aws.amazon.com/IAM/latest/APIReference/API_CreateRole.html) API action in Identity and Access Management. |
| `AddressId` | string | no | length 40..40; pattern `^ADID[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID for the address that you want the Snow device shipped to. |
| `ShippingDetails` | [ShippingDetails](shapes-1.md#shippingdetails) | no |  | A job's shipping information, including inbound and outbound tracking numbers and shipping speed options. |
| `SnowballCapacityPreference` | [SnowballCapacity](shapes-1.md#snowballcapacity) | no |  | The Snow device capacity preference for this job, specified at job creation. In US regions, you can choose between 50 TB and 80 TB Snowballs. All other regions use 80 TB capacity Snowballs.<br>For more information, see "https://docs.aws.amazon.com/snowball/latest/snowcone-guide/snow-device-types.html" (Snow Family Devices and Capacity) in the Snowcone User Guide or "https://docs.aws.amazon.com/snowball/latest/developer-guide/snow-device-types.html" (Snow Family Devices and Capacity) in the Snowcone User Guide. |
| `Notification` | [Notification](shapes-1.md#notification) | no |  | The Amazon Simple Notification Service (Amazon SNS) notification settings associated with a specific job. The `Notification` object is returned as a part of the response syntax of the `DescribeJob` action in the `JobMetadata` data type. |
| `DataTransferProgress` | [DataTransfer](shapes-1.md#datatransfer) | no |  | A value that defines the real-time status of a Snow device's data transfer while the device is at Amazon Web Services. This data is only available while a job has a `JobState` value of `InProgress`, for both import and export jobs. |
| `JobLogInfo` | [JobLogs](shapes-1.md#joblogs) | no |  | Links to Amazon S3 presigned URLs for the job report and logs. For import jobs, the PDF job report becomes available at the end of the import process. For export jobs, your job report typically becomes available while the Snow device for your job part is being delivered to you. |
| `ClusterId` | string | no | length 1..1024; pattern `.*` | The 39-character ID for the cluster, for example `CID123e4567-e89b-12d3-a456-426655440000`. |
| `ForwardingAddressId` | string | no | length 40..40; pattern `^ADID[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the address that you want a job shipped to, after it will be shipped to its primary address. This field is not supported in most regions. |
| `TaxDocuments` | [TaxDocuments](shapes-1.md#taxdocuments) | no |  | The metadata associated with the tax documents required in your Amazon Web Services Region. |
| `DeviceConfiguration` | [DeviceConfiguration](shapes-1.md#deviceconfiguration) | no |  |  |
| `RemoteManagement` | [RemoteManagement](shapes-1.md#remotemanagement) | no |  | Allows you to securely operate and manage Snowcone devices remotely from outside of your internal network. When set to `INSTALLED_AUTOSTART`, remote management will automatically be available when the device arrives at your location. Otherwise, you need to use the Snowball Client to manage the device. |
| `LongTermPricingId` | string | no | length 41..41; pattern `^LTPID[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the long-term pricing type for the device. |
| `OnDeviceServiceConfiguration` | [OnDeviceServiceConfiguration](shapes-1.md#ondeviceserviceconfiguration) | no |  | Represents metadata and configuration settings for services on an Amazon Web Services Snow Family device. |
| `ImpactLevel` | [ImpactLevel](shapes-1.md#impactlevel) | no |  | The highest impact level of data that will be stored or processed on the device, provided at job creation. |
| `PickupDetails` | [PickupDetails](shapes-1.md#pickupdetails) | no |  | Information identifying the person picking up the device. |
| `SnowballId` | string | no | length 1..1024; pattern `.*` | Unique ID associated with a device. |

### JobResource

- Kind: structure
- Contains an array of Amazon Web Services resource objects. Each object represents an Amazon S3 bucket, an Lambda function, or an Amazon Machine Image (AMI) based on Amazon EC2 that is associated with a particular job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Resources` | list<[S3Resource](shapes-1.md#s3resource)> | no |  | An array of `S3Resource` objects. |
| `LambdaResources` | list<[LambdaResource](shapes-1.md#lambdaresource)> | no |  | The Python-language Lambda functions for this job. |
| `Ec2AmiResources` | list<[Ec2AmiResource](shapes-1.md#ec2amiresource)> | no |  | The Amazon Machine Images (AMIs) associated with this job. |

### JobState

- Kind: enum

| Value | Description |
|---|---|
| `New` |  |
| `PreparingAppliance` |  |
| `PreparingShipment` |  |
| `InTransitToCustomer` |  |
| `WithCustomer` |  |
| `InTransitToAWS` |  |
| `WithAWSSortingFacility` |  |
| `WithAWS` |  |
| `InProgress` |  |
| `Complete` |  |
| `Cancelled` |  |
| `Listing` |  |
| `Pending` |  |

### JobType

- Kind: enum

| Value | Description |
|---|---|
| `IMPORT` |  |
| `EXPORT` |  |
| `LOCAL_USE` |  |

### KMSRequestFailedException

- Kind: structure (error, client)
- The provided Key Management Service key lacks the permissions to perform the specified CreateJob or UpdateJob action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..1024; pattern `.*` |  |

### KeyRange

- Kind: structure
- Contains a key range. For export jobs, a `S3Resource` object can have an optional `KeyRange` value. The length of the range is defined at job creation, and has either an inclusive `BeginMarker`, an inclusive `EndMarker`, or both. Ranges are UTF-8 binary sorted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BeginMarker` | string | no | length 1..1024; pattern `.*` | The key that starts an optional key range for an export job. Ranges are inclusive and UTF-8 binary sorted. |
| `EndMarker` | string | no | length 1..1024; pattern `.*` | The key that ends an optional key range for an export job. Ranges are inclusive and UTF-8 binary sorted. |

### LambdaResource

- Kind: structure
- Identifies

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LambdaArn` | string | no | length 0..255; pattern `^arn:aws.*:*$` | An Amazon Resource Name (ARN) that represents an Lambda function to be triggered by PUT object actions on the associated local Amazon S3 resource. |
| `EventTriggers` | list<[EventTriggerDefinition](shapes-1.md#eventtriggerdefinition)> | no |  | The array of ARNs for S3Resource objects to trigger the LambdaResource objects associated with this job. |

### LongTermPricingListEntry

- Kind: structure
- Each `LongTermPricingListEntry` object contains information about a long-term pricing type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LongTermPricingId` | string | no | length 41..41; pattern `^LTPID[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the long-term pricing type for the device. |
| `LongTermPricingEndDate` | timestamp | no |  | The end date the long-term pricing contract. |
| `LongTermPricingStartDate` | timestamp | no |  | The start date of the long-term pricing contract. |
| `LongTermPricingType` | [LongTermPricingType](shapes-1.md#longtermpricingtype) | no |  | The type of long-term pricing that was selected for the device. |
| `CurrentActiveJob` | string | no | length 39..39; pattern `^(M\|J)ID[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The current active jobs on the device the long-term pricing type. |
| `ReplacementJob` | string | no | length 39..39; pattern `^(M\|J)ID[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | A new device that replaces a device that is ordered with long-term pricing. |
| `IsLongTermPricingAutoRenew` | boolean | no |  | If set to `true`, specifies that the current long-term pricing type for the device should be automatically renewed before the long-term pricing contract expires. |
| `LongTermPricingStatus` | string | no | length 1..1024; pattern `.*` | The status of the long-term pricing type. |
| `SnowballType` | [SnowballType](shapes-1.md#snowballtype) | no |  | The type of Snow Family devices associated with this long-term pricing job. |
| `JobIds` | list<string> | no |  | The IDs of the jobs that are associated with a long-term pricing type. |

### LongTermPricingType

- Kind: enum

| Value | Description |
|---|---|
| `OneYear` |  |
| `ThreeYear` |  |
| `OneMonth` |  |

### NFSOnDeviceServiceConfiguration

- Kind: structure
- An object that represents the metadata and configuration settings for the NFS (Network File System) service on an Amazon Web Services Snow Family device.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StorageLimit` | integer | no | range 0..; model default `0` | The maximum NFS storage for one Snow Family device. |
| `StorageUnit` | [StorageUnit](shapes-1.md#storageunit) | no |  | The scale unit of the NFS storage on the device.<br>Valid values: TB. |

### Notification

- Kind: structure
- The Amazon Simple Notification Service (Amazon SNS) notification settings associated with a specific job. The `Notification` object is returned as a part of the response syntax of the `DescribeJob` action in the `JobMetadata` data type.<br>When the notification settings are defined during job creation, you can choose to notify based on a specific set of job states using the `JobStatesToNotify` array of strings, or you can specify that you want to have Amazon SNS notifications sent out for all job states with `NotifyAll` set to true.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnsTopicARN` | string | no | length 0..255; pattern `^arn:aws.*:sns:.*:[0-9]{12}:` | The new SNS `TopicArn` that you want to associate with this job. You can create Amazon Resource Names (ARNs) for topics by using the [CreateTopic](https://docs.aws.amazon.com/sns/latest/api/API_CreateTopic.html) Amazon SNS API action.<br>You can subscribe email addresses to an Amazon SNS topic through the Amazon Web Services Management Console, or by using the [Subscribe](https://docs.aws.amazon.com/sns/latest/api/API_Subscribe.html) Amazon Simple Notification Service (Amazon SNS) API action. |
| `JobStatesToNotify` | list<[JobState](shapes-1.md#jobstate)> | no |  | The list of job states that will trigger a notification for this job. |
| `NotifyAll` | boolean | no | model default `false` | Any change in job state will trigger a notification for this job. |
| `DevicePickupSnsTopicARN` | string | no | length 0..255; pattern `^arn:aws.*:sns:.*:[0-9]{12}:` | Used to send SNS notifications for the person picking up the device (identified during job creation). |

### OnDeviceServiceConfiguration

- Kind: structure
- An object that represents the metadata and configuration settings for services on an Amazon Web Services Snow Family device.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NFSOnDeviceService` | [NFSOnDeviceServiceConfiguration](shapes-1.md#nfsondeviceserviceconfiguration) | no |  | Represents the NFS (Network File System) service on a Snow Family device. |
| `TGWOnDeviceService` | [TGWOnDeviceServiceConfiguration](shapes-1.md#tgwondeviceserviceconfiguration) | no |  | Represents the Storage Gateway service Tape Gateway type on a Snow Family device. |
| `EKSOnDeviceService` | [EKSOnDeviceServiceConfiguration](shapes-1.md#eksondeviceserviceconfiguration) | no |  | The configuration of EKS Anywhere on the Snow Family device. |
| `S3OnDeviceService` | [S3OnDeviceServiceConfiguration](shapes-1.md#s3ondeviceserviceconfiguration) | no |  | Configuration for Amazon S3 compatible storage on Snow family devices. |

### PickupDetails

- Kind: structure
- Information identifying the person picking up the device.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..1024; pattern `.*` | The name of the person picking up the device. |
| `PhoneNumber` | string | no | length 7..30; pattern `^\s*(?:\+?(\d{1,3}))?[-. (]*(\d{3})[-. )]*(\d{3})[-. ]*(\d{4})(?: *x(\d+))?\s*$`; sensitive | The phone number of the person picking up the device. |
| `Email` | string | no | length 3..320; pattern `^(?=.{3,100}$).+@.+[.].+$`; sensitive | The email address of the person picking up the device. |
| `IdentificationNumber` | string | no | length 1..1024; pattern `.*` | The number on the credential identifying the person picking up the device. |
| `IdentificationExpirationDate` | timestamp | no |  | Expiration date of the credential identifying the person picking up the device. |
| `IdentificationIssuingOrg` | string | no | length 1..1024; pattern `.*` | Organization that issued the credential identifying the person picking up the device. |
| `DevicePickupId` | string | no | length 40..40; pattern `^DPID[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID for a device that will be picked up. |

### RemoteManagement

- Kind: enum

| Value | Description |
|---|---|
| `INSTALLED_ONLY` |  |
| `INSTALLED_AUTOSTART` |  |
| `NOT_INSTALLED` |  |

### ReturnShippingLabelAlreadyExistsException

- Kind: structure (error, client)
- You get this exception if you call `CreateReturnShippingLabel` and a valid return shipping label already exists. In this case, use `DescribeReturnShippingLabel` to get the URL.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..1024; pattern `.*` |  |

### S3OnDeviceServiceConfiguration

- Kind: structure
- Amazon S3 compatible storage on Snow family devices configuration items.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StorageLimit` | double | no | range 0.0.. | If the specified storage limit value matches storage limit of one of the defined configurations, that configuration will be used. If the specified storage limit value does not match any defined configuration, the request will fail. If more than one configuration has the same storage limit as specified, the other input need to be provided. |
| `StorageUnit` | [StorageUnit](shapes-1.md#storageunit) | no |  | Storage unit. Currently the only supported unit is TB. |
| `ServiceSize` | integer | no | range 3..16 | Applicable when creating a cluster. Specifies how many nodes are needed for Amazon S3 compatible storage on Snow family devices. If specified, the other input can be omitted. |
| `FaultTolerance` | integer | no | range 1..4 | >Fault tolerance level of the cluster. This indicates the number of nodes that can go down without degrading the performance of the cluster. This additional input helps when the specified `StorageLimit` matches more than one Amazon S3 compatible storage on Snow family devices service configuration. |

### S3Resource

- Kind: structure
- Each `S3Resource` object represents an Amazon S3 bucket that your transferred data will be exported from or imported into. For export jobs, this object can have an optional `KeyRange` value. The length of the range is defined at job creation, and has either an inclusive `BeginMarker`, an inclusive `EndMarker`, or both. Ranges are UTF-8 binary sorted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BucketArn` | string | no | length 0..255; pattern `^arn:aws.*:*$` | The Amazon Resource Name (ARN) of an Amazon S3 bucket. |
| `KeyRange` | [KeyRange](shapes-1.md#keyrange) | no |  | For export jobs, you can provide an optional `KeyRange` within a specific Amazon S3 bucket. The length of the range is defined at job creation, and has either an inclusive `BeginMarker`, an inclusive `EndMarker`, or both. Ranges are UTF-8 binary sorted. |
| `TargetOnDeviceServices` | list<[TargetOnDeviceService](shapes-1.md#targetondeviceservice)> | no |  | Specifies the service or services on the Snow Family device that your transferred data will be exported from or imported into. Amazon Web Services Snow Family supports Amazon S3 and NFS (Network File System). |

### ServiceName

- Kind: enum

| Value | Description |
|---|---|
| `KUBERNETES` |  |
| `EKS_ANYWHERE` |  |

### ServiceVersion

- Kind: structure
- The version of the requested service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Version` | string | no | length 1..1024; pattern `.*` | The version number of the requested service. |

### Shipment

- Kind: structure
- The `Status` and `TrackingNumber` information for an inbound or outbound shipment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | string | no | length 1..1024; pattern `.*` | Status information for a shipment. |
| `TrackingNumber` | string | no | length 1..1024; pattern `.*` | The tracking number for this job. Using this tracking number with your region's carrier's website, you can track a Snow device as the carrier transports it.<br>For India, the carrier is Amazon Logistics. For all other regions, UPS is the carrier. |

### ShipmentState

- Kind: enum

| Value | Description |
|---|---|
| `RECEIVED` |  |
| `RETURNED` |  |

### ShippingDetails

- Kind: structure
- A job's shipping information, including inbound and outbound tracking numbers and shipping speed options.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ShippingOption` | [ShippingOption](shapes-1.md#shippingoption) | no |  | The shipping speed for a particular job. This speed doesn't dictate how soon you'll get the Snow device from the job's creation date. This speed represents how quickly it moves to its destination while in transit. Regional shipping speeds are as follows:<br>- In Australia, you have access to express shipping. Typically, Snow devices shipped express are delivered in about a day.<br>- In the European Union (EU), you have access to express shipping. Typically, Snow devices shipped express are delivered in about a day. In addition, most countries in the EU have access to standard shipping, which typically takes less than a week, one way.<br>- In India, Snow devices are delivered in one to seven days.<br>- In the United States of America (US), you have access to one-day shipping and two-day shipping. |
| `InboundShipment` | [Shipment](shapes-1.md#shipment) | no |  | The `Status` and `TrackingNumber` values for a Snow device being returned to Amazon Web Services for a particular job. |
| `OutboundShipment` | [Shipment](shapes-1.md#shipment) | no |  | The `Status` and `TrackingNumber` values for a Snow device being delivered to the address that you specified for a particular job. |

### ShippingLabelStatus

- Kind: enum

| Value | Description |
|---|---|
| `InProgress` |  |
| `TimedOut` |  |
| `Succeeded` |  |
| `Failed` |  |

### ShippingOption

- Kind: enum

| Value | Description |
|---|---|
| `SECOND_DAY` |  |
| `NEXT_DAY` |  |
| `EXPRESS` |  |
| `STANDARD` |  |

### SnowballCapacity

- Kind: enum

| Value | Description |
|---|---|
| `T50` |  |
| `T80` |  |
| `T100` |  |
| `T42` |  |
| `T98` |  |
| `T8` |  |
| `T14` |  |
| `T32` |  |
| `NoPreference` |  |
| `T240` |  |
| `T13` |  |

### SnowballType

- Kind: enum

| Value | Description |
|---|---|
| `STANDARD` |  |
| `EDGE` |  |
| `EDGE_C` |  |
| `EDGE_CG` |  |
| `EDGE_S` |  |
| `SNC1_HDD` |  |
| `SNC1_SSD` |  |
| `V3_5C` |  |
| `V3_5S` |  |
| `RACK_5U_C` |  |

### SnowconeDeviceConfiguration

- Kind: structure
- Specifies the device configuration for an Snowball Edge job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WirelessConnection` | [WirelessConnection](shapes-1.md#wirelessconnection) | no |  | Configures the wireless connection for the Snowball Edge device. |

### StorageUnit

- Kind: enum

| Value | Description |
|---|---|
| `TB` |  |

### TGWOnDeviceServiceConfiguration

- Kind: structure
- An object that represents the metadata and configuration settings for the Storage Gateway service Tape Gateway type on an Amazon Web Services Snow Family device.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StorageLimit` | integer | no | range 0..; model default `0` | The maximum number of virtual tapes to store on one Snow Family device. Due to physical resource limitations, this value must be set to 80 for Snowball Edge. |
| `StorageUnit` | [StorageUnit](shapes-1.md#storageunit) | no |  | The scale unit of the virtual tapes on the device. |

### TargetOnDeviceService

- Kind: structure
- An object that represents the service or services on the Snow Family device that your transferred data will be exported from or imported into. Amazon Web Services Snow Family supports Amazon S3 and NFS (Network File System).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceName` | [DeviceServiceName](shapes-1.md#deviceservicename) | no |  | Specifies the name of the service on the Snow Family device that your transferred data will be exported from or imported into. |
| `TransferOption` | [TransferOption](shapes-1.md#transferoption) | no |  | Specifies whether the data is being imported or exported. You can import or export the data, or use it locally on the device. |

### TaxDocuments

- Kind: structure
- The tax documents required in your Amazon Web Services Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IND` | [INDTaxDocuments](shapes-1.md#indtaxdocuments) | no |  |  |

### TransferOption

- Kind: enum

| Value | Description |
|---|---|
| `IMPORT` |  |
| `EXPORT` |  |
| `LOCAL_USE` |  |

### UnsupportedAddressException

- Kind: structure (error, client)
- The address is either outside the serviceable area for your region, or an error occurred. Check the address with your region's carrier and try again. If the issue persists, contact Amazon Web Services Support.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..1024; pattern `.*` |  |

### WirelessConnection

- Kind: structure
- Configures the wireless connection on an Snowball Edge device.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IsWifiEnabled` | boolean | no | model default `false` | Enables the Wi-Fi adapter on an Snowball Edge device. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/snowball/service/2016-06-30/snowball-2016-06-30.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
