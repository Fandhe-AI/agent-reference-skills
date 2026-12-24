---
source:
  - https://aiplatform.googleapis.com/$discovery/rest?version=v1
  - https://aiplatform.googleapis.com/$discovery/rest?version=v1beta1
---

# Agent Platform API REST API (aiplatform) (part 3/13)

## Signature / Usage

Base URL: `https://aiplatform.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line, and a parameter or parameter enum value that not every listed version has is marked with its versions ("Only in ...", "Values only in some versions"; "No enum values in ..." means that the parameter lists no values in those versions); a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and the other parameter details of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `aiplatform.notebookExecutionJobs.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.notebookExecutionJobs.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.notebookExecutionJobs.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.notebookExecutionJobs.operations.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.notebookExecutionJobs.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.notebookRuntimeTemplates.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.notebookRuntimeTemplates.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.notebookRuntimeTemplates.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.notebookRuntimeTemplates.operations.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.notebookRuntimeTemplates.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.notebookRuntimes.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.notebookRuntimes.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.notebookRuntimes.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.notebookRuntimes.operations.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.notebookRuntimes.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.onlineEvaluators.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.onlineEvaluators.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.onlineEvaluators.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.onlineEvaluators.operations.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.onlineEvaluators.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.operations.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.persistentResources.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.persistentResources.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.persistentResources.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.persistentResources.operations.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.persistentResources.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.pipelineJobs.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.pipelineJobs.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.pipelineJobs.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.pipelineJobs.operations.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.pipelineJobs.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.fetchPublisherModelConfig`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}:fetchPublisherModelConfig`
- Fetches the configs of publisher models.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudAiplatformV1beta1PublisherModelConfig`

### `aiplatform.projects.getCacheConfig`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets a GenAI cache config.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1CacheConfig` (v1)](../../rest-schemas/aiplatform/aiplatform-4.md#googlecloudaiplatformv1cacheconfig), [`GoogleCloudAiplatformV1beta1CacheConfig` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-14.md#googlecloudaiplatformv1beta1cacheconfig)

### `aiplatform.projects.locations.agentAnomalyDetectionScopes.create`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}/agentAnomalyDetectionScopes`
- Creates a new AgentAnomalyDetectionScope.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1AgentAnomalyDetectionScope` (v1)](../../rest-schemas/aiplatform/aiplatform-4.md#googlecloudaiplatformv1agentanomalydetectionscope), [`GoogleCloudAiplatformV1beta1AgentAnomalyDetectionScope` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-14.md#googlecloudaiplatformv1beta1agentanomalydetectionscope); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.agentAnomalyDetectionScopes.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a specific AgentAnomalyDetectionScope.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.agentAnomalyDetectionScopes.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the details of a specific AgentAnomalyDetectionScope.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1AgentAnomalyDetectionScope` (v1)](../../rest-schemas/aiplatform/aiplatform-4.md#googlecloudaiplatformv1agentanomalydetectionscope), [`GoogleCloudAiplatformV1beta1AgentAnomalyDetectionScope` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-14.md#googlecloudaiplatformv1beta1agentanomalydetectionscope)

### `aiplatform.projects.locations.agentAnomalyDetectionScopes.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+parent}/agentAnomalyDetectionScopes`
- Lists AgentAnomalyDetectionScopes in a Location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1ListAgentAnomalyDetectionScopesResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-7.md#googlecloudaiplatformv1listagentanomalydetectionscopesresponse), [`GoogleCloudAiplatformV1beta1ListAgentAnomalyDetectionScopesResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-18.md#googlecloudaiplatformv1beta1listagentanomalydetectionscopesresponse)

### `aiplatform.projects.locations.agents.create`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}/agents`
- Creates an agent.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1Agent` (v1)](../../rest-schemas/aiplatform/aiplatform-4.md#googlecloudaiplatformv1agent), [`GoogleCloudAiplatformV1beta1Agent` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-14.md#googlecloudaiplatformv1beta1agent); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.agents.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes an agent.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.agents.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Retrieves an agent.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1Agent` (v1)](../../rest-schemas/aiplatform/aiplatform-4.md#googlecloudaiplatformv1agent), [`GoogleCloudAiplatformV1beta1Agent` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-14.md#googlecloudaiplatformv1beta1agent)

### `aiplatform.projects.locations.agents.getIamPolicy`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleIamV1Policy`

### `aiplatform.projects.locations.agents.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+parent}/agents`
- Lists the agents in a location that belong to the caller. An agent belongs to the end user recorded as its owner when it was created, so the response holds that caller's agents and no others. It is empty for a caller that is not an end user, and an agent with no recorded owner is listed for nobody.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1ListAgentsResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-7.md#googlecloudaiplatformv1listagentsresponse), [`GoogleCloudAiplatformV1beta1ListAgentsResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-18.md#googlecloudaiplatformv1beta1listagentsresponse)

### `aiplatform.projects.locations.agents.operations.cancel`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.agents.operations.delete`

- Versions: v1beta1
- `DELETE https://aiplatform.googleapis.com/v1beta1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.agents.operations.get`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.agents.operations.list`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.projects.locations.agents.operations.wait`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.agents.patch`

- Versions: v1, v1beta1
- `PATCH https://aiplatform.googleapis.com/v1/{+name}`
- Updates an agent.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1Agent` (v1)](../../rest-schemas/aiplatform/aiplatform-4.md#googlecloudaiplatformv1agent), [`GoogleCloudAiplatformV1beta1Agent` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-14.md#googlecloudaiplatformv1beta1agent); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.agents.search`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+parent}/agents:search`
- Searches the agents in a location that the caller has access to.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1SearchAgentsResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-12.md#googlecloudaiplatformv1searchagentsresponse), [`GoogleCloudAiplatformV1beta1SearchAgentsResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-24.md#googlecloudaiplatformv1beta1searchagentsresponse)

### `aiplatform.projects.locations.agents.setIamPolicy`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy. Can return `NOT_FOUND`, `INVALID_ARGUMENT`, and `PERMISSION_DENIED` errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleIamV1SetIamPolicyRequest`; Response: `GoogleIamV1Policy`

### `aiplatform.projects.locations.agents.tasks.acquireEnvironmentControl`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+task}:acquireEnvironmentControl`
- Gives the user control of the browser in a task's computer-use environment through one live view connection: the environment takes mouse and keyboard input from that connection only, keeps the task's other connections view-only, and refuses the agent's browser actions until ReleaseEnvironmentControl. If that connection closes, or sends no input for two minutes, the environment gives the browser back to the agent. An agent that is mid-turn is told the user is in control and ends its turn. Fails with `FAILED_PRECONDITION` when the task has no running computer-use environment, the environment does not support takeover, or another connection holds the browser, and for callers in a VPC Service Controls perimeter.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudAiplatformV1beta1AcquireEnvironmentControlRequest`; Response: `GoogleCloudAiplatformV1beta1EnvironmentControl`

### `aiplatform.projects.locations.agents.tasks.artifacts.add`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+task}/artifacts:add`
- Adds a file, folder or site stored in Google Drive, OneDrive, SharePoint or another third-party store as an artifact. The service persists `link_json_metadata` to Cloud Storage as a JSON metadata reference (a `.link.json` file), and links it to a parent resource: a task, named by `task`, or a collaborative project, named by `collaborative_project`. This method is idempotent with respect to the linked entity, identified by `link_json_metadata.provider` and `link_json_metadata.source_artifact_id`, or `link_json_metadata.uri` when `source_artifact_id` is unset: adding an entity that the parent already has does not add another artifact, and returns the same `artifact_id`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudAiplatformV1beta1AddArtifactRequest`; Response: `GoogleCloudAiplatformV1beta1AddArtifactResponse`

### `aiplatform.projects.locations.agents.tasks.artifacts.list`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+parent}/artifacts`
- Lists the files and directories in a task's workspace. By default only the immediate children of `path` are returned; set `recursive` to descend into subdirectories. Entries that match `filter` are returned in breadth-first order. While the task's sandbox is running, paths it writes locally are read from the sandbox so the listing reflects files not yet synced to storage; otherwise they are read from storage. Which one served a request is not visible to the caller.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleCloudAiplatformV1beta1ListWorkspaceArtifactsResponse`

### `aiplatform.projects.locations.agents.tasks.artifacts.move`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+parent}/artifacts:move`
- Moves a file, including a `.link.json` link, from `path` in a task's workspace to `destination_path` in `destination_parent`'s workspace.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudAiplatformV1beta1MoveArtifactRequest`; Response: `GoogleCloudAiplatformV1beta1MoveArtifactResponse`

### `aiplatform.projects.locations.agents.tasks.artifacts.preview`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+parent}/artifacts:preview`
- Returns a file converted for a preview, such as a PDF of a .pptx. A server-streaming RPC. The response body is the converted file's bytes, with its media type as the `Content-Type`. The server converts the file as it is stored now, on every call, and stores nothing. A PDF asked for as a PDF is returned as stored. Fails with `INVALID_ARGUMENT` or `FAILED_PRECONDITION` when the file cannot be converted (an unsupported format, too large, or unreadable), with `DEADLINE_EXCEEDED` when the conversion takes too long, and with `UNAVAILABLE` when conversion is busy or not available; the last two may succeed on a retry.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleApiHttpBody`

### `aiplatform.projects.locations.agents.tasks.artifacts.remove`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+parent}/artifacts:remove`
- Deletes a file from a task's workspace. `path` must be an absolute path to a file in the task's workspace, under `/workspace/`, e.g. `/workspace/userdata/input.csv`. A path outside `/workspace/`, including a relative path, or a path with a `..` segment fails with `INVALID_ARGUMENT`. A directory path, or a task in a terminal state, fails with `FAILED_PRECONDITION`. A missing file fails with `NOT_FOUND` unless `allow_missing` is `true`, in which case the call succeeds and changes nothing.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudAiplatformV1beta1RemoveWorkspaceArtifactRequest`; Response: `GoogleCloudAiplatformV1beta1RemoveWorkspaceArtifactResponse`

### `aiplatform.projects.locations.agents.tasks.callMcpTool`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+task}:callMcpTool`
- Calls a tool (MCP `tools/call`) on an MCP server of `task`, for the client that renders an app of the task: an MCP App that a tool call of the task launched, or an HTML app (a Connected HTML App or a Dashboard) generated in the task. `mcp_server` names the app's MCP server. The server admits only MCP servers registered for the agent and in the task's tool scope, and the caller must be the agent's owner. `call_id` tells the two kinds of app apart: an MCP App sets it to the id of the tool call that launched it, and may call only tools that the server's live `tools/list` marks app-visible (`_meta.ui.visibility` includes `app`); an HTML app has no launch record, leaves it unset, and may call any tool the server lists. Errors carry a `google.rpc.ErrorInfo` with domain `aiplatform.googleapis.com` and one of these reasons: \* `MCP_APP_EGRESS_DISABLED` (`FAILED_PRECONDITION`): MCP App actions are turned off in this deployment. \* `MCP_APP_NOT_ENABLED` (`FAILED_PRECONDITION`): MCP App actions are not enabled for this request's project or user yet. \* `MCP_APP_RATE_LIMITED` (`RESOURCE_EXHAUSTED`): the caller has too many MCP App actions in flight. \* `MCP_APP_UNREGISTERED_SERVER` (`PERMISSION_DENIED`): `mcp_server` is not in the task's tool scope or is not registered for the agent. \* `MCP_APP_RESIDENCY_MISMATCH` (`FAILED_PRECONDITION`): the task's location and the egress region of the agent's AI Application disagree. \* `MCP_APP_TOOL_NOT_ALLOWED` (`PERMISSION_DENIED`): the server does not list `tool_name` (as an app-visible tool, when `call_id` is set), or the task scope excludes it. \* `MCP_APP_CONNECTOR_AUTH_REQUIRED` (`PERMISSION_DENIED`): the user has to authorize the server's connector first. \* `MCP_APP_ELICITATION_REQUIRED` (`PERMISSION_DENIED` when the call is not eligible for an automatic answer, `FAILED_PRECONDITION` when it is but the server's confirmation request could not be answered automatically): the call needs a confirmation that was not answered for the user. \* `MCP_APP_HITL_ROUND_CAP_EXCEEDED` (`PERMISSION_DENIED`): the server asked for more confirmations than the server answers. \* `MCP_APP_REDIRECT_REJECTED` (`PERMISSION_DENIED`): the server answered with an HTTP redirect, which is never followed. \* `MCP_APP_RESULT_TOO_LARGE` (`RESOURCE_EXHAUSTED`): the server's response is larger than the limit. \* `MCP_APP_RESULT_DEPTH_EXCEEDED` (`ABORTED`): the server's response nests deeper than the limit; the tool may have run. \* `MCP_APP_UPSTREAM_TIMEOUT` (`DEADLINE_EXCEEDED` before the call was sent to the server, `ABORTED` after; the tool may then have run): the call did not finish before the deadline. \* `MCP_APP_UPSTREAM_FAILED` (`ABORTED` for a failure at the MCP server, when the tool may have run; `FAILED_PRECONDITION`, `PERMISSION_DENIED`, `RESOURCE_EXHAUSTED` or `UNAVAILABLE` for a failure before the server was reached): the MCP server or the Agent Registry failed the request. A malformed request fails with `INVALID_ARGUMENT`, and a caller who is not the agent's owner with `PERMISSION_DENIED`, without a reason.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudAiplatformV1beta1CallMcpToolRequest`; Response: `GoogleCloudAiplatformV1beta1CallMcpToolResponse`

