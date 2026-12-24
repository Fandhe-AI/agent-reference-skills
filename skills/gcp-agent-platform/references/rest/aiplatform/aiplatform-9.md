---
source:
  - https://aiplatform.googleapis.com/$discovery/rest?version=v1
  - https://aiplatform.googleapis.com/$discovery/rest?version=v1beta1
---

# Agent Platform API REST API (aiplatform) (part 9/13)

## Signature / Usage

Base URL: `https://aiplatform.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line, and a parameter or parameter enum value that not every listed version has is marked with its versions ("Only in ...", "Values only in some versions"; "No enum values in ..." means that the parameter lists no values in those versions); a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and the other parameter details of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `aiplatform.projects.locations.publishers.models.setPublisherModelConfig`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}:setPublisherModelConfig`
- Sets (creates or updates) configs of publisher models. For example, sets the request/response logging config.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudAiplatformV1beta1SetPublisherModelConfigRequest`; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.publishers.models.streamGenerateContent`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+model}:streamGenerateContent`
- Generate content with multimodal inputs with streaming support.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: [`GoogleCloudAiplatformV1GenerateContentRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-7.md#googlecloudaiplatformv1generatecontentrequest), [`GoogleCloudAiplatformV1beta1GenerateContentRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-18.md#googlecloudaiplatformv1beta1generatecontentrequest); Response: [`GoogleCloudAiplatformV1GenerateContentResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-7.md#googlecloudaiplatformv1generatecontentresponse), [`GoogleCloudAiplatformV1beta1GenerateContentResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-18.md#googlecloudaiplatformv1beta1generatecontentresponse)

### `aiplatform.projects.locations.publishers.models.streamRawPredict`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+endpoint}:streamRawPredict`
- Perform a streaming online prediction with an arbitrary HTTP payload.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: [`GoogleCloudAiplatformV1StreamRawPredictRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-12.md#googlecloudaiplatformv1streamrawpredictrequest), [`GoogleCloudAiplatformV1beta1StreamRawPredictRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-24.md#googlecloudaiplatformv1beta1streamrawpredictrequest); Response: `GoogleApiHttpBody`

### `aiplatform.projects.locations.publishers.v1.responses`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+endpoint}/v1/responses`
- Forwards arbitrary HTTP requests for both streaming and non-streaming cases. To use this method, invoke_route_prefix must be set to allow the paths that will be specified in the request.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: `GoogleApiHttpBody`; Response: `GoogleApiHttpBody`

### `aiplatform.projects.locations.publishers.v1.responses.compact`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+endpoint}/v1/responses/compact`
- Forwards arbitrary HTTP requests for both streaming and non-streaming cases. To use this method, invoke_route_prefix must be set to allow the paths that will be specified in the request.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: `GoogleApiHttpBody`; Response: `GoogleApiHttpBody`

### `aiplatform.projects.locations.publishers.v1.responses.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes the response from the endpoint.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `GoogleApiHttpBody`

### `aiplatform.projects.locations.publishers.v1.responses.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the response from the endpoint.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `GoogleApiHttpBody`

### `aiplatform.projects.locations.ragCorpora.create`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}/ragCorpora`
- Creates a RagCorpus.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1RagCorpus` (v1)](../../rest-schemas/aiplatform/aiplatform-10.md#googlecloudaiplatformv1ragcorpus), [`GoogleCloudAiplatformV1beta1RagCorpus` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-21.md#googlecloudaiplatformv1beta1ragcorpus); Response: `GoogleLongrunningOperation`
- Request body fields that not every version has (Discovery documents): `corpusTypeConfig`, `ragEmbeddingModelConfig`, `ragVectorDbConfig` (v1beta1 only). Send only the fields of the version you call. Output-only response field that not every version has (Discovery documents): `ragFilesCount` (v1beta1 only; defined as `Output only` in the v1beta1 schema, so do not send it in a request body).

### `aiplatform.projects.locations.ragCorpora.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a RagCorpus.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.ragCorpora.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets a RagCorpus.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1RagCorpus` (v1)](../../rest-schemas/aiplatform/aiplatform-10.md#googlecloudaiplatformv1ragcorpus), [`GoogleCloudAiplatformV1beta1RagCorpus` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-21.md#googlecloudaiplatformv1beta1ragcorpus)

### `aiplatform.projects.locations.ragCorpora.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+parent}/ragCorpora`
- Lists RagCorpora in a Location.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1ListRagCorporaResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-8.md#googlecloudaiplatformv1listragcorporaresponse), [`GoogleCloudAiplatformV1beta1ListRagCorporaResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-19.md#googlecloudaiplatformv1beta1listragcorporaresponse)

### `aiplatform.projects.locations.ragCorpora.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.ragCorpora.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.ragCorpora.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.ragCorpora.operations.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.projects.locations.ragCorpora.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.ragCorpora.patch`

- Versions: v1, v1beta1
- `PATCH https://aiplatform.googleapis.com/v1/{+name}`
- Updates a RagCorpus.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1RagCorpus` (v1)](../../rest-schemas/aiplatform/aiplatform-10.md#googlecloudaiplatformv1ragcorpus), [`GoogleCloudAiplatformV1beta1RagCorpus` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-21.md#googlecloudaiplatformv1beta1ragcorpus); Response: `GoogleLongrunningOperation`
- Request body fields that not every version has (Discovery documents): `corpusTypeConfig`, `ragEmbeddingModelConfig`, `ragVectorDbConfig` (v1beta1 only). Send only the fields of the version you call. Output-only response field that not every version has (Discovery documents): `ragFilesCount` (v1beta1 only; defined as `Output only` in the v1beta1 schema, so do not send it in a request body).

### `aiplatform.projects.locations.ragCorpora.ragDataSchemas.batchCreate`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+parent}/ragDataSchemas:batchCreate`
- Batch Create one or more RagDataSchemas
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudAiplatformV1beta1BatchCreateRagDataSchemasRequest`; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.ragCorpora.ragDataSchemas.batchDelete`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+parent}/ragDataSchemas:batchDelete`
- Batch Deletes one or more RagDataSchemas
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudAiplatformV1beta1BatchDeleteRagDataSchemasRequest`; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.ragCorpora.ragDataSchemas.create`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+parent}/ragDataSchemas`
- Creates a RagDataSchema.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudAiplatformV1beta1RagDataSchema`; Response: `GoogleCloudAiplatformV1beta1RagDataSchema`

### `aiplatform.projects.locations.ragCorpora.ragDataSchemas.delete`

- Versions: v1beta1
- `DELETE https://aiplatform.googleapis.com/v1beta1/{+name}`
- Deletes a RagDataSchema.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.ragCorpora.ragDataSchemas.get`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}`
- Gets a RagDataSchema.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudAiplatformV1beta1RagDataSchema`

### `aiplatform.projects.locations.ragCorpora.ragDataSchemas.list`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+parent}/ragDataSchemas`
- Lists RagDataSchemas in a Location.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudAiplatformV1beta1ListRagDataSchemasResponse`

### `aiplatform.projects.locations.ragCorpora.ragFiles.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a RagFile.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.ragCorpora.ragFiles.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets a RagFile.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1RagFile` (v1)](../../rest-schemas/aiplatform/aiplatform-10.md#googlecloudaiplatformv1ragfile), [`GoogleCloudAiplatformV1beta1RagFile` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-21.md#googlecloudaiplatformv1beta1ragfile)

### `aiplatform.projects.locations.ragCorpora.ragFiles.import`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}/ragFiles:import`
- Import files from Google Cloud Storage or Google Drive into a RagCorpus.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1ImportRagFilesRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-7.md#googlecloudaiplatformv1importragfilesrequest), [`GoogleCloudAiplatformV1beta1ImportRagFilesRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-18.md#googlecloudaiplatformv1beta1importragfilesrequest); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.ragCorpora.ragFiles.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+parent}/ragFiles`
- Lists RagFiles in a RagCorpus.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1ListRagFilesResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-8.md#googlecloudaiplatformv1listragfilesresponse), [`GoogleCloudAiplatformV1beta1ListRagFilesResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-19.md#googlecloudaiplatformv1beta1listragfilesresponse)

### `aiplatform.projects.locations.ragCorpora.ragFiles.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.ragCorpora.ragFiles.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.ragCorpora.ragFiles.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.ragCorpora.ragFiles.operations.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.projects.locations.ragCorpora.ragFiles.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.ragCorpora.ragFiles.ragMetadata.batchCreate`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+parent}/ragMetadata:batchCreate`
- Batch Create one or more RagMetadatas
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudAiplatformV1beta1BatchCreateRagMetadataRequest`; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.ragCorpora.ragFiles.ragMetadata.batchDelete`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+parent}/ragMetadata:batchDelete`
- Batch Deletes one or more RagMetadata.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudAiplatformV1beta1BatchDeleteRagMetadataRequest`; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.ragCorpora.ragFiles.ragMetadata.create`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+parent}/ragMetadata`
- Creates a RagMetadata.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudAiplatformV1beta1RagMetadata`; Response: `GoogleCloudAiplatformV1beta1RagMetadata`

### `aiplatform.projects.locations.ragCorpora.ragFiles.ragMetadata.delete`

- Versions: v1beta1
- `DELETE https://aiplatform.googleapis.com/v1beta1/{+name}`
- Deletes a RagMetadata.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.ragCorpora.ragFiles.ragMetadata.get`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}`
- Gets a RagMetadata.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudAiplatformV1beta1RagMetadata`

### `aiplatform.projects.locations.ragCorpora.ragFiles.ragMetadata.list`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+parent}/ragMetadata`
- Lists RagMetadata in a RagFile.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudAiplatformV1beta1ListRagMetadataResponse`

### `aiplatform.projects.locations.ragCorpora.ragFiles.ragMetadata.patch`

- Versions: v1beta1
- `PATCH https://aiplatform.googleapis.com/v1beta1/{+name}`
- Updates a RagMetadata.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudAiplatformV1beta1RagMetadata`; Response: `GoogleCloudAiplatformV1beta1RagMetadata`

### `aiplatform.projects.locations.ragEngineConfig.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.ragEngineConfig.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.ragEngineConfig.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.ragEngineConfig.operations.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.projects.locations.ragEngineConfig.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.reasoningEngines.a2a.card`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}`
- Get request for reasoning engine instance via the A2A get protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: a JSON object (no named type in the Discovery document)

