---
source: https://ml.googleapis.com/$discovery/rest?version=v1
---

# AI Platform Training & Prediction API REST API (ml)

## Signature / Usage

Base URL: `https://ml.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `ml.projects.explain`

- Versions: v1
- `POST https://ml.googleapis.com/v1/{+name}:explain`
- Performs explanation on the data in the request. {% dynamic include "/ai-platform/includes/\___explain-request" %}
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudMlV1__ExplainRequest`; Response: `GoogleApi__HttpBody`

### `ml.projects.getConfig`

- Versions: v1
- `GET https://ml.googleapis.com/v1/{+name}:getConfig`
- Get the service account information associated with your project. You need this information in order to grant the service account permissions for the Google Cloud Storage location where you put your model training code for training the model with Google Cloud Machine Learning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudMlV1__GetConfigResponse`

### `ml.projects.jobs.cancel`

- Versions: v1
- `POST https://ml.googleapis.com/v1/{+name}:cancel`
- Cancels a running job.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudMlV1__CancelJobRequest`; Response: `GoogleProtobuf__Empty`

### `ml.projects.jobs.create`

- Versions: v1
- `POST https://ml.googleapis.com/v1/{+parent}/jobs`
- Creates a training or a batch prediction job.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudMlV1__Job`; Response: `GoogleCloudMlV1__Job`

### `ml.projects.jobs.get`

- Versions: v1
- `GET https://ml.googleapis.com/v1/{+name}`
- Describes a job.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `GoogleCloudMlV1__Job`

### `ml.projects.jobs.getIamPolicy`

- Versions: v1
- `GET https://ml.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleIamV1__Policy`

### `ml.projects.jobs.list`

- Versions: v1
- `GET https://ml.googleapis.com/v1/{+parent}/jobs`
- Lists the jobs in the project. If there are no jobs that match the request parameters, the list request returns an empty response body: {}.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `GoogleCloudMlV1__ListJobsResponse`

### `ml.projects.jobs.patch`

- Versions: v1
- `PATCH https://ml.googleapis.com/v1/{+name}`
- Updates a specific job resource. Currently the only supported fields to update are `labels`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudMlV1__Job`; Response: `GoogleCloudMlV1__Job`

### `ml.projects.jobs.setIamPolicy`

- Versions: v1
- `POST https://ml.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy. Can return `NOT_FOUND`, `INVALID_ARGUMENT`, and `PERMISSION_DENIED` errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleIamV1__SetIamPolicyRequest`; Response: `GoogleIamV1__Policy`

### `ml.projects.jobs.testIamPermissions`

- Versions: v1
- `POST https://ml.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a `NOT_FOUND` error. Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleIamV1__TestIamPermissionsRequest`; Response: `GoogleIamV1__TestIamPermissionsResponse`

### `ml.projects.locations.get`

- Versions: v1
- `GET https://ml.googleapis.com/v1/{+name}`
- Get the complete list of CMLE capabilities in a location, along with their location-specific properties.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `GoogleCloudMlV1__Location`

### `ml.projects.locations.list`

- Versions: v1
- `GET https://ml.googleapis.com/v1/{+parent}/locations`
- List all locations that provides at least one type of CMLE capability.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `GoogleCloudMlV1__ListLocationsResponse`

### `ml.projects.locations.operations.cancel`

- Versions: v1
- `POST https://ml.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobuf__Empty`

### `ml.projects.locations.operations.get`

- Versions: v1
- `GET https://ml.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunning__Operation`

### `ml.projects.locations.studies.create`

