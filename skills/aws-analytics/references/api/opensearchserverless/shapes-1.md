---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/opensearchserverless/service/2021-11-01/opensearchserverless-2021-11-01.json
---

# OpenSearch Service Serverless data types (opensearchserverless)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `opensearchserverless`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/opensearchserverless/service/2021-11-01/opensearchserverless-2021-11-01.json#L161-L171 (shape `AccountSettingsDetail`, lines 161-171 of the model file, verbatim):

```json
    "com.amazonaws.opensearchserverless#AccountSettingsDetail": {
      "type": "structure",
      "members": {
        "capacityLimits": {
          "target": "com.amazonaws.opensearchserverless#CapacityLimits"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>OpenSearch Serverless-related information for the current account.</p>"
      }
    },
```

## Options / Props

### AccessPolicyDetail

- Kind: structure
- Details about an OpenSearch Serverless access policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | no |  | The type of access policy. |
| `name` | string | no | length 3..32; pattern `^[a-z][a-z0-9-]+$` | The name of the policy. |
| `policyVersion` | string | no | length 20..36; pattern `^([0-9a-zA-Z+/]{4})*(([0-9a-zA-Z+/]{2}==)\|([0-9a-zA-Z+/]{3}=))?$` | The version of the policy. |
| `description` | string | no | length 0..1000 | The description of the policy. |
| `policy` | document | no |  | The JSON policy document without any whitespaces. |
| `createdDate` | long | no |  | The date the policy was created. |
| `lastModifiedDate` | long | no |  | The timestamp of when the policy was last modified. |

### AccessPolicyStats

- Kind: structure
- Statistics for an OpenSearch Serverless access policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataPolicyCount` | long | no |  | The number of data access policies in the current account. |

### AccessPolicySummary

- Kind: structure
- A summary of the data access policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | no |  | The type of access policy. Currently, the only available type is `data`. |
| `name` | string | no | length 3..32; pattern `^[a-z][a-z0-9-]+$` | The name of the access policy. |
| `policyVersion` | string | no | length 20..36; pattern `^([0-9a-zA-Z+/]{4})*(([0-9a-zA-Z+/]{2}==)\|([0-9a-zA-Z+/]{3}=))?$` | The version of the policy. |
| `description` | string | no | length 0..1000 | The description of the access policy. |
| `createdDate` | long | no |  | The Epoch time when the access policy was created. |
| `lastModifiedDate` | long | no |  | The date and time when the collection was last modified. |

### AccountSettingsDetail

- Kind: structure
- OpenSearch Serverless-related information for the current account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `capacityLimits` | [CapacityLimits](shapes-1.md#capacitylimits) | no |  |  |

### CapacityDetails

- Kind: structure
- Capacity details for an OpenSearch Serverless collection group, including the current capacity and autoscaling status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `capacityInOcu` | float | no |  | The current capacity in OpenSearch Compute Units (OCUs). |
| `autoscalingStatus` | string | no |  | The current autoscaling status for the collection group. |

### CapacityLimits

- Kind: structure
- The maximum capacity limits for all OpenSearch Serverless collections, in OpenSearch Compute Units (OCUs). These limits are used to scale your collections based on the current workload. For more information, see [Managing capacity limits for Amazon OpenSearch Serverless](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/serverless-scaling.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxIndexingCapacityInOCU` | integer | no | range 2.. | The maximum indexing capacity for collections. |
| `maxSearchCapacityInOCU` | integer | no | range 2.. | The maximum search capacity for collections. |

### CollectionDetail

