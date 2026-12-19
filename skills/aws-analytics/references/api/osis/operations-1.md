---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/osis/service/2022-01-01/osis-2022-01-01.json
---

# Amazon OpenSearch Ingestion operations (osis)

## Signature / Usage

Operations of `osis` (sdkId `OSIS`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreatePipeline`, built from the `smithy.api#http` trait; no values or body.

```http
POST /2022-01-01/osis/createPipeline HTTP/1.1
```

## Options / Props

### `CreatePipeline`

- Creates an OpenSearch Ingestion pipeline. For more information, see [Creating Amazon OpenSearch Ingestion pipelines](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/creating-pipeline.html).
- HTTP: `POST /2022-01-01/osis/createPipeline` (success 200)
- CLI: `aws osis create-pipeline`
- boto3: `create_pipeline` (client `osis`)
- IAM actions: `osis:CreatePipeline`, `osis:TagResource`, `iam:PassRole`

Request (`CreatePipelineRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PipelineName` | string | body | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the OpenSearch Ingestion pipeline to create. Pipeline names are unique across the pipelines owned by an account within an Amazon Web Services Region. |
| `MinUnits` | integer | body | yes | range 1.. | The minimum pipeline capacity, in Ingestion Compute Units (ICUs). |
| `MaxUnits` | integer | body | yes | range 1.. | The maximum pipeline capacity, in Ingestion Compute Units (ICUs). |
| `PipelineConfigurationBody` | string | body | yes | length 1..100000 | The pipeline configuration in YAML format. The command accepts the pipeline configuration as a string or within a .yaml file. If you provide the configuration as a string, each new line must be escaped with `\n`. |
| `LogPublishingOptions` | [LogPublishingOptions](shapes-1.md#logpublishingoptions) | body | no |  | Key-value pairs to configure log publishing. |
| `VpcOptions` | [VpcOptions](shapes-1.md#vpcoptions) | body | no |  | Container for the values required to configure VPC access for the pipeline. If you don't specify these values, OpenSearch Ingestion creates the pipeline with a public endpoint. |
| `BufferOptions` | [BufferOptions](shapes-1.md#bufferoptions) | body | no |  | Key-value pairs to configure persistent buffering for the pipeline. |
| `EncryptionAtRestOptions` | [EncryptionAtRestOptions](shapes-1.md#encryptionatrestoptions) | body | no |  | Key-value pairs to configure encryption for data that is written to a persistent buffer. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | body | no |  | List of tags to add to the pipeline upon creation. |
| `PipelineRoleArn` | string | body | no | length 20..2048; pattern `^arn:(aws\|aws\-cn\|aws\-us\-gov\|aws\-iso\|aws\-iso\-b\|aws\-iso\-e\|aws\-iso\-f):iam::[0-9]+:role\/.*$` | The Amazon Resource Name (ARN) of the IAM role that grants the pipeline permission to access Amazon Web Services resources. |

Response (`CreatePipelineResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Pipeline` | [Pipeline](shapes-1.md#pipeline) | body |  | Container for information about the created pipeline. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreatePipelineEndpoint`

- Creates a VPC endpoint for an OpenSearch Ingestion pipeline. Pipeline endpoints allow you to ingest data from your VPC into pipelines that you have access to.
- HTTP: `POST /2022-01-01/osis/createPipelineEndpoint` (success 200)
- CLI: `aws osis create-pipeline-endpoint`
- boto3: `create_pipeline_endpoint` (client `osis`)
- IAM actions: `osis:CreatePipelineEndpoint`

Request (`CreatePipelineEndpointRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PipelineArn` | string | body | yes | length 46..76; pattern `^arn:(aws\|aws\-cn\|aws\-us\-gov\|aws\-iso\|aws\-iso\-b):osis:.+:pipeline\/.+$` | The Amazon Resource Name (ARN) of the pipeline to create the endpoint for. |
| `VpcOptions` | [PipelineEndpointVpcOptions](shapes-1.md#pipelineendpointvpcoptions) | body | yes |  | Container for the VPC configuration for the pipeline endpoint, including subnet IDs and security group IDs. |

Response (`CreatePipelineEndpointResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `PipelineArn` | string | body | length 46..76; pattern `^arn:(aws\|aws\-cn\|aws\-us\-gov\|aws\-iso\|aws\-iso\-b):osis:.+:pipeline\/.+$` | The Amazon Resource Name (ARN) of the pipeline associated with the endpoint. |
| `EndpointId` | string | body | length 3..512; pattern `^[a-zA-Z0-9][a-zA-Z0-9-_]+$` | The unique identifier of the pipeline endpoint. |
| `Status` | [PipelineEndpointStatus](shapes-1.md#pipelineendpointstatus) | body |  | The current status of the pipeline endpoint. |
| `VpcId` | string | body |  | The ID of the VPC where the pipeline endpoint was created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeletePipeline`

- Deletes an OpenSearch Ingestion pipeline. For more information, see [Deleting Amazon OpenSearch Ingestion pipelines](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/delete-pipeline.html).
- HTTP: `DELETE /2022-01-01/osis/deletePipeline/{PipelineName}` (success 200)
- CLI: `aws osis delete-pipeline`
- boto3: `delete_pipeline` (client `osis`)
- IAM actions: `osis:DeletePipeline`

Request (`DeletePipelineRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PipelineName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the pipeline to delete. |

Response (`DeletePipelineResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeletePipelineEndpoint`

- Deletes a VPC endpoint for an OpenSearch Ingestion pipeline.
- HTTP: `DELETE /2022-01-01/osis/deletePipelineEndpoint/{EndpointId}` (success 200)
- CLI: `aws osis delete-pipeline-endpoint`
- boto3: `delete_pipeline_endpoint` (client `osis`)
- IAM actions: `osis:DeletePipelineEndpoint`
- Idempotent

Request (`DeletePipelineEndpointRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `EndpointId` | string | uri | yes | length 3..512; pattern `^[a-zA-Z0-9][a-zA-Z0-9-_]+$` | The unique identifier of the pipeline endpoint to delete. |

Response (`DeletePipelineEndpointResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteResourcePolicy`

- Deletes a resource-based policy from an OpenSearch Ingestion resource.
- HTTP: `DELETE /2022-01-01/osis/resourcePolicy/{ResourceArn}` (success 200)
- CLI: `aws osis delete-resource-policy`
- boto3: `delete_resource_policy` (client `osis`)
- IAM actions: `osis:DeleteResourcePolicy`
- Idempotent

Request (`DeleteResourcePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | length 46..76; pattern `^arn:(aws\|aws\-cn\|aws\-us\-gov\|aws\-iso\|aws\-iso\-b):osis:.+:pipeline\/.+$` | The Amazon Resource Name (ARN) of the resource from which to delete the policy. |

Response (`DeleteResourcePolicyResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetPipeline`

- Retrieves information about an OpenSearch Ingestion pipeline.
- HTTP: `GET /2022-01-01/osis/getPipeline/{PipelineName}` (success 200)
- CLI: `aws osis get-pipeline`
- boto3: `get_pipeline` (client `osis`)
- IAM actions: `osis:GetPipeline`

Request (`GetPipelineRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PipelineName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the pipeline. |

Response (`GetPipelineResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Pipeline` | [Pipeline](shapes-1.md#pipeline) | body |  | Detailed information about the requested pipeline. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetPipelineBlueprint`

- Retrieves information about a specific blueprint for OpenSearch Ingestion. Blueprints are templates for the configuration needed for a `CreatePipeline` request. For more information, see [Using blueprints to create a pipeline](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/creating-pipeline.html#pipeline-blueprint).
- HTTP: `GET /2022-01-01/osis/getPipelineBlueprint/{BlueprintName}` (success 200)
- CLI: `aws osis get-pipeline-blueprint`
- boto3: `get_pipeline_blueprint` (client `osis`)
- IAM actions: `osis:GetPipelineBlueprint`

Request (`GetPipelineBlueprintRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BlueprintName` | string | uri | yes |  | The name of the blueprint to retrieve. |
| `Format` | string | query `format` | no | pattern `^(YAML\|JSON)$` | The format format of the blueprint to retrieve. |

Response (`GetPipelineBlueprintResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Blueprint` | [PipelineBlueprint](shapes-1.md#pipelineblueprint) | body |  | The requested blueprint in YAML format. |
| `Format` | string | body |  | The format of the blueprint. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetPipelineChangeProgress`

- Returns progress information for the current change happening on an OpenSearch Ingestion pipeline. Currently, this operation only returns information when a pipeline is being created.<br>For more information, see [Tracking the status of pipeline creation](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/creating-pipeline.html#get-pipeline-progress).
- HTTP: `GET /2022-01-01/osis/getPipelineChangeProgress/{PipelineName}` (success 200)
- CLI: `aws osis get-pipeline-change-progress`
- boto3: `get_pipeline_change_progress` (client `osis`)
- IAM actions: `osis:GetPipelineChangeProgress`

Request (`GetPipelineChangeProgressRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PipelineName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the pipeline. |

Response (`GetPipelineChangeProgressResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ChangeProgressStatuses` | list<[ChangeProgressStatus](shapes-1.md#changeprogressstatus)> | body |  | The current status of the change happening on the pipeline. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetResourcePolicy`

- Retrieves the resource-based policy attached to an OpenSearch Ingestion resource.
- HTTP: `GET /2022-01-01/osis/resourcePolicy/{ResourceArn}` (success 200)
- CLI: `aws osis get-resource-policy`
- boto3: `get_resource_policy` (client `osis`)
- IAM actions: `osis:GetResourcePolicy`

Request (`GetResourcePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | length 46..76; pattern `^arn:(aws\|aws\-cn\|aws\-us\-gov\|aws\-iso\|aws\-iso\-b):osis:.+:pipeline\/.+$` | The Amazon Resource Name (ARN) of the resource for which to retrieve the policy. |

Response (`GetResourcePolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | body | length 46..76; pattern `^arn:(aws\|aws\-cn\|aws\-us\-gov\|aws\-iso\|aws\-iso\-b):osis:.+:pipeline\/.+$` | The Amazon Resource Name (ARN) of the resource. |
| `Policy` | string | body | length 2..204800 | The resource-based policy document in JSON format. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListPipelineBlueprints`

- Retrieves a list of all available blueprints for Data Prepper. For more information, see [Using blueprints to create a pipeline](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/creating-pipeline.html#pipeline-blueprint).
- HTTP: `POST /2022-01-01/osis/listPipelineBlueprints` (success 200)
- CLI: `aws osis list-pipeline-blueprints`
- boto3: `list_pipeline_blueprints` (client `osis`)
- IAM actions: `osis:ListPipelineBlueprints`

Request (`ListPipelineBlueprintsRequest`):

(no members)

Response (`ListPipelineBlueprintsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Blueprints` | list<[PipelineBlueprintSummary](shapes-1.md#pipelineblueprintsummary)> | body |  | A list of available blueprints for Data Prepper. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`InvalidPaginationTokenException`](shapes-1.md#invalidpaginationtokenexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListPipelineEndpointConnections`

- Lists the pipeline endpoints connected to pipelines in your account.
- HTTP: `GET /2022-01-01/osis/listPipelineEndpointConnections` (success 200)
- CLI: `aws osis list-pipeline-endpoint-connections`
- boto3: `list_pipeline_endpoint_connections` (client `osis`)
- IAM actions: `osis:ListPipelineEndpointConnections`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `PipelineEndpointConnections`, pageSize `MaxResults`

Request (`ListPipelineEndpointConnectionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of pipeline endpoint connections to return in the response. |
| `NextToken` | string | query `nextToken` | no | length 0..3000; pattern `^([\s\S]*)$` | If your initial `ListPipelineEndpointConnections` operation returns a `nextToken`, you can include the returned `nextToken` in subsequent `ListPipelineEndpointConnections` operations, which returns results in the next page. |

Response (`ListPipelineEndpointConnectionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body | length 0..3000; pattern `^([\s\S]*)$` | When `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. |
| `PipelineEndpointConnections` | list<[PipelineEndpointConnection](shapes-1.md#pipelineendpointconnection)> | body |  | A list of pipeline endpoint connections. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListPipelineEndpoints`

- Lists all pipeline endpoints in your account.
- HTTP: `GET /2022-01-01/osis/listPipelineEndpoints` (success 200)
- CLI: `aws osis list-pipeline-endpoints`
- boto3: `list_pipeline_endpoints` (client `osis`)
- IAM actions: `osis:ListPipelineEndpoints`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `PipelineEndpoints`, pageSize `MaxResults`

Request (`ListPipelineEndpointsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of pipeline endpoints to return in the response. |
| `NextToken` | string | query `nextToken` | no | length 0..3000; pattern `^([\s\S]*)$` | If your initial `ListPipelineEndpoints` operation returns a `NextToken`, you can include the returned `NextToken` in subsequent `ListPipelineEndpoints` operations, which returns results in the next page. |

Response (`ListPipelineEndpointsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body | length 0..3000; pattern `^([\s\S]*)$` | When `NextToken` is returned, there are more results available. The value of `NextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. |
| `PipelineEndpoints` | list<[PipelineEndpoint](shapes-1.md#pipelineendpoint)> | body |  | A list of pipeline endpoints. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListPipelines`

- Lists all OpenSearch Ingestion pipelines in the current Amazon Web Services account and Region. For more information, see [Viewing Amazon OpenSearch Ingestion pipelines](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/list-pipeline.html).
- HTTP: `GET /2022-01-01/osis/listPipelines` (success 200)
- CLI: `aws osis list-pipelines`
- boto3: `list_pipelines` (client `osis`)
- IAM actions: `osis:ListPipelines`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListPipelinesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `maxResults` | no | range 1..100 | An optional parameter that specifies the maximum number of results to return. You can use `nextToken` to get the next page of results. |
| `NextToken` | string | query `nextToken` | no | length 0..3000; pattern `^([\s\S]*)$` | If your initial `ListPipelines` operation returns a `nextToken`, you can include the returned `nextToken` in subsequent `ListPipelines` operations, which returns results in the next page. |

Response (`ListPipelinesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body | length 0..3000; pattern `^([\s\S]*)$` | When `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. |
| `Pipelines` | list<[PipelineSummary](shapes-1.md#pipelinesummary)> | body |  | A list of all existing Data Prepper pipelines. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`InvalidPaginationTokenException`](shapes-1.md#invalidpaginationtokenexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Lists all resource tags associated with an OpenSearch Ingestion pipeline. For more information, see [Tagging Amazon OpenSearch Ingestion pipelines](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/tag-pipeline.html).
- HTTP: `GET /2022-01-01/osis/listTagsForResource` (success 200)
- CLI: `aws osis list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `osis`)
- IAM actions: `osis:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | query `arn` | yes | length 46..76; pattern `^arn:(aws\|aws\-cn\|aws\-us\-gov\|aws\-iso\|aws\-iso\-b):osis:.+:pipeline\/.+$` | The Amazon Resource Name (ARN) of the pipeline to retrieve tags for. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Tags` | list<[Tag](shapes-1.md#tag)> | body |  | A list of tags associated with the given pipeline. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutResourcePolicy`

- Attaches a resource-based policy to an OpenSearch Ingestion resource. Resource-based policies grant permissions to principals to perform actions on the resource.
- HTTP: `PUT /2022-01-01/osis/resourcePolicy/{ResourceArn}` (success 200)
- CLI: `aws osis put-resource-policy`
- boto3: `put_resource_policy` (client `osis`)
- IAM actions: `osis:PutResourcePolicy`
- Idempotent

Request (`PutResourcePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | length 46..76; pattern `^arn:(aws\|aws\-cn\|aws\-us\-gov\|aws\-iso\|aws\-iso\-b):osis:.+:pipeline\/.+$` | The Amazon Resource Name (ARN) of the resource to attach the policy to. |
| `Policy` | string | body | yes | length 2..204800 | The resource-based policy document in JSON format. |

Response (`PutResourcePolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | body | length 46..76; pattern `^arn:(aws\|aws\-cn\|aws\-us\-gov\|aws\-iso\|aws\-iso\-b):osis:.+:pipeline\/.+$` | The Amazon Resource Name (ARN) of the resource. |
| `Policy` | string | body | length 2..204800 | The resource-based policy document that was attached to the resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `RevokePipelineEndpointConnections`

- Revokes pipeline endpoints from specified endpoint IDs.
- HTTP: `POST /2022-01-01/osis/revokePipelineEndpointConnections` (success 200)
- CLI: `aws osis revoke-pipeline-endpoint-connections`
- boto3: `revoke_pipeline_endpoint_connections` (client `osis`)
- IAM actions: `osis:RevokePipelineEndpointConnections`
- Idempotent

Request (`RevokePipelineEndpointConnectionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PipelineArn` | string | body | yes | length 46..76; pattern `^arn:(aws\|aws\-cn\|aws\-us\-gov\|aws\-iso\|aws\-iso\-b):osis:.+:pipeline\/.+$` | The Amazon Resource Name (ARN) of the pipeline from which to revoke endpoint connections. |
| `EndpointIds` | list<string> | body | yes |  | A list of endpoint IDs for which to revoke access to the pipeline. |

Response (`RevokePipelineEndpointConnectionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `PipelineArn` | string | body | length 46..76; pattern `^arn:(aws\|aws\-cn\|aws\-us\-gov\|aws\-iso\|aws\-iso\-b):osis:.+:pipeline\/.+$` | The Amazon Resource Name (ARN) of the pipeline from which endpoint connections were revoked. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartPipeline`

- Starts an OpenSearch Ingestion pipeline. For more information, see [Starting an OpenSearch Ingestion pipeline](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/pipeline--stop-start.html#pipeline--start).
- HTTP: `PUT /2022-01-01/osis/startPipeline/{PipelineName}` (success 200)
- CLI: `aws osis start-pipeline`
- boto3: `start_pipeline` (client `osis`)
- IAM actions: `osis:StartPipeline`

Request (`StartPipelineRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PipelineName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the pipeline to start. |

Response (`StartPipelineResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Pipeline` | [Pipeline](shapes-1.md#pipeline) | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `StopPipeline`

- Stops an OpenSearch Ingestion pipeline. For more information, see [Stopping an OpenSearch Ingestion pipeline](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/pipeline--stop-start.html#pipeline--stop).
- HTTP: `PUT /2022-01-01/osis/stopPipeline/{PipelineName}` (success 200)
- CLI: `aws osis stop-pipeline`
- boto3: `stop_pipeline` (client `osis`)
- IAM actions: `osis:StopPipeline`

Request (`StopPipelineRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PipelineName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the pipeline to stop. |

Response (`StopPipelineResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Pipeline` | [Pipeline](shapes-1.md#pipeline) | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Tags an OpenSearch Ingestion pipeline. For more information, see [Tagging Amazon OpenSearch Ingestion pipelines](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/tag-pipeline.html).
- HTTP: `POST /2022-01-01/osis/tagResource` (success 200)
- CLI: `aws osis tag-resource`
- boto3: `tag_resource` (client `osis`)
- IAM actions: `osis:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | query `arn` | yes | length 46..76; pattern `^arn:(aws\|aws\-cn\|aws\-us\-gov\|aws\-iso\|aws\-iso\-b):osis:.+:pipeline\/.+$` | The Amazon Resource Name (ARN) of the pipeline to tag. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | body | yes |  | The list of key-value tags to add to the pipeline. |

Response (`TagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Removes one or more tags from an OpenSearch Ingestion pipeline. For more information, see [Tagging Amazon OpenSearch Ingestion pipelines](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/tag-pipeline.html).
- HTTP: `POST /2022-01-01/osis/untagResource` (success 200)
- CLI: `aws osis untag-resource`
- boto3: `untag_resource` (client `osis`)
- IAM actions: `osis:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | query `arn` | yes | length 46..76; pattern `^arn:(aws\|aws\-cn\|aws\-us\-gov\|aws\-iso\|aws\-iso\-b):osis:.+:pipeline\/.+$` | The Amazon Resource Name (ARN) of the pipeline to remove tags from. |
| `TagKeys` | list<string> | body | yes |  | The tag keys to remove. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdatePipeline`

- Updates an OpenSearch Ingestion pipeline. For more information, see [Updating Amazon OpenSearch Ingestion pipelines](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/update-pipeline.html).
- HTTP: `PUT /2022-01-01/osis/updatePipeline/{PipelineName}` (success 200)
- CLI: `aws osis update-pipeline`
- boto3: `update_pipeline` (client `osis`)
- IAM actions: `osis:UpdatePipeline`, `iam:PassRole`

Request (`UpdatePipelineRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PipelineName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the pipeline to update. |
| `MinUnits` | integer | body | no | range 1.. | The minimum pipeline capacity, in Ingestion Compute Units (ICUs). |
| `MaxUnits` | integer | body | no | range 1.. | The maximum pipeline capacity, in Ingestion Compute Units (ICUs) |
| `PipelineConfigurationBody` | string | body | no | length 1..100000 | The pipeline configuration in YAML format. The command accepts the pipeline configuration as a string or within a .yaml file. If you provide the configuration as a string, each new line must be escaped with `\n`. |
| `LogPublishingOptions` | [LogPublishingOptions](shapes-1.md#logpublishingoptions) | body | no |  | Key-value pairs to configure log publishing. |
| `BufferOptions` | [BufferOptions](shapes-1.md#bufferoptions) | body | no |  | Key-value pairs to configure persistent buffering for the pipeline. |
| `EncryptionAtRestOptions` | [EncryptionAtRestOptions](shapes-1.md#encryptionatrestoptions) | body | no |  | Key-value pairs to configure encryption for data that is written to a persistent buffer. |
| `PipelineRoleArn` | string | body | no | length 20..2048; pattern `^arn:(aws\|aws\-cn\|aws\-us\-gov\|aws\-iso\|aws\-iso\-b\|aws\-iso\-e\|aws\-iso\-f):iam::[0-9]+:role\/.*$` | The Amazon Resource Name (ARN) of the IAM role that grants the pipeline permission to access Amazon Web Services resources. |

Response (`UpdatePipelineResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Pipeline` | [Pipeline](shapes-1.md#pipeline) | body |  | Container for information about the updated pipeline. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ValidatePipeline`

- Checks whether an OpenSearch Ingestion pipeline configuration is valid prior to creation. For more information, see [Creating Amazon OpenSearch Ingestion pipelines](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/creating-pipeline.html).
- HTTP: `POST /2022-01-01/osis/validatePipeline` (success 200)
- CLI: `aws osis validate-pipeline`
- boto3: `validate_pipeline` (client `osis`)
- IAM actions: `osis:ValidatePipeline`

Request (`ValidatePipelineRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PipelineConfigurationBody` | string | body | yes | length 1..100000 | The pipeline configuration in YAML format. The command accepts the pipeline configuration as a string or within a .yaml file. If you provide the configuration as a string, each new line must be escaped with `\n`. |

Response (`ValidatePipelineResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `isValid` | boolean | body |  | A boolean indicating whether or not the pipeline configuration is valid. |
| `Errors` | list<[ValidationMessage](shapes-1.md#validationmessage)> | body |  | A list of errors if the configuration is invalid. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/osis/service/2022-01-01/osis-2022-01-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_osis.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/osis/2022-01-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/osis/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
