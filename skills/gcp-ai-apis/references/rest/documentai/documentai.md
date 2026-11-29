---
source:
  - https://documentai.googleapis.com/$discovery/rest?version=v1
  - https://documentai.googleapis.com/$discovery/rest?version=v1beta3
---

# Cloud Document AI API REST API (documentai)

## Signature / Usage

Base URL: `https://documentai.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `documentai.operations.delete`

- Versions: v1
- `DELETE https://documentai.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `documentai.projects.locations.fetchProcessorTypes`

- Versions: v1, v1beta3
- `GET https://documentai.googleapis.com/v1/{+parent}:fetchProcessorTypes`
- Fetches processor types. Note that we don't use ListProcessorTypes here, because it isn't paginated.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudDocumentaiV1FetchProcessorTypesResponse` (v1)](../../rest-schemas/documentai/documentai-2.md#googleclouddocumentaiv1fetchprocessortypesresponse), [`GoogleCloudDocumentaiV1beta3FetchProcessorTypesResponse` (v1beta3)](../../rest-schemas/documentai/documentai-3.md#googleclouddocumentaiv1beta3fetchprocessortypesresponse)

### `documentai.projects.locations.get`

- Versions: v1, v1beta3
- `GET https://documentai.googleapis.com/v1/{+name}`
- Gets information about a location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudLocationLocation`

### `documentai.projects.locations.list`

- Versions: v1, v1beta3
- `GET https://documentai.googleapis.com/v1/{+name}/locations`
- Lists information about the supported locations for this service. This method lists locations based on the resource scope provided in the ListLocationsRequest.name field: \* \*\*Global locations\*\*: If `name` is empty, the method lists the public locations available to all projects. \* \*\*Project-specific locations\*\*: If `name` follows the format `projects/{project}`, the method lists locations visible to that specific project. This includes public, private, or other project-specific locations enabled for the project. For gRPC and client library implementations, the resource name is passed as the `name` field. For direct service calls, the resource name is incorporated into the request path based on the specific service implementation and version.
- In the REST route above, `name` is a required path variable: set it to the project (`projects/{project}`, path pattern `^projects/[^/]+$`). The Discovery document defines no URL for the empty-`name` case in the description above.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudLocationListLocationsResponse`

### `documentai.projects.locations.operations.cancel`

- Versions: v1, v1beta3
- `POST https://documentai.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `documentai.projects.locations.operations.get`

- Versions: v1, v1beta3
- `GET https://documentai.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `documentai.projects.locations.operations.list`

- Versions: v1, v1beta3
- `GET https://documentai.googleapis.com/v1/{+name}`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `documentai.projects.locations.processorTypes.get`

- Versions: v1, v1beta3
- `GET https://documentai.googleapis.com/v1/{+name}`
- Gets a processor type detail.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudDocumentaiV1ProcessorType` (v1)](../../rest-schemas/documentai/documentai-2.md#googleclouddocumentaiv1processortype), [`GoogleCloudDocumentaiV1beta3ProcessorType` (v1beta3)](../../rest-schemas/documentai/documentai-3.md#googleclouddocumentaiv1beta3processortype)

### `documentai.projects.locations.processorTypes.list`

- Versions: v1, v1beta3
- `GET https://documentai.googleapis.com/v1/{+parent}/processorTypes`
- Lists the processor types that exist.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudDocumentaiV1ListProcessorTypesResponse` (v1)](../../rest-schemas/documentai/documentai-2.md#googleclouddocumentaiv1listprocessortypesresponse), [`GoogleCloudDocumentaiV1beta3ListProcessorTypesResponse` (v1beta3)](../../rest-schemas/documentai/documentai-3.md#googleclouddocumentaiv1beta3listprocessortypesresponse)

### `documentai.projects.locations.processors.batchProcess`

- Versions: v1, v1beta3
- `POST https://documentai.googleapis.com/v1/{+name}:batchProcess`
- LRO endpoint to batch process many documents. The output is written to Cloud Storage as JSON in the \[Document\] format.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudDocumentaiV1BatchProcessRequest` (v1)](../../rest-schemas/documentai/documentai-1.md#googleclouddocumentaiv1batchprocessrequest), [`GoogleCloudDocumentaiV1beta3BatchProcessRequest` (v1beta3)](../../rest-schemas/documentai/documentai-2.md#googleclouddocumentaiv1beta3batchprocessrequest); Response: `GoogleLongrunningOperation`
- Request body fields that not every version has (Discovery documents): `inputConfigs`, `outputConfig` (v1beta3 only). Send only the fields of the version you call.

### `documentai.projects.locations.processors.create`

- Versions: v1, v1beta3
- `POST https://documentai.googleapis.com/v1/{+parent}/processors`
- Creates a processor from the ProcessorType provided. The processor will be at `ENABLED` state by default after its creation. Note that this method requires the `documentai.processors.create` permission on the project, which is highly privileged. A user or service account with this permission can create new processors that can interact with any gcs bucket in your project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudDocumentaiV1Processor` (v1)](../../rest-schemas/documentai/documentai-2.md#googleclouddocumentaiv1processor), [`GoogleCloudDocumentaiV1beta3Processor` (v1beta3)](../../rest-schemas/documentai/documentai-3.md#googleclouddocumentaiv1beta3processor); Response: [`GoogleCloudDocumentaiV1Processor` (v1)](../../rest-schemas/documentai/documentai-2.md#googleclouddocumentaiv1processor), [`GoogleCloudDocumentaiV1beta3Processor` (v1beta3)](../../rest-schemas/documentai/documentai-3.md#googleclouddocumentaiv1beta3processor)

### `documentai.projects.locations.processors.dataset.batchDeleteDocuments`

- Versions: v1beta3
- `POST https://documentai.googleapis.com/v1beta3/{+dataset}:batchDeleteDocuments`
- Deletes a set of documents.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudDocumentaiV1beta3BatchDeleteDocumentsRequest`; Response: `GoogleLongrunningOperation`

### `documentai.projects.locations.processors.dataset.getDatasetSchema`

- Versions: v1beta3
- `GET https://documentai.googleapis.com/v1beta3/{+name}`
- Gets the `DatasetSchema` of a `Dataset`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudDocumentaiV1beta3DatasetSchema`

### `documentai.projects.locations.processors.dataset.getDocument`

- Versions: v1beta3
- `GET https://documentai.googleapis.com/v1beta3/{+dataset}:getDocument`
- Returns relevant fields present in the requested document.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudDocumentaiV1beta3GetDocumentResponse`

### `documentai.projects.locations.processors.dataset.importDocuments`

- Versions: v1beta3
- `POST https://documentai.googleapis.com/v1beta3/{+dataset}:importDocuments`
- Import documents into a dataset.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudDocumentaiV1beta3ImportDocumentsRequest`; Response: `GoogleLongrunningOperation`

### `documentai.projects.locations.processors.dataset.listDocuments`

- Versions: v1beta3
- `POST https://documentai.googleapis.com/v1beta3/{+dataset}:listDocuments`
- Returns a list of documents present in the dataset.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudDocumentaiV1beta3ListDocumentsRequest`; Response: `GoogleCloudDocumentaiV1beta3ListDocumentsResponse`

### `documentai.projects.locations.processors.dataset.updateDatasetSchema`

- Versions: v1beta3
- `PATCH https://documentai.googleapis.com/v1beta3/{+name}`
- Updates a `DatasetSchema`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudDocumentaiV1beta3DatasetSchema`; Response: `GoogleCloudDocumentaiV1beta3DatasetSchema`

### `documentai.projects.locations.processors.delete`

- Versions: v1, v1beta3
- `DELETE https://documentai.googleapis.com/v1/{+name}`
- Deletes the processor, unloads all deployed model artifacts if it was enabled and then deletes all artifacts associated with this processor.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `documentai.projects.locations.processors.disable`

