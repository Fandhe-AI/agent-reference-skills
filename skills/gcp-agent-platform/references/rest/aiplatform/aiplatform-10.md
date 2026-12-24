---
source:
  - https://aiplatform.googleapis.com/$discovery/rest?version=v1
  - https://aiplatform.googleapis.com/$discovery/rest?version=v1beta1
---

# Agent Platform API REST API (aiplatform) (part 10/13)

## Signature / Usage

Base URL: `https://aiplatform.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line, and a parameter or parameter enum value that not every listed version has is marked with its versions ("Only in ...", "Values only in some versions"; "No enum values in ..." means that the parameter lists no values in those versions); a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and the other parameter details of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.tasks.cancel`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}:cancel`
- Send post request for reasoning engine instance via the A2A post protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: a JSON object (no named type in the Discovery document); Response: a JSON object (no named type in the Discovery document)

### `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.tasks.pushNotificationConfigs`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}`
- Get request for reasoning engine instance via the A2A get protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: a JSON object (no named type in the Discovery document)

### `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.tasks.pushNotificationConfigs.a2aGetReasoningEngine`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}`
- Get request for reasoning engine instance via the A2A get protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: a JSON object (no named type in the Discovery document)

### `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.tasks.subscribe`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}:subscribe`
- Stream get request for reasoning engine instance via the A2A stream get protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleApiHttpBody`

### `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.v1.card`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}`
- Get request for reasoning engine instance via the A2A get protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: a JSON object (no named type in the Discovery document)

### `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.v1.extendedAgentCard`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}`
- Get request for reasoning engine instance via the A2A get protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: a JSON object (no named type in the Discovery document)

### `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.v1.message.send`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}:send`
- Send post request for reasoning engine instance via the A2A post protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: a JSON object (no named type in the Discovery document); Response: a JSON object (no named type in the Discovery document)

### `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.v1.message.stream`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}:stream`
- Streams queries using a reasoning engine instance via the A2A streaming protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: a JSON object (no named type in the Discovery document); Response: `GoogleApiHttpBody`

### `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.v1.tasks`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}`
- Get request for reasoning engine instance via the A2A get protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: a JSON object (no named type in the Discovery document)

### `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.v1.tasks.a2aGetReasoningEngine`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}`
- Get request for reasoning engine instance via the A2A get protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: a JSON object (no named type in the Discovery document)

### `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.v1.tasks.cancel`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}:cancel`
- Send post request for reasoning engine instance via the A2A post protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: a JSON object (no named type in the Discovery document); Response: a JSON object (no named type in the Discovery document)

### `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.v1.tasks.pushNotificationConfigs`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}`
- Get request for reasoning engine instance via the A2A get protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: a JSON object (no named type in the Discovery document)

### `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.v1.tasks.pushNotificationConfigs.a2aGetReasoningEngine`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}`
- Get request for reasoning engine instance via the A2A get protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: a JSON object (no named type in the Discovery document)

### `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.v1.tasks.subscribe`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/a2a/{+a2aEndpoint}:subscribe`
- Stream get request for reasoning engine instance via the A2A stream get protocol apis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleApiHttpBody`

### `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.delete`

- Versions: v1beta1
- `DELETE https://aiplatform.googleapis.com/v1beta1/{+name}`
- Deletes a reasoning engine revision.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.get`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}`
- Gets a reasoning engine runtime revision.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudAiplatformV1beta1ReasoningEngineRuntimeRevision`

### `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.list`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+parent}/runtimeRevisions`
- Lists runtime revisions in a reasoning engine.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudAiplatformV1beta1ListReasoningEngineRuntimeRevisionsResponse`

### `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.operations.cancel`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.operations.delete`

- Versions: v1beta1
- `DELETE https://aiplatform.googleapis.com/v1beta1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.operations.get`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.operations.list`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.operations.wait`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.query`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:query`
- Queries using a reasoning engine.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1QueryReasoningEngineRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-10.md#googlecloudaiplatformv1queryreasoningenginerequest), [`GoogleCloudAiplatformV1beta1QueryReasoningEngineRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-21.md#googlecloudaiplatformv1beta1queryreasoningenginerequest); Response: [`GoogleCloudAiplatformV1QueryReasoningEngineResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-10.md#googlecloudaiplatformv1queryreasoningengineresponse), [`GoogleCloudAiplatformV1beta1QueryReasoningEngineResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-21.md#googlecloudaiplatformv1beta1queryreasoningengineresponse)