- Versions: v1
- `POST https://ml.googleapis.com/v1/{+parent}/studies`
- Creates a study.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudMlV1__Study`; Response: `GoogleCloudMlV1__Study`

### `ml.projects.locations.studies.delete`

- Versions: v1
- `DELETE https://ml.googleapis.com/v1/{+name}`
- Deletes a study.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobuf__Empty`

### `ml.projects.locations.studies.get`

- Versions: v1
- `GET https://ml.googleapis.com/v1/{+name}`
- Gets a study.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudMlV1__Study`

### `ml.projects.locations.studies.list`

- Versions: v1
- `GET https://ml.googleapis.com/v1/{+parent}/studies`
- Lists all the studies in a region for an associated project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudMlV1__ListStudiesResponse`

### `ml.projects.locations.studies.trials.addMeasurement`

- Versions: v1
- `POST https://ml.googleapis.com/v1/{+name}:addMeasurement`
- Adds a measurement of the objective metrics to a trial. This measurement is assumed to have been taken before the trial is complete.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudMlV1__AddTrialMeasurementRequest`; Response: `GoogleCloudMlV1__Trial`

### `ml.projects.locations.studies.trials.checkEarlyStoppingState`

- Versions: v1
- `POST https://ml.googleapis.com/v1/{+name}:checkEarlyStoppingState`
- Checks whether a trial should stop or not. Returns a long-running operation. When the operation is successful, it will contain a CheckTrialEarlyStoppingStateResponse.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudMlV1__CheckTrialEarlyStoppingStateRequest`; Response: `GoogleLongrunning__Operation`

### `ml.projects.locations.studies.trials.complete`

- Versions: v1
- `POST https://ml.googleapis.com/v1/{+name}:complete`
- Marks a trial as complete.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudMlV1__CompleteTrialRequest`; Response: `GoogleCloudMlV1__Trial`

### `ml.projects.locations.studies.trials.create`

- Versions: v1
- `POST https://ml.googleapis.com/v1/{+parent}/trials`
- Adds a user provided trial to a study.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudMlV1__Trial`; Response: `GoogleCloudMlV1__Trial`

### `ml.projects.locations.studies.trials.delete`

- Versions: v1
- `DELETE https://ml.googleapis.com/v1/{+name}`
- Deletes a trial.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobuf__Empty`

### `ml.projects.locations.studies.trials.get`

- Versions: v1
- `GET https://ml.googleapis.com/v1/{+name}`
- Gets a trial.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudMlV1__Trial`

### `ml.projects.locations.studies.trials.list`

- Versions: v1
- `GET https://ml.googleapis.com/v1/{+parent}/trials`
- Lists the trials associated with a study.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudMlV1__ListTrialsResponse`

### `ml.projects.locations.studies.trials.listOptimalTrials`

- Versions: v1
- `POST https://ml.googleapis.com/v1/{+parent}/trials:listOptimalTrials`
- Lists the pareto-optimal trials for multi-objective study or the optimal trials for single-objective study. The definition of pareto-optimal can be checked in wiki page. https://en.wikipedia.org/wiki/Pareto_efficiency
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudMlV1__ListOptimalTrialsRequest`; Response: `GoogleCloudMlV1__ListOptimalTrialsResponse`

### `ml.projects.locations.studies.trials.stop`

- Versions: v1
- `POST https://ml.googleapis.com/v1/{+name}:stop`
- Stops a trial.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudMlV1__StopTrialRequest`; Response: `GoogleCloudMlV1__Trial`

### `ml.projects.locations.studies.trials.suggest`

- Versions: v1
- `POST https://ml.googleapis.com/v1/{+parent}/trials:suggest`
- Adds one or more trials to a study, with parameter values suggested by AI Platform Vizier. Returns a long-running operation associated with the generation of trial suggestions. When this long-running operation succeeds, it will contain a SuggestTrialsResponse.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudMlV1__SuggestTrialsRequest`; Response: `GoogleLongrunning__Operation`

### `ml.projects.models.create`

- Versions: v1
- `POST https://ml.googleapis.com/v1/{+parent}/models`
- Creates a model which will later contain one or more versions. You must add at least one version before you can request predictions from the model. Add versions by calling projects.models.versions.create.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudMlV1__Model`; Response: `GoogleCloudMlV1__Model`

### `ml.projects.models.delete`

- Versions: v1
- `DELETE https://ml.googleapis.com/v1/{+name}`
- Deletes a model. You can only delete a model if there are no versions in it. You can delete versions by calling projects.models.versions.delete.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunning__Operation`

### `ml.projects.models.get`

- Versions: v1
- `GET https://ml.googleapis.com/v1/{+name}`
- Gets information about a model, including its name, the description (if set), and the default version (if at least one version of the model has been deployed).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `GoogleCloudMlV1__Model`

