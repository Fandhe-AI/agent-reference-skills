# Amazon NeptuneData API (neptunedata)

| Name | Description | Path |
|---|---|---|
| `CancelGremlinQuery` | Cancels a Gremlin query. | [operations-1.md](operations-1.md#cancelgremlinquery) |
| `CancelIndexRebuild` | Cancels an in-progress index rebuild operation. | [operations-1.md](operations-1.md#cancelindexrebuild) |
| `CancelLoaderJob` | Cancels a specified load job. | [operations-1.md](operations-1.md#cancelloaderjob) |
| `CancelMLDataProcessingJob` | Cancels a Neptune ML data processing job. | [operations-1.md](operations-1.md#cancelmldataprocessingjob) |
| `CancelMLModelTrainingJob` | Cancels a Neptune ML model training job. | [operations-1.md](operations-1.md#cancelmlmodeltrainingjob) |
| `CancelMLModelTransformJob` | Cancels a specified model transform job. | [operations-1.md](operations-1.md#cancelmlmodeltransformjob) |
| `CancelOpenCypherQuery` | Cancels a specified openCypher query. | [operations-1.md](operations-1.md#cancelopencypherquery) |
| `CreateMLEndpoint` | Creates a new Neptune ML inference endpoint that lets you query one specific model that the model-training process ... | [operations-1.md](operations-1.md#createmlendpoint) |
| `DeleteMLEndpoint` | Cancels the creation of a Neptune ML inference endpoint. | [operations-1.md](operations-1.md#deletemlendpoint) |
| `DeletePropertygraphStatistics` | Deletes statistics for Gremlin and openCypher (property graph) data. | [operations-1.md](operations-1.md#deletepropertygraphstatistics) |
| `DeleteSparqlStatistics` | When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the ... | [operations-1.md](operations-1.md#deletesparqlstatistics) |
| `ExecuteFastReset` | The fast reset REST API lets you reset a Neptune graph quicky and easily, removing all of its data. | [operations-1.md](operations-1.md#executefastreset) |
| `ExecuteGremlinExplainQuery` | Executes a Gremlin Explain query. | [operations-1.md](operations-1.md#executegremlinexplainquery) |
| `ExecuteGremlinProfileQuery` | Executes a Gremlin Profile query, which runs a specified traversal, collects various metrics about the run, and ... | [operations-1.md](operations-1.md#executegremlinprofilequery) |
| `ExecuteGremlinQuery` | This commands executes a Gremlin query. | [operations-1.md](operations-1.md#executegremlinquery) |
| `ExecuteOpenCypherExplainQuery` | Executes an openCypher `explain` request. | [operations-1.md](operations-1.md#executeopencypherexplainquery) |
| `ExecuteOpenCypherQuery` | Executes an openCypher query. | [operations-1.md](operations-1.md#executeopencypherquery) |
| `GetEngineStatus` | Retrieves the status of the graph database on the host. | [operations-1.md](operations-1.md#getenginestatus) |
| `GetGremlinQueryStatus` | Gets the status of a specified Gremlin query. | [operations-1.md](operations-1.md#getgremlinquerystatus) |
| `GetIndexRebuildStatus` | Retrieves the status of an index rebuild operation. | [operations-1.md](operations-1.md#getindexrebuildstatus) |
| `GetLoaderJobStatus` | Gets status information about a specified load job. | [operations-1.md](operations-1.md#getloaderjobstatus) |
| `GetMLDataProcessingJob` | Retrieves information about a specified data processing job. | [operations-1.md](operations-1.md#getmldataprocessingjob) |
| `GetMLEndpoint` | Retrieves details about an inference endpoint. | [operations-1.md](operations-1.md#getmlendpoint) |
| `GetMLModelTrainingJob` | Retrieves information about a Neptune ML model training job. | [operations-1.md](operations-1.md#getmlmodeltrainingjob) |
| `GetMLModelTransformJob` | Gets information about a specified model transform job. | [operations-1.md](operations-1.md#getmlmodeltransformjob) |
| `GetOpenCypherQueryStatus` | Retrieves the status of a specified openCypher query. | [operations-1.md](operations-1.md#getopencypherquerystatus) |
| `GetPropertygraphStatistics` | Gets property graph statistics (Gremlin and openCypher). | [operations-1.md](operations-1.md#getpropertygraphstatistics) |
| `GetPropertygraphStream` | Gets a stream for a property graph. | [operations-1.md](operations-1.md#getpropertygraphstream) |
| `GetPropertygraphSummary` | Gets a graph summary for a property graph. | [operations-1.md](operations-1.md#getpropertygraphsummary) |
| `GetRDFGraphSummary` | Gets a graph summary for an RDF graph. | [operations-1.md](operations-1.md#getrdfgraphsummary) |
| `GetSparqlStatistics` | Gets RDF statistics (SPARQL). | [operations-1.md](operations-1.md#getsparqlstatistics) |
| `GetSparqlStream` | Gets a stream for an RDF graph. | [operations-1.md](operations-1.md#getsparqlstream) |
| `GetStorageInfo` | Retrieves storage information for the Neptune database instance, including approximate total storage used and ... | [operations-1.md](operations-1.md#getstorageinfo) |
| `ListGremlinQueries` | Lists active Gremlin queries. | [operations-1.md](operations-1.md#listgremlinqueries) |
| `ListIndexRebuilds` | Retrieves a list of all index rebuild operation identifiers. | [operations-1.md](operations-1.md#listindexrebuilds) |
| `ListLoaderJobs` | Retrieves a list of the `loadIds` for all active loader jobs. | [operations-1.md](operations-1.md#listloaderjobs) |
| `ListMLDataProcessingJobs` | Returns a list of Neptune ML data processing jobs. | [operations-1.md](operations-1.md#listmldataprocessingjobs) |
| `ListMLEndpoints` | Lists existing inference endpoints. | [operations-1.md](operations-1.md#listmlendpoints) |
| `ListMLModelTrainingJobs` | Lists Neptune ML model-training jobs. | [operations-1.md](operations-1.md#listmlmodeltrainingjobs) |
| `ListMLModelTransformJobs` | Returns a list of model transform job IDs. | [operations-1.md](operations-1.md#listmlmodeltransformjobs) |
| `ListOpenCypherQueries` | Lists active openCypher queries. | [operations-1.md](operations-1.md#listopencypherqueries) |
| `ManagePropertygraphStatistics` | Manages the generation and use of property graph statistics. | [operations-1.md](operations-1.md#managepropertygraphstatistics) |
| `ManageSparqlStatistics` | Manages the generation and use of RDF graph statistics. | [operations-1.md](operations-1.md#managesparqlstatistics) |
| `StartIndexRebuild` | Initiates an index rebuild operation to optimize storage and improve query performance. | [operations-1.md](operations-1.md#startindexrebuild) |
| `StartLoaderJob` | Starts a Neptune bulk loader job to load data from an Amazon S3 bucket into a Neptune DB instance. | [operations-1.md](operations-1.md#startloaderjob) |
| `StartMLDataProcessingJob` | Creates a new Neptune ML data processing job for processing the graph data exported from Neptune for training. | [operations-1.md](operations-1.md#startmldataprocessingjob) |
| `StartMLModelTrainingJob` | Creates a new Neptune ML model training job. | [operations-1.md](operations-1.md#startmlmodeltrainingjob) |
| `StartMLModelTransformJob` | Creates a new model transform job. | [operations-1.md](operations-1.md#startmlmodeltransformjob) |
| Data types | Structures, unions, enums and errors referenced by the operations of `neptunedata`. | [shapes-1.md](shapes-1.md) |