### `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.streamQuery`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:streamQuery`
- Streams queries using a reasoning engine.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1StreamQueryReasoningEngineRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-12.md#googlecloudaiplatformv1streamqueryreasoningenginerequest), [`GoogleCloudAiplatformV1beta1StreamQueryReasoningEngineRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-24.md#googlecloudaiplatformv1beta1streamqueryreasoningenginerequest); Response: `GoogleApiHttpBody`

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironmentSnapshots.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes the specific SandboxEnvironmentSnapshot.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironmentSnapshots.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets details of the specific SandboxEnvironmentSnapshot.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1SandboxEnvironmentSnapshot` (v1)](../../rest-schemas/aiplatform/aiplatform-10.md#googlecloudaiplatformv1sandboxenvironmentsnapshot), [`GoogleCloudAiplatformV1beta1SandboxEnvironmentSnapshot` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-23.md#googlecloudaiplatformv1beta1sandboxenvironmentsnapshot)

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironmentSnapshots.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+parent}/sandboxEnvironmentSnapshots`
- Lists SandboxEnvironmentSnapshots in a given reasoning engine.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1ListSandboxEnvironmentSnapshotsResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-8.md#googlecloudaiplatformv1listsandboxenvironmentsnapshotsresponse), [`GoogleCloudAiplatformV1beta1ListSandboxEnvironmentSnapshotsResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-19.md#googlecloudaiplatformv1beta1listsandboxenvironmentsnapshotsresponse)

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironmentSnapshots.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironmentSnapshots.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironmentSnapshots.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironmentSnapshots.operations.list`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironmentSnapshots.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironmentTemplates.create`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}/sandboxEnvironmentTemplates`
- Creates a SandboxEnvironmentTemplate in a given reasoning engine.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1SandboxEnvironmentTemplate` (v1)](../../rest-schemas/aiplatform/aiplatform-11.md#googlecloudaiplatformv1sandboxenvironmenttemplate), [`GoogleCloudAiplatformV1beta1SandboxEnvironmentTemplate` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-23.md#googlecloudaiplatformv1beta1sandboxenvironmenttemplate); Response: `GoogleLongrunningOperation`
- Request body fields that not every version has (Discovery documents): `persistentDiskConfig`, `useGkeTd`, `warmPoolConfig` (v1beta1 only). Send only the fields of the version you call.

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironmentTemplates.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes the specific SandboxEnvironmentTemplate.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironmentTemplates.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets details of the specific SandboxEnvironmentTemplate.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1SandboxEnvironmentTemplate` (v1)](../../rest-schemas/aiplatform/aiplatform-11.md#googlecloudaiplatformv1sandboxenvironmenttemplate), [`GoogleCloudAiplatformV1beta1SandboxEnvironmentTemplate` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-23.md#googlecloudaiplatformv1beta1sandboxenvironmenttemplate)

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironmentTemplates.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+parent}/sandboxEnvironmentTemplates`
- Lists SandboxEnvironmentTemplates in a given reasoning engine.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1ListSandboxEnvironmentTemplatesResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-8.md#googlecloudaiplatformv1listsandboxenvironmenttemplatesresponse), [`GoogleCloudAiplatformV1beta1ListSandboxEnvironmentTemplatesResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-19.md#googlecloudaiplatformv1beta1listsandboxenvironmenttemplatesresponse)

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironmentTemplates.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironmentTemplates.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironmentTemplates.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironmentTemplates.operations.list`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironmentTemplates.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironmentTemplates.patch`

- Versions: v1beta1
- `PATCH https://aiplatform.googleapis.com/v1beta1/{+name}`
- Updates the specific SandboxEnvironmentTemplate. Only the container image and the warm pool size can be updated.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudAiplatformV1beta1SandboxEnvironmentTemplate`; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironments.authorizeAccess`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:authorizeAccess`
- Checks whether the caller is authorized to access the sandbox environment. Authorization is performed entirely by the API infrastructure from the `method_policy` below; the handler is a no-op. A successful response means the caller holds `sandboxEnvironments.execute` on the named sandbox. Used by the sandbox data-plane proxy, which forwards the caller's credential and proxies traffic only on success.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1AuthorizeSandboxEnvironmentAccessRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-4.md#googlecloudaiplatformv1authorizesandboxenvironmentaccessrequest), [`GoogleCloudAiplatformV1beta1AuthorizeSandboxEnvironmentAccessRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-14.md#googlecloudaiplatformv1beta1authorizesandboxenvironmentaccessrequest); Response: [`GoogleCloudAiplatformV1AuthorizeSandboxEnvironmentAccessResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-4.md#googlecloudaiplatformv1authorizesandboxenvironmentaccessresponse), [`GoogleCloudAiplatformV1beta1AuthorizeSandboxEnvironmentAccessResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-14.md#googlecloudaiplatformv1beta1authorizesandboxenvironmentaccessresponse)

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironments.bidiExecute`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}:bidiExecute`
- Executes using a sandbox environment with bidirectional streaming.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudAiplatformV1beta1BidiExecuteSandboxEnvironmentRequest`; Response: `GoogleCloudAiplatformV1beta1BidiExecuteSandboxEnvironmentResponse`

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironments.create`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}/sandboxEnvironments`
- Creates a SandboxEnvironment in a given reasoning engine.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1SandboxEnvironment` (v1)](../../rest-schemas/aiplatform/aiplatform-10.md#googlecloudaiplatformv1sandboxenvironment), [`GoogleCloudAiplatformV1beta1SandboxEnvironment` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-23.md#googlecloudaiplatformv1beta1sandboxenvironment); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironments.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes the specific SandboxEnvironment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironments.execute`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:execute`
- Executes using a sandbox environment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1ExecuteSandboxEnvironmentRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-6.md#googlecloudaiplatformv1executesandboxenvironmentrequest), [`GoogleCloudAiplatformV1beta1ExecuteSandboxEnvironmentRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-16.md#googlecloudaiplatformv1beta1executesandboxenvironmentrequest); Response: [`GoogleCloudAiplatformV1ExecuteSandboxEnvironmentResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-6.md#googlecloudaiplatformv1executesandboxenvironmentresponse), [`GoogleCloudAiplatformV1beta1ExecuteSandboxEnvironmentResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-16.md#googlecloudaiplatformv1beta1executesandboxenvironmentresponse)

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironments.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets details of the specific SandboxEnvironment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1SandboxEnvironment` (v1)](../../rest-schemas/aiplatform/aiplatform-10.md#googlecloudaiplatformv1sandboxenvironment), [`GoogleCloudAiplatformV1beta1SandboxEnvironment` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-23.md#googlecloudaiplatformv1beta1sandboxenvironment)

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironments.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+parent}/sandboxEnvironments`
- Lists SandboxEnvironments in a given reasoning engine.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1ListSandboxEnvironmentsResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-8.md#googlecloudaiplatformv1listsandboxenvironmentsresponse), [`GoogleCloudAiplatformV1beta1ListSandboxEnvironmentsResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-19.md#googlecloudaiplatformv1beta1listsandboxenvironmentsresponse)

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironments.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironments.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironments.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironments.operations.list`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironments.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironments.pause`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:pause`
- Pauses the specific SandboxEnvironment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1PauseSandboxEnvironmentRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-9.md#googlecloudaiplatformv1pausesandboxenvironmentrequest), [`GoogleCloudAiplatformV1beta1PauseSandboxEnvironmentRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-21.md#googlecloudaiplatformv1beta1pausesandboxenvironmentrequest); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironments.resume`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:resume`
- Resumes the specific SandboxEnvironment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1ResumeSandboxEnvironmentRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-10.md#googlecloudaiplatformv1resumesandboxenvironmentrequest), [`GoogleCloudAiplatformV1beta1ResumeSandboxEnvironmentRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-22.md#googlecloudaiplatformv1beta1resumesandboxenvironmentrequest); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironments.snapshot`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:snapshot`
- Snapshots the specific SandboxEnvironment resource and creates a SandboxEnvironmentSnapshot resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1SandboxEnvironmentSnapshot` (v1)](../../rest-schemas/aiplatform/aiplatform-10.md#googlecloudaiplatformv1sandboxenvironmentsnapshot), [`GoogleCloudAiplatformV1beta1SandboxEnvironmentSnapshot` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-23.md#googlecloudaiplatformv1beta1sandboxenvironmentsnapshot); Response: `GoogleLongrunningOperation`
- Output-only response field that not every version has (Discovery documents): `useGkeTd` (v1beta1 only; defined as `Output only` in the v1beta1 schema, so do not send it in a request body).

### `aiplatform.projects.locations.reasoningEngines.sessions.appendEvent`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:appendEvent`
- Appends an event to a given session.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1SessionEvent` (v1)](../../rest-schemas/aiplatform/aiplatform-12.md#googlecloudaiplatformv1sessionevent), [`GoogleCloudAiplatformV1beta1SessionEvent` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-24.md#googlecloudaiplatformv1beta1sessionevent); Response: [`GoogleCloudAiplatformV1AppendEventResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-4.md#googlecloudaiplatformv1appendeventresponse), [`GoogleCloudAiplatformV1beta1AppendEventResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-14.md#googlecloudaiplatformv1beta1appendeventresponse)

### `aiplatform.projects.locations.reasoningEngines.sessions.compact`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:compact`
- Compacts the event history of a given Session, which may run an LLM summarization call and rewrite the full event history. Compaction is a storage-side rewrite that can apply a stackable pipeline of rules (event-horizon preservation, tool-response truncation, thought stripping, and LLM summarization etc.)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1CompactSessionRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-4.md#googlecloudaiplatformv1compactsessionrequest), [`GoogleCloudAiplatformV1beta1CompactSessionRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-15.md#googlecloudaiplatformv1beta1compactsessionrequest); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.reasoningEngines.sessions.create`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}/sessions`
- Creates a new Session.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1Session` (v1)](../../rest-schemas/aiplatform/aiplatform-12.md#googlecloudaiplatformv1session), [`GoogleCloudAiplatformV1beta1Session` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-24.md#googlecloudaiplatformv1beta1session); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.reasoningEngines.sessions.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes details of the specific Session.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.reasoningEngines.sessions.events.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+parent}/events`
- Lists Events in a given session.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1ListEventsResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-7.md#googlecloudaiplatformv1listeventsresponse), [`GoogleCloudAiplatformV1beta1ListEventsResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-19.md#googlecloudaiplatformv1beta1listeventsresponse)

### `aiplatform.projects.locations.reasoningEngines.sessions.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets details of the specific Session.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1Session` (v1)](../../rest-schemas/aiplatform/aiplatform-12.md#googlecloudaiplatformv1session), [`GoogleCloudAiplatformV1beta1Session` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-24.md#googlecloudaiplatformv1beta1session)

### `aiplatform.projects.locations.reasoningEngines.sessions.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+parent}/sessions`
- Lists Sessions in a given reasoning engine.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1ListSessionsResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-8.md#googlecloudaiplatformv1listsessionsresponse), [`GoogleCloudAiplatformV1beta1ListSessionsResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-19.md#googlecloudaiplatformv1beta1listsessionsresponse)

### `aiplatform.projects.locations.reasoningEngines.sessions.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.reasoningEngines.sessions.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.reasoningEngines.sessions.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.reasoningEngines.sessions.operations.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.projects.locations.reasoningEngines.sessions.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.reasoningEngines.sessions.patch`

- Versions: v1, v1beta1
- `PATCH https://aiplatform.googleapis.com/v1/{+name}`
- Updates the specific Session.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1Session` (v1)](../../rest-schemas/aiplatform/aiplatform-12.md#googlecloudaiplatformv1session), [`GoogleCloudAiplatformV1beta1Session` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-24.md#googlecloudaiplatformv1beta1session); Response: [`GoogleCloudAiplatformV1Session` (v1)](../../rest-schemas/aiplatform/aiplatform-12.md#googlecloudaiplatformv1session), [`GoogleCloudAiplatformV1beta1Session` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-24.md#googlecloudaiplatformv1beta1session)

### `aiplatform.projects.locations.reasoningEngines.setIamPolicy`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy. Can return `NOT_FOUND`, `INVALID_ARGUMENT`, and `PERMISSION_DENIED` errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleIamV1SetIamPolicyRequest`; Response: `GoogleIamV1Policy`

### `aiplatform.projects.locations.reasoningEngines.streamQuery`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:streamQuery`
- Streams queries using a reasoning engine.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1StreamQueryReasoningEngineRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-12.md#googlecloudaiplatformv1streamqueryreasoningenginerequest), [`GoogleCloudAiplatformV1beta1StreamQueryReasoningEngineRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-24.md#googlecloudaiplatformv1beta1streamqueryreasoningenginerequest); Response: `GoogleApiHttpBody`

### `aiplatform.projects.locations.reasoningEngines.testIamPermissions`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a `NOT_FOUND` error. Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleIamV1TestIamPermissionsResponse`

### `aiplatform.projects.locations.recommendSpec`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+parent}:recommendSpec`
- Gets a Model's spec recommendations. This API is called by UI, SDK, and internal.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudAiplatformV1beta1RecommendSpecRequest`; Response: `GoogleCloudAiplatformV1beta1RecommendSpecResponse`

### `aiplatform.projects.locations.retrieveContexts`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}:retrieveContexts`
- Retrieves relevant contexts for a query.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1RetrieveContextsRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-10.md#googlecloudaiplatformv1retrievecontextsrequest), [`GoogleCloudAiplatformV1beta1RetrieveContextsRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-22.md#googlecloudaiplatformv1beta1retrievecontextsrequest); Response: [`GoogleCloudAiplatformV1RetrieveContextsResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-10.md#googlecloudaiplatformv1retrievecontextsresponse), [`GoogleCloudAiplatformV1beta1RetrieveContextsResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-22.md#googlecloudaiplatformv1beta1retrievecontextsresponse)

### `aiplatform.projects.locations.schedules.create`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}/schedules`
- Creates a Schedule.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1Schedule` (v1)](../../rest-schemas/aiplatform/aiplatform-11.md#googlecloudaiplatformv1schedule), [`GoogleCloudAiplatformV1beta1Schedule` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-23.md#googlecloudaiplatformv1beta1schedule); Response: [`GoogleCloudAiplatformV1Schedule` (v1)](../../rest-schemas/aiplatform/aiplatform-11.md#googlecloudaiplatformv1schedule), [`GoogleCloudAiplatformV1beta1Schedule` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-23.md#googlecloudaiplatformv1beta1schedule)
- Request body fields that not every version has (Discovery documents): `createModelMonitoringJobRequest` (v1beta1 only). Send only the fields of the version you call.

### `aiplatform.projects.locations.schedules.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a Schedule.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.schedules.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets a Schedule.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1Schedule` (v1)](../../rest-schemas/aiplatform/aiplatform-11.md#googlecloudaiplatformv1schedule), [`GoogleCloudAiplatformV1beta1Schedule` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-23.md#googlecloudaiplatformv1beta1schedule)

### `aiplatform.projects.locations.schedules.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+parent}/schedules`
- Lists Schedules in a Location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1ListSchedulesResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-8.md#googlecloudaiplatformv1listschedulesresponse), [`GoogleCloudAiplatformV1beta1ListSchedulesResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-19.md#googlecloudaiplatformv1beta1listschedulesresponse)