### `aiplatform.projects.locations.reasoningEngines.a2a.extendedAgentCard`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}`
- Get request for reasoning engine instance via the A2A get protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: a JSON object (no named type in the Discovery document)

### `aiplatform.projects.locations.reasoningEngines.a2a.message.send`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}:send`
- Send post request for reasoning engine instance via the A2A post protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: a JSON object (no named type in the Discovery document); Response: a JSON object (no named type in the Discovery document)

### `aiplatform.projects.locations.reasoningEngines.a2a.message.stream`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}:stream`
- Streams queries using a reasoning engine instance via the A2A streaming protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: a JSON object (no named type in the Discovery document); Response: `GoogleApiHttpBody`

### `aiplatform.projects.locations.reasoningEngines.a2a.tasks`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}`
- Get request for reasoning engine instance via the A2A get protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: a JSON object (no named type in the Discovery document)

### `aiplatform.projects.locations.reasoningEngines.a2a.tasks.a2aGetReasoningEngine`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}`
- Get request for reasoning engine instance via the A2A get protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: a JSON object (no named type in the Discovery document)

### `aiplatform.projects.locations.reasoningEngines.a2a.tasks.cancel`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}:cancel`
- Send post request for reasoning engine instance via the A2A post protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: a JSON object (no named type in the Discovery document); Response: a JSON object (no named type in the Discovery document)

### `aiplatform.projects.locations.reasoningEngines.a2a.tasks.pushNotificationConfigs`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}`
- Get request for reasoning engine instance via the A2A get protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: a JSON object (no named type in the Discovery document)

### `aiplatform.projects.locations.reasoningEngines.a2a.tasks.pushNotificationConfigs.a2aGetReasoningEngine`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}`
- Get request for reasoning engine instance via the A2A get protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: a JSON object (no named type in the Discovery document)

### `aiplatform.projects.locations.reasoningEngines.a2a.tasks.subscribe`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}:subscribe`
- Stream get request for reasoning engine instance via the A2A stream get protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleApiHttpBody`

### `aiplatform.projects.locations.reasoningEngines.a2a.v1.card`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}`
- Get request for reasoning engine instance via the A2A get protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: a JSON object (no named type in the Discovery document)

### `aiplatform.projects.locations.reasoningEngines.a2a.v1.extendedAgentCard`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}`
- Get request for reasoning engine instance via the A2A get protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: a JSON object (no named type in the Discovery document)

### `aiplatform.projects.locations.reasoningEngines.a2a.v1.message.send`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}:send`
- Send post request for reasoning engine instance via the A2A post protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: a JSON object (no named type in the Discovery document); Response: a JSON object (no named type in the Discovery document)

### `aiplatform.projects.locations.reasoningEngines.a2a.v1.message.stream`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}:stream`
- Streams queries using a reasoning engine instance via the A2A streaming protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: a JSON object (no named type in the Discovery document); Response: `GoogleApiHttpBody`

### `aiplatform.projects.locations.reasoningEngines.a2a.v1.tasks`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}`
- Get request for reasoning engine instance via the A2A get protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: a JSON object (no named type in the Discovery document)

### `aiplatform.projects.locations.reasoningEngines.a2a.v1.tasks.a2aGetReasoningEngine`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}`
- Get request for reasoning engine instance via the A2A get protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: a JSON object (no named type in the Discovery document)

### `aiplatform.projects.locations.reasoningEngines.a2a.v1.tasks.cancel`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}:cancel`
- Send post request for reasoning engine instance via the A2A post protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: a JSON object (no named type in the Discovery document); Response: a JSON object (no named type in the Discovery document)

### `aiplatform.projects.locations.reasoningEngines.a2a.v1.tasks.pushNotificationConfigs`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}`
- Get request for reasoning engine instance via the A2A get protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: a JSON object (no named type in the Discovery document)

### `aiplatform.projects.locations.reasoningEngines.a2a.v1.tasks.pushNotificationConfigs.a2aGetReasoningEngine`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}`
- Get request for reasoning engine instance via the A2A get protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: a JSON object (no named type in the Discovery document)

### `aiplatform.projects.locations.reasoningEngines.a2a.v1.tasks.subscribe`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}:subscribe`
- Stream get request for reasoning engine instance via the A2A stream get protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleApiHttpBody`

### `aiplatform.projects.locations.reasoningEngines.a2aTasks.appendEvents`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}:appendEvents`
- Appends TaskEvents to an A2aTask.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudAiplatformV1beta1AppendA2aTaskEventsRequest`; Response: `GoogleCloudAiplatformV1beta1AppendA2aTaskEventsResponse`

### `aiplatform.projects.locations.reasoningEngines.a2aTasks.create`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+parent}/a2aTasks`
- Creates an A2aTask.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudAiplatformV1beta1A2aTask`; Response: `GoogleCloudAiplatformV1beta1A2aTask`

### `aiplatform.projects.locations.reasoningEngines.a2aTasks.delete`

- Versions: v1beta1
- `DELETE https://aiplatform.googleapis.com/v1beta1/{+name}`
- Deletes an A2aTask.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.reasoningEngines.a2aTasks.events.list`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+parent}/events`
- Lists TaskEvents for an A2aTask.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudAiplatformV1beta1ListA2aTaskEventsResponse`

### `aiplatform.projects.locations.reasoningEngines.a2aTasks.get`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}`
- Gets an A2aTask.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudAiplatformV1beta1A2aTask`

### `aiplatform.projects.locations.reasoningEngines.a2aTasks.list`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+parent}/a2aTasks`
- Lists A2aTasks for a ReasoningEngine.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudAiplatformV1beta1ListA2aTasksResponse`

### `aiplatform.projects.locations.reasoningEngines.asyncQuery`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:asyncQuery`
- Async query using a reasoning engine.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1AsyncQueryReasoningEngineRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-4.md#googlecloudaiplatformv1asyncqueryreasoningenginerequest), [`GoogleCloudAiplatformV1beta1AsyncQueryReasoningEngineRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-14.md#googlecloudaiplatformv1beta1asyncqueryreasoningenginerequest); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.reasoningEngines.cancelAsyncQuery`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancelAsyncQuery`
- Cancels an AsyncQueryReasoningEngine operation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1CancelAsyncQueryReasoningEngineRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-4.md#googlecloudaiplatformv1cancelasyncqueryreasoningenginerequest), [`GoogleCloudAiplatformV1beta1CancelAsyncQueryReasoningEngineRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-15.md#googlecloudaiplatformv1beta1cancelasyncqueryreasoningenginerequest); Response: [`GoogleCloudAiplatformV1CancelAsyncQueryReasoningEngineResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-4.md#googlecloudaiplatformv1cancelasyncqueryreasoningengineresponse), [`GoogleCloudAiplatformV1beta1CancelAsyncQueryReasoningEngineResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-15.md#googlecloudaiplatformv1beta1cancelasyncqueryreasoningengineresponse)

### `aiplatform.projects.locations.reasoningEngines.create`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}/reasoningEngines`
- Creates a reasoning engine.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1ReasoningEngine` (v1)](../../rest-schemas/aiplatform/aiplatform-10.md#googlecloudaiplatformv1reasoningengine), [`GoogleCloudAiplatformV1beta1ReasoningEngine` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-22.md#googlecloudaiplatformv1beta1reasoningengine); Response: `GoogleLongrunningOperation`
- Request body fields that not every version has (Discovery documents): `revisionGarbageCollectionStrategy`, `trafficConfig` (v1beta1 only). Send only the fields of the version you call.

### `aiplatform.projects.locations.reasoningEngines.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a reasoning engine.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.reasoningEngines.examples.operations.cancel`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.reasoningEngines.examples.operations.delete`

- Versions: v1beta1
- `DELETE https://aiplatform.googleapis.com/v1beta1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.reasoningEngines.examples.operations.get`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.reasoningEngines.examples.operations.wait`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.reasoningEngines.executeCode`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:executeCode`
- Executes code statelessly.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1ExecuteCodeRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-6.md#googlecloudaiplatformv1executecoderequest), [`GoogleCloudAiplatformV1beta1ExecuteCodeRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-16.md#googlecloudaiplatformv1beta1executecoderequest); Response: [`GoogleCloudAiplatformV1ExecuteCodeResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-6.md#googlecloudaiplatformv1executecoderesponse), [`GoogleCloudAiplatformV1beta1ExecuteCodeResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-16.md#googlecloudaiplatformv1beta1executecoderesponse)

### `aiplatform.projects.locations.reasoningEngines.feedbackEntries.create`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+parent}/feedbackEntries`
- Creates a new FeedbackEntry.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudAiplatformV1beta1FeedbackEntry`; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.reasoningEngines.feedbackEntries.delete`