### `aiplatform.projects.locations.agents.tasks.cancel`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}:cancel`
- Deprecated: use `CancelTaskLro` instead. This method keeps the same cancellation semantics but returns `Task` directly, which forecloses the future cascade behaviour on recurring parents that only an `Operation` return type can express. Cancels a task, out-of-band by id. Drains any in-progress work and moves the task to CANCELLED. Use this when there is no active stream (e.g. a scheduled or background task) or when a caller other than the streaming client cancels. A task may also be cancelled in-band via the bidi cancel_task end_request; the two paths are equivalent. Cancellation semantics: \* Idempotent: cancelling an already-terminal task is a no-op that returns the current Task; concurrent/duplicate cancels collapse to one CANCELLED. \* First terminal state wins: once the task is CANCELLED/COMPLETED/FAILED, later cancels have no effect. \* Cancel takes precedence over complete_task: a cancel arriving while (or after) a client half-closes with complete_task still drives the task to CANCELLED rather than letting it finish.
- Deprecated: `deprecated: true` in the Discovery document
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudAiplatformV1beta1CancelTaskRequest`; Response: `GoogleCloudAiplatformV1beta1Task`

### `aiplatform.projects.locations.agents.tasks.create`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+parent}/tasks`
- Creates a task without opening a live channel. Convenient for scheduled/background tasks where the caller does not need to drive the execution interactively; observe progress later via StreamTask (or by reconnecting to CreateTaskBidiStream with a `subscribe_task` request).
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudAiplatformV1beta1Task`; Response: `GoogleCloudAiplatformV1beta1Task`

### `aiplatform.projects.locations.agents.tasks.delete`

- Versions: v1beta1
- `DELETE https://aiplatform.googleapis.com/v1beta1/{+name}`
- Deletes a task. Long-running because deletion cascades: it cancels any active run (WORKING / REQUIRES_ACTION / SUSPENDED tasks are cancelled-then-deleted, not rejected), and cleans up the task's bound resources -- environment, generated artifacts, and the runtime trajectory/sessions. The operation completes when the cascade finishes; on success the response is google.protobuf.Empty.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.agents.tasks.deleteArtifact`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+task}:deleteArtifact`
- Deletes a file from a task's workspace. `path` must be an absolute path to a file under `/workspace/userdata/` (for example, `/workspace/userdata/input.csv`). Paths outside `/workspace/userdata/`, `/workspace/userdata` itself, relative paths, or paths with `.` or `..` segments fail with `INVALID_ARGUMENT`. Directory paths and tasks in a terminal state fail with `FAILED_PRECONDITION`. A missing file fails with `NOT_FOUND` unless `allow_missing` is true, in which case the call succeeds with an empty response.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudAiplatformV1beta1DeleteTaskArtifactRequest`; Response: `GoogleCloudAiplatformV1beta1DeleteTaskArtifactResponse`

### `aiplatform.projects.locations.agents.tasks.download`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}:download`
- Downloads a file. The response body is the file's bytes, with the file's own media type as the `Content-Type` and a `Content-Disposition` that names the file. Media is the default and only representation, so no `alt` parameter is needed. A preview sets `processing_config` and gets a rendition of the file in place of the file, such as a PDF of a .pptx: the response body is the rendition, with its own media type as the `Content-Type` and a `Content-Disposition` name that ends in its extension. Without `processing_config` the response is always the stored file.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GdataMedia`

### `aiplatform.projects.locations.agents.tasks.downloadArtifact`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+task}:downloadArtifact`
- Deprecated: use `ArtifactService.DownloadArtifact` instead. Pass this request's `task` as its `name`, the same `path`, and, for a preview, the same `processing_config.output_mime_type`; the file is served as media through Scotty rather than streamed through this service, without this method's 1 GiB cap. `ArtifactService.PreviewArtifact` also returns a converted file as a stream. This method keeps working unchanged while callers migrate. Downloads a file from a task's workspace as a stream of chunks. A server-streaming RPC. The response body is the file's raw bytes, with the file's own media type as the `Content-Type`. At most 1 GiB. Like ListTaskArtifacts, reads from the running sandbox when there is one, so a file the agent has just written is returned even before it reaches storage.
- Deprecated: `deprecated: true` in the Discovery document
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleApiHttpBody`

### `aiplatform.projects.locations.agents.tasks.fetchEnvironmentIceConfig`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+task}:fetchEnvironmentIceConfig`
- Returns the STUN and TURN servers a client passes to its RTCPeerConnection to stream the screen of a task's computer-use environment. The TURN credentials are short-lived: call it right before SendEnvironmentSdpOffer. This method and the other live view methods (SendEnvironmentSdpOffer, SendEnvironmentIceCandidates, AcquireEnvironmentControl and ReleaseEnvironmentControl) may be temporary on TaskService: the long-term plan is to move them to EnvironmentService. Fails with `FAILED_PRECONDITION` when the task has no computer-use environment, and for callers in a VPC Service Controls perimeter.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudAiplatformV1beta1FetchEnvironmentIceConfigRequest`; Response: `GoogleCloudAiplatformV1beta1FetchEnvironmentIceConfigResponse`

### `aiplatform.projects.locations.agents.tasks.get`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}`
- Gets a task.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleCloudAiplatformV1beta1Task`

### `aiplatform.projects.locations.agents.tasks.list`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+parent}/tasks`
- Lists tasks under a parent. Supports filtering (e.g. by status or assigned_agent) so a surface can show "my tasks".
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleCloudAiplatformV1beta1ListTasksResponse`

### `aiplatform.projects.locations.agents.tasks.listArtifacts`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+task}:listArtifacts`
- Lists the files in a task's workspace. By default only the immediate children of `path` are returned; set `recursive` to descend into subdirectories. Entries are returned in breadth-first order. While the task's sandbox is running, paths it writes locally are read from the sandbox so the listing reflects files not yet synced to storage; otherwise they are read from storage. Which one served a request is not visible to the caller.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleCloudAiplatformV1beta1ListTaskArtifactsResponse`

### `aiplatform.projects.locations.agents.tasks.listEvents`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+task}:listEvents`
- Lists a task's execution events -- trajectory steps, status changes, and task detail and artifact updates -- one page at a time. The unary counterpart of StreamTask with `snapshot` set: it reads the same stored events, in the same order and with the same content, and returns them in pages instead of on a stream, for callers that cannot hold a stream open. Like StreamTask, it reads the task's trajectory from interaction storage and never restores the runtime actor. Unlike StreamTask, it never waits: a task that has not started running yet returns no events. Storage can trail the live stream by a few seconds, so the newest events a participant sees on CreateTaskBidiStream may not be listed yet.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleCloudAiplatformV1beta1ListTaskEventsResponse`

### `aiplatform.projects.locations.agents.tasks.patch`

- Versions: v1beta1
- `PATCH https://aiplatform.googleapis.com/v1beta1/{+name}`
- Updates a task's mutable fields (e.g. schedule, priority, title). Typically allowed while the task is IDLE.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudAiplatformV1beta1Task`; Response: `GoogleCloudAiplatformV1beta1Task`

### `aiplatform.projects.locations.agents.tasks.readMcpAppResource`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+task}:readMcpAppResource`
- Reads a `ui://` resource (MCP `resources/read`) from the MCP server of an MCP App that a tool call of `task` launched, for the client that renders the app. `call_id` names that tool call and `mcp_server` the app's MCP server. The server admits only MCP servers registered for the agent and in the task's tool scope, and serves only resources that the server's live `tools/list` declares in `_meta.ui.resourceUri`. The caller must pass the agent owner check that the other `TaskService` methods apply. Errors carry a `google.rpc.ErrorInfo` with domain `aiplatform.googleapis.com` and one of these reasons: \* `MCP_APP_EGRESS_DISABLED` (`FAILED_PRECONDITION`): MCP App actions are turned off in this deployment. \* `MCP_APP_NOT_ENABLED` (`FAILED_PRECONDITION`): MCP App actions are not enabled for this request's project or user yet. \* `MCP_APP_RATE_LIMITED` (`RESOURCE_EXHAUSTED`): the caller has too many MCP App actions in flight. \* `MCP_APP_UNREGISTERED_SERVER` (`PERMISSION_DENIED`): `mcp_server` is not in the task's tool scope or is not registered for the agent. \* `MCP_APP_RESIDENCY_MISMATCH` (`FAILED_PRECONDITION`): the task's location and the egress region of the agent's AI Application disagree. \* `MCP_APP_RESOURCE_NOT_AUTHORIZED` (`PERMISSION_DENIED`): no app-visible tool of the server declares `uri`. \* `MCP_APP_CONNECTOR_AUTH_REQUIRED` (`PERMISSION_DENIED`): the user has to authorize the server's connector first. \* `MCP_APP_ELICITATION_REQUIRED` (`PERMISSION_DENIED`): the server asked for a confirmation, which a read never answers. \* `MCP_APP_REDIRECT_REJECTED` (`PERMISSION_DENIED`): the server answered with an HTTP redirect, which is never followed. \* `MCP_APP_RESULT_TOO_LARGE` (`RESOURCE_EXHAUSTED`): the server's response is larger than the limit. \* `MCP_APP_RESULT_DEPTH_EXCEEDED` (`RESOURCE_EXHAUSTED`): the server's response nests deeper than the limit. \* `MCP_APP_UPSTREAM_TIMEOUT` (`DEADLINE_EXCEEDED`): the request did not finish before the deadline. \* `MCP_APP_UPSTREAM_FAILED` (`FAILED_PRECONDITION`, `INVALID_ARGUMENT`, `NOT_FOUND`, `PERMISSION_DENIED`, `RESOURCE_EXHAUSTED` or `UNAVAILABLE`): the MCP server or the Agent Registry failed the request; the code says how. A malformed request fails with `INVALID_ARGUMENT`, and a caller the owner check rejects with `PERMISSION_DENIED`, without a reason.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudAiplatformV1beta1ReadMcpAppResourceRequest`; Response: `GoogleCloudAiplatformV1beta1ReadMcpAppResourceResponse`

### `aiplatform.projects.locations.agents.tasks.releaseEnvironmentControl`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+task}:releaseEnvironmentControl`
- Gives control of the browser in a task's computer-use environment back to the agent: the environment stops taking the connection's input and runs the agent's browser actions again. Only the connection that holds the browser can release it; releasing a browser the agent already holds succeeds. The client then sends the user's message that the agent may continue; the agent looks at the page before it acts. Fails with `FAILED_PRECONDITION` when the task has no running computer-use environment, the environment does not support takeover, or another connection holds the browser, and for callers in a VPC Service Controls perimeter.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudAiplatformV1beta1ReleaseEnvironmentControlRequest`; Response: `GoogleCloudAiplatformV1beta1EnvironmentControl`

### `aiplatform.projects.locations.agents.tasks.resume`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}:resume`
- Resumes a suspended task, transitioning it back to an active state (WORKING or QUEUED).
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudAiplatformV1beta1ResumeTaskRequest`; Response: `GoogleCloudAiplatformV1beta1Task`

### `aiplatform.projects.locations.agents.tasks.sendEnvironmentIceCandidates`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+task}:sendEnvironmentIceCandidates`
- Sends the client's ICE candidates for a stream started by SendEnvironmentSdpOffer. Call it as the client gathers candidates. Fails with `NOT_FOUND` when the environment no longer has the connection, for example after the environment was paused, and with `FAILED_PRECONDITION` for callers in a VPC Service Controls perimeter.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudAiplatformV1beta1SendEnvironmentIceCandidatesRequest`; Response: `GoogleCloudAiplatformV1beta1SendEnvironmentIceCandidatesResponse`

