---
source:
  - https://firestore.googleapis.com/$discovery/rest?version=v1
  - https://firestore.googleapis.com/$discovery/rest?version=v1beta2
  - https://firestore.googleapis.com/$discovery/rest?version=v1beta1
---

# Cloud Firestore API REST API (firestore)

## Signature / Usage

Base URL: `https://firestore.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `firestore.projects.databases.backupSchedules.create`

- Versions: v1
- `POST https://firestore.googleapis.com/v1/{+parent}/backupSchedules`
- Creates a backup schedule on a database. At most two backup schedules can be configured on a database, one daily backup schedule and one weekly backup schedule.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: `GoogleFirestoreAdminV1BackupSchedule`; Response: `GoogleFirestoreAdminV1BackupSchedule`

### `firestore.projects.databases.backupSchedules.delete`

- Versions: v1
- `DELETE https://firestore.googleapis.com/v1/{+name}`
- Deletes a backup schedule.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: —; Response: `Empty`

### `firestore.projects.databases.backupSchedules.get`

- Versions: v1
- `GET https://firestore.googleapis.com/v1/{+name}`
- Gets information about a backup schedule.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: —; Response: `GoogleFirestoreAdminV1BackupSchedule`

### `firestore.projects.databases.backupSchedules.list`

- Versions: v1
- `GET https://firestore.googleapis.com/v1/{+parent}/backupSchedules`
- List backup schedules.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: —; Response: `GoogleFirestoreAdminV1ListBackupSchedulesResponse`

### `firestore.projects.databases.backupSchedules.patch`

- Versions: v1
- `PATCH https://firestore.googleapis.com/v1/{+name}`
- Updates a backup schedule.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: `GoogleFirestoreAdminV1BackupSchedule`; Response: `GoogleFirestoreAdminV1BackupSchedule`

### `firestore.projects.databases.bulkDeleteDocuments`

- Versions: v1
- `POST https://firestore.googleapis.com/v1/{+name}:bulkDeleteDocuments`
- Bulk deletes a subset of documents from Google Cloud Firestore. Documents created or updated after the underlying system starts to process the request will not be deleted. The bulk delete occurs in the background and its progress can be monitored and managed via the Operation resource that is created. For more details on bulk delete behavior, refer to: https://cloud.google.com/firestore/docs/manage-data/bulk-delete
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: `GoogleFirestoreAdminV1BulkDeleteDocumentsRequest`; Response: `GoogleLongrunningOperation`

### `firestore.projects.databases.changeStreams.create`

- Versions: v1
- `POST https://firestore.googleapis.com/v1/{+parent}/changeStreams`
- Creates a new change stream for the database.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: `GoogleFirestoreAdminV1ChangeStream`; Response: `GoogleFirestoreAdminV1ChangeStream`

### `firestore.projects.databases.changeStreams.delete`

- Versions: v1
- `DELETE https://firestore.googleapis.com/v1/{+name}`
- Deletes a change stream.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: —; Response: `Empty`

### `firestore.projects.databases.changeStreams.get`

- Versions: v1
- `GET https://firestore.googleapis.com/v1/{+name}`
- Gets information about a change stream.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: —; Response: `GoogleFirestoreAdminV1ChangeStream`

### `firestore.projects.databases.changeStreams.list`

- Versions: v1
- `GET https://firestore.googleapis.com/v1/{+parent}/changeStreams`
- Lists all change streams in a database.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: —; Response: `GoogleFirestoreAdminV1ListChangeStreamsResponse`

### `firestore.projects.databases.clone`

- Versions: v1
- `POST https://firestore.googleapis.com/v1/{+parent}/databases:clone`
- Creates a new database by cloning an existing one. The new database must be in the same cloud region or multi-region location as the existing database. This behaves similar to FirestoreAdmin.CreateDatabase except instead of creating a new empty database, a new database is created with the database type, index configuration, and documents from an existing database. The long-running operation can be used to track the progress of the clone, with the Operation's metadata field type being the CloneDatabaseMetadata. The response type is the Database if the clone was successful. The new database is not readable or writeable until the LRO has completed.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: `GoogleFirestoreAdminV1CloneDatabaseRequest`; Response: `GoogleLongrunningOperation`

### `firestore.projects.databases.collectionGroups.fields.get`

