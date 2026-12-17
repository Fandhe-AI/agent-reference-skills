---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/neptune-graph/service/2023-11-29/neptune-graph-2023-11-29.json
---

# Amazon Neptune Graph data types (neptune-graph)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `neptune-graph`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/neptune-graph/service/2023-11-29/neptune-graph-2023-11-29.json#L1776-L1786 (shape `BlankNodeHandling`, lines 1776-1786 of the model file, verbatim):

```json
    "com.amazonaws.neptunegraph#BlankNodeHandling": {
      "type": "enum",
      "members": {
        "CONVERT_TO_IRI": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "convertToIri"
          }
        }
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- Raised in case of an authentication or authorization failure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | A message describing the problem. |

### BlankNodeHandling

- Kind: enum

| Value | Description |
|---|---|
| `convertToIri` |  |

### ComputeConfiguration

- Kind: union
- The compute configuration of a graph. A graph is either a provisioned graph or a graph session.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `provisionedGraph` | [ProvisionedGraphConfiguration](shapes-1.md#provisionedgraphconfiguration) | no |  | Configuration for a provisioned graph. A provisioned graph uses dedicated compute that is always available. Use provisioned graphs for workloads that require higher memory or predictable latency. |
| `graphSession` | [GraphSessionConfiguration](shapes-1.md#graphsessionconfiguration) | no |  | Configuration for a graph session. A graph session uses ephemeral compute that is bootstrapped when a query is sent to the graph. The compute is automatically stopped after a few minutes with no traffic; the next query bootstraps the compute again. Queries that bootstrap the compute are subject to cold start latency. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- Raised when a conflict is encountered.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | A message describing the problem. |
| `reason` | [ConflictExceptionReason](shapes-1.md#conflictexceptionreason) | no |  | The reason for the conflict exception. |

### ConflictExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `CONCURRENT_MODIFICATION` |  |

### EdgeStructure

- Kind: structure
- Contains information about an edge in a Neptune Analytics graph.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `count` | long | no |  | The number of instances of the edge in the graph. |
| `edgeProperties` | list<string> | no |  | A list of the properties associated with the edge. |

### ExplainMode

- Kind: enum

| Value | Description |
|---|---|
| `STATIC` |  |
| `DETAILS` |  |

### ExportFilter

- Kind: structure
- This is the top-level field for specifying vertex or edge filters. If the ExportFilter is not provided, then all properties for all labels will be exported. If the ExportFilter is provided but is an empty object, then no data will be exported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `vertexFilter` | map<string, [ExportFilterElement](shapes-1.md#exportfilterelement)> | no |  | Used to specify filters on a per-label basis for vertices. This allows you to control which vertex labels and properties are included in the export. |
| `edgeFilter` | map<string, [ExportFilterElement](shapes-1.md#exportfilterelement)> | no |  | Used to specify filters on a per-label basis for edges. This allows you to control which edge labels and properties are included in the export. |

### ExportFilterElement

- Kind: structure
- Specifies which properties of that label should be included in the export.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `properties` | map<string, [ExportFilterPropertyAttributes](shapes-1.md#exportfilterpropertyattributes)> | no |  | Each property is defined by a key-value pair, where the key is the desired output property name (e.g. "name"), and the value is an object. |

### ExportFilterPropertyAttributes

- Kind: structure
- A structure representing a property's attributes. It is a map object of outputType, sourcePropertyName and multiValueHandling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `outputType` | string | no | pattern `^(Any\|Byte\|Short\|Int\|Long\|Float\|Double\|String\|Bool\|Boolean\|Float\[\]\|Double\[\])$` | Specifies the data type to use for the property in the exported data (e.g. "String", "Int", "Float"). If a type is not provided, the export process will determine the type. If a given property is present as multiple types (e.g. one vertex has "height" stored as a double, and another edge has it stored as a string), the type will be of Any type, otherwise, it will be the type of the property as present in vertices. |
| `sourcePropertyName` | string | no | length 1..128 | The name of the property as it exists in the original graph data. If not provided, it is assumed that the key matches the desired sourcePropertyName. |
| `multiValueHandling` | [MultiValueHandlingType](shapes-1.md#multivaluehandlingtype) | no | model default `"PICK_FIRST"` | Specifies how to handle properties that have multiple values. Can be either `TO_LIST` to export all values as a list, or `PICK_FIRST` to export the first value encountered. If not specified, the default value is `PICK_FIRST`. |

### ExportFormat

- Kind: enum

| Value | Description |
|---|---|
| `PARQUET` |  |
| `CSV` |  |

### ExportTaskDetails

- Kind: structure
- Contains details about the specified export task.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `startTime` | timestamp | yes |  | The start time of the export task. |
| `timeElapsedSeconds` | long | yes |  | The time elapsed, in seconds, since the start time of the export task. |
| `progressPercentage` | integer | yes |  | The number of progress percentage of the export task. |
| `numVerticesWritten` | long | no |  | The number of exported vertices. |
| `numEdgesWritten` | long | no |  | The number of exported edges. |

### ExportTaskStatus

- Kind: enum

| Value | Description |
|---|---|
| `INITIALIZING` |  |
| `EXPORTING` |  |
| `SUCCEEDED` |  |
| `FAILED` |  |
| `CANCELLING` |  |
| `CANCELLED` |  |
| `DELETED` |  |

### ExportTaskSummary

- Kind: structure
- Provides details about an export task.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `graphId` | string | yes | pattern `^g-[a-z0-9]{10}$` | The source graph identifier of the export task. |
| `roleArn` | string | yes | pattern `^arn:aws[^:]*:iam::\d{12}:(role\|role/service-role)(/[\w+=,.@-]+)+$` | The ARN of the IAM role that will allow the data to be exported to the destination. |
| `taskId` | string | yes | pattern `^t-[a-z0-9]{10}$` | The unique identifier of the export task. |
| `status` | [ExportTaskStatus](shapes-1.md#exporttaskstatus) | yes |  | The current status of the export task. |
| `format` | [ExportFormat](shapes-1.md#exportformat) | yes |  | The format of the export task. |
| `destination` | string | yes | length 1..1024 | The Amazon S3 URI of the export task where data will be exported to. |
| `kmsKeyIdentifier` | string | yes | length 1..1024; pattern `^arn:aws[^:]*:kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The KMS key identifier of the export task. |
| `parquetType` | [ParquetType](shapes-1.md#parquettype) | no |  | The parquet type of the export task. |
| `statusReason` | string | no |  | The reason that the export task has this status value. |

### Format

- Kind: enum

| Value | Description |
|---|---|
| `CSV` |  |
| `OPEN_CYPHER` |  |
| `PARQUET` |  |
| `NTRIPLES` |  |

### GraphDataSummary

- Kind: structure
- Summary information about the graph.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `numNodes` | long | no |  | The number of nodes in the graph. |
| `numEdges` | long | no |  | The number of edges in the graph. |
| `numNodeLabels` | long | no |  | The number of distinct node labels in the graph. |
| `numEdgeLabels` | long | no |  | The number of unique edge labels in the graph. |
| `nodeLabels` | list<string> | no |  | A list of distinct node labels in the graph. |
| `edgeLabels` | list<string> | no |  | A list of the edge labels in the graph. |
| `numNodeProperties` | long | no |  | The number of distinct node properties in the graph. |
| `numEdgeProperties` | long | no |  | The number of edge properties in the graph. |
| `nodeProperties` | list<map<string, long>> | no |  | A list of the distinct node properties in the graph, along with the count of nodes where each property is used. |
| `edgeProperties` | list<map<string, long>> | no |  | A list of the distinct edge properties in the graph, along with the count of edges where each property is used. |
| `totalNodePropertyValues` | long | no |  | The total number of usages of all node properties. |
| `totalEdgePropertyValues` | long | no |  | The total number of usages of all edge properties. |
| `nodeStructures` | list<[NodeStructure](shapes-1.md#nodestructure)> | no |  | This field is only present when the requested mode is DETAILED. It contains a list of node structures. |
| `edgeStructures` | list<[EdgeStructure](shapes-1.md#edgestructure)> | no |  | This field is only present when the requested mode is DETAILED. It contains a list of edge structures. |

### GraphSessionConfiguration

- Kind: structure
- The compute configuration for a graph session.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `minMemory` | integer | no | range 4..8 | The minimum Session Neptune Capacity Units (s-NCUs) available to the graph session.<br>A graph session can burst up to 2x the configured min memory. For example, a `minMemory` of 4 can burst up to 8 s-NCUs, and a `minMemory` of 8 can burst up to 16 s-NCUs. |

### GraphSnapshotSummary

- Kind: structure
- Details about a graph snapshot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | pattern `^gs-[a-z0-9]{10}$` | The unique identifier of the graph snapshot. |
| `name` | string | yes | length 1..63; pattern `^(?!gs-)[a-z][a-z0-9]*(-[a-z0-9]+)*$` | The snapshot name. For example: `my-snapshot-1`.<br>The name must contain from 1 to 63 letters, numbers, or hyphens, and its first character must be a letter. It cannot end with a hyphen or contain two consecutive hyphens. Only lowercase letters are allowed. |
| `arn` | string | yes |  | The ARN of the graph snapshot. |
| `sourceGraphId` | string | no | pattern `^g-[a-z0-9]{10}$` | The graph identifier for the graph for which a snapshot is to be created. |
| `snapshotCreateTime` | timestamp | no |  | The time when the snapshot was created. |
| `status` | [SnapshotStatus](shapes-1.md#snapshotstatus) | no |  | The status of the graph snapshot. |
| `kmsKeyIdentifier` | string | no | length 1..1024; pattern `^arn:aws[^:]*:kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The ID of the KMS key used to encrypt and decrypt the snapshot. |

### GraphStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `AVAILABLE` |  |
| `DELETING` |  |
| `RESETTING` |  |
| `UPDATING` |  |
| `SNAPSHOTTING` |  |
| `FAILED` |  |
| `IMPORTING` |  |
| `STARTING` |  |
| `STOPPING` |  |
| `STOPPED` |  |

### GraphSummary

- Kind: structure
- Summary details about a graph.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | pattern `^g-[a-z0-9]{10}$` | The unique identifier of the graph. |
| `name` | string | yes | length 1..63; pattern `^(?!g-)[a-z][a-z0-9]*(-[a-z0-9]+)*$` | The name of the graph. |
| `arn` | string | yes |  | The ARN associated with the graph. |
| `status` | [GraphStatus](shapes-1.md#graphstatus) | no |  | The status of the graph. |
| `provisionedMemory` | integer | no | range 1..24576; deprecated: ProvisionedMemory is deprecated. Refer to ComputeConfiguration instead. | The number of memory-optimized Neptune Capacity Units (m-NCUs) allocated to the graph.<br>Note:<br>This field is deprecated. For backward compatibility, it returns `memory` for a `provisionedGraph` and `minMemory` for a `graphSession`. Use `computeConfiguration` instead. |
| `publicConnectivity` | boolean | no |  | If `true`, the graph has a public endpoint, otherwise not. |
| `endpoint` | string | no |  | The graph endpoint. |
| `replicaCount` | integer | no | range 0..2 | The number of replicas for the graph. |
| `kmsKeyIdentifier` | string | no |  | The ID of the KMS key used to encrypt and decrypt graph data. |
| `deletionProtection` | boolean | no |  | If `true`, deletion protection is enabled for the graph. |
| `computeConfiguration` | [ComputeConfiguration](shapes-1.md#computeconfiguration) | no |  | The compute configuration of the graph: either a provisioned graph or a graph session. |

### GraphSummaryMode

- Kind: enum

| Value | Description |
|---|---|
| `BASIC` |  |
| `DETAILED` |  |

### ImportOptions

- Kind: union
- Options for how to perform an import.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `neptune` | [NeptuneImportOptions](shapes-1.md#neptuneimportoptions) | no |  | Options for importing data from a Neptune database. |

### ImportTaskDetails

- Kind: structure
- Contains details about an import task.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | string | yes |  | Status of the import task. |
| `startTime` | timestamp | yes |  | Time at which the import task started. |
| `timeElapsedSeconds` | long | yes |  | Seconds elapsed since the import task started. |
| `progressPercentage` | integer | yes |  | The percentage progress so far. |
| `errorCount` | integer | yes |  | The number of errors encountered so far. |
| `errorDetails` | string | no |  | Details about the errors that have been encountered. |
| `statementCount` | long | yes |  | The number of statements in the import task. |
| `dictionaryEntryCount` | long | yes |  | The number of dictionary entries in the import task. |

### ImportTaskStatus

- Kind: enum

| Value | Description |
|---|---|
| `INITIALIZING` |  |
| `EXPORTING` |  |
| `ANALYZING_DATA` |  |
| `IMPORTING` |  |
| `REPROVISIONING` |  |
| `ROLLING_BACK` |  |
| `SUCCEEDED` |  |
| `FAILED` |  |
| `CANCELLING` |  |
| `CANCELLED` |  |
| `DELETED` |  |

### ImportTaskSummary

- Kind: structure
- Details about an import task.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `graphId` | string | no | pattern `^g-[a-z0-9]{10}$` | The unique identifier of the Neptune Analytics graph. |
| `taskId` | string | yes | pattern `^t-[a-z0-9]{10}$` | The unique identifier of the import task. |
| `source` | string | yes |  | A URL identifying to the location of the data to be imported. This can be an Amazon S3 path, or can point to a Neptune database endpoint or snapshot |
| `format` | [Format](shapes-1.md#format) | no |  | Specifies the format of S3 data to be imported. Valid values are `CSV`, which identifies the [Gremlin CSV format](https://docs.aws.amazon.com/neptune/latest/userguide/bulk-load-tutorial-format-gremlin.html) or `OPENCYPHER`, which identies the [openCypher load format](https://docs.aws.amazon.com/neptune/latest/userguide/bulk-load-tutorial-format-opencypher.html). |
| `parquetType` | [ParquetType](shapes-1.md#parquettype) | no |  | The parquet type of the import task. |
| `roleArn` | string | yes | pattern `^arn:aws[^:]*:iam::\d{12}:(role\|role/service-role)(/[\w+=,.@-]+)+$` | The ARN of the IAM role that will allow access to the data that is to be imported. |
| `status` | [ImportTaskStatus](shapes-1.md#importtaskstatus) | yes |  | Status of the import task. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- A failure occurred on the server.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | A message describing the problem. |

### MultiValueHandlingType

- Kind: enum

| Value | Description |
|---|---|
| `TO_LIST` |  |
| `PICK_FIRST` |  |

### NeptuneImportOptions

- Kind: structure
- Options for how to import Neptune data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3ExportPath` | string | yes | length 1..1024 | The path to an S3 bucket from which to import data. |
| `s3ExportKmsKeyId` | string | yes | length 1..1024 | The KMS key to use to encrypt data in the S3 bucket where the graph data is exported |
| `preserveDefaultVertexLabels` | boolean | no |  | Neptune Analytics supports label-less vertices and no labels are assigned unless one is explicitly provided. Neptune assigns default labels when none is explicitly provided. When importing the data into Neptune Analytics, the default vertex labels can be omitted by setting preserveDefaultVertexLabels to false. Note that if the vertex only has default labels, and has no other properties or edges, then the vertex will effectively not get imported into Neptune Analytics when preserveDefaultVertexLabels is set to false. |
| `preserveEdgeIds` | boolean | no |  | Neptune Analytics currently does not support user defined edge ids. The edge ids are not imported by default. They are imported if preserveEdgeIds is set to true, and ids are stored as properties on the relationships with the property name neptuneEdgeId. |

### NodeStructure

- Kind: structure
- Information about a node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `count` | long | no |  | The number of instances of this node. |
| `nodeProperties` | list<string> | no |  | Properties associated with this node. |
| `distinctOutgoingEdgeLabels` | list<string> | no |  | The outgoing edge labels associated with this node. |

### ParquetType

- Kind: enum

| Value | Description |
|---|---|
| `COLUMNAR` |  |

### PlanCacheType

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |
| `AUTO` |  |

### PrivateGraphEndpointStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `AVAILABLE` |  |
| `DELETING` |  |
| `FAILED` |  |

### PrivateGraphEndpointSummary

- Kind: structure
- Details about a private graph endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `vpcId` | string | yes | pattern `^vpc-[a-z0-9]+$` | The ID of the VPC in which the private graph endpoint is located. |
| `subnetIds` | list<string> | yes | length 1..6 | The subnet IDs associated with the private graph endpoint. |
| `status` | [PrivateGraphEndpointStatus](shapes-1.md#privategraphendpointstatus) | yes |  | The status of the private graph endpoint. |
| `vpcEndpointId` | string | no | pattern `^vpce-[0-9a-f]{17}$` | The ID of the VPC endpoint. |

### ProvisionedGraphConfiguration

- Kind: structure
- The compute configuration for a provisioned graph.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `memory` | integer | yes | range 1..24576 | The provisioned memory-optimized Neptune Capacity Units (m-NCUs) to use for the graph. |

### QueryLanguage

- Kind: enum

| Value | Description |
|---|---|
| `OPEN_CYPHER` |  |

### QueryState

- Kind: enum

| Value | Description |
|---|---|
| `RUNNING` |  |
| `WAITING` |  |
| `CANCELLING` |  |

### QueryStateInput

- Kind: enum

| Value | Description |
|---|---|
| `ALL` |  |
| `RUNNING` |  |
| `WAITING` |  |
| `CANCELLING` |  |

### QuerySummary

- Kind: structure
- Details of the query listed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no |  | A string representation of the id of the query. |
| `queryString` | string | no |  | The actual query text. The `queryString` may be truncated if the actual query string is too long. |
| `waited` | integer | no |  | The amount of time, in milliseconds, the query has waited in the queue before being picked up by a worker thread. |
| `elapsed` | integer | no |  | The running time of the query, in milliseconds. |
| `state` | [QueryState](shapes-1.md#querystate) | no |  | State of the query. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- A specified resource could not be located.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | A message describing the problem. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- A service quota was exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | A message describing the problem. |
| `resourceId` | string | no |  | The identifier of the resource that exceeded quota. |
| `resourceType` | string | no |  | The type of the resource that exceeded quota. Ex: Graph, Snapshot |
| `serviceCode` | string | no |  | The service code that exceeded quota. |
| `quotaCode` | string | no |  | Service quota code of the resource for which quota was exceeded. |

### SnapshotStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `AVAILABLE` |  |
| `DELETING` |  |
| `FAILED` |  |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The exception was interrupted by throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | A message describing the problem. |

### UnprocessableException

- Kind: structure (error, client, HTTP 422)
- Request cannot be processed due to known reasons. Eg. partition full.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | A message describing the problem. |
| `reason` | [UnprocessableExceptionReason](shapes-1.md#unprocessableexceptionreason) | yes |  | The reason for the unprocessable exception. |

### UnprocessableExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `QUERY_TIMEOUT` |  |
| `INTERNAL_LIMIT_EXCEEDED` |  |
| `MEMORY_LIMIT_EXCEEDED` |  |
| `STORAGE_LIMIT_EXCEEDED` |  |
| `PARTITION_FULL` |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- A resource could not be validated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | A message describing the problem. |
| `reason` | [ValidationExceptionReason](shapes-1.md#validationexceptionreason) | no |  | The reason that the resource could not be validated. |

### ValidationExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `CONSTRAINT_VIOLATION` |  |
| `ILLEGAL_ARGUMENT` |  |
| `MALFORMED_QUERY` |  |
| `QUERY_CANCELLED` |  |
| `QUERY_TOO_LARGE` |  |
| `UNSUPPORTED_OPERATION` |  |
| `BAD_REQUEST` |  |

### VectorSearchConfiguration

- Kind: structure
- Specifies the number of dimensions for vector embeddings loaded into the graph. Max = 65535

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dimension` | integer | yes | range 1..65536 | The number of dimensions. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/neptune-graph/service/2023-11-29/neptune-graph-2023-11-29.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Deprecated: members of the data type `GraphSummary`: `provisionedMemory` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "ProvisionedMemory is deprecated. Refer to ComputeConfiguration instead.", since "2026-11-25").

## Related

- [README](README.md)