- Versions: v1beta1
- `DELETE https://aiplatform.googleapis.com/v1beta1/{+name}`
- Deletes a FeedbackEntry and its associated FeedbackContext.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.reasoningEngines.feedbackEntries.get`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}`
- Retrieves a single FeedbackEntry by its resource name.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudAiplatformV1beta1FeedbackEntry`

### `aiplatform.projects.locations.reasoningEngines.feedbackEntries.getFeedbackContext`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}`
- Retrieves the FeedbackContext associated with a FeedbackEntry.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudAiplatformV1beta1FeedbackContext`

### `aiplatform.projects.locations.reasoningEngines.feedbackEntries.list`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+parent}/feedbackEntries`
- Lists FeedbackEntries in a ReasoningEngine.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudAiplatformV1beta1ListFeedbackEntriesResponse`

### `aiplatform.projects.locations.reasoningEngines.feedbackEntries.operations.cancel`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.reasoningEngines.feedbackEntries.operations.delete`

- Versions: v1beta1
- `DELETE https://aiplatform.googleapis.com/v1beta1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.reasoningEngines.feedbackEntries.operations.get`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.reasoningEngines.feedbackEntries.operations.list`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.projects.locations.reasoningEngines.feedbackEntries.operations.wait`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.reasoningEngines.feedbackEntries.patch`

- Versions: v1beta1
- `PATCH https://aiplatform.googleapis.com/v1beta1/{+name}`
- Updates an existing FeedbackEntry. Only the fields specified in update_mask are modified. If the mask is empty, all mutable fields are replaced with the values supplied in the request.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudAiplatformV1beta1FeedbackEntry`; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.reasoningEngines.feedbackEntries.updateFeedbackContext`

- Versions: v1beta1
- `PATCH https://aiplatform.googleapis.com/v1beta1/{+name}`
- Updates the FeedbackContext associated with a FeedbackEntry. Only the fields specified in update_mask are modified. If the mask is empty, all mutable fields are replaced with the values supplied in the request.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudAiplatformV1beta1FeedbackContext`; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.reasoningEngines.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets a reasoning engine.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1ReasoningEngine` (v1)](../../rest-schemas/aiplatform/aiplatform-10.md#googlecloudaiplatformv1reasoningengine), [`GoogleCloudAiplatformV1beta1ReasoningEngine` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-22.md#googlecloudaiplatformv1beta1reasoningengine)

### `aiplatform.projects.locations.reasoningEngines.getIamPolicy`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleIamV1Policy`

### `aiplatform.projects.locations.reasoningEngines.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+parent}/reasoningEngines`
- Lists reasoning engines in a location.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1ListReasoningEnginesResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-8.md#googlecloudaiplatformv1listreasoningenginesresponse), [`GoogleCloudAiplatformV1beta1ListReasoningEnginesResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-19.md#googlecloudaiplatformv1beta1listreasoningenginesresponse)

### `aiplatform.projects.locations.reasoningEngines.memories.create`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}/memories`
- Create a Memory.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1Memory` (v1)](../../rest-schemas/aiplatform/aiplatform-8.md#googlecloudaiplatformv1memory), [`GoogleCloudAiplatformV1beta1Memory` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-19.md#googlecloudaiplatformv1beta1memory); Response: `GoogleLongrunningOperation`
- Request body fields that not every version has (Discovery documents): `memoryType`, `structuredContent` (v1beta1 only). Send only the fields of the version you call.

### `aiplatform.projects.locations.reasoningEngines.memories.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Delete a Memory.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.reasoningEngines.memories.generate`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}/memories:generate`
- Generate memories.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1GenerateMemoriesRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-7.md#googlecloudaiplatformv1generatememoriesrequest), [`GoogleCloudAiplatformV1beta1GenerateMemoriesRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-18.md#googlecloudaiplatformv1beta1generatememoriesrequest); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.reasoningEngines.memories.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Get a Memory.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1Memory` (v1)](../../rest-schemas/aiplatform/aiplatform-8.md#googlecloudaiplatformv1memory), [`GoogleCloudAiplatformV1beta1Memory` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-19.md#googlecloudaiplatformv1beta1memory)

### `aiplatform.projects.locations.reasoningEngines.memories.ingestEvents`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}/memories:ingestEvents`
- Ingests events for a Memory Bank.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1IngestEventsRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-7.md#googlecloudaiplatformv1ingesteventsrequest), [`GoogleCloudAiplatformV1beta1IngestEventsRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-18.md#googlecloudaiplatformv1beta1ingesteventsrequest); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.reasoningEngines.memories.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+parent}/memories`
- List Memories.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1ListMemoriesResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-8.md#googlecloudaiplatformv1listmemoriesresponse), [`GoogleCloudAiplatformV1beta1ListMemoriesResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-19.md#googlecloudaiplatformv1beta1listmemoriesresponse)

### `aiplatform.projects.locations.reasoningEngines.memories.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.reasoningEngines.memories.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.reasoningEngines.memories.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.reasoningEngines.memories.operations.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.projects.locations.reasoningEngines.memories.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.reasoningEngines.memories.patch`

- Versions: v1, v1beta1
- `PATCH https://aiplatform.googleapis.com/v1/{+name}`
- Update a Memory.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1Memory` (v1)](../../rest-schemas/aiplatform/aiplatform-8.md#googlecloudaiplatformv1memory), [`GoogleCloudAiplatformV1beta1Memory` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-19.md#googlecloudaiplatformv1beta1memory); Response: `GoogleLongrunningOperation`
- Request body fields that not every version has (Discovery documents): `memoryType`, `structuredContent` (v1beta1 only). Send only the fields of the version you call.

### `aiplatform.projects.locations.reasoningEngines.memories.purge`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}/memories:purge`
- Purge memories.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1PurgeMemoriesRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-9.md#googlecloudaiplatformv1purgememoriesrequest), [`GoogleCloudAiplatformV1beta1PurgeMemoriesRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-21.md#googlecloudaiplatformv1beta1purgememoriesrequest); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.reasoningEngines.memories.retrieve`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}/memories:retrieve`
- Retrieve memories.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1RetrieveMemoriesRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-10.md#googlecloudaiplatformv1retrievememoriesrequest), [`GoogleCloudAiplatformV1beta1RetrieveMemoriesRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-22.md#googlecloudaiplatformv1beta1retrievememoriesrequest); Response: [`GoogleCloudAiplatformV1RetrieveMemoriesResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-10.md#googlecloudaiplatformv1retrievememoriesresponse), [`GoogleCloudAiplatformV1beta1RetrieveMemoriesResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-22.md#googlecloudaiplatformv1beta1retrievememoriesresponse)

### `aiplatform.projects.locations.reasoningEngines.memories.retrieveProfiles`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+parent}/memories:retrieveProfiles`
- Retrieves profiles.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudAiplatformV1beta1RetrieveProfilesRequest`; Response: `GoogleCloudAiplatformV1beta1RetrieveProfilesResponse`

### `aiplatform.projects.locations.reasoningEngines.memories.revisions.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Get a Memory Revision.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1MemoryRevision` (v1)](../../rest-schemas/aiplatform/aiplatform-8.md#googlecloudaiplatformv1memoryrevision), [`GoogleCloudAiplatformV1beta1MemoryRevision` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-19.md#googlecloudaiplatformv1beta1memoryrevision)

### `aiplatform.projects.locations.reasoningEngines.memories.revisions.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+parent}/revisions`
- List Memory Revisions for a Memory.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1ListMemoryRevisionsResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-8.md#googlecloudaiplatformv1listmemoryrevisionsresponse), [`GoogleCloudAiplatformV1beta1ListMemoryRevisionsResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-19.md#googlecloudaiplatformv1beta1listmemoryrevisionsresponse)

### `aiplatform.projects.locations.reasoningEngines.memories.rollback`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:rollback`
- Rollback Memory to a specific revision.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1RollbackMemoryRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-10.md#googlecloudaiplatformv1rollbackmemoryrequest), [`GoogleCloudAiplatformV1beta1RollbackMemoryRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-22.md#googlecloudaiplatformv1beta1rollbackmemoryrequest); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.reasoningEngines.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.reasoningEngines.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.reasoningEngines.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.reasoningEngines.operations.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.projects.locations.reasoningEngines.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.reasoningEngines.patch`

- Versions: v1, v1beta1
- `PATCH https://aiplatform.googleapis.com/v1/{+name}`
- Updates a reasoning engine.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1ReasoningEngine` (v1)](../../rest-schemas/aiplatform/aiplatform-10.md#googlecloudaiplatformv1reasoningengine), [`GoogleCloudAiplatformV1beta1ReasoningEngine` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-22.md#googlecloudaiplatformv1beta1reasoningengine); Response: `GoogleLongrunningOperation`
- Request body fields that not every version has (Discovery documents): `revisionGarbageCollectionStrategy`, `trafficConfig` (v1beta1 only). Send only the fields of the version you call.

### `aiplatform.projects.locations.reasoningEngines.query`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:query`
- Queries using a reasoning engine.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1QueryReasoningEngineRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-10.md#googlecloudaiplatformv1queryreasoningenginerequest), [`GoogleCloudAiplatformV1beta1QueryReasoningEngineRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-21.md#googlecloudaiplatformv1beta1queryreasoningenginerequest); Response: [`GoogleCloudAiplatformV1QueryReasoningEngineResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-10.md#googlecloudaiplatformv1queryreasoningengineresponse), [`GoogleCloudAiplatformV1beta1QueryReasoningEngineResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-21.md#googlecloudaiplatformv1beta1queryreasoningengineresponse)