- Versions: v1, v1beta3
- `POST https://documentai.googleapis.com/v1/{+name}:disable`
- Disables a processor
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudDocumentaiV1DisableProcessorRequest` (v1)](../../rest-schemas/documentai/documentai-1.md#googleclouddocumentaiv1disableprocessorrequest), [`GoogleCloudDocumentaiV1beta3DisableProcessorRequest` (v1beta3)](../../rest-schemas/documentai/documentai-2.md#googleclouddocumentaiv1beta3disableprocessorrequest); Response: `GoogleLongrunningOperation`

### `documentai.projects.locations.processors.enable`

- Versions: v1, v1beta3
- `POST https://documentai.googleapis.com/v1/{+name}:enable`
- Enables a processor
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudDocumentaiV1EnableProcessorRequest` (v1)](../../rest-schemas/documentai/documentai-2.md#googleclouddocumentaiv1enableprocessorrequest), [`GoogleCloudDocumentaiV1beta3EnableProcessorRequest` (v1beta3)](../../rest-schemas/documentai/documentai-3.md#googleclouddocumentaiv1beta3enableprocessorrequest); Response: `GoogleLongrunningOperation`

### `documentai.projects.locations.processors.get`

- Versions: v1, v1beta3
- `GET https://documentai.googleapis.com/v1/{+name}`
- Gets a processor detail.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudDocumentaiV1Processor` (v1)](../../rest-schemas/documentai/documentai-2.md#googleclouddocumentaiv1processor), [`GoogleCloudDocumentaiV1beta3Processor` (v1beta3)](../../rest-schemas/documentai/documentai-3.md#googleclouddocumentaiv1beta3processor)

### `documentai.projects.locations.processors.humanReviewConfig.reviewDocument`

- Versions: v1, v1beta3
- `POST https://documentai.googleapis.com/v1/{+humanReviewConfig}:reviewDocument`
- Send a document for Human Review. The input document should be processed by the specified processor.
- Deprecated: `deprecated: true` in the Discovery document
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudDocumentaiV1ReviewDocumentRequest` (v1)](../../rest-schemas/documentai/documentai-2.md#googleclouddocumentaiv1reviewdocumentrequest), [`GoogleCloudDocumentaiV1beta3ReviewDocumentRequest` (v1beta3)](../../rest-schemas/documentai/documentai-3.md#googleclouddocumentaiv1beta3reviewdocumentrequest); Response: `GoogleLongrunningOperation`
- Request body fields that not every version has (Discovery documents): `document` (v1beta3 only). Send only the fields of the version you call.

### `documentai.projects.locations.processors.list`

- Versions: v1, v1beta3
- `GET https://documentai.googleapis.com/v1/{+parent}/processors`
- Lists all processors which belong to this project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudDocumentaiV1ListProcessorsResponse` (v1)](../../rest-schemas/documentai/documentai-2.md#googleclouddocumentaiv1listprocessorsresponse), [`GoogleCloudDocumentaiV1beta3ListProcessorsResponse` (v1beta3)](../../rest-schemas/documentai/documentai-3.md#googleclouddocumentaiv1beta3listprocessorsresponse)

### `documentai.projects.locations.processors.process`

- Versions: v1, v1beta3
- `POST https://documentai.googleapis.com/v1/{+name}:process`
- Processes a single document.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudDocumentaiV1ProcessRequest` (v1)](../../rest-schemas/documentai/documentai-2.md#googleclouddocumentaiv1processrequest), [`GoogleCloudDocumentaiV1beta3ProcessRequest` (v1beta3)](../../rest-schemas/documentai/documentai-3.md#googleclouddocumentaiv1beta3processrequest); Response: [`GoogleCloudDocumentaiV1ProcessResponse` (v1)](../../rest-schemas/documentai/documentai-2.md#googleclouddocumentaiv1processresponse), [`GoogleCloudDocumentaiV1beta3ProcessResponse` (v1beta3)](../../rest-schemas/documentai/documentai-3.md#googleclouddocumentaiv1beta3processresponse)
- Request body fields that not every version has (Discovery documents): `document` (v1beta3 only). Send only the fields of the version you call.

### `documentai.projects.locations.processors.processorVersions.batchProcess`

- Versions: v1, v1beta3
- `POST https://documentai.googleapis.com/v1/{+name}:batchProcess`
- LRO endpoint to batch process many documents. The output is written to Cloud Storage as JSON in the \[Document\] format.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudDocumentaiV1BatchProcessRequest` (v1)](../../rest-schemas/documentai/documentai-1.md#googleclouddocumentaiv1batchprocessrequest), [`GoogleCloudDocumentaiV1beta3BatchProcessRequest` (v1beta3)](../../rest-schemas/documentai/documentai-2.md#googleclouddocumentaiv1beta3batchprocessrequest); Response: `GoogleLongrunningOperation`
- Request body fields that not every version has (Discovery documents): `inputConfigs`, `outputConfig` (v1beta3 only). Send only the fields of the version you call.

### `documentai.projects.locations.processors.processorVersions.delete`

- Versions: v1, v1beta3
- `DELETE https://documentai.googleapis.com/v1/{+name}`
- Deletes the processor version, all artifacts under the processor version will be deleted.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `documentai.projects.locations.processors.processorVersions.deploy`