### `aiplatform.projects.locations.agents.tasks.sendEnvironmentSdpOffer`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+task}:sendEnvironmentSdpOffer`
- Starts a view-only WebRTC stream of the screen of a task's computer-use environment: passes the client's SDP offer to the environment and returns its SDP answer, its ICE candidates, and a connection id for SendEnvironmentIceCandidates. Fails with `FAILED_PRECONDITION` when the task has no computer-use environment or the environment is not running, for example because it was paused while the agent was idle, and for callers in a VPC Service Controls perimeter. Starting a stream does not resume the environment.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudAiplatformV1beta1SendEnvironmentSdpOfferRequest`; Response: `GoogleCloudAiplatformV1beta1SendEnvironmentSdpOfferResponse`

### `aiplatform.projects.locations.agents.tasks.steer`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}:steer`
- Steers an existing task without opening a bidirectional stream, either by delivering a follow-up client `input` step (the unary counterpart of connecting to `CreateTaskBidiStream` with `subscribe_task` and sending a `TaskClientEvent` carrying `input`) or by triggering an immediate run of a scheduled task (`trigger_now`). The call returns once the steering action is durably accepted, without waiting for the resulting agent turn or triggered run to complete; observe progress via `StreamTask`. Does not displace an active `CreateTaskBidiStream` participant. Behavior when `input` is set (by task status): \* `IDLE`: dispatches a new turn on the task (transitioning it to `WORKING`, or `QUEUED` when deferred admission applies), preserving its prior trajectory, workspace files, approvals, and creation-time `TaskSpec.scope`. \* `WORKING` or `QUEUED`: enqueues the input step in arrival order to be delivered to the runtime before its next model call, without aborting an in-flight tool execution. \* `REQUIRES_ACTION` or `SUSPENDED`: rejected with `FAILED_PRECONDITION`. Resolve pending elicitations via `ElicitationService` and resume suspended tasks via `ResumeTask`. \* Terminal (`COMPLETED`, `FAILED`, `CANCELLED`), scheduled task templates (`Task.spec.schedule` set; steer a concrete spawned run with `input`, or use `trigger_now` on the scheduled task), or live-mode tasks (`INTERACTION_MODE_LIVE`): rejected with `FAILED_PRECONDITION`. Behavior when `trigger_now` is set: \* Active scheduled tasks (`Task.spec.schedule.recurring` with `Task.schedule_state` `SCHEDULE_ACTIVE`, or a pending `Task.spec.schedule.one_off` schedule): fires an immediate scheduled run without waiting for `next_run_time` or the remaining delay. \* Unscheduled tasks, paused or finished schedules (`SCHEDULE_PAUSED`, `SCHEDULE_FINISHED`), `SUSPENDED` schedules, or terminal tasks: rejected with `FAILED_PRECONDITION`. Steering never widens or mutates `Task.spec.scope`. When invoked by a task workload identity, only the target task's direct parent (`parent_task_id`) may steer it.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudAiplatformV1beta1SteerTaskRequest`; Response: `GoogleCloudAiplatformV1beta1SteerTaskResponse`

### `aiplatform.projects.locations.agents.tasks.stream`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}:stream`
- Read-only server-stream of a task's execution by id: trajectory steps and status changes, resumable from a step sequence number. Unlike CreateTaskBidiStream, it does not accept client inputs -- use it to observe or replay a task (the trajectory is not stored on the Task resource). This is the entry point for \*observers\*: it tails the trajectory from interaction storage without restoring the runtime actor, so it adds no restore latency and continues to follow output that a participant driving the task on a CreateTaskBidiStream connection produces. Observe-only clients should prefer this over a subscribe_task connect on CreateTaskBidiStream, which restores the actor and is meant for clients that will send input.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleCloudAiplatformV1beta1TaskServerEventBatch`

### `aiplatform.projects.locations.agents.tasks.suspend`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}:suspend`
- Suspends a task, pausing its active turn or scheduling loop and transitioning the status to SUSPENDED. The underlying runtime session remains resumable.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudAiplatformV1beta1SuspendTaskRequest`; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.agents.tasks.upload`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}:upload`
- Uploads a file. The file is sent as media: post it to this method's URL with an `/upload` prefix, e.g. `/upload/v1beta1/{name}:upload`, carrying `path` as request metadata and the file's bytes as the media content. The task must not be in a terminal state, and an existing file at `path` is replaced. At most 10 GiB.
- Media upload (simple): `POST https://aiplatform.googleapis.com/upload/v1beta1/{+name}:upload` with `uploadType=media` (the body is the file content only) or `uploadType=multipart` (a `multipart/related` body with the JSON metadata part followed by the content part)
- Media upload limits: accepted media types: `*/*`; maximum size: 10737418240 bytes
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudAiplatformV1beta1UploadArtifactRequest`; Response: `GoogleCloudAiplatformV1beta1UploadArtifactResponse`

### `aiplatform.projects.locations.agents.tasks.uploadArtifact`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+task}:uploadArtifact`
- Deprecated: use `ArtifactService.UploadArtifact` instead. Pass this request's `task` as its `name` and the same `path`, and send the file as media to `POST /upload/v1beta1/{name}:upload`. UploadArtifact stores the file through Scotty, takes files up to 10 GiB, and returns the stored `path`; `ArtifactService.ListWorkspaceArtifacts` returns the rest of the file's `TaskArtifactFile`. This method keeps working unchanged while callers migrate. Uploads a file into a task's workspace. A client-streaming RPC: the request body is the file's raw bytes, relayed to storage a chunk at a time, so neither ESF nor this server holds the whole file. A broken connection restarts the upload from zero. `path` must be an absolute path under `/workspace/userdata/`. The task must not be in a terminal state. An existing file at `path` is replaced. At most 1 GiB.
- Deprecated: `deprecated: true` in the Discovery document
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleApiHttpBody`; Response: `GoogleCloudAiplatformV1beta1TaskArtifactFile`

### `aiplatform.projects.locations.agents.testIamPermissions`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a `NOT_FOUND` error. Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleIamV1TestIamPermissionsResponse`

### `aiplatform.projects.locations.apps.operations.cancel`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.apps.operations.delete`

- Versions: v1beta1
- `DELETE https://aiplatform.googleapis.com/v1beta1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.apps.operations.get`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.apps.operations.list`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.projects.locations.apps.operations.wait`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.askContexts`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}:askContexts`
- Agentic Retrieval Ask API for RAG.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1AskContextsRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-4.md#googlecloudaiplatformv1askcontextsrequest), [`GoogleCloudAiplatformV1beta1AskContextsRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-14.md#googlecloudaiplatformv1beta1askcontextsrequest); Response: [`GoogleCloudAiplatformV1AskContextsResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-4.md#googlecloudaiplatformv1askcontextsresponse), [`GoogleCloudAiplatformV1beta1AskContextsResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-14.md#googlecloudaiplatformv1beta1askcontextsresponse)

### `aiplatform.projects.locations.asyncRetrieveContexts`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}:asyncRetrieveContexts`
- Asynchronous API to retrieves relevant contexts for a query.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1AsyncRetrieveContextsRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-4.md#googlecloudaiplatformv1asyncretrievecontextsrequest), [`GoogleCloudAiplatformV1beta1AsyncRetrieveContextsRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-14.md#googlecloudaiplatformv1beta1asyncretrievecontextsrequest); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.augmentPrompt`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}:augmentPrompt`
- Given an input prompt, it returns augmented prompt from vertex rag store to guide LLM towards generating grounded responses.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1AugmentPromptRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-4.md#googlecloudaiplatformv1augmentpromptrequest), [`GoogleCloudAiplatformV1beta1AugmentPromptRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-14.md#googlecloudaiplatformv1beta1augmentpromptrequest); Response: [`GoogleCloudAiplatformV1AugmentPromptResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-4.md#googlecloudaiplatformv1augmentpromptresponse), [`GoogleCloudAiplatformV1beta1AugmentPromptResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-14.md#googlecloudaiplatformv1beta1augmentpromptresponse)

### `aiplatform.projects.locations.batchPredictionJobs.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Cancels a BatchPredictionJob. Starts asynchronous cancellation on the BatchPredictionJob. The server makes the best effort to cancel the job, but success is not guaranteed. Clients can use JobService.GetBatchPredictionJob or other methods to check whether the cancellation succeeded or whether the job completed despite cancellation. On a successful cancellation, the BatchPredictionJob is not deleted;instead its BatchPredictionJob.state is set to `CANCELLED`. Any files already outputted by the job are not deleted.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1CancelBatchPredictionJobRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-4.md#googlecloudaiplatformv1cancelbatchpredictionjobrequest), [`GoogleCloudAiplatformV1beta1CancelBatchPredictionJobRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-15.md#googlecloudaiplatformv1beta1cancelbatchpredictionjobrequest); Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.batchPredictionJobs.create`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}/batchPredictionJobs`
- Creates a BatchPredictionJob. A BatchPredictionJob once created will right away be attempted to start.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1BatchPredictionJob` (v1)](../../rest-schemas/aiplatform/aiplatform-4.md#googlecloudaiplatformv1batchpredictionjob), [`GoogleCloudAiplatformV1beta1BatchPredictionJob` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-14.md#googlecloudaiplatformv1beta1batchpredictionjob); Response: [`GoogleCloudAiplatformV1BatchPredictionJob` (v1)](../../rest-schemas/aiplatform/aiplatform-4.md#googlecloudaiplatformv1batchpredictionjob), [`GoogleCloudAiplatformV1beta1BatchPredictionJob` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-14.md#googlecloudaiplatformv1beta1batchpredictionjob)
- Request body fields that not every version has (Discovery documents): `endpoint`, `modelMonitoringConfig`, `modelMonitoringStatsAnomalies` (v1beta1 only). Send only the fields of the version you call. Output-only response field that not every version has (Discovery documents): `modelMonitoringStatus` (v1beta1 only; defined as `Output only` in the v1beta1 schema, so do not send it in a request body).

### `aiplatform.projects.locations.batchPredictionJobs.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a BatchPredictionJob. Can only be called on jobs that already finished.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.batchPredictionJobs.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets a BatchPredictionJob
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1BatchPredictionJob` (v1)](../../rest-schemas/aiplatform/aiplatform-4.md#googlecloudaiplatformv1batchpredictionjob), [`GoogleCloudAiplatformV1beta1BatchPredictionJob` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-14.md#googlecloudaiplatformv1beta1batchpredictionjob)

### `aiplatform.projects.locations.batchPredictionJobs.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+parent}/batchPredictionJobs`
- Lists BatchPredictionJobs in a Location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1ListBatchPredictionJobsResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-7.md#googlecloudaiplatformv1listbatchpredictionjobsresponse), [`GoogleCloudAiplatformV1beta1ListBatchPredictionJobsResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-18.md#googlecloudaiplatformv1beta1listbatchpredictionjobsresponse)

### `aiplatform.projects.locations.cachedContents.create`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}/cachedContents`
- Creates cached content, this call will initialize the cached content in the data storage, and users need to pay for the cache data storage.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1CachedContent` (v1)](../../rest-schemas/aiplatform/aiplatform-4.md#googlecloudaiplatformv1cachedcontent), [`GoogleCloudAiplatformV1beta1CachedContent` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-15.md#googlecloudaiplatformv1beta1cachedcontent); Response: [`GoogleCloudAiplatformV1CachedContent` (v1)](../../rest-schemas/aiplatform/aiplatform-4.md#googlecloudaiplatformv1cachedcontent), [`GoogleCloudAiplatformV1beta1CachedContent` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-15.md#googlecloudaiplatformv1beta1cachedcontent)

### `aiplatform.projects.locations.cachedContents.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes cached content
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.cachedContents.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets cached content configurations
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1CachedContent` (v1)](../../rest-schemas/aiplatform/aiplatform-4.md#googlecloudaiplatformv1cachedcontent), [`GoogleCloudAiplatformV1beta1CachedContent` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-15.md#googlecloudaiplatformv1beta1cachedcontent)

### `aiplatform.projects.locations.cachedContents.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+parent}/cachedContents`
- Lists cached contents in the parent `projects/{projectsId}/locations/{locationsId}`. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1ListCachedContentsResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-7.md#googlecloudaiplatformv1listcachedcontentsresponse), [`GoogleCloudAiplatformV1beta1ListCachedContentsResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-18.md#googlecloudaiplatformv1beta1listcachedcontentsresponse)

### `aiplatform.projects.locations.cachedContents.patch`

- Versions: v1, v1beta1
- `PATCH https://aiplatform.googleapis.com/v1/{+name}`
- Updates cached content configurations
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1CachedContent` (v1)](../../rest-schemas/aiplatform/aiplatform-4.md#googlecloudaiplatformv1cachedcontent), [`GoogleCloudAiplatformV1beta1CachedContent` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-15.md#googlecloudaiplatformv1beta1cachedcontent); Response: [`GoogleCloudAiplatformV1CachedContent` (v1)](../../rest-schemas/aiplatform/aiplatform-4.md#googlecloudaiplatformv1cachedcontent), [`GoogleCloudAiplatformV1beta1CachedContent` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-15.md#googlecloudaiplatformv1beta1cachedcontent)

### `aiplatform.projects.locations.collaborativeProjects.artifacts.add`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+collaborativeProject}/artifacts:add`
- Adds a file, folder or site stored in Google Drive, OneDrive, SharePoint or another third-party store as an artifact. The service persists `link_json_metadata` to Cloud Storage as a JSON metadata reference (a `.link.json` file), and links it to a parent resource: a task, named by `task`, or a collaborative project, named by `collaborative_project`. This method is idempotent with respect to the linked entity, identified by `link_json_metadata.provider` and `link_json_metadata.source_artifact_id`, or `link_json_metadata.uri` when `source_artifact_id` is unset: adding an entity that the parent already has does not add another artifact, and returns the same `artifact_id`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudAiplatformV1beta1AddArtifactRequest`; Response: `GoogleCloudAiplatformV1beta1AddArtifactResponse`

### `aiplatform.projects.locations.collaborativeProjects.artifacts.list`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+parent}/artifacts`
- Lists the files and directories in a task's workspace. By default only the immediate children of `path` are returned; set `recursive` to descend into subdirectories. Entries that match `filter` are returned in breadth-first order. While the task's sandbox is running, paths it writes locally are read from the sandbox so the listing reflects files not yet synced to storage; otherwise they are read from storage. Which one served a request is not visible to the caller.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleCloudAiplatformV1beta1ListWorkspaceArtifactsResponse`

### `aiplatform.projects.locations.collaborativeProjects.artifacts.preview`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+parent}/artifacts:preview`
- Returns a file converted for a preview, such as a PDF of a .pptx. A server-streaming RPC. The response body is the converted file's bytes, with its media type as the `Content-Type`. The server converts the file as it is stored now, on every call, and stores nothing. A PDF asked for as a PDF is returned as stored. Fails with `INVALID_ARGUMENT` or `FAILED_PRECONDITION` when the file cannot be converted (an unsupported format, too large, or unreadable), with `DEADLINE_EXCEEDED` when the conversion takes too long, and with `UNAVAILABLE` when conversion is busy or not available; the last two may succeed on a retry.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleApiHttpBody`

