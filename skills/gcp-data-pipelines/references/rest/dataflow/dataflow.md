---
source: https://dataflow.googleapis.com/$discovery/rest?version=v1b3
---

# Dataflow API REST API (dataflow)

## Signature / Usage

Base URL: `https://dataflow.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1b3). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `dataflow.folders.locations.configStoreSettings.create`

- Versions: v1b3
- `POST https://dataflow.googleapis.com/v1b3/{+parent}/configStoreSettings`
- Creates a new ConfigStoreSetting.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: `ConfigStoreSetting`; Response: `ConfigStoreSetting`

### `dataflow.folders.locations.configStoreSettings.delete`

- Versions: v1b3
- `DELETE https://dataflow.googleapis.com/v1b3/{+name}`
- Deletes an existing ConfigStoreSetting.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: —; Response: `Empty`

### `dataflow.folders.locations.configStoreSettings.get`

- Versions: v1b3
- `GET https://dataflow.googleapis.com/v1b3/{+name}`
- Gets a ConfigStoreSetting.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: —; Response: `ConfigStoreSetting`

### `dataflow.folders.locations.configStoreSettings.list`

- Versions: v1b3
- `GET https://dataflow.googleapis.com/v1b3/{+parent}/configStoreSettings`
- Lists ConfigStoreSettings.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: —; Response: `ListConfigStoreSettingsResponse`

### `dataflow.folders.locations.configStoreSettings.resolve`

- Versions: v1b3
- `POST https://dataflow.googleapis.com/v1b3/{+name}:resolve`
- Resolves effective value of a ConfigStoreSetting.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: `ResolveConfigStoreSettingRequest`; Response: `ResolveConfigStoreSettingResponse`

### `dataflow.organizations.locations.configStoreSettings.create`

- Versions: v1b3
- `POST https://dataflow.googleapis.com/v1b3/{+parent}/configStoreSettings`
- Creates a new ConfigStoreSetting.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: `ConfigStoreSetting`; Response: `ConfigStoreSetting`

### `dataflow.organizations.locations.configStoreSettings.delete`

- Versions: v1b3
- `DELETE https://dataflow.googleapis.com/v1b3/{+name}`
- Deletes an existing ConfigStoreSetting.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: —; Response: `Empty`

### `dataflow.organizations.locations.configStoreSettings.get`

- Versions: v1b3
- `GET https://dataflow.googleapis.com/v1b3/{+name}`
- Gets a ConfigStoreSetting.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: —; Response: `ConfigStoreSetting`

### `dataflow.organizations.locations.configStoreSettings.list`

- Versions: v1b3
- `GET https://dataflow.googleapis.com/v1b3/{+parent}/configStoreSettings`
- Lists ConfigStoreSettings.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: —; Response: `ListConfigStoreSettingsResponse`

### `dataflow.organizations.locations.configStoreSettings.resolve`

- Versions: v1b3
- `POST https://dataflow.googleapis.com/v1b3/{+name}:resolve`
- Resolves effective value of a ConfigStoreSetting.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: `ResolveConfigStoreSettingRequest`; Response: `ResolveConfigStoreSettingResponse`

### `dataflow.projects.deleteSnapshots`

- Versions: v1b3
- `DELETE https://dataflow.googleapis.com/v1b3/projects/{projectId}/snapshots`
- Deletes a snapshot.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: —; Response: `DeleteSnapshotResponse`

### `dataflow.projects.jobs.aggregated`

- Versions: v1b3
- `GET https://dataflow.googleapis.com/v1b3/projects/{projectId}/jobs:aggregated`
- List the jobs of a project across all regions. \*\*Note:\*\* This method doesn't support filtering the list of jobs by name. # IAM Permissions Requires the `dataflow.jobs.list` permission on the project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: —; Response: `ListJobsResponse`

### `dataflow.projects.jobs.create`

