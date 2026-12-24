---
source:
  - https://aiplatform.googleapis.com/$discovery/rest?version=v1
  - https://aiplatform.googleapis.com/$discovery/rest?version=v1beta1
---

# Agent Platform API REST API (aiplatform) (part 12/13)

## Signature / Usage

Base URL: `https://aiplatform.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line, and a parameter or parameter enum value that not every listed version has is marked with its versions ("Only in ...", "Values only in some versions"; "No enum values in ..." means that the parameter lists no values in those versions); a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and the other parameter details of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `aiplatform.projects.locations.voices.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+parent}/voices:list`
- Lists custom stored voices owned by the caller as well as prebuilt system voices from Google's voice catalog.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleLearningVertexApiInteractionsV1ListVoicesResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-26.md#googlelearningvertexapiinteractionsv1listvoicesresponse), [`GoogleLearningVertexApiInteractionsV1beta1ListVoicesResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-26.md#googlelearningvertexapiinteractionsv1beta1listvoicesresponse)

### `aiplatform.projects.modelGardenEula.accept`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+parent}/modelGardenEula:accept`
- Accepts the EULA acceptance status of a publisher model.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudAiplatformV1beta1AcceptPublisherModelEulaRequest`; Response: `GoogleCloudAiplatformV1beta1PublisherModelEulaAcceptance`

### `aiplatform.projects.modelGardenEula.check`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+parent}/modelGardenEula:check`
- Checks the EULA acceptance status of a publisher model.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudAiplatformV1beta1CheckPublisherModelEulaAcceptanceRequest`; Response: `GoogleCloudAiplatformV1beta1PublisherModelEulaAcceptance`

### `aiplatform.projects.publishers.models.enableModel`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+parent}/{+name}:enableModel`
- Enables model for the project if prerequisites are met (e.g. completed questionnaire and consents, or an active Private Offer).
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudAiplatformV1beta1EnableModelRequest`; Response: `GoogleCloudAiplatformV1beta1EnableModelResponse`

### `aiplatform.projects.setPublisherModelConfig`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}:setPublisherModelConfig`
- Sets (creates or updates) configs of publisher models. For example, sets the request/response logging config.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudAiplatformV1beta1SetPublisherModelConfigRequest`; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.updateCacheConfig`

- Versions: v1, v1beta1
- `PATCH https://aiplatform.googleapis.com/v1/{+name}`
- Updates a cache config.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1CacheConfig` (v1)](../../rest-schemas/aiplatform/aiplatform-4.md#googlecloudaiplatformv1cacheconfig), [`GoogleCloudAiplatformV1beta1CacheConfig` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-14.md#googlecloudaiplatformv1beta1cacheconfig); Response: `GoogleLongrunningOperation`

### `aiplatform.publishers.models.computeTokens`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+endpoint}:computeTokens`
- Return a list of tokens based on the input text.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1ComputeTokensRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-5.md#googlecloudaiplatformv1computetokensrequest), [`GoogleCloudAiplatformV1beta1ComputeTokensRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-15.md#googlecloudaiplatformv1beta1computetokensrequest); Response: [`GoogleCloudAiplatformV1ComputeTokensResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-5.md#googlecloudaiplatformv1computetokensresponse), [`GoogleCloudAiplatformV1beta1ComputeTokensResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-15.md#googlecloudaiplatformv1beta1computetokensresponse)

### `aiplatform.publishers.models.countTokens`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+endpoint}:countTokens`
- Perform a token counting.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1CountTokensRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-5.md#googlecloudaiplatformv1counttokensrequest), [`GoogleCloudAiplatformV1beta1CountTokensRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-15.md#googlecloudaiplatformv1beta1counttokensrequest); Response: [`GoogleCloudAiplatformV1CountTokensResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-5.md#googlecloudaiplatformv1counttokensresponse), [`GoogleCloudAiplatformV1beta1CountTokensResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-15.md#googlecloudaiplatformv1beta1counttokensresponse)