### `aiplatform.projects.locations.collaborativeProjects.artifacts.remove`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+parent}/artifacts:remove`
- Deletes a file from a task's workspace. `path` must be an absolute path to a file in the task's workspace, under `/workspace/`, e.g. `/workspace/userdata/input.csv`. A path outside `/workspace/`, including a relative path, or a path with a `..` segment fails with `INVALID_ARGUMENT`. A directory path, or a task in a terminal state, fails with `FAILED_PRECONDITION`. A missing file fails with `NOT_FOUND` unless `allow_missing` is `true`, in which case the call succeeds and changes nothing.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudAiplatformV1beta1RemoveWorkspaceArtifactRequest`; Response: `GoogleCloudAiplatformV1beta1RemoveWorkspaceArtifactResponse`

### `aiplatform.projects.locations.collaborativeProjects.create`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+parent}/collaborativeProjects`
- Creates a project owned by the caller.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudAiplatformV1beta1CollaborativeProject`; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.collaborativeProjects.delete`

- Versions: v1beta1
- `DELETE https://aiplatform.googleapis.com/v1beta1/{+name}`
- Deletes a project.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.collaborativeProjects.get`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}`
- Gets a project.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleCloudAiplatformV1beta1CollaborativeProject`

### `aiplatform.projects.locations.collaborativeProjects.getIamPolicy`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleIamV1Policy`

### `aiplatform.projects.locations.collaborativeProjects.list`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+parent}/collaborativeProjects`
- Lists the caller's projects in a location, most recently created first.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleCloudAiplatformV1beta1ListCollaborativeProjectsResponse`

### `aiplatform.projects.locations.collaborativeProjects.memories.batchCreate`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+parent}/memories:batchCreate`
- Creates up to 100 memories. Either every memory is created or none is; the request fails with `ALREADY_EXISTS` if any path is already taken.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudAiplatformV1beta1BatchCreateCollaborativeProjectMemoriesRequest`; Response: `GoogleCloudAiplatformV1beta1BatchCreateCollaborativeProjectMemoriesResponse`

### `aiplatform.projects.locations.collaborativeProjects.memories.batchDelete`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+parent}/memories:batchDelete`
- Deletes up to 100 memories of a project, each as `DeleteCollaborativeProjectMemory` does. Either every memory is deleted or none is; the request fails with `NOT_FOUND` if any memory does not exist or is already deleted, and with `ABORTED` if any `etag` does not match.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudAiplatformV1beta1BatchDeleteCollaborativeProjectMemoriesRequest`; Response: `GoogleCloudAiplatformV1beta1BatchDeleteCollaborativeProjectMemoriesResponse`

### `aiplatform.projects.locations.collaborativeProjects.memories.batchGet`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+parent}/memories:batchGet`
- Gets up to 100 memories of a project, including deleted ones (AIP-164). Either every memory is returned or the request fails; it fails with `NOT_FOUND` if any memory does not exist.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudAiplatformV1beta1BatchGetCollaborativeProjectMemoriesResponse`

### `aiplatform.projects.locations.collaborativeProjects.memories.batchUpdate`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+parent}/memories:batchUpdate`
- Updates up to 100 memories of a project. Either every memory is updated or none is; the request fails with `ABORTED` if any `etag` does not match.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudAiplatformV1beta1BatchUpdateCollaborativeProjectMemoriesRequest`; Response: `GoogleCloudAiplatformV1beta1BatchUpdateCollaborativeProjectMemoriesResponse`

### `aiplatform.projects.locations.collaborativeProjects.memories.create`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+parent}/memories`
- Creates a memory at `collaborative_project_memory.path` in the category named by `collaborative_project_memory.category`. Fails with `ALREADY_EXISTS` if a memory already has that path.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudAiplatformV1beta1CollaborativeProjectMemory`; Response: `GoogleCloudAiplatformV1beta1CollaborativeProjectMemory`

### `aiplatform.projects.locations.collaborativeProjects.memories.delete`

- Versions: v1beta1
- `DELETE https://aiplatform.googleapis.com/v1beta1/{+name}`
- Soft-deletes a memory (AIP-164): sets `delete_time` and excludes it from `ListCollaborativeProjectMemories`, but it remains gettable and can be restored with `UndeleteCollaborativeProjectMemory` until its `purge_time`, when it is permanently removed. Fails with `NOT_FOUND` if the memory does not exist or is already deleted.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleCloudAiplatformV1beta1CollaborativeProjectMemory`

### `aiplatform.projects.locations.collaborativeProjects.memories.get`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}`
- Gets a memory, including a deleted one (AIP-164), so a client can inspect it before calling `UndeleteCollaborativeProjectMemory`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleCloudAiplatformV1beta1CollaborativeProjectMemory`

### `aiplatform.projects.locations.collaborativeProjects.memories.list`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+parent}/memories`
- Lists a project's memories. Excludes deleted memories unless `show_deleted` is set.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleCloudAiplatformV1beta1ListCollaborativeProjectMemoriesResponse`

### `aiplatform.projects.locations.collaborativeProjects.memories.patch`

- Versions: v1beta1
- `PATCH https://aiplatform.googleapis.com/v1beta1/{+name}`
- Updates the editable fields of a memory: `content`, `title` and `summary`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudAiplatformV1beta1CollaborativeProjectMemory`; Response: `GoogleCloudAiplatformV1beta1CollaborativeProjectMemory`

### `aiplatform.projects.locations.collaborativeProjects.memories.undelete`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}:undelete`
- Restores a memory soft-deleted by `DeleteCollaborativeProjectMemory`. If the memory is not deleted, the service responds with `ALREADY_EXISTS` (AIP-164). Fails with `NOT_FOUND` if the memory does not exist or has been purged.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudAiplatformV1beta1UndeleteCollaborativeProjectMemoryRequest`; Response: `GoogleCloudAiplatformV1beta1CollaborativeProjectMemory`

### `aiplatform.projects.locations.collaborativeProjects.operations.cancel`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.collaborativeProjects.operations.delete`

- Versions: v1beta1
- `DELETE https://aiplatform.googleapis.com/v1beta1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.collaborativeProjects.operations.get`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.collaborativeProjects.operations.wait`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.collaborativeProjects.patch`

- Versions: v1beta1
- `PATCH https://aiplatform.googleapis.com/v1beta1/{+name}`
- Updates a project's display name or trusted participants.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudAiplatformV1beta1CollaborativeProject`; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.collaborativeProjects.setIamPolicy`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy. Can return `NOT_FOUND`, `INVALID_ARGUMENT`, and `PERMISSION_DENIED` errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleIamV1SetIamPolicyRequest`; Response: `GoogleIamV1Policy`

### `aiplatform.projects.locations.collaborativeProjects.testIamPermissions`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a `NOT_FOUND` error. Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleIamV1TestIamPermissionsResponse`

### `aiplatform.projects.locations.corroborateContent`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}:corroborateContent`
- Given an input text, it returns a score that evaluates the factuality of the text. It also extracts and returns claims from the text and provides supporting facts.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1CorroborateContentRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-5.md#googlecloudaiplatformv1corroboratecontentrequest), [`GoogleCloudAiplatformV1beta1CorroborateContentRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-15.md#googlecloudaiplatformv1beta1corroboratecontentrequest); Response: [`GoogleCloudAiplatformV1CorroborateContentResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-5.md#googlecloudaiplatformv1corroboratecontentresponse), [`GoogleCloudAiplatformV1beta1CorroborateContentResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-15.md#googlecloudaiplatformv1beta1corroboratecontentresponse)

### `aiplatform.projects.locations.customJobs.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Cancels a CustomJob. Starts asynchronous cancellation on the CustomJob. The server makes a best effort to cancel the job, but success is not guaranteed. Clients can use JobService.GetCustomJob or other methods to check whether the cancellation succeeded or whether the job completed despite cancellation. On successful cancellation, the CustomJob is not deleted; instead it becomes a job with a CustomJob.error value with a google.rpc.Status.code of 1, corresponding to `Code.CANCELLED`, and CustomJob.state is set to `CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1CancelCustomJobRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-4.md#googlecloudaiplatformv1cancelcustomjobrequest), [`GoogleCloudAiplatformV1beta1CancelCustomJobRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-15.md#googlecloudaiplatformv1beta1cancelcustomjobrequest); Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.customJobs.create`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}/customJobs`
- Creates a CustomJob. A created CustomJob right away will be attempted to be run.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1CustomJob` (v1)](../../rest-schemas/aiplatform/aiplatform-5.md#googlecloudaiplatformv1customjob), [`GoogleCloudAiplatformV1beta1CustomJob` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-15.md#googlecloudaiplatformv1beta1customjob); Response: [`GoogleCloudAiplatformV1CustomJob` (v1)](../../rest-schemas/aiplatform/aiplatform-5.md#googlecloudaiplatformv1customjob), [`GoogleCloudAiplatformV1beta1CustomJob` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-15.md#googlecloudaiplatformv1beta1customjob)

### `aiplatform.projects.locations.customJobs.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a CustomJob.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.customJobs.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets a CustomJob.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1CustomJob` (v1)](../../rest-schemas/aiplatform/aiplatform-5.md#googlecloudaiplatformv1customjob), [`GoogleCloudAiplatformV1beta1CustomJob` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-15.md#googlecloudaiplatformv1beta1customjob)

### `aiplatform.projects.locations.customJobs.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+parent}/customJobs`
- Lists CustomJobs in a Location.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1ListCustomJobsResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-7.md#googlecloudaiplatformv1listcustomjobsresponse), [`GoogleCloudAiplatformV1beta1ListCustomJobsResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-18.md#googlecloudaiplatformv1beta1listcustomjobsresponse)

### `aiplatform.projects.locations.customJobs.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.customJobs.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.customJobs.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.customJobs.operations.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.projects.locations.customJobs.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.dataLabelingJobs.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Cancels a DataLabelingJob. Success of cancellation is not guaranteed.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1CancelDataLabelingJobRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-4.md#googlecloudaiplatformv1canceldatalabelingjobrequest), [`GoogleCloudAiplatformV1beta1CancelDataLabelingJobRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-15.md#googlecloudaiplatformv1beta1canceldatalabelingjobrequest); Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.dataLabelingJobs.create`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}/dataLabelingJobs`
- Creates a DataLabelingJob.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1DataLabelingJob` (v1)](../../rest-schemas/aiplatform/aiplatform-5.md#googlecloudaiplatformv1datalabelingjob), [`GoogleCloudAiplatformV1beta1DataLabelingJob` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-15.md#googlecloudaiplatformv1beta1datalabelingjob); Response: [`GoogleCloudAiplatformV1DataLabelingJob` (v1)](../../rest-schemas/aiplatform/aiplatform-5.md#googlecloudaiplatformv1datalabelingjob), [`GoogleCloudAiplatformV1beta1DataLabelingJob` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-15.md#googlecloudaiplatformv1beta1datalabelingjob)

### `aiplatform.projects.locations.dataLabelingJobs.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a DataLabelingJob.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.dataLabelingJobs.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets a DataLabelingJob.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1DataLabelingJob` (v1)](../../rest-schemas/aiplatform/aiplatform-5.md#googlecloudaiplatformv1datalabelingjob), [`GoogleCloudAiplatformV1beta1DataLabelingJob` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-15.md#googlecloudaiplatformv1beta1datalabelingjob)

### `aiplatform.projects.locations.dataLabelingJobs.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+parent}/dataLabelingJobs`
- Lists DataLabelingJobs in a Location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1ListDataLabelingJobsResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-7.md#googlecloudaiplatformv1listdatalabelingjobsresponse), [`GoogleCloudAiplatformV1beta1ListDataLabelingJobsResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-19.md#googlecloudaiplatformv1beta1listdatalabelingjobsresponse)

### `aiplatform.projects.locations.dataLabelingJobs.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.dataLabelingJobs.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.dataLabelingJobs.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.dataLabelingJobs.operations.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### Example request

Generated from the Discovery entry of `aiplatform.notebookExecutionJobs.operations.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/notebookExecutionJobs/NOTEBOOK_EXECUTION_JOB/operations/OPERATION HTTP/1.1
Host: aiplatform.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `aiplatform.notebookExecutionJobs.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `notebookExecutionJobs/{notebookExecutionJobsId}/operations/{operationsId}`. |

### `aiplatform.notebookExecutionJobs.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `notebookExecutionJobs/{notebookExecutionJobsId}/operations/{operationsId}`. |

### `aiplatform.notebookExecutionJobs.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `notebookExecutionJobs/{notebookExecutionJobsId}/operations/{operationsId}`. |