- Versions: v1, v1beta3
- `POST https://documentai.googleapis.com/v1/{+name}:deploy`
- Deploys the processor version.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudDocumentaiV1DeployProcessorVersionRequest` (v1)](../../rest-schemas/documentai/documentai-1.md#googleclouddocumentaiv1deployprocessorversionrequest), [`GoogleCloudDocumentaiV1beta3DeployProcessorVersionRequest` (v1beta3)](../../rest-schemas/documentai/documentai-2.md#googleclouddocumentaiv1beta3deployprocessorversionrequest); Response: `GoogleLongrunningOperation`

### `documentai.projects.locations.processors.processorVersions.evaluateProcessorVersion`

- Versions: v1, v1beta3
- `POST https://documentai.googleapis.com/v1/{+processorVersion}:evaluateProcessorVersion`
- Evaluates a ProcessorVersion against annotated documents, producing an Evaluation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudDocumentaiV1EvaluateProcessorVersionRequest` (v1)](../../rest-schemas/documentai/documentai-2.md#googleclouddocumentaiv1evaluateprocessorversionrequest), [`GoogleCloudDocumentaiV1beta3EvaluateProcessorVersionRequest` (v1beta3)](../../rest-schemas/documentai/documentai-3.md#googleclouddocumentaiv1beta3evaluateprocessorversionrequest); Response: `GoogleLongrunningOperation`

### `documentai.projects.locations.processors.processorVersions.evaluations.get`

- Versions: v1, v1beta3
- `GET https://documentai.googleapis.com/v1/{+name}`
- Retrieves a specific evaluation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudDocumentaiV1Evaluation` (v1)](../../rest-schemas/documentai/documentai-2.md#googleclouddocumentaiv1evaluation), [`GoogleCloudDocumentaiV1beta3Evaluation` (v1beta3)](../../rest-schemas/documentai/documentai-3.md#googleclouddocumentaiv1beta3evaluation)

### `documentai.projects.locations.processors.processorVersions.evaluations.list`

- Versions: v1, v1beta3
- `GET https://documentai.googleapis.com/v1/{+parent}/evaluations`
- Retrieves a set of evaluations for a given processor version.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudDocumentaiV1ListEvaluationsResponse` (v1)](../../rest-schemas/documentai/documentai-2.md#googleclouddocumentaiv1listevaluationsresponse), [`GoogleCloudDocumentaiV1beta3ListEvaluationsResponse` (v1beta3)](../../rest-schemas/documentai/documentai-3.md#googleclouddocumentaiv1beta3listevaluationsresponse)

### `documentai.projects.locations.processors.processorVersions.get`

- Versions: v1, v1beta3
- `GET https://documentai.googleapis.com/v1/{+name}`
- Gets a processor version detail.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudDocumentaiV1ProcessorVersion` (v1)](../../rest-schemas/documentai/documentai-2.md#googleclouddocumentaiv1processorversion), [`GoogleCloudDocumentaiV1beta3ProcessorVersion` (v1beta3)](../../rest-schemas/documentai/documentai-3.md#googleclouddocumentaiv1beta3processorversion)

### `documentai.projects.locations.processors.processorVersions.importProcessorVersion`

- Versions: v1beta3
- `POST https://documentai.googleapis.com/v1beta3/{+parent}/processorVersions:importProcessorVersion`
- Imports a processor version from source processor version.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudDocumentaiV1beta3ImportProcessorVersionRequest`; Response: `GoogleLongrunningOperation`

### `documentai.projects.locations.processors.processorVersions.list`

- Versions: v1, v1beta3
- `GET https://documentai.googleapis.com/v1/{+parent}/processorVersions`
- Lists all versions of a processor.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudDocumentaiV1ListProcessorVersionsResponse` (v1)](../../rest-schemas/documentai/documentai-2.md#googleclouddocumentaiv1listprocessorversionsresponse), [`GoogleCloudDocumentaiV1beta3ListProcessorVersionsResponse` (v1beta3)](../../rest-schemas/documentai/documentai-3.md#googleclouddocumentaiv1beta3listprocessorversionsresponse)

### `documentai.projects.locations.processors.processorVersions.process`

- Versions: v1, v1beta3
- `POST https://documentai.googleapis.com/v1/{+name}:process`
- Processes a single document.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudDocumentaiV1ProcessRequest` (v1)](../../rest-schemas/documentai/documentai-2.md#googleclouddocumentaiv1processrequest), [`GoogleCloudDocumentaiV1beta3ProcessRequest` (v1beta3)](../../rest-schemas/documentai/documentai-3.md#googleclouddocumentaiv1beta3processrequest); Response: [`GoogleCloudDocumentaiV1ProcessResponse` (v1)](../../rest-schemas/documentai/documentai-2.md#googleclouddocumentaiv1processresponse), [`GoogleCloudDocumentaiV1beta3ProcessResponse` (v1beta3)](../../rest-schemas/documentai/documentai-3.md#googleclouddocumentaiv1beta3processresponse)
- Request body fields that not every version has (Discovery documents): `document` (v1beta3 only). Send only the fields of the version you call.

### `documentai.projects.locations.processors.processorVersions.train`

- Versions: v1, v1beta3
- `POST https://documentai.googleapis.com/v1/{+parent}/processorVersions:train`
- Trains a new processor version. Operation metadata is returned as TrainProcessorVersionMetadata.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudDocumentaiV1TrainProcessorVersionRequest` (v1)](../../rest-schemas/documentai/documentai-2.md#googleclouddocumentaiv1trainprocessorversionrequest), [`GoogleCloudDocumentaiV1beta3TrainProcessorVersionRequest` (v1beta3)](../../rest-schemas/documentai/documentai-3.md#googleclouddocumentaiv1beta3trainprocessorversionrequest); Response: `GoogleLongrunningOperation`
- Request body fields that not every version has (Discovery documents): `processorVersionOverrides` (v1beta3 only). Send only the fields of the version you call.

### `documentai.projects.locations.processors.processorVersions.undeploy`

- Versions: v1, v1beta3
- `POST https://documentai.googleapis.com/v1/{+name}:undeploy`
- Undeploys the processor version.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudDocumentaiV1UndeployProcessorVersionRequest` (v1)](../../rest-schemas/documentai/documentai-2.md#googleclouddocumentaiv1undeployprocessorversionrequest), [`GoogleCloudDocumentaiV1beta3UndeployProcessorVersionRequest` (v1beta3)](../../rest-schemas/documentai/documentai-3.md#googleclouddocumentaiv1beta3undeployprocessorversionrequest); Response: `GoogleLongrunningOperation`

### `documentai.projects.locations.processors.setDefaultProcessorVersion`

- Versions: v1, v1beta3
- `POST https://documentai.googleapis.com/v1/{+processor}:setDefaultProcessorVersion`
- Set the default (active) version of a Processor that will be used in ProcessDocument and BatchProcessDocuments.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudDocumentaiV1SetDefaultProcessorVersionRequest` (v1)](../../rest-schemas/documentai/documentai-2.md#googleclouddocumentaiv1setdefaultprocessorversionrequest), [`GoogleCloudDocumentaiV1beta3SetDefaultProcessorVersionRequest` (v1beta3)](../../rest-schemas/documentai/documentai-3.md#googleclouddocumentaiv1beta3setdefaultprocessorversionrequest); Response: `GoogleLongrunningOperation`

### `documentai.projects.locations.processors.updateDataset`

- Versions: v1beta3
- `PATCH https://documentai.googleapis.com/v1beta3/{+name}`
- Updates metadata associated with a dataset. This method requires the `documentai.datasets.update` permission on the project (in `roles/documentai.admin` and `roles/documentai.editor`), which is highly privileged. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudDocumentaiV1beta3Dataset`; Response: `GoogleLongrunningOperation`

### `documentai.projects.locations.schemas.create`

- Versions: v1, v1beta3
- `POST https://documentai.googleapis.com/v1/{+parent}/schemas`
- Creates a schema.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudDocumentaiV1NextSchema` (v1)](../../rest-schemas/documentai/documentai-2.md#googleclouddocumentaiv1nextschema), [`GoogleCloudDocumentaiV1beta3NextSchema` (v1beta3)](../../rest-schemas/documentai/documentai-3.md#googleclouddocumentaiv1beta3nextschema); Response: [`GoogleCloudDocumentaiV1NextSchema` (v1)](../../rest-schemas/documentai/documentai-2.md#googleclouddocumentaiv1nextschema), [`GoogleCloudDocumentaiV1beta3NextSchema` (v1beta3)](../../rest-schemas/documentai/documentai-3.md#googleclouddocumentaiv1beta3nextschema)

### `documentai.projects.locations.schemas.delete`

- Versions: v1, v1beta3
- `DELETE https://documentai.googleapis.com/v1/{+name}`
- Deletes a schema.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `documentai.projects.locations.schemas.get`