### `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.card`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}`
- Get request for reasoning engine instance via the A2A get protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: a JSON object (no named type in the Discovery document)

### `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.extendedAgentCard`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}`
- Get request for reasoning engine instance via the A2A get protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: a JSON object (no named type in the Discovery document)

### `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.message.send`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}:send`
- Send post request for reasoning engine instance via the A2A post protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: a JSON object (no named type in the Discovery document); Response: a JSON object (no named type in the Discovery document)

### `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.message.stream`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}:stream`
- Streams queries using a reasoning engine instance via the A2A streaming protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: a JSON object (no named type in the Discovery document); Response: `GoogleApiHttpBody`

### `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.tasks`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}`
- Get request for reasoning engine instance via the A2A get protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: a JSON object (no named type in the Discovery document)

### `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.tasks.a2aGetReasoningEngine`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}`
- Get request for reasoning engine instance via the A2A get protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: a JSON object (no named type in the Discovery document)

### Example request

Generated from the Discovery entry of `aiplatform.projects.locations.publishers.v1.responses.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/projects/PROJECT/locations/LOCATION/publishers/PUBLISHER/v1/responses/RESPONSE HTTP/1.1
Host: aiplatform.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `aiplatform.projects.locations.publishers.models.setPublisherModelConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the publisher model, in the format of `projects/{project}/locations/{location}/publishers/{publisher}/models/{model}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/publishers/{publishersId}/models/{modelsId}`. |

### `aiplatform.projects.locations.publishers.models.streamGenerateContent` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `model` | path | string | yes | Required. The fully qualified name of the publisher model or tuned model endpoint to use. Publisher model format: `projects/{project}/locations/{location}/publishers/*/models/*` Tuned model endpoint format: `projects/{project}/locations/{location}/endpoints/{endpoint}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/publishers/{publishersId}/models/{modelsId}`. In the text, `projects/{project}/locations/{location}/endpoints/{endpoint}` (route of `aiplatform.projects.locations.endpoints.streamGenerateContent`) names another route, not this method (see Notes). |

### `aiplatform.projects.locations.publishers.models.streamRawPredict` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `endpoint` | path | string | yes | Required. The name of the Endpoint requested to serve the prediction. Format: `projects/{project}/locations/{location}/endpoints/{endpoint}` or `projects/{project}/locations/{location}/publishers/{publisher}/models/{model}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/publishers/{publishersId}/models/{modelsId}`. In the text, `projects/{project}/locations/{location}/endpoints/{endpoint}` (route of `aiplatform.projects.locations.endpoints.streamRawPredict`) names another route, not this method (see Notes). |

### `aiplatform.projects.locations.publishers.v1.responses` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `endpoint` | path | string | yes | Required. The name of the Endpoint requested to serve the prediction. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/publishers/{publishersId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `deployedModelId` | query | string | no | ID of the DeployedModel that serves the invoke request. |

### `aiplatform.projects.locations.publishers.v1.responses.compact` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `endpoint` | path | string | yes | Required. The name of the Endpoint requested to serve the prediction. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/publishers/{publishersId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `deployedModelId` | query | string | no | ID of the DeployedModel that serves the invoke request. |

### `aiplatform.projects.locations.publishers.v1.responses.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the Response resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/publishers/{publishersId}/v1/responses/{responsesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `aiplatform.projects.locations.publishers.v1.responses.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the Response resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/publishers/{publishersId}/v1/responses/{responsesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `aiplatform.projects.locations.ragCorpora.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Location to create the RagCorpus in. Format: `projects/{project}/locations/{location}` |

### `aiplatform.projects.locations.ragCorpora.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the RagCorpus resource to be deleted. Format: `projects/{project}/locations/{location}/ragCorpora/{rag_corpus}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/ragCorpora/{ragCorporaId}`. |
| `force` | query | boolean | no | Optional. If set to true, any RagFiles in this RagCorpus will also be deleted. Otherwise, the request will only work if the RagCorpus has no RagFiles. |
| `forceDelete` | query | boolean | no | Optional. If set to true, any errors generated by external vector database during the deletion will be ignored. The default value is false. Only in v1beta1 (not in v1). |

### `aiplatform.projects.locations.ragCorpora.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the RagCorpus resource. Format: `projects/{project}/locations/{location}/ragCorpora/{rag_corpus}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/ragCorpora/{ragCorporaId}`. |