### `aiplatform.notebookExecutionJobs.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `notebookExecutionJobs/{notebookExecutionJobsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.notebookExecutionJobs.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `notebookExecutionJobs/{notebookExecutionJobsId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.notebookRuntimeTemplates.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `notebookRuntimeTemplates/{notebookRuntimeTemplatesId}/operations/{operationsId}`. |

### `aiplatform.notebookRuntimeTemplates.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `notebookRuntimeTemplates/{notebookRuntimeTemplatesId}/operations/{operationsId}`. |

### `aiplatform.notebookRuntimeTemplates.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `notebookRuntimeTemplates/{notebookRuntimeTemplatesId}/operations/{operationsId}`. |

### `aiplatform.notebookRuntimeTemplates.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `notebookRuntimeTemplates/{notebookRuntimeTemplatesId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.notebookRuntimeTemplates.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `notebookRuntimeTemplates/{notebookRuntimeTemplatesId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.notebookRuntimes.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `notebookRuntimes/{notebookRuntimesId}/operations/{operationsId}`. |

### `aiplatform.notebookRuntimes.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `notebookRuntimes/{notebookRuntimesId}/operations/{operationsId}`. |

### `aiplatform.notebookRuntimes.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `notebookRuntimes/{notebookRuntimesId}/operations/{operationsId}`. |

### `aiplatform.notebookRuntimes.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `notebookRuntimes/{notebookRuntimesId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.notebookRuntimes.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `notebookRuntimes/{notebookRuntimesId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.onlineEvaluators.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `onlineEvaluators/{onlineEvaluatorsId}/operations/{operationsId}`. |

### `aiplatform.onlineEvaluators.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `onlineEvaluators/{onlineEvaluatorsId}/operations/{operationsId}`. |

### `aiplatform.onlineEvaluators.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `onlineEvaluators/{onlineEvaluatorsId}/operations/{operationsId}`. |

### `aiplatform.onlineEvaluators.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `onlineEvaluators/{onlineEvaluatorsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.onlineEvaluators.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `onlineEvaluators/{onlineEvaluatorsId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `operations/{operationsId}`. |

### `aiplatform.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `operations/{operationsId}`. |

### `aiplatform.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `operations/{operationsId}`. |

### `aiplatform.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `filter` | query | string | no | The standard list filter. |
| `name` | query | string | no | The name of the operation's parent resource. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. For example, when `parent` is set to `"projects/example/locations/-"`. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. |

### `aiplatform.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.persistentResources.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `persistentResources/{persistentResourcesId}/operations/{operationsId}`. |

### `aiplatform.persistentResources.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `persistentResources/{persistentResourcesId}/operations/{operationsId}`. |

### `aiplatform.persistentResources.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `persistentResources/{persistentResourcesId}/operations/{operationsId}`. |

### `aiplatform.persistentResources.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `persistentResources/{persistentResourcesId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.persistentResources.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `persistentResources/{persistentResourcesId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.pipelineJobs.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `pipelineJobs/{pipelineJobsId}/operations/{operationsId}`. |

### `aiplatform.pipelineJobs.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `pipelineJobs/{pipelineJobsId}/operations/{operationsId}`. |

### `aiplatform.pipelineJobs.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `pipelineJobs/{pipelineJobsId}/operations/{operationsId}`. |

### `aiplatform.pipelineJobs.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `pipelineJobs/{pipelineJobsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.pipelineJobs.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `pipelineJobs/{pipelineJobsId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.projects.fetchPublisherModelConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the publisher model, in the format of `projects/{project}/locations/{location}/publishers/{publisher}/models/{model}`. Format for this method (from its `flatPath`): `projects/{projectsId}`. |

### `aiplatform.projects.getCacheConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the cache config. Format: - `projects/{project}/cacheConfig`. Format for this method (from its `flatPath`): `projects/{projectsId}/cacheConfig`. |

### `aiplatform.projects.locations.agentAnomalyDetectionScopes.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Location to create the AgentAnomalyDetectionScope in. Format: `projects/{project}/locations/{location}` |
| `agentAnomalyDetectionScopeId` | query | string | yes | Required. The ID to use for the AgentAnomalyDetectionScope, which will become the final component of the AgentAnomalyDetectionScope's resource name. This value should be 1-63 characters, and valid characters are /\[a-z\](\[a-z0-9-\]{0,61}\[a-z0-9\])?/. |

### `aiplatform.projects.locations.agentAnomalyDetectionScopes.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the AgentAnomalyDetectionScope resource to be deleted. Format: `projects/{project}/locations/{location}/agentAnomalyDetectionScopes/{agent_anomaly_detection_scope}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agentAnomalyDetectionScopes/{agentAnomalyDetectionScopesId}`. |

### `aiplatform.projects.locations.agentAnomalyDetectionScopes.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the AgentAnomalyDetectionScope resource. Format: `projects/{project}/locations/{location}/agentAnomalyDetectionScopes/{agent_anomaly_detection_scope}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agentAnomalyDetectionScopes/{agentAnomalyDetectionScopesId}`. |

### `aiplatform.projects.locations.agentAnomalyDetectionScopes.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Location to list the AgentAnomalyDetectionScopes from. Format: `projects/{project}/locations/{location}` |
| `pageSize` | query | integer (int32) | no | Optional. The standard list page size. The maximum value is 100; values above 100 will be coerced to 100. If unspecified, at most 10 AgentAnomalyDetectionScopes will be returned. |
| `pageToken` | query | string | no | Optional. The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1ListAgentAnomalyDetectionScopesResponse`); pass its value as `pageToken`. |

### `aiplatform.projects.locations.agents.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the location to create the agent in. Format: `projects/{project}/locations/{location}`. |

### `aiplatform.projects.locations.agents.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the agent to delete. Format: `projects/{project}/locations/{location}/agents/{agent}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}`. |
| `force` | query | boolean | no | Optional. If true, any `Task` belonging to this agent is deleted along with it. If false or unset and the agent still has at least one `Task`, the request fails with `FAILED_PRECONDITION` and nothing is deleted. This governs `Task` and nothing else. Resources the agent owns but a caller never named -- its AI Application and the tenant project bound to it, its Workspace identity, its service-extension binding -- are torn down with the agent on every delete, whatever this field says. |

### `aiplatform.projects.locations.agents.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the agent to retrieve. Format: `projects/{project}/locations/{location}/agents/{agent}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}`. |

### `aiplatform.projects.locations.agents.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `aiplatform.projects.locations.agents.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the location to list agents from. Format: `projects/{project}/locations/{location}`. |
| `filter` | query | string | no | Optional. An AIP-160 (https://google.aip.dev/160) filter over the returned agents. An empty filter returns the unfiltered collection. Supported fields, and the operators each accepts: \* `created` \* `updated` \* `base_agent` \* `metadata.agent_type` `created` and `updated` are timestamps and take an RFC-3339 value, for example `2026-08-01T00:00:00Z`. Supported operators: `=`, `!=`, `<`, `>`, `<=`, `>=`, `:`, `AND`, `OR`, `NOT` (equivalently `-`), and parentheses. Note that `OR` binds more tightly than `AND`, so `a AND b OR c` means `a AND (b OR c)`; parentheses are recommended, not required. `metadata.agent_type` accepts only the value `"default_agent"`, matched exactly: `metadata.agent_type:"default_agent"` selects the caller's default agent, of which there is at most one, and the negated form selects the rest. Any other value is `INVALID_ARGUMENT` rather than an empty page -- `metadata` is an opaque blob, so only this one marker is indexed, and the server cannot answer a question about the others. An agent designated before the server began recording the marker is not matched by the positive form; there is no backfill. `base_agent` accepts `=` and `!=` against the value an agent was created with, and selects only among the agents you own: an agent that belongs to the project rather than to a user is never returned by a filter naming it, including the negated form. An agent created before the server began recording the value is not matched either. Example: `created > "2026-08-01T00:00:00Z" AND updated < "2026-08-09T00:00:00Z"`. IMPORTANT -- `base_agent` and `metadata.agent_type` select only among the agents you own. An agent that belongs to the project rather than to a user is never returned by a filter naming either of them, including a negated one: `base_agent != "some-value"` returns your matching agents and no project-owned agents at all. Filtering on `created` or `updated` alone is unaffected and still spans both. If you want every agent in the project, do not filter on these two fields. Not supported: any field other than those listed above, wildcards other than `field:*`, bare literals with no field name, functions, and the regular-expression operators `=~` and `!~`. A filter that names an unsupported field, exceeds 1000 characters, or nests parentheses more than 5 deep fails with `INVALID_ARGUMENT`. |
| `orderBy` | query | string | no | Optional. A comma-separated list of fields to order by. Supported fields: \* `created` \* `updated` Use `desc` after a field name for descending order. Example: `created desc`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of agents to return. The service may return fewer than this value. The maximum page size is 100; values above 100 will be coerced to 100. If unspecified, the default page size is 10. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous AgentService.ListAgents call. Provide this to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1ListAgentsResponse`); pass its value as `pageToken`. |

### `aiplatform.projects.locations.agents.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.agents.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.agents.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.agents.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.projects.locations.agents.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.projects.locations.agents.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name of the agent. Format: `projects/{project}/locations/{location}/agents/{agent}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The list of fields to update. If not present, all fields are updated. |

### `aiplatform.projects.locations.agents.search` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the location to search agents in. Format: `projects/{project}/locations/{location}`. |
| `filter` | query | string | no | Optional. An AIP-160 (https://google.aip.dev/160) filter over the returned agents. |
| `orderBy` | query | string | no | Optional. A comma-separated list of fields to order by, such as `created desc`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of agents to return. The maximum page size is 100. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous AgentService.SearchAgents call. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1SearchAgentsResponse`); pass its value as `pageToken`. |

### `aiplatform.projects.locations.agents.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}`. |

### `aiplatform.projects.locations.agents.tasks.acquireEnvironmentControl` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `task` | path | string | yes | Required. The task whose environment's browser the user takes. Format: projects/{project}/locations/{location}/agents/{agent}/tasks/{task} |

### `aiplatform.projects.locations.agents.tasks.artifacts.add` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `task` | path | string | yes | Required in the URL (corrected from the Discovery document, which begins with "Optional."; see Notes). The task to link the file to. Format: projects/{project}/locations/{location}/agents/{agent}/tasks/{task} Exactly one of `task` and `collaborative_project` must be set. |

### `aiplatform.projects.locations.agents.tasks.artifacts.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The task or collaborative project whose workspace to list. Format: projects/{project}/locations/{location}/agents/{agent}/tasks/{task} or projects/{project}/locations/{location}/collaborativeProjects/{collaborative_project} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/tasks/{tasksId}`. |
| `filter` | query | string | no | Optional. An AIP-160 filter expression that entries must match, e.g. `type = FILE AND mime_type = "image/*"`. Empty matches every entry. Supported fields: \* `type` -- `FILE` or `DIRECTORY` (see `TaskArtifactFile.Type`), case-sensitive. \* `mime_type` -- a media type in double quotes, e.g. `"text/csv"`. `*` is a wildcard, so `"image/*"` matches every image type. Directories have an empty `mime_type`. Comparisons use `=` or `!=` and combine with `AND`, `OR`, `NOT` (or `-`) and parentheses. A filter that is not valid AIP-160, or that uses another field or operator, is rejected with `INVALID_ARGUMENT`. The filter selects which entries are returned, not which directories are walked: with `recursive`, `type = FILE` still returns the files in subdirectories. |
| `includeHidden` | query | boolean | no | Optional. If `true`, also lists hidden entries, as `ls -a` does: files and directories whose own name starts with `.`, such as `/workspace/.mcp_apps`. With `recursive`, hidden directories are then descended into like any other. If `false` (the default), hidden entries are omitted and, with `recursive`, hidden directories are not descended into. A hidden directory named by `path` itself, e.g. `/workspace/.mcp_apps`, is still listed; only hidden entries below it are omitted. Hidden directories hold the agent runtime's own state, e.g. `/workspace/.gemini/` (tool outputs, generated artifacts), which can be large. Prefer naming the hidden directory you need in `path` over a `recursive` listing of `/workspace` with `include_hidden`. `deliverables/manifest.json` is never listed, whatever this field says: the link files beside it already list what it names. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of entries to return. The service may return fewer than this value, including none on a page that is not the last. If unspecified or 0, at most 100 are returned. The maximum is 1000; values above 1000 are coerced to 1000. A negative value is rejected with `INVALID_ARGUMENT`. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous ListWorkspaceArtifacts call. Provide this to retrieve the subsequent page. When paginating, all other fields of the request except `page_size` must match the call that provided the page token. The workspace is live: the agent can write between pages, so a paged listing is not a snapshot. An entry added during the walk may or may not appear, and one removed may still be listed and then fail to download. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1beta1ListWorkspaceArtifactsResponse`); pass its value as `pageToken`. `page_size` in the description is the `pageSize` parameter. |
| `path` | query | string | no | Optional. Absolute path of the directory to list, e.g. `/workspace/userdata`. Must be `/workspace` or under it, at most 1024 characters, and not contain a `..` segment. Defaults to `/workspace`. |
| `recursive` | query | boolean | no | Optional. If `true`, descends into subdirectories. Results are breadth-first. |

### `aiplatform.projects.locations.agents.tasks.artifacts.move` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The task whose workspace holds the file. Format: projects/{project}/locations/{location}/agents/{agent}/tasks/{task} |