### `ml.projects.models.getIamPolicy`

- Versions: v1
- `GET https://ml.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleIamV1__Policy`

### `ml.projects.models.list`

- Versions: v1
- `GET https://ml.googleapis.com/v1/{+parent}/models`
- Lists the models in a project. Each project can contain multiple models, and each model can have multiple versions. If there are no models that match the request parameters, the list request returns an empty response body: {}.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `GoogleCloudMlV1__ListModelsResponse`

### `ml.projects.models.patch`

- Versions: v1
- `PATCH https://ml.googleapis.com/v1/{+name}`
- Updates a specific model resource. Currently the only supported fields to update are `description` and `default_version.name`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudMlV1__Model`; Response: `GoogleLongrunning__Operation`

### `ml.projects.models.setIamPolicy`

- Versions: v1
- `POST https://ml.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy. Can return `NOT_FOUND`, `INVALID_ARGUMENT`, and `PERMISSION_DENIED` errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleIamV1__SetIamPolicyRequest`; Response: `GoogleIamV1__Policy`

### `ml.projects.models.testIamPermissions`

- Versions: v1
- `POST https://ml.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a `NOT_FOUND` error. Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleIamV1__TestIamPermissionsRequest`; Response: `GoogleIamV1__TestIamPermissionsResponse`

### `ml.projects.models.versions.create`

- Versions: v1
- `POST https://ml.googleapis.com/v1/{+parent}/versions`
- Creates a new version of a model from a trained TensorFlow model. If the version created in the cloud by this call is the first deployed version of the specified model, it will be made the default version of the model. When you add a version to a model that already has one or more versions, the default version does not automatically change. If you want a new version to be the default, you must call projects.models.versions.setDefault.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudMlV1__Version`; Response: `GoogleLongrunning__Operation`

### `ml.projects.models.versions.delete`

- Versions: v1
- `DELETE https://ml.googleapis.com/v1/{+name}`
- Deletes a model version. Each model can have multiple versions deployed and in use at any given time. Use this method to remove a single version. Note: You cannot delete the version that is set as the default version of the model unless it is the only remaining version.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunning__Operation`

### `ml.projects.models.versions.get`

- Versions: v1
- `GET https://ml.googleapis.com/v1/{+name}`
- Gets information about a model version. Models can have multiple versions. You can call projects.models.versions.list to get the same information that this method returns for all of the versions of a model.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudMlV1__Version`

### `ml.projects.models.versions.list`

- Versions: v1
- `GET https://ml.googleapis.com/v1/{+parent}/versions`
- Gets basic information about all the versions of a model. If you expect that a model has many versions, or if you need to handle only a limited number of results at a time, you can request that the list be retrieved in batches (called pages). If there are no versions that match the request parameters, the list request returns an empty response body: {}.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `GoogleCloudMlV1__ListVersionsResponse`

### `ml.projects.models.versions.patch`

- Versions: v1
- `PATCH https://ml.googleapis.com/v1/{+name}`
- Updates the specified Version resource. Currently the only update-able fields are `description`, `requestLoggingConfig`, `autoScaling.minNodes`, and `manualScaling.nodes`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudMlV1__Version`; Response: `GoogleLongrunning__Operation`

### `ml.projects.models.versions.setDefault`

- Versions: v1
- `POST https://ml.googleapis.com/v1/{+name}:setDefault`
- Designates a version to be the default for the model. The default version is used for prediction requests made against the model that don't specify a version. The first version to be created for a model is automatically set as the default. You must make any subsequent changes to the default version setting manually using this method.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudMlV1__SetDefaultVersionRequest`; Response: `GoogleCloudMlV1__Version`

### `ml.projects.operations.cancel`

- Versions: v1
- `POST https://ml.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobuf__Empty`

### `ml.projects.operations.get`

- Versions: v1
- `GET https://ml.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunning__Operation`

### `ml.projects.operations.list`

- Versions: v1
- `GET https://ml.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunning__ListOperationsResponse`

### `ml.projects.predict`