- Versions: v1, v1beta3
- `GET https://documentai.googleapis.com/v1/{+name}`
- Gets a schema.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudDocumentaiV1NextSchema` (v1)](../../rest-schemas/documentai/documentai-2.md#googleclouddocumentaiv1nextschema), [`GoogleCloudDocumentaiV1beta3NextSchema` (v1beta3)](../../rest-schemas/documentai/documentai-3.md#googleclouddocumentaiv1beta3nextschema)

### `documentai.projects.locations.schemas.list`

- Versions: v1, v1beta3
- `GET https://documentai.googleapis.com/v1/{+parent}/schemas`
- Lists Schemas.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudDocumentaiV1ListSchemasResponse` (v1)](../../rest-schemas/documentai/documentai-2.md#googleclouddocumentaiv1listschemasresponse), [`GoogleCloudDocumentaiV1beta3ListSchemasResponse` (v1beta3)](../../rest-schemas/documentai/documentai-3.md#googleclouddocumentaiv1beta3listschemasresponse)

### `documentai.projects.locations.schemas.patch`

- Versions: v1, v1beta3
- `PATCH https://documentai.googleapis.com/v1/{+name}`
- Updates a schema. Editable fields are: - `display_name` - `labels`
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudDocumentaiV1NextSchema` (v1)](../../rest-schemas/documentai/documentai-2.md#googleclouddocumentaiv1nextschema), [`GoogleCloudDocumentaiV1beta3NextSchema` (v1beta3)](../../rest-schemas/documentai/documentai-3.md#googleclouddocumentaiv1beta3nextschema); Response: [`GoogleCloudDocumentaiV1NextSchema` (v1)](../../rest-schemas/documentai/documentai-2.md#googleclouddocumentaiv1nextschema), [`GoogleCloudDocumentaiV1beta3NextSchema` (v1beta3)](../../rest-schemas/documentai/documentai-3.md#googleclouddocumentaiv1beta3nextschema)

### `documentai.projects.locations.schemas.schemaVersions.create`

- Versions: v1, v1beta3
- `POST https://documentai.googleapis.com/v1/{+parent}/schemaVersions`
- Creates a schema version.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudDocumentaiV1SchemaVersion` (v1)](../../rest-schemas/documentai/documentai-2.md#googleclouddocumentaiv1schemaversion), [`GoogleCloudDocumentaiV1beta3SchemaVersion` (v1beta3)](../../rest-schemas/documentai/documentai-3.md#googleclouddocumentaiv1beta3schemaversion); Response: [`GoogleCloudDocumentaiV1SchemaVersion` (v1)](../../rest-schemas/documentai/documentai-2.md#googleclouddocumentaiv1schemaversion), [`GoogleCloudDocumentaiV1beta3SchemaVersion` (v1beta3)](../../rest-schemas/documentai/documentai-3.md#googleclouddocumentaiv1beta3schemaversion)

### `documentai.projects.locations.schemas.schemaVersions.delete`

- Versions: v1, v1beta3
- `DELETE https://documentai.googleapis.com/v1/{+name}`
- Deletes a schema version.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `documentai.projects.locations.schemas.schemaVersions.generate`