### `aiplatform.projects.locations.agents.tasks.artifacts.preview` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The task or collaborative project whose workspace holds the file. Format: projects/{project}/locations/{location}/agents/{agent}/tasks/{task} or projects/{project}/locations/{location}/collaborativeProjects/{collaborative_project} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/tasks/{tasksId}`. |
| `outputMimeType` | query | string | yes | Required. The media type to convert the file to: \* `application/pdf`: the file as a PDF, e.g. of a .docx, .pptx or .xlsx. \* `application/json`: a spreadsheet, e.g. a .xlsx or .csv, as JSON describing its sheets and cells, from which a client draws the workbook as a grid. |
| `path` | query | string | yes | Required. Absolute path of a file in the task's workspace, e.g. `/workspace/report.pptx`, or, for a collaborative project, under `/workspace/project`, e.g. `/workspace/project/report.pptx`. Must be under `/workspace`, at most 1024 characters, and not contain a `..` segment. Accepts `TaskArtifactFile.path` as-is. |

### `aiplatform.projects.locations.agents.tasks.artifacts.remove` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The task or collaborative project whose workspace holds the file. Format: projects/{project}/locations/{location}/agents/{agent}/tasks/{task} or projects/{project}/locations/{location}/collaborativeProjects/{collaborative_project} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/tasks/{tasksId}`. |

### `aiplatform.projects.locations.agents.tasks.callMcpTool` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `task` | path | string | yes | Required. The task that owns the app (the task whose tool call launched the MCP App, or in which the HTML app was generated), at most 256 bytes long. Format: projects/{project}/locations/{location}/agents/{agent}/tasks/{task} |

### `aiplatform.projects.locations.agents.tasks.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the task to cancel. Format: projects/{project}/locations/{location}/agents/{agent}/tasks/{task} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/tasks/{tasksId}`. |

### `aiplatform.projects.locations.agents.tasks.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent agent that owns this task. Format: projects/{project}/locations/{location}/agents/{agent} |
| `uniqueCreationToken` | query | string | no | Optional. Optional idempotency token to guarantee the task is created only once. Suggest a UUID. A create carrying a token that a live task of the same agent already holds fails with `ALREADY_EXISTS`, naming that task in the response. The token is free again once that task finishes. |
| `userContext.channel` | query | string enum | no | Optional. How the user's input reached the agent. Leave unset when the user talks to the agent directly in an AI-native interface. Values: `CHANNEL_UNSPECIFIED`, `CHAT`, `EMAIL`. |
| `userContext.location` | query | string | no | Optional. The user's coarse, human-readable location, e.g. "Mountain View, CA, US". Must be no more precise than city level; never send street addresses, postal codes, or coordinates. The agent uses it for location-dependent requests, e.g. weather or nearby places. |
| `userContext.timeZone` | query | string | no | Optional. The user's IANA time zone name, e.g. "America/Los_Angeles". The agent uses it to interpret and present dates and times, e.g. to resolve "tomorrow morning". |

### `aiplatform.projects.locations.agents.tasks.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the task to delete. Format: projects/{project}/locations/{location}/agents/{agent}/tasks/{task} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/tasks/{tasksId}`. |
| `operateOnSelf` | query | boolean | no | Optional. Whether to skip cascading deletion to all descendant subtasks. Defaults to false (cascades to all descendants by default). Matches google.cloud.aiplatform.master.CancelTaskRequest.operate_on_self. Behavior: UNSET or false ⇒ cascade: delete this task and every non-terminal descendant (gated by Mendel flag sobi_enable_cascading_delete_task; returns FAILED_PRECONDITION when the flag is OFF and the task has non-terminal children). true ⇒ delete this task only. Each descendant deletion signals the runtime for the live-session case (Actor.OnCancel finalizes trajectory + reclaims sandbox VM) before removing the Sobi DB rows, matching the single-DeleteTask contract. |

### `aiplatform.projects.locations.agents.tasks.deleteArtifact` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `task` | path | string | yes | Required. The task to delete from. Format: projects/{project}/locations/{location}/agents/{agent}/tasks/{task} |

### `aiplatform.projects.locations.agents.tasks.download` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The task or collaborative project to download from. Format: projects/{project}/locations/{location}/agents/{agent}/tasks/{task} or projects/{project}/locations/{location}/collaborativeProjects/{collaborative_project} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/tasks/{tasksId}`. |
| `path` | query | string | yes | Required. Absolute path of a file in the task's workspace, e.g. `/workspace/report.md`, or, for a collaborative project, under `/workspace/project`, e.g. `/workspace/project/report.md`. Must be under `/workspace`, at most 1024 characters, and not contain a `..` segment. Accepts `TaskArtifactFile.path` as-is. |
| `processingConfig.outputMimeType` | query | string | conditional | Required. The media type of the rendition: \* `application/pdf`: the file as a PDF, e.g. of a .docx, .pptx or .xlsx. \* `application/json`: a spreadsheet, e.g. a .xlsx or .csv, as JSON describing its sheets and cells, from which a client draws the workbook as a grid. Any other value fails with `INVALID_ARGUMENT`. |

### `aiplatform.projects.locations.agents.tasks.downloadArtifact` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `task` | path | string | yes | Required. The task to download from. Format: projects/{project}/locations/{location}/agents/{agent}/tasks/{task} |
| `path` | query | string | yes | Required. Absolute path of the file to read, e.g. "/workspace/report.md". Must be under "/workspace", at most 1024 characters, and not contain a ".." segment. |
| `processingConfig.outputMimeType` | query | string | conditional | Required. The media type to return: \* `application/pdf`: the file as a PDF, e.g. a .docx or .pptx. \* `application/json`: a spreadsheet, e.g. a .xlsx, as JSON describing its sheets and cells, from which a client draws the workbook as a grid. Any other value fails with `INVALID_ARGUMENT`. |

### `aiplatform.projects.locations.agents.tasks.fetchEnvironmentIceConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `task` | path | string | yes | Required. The task whose environment the client will stream. Format: projects/{project}/locations/{location}/agents/{agent}/tasks/{task} |

### `aiplatform.projects.locations.agents.tasks.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the task to retrieve. Both name forms are accepted: \* projects/{project}/locations/{location}/agents/{agent}/tasks/{task} \* projects/{project}/locations/{location}/tasks/{task} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/tasks/{tasksId}`. |

### `aiplatform.projects.locations.agents.tasks.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent to list tasks under. Both forms are accepted and scope the listing differently: \* projects/{project}/locations/{location}/agents/{agent} -- tasks assigned to that agent. \* projects/{project}/locations/{location} -- all tasks in the location. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}`. |
| `filter` | query | string | no | Optional. A filter expression, e.g. "status=WORKING". Lineage filters pick how much of a task tree to fetch: \* "parent_task=" -- direct children only, excluding the parent itself (progressive disclosure, one level per call). \* "root_task_id=" -- all descendants at any depth in one flat collection, excluding the root task itself (use `GetTask` for the root). Label filters support filtering by task labels: \* "labels.=" -- match tasks with the given label key and value. Multiple label filters can be combined with AND. Multiple values for the same key can be combined with OR, e.g., "labels.foo=bar OR labels.foo=baz". Status filters restrict the listing to tasks in the given statuses: \* "status=" -- e.g. "status=WORKING". Multiple statuses can be combined with OR, e.g., "status=WORKING OR status=IDLE". Both page normally via `page_size`/`page_token`, and both are ordered by `order_by` (default "create_time desc"), not by tree shape. A `root_task_id` page is therefore not a subtree: a child can arrive before its parent, so the client buffers by `parent_task_id` and renders as parents resolve. |
| `orderBy` | query | string | no | Optional. Sort order, e.g. "create_time desc". The sortable fields are `create_time` and `update_time`. Defaults to "create_time desc". |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of tasks to return. The service may return fewer. If unspecified (or <= 0), at most 50 are returned. The maximum is 100; larger values are capped to 100. |
| `pageToken` | query | string | no | Optional. A page token from a previous ListTasks call. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1beta1ListTasksResponse`); pass its value as `pageToken`. |

### `aiplatform.projects.locations.agents.tasks.listArtifacts` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `task` | path | string | yes | Required. The task whose workspace to list. Format: projects/{project}/locations/{location}/agents/{agent}/tasks/{task} |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of entries to return. The service may return fewer. If unspecified (or <= 0), at most 100 are returned. The maximum is 1000; larger values are capped to 1000. |
| `pageToken` | query | string | no | Optional. A page token from a previous ListTaskArtifacts call. The workspace is live: the agent can write between pages, so a paged listing is not a snapshot. An entry added during the walk may or may not appear, and one removed may still be listed and then fail to download. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1beta1ListTaskArtifactsResponse`); pass its value as `pageToken`. |
| `path` | query | string | no | Optional. Absolute path of the directory to list, e.g. "/workspace/userdata". Must be "/workspace" or under it, at most 1024 characters, and not contain a ".." segment. Defaults to "/workspace". |
| `recursive` | query | boolean | no | Optional. If true, descends into subdirectories. Results are breadth-first. |

