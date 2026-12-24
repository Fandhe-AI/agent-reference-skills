---
source:
  - https://aiplatform.googleapis.com/$discovery/rest?version=v1
  - https://aiplatform.googleapis.com/$discovery/rest?version=v1beta1
---

# Agent Platform API REST API (aiplatform) (part 11/13)

## Signature / Usage

Base URL: `https://aiplatform.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line, and a parameter or parameter enum value that not every listed version has is marked with its versions ("Only in ...", "Values only in some versions"; "No enum values in ..." means that the parameter lists no values in those versions); a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and the other parameter details of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `aiplatform.projects.locations.specialistPools.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a SpecialistPool as well as all Specialists in the pool.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.specialistPools.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets a SpecialistPool.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1SpecialistPool` (v1)](../../rest-schemas/aiplatform/aiplatform-12.md#googlecloudaiplatformv1specialistpool), [`GoogleCloudAiplatformV1beta1SpecialistPool` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-24.md#googlecloudaiplatformv1beta1specialistpool)

### `aiplatform.projects.locations.specialistPools.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+parent}/specialistPools`
- Lists SpecialistPools in a Location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1ListSpecialistPoolsResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-8.md#googlecloudaiplatformv1listspecialistpoolsresponse), [`GoogleCloudAiplatformV1beta1ListSpecialistPoolsResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-19.md#googlecloudaiplatformv1beta1listspecialistpoolsresponse)

### `aiplatform.projects.locations.specialistPools.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.specialistPools.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.specialistPools.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.specialistPools.operations.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.projects.locations.specialistPools.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.specialistPools.patch`

- Versions: v1, v1beta1
- `PATCH https://aiplatform.googleapis.com/v1/{+name}`
- Updates a SpecialistPool.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1SpecialistPool` (v1)](../../rest-schemas/aiplatform/aiplatform-12.md#googlecloudaiplatformv1specialistpool), [`GoogleCloudAiplatformV1beta1SpecialistPool` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-24.md#googlecloudaiplatformv1beta1specialistpool); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.studies.create`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}/studies`
- Creates a Study. A resource name will be generated after creation of the Study.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1Study` (v1)](../../rest-schemas/aiplatform/aiplatform-12.md#googlecloudaiplatformv1study), [`GoogleCloudAiplatformV1beta1Study` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-24.md#googlecloudaiplatformv1beta1study); Response: [`GoogleCloudAiplatformV1Study` (v1)](../../rest-schemas/aiplatform/aiplatform-12.md#googlecloudaiplatformv1study), [`GoogleCloudAiplatformV1beta1Study` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-24.md#googlecloudaiplatformv1beta1study)

### `aiplatform.projects.locations.studies.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a Study.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.studies.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets a Study by name.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1Study` (v1)](../../rest-schemas/aiplatform/aiplatform-12.md#googlecloudaiplatformv1study), [`GoogleCloudAiplatformV1beta1Study` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-24.md#googlecloudaiplatformv1beta1study)

### `aiplatform.projects.locations.studies.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+parent}/studies`
- Lists all the studies in a region for an associated project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1ListStudiesResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-8.md#googlecloudaiplatformv1liststudiesresponse), [`GoogleCloudAiplatformV1beta1ListStudiesResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-19.md#googlecloudaiplatformv1beta1liststudiesresponse)

### `aiplatform.projects.locations.studies.lookup`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}/studies:lookup`
- Looks a study up using the user-defined display_name field instead of the fully qualified resource name.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1LookupStudyRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-8.md#googlecloudaiplatformv1lookupstudyrequest), [`GoogleCloudAiplatformV1beta1LookupStudyRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-19.md#googlecloudaiplatformv1beta1lookupstudyrequest); Response: [`GoogleCloudAiplatformV1Study` (v1)](../../rest-schemas/aiplatform/aiplatform-12.md#googlecloudaiplatformv1study), [`GoogleCloudAiplatformV1beta1Study` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-24.md#googlecloudaiplatformv1beta1study)

### `aiplatform.projects.locations.studies.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.studies.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.studies.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.studies.operations.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.projects.locations.studies.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.studies.trials.addTrialMeasurement`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+trialName}:addTrialMeasurement`
- Adds a measurement of the objective metrics to a Trial. This measurement is assumed to have been taken before the Trial is complete.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1AddTrialMeasurementRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-4.md#googlecloudaiplatformv1addtrialmeasurementrequest), [`GoogleCloudAiplatformV1beta1AddTrialMeasurementRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-14.md#googlecloudaiplatformv1beta1addtrialmeasurementrequest); Response: [`GoogleCloudAiplatformV1Trial` (v1)](../../rest-schemas/aiplatform/aiplatform-13.md#googlecloudaiplatformv1trial), [`GoogleCloudAiplatformV1beta1Trial` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-26.md#googlecloudaiplatformv1beta1trial)

### `aiplatform.projects.locations.studies.trials.checkTrialEarlyStoppingState`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+trialName}:checkTrialEarlyStoppingState`
- Checks whether a Trial should stop or not. Returns a long-running operation. When the operation is successful, it will contain a CheckTrialEarlyStoppingStateResponse.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1CheckTrialEarlyStoppingStateRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-4.md#googlecloudaiplatformv1checktrialearlystoppingstaterequest), [`GoogleCloudAiplatformV1beta1CheckTrialEarlyStoppingStateRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-15.md#googlecloudaiplatformv1beta1checktrialearlystoppingstaterequest); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.studies.trials.complete`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:complete`
- Marks a Trial as complete.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1CompleteTrialRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-4.md#googlecloudaiplatformv1completetrialrequest), [`GoogleCloudAiplatformV1beta1CompleteTrialRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-15.md#googlecloudaiplatformv1beta1completetrialrequest); Response: [`GoogleCloudAiplatformV1Trial` (v1)](../../rest-schemas/aiplatform/aiplatform-13.md#googlecloudaiplatformv1trial), [`GoogleCloudAiplatformV1beta1Trial` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-26.md#googlecloudaiplatformv1beta1trial)

### `aiplatform.projects.locations.studies.trials.create`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}/trials`
- Adds a user provided Trial to a Study.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1Trial` (v1)](../../rest-schemas/aiplatform/aiplatform-13.md#googlecloudaiplatformv1trial), [`GoogleCloudAiplatformV1beta1Trial` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-26.md#googlecloudaiplatformv1beta1trial); Response: [`GoogleCloudAiplatformV1Trial` (v1)](../../rest-schemas/aiplatform/aiplatform-13.md#googlecloudaiplatformv1trial), [`GoogleCloudAiplatformV1beta1Trial` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-26.md#googlecloudaiplatformv1beta1trial)

### `aiplatform.projects.locations.studies.trials.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a Trial.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.studies.trials.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets a Trial.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1Trial` (v1)](../../rest-schemas/aiplatform/aiplatform-13.md#googlecloudaiplatformv1trial), [`GoogleCloudAiplatformV1beta1Trial` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-26.md#googlecloudaiplatformv1beta1trial)

### `aiplatform.projects.locations.studies.trials.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+parent}/trials`
- Lists the Trials associated with a Study.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1ListTrialsResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-8.md#googlecloudaiplatformv1listtrialsresponse), [`GoogleCloudAiplatformV1beta1ListTrialsResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-19.md#googlecloudaiplatformv1beta1listtrialsresponse)

### `aiplatform.projects.locations.studies.trials.listOptimalTrials`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}/trials:listOptimalTrials`
- Lists the pareto-optimal Trials for multi-objective Study or the optimal Trials for single-objective Study. The definition of pareto-optimal can be checked in wiki page. https://en.wikipedia.org/wiki/Pareto_efficiency
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1ListOptimalTrialsRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-8.md#googlecloudaiplatformv1listoptimaltrialsrequest), [`GoogleCloudAiplatformV1beta1ListOptimalTrialsRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-19.md#googlecloudaiplatformv1beta1listoptimaltrialsrequest); Response: [`GoogleCloudAiplatformV1ListOptimalTrialsResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-8.md#googlecloudaiplatformv1listoptimaltrialsresponse), [`GoogleCloudAiplatformV1beta1ListOptimalTrialsResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-19.md#googlecloudaiplatformv1beta1listoptimaltrialsresponse)

### `aiplatform.projects.locations.studies.trials.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.studies.trials.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.studies.trials.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.studies.trials.operations.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.projects.locations.studies.trials.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.studies.trials.stop`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:stop`
- Stops a Trial.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1StopTrialRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-12.md#googlecloudaiplatformv1stoptrialrequest), [`GoogleCloudAiplatformV1beta1StopTrialRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-24.md#googlecloudaiplatformv1beta1stoptrialrequest); Response: [`GoogleCloudAiplatformV1Trial` (v1)](../../rest-schemas/aiplatform/aiplatform-13.md#googlecloudaiplatformv1trial), [`GoogleCloudAiplatformV1beta1Trial` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-26.md#googlecloudaiplatformv1beta1trial)

