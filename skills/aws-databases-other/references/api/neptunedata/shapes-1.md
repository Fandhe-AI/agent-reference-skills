---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/neptunedata/service/2023-08-01/neptunedata-2023-08-01.json
---

# Amazon NeptuneData data types (neptunedata)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `neptunedata`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/neptunedata/service/2023-08-01/neptunedata-2023-08-01.json#L2488-L2498 (shape `Encoding`, lines 2488-2498 of the model file, verbatim):

```json
    "com.amazonaws.neptunedata#Encoding": {
      "type": "enum",
      "members": {
        "GZIP": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "gzip"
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
| `detailedMessage` | string | yes |  | A detailed message describing the problem. |
| `requestId` | string | yes |  | The ID of the request in question. |
| `code` | string | yes |  | The HTTP status code returned with the exception. |

### Action

- Kind: enum

| Value | Description |
|---|---|
| `initiateDatabaseReset` |  |
| `performDatabaseReset` |  |

### BadRequestException

- Kind: structure (error, client, HTTP 400)
- Raised when a request is submitted that cannot be processed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `detailedMessage` | string | yes |  | A detailed message describing the problem. |
| `requestId` | string | yes |  | The ID of the bad request. |
| `code` | string | yes |  | The HTTP status code returned with the exception. |

### BulkLoadIdNotFoundException

- Kind: structure (error, client, HTTP 404)
- Raised when a specified bulk-load job ID cannot be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `detailedMessage` | string | yes |  | A detailed message describing the problem. |
| `requestId` | string | yes |  | The bulk-load job ID that could not be found. |
| `code` | string | yes |  | The HTTP status code returned with the exception. |

### CancelledByMaintenanceException

- Kind: structure (error, server, HTTP 500)
- Raised when a request is cancelled because the storage layer entered maintenance mode. This typically happens during a customer-initiated operation such as an index rebuild. It should be treated like `ConcurrentModificationException`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `detailedMessage` | string | yes |  | A detailed message describing the problem. |
| `requestId` | string | yes |  | The ID of the request in question. |
| `code` | string | yes |  | The HTTP status code returned with the exception. |

### CancelledByUserException

- Kind: structure (error, server, HTTP 500)
- Raised when a user cancelled a request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `detailedMessage` | string | yes |  | A detailed message describing the problem. |
| `requestId` | string | yes |  | The ID of the request in question. |
| `code` | string | yes |  | The HTTP status code returned with the exception. |

### ClientTimeoutException

- Kind: structure (error, client, HTTP 408)
- Raised when a request timed out in the client.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `detailedMessage` | string | yes |  | A detailed message describing the problem. |
| `requestId` | string | yes |  | The ID of the request in question. |
| `code` | string | yes |  | The HTTP status code returned with the exception. |

### ConcurrentModificationException

- Kind: structure (error, server, HTTP 500)
- Raised when a request attempts to modify data that is concurrently being modified by another process.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `detailedMessage` | string | yes |  | A detailed message describing the problem. |
| `requestId` | string | yes |  | The ID of the request in question. |
| `code` | string | yes |  | The HTTP status code returned with the exception. |

### ConstraintViolationException

- Kind: structure (error, client, HTTP 400)
- Raised when a value in a request field did not satisfy required constraints.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `detailedMessage` | string | yes |  | A detailed message describing the problem. |
| `requestId` | string | yes |  | The ID of the request in question. |
| `code` | string | yes |  | The HTTP status code returned with the exception. |

### CustomModelTrainingParameters

- Kind: structure
- Contains custom model training parameters. See [Custom models in Neptune ML](https://docs.aws.amazon.com/neptune/latest/userguide/machine-learning-custom-models.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourceS3DirectoryPath` | string | yes |  | The path to the Amazon S3 location where the Python module implementing your model is located. This must point to a valid existing Amazon S3 location that contains, at a minimum, a training script, a transform script, and a `model-hpo-configuration.json` file. |
| `trainingEntryPointScript` | string | no |  | The name of the entry point in your module of a script that performs model training and takes hyperparameters as command-line arguments, including fixed hyperparameters. The default is `training.py`. |
| `transformEntryPointScript` | string | no |  | The name of the entry point in your module of a script that should be run after the best model from the hyperparameter search has been identified, to compute the model artifacts necessary for model deployment. It should be able to run with no command-line arguments.The default is `transform.py`. |