- Versions: v1
- `POST https://ml.googleapis.com/v1/{+name}:predict`
- Performs online prediction on the data in the request. {% dynamic include "/ai-platform/includes/\___predict-request" %}
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudMlV1__PredictRequest`; Response: `GoogleApi__HttpBody`

### Example request

Generated from the Discovery entry of `ml.projects.getConfig` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/projects/PROJECT:getConfig HTTP/1.1
Host: ml.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `ml.projects.explain` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of a model or a version. Authorization: requires the `predict` permission on the specified resource. Format for this method (from its `flatPath`): `projects/{projectsId}`. |

### `ml.projects.getConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The project name. Format for this method (from its `flatPath`): `projects/{projectsId}`. |

### `ml.projects.jobs.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the job to cancel. Format for this method (from its `flatPath`): `projects/{projectsId}/jobs/{jobsId}`. |

### `ml.projects.jobs.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project name. Format for this method (from its `flatPath`): `projects/{projectsId}`. |

### `ml.projects.jobs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the job to get the description of. Format for this method (from its `flatPath`): `projects/{projectsId}/jobs/{jobsId}`. |

### `ml.projects.jobs.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/jobs/{jobsId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `ml.projects.jobs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the project for which to list jobs. Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `filter` | query | string | no | Optional. Specifies the subset of jobs to retrieve. You can filter on the value of one or more attributes of the job object. For example, retrieve jobs with a job identifier that starts with 'census': gcloud ai-platform jobs list --filter='jobId:census\*' List all failed jobs with names that start with 'rnn': gcloud ai-platform jobs list --filter='jobId:rnn\* AND state:FAILED' For more examples, see the guide to monitoring jobs. |
| `pageSize` | query | integer (int32) | no | Optional. The number of jobs to retrieve per "page" of results. If there are more remaining results than this number, the response message will contain a valid value in the `next_page_token` field. The default value is 20, and the maximum page size is 100. In the REST JSON response the field is `nextPageToken` (`GoogleCloudMlV1__ListJobsResponse`). |
| `pageToken` | query | string | no | Optional. A page token to request the next page of results. You get the token from the `next_page_token` field of the response from the previous call. In the REST JSON response the field is `nextPageToken` (`GoogleCloudMlV1__ListJobsResponse`); pass its value as `pageToken`. |

### `ml.projects.jobs.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The job name. Format for this method (from its `flatPath`): `projects/{projectsId}/jobs/{jobsId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Specifies the path, relative to `Job`, of the field to update. To adopt etag mechanism, include `etag` field in the mask, and include the `etag` value in your job resource. For example, to change the labels of a job, the `update_mask` parameter would be specified as `labels`, `etag`, and the `PATCH` request body would specify the new value, as follows: { "labels": { "owner": "Google", "color": "Blue" } "etag": "33a64df551425fcc55e4d42a148795d9f25f89d4" } If `etag` matches the one on the server, the labels of the job will be replaced with the given ones, and the server end `etag` will be recalculated. Currently the only supported update masks are `labels` and `etag`. |

### `ml.projects.jobs.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/jobs/{jobsId}`. |

### `ml.projects.jobs.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/jobs/{jobsId}`. |

### `ml.projects.locations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the location. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `ml.projects.locations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the project for which available locations are to be listed (since some locations might be whitelisted for specific projects). Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `pageSize` | query | integer (int32) | no | Optional. The number of locations to retrieve per "page" of results. If there are more remaining results than this number, the response message will contain a valid value in the `next_page_token` field. The default value is 20, and the maximum page size is 100. In the REST JSON response the field is `nextPageToken` (`GoogleCloudMlV1__ListLocationsResponse`). |
| `pageToken` | query | string | no | Optional. A page token to request the next page of results. You get the token from the `next_page_token` field of the response from the previous call. In the REST JSON response the field is `nextPageToken` (`GoogleCloudMlV1__ListLocationsResponse`); pass its value as `pageToken`. |

### `ml.projects.locations.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `ml.projects.locations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `ml.projects.locations.studies.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project and location that the study belongs to. Format: projects/{project}/locations/{location} |
| `studyId` | query | string | yes | Required. The ID to use for the study, which will become the final component of the study's resource name. |

