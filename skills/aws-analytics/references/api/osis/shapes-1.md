---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/osis/service/2022-01-01/osis-2022-01-01.json
---

# Amazon OpenSearch Ingestion data types (osis)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `osis`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/osis/service/2022-01-01/osis-2022-01-01.json#L3763-L3773 (shape `VpcEndpointServiceName`, lines 3763-3773 of the model file, verbatim):

```json
    "com.amazonaws.osis#VpcEndpointServiceName": {
      "type": "enum",
      "members": {
        "OPENSEARCH_SERVERLESS": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "OPENSEARCH_SERVERLESS"
          }
        }
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You don't have permissions to access the resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### BufferOptions

- Kind: structure
- Options that specify the configuration of a persistent buffer. To configure how OpenSearch Ingestion encrypts this data, set the `EncryptionAtRestOptions`. For more information, see [Persistent buffering](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/osis-features-overview.html#persistent-buffering).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PersistentBufferEnabled` | boolean | yes |  | Whether persistent buffering should be enabled. |

### ChangeProgressStage

- Kind: structure
- Progress details for a specific stage of a pipeline configuration change.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the stage. |
| `Status` | [ChangeProgressStageStatuses](shapes-1.md#changeprogressstagestatuses) | no |  | The current status of the stage that the change is in. |
| `Description` | string | no |  | A description of the stage. |
| `LastUpdatedAt` | timestamp | no |  | The most recent updated timestamp of the stage. |

### ChangeProgressStageStatuses

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `IN_PROGRESS` |  |
| `COMPLETED` |  |
| `FAILED` |  |

### ChangeProgressStatus

- Kind: structure
- The progress details of a pipeline configuration change.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StartTime` | timestamp | no |  | The time at which the configuration change is made on the pipeline. |
| `Status` | [ChangeProgressStatuses](shapes-1.md#changeprogressstatuses) | no |  | The overall status of the pipeline configuration change. |
| `TotalNumberOfStages` | integer | no | model default `0` | The total number of stages required for the pipeline configuration change. |
| `ChangeProgressStages` | list<[ChangeProgressStage](shapes-1.md#changeprogressstage)> | no |  | Information about the stages that the pipeline is going through to perform the configuration change. |

### ChangeProgressStatuses

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `IN_PROGRESS` |  |
| `COMPLETED` |  |
| `FAILED` |  |

### CloudWatchLogDestination

- Kind: structure
- The destination for OpenSearch Ingestion logs sent to Amazon CloudWatch.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LogGroup` | string | yes | length 1..512; pattern `^\/aws\/vendedlogs\/[\.\-_/#A-Za-z0-9]+$` | The name of the CloudWatch Logs group to send pipeline logs to. You can specify an existing log group or create a new one. For example, `/aws/vendedlogs/OpenSearchService/pipelines`. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The client attempted to remove a resource that is currently in use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DisabledOperationException

- Kind: structure (error, client, HTTP 409)
- Exception is thrown when an operation has been disabled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### EncryptionAtRestOptions

- Kind: structure
- Options to control how OpenSearch encrypts buffer data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KmsKeyArn` | string | yes | length 7..2048 | The ARN of the KMS key used to encrypt buffer data. By default, data is encrypted using an Amazon Web Services owned key. |

### InternalException

- Kind: structure (error, server, HTTP 500)
- The request failed because of an unknown error, exception, or failure (the failure is internal to the service).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidPaginationTokenException

- Kind: structure (error, client, HTTP 400)
- An invalid pagination token provided in the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### LimitExceededException

- Kind: structure (error, client, HTTP 409)
- You attempted to create more than the allowed number of tags.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### LogPublishingOptions

- Kind: structure
- Container for the values required to configure logging for the pipeline. If you don't specify these values, OpenSearch Ingestion will not publish logs from your application to CloudWatch Logs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IsLoggingEnabled` | boolean | no |  | Whether logs should be published. |
| `CloudWatchLogDestination` | [CloudWatchLogDestination](shapes-1.md#cloudwatchlogdestination) | no |  | The destination for OpenSearch Ingestion logs sent to Amazon CloudWatch Logs. This parameter is required if `IsLoggingEnabled` is set to `true`. |

### Pipeline

- Kind: structure
- Information about an existing OpenSearch Ingestion pipeline.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PipelineName` | string | no |  | The name of the pipeline. |
| `PipelineArn` | string | no |  | The Amazon Resource Name (ARN) of the pipeline. |
| `MinUnits` | integer | no | model default `0` | The minimum pipeline capacity, in Ingestion Compute Units (ICUs). |
| `MaxUnits` | integer | no | model default `0` | The maximum pipeline capacity, in Ingestion Compute Units (ICUs). |
| `Status` | [PipelineStatus](shapes-1.md#pipelinestatus) | no |  | The current status of the pipeline. |
| `StatusReason` | [PipelineStatusReason](shapes-1.md#pipelinestatusreason) | no |  | The reason for the current status of the pipeline. |
| `PipelineConfigurationBody` | string | no |  | The Data Prepper pipeline configuration in YAML format. |
| `CreatedAt` | timestamp | no |  | The date and time when the pipeline was created. |
| `LastUpdatedAt` | timestamp | no |  | The date and time when the pipeline was last updated. |
| `IngestEndpointUrls` | list<string> | no |  | The ingestion endpoints for the pipeline, which you can send data to. |
| `LogPublishingOptions` | [LogPublishingOptions](shapes-1.md#logpublishingoptions) | no |  | Key-value pairs that represent log publishing settings. |
| `VpcEndpoints` | list<[VpcEndpoint](shapes-1.md#vpcendpoint)> | no |  | The VPC interface endpoints that have access to the pipeline. |
| `BufferOptions` | [BufferOptions](shapes-1.md#bufferoptions) | no |  |  |
| `EncryptionAtRestOptions` | [EncryptionAtRestOptions](shapes-1.md#encryptionatrestoptions) | no |  |  |
| `VpcEndpointService` | string | no |  | The VPC endpoint service name for the pipeline. |
| `ServiceVpcEndpoints` | list<[ServiceVpcEndpoint](shapes-1.md#servicevpcendpoint)> | no |  | A list of VPC endpoints that OpenSearch Ingestion has created to other Amazon Web Services services. |
| `Destinations` | list<[PipelineDestination](shapes-1.md#pipelinedestination)> | no |  | Destinations to which the pipeline writes data. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | A list of tags associated with the given pipeline. |
| `PipelineRoleArn` | string | no | length 20..2048; pattern `^arn:(aws\|aws\-cn\|aws\-us\-gov\|aws\-iso\|aws\-iso\-b\|aws\-iso\-e\|aws\-iso\-f):iam::[0-9]+:role\/.*$` | The Amazon Resource Name (ARN) of the IAM role that the pipeline uses to access AWS resources. |

### PipelineBlueprint

- Kind: structure
- Container for information about an OpenSearch Ingestion blueprint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BlueprintName` | string | no |  | The name of the blueprint. |
| `PipelineConfigurationBody` | string | no |  | The YAML configuration of the blueprint. |
| `DisplayName` | string | no |  | The display name of the blueprint. |
| `DisplayDescription` | string | no |  | A description of the blueprint. |
| `Service` | string | no |  | The name of the service that the blueprint is associated with. |
| `UseCase` | string | no |  | The use case that the blueprint relates to. |

### PipelineBlueprintSummary

- Kind: structure
- A summary of an OpenSearch Ingestion blueprint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BlueprintName` | string | no |  | The name of the blueprint. |
| `DisplayName` | string | no |  | The display name of the blueprint. |
| `DisplayDescription` | string | no |  | A description of the blueprint. |
| `Service` | string | no |  | The name of the service that the blueprint is associated with. |
| `UseCase` | string | no |  | The use case that the blueprint relates to. |

### PipelineDestination

- Kind: structure
- An object representing the destination of a pipeline.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceName` | string | no |  | The name of the service receiving data from the pipeline. |
| `Endpoint` | string | no |  | The endpoint receiving data from the pipeline. |

### PipelineEndpoint

- Kind: structure
- Represents a VPC endpoint for an OpenSearch Ingestion pipeline, enabling private connectivity between your VPC and the pipeline.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PipelineArn` | string | no | length 46..76; pattern `^arn:(aws\|aws\-cn\|aws\-us\-gov\|aws\-iso\|aws\-iso\-b):osis:.+:pipeline\/.+$` | The Amazon Resource Name (ARN) of the pipeline associated with this endpoint. |
| `EndpointId` | string | no | length 3..512; pattern `^[a-zA-Z0-9][a-zA-Z0-9-_]+$` | The unique identifier for the pipeline endpoint. |
| `Status` | [PipelineEndpointStatus](shapes-1.md#pipelineendpointstatus) | no |  | The current status of the pipeline endpoint. |
| `VpcId` | string | no |  | The ID of the VPC where the pipeline endpoint is created. |
| `VpcOptions` | [PipelineEndpointVpcOptions](shapes-1.md#pipelineendpointvpcoptions) | no |  | Configuration options for the VPC endpoint, including subnet and security group settings. |
| `IngestEndpointUrl` | string | no |  | The URL used to ingest data to the pipeline through the VPC endpoint. |

### PipelineEndpointConnection

- Kind: structure
- Represents a connection to a pipeline endpoint, containing details about the endpoint association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PipelineArn` | string | no | length 46..76; pattern `^arn:(aws\|aws\-cn\|aws\-us\-gov\|aws\-iso\|aws\-iso\-b):osis:.+:pipeline\/.+$` | The Amazon Resource Name (ARN) of the pipeline in the endpoint connection. |
| `EndpointId` | string | no | length 3..512; pattern `^[a-zA-Z0-9][a-zA-Z0-9-_]+$` | The unique identifier of the endpoint in the connection. |
| `Status` | [PipelineEndpointStatus](shapes-1.md#pipelineendpointstatus) | no |  | The current status of the pipeline endpoint connection. |
| `VpcEndpointOwner` | string | no | length 12..12; pattern `^\\d{12}$` | The Amazon Web Services account ID that owns the VPC endpoint used in this connection. |

### PipelineEndpointStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `ACTIVE` |  |
| `CREATE_FAILED` |  |
| `DELETING` |  |
| `REVOKING` |  |
| `REVOKED` |  |

### PipelineEndpointVpcOptions

- Kind: structure
- Configuration settings for the VPC endpoint, specifying network access controls.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubnetIds` | list<string> | no | length 1..12 | A list of subnet IDs where the pipeline endpoint network interfaces are created. |
| `SecurityGroupIds` | list<string> | no | length 1..12 | A list of security group IDs that control network access to the pipeline endpoint. |

### PipelineStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `ACTIVE` |  |
| `UPDATING` |  |
| `DELETING` |  |
| `CREATE_FAILED` |  |
| `UPDATE_FAILED` |  |
| `STARTING` |  |
| `START_FAILED` |  |
| `STOPPING` |  |
| `STOPPED` |  |

### PipelineStatusReason

- Kind: structure
- Information about a pipeline's current status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no |  | A description of why a pipeline has a certain status. |

### PipelineSummary

- Kind: structure
- Summary information for an OpenSearch Ingestion pipeline.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [PipelineStatus](shapes-1.md#pipelinestatus) | no |  | The current status of the pipeline. |
| `StatusReason` | [PipelineStatusReason](shapes-1.md#pipelinestatusreason) | no |  |  |
| `PipelineName` | string | no | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the pipeline. |
| `PipelineArn` | string | no | length 46..76; pattern `^arn:(aws\|aws\-cn\|aws\-us\-gov\|aws\-iso\|aws\-iso\-b):osis:.+:pipeline\/.+$` | The Amazon Resource Name (ARN) of the pipeline. |
| `MinUnits` | integer | no | range 1.. | The minimum pipeline capacity, in Ingestion Compute Units (ICUs). |
| `MaxUnits` | integer | no | range 1.. | The maximum pipeline capacity, in Ingestion Compute Units (ICUs). |
| `CreatedAt` | timestamp | no |  | The date and time when the pipeline was created. |
| `LastUpdatedAt` | timestamp | no |  | The date and time when the pipeline was last updated. |
| `Destinations` | list<[PipelineDestination](shapes-1.md#pipelinedestination)> | no |  | A list of destinations to which the pipeline writes data. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | A list of tags associated with the given pipeline. |

### ResourceAlreadyExistsException

- Kind: structure (error, client, HTTP 409)
- You attempted to create a resource that already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- You attempted to access or delete a resource that does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ServiceVpcEndpoint

- Kind: structure
- A container for information about VPC endpoints that were created to other services

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceName` | [VpcEndpointServiceName](shapes-1.md#vpcendpointservicename) | no |  | The name of the service for which a VPC endpoint was created. |
| `VpcEndpointId` | string | no |  | The unique identifier of the VPC endpoint that was created. |

### Tag

- Kind: structure
- A tag (key-value pair) for an OpenSearch Ingestion pipeline.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128; pattern `.*` | The tag key. Tag keys must be unique for the pipeline to which they are attached. |
| `Value` | string | yes | length 0..256; pattern `.*` | The value assigned to the corresponding tag key. Tag values can be null and don't have to be unique in a tag set. For example, you can have a key value pair in a tag set of `project : Trinity` and `cost-center : Trinity` |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- An exception for missing or invalid input fields.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ValidationMessage

- Kind: structure
- A validation message associated with a `ValidatePipeline` request in OpenSearch Ingestion.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | The validation message. |

### VpcAttachmentOptions

- Kind: structure
- Options for attaching a VPC to pipeline.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttachToVpc` | boolean | yes |  | Whether a VPC is attached to the pipeline. |
| `CidrBlock` | string | no | pattern `^((25[0-5]\|2[0-4][0-9]\|[01]?[0-9][0-9]?)\.){3}(25[0-5]\|2[0-4][0-9]\|[01]?[0-9][0-9]?)/24$` | The CIDR block to be reserved for OpenSearch Ingestion to create elastic network interfaces (ENIs). |

### VpcEndpoint

- Kind: structure
- An OpenSearch Ingestion-managed VPC endpoint that will access one or more pipelines.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcEndpointId` | string | no |  | The unique identifier of the endpoint. |
| `VpcId` | string | no |  | The ID for your VPC. Amazon Web Services PrivateLink generates this value when you create a VPC. |
| `VpcOptions` | [VpcOptions](shapes-1.md#vpcoptions) | no |  | Information about the VPC, including associated subnets and security groups. |

### VpcEndpointManagement

- Kind: enum

| Value | Description |
|---|---|
| `CUSTOMER` |  |
| `SERVICE` |  |

### VpcEndpointServiceName

- Kind: enum

| Value | Description |
|---|---|
| `OPENSEARCH_SERVERLESS` |  |

### VpcOptions

- Kind: structure
- Options that specify the subnets and security groups for an OpenSearch Ingestion VPC endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubnetIds` | list<string> | yes | length 1..12 | A list of subnet IDs associated with the VPC endpoint. |
| `SecurityGroupIds` | list<string> | no | length 1..12 | A list of security groups associated with the VPC endpoint. |
| `VpcAttachmentOptions` | [VpcAttachmentOptions](shapes-1.md#vpcattachmentoptions) | no |  | Options for attaching a VPC to a pipeline. |
| `VpcEndpointManagement` | [VpcEndpointManagement](shapes-1.md#vpcendpointmanagement) | no |  | Defines whether you or Amazon OpenSearch Ingestion service create and manage the VPC endpoint configured for the pipeline. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/osis/service/2022-01-01/osis-2022-01-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