### CustomModelTransformParameters

- Kind: structure
- Contains custom model transform parameters. See [Use a trained model to generate new model artifacts](https://docs.aws.amazon.com/neptune/latest/userguide/machine-learning-model-transform.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourceS3DirectoryPath` | string | yes |  | The path to the Amazon S3 location where the Python module implementing your model is located. This must point to a valid existing Amazon S3 location that contains, at a minimum, a training script, a transform script, and a `model-hpo-configuration.json` file. |
| `transformEntryPointScript` | string | no |  | The name of the entry point in your module of a script that should be run after the best model from the hyperparameter search has been identified, to compute the model artifacts necessary for model deployment. It should be able to run with no command-line arguments. The default is `transform.py`. |

### DeleteStatisticsValueMap

- Kind: structure
- The payload for DeleteStatistics.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `active` | boolean | no |  | The current status of the statistics. |
| `statisticsId` | string | no |  | The ID of the statistics generation run that is currently occurring. |

### DictionariesInfo

- Kind: structure
- Contains dictionary storage metrics for the Neptune database, including total dictionary size and entry count, and the size and count for blob (large value) entries.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `total` | [StorageMetrics](shapes-1.md#storagemetrics) | no |  | The total size and entry count across all dictionary entries. |
| `blobs` | [StorageMetrics](shapes-1.md#storagemetrics) | no |  | The size and entry count for the blob (large value) dictionary entries. |

### EdgeStructure

- Kind: structure
- An edge structure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `count` | long | no |  | The number of edges that have this specific structure. |
| `edgeProperties` | list<string> | no |  | A list of edge properties present in this specific structure. |

### Encoding

- Kind: enum

| Value | Description |
|---|---|
| `gzip` |  |

### ExpiredStreamException

- Kind: structure (error, client, HTTP 400)
- Raised when a request attempts to access an stream that has expired.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `detailedMessage` | string | yes |  | A detailed message describing the problem. |
| `requestId` | string | yes |  | The ID of the request in question. |
| `code` | string | yes |  | The HTTP status code returned with the exception. |

### FailureByQueryException

- Kind: structure (error, server, HTTP 500)
- Raised when a request fails.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `detailedMessage` | string | yes |  | A detailed message describing the problem. |
| `requestId` | string | yes |  | The ID of the request in question. |
| `code` | string | yes |  | The HTTP status code returned with the exception. |

### FastResetToken

- Kind: structure
- A structure containing the fast reset token used to initiate a fast reset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `token` | string | no |  | A UUID generated by the database in the `initiateDatabaseReset` action, and then consumed by the `performDatabaseReset` to reset the database. |

### Format

- Kind: enum

| Value | Description |
|---|---|
| `csv` |  |
| `opencypher` |  |
| `ntriples` |  |
| `nquads` |  |
| `rdfxml` |  |
| `turtle` |  |

### GraphSummaryType

- Kind: enum

| Value | Description |
|---|---|
| `basic` |  |
| `detailed` |  |

### GremlinQueryStatus

- Kind: structure
- Captures the status of a Gremlin query (see the [Gremlin query status API](https://docs.aws.amazon.com/neptune/latest/userguide/gremlin-api-status.html) page).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `queryId` | string | no |  | The ID of the Gremlin query. |
| `queryString` | string | no |  | The query string of the Gremlin query. |
| `queryEvalStats` | [QueryEvalStats](shapes-1.md#queryevalstats) | no |  | The query statistics of the Gremlin query. |

### GremlinQueryStatusAttributes

- Kind: structure
- Contains status components of a Gremlin query.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The status message. |
| `code` | integer | no |  | The HTTP response code returned fro the Gremlin query request.. |
| `attributes` | document | no |  | Attributes of the Gremlin query status. |

### IllegalArgumentException

- Kind: structure (error, client, HTTP 400)
- Raised when an argument in a request is not supported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `detailedMessage` | string | yes |  | A detailed message describing the problem. |
| `requestId` | string | yes |  | The ID of the request in question. |
| `code` | string | yes |  | The HTTP status code returned with the exception. |

### InternalFailureException

- Kind: structure (error, server, HTTP 500)
- Raised when the processing of the request failed unexpectedly.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `detailedMessage` | string | yes |  | A detailed message describing the problem. |
| `requestId` | string | yes |  | The ID of the request in question. |
| `code` | string | yes |  | The HTTP status code returned with the exception. |

### InvalidArgumentException

- Kind: structure (error, client, HTTP 400)
- Raised when an argument in a request has an invalid value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `detailedMessage` | string | yes |  | A detailed message describing the problem. |
| `requestId` | string | yes |  | The ID of the request in question. |
| `code` | string | yes |  | The HTTP status code returned with the exception. |

### InvalidNumericDataException

- Kind: structure (error, client, HTTP 400)
- Raised when invalid numerical data is encountered when servicing a request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `detailedMessage` | string | yes |  | A detailed message describing the problem. |
| `requestId` | string | yes |  | The ID of the request in question. |
| `code` | string | yes |  | The HTTP status code returned with the exception. |

### InvalidParameterException

- Kind: structure (error, client, HTTP 400)
- Raised when a parameter value is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `detailedMessage` | string | yes |  | A detailed message describing the problem. |
| `requestId` | string | yes |  | The ID of the request that includes an invalid parameter. |
| `code` | string | yes |  | The HTTP status code returned with the exception. |

### IteratorType

- Kind: enum

| Value | Description |
|---|---|
| `AT_SEQUENCE_NUMBER` |  |
| `AFTER_SEQUENCE_NUMBER` |  |
| `TRIM_HORIZON` |  |
| `LATEST` |  |

### LoadUrlAccessDeniedException

- Kind: structure (error, client, HTTP 400)
- Raised when access is denied to a specified load URL.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `detailedMessage` | string | yes |  | A detailed message describing the problem. |
| `requestId` | string | yes |  | The ID of the request in question. |
| `code` | string | yes |  | The HTTP status code returned with the exception. |

### LoaderIdResult

- Kind: structure
- Contains a list of load IDs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `loadIds` | list<string> | no |  | A list of load IDs. |

### MLResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- Raised when a specified machine-learning resource could not be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `detailedMessage` | string | yes |  | A detailed message describing the problem. |
| `requestId` | string | yes |  | The ID of the request in question. |
| `code` | string | yes |  | The HTTP status code returned with the exception. |

### MalformedQueryException

- Kind: structure (error, client, HTTP 400)
- Raised when a query is submitted that is syntactically incorrect or does not pass additional validation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `detailedMessage` | string | yes |  | A detailed message describing the problem. |
| `requestId` | string | yes |  | The ID of the malformed query request. |
| `code` | string | yes |  | The HTTP status code returned with the exception. |

### MemoryLimitExceededException

- Kind: structure (error, server, HTTP 500)
- Raised when a request fails because of insufficient memory resources. The request can be retried.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `detailedMessage` | string | yes |  | A detailed message describing the problem. |
| `requestId` | string | yes |  | The ID of the request that failed. |
| `code` | string | yes |  | The HTTP status code returned with the exception. |

### MethodNotAllowedException

- Kind: structure (error, client, HTTP 405)
- Raised when the HTTP method used by a request is not supported by the endpoint being used.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `detailedMessage` | string | yes |  | A detailed message describing the problem. |
| `requestId` | string | yes |  | The ID of the request in question. |
| `code` | string | yes |  | The HTTP status code returned with the exception. |

### MissingParameterException

- Kind: structure (error, client, HTTP 400)
- Raised when a required parameter is missing.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `detailedMessage` | string | yes |  | A detailed message describing the problem. |
| `requestId` | string | yes |  | The ID of the request in which the parameter is missing. |
| `code` | string | yes |  | The HTTP status code returned with the exception. |

### MlConfigDefinition

- Kind: structure
- Contains a Neptune ML configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The configuration name. |
| `arn` | string | no |  | The ARN for the configuration. |

### MlResourceDefinition

- Kind: structure
- Defines a Neptune ML resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The resource name. |
| `arn` | string | no |  | The resource ARN. |
| `status` | string | no |  | The resource status. |
| `outputLocation` | string | no |  | The output location. |
| `failureReason` | string | no |  | The failure reason, in case of a failure. |
| `cloudwatchLogUrl` | string | no |  | The CloudWatch log URL for the resource. |

### Mode

- Kind: enum

| Value | Description |
|---|---|
| `RESUME` |  |
| `NEW` |  |
| `AUTO` |  |

### NodeStructure

- Kind: structure
- A node structure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `count` | long | no |  | Number of nodes that have this specific structure. |
| `nodeProperties` | list<string> | no |  | A list of the node properties present in this specific structure. |
| `distinctOutgoingEdgeLabels` | list<string> | no |  | A list of distinct outgoing edge labels present in this specific structure. |

### OpenCypherExplainMode

- Kind: enum

| Value | Description |
|---|---|
| `static` |  |
| `dynamic` |  |
| `details` |  |

### Parallelism

- Kind: enum

| Value | Description |
|---|---|
| `LOW` |  |
| `MEDIUM` |  |
| `HIGH` |  |
| `OVERSUBSCRIBE` |  |

### ParsingException

- Kind: structure (error, client, HTTP 400)
- Raised when a parsing issue is encountered.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `detailedMessage` | string | yes |  | A detailed message describing the problem. |
| `requestId` | string | yes |  | The ID of the request in question. |
| `code` | string | yes |  | The HTTP status code returned with the exception. |

### PreconditionsFailedException

- Kind: structure (error, client, HTTP 400)
- Raised when a precondition for processing a request is not satisfied.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `detailedMessage` | string | yes |  | A detailed message describing the problem. |
| `requestId` | string | yes |  | The ID of the request in question. |
| `code` | string | yes |  | The HTTP status code returned with the exception. |

### PropertygraphData

- Kind: structure
- A Gremlin or openCypher change record.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The ID of the Gremlin or openCypher element. |
| `type` | string | yes |  | The type of this Gremlin or openCypher element. Must be one of:<br>- `v1` - Vertex label for Gremlin, or node label for openCypher.<br>- `vp` - Vertex properties for Gremlin, or node properties for openCypher.<br>- `e` - Edge and edge label for Gremlin, or relationship and relationship type for openCypher.<br>- `ep` - Edge properties for Gremlin, or relationship properties for openCypher. |
| `key` | string | yes |  | The property name. For element labels, this is `label`. |
| `value` | document | yes |  | This is a JSON object that contains a value field for the value itself, and a datatype field for the JSON data type of that value: |
| `from` | string | no |  | If this is an edge (type = `e`), the ID of the corresponding `from` vertex or source node. |
| `to` | string | no |  | If this is an edge (type = `e`), the ID of the corresponding `to` vertex or target node. |

### PropertygraphRecord

- Kind: structure
- Structure of a property graph record.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `commitTimestampInMillis` | long | yes |  | The time at which the commit for the transaction was requested, in milliseconds from the Unix epoch. |
| `eventId` | map<string, string> | yes |  | The sequence identifier of the stream change record. |
| `data` | [PropertygraphData](shapes-1.md#propertygraphdata) | yes |  | The serialized Gremlin or openCypher change record. |
| `op` | string | yes |  | The operation that created the change. |
| `isLastOp` | boolean | no |  | Only present if this operation is the last one in its transaction. If present, it is set to true. It is useful for ensuring that an entire transaction is consumed. |

### PropertygraphSummary

- Kind: structure
- The graph summary API returns a read-only list of node and edge labels and property keys, along with counts of nodes, edges, and properties. See [Graph summary response for a property graph (PG)](https://docs.aws.amazon.com/neptune/latest/userguide/neptune-graph-summary.html#neptune-graph-summary-pg-response).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `numNodes` | long | no |  | The number of nodes in the graph. |
| `numEdges` | long | no |  | The number of edges in the graph. |
| `numNodeLabels` | long | no |  | The number of distinct node labels in the graph. |
| `numEdgeLabels` | long | no |  | The number of distinct edge labels in the graph. |
| `nodeLabels` | list<string> | no |  | A list of the distinct node labels in the graph. |
| `edgeLabels` | list<string> | no |  | A list of the distinct edge labels in the graph. |
| `numNodeProperties` | long | no |  | A list of the distinct node properties in the graph, along with the count of nodes where each property is used. |
| `numEdgeProperties` | long | no |  | The number of distinct edge properties in the graph. |
| `nodeProperties` | list<map<string, long>> | no |  | The number of distinct node properties in the graph. |
| `edgeProperties` | list<map<string, long>> | no |  | A list of the distinct edge properties in the graph, along with the count of edges where each property is used. |
| `totalNodePropertyValues` | long | no |  | The total number of usages of all node properties. |
| `totalEdgePropertyValues` | long | no |  | The total number of usages of all edge properties. |
| `nodeStructures` | list<[NodeStructure](shapes-1.md#nodestructure)> | no |  | This field is only present when the requested mode is `DETAILED`. It contains a list of node structures. |
| `edgeStructures` | list<[EdgeStructure](shapes-1.md#edgestructure)> | no |  | This field is only present when the requested mode is `DETAILED`. It contains a list of edge structures. |

### PropertygraphSummaryValueMap

- Kind: structure
- Payload for the property graph summary response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `version` | string | no |  | The version of this graph summary response. |
| `lastStatisticsComputationTime` | timestamp | no |  | The timestamp, in ISO 8601 format, of the time at which Neptune last computed statistics. |
| `graphSummary` | [PropertygraphSummary](shapes-1.md#propertygraphsummary) | no |  | The graph summary. |

### QuadsIndexesInfo

- Kind: structure
- Contains storage information about quad indexes for both RDF and Property Graph data models.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RDF` | [QuadsInfo](shapes-1.md#quadsinfo) | no |  | Contains quad index information for the RDF (SPARQL) data model. |
| `PG` | [QuadsInfo](shapes-1.md#quadsinfo) | no |  | Contains quad index information for the Property Graph (Gremlin/openCypher) data model. |

### QuadsInfo

- Kind: structure
- Contains storage information about quad indexes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SPOG` | [StorageMetrics](shapes-1.md#storagemetrics) | no |  | Size and count information for the SPOG quad index. |
| `POGS` | [StorageMetrics](shapes-1.md#storagemetrics) | no |  | Size and count information for the POGS quad index. |
| `GPSO` | [StorageMetrics](shapes-1.md#storagemetrics) | no |  | Size and count information for the GPSO quad index. |
| `OSGP` | [StorageMetrics](shapes-1.md#storagemetrics) | no |  | Size and count information for the OSGP quad index. This index is optional. For details on how to enable it and evaluate the benefits and costs, see [Neptune Data Model](https://docs.aws.amazon.com/neptune/latest/userguide/feature-overview-data-model.html). |
| `PZSOG` | [StorageMetrics](shapes-1.md#storagemetrics) | no |  | Size and count information for the PZSOG quad index. |

### QueryEvalStats

- Kind: structure
- Structure to capture query statistics such as how many queries are running, accepted or waiting and their details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `waited` | integer | no |  | Indicates how long the query waited, in milliseconds. |
| `elapsed` | integer | no |  | The number of milliseconds the query has been running so far. |
| `cancelled` | boolean | no |  | Set to `TRUE` if the query was cancelled, or FALSE otherwise. |
| `subqueries` | document | no |  | The number of subqueries in this query. |

### QueryLanguageVersion

- Kind: structure
- Structure for expressing the query language version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `version` | string | yes |  | The version of the query language. |

### QueryLimitExceededException

- Kind: structure (error, server, HTTP 500)
- Raised when the number of active queries exceeds what the server can process. The query in question can be retried when the system is less busy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `detailedMessage` | string | yes |  | A detailed message describing the problem. |
| `requestId` | string | yes |  | The ID of the request which exceeded the limit. |
| `code` | string | yes |  | The HTTP status code returned with the exception. |

### QueryLimitException

- Kind: structure (error, client, HTTP 400)
- Raised when the size of a query exceeds the system limit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `detailedMessage` | string | yes |  | A detailed message describing the problem. |
| `requestId` | string | yes |  | The ID of the request that exceeded the limit. |
| `code` | string | yes |  | The HTTP status code returned with the exception. |

### QueryTooLargeException

- Kind: structure (error, client, HTTP 400)
- Raised when the body of a query is too large.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `detailedMessage` | string | yes |  | A detailed message describing the problem. |
| `requestId` | string | yes |  | The ID of the request that is too large. |
| `code` | string | yes |  | The HTTP status code returned with the exception. |

### RDFGraphSummary

- Kind: structure
- The RDF graph summary API returns a read-only list of classes and predicate keys, along with counts of quads, subjects, and predicates.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `numDistinctSubjects` | long | no |  | The number of distinct subjects in the graph. |
| `numDistinctPredicates` | long | no |  | The number of distinct predicates in the graph. |
| `numQuads` | long | no |  | The number of quads in the graph. |
| `numClasses` | long | no |  | The number of classes in the graph. |
| `classes` | list<string> | no |  | A list of the classes in the graph. |
| `predicates` | list<map<string, long>> | no |  | "A list of predicates in the graph, along with the predicate counts. |
| `subjectStructures` | list<[SubjectStructure](shapes-1.md#subjectstructure)> | no |  | This field is only present when the request mode is `DETAILED`. It contains a list of subject structures. |

### RDFGraphSummaryValueMap

- Kind: structure
- Payload for an RDF graph summary response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `version` | string | no |  | The version of this graph summary response. |
| `lastStatisticsComputationTime` | timestamp | no |  | The timestamp, in ISO 8601 format, of the time at which Neptune last computed statistics. |
| `graphSummary` | [RDFGraphSummary](shapes-1.md#rdfgraphsummary) | no |  | The graph summary of an RDF graph. See [Graph summary response for an RDF graph](https://docs.aws.amazon.com/neptune/latest/userguide/neptune-graph-summary.html#neptune-graph-summary-rdf-response). |

### ReadOnlyViolationException

- Kind: structure (error, client, HTTP 400)
- Raised when a request attempts to write to a read-only resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `detailedMessage` | string | yes |  | A detailed message describing the problem. |
| `requestId` | string | yes |  | The ID of the request in which the parameter is missing. |
| `code` | string | yes |  | The HTTP status code returned with the exception. |

### RebuildStatus

- Kind: enum
- Indicates the current state of a rebuild operation.

| Value | Description |
|---|---|
| `PREPARING` | The rebuild operation is being prepared. |
| `REBUILDING` | The rebuild operation is actively rebuilding indexes. |
| `COMPLETED` | The rebuild operation has completed successfully. |
| `FAILED` | The rebuild operation has failed (completely or partially). |
| `CANCELLED` | The rebuild operation was cancelled by the user. |
| `CANCELLING` | The rebuild operation was cancelled by the user and is in cancelling phase. |

### RefreshStatisticsIdMap

- Kind: structure
- Statistics for `REFRESH` mode.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `statisticsId` | string | no |  | The ID of the statistics generation run that is currently occurring. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- Raised when the specified resource could not be found. The resource might have been deleted or the identifier might be incorrect.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `detailedMessage` | string | yes |  | A detailed message describing the problem. |
| `requestId` | string | yes |  | The ID of the request in question. |
| `code` | string | yes |  | The HTTP status code returned with the exception. |

### S3BucketRegion

- Kind: enum

| Value | Description |
|---|---|
| `us-east-1` |  |
| `us-east-2` |  |
| `us-west-1` |  |
| `us-west-2` |  |
| `ca-central-1` |  |
| `sa-east-1` |  |
| `eu-north-1` |  |
| `eu-west-1` |  |
| `eu-west-2` |  |
| `eu-west-3` |  |
| `eu-central-1` |  |
| `me-south-1` |  |
| `af-south-1` |  |
| `ap-east-1` |  |
| `ap-northeast-1` |  |
| `ap-northeast-2` |  |
| `ap-southeast-1` |  |
| `ap-southeast-2` |  |
| `ap-south-1` |  |
| `cn-north-1` |  |
| `cn-northwest-1` |  |
| `us-gov-west-1` |  |
| `us-gov-east-1` |  |
| `ca-west-1` |  |
| `eu-south-2` |  |
| `il-central-1` |  |
| `me-central-1` |  |
| `ap-northeast-3` |  |
| `ap-southeast-3` |  |
| `ap-southeast-4` |  |
| `ap-southeast-5` |  |
| `ap-southeast-7` |  |
| `mx-central-1` |  |
| `ap-east-2` |  |
| `ap-south-2` |  |
| `eu-central-2` |  |

### S3Exception

- Kind: structure (error, client, HTTP 400)
- Raised when there is a problem accessing Amazon S3.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `detailedMessage` | string | yes |  | A detailed message describing the problem. |
| `requestId` | string | yes |  | The ID of the request in question. |
| `code` | string | yes |  | The HTTP status code returned with the exception. |

### Scope

- Kind: enum
- Specifies the scope of the storage rebuild operation.

| Value | Description |
|---|---|
| `ALL` | Rebuild all (quads and dictionaries). This is the default option. |
| `QUADS` | Rebuild only the quad indexes. |
| `DICTIONARIES` | Rebuild only the dictionaries. |

### ServerShutdownException

- Kind: structure (error, server, HTTP 500)
- Raised when the server shuts down while processing a request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `detailedMessage` | string | yes |  | A detailed message describing the problem. |
| `requestId` | string | yes |  | The ID of the request in question. |
| `code` | string | yes |  | The HTTP status code returned with the exception. |

### SparqlData

- Kind: structure
- Neptune logs are converted to SPARQL quads in the graph using the Resource Description Framework (RDF) [N-QUADS](https://www.w3.org/TR/n-quads/) language defined in the W3C RDF 1.1 N-Quads specification

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `stmt` | string | yes |  | Holds an [N-QUADS](https://www.w3.org/TR/n-quads/) statement expressing the changed quad. |

### SparqlRecord

- Kind: structure
- A serialized SPARQL stream record capturing a change-log entry for the RDF graph.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `commitTimestampInMillis` | long | yes |  | The time at which the commit for the transaction was requested, in milliseconds from the Unix epoch. |
| `eventId` | map<string, string> | yes |  | The sequence identifier of the stream change record. |
| `data` | [SparqlData](shapes-1.md#sparqldata) | yes |  | The serialized SPARQL change record. The serialization formats of each record are described in more detail in [Serialization Formats in Neptune Streams](https://docs.aws.amazon.com/neptune/latest/userguide/streams-change-formats.html). |
| `op` | string | yes |  | The operation that created the change. |
| `isLastOp` | boolean | no |  | Only present if this operation is the last one in its transaction. If present, it is set to true. It is useful for ensuring that an entire transaction is consumed. |

### Statistics

- Kind: structure
- Contains statistics information. The DFE engine uses information about the data in your Neptune graph to make effective trade-offs when planning query execution. This information takes the form of statistics that include so-called characteristic sets and predicate statistics that can guide query planning. See [Managing statistics for the Neptune DFE to use](https://docs.aws.amazon.com/neptune/latest/userguide/neptune-dfe-statistics.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `autoCompute` | boolean | no |  | Indicates whether or not automatic statistics generation is enabled. |
| `active` | boolean | no |  | Indicates whether or not DFE statistics generation is enabled at all. |
| `statisticsId` | string | no |  | Reports the ID of the current statistics generation run. A value of -1 indicates that no statistics have been generated. |
| `date` | timestamp | no |  | The UTC time at which DFE statistics have most recently been generated. |
| `note` | string | no |  | A note about problems in the case where statistics are invalid. |
| `signatureInfo` | [StatisticsSummary](shapes-1.md#statisticssummary) | no |  | A StatisticsSummary structure that contains:<br>- `signatureCount` - The total number of signatures across all characteristic sets.<br>- `instanceCount` - The total number of characteristic-set instances.<br>- `predicateCount` - The total number of unique predicates. |

### StatisticsAutoGenerationMode

- Kind: enum

| Value | Description |
|---|---|
| `disableAutoCompute` |  |
| `enableAutoCompute` |  |
| `refresh` |  |

### StatisticsNotAvailableException

- Kind: structure (error, client, HTTP 400)
- Raised when statistics needed to satisfy a request are not available.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `detailedMessage` | string | yes |  | A detailed message describing the problem. |
| `requestId` | string | yes |  | The ID of the request in question. |
| `code` | string | yes |  | The HTTP status code returned with the exception. |

### StatisticsSummary

- Kind: structure
- Information about the characteristic sets generated in the statistics.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `signatureCount` | integer | no |  | The total number of signatures across all characteristic sets. |
| `instanceCount` | integer | no |  | The total number of characteristic-set instances. |
| `predicateCount` | integer | no |  | The total number of unique predicates. |

### StorageMetrics

- Kind: structure
- Contains storage size and entry count metrics.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sizeInBytes` | long | yes |  | Storage size in bytes. |
| `count` | long | yes |  | The number of entries. |

### StreamRecordsNotFoundException

- Kind: structure (error, client, HTTP 404)
- Raised when stream records requested by a query cannot be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `detailedMessage` | string | yes |  | A detailed message describing the problem. |
| `requestId` | string | yes |  | The ID of the request in question. |
| `code` | string | yes |  | The HTTP status code returned with the exception. |

### SubjectStructure

- Kind: structure
- A subject structure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `count` | long | no |  | Number of occurrences of this specific structure. |
| `predicates` | list<string> | no |  | A list of predicates present in this specific structure. |

### ThrottlingException

- Kind: structure (error, server, HTTP 500)
- Raised when the rate of requests exceeds the maximum throughput. Requests can be retried after encountering this exception.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `detailedMessage` | string | yes |  | A detailed message describing the problem. |
| `requestId` | string | yes |  | The ID of the request that could not be processed for this reason. |
| `code` | string | yes |  | The HTTP status code returned with the exception. |

### TimeLimitExceededException

- Kind: structure (error, server, HTTP 500)
- Raised when the an operation exceeds the time limit allowed for it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `detailedMessage` | string | yes |  | A detailed message describing the problem. |
| `requestId` | string | yes |  | The ID of the request that could not be processed for this reason. |
| `code` | string | yes |  | The HTTP status code returned with the exception. |

### TooManyRequestsException

- Kind: structure (error, client, HTTP 429)
- Raised when the number of requests being processed exceeds the limit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `detailedMessage` | string | yes |  | A detailed message describing the problem. |
| `requestId` | string | yes |  | The ID of the request that could not be processed for this reason. |
| `code` | string | yes |  | The HTTP status code returned with the exception. |

### UndoLogsMetrics

- Kind: structure
- Contains storage metrics for the Neptune undo logs, including the total size in bytes and the number of entries in the undo log list.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sizeInBytes` | long | yes |  | The total size of the undo logs in bytes. |
| `listSize` | long | yes |  | The number of entries in the undo log list. |

### UnsupportedOperationException

- Kind: structure (error, client, HTTP 400)
- Raised when a request attempts to initiate an operation that is not supported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `detailedMessage` | string | yes |  | A detailed message describing the problem. |
| `requestId` | string | yes |  | The ID of the request in question. |
| `code` | string | yes |  | The HTTP status code returned with the exception. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- Raised when a parameter value is not valid or is malformed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `detailedMessage` | string | yes |  | A detailed message describing the problem. |
| `requestId` | string | yes |  | The ID of the request in question. |
| `code` | string | yes |  | The HTTP status code returned with the exception. |

### WriteBufferSize

- Kind: enum
- Controls the buffer size used during an index rebuild to track concurrent write operations. Larger values allow the rebuild to tolerate heavier concurrent write traffic.

| Value | Description |
|---|---|
| `LOW` | Suitable for databases with light to moderate write activity. This is the default. |
| `MEDIUM` | Recommended for databases with sustained write traffic or bulk loading. |
| `HIGH` | Use when rebuilding indexes during heavy write workloads or continuous bulk data ingestion. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/neptunedata/service/2023-08-01/neptunedata-2023-08-01.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