### `aiplatform.publishers.models.fetchPredictOperation`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+endpoint}:fetchPredictOperation`
- Fetch an asynchronous online prediction operation.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: [`GoogleCloudAiplatformV1FetchPredictOperationRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-6.md#googlecloudaiplatformv1fetchpredictoperationrequest), [`GoogleCloudAiplatformV1beta1FetchPredictOperationRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-17.md#googlecloudaiplatformv1beta1fetchpredictoperationrequest); Response: `GoogleLongrunningOperation`

### `aiplatform.publishers.models.generateContent`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+model}:generateContent`
- Generate content with multimodal inputs.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: [`GoogleCloudAiplatformV1GenerateContentRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-7.md#googlecloudaiplatformv1generatecontentrequest), [`GoogleCloudAiplatformV1beta1GenerateContentRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-18.md#googlecloudaiplatformv1beta1generatecontentrequest); Response: [`GoogleCloudAiplatformV1GenerateContentResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-7.md#googlecloudaiplatformv1generatecontentresponse), [`GoogleCloudAiplatformV1beta1GenerateContentResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-18.md#googlecloudaiplatformv1beta1generatecontentresponse)

### `aiplatform.publishers.models.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets a Model Garden publisher model.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1PublisherModel` (v1)](../../rest-schemas/aiplatform/aiplatform-9.md#googlecloudaiplatformv1publishermodel), [`GoogleCloudAiplatformV1beta1PublisherModel` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-21.md#googlecloudaiplatformv1beta1publishermodel)

### `aiplatform.publishers.models.list`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+parent}/models`
- Lists publisher models in Model Garden.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudAiplatformV1beta1ListPublisherModelsResponse`

### `aiplatform.publishers.models.predict`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+endpoint}:predict`
-
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: [`GoogleCloudAiplatformV1PredictRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-9.md#googlecloudaiplatformv1predictrequest), [`GoogleCloudAiplatformV1beta1PredictRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-21.md#googlecloudaiplatformv1beta1predictrequest); Response: [`GoogleCloudAiplatformV1PredictResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-9.md#googlecloudaiplatformv1predictresponse), [`GoogleCloudAiplatformV1beta1PredictResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-21.md#googlecloudaiplatformv1beta1predictresponse)

### `aiplatform.publishers.models.predictLongRunning`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+endpoint}:predictLongRunning`
-
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: [`GoogleCloudAiplatformV1PredictLongRunningRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-9.md#googlecloudaiplatformv1predictlongrunningrequest), [`GoogleCloudAiplatformV1beta1PredictLongRunningRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-21.md#googlecloudaiplatformv1beta1predictlongrunningrequest); Response: `GoogleLongrunningOperation`

### `aiplatform.publishers.models.streamGenerateContent`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+model}:streamGenerateContent`
- Generate content with multimodal inputs with streaming support.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: [`GoogleCloudAiplatformV1GenerateContentRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-7.md#googlecloudaiplatformv1generatecontentrequest), [`GoogleCloudAiplatformV1beta1GenerateContentRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-18.md#googlecloudaiplatformv1beta1generatecontentrequest); Response: [`GoogleCloudAiplatformV1GenerateContentResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-7.md#googlecloudaiplatformv1generatecontentresponse), [`GoogleCloudAiplatformV1beta1GenerateContentResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-18.md#googlecloudaiplatformv1beta1generatecontentresponse)

### `aiplatform.ragCorpora.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.ragCorpora.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.ragCorpora.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.ragCorpora.operations.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.ragCorpora.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.ragCorpora.ragFiles.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.ragCorpora.ragFiles.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.ragCorpora.ragFiles.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.ragCorpora.ragFiles.operations.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.ragCorpora.ragFiles.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.ragEngineConfig.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.ragEngineConfig.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.ragEngineConfig.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.ragEngineConfig.operations.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.ragEngineConfig.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.reasoningEngines.a2a.card`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}`
- Get request for reasoning engine instance via the A2A get protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: a JSON object (no named type in the Discovery document)

### `aiplatform.reasoningEngines.a2a.extendedAgentCard`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}`
- Get request for reasoning engine instance via the A2A get protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: a JSON object (no named type in the Discovery document)

### `aiplatform.reasoningEngines.a2a.message.send`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}:send`
- Send post request for reasoning engine instance via the A2A post protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: a JSON object (no named type in the Discovery document); Response: a JSON object (no named type in the Discovery document)

### `aiplatform.reasoningEngines.a2a.message.stream`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}:stream`
- Streams queries using a reasoning engine instance via the A2A streaming protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: a JSON object (no named type in the Discovery document); Response: `GoogleApiHttpBody`

### `aiplatform.reasoningEngines.a2a.tasks`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}`
- Get request for reasoning engine instance via the A2A get protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: a JSON object (no named type in the Discovery document)

### `aiplatform.reasoningEngines.a2a.tasks.a2aGetReasoningEngine`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}`
- Get request for reasoning engine instance via the A2A get protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: a JSON object (no named type in the Discovery document)

### `aiplatform.reasoningEngines.a2a.tasks.cancel`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}:cancel`
- Send post request for reasoning engine instance via the A2A post protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: a JSON object (no named type in the Discovery document); Response: a JSON object (no named type in the Discovery document)

### `aiplatform.reasoningEngines.a2a.tasks.pushNotificationConfigs`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}`
- Get request for reasoning engine instance via the A2A get protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: a JSON object (no named type in the Discovery document)

### `aiplatform.reasoningEngines.a2a.tasks.pushNotificationConfigs.a2aGetReasoningEngine`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}`
- Get request for reasoning engine instance via the A2A get protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: a JSON object (no named type in the Discovery document)

### `aiplatform.reasoningEngines.a2a.tasks.subscribe`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}:subscribe`
- Stream get request for reasoning engine instance via the A2A stream get protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleApiHttpBody`

### `aiplatform.reasoningEngines.a2a.v1.card`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}`
- Get request for reasoning engine instance via the A2A get protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: a JSON object (no named type in the Discovery document)

### `aiplatform.reasoningEngines.a2a.v1.extendedAgentCard`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}`
- Get request for reasoning engine instance via the A2A get protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: a JSON object (no named type in the Discovery document)

### `aiplatform.reasoningEngines.a2a.v1.message.send`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}:send`
- Send post request for reasoning engine instance via the A2A post protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: a JSON object (no named type in the Discovery document); Response: a JSON object (no named type in the Discovery document)

### `aiplatform.reasoningEngines.a2a.v1.message.stream`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}:stream`
- Streams queries using a reasoning engine instance via the A2A streaming protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: a JSON object (no named type in the Discovery document); Response: `GoogleApiHttpBody`

### `aiplatform.reasoningEngines.a2a.v1.tasks`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}`
- Get request for reasoning engine instance via the A2A get protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: a JSON object (no named type in the Discovery document)

### `aiplatform.reasoningEngines.a2a.v1.tasks.a2aGetReasoningEngine`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}`
- Get request for reasoning engine instance via the A2A get protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: a JSON object (no named type in the Discovery document)

### `aiplatform.reasoningEngines.a2a.v1.tasks.cancel`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}:cancel`
- Send post request for reasoning engine instance via the A2A post protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: a JSON object (no named type in the Discovery document); Response: a JSON object (no named type in the Discovery document)

### `aiplatform.reasoningEngines.a2a.v1.tasks.pushNotificationConfigs`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}`
- Get request for reasoning engine instance via the A2A get protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: a JSON object (no named type in the Discovery document)

### `aiplatform.reasoningEngines.a2a.v1.tasks.pushNotificationConfigs.a2aGetReasoningEngine`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}`
- Get request for reasoning engine instance via the A2A get protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: a JSON object (no named type in the Discovery document)

### `aiplatform.reasoningEngines.a2a.v1.tasks.subscribe`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}:subscribe`
- Stream get request for reasoning engine instance via the A2A stream get protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleApiHttpBody`

### `aiplatform.reasoningEngines.asyncQuery`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:asyncQuery`
- Async query using a reasoning engine.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1AsyncQueryReasoningEngineRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-4.md#googlecloudaiplatformv1asyncqueryreasoningenginerequest), [`GoogleCloudAiplatformV1beta1AsyncQueryReasoningEngineRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-14.md#googlecloudaiplatformv1beta1asyncqueryreasoningenginerequest); Response: `GoogleLongrunningOperation`

### `aiplatform.reasoningEngines.cancelAsyncQuery`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancelAsyncQuery`
- Cancels an AsyncQueryReasoningEngine operation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1CancelAsyncQueryReasoningEngineRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-4.md#googlecloudaiplatformv1cancelasyncqueryreasoningenginerequest), [`GoogleCloudAiplatformV1beta1CancelAsyncQueryReasoningEngineRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-15.md#googlecloudaiplatformv1beta1cancelasyncqueryreasoningenginerequest); Response: [`GoogleCloudAiplatformV1CancelAsyncQueryReasoningEngineResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-4.md#googlecloudaiplatformv1cancelasyncqueryreasoningengineresponse), [`GoogleCloudAiplatformV1beta1CancelAsyncQueryReasoningEngineResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-15.md#googlecloudaiplatformv1beta1cancelasyncqueryreasoningengineresponse)

### `aiplatform.reasoningEngines.create`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/reasoningEngines`
- Creates a reasoning engine.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1ReasoningEngine` (v1)](../../rest-schemas/aiplatform/aiplatform-10.md#googlecloudaiplatformv1reasoningengine), [`GoogleCloudAiplatformV1beta1ReasoningEngine` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-22.md#googlecloudaiplatformv1beta1reasoningengine); Response: `GoogleLongrunningOperation`
- Request body fields that not every version has (Discovery documents): `revisionGarbageCollectionStrategy`, `trafficConfig` (v1beta1 only). Send only the fields of the version you call.

### `aiplatform.reasoningEngines.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a reasoning engine.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.reasoningEngines.examples.operations.cancel`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.reasoningEngines.examples.operations.delete`

- Versions: v1beta1
- `DELETE https://aiplatform.googleapis.com/v1beta1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.reasoningEngines.examples.operations.get`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.reasoningEngines.examples.operations.wait`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.reasoningEngines.executeCode`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:executeCode`
- Executes code statelessly.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1ExecuteCodeRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-6.md#googlecloudaiplatformv1executecoderequest), [`GoogleCloudAiplatformV1beta1ExecuteCodeRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-16.md#googlecloudaiplatformv1beta1executecoderequest); Response: [`GoogleCloudAiplatformV1ExecuteCodeResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-6.md#googlecloudaiplatformv1executecoderesponse), [`GoogleCloudAiplatformV1beta1ExecuteCodeResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-16.md#googlecloudaiplatformv1beta1executecoderesponse)

### `aiplatform.reasoningEngines.feedbackEntries.operations.cancel`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.reasoningEngines.feedbackEntries.operations.delete`

- Versions: v1beta1
- `DELETE https://aiplatform.googleapis.com/v1beta1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.reasoningEngines.feedbackEntries.operations.get`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.reasoningEngines.feedbackEntries.operations.list`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.reasoningEngines.feedbackEntries.operations.wait`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.reasoningEngines.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets a reasoning engine.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1ReasoningEngine` (v1)](../../rest-schemas/aiplatform/aiplatform-10.md#googlecloudaiplatformv1reasoningengine), [`GoogleCloudAiplatformV1beta1ReasoningEngine` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-22.md#googlecloudaiplatformv1beta1reasoningengine)

### `aiplatform.reasoningEngines.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/reasoningEngines`
- Lists reasoning engines in a location.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1ListReasoningEnginesResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-8.md#googlecloudaiplatformv1listreasoningenginesresponse), [`GoogleCloudAiplatformV1beta1ListReasoningEnginesResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-19.md#googlecloudaiplatformv1beta1listreasoningenginesresponse)

### `aiplatform.reasoningEngines.memories.create`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+parent}/memories`
- Create a Memory.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudAiplatformV1beta1Memory`; Response: `GoogleLongrunningOperation`

### `aiplatform.reasoningEngines.memories.delete`

- Versions: v1beta1
- `DELETE https://aiplatform.googleapis.com/v1beta1/{+name}`
- Delete a Memory.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.reasoningEngines.memories.generate`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+parent}/memories:generate`
- Generate memories.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudAiplatformV1beta1GenerateMemoriesRequest`; Response: `GoogleLongrunningOperation`

### `aiplatform.reasoningEngines.memories.get`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}`
- Get a Memory.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudAiplatformV1beta1Memory`

### `aiplatform.reasoningEngines.memories.ingestEvents`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+parent}/memories:ingestEvents`
- Ingests events for a Memory Bank.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudAiplatformV1beta1IngestEventsRequest`; Response: `GoogleLongrunningOperation`

### `aiplatform.reasoningEngines.memories.list`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+parent}/memories`
- List Memories.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudAiplatformV1beta1ListMemoriesResponse`

### `aiplatform.reasoningEngines.memories.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.reasoningEngines.memories.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.reasoningEngines.memories.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.reasoningEngines.memories.operations.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.reasoningEngines.memories.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.reasoningEngines.memories.patch`

- Versions: v1beta1
- `PATCH https://aiplatform.googleapis.com/v1beta1/{+name}`
- Update a Memory.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudAiplatformV1beta1Memory`; Response: `GoogleLongrunningOperation`

### `aiplatform.reasoningEngines.memories.purge`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+parent}/memories:purge`
- Purge memories.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudAiplatformV1beta1PurgeMemoriesRequest`; Response: `GoogleLongrunningOperation`

### `aiplatform.reasoningEngines.memories.retrieve`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+parent}/memories:retrieve`
- Retrieve memories.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudAiplatformV1beta1RetrieveMemoriesRequest`; Response: `GoogleCloudAiplatformV1beta1RetrieveMemoriesResponse`

### `aiplatform.reasoningEngines.memories.retrieveProfiles`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+parent}/memories:retrieveProfiles`
- Retrieves profiles.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudAiplatformV1beta1RetrieveProfilesRequest`; Response: `GoogleCloudAiplatformV1beta1RetrieveProfilesResponse`

### `aiplatform.reasoningEngines.memories.revisions.get`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}`
- Get a Memory Revision.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudAiplatformV1beta1MemoryRevision`

### `aiplatform.reasoningEngines.memories.revisions.list`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+parent}/revisions`
- List Memory Revisions for a Memory.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudAiplatformV1beta1ListMemoryRevisionsResponse`

### `aiplatform.reasoningEngines.memories.rollback`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}:rollback`
- Rollback Memory to a specific revision.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudAiplatformV1beta1RollbackMemoryRequest`; Response: `GoogleLongrunningOperation`

### `aiplatform.reasoningEngines.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.reasoningEngines.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.reasoningEngines.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.reasoningEngines.operations.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.reasoningEngines.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.reasoningEngines.patch`

- Versions: v1, v1beta1
- `PATCH https://aiplatform.googleapis.com/v1/{+name}`
- Updates a reasoning engine.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1ReasoningEngine` (v1)](../../rest-schemas/aiplatform/aiplatform-10.md#googlecloudaiplatformv1reasoningengine), [`GoogleCloudAiplatformV1beta1ReasoningEngine` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-22.md#googlecloudaiplatformv1beta1reasoningengine); Response: `GoogleLongrunningOperation`
- Request body fields that not every version has (Discovery documents): `revisionGarbageCollectionStrategy`, `trafficConfig` (v1beta1 only). Send only the fields of the version you call.

### `aiplatform.reasoningEngines.query`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:query`
- Queries using a reasoning engine.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1QueryReasoningEngineRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-10.md#googlecloudaiplatformv1queryreasoningenginerequest), [`GoogleCloudAiplatformV1beta1QueryReasoningEngineRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-21.md#googlecloudaiplatformv1beta1queryreasoningenginerequest); Response: [`GoogleCloudAiplatformV1QueryReasoningEngineResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-10.md#googlecloudaiplatformv1queryreasoningengineresponse), [`GoogleCloudAiplatformV1beta1QueryReasoningEngineResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-21.md#googlecloudaiplatformv1beta1queryreasoningengineresponse)

### `aiplatform.reasoningEngines.runtimeRevisions.a2a.card`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}`
- Get request for reasoning engine instance via the A2A get protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: a JSON object (no named type in the Discovery document)

### `aiplatform.reasoningEngines.runtimeRevisions.a2a.extendedAgentCard`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}`
- Get request for reasoning engine instance via the A2A get protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: a JSON object (no named type in the Discovery document)

### `aiplatform.reasoningEngines.runtimeRevisions.a2a.message.send`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}:send`
- Send post request for reasoning engine instance via the A2A post protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: a JSON object (no named type in the Discovery document); Response: a JSON object (no named type in the Discovery document)

### `aiplatform.reasoningEngines.runtimeRevisions.a2a.message.stream`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}:stream`
- Streams queries using a reasoning engine instance via the A2A streaming protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: a JSON object (no named type in the Discovery document); Response: `GoogleApiHttpBody`

### `aiplatform.reasoningEngines.runtimeRevisions.a2a.tasks`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}`
- Get request for reasoning engine instance via the A2A get protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: a JSON object (no named type in the Discovery document)

### `aiplatform.reasoningEngines.runtimeRevisions.a2a.tasks.a2aGetReasoningEngine`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}`
- Get request for reasoning engine instance via the A2A get protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: a JSON object (no named type in the Discovery document)

### `aiplatform.reasoningEngines.runtimeRevisions.a2a.tasks.cancel`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}:cancel`
- Send post request for reasoning engine instance via the A2A post protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: a JSON object (no named type in the Discovery document); Response: a JSON object (no named type in the Discovery document)

### `aiplatform.reasoningEngines.runtimeRevisions.a2a.tasks.pushNotificationConfigs`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}`
- Get request for reasoning engine instance via the A2A get protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: a JSON object (no named type in the Discovery document)

### `aiplatform.reasoningEngines.runtimeRevisions.a2a.tasks.pushNotificationConfigs.a2aGetReasoningEngine`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}`
- Get request for reasoning engine instance via the A2A get protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: a JSON object (no named type in the Discovery document)

### `aiplatform.reasoningEngines.runtimeRevisions.a2a.tasks.subscribe`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}:subscribe`
- Stream get request for reasoning engine instance via the A2A stream get protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleApiHttpBody`

### `aiplatform.reasoningEngines.runtimeRevisions.a2a.v1.card`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}`
- Get request for reasoning engine instance via the A2A get protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: a JSON object (no named type in the Discovery document)

### `aiplatform.reasoningEngines.runtimeRevisions.a2a.v1.extendedAgentCard`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}`
- Get request for reasoning engine instance via the A2A get protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: a JSON object (no named type in the Discovery document)

### `aiplatform.reasoningEngines.runtimeRevisions.a2a.v1.message.send`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}:send`
- Send post request for reasoning engine instance via the A2A post protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: a JSON object (no named type in the Discovery document); Response: a JSON object (no named type in the Discovery document)

### `aiplatform.reasoningEngines.runtimeRevisions.a2a.v1.message.stream`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}:stream`
- Streams queries using a reasoning engine instance via the A2A streaming protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: a JSON object (no named type in the Discovery document); Response: `GoogleApiHttpBody`

### `aiplatform.reasoningEngines.runtimeRevisions.a2a.v1.tasks`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}`
- Get request for reasoning engine instance via the A2A get protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: a JSON object (no named type in the Discovery document)

### `aiplatform.reasoningEngines.runtimeRevisions.a2a.v1.tasks.a2aGetReasoningEngine`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}`
- Get request for reasoning engine instance via the A2A get protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: a JSON object (no named type in the Discovery document)

### `aiplatform.reasoningEngines.runtimeRevisions.a2a.v1.tasks.cancel`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}:cancel`
- Send post request for reasoning engine instance via the A2A post protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: a JSON object (no named type in the Discovery document); Response: a JSON object (no named type in the Discovery document)

### `aiplatform.reasoningEngines.runtimeRevisions.a2a.v1.tasks.pushNotificationConfigs`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}`
- Get request for reasoning engine instance via the A2A get protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: a JSON object (no named type in the Discovery document)

### `aiplatform.reasoningEngines.runtimeRevisions.a2a.v1.tasks.pushNotificationConfigs.a2aGetReasoningEngine`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}`
- Get request for reasoning engine instance via the A2A get protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: a JSON object (no named type in the Discovery document)

### `aiplatform.reasoningEngines.runtimeRevisions.a2a.v1.tasks.subscribe`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}:subscribe`
- Stream get request for reasoning engine instance via the A2A stream get protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleApiHttpBody`

### `aiplatform.reasoningEngines.runtimeRevisions.operations.cancel`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.reasoningEngines.runtimeRevisions.operations.delete`

- Versions: v1beta1
- `DELETE https://aiplatform.googleapis.com/v1beta1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.reasoningEngines.runtimeRevisions.operations.get`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.reasoningEngines.runtimeRevisions.operations.list`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.reasoningEngines.runtimeRevisions.operations.wait`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.reasoningEngines.runtimeRevisions.query`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:query`
- Queries using a reasoning engine.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1QueryReasoningEngineRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-10.md#googlecloudaiplatformv1queryreasoningenginerequest), [`GoogleCloudAiplatformV1beta1QueryReasoningEngineRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-21.md#googlecloudaiplatformv1beta1queryreasoningenginerequest); Response: [`GoogleCloudAiplatformV1QueryReasoningEngineResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-10.md#googlecloudaiplatformv1queryreasoningengineresponse), [`GoogleCloudAiplatformV1beta1QueryReasoningEngineResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-21.md#googlecloudaiplatformv1beta1queryreasoningengineresponse)

### `aiplatform.reasoningEngines.runtimeRevisions.streamQuery`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:streamQuery`
- Streams queries using a reasoning engine.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1StreamQueryReasoningEngineRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-12.md#googlecloudaiplatformv1streamqueryreasoningenginerequest), [`GoogleCloudAiplatformV1beta1StreamQueryReasoningEngineRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-24.md#googlecloudaiplatformv1beta1streamqueryreasoningenginerequest); Response: `GoogleApiHttpBody`

### `aiplatform.reasoningEngines.sandboxEnvironmentSnapshots.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes the specific SandboxEnvironmentSnapshot.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.reasoningEngines.sandboxEnvironmentSnapshots.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets details of the specific SandboxEnvironmentSnapshot.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1SandboxEnvironmentSnapshot` (v1)](../../rest-schemas/aiplatform/aiplatform-10.md#googlecloudaiplatformv1sandboxenvironmentsnapshot), [`GoogleCloudAiplatformV1beta1SandboxEnvironmentSnapshot` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-23.md#googlecloudaiplatformv1beta1sandboxenvironmentsnapshot)

### `aiplatform.reasoningEngines.sandboxEnvironmentSnapshots.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+parent}/sandboxEnvironmentSnapshots`
- Lists SandboxEnvironmentSnapshots in a given reasoning engine.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1ListSandboxEnvironmentSnapshotsResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-8.md#googlecloudaiplatformv1listsandboxenvironmentsnapshotsresponse), [`GoogleCloudAiplatformV1beta1ListSandboxEnvironmentSnapshotsResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-19.md#googlecloudaiplatformv1beta1listsandboxenvironmentsnapshotsresponse)

### `aiplatform.reasoningEngines.sandboxEnvironmentSnapshots.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.reasoningEngines.sandboxEnvironmentSnapshots.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### Example request

Generated from the Discovery entry of `aiplatform.projects.locations.voices.list` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/projects/PROJECT/locations/LOCATION/voices:list HTTP/1.1
Host: aiplatform.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `aiplatform.projects.locations.voices.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent that owns this collection of voices. Format: `projects/{project}/locations/{location}` Supported only by the Vertex API. |
| `accent` | query | repeated string | no | Optional. Filter by accent description (e.g. "American", "British"). Case-insensitive exact match. If multiple values are specified, matches voices with any of the specified accents (OR). |
| `context` | query | repeated string | no | Optional. Filter by intended context or domain (e.g. "News, Commercial"). Case-insensitive exact match. If multiple values are specified, matches voices with any of the specified contexts (OR). |
| `gender` | query | repeated string | no | Optional. Filter by gender presentation (e.g. "female", "male", "neutral"). Case-insensitive exact match. If multiple values are specified, matches voices with any of the specified genders (OR). |
| `languageCode` | query | repeated string | no | Optional. Filter by BCP-47 language code (e.g. "en-US"). Case-insensitive exact match. If multiple values are specified, matches voices with any of the specified language codes (OR). |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of voices to return per page. The service may return fewer than this value. If unspecified, at most 50 voices are returned. The maximum value is 1000; values above 1000 are coerced to 1000. |
| `pageToken` | query | string | no | A page token, received from a previous call to list voices. Provide this to retrieve the subsequent page. When paginating, all filter query parameters (`language_code`, `region_code`, `accent`, `persona`, `context`, `gender`, `pitch`, `type`, and `search`) must match the call that returned this token; otherwise the request fails with `INVALID_ARGUMENT`. `page_size` may change between pages. In the REST JSON response the field is `nextPageToken` (`GoogleLearningVertexApiInteractionsV1ListVoicesResponse`); pass its value as `pageToken`. `page_size` in the description is the `pageSize` parameter. |
| `persona` | query | repeated string | no | Optional. Filter by vocal persona (e.g. "Warm, Friendly"). Case-insensitive exact match. If multiple values are specified, matches voices with any of the specified personas (OR). |
| `pitch` | query | repeated string | no | Optional. Filter by vocal pitch. Accepts `"low"`, `"medium"`, `"high"` (case-insensitive). If multiple values are specified, matches voices with any of the specified pitches (OR). |
| `regionCode` | query | repeated string | no | Optional. Filter by ISO 3166-1 alpha-2 or UN M.49 region code (e.g. "US", "001"). Case-insensitive exact match. If multiple values are specified, matches voices with any of the specified region codes (OR). |
| `search` | query | string | no | Optional. Free-text substring search query matched case-insensitively against both `display_name` and `description`. Maximum 2048 bytes. |
| `type` | query | repeated string | no | Optional. Filter by voice type. Accepts `"prebuilt"`, `"replicated"`, `"prompted"` (case-insensitive). If multiple values are specified, matches voices with any of the specified types (OR). |

### `aiplatform.projects.modelGardenEula.accept` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project requesting access for named model. The format is `projects/{project}`. |

### `aiplatform.projects.modelGardenEula.check` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project requesting access for named model. The format is `projects/{project}`. |

### `aiplatform.projects.publishers.models.enableModel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project requesting access for named model. Format: `projects/{project}` |
| `name` | path | string | yes | Required. The name of the PublisherModel resource. Format: `publishers/{publisher}/models/{publisher_model}` |

### `aiplatform.projects.setPublisherModelConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the publisher model, in the format of `projects/{project}/locations/{location}/publishers/{publisher}/models/{model}`. Format for this method (from its `flatPath`): `projects/{projectsId}`. |

### `aiplatform.projects.updateCacheConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Name of the cache config. Format: - `projects/{project}/cacheConfig`. Format for this method (from its `flatPath`): `projects/{projectsId}/cacheConfig`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The list of fields of `cache_config` to update. Supported paths are `disable_cache`, `retention_config` (and its subfields such as `retention_config.retention_type`), and the special value `*`; any other path returns `INVALID_ARGUMENT`. Fields not covered by the mask keep their stored value. If the mask is omitted, it is treated as an implied mask covering the fields populated in `cache_config`, so updating one field never clears another. `retention_config` is covered only when the request carries it. `disable_cache` is always covered: it is a bare `bool`, so the server cannot tell a request that omits it from one that sets it to `false`. `*` requests full replacement of the resource: every settable field is written from the request, clearing `retention_config` when the request omits it. It cannot be combined with other paths. Prefer naming fields explicitly -- a caller that sends `*` without knowing about a field added to `CacheConfig` later would silently reset that field. In the REST URL, send each path in lowerCamelCase: `disableCache`, `retentionConfig`, `retentionConfig.retentionType` (see Notes). |

### `aiplatform.publishers.models.computeTokens` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `endpoint` | path | string | yes | Required. The name of the Endpoint requested to get lists of tokens and token ids. Format for this method (from its `flatPath`): `publishers/{publishersId}/models/{modelsId}`. |

### `aiplatform.publishers.models.countTokens` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `endpoint` | path | string | yes | Required. The name of the Endpoint requested to perform token counting. Format for this method (from its `flatPath`): `publishers/{publishersId}/models/{modelsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `aiplatform.publishers.models.fetchPredictOperation` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `endpoint` | path | string | yes | Required. The name of the Endpoint requested to serve the prediction. Format for this method (from its `flatPath`): `publishers/{publishersId}/models/{modelsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `aiplatform.publishers.models.generateContent` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `model` | path | string | yes | Required. The fully qualified name of the publisher model or tuned model endpoint to use. Format for this method (from its `flatPath`): `publishers/{publishersId}/models/{modelsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `aiplatform.publishers.models.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the PublisherModel resource. Format: `publishers/{publisher}/models/{publisher_model}` Format for this method (from its `flatPath`): `publishers/{publishersId}/models/{modelsId}`. |
| `huggingFaceToken` | query | string | no | Optional. Token used to access Hugging Face gated models. |
| `isHuggingFaceModel` | query | boolean | no | Optional. Boolean indicates whether the requested model is a Hugging Face model. |
| `languageCode` | query | string | no | Optional. The IETF BCP-47 language code representing the language in which the publisher model's text information should be written in. |
| `view` | query | string enum | no | Optional. PublisherModel view specifying which fields to read. Values: `PUBLISHER_MODEL_VIEW_UNSPECIFIED`, `PUBLISHER_MODEL_VIEW_BASIC`, `PUBLISHER_MODEL_VIEW_FULL`, `PUBLISHER_MODEL_VERSION_VIEW_BASIC`. |
| `includeEquivalentModelGardenModelDeploymentConfigs` | query | boolean | no | Optional. Whether to cnclude the deployment configs from the equivalent Model Garden model if the requested model is a Hugging Face model. Only in v1beta1 (not in v1). |

### `aiplatform.publishers.models.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the Publisher from which to list the PublisherModels. Format: `publishers/{publisher}` |
| `filter` | query | string | no | Optional. The standard list filter. |
| `languageCode` | query | string | no | Optional. The IETF BCP-47 language code representing the language in which the publisher models' text information should be written in. If not set, by default English (en). |
| `listAllVersions` | query | boolean | no | Optional. List all publisher model versions if the flag is set to true. |
| `orderBy` | query | string | no | Optional. A comma-separated list of fields to order by, sorted in ascending order. Use "desc" after a field name for descending. |
| `pageSize` | query | integer (int32) | no | Optional. The standard list page size. |
| `pageToken` | query | string | no | Optional. The standard list page token. Typically obtained via ListPublisherModelsResponse.next_page_token of the previous ModelGardenService.ListPublisherModels call. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1beta1ListPublisherModelsResponse`); pass its value as `pageToken`. |
| `view` | query | string enum | no | Optional. PublisherModel view specifying which fields to read. Values: `PUBLISHER_MODEL_VIEW_UNSPECIFIED`, `PUBLISHER_MODEL_VIEW_BASIC`, `PUBLISHER_MODEL_VIEW_FULL`, `PUBLISHER_MODEL_VERSION_VIEW_BASIC`. |

### `aiplatform.publishers.models.predict` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `endpoint` | path | string | yes | Required. The name of the Endpoint requested to serve the prediction. Format for this method (from its `flatPath`): `publishers/{publishersId}/models/{modelsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `aiplatform.publishers.models.predictLongRunning` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `endpoint` | path | string | yes | Required. The name of the Endpoint requested to serve the prediction. Format for this method (from its `flatPath`): `publishers/{publishersId}/models/{modelsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `aiplatform.publishers.models.streamGenerateContent` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `model` | path | string | yes | Required. The fully qualified name of the publisher model or tuned model endpoint to use. Format for this method (from its `flatPath`): `publishers/{publishersId}/models/{modelsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `aiplatform.ragCorpora.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `ragCorpora/{ragCorporaId}/operations/{operationsId}`. |

### `aiplatform.ragCorpora.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `ragCorpora/{ragCorporaId}/operations/{operationsId}`. |

### `aiplatform.ragCorpora.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `ragCorpora/{ragCorporaId}/operations/{operationsId}`. |

### `aiplatform.ragCorpora.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `ragCorpora/{ragCorporaId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.ragCorpora.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `ragCorpora/{ragCorporaId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.ragCorpora.ragFiles.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `ragCorpora/{ragCorporaId}/ragFiles/{ragFilesId}/operations/{operationsId}`. |

### `aiplatform.ragCorpora.ragFiles.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `ragCorpora/{ragCorporaId}/ragFiles/{ragFilesId}/operations/{operationsId}`. |

### `aiplatform.ragCorpora.ragFiles.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `ragCorpora/{ragCorporaId}/ragFiles/{ragFilesId}/operations/{operationsId}`. |

### `aiplatform.ragCorpora.ragFiles.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `ragCorpora/{ragCorporaId}/ragFiles/{ragFilesId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.ragCorpora.ragFiles.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `ragCorpora/{ragCorporaId}/ragFiles/{ragFilesId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.ragEngineConfig.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `ragEngineConfig/operations/{operationsId}`. |

### `aiplatform.ragEngineConfig.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `ragEngineConfig/operations/{operationsId}`. |

### `aiplatform.ragEngineConfig.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `ragEngineConfig/operations/{operationsId}`. |

### `aiplatform.ragEngineConfig.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `ragEngineConfig`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.ragEngineConfig.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `ragEngineConfig/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.reasoningEngines.a2a.card` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `a2aEndpoint` | path | string | yes | Required. The http endpoint extracted from the URL path. i.e. `v1/tasks/123` |
| `historyLength` | query | string | no | Optional. The optional query parameter for the getTask endpoint. Mapped from "?history_length=". This indicates how many turns of history to return. If not set, the default value is 0, which means all the history will be returned. |

### `aiplatform.reasoningEngines.a2a.extendedAgentCard` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `a2aEndpoint` | path | string | yes | Required. The http endpoint extracted from the URL path. i.e. `v1/tasks/123` |
| `historyLength` | query | string | no | Optional. The optional query parameter for the getTask endpoint. Mapped from "?history_length=". This indicates how many turns of history to return. If not set, the default value is 0, which means all the history will be returned. |

### `aiplatform.reasoningEngines.a2a.message.send` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}`. |
| `a2aEndpoint` | path | string | yes | Required. The a2a endpoint path, captured from the URL. e.g., v1/message:send |

### `aiplatform.reasoningEngines.a2a.message.stream` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}`. |
| `a2aEndpoint` | path | string | yes | Required. The http endpoint extracted from the URL path. e.g., v1/message:stream. |

### `aiplatform.reasoningEngines.a2a.tasks` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `a2aEndpoint` | path | string | yes | Required. The http endpoint extracted from the URL path. i.e. `v1/tasks/123` |
| `historyLength` | query | string | no | Optional. The optional query parameter for the getTask endpoint. Mapped from "?history_length=". This indicates how many turns of history to return. If not set, the default value is 0, which means all the history will be returned. |

### `aiplatform.reasoningEngines.a2a.tasks.a2aGetReasoningEngine` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `a2aEndpoint` | path | string | yes | Required. The http endpoint extracted from the URL path. i.e. `v1/tasks/123` Format for this method (from its `flatPath`): `tasks/{tasksId}`. |
| `historyLength` | query | string | no | Optional. The optional query parameter for the getTask endpoint. Mapped from "?history_length=". This indicates how many turns of history to return. If not set, the default value is 0, which means all the history will be returned. |

### `aiplatform.reasoningEngines.a2a.tasks.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}`. |
| `a2aEndpoint` | path | string | yes | Required. The a2a endpoint path, captured from the URL. e.g., v1/message:send Format for this method (from its `flatPath`): `tasks/{tasksId}`. |

### `aiplatform.reasoningEngines.a2a.tasks.pushNotificationConfigs` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `a2aEndpoint` | path | string | yes | Required. The http endpoint extracted from the URL path. i.e. `v1/tasks/123` Format for this method (from its `flatPath`): `tasks/{tasksId}/pushNotificationConfigs`. |
| `historyLength` | query | string | no | Optional. The optional query parameter for the getTask endpoint. Mapped from "?history_length=". This indicates how many turns of history to return. If not set, the default value is 0, which means all the history will be returned. |

### `aiplatform.reasoningEngines.a2a.tasks.pushNotificationConfigs.a2aGetReasoningEngine` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `a2aEndpoint` | path | string | yes | Required. The http endpoint extracted from the URL path. i.e. `v1/tasks/123` Format for this method (from its `flatPath`): `tasks/{tasksId}/pushNotificationConfigs/{pushNotificationConfigsId}`. |
| `historyLength` | query | string | no | Optional. The optional query parameter for the getTask endpoint. Mapped from "?history_length=". This indicates how many turns of history to return. If not set, the default value is 0, which means all the history will be returned. |

### `aiplatform.reasoningEngines.a2a.tasks.subscribe` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}`. |
| `a2aEndpoint` | path | string | yes | Required. The http endpoint extracted from the URL path. i.e. `v1/tasks/123:subscribe`. Format for this method (from its `flatPath`): `tasks/{tasksId}`. |

### `aiplatform.reasoningEngines.a2a.v1.card` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `a2aEndpoint` | path | string | yes | Required. The http endpoint extracted from the URL path. i.e. `v1/tasks/123` |
| `historyLength` | query | string | no | Optional. The optional query parameter for the getTask endpoint. Mapped from "?history_length=". This indicates how many turns of history to return. If not set, the default value is 0, which means all the history will be returned. |

### `aiplatform.reasoningEngines.a2a.v1.extendedAgentCard` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `a2aEndpoint` | path | string | yes | Required. The http endpoint extracted from the URL path. i.e. `v1/tasks/123` |
| `historyLength` | query | string | no | Optional. The optional query parameter for the getTask endpoint. Mapped from "?history_length=". This indicates how many turns of history to return. If not set, the default value is 0, which means all the history will be returned. |

### `aiplatform.reasoningEngines.a2a.v1.message.send` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}`. |
| `a2aEndpoint` | path | string | yes | Required. The a2a endpoint path, captured from the URL. e.g., v1/message:send |

### `aiplatform.reasoningEngines.a2a.v1.message.stream` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}`. |
| `a2aEndpoint` | path | string | yes | Required. The http endpoint extracted from the URL path. e.g., v1/message:stream. |

### `aiplatform.reasoningEngines.a2a.v1.tasks` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `a2aEndpoint` | path | string | yes | Required. The http endpoint extracted from the URL path. i.e. `v1/tasks/123` |
| `historyLength` | query | string | no | Optional. The optional query parameter for the getTask endpoint. Mapped from "?history_length=". This indicates how many turns of history to return. If not set, the default value is 0, which means all the history will be returned. |

### `aiplatform.reasoningEngines.a2a.v1.tasks.a2aGetReasoningEngine` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `a2aEndpoint` | path | string | yes | Required. The http endpoint extracted from the URL path. i.e. `v1/tasks/123` Format for this method (from its `flatPath`): `v1/tasks/{tasksId}`. |
| `historyLength` | query | string | no | Optional. The optional query parameter for the getTask endpoint. Mapped from "?history_length=". This indicates how many turns of history to return. If not set, the default value is 0, which means all the history will be returned. |

### `aiplatform.reasoningEngines.a2a.v1.tasks.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}`. |
| `a2aEndpoint` | path | string | yes | Required. The a2a endpoint path, captured from the URL. e.g., v1/message:send Format for this method (from its `flatPath`): `v1/tasks/{tasksId}`. |

### `aiplatform.reasoningEngines.a2a.v1.tasks.pushNotificationConfigs` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `a2aEndpoint` | path | string | yes | Required. The http endpoint extracted from the URL path. i.e. `v1/tasks/123` Format for this method (from its `flatPath`): `v1/tasks/{tasksId}/pushNotificationConfigs`. |
| `historyLength` | query | string | no | Optional. The optional query parameter for the getTask endpoint. Mapped from "?history_length=". This indicates how many turns of history to return. If not set, the default value is 0, which means all the history will be returned. |

### `aiplatform.reasoningEngines.a2a.v1.tasks.pushNotificationConfigs.a2aGetReasoningEngine` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `a2aEndpoint` | path | string | yes | Required. The http endpoint extracted from the URL path. i.e. `v1/tasks/123` Format for this method (from its `flatPath`): `v1/tasks/{tasksId}/pushNotificationConfigs/{pushNotificationConfigsId}`. |
| `historyLength` | query | string | no | Optional. The optional query parameter for the getTask endpoint. Mapped from "?history_length=". This indicates how many turns of history to return. If not set, the default value is 0, which means all the history will be returned. |

### `aiplatform.reasoningEngines.a2a.v1.tasks.subscribe` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}`. |
| `a2aEndpoint` | path | string | yes | Required. The http endpoint extracted from the URL path. i.e. `v1/tasks/123:subscribe`. Format for this method (from its `flatPath`): `v1/tasks/{tasksId}`. |

### `aiplatform.reasoningEngines.asyncQuery` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the ReasoningEngine resource to use. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `aiplatform.reasoningEngines.cancelAsyncQuery` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the ReasoningEngine resource to use. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `aiplatform.reasoningEngines.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | query | string | yes | Required. The resource name of the Location to create the ReasoningEngine in. Format: `projects/{project}/locations/{location}` |

### `aiplatform.reasoningEngines.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the ReasoningEngine resource to be deleted. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `force` | query | boolean | no | Optional. If set to true, child resources of this reasoning engine will also be deleted. Otherwise, the request will fail with FAILED_PRECONDITION error when the reasoning engine has undeleted child resources. |

### `aiplatform.reasoningEngines.examples.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/examples/{examplesId}/operations/{operationsId}`. |

### `aiplatform.reasoningEngines.examples.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/examples/{examplesId}/operations/{operationsId}`. |

### `aiplatform.reasoningEngines.examples.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/examples/{examplesId}/operations/{operationsId}`. |

### `aiplatform.reasoningEngines.examples.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/examples/{examplesId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.reasoningEngines.executeCode` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the sandbox environment to execute. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `aiplatform.reasoningEngines.feedbackEntries.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/feedbackEntries/{feedbackEntriesId}/operations/{operationsId}`. |

### `aiplatform.reasoningEngines.feedbackEntries.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/feedbackEntries/{feedbackEntriesId}/operations/{operationsId}`. |

### `aiplatform.reasoningEngines.feedbackEntries.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/feedbackEntries/{feedbackEntriesId}/operations/{operationsId}`. |

### `aiplatform.reasoningEngines.feedbackEntries.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/feedbackEntries/{feedbackEntriesId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.reasoningEngines.feedbackEntries.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/feedbackEntries/{feedbackEntriesId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.reasoningEngines.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the ReasoningEngine resource. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `aiplatform.reasoningEngines.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `filter` | query | string | no | Optional. The standard list filter. More detail in AIP-160 (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | Optional. The standard list page size. |
| `pageToken` | query | string | no | Optional. The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1ListReasoningEnginesResponse`); pass its value as `pageToken`. |
| `parent` | query | string | yes | Required. The resource name of the Location to list the ReasoningEngines from. Format: `projects/{project}/locations/{location}` |

### `aiplatform.reasoningEngines.memories.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the ReasoningEngine to create the Memory under. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `memoryId` | query | string | no | Optional. The user defined ID to use for memory, which will become the final component of the memory resource name. If not provided, Vertex AI will generate a value for this ID. This value may be up to 63 characters, and valid characters are `[a-z0-9-]`. The first character must be a letter, and the last character must be a letter or number. |

### `aiplatform.reasoningEngines.memories.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the Memory to delete. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/memories/{memoriesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `aiplatform.reasoningEngines.memories.generate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the ReasoningEngine to generate memories for. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `aiplatform.reasoningEngines.memories.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the Memory. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/memories/{memoriesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `aiplatform.reasoningEngines.memories.ingestEvents` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the ReasoningEngine to ingest events to. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `aiplatform.reasoningEngines.memories.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the ReasoningEngine to list the Memories under. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `filter` | query | string | no | Optional. The standard list filter. More detail in AIP-160 (https://google.aip.dev/160). Supported fields: \* `scope` (as a JSON string with equality match only) \* `topics` (i.e. `topics.custom_memory_topic_label: "example topic" OR topics.managed_memory_topic: USER_PREFERENCES`) |
| `orderBy` | query | string | no | Optional. The standard list order by string. If not specified, the default order is `create_time desc`. If specified, the default sorting order of provided fields is ascending. More detail in AIP-132 (https://google.aip.dev/132). Supported fields: \* `create_time` \* `update_time` |
| `pageSize` | query | integer (int32) | no | Optional. The standard list page size. |
| `pageToken` | query | string | no | Optional. The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1beta1ListMemoriesResponse`); pass its value as `pageToken`. |

### `aiplatform.reasoningEngines.memories.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/memories/{memoriesId}/operations/{operationsId}`. |

### `aiplatform.reasoningEngines.memories.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/memories/{memoriesId}/operations/{operationsId}`. |

### `aiplatform.reasoningEngines.memories.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/memories/{memoriesId}/operations/{operationsId}`. |

### `aiplatform.reasoningEngines.memories.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/memories/{memoriesId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.reasoningEngines.memories.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/memories/{memoriesId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.reasoningEngines.memories.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Represents the resource name of the Memory. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/memories/{memoriesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Mask specifying which fields to update. The following fields are immutable: \* `scope` \* `memory_type`. These fields cannot be updated, so do not include them in the mask. In the REST URL, write field paths in lowerCamelCase (see Notes). |

### `aiplatform.reasoningEngines.memories.purge` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the ReasoningEngine to purge memories from. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `aiplatform.reasoningEngines.memories.retrieve` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the ReasoningEngine to retrieve memories from. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `aiplatform.reasoningEngines.memories.retrieveProfiles` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the ReasoningEngine to retrieve profiles from. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `aiplatform.reasoningEngines.memories.revisions.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the Memory Revision to retrieve. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/memories/{memoriesId}/revisions/{revisionsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `aiplatform.reasoningEngines.memories.revisions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Memory to list revisions for. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/memories/{memoriesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `filter` | query | string | no | Optional. The standard list filter. More detail in AIP-160 (https://google.aip.dev/160). Supported fields (equality match only): \* `labels` |
| `pageSize` | query | integer (int32) | no | Optional. The standard list page size. |
| `pageToken` | query | string | no | Optional. The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1beta1ListMemoryRevisionsResponse`); pass its value as `pageToken`. |

### `aiplatform.reasoningEngines.memories.rollback` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the Memory to rollback. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/memories/{memoriesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `aiplatform.reasoningEngines.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/operations/{operationsId}`. |

### `aiplatform.reasoningEngines.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/operations/{operationsId}`. |

### `aiplatform.reasoningEngines.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/operations/{operationsId}`. |

### `aiplatform.reasoningEngines.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.reasoningEngines.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.reasoningEngines.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name of the ReasoningEngine. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Mask specifying which fields to update. |

### `aiplatform.reasoningEngines.query` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the ReasoningEngine resource to use. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `aiplatform.reasoningEngines.runtimeRevisions.a2a.card` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/runtimeRevisions/{runtimeRevisionsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `a2aEndpoint` | path | string | yes | Required. The http endpoint extracted from the URL path. i.e. `v1/tasks/123` |
| `historyLength` | query | string | no | Optional. The optional query parameter for the getTask endpoint. Mapped from "?history_length=". This indicates how many turns of history to return. If not set, the default value is 0, which means all the history will be returned. |

### `aiplatform.reasoningEngines.runtimeRevisions.a2a.extendedAgentCard` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/runtimeRevisions/{runtimeRevisionsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `a2aEndpoint` | path | string | yes | Required. The http endpoint extracted from the URL path. i.e. `v1/tasks/123` |
| `historyLength` | query | string | no | Optional. The optional query parameter for the getTask endpoint. Mapped from "?history_length=". This indicates how many turns of history to return. If not set, the default value is 0, which means all the history will be returned. |

### `aiplatform.reasoningEngines.runtimeRevisions.a2a.message.send` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/runtimeRevisions/{runtimeRevisionsId}`. |
| `a2aEndpoint` | path | string | yes | Required. The a2a endpoint path, captured from the URL. e.g., v1/message:send |

### `aiplatform.reasoningEngines.runtimeRevisions.a2a.message.stream` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/runtimeRevisions/{runtimeRevisionsId}`. |
| `a2aEndpoint` | path | string | yes | Required. The http endpoint extracted from the URL path. e.g., v1/message:stream. |

### `aiplatform.reasoningEngines.runtimeRevisions.a2a.tasks` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/runtimeRevisions/{runtimeRevisionsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `a2aEndpoint` | path | string | yes | Required. The http endpoint extracted from the URL path. i.e. `v1/tasks/123` |
| `historyLength` | query | string | no | Optional. The optional query parameter for the getTask endpoint. Mapped from "?history_length=". This indicates how many turns of history to return. If not set, the default value is 0, which means all the history will be returned. |

### `aiplatform.reasoningEngines.runtimeRevisions.a2a.tasks.a2aGetReasoningEngine` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/runtimeRevisions/{runtimeRevisionsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `a2aEndpoint` | path | string | yes | Required. The http endpoint extracted from the URL path. i.e. `v1/tasks/123` Format for this method (from its `flatPath`): `tasks/{tasksId}`. |
| `historyLength` | query | string | no | Optional. The optional query parameter for the getTask endpoint. Mapped from "?history_length=". This indicates how many turns of history to return. If not set, the default value is 0, which means all the history will be returned. |

### `aiplatform.reasoningEngines.runtimeRevisions.a2a.tasks.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/runtimeRevisions/{runtimeRevisionsId}`. |
| `a2aEndpoint` | path | string | yes | Required. The a2a endpoint path, captured from the URL. e.g., v1/message:send Format for this method (from its `flatPath`): `tasks/{tasksId}`. |

### `aiplatform.reasoningEngines.runtimeRevisions.a2a.tasks.pushNotificationConfigs` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/runtimeRevisions/{runtimeRevisionsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `a2aEndpoint` | path | string | yes | Required. The http endpoint extracted from the URL path. i.e. `v1/tasks/123` Format for this method (from its `flatPath`): `tasks/{tasksId}/pushNotificationConfigs`. |
| `historyLength` | query | string | no | Optional. The optional query parameter for the getTask endpoint. Mapped from "?history_length=". This indicates how many turns of history to return. If not set, the default value is 0, which means all the history will be returned. |

### `aiplatform.reasoningEngines.runtimeRevisions.a2a.tasks.pushNotificationConfigs.a2aGetReasoningEngine` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/runtimeRevisions/{runtimeRevisionsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `a2aEndpoint` | path | string | yes | Required. The http endpoint extracted from the URL path. i.e. `v1/tasks/123` Format for this method (from its `flatPath`): `tasks/{tasksId}/pushNotificationConfigs/{pushNotificationConfigsId}`. |
| `historyLength` | query | string | no | Optional. The optional query parameter for the getTask endpoint. Mapped from "?history_length=". This indicates how many turns of history to return. If not set, the default value is 0, which means all the history will be returned. |

### `aiplatform.reasoningEngines.runtimeRevisions.a2a.tasks.subscribe` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/runtimeRevisions/{runtimeRevisionsId}`. |
| `a2aEndpoint` | path | string | yes | Required. The http endpoint extracted from the URL path. i.e. `v1/tasks/123:subscribe`. Format for this method (from its `flatPath`): `tasks/{tasksId}`. |

### `aiplatform.reasoningEngines.runtimeRevisions.a2a.v1.card` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/runtimeRevisions/{runtimeRevisionsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `a2aEndpoint` | path | string | yes | Required. The http endpoint extracted from the URL path. i.e. `v1/tasks/123` |
| `historyLength` | query | string | no | Optional. The optional query parameter for the getTask endpoint. Mapped from "?history_length=". This indicates how many turns of history to return. If not set, the default value is 0, which means all the history will be returned. |

### `aiplatform.reasoningEngines.runtimeRevisions.a2a.v1.extendedAgentCard` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/runtimeRevisions/{runtimeRevisionsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `a2aEndpoint` | path | string | yes | Required. The http endpoint extracted from the URL path. i.e. `v1/tasks/123` |
| `historyLength` | query | string | no | Optional. The optional query parameter for the getTask endpoint. Mapped from "?history_length=". This indicates how many turns of history to return. If not set, the default value is 0, which means all the history will be returned. |

### `aiplatform.reasoningEngines.runtimeRevisions.a2a.v1.message.send` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/runtimeRevisions/{runtimeRevisionsId}`. |
| `a2aEndpoint` | path | string | yes | Required. The a2a endpoint path, captured from the URL. e.g., v1/message:send |

### `aiplatform.reasoningEngines.runtimeRevisions.a2a.v1.message.stream` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/runtimeRevisions/{runtimeRevisionsId}`. |
| `a2aEndpoint` | path | string | yes | Required. The http endpoint extracted from the URL path. e.g., v1/message:stream. |

### `aiplatform.reasoningEngines.runtimeRevisions.a2a.v1.tasks` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/runtimeRevisions/{runtimeRevisionsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `a2aEndpoint` | path | string | yes | Required. The http endpoint extracted from the URL path. i.e. `v1/tasks/123` |
| `historyLength` | query | string | no | Optional. The optional query parameter for the getTask endpoint. Mapped from "?history_length=". This indicates how many turns of history to return. If not set, the default value is 0, which means all the history will be returned. |

### `aiplatform.reasoningEngines.runtimeRevisions.a2a.v1.tasks.a2aGetReasoningEngine` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/runtimeRevisions/{runtimeRevisionsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `a2aEndpoint` | path | string | yes | Required. The http endpoint extracted from the URL path. i.e. `v1/tasks/123` Format for this method (from its `flatPath`): `v1/tasks/{tasksId}`. |
| `historyLength` | query | string | no | Optional. The optional query parameter for the getTask endpoint. Mapped from "?history_length=". This indicates how many turns of history to return. If not set, the default value is 0, which means all the history will be returned. |

### `aiplatform.reasoningEngines.runtimeRevisions.a2a.v1.tasks.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/runtimeRevisions/{runtimeRevisionsId}`. |
| `a2aEndpoint` | path | string | yes | Required. The a2a endpoint path, captured from the URL. e.g., v1/message:send Format for this method (from its `flatPath`): `v1/tasks/{tasksId}`. |

### `aiplatform.reasoningEngines.runtimeRevisions.a2a.v1.tasks.pushNotificationConfigs` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/runtimeRevisions/{runtimeRevisionsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `a2aEndpoint` | path | string | yes | Required. The http endpoint extracted from the URL path. i.e. `v1/tasks/123` Format for this method (from its `flatPath`): `v1/tasks/{tasksId}/pushNotificationConfigs`. |
| `historyLength` | query | string | no | Optional. The optional query parameter for the getTask endpoint. Mapped from "?history_length=". This indicates how many turns of history to return. If not set, the default value is 0, which means all the history will be returned. |

### `aiplatform.reasoningEngines.runtimeRevisions.a2a.v1.tasks.pushNotificationConfigs.a2aGetReasoningEngine` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/runtimeRevisions/{runtimeRevisionsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `a2aEndpoint` | path | string | yes | Required. The http endpoint extracted from the URL path. i.e. `v1/tasks/123` Format for this method (from its `flatPath`): `v1/tasks/{tasksId}/pushNotificationConfigs/{pushNotificationConfigsId}`. |
| `historyLength` | query | string | no | Optional. The optional query parameter for the getTask endpoint. Mapped from "?history_length=". This indicates how many turns of history to return. If not set, the default value is 0, which means all the history will be returned. |

### `aiplatform.reasoningEngines.runtimeRevisions.a2a.v1.tasks.subscribe` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/runtimeRevisions/{runtimeRevisionsId}`. |
| `a2aEndpoint` | path | string | yes | Required. The http endpoint extracted from the URL path. i.e. `v1/tasks/123:subscribe`. Format for this method (from its `flatPath`): `v1/tasks/{tasksId}`. |

### `aiplatform.reasoningEngines.runtimeRevisions.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/runtimeRevisions/{runtimeRevisionsId}/operations/{operationsId}`. |

### `aiplatform.reasoningEngines.runtimeRevisions.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/runtimeRevisions/{runtimeRevisionsId}/operations/{operationsId}`. |

### `aiplatform.reasoningEngines.runtimeRevisions.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/runtimeRevisions/{runtimeRevisionsId}/operations/{operationsId}`. |

### `aiplatform.reasoningEngines.runtimeRevisions.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/runtimeRevisions/{runtimeRevisionsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.reasoningEngines.runtimeRevisions.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/runtimeRevisions/{runtimeRevisionsId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.reasoningEngines.runtimeRevisions.query` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the ReasoningEngine resource to use. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/runtimeRevisions/{runtimeRevisionsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `aiplatform.reasoningEngines.runtimeRevisions.streamQuery` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the ReasoningEngine resource to use. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/runtimeRevisions/{runtimeRevisionsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `aiplatform.reasoningEngines.sandboxEnvironmentSnapshots.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the SandboxEnvironmentSnapshot to delete. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/sandboxEnvironmentSnapshots/{sandboxEnvironmentSnapshotsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `aiplatform.reasoningEngines.sandboxEnvironmentSnapshots.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the sandbox environment snapshot. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/sandboxEnvironmentSnapshots/{sandboxEnvironmentSnapshotsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `aiplatform.reasoningEngines.sandboxEnvironmentSnapshots.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the reasoning engine to list sandbox environments from. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `filter` | query | string | no | Optional. The standard list filter. More detail in AIP-160 (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of SandboxEnvironmentSnapshots to return. The service may return fewer than this value. If unspecified, at most 100 SandboxEnvironmentSnapshots will be returned. Values above 100 will be coerced to 100. |
| `pageToken` | query | string | no | Optional. The standard list page token, received from a previous `ListSandboxEnvironmentSnapshots` call. Provide this to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1ListSandboxEnvironmentSnapshotsResponse`); pass its value as `pageToken`. |

### `aiplatform.reasoningEngines.sandboxEnvironmentSnapshots.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/sandboxEnvironmentSnapshots/{sandboxEnvironmentSnapshotsId}/operations/{operationsId}`. |

### `aiplatform.reasoningEngines.sandboxEnvironmentSnapshots.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/sandboxEnvironmentSnapshots/{sandboxEnvironmentSnapshotsId}/operations/{operationsId}`. |

## Notes

- Generated from the Discovery document(s) v1, v1beta1 of `aiplatform` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/aiplatform.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261201) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/aiplatform.v1.json, v1beta1 (revision 20261201) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/aiplatform.v1beta1.json). Resources on this page: projects, publishers, ragCorpora, ragEngineConfig, reasoningEngines.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/aiplatform/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Corrected from the Discovery document: the description of `name` in `aiplatform.projects.setPublisherModelConfig` gives the resource name format `projects/{project}/locations/{location}/publishers/{publisher}/models/{model}`, but the path pattern of `name` is `^projects/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `endpoint` in `aiplatform.publishers.models.countTokens` gives the resource name format `projects/{project}/locations/{location}/endpoints/{endpoint}`, but the path pattern of `endpoint` is `^publishers/[^/]+/models/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `endpoint` in `aiplatform.publishers.models.fetchPredictOperation` gives the resource name format `projects/{project}/locations/{location}/endpoints/{endpoint}`, but the path pattern of `endpoint` is `^publishers/[^/]+/models/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `model` in `aiplatform.publishers.models.generateContent` gives the resource name format `projects/{project}/locations/{location}/publishers/*/models/*`, but the path pattern of `model` is `^publishers/[^/]+/models/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `endpoint` in `aiplatform.publishers.models.predict` gives the resource name format `projects/{project}/locations/{location}/endpoints/{endpoint}`, but the path pattern of `endpoint` is `^publishers/[^/]+/models/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `endpoint` in `aiplatform.publishers.models.predictLongRunning` gives the resource name format `projects/{project}/locations/{location}/endpoints/{endpoint}`, but the path pattern of `endpoint` is `^publishers/[^/]+/models/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `model` in `aiplatform.publishers.models.streamGenerateContent` gives the resource name format `projects/{project}/locations/{location}/publishers/*/models/*`, but the path pattern of `model` is `^publishers/[^/]+/models/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.reasoningEngines.a2a.card` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `name` is `^reasoningEngines/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.reasoningEngines.a2a.extendedAgentCard` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `name` is `^reasoningEngines/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.reasoningEngines.a2a.tasks` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `name` is `^reasoningEngines/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.reasoningEngines.a2a.tasks.a2aGetReasoningEngine` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `name` is `^reasoningEngines/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.reasoningEngines.a2a.tasks.pushNotificationConfigs` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `name` is `^reasoningEngines/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.reasoningEngines.a2a.tasks.pushNotificationConfigs.a2aGetReasoningEngine` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `name` is `^reasoningEngines/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.reasoningEngines.a2a.v1.card` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `name` is `^reasoningEngines/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.reasoningEngines.a2a.v1.extendedAgentCard` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `name` is `^reasoningEngines/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.reasoningEngines.a2a.v1.tasks` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `name` is `^reasoningEngines/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.reasoningEngines.a2a.v1.tasks.a2aGetReasoningEngine` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `name` is `^reasoningEngines/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.reasoningEngines.a2a.v1.tasks.pushNotificationConfigs` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `name` is `^reasoningEngines/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.reasoningEngines.a2a.v1.tasks.pushNotificationConfigs.a2aGetReasoningEngine` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `name` is `^reasoningEngines/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.reasoningEngines.asyncQuery` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `name` is `^reasoningEngines/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.reasoningEngines.cancelAsyncQuery` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `name` is `^reasoningEngines/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.reasoningEngines.delete` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `name` is `^reasoningEngines/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.reasoningEngines.executeCode` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `name` is `^reasoningEngines/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.reasoningEngines.get` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `name` is `^reasoningEngines/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `parent` in `aiplatform.reasoningEngines.memories.create` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `parent` is `^reasoningEngines/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.reasoningEngines.memories.delete` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/memories/{memory}`, but the path pattern of `name` is `^reasoningEngines/[^/]+/memories/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `parent` in `aiplatform.reasoningEngines.memories.generate` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `parent` is `^reasoningEngines/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.reasoningEngines.memories.get` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/memories/{memory}`, but the path pattern of `name` is `^reasoningEngines/[^/]+/memories/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `parent` in `aiplatform.reasoningEngines.memories.ingestEvents` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `parent` is `^reasoningEngines/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `parent` in `aiplatform.reasoningEngines.memories.list` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `parent` is `^reasoningEngines/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.reasoningEngines.memories.patch` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/memories/{memory}`, but the path pattern of `name` is `^reasoningEngines/[^/]+/memories/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `parent` in `aiplatform.reasoningEngines.memories.purge` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `parent` is `^reasoningEngines/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `parent` in `aiplatform.reasoningEngines.memories.retrieve` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `parent` is `^reasoningEngines/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `parent` in `aiplatform.reasoningEngines.memories.retrieveProfiles` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `parent` is `^reasoningEngines/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.reasoningEngines.memories.revisions.get` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/memories/{memory}/revisions/{revision}`, but the path pattern of `name` is `^reasoningEngines/[^/]+/memories/[^/]+/revisions/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `parent` in `aiplatform.reasoningEngines.memories.revisions.list` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/memories/{memory}`, but the path pattern of `parent` is `^reasoningEngines/[^/]+/memories/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.reasoningEngines.memories.rollback` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/memories/{memory}`, but the path pattern of `name` is `^reasoningEngines/[^/]+/memories/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.reasoningEngines.patch` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `name` is `^reasoningEngines/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.reasoningEngines.query` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `name` is `^reasoningEngines/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.reasoningEngines.runtimeRevisions.a2a.card` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `name` is `^reasoningEngines/[^/]+/runtimeRevisions/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.reasoningEngines.runtimeRevisions.a2a.extendedAgentCard` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `name` is `^reasoningEngines/[^/]+/runtimeRevisions/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.reasoningEngines.runtimeRevisions.a2a.tasks` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `name` is `^reasoningEngines/[^/]+/runtimeRevisions/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.reasoningEngines.runtimeRevisions.a2a.tasks.a2aGetReasoningEngine` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `name` is `^reasoningEngines/[^/]+/runtimeRevisions/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.reasoningEngines.runtimeRevisions.a2a.tasks.pushNotificationConfigs` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `name` is `^reasoningEngines/[^/]+/runtimeRevisions/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.reasoningEngines.runtimeRevisions.a2a.tasks.pushNotificationConfigs.a2aGetReasoningEngine` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `name` is `^reasoningEngines/[^/]+/runtimeRevisions/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.reasoningEngines.runtimeRevisions.a2a.v1.card` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `name` is `^reasoningEngines/[^/]+/runtimeRevisions/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.reasoningEngines.runtimeRevisions.a2a.v1.extendedAgentCard` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `name` is `^reasoningEngines/[^/]+/runtimeRevisions/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.reasoningEngines.runtimeRevisions.a2a.v1.tasks` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `name` is `^reasoningEngines/[^/]+/runtimeRevisions/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.reasoningEngines.runtimeRevisions.a2a.v1.tasks.a2aGetReasoningEngine` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `name` is `^reasoningEngines/[^/]+/runtimeRevisions/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.reasoningEngines.runtimeRevisions.a2a.v1.tasks.pushNotificationConfigs` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `name` is `^reasoningEngines/[^/]+/runtimeRevisions/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.reasoningEngines.runtimeRevisions.a2a.v1.tasks.pushNotificationConfigs.a2aGetReasoningEngine` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `name` is `^reasoningEngines/[^/]+/runtimeRevisions/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.reasoningEngines.runtimeRevisions.query` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `name` is `^reasoningEngines/[^/]+/runtimeRevisions/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.reasoningEngines.runtimeRevisions.streamQuery` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `name` is `^reasoningEngines/[^/]+/runtimeRevisions/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.reasoningEngines.sandboxEnvironmentSnapshots.delete` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/sandboxEnvironmentSnapshots/{sandbox_environment_snapshot}`, but the path pattern of `name` is `^reasoningEngines/[^/]+/sandboxEnvironmentSnapshots/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.reasoningEngines.sandboxEnvironmentSnapshots.get` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/sandboxEnvironmentSnapshots/{sandbox_environment_snapshot}`, but the path pattern of `name` is `^reasoningEngines/[^/]+/sandboxEnvironmentSnapshots/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `parent` in `aiplatform.reasoningEngines.sandboxEnvironmentSnapshots.list` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `parent` is `^reasoningEngines/[^/]+$`; a value must match the pattern to reach the route.
- Regional endpoints: the Discovery documents (`aiplatform` v1 revision 20261201, v1beta1 revision 20261201) each list 52 endpoints of the form `https://LOCATION-aiplatform.googleapis.com/` (Locational Endpoint) for LOCATION in `africa-south1`, `asia-east1`, `asia-east2`, `asia-northeast1`, `asia-northeast2`, `asia-northeast3`, `asia-south1`, `asia-south2`, `asia-southeast1`, `asia-southeast2`, `asia-southeast3`, `australia-southeast1`, `australia-southeast2`, `eu`, `europe-central2`, `europe-north1`, `europe-north2`, `europe-southwest1`, `europe-west1`, `europe-west10`, `europe-west12`, `europe-west15`, `europe-west2`, `europe-west3`, `europe-west4`, `europe-west6`, `europe-west8`, `europe-west9`, `me-central1`, `me-central2`, `me-west1`, `northamerica-northeast1`, `northamerica-northeast2`, `southamerica-east1`, `southamerica-west1`, `us`, `us-central1`, `us-central2`, `us-east1`, `us-east4`, `us-east5`, `us-east7`, `us-south1`, `us-west1`, `us-west2`, `us-west3`, `us-west4`, `us-west8`, `https://aiplatform.LOCATION.rep.googleapis.com/` (Regional Endpoint) for LOCATION in `eu`, `us` and `https://aiplatform-preprod.LOCATION.rep.googleapis.com/` (Regional Endpoint) for LOCATION in `eu`, `us`. The method URLs above use the global host `https://aiplatform.googleapis.com/`; to send a request through one of these endpoints, replace the host with the endpoint for the resource's location (for example `https://africa-south1-aiplatform.googleapis.com/`) and keep the path.
- Added to the Discovery description: the `pageToken` rows of 13 methods (`aiplatform.projects.locations.voices.list` … `aiplatform.reasoningEngines.sandboxEnvironmentSnapshots.list`) contain the sentence "In the REST JSON response the field is `nextPageToken` (...); pass its value as `pageToken`."; the Discovery descriptions do not say this. The name and the response type come from the same method in the Discovery document.
- Shortened from the Discovery document: the `returnPartialSuccess` description of the `operations.list` methods marked "The generic example `projects/example/locations/-` of the text is omitted" is the common `google.longrunning` text, which says "This can only be `true` when reading across collections. For example, when `parent` is set to `"projects/example/locations/-"`." On those routes the example value does not match the method's `flatPath` (the form of `name` in the table), so it does not fit the route, and neither the Discovery document nor the official docs used here say whether these routes support reading across collections; leave `returnPartialSuccess` unset there unless the product documentation says otherwise (the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise").
- Shortened from the Discovery document: the path variables marked "Shortened from the Discovery description, which gives the resource-name format of another route" have a description whose resource-name format is that of another route of the API; the table omits that format and shows the format from the method's `flatPath`, which is the route that the method's URL takes. The original descriptions are in the Discovery documents under Source.
- Field masks in a REST URL: the descriptions list proto field names in snake_case. In a REST URL the field mask is the JSON form, and the protobuf `field_mask.proto` (tag v33.1, https://github.com/protocolbuffers/protobuf/blob/v33.1/src/google/protobuf/field_mask.proto) says under "JSON Encoding of Field Masks": "In JSON, a field mask is encoded as a single string where paths are separated by a comma. Fields name in each path are converted to/from lower-camel naming conventions.".
- Corrected from the Discovery document: the `a2aEndpoint` descriptions of the a2a methods give examples ("e.g., v1/message:send", "e.g., v1/message:stream.", "i.e. `v1/tasks/123`" and "i.e. `v1/tasks/123:subscribe`.") that do not match the URL of each method. Its `path` ends with `/a2a/{+a2aEndpoint}` followed by a fixed suffix for some methods (such as `:send`), so a value that ends with the suffix repeats it in the URL (`...:send:send`), and its `flatPath` gives the endpoint itself. The value of `a2aEndpoint`, taken from the `flatPath` (the part after `/a2a/`, without the suffix that `path` adds), is: `aiplatform.reasoningEngines.a2a.card`: `card`; `aiplatform.reasoningEngines.a2a.extendedAgentCard`: `extendedAgentCard`; `aiplatform.reasoningEngines.a2a.message.send`: `message`; `aiplatform.reasoningEngines.a2a.message.stream`: `message`; `aiplatform.reasoningEngines.a2a.tasks`: `tasks`; `aiplatform.reasoningEngines.a2a.tasks.a2aGetReasoningEngine`: `tasks/{tasksId}`; `aiplatform.reasoningEngines.a2a.tasks.cancel`: `tasks/{tasksId}`; `aiplatform.reasoningEngines.a2a.tasks.pushNotificationConfigs`: `tasks/{tasksId}/pushNotificationConfigs`; `aiplatform.reasoningEngines.a2a.tasks.pushNotificationConfigs.a2aGetReasoningEngine`: `tasks/{tasksId}/pushNotificationConfigs/{pushNotificationConfigsId}`; `aiplatform.reasoningEngines.a2a.tasks.subscribe`: `tasks/{tasksId}`; `aiplatform.reasoningEngines.a2a.v1.card`: `v1/card`; `aiplatform.reasoningEngines.a2a.v1.extendedAgentCard`: `v1/extendedAgentCard`; `aiplatform.reasoningEngines.a2a.v1.message.send`: `v1/message`; `aiplatform.reasoningEngines.a2a.v1.message.stream`: `v1/message`; `aiplatform.reasoningEngines.a2a.v1.tasks`: `v1/tasks`; `aiplatform.reasoningEngines.a2a.v1.tasks.cancel`: `v1/tasks/{tasksId}`; `aiplatform.reasoningEngines.a2a.v1.tasks.pushNotificationConfigs`: `v1/tasks/{tasksId}/pushNotificationConfigs`; `aiplatform.reasoningEngines.a2a.v1.tasks.pushNotificationConfigs.a2aGetReasoningEngine`: `v1/tasks/{tasksId}/pushNotificationConfigs/{pushNotificationConfigsId}`; `aiplatform.reasoningEngines.runtimeRevisions.a2a.card`: `card`; `aiplatform.reasoningEngines.runtimeRevisions.a2a.extendedAgentCard`: `extendedAgentCard`; `aiplatform.reasoningEngines.runtimeRevisions.a2a.message.send`: `message`; `aiplatform.reasoningEngines.runtimeRevisions.a2a.message.stream`: `message`; `aiplatform.reasoningEngines.runtimeRevisions.a2a.tasks`: `tasks`; `aiplatform.reasoningEngines.runtimeRevisions.a2a.tasks.a2aGetReasoningEngine`: `tasks/{tasksId}`; `aiplatform.reasoningEngines.runtimeRevisions.a2a.tasks.cancel`: `tasks/{tasksId}`; `aiplatform.reasoningEngines.runtimeRevisions.a2a.tasks.pushNotificationConfigs`: `tasks/{tasksId}/pushNotificationConfigs`; `aiplatform.reasoningEngines.runtimeRevisions.a2a.tasks.pushNotificationConfigs.a2aGetReasoningEngine`: `tasks/{tasksId}/pushNotificationConfigs/{pushNotificationConfigsId}`; `aiplatform.reasoningEngines.runtimeRevisions.a2a.tasks.subscribe`: `tasks/{tasksId}`; `aiplatform.reasoningEngines.runtimeRevisions.a2a.v1.card`: `v1/card`; `aiplatform.reasoningEngines.runtimeRevisions.a2a.v1.extendedAgentCard`: `v1/extendedAgentCard`; `aiplatform.reasoningEngines.runtimeRevisions.a2a.v1.message.send`: `v1/message`; `aiplatform.reasoningEngines.runtimeRevisions.a2a.v1.message.stream`: `v1/message`; `aiplatform.reasoningEngines.runtimeRevisions.a2a.v1.tasks`: `v1/tasks`; `aiplatform.reasoningEngines.runtimeRevisions.a2a.v1.tasks.cancel`: `v1/tasks/{tasksId}`; `aiplatform.reasoningEngines.runtimeRevisions.a2a.v1.tasks.pushNotificationConfigs`: `v1/tasks/{tasksId}/pushNotificationConfigs`; `aiplatform.reasoningEngines.runtimeRevisions.a2a.v1.tasks.pushNotificationConfigs.a2aGetReasoningEngine`: `v1/tasks/{tasksId}/pushNotificationConfigs/{pushNotificationConfigsId}`; `aiplatform.reasoningEngines.a2a.v1.tasks.a2aGetReasoningEngine`: `v1/tasks/{tasksId}`; `aiplatform.reasoningEngines.a2a.v1.tasks.subscribe`: `v1/tasks/{tasksId}`; `aiplatform.reasoningEngines.runtimeRevisions.a2a.v1.tasks.a2aGetReasoningEngine`: `v1/tasks/{tasksId}`; `aiplatform.reasoningEngines.runtimeRevisions.a2a.v1.tasks.subscribe`: `v1/tasks/{tasksId}`. The descriptions in the table are verbatim, except that some `a2aEndpoint` cells end with an appended "Format for this method (from its `flatPath`): ..." sentence taken from the `flatPath`.
- Source: https://aiplatform.googleapis.com/$discovery/rest?version=v1, https://aiplatform.googleapis.com/$discovery/rest?version=v1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
