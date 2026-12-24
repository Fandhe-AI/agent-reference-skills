---
source:
  - https://aiplatform.googleapis.com/$discovery/rest?version=v1
  - https://aiplatform.googleapis.com/$discovery/rest?version=v1beta1
---

# Agent Platform API REST API (aiplatform) (part 13/13)

## Signature / Usage

Base URL: `https://aiplatform.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line, and a parameter or parameter enum value that not every listed version has is marked with its versions ("Only in ...", "Values only in some versions"; "No enum values in ..." means that the parameter lists no values in those versions); a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and the other parameter details of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `aiplatform.reasoningEngines.sandboxEnvironmentSnapshots.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.reasoningEngines.sandboxEnvironmentSnapshots.operations.list`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.reasoningEngines.sandboxEnvironmentSnapshots.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.reasoningEngines.sandboxEnvironmentTemplates.create`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}/sandboxEnvironmentTemplates`
- Creates a SandboxEnvironmentTemplate in a given reasoning engine.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1SandboxEnvironmentTemplate` (v1)](../../rest-schemas/aiplatform/aiplatform-11.md#googlecloudaiplatformv1sandboxenvironmenttemplate), [`GoogleCloudAiplatformV1beta1SandboxEnvironmentTemplate` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-23.md#googlecloudaiplatformv1beta1sandboxenvironmenttemplate); Response: `GoogleLongrunningOperation`
- Request body fields that not every version has (Discovery documents): `persistentDiskConfig`, `useGkeTd`, `warmPoolConfig` (v1beta1 only). Send only the fields of the version you call.

### `aiplatform.reasoningEngines.sandboxEnvironmentTemplates.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes the specific SandboxEnvironmentTemplate.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.reasoningEngines.sandboxEnvironmentTemplates.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets details of the specific SandboxEnvironmentTemplate.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1SandboxEnvironmentTemplate` (v1)](../../rest-schemas/aiplatform/aiplatform-11.md#googlecloudaiplatformv1sandboxenvironmenttemplate), [`GoogleCloudAiplatformV1beta1SandboxEnvironmentTemplate` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-23.md#googlecloudaiplatformv1beta1sandboxenvironmenttemplate)

### `aiplatform.reasoningEngines.sandboxEnvironmentTemplates.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+parent}/sandboxEnvironmentTemplates`
- Lists SandboxEnvironmentTemplates in a given reasoning engine.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1ListSandboxEnvironmentTemplatesResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-8.md#googlecloudaiplatformv1listsandboxenvironmenttemplatesresponse), [`GoogleCloudAiplatformV1beta1ListSandboxEnvironmentTemplatesResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-19.md#googlecloudaiplatformv1beta1listsandboxenvironmenttemplatesresponse)

### `aiplatform.reasoningEngines.sandboxEnvironmentTemplates.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.reasoningEngines.sandboxEnvironmentTemplates.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.reasoningEngines.sandboxEnvironmentTemplates.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.reasoningEngines.sandboxEnvironmentTemplates.operations.list`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.reasoningEngines.sandboxEnvironmentTemplates.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.reasoningEngines.sandboxEnvironmentTemplates.patch`

- Versions: v1beta1
- `PATCH https://aiplatform.googleapis.com/v1beta1/{+name}`
- Updates the specific SandboxEnvironmentTemplate. Only the container image and the warm pool size can be updated.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudAiplatformV1beta1SandboxEnvironmentTemplate`; Response: `GoogleLongrunningOperation`

### `aiplatform.reasoningEngines.sandboxEnvironments.authorizeAccess`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:authorizeAccess`
- Checks whether the caller is authorized to access the sandbox environment. Authorization is performed entirely by the API infrastructure from the `method_policy` below; the handler is a no-op. A successful response means the caller holds `sandboxEnvironments.execute` on the named sandbox. Used by the sandbox data-plane proxy, which forwards the caller's credential and proxies traffic only on success.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1AuthorizeSandboxEnvironmentAccessRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-4.md#googlecloudaiplatformv1authorizesandboxenvironmentaccessrequest), [`GoogleCloudAiplatformV1beta1AuthorizeSandboxEnvironmentAccessRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-14.md#googlecloudaiplatformv1beta1authorizesandboxenvironmentaccessrequest); Response: [`GoogleCloudAiplatformV1AuthorizeSandboxEnvironmentAccessResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-4.md#googlecloudaiplatformv1authorizesandboxenvironmentaccessresponse), [`GoogleCloudAiplatformV1beta1AuthorizeSandboxEnvironmentAccessResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-14.md#googlecloudaiplatformv1beta1authorizesandboxenvironmentaccessresponse)

### `aiplatform.reasoningEngines.sandboxEnvironments.bidiExecute`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}:bidiExecute`
- Executes using a sandbox environment with bidirectional streaming.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudAiplatformV1beta1BidiExecuteSandboxEnvironmentRequest`; Response: `GoogleCloudAiplatformV1beta1BidiExecuteSandboxEnvironmentResponse`

### `aiplatform.reasoningEngines.sandboxEnvironments.create`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}/sandboxEnvironments`
- Creates a SandboxEnvironment in a given reasoning engine.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1SandboxEnvironment` (v1)](../../rest-schemas/aiplatform/aiplatform-10.md#googlecloudaiplatformv1sandboxenvironment), [`GoogleCloudAiplatformV1beta1SandboxEnvironment` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-23.md#googlecloudaiplatformv1beta1sandboxenvironment); Response: `GoogleLongrunningOperation`

### `aiplatform.reasoningEngines.sandboxEnvironments.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes the specific SandboxEnvironment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.reasoningEngines.sandboxEnvironments.execute`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:execute`
- Executes using a sandbox environment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1ExecuteSandboxEnvironmentRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-6.md#googlecloudaiplatformv1executesandboxenvironmentrequest), [`GoogleCloudAiplatformV1beta1ExecuteSandboxEnvironmentRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-16.md#googlecloudaiplatformv1beta1executesandboxenvironmentrequest); Response: [`GoogleCloudAiplatformV1ExecuteSandboxEnvironmentResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-6.md#googlecloudaiplatformv1executesandboxenvironmentresponse), [`GoogleCloudAiplatformV1beta1ExecuteSandboxEnvironmentResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-16.md#googlecloudaiplatformv1beta1executesandboxenvironmentresponse)

### `aiplatform.reasoningEngines.sandboxEnvironments.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets details of the specific SandboxEnvironment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1SandboxEnvironment` (v1)](../../rest-schemas/aiplatform/aiplatform-10.md#googlecloudaiplatformv1sandboxenvironment), [`GoogleCloudAiplatformV1beta1SandboxEnvironment` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-23.md#googlecloudaiplatformv1beta1sandboxenvironment)

### `aiplatform.reasoningEngines.sandboxEnvironments.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+parent}/sandboxEnvironments`
- Lists SandboxEnvironments in a given reasoning engine.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1ListSandboxEnvironmentsResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-8.md#googlecloudaiplatformv1listsandboxenvironmentsresponse), [`GoogleCloudAiplatformV1beta1ListSandboxEnvironmentsResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-19.md#googlecloudaiplatformv1beta1listsandboxenvironmentsresponse)

### `aiplatform.reasoningEngines.sandboxEnvironments.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.reasoningEngines.sandboxEnvironments.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.reasoningEngines.sandboxEnvironments.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.reasoningEngines.sandboxEnvironments.operations.list`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.reasoningEngines.sandboxEnvironments.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.reasoningEngines.sandboxEnvironments.pause`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:pause`
- Pauses the specific SandboxEnvironment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1PauseSandboxEnvironmentRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-9.md#googlecloudaiplatformv1pausesandboxenvironmentrequest), [`GoogleCloudAiplatformV1beta1PauseSandboxEnvironmentRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-21.md#googlecloudaiplatformv1beta1pausesandboxenvironmentrequest); Response: `GoogleLongrunningOperation`

### `aiplatform.reasoningEngines.sandboxEnvironments.resume`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:resume`
- Resumes the specific SandboxEnvironment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1ResumeSandboxEnvironmentRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-10.md#googlecloudaiplatformv1resumesandboxenvironmentrequest), [`GoogleCloudAiplatformV1beta1ResumeSandboxEnvironmentRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-22.md#googlecloudaiplatformv1beta1resumesandboxenvironmentrequest); Response: `GoogleLongrunningOperation`

### `aiplatform.reasoningEngines.sandboxEnvironments.snapshot`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:snapshot`
- Snapshots the specific SandboxEnvironment resource and creates a SandboxEnvironmentSnapshot resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1SandboxEnvironmentSnapshot` (v1)](../../rest-schemas/aiplatform/aiplatform-10.md#googlecloudaiplatformv1sandboxenvironmentsnapshot), [`GoogleCloudAiplatformV1beta1SandboxEnvironmentSnapshot` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-23.md#googlecloudaiplatformv1beta1sandboxenvironmentsnapshot); Response: `GoogleLongrunningOperation`
- Output-only response field that not every version has (Discovery documents): `useGkeTd` (v1beta1 only; defined as `Output only` in the v1beta1 schema, so do not send it in a request body).

### `aiplatform.reasoningEngines.sessions.appendEvent`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}:appendEvent`
- Appends an event to a given session.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudAiplatformV1beta1SessionEvent`; Response: `GoogleCloudAiplatformV1beta1AppendEventResponse`

### `aiplatform.reasoningEngines.sessions.create`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+parent}/sessions`
- Creates a new Session.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudAiplatformV1beta1Session`; Response: `GoogleLongrunningOperation`

### `aiplatform.reasoningEngines.sessions.delete`

- Versions: v1beta1
- `DELETE https://aiplatform.googleapis.com/v1beta1/{+name}`
- Deletes details of the specific Session.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.reasoningEngines.sessions.events.list`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+parent}/events`
- Lists Events in a given session.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudAiplatformV1beta1ListEventsResponse`

### `aiplatform.reasoningEngines.sessions.get`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}`
- Gets details of the specific Session.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudAiplatformV1beta1Session`

### `aiplatform.reasoningEngines.sessions.list`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+parent}/sessions`
- Lists Sessions in a given reasoning engine.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudAiplatformV1beta1ListSessionsResponse`

### `aiplatform.reasoningEngines.sessions.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.reasoningEngines.sessions.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.reasoningEngines.sessions.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.reasoningEngines.sessions.operations.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.reasoningEngines.sessions.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.reasoningEngines.sessions.patch`

- Versions: v1beta1
- `PATCH https://aiplatform.googleapis.com/v1beta1/{+name}`
- Updates the specific Session.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudAiplatformV1beta1Session`; Response: `GoogleCloudAiplatformV1beta1Session`

### `aiplatform.reasoningEngines.streamQuery`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:streamQuery`
- Streams queries using a reasoning engine.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1StreamQueryReasoningEngineRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-12.md#googlecloudaiplatformv1streamqueryreasoningenginerequest), [`GoogleCloudAiplatformV1beta1StreamQueryReasoningEngineRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-24.md#googlecloudaiplatformv1beta1streamqueryreasoningenginerequest); Response: `GoogleApiHttpBody`

### `aiplatform.schedules.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.schedules.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.schedules.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.schedules.operations.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.schedules.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.semanticGovernancePolicies.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.semanticGovernancePolicies.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.semanticGovernancePolicies.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.semanticGovernancePolicies.operations.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.semanticGovernancePolicies.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.semanticGovernancePolicySets.operations.cancel`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.semanticGovernancePolicySets.operations.delete`

- Versions: v1beta1
- `DELETE https://aiplatform.googleapis.com/v1beta1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.semanticGovernancePolicySets.operations.get`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.semanticGovernancePolicySets.operations.list`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.semanticGovernancePolicySets.operations.wait`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.servingProfiles.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.servingProfiles.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.servingProfiles.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.servingProfiles.operations.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.servingProfiles.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.skills.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.skills.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.skills.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.skills.operations.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.skills.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.specialistPools.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.specialistPools.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.specialistPools.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.specialistPools.operations.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.specialistPools.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.studies.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.studies.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.studies.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.studies.operations.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.studies.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.studies.trials.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.studies.trials.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.studies.trials.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.studies.trials.operations.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.studies.trials.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.taskStores.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.taskStores.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.taskStores.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.taskStores.operations.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.taskStores.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.tensorboards.experiments.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.tensorboards.experiments.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.tensorboards.experiments.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.tensorboards.experiments.operations.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.tensorboards.experiments.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.tensorboards.experiments.runs.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.tensorboards.experiments.runs.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.tensorboards.experiments.runs.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.tensorboards.experiments.runs.operations.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.tensorboards.experiments.runs.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.tensorboards.experiments.runs.timeSeries.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.tensorboards.experiments.runs.timeSeries.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.tensorboards.experiments.runs.timeSeries.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.tensorboards.experiments.runs.timeSeries.operations.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.tensorboards.experiments.runs.timeSeries.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.tensorboards.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.tensorboards.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.tensorboards.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.tensorboards.operations.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.tensorboards.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.trainingPipelines.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.trainingPipelines.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.trainingPipelines.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.trainingPipelines.operations.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.trainingPipelines.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.tuningJobs.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.tuningJobs.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.tuningJobs.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.tuningJobs.operations.list`

- Versions: v1
- `GET https://aiplatform.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.tuningJobs.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.evaluateDataset`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1:evaluateDataset`
- Evaluates a dataset based on a set of given metrics.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1EvaluateDatasetRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-5.md#googlecloudaiplatformv1evaluatedatasetrequest), [`GoogleCloudAiplatformV1beta1EvaluateDatasetRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-16.md#googlecloudaiplatformv1beta1evaluatedatasetrequest); Response: `GoogleLongrunningOperation`

### `aiplatform.evaluateInstances`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1:evaluateInstances`
- Evaluates instances based on a given metric.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1EvaluateInstancesRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-5.md#googlecloudaiplatformv1evaluateinstancesrequest), [`GoogleCloudAiplatformV1beta1EvaluateInstancesRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-16.md#googlecloudaiplatformv1beta1evaluateinstancesrequest); Response: [`GoogleCloudAiplatformV1EvaluateInstancesResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-5.md#googlecloudaiplatformv1evaluateinstancesresponse), [`GoogleCloudAiplatformV1beta1EvaluateInstancesResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-16.md#googlecloudaiplatformv1beta1evaluateinstancesresponse)

### `aiplatform.generateInstanceRubrics`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1:generateInstanceRubrics`
- Generates rubrics for a given prompt. A rubric represents a single testable criterion for evaluation. One input prompt could have multiple rubrics This RPC allows users to get suggested rubrics based on provided prompt, which can then be reviewed and used for subsequent evaluations.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1GenerateInstanceRubricsRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-7.md#googlecloudaiplatformv1generateinstancerubricsrequest), [`GoogleCloudAiplatformV1beta1GenerateInstanceRubricsRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-18.md#googlecloudaiplatformv1beta1generateinstancerubricsrequest); Response: [`GoogleCloudAiplatformV1GenerateInstanceRubricsResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-7.md#googlecloudaiplatformv1generateinstancerubricsresponse), [`GoogleCloudAiplatformV1beta1GenerateInstanceRubricsResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-18.md#googlecloudaiplatformv1beta1generateinstancerubricsresponse)

### `aiplatform.vertexExpress.Eligibility.check`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/vertexExpress/Eligibility:check`
- Checks whether the user is eligible to sign up for Vertex AI Express Mode.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudAiplatformV1beta1CheckSignUpEligibilityResponse`

### `aiplatform.vertexExpress.retrieveExpressProject`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/vertexExpress:retrieveExpressProject`
- Retrieves the project for Vertex AI Express Mode.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudAiplatformV1beta1RetrieveExpressProjectResponse`

### `aiplatform.vertexExpress.signUp`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/vertexExpress:signUp`
- Signs up the user for Vertex AI Express Mode. If the user is already signed up, the existing ExpressProject will be returned.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudAiplatformV1beta1SignUpRequest`; Response: `GoogleCloudAiplatformV1beta1ExpressProject`

### Example request

Generated from the Discovery entry of `aiplatform.reasoningEngines.sandboxEnvironmentSnapshots.operations.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/reasoningEngines/REASONING_ENGINE/sandboxEnvironmentSnapshots/SANDBOX_ENVIRONMENT_SNAPSHOT/operations/OPERATION HTTP/1.1
Host: aiplatform.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `aiplatform.reasoningEngines.sandboxEnvironmentSnapshots.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/sandboxEnvironmentSnapshots/{sandboxEnvironmentSnapshotsId}/operations/{operationsId}`. |

### `aiplatform.reasoningEngines.sandboxEnvironmentSnapshots.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/sandboxEnvironmentSnapshots/{sandboxEnvironmentSnapshotsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.reasoningEngines.sandboxEnvironmentSnapshots.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/sandboxEnvironmentSnapshots/{sandboxEnvironmentSnapshotsId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.reasoningEngines.sandboxEnvironmentTemplates.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the reasoning engine to create the SandboxEnvironmentTemplate in. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `aiplatform.reasoningEngines.sandboxEnvironmentTemplates.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the SandboxEnvironmentTemplate to delete. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/sandboxEnvironmentTemplates/{sandboxEnvironmentTemplatesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `aiplatform.reasoningEngines.sandboxEnvironmentTemplates.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the sandbox environment template. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/sandboxEnvironmentTemplates/{sandboxEnvironmentTemplatesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `aiplatform.reasoningEngines.sandboxEnvironmentTemplates.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the reasoning engine to list sandbox environment templates from. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `filter` | query | string | no | Optional. The standard list filter. More detail in AIP-160 (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of SandboxEnvironmentTemplates to return. The service may return fewer than this value. If unspecified, at most 100 SandboxEnvironmentTemplates will be returned. |
| `pageToken` | query | string | no | Optional. The standard list page token, received from a previous `ListSandboxEnvironmentTemplates` call. Provide this to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1ListSandboxEnvironmentTemplatesResponse`); pass its value as `pageToken`. |

### `aiplatform.reasoningEngines.sandboxEnvironmentTemplates.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/sandboxEnvironmentTemplates/{sandboxEnvironmentTemplatesId}/operations/{operationsId}`. |

### `aiplatform.reasoningEngines.sandboxEnvironmentTemplates.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/sandboxEnvironmentTemplates/{sandboxEnvironmentTemplatesId}/operations/{operationsId}`. |

### `aiplatform.reasoningEngines.sandboxEnvironmentTemplates.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/sandboxEnvironmentTemplates/{sandboxEnvironmentTemplatesId}/operations/{operationsId}`. |

### `aiplatform.reasoningEngines.sandboxEnvironmentTemplates.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/sandboxEnvironmentTemplates/{sandboxEnvironmentTemplatesId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.reasoningEngines.sandboxEnvironmentTemplates.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/sandboxEnvironmentTemplates/{sandboxEnvironmentTemplatesId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.reasoningEngines.sandboxEnvironmentTemplates.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name of the SandboxEnvironmentTemplate. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/sandboxEnvironmentTemplates/{sandboxEnvironmentTemplatesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The fields to update. Only these paths are supported: \* `custom_container_environment.custom_container_spec.image_uri` \* `warm_pool_config.target_instance_count` \* `warm_pool_config.update_strategy`. In the REST URL, send each path in lowerCamelCase: `customContainerEnvironment.customContainerSpec.imageUri`, `warmPoolConfig.targetInstanceCount`, `warmPoolConfig.updateStrategy` (see Notes). |

### `aiplatform.reasoningEngines.sandboxEnvironments.authorizeAccess` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the sandbox environment to authorize access to. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/sandboxEnvironments/{sandboxEnvironmentsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `aiplatform.reasoningEngines.sandboxEnvironments.bidiExecute` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the sandbox environment to execute. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/sandboxEnvironments/{sandboxEnvironmentsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `aiplatform.reasoningEngines.sandboxEnvironments.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the reasoning engine to create the SandboxEnvironment in. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `aiplatform.reasoningEngines.sandboxEnvironments.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the SandboxEnvironment to delete. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/sandboxEnvironments/{sandboxEnvironmentsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `aiplatform.reasoningEngines.sandboxEnvironments.execute` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the sandbox environment to execute. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/sandboxEnvironments/{sandboxEnvironmentsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `aiplatform.reasoningEngines.sandboxEnvironments.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the sandbox environment. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/sandboxEnvironments/{sandboxEnvironmentsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `aiplatform.reasoningEngines.sandboxEnvironments.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the reasoning engine to list sandbox environments from. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `filter` | query | string | no | Optional. The standard list filter. More detail in AIP-160 (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of SandboxEnvironments to return. The service may return fewer than this value. If unspecified, at most 100 SandboxEnvironments will be returned. |
| `pageToken` | query | string | no | Optional. The standard list page token, received from a previous `ListSandboxEnvironments` call. Provide this to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1ListSandboxEnvironmentsResponse`); pass its value as `pageToken`. |

### `aiplatform.reasoningEngines.sandboxEnvironments.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/sandboxEnvironments/{sandboxEnvironmentsId}/operations/{operationsId}`. |

### `aiplatform.reasoningEngines.sandboxEnvironments.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/sandboxEnvironments/{sandboxEnvironmentsId}/operations/{operationsId}`. |

### `aiplatform.reasoningEngines.sandboxEnvironments.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/sandboxEnvironments/{sandboxEnvironmentsId}/operations/{operationsId}`. |

### `aiplatform.reasoningEngines.sandboxEnvironments.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/sandboxEnvironments/{sandboxEnvironmentsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.reasoningEngines.sandboxEnvironments.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/sandboxEnvironments/{sandboxEnvironmentsId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.reasoningEngines.sandboxEnvironments.pause` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the sandbox environment to pause. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/sandboxEnvironments/{sandboxEnvironmentsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `aiplatform.reasoningEngines.sandboxEnvironments.resume` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the sandbox environment to resume. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/sandboxEnvironments/{sandboxEnvironmentsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `aiplatform.reasoningEngines.sandboxEnvironments.snapshot` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the sandbox environment to snapshot. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/sandboxEnvironments/{sandboxEnvironmentsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `aiplatform.reasoningEngines.sessions.appendEvent` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the session to append event to. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/sessions/{sessionsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `aiplatform.reasoningEngines.sessions.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the location to create the session in. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `sessionId` | query | string | no | Optional. The user defined ID to use for session, which will become the final component of the session resource name. If not provided, Vertex AI will generate a value for this ID. This value may be up to 63 characters, and valid characters are `[a-z0-9-]`. The first and last characters must be a letter or number. Prefer an ID that contains at least one letter. An ID made up only of digits cannot be reused by a new session until the original session has been permanently deleted, which happens some time after you delete it. An ID containing a letter becomes available again as soon as the session is deleted. |

### `aiplatform.reasoningEngines.sessions.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the session. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/sessions/{sessionsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `aiplatform.reasoningEngines.sessions.events.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the session to list events from. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/sessions/{sessionsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `filter` | query | string | no | Optional. The standard list filter. Supported fields: \* `timestamp` range (i.e. `timestamp>="2025-01-31T11:30:00-04:00"` where the timestamp is in RFC 3339 format) More detail in AIP-160 (https://google.aip.dev/160). |
| `orderBy` | query | string | no | Optional. A comma-separated list of fields to order by, sorted in ascending order. Use "desc" after a field name for descending. Supported fields: \* `timestamp` Example: `timestamp desc`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of events to return. The service may return fewer than this value. If unspecified, at most 100 events will be returned. These events are ordered by timestamp in ascending order. |
| `pageToken` | query | string | no | Optional. The next_page_token value returned from a previous list SessionService.ListEvents call. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1beta1ListEventsResponse`); pass its value as `pageToken`. |

### `aiplatform.reasoningEngines.sessions.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the session. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/sessions/{sessionsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `aiplatform.reasoningEngines.sessions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the location to list sessions from. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `filter` | query | string | no | Optional. The standard list filter. Supported fields: \* `display_name` \* `user_id` \* `labels` Example: `display_name="abc"`, `user_id="123"`, `labels.key="value"`. |
| `orderBy` | query | string | no | Optional. A comma-separated list of fields to order by, sorted in ascending order. Use "desc" after a field name for descending. Supported fields: \* `create_time` \* `update_time` Example: `create_time desc`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of sessions to return. The service may return fewer than this value. If unspecified, the default page size is 100. Values greater than 100 will be capped at 100. |
| `pageToken` | query | string | no | Optional. The next_page_token value returned from a previous list SessionService.ListSessions call. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1beta1ListSessionsResponse`); pass its value as `pageToken`. |

### `aiplatform.reasoningEngines.sessions.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/sessions/{sessionsId}/operations/{operationsId}`. |

### `aiplatform.reasoningEngines.sessions.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/sessions/{sessionsId}/operations/{operationsId}`. |

### `aiplatform.reasoningEngines.sessions.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/sessions/{sessionsId}/operations/{operationsId}`. |

### `aiplatform.reasoningEngines.sessions.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/sessions/{sessionsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.reasoningEngines.sessions.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/sessions/{sessionsId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.reasoningEngines.sessions.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name of the session. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}/sessions/{sessionsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask is used to control which fields get updated. If the mask is not present, all fields will be updated. |

### `aiplatform.reasoningEngines.streamQuery` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the ReasoningEngine resource to use. Format for this method (from its `flatPath`): `reasoningEngines/{reasoningEnginesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `aiplatform.schedules.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `schedules/{schedulesId}/operations/{operationsId}`. |

### `aiplatform.schedules.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `schedules/{schedulesId}/operations/{operationsId}`. |

### `aiplatform.schedules.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `schedules/{schedulesId}/operations/{operationsId}`. |

### `aiplatform.schedules.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `schedules/{schedulesId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.schedules.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `schedules/{schedulesId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.semanticGovernancePolicies.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `semanticGovernancePolicies/{semanticGovernancePoliciesId}/operations/{operationsId}`. |

### `aiplatform.semanticGovernancePolicies.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `semanticGovernancePolicies/{semanticGovernancePoliciesId}/operations/{operationsId}`. |

### `aiplatform.semanticGovernancePolicies.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `semanticGovernancePolicies/{semanticGovernancePoliciesId}/operations/{operationsId}`. |

### `aiplatform.semanticGovernancePolicies.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `semanticGovernancePolicies/{semanticGovernancePoliciesId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.semanticGovernancePolicies.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `semanticGovernancePolicies/{semanticGovernancePoliciesId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.semanticGovernancePolicySets.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `semanticGovernancePolicySets/{semanticGovernancePolicySetsId}/operations/{operationsId}`. |

### `aiplatform.semanticGovernancePolicySets.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `semanticGovernancePolicySets/{semanticGovernancePolicySetsId}/operations/{operationsId}`. |

### `aiplatform.semanticGovernancePolicySets.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `semanticGovernancePolicySets/{semanticGovernancePolicySetsId}/operations/{operationsId}`. |

### `aiplatform.semanticGovernancePolicySets.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `semanticGovernancePolicySets/{semanticGovernancePolicySetsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.semanticGovernancePolicySets.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `semanticGovernancePolicySets/{semanticGovernancePolicySetsId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.servingProfiles.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `servingProfiles/{servingProfilesId}/operations/{operationsId}`. |

### `aiplatform.servingProfiles.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `servingProfiles/{servingProfilesId}/operations/{operationsId}`. |

### `aiplatform.servingProfiles.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `servingProfiles/{servingProfilesId}/operations/{operationsId}`. |

### `aiplatform.servingProfiles.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `servingProfiles/{servingProfilesId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.servingProfiles.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `servingProfiles/{servingProfilesId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.skills.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `skills/{skillsId}/operations/{operationsId}`. |

### `aiplatform.skills.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `skills/{skillsId}/operations/{operationsId}`. |

### `aiplatform.skills.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `skills/{skillsId}/operations/{operationsId}`. |

### `aiplatform.skills.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `skills/{skillsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.skills.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `skills/{skillsId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.specialistPools.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `specialistPools/{specialistPoolsId}/operations/{operationsId}`. |

### `aiplatform.specialistPools.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `specialistPools/{specialistPoolsId}/operations/{operationsId}`. |

### `aiplatform.specialistPools.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `specialistPools/{specialistPoolsId}/operations/{operationsId}`. |

### `aiplatform.specialistPools.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `specialistPools/{specialistPoolsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.specialistPools.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `specialistPools/{specialistPoolsId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.studies.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `studies/{studiesId}/operations/{operationsId}`. |

### `aiplatform.studies.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `studies/{studiesId}/operations/{operationsId}`. |

### `aiplatform.studies.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `studies/{studiesId}/operations/{operationsId}`. |

### `aiplatform.studies.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `studies/{studiesId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.studies.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `studies/{studiesId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.studies.trials.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `studies/{studiesId}/trials/{trialsId}/operations/{operationsId}`. |

### `aiplatform.studies.trials.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `studies/{studiesId}/trials/{trialsId}/operations/{operationsId}`. |

### `aiplatform.studies.trials.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `studies/{studiesId}/trials/{trialsId}/operations/{operationsId}`. |

### `aiplatform.studies.trials.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `studies/{studiesId}/trials/{trialsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.studies.trials.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `studies/{studiesId}/trials/{trialsId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.taskStores.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `taskStores/{taskStoresId}/operations/{operationsId}`. |

### `aiplatform.taskStores.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `taskStores/{taskStoresId}/operations/{operationsId}`. |

### `aiplatform.taskStores.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `taskStores/{taskStoresId}/operations/{operationsId}`. |

### `aiplatform.taskStores.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `taskStores/{taskStoresId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.taskStores.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `taskStores/{taskStoresId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.tensorboards.experiments.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `tensorboards/{tensorboardsId}/experiments/{experimentsId}/operations/{operationsId}`. |

### `aiplatform.tensorboards.experiments.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `tensorboards/{tensorboardsId}/experiments/{experimentsId}/operations/{operationsId}`. |

### `aiplatform.tensorboards.experiments.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `tensorboards/{tensorboardsId}/experiments/{experimentsId}/operations/{operationsId}`. |

### `aiplatform.tensorboards.experiments.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `tensorboards/{tensorboardsId}/experiments/{experimentsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.tensorboards.experiments.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `tensorboards/{tensorboardsId}/experiments/{experimentsId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.tensorboards.experiments.runs.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `tensorboards/{tensorboardsId}/experiments/{experimentsId}/runs/{runsId}/operations/{operationsId}`. |

### `aiplatform.tensorboards.experiments.runs.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `tensorboards/{tensorboardsId}/experiments/{experimentsId}/runs/{runsId}/operations/{operationsId}`. |

### `aiplatform.tensorboards.experiments.runs.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `tensorboards/{tensorboardsId}/experiments/{experimentsId}/runs/{runsId}/operations/{operationsId}`. |

### `aiplatform.tensorboards.experiments.runs.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `tensorboards/{tensorboardsId}/experiments/{experimentsId}/runs/{runsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.tensorboards.experiments.runs.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `tensorboards/{tensorboardsId}/experiments/{experimentsId}/runs/{runsId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.tensorboards.experiments.runs.timeSeries.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `tensorboards/{tensorboardsId}/experiments/{experimentsId}/runs/{runsId}/timeSeries/{timeSeriesId}/operations/{operationsId}`. |

### `aiplatform.tensorboards.experiments.runs.timeSeries.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `tensorboards/{tensorboardsId}/experiments/{experimentsId}/runs/{runsId}/timeSeries/{timeSeriesId}/operations/{operationsId}`. |

### `aiplatform.tensorboards.experiments.runs.timeSeries.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `tensorboards/{tensorboardsId}/experiments/{experimentsId}/runs/{runsId}/timeSeries/{timeSeriesId}/operations/{operationsId}`. |

### `aiplatform.tensorboards.experiments.runs.timeSeries.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `tensorboards/{tensorboardsId}/experiments/{experimentsId}/runs/{runsId}/timeSeries/{timeSeriesId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.tensorboards.experiments.runs.timeSeries.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `tensorboards/{tensorboardsId}/experiments/{experimentsId}/runs/{runsId}/timeSeries/{timeSeriesId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.tensorboards.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `tensorboards/{tensorboardsId}/operations/{operationsId}`. |

### `aiplatform.tensorboards.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `tensorboards/{tensorboardsId}/operations/{operationsId}`. |

### `aiplatform.tensorboards.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `tensorboards/{tensorboardsId}/operations/{operationsId}`. |

### `aiplatform.tensorboards.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `tensorboards/{tensorboardsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.tensorboards.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `tensorboards/{tensorboardsId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.trainingPipelines.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `trainingPipelines/{trainingPipelinesId}/operations/{operationsId}`. |

### `aiplatform.trainingPipelines.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `trainingPipelines/{trainingPipelinesId}/operations/{operationsId}`. |

### `aiplatform.trainingPipelines.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `trainingPipelines/{trainingPipelinesId}/operations/{operationsId}`. |

### `aiplatform.trainingPipelines.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `trainingPipelines/{trainingPipelinesId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.trainingPipelines.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `trainingPipelines/{trainingPipelinesId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.tuningJobs.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `tuningJobs/{tuningJobsId}/operations/{operationsId}`. |

### `aiplatform.tuningJobs.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `tuningJobs/{tuningJobsId}/operations/{operationsId}`. |

### `aiplatform.tuningJobs.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `tuningJobs/{tuningJobsId}/operations/{operationsId}`. |

### `aiplatform.tuningJobs.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `tuningJobs/{tuningJobsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.tuningJobs.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `tuningJobs/{tuningJobsId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.vertexExpress.retrieveExpressProject` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `getDefaultApiKey` | query | boolean | no | Optional. Whether to return the default API key string in the response. |

## Notes

- Generated from the Discovery document(s) v1, v1beta1 of `aiplatform` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/aiplatform.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261201) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/aiplatform.v1.json, v1beta1 (revision 20261201) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/aiplatform.v1beta1.json). Resources on this page: reasoningEngines, schedules, semanticGovernancePolicies, semanticGovernancePolicySets, servingProfiles, skills, specialistPools, studies, taskStores, tensorboards, trainingPipelines, tuningJobs, v1, vertexExpress.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/aiplatform/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Corrected from the Discovery document: the description of `parent` in `aiplatform.reasoningEngines.sandboxEnvironmentTemplates.create` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `parent` is `^reasoningEngines/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.reasoningEngines.sandboxEnvironmentTemplates.delete` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/sandboxEnvironmentTemplates/{sandbox_environment_template}`, but the path pattern of `name` is `^reasoningEngines/[^/]+/sandboxEnvironmentTemplates/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.reasoningEngines.sandboxEnvironmentTemplates.get` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/sandboxEnvironmentTemplates/{sandbox_environment_template}`, but the path pattern of `name` is `^reasoningEngines/[^/]+/sandboxEnvironmentTemplates/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `parent` in `aiplatform.reasoningEngines.sandboxEnvironmentTemplates.list` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `parent` is `^reasoningEngines/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.reasoningEngines.sandboxEnvironmentTemplates.patch` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/sandboxEnvironmentTemplates/{sandbox_environment_template}`, but the path pattern of `name` is `^reasoningEngines/[^/]+/sandboxEnvironmentTemplates/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.reasoningEngines.sandboxEnvironments.authorizeAccess` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/sandboxEnvironments/{sandbox_environment}`, but the path pattern of `name` is `^reasoningEngines/[^/]+/sandboxEnvironments/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.reasoningEngines.sandboxEnvironments.bidiExecute` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/sandboxEnvironments/{sandbox_environment}`, but the path pattern of `name` is `^reasoningEngines/[^/]+/sandboxEnvironments/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `parent` in `aiplatform.reasoningEngines.sandboxEnvironments.create` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `parent` is `^reasoningEngines/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.reasoningEngines.sandboxEnvironments.delete` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/sandboxEnvironments/{sandbox_environment}`, but the path pattern of `name` is `^reasoningEngines/[^/]+/sandboxEnvironments/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.reasoningEngines.sandboxEnvironments.execute` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/sandboxEnvironments/{sandbox_environment}`, but the path pattern of `name` is `^reasoningEngines/[^/]+/sandboxEnvironments/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.reasoningEngines.sandboxEnvironments.get` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/sandboxEnvironments/{sandbox_environment}`, but the path pattern of `name` is `^reasoningEngines/[^/]+/sandboxEnvironments/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `parent` in `aiplatform.reasoningEngines.sandboxEnvironments.list` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `parent` is `^reasoningEngines/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.reasoningEngines.sandboxEnvironments.pause` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/sandboxEnvironments/{sandbox_environment}`, but the path pattern of `name` is `^reasoningEngines/[^/]+/sandboxEnvironments/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.reasoningEngines.sandboxEnvironments.resume` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/sandboxEnvironments/{sandbox_environment}`, but the path pattern of `name` is `^reasoningEngines/[^/]+/sandboxEnvironments/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.reasoningEngines.sandboxEnvironments.snapshot` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/sandboxEnvironments/{sandbox_environment}`, but the path pattern of `name` is `^reasoningEngines/[^/]+/sandboxEnvironments/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.reasoningEngines.sessions.appendEvent` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/sessions/{session}`, but the path pattern of `name` is `^reasoningEngines/[^/]+/sessions/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `parent` in `aiplatform.reasoningEngines.sessions.create` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `parent` is `^reasoningEngines/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.reasoningEngines.sessions.delete` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/sessions/{session}`, but the path pattern of `name` is `^reasoningEngines/[^/]+/sessions/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `parent` in `aiplatform.reasoningEngines.sessions.events.list` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/sessions/{session}`, but the path pattern of `parent` is `^reasoningEngines/[^/]+/sessions/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.reasoningEngines.sessions.get` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}/sessions/{session}`, but the path pattern of `name` is `^reasoningEngines/[^/]+/sessions/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `parent` in `aiplatform.reasoningEngines.sessions.list` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `parent` is `^reasoningEngines/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `aiplatform.reasoningEngines.streamQuery` gives the resource name format `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}`, but the path pattern of `name` is `^reasoningEngines/[^/]+$`; a value must match the pattern to reach the route.
- Regional endpoints: the Discovery documents (`aiplatform` v1 revision 20261201, v1beta1 revision 20261201) each list 52 endpoints of the form `https://LOCATION-aiplatform.googleapis.com/` (Locational Endpoint) for LOCATION in `africa-south1`, `asia-east1`, `asia-east2`, `asia-northeast1`, `asia-northeast2`, `asia-northeast3`, `asia-south1`, `asia-south2`, `asia-southeast1`, `asia-southeast2`, `asia-southeast3`, `australia-southeast1`, `australia-southeast2`, `eu`, `europe-central2`, `europe-north1`, `europe-north2`, `europe-southwest1`, `europe-west1`, `europe-west10`, `europe-west12`, `europe-west15`, `europe-west2`, `europe-west3`, `europe-west4`, `europe-west6`, `europe-west8`, `europe-west9`, `me-central1`, `me-central2`, `me-west1`, `northamerica-northeast1`, `northamerica-northeast2`, `southamerica-east1`, `southamerica-west1`, `us`, `us-central1`, `us-central2`, `us-east1`, `us-east4`, `us-east5`, `us-east7`, `us-south1`, `us-west1`, `us-west2`, `us-west3`, `us-west4`, `us-west8`, `https://aiplatform.LOCATION.rep.googleapis.com/` (Regional Endpoint) for LOCATION in `eu`, `us` and `https://aiplatform-preprod.LOCATION.rep.googleapis.com/` (Regional Endpoint) for LOCATION in `eu`, `us`. The method URLs above use the global host `https://aiplatform.googleapis.com/`; to send a request through one of these endpoints, replace the host with the endpoint for the resource's location (for example `https://africa-south1-aiplatform.googleapis.com/`) and keep the path.
- Added to the Discovery description: the `pageToken` rows of 23 methods (`aiplatform.reasoningEngines.sandboxEnvironmentSnapshots.operations.list` … `aiplatform.tuningJobs.operations.list`) end with "In the REST JSON response the field is `nextPageToken` (...); pass its value as `pageToken`."; the Discovery descriptions do not say this. The name and the response type come from the same method in the Discovery document.
- Shortened from the Discovery document: the `returnPartialSuccess` description of the `operations.list` methods marked "The generic example `projects/example/locations/-` of the text is omitted" is the common `google.longrunning` text, which says "This can only be `true` when reading across collections. For example, when `parent` is set to `"projects/example/locations/-"`." On those routes the example value does not match the method's `flatPath` (the form of `name` in the table), so it does not fit the route, and neither the Discovery document nor the official docs used here say whether these routes support reading across collections; leave `returnPartialSuccess` unset there unless the product documentation says otherwise (the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise").
- Shortened from the Discovery document: the path variables marked "Shortened from the Discovery description, which gives the resource-name format of another route" have a description whose resource-name format is that of another route of the API; the table omits that format and shows the format from the method's `flatPath`, which is the route that the method's URL takes. The original descriptions are in the Discovery documents under Source.
- Field masks in a REST URL: the descriptions list proto field names in snake_case. In a REST URL the field mask is the JSON form, and the protobuf `field_mask.proto` (tag v33.1, https://github.com/protocolbuffers/protobuf/blob/v33.1/src/google/protobuf/field_mask.proto) says under "JSON Encoding of Field Masks": "In JSON, a field mask is encoded as a single string where paths are separated by a comma. Fields name in each path are converted to/from lower-camel naming conventions.".
- Source: https://aiplatform.googleapis.com/$discovery/rest?version=v1, https://aiplatform.googleapis.com/$discovery/rest?version=v1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