### `aiplatform.projects.locations.ragCorpora.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Location from which to list the RagCorpora. Format: `projects/{project}/locations/{location}` |
| `pageSize` | query | integer (int32) | no | Optional. The standard list page size. The maximum value is 100. If not specified, a default value of 100 will be used. |
| `pageToken` | query | string | no | Optional. The standard list page token. Typically obtained via ListRagCorporaResponse.next_page_token of the previous VertexRagDataService.ListRagCorpora call. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1ListRagCorporaResponse`); pass its value as `pageToken`. |

### `aiplatform.projects.locations.ragCorpora.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/ragCorpora/{ragCorporaId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.ragCorpora.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/ragCorpora/{ragCorporaId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.ragCorpora.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/ragCorpora/{ragCorporaId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.ragCorpora.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/ragCorpora/{ragCorporaId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.projects.locations.ragCorpora.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/ragCorpora/{ragCorporaId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.projects.locations.ragCorpora.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. The resource name of the RagCorpus. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/ragCorpora/{ragCorporaId}`. |

### `aiplatform.projects.locations.ragCorpora.ragDataSchemas.batchCreate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the RagCorpus to create the RagDataSchemas in. Format: `projects/{project}/locations/{location}/ragCorpora/{rag_corpus}` |

### `aiplatform.projects.locations.ragCorpora.ragDataSchemas.batchDelete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the RagCorpus from which to delete the RagDataSchemas. Format: `projects/{project}/locations/{location}/ragCorpora/{rag_corpus}` |

### `aiplatform.projects.locations.ragCorpora.ragDataSchemas.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the RagCorpus to create the RagDataSchema in. Format: `projects/{project}/locations/{location}/ragCorpora/{rag_corpus}` |
| `ragDataSchemaId` | query | string | no | Optional. The ID to use for the RagDataSchema, which will become the final component of the RagDataSchema's resource name if the user chooses to specify. Otherwise, RagDataSchema id will be generated by system. This value should be up to 63 characters, and valid characters are /a-z-/. The first character must be a letter, the last could be a letter or a number. |

### `aiplatform.projects.locations.ragCorpora.ragDataSchemas.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the RagDataSchema resource to be deleted. Format: `projects/{project}/locations/{location}/ragCorpora/{rag_corpus}/ragDataSchemas/{rag_data_schema}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/ragCorpora/{ragCorporaId}/ragDataSchemas/{ragDataSchemasId}`. |

### `aiplatform.projects.locations.ragCorpora.ragDataSchemas.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the RagDataSchema resource. Format: `projects/{project}/locations/{location}/ragCorpora/{rag_corpus}/ragDataSchemas/{rag_data_schema}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/ragCorpora/{ragCorporaId}/ragDataSchemas/{ragDataSchemasId}`. |

### `aiplatform.projects.locations.ragCorpora.ragDataSchemas.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the RagCorpus from which to list the RagDataSchemas. Format: `projects/{project}/locations/{location}/ragCorpora/{rag_corpus}` |
| `pageSize` | query | integer (int32) | no | Optional. The standard list page size. The maximum value is 100. If not specified, a default value of 100 will be used. |
| `pageToken` | query | string | no | Optional. The standard list page token. Typically obtained via ListRagDataSchemasResponse.next_page_token of the previous VertexRagDataService.ListRagDataSchemas call. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1beta1ListRagDataSchemasResponse`); pass its value as `pageToken`. |

### `aiplatform.projects.locations.ragCorpora.ragFiles.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the RagFile resource to be deleted. Format: `projects/{project}/locations/{location}/ragCorpora/{rag_corpus}/ragFiles/{rag_file}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/ragCorpora/{ragCorporaId}/ragFiles/{ragFilesId}`. |
| `forceDelete` | query | boolean | no | Optional. If set to true, any errors generated by external vector database during the deletion will be ignored. The default value is false. |

### `aiplatform.projects.locations.ragCorpora.ragFiles.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the RagFile resource. Format: `projects/{project}/locations/{location}/ragCorpora/{rag_corpus}/ragFiles/{rag_file}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/ragCorpora/{ragCorporaId}/ragFiles/{ragFilesId}`. |

### `aiplatform.projects.locations.ragCorpora.ragFiles.import` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the RagCorpus resource into which to import files. Format: `projects/{project}/locations/{location}/ragCorpora/{rag_corpus}` |

### `aiplatform.projects.locations.ragCorpora.ragFiles.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the RagCorpus from which to list the RagFiles. Format: `projects/{project}/locations/{location}/ragCorpora/{rag_corpus}` |
| `pageSize` | query | integer (int32) | no | Optional. The standard list page size. The maximum value is 100. If not specified, a default value of 100 will be used. |
| `pageToken` | query | string | no | Optional. The standard list page token. Typically obtained via ListRagFilesResponse.next_page_token of the previous VertexRagDataService.ListRagFiles call. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1ListRagFilesResponse`); pass its value as `pageToken`. |

### `aiplatform.projects.locations.ragCorpora.ragFiles.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/ragCorpora/{ragCorporaId}/ragFiles/{ragFilesId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.ragCorpora.ragFiles.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/ragCorpora/{ragCorporaId}/ragFiles/{ragFilesId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.ragCorpora.ragFiles.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/ragCorpora/{ragCorporaId}/ragFiles/{ragFilesId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.ragCorpora.ragFiles.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/ragCorpora/{ragCorporaId}/ragFiles/{ragFilesId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.projects.locations.ragCorpora.ragFiles.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/ragCorpora/{ragCorporaId}/ragFiles/{ragFilesId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.projects.locations.ragCorpora.ragFiles.ragMetadata.batchCreate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource where the RagMetadata will be created. Format: `projects/{project_number}/locations/{location_id}/ragCorpora/{rag_corpus}/ragFiles/{rag_file}` |

### `aiplatform.projects.locations.ragCorpora.ragFiles.ragMetadata.batchDelete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the RagFile from which to delete the RagMetadata. Format: `projects/{project}/locations/{location}/ragCorpora/{rag_corpus}/ragFiles/{rag_file}` |

### `aiplatform.projects.locations.ragCorpora.ragFiles.ragMetadata.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource where this metadata will be created. Format: `projects/{project_number}/locations/{location_id}/ragCorpora/{rag_corpus}/ragFiles/{rag_file}` |
| `ragMetadataId` | query | string | no | Optional. The ID to use for the metadata, which will become the final component of the metadata's resource name if the user chooses to specify. Otherwise, metadata id will be generated by system. This value should be up to 63 characters, and valid characters are /a-z-/. The first character must be a letter, the last could be a letter or a number. |

### `aiplatform.projects.locations.ragCorpora.ragFiles.ragMetadata.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the RagMetadata resource to be deleted. Format: `projects/{project}/locations/{location}/ragCorpora/{rag_corpus}/ragFiles/{rag_file}/ragMetadata/{rag_metadata}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/ragCorpora/{ragCorporaId}/ragFiles/{ragFilesId}/ragMetadata/{ragMetadataId}`. |

### `aiplatform.projects.locations.ragCorpora.ragFiles.ragMetadata.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the RagMetadata resource. Format: `projects/{project}/locations/{location}/ragCorpora/{rag_corpus}/ragFiles/{rag_file}/ragMetadata/{rag_metadata}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/ragCorpora/{ragCorporaId}/ragFiles/{ragFilesId}/ragMetadata/{ragMetadataId}`. |

### `aiplatform.projects.locations.ragCorpora.ragFiles.ragMetadata.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the RagFile from which to list the RagMetadata. Format: `projects/{project}/locations/{location}/ragCorpora/{rag_corpus}/ragFiles/{rag_file}` |
| `pageSize` | query | integer (int32) | no | Optional. The standard list page size. The maximum value is 100. If not specified, a default value of 100 will be used. |
| `pageToken` | query | string | no | Optional. The standard list page token. Typically obtained via ListRagMetadataResponse.next_page_token of the previous VertexRagDataService.ListRagMetadata call. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1beta1ListRagMetadataResponse`); pass its value as `pageToken`. |

### `aiplatform.projects.locations.ragCorpora.ragFiles.ragMetadata.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Resource name of the RagMetadata. Format: `projects/{project}/locations/{location}/ragCorpora/{rag_corpus}/ragFiles/{rag_file}/ragMetadata/{rag_metadata}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/ragCorpora/{ragCorporaId}/ragFiles/{ragFilesId}/ragMetadata/{ragMetadataId}`. |

### `aiplatform.projects.locations.ragEngineConfig.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/ragEngineConfig/operations/{operationsId}`. |

### `aiplatform.projects.locations.ragEngineConfig.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/ragEngineConfig/operations/{operationsId}`. |

### `aiplatform.projects.locations.ragEngineConfig.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/ragEngineConfig/operations/{operationsId}`. |

### `aiplatform.projects.locations.ragEngineConfig.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/ragEngineConfig`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.projects.locations.ragEngineConfig.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/ragEngineConfig/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.projects.locations.reasoningEngines.a2a.card` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}`. |
| `a2aEndpoint` | path | string | yes | Required. The http endpoint extracted from the URL path. i.e. `v1/tasks/123` |
| `historyLength` | query | string | no | Optional. The optional query parameter for the getTask endpoint. Mapped from "?history_length=". This indicates how many turns of history to return. If not set, the default value is 0, which means all the history will be returned. |

### `aiplatform.projects.locations.reasoningEngines.a2a.extendedAgentCard` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}`. |
| `a2aEndpoint` | path | string | yes | Required. The http endpoint extracted from the URL path. i.e. `v1/tasks/123` |
| `historyLength` | query | string | no | Optional. The optional query parameter for the getTask endpoint. Mapped from "?history_length=". This indicates how many turns of history to return. If not set, the default value is 0, which means all the history will be returned. |

### `aiplatform.projects.locations.reasoningEngines.a2a.message.send` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}`. |
| `a2aEndpoint` | path | string | yes | Required. The a2a endpoint path, captured from the URL. e.g., v1/message:send |

### `aiplatform.projects.locations.reasoningEngines.a2a.message.stream` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}`. |
| `a2aEndpoint` | path | string | yes | Required. The http endpoint extracted from the URL path. e.g., v1/message:stream. |

### `aiplatform.projects.locations.reasoningEngines.a2a.tasks` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}`. |
| `a2aEndpoint` | path | string | yes | Required. The http endpoint extracted from the URL path. i.e. `v1/tasks/123` |
| `historyLength` | query | string | no | Optional. The optional query parameter for the getTask endpoint. Mapped from "?history_length=". This indicates how many turns of history to return. If not set, the default value is 0, which means all the history will be returned. |

### `aiplatform.projects.locations.reasoningEngines.a2a.tasks.a2aGetReasoningEngine` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}`. |
| `a2aEndpoint` | path | string | yes | Required. The http endpoint extracted from the URL path. i.e. `v1/tasks/123`. Format for this method (from its `flatPath`): `tasks/{tasksId}`. |
| `historyLength` | query | string | no | Optional. The optional query parameter for the getTask endpoint. Mapped from "?history_length=". This indicates how many turns of history to return. If not set, the default value is 0, which means all the history will be returned. |

### `aiplatform.projects.locations.reasoningEngines.a2a.tasks.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}`. |
| `a2aEndpoint` | path | string | yes | Required. The a2a endpoint path, captured from the URL. e.g., v1/message:send. Format for this method (from its `flatPath`): `tasks/{tasksId}`. |

### `aiplatform.projects.locations.reasoningEngines.a2a.tasks.pushNotificationConfigs` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}`. |
| `a2aEndpoint` | path | string | yes | Required. The http endpoint extracted from the URL path. i.e. `v1/tasks/123`. Format for this method (from its `flatPath`): `tasks/{tasksId}/pushNotificationConfigs`. |
| `historyLength` | query | string | no | Optional. The optional query parameter for the getTask endpoint. Mapped from "?history_length=". This indicates how many turns of history to return. If not set, the default value is 0, which means all the history will be returned. |

### `aiplatform.projects.locations.reasoningEngines.a2a.tasks.pushNotificationConfigs.a2aGetReasoningEngine` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}`. |
| `a2aEndpoint` | path | string | yes | Required. The http endpoint extracted from the URL path. i.e. `v1/tasks/123`. Format for this method (from its `flatPath`): `tasks/{tasksId}/pushNotificationConfigs/{pushNotificationConfigsId}`. |
| `historyLength` | query | string | no | Optional. The optional query parameter for the getTask endpoint. Mapped from "?history_length=". This indicates how many turns of history to return. If not set, the default value is 0, which means all the history will be returned. |

### `aiplatform.projects.locations.reasoningEngines.a2a.tasks.subscribe` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}`. |
| `a2aEndpoint` | path | string | yes | Required. The http endpoint extracted from the URL path. i.e. `v1/tasks/123:subscribe`. Format for this method (from its `flatPath`): `tasks/{tasksId}`. |

### `aiplatform.projects.locations.reasoningEngines.a2a.v1.card` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}`. |
| `a2aEndpoint` | path | string | yes | Required. The http endpoint extracted from the URL path. i.e. `v1/tasks/123` |
| `historyLength` | query | string | no | Optional. The optional query parameter for the getTask endpoint. Mapped from "?history_length=". This indicates how many turns of history to return. If not set, the default value is 0, which means all the history will be returned. |

### `aiplatform.projects.locations.reasoningEngines.a2a.v1.extendedAgentCard` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}`. |
| `a2aEndpoint` | path | string | yes | Required. The http endpoint extracted from the URL path. i.e. `v1/tasks/123` |
| `historyLength` | query | string | no | Optional. The optional query parameter for the getTask endpoint. Mapped from "?history_length=". This indicates how many turns of history to return. If not set, the default value is 0, which means all the history will be returned. |

### `aiplatform.projects.locations.reasoningEngines.a2a.v1.message.send` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}`. |
| `a2aEndpoint` | path | string | yes | Required. The a2a endpoint path, captured from the URL. e.g., v1/message:send |

### `aiplatform.projects.locations.reasoningEngines.a2a.v1.message.stream` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}`. |
| `a2aEndpoint` | path | string | yes | Required. The http endpoint extracted from the URL path. e.g., v1/message:stream. |

### `aiplatform.projects.locations.reasoningEngines.a2a.v1.tasks` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}`. |
| `a2aEndpoint` | path | string | yes | Required. The http endpoint extracted from the URL path. i.e. `v1/tasks/123` |
| `historyLength` | query | string | no | Optional. The optional query parameter for the getTask endpoint. Mapped from "?history_length=". This indicates how many turns of history to return. If not set, the default value is 0, which means all the history will be returned. |

### `aiplatform.projects.locations.reasoningEngines.a2a.v1.tasks.a2aGetReasoningEngine` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}`. |
| `a2aEndpoint` | path | string | yes | Required. The http endpoint extracted from the URL path. i.e. `v1/tasks/123`. Format for this method (from its `flatPath`): `v1/tasks/{tasksId}`. |
| `historyLength` | query | string | no | Optional. The optional query parameter for the getTask endpoint. Mapped from "?history_length=". This indicates how many turns of history to return. If not set, the default value is 0, which means all the history will be returned. |

### `aiplatform.projects.locations.reasoningEngines.a2a.v1.tasks.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}`. |
| `a2aEndpoint` | path | string | yes | Required. The a2a endpoint path, captured from the URL. e.g., v1/message:send. Format for this method (from its `flatPath`): `v1/tasks/{tasksId}`. |

### `aiplatform.projects.locations.reasoningEngines.a2a.v1.tasks.pushNotificationConfigs` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}`. |
| `a2aEndpoint` | path | string | yes | Required. The http endpoint extracted from the URL path. i.e. `v1/tasks/123`. Format for this method (from its `flatPath`): `v1/tasks/{tasksId}/pushNotificationConfigs`. |
| `historyLength` | query | string | no | Optional. The optional query parameter for the getTask endpoint. Mapped from "?history_length=". This indicates how many turns of history to return. If not set, the default value is 0, which means all the history will be returned. |

### `aiplatform.projects.locations.reasoningEngines.a2a.v1.tasks.pushNotificationConfigs.a2aGetReasoningEngine` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}`. |
| `a2aEndpoint` | path | string | yes | Required. The http endpoint extracted from the URL path. i.e. `v1/tasks/123`. Format for this method (from its `flatPath`): `v1/tasks/{tasksId}/pushNotificationConfigs/{pushNotificationConfigsId}`. |
| `historyLength` | query | string | no | Optional. The optional query parameter for the getTask endpoint. Mapped from "?history_length=". This indicates how many turns of history to return. If not set, the default value is 0, which means all the history will be returned. |

### `aiplatform.projects.locations.reasoningEngines.a2a.v1.tasks.subscribe` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}`. |
| `a2aEndpoint` | path | string | yes | Required. The http endpoint extracted from the URL path. i.e. `v1/tasks/123:subscribe`. Format for this method (from its `flatPath`): `v1/tasks/{tasksId}`. |

### `aiplatform.projects.locations.reasoningEngines.a2aTasks.appendEvents` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the A2aTask to append events to. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/a2aTasks/{a2a_task}` or `projects/{project}/locations/{location}/taskStores/{task_store}/a2aTasks/{a2a_task}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/a2aTasks/{a2aTasksId}`. In the text, `projects/{project}/locations/{location}/taskStores/{task_store}/a2aTasks/{a2a_task}` names another route, not this method (see Notes). |

### `aiplatform.projects.locations.reasoningEngines.a2aTasks.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the ReasoningEngine or TaskStore to create the A2aTask under. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}` or `projects/{project}/locations/{location}/taskStores/{task_store}` |
| `a2aTaskId` | query | string | yes | Required. User-defined ID of the A2aTask. This ID must be unique within the parent resource. It must be 1-63 characters, start with a lowercase letter or number, end with a lowercase letter or number, and only contain lowercase letters, numbers, and hyphens AIP-122 (https://google.aip.dev/122). Starting with a number is allowed for compatibility with the auto-generated UUID from A2A SDK. |

### `aiplatform.projects.locations.reasoningEngines.a2aTasks.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the A2aTask to delete. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/a2aTasks/{a2a_task}` or `projects/{project}/locations/{location}/taskStores/{task_store}/a2aTasks/{a2a_task}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/a2aTasks/{a2aTasksId}`. In the text, `projects/{project}/locations/{location}/taskStores/{task_store}/a2aTasks/{a2a_task}` names another route, not this method (see Notes). |

### `aiplatform.projects.locations.reasoningEngines.a2aTasks.events.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the A2aTask to list the TaskEvents under. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/a2aTasks/{a2a_task}` or `projects/{project}/locations/{location}/taskStores/{task_store}/a2aTasks/{a2a_task}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/a2aTasks/{a2aTasksId}`. In the text, `projects/{project}/locations/{location}/taskStores/{task_store}/a2aTasks/{a2a_task}` names another route, not this method (see Notes). |
| `filter` | query | string | no | Optional. The standard list filter. Supported fields: \* `create_time` range (i.e. `create_time>="2025-01-31T11:30:00-04:00"` where the timestamp is in RFC 3339 format) More detail in AIP-160 (https://google.aip.dev/160). |
| `orderBy` | query | string | no | Optional. A comma-separated list of fields to order the results by. If this field is omitted, the results will be ordered by `event_sequence_number` in descending order. For each field, the default sort order is ascending. To specify descending order for a field, append a ` desc` suffix. For example: `create_time desc`. Supported fields: \* `create_time` \* `event_sequence_number` |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of events to return. The service may return fewer than this value. If unspecified, at most 100 events will be returned. The maximum value is 100; values above 100 will hit exception. |
| `pageToken` | query | string | no | Optional. The next_page_token value returned from a previous list ListA2aTaskEvents call. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1beta1ListA2aTaskEventsResponse`); pass its value as `pageToken`. |

### `aiplatform.projects.locations.reasoningEngines.a2aTasks.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the A2aTask. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/a2aTasks/{a2a_task}` or `projects/{project}/locations/{location}/taskStores/{task_store}/a2aTasks/{a2a_task}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/a2aTasks/{a2aTasksId}`. In the text, `projects/{project}/locations/{location}/taskStores/{task_store}/a2aTasks/{a2a_task}` names another route, not this method (see Notes). |
| `view` | query | string enum | no | Optional. The view of the A2aTask to return. Values: `A2A_TASK_VIEW_UNSPECIFIED`, `A2A_TASK_VIEW_BASIC`, `A2A_TASK_VIEW_FULL`. |

### `aiplatform.projects.locations.reasoningEngines.a2aTasks.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the ReasoningEngine or TaskStore to list the A2aTasks under. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}` or `projects/{project}/locations/{location}/taskStores/{task_store}` |
| `filter` | query | string | no | Optional. The standard list filter. More detail in AIP-160 (https://google.aip.dev/160). Supported fields: \* `context_id` \* `state` Example: `context_id="abc"`, `state="WORKING"`. |
| `orderBy` | query | string | no | Optional. A comma-separated list of fields to order by, sorted in ascending order. Use "desc" after a field name for descending. If this field is omitted, the default ordering is `create_time` descending. More detail in AIP-132 (https://google.aip.dev/132). Supported fields: \* `create_time` \* `update_time` Example: `create_time desc`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of tasks to return. The service may return fewer than this value. If unspecified, at most 10 tasks will be returned. The maximum value is 100; values above 100 will hit exception. |
| `pageToken` | query | string | no | Optional. The next_page_token value returned from a previous list ListA2aTasks call. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1beta1ListA2aTasksResponse`); pass its value as `pageToken`. |

### `aiplatform.projects.locations.reasoningEngines.asyncQuery` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the ReasoningEngine resource to use. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}`. |

### `aiplatform.projects.locations.reasoningEngines.cancelAsyncQuery` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the ReasoningEngine resource to use. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}`. |

### `aiplatform.projects.locations.reasoningEngines.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Location to create the ReasoningEngine in. Format: `projects/{project}/locations/{location}` |

### `aiplatform.projects.locations.reasoningEngines.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the ReasoningEngine resource to be deleted. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}`. |
| `force` | query | boolean | no | Optional. If set to true, child resources of this reasoning engine will also be deleted. Otherwise, the request will fail with FAILED_PRECONDITION error when the reasoning engine has undeleted child resources. |

### `aiplatform.projects.locations.reasoningEngines.examples.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/examples/{examplesId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.reasoningEngines.examples.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/examples/{examplesId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.reasoningEngines.examples.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/examples/{examplesId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.reasoningEngines.examples.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/examples/{examplesId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.projects.locations.reasoningEngines.executeCode` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the sandbox environment to execute. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}`. |

### `aiplatform.projects.locations.reasoningEngines.feedbackEntries.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the ReasoningEngine in which to create the FeedbackEntry. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}` |

### `aiplatform.projects.locations.reasoningEngines.feedbackEntries.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the FeedbackEntry to delete. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/feedbackEntries/{feedback_entry}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/feedbackEntries/{feedbackEntriesId}`. |

### `aiplatform.projects.locations.reasoningEngines.feedbackEntries.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the FeedbackEntry to retrieve. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/feedbackEntries/{feedback_entry}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/feedbackEntries/{feedbackEntriesId}`. |

### `aiplatform.projects.locations.reasoningEngines.feedbackEntries.getFeedbackContext` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the FeedbackContext to retrieve. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/feedbackEntries/{feedback_entry}/feedbackContext` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/feedbackEntries/{feedbackEntriesId}/feedbackContext`. |

### `aiplatform.projects.locations.reasoningEngines.feedbackEntries.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the ReasoningEngine from which to list FeedbackEntries. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}` |
| `filter` | query | string | no | Optional. Standard list filter. Supported fields: \* `session_id` \* `user_id` \* `feedback_type` \* `feedback_labels`: Supports the HAS operator (`:`). For example: `feedback_labels:"inaccurate"`. \* `create_time` \* `update_time` Example: `feedback_type="THUMBS_DOWN" AND feedback_labels:"hallucination"`. |
| `orderBy` | query | string | no | Optional. A comma-separated list of fields to order results by, sorted in ascending order by default. Append ` desc` after a field name to sort that field in descending order. Supported fields: \* `create_time` \* `update_time` Example: `create_time desc`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of FeedbackEntries to return per page. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous ListFeedbackEntries call. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1beta1ListFeedbackEntriesResponse`); pass its value as `pageToken`. |

### `aiplatform.projects.locations.reasoningEngines.feedbackEntries.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/feedbackEntries/{feedbackEntriesId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.reasoningEngines.feedbackEntries.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/feedbackEntries/{feedbackEntriesId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.reasoningEngines.feedbackEntries.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/feedbackEntries/{feedbackEntriesId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.reasoningEngines.feedbackEntries.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/feedbackEntries/{feedbackEntriesId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.projects.locations.reasoningEngines.feedbackEntries.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/feedbackEntries/{feedbackEntriesId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.projects.locations.reasoningEngines.feedbackEntries.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name. Assigned by the server on create. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/feedbackEntries/{feedback_entry}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/feedbackEntries/{feedbackEntriesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The field mask that controls which fields are updated. If unset or empty, all mutable fields of the FeedbackEntry are replaced with the values from feedback_entry. |

### `aiplatform.projects.locations.reasoningEngines.feedbackEntries.updateFeedbackContext` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name. Assigned by the server on create. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/feedbackEntries/{feedback_entry}/feedbackContext` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/feedbackEntries/{feedbackEntriesId}/feedbackContext`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The field mask that controls which fields are updated. If unset or empty, all mutable fields of the FeedbackContext are replaced with the values from feedback_context. |

### `aiplatform.projects.locations.reasoningEngines.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the ReasoningEngine resource. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}`. |

### `aiplatform.projects.locations.reasoningEngines.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `aiplatform.projects.locations.reasoningEngines.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Location to list the ReasoningEngines from. Format: `projects/{project}/locations/{location}` |
| `filter` | query | string | no | Optional. The standard list filter. More detail in AIP-160 (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | Optional. The standard list page size. |
| `pageToken` | query | string | no | Optional. The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1ListReasoningEnginesResponse`); pass its value as `pageToken`. |

### `aiplatform.projects.locations.reasoningEngines.memories.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the ReasoningEngine to create the Memory under. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}`. |
| `memoryId` | query | string | no | Optional. The user defined ID to use for memory, which will become the final component of the memory resource name. If not provided, Vertex AI will generate a value for this ID. This value may be up to 63 characters, and valid characters are `[a-z0-9-]`. The first character must be a letter, and the last character must be a letter or number. |

### `aiplatform.projects.locations.reasoningEngines.memories.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the Memory to delete. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/memories/{memory}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/memories/{memoriesId}`. |

### `aiplatform.projects.locations.reasoningEngines.memories.generate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the ReasoningEngine to generate memories for. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}`. |

### `aiplatform.projects.locations.reasoningEngines.memories.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the Memory. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/memories/{memory}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/memories/{memoriesId}`. |

### `aiplatform.projects.locations.reasoningEngines.memories.ingestEvents` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the ReasoningEngine to ingest events to. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}` |

### `aiplatform.projects.locations.reasoningEngines.memories.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the ReasoningEngine to list the Memories under. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}`. |
| `filter` | query | string | no | Optional. The standard list filter. More detail in AIP-160 (https://google.aip.dev/160). Supported fields: \* `scope` (as a JSON string with equality match only) \* `topics` (i.e. `topics.custom_memory_topic_label: "example topic" OR topics.managed_memory_topic: USER_PREFERENCES`) |
| `orderBy` | query | string | no | Optional. The standard list order by string. If not specified, the default order is `create_time desc`. If specified, the default sorting order of provided fields is ascending. More detail in AIP-132 (https://google.aip.dev/132). Supported fields: \* `create_time` \* `update_time` |
| `pageSize` | query | integer (int32) | no | Optional. The standard list page size. |
| `pageToken` | query | string | no | Optional. The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1ListMemoriesResponse`); pass its value as `pageToken`. |

### `aiplatform.projects.locations.reasoningEngines.memories.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/memories/{memoriesId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.reasoningEngines.memories.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/memories/{memoriesId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.reasoningEngines.memories.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/memories/{memoriesId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.reasoningEngines.memories.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/memories/{memoriesId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.projects.locations.reasoningEngines.memories.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/memories/{memoriesId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.projects.locations.reasoningEngines.memories.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Represents the resource name of the Memory. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/memories/{memory}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/memories/{memoriesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Mask specifying which fields to update. The following fields are immutable: \* `scope` \* `memory_type`. These fields cannot be updated, so do not include them in the mask. In the REST URL, write field paths in lowerCamelCase (see Notes). |

### `aiplatform.projects.locations.reasoningEngines.memories.purge` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the ReasoningEngine to purge memories from. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}`. |

### `aiplatform.projects.locations.reasoningEngines.memories.retrieve` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the ReasoningEngine to retrieve memories from. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}`. |

### `aiplatform.projects.locations.reasoningEngines.memories.retrieveProfiles` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the ReasoningEngine to retrieve profiles from. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}`. |

### `aiplatform.projects.locations.reasoningEngines.memories.revisions.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the Memory Revision to retrieve. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/memories/{memory}/revisions/{revision}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/memories/{memoriesId}/revisions/{revisionsId}`. |

### `aiplatform.projects.locations.reasoningEngines.memories.revisions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Memory to list revisions for. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/memories/{memory}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/memories/{memoriesId}`. |
| `filter` | query | string | no | Optional. The standard list filter. More detail in AIP-160 (https://google.aip.dev/160). Supported fields (equality match only): \* `labels` |
| `pageSize` | query | integer (int32) | no | Optional. The standard list page size. |
| `pageToken` | query | string | no | Optional. The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1ListMemoryRevisionsResponse`); pass its value as `pageToken`. |

### `aiplatform.projects.locations.reasoningEngines.memories.rollback` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the Memory to rollback. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/memories/{memory}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/memories/{memoriesId}`. |

### `aiplatform.projects.locations.reasoningEngines.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.reasoningEngines.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.reasoningEngines.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.reasoningEngines.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.projects.locations.reasoningEngines.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.projects.locations.reasoningEngines.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name of the ReasoningEngine. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Mask specifying which fields to update. |

### `aiplatform.projects.locations.reasoningEngines.query` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the ReasoningEngine resource to use. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}`. |

### `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.card` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/runtimeRevisions/{runtimeRevisionsId}`. The Discovery description reads "The full resource path of the reasoning engine, captured from the URL. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`"; in it, `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}` (route of `aiplatform.projects.locations.reasoningEngines.a2a.card`) names another route, not this method (see Notes). |
| `a2aEndpoint` | path | string | yes | Required. The http endpoint extracted from the URL path. i.e. `v1/tasks/123` |
| `historyLength` | query | string | no | Optional. The optional query parameter for the getTask endpoint. Mapped from "?history_length=". This indicates how many turns of history to return. If not set, the default value is 0, which means all the history will be returned. |

### `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.extendedAgentCard` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/runtimeRevisions/{runtimeRevisionsId}`. The Discovery description reads "The full resource path of the reasoning engine, captured from the URL. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`"; in it, `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}` (route of `aiplatform.projects.locations.reasoningEngines.a2a.extendedAgentCard`) names another route, not this method (see Notes). |
| `a2aEndpoint` | path | string | yes | Required. The http endpoint extracted from the URL path. i.e. `v1/tasks/123` |
| `historyLength` | query | string | no | Optional. The optional query parameter for the getTask endpoint. Mapped from "?history_length=". This indicates how many turns of history to return. If not set, the default value is 0, which means all the history will be returned. |

### `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.message.send` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/runtimeRevisions/{runtimeRevisionsId}`. |
| `a2aEndpoint` | path | string | yes | Required. The a2a endpoint path, captured from the URL. e.g., v1/message:send |

### `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.message.stream` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/runtimeRevisions/{runtimeRevisionsId}`. |
| `a2aEndpoint` | path | string | yes | Required. The http endpoint extracted from the URL path. e.g., v1/message:stream. |

### `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.tasks` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/runtimeRevisions/{runtimeRevisionsId}`. The Discovery description reads "The full resource path of the reasoning engine, captured from the URL. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`"; in it, `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}` (route of `aiplatform.projects.locations.reasoningEngines.a2a.tasks`) names another route, not this method (see Notes). |
| `a2aEndpoint` | path | string | yes | Required. The http endpoint extracted from the URL path. i.e. `v1/tasks/123` |
| `historyLength` | query | string | no | Optional. The optional query parameter for the getTask endpoint. Mapped from "?history_length=". This indicates how many turns of history to return. If not set, the default value is 0, which means all the history will be returned. |

### `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.tasks.a2aGetReasoningEngine` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/runtimeRevisions/{runtimeRevisionsId}`. The Discovery description reads "The full resource path of the reasoning engine, captured from the URL. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`"; in it, `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}` names another route, not this method (see Notes). |
| `a2aEndpoint` | path | string | yes | Required. The http endpoint extracted from the URL path. i.e. `v1/tasks/123`. Format for this method (from its `flatPath`): `tasks/{tasksId}`. |
| `historyLength` | query | string | no | Optional. The optional query parameter for the getTask endpoint. Mapped from "?history_length=". This indicates how many turns of history to return. If not set, the default value is 0, which means all the history will be returned. |

## Notes

- Generated from the Discovery document(s) v1, v1beta1 of `aiplatform` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/aiplatform.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261201) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/aiplatform.v1.json, v1beta1 (revision 20261201) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/aiplatform.v1beta1.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/aiplatform/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Path variables whose description starts with "Output only" are still required in the URL: they name the resource that the method acts on, so they are `yes` in the Required column: `name` in `aiplatform.projects.locations.ragCorpora.patch`. The Discovery document gives them the description of the resource field of the same name, and "Output only" applies to that field of the resource, not to the URL. In the parameter tables their description starts with "Required in the URL" in place of the leading "Output only".
- Corrected from the Discovery document: the description of `endpoint` in `aiplatform.projects.locations.publishers.v1.responses` gives the resource name format `projects/{project}/locations/{location}/endpoints/{endpoint}`, but the path pattern of `endpoint` is `^projects/[^/]+/locations/[^/]+/publishers/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `endpoint` in `aiplatform.projects.locations.publishers.v1.responses.compact` gives the resource name format `projects/{project}/locations/{location}/endpoints/{endpoint}`, but the path pattern of `endpoint` is `^projects/[^/]+/locations/[^/]+/publishers/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.projects.locations.publishers.v1.responses.delete` gives the resource name format `projects/{project}/locations/{location}/endpoints/{endpoint}/responses/{response}`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/publishers/[^/]+/v1/responses/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.projects.locations.publishers.v1.responses.get` gives the resource name format `projects/{project}/locations/{location}/endpoints/{endpoint}/responses/{response}`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/publishers/[^/]+/v1/responses/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.card` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/reasoningEngines/[^/]+/runtimeRevisions/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.extendedAgentCard` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/reasoningEngines/[^/]+/runtimeRevisions/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.tasks` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/reasoningEngines/[^/]+/runtimeRevisions/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.tasks.a2aGetReasoningEngine` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/reasoningEngines/[^/]+/runtimeRevisions/[^/]+$`; a value must match the pattern to reach the route.
- Regional endpoints: the Discovery documents (`aiplatform` v1 revision 20261201, v1beta1 revision 20261201) each list 52 endpoints of the form `https://LOCATION-aiplatform.googleapis.com/` (Locational Endpoint) for LOCATION in `africa-south1`, `asia-east1`, `asia-east2`, `asia-northeast1`, `asia-northeast2`, `asia-northeast3`, `asia-south1`, `asia-south2`, `asia-southeast1`, `asia-southeast2`, `asia-southeast3`, `australia-southeast1`, `australia-southeast2`, `eu`, `europe-central2`, `europe-north1`, `europe-north2`, `europe-southwest1`, `europe-west1`, `europe-west10`, `europe-west12`, `europe-west15`, `europe-west2`, `europe-west3`, `europe-west4`, `europe-west6`, `europe-west8`, `europe-west9`, `me-central1`, `me-central2`, `me-west1`, `northamerica-northeast1`, `northamerica-northeast2`, `southamerica-east1`, `southamerica-west1`, `us`, `us-central1`, `us-central2`, `us-east1`, `us-east4`, `us-east5`, `us-east7`, `us-south1`, `us-west1`, `us-west2`, `us-west3`, `us-west4`, `us-west8`, `https://aiplatform.LOCATION.rep.googleapis.com/` (Regional Endpoint) for LOCATION in `eu`, `us` and `https://aiplatform-preprod.LOCATION.rep.googleapis.com/` (Regional Endpoint) for LOCATION in `eu`, `us`. The method URLs above use the global host `https://aiplatform.googleapis.com/`; to send a request through one of these endpoints, replace the host with the endpoint for the resource's location (for example `https://africa-south1-aiplatform.googleapis.com/`) and keep the path.
- Added to the Discovery description: the `pageToken` rows of 16 methods (`aiplatform.projects.locations.ragCorpora.list` … `aiplatform.projects.locations.reasoningEngines.operations.list`) end with "In the REST JSON response the field is `nextPageToken` (...); pass its value as `pageToken`."; the Discovery descriptions do not say this. The name and the response type come from the same method in the Discovery document.
- Shortened from the Discovery document: the `returnPartialSuccess` description of the `operations.list` methods marked "The generic example `projects/example/locations/-` of the text is omitted" is the common `google.longrunning` text, which says "This can only be `true` when reading across collections. For example, when `parent` is set to `"projects/example/locations/-"`." On those routes the example value does not match the method's `flatPath` (the form of `name` in the table), so it does not fit the route, and neither the Discovery document nor the official docs used here say whether these routes support reading across collections; leave `returnPartialSuccess` unset there unless the product documentation says otherwise (the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise").
- Shortened from the Discovery document: the path variables marked "Shortened from the Discovery description, which gives the resource-name format of another route" have a description whose resource-name format is that of another route of the API; the table omits that format and shows the format from the method's `flatPath`, which is the route that the method's URL takes. The original descriptions are in the Discovery documents under Source.
- Clarified from the Discovery document: where a path variable's description lists resource-name forms of several routes, the sentence "In the text, `X` names another route, not this method" names the forms whose collections differ from the method's `flatPath`; where every form in the description belongs to another route, the cell starts with the format for this method and quotes the Discovery description after it ("The Discovery description reads ..."); substituting such a form into this method's URL sends the request to the other route. The method ID in parentheses is the one method of this Discovery document whose `flatPath` has those collections and that has the same resource and verb (or the same verb); without one, use only the format for this method.
- Field masks in a REST URL: the descriptions list proto field names in snake_case. In a REST URL the field mask is the JSON form, and the protobuf `field_mask.proto` (tag v33.1, https://github.com/protocolbuffers/protobuf/blob/v33.1/src/google/protobuf/field_mask.proto) says under "JSON Encoding of Field Masks": "In JSON, a field mask is encoded as a single string where paths are separated by a comma. Fields name in each path are converted to/from lower-camel naming conventions.".
- Corrected from the Discovery document: the `a2aEndpoint` descriptions of the a2a methods give examples ("e.g., v1/message:send", "e.g., v1/message:stream.", "i.e. `v1/tasks/123`" and "i.e. `v1/tasks/123:subscribe`.") that do not match the URL of each method. Its `path` ends with `/a2a/{+a2aEndpoint}` followed by a fixed suffix for some methods (such as `:send`), so a value that ends with the suffix repeats it in the URL (`...:send:send`), and its `flatPath` gives the endpoint itself. The value of `a2aEndpoint`, taken from the `flatPath` (the part after `/a2a/`, without the suffix that `path` adds), is: `aiplatform.projects.locations.reasoningEngines.a2a.card`: `card`; `aiplatform.projects.locations.reasoningEngines.a2a.extendedAgentCard`: `extendedAgentCard`; `aiplatform.projects.locations.reasoningEngines.a2a.message.send`: `message`; `aiplatform.projects.locations.reasoningEngines.a2a.message.stream`: `message`; `aiplatform.projects.locations.reasoningEngines.a2a.tasks`: `tasks`; `aiplatform.projects.locations.reasoningEngines.a2a.tasks.a2aGetReasoningEngine`: `tasks/{tasksId}`; `aiplatform.projects.locations.reasoningEngines.a2a.tasks.cancel`: `tasks/{tasksId}`; `aiplatform.projects.locations.reasoningEngines.a2a.tasks.pushNotificationConfigs`: `tasks/{tasksId}/pushNotificationConfigs`; `aiplatform.projects.locations.reasoningEngines.a2a.tasks.pushNotificationConfigs.a2aGetReasoningEngine`: `tasks/{tasksId}/pushNotificationConfigs/{pushNotificationConfigsId}`; `aiplatform.projects.locations.reasoningEngines.a2a.tasks.subscribe`: `tasks/{tasksId}`; `aiplatform.projects.locations.reasoningEngines.a2a.v1.card`: `v1/card`; `aiplatform.projects.locations.reasoningEngines.a2a.v1.extendedAgentCard`: `v1/extendedAgentCard`; `aiplatform.projects.locations.reasoningEngines.a2a.v1.message.send`: `v1/message`; `aiplatform.projects.locations.reasoningEngines.a2a.v1.message.stream`: `v1/message`; `aiplatform.projects.locations.reasoningEngines.a2a.v1.tasks`: `v1/tasks`; `aiplatform.projects.locations.reasoningEngines.a2a.v1.tasks.cancel`: `v1/tasks/{tasksId}`; `aiplatform.projects.locations.reasoningEngines.a2a.v1.tasks.pushNotificationConfigs`: `v1/tasks/{tasksId}/pushNotificationConfigs`; `aiplatform.projects.locations.reasoningEngines.a2a.v1.tasks.pushNotificationConfigs.a2aGetReasoningEngine`: `v1/tasks/{tasksId}/pushNotificationConfigs/{pushNotificationConfigsId}`; `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.card`: `card`; `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.extendedAgentCard`: `extendedAgentCard`; `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.message.send`: `message`; `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.message.stream`: `message`; `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.tasks`: `tasks`; `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.tasks.a2aGetReasoningEngine`: `tasks/{tasksId}`; `aiplatform.projects.locations.reasoningEngines.a2a.v1.tasks.a2aGetReasoningEngine`: `v1/tasks/{tasksId}`; `aiplatform.projects.locations.reasoningEngines.a2a.v1.tasks.subscribe`: `v1/tasks/{tasksId}`. The descriptions in the table are verbatim, except that some `a2aEndpoint` cells end with an appended "Format for this method (from its `flatPath`): ..." sentence taken from the `flatPath`.
- Source: https://aiplatform.googleapis.com/$discovery/rest?version=v1, https://aiplatform.googleapis.com/$discovery/rest?version=v1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