### `ml.projects.locations.studies.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The study name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/studies/{studiesId}`. |

### `ml.projects.locations.studies.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The study name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/studies/{studiesId}`. |

### `ml.projects.locations.studies.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project and location that the study belongs to. Format: projects/{project}/locations/{location} |

### `ml.projects.locations.studies.trials.addMeasurement` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The trial name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/studies/{studiesId}/trials/{trialsId}`. |

### `ml.projects.locations.studies.trials.checkEarlyStoppingState` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The trial name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/studies/{studiesId}/trials/{trialsId}`. |

### `ml.projects.locations.studies.trials.complete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The trial name.metat Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/studies/{studiesId}/trials/{trialsId}`. |

### `ml.projects.locations.studies.trials.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the study that the trial belongs to. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/studies/{studiesId}`. |

### `ml.projects.locations.studies.trials.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The trial name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/studies/{studiesId}/trials/{trialsId}`. |

### `ml.projects.locations.studies.trials.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The trial name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/studies/{studiesId}/trials/{trialsId}`. |

### `ml.projects.locations.studies.trials.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the study that the trial belongs to. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/studies/{studiesId}`. |

### `ml.projects.locations.studies.trials.listOptimalTrials` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the study that the pareto-optimal trial belongs to. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/studies/{studiesId}`. |

### `ml.projects.locations.studies.trials.stop` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The trial name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/studies/{studiesId}/trials/{trialsId}`. |

### `ml.projects.locations.studies.trials.suggest` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the study that the trial belongs to. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/studies/{studiesId}`. |

### `ml.projects.models.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project name. Format for this method (from its `flatPath`): `projects/{projectsId}`. |

### `ml.projects.models.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the model. Format for this method (from its `flatPath`): `projects/{projectsId}/models/{modelsId}`. |

### `ml.projects.models.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the model. Format for this method (from its `flatPath`): `projects/{projectsId}/models/{modelsId}`. |

### `ml.projects.models.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/models/{modelsId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `ml.projects.models.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the project whose models are to be listed. Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `filter` | query | string | no | Optional. Specifies the subset of models to retrieve. |
| `pageSize` | query | integer (int32) | no | Optional. The number of models to retrieve per "page" of results. If there are more remaining results than this number, the response message will contain a valid value in the `next_page_token` field. The default value is 20, and the maximum page size is 100. In the REST JSON response the field is `nextPageToken` (`GoogleCloudMlV1__ListModelsResponse`). |
| `pageToken` | query | string | no | Optional. A page token to request the next page of results. You get the token from the `next_page_token` field of the response from the previous call. In the REST JSON response the field is `nextPageToken` (`GoogleCloudMlV1__ListModelsResponse`); pass its value as `pageToken`. |

### `ml.projects.models.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The project name. Format for this method (from its `flatPath`): `projects/{projectsId}/models/{modelsId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Specifies the path, relative to `Model`, of the field to update. For example, to change the description of a model to "foo" and set its default version to "version_1", the `update_mask` parameter would be specified as `description`, `default_version.name`, and the `PATCH` request body would specify the new value, as follows: { "description": "foo", "defaultVersion": { "name":"version_1" } } Currently the supported update masks are `description` and `default_version.name`. In the REST URL, send each path in lowerCamelCase: `defaultVersion.name` (see Notes). |

### `ml.projects.models.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/models/{modelsId}`. |

### `ml.projects.models.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/models/{modelsId}`. |

### `ml.projects.models.versions.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the model. Format for this method (from its `flatPath`): `projects/{projectsId}/models/{modelsId}`. |

### `ml.projects.models.versions.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the version. You can get the names of all the versions of a model by calling projects.models.versions.list. Format for this method (from its `flatPath`): `projects/{projectsId}/models/{modelsId}/versions/{versionsId}`. |

### `ml.projects.models.versions.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the version. Format for this method (from its `flatPath`): `projects/{projectsId}/models/{modelsId}/versions/{versionsId}`. |