- Versions: v1b3
- `POST https://dataflow.googleapis.com/v1b3/projects/{projectId}/jobs`
- Creates a Dataflow job. To create a job, we recommend using `projects.locations.jobs.create` with a regional endpoint (https://cloud.google.com/dataflow/docs/concepts/regional-endpoints). Using `projects.jobs.create` is not recommended, as your job will always start in `us-central1`. Do not enter confidential information when you supply string values using the API. # IAM Permissions 1. Requires the `dataflow.jobs.create` permission on the project. 2. `resourcemanager.projects.get` (Specifically required for regional endpoints to resolve regional resource metadata)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: `Job`; Response: `Job`

### `dataflow.projects.jobs.debug.getConfig`

- Versions: v1b3
- `POST https://dataflow.googleapis.com/v1b3/projects/{projectId}/jobs/{jobId}/debug/getConfig`
- Get encoded debug configuration for component. Not cacheable.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: `GetDebugConfigRequest`; Response: `GetDebugConfigResponse`

### `dataflow.projects.jobs.debug.sendCapture`

- Versions: v1b3
- `POST https://dataflow.googleapis.com/v1b3/projects/{projectId}/jobs/{jobId}/debug/sendCapture`
- Send encoded debug capture data for component.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: `SendDebugCaptureRequest`; Response: `SendDebugCaptureResponse`

### `dataflow.projects.jobs.get`

- Versions: v1b3
- `GET https://dataflow.googleapis.com/v1b3/projects/{projectId}/jobs/{jobId}`
- Gets the state of the specified Cloud Dataflow job. To get the state of a job, we recommend using `projects.locations.jobs.get` with a regional endpoint (https://cloud.google.com/dataflow/docs/concepts/regional-endpoints). Using `projects.jobs.get` is not recommended, as you can only get the state of jobs that are running in `us-central1`. # IAM Permissions Requires the `dataflow.jobs.get` permission on the job.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: —; Response: `Job`

### `dataflow.projects.jobs.getMetrics`

- Versions: v1b3
- `GET https://dataflow.googleapis.com/v1b3/projects/{projectId}/jobs/{jobId}/metrics`
- Request the job status. To request the status of a job, we recommend using `projects.locations.jobs.getMetrics` with a regional endpoint (https://cloud.google.com/dataflow/docs/concepts/regional-endpoints). Using `projects.jobs.getMetrics` is not recommended, as you can only request the status of jobs that are running in `us-central1`. # IAM Permissions Requires the `dataflow.metrics.get` permission on the job.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: —; Response: `JobMetrics`

### `dataflow.projects.jobs.list`

- Versions: v1b3
- `GET https://dataflow.googleapis.com/v1b3/projects/{projectId}/jobs`
- List the jobs of a project. To list the jobs of a project in a region, we recommend using `projects.locations.jobs.list` with a regional endpoint (https://cloud.google.com/dataflow/docs/concepts/regional-endpoints). To list the all jobs across all regions, use `projects.jobs.aggregated`. Using `projects.jobs.list` is not recommended, because you can only get the list of jobs that are running in `us-central1`. `projects.locations.jobs.list` and `projects.jobs.list` support filtering the list of jobs by name. Filtering by name isn't supported by `projects.jobs.aggregated`. # IAM Permissions Requires the `dataflow.jobs.list` permission on the project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: —; Response: `ListJobsResponse`

### `dataflow.projects.jobs.messages.list`

- Versions: v1b3
- `GET https://dataflow.googleapis.com/v1b3/projects/{projectId}/jobs/{jobId}/messages`
- Request the job status. To request the status of a job, we recommend using `projects.locations.jobs.messages.list` with a regional endpoint (https://cloud.google.com/dataflow/docs/concepts/regional-endpoints). Using `projects.jobs.messages.list` is not recommended, as you can only request the status of jobs that are running in `us-central1`. # IAM Permissions Requires the `dataflow.messages.list` permission on the job.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: —; Response: `ListJobMessagesResponse`

### `dataflow.projects.jobs.snapshot`

- Versions: v1b3
- `POST https://dataflow.googleapis.com/v1b3/projects/{projectId}/jobs/{jobId}:snapshot`
- Snapshot the state of a streaming job. # IAM Permissions Requires the `dataflow.jobs.snapshot` permission on the job.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: `SnapshotJobRequest`; Response: `Snapshot`

### `dataflow.projects.jobs.update`

- Versions: v1b3
- `PUT https://dataflow.googleapis.com/v1b3/projects/{projectId}/jobs/{jobId}`
- Updates the state of an existing Cloud Dataflow job. To update the state of an existing job, we recommend using `projects.locations.jobs.update` with a regional endpoint (https://cloud.google.com/dataflow/docs/concepts/regional-endpoints). Using `projects.jobs.update` is not recommended, as you can only update the state of jobs that are running in `us-central1`. # IAM Permissions 1. Requires the `dataflow.jobs.cancel` permission to cancel a job. 2. Requires the `dataflow.jobs.updateContents` permission to update runtime parameters.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: `Job`; Response: `Job`

### `dataflow.projects.jobs.workItems.lease`

- Versions: v1b3
- `POST https://dataflow.googleapis.com/v1b3/projects/{projectId}/jobs/{jobId}/workItems:lease`
- Leases a dataflow WorkItem to run.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: `LeaseWorkItemRequest`; Response: `LeaseWorkItemResponse`

### `dataflow.projects.jobs.workItems.reportStatus`

- Versions: v1b3
- `POST https://dataflow.googleapis.com/v1b3/projects/{projectId}/jobs/{jobId}/workItems:reportStatus`
- Reports the status of dataflow WorkItems leased by a worker.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: `ReportWorkItemStatusRequest`; Response: `ReportWorkItemStatusResponse`

### `dataflow.projects.locations.configStoreSettings.create`

- Versions: v1b3
- `POST https://dataflow.googleapis.com/v1b3/{+parent}/configStoreSettings`
- Creates a new ConfigStoreSetting.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: `ConfigStoreSetting`; Response: `ConfigStoreSetting`

### `dataflow.projects.locations.configStoreSettings.delete`

- Versions: v1b3
- `DELETE https://dataflow.googleapis.com/v1b3/{+name}`
- Deletes an existing ConfigStoreSetting.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: —; Response: `Empty`

### `dataflow.projects.locations.configStoreSettings.get`

- Versions: v1b3
- `GET https://dataflow.googleapis.com/v1b3/{+name}`
- Gets a ConfigStoreSetting.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: —; Response: `ConfigStoreSetting`

### `dataflow.projects.locations.configStoreSettings.list`

- Versions: v1b3
- `GET https://dataflow.googleapis.com/v1b3/{+parent}/configStoreSettings`
- Lists ConfigStoreSettings.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: —; Response: `ListConfigStoreSettingsResponse`

### `dataflow.projects.locations.configStoreSettings.resolve`

- Versions: v1b3
- `POST https://dataflow.googleapis.com/v1b3/{+name}:resolve`
- Resolves effective value of a ConfigStoreSetting.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: `ResolveConfigStoreSettingRequest`; Response: `ResolveConfigStoreSettingResponse`

### `dataflow.projects.locations.flexTemplates.launch`

- Versions: v1b3
- `POST https://dataflow.googleapis.com/v1b3/projects/{projectId}/locations/{location}/flexTemplates:launch`
- Launch a job with a FlexTemplate. # IAM Permissions Requires the following IAM permission(s) on the resource: - `dataflow.jobs.create` - `resourcemanager.projects.get` - `iam.serviceAccounts.actAs` - `storage.buckets.get` - `storage.buckets.create` (Required if the default staging bucket must be created)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: `LaunchFlexTemplateRequest`; Response: `LaunchFlexTemplateResponse`

### `dataflow.projects.locations.jobs.create`

- Versions: v1b3
- `POST https://dataflow.googleapis.com/v1b3/projects/{projectId}/locations/{location}/jobs`
- Creates a Dataflow job. To create a job, we recommend using `projects.locations.jobs.create` with a regional endpoint (https://cloud.google.com/dataflow/docs/concepts/regional-endpoints). Using `projects.jobs.create` is not recommended, as your job will always start in `us-central1`. Do not enter confidential information when you supply string values using the API. # IAM Permissions 1. Requires the `dataflow.jobs.create` permission on the project. 2. `resourcemanager.projects.get` (Specifically required for regional endpoints to resolve regional resource metadata)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: `Job`; Response: `Job`

### `dataflow.projects.locations.jobs.debug.getConfig`

- Versions: v1b3
- `POST https://dataflow.googleapis.com/v1b3/projects/{projectId}/locations/{location}/jobs/{jobId}/debug/getConfig`
- Get encoded debug configuration for component. Not cacheable.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: `GetDebugConfigRequest`; Response: `GetDebugConfigResponse`

### `dataflow.projects.locations.jobs.debug.getWorkerStacktraces`

- Versions: v1b3
- `POST https://dataflow.googleapis.com/v1b3/projects/{projectId}/locations/{location}/jobs/{jobId}/debug/getWorkerStacktraces`
- Get worker stacktraces from debug capture.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: `GetWorkerStacktracesRequest`; Response: `GetWorkerStacktracesResponse`

### `dataflow.projects.locations.jobs.debug.sendCapture`

- Versions: v1b3
- `POST https://dataflow.googleapis.com/v1b3/projects/{projectId}/locations/{location}/jobs/{jobId}/debug/sendCapture`
- Send encoded debug capture data for component.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: `SendDebugCaptureRequest`; Response: `SendDebugCaptureResponse`

### `dataflow.projects.locations.jobs.get`

- Versions: v1b3
- `GET https://dataflow.googleapis.com/v1b3/projects/{projectId}/locations/{location}/jobs/{jobId}`
- Gets the state of the specified Cloud Dataflow job. To get the state of a job, we recommend using `projects.locations.jobs.get` with a regional endpoint (https://cloud.google.com/dataflow/docs/concepts/regional-endpoints). Using `projects.jobs.get` is not recommended, as you can only get the state of jobs that are running in `us-central1`. # IAM Permissions Requires the `dataflow.jobs.get` permission on the job.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: —; Response: `Job`

### `dataflow.projects.locations.jobs.getExecutionDetails`

- Versions: v1b3
- `GET https://dataflow.googleapis.com/v1b3/projects/{projectId}/locations/{location}/jobs/{jobId}/executionDetails`
- Request detailed information about the execution status of the job. EXPERIMENTAL. This API is subject to change or removal without notice. # IAM Permissions Requires the `dataflow.metrics.get` permission on the job.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: —; Response: `JobExecutionDetails`

### `dataflow.projects.locations.jobs.getMetrics`

- Versions: v1b3
- `GET https://dataflow.googleapis.com/v1b3/projects/{projectId}/locations/{location}/jobs/{jobId}/metrics`
- Request the job status. To request the status of a job, we recommend using `projects.locations.jobs.getMetrics` with a regional endpoint (https://cloud.google.com/dataflow/docs/concepts/regional-endpoints). Using `projects.jobs.getMetrics` is not recommended, as you can only request the status of jobs that are running in `us-central1`. # IAM Permissions Requires the `dataflow.metrics.get` permission on the job.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: —; Response: `JobMetrics`

### `dataflow.projects.locations.jobs.list`

- Versions: v1b3
- `GET https://dataflow.googleapis.com/v1b3/projects/{projectId}/locations/{location}/jobs`
- List the jobs of a project. To list the jobs of a project in a region, we recommend using `projects.locations.jobs.list` with a regional endpoint (https://cloud.google.com/dataflow/docs/concepts/regional-endpoints). To list the all jobs across all regions, use `projects.jobs.aggregated`. Using `projects.jobs.list` is not recommended, because you can only get the list of jobs that are running in `us-central1`. `projects.locations.jobs.list` and `projects.jobs.list` support filtering the list of jobs by name. Filtering by name isn't supported by `projects.jobs.aggregated`. # IAM Permissions Requires the `dataflow.jobs.list` permission on the project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: —; Response: `ListJobsResponse`

### `dataflow.projects.locations.jobs.messages.list`

- Versions: v1b3
- `GET https://dataflow.googleapis.com/v1b3/projects/{projectId}/locations/{location}/jobs/{jobId}/messages`
- Request the job status. To request the status of a job, we recommend using `projects.locations.jobs.messages.list` with a regional endpoint (https://cloud.google.com/dataflow/docs/concepts/regional-endpoints). Using `projects.jobs.messages.list` is not recommended, as you can only request the status of jobs that are running in `us-central1`. # IAM Permissions Requires the `dataflow.messages.list` permission on the job.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: —; Response: `ListJobMessagesResponse`

### `dataflow.projects.locations.jobs.snapshot`

- Versions: v1b3
- `POST https://dataflow.googleapis.com/v1b3/projects/{projectId}/locations/{location}/jobs/{jobId}:snapshot`
- Snapshot the state of a streaming job. # IAM Permissions Requires the `dataflow.jobs.snapshot` permission on the job.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: `SnapshotJobRequest`; Response: `Snapshot`

### `dataflow.projects.locations.jobs.snapshots.list`

- Versions: v1b3
- `GET https://dataflow.googleapis.com/v1b3/projects/{projectId}/locations/{location}/jobs/{jobId}/snapshots`
- Lists snapshots.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: —; Response: `ListSnapshotsResponse`

### `dataflow.projects.locations.jobs.stages.getExecutionDetails`

- Versions: v1b3
- `GET https://dataflow.googleapis.com/v1b3/projects/{projectId}/locations/{location}/jobs/{jobId}/stages/{stageId}/executionDetails`
- Request detailed information about the execution status of a stage of the job. EXPERIMENTAL. This API is subject to change or removal without notice. # IAM Permissions Requires the `dataflow.metrics.get` permission on the job.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: —; Response: `StageExecutionDetails`

### `dataflow.projects.locations.jobs.update`

- Versions: v1b3
- `PUT https://dataflow.googleapis.com/v1b3/projects/{projectId}/locations/{location}/jobs/{jobId}`
- Updates the state of an existing Cloud Dataflow job. To update the state of an existing job, we recommend using `projects.locations.jobs.update` with a regional endpoint (https://cloud.google.com/dataflow/docs/concepts/regional-endpoints). Using `projects.jobs.update` is not recommended, as you can only update the state of jobs that are running in `us-central1`. # IAM Permissions 1. Requires the `dataflow.jobs.cancel` permission to cancel a job. 2. Requires the `dataflow.jobs.updateContents` permission to update runtime parameters.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: `Job`; Response: `Job`

### `dataflow.projects.locations.jobs.workItems.lease`

- Versions: v1b3
- `POST https://dataflow.googleapis.com/v1b3/projects/{projectId}/locations/{location}/jobs/{jobId}/workItems:lease`
- Leases a dataflow WorkItem to run.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: `LeaseWorkItemRequest`; Response: `LeaseWorkItemResponse`

### `dataflow.projects.locations.jobs.workItems.reportStatus`

- Versions: v1b3
- `POST https://dataflow.googleapis.com/v1b3/projects/{projectId}/locations/{location}/jobs/{jobId}/workItems:reportStatus`
- Reports the status of dataflow WorkItems leased by a worker.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: `ReportWorkItemStatusRequest`; Response: `ReportWorkItemStatusResponse`

### `dataflow.projects.locations.snapshots.delete`

- Versions: v1b3
- `DELETE https://dataflow.googleapis.com/v1b3/projects/{projectId}/locations/{location}/snapshots/{snapshotId}`
- Deletes a snapshot.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: —; Response: `DeleteSnapshotResponse`

### `dataflow.projects.locations.snapshots.get`

- Versions: v1b3
- `GET https://dataflow.googleapis.com/v1b3/projects/{projectId}/locations/{location}/snapshots/{snapshotId}`
- Gets information about a snapshot.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: —; Response: `Snapshot`

### `dataflow.projects.locations.snapshots.list`

- Versions: v1b3
- `GET https://dataflow.googleapis.com/v1b3/projects/{projectId}/locations/{location}/snapshots`
- Lists snapshots.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: —; Response: `ListSnapshotsResponse`

### `dataflow.projects.locations.templates.create`

- Versions: v1b3
- `POST https://dataflow.googleapis.com/v1b3/projects/{projectId}/locations/{location}/templates`
- Creates a Cloud Dataflow job from a template. Do not enter confidential information when you supply string values using the API. To create a job, we recommend using `projects.locations.templates.create` with a regional endpoint (https://cloud.google.com/dataflow/docs/concepts/regional-endpoints). Using `projects.templates.create` is not recommended, because your job will always start in `us-central1`. # IAM Permissions Requires the following IAM permission(s) on the project: - `dataflow.jobs.create` - `resourcemanager.projects.get`
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: `CreateJobFromTemplateRequest`; Response: `Job`

### `dataflow.projects.locations.templates.get`

- Versions: v1b3
- `GET https://dataflow.googleapis.com/v1b3/projects/{projectId}/locations/{location}/templates:get`
- Get the template associated with a template. To get the template, we recommend using `projects.locations.templates.get` with a regional endpoint (https://cloud.google.com/dataflow/docs/concepts/regional-endpoints). Using `projects.templates.get` is not recommended, because only templates that are running in `us-central1` are retrieved. # IAM Permissions Requires the `resourcemanager.projects.get` permission on the project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: —; Response: `GetTemplateResponse`

### `dataflow.projects.locations.templates.launch`

- Versions: v1b3
- `POST https://dataflow.googleapis.com/v1b3/projects/{projectId}/locations/{location}/templates:launch`
- Launches a template. To launch a template, we recommend using `projects.locations.templates.launch` with a regional endpoint (https://cloud.google.com/dataflow/docs/concepts/regional-endpoints). Using `projects.templates.launch` is not recommended, because jobs launched from the template will always start in `us-central1`. # IAM Permissions Requires the following IAM permission(s) on the project: - `dataflow.jobs.create` - `resourcemanager.projects.get`
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: `LaunchTemplateParameters`; Response: `LaunchTemplateResponse`

### `dataflow.projects.locations.workerMessages`

- Versions: v1b3
- `POST https://dataflow.googleapis.com/v1b3/projects/{projectId}/locations/{location}/WorkerMessages`
- Send a worker_message to the service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: `SendWorkerMessagesRequest`; Response: `SendWorkerMessagesResponse`

### `dataflow.projects.snapshots.get`

- Versions: v1b3
- `GET https://dataflow.googleapis.com/v1b3/projects/{projectId}/snapshots/{snapshotId}`
- Gets information about a snapshot.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: —; Response: `Snapshot`

### `dataflow.projects.snapshots.list`

- Versions: v1b3
- `GET https://dataflow.googleapis.com/v1b3/projects/{projectId}/snapshots`
- Lists snapshots.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: —; Response: `ListSnapshotsResponse`

### `dataflow.projects.templates.create`

- Versions: v1b3
- `POST https://dataflow.googleapis.com/v1b3/projects/{projectId}/templates`
- Creates a Cloud Dataflow job from a template. Do not enter confidential information when you supply string values using the API. To create a job, we recommend using `projects.locations.templates.create` with a regional endpoint (https://cloud.google.com/dataflow/docs/concepts/regional-endpoints). Using `projects.templates.create` is not recommended, because your job will always start in `us-central1`. # IAM Permissions Requires the following IAM permission(s) on the project: - `dataflow.jobs.create` - `resourcemanager.projects.get`
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: `CreateJobFromTemplateRequest`; Response: `Job`

### `dataflow.projects.templates.get`

- Versions: v1b3
- `GET https://dataflow.googleapis.com/v1b3/projects/{projectId}/templates:get`
- Get the template associated with a template. To get the template, we recommend using `projects.locations.templates.get` with a regional endpoint (https://cloud.google.com/dataflow/docs/concepts/regional-endpoints). Using `projects.templates.get` is not recommended, because only templates that are running in `us-central1` are retrieved. # IAM Permissions Requires the `resourcemanager.projects.get` permission on the project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: —; Response: `GetTemplateResponse`

### `dataflow.projects.templates.launch`

- Versions: v1b3
- `POST https://dataflow.googleapis.com/v1b3/projects/{projectId}/templates:launch`
- Launches a template. To launch a template, we recommend using `projects.locations.templates.launch` with a regional endpoint (https://cloud.google.com/dataflow/docs/concepts/regional-endpoints). Using `projects.templates.launch` is not recommended, because jobs launched from the template will always start in `us-central1`. # IAM Permissions Requires the following IAM permission(s) on the project: - `dataflow.jobs.create` - `resourcemanager.projects.get`
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: `LaunchTemplateParameters`; Response: `LaunchTemplateResponse`

### `dataflow.projects.workerMessages`

- Versions: v1b3
- `POST https://dataflow.googleapis.com/v1b3/projects/{projectId}/WorkerMessages`
- Send a worker_message to the service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/compute`
- Request: `SendWorkerMessagesRequest`; Response: `SendWorkerMessagesResponse`

### Example request

Generated from the Discovery entry of `dataflow.folders.locations.configStoreSettings.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1b3/folders/FOLDER/locations/LOCATION/configStoreSettings/CONFIG_STORE_SETTING HTTP/1.1
Host: dataflow.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `dataflow.folders.locations.configStoreSettings.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource where this setting will be created. Format for this method (from its `flatPath`): `folders/{foldersId}/locations/{locationsId}`. |
| `configStoreSettingId` | query | string | yes | Required. The ID to use for the setting. |

### `dataflow.folders.locations.configStoreSettings.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the ConfigStoreSetting to delete. Format for this method (from its `flatPath`): `folders/{foldersId}/locations/{locationsId}/configStoreSettings/{configStoreSettingsId}`. |

### `dataflow.folders.locations.configStoreSettings.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the ConfigStoreSetting to retrieve. Format for this method (from its `flatPath`): `folders/{foldersId}/locations/{locationsId}/configStoreSettings/{configStoreSettingsId}`. |

### `dataflow.folders.locations.configStoreSettings.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource whose settings are being listed. Format for this method (from its `flatPath`): `folders/{foldersId}/locations/{locationsId}`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of settings to return. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListConfigStoreSettings` call. In the REST JSON response the field is `nextPageToken` (`ListConfigStoreSettingsResponse`); pass its value as `pageToken`. |

### `dataflow.folders.locations.configStoreSettings.resolve` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the setting to resolve. Format for this method (from its `flatPath`): `folders/{foldersId}/locations/{locationsId}/configStoreSettings/{configStoreSettingsId}`. |

### `dataflow.organizations.locations.configStoreSettings.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource where this setting will be created. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}`. |
| `configStoreSettingId` | query | string | yes | Required. The ID to use for the setting. |

### `dataflow.organizations.locations.configStoreSettings.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the ConfigStoreSetting to delete. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/configStoreSettings/{configStoreSettingsId}`. |

### `dataflow.organizations.locations.configStoreSettings.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the ConfigStoreSetting to retrieve. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/configStoreSettings/{configStoreSettingsId}`. |

### `dataflow.organizations.locations.configStoreSettings.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource whose settings are being listed. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of settings to return. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListConfigStoreSettings` call. In the REST JSON response the field is `nextPageToken` (`ListConfigStoreSettingsResponse`); pass its value as `pageToken`. |

### `dataflow.organizations.locations.configStoreSettings.resolve` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the setting to resolve. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/configStoreSettings/{configStoreSettingsId}`. |

### `dataflow.projects.deleteSnapshots` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | The ID of the Cloud Platform project that the snapshot belongs to. |
| `location` | query | string | no | The location that contains this snapshot. |
| `snapshotId` | query | string | no | The ID of the snapshot. |

### `dataflow.projects.jobs.aggregated` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | The project which owns the jobs. |
| `createTimeRange.endTime` | query | string (google-datetime) | no | Optional. Exclusive end of the interval. If specified, a Timestamp matching this interval will have to be before the end. |
| `createTimeRange.startTime` | query | string (google-datetime) | no | Optional. Inclusive start of the interval. If specified, a Timestamp matching this interval will have to be the same or after the start. |
| `filter` | query | string enum | no | The kind of filter to use. Values: `UNKNOWN`, `ALL`, `TERMINATED`, `ACTIVE`. |
| `filterExpression` | query | string | no | Optional. Restricts the results to jobs that match this AIP-160 (https://google.aip.dev/160) filter expression. The expression is ANDed with `filter` and the time ranges, and is limited to 4 KiB and 32 levels of nesting. Not yet implemented: the service currently ignores this field and returns unfiltered results. Support will be added in a future release. Supported fields are `name`, `id`, `location`, `job_metadata.sdk_version.version`, `type`, `current_state`, `create_time` and `current_state_time`: \* String fields support `=` and `!=`, where `*` in the value matches any sequence of characters, and `:`, which matches the same way but ignores ASCII case. `field:*` matches any non-empty value. \* `type` and `current_state` support `=`, `!=` and `:` with enum value names, e.g. `current_state = JOB_STATE_RUNNING`. \* Timestamp fields support `=`, `!=`, `<`, `<=`, `>` and `>=` with RFC 3339 values, e.g. `create_time >= "2026-10-01T00:00:00Z"`. A job without the timestamp doesn't match any comparison on it. Restrictions can be combined with `AND`, `OR`, `NOT` (or its equivalent, `-`) and parentheses; `AND` and `OR` can't be mixed without parentheses. For example: `name:"wordcount-*" AND -type = JOB_TYPE_STREAMING AND (current_state = JOB_STATE_FAILED OR current_state = JOB_STATE_CANCELLED)`. |
| `location` | query | string | no | The regional endpoint (https://cloud.google.com/dataflow/docs/concepts/regional-endpoints) that contains this job. |
| `name` | query | string | no | Optional. The job name. |
| `pageSize` | query | integer (int32) | no | If there are many jobs, limit response to at most this many. The actual number of jobs returned will be the lesser of max_responses and an unspecified server-defined limit. |
| `pageToken` | query | string | no | Set this to the 'next_page_token' field of a previous response to request additional results in a long list. In the REST JSON response the field is `nextPageToken` (`ListJobsResponse`); pass its value as `pageToken`. |
| `regionalFanoutRequested` | query | boolean | no | Optional. |
| `terminationTimeRange.endTime` | query | string (google-datetime) | no | Optional. Exclusive end of the interval. If specified, a Timestamp matching this interval will have to be before the end. |
| `terminationTimeRange.startTime` | query | string (google-datetime) | no | Optional. Inclusive start of the interval. If specified, a Timestamp matching this interval will have to be the same or after the start. |
| `view` | query | string enum | no | Deprecated. `ListJobs` always returns summaries now. Use `GetJob` for other `JobView`s. Values: `JOB_VIEW_UNKNOWN`, `JOB_VIEW_SUMMARY`, `JOB_VIEW_ALL`, `JOB_VIEW_DESCRIPTION`. |

### `dataflow.projects.jobs.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | The ID of the Cloud Platform project that the job belongs to. |
| `location` | query | string | no | The regional endpoint (https://cloud.google.com/dataflow/docs/concepts/regional-endpoints) that contains this job. |
| `replaceJobId` | query | string | no | Deprecated. This field is now in the Job message. |
| `view` | query | string enum | no | The level of information requested in response. Values: `JOB_VIEW_UNKNOWN`, `JOB_VIEW_SUMMARY`, `JOB_VIEW_ALL`, `JOB_VIEW_DESCRIPTION`. |

### `dataflow.projects.jobs.debug.getConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | The project id. |
| `jobId` | path | string | yes | The job id. |

### `dataflow.projects.jobs.debug.sendCapture` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | The project id. |
| `jobId` | path | string | yes | The job id. |

### `dataflow.projects.jobs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | The ID of the Cloud Platform project that the job belongs to. |
| `jobId` | path | string | yes | The job ID. |
| `location` | query | string | no | The regional endpoint (https://cloud.google.com/dataflow/docs/concepts/regional-endpoints) that contains this job. |
| `view` | query | string enum | no | The level of information requested in response. Values: `JOB_VIEW_UNKNOWN`, `JOB_VIEW_SUMMARY`, `JOB_VIEW_ALL`, `JOB_VIEW_DESCRIPTION`. |

### `dataflow.projects.jobs.getMetrics` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | A project id. |
| `jobId` | path | string | yes | The job to get metrics for. |
| `location` | query | string | no | The regional endpoint (https://cloud.google.com/dataflow/docs/concepts/regional-endpoints) that contains the job specified by job_id. |
| `startTime` | query | string (google-datetime) | no | Return only metric data that has changed since this time. Default is to return all information about all metrics for the job. |

### `dataflow.projects.jobs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | The project which owns the jobs. |
| `createTimeRange.endTime` | query | string (google-datetime) | no | Optional. Exclusive end of the interval. If specified, a Timestamp matching this interval will have to be before the end. |
| `createTimeRange.startTime` | query | string (google-datetime) | no | Optional. Inclusive start of the interval. If specified, a Timestamp matching this interval will have to be the same or after the start. |
| `filter` | query | string enum | no | The kind of filter to use. Values: `UNKNOWN`, `ALL`, `TERMINATED`, `ACTIVE`. |
| `filterExpression` | query | string | no | Optional. Restricts the results to jobs that match this AIP-160 (https://google.aip.dev/160) filter expression. The expression is ANDed with `filter` and the time ranges, and is limited to 4 KiB and 32 levels of nesting. Not yet implemented: the service currently ignores this field and returns unfiltered results. Support will be added in a future release. Supported fields are `name`, `id`, `location`, `job_metadata.sdk_version.version`, `type`, `current_state`, `create_time` and `current_state_time`: \* String fields support `=` and `!=`, where `*` in the value matches any sequence of characters, and `:`, which matches the same way but ignores ASCII case. `field:*` matches any non-empty value. \* `type` and `current_state` support `=`, `!=` and `:` with enum value names, e.g. `current_state = JOB_STATE_RUNNING`. \* Timestamp fields support `=`, `!=`, `<`, `<=`, `>` and `>=` with RFC 3339 values, e.g. `create_time >= "2026-10-01T00:00:00Z"`. A job without the timestamp doesn't match any comparison on it. Restrictions can be combined with `AND`, `OR`, `NOT` (or its equivalent, `-`) and parentheses; `AND` and `OR` can't be mixed without parentheses. For example: `name:"wordcount-*" AND -type = JOB_TYPE_STREAMING AND (current_state = JOB_STATE_FAILED OR current_state = JOB_STATE_CANCELLED)`. |
| `location` | query | string | no | The regional endpoint (https://cloud.google.com/dataflow/docs/concepts/regional-endpoints) that contains this job. |
| `name` | query | string | no | Optional. The job name. |
| `pageSize` | query | integer (int32) | no | If there are many jobs, limit response to at most this many. The actual number of jobs returned will be the lesser of max_responses and an unspecified server-defined limit. |
| `pageToken` | query | string | no | Set this to the 'next_page_token' field of a previous response to request additional results in a long list. In the REST JSON response the field is `nextPageToken` (`ListJobsResponse`); pass its value as `pageToken`. |
| `regionalFanoutRequested` | query | boolean | no | Optional. |
| `terminationTimeRange.endTime` | query | string (google-datetime) | no | Optional. Exclusive end of the interval. If specified, a Timestamp matching this interval will have to be before the end. |
| `terminationTimeRange.startTime` | query | string (google-datetime) | no | Optional. Inclusive start of the interval. If specified, a Timestamp matching this interval will have to be the same or after the start. |
| `view` | query | string enum | no | Deprecated. `ListJobs` always returns summaries now. Use `GetJob` for other `JobView`s. Values: `JOB_VIEW_UNKNOWN`, `JOB_VIEW_SUMMARY`, `JOB_VIEW_ALL`, `JOB_VIEW_DESCRIPTION`. |

### `dataflow.projects.jobs.messages.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | A project id. |
| `jobId` | path | string | yes | The job to get messages about. |
| `endTime` | query | string (google-datetime) | no | Return only messages with timestamps < end_time. The default is now (i.e. return up to the latest messages available). |
| `location` | query | string | no | The regional endpoint (https://cloud.google.com/dataflow/docs/concepts/regional-endpoints) that contains the job specified by job_id. |
| `minimumImportance` | query | string enum | no | Filter to only get messages with importance >= level Values: `JOB_MESSAGE_IMPORTANCE_UNKNOWN`, `JOB_MESSAGE_DEBUG`, `JOB_MESSAGE_DETAILED`, `JOB_MESSAGE_BASIC`, `JOB_MESSAGE_WARNING`, `JOB_MESSAGE_ERROR`. |
| `pageSize` | query | integer (int32) | no | If specified, determines the maximum number of messages to return. If unspecified, the service may choose an appropriate default, or may return an arbitrarily large number of results. |
| `pageToken` | query | string | no | If supplied, this should be the value of next_page_token returned by an earlier call. This will cause the next page of results to be returned. In the REST JSON response the field is `nextPageToken` (`ListJobMessagesResponse`); pass its value as `pageToken`. |
| `startTime` | query | string (google-datetime) | no | If specified, return only messages with timestamps >= start_time. The default is the job creation time (i.e. beginning of messages). |

### `dataflow.projects.jobs.snapshot` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | The project which owns the job to be snapshotted. |
| `jobId` | path | string | yes | The job to be snapshotted. |

### `dataflow.projects.jobs.update` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | The ID of the Cloud Platform project that the job belongs to. |
| `jobId` | path | string | yes | The job ID. |
| `location` | query | string | no | The regional endpoint (https://cloud.google.com/dataflow/docs/concepts/regional-endpoints) that contains this job. |
| `updateMask` | query | string (google-fieldmask) | no | The list of fields to update relative to Job. If empty, only RequestedJobState will be considered for update. If the FieldMask is not empty and RequestedJobState is none/empty, The fields specified in the update mask will be the only ones considered for update. If both RequestedJobState and update_mask are specified, an error will be returned as we cannot update both state and mask. |

### `dataflow.projects.jobs.workItems.lease` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | Identifies the project this worker belongs to. |
| `jobId` | path | string | yes | Identifies the workflow job this worker belongs to. |

### `dataflow.projects.jobs.workItems.reportStatus` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | The project which owns the WorkItem's job. |
| `jobId` | path | string | yes | The job which the WorkItem is part of. |

### `dataflow.projects.locations.configStoreSettings.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource where this setting will be created. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `configStoreSettingId` | query | string | yes | Required. The ID to use for the setting. |

### `dataflow.projects.locations.configStoreSettings.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the ConfigStoreSetting to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/configStoreSettings/{configStoreSettingsId}`. |

### `dataflow.projects.locations.configStoreSettings.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the ConfigStoreSetting to retrieve. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/configStoreSettings/{configStoreSettingsId}`. |

### `dataflow.projects.locations.configStoreSettings.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource whose settings are being listed. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of settings to return. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListConfigStoreSettings` call. In the REST JSON response the field is `nextPageToken` (`ListConfigStoreSettingsResponse`); pass its value as `pageToken`. |

### `dataflow.projects.locations.configStoreSettings.resolve` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the setting to resolve. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/configStoreSettings/{configStoreSettingsId}`. |

### `dataflow.projects.locations.flexTemplates.launch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | Required. The ID of the Cloud Platform project that the job belongs to. |
| `location` | path | string | yes | Required. The regional endpoint (https://cloud.google.com/dataflow/docs/concepts/regional-endpoints) to which to direct the request. E.g., us-central1, us-west1. |

### `dataflow.projects.locations.jobs.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | The ID of the Cloud Platform project that the job belongs to. |
| `location` | path | string | yes | The regional endpoint (https://cloud.google.com/dataflow/docs/concepts/regional-endpoints) that contains this job. |
| `replaceJobId` | query | string | no | Deprecated. This field is now in the Job message. |
| `view` | query | string enum | no | The level of information requested in response. Values: `JOB_VIEW_UNKNOWN`, `JOB_VIEW_SUMMARY`, `JOB_VIEW_ALL`, `JOB_VIEW_DESCRIPTION`. |

### `dataflow.projects.locations.jobs.debug.getConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | The project id. |
| `location` | path | string | yes | The regional endpoint (https://cloud.google.com/dataflow/docs/concepts/regional-endpoints) that contains the job specified by job_id. |
| `jobId` | path | string | yes | The job id. |

### `dataflow.projects.locations.jobs.debug.getWorkerStacktraces` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | The project id. |
| `location` | path | string | yes | The regional endpoint (https://cloud.google.com/dataflow/docs/concepts/regional-endpoints) that contains the job specified by job_id. |
| `jobId` | path | string | yes | The job for which to get stacktraces. |

### `dataflow.projects.locations.jobs.debug.sendCapture` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | The project id. |
| `location` | path | string | yes | The regional endpoint (https://cloud.google.com/dataflow/docs/concepts/regional-endpoints) that contains the job specified by job_id. |
| `jobId` | path | string | yes | The job id. |

### `dataflow.projects.locations.jobs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | The ID of the Cloud Platform project that the job belongs to. |
| `location` | path | string | yes | The regional endpoint (https://cloud.google.com/dataflow/docs/concepts/regional-endpoints) that contains this job. |
| `jobId` | path | string | yes | The job ID. |
| `view` | query | string enum | no | The level of information requested in response. Values: `JOB_VIEW_UNKNOWN`, `JOB_VIEW_SUMMARY`, `JOB_VIEW_ALL`, `JOB_VIEW_DESCRIPTION`. |

### `dataflow.projects.locations.jobs.getExecutionDetails` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | A project id. |
| `location` | path | string | yes | The regional endpoint (https://cloud.google.com/dataflow/docs/concepts/regional-endpoints) that contains the job specified by job_id. |
| `jobId` | path | string | yes | The job to get execution details for. |
| `pageSize` | query | integer (int32) | no | If specified, determines the maximum number of stages to return. If unspecified, the service may choose an appropriate default, or may return an arbitrarily large number of results. |
| `pageToken` | query | string | no | If supplied, this should be the value of next_page_token returned by an earlier call. This will cause the next page of results to be returned. In the REST JSON response the field is `nextPageToken` (`JobExecutionDetails`); pass its value as `pageToken`. |

### `dataflow.projects.locations.jobs.getMetrics` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | A project id. |
| `location` | path | string | yes | The regional endpoint (https://cloud.google.com/dataflow/docs/concepts/regional-endpoints) that contains the job specified by job_id. |
| `jobId` | path | string | yes | The job to get metrics for. |
| `startTime` | query | string (google-datetime) | no | Return only metric data that has changed since this time. Default is to return all information about all metrics for the job. |

### `dataflow.projects.locations.jobs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | The project which owns the jobs. |
| `location` | path | string | yes | The regional endpoint (https://cloud.google.com/dataflow/docs/concepts/regional-endpoints) that contains this job. |
| `createTimeRange.endTime` | query | string (google-datetime) | no | Optional. Exclusive end of the interval. If specified, a Timestamp matching this interval will have to be before the end. |
| `createTimeRange.startTime` | query | string (google-datetime) | no | Optional. Inclusive start of the interval. If specified, a Timestamp matching this interval will have to be the same or after the start. |
| `filter` | query | string enum | no | The kind of filter to use. Values: `UNKNOWN`, `ALL`, `TERMINATED`, `ACTIVE`. |
| `filterExpression` | query | string | no | Optional. Restricts the results to jobs that match this AIP-160 (https://google.aip.dev/160) filter expression. The expression is ANDed with `filter` and the time ranges, and is limited to 4 KiB and 32 levels of nesting. Not yet implemented: the service currently ignores this field and returns unfiltered results. Support will be added in a future release. Supported fields are `name`, `id`, `location`, `job_metadata.sdk_version.version`, `type`, `current_state`, `create_time` and `current_state_time`: \* String fields support `=` and `!=`, where `*` in the value matches any sequence of characters, and `:`, which matches the same way but ignores ASCII case. `field:*` matches any non-empty value. \* `type` and `current_state` support `=`, `!=` and `:` with enum value names, e.g. `current_state = JOB_STATE_RUNNING`. \* Timestamp fields support `=`, `!=`, `<`, `<=`, `>` and `>=` with RFC 3339 values, e.g. `create_time >= "2026-10-01T00:00:00Z"`. A job without the timestamp doesn't match any comparison on it. Restrictions can be combined with `AND`, `OR`, `NOT` (or its equivalent, `-`) and parentheses; `AND` and `OR` can't be mixed without parentheses. For example: `name:"wordcount-*" AND -type = JOB_TYPE_STREAMING AND (current_state = JOB_STATE_FAILED OR current_state = JOB_STATE_CANCELLED)`. |
| `name` | query | string | no | Optional. The job name. |
| `pageSize` | query | integer (int32) | no | If there are many jobs, limit response to at most this many. The actual number of jobs returned will be the lesser of max_responses and an unspecified server-defined limit. |
| `pageToken` | query | string | no | Set this to the 'next_page_token' field of a previous response to request additional results in a long list. In the REST JSON response the field is `nextPageToken` (`ListJobsResponse`); pass its value as `pageToken`. |
| `regionalFanoutRequested` | query | boolean | no | Optional. |
| `terminationTimeRange.endTime` | query | string (google-datetime) | no | Optional. Exclusive end of the interval. If specified, a Timestamp matching this interval will have to be before the end. |
| `terminationTimeRange.startTime` | query | string (google-datetime) | no | Optional. Inclusive start of the interval. If specified, a Timestamp matching this interval will have to be the same or after the start. |
| `view` | query | string enum | no | Deprecated. `ListJobs` always returns summaries now. Use `GetJob` for other `JobView`s. Values: `JOB_VIEW_UNKNOWN`, `JOB_VIEW_SUMMARY`, `JOB_VIEW_ALL`, `JOB_VIEW_DESCRIPTION`. |

### `dataflow.projects.locations.jobs.messages.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | A project id. |
| `location` | path | string | yes | The regional endpoint (https://cloud.google.com/dataflow/docs/concepts/regional-endpoints) that contains the job specified by job_id. |
| `jobId` | path | string | yes | The job to get messages about. |
| `endTime` | query | string (google-datetime) | no | Return only messages with timestamps < end_time. The default is now (i.e. return up to the latest messages available). |
| `minimumImportance` | query | string enum | no | Filter to only get messages with importance >= level Values: `JOB_MESSAGE_IMPORTANCE_UNKNOWN`, `JOB_MESSAGE_DEBUG`, `JOB_MESSAGE_DETAILED`, `JOB_MESSAGE_BASIC`, `JOB_MESSAGE_WARNING`, `JOB_MESSAGE_ERROR`. |
| `pageSize` | query | integer (int32) | no | If specified, determines the maximum number of messages to return. If unspecified, the service may choose an appropriate default, or may return an arbitrarily large number of results. |
| `pageToken` | query | string | no | If supplied, this should be the value of next_page_token returned by an earlier call. This will cause the next page of results to be returned. In the REST JSON response the field is `nextPageToken` (`ListJobMessagesResponse`); pass its value as `pageToken`. |
| `startTime` | query | string (google-datetime) | no | If specified, return only messages with timestamps >= start_time. The default is the job creation time (i.e. beginning of messages). |

### `dataflow.projects.locations.jobs.snapshot` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | The project which owns the job to be snapshotted. |
| `location` | path | string | yes | The location that contains this job. |
| `jobId` | path | string | yes | The job to be snapshotted. |

### `dataflow.projects.locations.jobs.snapshots.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | The project ID to list snapshots for. |
| `location` | path | string | yes | The location to list snapshots in. |
| `jobId` | path | string | yes | If specified, list snapshots created from this job. |

### `dataflow.projects.locations.jobs.stages.getExecutionDetails` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | A project id. |
| `location` | path | string | yes | The regional endpoint (https://cloud.google.com/dataflow/docs/concepts/regional-endpoints) that contains the job specified by job_id. |
| `jobId` | path | string | yes | The job to get execution details for. |
| `stageId` | path | string | yes | The stage for which to fetch information. |
| `endTime` | query | string (google-datetime) | no | Upper time bound of work items to include, by start time. |
| `pageSize` | query | integer (int32) | no | If specified, determines the maximum number of work items to return. If unspecified, the service may choose an appropriate default, or may return an arbitrarily large number of results. |
| `pageToken` | query | string | no | If supplied, this should be the value of next_page_token returned by an earlier call. This will cause the next page of results to be returned. In the REST JSON response the field is `nextPageToken` (`StageExecutionDetails`); pass its value as `pageToken`. |
| `startTime` | query | string (google-datetime) | no | Lower time bound of work items to include, by start time. |

### `dataflow.projects.locations.jobs.update` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | The ID of the Cloud Platform project that the job belongs to. |
| `location` | path | string | yes | The regional endpoint (https://cloud.google.com/dataflow/docs/concepts/regional-endpoints) that contains this job. |
| `jobId` | path | string | yes | The job ID. |
| `updateMask` | query | string (google-fieldmask) | no | The list of fields to update relative to Job. If empty, only RequestedJobState will be considered for update. If the FieldMask is not empty and RequestedJobState is none/empty, The fields specified in the update mask will be the only ones considered for update. If both RequestedJobState and update_mask are specified, an error will be returned as we cannot update both state and mask. |

### `dataflow.projects.locations.jobs.workItems.lease` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | Identifies the project this worker belongs to. |
| `location` | path | string | yes | The regional endpoint (https://cloud.google.com/dataflow/docs/concepts/regional-endpoints) that contains the WorkItem's job. |
| `jobId` | path | string | yes | Identifies the workflow job this worker belongs to. |

### `dataflow.projects.locations.jobs.workItems.reportStatus` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | The project which owns the WorkItem's job. |
| `location` | path | string | yes | The regional endpoint (https://cloud.google.com/dataflow/docs/concepts/regional-endpoints) that contains the WorkItem's job. |
| `jobId` | path | string | yes | The job which the WorkItem is part of. |

### `dataflow.projects.locations.snapshots.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | The ID of the Cloud Platform project that the snapshot belongs to. |
| `location` | path | string | yes | The location that contains this snapshot. |
| `snapshotId` | path | string | yes | The ID of the snapshot. |

### `dataflow.projects.locations.snapshots.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | The ID of the Cloud Platform project that the snapshot belongs to. |
| `location` | path | string | yes | The location that contains this snapshot. |
| `snapshotId` | path | string | yes | The ID of the snapshot. |

### `dataflow.projects.locations.snapshots.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | The project ID to list snapshots for. |
| `location` | path | string | yes | The location to list snapshots in. |
| `jobId` | query | string | no | If specified, list snapshots created from this job. |

### `dataflow.projects.locations.templates.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | Required. The ID of the Cloud Platform project that the job belongs to. |
| `location` | path | string | yes | The regional endpoint (https://cloud.google.com/dataflow/docs/concepts/regional-endpoints) to which to direct the request. |

### `dataflow.projects.locations.templates.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | Required. The ID of the Cloud Platform project that the job belongs to. |
| `location` | path | string | yes | The regional endpoint (https://cloud.google.com/dataflow/docs/concepts/regional-endpoints) to which to direct the request. |
| `gcsPath` | query | string | yes | Required. A Cloud Storage path to the template from which to create the job. Must be valid Cloud Storage URL, beginning with 'gs://'. |
| `view` | query | string enum | no | The view to retrieve. Defaults to METADATA_ONLY. Values: `METADATA_ONLY`. |

### `dataflow.projects.locations.templates.launch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | Required. The ID of the Cloud Platform project that the job belongs to. |
| `location` | path | string | yes | The regional endpoint (https://cloud.google.com/dataflow/docs/concepts/regional-endpoints) to which to direct the request. |
| `dynamicTemplate.gcsPath` | query | string | no | Path to the dynamic template specification file on Cloud Storage. The file must be a JSON serialized `DynamicTemplateFileSpec` object. |
| `dynamicTemplate.stagingLocation` | query | string | no | Cloud Storage path for staging dependencies. Must be a valid Cloud Storage URL, beginning with `gs://`. |
| `gcsPath` | query | string | no | A Cloud Storage path to the template to use to create the job. Must be valid Cloud Storage URL, beginning with `gs://`. |
| `validateOnly` | query | boolean | no | If true, the request is validated but not actually executed. Defaults to false. |

### `dataflow.projects.locations.workerMessages` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | The project to send the WorkerMessages to. |
| `location` | path | string | yes | The regional endpoint (https://cloud.google.com/dataflow/docs/concepts/regional-endpoints) that contains the job. |

### `dataflow.projects.snapshots.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | The ID of the Cloud Platform project that the snapshot belongs to. |
| `snapshotId` | path | string | yes | The ID of the snapshot. |
| `location` | query | string | no | The location that contains this snapshot. |

### `dataflow.projects.snapshots.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | The project ID to list snapshots for. |
| `jobId` | query | string | no | If specified, list snapshots created from this job. |
| `location` | query | string | no | The location to list snapshots in. |

### `dataflow.projects.templates.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | Required. The ID of the Cloud Platform project that the job belongs to. |

### `dataflow.projects.templates.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | Required. The ID of the Cloud Platform project that the job belongs to. |
| `gcsPath` | query | string | yes | Required. A Cloud Storage path to the template from which to create the job. Must be valid Cloud Storage URL, beginning with 'gs://'. |
| `location` | query | string | no | The regional endpoint (https://cloud.google.com/dataflow/docs/concepts/regional-endpoints) to which to direct the request. |
| `view` | query | string enum | no | The view to retrieve. Defaults to METADATA_ONLY. Values: `METADATA_ONLY`. |

### `dataflow.projects.templates.launch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | Required. The ID of the Cloud Platform project that the job belongs to. |
| `dynamicTemplate.gcsPath` | query | string | no | Path to the dynamic template specification file on Cloud Storage. The file must be a JSON serialized `DynamicTemplateFileSpec` object. |
| `dynamicTemplate.stagingLocation` | query | string | no | Cloud Storage path for staging dependencies. Must be a valid Cloud Storage URL, beginning with `gs://`. |
| `gcsPath` | query | string | no | A Cloud Storage path to the template to use to create the job. Must be valid Cloud Storage URL, beginning with `gs://`. |
| `location` | query | string | no | The regional endpoint (https://cloud.google.com/dataflow/docs/concepts/regional-endpoints) to which to direct the request. |
| `validateOnly` | query | boolean | no | If true, the request is validated but not actually executed. Defaults to false. |

### `dataflow.projects.workerMessages` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `projectId` | path | string | yes | The project to send the WorkerMessages to. |

## Notes

- Generated from the Discovery document(s) v1b3 of `dataflow` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/dataflow.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1b3 (revision 20261116) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/dataflow.v1b3.json). Resources on this page: folders, organizations, projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/dataflow/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Regional endpoints: the Discovery document (`dataflow` v1b3, revision 20261116) also lists 47 endpoints of the form `https://dataflow.LOCATION.rep.googleapis.com/` (Regional Endpoint), for LOCATION in `africa-south1`, `asia-east1`, `asia-east2`, `asia-northeast1`, `asia-northeast2`, `asia-northeast3`, `asia-south1`, `asia-south2`, `asia-southeast1`, `asia-southeast2`, `asia-southeast3`, `australia-southeast1`, `australia-southeast2`, `europe-central2`, `europe-north1`, `europe-north2`, `europe-southwest1`, `europe-west1`, `europe-west10`, `europe-west12`, `europe-west2`, `europe-west3`, `europe-west4`, `europe-west6`, `europe-west8`, `europe-west9`, `me-central1`, `me-central2`, `me-west1`, `northamerica-northeast1`, `northamerica-northeast2`, `northamerica-south1`, `southamerica-east1`, `southamerica-west1`, `us-central1`, `us-central2`, `us-central6`, `us-east1`, `us-east4`, `us-east5`, `us-east7`, `us-south1`, `us-west1`, `us-west2`, `us-west3`, `us-west4`, `us-west8`. The method URLs above use the global host `https://dataflow.googleapis.com/`; to send a request through one of these endpoints, replace the host with the endpoint for the resource's location (for example `https://dataflow.africa-south1.rep.googleapis.com/`) and keep the path.
- Source: https://dataflow.googleapis.com/$discovery/rest?version=v1b3 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