- Versions: v1, v1beta3
- `POST https://documentai.googleapis.com/v1/{+parent}/schemaVersions:generate`
- Generates a schema version.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudDocumentaiV1GenerateSchemaVersionRequest` (v1)](../../rest-schemas/documentai/documentai-2.md#googleclouddocumentaiv1generateschemaversionrequest), [`GoogleCloudDocumentaiV1beta3GenerateSchemaVersionRequest` (v1beta3)](../../rest-schemas/documentai/documentai-3.md#googleclouddocumentaiv1beta3generateschemaversionrequest); Response: [`GoogleCloudDocumentaiV1GenerateSchemaVersionResponse` (v1)](../../rest-schemas/documentai/documentai-2.md#googleclouddocumentaiv1generateschemaversionresponse), [`GoogleCloudDocumentaiV1beta3GenerateSchemaVersionResponse` (v1beta3)](../../rest-schemas/documentai/documentai-3.md#googleclouddocumentaiv1beta3generateschemaversionresponse)

### `documentai.projects.locations.schemas.schemaVersions.get`

- Versions: v1, v1beta3
- `GET https://documentai.googleapis.com/v1/{+name}`
- Gets a schema version.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudDocumentaiV1SchemaVersion` (v1)](../../rest-schemas/documentai/documentai-2.md#googleclouddocumentaiv1schemaversion), [`GoogleCloudDocumentaiV1beta3SchemaVersion` (v1beta3)](../../rest-schemas/documentai/documentai-3.md#googleclouddocumentaiv1beta3schemaversion)

### `documentai.projects.locations.schemas.schemaVersions.list`

- Versions: v1, v1beta3
- `GET https://documentai.googleapis.com/v1/{+parent}/schemaVersions`
- Lists SchemaVersions.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudDocumentaiV1ListSchemaVersionsResponse` (v1)](../../rest-schemas/documentai/documentai-2.md#googleclouddocumentaiv1listschemaversionsresponse), [`GoogleCloudDocumentaiV1beta3ListSchemaVersionsResponse` (v1beta3)](../../rest-schemas/documentai/documentai-3.md#googleclouddocumentaiv1beta3listschemaversionsresponse)

### `documentai.projects.locations.schemas.schemaVersions.patch`

- Versions: v1, v1beta3
- `PATCH https://documentai.googleapis.com/v1/{+name}`
- Updates a schema version. Editable fields are: - `display_name` - `labels`
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudDocumentaiV1SchemaVersion` (v1)](../../rest-schemas/documentai/documentai-2.md#googleclouddocumentaiv1schemaversion), [`GoogleCloudDocumentaiV1beta3SchemaVersion` (v1beta3)](../../rest-schemas/documentai/documentai-3.md#googleclouddocumentaiv1beta3schemaversion); Response: [`GoogleCloudDocumentaiV1SchemaVersion` (v1)](../../rest-schemas/documentai/documentai-2.md#googleclouddocumentaiv1schemaversion), [`GoogleCloudDocumentaiV1beta3SchemaVersion` (v1beta3)](../../rest-schemas/documentai/documentai-3.md#googleclouddocumentaiv1beta3schemaversion)

### `documentai.projects.operations.get`

- Versions: v1
- `GET https://documentai.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### Example request

