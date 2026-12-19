---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/opensearchserverless/service/2021-11-01/opensearchserverless-2021-11-01.json
---

# OpenSearch Service Serverless operations (opensearchserverless)

## Signature / Usage

Operations of `opensearchserverless` (sdkId `OpenSearchServerless`, protocol `awsJson1_0`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `BatchGetCollection`, built from the `awsJson1_0` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: OpenSearchServerless.BatchGetCollection
```

## Options / Props

### `BatchGetCollection`

- Returns attributes for one or more collections, including the collection endpoint, the OpenSearch Dashboards endpoint, and FIPS-compliant endpoints. For more information, see [Creating and managing Amazon OpenSearch Serverless collections](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/serverless-manage.html).
- HTTP: `POST /` with `X-Amz-Target: OpenSearchServerless.BatchGetCollection`
- CLI: `aws opensearchserverless batch-get-collection`
- boto3: `batch_get_collection` (client `opensearchserverless`)
- IAM actions: `aoss:BatchGetCollection`
- Read-only

Request (`BatchGetCollectionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ids` | list<string> | no | length 1..100 | A list of collection IDs. You can't provide names and IDs in the same request. The ID is part of the collection endpoint. You can also retrieve it using the [ListCollections](https://docs.aws.amazon.com/opensearch-service/latest/ServerlessAPIReference/API_ListCollections.html) API. |
| `names` | list<string> | no | length 1..100 | A list of collection names. You can't provide names and IDs in the same request. |

Response (`BatchGetCollectionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `collectionDetails` | list<[CollectionDetail](shapes-1.md#collectiondetail)> |  | Details about each collection. |
| `collectionErrorDetails` | list<[CollectionErrorDetail](shapes-1.md#collectionerrordetail)> |  | Error information for the request. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

### `BatchGetCollectionGroup`

- Returns attributes for one or more collection groups, including capacity limits and the number of collections in each group. For more information, see [Creating and managing Amazon OpenSearch Serverless collections](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/serverless-manage.html).
- HTTP: `POST /` with `X-Amz-Target: OpenSearchServerless.BatchGetCollectionGroup`
- CLI: `aws opensearchserverless batch-get-collection-group`
- boto3: `batch_get_collection_group` (client `opensearchserverless`)
- IAM actions: `aoss:BatchGetCollectionGroup`
- Read-only

Request (`BatchGetCollectionGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ids` | list<string> | no | length 1..100 | A list of collection group IDs. You can't provide names and IDs in the same request. |
| `names` | list<string> | no | length 1..100 | A list of collection group names. You can't provide names and IDs in the same request. |

Response (`BatchGetCollectionGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `collectionGroupDetails` | list<[CollectionGroupDetail](shapes-1.md#collectiongroupdetail)> |  | Details about each collection group. |
| `collectionGroupErrorDetails` | list<[CollectionGroupErrorDetail](shapes-1.md#collectiongrouperrordetail)> |  | Error information for the request. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

### `BatchGetEffectiveLifecyclePolicy`

- Returns a list of successful and failed retrievals for the OpenSearch Serverless indexes. For more information, see [Viewing data lifecycle policies](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/serverless-lifecycle.html#serverless-lifecycle-list).
- HTTP: `POST /` with `X-Amz-Target: OpenSearchServerless.BatchGetEffectiveLifecyclePolicy`
- CLI: `aws opensearchserverless batch-get-effective-lifecycle-policy`
- boto3: `batch_get_effective_lifecycle_policy` (client `opensearchserverless`)
- IAM actions: `aoss:BatchGetEffectiveLifecyclePolicy`
- Read-only

Request (`BatchGetEffectiveLifecyclePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceIdentifiers` | list<[LifecyclePolicyResourceIdentifier](shapes-1.md#lifecyclepolicyresourceidentifier)> | yes | length 1..100 | The unique identifiers of policy types and resource names. |

Response (`BatchGetEffectiveLifecyclePolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `effectiveLifecyclePolicyDetails` | list<[EffectiveLifecyclePolicyDetail](shapes-1.md#effectivelifecyclepolicydetail)> |  | A list of lifecycle policies applied to the OpenSearch Serverless indexes. |
| `effectiveLifecyclePolicyErrorDetails` | list<[EffectiveLifecyclePolicyErrorDetail](shapes-1.md#effectivelifecyclepolicyerrordetail)> |  | A list of resources for which retrieval failed. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

### `BatchGetLifecyclePolicy`

- Returns one or more configured OpenSearch Serverless lifecycle policies. For more information, see [Viewing data lifecycle policies](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/serverless-lifecycle.html#serverless-lifecycle-list).
- HTTP: `POST /` with `X-Amz-Target: OpenSearchServerless.BatchGetLifecyclePolicy`
- CLI: `aws opensearchserverless batch-get-lifecycle-policy`
- boto3: `batch_get_lifecycle_policy` (client `opensearchserverless`)
- IAM actions: `aoss:BatchGetLifecyclePolicy`
- Read-only

Request (`BatchGetLifecyclePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identifiers` | list<[LifecyclePolicyIdentifier](shapes-1.md#lifecyclepolicyidentifier)> | yes | length 1..40 | The unique identifiers of policy types and policy names. |

Response (`BatchGetLifecyclePolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `lifecyclePolicyDetails` | list<[LifecyclePolicyDetail](shapes-1.md#lifecyclepolicydetail)> |  | A list of lifecycle policies matched to the input policy name and policy type. |
| `lifecyclePolicyErrorDetails` | list<[LifecyclePolicyErrorDetail](shapes-1.md#lifecyclepolicyerrordetail)> |  | A list of lifecycle policy names and policy types for which retrieval failed. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

### `BatchGetVpcEndpoint`

- Returns attributes for one or more VPC endpoints associated with the current account. For more information, see [Access Amazon OpenSearch Serverless using an interface endpoint](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/serverless-vpc.html).
- HTTP: `POST /` with `X-Amz-Target: OpenSearchServerless.BatchGetVpcEndpoint`
- CLI: `aws opensearchserverless batch-get-vpc-endpoint`
- boto3: `batch_get_vpc_endpoint` (client `opensearchserverless`)
- IAM actions: `aoss:BatchGetVpcEndpoint`
- Read-only

Request (`BatchGetVpcEndpointRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ids` | list<string> | yes | length 1..100 | A list of VPC endpoint identifiers. |

Response (`BatchGetVpcEndpointResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `vpcEndpointDetails` | list<[VpcEndpointDetail](shapes-1.md#vpcendpointdetail)> |  | Details about the specified VPC endpoint. |
| `vpcEndpointErrorDetails` | list<[VpcEndpointErrorDetail](shapes-1.md#vpcendpointerrordetail)> |  | Error information for a failed request. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

### `CancelIngestionJob`

- Cancels an in-progress ingestion job. Documents that were already indexed before the cancellation remain in the index.
- HTTP: `POST /` with `X-Amz-Target: OpenSearchServerless.CancelIngestionJob`
- CLI: `aws opensearchserverless cancel-ingestion-job`
- boto3: `cancel_ingestion_job` (client `opensearchserverless`)
- IAM actions: `aoss:CancelIngestionJob`
- Idempotent

Request (`CancelIngestionJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `collectionId` | string | yes | length 3..40; pattern `^[a-z0-9]{3,40}$` | The unique identifier of the collection that the ingestion job belongs to. |
| `ingestionJobId` | string | yes | length 20..64; pattern `^[a-z0-9]+$` | The unique identifier of the ingestion job to cancel. |
| `clientToken` | string | no | length 1..512 | Unique, case-sensitive identifier to ensure idempotency of the request. |

Response (`CancelIngestionJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ingestionJobId` | string | length 20..64; pattern `^[a-z0-9]+$` | The unique identifier of the cancelled ingestion job. |
| `collectionId` | string | length 3..40; pattern `^[a-z0-9]{3,40}$` | The unique identifier of the collection that the ingestion job belongs to. |
| `ingestionJobName` | string | length 3..32; pattern `^[a-z][a-z0-9-]*$` | The name of the cancelled ingestion job. |
| `status` | string |  | The current status of the ingestion job. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateAccessPolicy`

- Creates a data access policy for OpenSearch Serverless. Access policies limit access to collections and the resources within them, and allow a user to access that data irrespective of the access mechanism or network source. For more information, see [Data access control for Amazon OpenSearch Serverless](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/serverless-data-access.html).
- HTTP: `POST /` with `X-Amz-Target: OpenSearchServerless.CreateAccessPolicy`
- CLI: `aws opensearchserverless create-access-policy`
- boto3: `create_access_policy` (client `opensearchserverless`)
- IAM actions: `aoss:CreateAccessPolicy`
- Idempotent

Request (`CreateAccessPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | yes |  | The type of policy. |
| `name` | string | yes | length 3..32; pattern `^[a-z][a-z0-9-]+$` | The name of the policy. |
| `description` | string | no | length 0..1000 | A description of the policy. Typically used to store information about the permissions defined in the policy. |
| `policy` | string | yes | length 1..20480; pattern `[\u0009\u000A\u000D\u0020-\u007E\u00A1-\u00FF]+` | The JSON policy document to use as the content for the policy. |
| `clientToken` | string | no | length 1..512 | Unique, case-sensitive identifier to ensure idempotency of the request. |

Response (`CreateAccessPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `accessPolicyDetail` | [AccessPolicyDetail](shapes-1.md#accesspolicydetail) |  | Details about the created access policy. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateCollection`

- Creates a new OpenSearch Serverless collection. For more information, see [Creating and managing Amazon OpenSearch Serverless collections](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/serverless-manage.html).
- HTTP: `POST /` with `X-Amz-Target: OpenSearchServerless.CreateCollection`
- CLI: `aws opensearchserverless create-collection`
- boto3: `create_collection` (client `opensearchserverless`)
- IAM actions: `aoss:AddCollectionToCollectionGroup`, `aoss:CreateCollection`, `aoss:TagResource`
- Idempotent

Request (`CreateCollectionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 3..64; pattern `^[a-z][a-z0-9_-]+$` | Name of the collection. |
| `type` | string | no |  | The type of collection. |
| `description` | string | no | length ..1000 | Description of the collection. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..50 | An arbitrary set of tags (key–value pairs) to associate with the OpenSearch Serverless collection. |
| `standbyReplicas` | string | no |  | Indicates whether standby replicas should be used for a collection. |
| `vectorOptions` | [VectorOptions](shapes-1.md#vectoroptions) | no |  | Configuration options for vector search capabilities in the collection. |
| `collectionGroupName` | string | no | length 3..32; pattern `^[a-z][a-z0-9-]+$` | The name of the collection group to associate with the collection. |
| `encryptionConfig` | [EncryptionConfig](shapes-1.md#encryptionconfig) | no |  | Encryption settings for the collection. |
| `deletionProtection` | string | no |  | Indicates whether to enable deletion protection for the collection. When set to `ENABLED`, the collection cannot be deleted. |
| `clientToken` | string | no | length 1..512 | Unique, case-sensitive identifier to ensure idempotency of the request. |

Response (`CreateCollectionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `createCollectionDetail` | [CreateCollectionDetail](shapes-1.md#createcollectiondetail) |  | Details about the collection. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`OcuLimitExceededException`](shapes-1.md#oculimitexceededexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateCollectionGroup`

- Creates a collection group within OpenSearch Serverless. Collection groups let you manage OpenSearch Compute Units (OCUs) at a group level, with multiple collections sharing the group's capacity limits.<br>For more information, see [Managing collection groups](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/serverless-collection-groups.html).
- HTTP: `POST /` with `X-Amz-Target: OpenSearchServerless.CreateCollectionGroup`
- CLI: `aws opensearchserverless create-collection-group`
- boto3: `create_collection_group` (client `opensearchserverless`)
- IAM actions: `aoss:CreateCollectionGroup`, `aoss:TagResource`
- Idempotent

Request (`CreateCollectionGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 3..32; pattern `^[a-z][a-z0-9-]+$` | The name of the collection group. |
| `standbyReplicas` | string | yes |  | Indicates whether standby replicas should be used for a collection group. |
| `description` | string | no | length ..1000 | A description of the collection group. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..50 | An arbitrary set of tags (key–value pairs) to associate with the OpenSearch Serverless collection group. |
| `capacityLimits` | [CollectionGroupCapacityLimits](shapes-1.md#collectiongroupcapacitylimits) | no |  | The capacity limits for the collection group, in OpenSearch Compute Units (OCUs). These limits control the maximum and minimum capacity for collections within the group. |
| `generation` | string | no |  | The generation of Amazon OpenSearch Serverless for the collection group. Valid values are `CLASSIC` and `NEXTGEN`. |
| `clientToken` | string | no | length 1..512 | Unique, case-sensitive identifier to ensure idempotency of the request. |

Response (`CreateCollectionGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `createCollectionGroupDetail` | [CreateCollectionGroupDetail](shapes-1.md#createcollectiongroupdetail) |  | Details about the created collection group. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateIndex`

- Creates an index within an OpenSearch Serverless collection. Unlike other OpenSearch indexes, indexes created by this API are automatically configured to conduct automatic semantic enrichment ingestion and search. For more information, see [About automatic semantic enrichment](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/serverless-manage.html#serverless-semantic-enrichment) in the OpenSearch User Guide.
- HTTP: `POST /` with `X-Amz-Target: OpenSearchServerless.CreateIndex`
- CLI: `aws opensearchserverless create-index`
- boto3: `create_index` (client `opensearchserverless`)
- IAM actions: `aoss:CreateIndex`
- Idempotent

Request (`CreateIndexRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 3..40; pattern `^[a-z0-9]{3,40}$` | The unique identifier of the collection in which to create the index. |
| `indexName` | string | yes |  | The name of the index to create. Index names must be lowercase and can't begin with underscores (\_) or hyphens (-). |
| `indexSchema` | document | no |  | The JSON schema definition for the index, including field mappings and settings. |

Response (`CreateIndexResponse`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateIngestionJob`

- Creates an ingestion job that performs a one-time bulk ingestion of data from an Amazon S3 bucket into an index in an OpenSearch Serverless collection. An ingestion job scans the source bucket, indexes the documents it finds, and then completes. To continuously ingest new data as it arrives, use `CreateIngestionStream` instead.
- HTTP: `POST /` with `X-Amz-Target: OpenSearchServerless.CreateIngestionJob`
- CLI: `aws opensearchserverless create-ingestion-job`
- boto3: `create_ingestion_job` (client `opensearchserverless`)
- IAM actions: `aoss:CreateIngestionJob`, `aoss:TagResource`
- Idempotent

Request (`CreateIngestionJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `collectionId` | string | yes | length 3..40; pattern `^[a-z0-9]{3,40}$` | The unique identifier of the collection to ingest data into. |
| `ingestionJobName` | string | yes | length 3..32; pattern `^[a-z][a-z0-9-]*$` | The name of the ingestion job. The name must be unique within the collection. |
| `indexName` | string | yes | length 1..255; pattern `^[a-z0-9.][a-z0-9._-]*$` | The name of the index to ingest documents into. |
| `failureIndexName` | string | no | length 1..255; pattern `^[a-z0-9.][a-z0-9._-]*$` | The name of the index where documents that fail to be ingested are recorded. |
| `source` | [IngestionJobSource](shapes-1.md#ingestionjobsource) | yes |  | The Amazon S3 source to ingest data from. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..50 | An arbitrary set of tags (key–value pairs) to associate with the ingestion job. |
| `clientToken` | string | no | length 1..512 | Unique, case-sensitive identifier to ensure idempotency of the request. |

Response (`CreateIngestionJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ingestionJobDetail` | [IngestionJobDetail](shapes-1.md#ingestionjobdetail) |  | Details about the created ingestion job. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateIngestionStream`

- Creates an ingestion stream that continuously ingests data from an Amazon S3 bucket into an index in an OpenSearch Serverless collection. An ingestion stream processes Amazon S3 event notifications delivered to an Amazon SQS queue and ingests new objects as they arrive. The stream continues to ingest data until you delete it. To perform a one-time bulk ingestion instead, use `CreateIngestionJob`.
- HTTP: `POST /` with `X-Amz-Target: OpenSearchServerless.CreateIngestionStream`
- CLI: `aws opensearchserverless create-ingestion-stream`
- boto3: `create_ingestion_stream` (client `opensearchserverless`)
- IAM actions: `aoss:CreateIngestionStream`, `aoss:TagResource`, `iam:PassRole`
- Idempotent

Request (`CreateIngestionStreamRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `collectionId` | string | yes | length 3..40; pattern `^[a-z0-9]{3,40}$` | The unique identifier of the collection to ingest data into. |
| `ingestionStreamName` | string | yes | length 3..32; pattern `^[a-z][a-z0-9-]*$` | The name of the ingestion stream. The name must be unique within the collection. |
| `indexName` | string | yes | length 1..255; pattern `^[a-z0-9.][a-z0-9._-]*$` | The name of the index to ingest documents into. |
| `failureIndexName` | string | no | length 1..255; pattern `^[a-z0-9.][a-z0-9._-]*$` | The name of the index where documents that fail to be ingested are recorded. |
| `source` | [IngestionStreamSource](shapes-1.md#ingestionstreamsource) | yes |  | The Amazon S3 source to ingest data from, including the Amazon SQS queue that receives S3 event notifications. |
| `roleArn` | string | yes | length 20..2048; pattern `^arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso\|aws-iso-b\|aws-iso-c\|aws-iso-d\|aws-iso-e):iam::\d{12}:role/.+$` | The Amazon Resource Name (ARN) of the IAM role that OpenSearch Serverless assumes to read data from the source. The role must be in the same account as the collection. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..50 | An arbitrary set of tags (key–value pairs) to associate with the ingestion stream. |
| `clientToken` | string | no | length 1..512 | Unique, case-sensitive identifier to ensure idempotency of the request. |

Response (`CreateIngestionStreamResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ingestionStreamDetail` | [IngestionStreamDetail](shapes-1.md#ingestionstreamdetail) |  | Details about the created ingestion stream. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateLifecyclePolicy`

- Creates a lifecyle policy to be applied to OpenSearch Serverless indexes. Lifecycle policies define the number of days or hours to retain the data on an OpenSearch Serverless index. For more information, see [Creating data lifecycle policies](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/serverless-lifecycle.html#serverless-lifecycle-create).
- HTTP: `POST /` with `X-Amz-Target: OpenSearchServerless.CreateLifecyclePolicy`
- CLI: `aws opensearchserverless create-lifecycle-policy`
- boto3: `create_lifecycle_policy` (client `opensearchserverless`)
- IAM actions: `aoss:CreateLifecyclePolicy`
- Idempotent

Request (`CreateLifecyclePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | yes |  | The type of lifecycle policy. |
| `name` | string | yes | length 3..32; pattern `^[a-z][a-z0-9-]+$` | The name of the lifecycle policy. |
| `description` | string | no | length 0..1000 | A description of the lifecycle policy. |
| `policy` | string | yes | length 1..20480; pattern `[\u0009\u000A\u000D\u0020-\u007E\u00A1-\u00FF]+` | The JSON policy document to use as the content for the lifecycle policy. |
| `clientToken` | string | no | length 1..512 | A unique, case-sensitive identifier to ensure idempotency of the request. |

Response (`CreateLifecyclePolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `lifecyclePolicyDetail` | [LifecyclePolicyDetail](shapes-1.md#lifecyclepolicydetail) |  | Details about the created lifecycle policy. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateSecurityConfig`

- Specifies a security configuration for OpenSearch Serverless. For more information, see [SAML authentication for Amazon OpenSearch Serverless](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/serverless-saml.html).
- HTTP: `POST /` with `X-Amz-Target: OpenSearchServerless.CreateSecurityConfig`
- CLI: `aws opensearchserverless create-security-config`
- boto3: `create_security_config` (client `opensearchserverless`)
- IAM actions: `aoss:CreateSecurityConfig`
- Idempotent

Request (`CreateSecurityConfigRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | yes |  | The type of security configuration. |
| `name` | string | yes | length 3..32; pattern `^[a-z][a-z0-9-]+$` | The name of the security configuration. |
| `description` | string | no | length 1..1000 | A description of the security configuration. |
| `samlOptions` | [SamlConfigOptions](shapes-1.md#samlconfigoptions) | no |  | Describes SAML options in the form of a key-value map. This field is required if you specify `SAML` for the `type` parameter. |
| `iamIdentityCenterOptions` | [CreateIamIdentityCenterConfigOptions](shapes-1.md#createiamidentitycenterconfigoptions) | no |  | Describes IAM Identity Center options in the form of a key-value map. This field is required if you specify `iamidentitycenter` for the `type` parameter. |
| `iamFederationOptions` | [IamFederationConfigOptions](shapes-1.md#iamfederationconfigoptions) | no |  | Describes IAM federation options in the form of a key-value map. This field is required if you specify `iamFederation` for the `type` parameter. |
| `clientToken` | string | no | length 1..512 | Unique, case-sensitive identifier to ensure idempotency of the request. |

Response (`CreateSecurityConfigResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `securityConfigDetail` | [SecurityConfigDetail](shapes-1.md#securityconfigdetail) |  | Details about the created security configuration. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateSecurityPolicy`

- Creates a security policy to be used by one or more OpenSearch Serverless collections. Security policies provide access to a collection and its OpenSearch Dashboards endpoint from public networks or specific VPC endpoints. They also allow you to secure a collection with a KMS encryption key. For more information, see [Network access for Amazon OpenSearch Serverless](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/serverless-network.html) and [Encryption at rest for Amazon OpenSearch Serverless](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/serverless-encryption.html).
- HTTP: `POST /` with `X-Amz-Target: OpenSearchServerless.CreateSecurityPolicy`
- CLI: `aws opensearchserverless create-security-policy`
- boto3: `create_security_policy` (client `opensearchserverless`)
- IAM actions: `aoss:CreateSecurityPolicy`
- Idempotent

Request (`CreateSecurityPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | yes |  | The type of security policy. |
| `name` | string | yes | length 3..32; pattern `^[a-z][a-z0-9-]+$` | The name of the policy. |
| `description` | string | no | length 0..1000 | A description of the policy. Typically used to store information about the permissions defined in the policy. |
| `policy` | string | yes | length 1..20480; pattern `[\u0009\u000A\u000D\u0020-\u007E\u00A1-\u00FF]+` | The JSON policy document to use as the content for the new policy. |
| `clientToken` | string | no | length 1..512 | Unique, case-sensitive identifier to ensure idempotency of the request. |

Response (`CreateSecurityPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `securityPolicyDetail` | [SecurityPolicyDetail](shapes-1.md#securitypolicydetail) |  | Details about the created security policy. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateVpcEndpoint`

- Creates an OpenSearch Serverless-managed interface VPC endpoint. For more information, see [Access Amazon OpenSearch Serverless using an interface endpoint](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/serverless-vpc.html).
- HTTP: `POST /` with `X-Amz-Target: OpenSearchServerless.CreateVpcEndpoint`
- CLI: `aws opensearchserverless create-vpc-endpoint`
- boto3: `create_vpc_endpoint` (client `opensearchserverless`)
- IAM actions: `aoss:CreateVpcEndpoint`
- Idempotent

Request (`CreateVpcEndpointRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 3..32; pattern `^[a-z][a-z0-9-]+$` | The name of the interface endpoint. |
| `vpcId` | string | yes | length 1..255; pattern `^vpc-[0-9a-z]*$` | The ID of the VPC from which you'll access OpenSearch Serverless. |
| `subnetIds` | list<string> | yes | length 1.. | The ID of one or more subnets from which you'll access OpenSearch Serverless. |
| `securityGroupIds` | list<string> | no | length 1..5 | The unique identifiers of the security groups that define the ports, protocols, and sources for inbound traffic that you are authorizing into your endpoint. |
| `clientToken` | string | no | length 1..512 | Unique, case-sensitive identifier to ensure idempotency of the request. |

Response (`CreateVpcEndpointResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `createVpcEndpointDetail` | [CreateVpcEndpointDetail](shapes-1.md#createvpcendpointdetail) |  | Details about the created interface VPC endpoint. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteAccessPolicy`

- Deletes an OpenSearch Serverless access policy. For more information, see [Data access control for Amazon OpenSearch Serverless](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/serverless-data-access.html).
- HTTP: `POST /` with `X-Amz-Target: OpenSearchServerless.DeleteAccessPolicy`
- CLI: `aws opensearchserverless delete-access-policy`
- boto3: `delete_access_policy` (client `opensearchserverless`)
- IAM actions: `aoss:DeleteAccessPolicy`
- Idempotent

Request (`DeleteAccessPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | yes |  | The type of policy. |
| `name` | string | yes | length 3..32; pattern `^[a-z][a-z0-9-]+$` | The name of the policy to delete. |
| `clientToken` | string | no | length 1..512 | Unique, case-sensitive identifier to ensure idempotency of the request. |

Response (`DeleteAccessPolicyResponse`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteCollection`

- Deletes an OpenSearch Serverless collection. For more information, see [Creating and managing Amazon OpenSearch Serverless collections](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/serverless-manage.html).
- HTTP: `POST /` with `X-Amz-Target: OpenSearchServerless.DeleteCollection`
- CLI: `aws opensearchserverless delete-collection`
- boto3: `delete_collection` (client `opensearchserverless`)
- IAM actions: `aoss:DeleteCollection`
- Idempotent

Request (`DeleteCollectionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 3..40; pattern `^[a-z0-9]{3,40}$` | The unique identifier of the collection. For example, `1iu5usc406kd`. The ID is part of the collection endpoint. You can also retrieve it using the [ListCollections](https://docs.aws.amazon.com/opensearch-service/latest/ServerlessAPIReference/API_ListCollections.html) API. |
| `clientToken` | string | no | length 1..512 | A unique, case-sensitive identifier to ensure idempotency of the request. |

Response (`DeleteCollectionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `deleteCollectionDetail` | [DeleteCollectionDetail](shapes-1.md#deletecollectiondetail) |  | Details of the deleted collection. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteCollectionGroup`

- Deletes a collection group. You can only delete empty collection groups that contain no collections. For more information, see [Creating and managing Amazon OpenSearch Serverless collections](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/serverless-manage.html).
- HTTP: `POST /` with `X-Amz-Target: OpenSearchServerless.DeleteCollectionGroup`
- CLI: `aws opensearchserverless delete-collection-group`
- boto3: `delete_collection_group` (client `opensearchserverless`)
- IAM actions: `aoss:DeleteCollectionGroup`
- Idempotent

Request (`DeleteCollectionGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 3..40; pattern `^[a-z0-9]{3,40}$` | The unique identifier of the collection group to delete. |
| `clientToken` | string | no | length 1..512 | Unique, case-sensitive identifier to ensure idempotency of the request. |

Response (`DeleteCollectionGroupResponse`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteIndex`

- Deletes an index from an OpenSearch Serverless collection. Be aware that the index might be configured to conduct automatic semantic enrichment ingestion and search. For more information, see [About automatic semantic enrichment](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/serverless-manage.html#serverless-semantic-enrichment).
- HTTP: `POST /` with `X-Amz-Target: OpenSearchServerless.DeleteIndex`
- CLI: `aws opensearchserverless delete-index`
- boto3: `delete_index` (client `opensearchserverless`)
- IAM actions: `aoss:DeleteIndex`
- Idempotent

Request (`DeleteIndexRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 3..40; pattern `^[a-z0-9]{3,40}$` | The unique identifier of the collection containing the index to delete. |
| `indexName` | string | yes |  | The name of the index to delete. |

Response (`DeleteIndexResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteIngestionStream`

- Deletes an ingestion stream. Documents that were already indexed by the stream remain in the index.
- HTTP: `POST /` with `X-Amz-Target: OpenSearchServerless.DeleteIngestionStream`
- CLI: `aws opensearchserverless delete-ingestion-stream`
- boto3: `delete_ingestion_stream` (client `opensearchserverless`)
- IAM actions: `aoss:DeleteIngestionStream`
- Idempotent

Request (`DeleteIngestionStreamRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `collectionId` | string | yes | length 3..40; pattern `^[a-z0-9]{3,40}$` | The unique identifier of the collection that the ingestion stream belongs to. |
| `ingestionStreamId` | string | yes | length 20..64; pattern `^[a-z0-9]+$` | The unique identifier of the ingestion stream to delete. |
| `clientToken` | string | no | length 1..512 | Unique, case-sensitive identifier to ensure idempotency of the request. |

Response (`DeleteIngestionStreamResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ingestionStreamId` | string | length 20..64; pattern `^[a-z0-9]+$` | The unique identifier of the deleted ingestion stream. |
| `collectionId` | string | length 3..40; pattern `^[a-z0-9]{3,40}$` | The unique identifier of the collection that the ingestion stream belonged to. |
| `ingestionStreamName` | string | length 3..32; pattern `^[a-z][a-z0-9-]*$` | The name of the deleted ingestion stream. |
| `status` | string |  | The current status of the ingestion stream. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteLifecyclePolicy`

- Deletes an OpenSearch Serverless lifecycle policy. For more information, see [Deleting data lifecycle policies](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/serverless-lifecycle.html#serverless-lifecycle-delete).
- HTTP: `POST /` with `X-Amz-Target: OpenSearchServerless.DeleteLifecyclePolicy`
- CLI: `aws opensearchserverless delete-lifecycle-policy`
- boto3: `delete_lifecycle_policy` (client `opensearchserverless`)
- IAM actions: `aoss:DeleteLifecyclePolicy`
- Idempotent

Request (`DeleteLifecyclePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | yes |  | The type of lifecycle policy. |
| `name` | string | yes | length 3..32; pattern `^[a-z][a-z0-9-]+$` | The name of the policy to delete. |
| `clientToken` | string | no | length 1..512 | Unique, case-sensitive identifier to ensure idempotency of the request. |

Response (`DeleteLifecyclePolicyResponse`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteSecurityConfig`

- Deletes a security configuration for OpenSearch Serverless. For more information, see [SAML authentication for Amazon OpenSearch Serverless](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/serverless-saml.html).
- HTTP: `POST /` with `X-Amz-Target: OpenSearchServerless.DeleteSecurityConfig`
- CLI: `aws opensearchserverless delete-security-config`
- boto3: `delete_security_config` (client `opensearchserverless`)
- IAM actions: `aoss:DeleteSecurityConfig`
- Idempotent

Request (`DeleteSecurityConfigRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 1..100 | The security configuration identifier. For SAML the ID will be `saml/<accountId>/<idpProviderName>`. For example, `saml/123456789123/OKTADev`. |
| `clientToken` | string | no | length 1..512 | Unique, case-sensitive identifier to ensure idempotency of the request. |

Response (`DeleteSecurityConfigResponse`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteSecurityPolicy`

- Deletes an OpenSearch Serverless security policy.
- HTTP: `POST /` with `X-Amz-Target: OpenSearchServerless.DeleteSecurityPolicy`
- CLI: `aws opensearchserverless delete-security-policy`
- boto3: `delete_security_policy` (client `opensearchserverless`)
- IAM actions: `aoss:DeleteSecurityPolicy`
- Idempotent

Request (`DeleteSecurityPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | yes |  | The type of policy. |
| `name` | string | yes | length 3..32; pattern `^[a-z][a-z0-9-]+$` | The name of the policy to delete. |
| `clientToken` | string | no | length 1..512 | Unique, case-sensitive identifier to ensure idempotency of the request. |

Response (`DeleteSecurityPolicyResponse`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteVpcEndpoint`

- Deletes an OpenSearch Serverless-managed interface endpoint. For more information, see [Access Amazon OpenSearch Serverless using an interface endpoint](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/serverless-vpc.html).
- HTTP: `POST /` with `X-Amz-Target: OpenSearchServerless.DeleteVpcEndpoint`
- CLI: `aws opensearchserverless delete-vpc-endpoint`
- boto3: `delete_vpc_endpoint` (client `opensearchserverless`)
- IAM actions: `aoss:DeleteVpcEndpoint`
- Idempotent

Request (`DeleteVpcEndpointRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 1..255; pattern `^vpce-[0-9a-z]*$` | The VPC endpoint identifier. |
| `clientToken` | string | no | length 1..512 | Unique, case-sensitive identifier to ensure idempotency of the request. |

Response (`DeleteVpcEndpointResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `deleteVpcEndpointDetail` | [DeleteVpcEndpointDetail](shapes-1.md#deletevpcendpointdetail) |  | Details about the deleted endpoint. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetAccessPolicy`

- Returns an OpenSearch Serverless access policy. For more information, see [Data access control for Amazon OpenSearch Serverless](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/serverless-data-access.html).
- HTTP: `POST /` with `X-Amz-Target: OpenSearchServerless.GetAccessPolicy`
- CLI: `aws opensearchserverless get-access-policy`
- boto3: `get_access_policy` (client `opensearchserverless`)
- IAM actions: `aoss:GetAccessPolicy`
- Read-only

Request (`GetAccessPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | yes |  | Tye type of policy. Currently, the only supported value is `data`. |
| `name` | string | yes | length 3..32; pattern `^[a-z][a-z0-9-]+$` | The name of the access policy. |

Response (`GetAccessPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `accessPolicyDetail` | [AccessPolicyDetail](shapes-1.md#accesspolicydetail) |  | Details about the requested access policy. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetAccountSettings`

- Returns account-level settings related to OpenSearch Serverless.
- HTTP: `POST /` with `X-Amz-Target: OpenSearchServerless.GetAccountSettings`
- CLI: `aws opensearchserverless get-account-settings`
- boto3: `get_account_settings` (client `opensearchserverless`)
- IAM actions: `aoss:GetAccountSettings`
- Read-only

Request (`GetAccountSettingsRequest`):

(no members)

Response (`GetAccountSettingsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `accountSettingsDetail` | [AccountSettingsDetail](shapes-1.md#accountsettingsdetail) |  | OpenSearch Serverless-related details for the current account. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetIndex`

- Retrieves information about an index in an OpenSearch Serverless collection, including its schema definition. The index might be configured to conduct automatic semantic enrichment ingestion and search. For more information, see [About automatic semantic enrichment](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/serverless-manage.html#serverless-semantic-enrichment).
- HTTP: `POST /` with `X-Amz-Target: OpenSearchServerless.GetIndex`
- CLI: `aws opensearchserverless get-index`
- boto3: `get_index` (client `opensearchserverless`)
- IAM actions: `aoss:GetIndex`
- Read-only

Request (`GetIndexRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 3..40; pattern `^[a-z0-9]{3,40}$` | The unique identifier of the collection containing the index. |
| `indexName` | string | yes |  | The name of the index to retrieve information about. |

Response (`GetIndexResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `indexSchema` | document |  | The JSON schema definition for the index, including field mappings and settings. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetIngestionJob`

- Returns information about an ingestion job, including its configuration, status, and processing state.
- HTTP: `POST /` with `X-Amz-Target: OpenSearchServerless.GetIngestionJob`
- CLI: `aws opensearchserverless get-ingestion-job`
- boto3: `get_ingestion_job` (client `opensearchserverless`)
- IAM actions: `aoss:GetIngestionJob`
- Read-only

Request (`GetIngestionJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `collectionId` | string | yes | length 3..40; pattern `^[a-z0-9]{3,40}$` | The unique identifier of the collection that the ingestion job belongs to. |
| `ingestionJobId` | string | yes | length 20..64; pattern `^[a-z0-9]+$` | The unique identifier of the ingestion job to retrieve. |

Response (`GetIngestionJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ingestionJobDetail` | [IngestionJobDetail](shapes-1.md#ingestionjobdetail) |  | Details about the requested ingestion job. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetIngestionStream`

- Returns information about an ingestion stream, including its configuration, status, and processing state.
- HTTP: `POST /` with `X-Amz-Target: OpenSearchServerless.GetIngestionStream`
- CLI: `aws opensearchserverless get-ingestion-stream`
- boto3: `get_ingestion_stream` (client `opensearchserverless`)
- IAM actions: `aoss:GetIngestionStream`
- Read-only

Request (`GetIngestionStreamRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `collectionId` | string | yes | length 3..40; pattern `^[a-z0-9]{3,40}$` | The unique identifier of the collection that the ingestion stream belongs to. |
| `ingestionStreamId` | string | yes | length 20..64; pattern `^[a-z0-9]+$` | The unique identifier of the ingestion stream to retrieve. |

Response (`GetIngestionStreamResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ingestionStreamDetail` | [IngestionStreamDetail](shapes-1.md#ingestionstreamdetail) |  | Details about the requested ingestion stream. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetPoliciesStats`

- Returns statistical information about your OpenSearch Serverless access policies, security configurations, and security policies.
- HTTP: `POST /` with `X-Amz-Target: OpenSearchServerless.GetPoliciesStats`
- CLI: `aws opensearchserverless get-policies-stats`
- boto3: `get_policies_stats` (client `opensearchserverless`)
- IAM actions: `aoss:GetPoliciesStats`
- Read-only

Request (`GetPoliciesStatsRequest`):

(no members)

Response (`GetPoliciesStatsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AccessPolicyStats` | [AccessPolicyStats](shapes-1.md#accesspolicystats) |  | Information about the data access policies in your account. |
| `SecurityPolicyStats` | [SecurityPolicyStats](shapes-1.md#securitypolicystats) |  | Information about the security policies in your account. |
| `SecurityConfigStats` | [SecurityConfigStats](shapes-1.md#securityconfigstats) |  | Information about the security configurations in your account. |
| `LifecyclePolicyStats` | [LifecyclePolicyStats](shapes-1.md#lifecyclepolicystats) |  | Information about the lifecycle policies in your account. |
| `TotalPolicyCount` | long |  | The total number of OpenSearch Serverless security policies and configurations in your account. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception)

### `GetSecurityConfig`

- Returns information about an OpenSearch Serverless security configuration. For more information, see [SAML authentication for Amazon OpenSearch Serverless](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/serverless-saml.html).
- HTTP: `POST /` with `X-Amz-Target: OpenSearchServerless.GetSecurityConfig`
- CLI: `aws opensearchserverless get-security-config`
- boto3: `get_security_config` (client `opensearchserverless`)
- IAM actions: `aoss:GetSecurityConfig`
- Read-only

Request (`GetSecurityConfigRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 1..100 | The unique identifier of the security configuration. |

Response (`GetSecurityConfigResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `securityConfigDetail` | [SecurityConfigDetail](shapes-1.md#securityconfigdetail) |  | Details of the requested security configuration. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetSecurityPolicy`

- Returns information about a configured OpenSearch Serverless security policy. For more information, see [Network access for Amazon OpenSearch Serverless](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/serverless-network.html) and [Encryption at rest for Amazon OpenSearch Serverless](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/serverless-encryption.html).
- HTTP: `POST /` with `X-Amz-Target: OpenSearchServerless.GetSecurityPolicy`
- CLI: `aws opensearchserverless get-security-policy`
- boto3: `get_security_policy` (client `opensearchserverless`)
- IAM actions: `aoss:GetSecurityPolicy`
- Read-only

Request (`GetSecurityPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | yes |  | The type of security policy. |
| `name` | string | yes | length 3..32; pattern `^[a-z][a-z0-9-]+$` | The name of the security policy. |

Response (`GetSecurityPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `securityPolicyDetail` | [SecurityPolicyDetail](shapes-1.md#securitypolicydetail) |  | Details about the requested security policy. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListAccessPolicies`

- Returns information about a list of OpenSearch Serverless access policies.
- HTTP: `POST /` with `X-Amz-Target: OpenSearchServerless.ListAccessPolicies`
- CLI: `aws opensearchserverless list-access-policies`
- boto3: `list_access_policies` (client `opensearchserverless`)
- IAM actions: `aoss:ListAccessPolicies`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, maxResults `maxResults`
- Read-only

Request (`ListAccessPoliciesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | yes |  | The type of access policy. |
| `resource` | list<string> | no | length 1..1000 | Resource filters (can be collections or indexes) that policies can apply to. |
| `nextToken` | string | no |  | If your initial `ListAccessPolicies` operation returns a `nextToken`, you can include the returned `nextToken` in subsequent `ListAccessPolicies` operations, which returns results in the next page. |
| `maxResults` | integer | no | range 1..100 | An optional parameter that specifies the maximum number of results to return. You can use `nextToken` to get the next page of results. The default is 20. |

Response (`ListAccessPoliciesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `accessPolicySummaries` | list<[AccessPolicySummary](shapes-1.md#accesspolicysummary)> |  | Details about the requested access policies. |
| `nextToken` | string |  | When `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListCollectionGroups`

- Returns a list of collection groups. For more information, see [Creating and managing Amazon OpenSearch Serverless collections](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/serverless-manage.html).
- HTTP: `POST /` with `X-Amz-Target: OpenSearchServerless.ListCollectionGroups`
- CLI: `aws opensearchserverless list-collection-groups`
- boto3: `list_collection_groups` (client `opensearchserverless`)
- IAM actions: `aoss:ListCollectionGroups`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, maxResults `maxResults`
- Read-only

Request (`ListCollectionGroupsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no |  | If your initial `ListCollectionGroups` operation returns a `nextToken`, you can include the returned `nextToken` in subsequent `ListCollectionGroups` operations, which returns results in the next page. |
| `maxResults` | integer | no | range 1..100 | The maximum number of results to return. Default is 20. You can use `nextToken` to get the next page of results. |

Response (`ListCollectionGroupsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `collectionGroupSummaries` | list<[CollectionGroupSummary](shapes-1.md#collectiongroupsummary)> |  | Details about each collection group. |
| `nextToken` | string |  | When `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListCollections`

- Lists all OpenSearch Serverless collections. For more information, see [Creating and managing Amazon OpenSearch Serverless collections](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/serverless-manage.html).<br>Note:<br>Make sure to include an empty request body {} if you don't include any collection filters in the request.
- HTTP: `POST /` with `X-Amz-Target: OpenSearchServerless.ListCollections`
- CLI: `aws opensearchserverless list-collections`
- boto3: `list_collections` (client `opensearchserverless`)
- IAM actions: `aoss:ListCollections`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, maxResults `maxResults`
- Read-only

Request (`ListCollectionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `collectionFilters` | [CollectionFilters](shapes-1.md#collectionfilters) | no |  | A list of filter names and values that you can use for requests. |
| `nextToken` | string | no |  | If your initial `ListCollections` operation returns a `nextToken`, you can include the returned `nextToken` in subsequent `ListCollections` operations, which returns results in the next page. |
| `maxResults` | integer | no | range 1..100 | The maximum number of results to return. Default is 20. You can use `nextToken` to get the next page of results. |

Response (`ListCollectionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `collectionSummaries` | list<[CollectionSummary](shapes-1.md#collectionsummary)> |  | Details about each collection. |
| `nextToken` | string |  | When `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListIngestionJobs`

- Returns a list of ingestion jobs in a collection.
- HTTP: `POST /` with `X-Amz-Target: OpenSearchServerless.ListIngestionJobs`
- CLI: `aws opensearchserverless list-ingestion-jobs`
- boto3: `list_ingestion_jobs` (client `opensearchserverless`)
- IAM actions: `aoss:ListIngestionJobs`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, maxResults `maxResults`, items `ingestionJobSummaries`
- Read-only

Request (`ListIngestionJobsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `collectionId` | string | yes | length 3..40; pattern `^[a-z0-9]{3,40}$` | The unique identifier of the collection to list ingestion jobs for. |
| `nextToken` | string | no |  | If your initial `ListIngestionJobs` operation returns a `nextToken`, you can include the returned `nextToken` in subsequent `ListIngestionJobs` operations, which returns results in the next page. |
| `maxResults` | integer | no | range 1..100 | The maximum number of results to return. Valid values are 1–100. If you don't specify a value, the default is 100. You can use `nextToken` to get the next page of results.<br>A response can contain fewer results than `maxResults`, or no results, and still include a `nextToken`. To retrieve all results, continue to make the call with the returned `nextToken` until no `nextToken` is returned. |

Response (`ListIngestionJobsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ingestionJobSummaries` | list<[IngestionJobSummary](shapes-1.md#ingestionjobsummary)> |  | Summary information about each ingestion job. |
| `nextToken` | string |  | When `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListIngestionStreams`

- Returns a list of ingestion streams in a collection.
- HTTP: `POST /` with `X-Amz-Target: OpenSearchServerless.ListIngestionStreams`
- CLI: `aws opensearchserverless list-ingestion-streams`
- boto3: `list_ingestion_streams` (client `opensearchserverless`)
- IAM actions: `aoss:ListIngestionStreams`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, maxResults `maxResults`, items `ingestionStreamSummaries`
- Read-only

Request (`ListIngestionStreamsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `collectionId` | string | yes | length 3..40; pattern `^[a-z0-9]{3,40}$` | The unique identifier of the collection to list ingestion streams for. |
| `nextToken` | string | no |  | If your initial `ListIngestionStreams` operation returns a `nextToken`, you can include the returned `nextToken` in subsequent `ListIngestionStreams` operations, which returns results in the next page. |
| `maxResults` | integer | no | range 1..100 | The maximum number of results to return. Valid values are 1–100. If you don't specify a value, the default is 100. You can use `nextToken` to get the next page of results.<br>A response can contain fewer results than `maxResults`, or no results, and still include a `nextToken`. To retrieve all results, continue to make the call with the returned `nextToken` until no `nextToken` is returned. |

Response (`ListIngestionStreamsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ingestionStreamSummaries` | list<[IngestionStreamSummary](shapes-1.md#ingestionstreamsummary)> |  | Summary information about each ingestion stream. |
| `nextToken` | string |  | When `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListLifecyclePolicies`

- Returns a list of OpenSearch Serverless lifecycle policies. For more information, see [Viewing data lifecycle policies](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/serverless-lifecycle.html#serverless-lifecycle-list).
- HTTP: `POST /` with `X-Amz-Target: OpenSearchServerless.ListLifecyclePolicies`
- CLI: `aws opensearchserverless list-lifecycle-policies`
- boto3: `list_lifecycle_policies` (client `opensearchserverless`)
- IAM actions: `aoss:ListLifecyclePolicies`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, maxResults `maxResults`
- Read-only

Request (`ListLifecyclePoliciesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | yes |  | The type of lifecycle policy. |
| `resources` | list<string> | no | length 1..1000 | Resource filters that policies can apply to. Currently, the only supported resource type is `index`. |
| `nextToken` | string | no |  | If your initial `ListLifecyclePolicies` operation returns a `nextToken`, you can include the returned `nextToken` in subsequent `ListLifecyclePolicies` operations, which returns results in the next page. |
| `maxResults` | integer | no | range 1..100 | An optional parameter that specifies the maximum number of results to return. You can use use `nextToken` to get the next page of results. The default is 10. |

Response (`ListLifecyclePoliciesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `lifecyclePolicySummaries` | list<[LifecyclePolicySummary](shapes-1.md#lifecyclepolicysummary)> |  | Details about the requested lifecycle policies. |
| `nextToken` | string |  | When `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListSecurityConfigs`

- Returns information about configured OpenSearch Serverless security configurations. For more information, see [SAML authentication for Amazon OpenSearch Serverless](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/serverless-saml.html).
- HTTP: `POST /` with `X-Amz-Target: OpenSearchServerless.ListSecurityConfigs`
- CLI: `aws opensearchserverless list-security-configs`
- boto3: `list_security_configs` (client `opensearchserverless`)
- IAM actions: `aoss:ListSecurityConfigs`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, maxResults `maxResults`
- Read-only

Request (`ListSecurityConfigsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | yes |  | The type of security configuration. |
| `nextToken` | string | no |  | If your initial `ListSecurityConfigs` operation returns a `nextToken`, you can include the returned `nextToken` in subsequent `ListSecurityConfigs` operations, which returns results in the next page. |
| `maxResults` | integer | no | range 1..100 | An optional parameter that specifies the maximum number of results to return. You can use `nextToken` to get the next page of results. The default is 20. |

Response (`ListSecurityConfigsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `securityConfigSummaries` | list<[SecurityConfigSummary](shapes-1.md#securityconfigsummary)> |  | Details about the security configurations in your account. |
| `nextToken` | string |  | When `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListSecurityPolicies`

- Returns information about configured OpenSearch Serverless security policies.
- HTTP: `POST /` with `X-Amz-Target: OpenSearchServerless.ListSecurityPolicies`
- CLI: `aws opensearchserverless list-security-policies`
- boto3: `list_security_policies` (client `opensearchserverless`)
- IAM actions: `aoss:ListSecurityPolicies`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, maxResults `maxResults`
- Read-only

Request (`ListSecurityPoliciesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | yes |  | The type of policy. |
| `resource` | list<string> | no | length 1..1000 | Resource filters (can be collection or indexes) that policies can apply to. |
| `nextToken` | string | no |  | If your initial `ListSecurityPolicies` operation returns a `nextToken`, you can include the returned `nextToken` in subsequent `ListSecurityPolicies` operations, which returns results in the next page. |
| `maxResults` | integer | no | range 1..100 | An optional parameter that specifies the maximum number of results to return. You can use `nextToken` to get the next page of results. The default is 20. |

Response (`ListSecurityPoliciesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `securityPolicySummaries` | list<[SecurityPolicySummary](shapes-1.md#securitypolicysummary)> |  | Details about the security policies in your account. |
| `nextToken` | string |  | When `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Returns the tags for an OpenSearch Serverless resource. For more information, see [Tagging Amazon OpenSearch Serverless collections](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/tag-collection.html).
- HTTP: `POST /` with `X-Amz-Target: OpenSearchServerless.ListTagsForResource`
- CLI: `aws opensearchserverless list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `opensearchserverless`)
- IAM actions: `aoss:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | length 1..1011 | The Amazon Resource Name (ARN) of the resource. The resource must be active (not in the `DELETING` state), and must be owned by the account ID included in the request. |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `tags` | list<[Tag](shapes-1.md#tag)> | length 0..50 | The tags associated with the resource. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListVpcEndpoints`

- Returns the OpenSearch Serverless-managed interface VPC endpoints associated with the current account. For more information, see [Access Amazon OpenSearch Serverless using an interface endpoint](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/serverless-vpc.html).
- HTTP: `POST /` with `X-Amz-Target: OpenSearchServerless.ListVpcEndpoints`
- CLI: `aws opensearchserverless list-vpc-endpoints`
- boto3: `list_vpc_endpoints` (client `opensearchserverless`)
- IAM actions: `aoss:ListVpcEndpoints`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, maxResults `maxResults`
- Read-only

Request (`ListVpcEndpointsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `vpcEndpointFilters` | [VpcEndpointFilters](shapes-1.md#vpcendpointfilters) | no |  | Filter the results according to the current status of the VPC endpoint. Possible statuses are `CREATING`, `DELETING`, `UPDATING`, `ACTIVE`, and `FAILED`. |
| `nextToken` | string | no |  | If your initial `ListVpcEndpoints` operation returns a `nextToken`, you can include the returned `nextToken` in subsequent `ListVpcEndpoints` operations, which returns results in the next page. |
| `maxResults` | integer | no | range 1..100 | An optional parameter that specifies the maximum number of results to return. You can use `nextToken` to get the next page of results. The default is 20. |

Response (`ListVpcEndpointsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `vpcEndpointSummaries` | list<[VpcEndpointSummary](shapes-1.md#vpcendpointsummary)> |  | Details about each VPC endpoint, including the name and current status. |
| `nextToken` | string |  | When `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Associates tags with an OpenSearch Serverless resource. For more information, see [Tagging Amazon OpenSearch Serverless collections](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/tag-collection.html).
- HTTP: `POST /` with `X-Amz-Target: OpenSearchServerless.TagResource`
- CLI: `aws opensearchserverless tag-resource`
- boto3: `tag_resource` (client `opensearchserverless`)
- IAM actions: `aoss:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | length 1..1011 | The Amazon Resource Name (ARN) of the resource. The resource must be active (not in the `DELETING` state), and must be owned by the account ID included in the request. |
| `tags` | list<[Tag](shapes-1.md#tag)> | yes | length 0..50 | A list of tags (key-value pairs) to add to the resource. All tag keys in the request must be unique. |

Response (`TagResourceResponse`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Removes a tag or set of tags from an OpenSearch Serverless resource. For more information, see [Tagging Amazon OpenSearch Serverless collections](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/tag-collection.html).
- HTTP: `POST /` with `X-Amz-Target: OpenSearchServerless.UntagResource`
- CLI: `aws opensearchserverless untag-resource`
- boto3: `untag_resource` (client `opensearchserverless`)
- IAM actions: `aoss:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | length 1..1011 | The Amazon Resource Name (ARN) of the resource to remove tags from. The resource must be active (not in the `DELETING` state), and must be owned by the account ID included in the request. |
| `tagKeys` | list<string> | yes | length 0..50 | The tag or set of tags to remove from the resource. All tag keys in the request must be unique. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateAccessPolicy`

- Updates an OpenSearch Serverless access policy. For more information, see [Data access control for Amazon OpenSearch Serverless](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/serverless-data-access.html).
- HTTP: `POST /` with `X-Amz-Target: OpenSearchServerless.UpdateAccessPolicy`
- CLI: `aws opensearchserverless update-access-policy`
- boto3: `update_access_policy` (client `opensearchserverless`)
- IAM actions: `aoss:UpdateAccessPolicy`
- Idempotent

Request (`UpdateAccessPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | yes |  | The type of policy. |
| `name` | string | yes | length 3..32; pattern `^[a-z][a-z0-9-]+$` | The name of the policy. |
| `policyVersion` | string | yes | length 20..36; pattern `^([0-9a-zA-Z+/]{4})*(([0-9a-zA-Z+/]{2}==)\|([0-9a-zA-Z+/]{3}=))?$` | The version of the policy being updated. |
| `description` | string | no | length 0..1000 | A description of the policy. Typically used to store information about the permissions defined in the policy. |
| `policy` | string | no | length 1..20480; pattern `[\u0009\u000A\u000D\u0020-\u007E\u00A1-\u00FF]+` | The JSON policy document to use as the content for the policy. |
| `clientToken` | string | no | length 1..512 | Unique, case-sensitive identifier to ensure idempotency of the request. |

Response (`UpdateAccessPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `accessPolicyDetail` | [AccessPolicyDetail](shapes-1.md#accesspolicydetail) |  | Details about the updated access policy. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateAccountSettings`

- Update the OpenSearch Serverless settings for the current Amazon Web Services account. For more information, see [Managing capacity limits for Amazon OpenSearch Serverless](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/serverless-scaling.html).
- HTTP: `POST /` with `X-Amz-Target: OpenSearchServerless.UpdateAccountSettings`
- CLI: `aws opensearchserverless update-account-settings`
- boto3: `update_account_settings` (client `opensearchserverless`)
- IAM actions: `aoss:UpdateAccountSettings`

Request (`UpdateAccountSettingsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `capacityLimits` | [CapacityLimits](shapes-1.md#capacitylimits) | no |  |  |

Response (`UpdateAccountSettingsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `accountSettingsDetail` | [AccountSettingsDetail](shapes-1.md#accountsettingsdetail) |  | OpenSearch Serverless-related settings for the current Amazon Web Services account. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateCollection`

- Updates an OpenSearch Serverless collection.
- HTTP: `POST /` with `X-Amz-Target: OpenSearchServerless.UpdateCollection`
- CLI: `aws opensearchserverless update-collection`
- boto3: `update_collection` (client `opensearchserverless`)
- IAM actions: `aoss:UpdateCollection`
- Idempotent

Request (`UpdateCollectionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 3..40; pattern `^[a-z0-9]{3,40}$` | The unique identifier of the collection. |
| `description` | string | no | length ..1000 | A description of the collection. |
| `vectorOptions` | [VectorOptions](shapes-1.md#vectoroptions) | no |  | Configuration options for vector search capabilities in the collection. |
| `deletionProtection` | string | no |  | Indicates whether to enable or disable deletion protection for the collection. When set to `ENABLED`, the collection cannot be deleted. |
| `encryptionConfig` | [EncryptionConfig](shapes-1.md#encryptionconfig) | no |  |  |
| `clientToken` | string | no | length 1..512 | Unique, case-sensitive identifier to ensure idempotency of the request. |

Response (`UpdateCollectionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `updateCollectionDetail` | [UpdateCollectionDetail](shapes-1.md#updatecollectiondetail) |  | Details about the updated collection. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateCollectionGroup`

- Updates the description and capacity limits of a collection group.
- HTTP: `POST /` with `X-Amz-Target: OpenSearchServerless.UpdateCollectionGroup`
- CLI: `aws opensearchserverless update-collection-group`
- boto3: `update_collection_group` (client `opensearchserverless`)
- IAM actions: `aoss:UpdateCollectionGroup`
- Idempotent

Request (`UpdateCollectionGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 3..40; pattern `^[a-z0-9]{3,40}$` | The unique identifier of the collection group to update. |
| `description` | string | no | length ..1000 | A new description for the collection group. |
| `capacityLimits` | [CollectionGroupCapacityLimits](shapes-1.md#collectiongroupcapacitylimits) | no |  | The updated capacity limits for the collection group, in OpenSearch Compute Units (OCUs). Updates to capacity limits are not incremental. Any field not specified resets to its default value. |
| `clientToken` | string | no | length 1..512 | Unique, case-sensitive identifier to ensure idempotency of the request. |

Response (`UpdateCollectionGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `updateCollectionGroupDetail` | [UpdateCollectionGroupDetail](shapes-1.md#updatecollectiongroupdetail) |  | Details about the updated collection group. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateIndex`

- Updates an existing index in an OpenSearch Serverless collection. This operation allows you to modify the index schema, including adding new fields or changing field mappings. You can also enable automatic semantic enrichment ingestion and search. For more information, see [About automatic semantic enrichment](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/serverless-manage.html#serverless-semantic-enrichment).
- HTTP: `POST /` with `X-Amz-Target: OpenSearchServerless.UpdateIndex`
- CLI: `aws opensearchserverless update-index`
- boto3: `update_index` (client `opensearchserverless`)
- IAM actions: `aoss:UpdateIndex`
- Idempotent

Request (`UpdateIndexRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 3..40; pattern `^[a-z0-9]{3,40}$` | The unique identifier of the collection containing the index to update. |
| `indexName` | string | yes |  | The name of the index to update. |
| `indexSchema` | document | no |  | The updated JSON schema definition for the index, including field mappings and settings. |

Response (`UpdateIndexResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateLifecyclePolicy`

- Updates an OpenSearch Serverless access policy. For more information, see [Updating data lifecycle policies](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/serverless-lifecycle.html#serverless-lifecycle-update).
- HTTP: `POST /` with `X-Amz-Target: OpenSearchServerless.UpdateLifecyclePolicy`
- CLI: `aws opensearchserverless update-lifecycle-policy`
- boto3: `update_lifecycle_policy` (client `opensearchserverless`)
- IAM actions: `aoss:UpdateLifecyclePolicy`
- Idempotent

Request (`UpdateLifecyclePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | yes |  | The type of lifecycle policy. |
| `name` | string | yes | length 3..32; pattern `^[a-z][a-z0-9-]+$` | The name of the policy. |
| `policyVersion` | string | yes | length 20..36; pattern `^([0-9a-zA-Z+/]{4})*(([0-9a-zA-Z+/]{2}==)\|([0-9a-zA-Z+/]{3}=))?$` | The version of the policy being updated. |
| `description` | string | no | length 0..1000 | A description of the lifecycle policy. |
| `policy` | string | no | length 1..20480; pattern `[\u0009\u000A\u000D\u0020-\u007E\u00A1-\u00FF]+` | The JSON policy document to use as the content for the lifecycle policy. |
| `clientToken` | string | no | length 1..512 | A unique, case-sensitive identifier to ensure idempotency of the request. |

Response (`UpdateLifecyclePolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `lifecyclePolicyDetail` | [LifecyclePolicyDetail](shapes-1.md#lifecyclepolicydetail) |  | Details about the updated lifecycle policy. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateSecurityConfig`

- Updates a security configuration for OpenSearch Serverless. For more information, see [SAML authentication for Amazon OpenSearch Serverless](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/serverless-saml.html).
- HTTP: `POST /` with `X-Amz-Target: OpenSearchServerless.UpdateSecurityConfig`
- CLI: `aws opensearchserverless update-security-config`
- boto3: `update_security_config` (client `opensearchserverless`)
- IAM actions: `aoss:UpdateSecurityConfig`
- Idempotent

Request (`UpdateSecurityConfigRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 1..100 | The security configuration identifier. For SAML the ID will be `saml/<accountId>/<idpProviderName>`. For example, `saml/123456789123/OKTADev`. |
| `configVersion` | string | yes | length 20..36; pattern `^([0-9a-zA-Z+/]{4})*(([0-9a-zA-Z+/]{2}==)\|([0-9a-zA-Z+/]{3}=))?$` | The version of the security configuration to be updated. You can find the most recent version of a security configuration using the `GetSecurityPolicy` command. |
| `description` | string | no | length 1..1000 | A description of the security configuration. |
| `samlOptions` | [SamlConfigOptions](shapes-1.md#samlconfigoptions) | no |  | SAML options in in the form of a key-value map. |
| `iamIdentityCenterOptionsUpdates` | [UpdateIamIdentityCenterConfigOptions](shapes-1.md#updateiamidentitycenterconfigoptions) | no |  | Describes IAM Identity Center options in the form of a key-value map. |
| `iamFederationOptions` | [IamFederationConfigOptions](shapes-1.md#iamfederationconfigoptions) | no |  | Describes IAM federation options in the form of a key-value map for updating an existing security configuration. Use this field to modify IAM federation settings for the security configuration. |
| `clientToken` | string | no | length 1..512 | Unique, case-sensitive identifier to ensure idempotency of the request. |

Response (`UpdateSecurityConfigResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `securityConfigDetail` | [SecurityConfigDetail](shapes-1.md#securityconfigdetail) |  | Details about the updated security configuration. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateSecurityPolicy`

- Updates an OpenSearch Serverless security policy. For more information, see [Network access for Amazon OpenSearch Serverless](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/serverless-network.html) and [Encryption at rest for Amazon OpenSearch Serverless](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/serverless-encryption.html).
- HTTP: `POST /` with `X-Amz-Target: OpenSearchServerless.UpdateSecurityPolicy`
- CLI: `aws opensearchserverless update-security-policy`
- boto3: `update_security_policy` (client `opensearchserverless`)
- IAM actions: `aoss:UpdateSecurityPolicy`
- Idempotent

Request (`UpdateSecurityPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | yes |  | The type of access policy. |
| `name` | string | yes | length 3..32; pattern `^[a-z][a-z0-9-]+$` | The name of the policy. |
| `policyVersion` | string | yes | length 20..36; pattern `^([0-9a-zA-Z+/]{4})*(([0-9a-zA-Z+/]{2}==)\|([0-9a-zA-Z+/]{3}=))?$` | The version of the policy being updated. |
| `description` | string | no | length 0..1000 | A description of the policy. Typically used to store information about the permissions defined in the policy. |
| `policy` | string | no | length 1..20480; pattern `[\u0009\u000A\u000D\u0020-\u007E\u00A1-\u00FF]+` | The JSON policy document to use as the content for the new policy. |
| `clientToken` | string | no | length 1..512 | Unique, case-sensitive identifier to ensure idempotency of the request. |

Response (`UpdateSecurityPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `securityPolicyDetail` | [SecurityPolicyDetail](shapes-1.md#securitypolicydetail) |  | Details about the updated security policy. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateVpcEndpoint`

- Updates an OpenSearch Serverless-managed interface endpoint. For more information, see [Access Amazon OpenSearch Serverless using an interface endpoint](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/serverless-vpc.html).
- HTTP: `POST /` with `X-Amz-Target: OpenSearchServerless.UpdateVpcEndpoint`
- CLI: `aws opensearchserverless update-vpc-endpoint`
- boto3: `update_vpc_endpoint` (client `opensearchserverless`)
- IAM actions: `aoss:UpdateVpcEndpoint`
- Idempotent

Request (`UpdateVpcEndpointRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 1..255; pattern `^vpce-[0-9a-z]*$` | The unique identifier of the interface endpoint to update. |
| `addSubnetIds` | list<string> | no | length 1.. | The ID of one or more subnets to add to the endpoint. |
| `removeSubnetIds` | list<string> | no | length 1.. | The unique identifiers of the subnets to remove from the endpoint. |
| `addSecurityGroupIds` | list<string> | no | length 1..5 | The unique identifiers of the security groups to add to the endpoint. Security groups define the ports, protocols, and sources for inbound traffic that you are authorizing into your endpoint. |
| `removeSecurityGroupIds` | list<string> | no | length 1..5 | The unique identifiers of the security groups to remove from the endpoint. |
| `clientToken` | string | no | length 1..512 | Unique, case-sensitive identifier to ensure idempotency of the request. |

Response (`UpdateVpcEndpointResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UpdateVpcEndpointDetail` | [UpdateVpcEndpointDetail](shapes-1.md#updatevpcendpointdetail) |  | Details about the updated VPC endpoint. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/opensearchserverless/service/2021-11-01/opensearchserverless-2021-11-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_opensearchserverless.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation (or that every action it maps is documented for another API; see the line below).
- Checked against the actions table of the Service Authorization Reference: the "API operations defined by" entry of these operations lists actions whose own entries in the actions table link to an operation of another API (the reference lists same-named operations of several APIs under one entry); only those actions are left out. `ListTagsForResource`: the entry lists `aoss:ListTagsForResource`, `osm:ListTagsForResource`; the actions table links `osm:ListTagsForResource` to https://docs.aws.amazon.com/opensearch-service/latest/MemoryAPIReference/API_ListTagsForResource.html, so that action is not shown; kept: `aoss:ListTagsForResource` | `TagResource`: the entry lists `aoss:TagResource`, `osm:TagResource`; the actions table links `osm:TagResource` to https://docs.aws.amazon.com/opensearch-service/latest/MemoryAPIReference/API_TagResource.html, so that action is not shown; kept: `aoss:TagResource` | `UntagResource`: the entry lists `aoss:UntagResource`, `osm:UntagResource`; the actions table links `osm:UntagResource` to https://docs.aws.amazon.com/opensearch-service/latest/MemoryAPIReference/API_UntagResource.html, so that action is not shown; kept: `aoss:UntagResource`.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/opensearchserverless/2021-11-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Source inconsistency: the model documentation of `UpdateSecurityConfigRequest.configVersion` says "You can find the most recent version of a security configuration using the `GetSecurityPolicy` command"; `GetSecurityPolicy` returns a security policy (`GetSecurityPolicyResponse.securityPolicyDetail`, whose version is `policyVersion`), not a security configuration. The operations that return a security configuration are `GetSecurityConfig` and `ListSecurityConfigs`, whose `SecurityConfigDetail.configVersion` is documented as "The version of the security configuration". The OpenSearch Serverless API Reference page for `UpdateSecurityConfig` (https://docs.aws.amazon.com/opensearch-service/latest/ServerlessAPIReference/API_UpdateSecurityConfig.html, retrieved 2026-12-19) repeats the `GetSecurityPolicy` text. Take the most recent `configVersion` from `GetSecurityConfig` or `ListSecurityConfigs`. The table keeps the model text.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/opensearchserverless/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