### `aiplatform.projects.locations.schedules.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.schedules.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.schedules.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.schedules.operations.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.projects.locations.schedules.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.schedules.patch`

- Versions: v1, v1beta1
- `PATCH https://aiplatform.googleapis.com/v1/{+name}`
- Updates an active or paused Schedule. When the Schedule is updated, new runs will be scheduled starting from the updated next execution time after the update time based on the time_specification in the updated Schedule. All unstarted runs before the update time will be skipped while already created runs will NOT be paused or canceled.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1Schedule` (v1)](../../rest-schemas/aiplatform/aiplatform-11.md#googlecloudaiplatformv1schedule), [`GoogleCloudAiplatformV1beta1Schedule` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-23.md#googlecloudaiplatformv1beta1schedule); Response: [`GoogleCloudAiplatformV1Schedule` (v1)](../../rest-schemas/aiplatform/aiplatform-11.md#googlecloudaiplatformv1schedule), [`GoogleCloudAiplatformV1beta1Schedule` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-23.md#googlecloudaiplatformv1beta1schedule)
- Request body fields that not every version has (Discovery documents): `createModelMonitoringJobRequest` (v1beta1 only). Send only the fields of the version you call.

### `aiplatform.projects.locations.schedules.pause`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:pause`
- Pauses a Schedule. Will mark Schedule.state to 'PAUSED'. If the schedule is paused, no new runs will be created. Already created runs will NOT be paused or canceled.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1PauseScheduleRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-9.md#googlecloudaiplatformv1pauseschedulerequest), [`GoogleCloudAiplatformV1beta1PauseScheduleRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-21.md#googlecloudaiplatformv1beta1pauseschedulerequest); Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.schedules.resume`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:resume`
- Resumes a paused Schedule to start scheduling new runs. Will mark Schedule.state to 'ACTIVE'. Only paused Schedule can be resumed. When the Schedule is resumed, new runs will be scheduled starting from the next execution time after the current time based on the time_specification in the Schedule. If Schedule.catch_up is set up true, all missed runs will be scheduled for backfill first.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1ResumeScheduleRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-10.md#googlecloudaiplatformv1resumeschedulerequest), [`GoogleCloudAiplatformV1beta1ResumeScheduleRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-22.md#googlecloudaiplatformv1beta1resumeschedulerequest); Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.semanticGovernancePolicies.create`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}/semanticGovernancePolicies`
- Creates a SemanticGovernancePolicy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1SemanticGovernancePolicy` (v1)](../../rest-schemas/aiplatform/aiplatform-12.md#googlecloudaiplatformv1semanticgovernancepolicy), [`GoogleCloudAiplatformV1beta1SemanticGovernancePolicy` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-24.md#googlecloudaiplatformv1beta1semanticgovernancepolicy); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.semanticGovernancePolicies.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a SemanticGovernancePolicy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.semanticGovernancePolicies.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets a SemanticGovernancePolicy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1SemanticGovernancePolicy` (v1)](../../rest-schemas/aiplatform/aiplatform-12.md#googlecloudaiplatformv1semanticgovernancepolicy), [`GoogleCloudAiplatformV1beta1SemanticGovernancePolicy` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-24.md#googlecloudaiplatformv1beta1semanticgovernancepolicy)

### `aiplatform.projects.locations.semanticGovernancePolicies.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+parent}/semanticGovernancePolicies`
- Lists SemanticGovernancePolicies in a given location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1ListSemanticGovernancePoliciesResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-8.md#googlecloudaiplatformv1listsemanticgovernancepoliciesresponse), [`GoogleCloudAiplatformV1beta1ListSemanticGovernancePoliciesResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-19.md#googlecloudaiplatformv1beta1listsemanticgovernancepoliciesresponse)

### `aiplatform.projects.locations.semanticGovernancePolicies.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.semanticGovernancePolicies.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.semanticGovernancePolicies.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.semanticGovernancePolicies.operations.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.projects.locations.semanticGovernancePolicies.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.semanticGovernancePolicies.patch`

- Versions: v1, v1beta1
- `PATCH https://aiplatform.googleapis.com/v1/{+name}`
- Updates a SemanticGovernancePolicy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1SemanticGovernancePolicy` (v1)](../../rest-schemas/aiplatform/aiplatform-12.md#googlecloudaiplatformv1semanticgovernancepolicy), [`GoogleCloudAiplatformV1beta1SemanticGovernancePolicy` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-24.md#googlecloudaiplatformv1beta1semanticgovernancepolicy); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.semanticGovernancePolicyEngine.deprovision`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:deprovision`
- Deprovisions the SemanticGovernancePolicyEngine, tearing down the associated tenant project, GKE cluster, and PSC service attachments. This operation is irreversible. Returns a long-running operation; poll for completion. The response contains the SemanticGovernancePolicyEngine in DEPROVISIONING state.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1DeprovisionSemanticGovernancePolicyEngineRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-5.md#googlecloudaiplatformv1deprovisionsemanticgovernancepolicyenginerequest), [`GoogleCloudAiplatformV1beta1DeprovisionSemanticGovernancePolicyEngineRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-16.md#googlecloudaiplatformv1beta1deprovisionsemanticgovernancepolicyenginerequest); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.semanticGovernancePolicySets.operations.cancel`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.semanticGovernancePolicySets.operations.delete`

- Versions: v1beta1
- `DELETE https://aiplatform.googleapis.com/v1beta1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.semanticGovernancePolicySets.operations.get`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.semanticGovernancePolicySets.operations.list`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.projects.locations.semanticGovernancePolicySets.operations.wait`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.servingProfiles.create`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}/servingProfiles`
- Creates a ServingProfile.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1ServingProfile` (v1)](../../rest-schemas/aiplatform/aiplatform-12.md#googlecloudaiplatformv1servingprofile), [`GoogleCloudAiplatformV1beta1ServingProfile` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-24.md#googlecloudaiplatformv1beta1servingprofile); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.servingProfiles.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a ServingProfile.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.servingProfiles.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets a ServingProfile.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1ServingProfile` (v1)](../../rest-schemas/aiplatform/aiplatform-12.md#googlecloudaiplatformv1servingprofile), [`GoogleCloudAiplatformV1beta1ServingProfile` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-24.md#googlecloudaiplatformv1beta1servingprofile)

### `aiplatform.projects.locations.servingProfiles.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+parent}/servingProfiles`
- Lists ServingProfiles in a Location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1ListServingProfilesResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-8.md#googlecloudaiplatformv1listservingprofilesresponse), [`GoogleCloudAiplatformV1beta1ListServingProfilesResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-19.md#googlecloudaiplatformv1beta1listservingprofilesresponse)

### `aiplatform.projects.locations.servingProfiles.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.servingProfiles.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.servingProfiles.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.servingProfiles.operations.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.projects.locations.servingProfiles.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.servingProfiles.patch`

- Versions: v1, v1beta1
- `PATCH https://aiplatform.googleapis.com/v1/{+name}`
- Updates a ServingProfile.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1ServingProfile` (v1)](../../rest-schemas/aiplatform/aiplatform-12.md#googlecloudaiplatformv1servingprofile), [`GoogleCloudAiplatformV1beta1ServingProfile` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-24.md#googlecloudaiplatformv1beta1servingprofile); Response: [`GoogleCloudAiplatformV1ServingProfile` (v1)](../../rest-schemas/aiplatform/aiplatform-12.md#googlecloudaiplatformv1servingprofile), [`GoogleCloudAiplatformV1beta1ServingProfile` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-24.md#googlecloudaiplatformv1beta1servingprofile)

### `aiplatform.projects.locations.skills.create`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+parent}/skills`
- Create a Skill.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudAiplatformV1beta1Skill`; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.skills.delete`

- Versions: v1beta1
- `DELETE https://aiplatform.googleapis.com/v1beta1/{+name}`
- Delete a Skill.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.skills.get`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}`
- Get a Skill.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudAiplatformV1beta1Skill`

### `aiplatform.projects.locations.skills.list`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+parent}/skills`
- List Skills.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudAiplatformV1beta1ListSkillsResponse`

### `aiplatform.projects.locations.skills.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.skills.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.skills.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.skills.operations.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.projects.locations.skills.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.skills.patch`

- Versions: v1beta1
- `PATCH https://aiplatform.googleapis.com/v1beta1/{+name}`
- Update a Skill.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudAiplatformV1beta1Skill`; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.skills.retrieve`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+parent}/skills:retrieve`
- Retrieves skills.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudAiplatformV1beta1RetrieveSkillsResponse`