### `aiplatform.projects.locations.agents.tasks.listEvents` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `task` | path | string | yes | Required. The task whose events to list. Format: projects/{project}/locations/{location}/agents/{agent}/tasks/{task} |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of events to return. The service may return fewer. If unspecified (or <= 0), at most 100 are returned. The maximum is 1000; larger values are capped to 1000. |
| `pageToken` | query | string | no | Optional. A page token from a previous ListTaskEvents call. Listing continues immediately after the last event of that page. Following `next_page_token` from page to page never skips or repeats an event. This token is the same token that the StreamTask API uses and hence could be used interchangeably. Opaque: pass it back unchanged and send it only to the task it was issued for. A token this call cannot redeem is rejected with INVALID_ARGUMENT rather than listing from the start. When paginating, all other parameters except `page_size` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1beta1ListTaskEventsResponse`); pass its value as `pageToken`. `page_size` in the description is the `pageSize` parameter. |

### `aiplatform.projects.locations.agents.tasks.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Resource name of the task. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/tasks/{tasksId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. The list of fields to update. |

### `aiplatform.projects.locations.agents.tasks.readMcpAppResource` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `task` | path | string | yes | Required. The task whose tool call launched the MCP App, at most 256 bytes long. Format: projects/{project}/locations/{location}/agents/{agent}/tasks/{task} |

### `aiplatform.projects.locations.agents.tasks.releaseEnvironmentControl` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `task` | path | string | yes | Required. The task whose environment's browser goes back to the agent. Format: projects/{project}/locations/{location}/agents/{agent}/tasks/{task} |

### `aiplatform.projects.locations.agents.tasks.resume` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the task to resume. Format: projects/{project}/locations/{location}/agents/{agent}/tasks/{task} |

### `aiplatform.projects.locations.agents.tasks.sendEnvironmentIceCandidates` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `task` | path | string | yes | Required. The task whose environment the stream shows. Format: projects/{project}/locations/{location}/agents/{agent}/tasks/{task} |

### `aiplatform.projects.locations.agents.tasks.sendEnvironmentSdpOffer` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `task` | path | string | yes | Required. The task whose environment to stream. Format: projects/{project}/locations/{location}/agents/{agent}/tasks/{task} |

### `aiplatform.projects.locations.agents.tasks.steer` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the task to steer. Format: projects/{project}/locations/{location}/agents/{agent}/tasks/{task} |

### `aiplatform.projects.locations.agents.tasks.stream` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the task to stream. Format: projects/{project}/locations/{location}/agents/{agent}/tasks/{task} |
| `continuationToken` | query | string | no | Optional. Opaque resume cursor, as issued on TaskServerEvent.continuation_token. Replay continues immediately after the event that carried the token. Takes precedence over next_step_seq_num when both are set. A token this stream cannot redeem is rejected with INVALID_ARGUMENT rather than silently falling back to the numeric cursor, so a client cannot mistake a rejected resume for a replay from the start; reconnect without a token instead. That covers a malformed token, one issued by a connection whose delta streaming differs from this one's (see TaskSpec.delta_streaming), one issued while the server derived task status differently, and any token on a recurring task. A token names a position in the task it was issued on; send it only to that task. It carries no task id, so a token from another task is not rejected, and what it returns is undefined. A token whose position is past the events stored so far is not an error either, because storage can trail the live stream that issued the token: the replay skips everything up to that position, so a snapshot may return no events. |
| `nextStepSeqNum` | query | string (int64) | no | Optional. The next step sequence number to resume from. When zero, streams from the beginning of the available trajectory. |
| `snapshot` | query | boolean | no | Optional. If true, streams only the events produced up to the current point in time and terminates the stream once all existing events are sent, rather than tailing and waiting for future events. |

### `aiplatform.projects.locations.agents.tasks.suspend` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the task to suspend. Format: projects/{project}/locations/{location}/agents/{agent}/tasks/{task} |

### `aiplatform.projects.locations.agents.tasks.upload` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The task or collaborative project to upload to. Format: projects/{project}/locations/{location}/agents/{agent}/tasks/{task} or projects/{project}/locations/{location}/collaborativeProjects/{collaborative_project} |

### `aiplatform.projects.locations.agents.tasks.uploadArtifact` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `task` | path | string | yes | Required. The task to upload into. Format: projects/{project}/locations/{location}/agents/{agent}/tasks/{task} |
| `path` | query | string | yes | Required. Absolute destination path, e.g. "/workspace/userdata/input.csv". Must be under "/workspace/userdata/" and at most 1024 characters; relative paths and paths containing a ".." segment are rejected with INVALID_ARGUMENT. |

### `aiplatform.projects.locations.agents.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}`. |
| `permissions` | query | repeated string | no | The set of permissions to check for the `resource`. Permissions with wildcards (such as `*` or `storage.*`) are not allowed. For more information see IAM Overview (https://cloud.google.com/iam/docs/overview#permissions). |

### `aiplatform.projects.locations.apps.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.apps.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.apps.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.apps.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.projects.locations.apps.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.projects.locations.askContexts` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Location from which to retrieve RagContexts. The users must have permission to make a call in the project. Format: `projects/{project}/locations/{location}`. |

### `aiplatform.projects.locations.asyncRetrieveContexts` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Location from which to retrieve RagContexts. The users must have permission to make a call in the project. Format: `projects/{project}/locations/{location}`. |

### `aiplatform.projects.locations.augmentPrompt` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Location from which to augment prompt. The users must have permission to make a call in the project. Format: `projects/{project}/locations/{location}`. |

### `aiplatform.projects.locations.batchPredictionJobs.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the BatchPredictionJob to cancel. Format: `projects/{project}/locations/{location}/batchPredictionJobs/{batch_prediction_job}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/batchPredictionJobs/{batchPredictionJobsId}`. |

### `aiplatform.projects.locations.batchPredictionJobs.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Location to create the BatchPredictionJob in. Format: `projects/{project}/locations/{location}` |

### `aiplatform.projects.locations.batchPredictionJobs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the BatchPredictionJob resource to be deleted. Format: `projects/{project}/locations/{location}/batchPredictionJobs/{batch_prediction_job}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/batchPredictionJobs/{batchPredictionJobsId}`. |

### `aiplatform.projects.locations.batchPredictionJobs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the BatchPredictionJob resource. Format: `projects/{project}/locations/{location}/batchPredictionJobs/{batch_prediction_job}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/batchPredictionJobs/{batchPredictionJobsId}`. |

### `aiplatform.projects.locations.batchPredictionJobs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Location to list the BatchPredictionJobs from. Format: `projects/{project}/locations/{location}` |
| `filter` | query | string | no | The standard list filter. Supported fields: \* `display_name` supports `=`, `!=` comparisons, and `:` wildcard. \* `model_display_name` supports `=`, `!=` comparisons. \* `state` supports `=`, `!=` comparisons. \* `create_time` supports `=`, `!=`,`<`, `<=`,`>`, `>=` comparisons. `create_time` must be in RFC 3339 format. \* `labels` supports general map functions that is: `labels.key=value` - key:value equality `labels.key:* - key existence Some examples of using the filter are: * `state="JOB_STATE_SUCCEEDED" AND display_name:"my_job\_\*"` * `state!="JOB_STATE_FAILED" OR display_name="my_job"` * `NOT display_name="my_job"` * `create_time>"2021-05-18T00:00:00Z"` * `labels.keyA=valueA` * `labels.keyB:\*\` |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. Typically obtained via ListBatchPredictionJobsResponse.next_page_token of the previous JobService.ListBatchPredictionJobs call. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1ListBatchPredictionJobsResponse`); pass its value as `pageToken`. |
| `readMask` | query | string (google-fieldmask) | no | Mask specifying which fields to read. |

### `aiplatform.projects.locations.cachedContents.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource where the cached content will be created Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `aiplatform.projects.locations.cachedContents.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name referring to the cached content Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/cachedContents/{cachedContentsId}`. |

### `aiplatform.projects.locations.cachedContents.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name referring to the cached content Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/cachedContents/{cachedContentsId}`. |

### `aiplatform.projects.locations.cachedContents.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent, which owns this collection of cached contents. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of cached contents to return. The service may return fewer than this value. If unspecified, some default (under maximum) number of items will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListCachedContents` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListCachedContents` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1ListCachedContentsResponse`); pass its value as `pageToken`. |

### `aiplatform.projects.locations.cachedContents.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. Identifier. The server-generated resource name of the cached content Format: projects/{project}/locations/{location}/cachedContents/{cached_content} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/cachedContents/{cachedContentsId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. The list of fields to update. |

### `aiplatform.projects.locations.collaborativeProjects.artifacts.add` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `collaborativeProject` | path | string | yes | Required in the URL (corrected from the Discovery document, which begins with "Optional."; see Notes). The collaborative project to link the file to. Format: projects/{project}/locations/{location}/collaborativeProjects/{collaborative_project} Exactly one of `task` and `collaborative_project` must be set. |

### `aiplatform.projects.locations.collaborativeProjects.artifacts.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The task or collaborative project whose workspace to list. Format: projects/{project}/locations/{location}/agents/{agent}/tasks/{task} or projects/{project}/locations/{location}/collaborativeProjects/{collaborative_project} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collaborativeProjects/{collaborativeProjectsId}`. |
| `filter` | query | string | no | Optional. An AIP-160 filter expression that entries must match, e.g. `type = FILE AND mime_type = "image/*"`. Empty matches every entry. Supported fields: \* `type` -- `FILE` or `DIRECTORY` (see `TaskArtifactFile.Type`), case-sensitive. \* `mime_type` -- a media type in double quotes, e.g. `"text/csv"`. `*` is a wildcard, so `"image/*"` matches every image type. Directories have an empty `mime_type`. Comparisons use `=` or `!=` and combine with `AND`, `OR`, `NOT` (or `-`) and parentheses. A filter that is not valid AIP-160, or that uses another field or operator, is rejected with `INVALID_ARGUMENT`. The filter selects which entries are returned, not which directories are walked: with `recursive`, `type = FILE` still returns the files in subdirectories. |
| `includeHidden` | query | boolean | no | Optional. If `true`, also lists hidden entries, as `ls -a` does: files and directories whose own name starts with `.`, such as `/workspace/.mcp_apps`. With `recursive`, hidden directories are then descended into like any other. If `false` (the default), hidden entries are omitted and, with `recursive`, hidden directories are not descended into. A hidden directory named by `path` itself, e.g. `/workspace/.mcp_apps`, is still listed; only hidden entries below it are omitted. Hidden directories hold the agent runtime's own state, e.g. `/workspace/.gemini/` (tool outputs, generated artifacts), which can be large. Prefer naming the hidden directory you need in `path` over a `recursive` listing of `/workspace` with `include_hidden`. `deliverables/manifest.json` is never listed, whatever this field says: the link files beside it already list what it names. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of entries to return. The service may return fewer than this value, including none on a page that is not the last. If unspecified or 0, at most 100 are returned. The maximum is 1000; values above 1000 are coerced to 1000. A negative value is rejected with `INVALID_ARGUMENT`. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous ListWorkspaceArtifacts call. Provide this to retrieve the subsequent page. When paginating, all other fields of the request except `page_size` must match the call that provided the page token. The workspace is live: the agent can write between pages, so a paged listing is not a snapshot. An entry added during the walk may or may not appear, and one removed may still be listed and then fail to download. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1beta1ListWorkspaceArtifactsResponse`); pass its value as `pageToken`. `page_size` in the description is the `pageSize` parameter. |
| `path` | query | string | no | Optional. Absolute path of the directory to list, e.g. `/workspace/userdata`. Must be `/workspace` or under it, at most 1024 characters, and not contain a `..` segment. Defaults to `/workspace`. |
| `recursive` | query | boolean | no | Optional. If `true`, descends into subdirectories. Results are breadth-first. |

### `aiplatform.projects.locations.collaborativeProjects.artifacts.preview` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The task or collaborative project whose workspace holds the file. Format: projects/{project}/locations/{location}/agents/{agent}/tasks/{task} or projects/{project}/locations/{location}/collaborativeProjects/{collaborative_project} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collaborativeProjects/{collaborativeProjectsId}`. |
| `outputMimeType` | query | string | yes | Required. The media type to convert the file to: \* `application/pdf`: the file as a PDF, e.g. of a .docx, .pptx or .xlsx. \* `application/json`: a spreadsheet, e.g. a .xlsx or .csv, as JSON describing its sheets and cells, from which a client draws the workbook as a grid. |
| `path` | query | string | yes | Required. Absolute path of a file in the task's workspace, e.g. `/workspace/report.pptx`, or, for a collaborative project, under `/workspace/project`, e.g. `/workspace/project/report.pptx`. Must be under `/workspace`, at most 1024 characters, and not contain a `..` segment. Accepts `TaskArtifactFile.path` as-is. |

### `aiplatform.projects.locations.collaborativeProjects.artifacts.remove` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The task or collaborative project whose workspace holds the file. Format: projects/{project}/locations/{location}/agents/{agent}/tasks/{task} or projects/{project}/locations/{location}/collaborativeProjects/{collaborative_project} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collaborativeProjects/{collaborativeProjectsId}`. |

### `aiplatform.projects.locations.collaborativeProjects.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The location to create the project in. Only `global` is supported. Format: `projects/{project}/locations/global`. |

### `aiplatform.projects.locations.collaborativeProjects.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the project to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collaborativeProjects/{collaborativeProjectsId}`. |

### `aiplatform.projects.locations.collaborativeProjects.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the project. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collaborativeProjects/{collaborativeProjectsId}`. |

### `aiplatform.projects.locations.collaborativeProjects.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collaborativeProjects/{collaborativeProjectsId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `aiplatform.projects.locations.collaborativeProjects.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The location to list projects from. Format: `projects/{project}/locations/global`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of projects to return. The maximum is 100; larger values are coerced to 100. If not set, the default is 50. |
| `pageToken` | query | string | no | Optional. A page token from a previous call. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1beta1ListCollaborativeProjectsResponse`); pass its value as `pageToken`. |

### `aiplatform.projects.locations.collaborativeProjects.memories.batchCreate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project to create the memories in. Format: `projects/{project}/locations/{location}/collaborativeProjects/{collaborative_project}`. |

### `aiplatform.projects.locations.collaborativeProjects.memories.batchDelete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project the memories belong to. Format: `projects/{project}/locations/{location}/collaborativeProjects/{collaborative_project}`. |

### `aiplatform.projects.locations.collaborativeProjects.memories.batchGet` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project the memories belong to. Format: `projects/{project}/locations/{location}/collaborativeProjects/{collaborative_project}`. |
| `names` | query | repeated string | yes | Required. The names of the memories to get, 1 to 100. Every memory must belong to `parent`. Format: `projects/{project}/locations/{location}/collaborativeProjects/{collaborative_project}/memories/{memory}`. |
| `view` | query | string enum | no | Optional. The view of the memories to return (AIP-157). Defaults to `COLLABORATIVE_PROJECT_MEMORY_VIEW_FULL`. Values: `COLLABORATIVE_PROJECT_MEMORY_VIEW_UNSPECIFIED`, `COLLABORATIVE_PROJECT_MEMORY_VIEW_BASIC`, `COLLABORATIVE_PROJECT_MEMORY_VIEW_FULL`. |

### `aiplatform.projects.locations.collaborativeProjects.memories.batchUpdate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project the memories belong to. Format: `projects/{project}/locations/{location}/collaborativeProjects/{collaborative_project}`. |

### `aiplatform.projects.locations.collaborativeProjects.memories.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project to create the memory in. Inside `BatchCreateCollaborativeProjectMemoriesRequest.requests` it may be left empty; if set, it must equal the batch's `parent`. Format: `projects/{project}/locations/{location}/collaborativeProjects/{collaborative_project}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collaborativeProjects/{collaborativeProjectsId}`. |

### `aiplatform.projects.locations.collaborativeProjects.memories.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the memory to delete. Format: `projects/{project}/locations/{location}/collaborativeProjects/{collaborative_project}/memories/{memory}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collaborativeProjects/{collaborativeProjectsId}/memories/{memoriesId}`. |
| `etag` | query | string | no | Optional. If set, the request fails with `ABORTED` unless this matches the stored memory's `etag`. |

### `aiplatform.projects.locations.collaborativeProjects.memories.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the memory. Format: `projects/{project}/locations/{location}/collaborativeProjects/{collaborative_project}/memories/{memory}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collaborativeProjects/{collaborativeProjectsId}/memories/{memoriesId}`. |
| `view` | query | string enum | no | Optional. The view of the memory to return (AIP-157). Defaults to `COLLABORATIVE_PROJECT_MEMORY_VIEW_FULL`. Values: `COLLABORATIVE_PROJECT_MEMORY_VIEW_UNSPECIFIED`, `COLLABORATIVE_PROJECT_MEMORY_VIEW_BASIC`, `COLLABORATIVE_PROJECT_MEMORY_VIEW_FULL`. |

### `aiplatform.projects.locations.collaborativeProjects.memories.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project whose memories to list. Format: `projects/{project}/locations/{location}/collaborativeProjects/{collaborative_project}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collaborativeProjects/{collaborativeProjectsId}`. |
| `filter` | query | string | no | Optional. A single predicate on `category`, for example `category = "knowledge"` or `category != "knowledge"`. Any other filter fails with `INVALID_ARGUMENT`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of memories to return. The maximum is 100; larger values are coerced to 100. If not set, the default is 50. Negative values fail with `INVALID_ARGUMENT`. |
| `pageToken` | query | string | no | Optional. A page token from a previous call. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1beta1ListCollaborativeProjectMemoriesResponse`); pass its value as `pageToken`. |
| `showDeleted` | query | boolean | no | Optional. If true, deleted memories are included in the results (AIP-164). Defaults to false. |
| `view` | query | string enum | no | Optional. The view of the memories to return (AIP-157). Defaults to `COLLABORATIVE_PROJECT_MEMORY_VIEW_BASIC`. `COLLABORATIVE_PROJECT_MEMORY_VIEW_FULL` is not supported; use `GetCollaborativeProjectMemory` for the full memory. Values: `COLLABORATIVE_PROJECT_MEMORY_VIEW_UNSPECIFIED`, `COLLABORATIVE_PROJECT_MEMORY_VIEW_BASIC`, `COLLABORATIVE_PROJECT_MEMORY_VIEW_FULL`. |

### `aiplatform.projects.locations.collaborativeProjects.memories.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Resource name of the memory. `{memory}` is opaque and server-assigned. Format: `projects/{project}/locations/{location}/collaborativeProjects/{collaborative_project}/memories/{memory}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collaborativeProjects/{collaborativeProjectsId}/memories/{memoriesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The fields to update: any of `content`, `title` and `summary`, or `*` to replace all three. If not set, every mutable field populated on `collaborative_project_memory` is updated (AIP-134). An empty mask changes nothing. A path naming `category` or `path` is ignored if the value is unchanged and fails with `INVALID_ARGUMENT` otherwise; output-only paths are ignored. |

### `aiplatform.projects.locations.collaborativeProjects.memories.undelete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the memory to restore. Format: `projects/{project}/locations/{location}/collaborativeProjects/{collaborative_project}/memories/{memory}`. |

### `aiplatform.projects.locations.collaborativeProjects.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collaborativeProjects/{collaborativeProjectsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.collaborativeProjects.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collaborativeProjects/{collaborativeProjectsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.collaborativeProjects.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collaborativeProjects/{collaborativeProjectsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.collaborativeProjects.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collaborativeProjects/{collaborativeProjectsId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.projects.locations.collaborativeProjects.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name of the project. The service assigns the final ID segment. Format: `projects/{project}/locations/{location}/collaborativeProjects/{collaborative_project}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collaborativeProjects/{collaborativeProjectsId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. The fields to update: `display_name`, `trusted_participants`, or `*` for both. In the REST URL, send each path in lowerCamelCase: `displayName`, `trustedParticipants` (see Notes). |

### `aiplatform.projects.locations.collaborativeProjects.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collaborativeProjects/{collaborativeProjectsId}`. |

### `aiplatform.projects.locations.collaborativeProjects.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collaborativeProjects/{collaborativeProjectsId}`. |
| `permissions` | query | repeated string | no | The set of permissions to check for the `resource`. Permissions with wildcards (such as `*` or `storage.*`) are not allowed. For more information see IAM Overview (https://cloud.google.com/iam/docs/overview#permissions). |

### `aiplatform.projects.locations.corroborateContent` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Location from which to corroborate text. The users must have permission to make a call in the project. Format: `projects/{project}/locations/{location}`. |

### `aiplatform.projects.locations.customJobs.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the CustomJob to cancel. Format: `projects/{project}/locations/{location}/customJobs/{custom_job}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/customJobs/{customJobsId}`. |

### `aiplatform.projects.locations.customJobs.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Location to create the CustomJob in. Format: `projects/{project}/locations/{location}` |

### `aiplatform.projects.locations.customJobs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the CustomJob resource to be deleted. Format: `projects/{project}/locations/{location}/customJobs/{custom_job}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/customJobs/{customJobsId}`. |

### `aiplatform.projects.locations.customJobs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the CustomJob resource. Format: `projects/{project}/locations/{location}/customJobs/{custom_job}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/customJobs/{customJobsId}`. |

### `aiplatform.projects.locations.customJobs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Location to list the CustomJobs from. Format: `projects/{project}/locations/{location}` |
| `filter` | query | string | no | The standard list filter. Supported fields: \* `display_name` supports `=`, `!=` comparisons, and `:` wildcard. \* `state` supports `=`, `!=` comparisons. \* `create_time` supports `=`, `!=`,`<`, `<=`,`>`, `>=` comparisons. `create_time` must be in RFC 3339 format. \* `labels` supports general map functions that is: `labels.key=value` - key:value equality `labels.key:* - key existence Some examples of using the filter are: * `state="JOB_STATE_SUCCEEDED" AND display_name:"my_job\_\*"` * `state!="JOB_STATE_FAILED" OR display_name="my_job"` * `NOT display_name="my_job"` * `create_time>"2021-05-18T00:00:00Z"` * `labels.keyA=valueA` * `labels.keyB:\*\` |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. Typically obtained via ListCustomJobsResponse.next_page_token of the previous JobService.ListCustomJobs call. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1ListCustomJobsResponse`); pass its value as `pageToken`. |
| `readMask` | query | string (google-fieldmask) | no | Mask specifying which fields to read. |

### `aiplatform.projects.locations.customJobs.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/customJobs/{customJobsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.customJobs.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/customJobs/{customJobsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.customJobs.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/customJobs/{customJobsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.customJobs.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/customJobs/{customJobsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.projects.locations.customJobs.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/customJobs/{customJobsId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.projects.locations.dataLabelingJobs.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the DataLabelingJob. Format: `projects/{project}/locations/{location}/dataLabelingJobs/{data_labeling_job}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataLabelingJobs/{dataLabelingJobsId}`. |

### `aiplatform.projects.locations.dataLabelingJobs.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent of the DataLabelingJob. Format: `projects/{project}/locations/{location}` |

### `aiplatform.projects.locations.dataLabelingJobs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the DataLabelingJob to be deleted. Format: `projects/{project}/locations/{location}/dataLabelingJobs/{data_labeling_job}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataLabelingJobs/{dataLabelingJobsId}`. |

### `aiplatform.projects.locations.dataLabelingJobs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the DataLabelingJob. Format: `projects/{project}/locations/{location}/dataLabelingJobs/{data_labeling_job}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataLabelingJobs/{dataLabelingJobsId}`. |

### `aiplatform.projects.locations.dataLabelingJobs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent of the DataLabelingJob. Format: `projects/{project}/locations/{location}` |
| `filter` | query | string | no | The standard list filter. Supported fields: \* `display_name` supports `=`, `!=` comparisons, and `:` wildcard. \* `state` supports `=`, `!=` comparisons. \* `create_time` supports `=`, `!=`,`<`, `<=`,`>`, `>=` comparisons. `create_time` must be in RFC 3339 format. \* `labels` supports general map functions that is: `labels.key=value` - key:value equality `labels.key:* - key existence Some examples of using the filter are: * `state="JOB_STATE_SUCCEEDED" AND display_name:"my_job\_\*"` * `state!="JOB_STATE_FAILED" OR display_name="my_job"` * `NOT display_name="my_job"` * `create_time>"2021-05-18T00:00:00Z"` * `labels.keyA=valueA` * `labels.keyB:\*\` |
| `orderBy` | query | string | no | A comma-separated list of fields to order by, sorted in ascending order by default. Use `desc` after a field name for descending. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1ListDataLabelingJobsResponse`); pass its value as `pageToken`. |
| `readMask` | query | string (google-fieldmask) | no | Mask specifying which fields to read. FieldMask represents a set of symbolic field paths. For example, the mask can be `paths: "name"`. The "name" here is a field in DataLabelingJob. If this field is not set, all fields of the DataLabelingJob are returned. |