### `aiplatform.projects.locations.studies.trials.suggest`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}/trials:suggest`
- Adds one or more Trials to a Study, with parameter values suggested by Vertex AI Vizier. Returns a long-running operation associated with the generation of Trial suggestions. When this long-running operation succeeds, it will contain a SuggestTrialsResponse.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1SuggestTrialsRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-12.md#googlecloudaiplatformv1suggesttrialsrequest), [`GoogleCloudAiplatformV1beta1SuggestTrialsRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-25.md#googlecloudaiplatformv1beta1suggesttrialsrequest); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.taskStores.a2aTaskRecords.appendEvents`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+name}:appendEvents`
- Appends A2ATaskRecordEvents to an A2ATaskRecord.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudAiplatformV1beta1AppendA2ATaskRecordEventsRequest`; Response: `GoogleCloudAiplatformV1beta1AppendA2ATaskRecordEventsResponse`

### `aiplatform.projects.locations.taskStores.a2aTaskRecords.create`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+parent}/a2aTaskRecords`
- Creates an A2ATaskRecord.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudAiplatformV1beta1A2ATaskRecord`; Response: `GoogleCloudAiplatformV1beta1A2ATaskRecord`

### `aiplatform.projects.locations.taskStores.a2aTaskRecords.delete`

- Versions: v1beta1
- `DELETE https://aiplatform.googleapis.com/v1beta1/{+name}`
- Deletes an A2ATaskRecord.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudAiplatformV1beta1A2ATaskRecord`

### `aiplatform.projects.locations.taskStores.a2aTaskRecords.events.list`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+parent}/events`
- Lists TaskEvents for an A2ATaskRecord.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudAiplatformV1beta1ListA2ATaskRecordEventsResponse`

### `aiplatform.projects.locations.taskStores.a2aTaskRecords.get`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}`
- Gets an A2ATaskRecord.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudAiplatformV1beta1A2ATaskRecord`

### `aiplatform.projects.locations.taskStores.a2aTaskRecords.list`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+parent}/a2aTaskRecords`
- Lists A2ATaskRecords in a TaskStore.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudAiplatformV1beta1ListA2ATaskRecordsResponse`

### `aiplatform.projects.locations.taskStores.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.taskStores.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.taskStores.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.taskStores.operations.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.projects.locations.taskStores.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.tasks.get`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+name}`
- Gets a task.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleCloudAiplatformV1beta1Task`

### `aiplatform.projects.locations.tasks.list`

- Versions: v1beta1
- `GET https://aiplatform.googleapis.com/v1beta1/{+parent}/tasks`
- Lists tasks under a parent. Supports filtering (e.g. by status or assigned_agent) so a surface can show "my tasks".
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleCloudAiplatformV1beta1ListTasksResponse`

### `aiplatform.projects.locations.tensorboards.batchRead`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+tensorboard}:batchRead`
- Reads multiple TensorboardTimeSeries' data. The data point number limit is 1000 for scalars, 100 for tensors and blob references. If the number of data points stored is less than the limit, all data is returned. Otherwise, the number limit of data points is randomly selected from this time series and returned.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1BatchReadTensorboardTimeSeriesDataResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-4.md#googlecloudaiplatformv1batchreadtensorboardtimeseriesdataresponse), [`GoogleCloudAiplatformV1beta1BatchReadTensorboardTimeSeriesDataResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-14.md#googlecloudaiplatformv1beta1batchreadtensorboardtimeseriesdataresponse)

### `aiplatform.projects.locations.tensorboards.create`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}/tensorboards`
- Creates a Tensorboard.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1Tensorboard` (v1)](../../rest-schemas/aiplatform/aiplatform-13.md#googlecloudaiplatformv1tensorboard), [`GoogleCloudAiplatformV1beta1Tensorboard` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-25.md#googlecloudaiplatformv1beta1tensorboard); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.tensorboards.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a Tensorboard.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.tensorboards.experiments.batchCreate`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}:batchCreate`
- Batch create TensorboardTimeSeries that belong to a TensorboardExperiment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1BatchCreateTensorboardTimeSeriesRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-4.md#googlecloudaiplatformv1batchcreatetensorboardtimeseriesrequest), [`GoogleCloudAiplatformV1beta1BatchCreateTensorboardTimeSeriesRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-14.md#googlecloudaiplatformv1beta1batchcreatetensorboardtimeseriesrequest); Response: [`GoogleCloudAiplatformV1BatchCreateTensorboardTimeSeriesResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-4.md#googlecloudaiplatformv1batchcreatetensorboardtimeseriesresponse), [`GoogleCloudAiplatformV1beta1BatchCreateTensorboardTimeSeriesResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-14.md#googlecloudaiplatformv1beta1batchcreatetensorboardtimeseriesresponse)

