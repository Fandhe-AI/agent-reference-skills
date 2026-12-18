---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/neptune-graph/service/2023-11-29/neptune-graph-2023-11-29.json
---

# Amazon Neptune Graph operations (neptune-graph)

## Signature / Usage

Operations of `neptune-graph` (sdkId `Neptune Graph`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CancelExportTask`, built from the `smithy.api#http` trait; no values or body.

```http
DELETE /exporttasks/{taskIdentifier} HTTP/1.1
```

## Options / Props

### `CancelExportTask`

- Cancel the specified export task.
- HTTP: `DELETE /exporttasks/{taskIdentifier}` (success 200)
- CLI: `aws neptune-graph cancel-export-task`
- boto3: `cancel_export_task` (client `neptune-graph`)
- IAM actions: `neptune-graph:CancelExportTask`

Request (`CancelExportTaskInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `taskIdentifier` | string | uri | yes | pattern `^t-[a-z0-9]{10}$` | The unique identifier of the export task. |

Response (`CancelExportTaskOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `graphId` | string | body | pattern `^g-[a-z0-9]{10}$` | The source graph identifier of the cancelled export task. |
| `roleArn` | string | body | pattern `^arn:aws[^:]*:iam::\d{12}:(role\|role/service-role)(/[\w+=,.@-]+)+$` | The ARN of the IAM role that will allow the exporting of data to the destination. |
| `taskId` | string | body | pattern `^t-[a-z0-9]{10}$` | The unique identifier of the export task. |
| `status` | [ExportTaskStatus](shapes-1.md#exporttaskstatus) | body |  | The current status of the export task. The status is `CANCELLING` when the export task is cancelled. |
| `format` | [ExportFormat](shapes-1.md#exportformat) | body |  | The format of the cancelled export task. |
| `destination` | string | body | length 1..1024 | The Amazon S3 URI of the cancelled export task where data will be exported to. |
| `kmsKeyIdentifier` | string | body | length 1..1024; pattern `^arn:aws[^:]*:kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The KMS key identifier of the cancelled export task. |
| `parquetType` | [ParquetType](shapes-1.md#parquettype) | body |  | The parquet type of the cancelled export task. |
| `statusReason` | string | body |  | The reason that the export task has this status value. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CancelImportTask`

- Deletes the specified import task.
- HTTP: `DELETE /importtasks/{taskIdentifier}` (success 200)
- CLI: `aws neptune-graph cancel-import-task`
- boto3: `cancel_import_task` (client `neptune-graph`)
- IAM actions: `neptune-graph:CancelImportTask`

Request (`CancelImportTaskInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `taskIdentifier` | string | uri | yes | pattern `^t-[a-z0-9]{10}$` | The unique identifier of the import task. |

Response (`CancelImportTaskOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `graphId` | string | body | pattern `^g-[a-z0-9]{10}$` | The unique identifier of the Neptune Analytics graph. |
| `taskId` | string | body | pattern `^t-[a-z0-9]{10}$` | The unique identifier of the import task. |
| `source` | string | body |  | A URL identifying to the location of the data to be imported. This can be an Amazon S3 path, or can point to a Neptune database endpoint or snapshot. |
| `format` | [Format](shapes-1.md#format) | body |  | Specifies the format of S3 data to be imported. Valid values are `CSV`, which identifies the [Gremlin CSV format](https://docs.aws.amazon.com/neptune/latest/userguide/bulk-load-tutorial-format-gremlin.html) or `OPENCYPHER`, which identifies the [openCypher load format](https://docs.aws.amazon.com/neptune/latest/userguide/bulk-load-tutorial-format-opencypher.html). |
| `parquetType` | [ParquetType](shapes-1.md#parquettype) | body |  | The parquet type of the cancelled import task. |
| `roleArn` | string | body | pattern `^arn:aws[^:]*:iam::\d{12}:(role\|role/service-role)(/[\w+=,.@-]+)+$` | The ARN of the IAM role that will allow access to the data that is to be imported. |
| `status` | [ImportTaskStatus](shapes-1.md#importtaskstatus) | body |  | Current status of the task. Status is CANCELLING when the import task is cancelled. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CancelQuery`

- Cancels a specified query.
- HTTP: `DELETE /queries/{queryId}` (success 200)
- CLI: `aws neptune-graph cancel-query`
- boto3: `cancel_query` (client `neptune-graph`)
- IAM actions: `neptune-graph:CancelQuery`
- Idempotent

Request (`CancelQueryInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `graphIdentifier` | string | header `graphIdentifier` | yes | pattern `^g-[a-z0-9]{10}$` | The unique identifier of the Neptune Analytics graph. |
| `queryId` | string | uri | yes |  | The unique identifier of the query to cancel. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateGraph`

- Creates a new Neptune Analytics graph.<br>Neptune Analytics supports two types of graphs, selected using `computeConfiguration`:<br>- Provisioned graphs use dedicated compute that is always available. Use provisioned graphs for workloads that require higher memory or predictable latency.<br>- Graph sessions use ephemeral compute that is bootstrapped when a query is sent to the graph. The compute is automatically stopped after a few minutes with no traffic. The next query sent to the graph bootstraps the compute again, so queries that bootstrap the compute are subject to cold start latency.
- HTTP: `POST /graphs` (success 201)
- CLI: `aws neptune-graph create-graph`
- boto3: `create_graph` (client `neptune-graph`)
- IAM actions: `neptune-graph:CreateGraph`, `neptune-graph:TagResource`

Request (`CreateGraphInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `graphName` | string | body | yes | length 1..63; pattern `^(?!g-)[a-z][a-z0-9]*(-[a-z0-9]+)*$` | A name for the new Neptune Analytics graph to be created.<br>The name must contain from 1 to 63 letters, numbers, or hyphens, and its first character must be a letter. It cannot end with a hyphen or contain two consecutive hyphens. Only lowercase letters are allowed. |
| `tags` | map<string, string> | body | no | length 0..50 | Adds metadata tags to the new graph. These tags can also be used with cost allocation reporting, or used in a Condition statement in an IAM policy. |
| `publicConnectivity` | boolean | body | no |  | Specifies whether or not the graph can be reachable over the internet. All access to graphs is IAM authenticated. (`true` to enable, or `false` to disable. |
| `kmsKeyIdentifier` | string | body | no | length 1..1024; pattern `^arn:aws[^:]*:kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | Specifies a KMS key to use to encrypt data in the new graph. |
| `vectorSearchConfiguration` | [VectorSearchConfiguration](shapes-1.md#vectorsearchconfiguration) | body | no |  | Specifies the number of dimensions for vector embeddings that will be loaded into the graph. The value is specified as `dimension=`value. Max = 65,535 |
| `replicaCount` | integer | body | no | range 0..2 | The number of replicas in other AZs. Min =0, Max = 2, Default = 1.<br>Important:<br>Additional charges equivalent to the m-NCUs selected for the graph apply for each replica. |
| `deletionProtection` | boolean | body | no |  | Indicates whether or not to enable deletion protection on the graph. The graph can’t be deleted when deletion protection is enabled. (`true` or `false`). |
| `provisionedMemory` | integer | body | no | range 1..24576; deprecated: ProvisionedMemory is deprecated. Use ComputeConfiguration instead. | The provisioned memory-optimized Neptune Capacity Units (m-NCUs) to use for the graph. Min = 16<br>Note:<br>This field is deprecated. We recommend using `computeConfiguration` instead. |
| `computeConfiguration` | [ComputeConfiguration](shapes-1.md#computeconfiguration) | body | no |  | The compute configuration for the new graph. Specify `provisionedGraph` to create a provisioned graph with dedicated, always-available compute, or `graphSession` to create a graph session that uses ephemeral compute bootstrapped on demand when a query is sent, and is subject to cold start latency. |

Response (`CreateGraphOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^g-[a-z0-9]{10}$` | The ID of the graph. |
| `name` | string | body | length 1..63; pattern `^(?!g-)[a-z][a-z0-9]*(-[a-z0-9]+)*$` | The graph name. For example: `my-graph-1`.<br>The name must contain from 1 to 63 letters, numbers, or hyphens, and its first character must be a letter. It cannot end with a hyphen or contain two consecutive hyphens. Only lowercase letters are allowed. |
| `arn` | string | body |  | The ARN of the graph. |
| `status` | [GraphStatus](shapes-1.md#graphstatus) | body |  | The current status of the graph. |
| `statusReason` | string | body |  | The reason the status was given. |
| `createTime` | timestamp | body |  | The time when the graph was created. |
| `provisionedMemory` | integer | body | range 1..24576; deprecated: ProvisionedMemory is deprecated. Refer to ComputeConfiguration instead. | The provisioned memory-optimized Neptune Capacity Units (m-NCUs) to use for the graph.<br>Min = 16<br>Note:<br>This field is deprecated. For backward compatibility, it returns `memory` for a `provisionedGraph` and `minMemory` for a `graphSession`. Use `computeConfiguration` instead. |
| `computeConfiguration` | [ComputeConfiguration](shapes-1.md#computeconfiguration) | body |  | The compute configuration of the graph: either a provisioned graph or a graph session. |
| `endpoint` | string | body |  | The graph endpoint. |
| `publicConnectivity` | boolean | body |  | Specifies whether or not the graph can be reachable over the internet. All access to graphs is IAM authenticated.<br>Note:<br>If enabling public connectivity for the first time, there will be a delay while it is enabled. |
| `vectorSearchConfiguration` | [VectorSearchConfiguration](shapes-1.md#vectorsearchconfiguration) | body |  | The vector-search configuration for the graph, which specifies the vector dimension to use in the vector index, if any. |
| `replicaCount` | integer | body | range 0..2 | The number of replicas in other AZs.<br>Default: If not specified, the default value is 1. |
| `kmsKeyIdentifier` | string | body | length 1..1024; pattern `^arn:aws[^:]*:kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | Specifies the KMS key used to encrypt data in the new graph. |
| `sourceSnapshotId` | string | body | pattern `^gs-[a-z0-9]{10}$` | The ID of the source graph. |
| `deletionProtection` | boolean | body |  | A value that indicates whether the graph has deletion protection enabled. The graph can't be deleted when deletion protection is enabled. |
| `buildNumber` | string | body |  | The build number of the graph software. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateGraphSnapshot`

- Creates a snapshot of the specific graph.
- HTTP: `POST /snapshots` (success 201)
- CLI: `aws neptune-graph create-graph-snapshot`
- boto3: `create_graph_snapshot` (client `neptune-graph`)
- IAM actions: `neptune-graph:CreateGraphSnapshot`, `neptune-graph:TagResource`

Request (`CreateGraphSnapshotInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `graphIdentifier` | string | body | yes | pattern `^g-[a-z0-9]{10}$` | The unique identifier of the Neptune Analytics graph. |
| `snapshotName` | string | body | yes | length 1..63; pattern `^(?!gs-)[a-z][a-z0-9]*(-[a-z0-9]+)*$` | The snapshot name. For example: `my-snapshot-1`.<br>The name must contain from 1 to 63 letters, numbers, or hyphens, and its first character must be a letter. It cannot end with a hyphen or contain two consecutive hyphens. Only lowercase letters are allowed. |
| `tags` | map<string, string> | body | no | length 0..50 | Adds metadata tags to the new graph. These tags can also be used with cost allocation reporting, or used in a Condition statement in an IAM policy. |

Response (`CreateGraphSnapshotOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^gs-[a-z0-9]{10}$` | The ID of the snapshot created. |
| `name` | string | body | length 1..63; pattern `^(?!gs-)[a-z][a-z0-9]*(-[a-z0-9]+)*$` | The name of the snapshot created. |
| `arn` | string | body |  | The ARN of the snapshot created. |
| `sourceGraphId` | string | body | pattern `^g-[a-z0-9]{10}$` | The Id of the Neptune Analytics graph from which the snapshot is created. |
| `snapshotCreateTime` | timestamp | body |  | The snapshot creation time |
| `status` | [SnapshotStatus](shapes-1.md#snapshotstatus) | body |  | The current state of the snapshot. |
| `kmsKeyIdentifier` | string | body | length 1..1024; pattern `^arn:aws[^:]*:kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The ID of the KMS key used to encrypt and decrypt graph data. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateGraphUsingImportTask`

- Creates a new Neptune Analytics graph and imports data into it, either from Amazon Simple Storage Service (S3) or from a Neptune database or a Neptune database snapshot.<br>The data can be loaded from files in S3 that in either the [Gremlin CSV format](https://docs.aws.amazon.com/neptune/latest/userguide/bulk-load-tutorial-format-gremlin.html) or the [openCypher load format](https://docs.aws.amazon.com/neptune/latest/userguide/bulk-load-tutorial-format-opencypher.html).<br>Note:<br>Graph session cannot be created using this API. Create an empty Graph Session using [CreateGraph](https://docs.aws.amazon.com/neptune-analytics/latest/apiref/API_CreateGraph.html) or restore a snapshot as Graph Session using [RestoreGraphFromSnapshot](https://docs.aws.amazon.com/neptune-analytics/latest/apiref/API_RestoreGraphFromSnapshot.html) and use [neptune.load CALL procedure](https://docs.aws.amazon.com/neptune-analytics/latest/userguide/batch-load.html) to load data into the Graph Session instead.
- HTTP: `POST /importtasks` (success 201)
- CLI: `aws neptune-graph create-graph-using-import-task`
- boto3: `create_graph_using_import_task` (client `neptune-graph`)
- IAM actions: `neptune-graph:CreateGraphUsingImportTask`, `neptune-graph:TagResource`, `iam:PassRole`

Request (`CreateGraphUsingImportTaskInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `graphName` | string | body | yes | length 1..63; pattern `^(?!g-)[a-z][a-z0-9]*(-[a-z0-9]+)*$` | A name for the new Neptune Analytics graph to be created.<br>The name must contain from 1 to 63 letters, numbers, or hyphens, and its first character must be a letter. It cannot end with a hyphen or contain two consecutive hyphens. Only lowercase letters are allowed. |
| `tags` | map<string, string> | body | no | length 0..50 | Adds metadata tags to the new graph. These tags can also be used with cost allocation reporting, or used in a Condition statement in an IAM policy. |
| `publicConnectivity` | boolean | body | no |  | Specifies whether or not the graph can be reachable over the internet. All access to graphs is IAM authenticated. (`true` to enable, or `false` to disable). |
| `kmsKeyIdentifier` | string | body | no | length 1..1024; pattern `^arn:aws[^:]*:kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | Specifies a KMS key to use to encrypt data imported into the new graph. |
| `vectorSearchConfiguration` | [VectorSearchConfiguration](shapes-1.md#vectorsearchconfiguration) | body | no |  | Specifies the number of dimensions for vector embeddings that will be loaded into the graph. The value is specified as `dimension=`value. Max = 65,535 |
| `replicaCount` | integer | body | no | range 0..2 | The number of replicas in other AZs to provision on the new graph after import. Default = 1, Min = 0, Max = 2.<br>Important:<br>Additional charges equivalent to the m-NCUs selected for the graph apply for each replica. |
| `deletionProtection` | boolean | body | no |  | Indicates whether or not to enable deletion protection on the graph. The graph can’t be deleted when deletion protection is enabled. (`true` or `false`). |
| `importOptions` | [ImportOptions](shapes-1.md#importoptions) | body | no |  | Contains options for controlling the import process. For example, if the `failOnError` key is set to `false`, the import skips problem data and attempts to continue (whereas if set to `true`, the default, or if omitted, the import operation halts immediately when an error is encountered. |
| `maxProvisionedMemory` | integer | body | no | range 1..24576 | The maximum provisioned memory-optimized Neptune Capacity Units (m-NCUs) to use for the graph. Default: 1024, or the approved upper limit for your account.<br>If both the minimum and maximum values are specified, the final `provisioned-memory` will be chosen per the actual size of your imported data. If neither value is specified, 128 m-NCUs are used. |
| `minProvisionedMemory` | integer | body | no | range 1..24576 | The minimum provisioned memory-optimized Neptune Capacity Units (m-NCUs) to use for the graph. Default: 16 |
| `failOnError` | boolean | body | no |  | If set to `true`, the task halts when an import error is encountered. If set to `false`, the task skips the data that caused the error and continues if possible. |
| `source` | string | body | yes |  | A URL identifying to the location of the data to be imported. This can be an Amazon S3 path, or can point to a Neptune database endpoint or snapshot. |
| `format` | [Format](shapes-1.md#format) | body | no |  | Specifies the format of S3 data to be imported. Valid values are `CSV`, which identifies the [Gremlin CSV format](https://docs.aws.amazon.com/neptune/latest/userguide/bulk-load-tutorial-format-gremlin.html), `OPEN_CYPHER`, which identifies the [openCypher load format](https://docs.aws.amazon.com/neptune/latest/userguide/bulk-load-tutorial-format-opencypher.html), or `ntriples`, which identifies the [RDF n-triples](https://docs.aws.amazon.com/neptune-analytics/latest/userguide/using-rdf-data.html) format. |
| `parquetType` | [ParquetType](shapes-1.md#parquettype) | body | no |  | The parquet type of the import task. |
| `blankNodeHandling` | [BlankNodeHandling](shapes-1.md#blanknodehandling) | body | no |  | The method to handle blank nodes in the dataset. Currently, only `convertToIri` is supported, meaning blank nodes are converted to unique IRIs at load time. Must be provided when format is `ntriples`. For more information, see [Handling RDF values](https://docs.aws.amazon.com/neptune-analytics/latest/userguide/using-rdf-data.html#rdf-handling). |
| `roleArn` | string | body | yes | pattern `^arn:aws[^:]*:iam::\d{12}:(role\|role/service-role)(/[\w+=,.@-]+)+$` | The ARN of the IAM role that will allow access to the data that is to be imported. |

Response (`CreateGraphUsingImportTaskOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `graphId` | string | body | pattern `^g-[a-z0-9]{10}$` | The unique identifier of the Neptune Analytics graph. |
| `taskId` | string | body | pattern `^t-[a-z0-9]{10}$` | The unique identifier of the import task. |
| `source` | string | body |  | A URL identifying to the location of the data to be imported. This can be an Amazon S3 path, or can point to a Neptune database endpoint or snapshot. |
| `format` | [Format](shapes-1.md#format) | body |  | Specifies the format of S3 data to be imported. Valid values are `CSV`, which identifies the [Gremlin CSV format](https://docs.aws.amazon.com/neptune/latest/userguide/bulk-load-tutorial-format-gremlin.html), `OPENCYPHER`, which identifies the [openCypher load format](https://docs.aws.amazon.com/neptune/latest/userguide/bulk-load-tutorial-format-opencypher.html), or `ntriples`, which identifies the [RDF n-triples](https://docs.aws.amazon.com/neptune-analytics/latest/userguide/using-rdf-data.html) format. |
| `parquetType` | [ParquetType](shapes-1.md#parquettype) | body |  | The parquet type of the import task. |
| `roleArn` | string | body | pattern `^arn:aws[^:]*:iam::\d{12}:(role\|role/service-role)(/[\w+=,.@-]+)+$` | The ARN of the IAM role that will allow access to the data that is to be imported. |
| `status` | [ImportTaskStatus](shapes-1.md#importtaskstatus) | body |  | The status of the import task. |
| `importOptions` | [ImportOptions](shapes-1.md#importoptions) | body |  | Contains options for controlling the import process. For example, if the `failOnError` key is set to `false`, the import skips problem data and attempts to continue (whereas if set to `true`, the default, or if omitted, the import operation halts immediately when an error is encountered. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreatePrivateGraphEndpoint`

- Create a private graph endpoint to allow private access to the graph from within a VPC. You can attach security groups to the private graph endpoint.<br>Note:<br>VPC endpoint charges apply.
- HTTP: `POST /graphs/{graphIdentifier}/endpoints/` (success 201)
- CLI: `aws neptune-graph create-private-graph-endpoint`
- boto3: `create_private_graph_endpoint` (client `neptune-graph`)
- IAM actions: `neptune-graph:CreatePrivateGraphEndpoint`

Request (`CreatePrivateGraphEndpointInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `graphIdentifier` | string | uri | yes | pattern `^g-[a-z0-9]{10}$` | The unique identifier of the Neptune Analytics graph. |
| `vpcId` | string | body | no | pattern `^vpc-[a-z0-9]+$` | The VPC in which the private graph endpoint needs to be created. |
| `subnetIds` | list<string> | body | no | length 1..6 | Subnets in which private graph endpoint ENIs are created. |
| `vpcSecurityGroupIds` | list<string> | body | no | length 1..10 | Security groups to be attached to the private graph endpoint. |

Response (`CreatePrivateGraphEndpointOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `vpcId` | string | body | pattern `^vpc-[a-z0-9]+$` | VPC in which the private graph endpoint is created. |
| `subnetIds` | list<string> | body | length 1..6 | Subnets in which the private graph endpoint ENIs are created. |
| `status` | [PrivateGraphEndpointStatus](shapes-1.md#privategraphendpointstatus) | body |  | Status of the private graph endpoint. |
| `vpcEndpointId` | string | body | pattern `^vpce-[0-9a-f]{17}$` | Endpoint ID of the private graph endpoint. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteGraph`

- Deletes the specified graph. Graphs cannot be deleted if delete-protection is enabled.
- HTTP: `DELETE /graphs/{graphIdentifier}` (success 200)
- CLI: `aws neptune-graph delete-graph`
- boto3: `delete_graph` (client `neptune-graph`)
- IAM actions: `neptune-graph:DeleteGraph`

Request (`DeleteGraphInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `graphIdentifier` | string | uri | yes | pattern `^g-[a-z0-9]{10}$` | The unique identifier of the Neptune Analytics graph. |
| `skipSnapshot` | boolean | query `skipSnapshot` | yes |  | Determines whether a final graph snapshot is created before the graph is deleted. If `true` is specified, no graph snapshot is created. If `false` is specified, a graph snapshot is created before the graph is deleted. |

Response (`DeleteGraphOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^g-[a-z0-9]{10}$` | The unique identifier of the graph. |
| `name` | string | body | length 1..63; pattern `^(?!g-)[a-z][a-z0-9]*(-[a-z0-9]+)*$` | The name of the graph. |
| `arn` | string | body |  | The ARN associated with the graph. |
| `status` | [GraphStatus](shapes-1.md#graphstatus) | body |  | The status of the graph. |
| `statusReason` | string | body |  | The reason for the status of the graph. |
| `createTime` | timestamp | body |  | The time at which the graph was created. |
| `provisionedMemory` | integer | body | range 1..24576; deprecated: ProvisionedMemory is deprecated. Refer to ComputeConfiguration instead. | The number of memory-optimized Neptune Capacity Units (m-NCUs) allocated to the graph.<br>Note:<br>This field is deprecated. For backward compatibility, it returns `memory` for a `provisionedGraph` and `minMemory` for a `graphSession`. Use `computeConfiguration` instead. |
| `computeConfiguration` | [ComputeConfiguration](shapes-1.md#computeconfiguration) | body |  | The compute configuration of the graph: either a provisioned graph or a graph session. |
| `endpoint` | string | body |  | The graph endpoint. |
| `publicConnectivity` | boolean | body |  | If `true`, the graph has a public endpoint, otherwise not. |
| `vectorSearchConfiguration` | [VectorSearchConfiguration](shapes-1.md#vectorsearchconfiguration) | body |  | The vector-search configuration for the graph, which specifies the vector dimension to use in the vector index, if any. |
| `replicaCount` | integer | body | range 0..2 | The number of replicas for the graph. |
| `kmsKeyIdentifier` | string | body | length 1..1024; pattern `^arn:aws[^:]*:kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The ID of the KMS key used to encrypt and decrypt graph data. |
| `sourceSnapshotId` | string | body | pattern `^gs-[a-z0-9]{10}$` | The ID of the snapshot from which the graph was created, if the graph was recovered from a snapshot. |
| `deletionProtection` | boolean | body |  | If `true`, deletion protection was enabled for the graph. |
| `buildNumber` | string | body |  | The build number associated with the graph. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteGraphSnapshot`

- Deletes the specified graph snapshot.
- HTTP: `DELETE /snapshots/{snapshotIdentifier}` (success 200)
- CLI: `aws neptune-graph delete-graph-snapshot`
- boto3: `delete_graph_snapshot` (client `neptune-graph`)
- IAM actions: `neptune-graph:DeleteGraphSnapshot`

Request (`DeleteGraphSnapshotInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `snapshotIdentifier` | string | uri | yes | pattern `^gs-[a-z0-9]{10}$` | ID of the graph snapshot to be deleted. |

Response (`DeleteGraphSnapshotOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^gs-[a-z0-9]{10}$` | The unique identifier of the graph snapshot. |
| `name` | string | body | length 1..63; pattern `^(?!gs-)[a-z][a-z0-9]*(-[a-z0-9]+)*$` | The snapshot name. For example: `my-snapshot-1`.<br>The name must contain from 1 to 63 letters, numbers, or hyphens, and its first character must be a letter. It cannot end with a hyphen or contain two consecutive hyphens. Only lowercase letters are allowed. |
| `arn` | string | body |  | The ARN of the graph snapshot. |
| `sourceGraphId` | string | body | pattern `^g-[a-z0-9]{10}$` | The graph identifier for the graph from which the snapshot was created. |
| `snapshotCreateTime` | timestamp | body |  | The time when the snapshot was created. |
| `status` | [SnapshotStatus](shapes-1.md#snapshotstatus) | body |  | The status of the graph snapshot. |
| `kmsKeyIdentifier` | string | body | length 1..1024; pattern `^arn:aws[^:]*:kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The ID of the KMS key used to encrypt and decrypt the snapshot. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeletePrivateGraphEndpoint`

- Deletes a private graph endpoint.
- HTTP: `DELETE /graphs/{graphIdentifier}/endpoints/{vpcId}` (success 200)
- CLI: `aws neptune-graph delete-private-graph-endpoint`
- boto3: `delete_private_graph_endpoint` (client `neptune-graph`)
- IAM actions: `neptune-graph:DeletePrivateGraphEndpoint`

Request (`DeletePrivateGraphEndpointInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `graphIdentifier` | string | uri | yes | pattern `^g-[a-z0-9]{10}$` | The unique identifier of the Neptune Analytics graph. |
| `vpcId` | string | uri | yes | pattern `^vpc-[a-z0-9]+$` | The ID of the VPC where the private endpoint is located. |

Response (`DeletePrivateGraphEndpointOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `vpcId` | string | body | pattern `^vpc-[a-z0-9]+$` | The ID of the VPC where the private endpoint was deleted. |
| `subnetIds` | list<string> | body | length 1..6 | The subnet IDs involved. |
| `status` | [PrivateGraphEndpointStatus](shapes-1.md#privategraphendpointstatus) | body |  | The status of the delete operation. |
| `vpcEndpointId` | string | body | pattern `^vpce-[0-9a-f]{17}$` | The ID of the VPC endpoint that was deleted. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ExecuteQuery`

- Execute an openCypher query.<br>When invoking this operation in a Neptune Analytics cluster, the IAM user or role making the request must have a policy attached that allows one of the following IAM actions in that cluster, depending on the query:<br>- neptune-graph:ReadDataViaQuery<br>- neptune-graph:WriteDataViaQuery<br>- neptune-graph:DeleteDataViaQuery
- HTTP: `POST /queries` (success 200)
- CLI: `aws neptune-graph execute-query`
- boto3: `execute_query` (client `neptune-graph`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `neptune-graph:ReadDataViaQuery`, `neptune-graph:WriteDataViaQuery`, `neptune-graph:DeleteDataViaQuery`

Request (`ExecuteQueryInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `graphIdentifier` | string | header `graphIdentifier` | yes | pattern `^g-[a-z0-9]{10}$` | The unique identifier of the Neptune Analytics graph. |
| `queryString` | string | body | yes |  | The query string to be executed. |
| `language` | [QueryLanguage](shapes-1.md#querylanguage) | body | yes |  | The query language the query is written in. Currently only openCypher is supported. |
| `parameters` | map<string, document> | body | no |  | The data parameters the query can use in JSON format. For example: {"name": "john", "age": 20}. (optional) |
| `planCache` | [PlanCacheType](shapes-1.md#plancachetype) | body | no |  | Query plan cache is a feature that saves the query plan and reuses it on successive executions of the same query. This reduces query latency, and works for both `READ` and `UPDATE` queries. The plan cache is an LRU cache with a 5 minute TTL and a capacity of 1000. |
| `explainMode` | [ExplainMode](shapes-1.md#explainmode) | body | no |  | The explain mode parameter returns a query explain instead of the actual query results. A query explain can be used to gather insights about the query execution such as planning decisions, time spent on each operator, solutions flowing etc. |
| `queryTimeoutMilliseconds` | integer | body | no |  | Specifies the query timeout duration, in milliseconds. (optional) |

Response (`ExecuteQueryOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `payload` | blob | payload |  | The query results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnprocessableException`](shapes-1.md#unprocessableexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetExportTask`

- Retrieves a specified export task.
- HTTP: `GET /exporttasks/{taskIdentifier}` (success 200)
- CLI: `aws neptune-graph get-export-task`
- boto3: `get_export_task` (client `neptune-graph`)
- IAM actions: `neptune-graph:GetExportTask`
- Read-only

Request (`GetExportTaskInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `taskIdentifier` | string | uri | yes | pattern `^t-[a-z0-9]{10}$` | The unique identifier of the export task. |

Response (`GetExportTaskOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `graphId` | string | body | pattern `^g-[a-z0-9]{10}$` | The source graph identifier of the export task. |
| `roleArn` | string | body | pattern `^arn:aws[^:]*:iam::\d{12}:(role\|role/service-role)(/[\w+=,.@-]+)+$` | The ARN of the IAM role that will allow data to be exported to the destination. |
| `taskId` | string | body | pattern `^t-[a-z0-9]{10}$` | The unique identifier of the export task. |
| `status` | [ExportTaskStatus](shapes-1.md#exporttaskstatus) | body |  | The current status of the export task. |
| `format` | [ExportFormat](shapes-1.md#exportformat) | body |  | The format of the export task. |
| `destination` | string | body | length 1..1024 | The Amazon S3 URI of the export task where data will be exported. |
| `kmsKeyIdentifier` | string | body | length 1..1024; pattern `^arn:aws[^:]*:kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The KMS key identifier of the export task. |
| `parquetType` | [ParquetType](shapes-1.md#parquettype) | body |  | The parquet type of the export task. |
| `statusReason` | string | body |  | The reason that the export task has this status value. |
| `exportTaskDetails` | [ExportTaskDetails](shapes-1.md#exporttaskdetails) | body |  | The details of the export task. |
| `exportFilter` | [ExportFilter](shapes-1.md#exportfilter) | body |  | The export filter of the export task. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetGraph`

- Gets information about a specified graph.
- HTTP: `GET /graphs/{graphIdentifier}` (success 200)
- CLI: `aws neptune-graph get-graph`
- boto3: `get_graph` (client `neptune-graph`)
- IAM actions: `neptune-graph:GetGraph`
- Read-only

Request (`GetGraphInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `graphIdentifier` | string | uri | yes | pattern `^g-[a-z0-9]{10}$` | The unique identifier of the Neptune Analytics graph. |

Response (`GetGraphOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^g-[a-z0-9]{10}$` | The unique identifier of the graph. |
| `name` | string | body | length 1..63; pattern `^(?!g-)[a-z][a-z0-9]*(-[a-z0-9]+)*$` | The name of the graph. |
| `arn` | string | body |  | The ARN associated with the graph. |
| `status` | [GraphStatus](shapes-1.md#graphstatus) | body |  | The status of the graph. |
| `statusReason` | string | body |  | The reason that the graph has this status. |
| `createTime` | timestamp | body |  | The time at which the graph was created. |
| `provisionedMemory` | integer | body | range 1..24576; deprecated: ProvisionedMemory is deprecated. Refer to ComputeConfiguration instead. | The number of memory-optimized Neptune Capacity Units (m-NCUs) allocated to the graph.<br>Note:<br>This field is deprecated. For backward compatibility, it returns `memory` for a `provisionedGraph` and `minMemory` for a `graphSession`. Use `computeConfiguration` instead. |
| `computeConfiguration` | [ComputeConfiguration](shapes-1.md#computeconfiguration) | body |  | The compute configuration of the graph: either a provisioned graph or a graph session. |
| `endpoint` | string | body |  | The graph endpoint. |
| `publicConnectivity` | boolean | body |  | If `true`, the graph has a public endpoint, otherwise not. |
| `vectorSearchConfiguration` | [VectorSearchConfiguration](shapes-1.md#vectorsearchconfiguration) | body |  | The vector-search configuration for the graph, which specifies the vector dimension to use in the vector index, if any. |
| `replicaCount` | integer | body | range 0..2 | The number of replicas for the graph. |
| `kmsKeyIdentifier` | string | body | length 1..1024; pattern `^arn:aws[^:]*:kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The ID of the KMS key used to encrypt and decrypt graph data. |
| `sourceSnapshotId` | string | body | pattern `^gs-[a-z0-9]{10}$` | The ID of the snapshot from which the graph was created, if it was created from a snapshot. |
| `deletionProtection` | boolean | body |  | If `true`, deletion protection is enabled for the graph. |
| `buildNumber` | string | body |  | The build number of the graph. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetGraphSnapshot`

- Retrieves a specified graph snapshot.
- HTTP: `GET /snapshots/{snapshotIdentifier}` (success 200)
- CLI: `aws neptune-graph get-graph-snapshot`
- boto3: `get_graph_snapshot` (client `neptune-graph`)
- IAM actions: `neptune-graph:GetGraphSnapshot`
- Read-only

Request (`GetGraphSnapshotInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `snapshotIdentifier` | string | uri | yes | pattern `^gs-[a-z0-9]{10}$` | The ID of the snapshot to retrieve. |

Response (`GetGraphSnapshotOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^gs-[a-z0-9]{10}$` | The unique identifier of the graph snapshot. |
| `name` | string | body | length 1..63; pattern `^(?!gs-)[a-z][a-z0-9]*(-[a-z0-9]+)*$` | The snapshot name. For example: `my-snapshot-1`.<br>The name must contain from 1 to 63 letters, numbers, or hyphens, and its first character must be a letter. It cannot end with a hyphen or contain two consecutive hyphens. Only lowercase letters are allowed. |
| `arn` | string | body |  | The ARN of the graph snapshot. |
| `sourceGraphId` | string | body | pattern `^g-[a-z0-9]{10}$` | The graph identifier for the graph for which a snapshot is to be created. |
| `snapshotCreateTime` | timestamp | body |  | The time when the snapshot was created. |
| `status` | [SnapshotStatus](shapes-1.md#snapshotstatus) | body |  | The status of the graph snapshot. |
| `kmsKeyIdentifier` | string | body | length 1..1024; pattern `^arn:aws[^:]*:kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The ID of the KMS key used to encrypt and decrypt the snapshot. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetGraphSummary`

- Gets a graph summary for a property graph.
- HTTP: `GET /summary` (success 200)
- CLI: `aws neptune-graph get-graph-summary`
- boto3: `get_graph_summary` (client `neptune-graph`)
- IAM actions: `neptune-graph:GetGraphSummary`
- Read-only

Request (`GetGraphSummaryInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `graphIdentifier` | string | header `graphIdentifier` | yes | pattern `^g-[a-z0-9]{10}$` | The unique identifier of the Neptune Analytics graph. |
| `mode` | [GraphSummaryMode](shapes-1.md#graphsummarymode) | query `mode` | no |  | The summary mode can take one of two values: `basic` (the default), and `detailed`. |

Response (`GetGraphSummaryOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `version` | string | body |  | Display the version of this tool. |
| `lastStatisticsComputationTime` | timestamp | body |  | The timestamp, in ISO 8601 format, of the time at which Neptune Analytics last computed statistics. |
| `graphSummary` | [GraphDataSummary](shapes-1.md#graphdatasummary) | body |  | The graph summary. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetImportTask`

- Retrieves a specified import task.
- HTTP: `GET /importtasks/{taskIdentifier}` (success 200)
- CLI: `aws neptune-graph get-import-task`
- boto3: `get_import_task` (client `neptune-graph`)
- IAM actions: `neptune-graph:GetImportTask`
- Read-only

Request (`GetImportTaskInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `taskIdentifier` | string | uri | yes | pattern `^t-[a-z0-9]{10}$` | The unique identifier of the import task. |

Response (`GetImportTaskOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `graphId` | string | body | pattern `^g-[a-z0-9]{10}$` | The unique identifier of the Neptune Analytics graph. |
| `taskId` | string | body | pattern `^t-[a-z0-9]{10}$` | The unique identifier of the import task. |
| `source` | string | body |  | A URL identifying to the location of the data to be imported. This can be an Amazon S3 path, or can point to a Neptune database endpoint or snapshot |
| `format` | [Format](shapes-1.md#format) | body |  | Specifies the format of S3 data to be imported. Valid values are `CSV`, which identifies the [Gremlin CSV format](https://docs.aws.amazon.com/neptune/latest/userguide/bulk-load-tutorial-format-gremlin.html) or `OPENCYPHER`, which identifies the [openCypher load format](https://docs.aws.amazon.com/neptune/latest/userguide/bulk-load-tutorial-format-opencypher.html). |
| `parquetType` | [ParquetType](shapes-1.md#parquettype) | body |  | The parquet type of the import task. |
| `roleArn` | string | body | pattern `^arn:aws[^:]*:iam::\d{12}:(role\|role/service-role)(/[\w+=,.@-]+)+$` | The ARN of the IAM role that will allow access to the data that is to be imported. |
| `status` | [ImportTaskStatus](shapes-1.md#importtaskstatus) | body |  | The status of the import task:<br>- INITIALIZING – The necessary resources needed to create the graph are being prepared.<br>- ANALYZING_DATA – The data is being analyzed to determine the optimal infrastructure configuration for the new graph.<br>- RE_PROVISIONING – The data did not fit into the provisioned graph, so it is being re-provisioned with more capacity.<br>- IMPORTING – The data is being loaded.<br>- ERROR_ENCOUNTERED – An error has been encountered while trying to create the graph and import the data.<br>- ERROR_ENCOUNTERED_ROLLING_BACK – Because of the error that was encountered, the graph is being rolled back and all its resources released.<br>- SUCCEEDED – Graph creation and data loading succeeded.<br>- FAILED – Graph creation or data loading failed. When the status is `FAILED`, you can use `get-graphs` to get more information about the state of the graph.<br>- CANCELLING – Because you cancelled the import task, cancellation is in progress.<br>- CANCELLED – You have successfully cancelled the import task. |
| `importOptions` | [ImportOptions](shapes-1.md#importoptions) | body |  | Contains options for controlling the import process. For example, if the `failOnError` key is set to `false`, the import skips problem data and attempts to continue (whereas if set to `true`, the default, or if omitted, the import operation halts immediately when an error is encountered. |
| `importTaskDetails` | [ImportTaskDetails](shapes-1.md#importtaskdetails) | body |  | Contains details about the specified import task. |
| `attemptNumber` | integer | body |  | The number of the current attempts to execute the import task. |
| `statusReason` | string | body |  | The reason that the import task has this status value. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetPrivateGraphEndpoint`

- Retrieves information about a specified private endpoint.
- HTTP: `GET /graphs/{graphIdentifier}/endpoints/{vpcId}` (success 200)
- CLI: `aws neptune-graph get-private-graph-endpoint`
- boto3: `get_private_graph_endpoint` (client `neptune-graph`)
- IAM actions: `neptune-graph:GetPrivateGraphEndpoint`
- Read-only

Request (`GetPrivateGraphEndpointInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `graphIdentifier` | string | uri | yes | pattern `^g-[a-z0-9]{10}$` | The unique identifier of the Neptune Analytics graph. |
| `vpcId` | string | uri | yes | pattern `^vpc-[a-z0-9]+$` | The ID of the VPC where the private endpoint is located. |

Response (`GetPrivateGraphEndpointOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `vpcId` | string | body | pattern `^vpc-[a-z0-9]+$` | The ID of the VPC where the private endpoint is located. |
| `subnetIds` | list<string> | body | length 1..6 | The subnet IDs involved. |
| `status` | [PrivateGraphEndpointStatus](shapes-1.md#privategraphendpointstatus) | body |  | The current status of the private endpoint. |
| `vpcEndpointId` | string | body | pattern `^vpce-[0-9a-f]{17}$` | The ID of the private endpoint. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetQuery`

- Retrieves the status of a specified query.<br>Note:<br>When invoking this operation in a Neptune Analytics cluster, the IAM user or role making the request must have the `neptune-graph:GetQueryStatus` IAM action attached.
- HTTP: `GET /queries/{queryId}` (success 200)
- CLI: `aws neptune-graph get-query`
- boto3: `get_query` (client `neptune-graph`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `neptune-graph:GetQueryStatus`
- Read-only

Request (`GetQueryInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `graphIdentifier` | string | header `graphIdentifier` | yes | pattern `^g-[a-z0-9]{10}$` | The unique identifier of the Neptune Analytics graph. |
| `queryId` | string | uri | yes |  | The ID of the query in question. |

Response (`GetQueryOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body |  | The ID of the query in question. |
| `queryString` | string | body |  | The query in question. |
| `waited` | integer | body |  | Indicates how long the query waited, in milliseconds. |
| `elapsed` | integer | body |  | The number of milliseconds the query has been running. |
| `state` | [QueryState](shapes-1.md#querystate) | body |  | State of the query. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListExportTasks`

- Retrieves a list of export tasks.
- HTTP: `GET /exporttasks` (success 200)
- CLI: `aws neptune-graph list-export-tasks`
- boto3: `list_export_tasks` (client `neptune-graph`)
- IAM actions: `neptune-graph:ListExportTasks`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `tasks`
- Read-only

Request (`ListExportTasksInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `graphIdentifier` | string | query `graphIdentifier` | no | pattern `^g-[a-z0-9]{10}$` | The unique identifier of the Neptune Analytics graph. |
| `nextToken` | string | query `nextToken` | no | length 1..8192 | Pagination token used to paginate input. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of export tasks to return. |

Response (`ListExportTasksOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tasks` | list<[ExportTaskSummary](shapes-1.md#exporttasksummary)> | body |  | The requested list of export tasks. |
| `nextToken` | string | body | length 1..8192 | Pagination token used to paginate output. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListGraphSnapshots`

- Lists available snapshots of a specified Neptune Analytics graph.
- HTTP: `GET /snapshots` (success 200)
- CLI: `aws neptune-graph list-graph-snapshots`
- boto3: `list_graph_snapshots` (client `neptune-graph`)
- IAM actions: `neptune-graph:ListGraphSnapshots`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `graphSnapshots`
- Read-only

Request (`ListGraphSnapshotsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `graphIdentifier` | string | query `graphIdentifier` | no | pattern `^g-[a-z0-9]{10}$` | The unique identifier of the Neptune Analytics graph. |
| `nextToken` | string | query `nextToken` | no | length 1..8192 | Pagination token used to paginate output.<br>When this value is provided as input, the service returns results from where the previous response left off. When this value is present in output, it indicates that there are more results to retrieve. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The total number of records to return in the command's output.<br>If the total number of records available is more than the value specified, `nextToken` is provided in the command's output. To resume pagination, provide the `nextToken` output value in the `nextToken` argument of a subsequent command. Do not use the `nextToken` response element directly outside of the Amazon CLI. |

Response (`ListGraphSnapshotsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `graphSnapshots` | list<[GraphSnapshotSummary](shapes-1.md#graphsnapshotsummary)> | body |  | The requested list of snapshots. |
| `nextToken` | string | body | length 1..8192 | Pagination token used to paginate output.<br>When this value is provided as input, the service returns results from where the previous response left off. When this value is present in output, it indicates that there are more results to retrieve. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListGraphs`

- Lists available Neptune Analytics graphs.
- HTTP: `GET /graphs` (success 200)
- CLI: `aws neptune-graph list-graphs`
- boto3: `list_graphs` (client `neptune-graph`)
- IAM actions: `neptune-graph:ListGraphs`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `graphs`
- Read-only

Request (`ListGraphsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 1..8192 | Pagination token used to paginate output.<br>When this value is provided as input, the service returns results from where the previous response left off. When this value is present in output, it indicates that there are more results to retrieve. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The total number of records to return in the command's output.<br>If the total number of records available is more than the value specified, `nextToken` is provided in the command's output. To resume pagination, provide the `nextToken` output value in the `nextToken` argument of a subsequent command. Do not use the `nextToken` response element directly outside of the Amazon CLI. |

Response (`ListGraphsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `graphs` | list<[GraphSummary](shapes-1.md#graphsummary)> | body |  | A list of the graphs. |
| `nextToken` | string | body | length 1..8192 | Pagination token used to paginate output.<br>When this value is provided as input, the service returns results from where the previous response left off. When this value is present in output, it indicates that there are more results to retrieve. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `ListImportTasks`

- Lists import tasks.
- HTTP: `GET /importtasks` (success 200)
- CLI: `aws neptune-graph list-import-tasks`
- boto3: `list_import_tasks` (client `neptune-graph`)
- IAM actions: `neptune-graph:ListImportTasks`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `tasks`
- Read-only

Request (`ListImportTasksInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `graphIdentifier` | string | query `graphIdentifier` | no | pattern `^g-[a-z0-9]{10}$` | The unique identifier of the Neptune Analytics graph. When provided, the service returns only import tasks associated with this graph. If not specified, the service returns all import tasks. |
| `nextToken` | string | query `nextToken` | no | length 1..8192 | Pagination token used to paginate output.<br>When this value is provided as input, the service returns results from where the previous response left off. When this value is present in output, it indicates that there are more results to retrieve. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The total number of records to return in the command's output.<br>If the total number of records available is more than the value specified, `nextToken` is provided in the command's output. To resume pagination, provide the `nextToken` output value in the `nextToken` argument of a subsequent command. Do not use the `nextToken` response element directly outside of the Amazon CLI. |

Response (`ListImportTasksOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tasks` | list<[ImportTaskSummary](shapes-1.md#importtasksummary)> | body |  | The requested list of import tasks. |
| `nextToken` | string | body | length 1..8192 | Pagination token used to paginate output.<br>When this value is provided as input, the service returns results from where the previous response left off. When this value is present in output, it indicates that there are more results to retrieve. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListPrivateGraphEndpoints`

- Lists private endpoints for a specified Neptune Analytics graph.
- HTTP: `GET /graphs/{graphIdentifier}/endpoints/` (success 200)
- CLI: `aws neptune-graph list-private-graph-endpoints`
- boto3: `list_private_graph_endpoints` (client `neptune-graph`)
- IAM actions: `neptune-graph:ListPrivateGraphEndpoints`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `privateGraphEndpoints`
- Read-only

Request (`ListPrivateGraphEndpointsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `graphIdentifier` | string | uri | yes | pattern `^g-[a-z0-9]{10}$` | The unique identifier of the Neptune Analytics graph. |
| `nextToken` | string | query `nextToken` | no | length 1..8192 | Pagination token used to paginate output.<br>When this value is provided as input, the service returns results from where the previous response left off. When this value is present in output, it indicates that there are more results to retrieve. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The total number of records to return in the command's output.<br>If the total number of records available is more than the value specified, `nextToken` is provided in the command's output. To resume pagination, provide the `nextToken` output value in the `nextToken` argument of a subsequent command. Do not use the `nextToken` response element directly outside of the Amazon CLI. |

Response (`ListPrivateGraphEndpointsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `privateGraphEndpoints` | list<[PrivateGraphEndpointSummary](shapes-1.md#privategraphendpointsummary)> | body |  | A list of private endpoints for the specified Neptune Analytics graph. |
| `nextToken` | string | body | length 1..8192 | Pagination token used to paginate output.<br>When this value is provided as input, the service returns results from where the previous response left off. When this value is present in output, it indicates that there are more results to retrieve. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListQueries`

- Lists active openCypher queries.
- HTTP: `GET /queries` (success 200)
- CLI: `aws neptune-graph list-queries`
- boto3: `list_queries` (client `neptune-graph`)
- IAM actions: `neptune-graph:ListQueries`
- Read-only

Request (`ListQueriesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `graphIdentifier` | string | header `graphIdentifier` | yes | pattern `^g-[a-z0-9]{10}$` | The unique identifier of the Neptune Analytics graph. |
| `maxResults` | integer | query `maxResults` | yes |  | The maximum number of results to be fetched by the API. |
| `state` | [QueryStateInput](shapes-1.md#querystateinput) | query `state` | no |  | Filtered list of queries based on state. |

Response (`ListQueriesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `queries` | list<[QuerySummary](shapes-1.md#querysummary)> | body |  | A list of current openCypher queries. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Lists tags associated with a specified resource.
- HTTP: `GET /tags/{resourceArn}`
- CLI: `aws neptune-graph list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `neptune-graph`)
- IAM actions: `neptune-graph:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 1..1011; pattern `^arn:.+$` | The ARN of the resource. |

Response (`ListTagsForResourceOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | body | length 0..50 | The list of metadata tags associated with the resource. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ResetGraph`

- Empties the data from a specified Neptune Analytics graph.
- HTTP: `PUT /graphs/{graphIdentifier}` (success 200)
- CLI: `aws neptune-graph reset-graph`
- boto3: `reset_graph` (client `neptune-graph`)
- IAM actions: `neptune-graph:ResetGraph`

Request (`ResetGraphInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `graphIdentifier` | string | uri | yes | pattern `^g-[a-z0-9]{10}$` | ID of the graph to reset. |
| `skipSnapshot` | boolean | body | yes |  | Determines whether a final graph snapshot is created before the graph data is deleted. If set to `true`, no graph snapshot is created. If set to `false`, a graph snapshot is created before the data is deleted. |

Response (`ResetGraphOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^g-[a-z0-9]{10}$` | The unique identifier of the graph. |
| `name` | string | body | length 1..63; pattern `^(?!g-)[a-z][a-z0-9]*(-[a-z0-9]+)*$` | The name of the graph. |
| `arn` | string | body |  | The ARN associated with the graph. |
| `status` | [GraphStatus](shapes-1.md#graphstatus) | body |  | The status of the graph. |
| `statusReason` | string | body |  | The reason that the graph has this status. |
| `createTime` | timestamp | body |  | The time at which the graph was created. |
| `provisionedMemory` | integer | body | range 1..24576; deprecated: ProvisionedMemory is deprecated. Refer to ComputeConfiguration instead. | The number of memory-optimized Neptune Capacity Units (m-NCUs) allocated to the graph.<br>Note:<br>This field is deprecated. For backward compatibility, it returns `memory` for a `provisionedGraph` and `minMemory` for a `graphSession`. Use `computeConfiguration` instead. |
| `computeConfiguration` | [ComputeConfiguration](shapes-1.md#computeconfiguration) | body |  | The compute configuration of the graph: either a provisioned graph or a graph session. |
| `endpoint` | string | body |  | The graph endpoint. |
| `publicConnectivity` | boolean | body |  | If `true`, the graph has a public endpoint, otherwise not. |
| `vectorSearchConfiguration` | [VectorSearchConfiguration](shapes-1.md#vectorsearchconfiguration) | body |  | The vector-search configuration for the graph, which specifies the vector dimension to use in the vector index, if any. |
| `replicaCount` | integer | body | range 0..2 | The number of replicas for the graph. |
| `kmsKeyIdentifier` | string | body | length 1..1024; pattern `^arn:aws[^:]*:kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The ID of the KMS key used to encrypt and decrypt graph data. |
| `sourceSnapshotId` | string | body | pattern `^gs-[a-z0-9]{10}$` | The ID of the snapshot from which the graph was created, if any. |
| `deletionProtection` | boolean | body |  | If `true`, deletion protection is enabled for the graph. |
| `buildNumber` | string | body |  | The build number of the graph. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `RestoreGraphFromSnapshot`

- Restores a graph from a snapshot.
- HTTP: `POST /snapshots/{snapshotIdentifier}/restore` (success 201)
- CLI: `aws neptune-graph restore-graph-from-snapshot`
- boto3: `restore_graph_from_snapshot` (client `neptune-graph`)
- IAM actions: `neptune-graph:RestoreGraphFromSnapshot`, `neptune-graph:TagResource`

Request (`RestoreGraphFromSnapshotInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `snapshotIdentifier` | string | uri | yes | pattern `^gs-[a-z0-9]{10}$` | The ID of the snapshot in question. |
| `graphName` | string | body | yes | length 1..63; pattern `^(?!g-)[a-z][a-z0-9]*(-[a-z0-9]+)*$` | A name for the new Neptune Analytics graph to be created from the snapshot.<br>The name must contain from 1 to 63 letters, numbers, or hyphens, and its first character must be a letter. It cannot end with a hyphen or contain two consecutive hyphens. Only lowercase letters are allowed. |
| `provisionedMemory` | integer | body | no | range 1..24576; deprecated: ProvisionedMemory is deprecated. Use ComputeConfiguration instead. | The provisioned memory-optimized Neptune Capacity Units (m-NCUs) to use for the graph.<br>Min = 16<br>Note:<br>This field is deprecated. We recommend using `computeConfiguration` instead. |
| `computeConfiguration` | [ComputeConfiguration](shapes-1.md#computeconfiguration) | body | no |  | The compute configuration for the restored graph. A snapshot can be restored into either a provisioned graph or a graph session, regardless of the compute type of the source graph. A snapshot taken from a provisioned graph can be restored into a graph session as long as the data in the snapshot fits within the graph session. |
| `deletionProtection` | boolean | body | no |  | A value that indicates whether the graph has deletion protection enabled. The graph can't be deleted when deletion protection is enabled. |
| `tags` | map<string, string> | body | no | length 0..50 | Adds metadata tags to the snapshot. These tags can also be used with cost allocation reporting, or used in a Condition statement in an IAM policy. |
| `replicaCount` | integer | body | no | range 0..2 | The number of replicas in other AZs. Min =0, Max = 2, Default =1<br>Important:<br>Additional charges equivalent to the m-NCUs selected for the graph apply for each replica. |
| `publicConnectivity` | boolean | body | no |  | Specifies whether or not the graph can be reachable over the internet. All access to graphs is IAM authenticated. (`true` to enable, or `false` to disable). |

Response (`RestoreGraphFromSnapshotOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^g-[a-z0-9]{10}$` | The unique identifier of the graph. |
| `name` | string | body | length 1..63; pattern `^(?!g-)[a-z][a-z0-9]*(-[a-z0-9]+)*$` | The name of the graph. |
| `arn` | string | body |  | The ARN associated with the graph. |
| `status` | [GraphStatus](shapes-1.md#graphstatus) | body |  | The status of the graph. |
| `statusReason` | string | body |  | The reason that the graph has this status. |
| `createTime` | timestamp | body |  | The time at which the graph was created. |
| `provisionedMemory` | integer | body | range 1..24576; deprecated: ProvisionedMemory is deprecated. Refer to ComputeConfiguration instead. | The number of memory-optimized Neptune Capacity Units (m-NCUs) allocated to the graph.<br>Note:<br>This field is deprecated. For backward compatibility, it returns `memory` for a `provisionedGraph` and `minMemory` for a `graphSession`. Use `computeConfiguration` instead. |
| `computeConfiguration` | [ComputeConfiguration](shapes-1.md#computeconfiguration) | body |  | The compute configuration of the graph: either a provisioned graph or a graph session. |
| `endpoint` | string | body |  | The graph endpoint. |
| `publicConnectivity` | boolean | body |  | If `true`, the graph has a public endpoint, otherwise not. |
| `vectorSearchConfiguration` | [VectorSearchConfiguration](shapes-1.md#vectorsearchconfiguration) | body |  | The vector-search configuration for the graph, which specifies the vector dimension to use in the vector index, if any. |
| `replicaCount` | integer | body | range 0..2 | The number of replicas for the graph. |
| `kmsKeyIdentifier` | string | body | length 1..1024; pattern `^arn:aws[^:]*:kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The ID of the KMS key used to encrypt and decrypt graph data. |
| `sourceSnapshotId` | string | body | pattern `^gs-[a-z0-9]{10}$` | The ID of the snapshot from which the graph was created, if any. |
| `deletionProtection` | boolean | body |  | If `true`, deletion protection is enabled for the graph. |
| `buildNumber` | string | body |  | The build number of the graph. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartExportTask`

- Export data from an existing Neptune Analytics graph to Amazon S3. The graph state should be `AVAILABLE`.
- HTTP: `POST /exporttasks` (success 201)
- CLI: `aws neptune-graph start-export-task`
- boto3: `start_export_task` (client `neptune-graph`)
- IAM actions: `neptune-graph:StartExportTask`, `neptune-graph:TagResource`, `iam:PassRole`

Request (`StartExportTaskInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `graphIdentifier` | string | body | yes | pattern `^g-[a-z0-9]{10}$` | The source graph identifier of the export task. |
| `roleArn` | string | body | yes | pattern `^arn:aws[^:]*:iam::\d{12}:(role\|role/service-role)(/[\w+=,.@-]+)+$` | The ARN of the IAM role that will allow data to be exported to the destination. |
| `format` | [ExportFormat](shapes-1.md#exportformat) | body | yes |  | The format of the export task. |
| `destination` | string | body | yes | length 1..1024 | The Amazon S3 URI where data will be exported to. |
| `kmsKeyIdentifier` | string | body | yes | length 1..1024; pattern `^arn:aws[^:]*:kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The KMS key identifier of the export task. |
| `parquetType` | [ParquetType](shapes-1.md#parquettype) | body | no |  | The parquet type of the export task. |
| `exportFilter` | [ExportFilter](shapes-1.md#exportfilter) | body | no |  | The export filter of the export task. |
| `tags` | map<string, string> | body | no | length 0..50 | Tags to be applied to the export task. |

Response (`StartExportTaskOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `graphId` | string | body | pattern `^g-[a-z0-9]{10}$` | The source graph identifier of the export task. |
| `roleArn` | string | body | pattern `^arn:aws[^:]*:iam::\d{12}:(role\|role/service-role)(/[\w+=,.@-]+)+$` | The ARN of the IAM role that will allow data to be exported to the destination. |
| `taskId` | string | body | pattern `^t-[a-z0-9]{10}$` | The unique identifier of the export task. |
| `status` | [ExportTaskStatus](shapes-1.md#exporttaskstatus) | body |  | The current status of the export task. |
| `format` | [ExportFormat](shapes-1.md#exportformat) | body |  | The format of the export task. |
| `destination` | string | body | length 1..1024 | The Amazon S3 URI of the export task where data will be exported to. |
| `kmsKeyIdentifier` | string | body | length 1..1024; pattern `^arn:aws[^:]*:kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The KMS key identifier of the export task. |
| `parquetType` | [ParquetType](shapes-1.md#parquettype) | body |  | The parquet type of the export task. |
| `statusReason` | string | body |  | The reason that the export task has this status value. |
| `exportFilter` | [ExportFilter](shapes-1.md#exportfilter) | body |  | The export filter of the export task. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartGraph`

- Starts the specific graph.<br>Note:<br>Graph sessions are started automatically when a query is sent to the graph. While this API is supported for graph sessions, it isn't required.
- HTTP: `POST /graphs/{graphIdentifier}/start` (success 200)
- CLI: `aws neptune-graph start-graph`
- boto3: `start_graph` (client `neptune-graph`)
- IAM actions: `neptune-graph:StartGraph`

Request (`StartGraphInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `graphIdentifier` | string | uri | yes | pattern `^g-[a-z0-9]{10}$` | The unique identifier of the Neptune Analytics graph. |

Response (`StartGraphOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^g-[a-z0-9]{10}$` | The unique identifier of the graph. |
| `name` | string | body | length 1..63; pattern `^(?!g-)[a-z][a-z0-9]*(-[a-z0-9]+)*$` | The name of the graph. |
| `arn` | string | body |  | The ARN associated with the graph. |
| `status` | [GraphStatus](shapes-1.md#graphstatus) | body |  | The status of the graph. |
| `statusReason` | string | body |  | The reason that the graph has this status. |
| `createTime` | timestamp | body |  | The time at which the graph was created. |
| `provisionedMemory` | integer | body | range 1..24576; deprecated: ProvisionedMemory is deprecated. Refer to ComputeConfiguration instead. | The number of memory-optimized Neptune Capacity Units (m-NCUs) allocated to the graph.<br>Note:<br>This field is deprecated. For backward compatibility, it returns `memory` for a `provisionedGraph` and `minMemory` for a `graphSession`. Use `computeConfiguration` instead. |
| `computeConfiguration` | [ComputeConfiguration](shapes-1.md#computeconfiguration) | body |  | The compute configuration of the graph: either a provisioned graph or a graph session. |
| `endpoint` | string | body |  | The graph endpoint. |
| `publicConnectivity` | boolean | body |  | If `true`, the graph has a public endpoint, otherwise not. |
| `vectorSearchConfiguration` | [VectorSearchConfiguration](shapes-1.md#vectorsearchconfiguration) | body |  | The vector-search configuration for the graph, which specifies the vector dimension to use in the vector index, if any. |
| `replicaCount` | integer | body | range 0..2 | The number of replicas for the graph. |
| `kmsKeyIdentifier` | string | body | length 1..1024; pattern `^arn:aws[^:]*:kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The ID of the KMS key used to encrypt and decrypt graph data. |
| `sourceSnapshotId` | string | body | pattern `^gs-[a-z0-9]{10}$` | The ID of the snapshot from which the graph was created, if it was created from a snapshot. |
| `deletionProtection` | boolean | body |  | If `true`, deletion protection is enabled for the graph. |
| `buildNumber` | string | body |  | The build number of the graph. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartImportTask`

- Import data into existing Neptune Analytics graph from Amazon Simple Storage Service (S3). The graph needs to be empty and in the AVAILABLE state.<br>Note:<br>Graph sessions don't support this API. Use [neptune.load CALL procedure](https://docs.aws.amazon.com/neptune-analytics/latest/userguide/batch-load.html) to load data into the Graph Session instead.
- HTTP: `POST /graphs/{graphIdentifier}/importtasks` (success 201)
- CLI: `aws neptune-graph start-import-task`
- boto3: `start_import_task` (client `neptune-graph`)
- IAM actions: `neptune-graph:StartImportTask`, `iam:PassRole`

Request (`StartImportTaskInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `importOptions` | [ImportOptions](shapes-1.md#importoptions) | body | no |  | Contains options for controlling the import process. For example, if the `failOnError` key is set to `false`, the import skips problem data and attempts to continue (whereas if set to `true`, the default, or if omitted, the import operation halts immediately when an error is encountered. |
| `failOnError` | boolean | body | no |  | If set to true, the task halts when an import error is encountered. If set to false, the task skips the data that caused the error and continues if possible. |
| `source` | string | body | yes |  | A URL identifying the location of the data to be imported. This can be an Amazon S3 path, or can point to a Neptune database endpoint or snapshot. |
| `format` | [Format](shapes-1.md#format) | body | no |  | Specifies the format of Amazon S3 data to be imported. Valid values are CSV, which identifies the Gremlin CSV format or OPENCYPHER, which identifies the openCypher load format. |
| `parquetType` | [ParquetType](shapes-1.md#parquettype) | body | no |  | The parquet type of the import task. |
| `blankNodeHandling` | [BlankNodeHandling](shapes-1.md#blanknodehandling) | body | no |  | The method to handle blank nodes in the dataset. Currently, only `convertToIri` is supported, meaning blank nodes are converted to unique IRIs at load time. Must be provided when format is `ntriples`. For more information, see [Handling RDF values](https://docs.aws.amazon.com/neptune-analytics/latest/userguide/using-rdf-data.html#rdf-handling). |
| `graphIdentifier` | string | uri | yes | pattern `^g-[a-z0-9]{10}$` | The unique identifier of the Neptune Analytics graph. |
| `roleArn` | string | body | yes | pattern `^arn:aws[^:]*:iam::\d{12}:(role\|role/service-role)(/[\w+=,.@-]+)+$` | The ARN of the IAM role that will allow access to the data that is to be imported. |

Response (`StartImportTaskOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `graphId` | string | body | pattern `^g-[a-z0-9]{10}$` | The unique identifier of the Neptune Analytics graph. |
| `taskId` | string | body | pattern `^t-[a-z0-9]{10}$` | The unique identifier of the import task. |
| `source` | string | body |  | A URL identifying the location of the data to be imported. This can be an Amazon S3 path, or can point to a Neptune database endpoint or snapshot. |
| `format` | [Format](shapes-1.md#format) | body |  | Specifies the format of Amazon S3 data to be imported. Valid values are CSV, which identifies the Gremlin CSV format or OPENCYPHER, which identifies the openCypher load format. |
| `parquetType` | [ParquetType](shapes-1.md#parquettype) | body |  | The parquet type of the import task. |
| `roleArn` | string | body | pattern `^arn:aws[^:]*:iam::\d{12}:(role\|role/service-role)(/[\w+=,.@-]+)+$` | The ARN of the IAM role that will allow access to the data that is to be imported. |
| `status` | [ImportTaskStatus](shapes-1.md#importtaskstatus) | body |  | The status of the import task. |
| `importOptions` | [ImportOptions](shapes-1.md#importoptions) | body |  | Contains options for controlling the import process. For example, if the `failOnError` key is set to `false`, the import skips problem data and attempts to continue (whereas if set to `true`, the default, or if omitted, the import operation halts immediately when an error is encountered. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `StopGraph`

- Stops the specific graph.<br>Note:<br>Graph sessions are stopped automatically after a few minutes with no traffic. While this API is supported for graph sessions, it isn't required.
- HTTP: `POST /graphs/{graphIdentifier}/stop` (success 200)
- CLI: `aws neptune-graph stop-graph`
- boto3: `stop_graph` (client `neptune-graph`)
- IAM actions: `neptune-graph:StopGraph`

Request (`StopGraphInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `graphIdentifier` | string | uri | yes | pattern `^g-[a-z0-9]{10}$` | The unique identifier of the Neptune Analytics graph. |

Response (`StopGraphOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^g-[a-z0-9]{10}$` | The unique identifier of the graph. |
| `name` | string | body | length 1..63; pattern `^(?!g-)[a-z][a-z0-9]*(-[a-z0-9]+)*$` | The name of the graph. |
| `arn` | string | body |  | The ARN associated with the graph. |
| `status` | [GraphStatus](shapes-1.md#graphstatus) | body |  | The status of the graph. |
| `statusReason` | string | body |  | The reason that the graph has this status. |
| `createTime` | timestamp | body |  | The time at which the graph was created. |
| `provisionedMemory` | integer | body | range 1..24576; deprecated: ProvisionedMemory is deprecated. Refer to ComputeConfiguration instead. | The number of memory-optimized Neptune Capacity Units (m-NCUs) allocated to the graph.<br>Note:<br>This field is deprecated. For backward compatibility, it returns `memory` for a `provisionedGraph` and `minMemory` for a `graphSession`. Use `computeConfiguration` instead. |
| `computeConfiguration` | [ComputeConfiguration](shapes-1.md#computeconfiguration) | body |  | The compute configuration of the graph: either a provisioned graph or a graph session. |
| `endpoint` | string | body |  | The graph endpoint. |
| `publicConnectivity` | boolean | body |  | If true, the graph has a public endpoint, otherwise not. |
| `vectorSearchConfiguration` | [VectorSearchConfiguration](shapes-1.md#vectorsearchconfiguration) | body |  | The vector-search configuration for the graph, which specifies the vector dimension to use in the vector index, if any. |
| `replicaCount` | integer | body | range 0..2 | The number of replicas for the graph. |
| `kmsKeyIdentifier` | string | body | length 1..1024; pattern `^arn:aws[^:]*:kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The ID of the KMS key used to encrypt and decrypt graph data. |
| `sourceSnapshotId` | string | body | pattern `^gs-[a-z0-9]{10}$` | The ID of the snapshot from which the graph was created, if it was created from a snapshot. |
| `deletionProtection` | boolean | body |  | If `true`, deletion protection is enabled for the graph. |
| `buildNumber` | string | body |  | The build number of the graph. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Adds tags to the specified resource.
- HTTP: `POST /tags/{resourceArn}`
- CLI: `aws neptune-graph tag-resource`
- boto3: `tag_resource` (client `neptune-graph`)
- IAM actions: `neptune-graph:TagResource`
- Idempotent

Request (`TagResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 1..1011; pattern `^arn:.+$` | ARN of the resource for which tags need to be added. |
| `tags` | map<string, string> | body | yes | length 0..50 | The tags to be assigned to the Neptune Analytics resource.<br>The tags are metadata that are specified as a list of key-value pairs:<br>Key (string) – A key is the required name of the tag. The string value can be from 1 to 128 Unicode characters in length. It can't be prefixed with `aws:` and can only contain the set of Unicode characters specified by this Java regular expression: `"^([\p{L}\p{Z}\p{N}_.:/=+\-]*)$")`.<br>Value (string) – A value is the optional value of the tag. The string value can be from 1 to 256 Unicode characters in length. It can't be prefixed with `aws:` and can only contain the set of Unicode characters specified by this Java regular expression: `"^([\p{L}\p{Z}\p{N}_.:/=+\-]*)$")`. |

Response (`TagResourceOutput`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Removes the specified tags from the specified resource.
- HTTP: `DELETE /tags/{resourceArn}`
- CLI: `aws neptune-graph untag-resource`
- boto3: `untag_resource` (client `neptune-graph`)
- IAM actions: `neptune-graph:UntagResource`
- Idempotent

Request (`UntagResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 1..1011; pattern `^arn:.+$` | ARN of the resource whose tag needs to be removed. |
| `tagKeys` | list<string> | query `tagKeys` | yes | length 0..50 | Tag keys for the tags to be removed. |

Response (`UntagResourceOutput`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateGraph`

- Updates the configuration of a specified Neptune Analytics graph
- HTTP: `PATCH /graphs/{graphIdentifier}` (success 200)
- CLI: `aws neptune-graph update-graph`
- boto3: `update_graph` (client `neptune-graph`)
- IAM actions: `neptune-graph:UpdateGraph`

Request (`UpdateGraphInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `graphIdentifier` | string | uri | yes | pattern `^g-[a-z0-9]{10}$` | The unique identifier of the Neptune Analytics graph. |
| `publicConnectivity` | boolean | body | no |  | Specifies whether or not the graph can be reachable over the internet. All access to graphs is IAM authenticated. (`true` to enable, or `false` to disable. |
| `provisionedMemory` | integer | body | no | range 1..24576; deprecated: ProvisionedMemory is deprecated. Use ComputeConfiguration instead. | The provisioned memory-optimized Neptune Capacity Units (m-NCUs) to use for the graph.<br>Min = 16<br>Note:<br>This field is deprecated. We recommend using `computeConfiguration` instead. |
| `computeConfiguration` | [ComputeConfiguration](shapes-1.md#computeconfiguration) | body | no |  | The updated compute configuration for the graph. A graph session can be scaled up to a provisioned graph, and a provisioned graph can be scaled down to a graph session, as long as the data in the graph fits within the graph session. |
| `deletionProtection` | boolean | body | no |  | A value that indicates whether the graph has deletion protection enabled. The graph can't be deleted when deletion protection is enabled. |

Response (`UpdateGraphOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^g-[a-z0-9]{10}$` | The unique identifier of the graph. |
| `name` | string | body | length 1..63; pattern `^(?!g-)[a-z][a-z0-9]*(-[a-z0-9]+)*$` | The name of the graph. |
| `arn` | string | body |  | The ARN associated with the graph. |
| `status` | [GraphStatus](shapes-1.md#graphstatus) | body |  | The status of the graph. |
| `statusReason` | string | body |  | The reason that the graph has this status. |
| `createTime` | timestamp | body |  | The time at which the graph was created. |
| `provisionedMemory` | integer | body | range 1..24576; deprecated: ProvisionedMemory is deprecated. Refer to ComputeConfiguration instead. | The number of memory-optimized Neptune Capacity Units (m-NCUs) allocated to the graph.<br>Note:<br>This field is deprecated. For backward compatibility, it returns `memory` for a `provisionedGraph` and `minMemory` for a `graphSession`. Use `computeConfiguration` instead. |
| `computeConfiguration` | [ComputeConfiguration](shapes-1.md#computeconfiguration) | body |  | The compute configuration of the graph: either a provisioned graph or a graph session. |
| `endpoint` | string | body |  | The graph endpoint. |
| `publicConnectivity` | boolean | body |  | If `true`, the graph has a public endpoint, otherwise not. |
| `vectorSearchConfiguration` | [VectorSearchConfiguration](shapes-1.md#vectorsearchconfiguration) | body |  | The vector-search configuration for the graph, which specifies the vector dimension to use in the vector index, if any. |
| `replicaCount` | integer | body | range 0..2 | The number of replicas for the graph. |
| `kmsKeyIdentifier` | string | body | length 1..1024; pattern `^arn:aws[^:]*:kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The ID of the KMS key used to encrypt and decrypt graph data. |
| `sourceSnapshotId` | string | body | pattern `^gs-[a-z0-9]{10}$` | The ID of the snapshot from which the graph was created, if any. |
| `deletionProtection` | boolean | body |  | If `true`, deletion protection is enabled for the graph. |
| `buildNumber` | string | body |  | The build number of the graph. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/neptune-graph/service/2023-11-29/neptune-graph-2023-11-29.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: input members of the operation `CreateGraph`: `provisionedMemory` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "ProvisionedMemory is deprecated. Use ComputeConfiguration instead.", since "2026-11-25").
- Deprecated: output members of the operation `CreateGraph`: `provisionedMemory` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "ProvisionedMemory is deprecated. Refer to ComputeConfiguration instead.", since "2026-11-25").
- Deprecated: output members of the operation `DeleteGraph`: `provisionedMemory` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "ProvisionedMemory is deprecated. Refer to ComputeConfiguration instead.", since "2026-11-25").
- Deprecated: output members of the operation `GetGraph`: `provisionedMemory` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "ProvisionedMemory is deprecated. Refer to ComputeConfiguration instead.", since "2026-11-25").
- Deprecated: output members of the operation `ResetGraph`: `provisionedMemory` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "ProvisionedMemory is deprecated. Refer to ComputeConfiguration instead.", since "2026-11-25").
- Deprecated: input members of the operation `RestoreGraphFromSnapshot`: `provisionedMemory` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "ProvisionedMemory is deprecated. Use ComputeConfiguration instead.", since "2026-11-25").
- Deprecated: output members of the operation `RestoreGraphFromSnapshot`: `provisionedMemory` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "ProvisionedMemory is deprecated. Refer to ComputeConfiguration instead.", since "2026-11-25").
- Deprecated: output members of the operation `StartGraph`: `provisionedMemory` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "ProvisionedMemory is deprecated. Refer to ComputeConfiguration instead.", since "2026-11-25").
- Deprecated: output members of the operation `StopGraph`: `provisionedMemory` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "ProvisionedMemory is deprecated. Refer to ComputeConfiguration instead.", since "2026-11-25").
- Deprecated: input members of the operation `UpdateGraph`: `provisionedMemory` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "ProvisionedMemory is deprecated. Use ComputeConfiguration instead.", since "2026-11-25").
- Deprecated: output members of the operation `UpdateGraph`: `provisionedMemory` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "ProvisionedMemory is deprecated. Refer to ComputeConfiguration instead.", since "2026-11-25").
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_neptune-graph.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `CancelQuery`: `neptune-graph:CancelQuery` (linked to https://docs.aws.amazon.com/neptune-analytics/latest/apiref/API_CancelQuery.html) | `GetGraphSummary`: `neptune-graph:GetGraphSummary` (linked to https://docs.aws.amazon.com/neptune-analytics/latest/apiref/API_GetGraphSummary.html) | `ListQueries`: `neptune-graph:ListQueries` (linked to https://docs.aws.amazon.com/neptune-analytics/latest/apiref/API_ListQueries.html).
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/neptune-graph/2023-11-29/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/neptune-graph/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