### `aiplatform.projects.locations.dataLabelingJobs.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataLabelingJobs/{dataLabelingJobsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.dataLabelingJobs.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataLabelingJobs/{dataLabelingJobsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.dataLabelingJobs.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataLabelingJobs/{dataLabelingJobsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.dataLabelingJobs.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataLabelingJobs/{dataLabelingJobsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

## Notes

- Generated from the Discovery document(s) v1, v1beta1 of `aiplatform` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/aiplatform.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261201) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/aiplatform.v1.json, v1beta1 (revision 20261201) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/aiplatform.v1beta1.json). Resources on this page: notebookExecutionJobs, notebookRuntimeTemplates, notebookRuntimes, onlineEvaluators, operations, persistentResources, pipelineJobs, projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/aiplatform/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Deprecated methods (`deprecated: true` in Discovery): `aiplatform.projects.locations.agents.tasks.cancel`, `aiplatform.projects.locations.agents.tasks.downloadArtifact`, `aiplatform.projects.locations.agents.tasks.uploadArtifact`. Avoid them in new code.
- Corrected from the Discovery document: the description of `aiplatform.projects.locations.cachedContents.list` is "Lists cached contents in a project", but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+$`, so a call covers only that parent; the summary of this method on this page names that parent.
- Path variables described as "Optional" in the Discovery document are still required by the route shown, so they are `yes` in the Required column: `task` in `aiplatform.projects.locations.agents.tasks.artifacts.add`, `collaborativeProject` in `aiplatform.projects.locations.collaborativeProjects.artifacts.add`. Their "Optional" disagrees with the URL template, and the Discovery document defines no URL without that segment; their descriptions in the table are corrected to say that they are required. Where a sibling method covers an alternative parent (another resource's method listed separately), call that method's route instead.
- Corrected from the Discovery document: the description of `name` in `aiplatform.projects.fetchPublisherModelConfig` gives the resource name format `projects/{project}/locations/{location}/publishers/{publisher}/models/{model}`, but the path pattern of `name` is `^projects/[^/]+$`; a value must match the pattern to reach the route.
- Regional endpoints: the Discovery documents (`aiplatform` v1 revision 20261201, v1beta1 revision 20261201) each list 52 endpoints of the form `https://LOCATION-aiplatform.googleapis.com/` (Locational Endpoint) for LOCATION in `africa-south1`, `asia-east1`, `asia-east2`, `asia-northeast1`, `asia-northeast2`, `asia-northeast3`, `asia-south1`, `asia-south2`, `asia-southeast1`, `asia-southeast2`, `asia-southeast3`, `australia-southeast1`, `australia-southeast2`, `eu`, `europe-central2`, `europe-north1`, `europe-north2`, `europe-southwest1`, `europe-west1`, `europe-west10`, `europe-west12`, `europe-west15`, `europe-west2`, `europe-west3`, `europe-west4`, `europe-west6`, `europe-west8`, `europe-west9`, `me-central1`, `me-central2`, `me-west1`, `northamerica-northeast1`, `northamerica-northeast2`, `southamerica-east1`, `southamerica-west1`, `us`, `us-central1`, `us-central2`, `us-east1`, `us-east4`, `us-east5`, `us-east7`, `us-south1`, `us-west1`, `us-west2`, `us-west3`, `us-west4`, `us-west8`, `https://aiplatform.LOCATION.rep.googleapis.com/` (Regional Endpoint) for LOCATION in `eu`, `us` and `https://aiplatform-preprod.LOCATION.rep.googleapis.com/` (Regional Endpoint) for LOCATION in `eu`, `us`. The method URLs above use the global host `https://aiplatform.googleapis.com/`; to send a request through one of these endpoints, replace the host with the endpoint for the resource's location (for example `https://africa-south1-aiplatform.googleapis.com/`) and keep the path.
- Added to the Discovery description: the `pageToken` rows of 25 methods (`aiplatform.notebookExecutionJobs.operations.list` … `aiplatform.projects.locations.dataLabelingJobs.operations.list`) contain the sentence "In the REST JSON response the field is `nextPageToken` (...); pass its value as `pageToken`."; the Discovery descriptions do not say this. The name and the response type come from the same method in the Discovery document.
- Shortened from the Discovery document: the `returnPartialSuccess` description of the `operations.list` methods marked "The generic example `projects/example/locations/-` of the text is omitted" is the common `google.longrunning` text, which says "This can only be `true` when reading across collections. For example, when `parent` is set to `"projects/example/locations/-"`." On those routes the example value does not match the method's `flatPath` (the form of `name` in the table), so it does not fit the route, and neither the Discovery document nor the official docs used here say whether these routes support reading across collections; leave `returnPartialSuccess` unset there unless the product documentation says otherwise (the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise").
- Field masks in a REST URL: the descriptions list proto field names in snake_case. In a REST URL the field mask is the JSON form, and the protobuf `field_mask.proto` (tag v33.1, https://github.com/protocolbuffers/protobuf/blob/v33.1/src/google/protobuf/field_mask.proto) says under "JSON Encoding of Field Masks": "In JSON, a field mask is encoded as a single string where paths are separated by a comma. Fields name in each path are converted to/from lower-camel naming conventions.".
- Source: https://aiplatform.googleapis.com/$discovery/rest?version=v1, https://aiplatform.googleapis.com/$discovery/rest?version=v1beta1 (https://developers.google.com/discovery)
- Not confirmed: the `filter` description of `aiplatform.projects.locations.agents.tasks.list` writes the filters `"parent_task="`, `"root_task_id="`, `"labels.="` and `"status="` without a value (and `labels.=` without a key) in the Discovery document, which drops angle-bracket placeholders of the source comments. Put your own value after `=`, and a label key after `labels.`, as in the examples of the same description (`"labels.foo=bar"`, `"status=WORKING"`).

## Related

- [README.md](./README.md)