Generated from the Discovery entry of `documentai.projects.locations.fetchProcessorTypes` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/projects/PROJECT/locations/LOCATION:fetchProcessorTypes HTTP/1.1
Host: documentai.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `documentai.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `operations/{operationsId}`. |

### `documentai.projects.locations.fetchProcessorTypes` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The location of processor types to list. Format: `projects/{project}/locations/{location}`. |

### `documentai.projects.locations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Resource name for the location. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `documentai.projects.locations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource that owns the locations collection, if applicable. Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `extraLocationTypes` | query | repeated string | no | Optional. Do not use this field unless explicitly documented otherwise. This is primarily for internal usage. |
| `filter` | query | string | no | A filter to narrow down results to a preferred subset. The filtering language accepts strings like `"displayName=tokyo"`, and is documented in more detail in AIP-160 (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return. If not set, the service selects a default. |
| `pageToken` | query | string | no | A page token received from the `next_page_token` field in the response. Send that page token to receive the subsequent page. In the REST JSON response the field is `nextPageToken` (`GoogleCloudLocationListLocationsResponse`); pass its value as `pageToken`. |

### `documentai.projects.locations.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `documentai.projects.locations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `documentai.projects.locations.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `documentai.projects.locations.processorTypes.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The processor type resource name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/processorTypes/{processorTypesId}`. |

### `documentai.projects.locations.processorTypes.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The location of processor types to list. Format: `projects/{project}/locations/{location}`. |
| `pageSize` | query | integer (int32) | no | The maximum number of processor types to return. If unspecified, at most `100` processor types will be returned. The maximum value is `500`. Values above `500` will be coerced to `500`. |
| `pageToken` | query | string | no | Used to retrieve the next page of results, empty if at the end of the list. In the REST JSON response the field is `nextPageToken` (`GoogleCloudDocumentaiV1ListProcessorTypesResponse`); pass its value as `pageToken`. |

### `documentai.projects.locations.processors.batchProcess` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of Processor or ProcessorVersion. Format: `projects/{project}/locations/{location}/processors/{processor}`, or `projects/{project}/locations/{location}/processors/{processor}/processorVersions/{processorVersion}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/processors/{processorsId}`. |

### `documentai.projects.locations.processors.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent (project and location) under which to create the processor. Format: `projects/{project}/locations/{location}` |

### `documentai.projects.locations.processors.dataset.batchDeleteDocuments` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `dataset` | path | string | yes | Required. The dataset resource name./dataset. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/processors/{processorsId}/dataset`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `documentai.projects.locations.processors.dataset.getDatasetSchema` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The dataset schema resource name./dataset/datasetSchema. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/processors/{processorsId}/dataset/datasetSchema`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `visibleFieldsOnly` | query | boolean | no | If set, only returns the visible fields of the schema. |

### `documentai.projects.locations.processors.dataset.getDocument` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `dataset` | path | string | yes | Required. The resource name of the dataset that the document belongs to./dataset. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/processors/{processorsId}/dataset`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `documentId.gcsManagedDocId.cwDocId` | query | string | no | ID of the document (indexed) managed by Content Warehouse. |
| `documentId.gcsManagedDocId.gcsUri` | query | string | conditional | Required. The Cloud Storage URI where the actual document is stored. |
| `documentId.revisionRef.latestProcessorVersion` | query | string | no | Reads the revision generated by the processor version. The format takes the full resource name of processor version. `projects/{project}/locations/{location}/processors/{processor}/processorVersions/{processorVersion}` |
| `documentId.revisionRef.revisionCase` | query | string enum | no | Reads the revision by the predefined case. Values: `REVISION_CASE_UNSPECIFIED`, `LATEST_HUMAN_REVIEW`, `LATEST_TIMESTAMP`, `BASE_OCR_REVISION`. |
| `documentId.revisionRef.revisionId` | query | string | no | Reads the revision given by the id. |
| `documentId.unmanagedDocId.docId` | query | string | conditional | Required. The ID of the document. |
| `pageRange.end` | query | integer (int32) | no | Last page number (one-based index) to be returned. |
| `pageRange.start` | query | integer (int32) | no | First page number (one-based index) to be returned. |
| `readMask` | query | string (google-fieldmask) | no | If set, only fields listed here will be returned. Otherwise, all fields will be returned by default. |

### `documentai.projects.locations.processors.dataset.importDocuments` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `dataset` | path | string | yes | Required. The dataset resource name./dataset. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/processors/{processorsId}/dataset`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `documentai.projects.locations.processors.dataset.listDocuments` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `dataset` | path | string | yes | Required. The resource name of the dataset to be listed./dataset. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/processors/{processorsId}/dataset`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `documentai.projects.locations.processors.dataset.updateDatasetSchema` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Dataset schema resource name. Format: `projects/{project}/locations/{location}/processors/{processor}/dataset/datasetSchema` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/processors/{processorsId}/dataset/datasetSchema`. |
| `updateMask` | query | string (google-fieldmask) | no | The update mask applies to the resource. |

### `documentai.projects.locations.processors.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The processor resource name to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/processors/{processorsId}`. |

### `documentai.projects.locations.processors.disable` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The processor resource name to be disabled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/processors/{processorsId}`. |

### `documentai.projects.locations.processors.enable` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The processor resource name to be enabled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/processors/{processorsId}`. |

### `documentai.projects.locations.processors.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The processor resource name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/processors/{processorsId}`. |

### `documentai.projects.locations.processors.humanReviewConfig.reviewDocument` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `humanReviewConfig` | path | string | yes | Required. The resource name of the HumanReviewConfig that the document will be reviewed with. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/processors/{processorsId}/humanReviewConfig`. |

### `documentai.projects.locations.processors.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent (project and location) which owns this collection of Processors. Format: `projects/{project}/locations/{location}` |
| `pageSize` | query | integer (int32) | no | The maximum number of processors to return. If unspecified, at most `50` processors will be returned. The maximum value is `100`. Values above `100` will be coerced to `100`. |
| `pageToken` | query | string | no | We will return the processors sorted by creation time. The page token will point to the next processor. In the REST JSON response the field is `nextPageToken` (`GoogleCloudDocumentaiV1ListProcessorsResponse`); pass its value as `pageToken`. |