### `aiplatform.projects.locations.skills.revisions.get`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}`
- Get a Skill Revision.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudAiplatformV1beta1SkillRevision`

### `aiplatform.projects.locations.skills.revisions.list`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+parent}/revisions`
- List Skill Revisions for a Skill.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudAiplatformV1beta1ListSkillRevisionsResponse`

### `aiplatform.projects.locations.specialistPools.create`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}/specialistPools`
- Creates a SpecialistPool.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1SpecialistPool` (v1)](../../rest-schemas/aiplatform/aiplatform-12.md#googlecloudaiplatformv1specialistpool), [`GoogleCloudAiplatformV1beta1SpecialistPool` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-24.md#googlecloudaiplatformv1beta1specialistpool); Response: `GoogleLongrunningOperation`

### Example request

Generated from the Discovery entry of `aiplatform.projects.locations.reasoningEngines.sandboxEnvironmentSnapshots.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/projects/PROJECT/locations/LOCATION/reasoningEngines/REASONING_ENGINE/sandboxEnvironmentSnapshots/SANDBOX_ENVIRONMENT_SNAPSHOT HTTP/1.1
Host: aiplatform.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.tasks.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/runtimeRevisions/{runtimeRevisionsId}`. |
| `a2aEndpoint` | path | string | yes | Required. The a2a endpoint path, captured from the URL. e.g., v1/message:send Format for this method (from its `flatPath`): `tasks/{tasksId}`. |

### `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.tasks.pushNotificationConfigs` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/runtimeRevisions/{runtimeRevisionsId}`. The Discovery description reads "The full resource path of the reasoning engine, captured from the URL. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`"; in it, `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}` names another route, not this method (see Notes). |
| `a2aEndpoint` | path | string | yes | Required. The http endpoint extracted from the URL path. i.e. `v1/tasks/123` Format for this method (from its `flatPath`): `tasks/{tasksId}/pushNotificationConfigs`. |
| `historyLength` | query | string | no | Optional. The optional query parameter for the getTask endpoint. Mapped from "?history_length=". This indicates how many turns of history to return. If not set, the default value is 0, which means all the history will be returned. |

### `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.tasks.pushNotificationConfigs.a2aGetReasoningEngine` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/runtimeRevisions/{runtimeRevisionsId}`. The Discovery description reads "The full resource path of the reasoning engine, captured from the URL. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`"; in it, `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}` names another route, not this method (see Notes). |
| `a2aEndpoint` | path | string | yes | Required. The http endpoint extracted from the URL path. i.e. `v1/tasks/123` Format for this method (from its `flatPath`): `tasks/{tasksId}/pushNotificationConfigs/{pushNotificationConfigsId}`. |
| `historyLength` | query | string | no | Optional. The optional query parameter for the getTask endpoint. Mapped from "?history_length=". This indicates how many turns of history to return. If not set, the default value is 0, which means all the history will be returned. |

### `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.tasks.subscribe` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/runtimeRevisions/{runtimeRevisionsId}`. |
| `a2aEndpoint` | path | string | yes | Required. The http endpoint extracted from the URL path. i.e. `v1/tasks/123:subscribe`. Format for this method (from its `flatPath`): `tasks/{tasksId}`. |

### `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.v1.card` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/runtimeRevisions/{runtimeRevisionsId}`. The Discovery description reads "The full resource path of the reasoning engine, captured from the URL. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`"; in it, `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}` (route of `aiplatform.projects.locations.reasoningEngines.a2a.v1.card`) names another route, not this method (see Notes). |
| `a2aEndpoint` | path | string | yes | Required. The http endpoint extracted from the URL path. i.e. `v1/tasks/123` |
| `historyLength` | query | string | no | Optional. The optional query parameter for the getTask endpoint. Mapped from "?history_length=". This indicates how many turns of history to return. If not set, the default value is 0, which means all the history will be returned. |

### `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.v1.extendedAgentCard` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/runtimeRevisions/{runtimeRevisionsId}`. The Discovery description reads "The full resource path of the reasoning engine, captured from the URL. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`"; in it, `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}` (route of `aiplatform.projects.locations.reasoningEngines.a2a.v1.extendedAgentCard`) names another route, not this method (see Notes). |
| `a2aEndpoint` | path | string | yes | Required. The http endpoint extracted from the URL path. i.e. `v1/tasks/123` |
| `historyLength` | query | string | no | Optional. The optional query parameter for the getTask endpoint. Mapped from "?history_length=". This indicates how many turns of history to return. If not set, the default value is 0, which means all the history will be returned. |

### `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.v1.message.send` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/runtimeRevisions/{runtimeRevisionsId}`. |
| `a2aEndpoint` | path | string | yes | Required. The a2a endpoint path, captured from the URL. e.g., v1/message:send |

### `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.v1.message.stream` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/runtimeRevisions/{runtimeRevisionsId}`. |
| `a2aEndpoint` | path | string | yes | Required. The http endpoint extracted from the URL path. e.g., v1/message:stream. |

### `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.v1.tasks` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/runtimeRevisions/{runtimeRevisionsId}`. The Discovery description reads "The full resource path of the reasoning engine, captured from the URL. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`"; in it, `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}` (route of `aiplatform.projects.locations.reasoningEngines.a2a.v1.tasks`) names another route, not this method (see Notes). |
| `a2aEndpoint` | path | string | yes | Required. The http endpoint extracted from the URL path. i.e. `v1/tasks/123` |
| `historyLength` | query | string | no | Optional. The optional query parameter for the getTask endpoint. Mapped from "?history_length=". This indicates how many turns of history to return. If not set, the default value is 0, which means all the history will be returned. |