- Kind: structure
- Details about each OpenSearch Serverless collection, including the collection endpoint, the OpenSearch Dashboards endpoint, and FIPS-compliant endpoints for federal government workloads.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 3..40; pattern `^[a-z0-9]{3,40}$` | A unique identifier for the collection. |
| `name` | string | no | length 3..64; pattern `^[a-z][a-z0-9_-]+$` | The name of the collection. |
| `status` | string | no |  | The current status of the collection. |
| `type` | string | no |  | The type of collection. |
| `description` | string | no |  | A description of the collection. |
| `arn` | string | no |  | The Amazon Resource Name (ARN) of the collection. |
| `kmsKeyArn` | string | no |  | The ARN of the Amazon Web Services KMS key used to encrypt the collection. |
| `standbyReplicas` | string | no |  | Details about an OpenSearch Serverless collection. |
| `deletionProtection` | string | no |  | Indicates whether deletion protection is `ENABLED` or `DISABLED` for the collection. |
| `vectorOptions` | [VectorOptions](shapes-1.md#vectoroptions) | no |  | Configuration options for vector search capabilities in the collection. |
| `createdDate` | long | no |  | The Epoch time when the collection was created. |
| `lastModifiedDate` | long | no |  | The date and time when the collection was last modified. |
| `collectionEndpoint` | string | no |  | Collection-specific endpoint used to submit index, search, and data upload requests to an OpenSearch Serverless collection. |
| `dashboardEndpoint` | string | no |  | Collection-specific endpoint used to access OpenSearch Dashboards. |
| `fipsEndpoints` | [FipsEndpoints](shapes-1.md#fipsendpoints) | no |  | FIPS-compliant endpoints for the collection. These endpoints use FIPS 140-3 validated cryptographic modules and are required for federal government workloads that must comply with FedRAMP security standards. |
| `failureCode` | string | no |  | A failure code associated with the request. |
| `failureMessage` | string | no |  | A message associated with the failure code. |
| `collectionGroupName` | string | no | length 3..32; pattern `^[a-z][a-z0-9-]+$` | The name of the collection group that contains this collection. |

### CollectionErrorDetail

- Kind: structure
- Error information for an OpenSearch Serverless request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 3..40; pattern `^[a-z0-9]{3,40}$` | If the request contains collection IDs, the response includes the IDs provided in the request. |
| `name` | string | no | length 3..64; pattern `^[a-z][a-z0-9_-]+$` | If the request contains collection names, the response includes the names provided in the request. |
| `errorMessage` | string | no |  | A description of the error. For example, `The specified Collection is not found.` |
| `errorCode` | string | no |  | The error code for the request. For example, `NOT_FOUND`. |

### CollectionFilters

- Kind: structure
- A list of filter keys that you can use for LIST, UPDATE, and DELETE requests to OpenSearch Serverless collections.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 3..64; pattern `^[a-z][a-z0-9_-]+$` | The name of the collection. |
| `status` | string | no |  | The current status of the collection. |
| `collectionGroupName` | string | no | length 3..32; pattern `^[a-z][a-z0-9-]+$` | The name of the collection group to filter by. |

### CollectionGroupCapacityLimits

- Kind: structure
- Capacity limits for a collection group. These limits define the minimum and maximum OpenSearch Compute Units (OCUs) for indexing and search operations that can be used by collections in the group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxIndexingCapacityInOCU` | float | no | range 1.. | The maximum indexing capacity for collections in the group. |
| `maxSearchCapacityInOCU` | float | no | range 1.. | The maximum search capacity for collections in the group. |
| `minIndexingCapacityInOCU` | float | no | range 0.. | The minimum indexing capacity for collections in the group. |
| `minSearchCapacityInOCU` | float | no | range 0.. | The minimum search capacity for collections in the group. |

### CollectionGroupDetail

- Kind: structure
- Details about a collection group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 3..40; pattern `^[a-z0-9]{3,40}$` | The unique identifier of the collection group. |
| `arn` | string | no |  | The Amazon Resource Name (ARN) of the collection group. |
| `name` | string | no | length 3..32; pattern `^[a-z][a-z0-9-]+$` | The name of the collection group. |
| `standbyReplicas` | string | no |  | Indicates whether standby replicas are used for the collection group. |
| `description` | string | no |  | The description of the collection group. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..50 | A map of key-value pairs associated with the collection group. |
| `createdDate` | long | no |  | The Epoch time when the collection group was created. |
| `capacityLimits` | [CollectionGroupCapacityLimits](shapes-1.md#collectiongroupcapacitylimits) | no |  | The capacity limits for the collection group, in OpenSearch Compute Units (OCUs). |
| `currentCapacity` | [CurrentCapacity](shapes-1.md#currentcapacity) | no |  | Current search and indexing capacity for the collection group. |
| `numberOfCollections` | integer | no |  | The number of collections associated with the collection group. |
| `generation` | string | no |  | The generation of Amazon OpenSearch Serverless for the collection group. |

### CollectionGroupErrorDetail

- Kind: structure
- Error details for a collection group operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 3..40; pattern `^[a-z0-9]{3,40}$` | If the request contains collection group IDs, the response includes the IDs provided in the request. |
| `name` | string | no | length 3..32; pattern `^[a-z][a-z0-9-]+$` | If the request contains collection group names, the response includes the names provided in the request. |
| `errorMessage` | string | no |  | A description of the error. For example, `The specified Collection Group is not found.` |
| `errorCode` | string | no |  | The error code for the request. For example, `NOT_FOUND`. |

### CollectionGroupSummary

- Kind: structure
- Summary information about a collection group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 3..40; pattern `^[a-z0-9]{3,40}$` | The unique identifier of the collection group. |
| `arn` | string | no |  | The Amazon Resource Name (ARN) of the collection group. |
| `name` | string | no | length 3..32; pattern `^[a-z][a-z0-9-]+$` | The name of the collection group. |
| `numberOfCollections` | integer | no |  | The number of collections within the collection group. |
| `createdDate` | long | no |  | The Epoch time when the collection group was created. |
| `capacityLimits` | [CollectionGroupCapacityLimits](shapes-1.md#collectiongroupcapacitylimits) | no |  |  |
| `generation` | string | no |  | The generation of Amazon OpenSearch Serverless for the collection group. |

### CollectionSummary

- Kind: structure
- Details about each OpenSearch Serverless collection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 3..40; pattern `^[a-z0-9]{3,40}$` | The unique identifier of the collection. |
| `name` | string | no | length 3..64; pattern `^[a-z][a-z0-9_-]+$` | The name of the collection. |
| `status` | string | no |  | The current status of the collection. |
| `arn` | string | no |  | The Amazon Resource Name (ARN) of the collection. |
| `kmsKeyArn` | string | no |  | The ARN of the Amazon Web Services Key Management Service key used to encrypt the collection. |
| `collectionGroupName` | string | no | length 3..32; pattern `^[a-z][a-z0-9-]+$` | The name of the collection group that contains this collection. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- When creating a resource, thrown when a resource with the same name already exists or is being created. When deleting a resource, thrown when the resource is not in the ACTIVE, FAILED, or UPDATE_FAILED state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### CreateCollectionDetail

- Kind: structure
- Details about the created OpenSearch Serverless collection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 3..40; pattern `^[a-z0-9]{3,40}$` | The unique identifier of the collection. |
| `name` | string | no | length 3..64; pattern `^[a-z][a-z0-9_-]+$` | The name of the collection. |
| `status` | string | no |  | The current status of the collection. |
| `type` | string | no |  | The type of collection. |
| `description` | string | no |  | A description of the collection. |
| `arn` | string | no |  | The Amazon Resource Name (ARN) of the collection. |
| `kmsKeyArn` | string | no |  | The Amazon Resource Name (ARN) of the KMS key with which to encrypt the collection. |
| `standbyReplicas` | string | no |  | Creates details about an OpenSearch Serverless collection. |
| `deletionProtection` | string | no |  | Indicates whether deletion protection is `ENABLED` or `DISABLED` for the collection. |
| `vectorOptions` | [VectorOptions](shapes-1.md#vectoroptions) | no |  | Configuration options for vector search capabilities in the collection. |
| `createdDate` | long | no |  | The Epoch time when the collection was created. |
| `lastModifiedDate` | long | no |  | The date and time when the collection was last modified. |
| `collectionGroupName` | string | no | length 3..32; pattern `^[a-z][a-z0-9-]+$` | The name of the collection group that contains this collection. |

### CreateCollectionGroupDetail

- Kind: structure
- Details about the created collection group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 3..40; pattern `^[a-z0-9]{3,40}$` | The unique identifier of the collection group. |
| `arn` | string | no |  | The Amazon Resource Name (ARN) of the collection group. |
| `name` | string | no | length 3..32; pattern `^[a-z][a-z0-9-]+$` | The name of the collection group. |
| `standbyReplicas` | string | no |  | Indicates whether standby replicas are used for the collection group. |
| `description` | string | no |  | The description of the collection group. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..50 | A map of key-value pairs associated with the collection group. |
| `createdDate` | long | no |  | The Epoch time when the collection group was created. |
| `capacityLimits` | [CollectionGroupCapacityLimits](shapes-1.md#collectiongroupcapacitylimits) | no |  | The capacity limits for the collection group, in OpenSearch Compute Units (OCUs). |
| `generation` | string | no |  | The generation of Amazon OpenSearch Serverless for the collection group. |

### CreateIamIdentityCenterConfigOptions

- Kind: structure
- Describes IAM Identity Center options for creating an OpenSearch Serverless security configuration in the form of a key-value map.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `instanceArn` | string | yes | length 10..1224; pattern `^arn:(aws\|aws-us-gov\|aws-cn\|aws-iso\|aws-iso-b):sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | The ARN of the IAM Identity Center instance used to integrate with OpenSearch Serverless. |
| `userAttribute` | string | no |  | The user attribute for this IAM Identity Center integration. Defaults to `UserId`. |
| `groupAttribute` | string | no |  | The group attribute for this IAM Identity Center integration. Defaults to `GroupId`. |

### CreateVpcEndpointDetail

- Kind: structure
- Creation details for an OpenSearch Serverless-managed interface endpoint. For more information, see [Access Amazon OpenSearch Serverless using an interface endpoint](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/serverless-vpc.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 1..255; pattern `^vpce-[0-9a-z]*$` | The unique identifier of the endpoint. |
| `name` | string | no | length 3..32; pattern `^[a-z][a-z0-9-]+$` | The name of the endpoint. |
| `status` | string | no |  | The current status in the endpoint creation process. |

### CurrentCapacity

- Kind: structure
- Current search and indexing capacity for an OpenSearch Serverless collection group. Measured in OpenSearch Compute Units (OCUs).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `search` | [CapacityDetails](shapes-1.md#capacitydetails) | no |  | The search capacity for the collection group. |
| `indexing` | [CapacityDetails](shapes-1.md#capacitydetails) | no |  | The indexing capacity for the collection group. |

### DeleteCollectionDetail

- Kind: structure
- Details about a deleted OpenSearch Serverless collection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 3..40; pattern `^[a-z0-9]{3,40}$` | The unique identifier of the collection. |
| `name` | string | no | length 3..64; pattern `^[a-z][a-z0-9_-]+$` | The name of the collection. |
| `status` | string | no |  | The current status of the collection. |
| `deletionProtection` | string | no |  | Indicates whether deletion protection is `ENABLED` or `DISABLED` for the collection. |

### DeleteVpcEndpointDetail

- Kind: structure
- Deletion details for an OpenSearch Serverless-managed interface endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 1..255; pattern `^vpce-[0-9a-z]*$` | The unique identifier of the endpoint. |
| `name` | string | no | length 3..32; pattern `^[a-z][a-z0-9-]+$` | The name of the endpoint. |
| `status` | string | no |  | The current status of the endpoint deletion process. |

### EffectiveLifecyclePolicyDetail

- Kind: structure
- Error information for an OpenSearch Serverless request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | no |  | The type of lifecycle policy. |
| `resource` | string | no |  | The name of the OpenSearch Serverless index resource. |
| `policyName` | string | no | length 3..32; pattern `^[a-z][a-z0-9-]+$` | The name of the lifecycle policy. |
| `resourceType` | string | no |  | The type of OpenSearch Serverless resource. Currently, the only supported resource is `index`. |
| `retentionPeriod` | string | no |  | The minimum number of index retention in days or hours. This is an optional parameter that will return only if it’s set. |
| `noMinRetentionPeriod` | boolean | no |  | The minimum number of index retention days set. That is an optional param that will return as `true` if the minimum number of days or hours is not set to a index resource. |

### EffectiveLifecyclePolicyErrorDetail

- Kind: structure
- Error information for an OpenSearch Serverless request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | no |  | The type of lifecycle policy. |
| `resource` | string | no |  | The name of OpenSearch Serverless index resource. |
| `errorMessage` | string | no |  | A description of the error. For example, `The specified Index resource is not found`. |
| `errorCode` | string | no |  | The error code for the request. |

### EncryptionConfig

- Kind: structure
- Encryption settings for a collection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `aWSOwnedKey` | boolean | no |  | Indicates whether to use an Amazon Web Services-owned key for encryption. |
| `kmsKeyArn` | string | no | length 10..2048; pattern `^arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso\|aws-iso-b\|aws-iso-c\|aws-iso-d\|aws-iso-e):(kms):[a-zA-Z-]+\d{1}:\d{12}:(key)\/.{1,2048}` | The ARN of the Amazon Web Services Key Management Service key used to encrypt the collection. |

### FipsEndpoints

- Kind: structure
- FIPS-compliant endpoint URLs for an OpenSearch Serverless collection. These endpoints ensure all data transmission uses FIPS 140-3 validated cryptographic implementations, meeting federal security requirements for government workloads.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `collectionEndpoint` | string | no |  | FIPS-compliant collection endpoint used to submit index, search, and data upload requests to an OpenSearch Serverless collection. This endpoint uses FIPS 140-3 validated cryptography and is required for federal government workloads. |
| `dashboardEndpoint` | string | no |  | FIPS-compliant endpoint used to access OpenSearch Dashboards. This endpoint uses FIPS 140-3 validated cryptography and is required for federal government workloads that need dashboard visualization capabilities. |

### IamFederationConfigOptions

- Kind: structure
- Describes IAM federation options for an OpenSearch Serverless security configuration in the form of a key-value map. These options define how OpenSearch Serverless integrates with external identity providers using federation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `groupAttribute` | string | no | length 1..64; pattern `^[A-Za-z][A-Za-z0-9_.:/=+\-@]*$` | The group attribute for this IAM federation integration. This attribute is used to map identity provider groups to OpenSearch Serverless permissions. |
| `userAttribute` | string | no | length 1..64; pattern `^[A-Za-z][A-Za-z0-9_.:/=+\-@]*$` | The user attribute for this IAM federation integration. This attribute is used to identify users in the federated authentication process. |

### IamIdentityCenterConfigOptions

- Kind: structure
- Describes IAM Identity Center options for an OpenSearch Serverless security configuration in the form of a key-value map.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `instanceArn` | string | no | length 10..1224; pattern `^arn:(aws\|aws-us-gov\|aws-cn\|aws-iso\|aws-iso-b):sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | The ARN of the IAM Identity Center instance used to integrate with OpenSearch Serverless. |
| `applicationArn` | string | no | length 10..1224; pattern `^arn:(aws\|aws-us-gov\|aws-cn\|aws-iso\|aws-iso-b):sso::\d{12}:application/(sso)?ins-[a-zA-Z0-9-.]{16}/apl-[a-zA-Z0-9]{16}$` | The ARN of the IAM Identity Center application used to integrate with OpenSearch Serverless. |
| `applicationName` | string | no |  | The name of the IAM Identity Center application used to integrate with OpenSearch Serverless. |
| `applicationDescription` | string | no |  | The description of the IAM Identity Center application used to integrate with OpenSearch Serverless. |
| `userAttribute` | string | no |  | The user attribute for this IAM Identity Center integration. Defaults to `UserId` |
| `groupAttribute` | string | no |  | The group attribute for this IAM Identity Center integration. Defaults to `GroupId`. |

### IngestionAlert

- Kind: structure
- An active alert about a running ingestion — operational issues or updates to processing state. Cleared when the issue resolves.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | string | no |  | The code that identifies the alert. |
| `message` | string | no |  | A description of the alert. |

### IngestionFailureReason

- Kind: structure
- A terminal failure reason explaining why an ingestion stopped.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | string | no |  | The code that identifies the reason for the failure. |
| `message` | string | no |  | A description of the reason for the failure. |

### IngestionJobDetail

- Kind: structure
- Details about an ingestion job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ingestionJobId` | string | no | length 20..64; pattern `^[a-z0-9]+$` | The unique identifier of the ingestion job. |
| `arn` | string | no | length 20..2048; pattern `^arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso\|aws-iso-b\|aws-iso-c\|aws-iso-d\|aws-iso-e):aoss:[a-z0-9-]+:\d{12}:collection/[a-z0-9]{3,40}/ingestion-job/[a-z0-9]{20,64}$` | The Amazon Resource Name (ARN) of the ingestion job. |
| `collectionId` | string | no | length 3..40; pattern `^[a-z0-9]{3,40}$` | The unique identifier of the collection that the ingestion job belongs to. |
| `ingestionJobName` | string | no | length 3..32; pattern `^[a-z][a-z0-9-]*$` | The name of the ingestion job. |
| `indexName` | string | no | length 1..255; pattern `^[a-z0-9.][a-z0-9._-]*$` | The name of the index that documents are ingested into. |
| `failureIndexName` | string | no | length 1..255; pattern `^[a-z0-9.][a-z0-9._-]*$` | The name of the index where documents that fail to be ingested are recorded. |
| `source` | [IngestionJobSource](shapes-1.md#ingestionjobsource) | no |  | The Amazon S3 source that the ingestion job ingests data from. |
| `status` | string | no |  | The current lifecycle status of the ingestion job. For example, `CREATING`, `ACTIVE`, `COMPLETED`, or `CANCELLED`. |
| `state` | string | no |  | The current processing state of the ingestion job. For example, `SCANNING`, `INGESTION_IN_PROGRESS`, or `INGESTION_COMPLETE`. |
| `statistics` | [IngestionStatistics](shapes-1.md#ingestionstatistics) | no |  | Processing statistics for the ingestion job, such as the number of Amazon S3 objects discovered, ingested, and failed. |
| `revision` | long | no |  | The revision number of the ingestion job. |
| `createdAt` | timestamp | no |  | The date and time when the ingestion job was created. |
| `updatedAt` | timestamp | no |  | The date and time when the ingestion job was last updated. |
| `failureReasons` | list<[IngestionFailureReason](shapes-1.md#ingestionfailurereason)> | no | length ..10 | The reasons that the ingestion job reached a terminal failure state, if applicable. |
| `activeAlerts` | list<[IngestionAlert](shapes-1.md#ingestionalert)> | no | length ..10 | Active alerts about operational issues that currently affect the ingestion job. Alerts are cleared when the issue is resolved. |

### IngestionJobS3Source

- Kind: structure
- The Amazon S3 source configuration for an ingestion job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucket` | string | no | length 3..2048; pattern `^(arn:[a-z0-9\-]+:s3:::[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]\|[a-z0-9][a-z0-9.-]{1,61}[a-z0-9])$` | The name or Amazon Resource Name (ARN) of the Amazon S3 bucket to ingest data from. |
| `bucketOwnerAccountId` | string | no | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account ID that owns the Amazon S3 bucket. |
| `keyPrefix` | string | no | length ..1024 | A key prefix that limits ingestion to objects in the Amazon S3 bucket whose keys begin with the prefix. |

### IngestionJobSource

- Kind: structure
- The source that an ingestion job ingests data from.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3` | [IngestionJobS3Source](shapes-1.md#ingestionjobs3source) | yes |  | The Amazon S3 source configuration for the ingestion job. |

### IngestionJobSummary

- Kind: structure
- Summary information about an ingestion job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ingestionJobId` | string | no | length 20..64; pattern `^[a-z0-9]+$` | The unique identifier of the ingestion job. |
| `arn` | string | no | length 20..2048; pattern `^arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso\|aws-iso-b\|aws-iso-c\|aws-iso-d\|aws-iso-e):aoss:[a-z0-9-]+:\d{12}:collection/[a-z0-9]{3,40}/ingestion-job/[a-z0-9]{20,64}$` | The Amazon Resource Name (ARN) of the ingestion job. |
| `ingestionJobName` | string | no | length 3..32; pattern `^[a-z][a-z0-9-]*$` | The name of the ingestion job. |
| `indexName` | string | no | length 1..255; pattern `^[a-z0-9.][a-z0-9._-]*$` | The name of the index that documents are ingested into. |
| `status` | string | no |  | The current lifecycle status of the ingestion job. |
| `createdAt` | timestamp | no |  | The date and time when the ingestion job was created. |
| `updatedAt` | timestamp | no |  | The date and time when the ingestion job was last updated. |

### IngestionStatistics

- Kind: structure
- Processing statistics for an ingestion job or ingestion stream.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3` | [S3Statistics](shapes-1.md#s3statistics) | no |  | Processing statistics for the Amazon S3 source. |

### IngestionStreamDetail

- Kind: structure
- Details about an ingestion stream.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ingestionStreamId` | string | no | length 20..64; pattern `^[a-z0-9]+$` | The unique identifier of the ingestion stream. |
| `arn` | string | no | length 20..2048; pattern `^arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso\|aws-iso-b\|aws-iso-c\|aws-iso-d\|aws-iso-e):aoss:[a-z0-9-]+:\d{12}:collection/[a-z0-9]{3,40}/ingestion-stream/[a-z0-9]{20,64}$` | The Amazon Resource Name (ARN) of the ingestion stream. |
| `collectionId` | string | no | length 3..40; pattern `^[a-z0-9]{3,40}$` | The unique identifier of the collection that the ingestion stream belongs to. |
| `ingestionStreamName` | string | no | length 3..32; pattern `^[a-z][a-z0-9-]*$` | The name of the ingestion stream. |
| `indexName` | string | no | length 1..255; pattern `^[a-z0-9.][a-z0-9._-]*$` | The name of the index that documents are ingested into. |
| `failureIndexName` | string | no | length 1..255; pattern `^[a-z0-9.][a-z0-9._-]*$` | The name of the index where documents that fail to be ingested are recorded. |
| `source` | [IngestionStreamSource](shapes-1.md#ingestionstreamsource) | no |  | The Amazon S3 source that the ingestion stream ingests data from. |
| `roleArn` | string | no | length 20..2048; pattern `^arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso\|aws-iso-b\|aws-iso-c\|aws-iso-d\|aws-iso-e):iam::\d{12}:role/.+$` | The Amazon Resource Name (ARN) of the IAM role that OpenSearch Serverless assumes to read data from the source. |
| `status` | string | no |  | The current lifecycle status of the ingestion stream. For example, `CREATING`, `ACTIVE`, or `DELETING`. |
| `state` | string | no |  | The current processing state of the ingestion stream. For example, `STARTING` or `INGESTION_IN_PROGRESS`. |
| `statistics` | [IngestionStatistics](shapes-1.md#ingestionstatistics) | no |  | Processing statistics for the ingestion stream, such as the number of Amazon S3 objects discovered, ingested, and failed. |
| `revision` | long | no |  | The revision number of the ingestion stream. |
| `createdAt` | timestamp | no |  | The date and time when the ingestion stream was created. |
| `updatedAt` | timestamp | no |  | The date and time when the ingestion stream was last updated. |
| `failureReasons` | list<[IngestionFailureReason](shapes-1.md#ingestionfailurereason)> | no | length ..10 | The reasons that the ingestion stream reached a terminal failure state, if applicable. |
| `activeAlerts` | list<[IngestionAlert](shapes-1.md#ingestionalert)> | no | length ..10 | Active alerts about operational issues that currently affect the ingestion stream. Alerts are cleared when the issue is resolved. |

### IngestionStreamS3Source

- Kind: structure
- The Amazon S3 source configuration for an ingestion stream.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sqsArn` | string | yes | length 1..2048; pattern `^arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso\|aws-iso-b\|aws-iso-c\|aws-iso-d\|aws-iso-e):sqs:[a-z0-9-]+:\d{12}:.+$` | The Amazon Resource Name (ARN) of the Amazon SQS queue that receives Amazon S3 event notifications for the source buckets. |
| `buckets` | list<[StreamBucketConfig](shapes-1.md#streambucketconfig)> | no | length ..5 | The configuration for each Amazon S3 bucket that the ingestion stream ingests data from. |

### IngestionStreamSource

- Kind: structure
- The source that an ingestion stream ingests data from.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3` | [IngestionStreamS3Source](shapes-1.md#ingestionstreams3source) | yes |  | The Amazon S3 source configuration for the ingestion stream. |

### IngestionStreamSummary

- Kind: structure
- Summary information about an ingestion stream.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ingestionStreamId` | string | no | length 20..64; pattern `^[a-z0-9]+$` | The unique identifier of the ingestion stream. |
| `arn` | string | no | length 20..2048; pattern `^arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso\|aws-iso-b\|aws-iso-c\|aws-iso-d\|aws-iso-e):aoss:[a-z0-9-]+:\d{12}:collection/[a-z0-9]{3,40}/ingestion-stream/[a-z0-9]{20,64}$` | The Amazon Resource Name (ARN) of the ingestion stream. |
| `ingestionStreamName` | string | no | length 3..32; pattern `^[a-z][a-z0-9-]*$` | The name of the ingestion stream. |
| `indexName` | string | no | length 1..255; pattern `^[a-z0-9.][a-z0-9._-]*$` | The name of the index that documents are ingested into. |
| `status` | string | no |  | The current lifecycle status of the ingestion stream. |
| `createdAt` | timestamp | no |  | The date and time when the ingestion stream was created. |
| `updatedAt` | timestamp | no |  | The date and time when the ingestion stream was last updated. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- Thrown when an error internal to the service occurs while processing a request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### LifecyclePolicyDetail

- Kind: structure
- Details about an OpenSearch Serverless lifecycle policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | no |  | The type of lifecycle policy. |
| `name` | string | no | length 3..32; pattern `^[a-z][a-z0-9-]+$` | The name of the lifecycle policy. |
| `policyVersion` | string | no | length 20..36; pattern `^([0-9a-zA-Z+/]{4})*(([0-9a-zA-Z+/]{2}==)\|([0-9a-zA-Z+/]{3}=))?$` | The version of the lifecycle policy. |
| `description` | string | no | length 0..1000 | The description of the lifecycle policy. |
| `policy` | document | no |  | The JSON policy document without any whitespaces. |
| `createdDate` | long | no |  | The date the lifecycle policy was created. |
| `lastModifiedDate` | long | no |  | The timestamp of when the lifecycle policy was last modified. |

### LifecyclePolicyErrorDetail

- Kind: structure
- Error information for an OpenSearch Serverless request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | no |  | The type of lifecycle policy. |
| `name` | string | no | length 3..32; pattern `^[a-z][a-z0-9-]+$` | The name of the lifecycle policy. |
| `errorMessage` | string | no |  | A description of the error. For example, `The specified Lifecycle Policy is not found`. |
| `errorCode` | string | no |  | The error code for the request. For example, `NOT_FOUND`. |

### LifecyclePolicyIdentifier

- Kind: structure
- The unique identifiers of policy types and policy names.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | yes |  | The type of lifecycle policy. |
| `name` | string | yes | length 3..32; pattern `^[a-z][a-z0-9-]+$` | The name of the lifecycle policy. |

### LifecyclePolicyResourceIdentifier

- Kind: structure
- The unique identifiers of policy types and resource names.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | yes |  | The type of lifecycle policy. |
| `resource` | string | yes | pattern `^index/[a-z][a-z0-9-]{3,63}/([a-z;0-9&$%][+.~=\-_a-z;0-9&$%]*)$` | The name of the OpenSearch Serverless ilndex resource. |

### LifecyclePolicyStats

- Kind: structure
- Statistics for an OpenSearch Serverless lifecycle policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RetentionPolicyCount` | long | no |  | The number of retention lifecycle policies in the current account. |

### LifecyclePolicySummary

- Kind: structure
- A summary of the lifecycle policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | no |  | The type of lifecycle policy. |
| `name` | string | no | length 3..32; pattern `^[a-z][a-z0-9-]+$` | The name of the lifecycle policy. |
| `policyVersion` | string | no | length 20..36; pattern `^([0-9a-zA-Z+/]{4})*(([0-9a-zA-Z+/]{2}==)\|([0-9a-zA-Z+/]{3}=))?$` | The version of the lifecycle policy. |
| `description` | string | no | length 0..1000 | The description of the lifecycle policy. |
| `createdDate` | long | no |  | The Epoch time when the lifecycle policy was created. |
| `lastModifiedDate` | long | no |  | The date and time when the lifecycle policy was last modified. |

### OcuLimitExceededException

- Kind: structure (error, client, HTTP 402)
- Thrown when the collection you're attempting to create results in a number of search or indexing OCUs that exceeds the account limit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | Description of the error. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- Thrown when accessing or deleting a resource that does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### S3Statistics

- Kind: structure
- Processing statistics for the Amazon S3 objects in an ingestion source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `objectsDiscovered` | long | no |  | The number of Amazon S3 objects discovered for ingestion. |
| `objectsIngested` | long | no |  | The number of Amazon S3 objects successfully ingested. |
| `objectsFailed` | long | no |  | The number of Amazon S3 objects that failed to be ingested. |

### SamlConfigOptions

- Kind: structure
- Describes SAML options for an OpenSearch Serverless security configuration in the form of a key-value map.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `metadata` | string | yes | length 1..51200; pattern `[\u0009\u000A\u000D\u0020-\u007E\u00A1-\u00FF]+` | The XML IdP metadata file generated from your identity provider. |
| `userAttribute` | string | no | length 1..2048; pattern `[\w+=,.@-]+` | A user attribute for this SAML integration. |
| `groupAttribute` | string | no | length 1..2048; pattern `[\w+=,.@-]+` | The group attribute for this SAML integration. |
| `openSearchServerlessEntityId` | string | no | length 1..1024; pattern `^aws:opensearch:[0-9]{12}:*` | Custom entity ID attribute to override the default entity ID for this SAML integration. |
| `sessionTimeout` | integer | no | range 5..720 | The session timeout, in minutes. Default is 60 minutes (12 hours). |

### SecurityConfigDetail

- Kind: structure
- Details about a security configuration for OpenSearch Serverless.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 1..100 | The unique identifier of the security configuration. |
| `type` | string | no |  | The type of security configuration. |
| `configVersion` | string | no | length 20..36; pattern `^([0-9a-zA-Z+/]{4})*(([0-9a-zA-Z+/]{2}==)\|([0-9a-zA-Z+/]{3}=))?$` | The version of the security configuration. |
| `description` | string | no | length 1..1000 | The description of the security configuration. |
| `samlOptions` | [SamlConfigOptions](shapes-1.md#samlconfigoptions) | no |  | SAML options for the security configuration in the form of a key-value map. |
| `iamIdentityCenterOptions` | [IamIdentityCenterConfigOptions](shapes-1.md#iamidentitycenterconfigoptions) | no |  | Describes IAM Identity Center options in the form of a key-value map. |
| `iamFederationOptions` | [IamFederationConfigOptions](shapes-1.md#iamfederationconfigoptions) | no |  | Describes IAM federation options in the form of a key-value map. Contains configuration details about how OpenSearch Serverless integrates with external identity providers through federation. |
| `createdDate` | long | no |  | The date the configuration was created. |
| `lastModifiedDate` | long | no |  | The timestamp of when the configuration was last modified. |

### SecurityConfigStats

- Kind: structure
- Statistics for an OpenSearch Serverless security configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SamlConfigCount` | long | no |  | The number of security configurations in the current account. |

### SecurityConfigSummary

- Kind: structure
- A summary of a security configuration for OpenSearch Serverless.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 1..100 | The unique identifier of the security configuration. |
| `type` | string | no |  | The type of security configuration. |
| `configVersion` | string | no | length 20..36; pattern `^([0-9a-zA-Z+/]{4})*(([0-9a-zA-Z+/]{2}==)\|([0-9a-zA-Z+/]{3}=))?$` | The version of the security configuration. |
| `description` | string | no | length 1..1000 | The description of the security configuration. |
| `createdDate` | long | no |  | The Epoch time when the security configuration was created. |
| `lastModifiedDate` | long | no |  | The timestamp of when the configuration was last modified. |

### SecurityPolicyDetail

- Kind: structure
- Details about an OpenSearch Serverless security policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | no |  | The type of security policy. |
| `name` | string | no | length 3..32; pattern `^[a-z][a-z0-9-]+$` | The name of the policy. |
| `policyVersion` | string | no | length 20..36; pattern `^([0-9a-zA-Z+/]{4})*(([0-9a-zA-Z+/]{2}==)\|([0-9a-zA-Z+/]{3}=))?$` | The version of the policy. |
| `description` | string | no | length 0..1000 | The description of the security policy. |
| `policy` | document | no |  | The JSON policy document without any whitespaces. |
| `createdDate` | long | no |  | The date the policy was created. |
| `lastModifiedDate` | long | no |  | The timestamp of when the policy was last modified. |

### SecurityPolicyStats

- Kind: structure
- Statistics for an OpenSearch Serverless security policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EncryptionPolicyCount` | long | no |  | The number of encryption policies in the current account. |
| `NetworkPolicyCount` | long | no |  | The number of network policies in the current account. |

### SecurityPolicySummary

- Kind: structure
- A summary of a security policy for OpenSearch Serverless.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | no |  | The type of security policy. |
| `name` | string | no | length 3..32; pattern `^[a-z][a-z0-9-]+$` | The name of the policy. |
| `policyVersion` | string | no | length 20..36; pattern `^([0-9a-zA-Z+/]{4})*(([0-9a-zA-Z+/]{2}==)\|([0-9a-zA-Z+/]{3}=))?$` | The version of the policy. |
| `description` | string | no | length 0..1000 | The description of the security policy. |
| `createdDate` | long | no |  | The date the policy was created. |
| `lastModifiedDate` | long | no |  | The timestamp of when the policy was last modified. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- Thrown when you attempt to create more resources than the service allows based on service quotas.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | Description of the error. |
| `resourceId` | string | no |  | Identifier of the resource affected. |
| `resourceType` | string | no |  | Type of the resource affected. |
| `serviceCode` | string | yes |  | Service Quotas requirement to identify originating service. |
| `quotaCode` | string | no |  | Service Quotas requirement to identify originating quota. |

### StreamBucketConfig

- Kind: structure
- S3 bucket configuration for SQS-driven ingestion. The scan mode controls only the optional one-time delta scan of existing objects in this bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucket` | string | yes | length 3..2048; pattern `^(arn:[a-z0-9\-]+:s3:::[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]\|[a-z0-9][a-z0-9.-]{1,61}[a-z0-9])$` | The name or Amazon Resource Name (ARN) of the Amazon S3 bucket to ingest data from. |
| `bucketOwnerAccountId` | string | no | length 12..12; pattern `^[0-9]{12}$` | The AWS account ID that owns the S3 bucket. Optional. If omitted, the control plane derives it from the account segment of sqsArn. |
| `initialScan` | string | no |  | Specifies whether to perform a one-time scan of the objects that already exist in the bucket before the stream begins processing Amazon S3 event notifications. If `DISABLED`, only new objects are ingested. |

### Tag

- Kind: structure
- A map of key-value pairs associated to an OpenSearch Serverless resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..128 | The key to use in the tag. |
| `value` | string | yes | length 0..256 | The value of the tag. |

### UpdateCollectionDetail

- Kind: structure
- Details about an updated OpenSearch Serverless collection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 3..40; pattern `^[a-z0-9]{3,40}$` | The unique identifier of the collection. |
| `name` | string | no | length 3..64; pattern `^[a-z][a-z0-9_-]+$` | The name of the collection. |
| `status` | string | no |  | The current status of the collection. |
| `type` | string | no |  | The collection type. |
| `description` | string | no |  | The description of the collection. |
| `vectorOptions` | [VectorOptions](shapes-1.md#vectoroptions) | no |  | Configuration options for vector search capabilities in the collection. |
| `kmsKeyArn` | string | no |  | The Amazon Resource Name (ARN) of the Amazon Web Services Key Management Service (Amazon Web Services KMS) key used to encrypt the collection. |
| `arn` | string | no |  | The Amazon Resource Name (ARN) of the collection. |
| `createdDate` | long | no |  | The date and time when the collection was created. |
| `lastModifiedDate` | long | no |  | The date and time when the collection was last modified. |
| `deletionProtection` | string | no |  | Indicates whether deletion protection is `ENABLED` or `DISABLED` for the collection. |

### UpdateCollectionGroupDetail

- Kind: structure
- Details about the updated collection group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 3..40; pattern `^[a-z0-9]{3,40}$` | The unique identifier of the collection group. |
| `arn` | string | no |  | The Amazon Resource Name (ARN) of the collection group. |
| `name` | string | no | length 3..32; pattern `^[a-z][a-z0-9-]+$` | The name of the collection group. |
| `description` | string | no |  | The description of the collection group. |
| `capacityLimits` | [CollectionGroupCapacityLimits](shapes-1.md#collectiongroupcapacitylimits) | no |  | The capacity limits for the collection group, in OpenSearch Compute Units (OCUs). |
| `createdDate` | long | no |  | The Epoch time when the collection group was created. |
| `lastModifiedDate` | long | no |  | The date and time when the collection group was last modified. |
| `generation` | string | no |  | The generation of Amazon OpenSearch Serverless for the collection group. |

### UpdateIamIdentityCenterConfigOptions

- Kind: structure
- Describes IAM Identity Center options for updating an OpenSearch Serverless security configuration in the form of a key-value map.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `userAttribute` | string | no |  | The user attribute for this IAM Identity Center integration. Defaults to `UserId`. |
| `groupAttribute` | string | no |  | The group attribute for this IAM Identity Center integration. Defaults to `GroupId`. |

### UpdateVpcEndpointDetail

- Kind: structure
- Update details for an OpenSearch Serverless-managed interface endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 1..255; pattern `^vpce-[0-9a-z]*$` | The unique identifier of the endpoint. |
| `name` | string | no | length 3..32; pattern `^[a-z][a-z0-9-]+$` | The name of the endpoint. |
| `status` | string | no |  | The current status of the endpoint update process. |
| `subnetIds` | list<string> | no | length 1.. | The ID of the subnets from which you access OpenSearch Serverless. |
| `securityGroupIds` | list<string> | no | length 1..5 | The unique identifiers of the security groups that define the ports, protocols, and sources for inbound traffic that you are authorizing into your endpoint. |
| `lastModifiedDate` | long | no |  | The timestamp of when the endpoint was last modified. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- Thrown when the HTTP request contains invalid input or is missing required input.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### VectorOptions

- Kind: structure
- Configuration options for vector search capabilities in an OpenSearch Serverless collection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServerlessVectorAcceleration` | string | yes |  | Specifies whether serverless vector acceleration is enabled for the collection. |

### VpcEndpointDetail

- Kind: structure
- Details about an OpenSearch Serverless-managed interface endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 1..255; pattern `^vpce-[0-9a-z]*$` | The unique identifier of the endpoint. |
| `name` | string | no | length 3..32; pattern `^[a-z][a-z0-9-]+$` | The name of the endpoint. |
| `vpcId` | string | no | length 1..255; pattern `^vpc-[0-9a-z]*$` | The ID of the VPC from which you access OpenSearch Serverless. |
| `subnetIds` | list<string> | no | length 1.. | The ID of the subnets from which you access OpenSearch Serverless. |
| `securityGroupIds` | list<string> | no | length 1..5 | The unique identifiers of the security groups that define the ports, protocols, and sources for inbound traffic that you are authorizing into your endpoint. |
| `status` | string | no |  | The current status of the endpoint. |
| `createdDate` | long | no |  | The date the endpoint was created. |
| `failureCode` | string | no |  | A failure code associated with the request. |
| `failureMessage` | string | no |  | A message associated with the failure code. |

### VpcEndpointErrorDetail

- Kind: structure
- Error information for a failed `BatchGetVpcEndpoint` request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 1..255; pattern `^vpce-[0-9a-z]*$` | The unique identifier of the VPC endpoint. |
| `errorMessage` | string | no |  | An error message describing the reason for the failure. |
| `errorCode` | string | no |  | The error code for the failed request. |

### VpcEndpointFilters

- Kind: structure
- Filter the results of a `ListVpcEndpoints` request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | string | no |  | The current status of the endpoint. |

### VpcEndpointSummary

- Kind: structure
- The VPC endpoint object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 1..255; pattern `^vpce-[0-9a-z]*$` | The unique identifier of the endpoint. |
| `name` | string | no | length 3..32; pattern `^[a-z][a-z0-9-]+$` | The name of the endpoint. |
| `status` | string | no |  | The current status of the endpoint. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/opensearchserverless/service/2021-11-01/opensearchserverless-2021-11-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Corrected from the official docs: the model documentation of `SamlConfigOptions.sessionTimeout` says "Default is 60 minutes (12 hours)", which contradicts itself, because 12 hours is 720 minutes (the maximum of the range 5..720) and 60 minutes is 1 hour. The API Reference page of `SamlConfigOptions` (https://docs.aws.amazon.com/opensearch-service/latest/ServerlessAPIReference/API_SamlConfigOptions.html, retrieved 2026-12-19) repeats the model text. The default is not resolved by the documentation: the 60 minutes figure is the one stated first and the value stated in minutes, but the parenthesized "12 hours" is unverified; set `sessionTimeout` explicitly when the value matters.

## Related

- [README](README.md)