- Versions: v1, v1beta2
- `GET https://firestore.googleapis.com/v1/{+name}`
- Gets the metadata and configuration for a Field.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: —; Response: [`GoogleFirestoreAdminV1Field` (v1)](../../rest-schemas/firestore/firestore-1.md#googlefirestoreadminv1field), [`GoogleFirestoreAdminV1beta2Field` (v1beta2)](../../rest-schemas/firestore/firestore-1.md#googlefirestoreadminv1beta2field)

### `firestore.projects.databases.collectionGroups.fields.list`

- Versions: v1, v1beta2
- `GET https://firestore.googleapis.com/v1/{+parent}/fields`
- Lists the field configuration and metadata for this database. Currently, FirestoreAdmin.ListFields only supports listing fields that have been explicitly overridden. To issue this query, call FirestoreAdmin.ListFields with the filter set to `indexConfig.usesAncestorConfig:false` or `ttlConfig:*`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: —; Response: [`GoogleFirestoreAdminV1ListFieldsResponse` (v1)](../../rest-schemas/firestore/firestore-1.md#googlefirestoreadminv1listfieldsresponse), [`GoogleFirestoreAdminV1beta2ListFieldsResponse` (v1beta2)](../../rest-schemas/firestore/firestore-1.md#googlefirestoreadminv1beta2listfieldsresponse)

### `firestore.projects.databases.collectionGroups.fields.patch`

- Versions: v1, v1beta2
- `PATCH https://firestore.googleapis.com/v1/{+name}`
- Updates a field configuration. Currently, field updates apply only to single field index configuration. However, calls to FirestoreAdmin.UpdateField should provide a field mask to avoid changing any configuration that the caller isn't aware of. The field mask should be specified as: `{ paths: "index_config" }`. This call returns a google.longrunning.Operation which may be used to track the status of the field update. The metadata for the operation will be the type FieldOperationMetadata. To configure the default field settings for the database, use the special `Field` with resource name: `projects/{project_id}/databases/{database_id}/collectionGroups/__default__/fields/*`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: [`GoogleFirestoreAdminV1Field` (v1)](../../rest-schemas/firestore/firestore-1.md#googlefirestoreadminv1field), [`GoogleFirestoreAdminV1beta2Field` (v1beta2)](../../rest-schemas/firestore/firestore-1.md#googlefirestoreadminv1beta2field); Response: `GoogleLongrunningOperation`
- Request body fields that not every version has (Discovery documents): `ttlConfig` (v1 only). Send only the fields of the version you call.

### `firestore.projects.databases.collectionGroups.indexes.create`

- Versions: v1, v1beta2
- `POST https://firestore.googleapis.com/v1/{+parent}/indexes`
- Creates a composite index. This returns a google.longrunning.Operation which may be used to track the status of the creation. The metadata for the operation will be the type IndexOperationMetadata.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: [`GoogleFirestoreAdminV1Index` (v1)](../../rest-schemas/firestore/firestore-1.md#googlefirestoreadminv1index), [`GoogleFirestoreAdminV1beta2Index` (v1beta2)](../../rest-schemas/firestore/firestore-1.md#googlefirestoreadminv1beta2index); Response: `GoogleLongrunningOperation`
- Request body fields that not every version has (Discovery documents): `apiScope`, `density`, `multikey`, `searchIndexOptions`, `shardCount`, `unique` (v1 only). Send only the fields of the version you call.

### `firestore.projects.databases.collectionGroups.indexes.delete`

- Versions: v1, v1beta2
- `DELETE https://firestore.googleapis.com/v1/{+name}`
- Deletes a composite index.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: —; Response: `Empty`

### `firestore.projects.databases.collectionGroups.indexes.get`

- Versions: v1, v1beta2
- `GET https://firestore.googleapis.com/v1/{+name}`
- Gets a composite index.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: —; Response: [`GoogleFirestoreAdminV1Index` (v1)](../../rest-schemas/firestore/firestore-1.md#googlefirestoreadminv1index), [`GoogleFirestoreAdminV1beta2Index` (v1beta2)](../../rest-schemas/firestore/firestore-1.md#googlefirestoreadminv1beta2index)

### `firestore.projects.databases.collectionGroups.indexes.list`

- Versions: v1, v1beta2
- `GET https://firestore.googleapis.com/v1/{+parent}/indexes`
- Lists composite indexes.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: —; Response: [`GoogleFirestoreAdminV1ListIndexesResponse` (v1)](../../rest-schemas/firestore/firestore-1.md#googlefirestoreadminv1listindexesresponse), [`GoogleFirestoreAdminV1beta2ListIndexesResponse` (v1beta2)](../../rest-schemas/firestore/firestore-1.md#googlefirestoreadminv1beta2listindexesresponse)

### `firestore.projects.databases.create`

- Versions: v1
- `POST https://firestore.googleapis.com/v1/{+parent}/databases`
- Create a database.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: `GoogleFirestoreAdminV1Database`; Response: `GoogleLongrunningOperation`

### `firestore.projects.databases.delete`

- Versions: v1
- `DELETE https://firestore.googleapis.com/v1/{+name}`
- Deletes a database.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: —; Response: `GoogleLongrunningOperation`

### `firestore.projects.databases.documents.batchGet`

- Versions: v1, v1beta1
- `POST https://firestore.googleapis.com/v1/{+database}/documents:batchGet`
- Gets multiple documents. Documents returned by this method are not guaranteed to be returned in the same order that they were requested.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: `BatchGetDocumentsRequest`; Response: `BatchGetDocumentsResponse`

### `firestore.projects.databases.documents.batchWrite`

- Versions: v1, v1beta1
- `POST https://firestore.googleapis.com/v1/{+database}/documents:batchWrite`
- Applies a batch of write operations. The BatchWrite method does not apply the write operations atomically and can apply them out of order. Method does not allow more than one write per document. Each write succeeds or fails independently. See the BatchWriteResponse for the success status of each write. If you require an atomically applied set of writes, use Commit instead.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: `BatchWriteRequest`; Response: `BatchWriteResponse`

### `firestore.projects.databases.documents.beginTransaction`

- Versions: v1, v1beta1
- `POST https://firestore.googleapis.com/v1/{+database}/documents:beginTransaction`
- Starts a new transaction.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: `BeginTransactionRequest`; Response: `BeginTransactionResponse`

### `firestore.projects.databases.documents.commit`

- Versions: v1, v1beta1
- `POST https://firestore.googleapis.com/v1/{+database}/documents:commit`
- Commits a transaction, while optionally updating documents.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: `CommitRequest`; Response: `CommitResponse`

### `firestore.projects.databases.documents.createDocument`

- Versions: v1, v1beta1
- `POST https://firestore.googleapis.com/v1/{+parent}/{collectionId}`
- Creates a new document.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: `Document`; Response: `Document`

### `firestore.projects.databases.documents.delete`

- Versions: v1, v1beta1
- `DELETE https://firestore.googleapis.com/v1/{+name}`
- Deletes a document.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: —; Response: `Empty`

### `firestore.projects.databases.documents.executePipeline`

- Versions: v1, v1beta1
- `POST https://firestore.googleapis.com/v1/{+database}/documents:executePipeline`
- Executes a pipeline query.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: `ExecutePipelineRequest`; Response: `ExecutePipelineResponse`

### `firestore.projects.databases.documents.get`

- Versions: v1, v1beta1
- `GET https://firestore.googleapis.com/v1/{+name}`
- Gets a single document.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: —; Response: `Document`

### `firestore.projects.databases.documents.list`

- Versions: v1, v1beta1
- `GET https://firestore.googleapis.com/v1/{+parent}/{collectionId}`
- Lists documents.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: —; Response: `ListDocumentsResponse`

### `firestore.projects.databases.documents.listCollectionIds`

- Versions: v1, v1beta1
- `POST https://firestore.googleapis.com/v1/{+parent}:listCollectionIds`
- Lists all the collection IDs underneath a document.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: `ListCollectionIdsRequest`; Response: `ListCollectionIdsResponse`

### `firestore.projects.databases.documents.listDocuments`

- Versions: v1, v1beta1
- `GET https://firestore.googleapis.com/v1/{+parent}/{collectionId}`
- Lists documents.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: —; Response: `ListDocumentsResponse`

### `firestore.projects.databases.documents.listen`

- Versions: v1, v1beta1
- `POST https://firestore.googleapis.com/v1/{+database}/documents:listen`
- Listens to changes. This method is only available via gRPC or WebChannel (not REST).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: `ListenRequest`; Response: `ListenResponse`

### `firestore.projects.databases.documents.partitionQuery`

- Versions: v1, v1beta1
- `POST https://firestore.googleapis.com/v1/{+parent}:partitionQuery`
- Partitions a query by returning partition cursors that can be used to run the query in parallel. The returned partition cursors are split points that can be used by RunQuery as starting/end points for the query results.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: `PartitionQueryRequest`; Response: `PartitionQueryResponse`

### `firestore.projects.databases.documents.patch`

- Versions: v1, v1beta1
- `PATCH https://firestore.googleapis.com/v1/{+name}`
- Updates or inserts a document.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: `Document`; Response: `Document`

### `firestore.projects.databases.documents.rollback`

- Versions: v1, v1beta1
- `POST https://firestore.googleapis.com/v1/{+database}/documents:rollback`
- Rolls back a transaction.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: `RollbackRequest`; Response: `Empty`

### `firestore.projects.databases.documents.runAggregationQuery`

- Versions: v1, v1beta1
- `POST https://firestore.googleapis.com/v1/{+parent}:runAggregationQuery`
- Runs an aggregation query. Rather than producing Document results like Firestore.RunQuery, this API allows running an aggregation to produce a series of AggregationResult server-side. High-Level Example: -- Return the number of documents in table given a filter. SELECT COUNT(\*) FROM ( SELECT \* FROM k where a = true );
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: `RunAggregationQueryRequest`; Response: `RunAggregationQueryResponse`

### `firestore.projects.databases.documents.runQuery`

- Versions: v1, v1beta1
- `POST https://firestore.googleapis.com/v1/{+parent}:runQuery`
- Runs a query.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: `RunQueryRequest`; Response: `RunQueryResponse`

### `firestore.projects.databases.documents.write`

- Versions: v1, v1beta1
- `POST https://firestore.googleapis.com/v1/{+database}/documents:write`
- Streams batches of document updates and deletes, in order. This method is only available via gRPC or WebChannel (not REST).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: `WriteRequest`; Response: `WriteResponse`

### `firestore.projects.databases.exportDocuments`

- Versions: v1, v1beta2, v1beta1
- `POST https://firestore.googleapis.com/v1/{+name}:exportDocuments`
- Exports a copy of all or a subset of documents from Google Cloud Firestore to another storage system, such as Google Cloud Storage. Recent updates to documents may not be reflected in the export. The export occurs in the background and its progress can be monitored and managed via the Operation resource that is created. The output of an export may only be used once the associated operation is done. If an export operation is cancelled before completion it may leave partial data behind in Google Cloud Storage. For more details on export behavior and output format, refer to: https://cloud.google.com/firestore/docs/manage-data/export-import
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: [`GoogleFirestoreAdminV1ExportDocumentsRequest` (v1)](../../rest-schemas/firestore/firestore-1.md#googlefirestoreadminv1exportdocumentsrequest), [`GoogleFirestoreAdminV1beta2ExportDocumentsRequest` (v1beta2)](../../rest-schemas/firestore/firestore-1.md#googlefirestoreadminv1beta2exportdocumentsrequest), [`GoogleFirestoreAdminV1beta1ExportDocumentsRequest` (v1beta1)](../../rest-schemas/firestore/firestore-1.md#googlefirestoreadminv1beta1exportdocumentsrequest); Response: `GoogleLongrunningOperation`
- Request body fields that not every version has (Discovery documents): `namespaceIds`, `snapshotTime` (v1 only). Send only the fields of the version you call.

### `firestore.projects.databases.get`

- Versions: v1
- `GET https://firestore.googleapis.com/v1/{+name}`
- Gets information about a database.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: —; Response: `GoogleFirestoreAdminV1Database`

### `firestore.projects.databases.importDocuments`

- Versions: v1, v1beta2, v1beta1
- `POST https://firestore.googleapis.com/v1/{+name}:importDocuments`
- Imports documents into Google Cloud Firestore. Existing documents with the same name are overwritten. The import occurs in the background and its progress can be monitored and managed via the Operation resource that is created. If an ImportDocuments operation is cancelled, it is possible that a subset of the data has already been imported to Cloud Firestore.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: [`GoogleFirestoreAdminV1ImportDocumentsRequest` (v1)](../../rest-schemas/firestore/firestore-1.md#googlefirestoreadminv1importdocumentsrequest), [`GoogleFirestoreAdminV1beta2ImportDocumentsRequest` (v1beta2)](../../rest-schemas/firestore/firestore-1.md#googlefirestoreadminv1beta2importdocumentsrequest), [`GoogleFirestoreAdminV1beta1ImportDocumentsRequest` (v1beta1)](../../rest-schemas/firestore/firestore-1.md#googlefirestoreadminv1beta1importdocumentsrequest); Response: `GoogleLongrunningOperation`
- Request body fields that not every version has (Discovery documents): `namespaceIds` (v1 only). Send only the fields of the version you call.

### `firestore.projects.databases.indexes.create`

- Versions: v1beta1
- `POST https://firestore.googleapis.com/v1beta1/{+parent}/indexes`
- Creates the specified index. A newly created index's initial state is `CREATING`. On completion of the returned google.longrunning.Operation, the state will be `READY`. If the index already exists, the call will return an `ALREADY_EXISTS` status. During creation, the process could result in an error, in which case the index will move to the `ERROR` state. The process can be recovered by fixing the data that caused the error, removing the index with delete, then re-creating the index with create. Indexes with a single field cannot be created.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: `GoogleFirestoreAdminV1beta1Index`; Response: `GoogleLongrunningOperation`

### `firestore.projects.databases.indexes.delete`

- Versions: v1beta1
- `DELETE https://firestore.googleapis.com/v1beta1/{+name}`
- Deletes an index.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: —; Response: `Empty`

### `firestore.projects.databases.indexes.get`

- Versions: v1beta1
- `GET https://firestore.googleapis.com/v1beta1/{+name}`
- Gets an index.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: —; Response: `GoogleFirestoreAdminV1beta1Index`

### `firestore.projects.databases.indexes.list`

- Versions: v1beta1
- `GET https://firestore.googleapis.com/v1beta1/{+parent}/indexes`
- Lists the indexes that match the specified filters.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: —; Response: `GoogleFirestoreAdminV1beta1ListIndexesResponse`

### `firestore.projects.databases.list`

- Versions: v1
- `GET https://firestore.googleapis.com/v1/{+parent}/databases`
- List all the databases in the project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: —; Response: `GoogleFirestoreAdminV1ListDatabasesResponse`

### `firestore.projects.databases.operations.cancel`

- Versions: v1
- `POST https://firestore.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: `GoogleLongrunningCancelOperationRequest`; Response: `Empty`

### `firestore.projects.databases.operations.delete`

- Versions: v1
- `DELETE https://firestore.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: —; Response: `Empty`

### `firestore.projects.databases.operations.get`

- Versions: v1
- `GET https://firestore.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: —; Response: `GoogleLongrunningOperation`

### `firestore.projects.databases.operations.list`

- Versions: v1
- `GET https://firestore.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `firestore.projects.databases.patch`

- Versions: v1
- `PATCH https://firestore.googleapis.com/v1/{+name}`
- Updates a database.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: `GoogleFirestoreAdminV1Database`; Response: `GoogleLongrunningOperation`

### `firestore.projects.databases.restore`

- Versions: v1
- `POST https://firestore.googleapis.com/v1/{+parent}/databases:restore`
- Creates a new database by restoring from an existing backup. The new database must be in the same cloud region or multi-region location as the existing backup. This behaves similar to FirestoreAdmin.CreateDatabase except instead of creating a new empty database, a new database is created with the database type, index configuration, and documents from an existing backup. The long-running operation can be used to track the progress of the restore, with the Operation's metadata field type being the RestoreDatabaseMetadata. The response type is the Database if the restore was successful. The new database is not readable or writeable until the LRO has completed.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: `GoogleFirestoreAdminV1RestoreDatabaseRequest`; Response: `GoogleLongrunningOperation`

### `firestore.projects.databases.userCreds.create`

- Versions: v1
- `POST https://firestore.googleapis.com/v1/{+parent}/userCreds`
- Create a user creds.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: `GoogleFirestoreAdminV1UserCreds`; Response: `GoogleFirestoreAdminV1UserCreds`

### `firestore.projects.databases.userCreds.delete`

- Versions: v1
- `DELETE https://firestore.googleapis.com/v1/{+name}`
- Deletes a user creds.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: —; Response: `Empty`

### `firestore.projects.databases.userCreds.disable`

- Versions: v1
- `POST https://firestore.googleapis.com/v1/{+name}:disable`
- Disables a user creds. No-op if the user creds are already disabled.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: `GoogleFirestoreAdminV1DisableUserCredsRequest`; Response: `GoogleFirestoreAdminV1UserCreds`

### `firestore.projects.databases.userCreds.enable`

- Versions: v1
- `POST https://firestore.googleapis.com/v1/{+name}:enable`
- Enables a user creds. No-op if the user creds are already enabled.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: `GoogleFirestoreAdminV1EnableUserCredsRequest`; Response: `GoogleFirestoreAdminV1UserCreds`

### `firestore.projects.databases.userCreds.get`

- Versions: v1
- `GET https://firestore.googleapis.com/v1/{+name}`
- Gets a user creds resource. Note that the returned resource does not contain the secret value itself.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: —; Response: `GoogleFirestoreAdminV1UserCreds`

### `firestore.projects.databases.userCreds.list`

- Versions: v1
- `GET https://firestore.googleapis.com/v1/{+parent}/userCreds`
- List all user creds in the database. Note that the returned resource does not contain the secret value itself.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: —; Response: `GoogleFirestoreAdminV1ListUserCredsResponse`

### `firestore.projects.databases.userCreds.resetPassword`

- Versions: v1
- `POST https://firestore.googleapis.com/v1/{+name}:resetPassword`
- Resets the password of a user creds.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: `GoogleFirestoreAdminV1ResetUserPasswordRequest`; Response: `GoogleFirestoreAdminV1UserCreds`

### `firestore.projects.locations.backups.delete`

- Versions: v1
- `DELETE https://firestore.googleapis.com/v1/{+name}`
- Deletes a backup.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: —; Response: `Empty`

### `firestore.projects.locations.backups.get`

- Versions: v1
- `GET https://firestore.googleapis.com/v1/{+name}`
- Gets information about a backup.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: —; Response: `GoogleFirestoreAdminV1Backup`

### `firestore.projects.locations.backups.list`

- Versions: v1
- `GET https://firestore.googleapis.com/v1/{+parent}/backups`
- Lists all the backups.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: —; Response: `GoogleFirestoreAdminV1ListBackupsResponse`

### `firestore.projects.locations.get`

- Versions: v1
- `GET https://firestore.googleapis.com/v1/{+name}`
- Gets information about a location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: —; Response: `Location`

### `firestore.projects.locations.list`

- Versions: v1
- `GET https://firestore.googleapis.com/v1/{+name}/locations`
- Lists information about the supported locations for this service. This method lists locations based on the resource scope provided in the ListLocationsRequest.name field: \* \*\*Global locations\*\*: If `name` is empty, the method lists the public locations available to all projects. \* \*\*Project-specific locations\*\*: If `name` follows the format `projects/{project}`, the method lists locations visible to that specific project. This includes public, private, or other project-specific locations enabled for the project. For gRPC and client library implementations, the resource name is passed as the `name` field. For direct service calls, the resource name is incorporated into the request path based on the specific service implementation and version.
- In the REST route above, `name` is a required path variable: set it to the project (`projects/{project}`, path pattern `^projects/[^/]+$`). The Discovery document defines no URL for the empty-`name` case in the description above.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/datastore`
- Request: —; Response: `ListLocationsResponse`

### Example request

Generated from the Discovery entry of `firestore.projects.databases.backupSchedules.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/projects/PROJECT/databases/DATABASE/backupSchedules/BACKUP_SCHEDULE HTTP/1.1
Host: firestore.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `firestore.projects.databases.backupSchedules.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent database. Format `projects/{project}/databases/{database}` |

### `firestore.projects.databases.backupSchedules.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the backup schedule. Format `projects/{project}/databases/{database}/backupSchedules/{backup_schedule}` Format for this method (from its `flatPath`): `projects/{projectsId}/databases/{databasesId}/backupSchedules/{backupSchedulesId}`. |

### `firestore.projects.databases.backupSchedules.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the backup schedule. Format `projects/{project}/databases/{database}/backupSchedules/{backup_schedule}` Format for this method (from its `flatPath`): `projects/{projectsId}/databases/{databasesId}/backupSchedules/{backupSchedulesId}`. |

### `firestore.projects.databases.backupSchedules.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent database. Format is `projects/{project}/databases/{database}`. |

### `firestore.projects.databases.backupSchedules.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. The unique backup schedule identifier across all locations and databases for the given project. This will be auto-assigned. Format is `projects/{project}/databases/{database}/backupSchedules/{backup_schedule}` Format for this method (from its `flatPath`): `projects/{projectsId}/databases/{databasesId}/backupSchedules/{backupSchedulesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | The list of fields to be updated. |

### `firestore.projects.databases.bulkDeleteDocuments` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Database to operate. Should be of the form: `projects/{project_id}/databases/{database_id}`. |

### `firestore.projects.databases.changeStreams.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent database to create the change stream for. Format is `projects/{project}/databases/{database}`. |
| `changeStreamId` | query | string | yes | Required. The ID to use for the change stream, which will become the final component of the change stream's resource name. This value should be 4-63 characters. Valid characters are lowercase letters, numbers, and hyphens. The first character must be a letter, and the last character must be a letter or a number. |

### `firestore.projects.databases.changeStreams.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the change stream to delete. Format is `projects/{project}/databases/{database}/changeStreams/{change_stream}`. Format for this method (from its `flatPath`): `projects/{projectsId}/databases/{databasesId}/changeStreams/{changeStreamsId}`. |
| `etag` | query | string | no | Optional. The etag of the change stream to delete. If this is not the current etag of the change stream, the deletion will fail. |

### `firestore.projects.databases.changeStreams.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the change stream to retrieve. Format is `projects/{project}/databases/{database}/changeStreams/{change_stream}`. Format for this method (from its `flatPath`): `projects/{projectsId}/databases/{databasesId}/changeStreams/{changeStreamsId}`. |

### `firestore.projects.databases.changeStreams.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent database to list change streams from. Format is `projects/{project}/databases/{database}`. |

### `firestore.projects.databases.clone` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project to clone the database in. Format is `projects/{project_id}`. |

### `firestore.projects.databases.collectionGroups.fields.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. A name of the form `projects/{project_id}/databases/{database_id}/collectionGroups/{collection_id}/fields/{field_id}` Format for this method (from its `flatPath`): `projects/{projectsId}/databases/{databasesId}/collectionGroups/{collectionGroupsId}/fields/{fieldsId}`. |

### `firestore.projects.databases.collectionGroups.fields.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. A parent name of the form `projects/{project_id}/databases/{database_id}/collectionGroups/{collection_id}` |
| `filter` | query | string | no | The filter to apply to list results. Currently, FirestoreAdmin.ListFields only supports listing fields that have been explicitly overridden. To issue this query, call FirestoreAdmin.ListFields with a filter that includes `indexConfig.usesAncestorConfig:false` or `ttlConfig:*`. |
| `pageSize` | query | integer (int32) | no | The number of results to return. |
| `pageToken` | query | string | no | A page token, returned from a previous call to FirestoreAdmin.ListFields, that may be used to get the next page of results. In the REST JSON response the field is `nextPageToken` (`GoogleFirestoreAdminV1ListFieldsResponse`); pass its value as `pageToken`. |

### `firestore.projects.databases.collectionGroups.fields.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. A field name of the form: `projects/{project_id}/databases/{database_id}/collectionGroups/{collection_id}/fields/{field_path}` A field path can be a simple field name, e.g. `address` or a path to fields within `map_value` , e.g. `address.city`, or a special field path. The only valid special field is `*`, which represents any field. Field paths can be quoted using `` ` `` (backtick). The only character that must be escaped within a quoted field path is the backtick character itself, escaped using a backslash. Special characters in field paths that must be quoted include: `\*`, `.`, `` ` `` (backtick), `[`, `]`, as well as any ascii symbolic characters. Examples: `` `address.city` `` represents a field named `address.city`, not the map key `city` in the field `address`. `` `*` `` represents a field named `*`, not any field. A special `Field` contains the default indexing settings for all fields. This field's resource name is: `projects/{project_id}/databases/{database_id}/collectionGroups/__default__/fields/*` Indexes defined on this `Field` will be applied to all fields which do not have their own `Field` index configuration. Format for this method (from its `flatPath`): `projects/{projectsId}/databases/{databasesId}/collectionGroups/{collectionGroupsId}/fields/{fieldsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | A mask, relative to the field. If specified, only configuration specified by this field_mask will be updated in the field. |

### `firestore.projects.databases.collectionGroups.indexes.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. A parent name of the form `projects/{project_id}/databases/{database_id}/collectionGroups/{collection_id}` |

### `firestore.projects.databases.collectionGroups.indexes.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. A name of the form `projects/{project_id}/databases/{database_id}/collectionGroups/{collection_id}/indexes/{index_id}` Format for this method (from its `flatPath`): `projects/{projectsId}/databases/{databasesId}/collectionGroups/{collectionGroupsId}/indexes/{indexesId}`. |

### `firestore.projects.databases.collectionGroups.indexes.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. A name of the form `projects/{project_id}/databases/{database_id}/collectionGroups/{collection_id}/indexes/{index_id}` Format for this method (from its `flatPath`): `projects/{projectsId}/databases/{databasesId}/collectionGroups/{collectionGroupsId}/indexes/{indexesId}`. |

### `firestore.projects.databases.collectionGroups.indexes.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. A parent name of the form `projects/{project_id}/databases/{database_id}/collectionGroups/{collection_id}` |
| `filter` | query | string | no | The filter to apply to list results. |
| `pageSize` | query | integer (int32) | no | The number of results to return. |
| `pageToken` | query | string | no | A page token, returned from a previous call to FirestoreAdmin.ListIndexes, that may be used to get the next page of results. In the REST JSON response the field is `nextPageToken` (`GoogleFirestoreAdminV1ListIndexesResponse`); pass its value as `pageToken`. |

### `firestore.projects.databases.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. A parent name of the form `projects/{project_id}` |
| `databaseId` | query | string | yes | Required. The ID to use for the database, which will become the final component of the database's resource name. This value should be 4-63 characters. Valid characters are /a-z-/ with first character a letter and the last a letter or a number. Must not be UUID-like /\[0-9a-f\]{8}(-\[0-9a-f\]{4}){3}-\[0-9a-f\]{12}/. "(default)" database ID is also valid if the database is Standard edition. |

### `firestore.projects.databases.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. A name of the form `projects/{project_id}/databases/{database_id}` Format for this method (from its `flatPath`): `projects/{projectsId}/databases/{databasesId}`. |
| `etag` | query | string | no | The current etag of the Database. If an etag is provided and does not match the current etag of the database, deletion will be blocked and a FAILED_PRECONDITION error will be returned. |

### `firestore.projects.databases.documents.batchGet` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `database` | path | string | yes | Required. The database name. In the format: `projects/{project_id}/databases/{database_id}`. |

### `firestore.projects.databases.documents.batchWrite` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `database` | path | string | yes | Required. The database name. In the format: `projects/{project_id}/databases/{database_id}`. |

### `firestore.projects.databases.documents.beginTransaction` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `database` | path | string | yes | Required. The database name. In the format: `projects/{project_id}/databases/{database_id}`. |

### `firestore.projects.databases.documents.commit` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `database` | path | string | yes | Required. The database name. In the format: `projects/{project_id}/databases/{database_id}`. |

### `firestore.projects.databases.documents.createDocument` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource. For example: `projects/{project_id}/databases/{database_id}/documents` or `projects/{project_id}/databases/{database_id}/documents/chatrooms/{chatroom_id}` |
| `collectionId` | path | string | yes | Required. The collection ID, relative to `parent`, to list. For example: `chatrooms`. |
| `documentId` | query | string | no | The client-assigned document ID to use for this document. Optional. If not specified, an ID will be assigned by the service. |
| `mask.fieldPaths` | query | repeated string | no | The list of field paths in the mask. See Document.fields for a field path syntax reference. |
| `requestOptions.requestTags` | query | repeated string | no | Optional. The request tags for the request. Request tags are user-provided strings used for usage monitoring, cost management, and observability. Callers can associate custom application context (such as component, microservice, feature name, or operation type) with database requests. These tags are collected and aggregated in usage and monitoring reports, allowing billable operations and usage metrics to be sliced and analyzed by tag. These tags \*only\* show up in monitoring and are visible in administrative operations (such as usage reports). They do not affect data storage, query semantics, or request execution. Cardinality and Best Practices: - Request tags are most effective when using a bounded set of distinct values (e.g., fewer than 100 distinct tags across an entire database). Using a large number of distinct tags may result in tags being omitted from top usage dashboards. - Use structured identifiers (for example: `app=cart`, `env=prod`, `service=checkout`) and avoid high-cardinality values such as UUIDs, request IDs, timestamps, user IDs, or document keys. - Do not include sensitive data or personally identifiable information (PII) in request tags, as they show up in administrative monitoring. The tags are processed as follows: - Leading and trailing whitespace is trimmed. - Empty tags (after trimming) are filtered out. - Truncated to a maximum of 510 characters. - Deduplicated within the same request. - Limited to a maximum of 50 tags per request (excess tags are silently discarded). |

### `firestore.projects.databases.documents.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the Document to delete. In the format: `projects/{project_id}/databases/{database_id}/documents/{document_path}`. Format for this method (from its `flatPath`): `projects/{projectsId}/databases/{databasesId}/documents/{documentsId}/{documentsId1}`. |
| `currentDocument.exists` | query | boolean | no | When set to `true`, the target document must exist. When set to `false`, the target document must not exist. |
| `currentDocument.updateTime` | query | string (google-datetime) | no | When set, the target document must exist and have been last updated at that time. Timestamp must be microsecond aligned. |
| `requestOptions.requestTags` | query | repeated string | no | Optional. The request tags for the request. Request tags are user-provided strings used for usage monitoring, cost management, and observability. Callers can associate custom application context (such as component, microservice, feature name, or operation type) with database requests. These tags are collected and aggregated in usage and monitoring reports, allowing billable operations and usage metrics to be sliced and analyzed by tag. These tags \*only\* show up in monitoring and are visible in administrative operations (such as usage reports). They do not affect data storage, query semantics, or request execution. Cardinality and Best Practices: - Request tags are most effective when using a bounded set of distinct values (e.g., fewer than 100 distinct tags across an entire database). Using a large number of distinct tags may result in tags being omitted from top usage dashboards. - Use structured identifiers (for example: `app=cart`, `env=prod`, `service=checkout`) and avoid high-cardinality values such as UUIDs, request IDs, timestamps, user IDs, or document keys. - Do not include sensitive data or personally identifiable information (PII) in request tags, as they show up in administrative monitoring. The tags are processed as follows: - Leading and trailing whitespace is trimmed. - Empty tags (after trimming) are filtered out. - Truncated to a maximum of 510 characters. - Deduplicated within the same request. - Limited to a maximum of 50 tags per request (excess tags are silently discarded). |

### `firestore.projects.databases.documents.executePipeline` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `database` | path | string | yes | Required. Database identifier, in the form `projects/{project}/databases/{database}`. |

### `firestore.projects.databases.documents.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the Document to get. In the format: `projects/{project_id}/databases/{database_id}/documents/{document_path}`. Format for this method (from its `flatPath`): `projects/{projectsId}/databases/{databasesId}/documents/{documentsId}/{documentsId1}`. |
| `mask.fieldPaths` | query | repeated string | no | The list of field paths in the mask. See Document.fields for a field path syntax reference. |
| `readTime` | query | string (google-datetime) | no | Reads the version of the document at the given time. This must be a microsecond precision timestamp within the past one hour, or if Point-in-Time Recovery is enabled, can additionally be a whole minute timestamp within the past 7 days. |
| `requestOptions.requestTags` | query | repeated string | no | Optional. The request tags for the request. Request tags are user-provided strings used for usage monitoring, cost management, and observability. Callers can associate custom application context (such as component, microservice, feature name, or operation type) with database requests. These tags are collected and aggregated in usage and monitoring reports, allowing billable operations and usage metrics to be sliced and analyzed by tag. These tags \*only\* show up in monitoring and are visible in administrative operations (such as usage reports). They do not affect data storage, query semantics, or request execution. Cardinality and Best Practices: - Request tags are most effective when using a bounded set of distinct values (e.g., fewer than 100 distinct tags across an entire database). Using a large number of distinct tags may result in tags being omitted from top usage dashboards. - Use structured identifiers (for example: `app=cart`, `env=prod`, `service=checkout`) and avoid high-cardinality values such as UUIDs, request IDs, timestamps, user IDs, or document keys. - Do not include sensitive data or personally identifiable information (PII) in request tags, as they show up in administrative monitoring. The tags are processed as follows: - Leading and trailing whitespace is trimmed. - Empty tags (after trimming) are filtered out. - Truncated to a maximum of 510 characters. - Deduplicated within the same request. - Limited to a maximum of 50 tags per request (excess tags are silently discarded). |
| `transaction` | query | string (byte) | no | Reads the document in a transaction. |

### `firestore.projects.databases.documents.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name. In the format: `projects/{project_id}/databases/{database_id}/documents` or `projects/{project_id}/databases/{database_id}/documents/{document_path}`. For example: `projects/my-project/databases/my-database/documents` or `projects/my-project/databases/my-database/documents/chatrooms/my-chatroom` Format for this method (from its `flatPath`): `projects/{projectsId}/databases/{databasesId}/documents/{documentsId}/{documentsId1}`. In the text, `projects/my-project/databases/my-database/documents` (no document path) names another route (`firestore.projects.databases.documents.listDocuments`), not this method; the `projects/my-project/databases/my-database/documents/chatrooms/my-chatroom` form matches this method's `parent` pattern `^projects/[^/]+/databases/[^/]+/documents/[^/]+/.*$` (see Notes). |
| `collectionId` | path | string | yes | Required in the URL (corrected from the Discovery document, which begins with "Optional."; see Notes). The collection ID, relative to `parent`, to list. For example: `chatrooms` or `messages`. This is optional, and when not provided, Firestore will list documents from all collections under the provided `parent`. |
| `mask.fieldPaths` | query | repeated string | no | The list of field paths in the mask. See Document.fields for a field path syntax reference. |
| `orderBy` | query | string | no | Optional. The optional ordering of the documents to return. For example: `priority desc, __name__ desc`. This mirrors the `ORDER BY` used in Firestore queries but in a string representation. When absent, documents are ordered based on `__name__ ASC`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of documents to return in a single response. Firestore may return fewer than this value. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListDocuments` response. Provide this to retrieve the subsequent page. When paginating, all other parameters (with the exception of `page_size`) must match the values set in the request that generated the page token. In the REST JSON response the field is `nextPageToken` (`ListDocumentsResponse`); pass its value as `pageToken`. `page_size` in the description is the `pageSize` parameter. |
| `readTime` | query | string (google-datetime) | no | Perform the read at the provided time. This must be a microsecond precision timestamp within the past one hour, or if Point-in-Time Recovery is enabled, can additionally be a whole minute timestamp within the past 7 days. |
| `recursive` | query | boolean | no | Optional. If the list should recursively include all documents nested under the parent at any level. If the request specifies a `collection_id`, then the list will include all nested documents in the collection under the parent. This is optional, and when not provided, Firestore will only list documents nested immediately under the parent. Requests with `recursive` may not specify `show_missing`. |
| `requestOptions.requestTags` | query | repeated string | no | Optional. The request tags for the request. Request tags are user-provided strings used for usage monitoring, cost management, and observability. Callers can associate custom application context (such as component, microservice, feature name, or operation type) with database requests. These tags are collected and aggregated in usage and monitoring reports, allowing billable operations and usage metrics to be sliced and analyzed by tag. These tags \*only\* show up in monitoring and are visible in administrative operations (such as usage reports). They do not affect data storage, query semantics, or request execution. Cardinality and Best Practices: - Request tags are most effective when using a bounded set of distinct values (e.g., fewer than 100 distinct tags across an entire database). Using a large number of distinct tags may result in tags being omitted from top usage dashboards. - Use structured identifiers (for example: `app=cart`, `env=prod`, `service=checkout`) and avoid high-cardinality values such as UUIDs, request IDs, timestamps, user IDs, or document keys. - Do not include sensitive data or personally identifiable information (PII) in request tags, as they show up in administrative monitoring. The tags are processed as follows: - Leading and trailing whitespace is trimmed. - Empty tags (after trimming) are filtered out. - Truncated to a maximum of 510 characters. - Deduplicated within the same request. - Limited to a maximum of 50 tags per request (excess tags are silently discarded). |
| `showMissing` | query | boolean | no | If the list should show missing documents. A document is missing if it does not exist, but there are sub-documents nested underneath it. When true, such missing documents will be returned with a key but will not have fields, `create_time`, or `update_time` set. Requests with `show_missing` may not specify `where` or `order_by`. |
| `transaction` | query | string (byte) | no | Perform the read as part of an already active transaction. |

### `firestore.projects.databases.documents.listCollectionIds` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent document. In the format: `projects/{project_id}/databases/{database_id}/documents/{document_path}`. For example: `projects/my-project/databases/my-database/documents/chatrooms/my-chatroom` Use `projects/{project_id}/databases/{database_id}/documents` to list top-level collections. |

### `firestore.projects.databases.documents.listDocuments` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name. In the format: `projects/{project_id}/databases/{database_id}/documents` or `projects/{project_id}/databases/{database_id}/documents/{document_path}`. For example: `projects/my-project/databases/my-database/documents` or `projects/my-project/databases/my-database/documents/chatrooms/my-chatroom` Format for this method (from its `flatPath`): `projects/{projectsId}/databases/{databasesId}/documents`. |
| `collectionId` | path | string | yes | Required in the URL (corrected from the Discovery document, which begins with "Optional."; see Notes). The collection ID, relative to `parent`, to list. For example: `chatrooms` or `messages`. This is optional, and when not provided, Firestore will list documents from all collections under the provided `parent`. |
| `mask.fieldPaths` | query | repeated string | no | The list of field paths in the mask. See Document.fields for a field path syntax reference. |
| `orderBy` | query | string | no | Optional. The optional ordering of the documents to return. For example: `priority desc, __name__ desc`. This mirrors the `ORDER BY` used in Firestore queries but in a string representation. When absent, documents are ordered based on `__name__ ASC`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of documents to return in a single response. Firestore may return fewer than this value. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListDocuments` response. Provide this to retrieve the subsequent page. When paginating, all other parameters (with the exception of `page_size`) must match the values set in the request that generated the page token. In the REST JSON response the field is `nextPageToken` (`ListDocumentsResponse`); pass its value as `pageToken`. `page_size` in the description is the `pageSize` parameter. |
| `readTime` | query | string (google-datetime) | no | Perform the read at the provided time. This must be a microsecond precision timestamp within the past one hour, or if Point-in-Time Recovery is enabled, can additionally be a whole minute timestamp within the past 7 days. |
| `recursive` | query | boolean | no | Optional. If the list should recursively include all documents nested under the parent at any level. If the request specifies a `collection_id`, then the list will include all nested documents in the collection under the parent. This is optional, and when not provided, Firestore will only list documents nested immediately under the parent. Requests with `recursive` may not specify `show_missing`. |
| `requestOptions.requestTags` | query | repeated string | no | Optional. The request tags for the request. Request tags are user-provided strings used for usage monitoring, cost management, and observability. Callers can associate custom application context (such as component, microservice, feature name, or operation type) with database requests. These tags are collected and aggregated in usage and monitoring reports, allowing billable operations and usage metrics to be sliced and analyzed by tag. These tags \*only\* show up in monitoring and are visible in administrative operations (such as usage reports). They do not affect data storage, query semantics, or request execution. Cardinality and Best Practices: - Request tags are most effective when using a bounded set of distinct values (e.g., fewer than 100 distinct tags across an entire database). Using a large number of distinct tags may result in tags being omitted from top usage dashboards. - Use structured identifiers (for example: `app=cart`, `env=prod`, `service=checkout`) and avoid high-cardinality values such as UUIDs, request IDs, timestamps, user IDs, or document keys. - Do not include sensitive data or personally identifiable information (PII) in request tags, as they show up in administrative monitoring. The tags are processed as follows: - Leading and trailing whitespace is trimmed. - Empty tags (after trimming) are filtered out. - Truncated to a maximum of 510 characters. - Deduplicated within the same request. - Limited to a maximum of 50 tags per request (excess tags are silently discarded). |
| `showMissing` | query | boolean | no | If the list should show missing documents. A document is missing if it does not exist, but there are sub-documents nested underneath it. When true, such missing documents will be returned with a key but will not have fields, `create_time`, or `update_time` set. Requests with `show_missing` may not specify `where` or `order_by`. |
| `transaction` | query | string (byte) | no | Perform the read as part of an already active transaction. |

### `firestore.projects.databases.documents.listen` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `database` | path | string | yes | Required. The database name. In the format: `projects/{project_id}/databases/{database_id}`. |

### `firestore.projects.databases.documents.partitionQuery` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name. In the format: `projects/{project_id}/databases/{database_id}/documents`. Document resource names are not supported; only database resource names can be specified. Source inconsistency: the `flatPath` (`projects/{projectsId}/databases/{databasesId}/documents/{documentsId}/{documentsId1}`) and `pattern` (`^projects/[^/]+/databases/[^/]+/documents/[^/]+/.*$`) of this method in the Discovery document require a document path, which contradicts the sentence above; follow the description and pass the database form `projects/{project_id}/databases/{database_id}/documents`. |

### `firestore.projects.databases.documents.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource name of the document, for example `projects/{project_id}/databases/{database_id}/documents/{document_path}`. Format for this method (from its `flatPath`): `projects/{projectsId}/databases/{databasesId}/documents/{documentsId}/{documentsId1}`. |
| `currentDocument.exists` | query | boolean | no | When set to `true`, the target document must exist. When set to `false`, the target document must not exist. |
| `currentDocument.updateTime` | query | string (google-datetime) | no | When set, the target document must exist and have been last updated at that time. Timestamp must be microsecond aligned. |
| `mask.fieldPaths` | query | repeated string | no | The list of field paths in the mask. See Document.fields for a field path syntax reference. |
| `requestOptions.requestTags` | query | repeated string | no | Optional. The request tags for the request. Request tags are user-provided strings used for usage monitoring, cost management, and observability. Callers can associate custom application context (such as component, microservice, feature name, or operation type) with database requests. These tags are collected and aggregated in usage and monitoring reports, allowing billable operations and usage metrics to be sliced and analyzed by tag. These tags \*only\* show up in monitoring and are visible in administrative operations (such as usage reports). They do not affect data storage, query semantics, or request execution. Cardinality and Best Practices: - Request tags are most effective when using a bounded set of distinct values (e.g., fewer than 100 distinct tags across an entire database). Using a large number of distinct tags may result in tags being omitted from top usage dashboards. - Use structured identifiers (for example: `app=cart`, `env=prod`, `service=checkout`) and avoid high-cardinality values such as UUIDs, request IDs, timestamps, user IDs, or document keys. - Do not include sensitive data or personally identifiable information (PII) in request tags, as they show up in administrative monitoring. The tags are processed as follows: - Leading and trailing whitespace is trimmed. - Empty tags (after trimming) are filtered out. - Truncated to a maximum of 510 characters. - Deduplicated within the same request. - Limited to a maximum of 50 tags per request (excess tags are silently discarded). |
| `updateMask.fieldPaths` | query | repeated string | no | The list of field paths in the mask. See Document.fields for a field path syntax reference. |

### `firestore.projects.databases.documents.rollback` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `database` | path | string | yes | Required. The database name. In the format: `projects/{project_id}/databases/{database_id}`. |

### `firestore.projects.databases.documents.runAggregationQuery` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name. In the format: `projects/{project_id}/databases/{database_id}/documents` or `projects/{project_id}/databases/{database_id}/documents/{document_path}`. For example: `projects/my-project/databases/my-database/documents` or `projects/my-project/databases/my-database/documents/chatrooms/my-chatroom` |

### `firestore.projects.databases.documents.runQuery` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name. In the format: `projects/{project_id}/databases/{database_id}/documents` or `projects/{project_id}/databases/{database_id}/documents/{document_path}`. For example: `projects/my-project/databases/my-database/documents` or `projects/my-project/databases/my-database/documents/chatrooms/my-chatroom` |

### `firestore.projects.databases.documents.write` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `database` | path | string | yes | Required. The database name. In the format: `projects/{project_id}/databases/{database_id}`. This is only required in the first message. |

### `firestore.projects.databases.exportDocuments` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Database to export. Should be of the form: `projects/{project_id}/databases/{database_id}`. |

### `firestore.projects.databases.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. A name of the form `projects/{project_id}/databases/{database_id}` Format for this method (from its `flatPath`): `projects/{projectsId}/databases/{databasesId}`. |

### `firestore.projects.databases.importDocuments` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Database to import into. Should be of the form: `projects/{project_id}/databases/{database_id}`. |

### `firestore.projects.databases.indexes.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | The name of the database this index will apply to. For example: `projects/{project_id}/databases/{database_id}` |

### `firestore.projects.databases.indexes.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The index name. For example: `projects/{project_id}/databases/{database_id}/indexes/{index_id}` |

### `firestore.projects.databases.indexes.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the index. For example: `projects/{project_id}/databases/{database_id}/indexes/{index_id}` |

### `firestore.projects.databases.indexes.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | The database name. For example: `projects/{project_id}/databases/{database_id}` |
| `filter` | query | string | no | — |
| `pageSize` | query | integer (int32) | no | The standard List page size. |
| `pageToken` | query | string | no | The standard List page token. In the REST JSON response the field is `nextPageToken` (`GoogleFirestoreAdminV1beta1ListIndexesResponse`); pass its value as `pageToken`. |

### `firestore.projects.databases.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. A parent name of the form `projects/{project_id}` |
| `showDeleted` | query | boolean | no | If true, also returns deleted resources. |

### `firestore.projects.databases.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/databases/{databasesId}/operations/{operationsId}`. |

### `firestore.projects.databases.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/databases/{databasesId}/operations/{operationsId}`. |

### `firestore.projects.databases.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/databases/{databasesId}/operations/{operationsId}`. |

### `firestore.projects.databases.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/databases/{databasesId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `firestore.projects.databases.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource name of the Database. Format: `projects/{project}/databases/{database}` Format for this method (from its `flatPath`): `projects/{projectsId}/databases/{databasesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | The list of fields to be updated. |

### `firestore.projects.databases.restore` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project to restore the database in. Format is `projects/{project_id}`. |

### `firestore.projects.databases.userCreds.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. A parent name of the form `projects/{project_id}/databases/{database_id}` |
| `userCredsId` | query | string | yes | Required. The ID to use for the user creds, which will become the final component of the user creds's resource name. This value should be 4-63 characters. Valid characters are /a-z-/ with first character a letter and the last a letter or a number. Must not be UUID-like /\[0-9a-f\]{8}(-\[0-9a-f\]{4}){3}-\[0-9a-f\]{12}/. |

### `firestore.projects.databases.userCreds.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. A name of the form `projects/{project_id}/databases/{database_id}/userCreds/{user_creds_id}` Format for this method (from its `flatPath`): `projects/{projectsId}/databases/{databasesId}/userCreds/{userCredsId}`. |

### `firestore.projects.databases.userCreds.disable` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. A name of the form `projects/{project_id}/databases/{database_id}/userCreds/{user_creds_id}` |

### `firestore.projects.databases.userCreds.enable` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. A name of the form `projects/{project_id}/databases/{database_id}/userCreds/{user_creds_id}` |

### `firestore.projects.databases.userCreds.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. A name of the form `projects/{project_id}/databases/{database_id}/userCreds/{user_creds_id}` Format for this method (from its `flatPath`): `projects/{projectsId}/databases/{databasesId}/userCreds/{userCredsId}`. |

### `firestore.projects.databases.userCreds.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. A parent database name of the form `projects/{project_id}/databases/{database_id}` |

### `firestore.projects.databases.userCreds.resetPassword` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. A name of the form `projects/{project_id}/databases/{database_id}/userCreds/{user_creds_id}` |

### `firestore.projects.locations.backups.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the backup to delete. format is `projects/{project}/locations/{location}/backups/{backup}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/backups/{backupsId}`. |

### `firestore.projects.locations.backups.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the backup to fetch. Format is `projects/{project}/locations/{location}/backups/{backup}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/backups/{backupsId}`. |

### `firestore.projects.locations.backups.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The location to list backups from. Format is `projects/{project}/locations/{location}`. Use `{location} = '-'` to list backups from all locations for the given project. This allows listing backups from a single location or from all locations. |
| `filter` | query | string | no | An expression that filters the list of returned backups. A filter expression consists of a field name, a comparison operator, and a value for filtering. The value must be a string, a number, or a boolean. The comparison operator must be one of: `<`, `>`, `<=`, `>=`, `!=`, `=`, or `:`. Colon `:` is the contains operator. Filter rules are not case sensitive. The following fields in the Backup are eligible for filtering: \* `database_uid` (supports `=` only) |

### `firestore.projects.locations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Resource name for the location. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `firestore.projects.locations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource that owns the locations collection, if applicable. Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `extraLocationTypes` | query | repeated string | no | Optional. Do not use this field unless explicitly documented otherwise. This is primarily for internal usage. |
| `filter` | query | string | no | A filter to narrow down results to a preferred subset. The filtering language accepts strings like `"displayName=tokyo"`, and is documented in more detail in AIP-160 (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return. If not set, the service selects a default. |
| `pageToken` | query | string | no | A page token received from the `next_page_token` field in the response. Send that page token to receive the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListLocationsResponse`); pass its value as `pageToken`. |

## Notes

- Generated from the Discovery document(s) v1, v1beta2, v1beta1 of `firestore` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/firestore.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20260928) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/firestore.v1.json, v1beta2 (revision 20260810) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/firestore.v1beta2.json, v1beta1 (revision 20260818) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/firestore.v1beta1.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/firestore/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Path variables described as "Optional" in the Discovery document are still required by the route shown, so they are `yes` in the Required column: `collectionId` in `firestore.projects.databases.documents.list`, `collectionId` in `firestore.projects.databases.documents.listDocuments`. Their "Optional" disagrees with the URL template, and the Discovery document defines no URL without that segment; their descriptions in the table are corrected to say that they are required. Where a sibling method covers an alternative parent (another resource's method listed separately), call that method's route instead.
- Path variables whose description starts with "Output only" are still required in the URL: they name the resource that the method acts on, so they are `yes` in the Required column: `name` in `firestore.projects.databases.backupSchedules.patch`. The Discovery document gives them the description of the resource field of the same name, and "Output only" applies to that field of the resource, not to the URL. In the parameter tables their description starts with "Required in the URL" in place of the leading "Output only".
- Regional endpoints: the Discovery documents (`firestore` v1 revision 20260928, v1beta2 revision 20260810, v1beta1 revision 20260818) each list 90 endpoints of the form `https://firestore.LOCATION.rep.googleapis.com/` (Regional Endpoint) and `https://batch-firestore.LOCATION.rep.googleapis.com/` (Regional Endpoint), for LOCATION in `africa-south1`, `asia-east1`, `asia-east2`, `asia-northeast1`, `asia-northeast2`, `asia-northeast3`, `asia-south1`, `asia-south2`, `asia-southeast1`, `asia-southeast2`, `asia-southeast3`, `australia-southeast1`, `australia-southeast2`, `eu`, `europe-central2`, `europe-north1`, `europe-north2`, `europe-southwest1`, `europe-west1`, `europe-west10`, `europe-west12`, `europe-west2`, `europe-west3`, `europe-west4`, `europe-west6`, `europe-west8`, `europe-west9`, `me-central1`, `me-central2`, `me-west1`, `northamerica-northeast1`, `northamerica-northeast2`, `northamerica-south1`, `southamerica-east1`, `southamerica-west1`, `us`, `us-central1`, `us-east1`, `us-east4`, `us-east5`, `us-south1`, `us-west1`, `us-west2`, `us-west3`, `us-west4`. The method URLs above use the global host `https://firestore.googleapis.com/`; to send a request through one of these endpoints, replace the host with the endpoint for the resource's location (for example `https://firestore.africa-south1.rep.googleapis.com/`) and keep the path.
- Corrected from the official docs (the Discovery text above is verbatim): Discovery dropped the bracket expressions from the database ID character class; in google/firestore/admin/v1/firestore_admin.proto (googleapis commit 97f6460, https://github.com/googleapis/googleapis/blob/97f6460c3558c1435d7fd001a9251f8df058ae2f/google/firestore/admin/v1/firestore_admin.proto) it reads "Valid characters are `/[a-z][0-9]-/`" (shown above as `/a-z-/`), that is lower-case letters, digits and hyphens, as the newer descriptions of the same field say.
- Shortened from the Discovery document: the `returnPartialSuccess` description of the `operations.list` methods marked "The generic example `projects/example/locations/-` of the text is omitted" is the common `google.longrunning` text, which says "This can only be `true` when reading across collections. For example, when `parent` is set to `"projects/example/locations/-"`." On those routes the example value does not match the method's `flatPath` (the form of `name` in the table), so it does not fit the route, and neither the Discovery document nor the official docs used here say whether these routes support reading across collections; leave `returnPartialSuccess` unset there unless the product documentation says otherwise (the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise").
- Clarified from the Discovery document: where a path variable's description lists resource-name forms of several routes, the sentence "In the text, `X` names another route, not this method" names the forms whose collections differ from the method's `flatPath`; where every form in the description belongs to another route, the cell starts with the format for this method and quotes the Discovery description after it ("The Discovery description reads ..."); substituting such a form into this method's URL sends the request to the other route. The method ID in parentheses is the one method of this Discovery document whose `flatPath` has those collections and that has the same resource and verb (or the same verb, or for a single resource such as `cmekConfig` the matching `get...` / `update...` method); without one, use only the format for this method.
- Source: https://firestore.googleapis.com/$discovery/rest?version=v1, https://firestore.googleapis.com/$discovery/rest?version=v1beta2, https://firestore.googleapis.com/$discovery/rest?version=v1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