### `ml.projects.models.versions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the model for which to list the version. Format for this method (from its `flatPath`): `projects/{projectsId}/models/{modelsId}`. |
| `filter` | query | string | no | Optional. Specifies the subset of versions to retrieve. |
| `pageSize` | query | integer (int32) | no | Optional. The number of versions to retrieve per "page" of results. If there are more remaining results than this number, the response message will contain a valid value in the `next_page_token` field. The default value is 20, and the maximum page size is 100. In the REST JSON response the field is `nextPageToken` (`GoogleCloudMlV1__ListVersionsResponse`). |
| `pageToken` | query | string | no | Optional. A page token to request the next page of results. You get the token from the `next_page_token` field of the response from the previous call. In the REST JSON response the field is `nextPageToken` (`GoogleCloudMlV1__ListVersionsResponse`); pass its value as `pageToken`. |

### `ml.projects.models.versions.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the model. Format for this method (from its `flatPath`): `projects/{projectsId}/models/{modelsId}/versions/{versionsId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Specifies the path, relative to `Version`, of the field to update. Must be present and non-empty. For example, to change the description of a version to "foo", the `update_mask` parameter would be specified as `description`, and the `PATCH` request body would specify the new value, as follows: { "description": "foo" } Currently the only supported update mask fields are `description`, `requestLoggingConfig`, `autoScaling.minNodes`, and `manualScaling.nodes`. However, you can only update `manualScaling.nodes` if the version uses a Compute Engine (N1) machine type. |

### `ml.projects.models.versions.setDefault` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the version to make the default for the model. You can get the names of all the versions of a model by calling projects.models.versions.list. Format for this method (from its `flatPath`): `projects/{projectsId}/models/{modelsId}/versions/{versionsId}`. |

### `ml.projects.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/operations/{operationsId}`. |

### `ml.projects.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/operations/{operationsId}`. |

### `ml.projects.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunning__ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `ml.projects.predict` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of a model or a version. Authorization: requires the `predict` permission on the specified resource. Format for this method (from its `flatPath`): `projects/{projectsId}`. |

## Notes

- Generated from the Discovery document(s) v1 of `ml` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/ml.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20251213) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/ml.v1.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/ml/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Shut down: the VPC Service Controls page of supported products (https://docs.cloud.google.com/vpc-service-controls/docs/supported-products, retrieved 2026-11-27) says for AI Platform Prediction "This legacy version of AI Platform Prediction is deprecated and will no longer be available on Google Cloud after January 31, 2025. All models, associated metadata, and deployments will be deleted after January 31, 2025. Migrate your resources to Gemini Enterprise Agent Platform to get new machine learning features that are unavailable in AI Platform." and for AI Platform Training "This legacy version of AI Platform Training is deprecated and will no longer be available on Google Cloud after January 31, 2025. Migrate your resources to Gemini Enterprise Agent Platform Managed Training to get new machine learning features that are unavailable in AI Platform." The methods and types are still in the Discovery document of `ml` v1 used here; for the current service, use the Agent Platform API (`aiplatform`, the `rest/aiplatform/` and `rest-schemas/aiplatform/` pages of this skill).
- Shortened from the Discovery document: the `returnPartialSuccess` description of the `operations.list` methods marked "The generic example `projects/example/locations/-` of the text is omitted" is the common `google.longrunning` text, which says "This can only be `true` when reading across collections. For example, when `parent` is set to `"projects/example/locations/-"`." On those routes the example value does not match the method's `flatPath` (the form of `name` in the table), so it does not fit the route, and neither the Discovery document nor the official docs used here say whether these routes support reading across collections; leave `returnPartialSuccess` unset there unless the product documentation says otherwise (the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise").
- Field masks in a REST URL: the descriptions list proto field names in snake_case. In a REST URL the field mask is the JSON form, and the protobuf `field_mask.proto` (tag v33.1, https://github.com/protocolbuffers/protobuf/blob/v33.1/src/google/protobuf/field_mask.proto) says under "JSON Encoding of Field Masks": "In JSON, a field mask is encoded as a single string where paths are separated by a comma. Fields name in each path are converted to/from lower-camel naming conventions.".
- Source: https://ml.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