### `documentai.projects.locations.processors.process` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the Processor or ProcessorVersion to use for processing. If a Processor is specified, the server will use its default version. Format: `projects/{project}/locations/{location}/processors/{processor}`, or `projects/{project}/locations/{location}/processors/{processor}/processorVersions/{processorVersion}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/processors/{processorsId}`. |

### `documentai.projects.locations.processors.processorVersions.batchProcess` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of Processor or ProcessorVersion. Format: `projects/{project}/locations/{location}/processors/{processor}`, or `projects/{project}/locations/{location}/processors/{processor}/processorVersions/{processorVersion}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/processors/{processorsId}/processorVersions/{processorVersionsId}`. |

### `documentai.projects.locations.processors.processorVersions.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The processor version resource name to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/processors/{processorsId}/processorVersions/{processorVersionsId}`. |

### `documentai.projects.locations.processors.processorVersions.deploy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The processor version resource name to be deployed. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/processors/{processorsId}/processorVersions/{processorVersionsId}`. |

### `documentai.projects.locations.processors.processorVersions.evaluateProcessorVersion` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `processorVersion` | path | string | yes | Required. The resource name of the ProcessorVersion to evaluate. `projects/{project}/locations/{location}/processors/{processor}/processorVersions/{processorVersion}` |

### `documentai.projects.locations.processors.processorVersions.evaluations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the Evaluation to get. `projects/{project}/locations/{location}/processors/{processor}/processorVersions/{processorVersion}/evaluations/{evaluation}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/processors/{processorsId}/processorVersions/{processorVersionsId}/evaluations/{evaluationsId}`. |

### `documentai.projects.locations.processors.processorVersions.evaluations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the ProcessorVersion to list evaluations for. `projects/{project}/locations/{location}/processors/{processor}/processorVersions/{processorVersion}` |
| `pageSize` | query | integer (int32) | no | The standard list page size. If unspecified, at most `5` evaluations are returned. The maximum value is `100`. Values above `100` are coerced to `100`. |
| `pageToken` | query | string | no | A page token, received from a previous `ListEvaluations` call. Provide this to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`GoogleCloudDocumentaiV1ListEvaluationsResponse`); pass its value as `pageToken`. |

### `documentai.projects.locations.processors.processorVersions.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The processor resource name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/processors/{processorsId}/processorVersions/{processorVersionsId}`. |

### `documentai.projects.locations.processors.processorVersions.importProcessorVersion` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The destination processor name to create the processor version in. Format: `projects/{project}/locations/{location}/processors/{processor}` |

### `documentai.projects.locations.processors.processorVersions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent (project, location and processor) to list all versions. Format: `projects/{project}/locations/{location}/processors/{processor}` |
| `pageSize` | query | integer (int32) | no | The maximum number of processor versions to return. If unspecified, at most `10` processor versions will be returned. The maximum value is `20`. Values above `20` will be coerced to `20`. |
| `pageToken` | query | string | no | We will return the processor versions sorted by creation time. The page token will point to the next processor version. In the REST JSON response the field is `nextPageToken` (`GoogleCloudDocumentaiV1ListProcessorVersionsResponse`); pass its value as `pageToken`. |

### `documentai.projects.locations.processors.processorVersions.process` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the Processor or ProcessorVersion to use for processing. If a Processor is specified, the server will use its default version. Format: `projects/{project}/locations/{location}/processors/{processor}`, or `projects/{project}/locations/{location}/processors/{processor}/processorVersions/{processorVersion}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/processors/{processorsId}/processorVersions/{processorVersionsId}`. |

### `documentai.projects.locations.processors.processorVersions.train` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent (project, location and processor) to create the new version for. Format: `projects/{project}/locations/{location}/processors/{processor}`. |

### `documentai.projects.locations.processors.processorVersions.undeploy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The processor version resource name to be undeployed. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/processors/{processorsId}/processorVersions/{processorVersionsId}`. |

### `documentai.projects.locations.processors.setDefaultProcessorVersion` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `processor` | path | string | yes | Required. The resource name of the Processor to change default version. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/processors/{processorsId}`. |

### `documentai.projects.locations.processors.updateDataset` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Dataset resource name. Format: `projects/{project}/locations/{location}/processors/{processor}/dataset` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/processors/{processorsId}/dataset`. |
| `updateMask` | query | string (google-fieldmask) | no | The update mask applies to the resource. |

### `documentai.projects.locations.schemas.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent (project and location) under which to create the Schema. Format: `projects/{project}/locations/{location}` |

### `documentai.projects.locations.schemas.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the Schema to be deleted. Format: `projects/{project}/locations/{location}/schemas/{schema}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/schemas/{schemasId}`. |
| `force` | query | boolean | no | Optional. If set to true, any child resources of this Schema will also be deleted. (Otherwise, the request will only work if the Schema has no child resources.) |

### `documentai.projects.locations.schemas.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the Schema to get. Format: `projects/{project}/locations/{location}/schemas/{schema}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/schemas/{schemasId}`. |

### `documentai.projects.locations.schemas.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Format: `projects/{project}/locations/{location}` |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of schema groups to return. If unspecified, at most `10` Schema will be returned. The maximum value is `20`. Values above `20` will be coerced to `20`. |
| `pageToken` | query | string | no | Optional. Returns the schema groups sorted by creation time. The page token will point to the next Schema. In the REST JSON response the field is `nextPageToken` (`GoogleCloudDocumentaiV1ListSchemasResponse`); pass its value as `pageToken`. |