### `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.v1.tasks.a2aGetReasoningEngine` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/runtimeRevisions/{runtimeRevisionsId}`. The Discovery description reads "The full resource path of the reasoning engine, captured from the URL. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`"; in it, `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}` names another route, not this method (see Notes). |
| `a2aEndpoint` | path | string | yes | Required. The http endpoint extracted from the URL path. i.e. `v1/tasks/123` Format for this method (from its `flatPath`): `v1/tasks/{tasksId}`. |
| `historyLength` | query | string | no | Optional. The optional query parameter for the getTask endpoint. Mapped from "?history_length=". This indicates how many turns of history to return. If not set, the default value is 0, which means all the history will be returned. |

### `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.v1.tasks.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/runtimeRevisions/{runtimeRevisionsId}`. |
| `a2aEndpoint` | path | string | yes | Required. The a2a endpoint path, captured from the URL. e.g., v1/message:send Format for this method (from its `flatPath`): `v1/tasks/{tasksId}`. |

### `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.v1.tasks.pushNotificationConfigs` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/runtimeRevisions/{runtimeRevisionsId}`. The Discovery description reads "The full resource path of the reasoning engine, captured from the URL. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`"; in it, `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}` names another route, not this method (see Notes). |
| `a2aEndpoint` | path | string | yes | Required. The http endpoint extracted from the URL path. i.e. `v1/tasks/123` Format for this method (from its `flatPath`): `v1/tasks/{tasksId}/pushNotificationConfigs`. |
| `historyLength` | query | string | no | Optional. The optional query parameter for the getTask endpoint. Mapped from "?history_length=". This indicates how many turns of history to return. If not set, the default value is 0, which means all the history will be returned. |

### `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.v1.tasks.pushNotificationConfigs.a2aGetReasoningEngine` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/runtimeRevisions/{runtimeRevisionsId}`. The Discovery description reads "The full resource path of the reasoning engine, captured from the URL. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`"; in it, `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}` names another route, not this method (see Notes). |
| `a2aEndpoint` | path | string | yes | Required. The http endpoint extracted from the URL path. i.e. `v1/tasks/123` Format for this method (from its `flatPath`): `v1/tasks/{tasksId}/pushNotificationConfigs/{pushNotificationConfigsId}`. |
| `historyLength` | query | string | no | Optional. The optional query parameter for the getTask endpoint. Mapped from "?history_length=". This indicates how many turns of history to return. If not set, the default value is 0, which means all the history will be returned. |

### `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.v1.tasks.subscribe` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource path of the reasoning engine, captured from the URL. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/runtimeRevisions/{runtimeRevisionsId}`. |
| `a2aEndpoint` | path | string | yes | Required. The http endpoint extracted from the URL path. i.e. `v1/tasks/123:subscribe`. Format for this method (from its `flatPath`): `v1/tasks/{tasksId}`. |

### `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the ReasoningEngineRuntimeRevision resource to be deleted. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/runtimeRevisions/{runtime_revision}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/runtimeRevisions/{runtimeRevisionsId}`. |

### `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the ReasoningEngineRuntimeRevision resource. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/runtimeRevisions/{runtimeRevision}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/runtimeRevisions/{runtimeRevisionsId}`. |