### `aiplatform.projects.locations.tensorboards.experiments.create`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}/experiments`
- Creates a TensorboardExperiment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1TensorboardExperiment` (v1)](../../rest-schemas/aiplatform/aiplatform-13.md#googlecloudaiplatformv1tensorboardexperiment), [`GoogleCloudAiplatformV1beta1TensorboardExperiment` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-25.md#googlecloudaiplatformv1beta1tensorboardexperiment); Response: [`GoogleCloudAiplatformV1TensorboardExperiment` (v1)](../../rest-schemas/aiplatform/aiplatform-13.md#googlecloudaiplatformv1tensorboardexperiment), [`GoogleCloudAiplatformV1beta1TensorboardExperiment` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-25.md#googlecloudaiplatformv1beta1tensorboardexperiment)

### `aiplatform.projects.locations.tensorboards.experiments.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a TensorboardExperiment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.tensorboards.experiments.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets a TensorboardExperiment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: [`GoogleCloudAiplatformV1TensorboardExperiment` (v1)](../../rest-schemas/aiplatform/aiplatform-13.md#googlecloudaiplatformv1tensorboardexperiment), [`GoogleCloudAiplatformV1beta1TensorboardExperiment` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-25.md#googlecloudaiplatformv1beta1tensorboardexperiment)

### `aiplatform.projects.locations.tensorboards.experiments.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+parent}/experiments`
- Lists TensorboardExperiments in a Location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: [`GoogleCloudAiplatformV1ListTensorboardExperimentsResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-8.md#googlecloudaiplatformv1listtensorboardexperimentsresponse), [`GoogleCloudAiplatformV1beta1ListTensorboardExperimentsResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-19.md#googlecloudaiplatformv1beta1listtensorboardexperimentsresponse)

### `aiplatform.projects.locations.tensorboards.experiments.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.tensorboards.experiments.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.tensorboards.experiments.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.tensorboards.experiments.operations.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.projects.locations.tensorboards.experiments.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.tensorboards.experiments.patch`

- Versions: v1, v1beta1
- `PATCH https://aiplatform.googleapis.com/v1/{+name}`
- Updates a TensorboardExperiment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1TensorboardExperiment` (v1)](../../rest-schemas/aiplatform/aiplatform-13.md#googlecloudaiplatformv1tensorboardexperiment), [`GoogleCloudAiplatformV1beta1TensorboardExperiment` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-25.md#googlecloudaiplatformv1beta1tensorboardexperiment); Response: [`GoogleCloudAiplatformV1TensorboardExperiment` (v1)](../../rest-schemas/aiplatform/aiplatform-13.md#googlecloudaiplatformv1tensorboardexperiment), [`GoogleCloudAiplatformV1beta1TensorboardExperiment` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-25.md#googlecloudaiplatformv1beta1tensorboardexperiment)

### `aiplatform.projects.locations.tensorboards.experiments.runs.batchCreate`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}/runs:batchCreate`
- Batch create TensorboardRuns.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1BatchCreateTensorboardRunsRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-4.md#googlecloudaiplatformv1batchcreatetensorboardrunsrequest), [`GoogleCloudAiplatformV1beta1BatchCreateTensorboardRunsRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-14.md#googlecloudaiplatformv1beta1batchcreatetensorboardrunsrequest); Response: [`GoogleCloudAiplatformV1BatchCreateTensorboardRunsResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-4.md#googlecloudaiplatformv1batchcreatetensorboardrunsresponse), [`GoogleCloudAiplatformV1beta1BatchCreateTensorboardRunsResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-14.md#googlecloudaiplatformv1beta1batchcreatetensorboardrunsresponse)

### `aiplatform.projects.locations.tensorboards.experiments.runs.create`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}/runs`
- Creates a TensorboardRun.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1TensorboardRun` (v1)](../../rest-schemas/aiplatform/aiplatform-13.md#googlecloudaiplatformv1tensorboardrun), [`GoogleCloudAiplatformV1beta1TensorboardRun` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-25.md#googlecloudaiplatformv1beta1tensorboardrun); Response: [`GoogleCloudAiplatformV1TensorboardRun` (v1)](../../rest-schemas/aiplatform/aiplatform-13.md#googlecloudaiplatformv1tensorboardrun), [`GoogleCloudAiplatformV1beta1TensorboardRun` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-25.md#googlecloudaiplatformv1beta1tensorboardrun)

### `aiplatform.projects.locations.tensorboards.experiments.runs.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a TensorboardRun.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.tensorboards.experiments.runs.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets a TensorboardRun.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: [`GoogleCloudAiplatformV1TensorboardRun` (v1)](../../rest-schemas/aiplatform/aiplatform-13.md#googlecloudaiplatformv1tensorboardrun), [`GoogleCloudAiplatformV1beta1TensorboardRun` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-25.md#googlecloudaiplatformv1beta1tensorboardrun)

### `aiplatform.projects.locations.tensorboards.experiments.runs.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+parent}/runs`
- Lists TensorboardRuns in a Location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: [`GoogleCloudAiplatformV1ListTensorboardRunsResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-8.md#googlecloudaiplatformv1listtensorboardrunsresponse), [`GoogleCloudAiplatformV1beta1ListTensorboardRunsResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-19.md#googlecloudaiplatformv1beta1listtensorboardrunsresponse)

### `aiplatform.projects.locations.tensorboards.experiments.runs.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.tensorboards.experiments.runs.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.tensorboards.experiments.runs.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.tensorboards.experiments.runs.operations.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.projects.locations.tensorboards.experiments.runs.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.tensorboards.experiments.runs.patch`

- Versions: v1, v1beta1
- `PATCH https://aiplatform.googleapis.com/v1/{+name}`
- Updates a TensorboardRun.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1TensorboardRun` (v1)](../../rest-schemas/aiplatform/aiplatform-13.md#googlecloudaiplatformv1tensorboardrun), [`GoogleCloudAiplatformV1beta1TensorboardRun` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-25.md#googlecloudaiplatformv1beta1tensorboardrun); Response: [`GoogleCloudAiplatformV1TensorboardRun` (v1)](../../rest-schemas/aiplatform/aiplatform-13.md#googlecloudaiplatformv1tensorboardrun), [`GoogleCloudAiplatformV1beta1TensorboardRun` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-25.md#googlecloudaiplatformv1beta1tensorboardrun)

### `aiplatform.projects.locations.tensorboards.experiments.runs.timeSeries.create`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}/timeSeries`
- Creates a TensorboardTimeSeries.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1TensorboardTimeSeries` (v1)](../../rest-schemas/aiplatform/aiplatform-13.md#googlecloudaiplatformv1tensorboardtimeseries), [`GoogleCloudAiplatformV1beta1TensorboardTimeSeries` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-25.md#googlecloudaiplatformv1beta1tensorboardtimeseries); Response: [`GoogleCloudAiplatformV1TensorboardTimeSeries` (v1)](../../rest-schemas/aiplatform/aiplatform-13.md#googlecloudaiplatformv1tensorboardtimeseries), [`GoogleCloudAiplatformV1beta1TensorboardTimeSeries` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-25.md#googlecloudaiplatformv1beta1tensorboardtimeseries)

### `aiplatform.projects.locations.tensorboards.experiments.runs.timeSeries.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a TensorboardTimeSeries.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.tensorboards.experiments.runs.timeSeries.exportTensorboardTimeSeries`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+tensorboardTimeSeries}:exportTensorboardTimeSeries`
- Exports a TensorboardTimeSeries' data. Data is returned in paginated responses.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1ExportTensorboardTimeSeriesDataRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-6.md#googlecloudaiplatformv1exporttensorboardtimeseriesdatarequest), [`GoogleCloudAiplatformV1beta1ExportTensorboardTimeSeriesDataRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-17.md#googlecloudaiplatformv1beta1exporttensorboardtimeseriesdatarequest); Response: [`GoogleCloudAiplatformV1ExportTensorboardTimeSeriesDataResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-6.md#googlecloudaiplatformv1exporttensorboardtimeseriesdataresponse), [`GoogleCloudAiplatformV1beta1ExportTensorboardTimeSeriesDataResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-17.md#googlecloudaiplatformv1beta1exporttensorboardtimeseriesdataresponse)

### `aiplatform.projects.locations.tensorboards.experiments.runs.timeSeries.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets a TensorboardTimeSeries.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: [`GoogleCloudAiplatformV1TensorboardTimeSeries` (v1)](../../rest-schemas/aiplatform/aiplatform-13.md#googlecloudaiplatformv1tensorboardtimeseries), [`GoogleCloudAiplatformV1beta1TensorboardTimeSeries` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-25.md#googlecloudaiplatformv1beta1tensorboardtimeseries)

### `aiplatform.projects.locations.tensorboards.experiments.runs.timeSeries.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+parent}/timeSeries`
- Lists TensorboardTimeSeries in a Location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: [`GoogleCloudAiplatformV1ListTensorboardTimeSeriesResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-8.md#googlecloudaiplatformv1listtensorboardtimeseriesresponse), [`GoogleCloudAiplatformV1beta1ListTensorboardTimeSeriesResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-19.md#googlecloudaiplatformv1beta1listtensorboardtimeseriesresponse)

### `aiplatform.projects.locations.tensorboards.experiments.runs.timeSeries.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.tensorboards.experiments.runs.timeSeries.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.tensorboards.experiments.runs.timeSeries.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.tensorboards.experiments.runs.timeSeries.operations.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.projects.locations.tensorboards.experiments.runs.timeSeries.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.tensorboards.experiments.runs.timeSeries.patch`

- Versions: v1, v1beta1
- `PATCH https://aiplatform.googleapis.com/v1/{+name}`
- Updates a TensorboardTimeSeries.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1TensorboardTimeSeries` (v1)](../../rest-schemas/aiplatform/aiplatform-13.md#googlecloudaiplatformv1tensorboardtimeseries), [`GoogleCloudAiplatformV1beta1TensorboardTimeSeries` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-25.md#googlecloudaiplatformv1beta1tensorboardtimeseries); Response: [`GoogleCloudAiplatformV1TensorboardTimeSeries` (v1)](../../rest-schemas/aiplatform/aiplatform-13.md#googlecloudaiplatformv1tensorboardtimeseries), [`GoogleCloudAiplatformV1beta1TensorboardTimeSeries` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-25.md#googlecloudaiplatformv1beta1tensorboardtimeseries)

### `aiplatform.projects.locations.tensorboards.experiments.runs.timeSeries.read`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+tensorboardTimeSeries}:read`
- Reads a TensorboardTimeSeries' data. By default, if the number of data points stored is less than 1000, all data is returned. Otherwise, 1000 data points is randomly selected from this time series and returned. This value can be changed by changing max_data_points, which can't be greater than 10k.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: [`GoogleCloudAiplatformV1ReadTensorboardTimeSeriesDataResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-10.md#googlecloudaiplatformv1readtensorboardtimeseriesdataresponse), [`GoogleCloudAiplatformV1beta1ReadTensorboardTimeSeriesDataResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-22.md#googlecloudaiplatformv1beta1readtensorboardtimeseriesdataresponse)

### `aiplatform.projects.locations.tensorboards.experiments.runs.timeSeries.readBlobData`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+timeSeries}:readBlobData`
- Gets bytes of TensorboardBlobs. This is to allow reading blob data stored in consumer project's Cloud Storage bucket without users having to obtain Cloud Storage access permission.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: [`GoogleCloudAiplatformV1ReadTensorboardBlobDataResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-10.md#googlecloudaiplatformv1readtensorboardblobdataresponse), [`GoogleCloudAiplatformV1beta1ReadTensorboardBlobDataResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-22.md#googlecloudaiplatformv1beta1readtensorboardblobdataresponse)

### `aiplatform.projects.locations.tensorboards.experiments.runs.write`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+tensorboardRun}:write`
- Write time series data points into multiple TensorboardTimeSeries under a TensorboardRun. If any data fail to be ingested, an error is returned.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1WriteTensorboardRunDataRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-13.md#googlecloudaiplatformv1writetensorboardrundatarequest), [`GoogleCloudAiplatformV1beta1WriteTensorboardRunDataRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-26.md#googlecloudaiplatformv1beta1writetensorboardrundatarequest); Response: [`GoogleCloudAiplatformV1WriteTensorboardRunDataResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-13.md#googlecloudaiplatformv1writetensorboardrundataresponse), [`GoogleCloudAiplatformV1beta1WriteTensorboardRunDataResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-26.md#googlecloudaiplatformv1beta1writetensorboardrundataresponse)

### `aiplatform.projects.locations.tensorboards.experiments.write`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+tensorboardExperiment}:write`
- Write time series data points of multiple TensorboardTimeSeries in multiple TensorboardRun's. If any data fail to be ingested, an error is returned.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1WriteTensorboardExperimentDataRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-13.md#googlecloudaiplatformv1writetensorboardexperimentdatarequest), [`GoogleCloudAiplatformV1beta1WriteTensorboardExperimentDataRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-26.md#googlecloudaiplatformv1beta1writetensorboardexperimentdatarequest); Response: [`GoogleCloudAiplatformV1WriteTensorboardExperimentDataResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-13.md#googlecloudaiplatformv1writetensorboardexperimentdataresponse), [`GoogleCloudAiplatformV1beta1WriteTensorboardExperimentDataResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-26.md#googlecloudaiplatformv1beta1writetensorboardexperimentdataresponse)

### `aiplatform.projects.locations.tensorboards.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets a Tensorboard.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: [`GoogleCloudAiplatformV1Tensorboard` (v1)](../../rest-schemas/aiplatform/aiplatform-13.md#googlecloudaiplatformv1tensorboard), [`GoogleCloudAiplatformV1beta1Tensorboard` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-25.md#googlecloudaiplatformv1beta1tensorboard)

### `aiplatform.projects.locations.tensorboards.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+parent}/tensorboards`
- Lists Tensorboards in a Location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: [`GoogleCloudAiplatformV1ListTensorboardsResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-8.md#googlecloudaiplatformv1listtensorboardsresponse), [`GoogleCloudAiplatformV1beta1ListTensorboardsResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-19.md#googlecloudaiplatformv1beta1listtensorboardsresponse)

### `aiplatform.projects.locations.tensorboards.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.tensorboards.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.tensorboards.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.tensorboards.operations.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.projects.locations.tensorboards.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.tensorboards.patch`

- Versions: v1, v1beta1
- `PATCH https://aiplatform.googleapis.com/v1/{+name}`
- Updates a Tensorboard.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1Tensorboard` (v1)](../../rest-schemas/aiplatform/aiplatform-13.md#googlecloudaiplatformv1tensorboard), [`GoogleCloudAiplatformV1beta1Tensorboard` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-25.md#googlecloudaiplatformv1beta1tensorboard); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.tensorboards.readSize`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+tensorboard}:readSize`
- Returns the storage size for a given TensorBoard instance.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1ReadTensorboardSizeResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-10.md#googlecloudaiplatformv1readtensorboardsizeresponse), [`GoogleCloudAiplatformV1beta1ReadTensorboardSizeResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-22.md#googlecloudaiplatformv1beta1readtensorboardsizeresponse)

### `aiplatform.projects.locations.tensorboards.readUsage`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+tensorboard}:readUsage`
- Returns a list of monthly active users for a given TensorBoard instance.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1ReadTensorboardUsageResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-10.md#googlecloudaiplatformv1readtensorboardusageresponse), [`GoogleCloudAiplatformV1beta1ReadTensorboardUsageResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-22.md#googlecloudaiplatformv1beta1readtensorboardusageresponse)

### `aiplatform.projects.locations.trainingPipelines.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Cancels a TrainingPipeline. Starts asynchronous cancellation on the TrainingPipeline. The server makes a best effort to cancel the pipeline, but success is not guaranteed. Clients can use PipelineService.GetTrainingPipeline or other methods to check whether the cancellation succeeded or whether the pipeline completed despite cancellation. On successful cancellation, the TrainingPipeline is not deleted; instead it becomes a pipeline with a TrainingPipeline.error value with a google.rpc.Status.code of 1, corresponding to `Code.CANCELLED`, and TrainingPipeline.state is set to `CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1CancelTrainingPipelineRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-4.md#googlecloudaiplatformv1canceltrainingpipelinerequest), [`GoogleCloudAiplatformV1beta1CancelTrainingPipelineRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-15.md#googlecloudaiplatformv1beta1canceltrainingpipelinerequest); Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.trainingPipelines.create`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}/trainingPipelines`
- Creates a TrainingPipeline. A created TrainingPipeline right away will be attempted to be run.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1TrainingPipeline` (v1)](../../rest-schemas/aiplatform/aiplatform-13.md#googlecloudaiplatformv1trainingpipeline), [`GoogleCloudAiplatformV1beta1TrainingPipeline` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-25.md#googlecloudaiplatformv1beta1trainingpipeline); Response: [`GoogleCloudAiplatformV1TrainingPipeline` (v1)](../../rest-schemas/aiplatform/aiplatform-13.md#googlecloudaiplatformv1trainingpipeline), [`GoogleCloudAiplatformV1beta1TrainingPipeline` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-25.md#googlecloudaiplatformv1beta1trainingpipeline)

### `aiplatform.projects.locations.trainingPipelines.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a TrainingPipeline.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.trainingPipelines.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets a TrainingPipeline.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1TrainingPipeline` (v1)](../../rest-schemas/aiplatform/aiplatform-13.md#googlecloudaiplatformv1trainingpipeline), [`GoogleCloudAiplatformV1beta1TrainingPipeline` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-25.md#googlecloudaiplatformv1beta1trainingpipeline)

### `aiplatform.projects.locations.trainingPipelines.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+parent}/trainingPipelines`
- Lists TrainingPipelines in a Location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1ListTrainingPipelinesResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-8.md#googlecloudaiplatformv1listtrainingpipelinesresponse), [`GoogleCloudAiplatformV1beta1ListTrainingPipelinesResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-19.md#googlecloudaiplatformv1beta1listtrainingpipelinesresponse)

### `aiplatform.projects.locations.trainingPipelines.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.trainingPipelines.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.trainingPipelines.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.trainingPipelines.operations.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.projects.locations.trainingPipelines.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.tuningJobs.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Cancels a tuning job. Starts an asynchronous cancellation request. The server makes a best effort to cancel the job, but success is not guaranteed. Clients can use GenAiTuningService.GetTuningJob or other methods to check whether the cancellation succeeded or whether the job completed despite cancellation. On successful cancellation, the tuning job is not deleted. Instead, its state is set to `CANCELLED`, and `error` is set to a status with a `google.rpc.Status.code` of 1, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1CancelTuningJobRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-4.md#googlecloudaiplatformv1canceltuningjobrequest), [`GoogleCloudAiplatformV1beta1CancelTuningJobRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-15.md#googlecloudaiplatformv1beta1canceltuningjobrequest); Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.tuningJobs.create`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}/tuningJobs`
- Creates a tuning job. A created tuning job will be subsequently executed to start the model tuning process.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1TuningJob` (v1)](../../rest-schemas/aiplatform/aiplatform-13.md#googlecloudaiplatformv1tuningjob), [`GoogleCloudAiplatformV1beta1TuningJob` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-26.md#googlecloudaiplatformv1beta1tuningjob); Response: [`GoogleCloudAiplatformV1TuningJob` (v1)](../../rest-schemas/aiplatform/aiplatform-13.md#googlecloudaiplatformv1tuningjob), [`GoogleCloudAiplatformV1beta1TuningJob` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-26.md#googlecloudaiplatformv1beta1tuningjob)
- Request body fields that not every version has (Discovery documents): `customBaseModel`, `distillationSpec`, `fullFineTuningSpec`, `omniLoraTuningSpec`, `outputUri`, `partnerModelTuningSpec`, `reinforcementTuningSpec`, `veoLoraTuningSpec`, `veoTuningSpec` (v1beta1 only). Send only the fields of the version you call. Output-only response fields that not every version has (Discovery documents): `pipelineJob`, `satisfiesPzi`, `satisfiesPzs`, `tuningJobMetadata`, `tuningJobState` (v1beta1 only; defined as `Output only` in the v1beta1 schema, so do not send them in a request body).

### `aiplatform.projects.locations.tuningJobs.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets a tuning job.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1TuningJob` (v1)](../../rest-schemas/aiplatform/aiplatform-13.md#googlecloudaiplatformv1tuningjob), [`GoogleCloudAiplatformV1beta1TuningJob` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-26.md#googlecloudaiplatformv1beta1tuningjob)

### `aiplatform.projects.locations.tuningJobs.list`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+parent}/tuningJobs`
- Lists tuning jobs in a location.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudAiplatformV1ListTuningJobsResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-8.md#googlecloudaiplatformv1listtuningjobsresponse), [`GoogleCloudAiplatformV1beta1ListTuningJobsResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-19.md#googlecloudaiplatformv1beta1listtuningjobsresponse)

### `aiplatform.projects.locations.tuningJobs.operations.cancel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.tuningJobs.operations.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `aiplatform.projects.locations.tuningJobs.operations.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.tuningJobs.operations.list`

- Versions: v1
- `GET https://aiplatform.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `aiplatform.projects.locations.tuningJobs.operations.wait`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.tuningJobs.optimizePrompt`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+parent}/tuningJobs:optimizePrompt`
- Optimizes a prompt. Given a prompt, this method returns a stream of optimized prompts expanded from the original prompt.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudAiplatformV1beta1OptimizePromptRequest`; Response: `GoogleCloudAiplatformV1beta1OptimizePromptResponse`

### `aiplatform.projects.locations.tuningJobs.processData`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+parent}/tuningJobs:processData`
- Processes data from a user's Cloud Storage bucket and saves the result to a destination Cloud Storage bucket. This method returns a long-running operation, and the `ProcessDataResponse` will be returned upon completion.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudAiplatformV1beta1ProcessDataRequest`; Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.tuningJobs.rebaseTunedModel`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}/tuningJobs:rebaseTunedModel`
- Rebase a tuned model. A rebase operation takes a model that was previously tuned on a base model version, and retunes it on a new base model version. The rebase operation creates a new tuning job and a new tuned model.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1RebaseTunedModelRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-10.md#googlecloudaiplatformv1rebasetunedmodelrequest), [`GoogleCloudAiplatformV1beta1RebaseTunedModelRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-22.md#googlecloudaiplatformv1beta1rebasetunedmodelrequest); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.tuningJobs.validateReinforcementTuningReward`

- Versions: v1beta1
- `POST https://aiplatform.googleapis.com/v1beta1/{+parent}/tuningJobs:validateReinforcementTuningReward`
- Validates a reward on a given example.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudAiplatformV1beta1ValidateReinforcementTuningRewardRequest`; Response: `GoogleCloudAiplatformV1beta1ValidateReinforcementTuningRewardResponse`

### `aiplatform.projects.locations.updateRagEngineConfig`

- Versions: v1, v1beta1
- `PATCH https://aiplatform.googleapis.com/v1/{+name}`
- Updates a RagEngineConfig.
- Scopes: `https://www.googleapis.com/auth/aiplatform`, `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1RagEngineConfig` (v1)](../../rest-schemas/aiplatform/aiplatform-10.md#googlecloudaiplatformv1ragengineconfig), [`GoogleCloudAiplatformV1beta1RagEngineConfig` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-21.md#googlecloudaiplatformv1beta1ragengineconfig); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.updateSemanticGovernancePolicyEngine`

- Versions: v1, v1beta1
- `PATCH https://aiplatform.googleapis.com/v1/{+name}`
- Updates a SemanticGovernancePolicyEngine. This method performs an upsert operation. If the SemanticGovernancePolicyEngine resource does not exist, it will be created. Otherwise, it will be updated.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudAiplatformV1SemanticGovernancePolicyEngine` (v1)](../../rest-schemas/aiplatform/aiplatform-12.md#googlecloudaiplatformv1semanticgovernancepolicyengine), [`GoogleCloudAiplatformV1beta1SemanticGovernancePolicyEngine` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-24.md#googlecloudaiplatformv1beta1semanticgovernancepolicyengine); Response: `GoogleLongrunningOperation`

### `aiplatform.projects.locations.voices.create`

- Versions: v1, v1beta1
- `POST https://aiplatform.googleapis.com/v1/{+parent}/voices:create`
- Creates a custom voice from a natural-language prompt (`VOICE_TYPE_PROMPTED`) or from reference and consent audio recordings (`VOICE_TYPE_REPLICATED`).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleLearningVertexApiInteractionsV1CreateVoiceRequest` (v1)](../../rest-schemas/aiplatform/aiplatform-26.md#googlelearningvertexapiinteractionsv1createvoicerequest), [`GoogleLearningVertexApiInteractionsV1beta1CreateVoiceRequest` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-26.md#googlelearningvertexapiinteractionsv1beta1createvoicerequest); Response: [`GenaiVertexV1Voice` (v1)](../../rest-schemas/aiplatform/aiplatform-2.md#genaivertexv1voice), [`GenaiVertexV1beta1Voice` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-3.md#genaivertexv1beta1voice)

### `aiplatform.projects.locations.voices.delete`

- Versions: v1, v1beta1
- `DELETE https://aiplatform.googleapis.com/v1/{+name}:delete`
- Deletes a custom stored voice (`store = true`) by resource name. Prebuilt catalog voices (`"prebuilt"`) cannot be deleted.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleLearningVertexApiInteractionsV1DeleteVoiceResponse` (v1)](../../rest-schemas/aiplatform/aiplatform-26.md#googlelearningvertexapiinteractionsv1deletevoiceresponse), [`GoogleLearningVertexApiInteractionsV1beta1DeleteVoiceResponse` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-26.md#googlelearningvertexapiinteractionsv1beta1deletevoiceresponse)

### `aiplatform.projects.locations.voices.get`

- Versions: v1, v1beta1
- `GET https://aiplatform.googleapis.com/v1/{+name}:get`
- Gets a custom stored voice (`store = true`) by resource name. Prebuilt catalog voices (`VOICE_TYPE_PREBUILT`) can't be retrieved this way; list voices instead.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GenaiVertexV1Voice` (v1)](../../rest-schemas/aiplatform/aiplatform-2.md#genaivertexv1voice), [`GenaiVertexV1beta1Voice` (v1beta1)](../../rest-schemas/aiplatform/aiplatform-3.md#genaivertexv1beta1voice)

### Example request

Generated from the Discovery entry of `aiplatform.projects.locations.voices.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/projects/PROJECT/locations/LOCATION/voices/VOICE:get HTTP/1.1
Host: aiplatform.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `aiplatform.projects.locations.specialistPools.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the SpecialistPool to delete. Format: `projects/{project}/locations/{location}/specialistPools/{specialist_pool}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/specialistPools/{specialistPoolsId}`. |
| `force` | query | boolean | no | If set to true, any specialist managers in this SpecialistPool will also be deleted. (Otherwise, the request will only work if the SpecialistPool has no specialist managers.) |

### `aiplatform.projects.locations.specialistPools.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the SpecialistPool resource. The form is `projects/{project}/locations/{location}/specialistPools/{specialist_pool}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/specialistPools/{specialistPoolsId}`. |

### `aiplatform.projects.locations.specialistPools.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the SpecialistPool's parent resource. Format: `projects/{project}/locations/{location}` |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. Typically obtained by ListSpecialistPoolsResponse.next_page_token of the previous SpecialistPoolService.ListSpecialistPools call. Return first page if empty. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1ListSpecialistPoolsResponse`); pass its value as `pageToken`. |
| `readMask` | query | string (google-fieldmask) | no | Mask specifying which fields to read. FieldMask represents a set of |

### `aiplatform.projects.locations.specialistPools.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/specialistPools/{specialistPoolsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.specialistPools.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/specialistPools/{specialistPoolsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.specialistPools.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/specialistPools/{specialistPoolsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.specialistPools.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/specialistPools/{specialistPoolsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.projects.locations.specialistPools.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/specialistPools/{specialistPoolsId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.projects.locations.specialistPools.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the SpecialistPool. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/specialistPools/{specialistPoolsId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. The update mask applies to the resource. |

### `aiplatform.projects.locations.studies.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Location to create the CustomJob in. Format: `projects/{project}/locations/{location}` |

### `aiplatform.projects.locations.studies.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the Study resource to be deleted. Format: `projects/{project}/locations/{location}/studies/{study}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/studies/{studiesId}`. |

### `aiplatform.projects.locations.studies.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the Study resource. Format: `projects/{project}/locations/{location}/studies/{study}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/studies/{studiesId}`. |

### `aiplatform.projects.locations.studies.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Location to list the Study from. Format: `projects/{project}/locations/{location}` |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of studies to return per "page" of results. If unspecified, service will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. A page token to request the next page of results. If unspecified, there are no subsequent pages. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1ListStudiesResponse`); pass its value as `pageToken`. |

### `aiplatform.projects.locations.studies.lookup` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Location to get the Study from. Format: `projects/{project}/locations/{location}` |

### `aiplatform.projects.locations.studies.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/studies/{studiesId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.studies.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/studies/{studiesId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.studies.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/studies/{studiesId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.studies.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/studies/{studiesId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.projects.locations.studies.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/studies/{studiesId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.projects.locations.studies.trials.addTrialMeasurement` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `trialName` | path | string | yes | Required. The name of the trial to add measurement. Format: `projects/{project}/locations/{location}/studies/{study}/trials/{trial}` |

### `aiplatform.projects.locations.studies.trials.checkTrialEarlyStoppingState` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `trialName` | path | string | yes | Required. The Trial's name. Format: `projects/{project}/locations/{location}/studies/{study}/trials/{trial}` |

### `aiplatform.projects.locations.studies.trials.complete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The Trial's name. Format: `projects/{project}/locations/{location}/studies/{study}/trials/{trial}` |

### `aiplatform.projects.locations.studies.trials.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Study to create the Trial in. Format: `projects/{project}/locations/{location}/studies/{study}` |

### `aiplatform.projects.locations.studies.trials.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The Trial's name. Format: `projects/{project}/locations/{location}/studies/{study}/trials/{trial}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/studies/{studiesId}/trials/{trialsId}`. |

### `aiplatform.projects.locations.studies.trials.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the Trial resource. Format: `projects/{project}/locations/{location}/studies/{study}/trials/{trial}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/studies/{studiesId}/trials/{trialsId}`. |

### `aiplatform.projects.locations.studies.trials.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Study to list the Trial from. Format: `projects/{project}/locations/{location}/studies/{study}` |
| `pageSize` | query | integer (int32) | no | Optional. The number of Trials to retrieve per "page" of results. If unspecified, the service will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. A page token to request the next page of results. If unspecified, there are no subsequent pages. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1ListTrialsResponse`); pass its value as `pageToken`. |

### `aiplatform.projects.locations.studies.trials.listOptimalTrials` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the Study that the optimal Trial belongs to. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/studies/{studiesId}`. |

### `aiplatform.projects.locations.studies.trials.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/studies/{studiesId}/trials/{trialsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.studies.trials.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/studies/{studiesId}/trials/{trialsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.studies.trials.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/studies/{studiesId}/trials/{trialsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.studies.trials.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/studies/{studiesId}/trials/{trialsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.projects.locations.studies.trials.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/studies/{studiesId}/trials/{trialsId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.projects.locations.studies.trials.stop` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The Trial's name. Format: `projects/{project}/locations/{location}/studies/{study}/trials/{trial}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/studies/{studiesId}/trials/{trialsId}`. |

### `aiplatform.projects.locations.studies.trials.suggest` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project and location that the Study belongs to. Format: `projects/{project}/locations/{location}/studies/{study}` |

### `aiplatform.projects.locations.taskStores.a2aTaskRecords.appendEvents` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the A2ATaskRecord to append events to. Format: `projects/{project}/locations/{location}/taskStores/{task_store}/a2aTaskRecords/{a2a_task_record}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/taskStores/{taskStoresId}/a2aTaskRecords/{a2aTaskRecordsId}`. |

### `aiplatform.projects.locations.taskStores.a2aTaskRecords.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the TaskStore to create the A2ATaskRecord under. Format: `projects/{project}/locations/{location}/taskStores/{task_store}` |
| `a2aTaskRecordId` | query | string | no | Optional. The user defined ID to use for the A2ATaskRecord, which will become the final component of the A2ATaskRecord resource name. If not provided, Vertex AI will generate a value for this ID. This value may be up to 63 characters, and valid characters are `[a-z0-9-]`. The first and last characters must be a letter or number. This accepts A2A task IDs such as UUIDs, which may start with a digit. |

### `aiplatform.projects.locations.taskStores.a2aTaskRecords.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the A2ATaskRecord to delete. Format: `projects/{project}/locations/{location}/taskStores/{task_store}/a2aTaskRecords/{a2a_task_record}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/taskStores/{taskStoresId}/a2aTaskRecords/{a2aTaskRecordsId}`. |

### `aiplatform.projects.locations.taskStores.a2aTaskRecords.events.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the A2ATaskRecord to list the TaskEvents under. Format: `projects/{project}/locations/{location}/taskStores/{task_store}/a2aTaskRecords/{a2a_task_record}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/taskStores/{taskStoresId}/a2aTaskRecords/{a2aTaskRecordsId}`. |
| `filter` | query | string | no | Optional. The standard list filter. Supported fields: \* `generation` \* `create_time` range (i.e. `create_time>="2025-01-31T11:30:00-04:00"` where the timestamp is in RFC 3339 format) More detail in AIP-160 (https://google.aip.dev/160). |
| `orderBy` | query | string | no | Optional. Specifies the order of the returned events. If omitted, results default to `generation` in ascending order. To specify descending order, append a ` desc` suffix. For example: `generation desc`. Supported fields: \* `generation` Note: Ordering directly by event timestamp (e.g., `create_time`) is not supported. Users requiring time-based traversal should use `generation` ordering and scan the results until the desired time threshold is reached (e.g., for chronological order, use default ascending and stop when `create_time` exceeds your target). |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of events to return. The service may return fewer than this value. If unspecified, at most 100 events will be returned. The maximum value is 100; values above 100 will be coerced to 100. |
| `pageToken` | query | string | no | Optional. The next_page_token value returned from a previous list A2ATaskRecordService.ListA2ATaskRecordEvents call. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1beta1ListA2ATaskRecordEventsResponse`); pass its value as `pageToken`. |

### `aiplatform.projects.locations.taskStores.a2aTaskRecords.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the A2ATaskRecord. Format: `projects/{project}/locations/{location}/taskStores/{task_store}/a2aTaskRecords/{a2a_task_record}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/taskStores/{taskStoresId}/a2aTaskRecords/{a2aTaskRecordsId}`. |
| `view` | query | string enum | no | Optional. The view of the A2ATaskRecord to return. Values: `A2A_TASK_RECORD_VIEW_UNSPECIFIED`, `A2A_TASK_RECORD_VIEW_BASIC`, `A2A_TASK_RECORD_VIEW_FULL`. |

### `aiplatform.projects.locations.taskStores.a2aTaskRecords.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the TaskStore to list the A2ATaskRecords under. Format: `projects/{project}/locations/{location}/taskStores/{task_store}` |
| `filter` | query | string | no | Optional. The standard list filter. More detail in AIP-160 (https://google.aip.dev/160). Supported fields: \* `task_id` \* `context_id` \* `status.state` \* `app_id` \* `user_id` \* `create_time` range (i.e. `create_time>="2025-01-31T11:30:00-04:00"` where the timestamp is in RFC 3339 format) Example: `context_id="abc"`, `status.state="WORKING"`. |
| `orderBy` | query | string | no | Optional. A comma-separated list of fields to order by, sorted in ascending order. Use "desc" after a field name for descending. If this field is omitted, the default ordering is `task_id` descending. More detail in AIP-132 (https://google.aip.dev/132). Supported field: \* `task_id` \* `create_time` Example: `create_time desc`, `task_id asc`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of tasks to return. The service may return fewer than this value. If unspecified, at most 10 tasks will be returned. The maximum value is 100; values above 100 will be coerced to 100. |
| `pageToken` | query | string | no | Optional. The next_page_token value returned from a previous list A2ATaskRecordService.ListA2ATaskRecords call. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1beta1ListA2ATaskRecordsResponse`); pass its value as `pageToken`. |

### `aiplatform.projects.locations.taskStores.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/taskStores/{taskStoresId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.taskStores.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/taskStores/{taskStoresId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.taskStores.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/taskStores/{taskStoresId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.taskStores.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/taskStores/{taskStoresId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.projects.locations.taskStores.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/taskStores/{taskStoresId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.projects.locations.tasks.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the task to retrieve. Both name forms are accepted: \* projects/{project}/locations/{location}/agents/{agent}/tasks/{task} \* projects/{project}/locations/{location}/tasks/{task} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/tasks/{tasksId}`. |

### `aiplatform.projects.locations.tasks.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent to list tasks under. Both forms are accepted and scope the listing differently: \* projects/{project}/locations/{location}/agents/{agent} -- tasks assigned to that agent. \* projects/{project}/locations/{location} -- all tasks in the location. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | Optional. A filter expression, e.g. "status=WORKING". Lineage filters pick how much of a task tree to fetch: \* "parent_task=" -- direct children only, excluding the parent itself (progressive disclosure, one level per call). \* "root_task_id=" -- all descendants at any depth in one flat collection, excluding the root task itself (use `GetTask` for the root). Label filters support filtering by task labels: \* "labels.=" -- match tasks with the given label key and value. Multiple label filters can be combined with AND. Multiple values for the same key can be combined with OR, e.g., "labels.foo=bar OR labels.foo=baz". Status filters restrict the listing to tasks in the given statuses: \* "status=" -- e.g. "status=WORKING". Multiple statuses can be combined with OR, e.g., "status=WORKING OR status=IDLE". Both page normally via `page_size`/`page_token`, and both are ordered by `order_by` (default "create_time desc"), not by tree shape. A `root_task_id` page is therefore not a subtree: a child can arrive before its parent, so the client buffers by `parent_task_id` and renders as parents resolve. |
| `orderBy` | query | string | no | Optional. Sort order, e.g. "create_time desc". The sortable fields are `create_time` and `update_time`. Defaults to "create_time desc". |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of tasks to return. The service may return fewer. If unspecified (or <= 0), at most 50 are returned. The maximum is 100; larger values are capped to 100. |
| `pageToken` | query | string | no | Optional. A page token from a previous ListTasks call. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1beta1ListTasksResponse`); pass its value as `pageToken`. |

### `aiplatform.projects.locations.tensorboards.batchRead` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `tensorboard` | path | string | yes | Required. The resource name of the Tensorboard containing TensorboardTimeSeries to read data from. Format: `projects/{project}/locations/{location}/tensorboards/{tensorboard}`. The TensorboardTimeSeries referenced by time_series must be sub resources of this Tensorboard. |
| `timeSeries` | query | repeated string | yes | Required. The resource names of the TensorboardTimeSeries to read data from. Format: `projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}/runs/{run}/timeSeries/{time_series}` |

### `aiplatform.projects.locations.tensorboards.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Location to create the Tensorboard in. Format: `projects/{project}/locations/{location}` |

### `aiplatform.projects.locations.tensorboards.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the Tensorboard to be deleted. Format: `projects/{project}/locations/{location}/tensorboards/{tensorboard}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/tensorboards/{tensorboardsId}`. |

### `aiplatform.projects.locations.tensorboards.experiments.batchCreate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the TensorboardExperiment to create the TensorboardTimeSeries in. Format: `projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}` The TensorboardRuns referenced by the parent fields in the CreateTensorboardTimeSeriesRequest messages must be sub resources of this TensorboardExperiment. |

### `aiplatform.projects.locations.tensorboards.experiments.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Tensorboard to create the TensorboardExperiment in. Format: `projects/{project}/locations/{location}/tensorboards/{tensorboard}` |
| `tensorboardExperimentId` | query | string | yes | Required. The ID to use for the Tensorboard experiment, which becomes the final component of the Tensorboard experiment's resource name. This value should be 1-128 characters, and valid characters are `/a-z-/`. |

### `aiplatform.projects.locations.tensorboards.experiments.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the TensorboardExperiment to be deleted. Format: `projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/tensorboards/{tensorboardsId}/experiments/{experimentsId}`. |

### `aiplatform.projects.locations.tensorboards.experiments.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the TensorboardExperiment resource. Format: `projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/tensorboards/{tensorboardsId}/experiments/{experimentsId}`. |

### `aiplatform.projects.locations.tensorboards.experiments.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Tensorboard to list TensorboardExperiments. Format: `projects/{project}/locations/{location}/tensorboards/{tensorboard}` |
| `filter` | query | string | no | Lists the TensorboardExperiments that match the filter expression. |
| `orderBy` | query | string | no | Field to use to sort the list. |
| `pageSize` | query | integer (int32) | no | The maximum number of TensorboardExperiments to return. The service may return fewer than this value. If unspecified, at most 50 TensorboardExperiments are returned. The maximum value is 1000; values above 1000 are coerced to 1000. |
| `pageToken` | query | string | no | A page token, received from a previous TensorboardService.ListTensorboardExperiments call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to TensorboardService.ListTensorboardExperiments must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1ListTensorboardExperimentsResponse`); pass its value as `pageToken`. |
| `readMask` | query | string (google-fieldmask) | no | Mask specifying which fields to read. |

### `aiplatform.projects.locations.tensorboards.experiments.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/tensorboards/{tensorboardsId}/experiments/{experimentsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.tensorboards.experiments.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/tensorboards/{tensorboardsId}/experiments/{experimentsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.tensorboards.experiments.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/tensorboards/{tensorboardsId}/experiments/{experimentsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.tensorboards.experiments.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/tensorboards/{tensorboardsId}/experiments/{experimentsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.projects.locations.tensorboards.experiments.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/tensorboards/{tensorboardsId}/experiments/{experimentsId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.projects.locations.tensorboards.experiments.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. Name of the TensorboardExperiment. Format: `projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/tensorboards/{tensorboardsId}/experiments/{experimentsId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Field mask is used to specify the fields to be overwritten in the TensorboardExperiment resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field is overwritten if it's in the mask. If the user does not provide a mask then all fields are overwritten if new values are specified. |

### `aiplatform.projects.locations.tensorboards.experiments.runs.batchCreate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the TensorboardExperiment to create the TensorboardRuns in. Format: `projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}` The parent field in the CreateTensorboardRunRequest messages must match this field. |

### `aiplatform.projects.locations.tensorboards.experiments.runs.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the TensorboardExperiment to create the TensorboardRun in. Format: `projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}` |
| `tensorboardRunId` | query | string | yes | Required. The ID to use for the Tensorboard run, which becomes the final component of the Tensorboard run's resource name. This value should be 1-128 characters, and valid characters are `/a-z-/`. |

### `aiplatform.projects.locations.tensorboards.experiments.runs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the TensorboardRun to be deleted. Format: `projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}/runs/{run}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/tensorboards/{tensorboardsId}/experiments/{experimentsId}/runs/{runsId}`. |

### `aiplatform.projects.locations.tensorboards.experiments.runs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the TensorboardRun resource. Format: `projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}/runs/{run}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/tensorboards/{tensorboardsId}/experiments/{experimentsId}/runs/{runsId}`. |

### `aiplatform.projects.locations.tensorboards.experiments.runs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the TensorboardExperiment to list TensorboardRuns. Format: `projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}` |
| `filter` | query | string | no | Lists the TensorboardRuns that match the filter expression. |
| `orderBy` | query | string | no | Field to use to sort the list. |
| `pageSize` | query | integer (int32) | no | The maximum number of TensorboardRuns to return. The service may return fewer than this value. If unspecified, at most 50 TensorboardRuns are returned. The maximum value is 1000; values above 1000 are coerced to 1000. |
| `pageToken` | query | string | no | A page token, received from a previous TensorboardService.ListTensorboardRuns call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to TensorboardService.ListTensorboardRuns must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1ListTensorboardRunsResponse`); pass its value as `pageToken`. |
| `readMask` | query | string (google-fieldmask) | no | Mask specifying which fields to read. |

### `aiplatform.projects.locations.tensorboards.experiments.runs.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/tensorboards/{tensorboardsId}/experiments/{experimentsId}/runs/{runsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.tensorboards.experiments.runs.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/tensorboards/{tensorboardsId}/experiments/{experimentsId}/runs/{runsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.tensorboards.experiments.runs.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/tensorboards/{tensorboardsId}/experiments/{experimentsId}/runs/{runsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.tensorboards.experiments.runs.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/tensorboards/{tensorboardsId}/experiments/{experimentsId}/runs/{runsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.projects.locations.tensorboards.experiments.runs.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/tensorboards/{tensorboardsId}/experiments/{experimentsId}/runs/{runsId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.projects.locations.tensorboards.experiments.runs.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. Name of the TensorboardRun. Format: `projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}/runs/{run}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/tensorboards/{tensorboardsId}/experiments/{experimentsId}/runs/{runsId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Field mask is used to specify the fields to be overwritten in the TensorboardRun resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field is overwritten if it's in the mask. If the user does not provide a mask then all fields are overwritten if new values are specified. |

### `aiplatform.projects.locations.tensorboards.experiments.runs.timeSeries.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the TensorboardRun to create the TensorboardTimeSeries in. Format: `projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}/runs/{run}` |
| `tensorboardTimeSeriesId` | query | string | no | Optional. The user specified unique ID to use for the TensorboardTimeSeries, which becomes the final component of the TensorboardTimeSeries's resource name. This value should match "a-z0-9{0, 127}" |

### `aiplatform.projects.locations.tensorboards.experiments.runs.timeSeries.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the TensorboardTimeSeries to be deleted. Format: `projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}/runs/{run}/timeSeries/{time_series}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/tensorboards/{tensorboardsId}/experiments/{experimentsId}/runs/{runsId}/timeSeries/{timeSeriesId}`. |

### `aiplatform.projects.locations.tensorboards.experiments.runs.timeSeries.exportTensorboardTimeSeries` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `tensorboardTimeSeries` | path | string | yes | Required. The resource name of the TensorboardTimeSeries to export data from. Format: `projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}/runs/{run}/timeSeries/{time_series}` |

### `aiplatform.projects.locations.tensorboards.experiments.runs.timeSeries.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the TensorboardTimeSeries resource. Format: `projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}/runs/{run}/timeSeries/{time_series}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/tensorboards/{tensorboardsId}/experiments/{experimentsId}/runs/{runsId}/timeSeries/{timeSeriesId}`. |

### `aiplatform.projects.locations.tensorboards.experiments.runs.timeSeries.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the TensorboardRun to list TensorboardTimeSeries. Format: `projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}/runs/{run}` |
| `filter` | query | string | no | Lists the TensorboardTimeSeries that match the filter expression. |
| `orderBy` | query | string | no | Field to use to sort the list. |
| `pageSize` | query | integer (int32) | no | The maximum number of TensorboardTimeSeries to return. The service may return fewer than this value. If unspecified, at most 50 TensorboardTimeSeries are returned. The maximum value is 1000; values above 1000 are coerced to 1000. |
| `pageToken` | query | string | no | A page token, received from a previous TensorboardService.ListTensorboardTimeSeries call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to TensorboardService.ListTensorboardTimeSeries must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1ListTensorboardTimeSeriesResponse`); pass its value as `pageToken`. |
| `readMask` | query | string (google-fieldmask) | no | Mask specifying which fields to read. |

### `aiplatform.projects.locations.tensorboards.experiments.runs.timeSeries.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/tensorboards/{tensorboardsId}/experiments/{experimentsId}/runs/{runsId}/timeSeries/{timeSeriesId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.tensorboards.experiments.runs.timeSeries.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/tensorboards/{tensorboardsId}/experiments/{experimentsId}/runs/{runsId}/timeSeries/{timeSeriesId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.tensorboards.experiments.runs.timeSeries.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/tensorboards/{tensorboardsId}/experiments/{experimentsId}/runs/{runsId}/timeSeries/{timeSeriesId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.tensorboards.experiments.runs.timeSeries.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/tensorboards/{tensorboardsId}/experiments/{experimentsId}/runs/{runsId}/timeSeries/{timeSeriesId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.projects.locations.tensorboards.experiments.runs.timeSeries.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/tensorboards/{tensorboardsId}/experiments/{experimentsId}/runs/{runsId}/timeSeries/{timeSeriesId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.projects.locations.tensorboards.experiments.runs.timeSeries.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. Name of the TensorboardTimeSeries. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/tensorboards/{tensorboardsId}/experiments/{experimentsId}/runs/{runsId}/timeSeries/{timeSeriesId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Field mask is used to specify the fields to be overwritten in the TensorboardTimeSeries resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field is overwritten if it's in the mask. If the user does not provide a mask then all fields are overwritten if new values are specified. |

### `aiplatform.projects.locations.tensorboards.experiments.runs.timeSeries.read` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `tensorboardTimeSeries` | path | string | yes | Required. The resource name of the TensorboardTimeSeries to read data from. Format: `projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}/runs/{run}/timeSeries/{time_series}` |
| `filter` | query | string | no | Reads the TensorboardTimeSeries' data that match the filter expression. |
| `maxDataPoints` | query | integer (int32) | no | The maximum number of TensorboardTimeSeries' data to return. This value should be a positive integer. This value can be set to -1 to return all data. |

### `aiplatform.projects.locations.tensorboards.experiments.runs.timeSeries.readBlobData` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `timeSeries` | path | string | yes | Required. The resource name of the TensorboardTimeSeries to list Blobs. Format: `projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}/runs/{run}/timeSeries/{time_series}` |
| `blobIds` | query | repeated string | no | IDs of the blobs to read. |

### `aiplatform.projects.locations.tensorboards.experiments.runs.write` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `tensorboardRun` | path | string | yes | Required. The resource name of the TensorboardRun to write data to. Format: `projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}/runs/{run}` |

### `aiplatform.projects.locations.tensorboards.experiments.write` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `tensorboardExperiment` | path | string | yes | Required. The resource name of the TensorboardExperiment to write data to. Format: `projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}` |

### `aiplatform.projects.locations.tensorboards.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the Tensorboard resource. Format: `projects/{project}/locations/{location}/tensorboards/{tensorboard}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/tensorboards/{tensorboardsId}`. |

### `aiplatform.projects.locations.tensorboards.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Location to list Tensorboards. Format: `projects/{project}/locations/{location}` |
| `filter` | query | string | no | Lists the Tensorboards that match the filter expression. |
| `orderBy` | query | string | no | Field to use to sort the list. |
| `pageSize` | query | integer (int32) | no | The maximum number of Tensorboards to return. The service may return fewer than this value. If unspecified, at most 100 Tensorboards are returned. The maximum value is 100; values above 100 are coerced to 100. |
| `pageToken` | query | string | no | A page token, received from a previous TensorboardService.ListTensorboards call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to TensorboardService.ListTensorboards must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1ListTensorboardsResponse`); pass its value as `pageToken`. |
| `readMask` | query | string (google-fieldmask) | no | Mask specifying which fields to read. |

### `aiplatform.projects.locations.tensorboards.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/tensorboards/{tensorboardsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.tensorboards.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/tensorboards/{tensorboardsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.tensorboards.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/tensorboards/{tensorboardsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.tensorboards.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/tensorboards/{tensorboardsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.projects.locations.tensorboards.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/tensorboards/{tensorboardsId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.projects.locations.tensorboards.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. Name of the Tensorboard. Format: `projects/{project}/locations/{location}/tensorboards/{tensorboard}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/tensorboards/{tensorboardsId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Field mask is used to specify the fields to be overwritten in the Tensorboard resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field is overwritten if it's in the mask. If the user does not provide a mask then all fields are overwritten if new values are specified. |

### `aiplatform.projects.locations.tensorboards.readSize` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `tensorboard` | path | string | yes | Required. The name of the Tensorboard resource. Format: `projects/{project}/locations/{location}/tensorboards/{tensorboard}` |

### `aiplatform.projects.locations.tensorboards.readUsage` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `tensorboard` | path | string | yes | Required. The name of the Tensorboard resource. Format: `projects/{project}/locations/{location}/tensorboards/{tensorboard}` |

### `aiplatform.projects.locations.trainingPipelines.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the TrainingPipeline to cancel. Format: `projects/{project}/locations/{location}/trainingPipelines/{training_pipeline}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/trainingPipelines/{trainingPipelinesId}`. |

### `aiplatform.projects.locations.trainingPipelines.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Location to create the TrainingPipeline in. Format: `projects/{project}/locations/{location}` |

### `aiplatform.projects.locations.trainingPipelines.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the TrainingPipeline resource to be deleted. Format: `projects/{project}/locations/{location}/trainingPipelines/{training_pipeline}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/trainingPipelines/{trainingPipelinesId}`. |

### `aiplatform.projects.locations.trainingPipelines.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the TrainingPipeline resource. Format: `projects/{project}/locations/{location}/trainingPipelines/{training_pipeline}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/trainingPipelines/{trainingPipelinesId}`. |

### `aiplatform.projects.locations.trainingPipelines.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Location to list the TrainingPipelines from. Format: `projects/{project}/locations/{location}` |
| `filter` | query | string | no | The standard list filter. Supported fields: \* `display_name` supports `=`, `!=` comparisons, and `:` wildcard. \* `state` supports `=`, `!=` comparisons. \* `training_task_definition` `=`, `!=` comparisons, and `:` wildcard. \* `create_time` supports `=`, `!=`,`<`, `<=`,`>`, `>=` comparisons. `create_time` must be in RFC 3339 format. \* `labels` supports general map functions that is: `labels.key=value` - key:value equality `labels.key:* - key existence Some examples of using the filter are: * `state="PIPELINE_STATE_SUCCEEDED" AND display_name:"my_pipeline\_\*"` * `state!="PIPELINE_STATE_FAILED" OR display_name="my_pipeline"` * `NOT display_name="my_pipeline"` * `create_time>"2021-05-18T00:00:00Z"` * `training_task_definition:"\*automl_text_classification\*"\` |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. Typically obtained via ListTrainingPipelinesResponse.next_page_token of the previous PipelineService.ListTrainingPipelines call. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1ListTrainingPipelinesResponse`); pass its value as `pageToken`. |
| `readMask` | query | string (google-fieldmask) | no | Mask specifying which fields to read. |

### `aiplatform.projects.locations.trainingPipelines.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/trainingPipelines/{trainingPipelinesId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.trainingPipelines.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/trainingPipelines/{trainingPipelinesId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.trainingPipelines.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/trainingPipelines/{trainingPipelinesId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.trainingPipelines.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/trainingPipelines/{trainingPipelinesId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.projects.locations.trainingPipelines.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/trainingPipelines/{trainingPipelinesId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.projects.locations.tuningJobs.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the tuning job to cancel. Format: `projects/{project}/locations/{location}/tuningJobs/{tuning_job}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/tuningJobs/{tuningJobsId}`. |

### `aiplatform.projects.locations.tuningJobs.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the location to create the tuning job in. Format: `projects/{project}/locations/{location}` |

### `aiplatform.projects.locations.tuningJobs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the tuning job to retrieve. Format: `projects/{project}/locations/{location}/tuningJobs/{tuning_job}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/tuningJobs/{tuningJobsId}`. |

### `aiplatform.projects.locations.tuningJobs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the location to list the tuning jobs from. Format: `projects/{project}/locations/{location}` |
| `filter` | query | string | no | Optional. The standard list filter. |
| `pageSize` | query | integer (int32) | no | Optional. The standard list page size. |
| `pageToken` | query | string | no | Optional. The standard list page token. Typically obtained from ListTuningJobsResponse.next_page_token of the previous GenAiTuningService.ListTuningJobs call. In the REST JSON response the field is `nextPageToken` (`GoogleCloudAiplatformV1ListTuningJobsResponse`); pass its value as `pageToken`. |

### `aiplatform.projects.locations.tuningJobs.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/tuningJobs/{tuningJobsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.tuningJobs.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/tuningJobs/{tuningJobsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.tuningJobs.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/tuningJobs/{tuningJobsId}/operations/{operationsId}`. |

### `aiplatform.projects.locations.tuningJobs.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/tuningJobs/{tuningJobsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `aiplatform.projects.locations.tuningJobs.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/tuningJobs/{tuningJobsId}/operations/{operationsId}`. |
| `timeout` | query | string (google-duration) | no | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

### `aiplatform.projects.locations.tuningJobs.optimizePrompt` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the location to optimize the prompt in. Format: `projects/{project}/locations/{location}` |

### `aiplatform.projects.locations.tuningJobs.processData` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Location to process the data in. Format: `projects/{project}/locations/{location}` |

### `aiplatform.projects.locations.tuningJobs.rebaseTunedModel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the location in which to rebase the Model. Format: `projects/{project}/locations/{location}` |

### `aiplatform.projects.locations.tuningJobs.validateReinforcementTuningReward` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Location to validate the reward in Format: `projects/{project}/locations/{location}` |

### `aiplatform.projects.locations.updateRagEngineConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The name of the RagEngineConfig. Format: `projects/{project}/locations/{location}/ragEngineConfig` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/ragEngineConfig`. |

### `aiplatform.projects.locations.updateSemanticGovernancePolicyEngine` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name of the SemanticGovernancePolicyEngine. Format: projects/{project}/locations/{location}/semanticGovernancePolicyEngine Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/semanticGovernancePolicyEngine`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Specifies the fields to be overwritten in the SemanticGovernancePolicyEngine resource by the update. The fields specified in the update_mask are relative to the resource itself. If no update_mask is provided, all fields are overwritten. |

### `aiplatform.projects.locations.voices.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource where this voice will be created. Format: `projects/{project}/locations/{location}` Supported only by the Vertex API. |

### `aiplatform.projects.locations.voices.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the custom stored voice to delete (for example, `voices/voice_abc123def456`). Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/voices/{voicesId}`. |

### `aiplatform.projects.locations.voices.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the custom stored voice to retrieve (for example, `voices/voice_abc123def456`). Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/voices/{voicesId}`. |

## Notes

- Generated from the Discovery document(s) v1, v1beta1 of `aiplatform` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/aiplatform.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261201) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/aiplatform.v1.json, v1beta1 (revision 20261201) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/aiplatform.v1beta1.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/aiplatform/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Path variables whose description starts with "Output only" are still required in the URL: they name the resource that the method acts on, so they are `yes` in the Required column: `name` in `aiplatform.projects.locations.tensorboards.experiments.patch`, `name` in `aiplatform.projects.locations.tensorboards.experiments.runs.patch`, `name` in `aiplatform.projects.locations.tensorboards.experiments.runs.timeSeries.patch`, `name` in `aiplatform.projects.locations.tensorboards.patch`. The Discovery document gives them the description of the resource field of the same name, and "Output only" applies to that field of the resource, not to the URL. In the parameter tables their description starts with "Required in the URL" in place of the leading "Output only".
- Regional endpoints: the Discovery documents (`aiplatform` v1 revision 20261201, v1beta1 revision 20261201) each list 52 endpoints of the form `https://LOCATION-aiplatform.googleapis.com/` (Locational Endpoint) for LOCATION in `africa-south1`, `asia-east1`, `asia-east2`, `asia-northeast1`, `asia-northeast2`, `asia-northeast3`, `asia-south1`, `asia-south2`, `asia-southeast1`, `asia-southeast2`, `asia-southeast3`, `australia-southeast1`, `australia-southeast2`, `eu`, `europe-central2`, `europe-north1`, `europe-north2`, `europe-southwest1`, `europe-west1`, `europe-west10`, `europe-west12`, `europe-west15`, `europe-west2`, `europe-west3`, `europe-west4`, `europe-west6`, `europe-west8`, `europe-west9`, `me-central1`, `me-central2`, `me-west1`, `northamerica-northeast1`, `northamerica-northeast2`, `southamerica-east1`, `southamerica-west1`, `us`, `us-central1`, `us-central2`, `us-east1`, `us-east4`, `us-east5`, `us-east7`, `us-south1`, `us-west1`, `us-west2`, `us-west3`, `us-west4`, `us-west8`, `https://aiplatform.LOCATION.rep.googleapis.com/` (Regional Endpoint) for LOCATION in `eu`, `us` and `https://aiplatform-preprod.LOCATION.rep.googleapis.com/` (Regional Endpoint) for LOCATION in `eu`, `us`. The method URLs above use the global host `https://aiplatform.googleapis.com/`; to send a request through one of these endpoints, replace the host with the endpoint for the resource's location (for example `https://africa-south1-aiplatform.googleapis.com/`) and keep the path.
- Added to the Discovery description: the `pageToken` rows of 22 methods (`aiplatform.projects.locations.specialistPools.list` … `aiplatform.projects.locations.tuningJobs.operations.list`) end with "In the REST JSON response the field is `nextPageToken` (...); pass its value as `pageToken`."; the Discovery descriptions do not say this. The name and the response type come from the same method in the Discovery document.
- Shortened from the Discovery document: the `returnPartialSuccess` description of the `operations.list` methods marked "The generic example `projects/example/locations/-` of the text is omitted" is the common `google.longrunning` text, which says "This can only be `true` when reading across collections. For example, when `parent` is set to `"projects/example/locations/-"`." On those routes the example value does not match the method's `flatPath` (the form of `name` in the table), so it does not fit the route, and neither the Discovery document nor the official docs used here say whether these routes support reading across collections; leave `returnPartialSuccess` unset there unless the product documentation says otherwise (the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise").
- Source: https://aiplatform.googleapis.com/$discovery/rest?version=v1, https://aiplatform.googleapis.com/$discovery/rest?version=v1beta1 (https://developers.google.com/discovery)
- Not confirmed: the `filter` description of `aiplatform.projects.locations.tasks.list` writes the filters `"parent_task="`, `"root_task_id="`, `"labels.="` and `"status="` without a value (and `labels.=` without a key) in the Discovery document, which drops angle-bracket placeholders of the source comments. Put your own value after `=`, and a label key after `labels.`, as in the examples of the same description (`"labels.foo=bar"`, `"status=WORKING"`).

## Related

- [README.md](./README.md)