### `documentai.projects.locations.schemas.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name of the Schema. Format: `projects/{project}/locations/{location}/schemas/{schema}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/schemas/{schemasId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The update mask to apply to the resource. \*\*Note:\*\* Only the following fields can be updated: - `display_name` - `labels` In the REST URL, send each path in lowerCamelCase: `displayName` (see Notes). |

### `documentai.projects.locations.schemas.schemaVersions.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent (project and location) under which to create the SchemaVersion. Format: `projects/{project}/locations/{location}/schemas/{schema}` |

### `documentai.projects.locations.schemas.schemaVersions.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the SchemaVersion to delete. Format: `projects/{project}/locations/{location}/schemas/{schema}/schemaVersions/{schema_version}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/schemas/{schemasId}/schemaVersions/{schemaVersionsId}`. |

### `documentai.projects.locations.schemas.schemaVersions.generate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent (project, location and schema) under which to generate the SchemaVersion. Format: `projects/{project}/locations/{location}/schemas/{schema}` |

### `documentai.projects.locations.schemas.schemaVersions.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the SchemaVersion to get. Format: `projects/{project}/locations/{location}/schemas/{schema}/schemaVersions/{schema_version}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/schemas/{schemasId}/schemaVersions/{schemaVersionsId}`. |

### `documentai.projects.locations.schemas.schemaVersions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Format: `projects/{project}/locations/{location}/schemas/{schema}` |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of SchemaVersion to return. If unspecified, at most `10` SchemaVersion will be returned. The maximum value is `20`. Values above `20` will be coerced to `20`. |
| `pageToken` | query | string | no | Optional. Returns the SchemaVersion sorted by creation time. The page token will point to the next SchemaVersion. In the REST JSON response the field is `nextPageToken` (`GoogleCloudDocumentaiV1ListSchemaVersionsResponse`); pass its value as `pageToken`. |

### `documentai.projects.locations.schemas.schemaVersions.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name of the SchemaVersion. Format: `projects/{project}/locations/{location}/schemas/{schema}/schemaVersions/{schema_version}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/schemas/{schemasId}/schemaVersions/{schemaVersionsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The update mask to apply to the resource. \*\*Note:\*\* Only the following fields can be updated: - `display_name` - `labels` In the REST URL, send each path in lowerCamelCase: `displayName` (see Notes). |

### `documentai.projects.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/operations/{operationsId}`. |

## Notes

- Generated from the Discovery document(s) v1, v1beta3 of `documentai` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/documentai.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20260929) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/documentai.v1.json, v1beta3 (revision 20260929) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/documentai.v1beta3.json). Resources on this page: operations, projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/documentai/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Deprecated methods (`deprecated: true` in Discovery): `documentai.projects.locations.processors.humanReviewConfig.reviewDocument`. Avoid them in new code.
- Regional endpoints: the Discovery documents (`documentai` v1 revision 20260929, v1beta3 revision 20260929) each list 8 endpoints of the form `https://documentai.LOCATION.rep.googleapis.com/` (Regional Endpoint), for LOCATION in `asia-south1`, `asia-southeast1`, `australia-southeast1`, `eu`, `europe-west2`, `europe-west3`, `northamerica-northeast1`, `us`. The method URLs above use the global host `https://documentai.googleapis.com/`; to send a request through one of these endpoints, replace the host with the endpoint for the resource's location (for example `https://documentai.us.rep.googleapis.com/`) and keep the path.
- Shortened from the Discovery document: the `returnPartialSuccess` description of the `operations.list` methods marked "The generic example `projects/example/locations/-` of the text is omitted" is the common `google.longrunning` text, which says "This can only be `true` when reading across collections. For example, when `parent` is set to `"projects/example/locations/-"`." On those routes the example value does not match the method's `flatPath` (the form of `name` in the table), so it does not fit the route, and neither the Discovery document nor the official docs used here say whether these routes support reading across collections; leave `returnPartialSuccess` unset there unless the product documentation says otherwise (the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise").
- Shortened from the Discovery document: the path variables marked "Shortened from the Discovery description, which gives the resource-name format of another route" have a description whose resource-name format is that of another route of the API; the table omits that format and shows the format from the method's `flatPath`, which is the route that the method's URL takes. The original descriptions are in the Discovery documents under Source.
- Field masks in a REST URL: the descriptions list proto field names in snake_case. In a REST URL the field mask is the JSON form, and the protobuf `field_mask.proto` (tag v33.1, https://github.com/protocolbuffers/protobuf/blob/v33.1/src/google/protobuf/field_mask.proto) says under "JSON Encoding of Field Masks": "In JSON, a field mask is encoded as a single string where paths are separated by a comma. Fields name in each path are converted to/from lower-camel naming conventions.".
- Corrected from the Discovery document: the description of `documentai.projects.locations.processors.updateDataset` is "Updates metadata associated with a dataset. Note that this method requires the `documentai.googleapis.com/datasets.update` permission on the project, which is highly privileged. A user or service account with this permission can create new processors that can interact with any gcs bucket in your project." (the proto comment of `UpdateDataset` in google/cloud/documentai/v1beta3/document_service.proto at googleapis commit `2ebce05` has the same text). IAM permissions are named `service.resource.verb` (https://docs.cloud.google.com/iam/docs/overview), and the Document AI roles and permissions page lists the permission as `documentai.datasets.update` (in `roles/documentai.admin` and `roles/documentai.editor`; see `iam/clouddocumentai.md` in this skill), with no `documentai.googleapis.com/datasets.update`. The sentence that a holder "can create new processors" is left out of the summary: the IAM page does not confirm it, and creating a processor is the separate permission `documentai.processors.create`.
- Source: https://documentai.googleapis.com/$discovery/rest?version=v1, https://documentai.googleapis.com/$discovery/rest?version=v1beta3 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