### `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the ReasoningEngine to list the ReasoningEngineRuntimeRevisions from. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}` |
| `filter` | query | string | no | Optional. The standard list filter. More detail in AIP-160 (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of ReasoningEngineRuntimeRevisions to return. The service may return fewer than this value. If unspecified, at most 50 revisions will be returned. The maximum value is 100; values above 100 will be coerced to 100. |
| `pageToken` | query | string | no | Optional. The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1beta1ListReasoningEngineRuntimeRevisionsResponse`); pass its value as `pageToken`. |

### `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/runtimeRevisions/{runtimeRevisionsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/runtimeRevisions/{runtimeRevisionsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/runtimeRevisions/{runtimeRevisionsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/runtimeRevisions/{runtimeRevisionsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/runtimeRevisions/{runtimeRevisionsId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.query` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the ReasoningEngine resource to use. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/runtimeRevisions/{runtimeRevisionsId}`. |

### `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.streamQuery` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the ReasoningEngine resource to use. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/runtimeRevisions/{runtimeRevisionsId}`. |

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironmentSnapshots.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the SandboxEnvironmentSnapshot to delete. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/sandboxEnvironmentSnapshots/{sandbox_environment_snapshot}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/sandboxEnvironmentSnapshots/{sandboxEnvironmentSnapshotsId}`. |

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironmentSnapshots.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the sandbox environment snapshot. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/sandboxEnvironmentSnapshots/{sandbox_environment_snapshot}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/sandboxEnvironmentSnapshots/{sandboxEnvironmentSnapshotsId}`. |

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironmentSnapshots.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the reasoning engine to list sandbox environments from. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}`. |
| `filter` | query | string | no | Optional. The standard list filter. More detail in AIP-160 (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of SandboxEnvironmentSnapshots to return. The service may return fewer than this value. If unspecified, at most 100 SandboxEnvironmentSnapshots will be returned. Values above 100 will be coerced to 100. |
| `pageToken` | query | string | no | Optional. The standard list page token, received from a previous `ListSandboxEnvironmentSnapshots` call. Provide this to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1ListSandboxEnvironmentSnapshotsResponse`); pass its value as `pageToken`. |

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironmentSnapshots.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/sandboxEnvironmentSnapshots/{sandboxEnvironmentSnapshotsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironmentSnapshots.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/sandboxEnvironmentSnapshots/{sandboxEnvironmentSnapshotsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironmentSnapshots.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/sandboxEnvironmentSnapshots/{sandboxEnvironmentSnapshotsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironmentSnapshots.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/sandboxEnvironmentSnapshots/{sandboxEnvironmentSnapshotsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironmentSnapshots.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/sandboxEnvironmentSnapshots/{sandboxEnvironmentSnapshotsId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironmentTemplates.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the reasoning engine to create the SandboxEnvironmentTemplate in. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}`. |

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironmentTemplates.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the SandboxEnvironmentTemplate to delete. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/sandboxEnvironmentTemplates/{sandbox_environment_template}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/sandboxEnvironmentTemplates/{sandboxEnvironmentTemplatesId}`. |

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironmentTemplates.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the sandbox environment template. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/sandboxEnvironmentTemplates/{sandbox_environment_template}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/sandboxEnvironmentTemplates/{sandboxEnvironmentTemplatesId}`. |

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironmentTemplates.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the reasoning engine to list sandbox environment templates from. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}`. |
| `filter` | query | string | no | Optional. The standard list filter. More detail in AIP-160 (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of SandboxEnvironmentTemplates to return. The service may return fewer than this value. If unspecified, at most 100 SandboxEnvironmentTemplates will be returned. |
| `pageToken` | query | string | no | Optional. The standard list page token, received from a previous `ListSandboxEnvironmentTemplates` call. Provide this to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1ListSandboxEnvironmentTemplatesResponse`); pass its value as `pageToken`. |

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironmentTemplates.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/sandboxEnvironmentTemplates/{sandboxEnvironmentTemplatesId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironmentTemplates.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/sandboxEnvironmentTemplates/{sandboxEnvironmentTemplatesId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironmentTemplates.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/sandboxEnvironmentTemplates/{sandboxEnvironmentTemplatesId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironmentTemplates.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/sandboxEnvironmentTemplates/{sandboxEnvironmentTemplatesId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironmentTemplates.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/sandboxEnvironmentTemplates/{sandboxEnvironmentTemplatesId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironmentTemplates.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name of the SandboxEnvironmentTemplate. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/sandboxEnvironmentTemplates/{sandbox_environment_template}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/sandboxEnvironmentTemplates/{sandboxEnvironmentTemplatesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The fields to update. Only these paths are supported: \* `custom_container_environment.custom_container_spec.image_uri` \* `warm_pool_config.target_instance_count` \* `warm_pool_config.update_strategy`. In the REST URL, send each path in lowerCamelCase: `customContainerEnvironment.customContainerSpec.imageUri`, `warmPoolConfig.targetInstanceCount`, `warmPoolConfig.updateStrategy` (see Notes). |

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironments.authorizeAccess` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the sandbox environment to authorize access to. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/sandboxEnvironments/{sandbox_environment}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/sandboxEnvironments/{sandboxEnvironmentsId}`. |

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironments.bidiExecute` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the sandbox environment to execute. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/sandboxEnvironments/{sandbox_environment}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/sandboxEnvironments/{sandboxEnvironmentsId}`. |

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironments.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the reasoning engine to create the SandboxEnvironment in. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}`. |

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironments.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the SandboxEnvironment to delete. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/sandboxEnvironments/{sandbox_environment}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/sandboxEnvironments/{sandboxEnvironmentsId}`. |

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironments.execute` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the sandbox environment to execute. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/sandboxEnvironments/{sandbox_environment}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/sandboxEnvironments/{sandboxEnvironmentsId}`. |

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironments.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the sandbox environment. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/sandboxEnvironments/{sandbox_environment}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/sandboxEnvironments/{sandboxEnvironmentsId}`. |

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironments.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the reasoning engine to list sandbox environments from. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}`. |
| `filter` | query | string | no | Optional. The standard list filter. More detail in AIP-160 (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of SandboxEnvironments to return. The service may return fewer than this value. If unspecified, at most 100 SandboxEnvironments will be returned. |
| `pageToken` | query | string | no | Optional. The standard list page token, received from a previous `ListSandboxEnvironments` call. Provide this to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1ListSandboxEnvironmentsResponse`); pass its value as `pageToken`. |

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironments.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/sandboxEnvironments/{sandboxEnvironmentsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironments.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/sandboxEnvironments/{sandboxEnvironmentsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironments.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/sandboxEnvironments/{sandboxEnvironmentsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironments.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/sandboxEnvironments/{sandboxEnvironmentsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironments.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/sandboxEnvironments/{sandboxEnvironmentsId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironments.pause` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the sandbox environment to pause. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/sandboxEnvironments/{sandbox_environment}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/sandboxEnvironments/{sandboxEnvironmentsId}`. |

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironments.resume` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the sandbox environment to resume. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/sandboxEnvironments/{sandbox_environment}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/sandboxEnvironments/{sandboxEnvironmentsId}`. |

### `aiplatform.projects.locations.reasoningEngines.sandboxEnvironments.snapshot` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the sandbox environment to snapshot. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/sandboxEnvironments/{sandbox_environment}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/sandboxEnvironments/{sandboxEnvironmentsId}`. |

### `aiplatform.projects.locations.reasoningEngines.sessions.appendEvent` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the session to append event to. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/sessions/{session}` |

### `aiplatform.projects.locations.reasoningEngines.sessions.compact` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the session to compact. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/sessions/{session}` |

### `aiplatform.projects.locations.reasoningEngines.sessions.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the location to create the session in. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}` |
| `sessionId` | query | string | no | Optional. The user defined ID to use for session, which will become the final component of the session resource name. If not provided, Vertex AI will generate a value for this ID. This value may be up to 63 characters, and valid characters are `[a-z0-9-]`. The first and last characters must be a letter or number. Prefer an ID that contains at least one letter. An ID made up only of digits cannot be reused by a new session until the original session has been permanently deleted, which happens some time after you delete it. An ID containing a letter becomes available again as soon as the session is deleted. |

### `aiplatform.projects.locations.reasoningEngines.sessions.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the session. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/sessions/{session}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/sessions/{sessionsId}`. |

### `aiplatform.projects.locations.reasoningEngines.sessions.events.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the session to list events from. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/sessions/{session}` |
| `filter` | query | string | no | Optional. The standard list filter. Supported fields: \* `timestamp` range (i.e. `timestamp>="2025-01-31T11:30:00-04:00"` where the timestamp is in RFC 3339 format) More detail in AIP-160 (https://google.aip.dev/160). |
| `orderBy` | query | string | no | Optional. A comma-separated list of fields to order by, sorted in ascending order. Use "desc" after a field name for descending. Supported fields: \* `timestamp` Example: `timestamp desc`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of events to return. The service may return fewer than this value. If unspecified, at most 100 events will be returned. These events are ordered by timestamp in ascending order. |
| `pageToken` | query | string | no | Optional. The next_page_token value returned from a previous list SessionService.ListEvents call. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1ListEventsResponse`); pass its value as `pageToken`. |

### `aiplatform.projects.locations.reasoningEngines.sessions.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the session. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/sessions/{session}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/sessions/{sessionsId}`. |

### `aiplatform.projects.locations.reasoningEngines.sessions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the location to list sessions from. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}` |
| `filter` | query | string | no | Optional. The standard list filter. Supported fields: \* `display_name` \* `user_id` \* `labels` Example: `display_name="abc"`, `user_id="123"`, `labels.key="value"`. |
| `orderBy` | query | string | no | Optional. A comma-separated list of fields to order by, sorted in ascending order. Use "desc" after a field name for descending. Supported fields: \* `create_time` \* `update_time` Example: `create_time desc`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of sessions to return. The service may return fewer than this value. If unspecified, the default page size is 100. Values greater than 100 will be capped at 100. |
| `pageToken` | query | string | no | Optional. The next_page_token value returned from a previous list SessionService.ListSessions call. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1ListSessionsResponse`); pass its value as `pageToken`. |

### `aiplatform.projects.locations.reasoningEngines.sessions.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/sessions/{sessionsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.reasoningEngines.sessions.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/sessions/{sessionsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.reasoningEngines.sessions.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/sessions/{sessionsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.reasoningEngines.sessions.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/sessions/{sessionsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.projects.locations.reasoningEngines.sessions.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/sessions/{sessionsId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.projects.locations.reasoningEngines.sessions.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name of the session. Format: 'projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/sessions/{session}'. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}/sessions/{sessionsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask is used to control which fields get updated. If the mask is not present, all fields will be updated. |

### `aiplatform.projects.locations.reasoningEngines.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}`. |

### `aiplatform.projects.locations.reasoningEngines.streamQuery` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the ReasoningEngine resource to use. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}`. |

### `aiplatform.projects.locations.reasoningEngines.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/reasoningEngines/{reasoningEnginesId}`. |
| `permissions` | query | repeated string | no | The set of permissions to check for the `resource`. Permissions with wildcards (such as `*` or `storage.*`) are not allowed. For more information see IAM Overview (https://cloud.google.com/iam/docs/overview#permissions). |

### `aiplatform.projects.locations.recommendSpec` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Location from which to recommend specs. The users must have permission to make a call in the project. Format: `projects/{project}/locations/{location}`. |

### `aiplatform.projects.locations.retrieveContexts` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Location from which to retrieve RagContexts. The users must have permission to make a call in the project. Format: `projects/{project}/locations/{location}`. |

### `aiplatform.projects.locations.schedules.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Location to create the Schedule in. Format: `projects/{project}/locations/{location}` |

### `aiplatform.projects.locations.schedules.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the Schedule resource to be deleted. Format: `projects/{project}/locations/{location}/schedules/{schedule}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/schedules/{schedulesId}`. |

### `aiplatform.projects.locations.schedules.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the Schedule resource. Format: `projects/{project}/locations/{location}/schedules/{schedule}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/schedules/{schedulesId}`. |

### `aiplatform.projects.locations.schedules.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Location to list the Schedules from. Format: `projects/{project}/locations/{location}` |
| `filter` | query | string | no | Lists the Schedules that match the filter expression. The following fields are supported: \* `display_name`: Supports `=`, `!=` comparisons, and `:` wildcard. \* `state`: Supports `=` and `!=` comparisons. \* `request`: Supports existence of the check. (e.g. `create_pipeline_job_request:*` --> Schedule has create_pipeline_job_request). \* `create_time`: Supports `=`, `!=`, `<`, `>`, `<=`, and `>=` comparisons. Values must be in RFC 3339 format. \* `start_time`: Supports `=`, `!=`, `<`, `>`, `<=`, and `>=` comparisons. Values must be in RFC 3339 format. \* `end_time`: Supports `=`, `!=`, `<`, `>`, `<=`, `>=` comparisons and `:*` existence check. Values must be in RFC 3339 format. \* `next_run_time`: Supports `=`, `!=`, `<`, `>`, `<=`, and `>=` comparisons. Values must be in RFC 3339 format. Filter expressions can be combined together using logical operators (`NOT`, `AND` & `OR`). The syntax to define filter expression is based on https://google.aip.dev/160. Examples: \* `state="ACTIVE" AND display_name:"my_schedule_*"` \* `NOT display_name="my_schedule"` \* `create_time>"2021-05-18T00:00:00Z"` \* `end_time>"2021-05-18T00:00:00Z" OR NOT end_time:*` \* `create_pipeline_job_request:*` |
| `orderBy` | query | string | no | A comma-separated list of fields to order by. The default sort order is in ascending order. Use "desc" after a field name for descending. You can have multiple order_by fields provided. For example, using "create_time desc, end_time" will order results by create time in descending order, and if there are multiple schedules having the same create time, order them by the end time in ascending order. If order_by is not specified, it will order by default with create_time in descending order. Supported fields: \* `create_time` \* `start_time` \* `end_time` \* `next_run_time` |
| `pageSize` | query | integer (int32) | no | The standard list page size. Default to 100 if not specified. |
| `pageToken` | query | string | no | The standard list page token. Typically obtained via ListSchedulesResponse.next_page_token of the previous ScheduleService.ListSchedules call. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1ListSchedulesResponse`); pass its value as `pageToken`. |

### `aiplatform.projects.locations.schedules.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/schedules/{schedulesId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.schedules.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/schedules/{schedulesId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.schedules.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/schedules/{schedulesId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.schedules.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/schedules/{schedulesId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.projects.locations.schedules.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/schedules/{schedulesId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.projects.locations.schedules.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. The resource name of the Schedule. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/schedules/{schedulesId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. The update mask applies to the resource. See google.protobuf.FieldMask. |

### `aiplatform.projects.locations.schedules.pause` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the Schedule resource to be paused. Format: `projects/{project}/locations/{location}/schedules/{schedule}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/schedules/{schedulesId}`. |

### `aiplatform.projects.locations.schedules.resume` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the Schedule resource to be resumed. Format: `projects/{project}/locations/{location}/schedules/{schedule}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/schedules/{schedulesId}`. |

### `aiplatform.projects.locations.semanticGovernancePolicies.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Location into which to create the SemanticGovernancePolicy. Format: `projects/{project}/locations/{location}` |
| `semanticGovernancePolicyId` | query | string | yes | Required. The ID to use for the SemanticGovernancePolicy, which will become the final component of the SemanticGovernancePolicy's resource name. This value may be up to 63 characters, and valid characters are `[a-z0-9-]`. The first character cannot be a number or hyphen. The last character must be a letter or a number. |

### `aiplatform.projects.locations.semanticGovernancePolicies.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the SemanticGovernancePolicy resource to be deleted. Format: `projects/{project}/locations/{location}/semanticGovernancePolicies/{semantic_governance_policy}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/semanticGovernancePolicies/{semanticGovernancePoliciesId}`. |
| `etag` | query | string | no | Optional. The etag of the SemanticGovernancePolicy. If an etag is provided and does not match the current etag of the SemanticGovernancePolicy, deletion will be blocked and an ABORTED error will be returned. |

### `aiplatform.projects.locations.semanticGovernancePolicies.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the SemanticGovernancePolicy resource. Format: `projects/{project}/locations/{location}/semanticGovernancePolicies/{semantic_governance_policy}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/semanticGovernancePolicies/{semanticGovernancePoliciesId}`. |

### `aiplatform.projects.locations.semanticGovernancePolicies.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Location from which to list the SemanticGovernancePolicies. Format: `projects/{project}/locations/{location}` |
| `pageSize` | query | integer (int32) | no | Optional. The list page size. If zero, a default page size of 10 is used. |
| `pageToken` | query | string | no | Optional. The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1ListSemanticGovernancePoliciesResponse`); pass its value as `pageToken`. |

### `aiplatform.projects.locations.semanticGovernancePolicies.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/semanticGovernancePolicies/{semanticGovernancePoliciesId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.semanticGovernancePolicies.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/semanticGovernancePolicies/{semanticGovernancePoliciesId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.semanticGovernancePolicies.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/semanticGovernancePolicies/{semanticGovernancePoliciesId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.semanticGovernancePolicies.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/semanticGovernancePolicies/{semanticGovernancePoliciesId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.projects.locations.semanticGovernancePolicies.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/semanticGovernancePolicies/{semanticGovernancePoliciesId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.projects.locations.semanticGovernancePolicies.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Resource name of the SemanticGovernancePolicy. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/semanticGovernancePolicies/{semanticGovernancePoliciesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. `update_mask` is used to specify the fields to be overwritten in the SemanticGovernancePolicy resource by the update. The fields specified in the `update_mask` are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the mask is not present, then all fields that are populated in the request message will be overwritten. Set the `update_mask` to `*` to override all fields. |

### `aiplatform.projects.locations.semanticGovernancePolicyEngine.deprovision` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the SemanticGovernancePolicyEngine to deprovision. Format: projects/{project}/locations/{location}/semanticGovernancePolicyEngine Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/semanticGovernancePolicyEngine`. |

### `aiplatform.projects.locations.semanticGovernancePolicySets.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/semanticGovernancePolicySets/{semanticGovernancePolicySetsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.semanticGovernancePolicySets.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/semanticGovernancePolicySets/{semanticGovernancePolicySetsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.semanticGovernancePolicySets.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/semanticGovernancePolicySets/{semanticGovernancePolicySetsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.semanticGovernancePolicySets.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/semanticGovernancePolicySets/{semanticGovernancePolicySetsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.projects.locations.semanticGovernancePolicySets.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/semanticGovernancePolicySets/{semanticGovernancePolicySetsId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.projects.locations.servingProfiles.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Location to create the ServingProfile in. Format: `projects/{project}/locations/{location}` |
| `servingProfileId` | query | string | yes | Required. The ID to use for the ServingProfile, which will become the final component of the ServingProfile's resource name. This value should be 1-63 characters, and valid characters are `^[a-z]([a-z0-9-]{0,61}[a-z0-9])?$`. |

### `aiplatform.projects.locations.servingProfiles.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the ServingProfile resource to be deleted. Format: `projects/{project}/locations/{location}/servingProfiles/{serving_profile}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/servingProfiles/{servingProfilesId}`. |

### `aiplatform.projects.locations.servingProfiles.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the ServingProfile resource. Format: `projects/{project}/locations/{location}/servingProfiles/{serving_profile}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/servingProfiles/{servingProfilesId}`. |

### `aiplatform.projects.locations.servingProfiles.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Location to list the ServingProfiles from. Format: `projects/{project}/locations/{location}` |
| `pageSize` | query | integer (int32) | no | Optional. The standard list page size. If unspecified, at most 100 ServingProfiles will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | Optional. The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1ListServingProfilesResponse`); pass its value as `pageToken`. |

### `aiplatform.projects.locations.servingProfiles.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/servingProfiles/{servingProfilesId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.servingProfiles.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/servingProfiles/{servingProfilesId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.servingProfiles.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/servingProfiles/{servingProfilesId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.servingProfiles.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/servingProfiles/{servingProfilesId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.projects.locations.servingProfiles.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/servingProfiles/{servingProfilesId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.projects.locations.servingProfiles.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name of the ServingProfile. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/servingProfiles/{servingProfilesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The list of fields to update; see https://developers.google.com/protocol-buffers/docs/reference/google.protobuf#fieldmask. If omitted, all populated (non-empty) mutable fields are updated; if set to `["*"]`, all mutable fields are fully replaced (unpopulated values are cleared). |

### `aiplatform.projects.locations.skills.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The location to create the Skill in. Format: `projects/{project}/locations/{location}` |
| `skillId` | query | string | yes | Required. The ID to use for the Skill, which will become the final component of the Skill's resource name. If not provided, a system-generated ID will be used. This value must be 1-63 characters. Valid characters are lowercase letters, numbers, and hyphens. The first character must be a lowercase letter, and the last character must be a lowercase letter or a number. Specifically, the ID must match the regular expression: `^[a-z]([a-z0-9-]{0,61}[a-z0-9])?$` See AIP-122 (https://aip.dev/122#resource-id-segments) for more details. |

### `aiplatform.projects.locations.skills.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the Skill to delete. Format: `projects/{project}/locations/{location}/skills/{skill}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/skills/{skillsId}`. |

### `aiplatform.projects.locations.skills.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the Skill to retrieve. Format: `projects/{project}/locations/{location}/skills/{skill}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/skills/{skillsId}`. |

### `aiplatform.projects.locations.skills.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The location to list the Skills in. Format: `projects/{project}/locations/{location}` |
| `pageSize` | query | integer (int32) | no | Optional. The standard list page size. |
| `pageToken` | query | string | no | Optional. The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1beta1ListSkillsResponse`); pass its value as `pageToken`. |

### `aiplatform.projects.locations.skills.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/skills/{skillsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.skills.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/skills/{skillsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.skills.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/skills/{skillsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.skills.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/skills/{skillsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.projects.locations.skills.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/skills/{skillsId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.projects.locations.skills.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name of the Skill. Format: `projects/{project}/locations/{location}/skills/{skill}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/skills/{skillsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Mask specifying which fields to update. |

### `aiplatform.projects.locations.skills.retrieve` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The location to retrieve the Skills in. Format: `projects/{project}/locations/{location}` |
| `query` | query | string | no | Optional. The query to find matching skills. |
| `topK` | query | integer (int32) | no | Optional. The maximum number of skills to return. The service may return fewer than this value. If unspecified, at most 10 skills will be returned. The maximum value is 100. |

### `aiplatform.projects.locations.skills.revisions.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the Skill Revision to retrieve. Format: `projects/{project}/locations/{location}/skills/{skill}/revisions/{revision}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/skills/{skillsId}/revisions/{revisionsId}`. |

### `aiplatform.projects.locations.skills.revisions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Skill to list revisions for. Format: `projects/{project}/locations/{location}/skills/{skill}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/skills/{skillsId}`. |
| `filter` | query | string | no | Optional. The standard list filter. More detail in AIP-160 (https://google.aip.dev/160). Supported fields (equality match only): \* `labels` |
| `pageSize` | query | integer (int32) | no | Optional. The standard list page size. |
| `pageToken` | query | string | no | Optional. The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1beta1ListSkillRevisionsResponse`); pass its value as `pageToken`. |

### `aiplatform.projects.locations.specialistPools.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent Project name for the new SpecialistPool. The form is `projects/{project}/locations/{location}`. |

## Notes

- Generated from the Discovery document(s) v1, v1beta1 of `aiplatform` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/aiplatform.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261201) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/aiplatform.v1.json, v1beta1 (revision 20261201) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/aiplatform.v1beta1.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/aiplatform/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Corrected from the Discovery document: the description of `name` in `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.tasks.pushNotificationConfigs` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/reasoningEngines/[^/]+/runtimeRevisions/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.tasks.pushNotificationConfigs.a2aGetReasoningEngine` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/reasoningEngines/[^/]+/runtimeRevisions/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.v1.card` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/reasoningEngines/[^/]+/runtimeRevisions/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.v1.extendedAgentCard` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/reasoningEngines/[^/]+/runtimeRevisions/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.v1.tasks` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/reasoningEngines/[^/]+/runtimeRevisions/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.v1.tasks.a2aGetReasoningEngine` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/reasoningEngines/[^/]+/runtimeRevisions/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.v1.tasks.pushNotificationConfigs` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/reasoningEngines/[^/]+/runtimeRevisions/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.v1.tasks.pushNotificationConfigs.a2aGetReasoningEngine` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/reasoningEngines/[^/]+/runtimeRevisions/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.query` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/reasoningEngines/[^/]+/runtimeRevisions/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.streamQuery` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/reasoningEngines/[^/]+/runtimeRevisions/[^/]+$`; a value must match the pattern to reach the route.
- Regional endpoints: the Discovery documents (`aiplatform` v1 revision 20261201, v1beta1 revision 20261201) each list 52 endpoints of the form `https://LOCATION-aiplatform.googleapis.com/` (Locational Endpoint) for LOCATION in `africa-south1`, `asia-east1`, `asia-east2`, `asia-northeast1`, `asia-northeast2`, `asia-northeast3`, `asia-south1`, `asia-south2`, `asia-southeast1`, `asia-southeast2`, `asia-southeast3`, `australia-southeast1`, `australia-southeast2`, `eu`, `europe-central2`, `europe-north1`, `europe-north2`, `europe-southwest1`, `europe-west1`, `europe-west10`, `europe-west12`, `europe-west15`, `europe-west2`, `europe-west3`, `europe-west4`, `europe-west6`, `europe-west8`, `europe-west9`, `me-central1`, `me-central2`, `me-west1`, `northamerica-northeast1`, `northamerica-northeast2`, `southamerica-east1`, `southamerica-west1`, `us`, `us-central1`, `us-central2`, `us-east1`, `us-east4`, `us-east5`, `us-east7`, `us-south1`, `us-west1`, `us-west2`, `us-west3`, `us-west4`, `us-west8`, `https://aiplatform.LOCATION.rep.googleapis.com/` (Regional Endpoint) for LOCATION in `eu`, `us` and `https://aiplatform-preprod.LOCATION.rep.googleapis.com/` (Regional Endpoint) for LOCATION in `eu`, `us`. The method URLs above use the global host `https://aiplatform.googleapis.com/`; to send a request through one of these endpoints, replace the host with the endpoint for the resource's location (for example `https://africa-south1-aiplatform.googleapis.com/`) and keep the path.
- Added to the Discovery description: the `pageToken` rows of 21 methods (`aiplatform.projects.locations.reasoningEngines.runtimeRevisions.list` … `aiplatform.projects.locations.skills.revisions.list`) end with "In the REST JSON response the field is `nextPageToken` (...); pass its value as `pageToken`."; the Discovery descriptions do not say this. The name and the response type come from the same method in the Discovery document.
- Shortened from the Discovery document: the `returnPartialSuccess` description of the `operations.list` methods marked "The generic example `projects/example/locations/-` of the text is omitted" is the common `google.longrunning` text, which says "This can only be `true` when reading across collections. For example, when `parent` is set to `"projects/example/locations/-"`." On those routes the example value does not match the method's `flatPath` (the form of `name` in the table), so it does not fit the route, and neither the Discovery document nor the official docs used here say whether these routes support reading across collections; leave `returnPartialSuccess` unset there unless the product documentation says otherwise (the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise").
- Clarified from the Discovery document: where a path variable's description lists resource-name forms of several routes, the sentence "In the text, `X` names another route, not this method" names the forms whose collections differ from the method's `flatPath`; where every form in the description belongs to another route, the cell starts with the format for this method and quotes the Discovery description after it ("The Discovery description reads ..."); substituting such a form into this method's URL sends the request to the other route. The method ID in parentheses is the one method of this Discovery document whose `flatPath` has those collections and that has the same resource and verb (or the same verb, or for a single resource such as `cmekConfig` the matching `get...` / `update...` method); without one, use only the format for this method.
- Field masks in a REST URL: the descriptions list proto field names in snake_case. In a REST URL the field mask is the JSON form, and the protobuf `field_mask.proto` (tag v33.1, https://github.com/protocolbuffers/protobuf/blob/v33.1/src/google/protobuf/field_mask.proto) says under "JSON Encoding of Field Masks": "In JSON, a field mask is encoded as a single string where paths are separated by a comma. Fields name in each path are converted to/from lower-camel naming conventions.".
- Corrected from the Discovery document: the `a2aEndpoint` descriptions of the a2a methods give examples ("e.g., v1/message:send", "e.g., v1/message:stream.", "i.e. `v1/tasks/123`" and "i.e. `v1/tasks/123:subscribe`.") that do not match the URL of each method. Its `path` ends with `/a2a/{+a2aEndpoint}` followed by a fixed suffix for some methods (such as `:send`), so a value that ends with the suffix repeats it in the URL (`...:send:send`), and its `flatPath` gives the endpoint itself. The value of `a2aEndpoint`, taken from the `flatPath` (the part after `/a2a/`, without the suffix that `path` adds), is: `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.tasks.cancel`: `tasks/{tasksId}`; `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.tasks.pushNotificationConfigs`: `tasks/{tasksId}/pushNotificationConfigs`; `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.tasks.pushNotificationConfigs.a2aGetReasoningEngine`: `tasks/{tasksId}/pushNotificationConfigs/{pushNotificationConfigsId}`; `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.tasks.subscribe`: `tasks/{tasksId}`; `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.v1.card`: `v1/card`; `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.v1.extendedAgentCard`: `v1/extendedAgentCard`; `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.v1.message.send`: `v1/message`; `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.v1.message.stream`: `v1/message`; `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.v1.tasks`: `v1/tasks`; `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.v1.tasks.cancel`: `v1/tasks/{tasksId}`; `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.v1.tasks.pushNotificationConfigs`: `v1/tasks/{tasksId}/pushNotificationConfigs`; `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.v1.tasks.pushNotificationConfigs.a2aGetReasoningEngine`: `v1/tasks/{tasksId}/pushNotificationConfigs/{pushNotificationConfigsId}`; `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.v1.tasks.a2aGetReasoningEngine`: `v1/tasks/{tasksId}`; `aiplatform.projects.locations.reasoningEngines.runtimeRevisions.a2a.v1.tasks.subscribe`: `v1/tasks/{tasksId}`. The descriptions in the table are verbatim, except that some `a2aEndpoint` cells end with an appended "Format for this method (from its `flatPath`): ..." sentence taken from the `flatPath`.
- Source: https://aiplatform.googleapis.com/$discovery/rest?version=v1, https://aiplatform.googleapis.com/$discovery/rest?version=v1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
