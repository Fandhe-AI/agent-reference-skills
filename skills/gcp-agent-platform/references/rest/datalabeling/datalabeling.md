---
source: https://datalabeling.googleapis.com/$discovery/rest?version=v1beta1
---

# Data Labeling API REST API (datalabeling)

## Signature / Usage

Base URL: `https://datalabeling.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1beta1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `datalabeling.projects.annotationSpecSets.create`

- Versions: v1beta1
- `POST https://datalabeling.googleapis.com/v1beta1/{+parent}/annotationSpecSets`
- Creates an annotation spec set by providing a set of labels.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudDatalabelingV1beta1CreateAnnotationSpecSetRequest`; Response: `GoogleCloudDatalabelingV1beta1AnnotationSpecSet`

### `datalabeling.projects.annotationSpecSets.delete`

- Versions: v1beta1
- `DELETE https://datalabeling.googleapis.com/v1beta1/{+name}`
- Deletes an annotation spec set by resource name.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `datalabeling.projects.annotationSpecSets.get`

- Versions: v1beta1
- `GET https://datalabeling.googleapis.com/v1beta1/{+name}`
- Gets an annotation spec set by resource name.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudDatalabelingV1beta1AnnotationSpecSet`

### `datalabeling.projects.annotationSpecSets.list`

- Versions: v1beta1
- `GET https://datalabeling.googleapis.com/v1beta1/{+parent}/annotationSpecSets`
- Lists annotation spec sets for a project. Pagination is supported.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudDatalabelingV1beta1ListAnnotationSpecSetsResponse`

### `datalabeling.projects.datasets.annotatedDatasets.dataItems.get`

- Versions: v1beta1
- `GET https://datalabeling.googleapis.com/v1beta1/{+name}`
- Gets a data item in a dataset by resource name. This API can be called after data are imported into dataset.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudDatalabelingV1beta1DataItem`

### `datalabeling.projects.datasets.annotatedDatasets.dataItems.list`

- Versions: v1beta1
- `GET https://datalabeling.googleapis.com/v1beta1/{+parent}/dataItems`
- Lists data items in a dataset. This API can be called after data are imported into dataset. Pagination is supported.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudDatalabelingV1beta1ListDataItemsResponse`

### `datalabeling.projects.datasets.annotatedDatasets.delete`

- Versions: v1beta1
- `DELETE https://datalabeling.googleapis.com/v1beta1/{+name}`
- Deletes an annotated dataset by resource name.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `datalabeling.projects.datasets.annotatedDatasets.examples.get`

- Versions: v1beta1
- `GET https://datalabeling.googleapis.com/v1beta1/{+name}`
- Gets an example by resource name, including both data and annotation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudDatalabelingV1beta1Example`

### `datalabeling.projects.datasets.annotatedDatasets.examples.list`

- Versions: v1beta1
- `GET https://datalabeling.googleapis.com/v1beta1/{+parent}/examples`
- Lists examples in an annotated dataset. Pagination is supported.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudDatalabelingV1beta1ListExamplesResponse`

### `datalabeling.projects.datasets.annotatedDatasets.feedbackThreads.delete`

- Versions: v1beta1
- `DELETE https://datalabeling.googleapis.com/v1beta1/{+name}`
- Delete a FeedbackThread.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `datalabeling.projects.datasets.annotatedDatasets.feedbackThreads.feedbackMessages.create`

- Versions: v1beta1
- `POST https://datalabeling.googleapis.com/v1beta1/{+parent}/feedbackMessages`
- Create a FeedbackMessage object.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudDatalabelingV1beta1FeedbackMessage`; Response: `GoogleLongrunningOperation`

### `datalabeling.projects.datasets.annotatedDatasets.feedbackThreads.feedbackMessages.delete`

- Versions: v1beta1
- `DELETE https://datalabeling.googleapis.com/v1beta1/{+name}`
- Delete a FeedbackMessage.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `datalabeling.projects.datasets.annotatedDatasets.feedbackThreads.feedbackMessages.get`

- Versions: v1beta1
- `GET https://datalabeling.googleapis.com/v1beta1/{+name}`
- Get a FeedbackMessage object.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudDatalabelingV1beta1FeedbackMessage`

### `datalabeling.projects.datasets.annotatedDatasets.feedbackThreads.feedbackMessages.list`

- Versions: v1beta1
- `GET https://datalabeling.googleapis.com/v1beta1/{+parent}/feedbackMessages`
- List FeedbackMessages with pagination.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudDatalabelingV1beta1ListFeedbackMessagesResponse`

### `datalabeling.projects.datasets.annotatedDatasets.feedbackThreads.get`

- Versions: v1beta1
- `GET https://datalabeling.googleapis.com/v1beta1/{+name}`
- Get a FeedbackThread object.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudDatalabelingV1beta1FeedbackThread`

### `datalabeling.projects.datasets.annotatedDatasets.feedbackThreads.list`

- Versions: v1beta1
- `GET https://datalabeling.googleapis.com/v1beta1/{+parent}/feedbackThreads`
- List FeedbackThreads with pagination.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudDatalabelingV1beta1ListFeedbackThreadsResponse`

### `datalabeling.projects.datasets.annotatedDatasets.get`

- Versions: v1beta1
- `GET https://datalabeling.googleapis.com/v1beta1/{+name}`
- Gets an annotated dataset by resource name.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudDatalabelingV1beta1AnnotatedDataset`

### `datalabeling.projects.datasets.annotatedDatasets.list`

- Versions: v1beta1
- `GET https://datalabeling.googleapis.com/v1beta1/{+parent}/annotatedDatasets`
- Lists annotated datasets for a dataset. Pagination is supported.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudDatalabelingV1beta1ListAnnotatedDatasetsResponse`

### `datalabeling.projects.datasets.create`

- Versions: v1beta1
- `POST https://datalabeling.googleapis.com/v1beta1/{+parent}/datasets`
- Creates dataset. If success return a Dataset resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudDatalabelingV1beta1CreateDatasetRequest`; Response: `GoogleCloudDatalabelingV1beta1Dataset`

### `datalabeling.projects.datasets.dataItems.get`

- Versions: v1beta1
- `GET https://datalabeling.googleapis.com/v1beta1/{+name}`
- Gets a data item in a dataset by resource name. This API can be called after data are imported into dataset.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudDatalabelingV1beta1DataItem`

### `datalabeling.projects.datasets.dataItems.list`

- Versions: v1beta1
- `GET https://datalabeling.googleapis.com/v1beta1/{+parent}/dataItems`
- Lists data items in a dataset. This API can be called after data are imported into dataset. Pagination is supported.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudDatalabelingV1beta1ListDataItemsResponse`

### `datalabeling.projects.datasets.delete`

- Versions: v1beta1
- `DELETE https://datalabeling.googleapis.com/v1beta1/{+name}`
- Deletes a dataset by resource name.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `datalabeling.projects.datasets.evaluations.exampleComparisons.search`

- Versions: v1beta1
- `POST https://datalabeling.googleapis.com/v1beta1/{+parent}/exampleComparisons:search`
- Searches example comparisons from an evaluation. The return format is a list of example comparisons that show ground truth and prediction(s) for a single input. Search by providing an evaluation ID.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudDatalabelingV1beta1SearchExampleComparisonsRequest`; Response: `GoogleCloudDatalabelingV1beta1SearchExampleComparisonsResponse`

### `datalabeling.projects.datasets.evaluations.get`

- Versions: v1beta1
- `GET https://datalabeling.googleapis.com/v1beta1/{+name}`
- Gets an evaluation by resource name (to search, use projects.evaluations.search).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudDatalabelingV1beta1Evaluation`

### `datalabeling.projects.datasets.exportData`

- Versions: v1beta1
- `POST https://datalabeling.googleapis.com/v1beta1/{+name}:exportData`
- Exports data and annotations from dataset.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudDatalabelingV1beta1ExportDataRequest`; Response: `GoogleLongrunningOperation`

### `datalabeling.projects.datasets.get`

- Versions: v1beta1
- `GET https://datalabeling.googleapis.com/v1beta1/{+name}`
- Gets dataset by resource name.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudDatalabelingV1beta1Dataset`

### `datalabeling.projects.datasets.image.label`

- Versions: v1beta1
- `POST https://datalabeling.googleapis.com/v1beta1/{+parent}/image:label`
- Starts a labeling task for image. The type of image labeling task is configured by feature in the request.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudDatalabelingV1beta1LabelImageRequest`; Response: `GoogleLongrunningOperation`

### `datalabeling.projects.datasets.importData`

- Versions: v1beta1
- `POST https://datalabeling.googleapis.com/v1beta1/{+name}:importData`
- Imports data into dataset based on source locations defined in request. It can be called multiple times for the same dataset. Each dataset can only have one long running operation running on it. For example, no labeling task (also long running operation) can be started while importing is still ongoing. Vice versa.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudDatalabelingV1beta1ImportDataRequest`; Response: `GoogleLongrunningOperation`

### `datalabeling.projects.datasets.list`

- Versions: v1beta1
- `GET https://datalabeling.googleapis.com/v1beta1/{+parent}/datasets`
- Lists datasets under a project. Pagination is supported.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudDatalabelingV1beta1ListDatasetsResponse`

### `datalabeling.projects.datasets.text.label`

- Versions: v1beta1
- `POST https://datalabeling.googleapis.com/v1beta1/{+parent}/text:label`
- Starts a labeling task for text. The type of text labeling task is configured by feature in the request.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudDatalabelingV1beta1LabelTextRequest`; Response: `GoogleLongrunningOperation`

### `datalabeling.projects.datasets.video.label`

- Versions: v1beta1
- `POST https://datalabeling.googleapis.com/v1beta1/{+parent}/video:label`
- Starts a labeling task for video. The type of video labeling task is configured by feature in the request.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudDatalabelingV1beta1LabelVideoRequest`; Response: `GoogleLongrunningOperation`

### `datalabeling.projects.evaluationJobs.create`

- Versions: v1beta1
- `POST https://datalabeling.googleapis.com/v1beta1/{+parent}/evaluationJobs`
- Creates an evaluation job.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudDatalabelingV1beta1CreateEvaluationJobRequest`; Response: `GoogleCloudDatalabelingV1beta1EvaluationJob`

### `datalabeling.projects.evaluationJobs.delete`

- Versions: v1beta1
- `DELETE https://datalabeling.googleapis.com/v1beta1/{+name}`
- Stops and deletes an evaluation job.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `datalabeling.projects.evaluationJobs.get`

- Versions: v1beta1
- `GET https://datalabeling.googleapis.com/v1beta1/{+name}`
- Gets an evaluation job by resource name.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudDatalabelingV1beta1EvaluationJob`

### `datalabeling.projects.evaluationJobs.list`

- Versions: v1beta1
- `GET https://datalabeling.googleapis.com/v1beta1/{+parent}/evaluationJobs`
- Lists all evaluation jobs within a project with possible filters. Pagination is supported.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudDatalabelingV1beta1ListEvaluationJobsResponse`

### `datalabeling.projects.evaluationJobs.patch`

- Versions: v1beta1
- `PATCH https://datalabeling.googleapis.com/v1beta1/{+name}`
- Updates an evaluation job. You can only update certain fields of the job's EvaluationJobConfig: `humanAnnotationConfig.instruction`, `exampleCount`, and `exampleSamplePercentage`. If you want to change any other aspect of the evaluation job, you must delete the job and create a new one.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudDatalabelingV1beta1EvaluationJob`; Response: `GoogleCloudDatalabelingV1beta1EvaluationJob`

### `datalabeling.projects.evaluationJobs.pause`

- Versions: v1beta1
- `POST https://datalabeling.googleapis.com/v1beta1/{+name}:pause`
- Pauses an evaluation job. Pausing an evaluation job that is already in a `PAUSED` state is a no-op.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudDatalabelingV1beta1PauseEvaluationJobRequest`; Response: `GoogleProtobufEmpty`

### `datalabeling.projects.evaluationJobs.resume`

- Versions: v1beta1
- `POST https://datalabeling.googleapis.com/v1beta1/{+name}:resume`
- Resumes a paused evaluation job. A deleted evaluation job can't be resumed. Resuming a running or scheduled evaluation job is a no-op.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudDatalabelingV1beta1ResumeEvaluationJobRequest`; Response: `GoogleProtobufEmpty`

### `datalabeling.projects.evaluations.search`

- Versions: v1beta1
- `GET https://datalabeling.googleapis.com/v1beta1/{+parent}/evaluations:search`
- Searches evaluations within a project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudDatalabelingV1beta1SearchEvaluationsResponse`

### `datalabeling.projects.instructions.create`

- Versions: v1beta1
- `POST https://datalabeling.googleapis.com/v1beta1/{+parent}/instructions`
- Creates an instruction for how data should be labeled.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudDatalabelingV1beta1CreateInstructionRequest`; Response: `GoogleLongrunningOperation`

### `datalabeling.projects.instructions.delete`

- Versions: v1beta1
- `DELETE https://datalabeling.googleapis.com/v1beta1/{+name}`
- Deletes an instruction object by resource name.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `datalabeling.projects.instructions.get`

- Versions: v1beta1
- `GET https://datalabeling.googleapis.com/v1beta1/{+name}`
- Gets an instruction by resource name.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudDatalabelingV1beta1Instruction`

### `datalabeling.projects.instructions.list`

- Versions: v1beta1
- `GET https://datalabeling.googleapis.com/v1beta1/{+parent}/instructions`
- Lists instructions for a project. Pagination is supported.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudDatalabelingV1beta1ListInstructionsResponse`

### `datalabeling.projects.operations.cancel`

- Versions: v1beta1
- `GET https://datalabeling.googleapis.com/v1beta1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `datalabeling.projects.operations.delete`

- Versions: v1beta1
- `DELETE https://datalabeling.googleapis.com/v1beta1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `datalabeling.projects.operations.get`

- Versions: v1beta1
- `GET https://datalabeling.googleapis.com/v1beta1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `datalabeling.projects.operations.list`

- Versions: v1beta1
- `GET https://datalabeling.googleapis.com/v1beta1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### Example request

Generated from the Discovery entry of `datalabeling.projects.annotationSpecSets.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1beta1/projects/PROJECT/annotationSpecSets/ANNOTATION_SPEC_SET HTTP/1.1
Host: datalabeling.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `datalabeling.projects.annotationSpecSets.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. AnnotationSpecSet resource parent, format: projects/{project_id} |

### `datalabeling.projects.annotationSpecSets.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. AnnotationSpec resource name, format: `projects/{project_id}/annotationSpecSets/{annotation_spec_set_id}`. Format for this method (from its `flatPath`): `projects/{projectsId}/annotationSpecSets/{annotationSpecSetsId}`. |

### `datalabeling.projects.annotationSpecSets.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. AnnotationSpecSet resource name, format: projects/{project_id}/annotationSpecSets/{annotation_spec_set_id} Format for this method (from its `flatPath`): `projects/{projectsId}/annotationSpecSets/{annotationSpecSetsId}`. |

### `datalabeling.projects.annotationSpecSets.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent of AnnotationSpecSet resource, format: projects/{project_id} |
| `filter` | query | string | no | Optional. Filter is not supported at this moment. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer results than requested. Default value is 100. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results for the server to return. Typically obtained by ListAnnotationSpecSetsResponse.next_page_token of the previous \[DataLabelingService.ListAnnotationSpecSets\] call. Return first page if empty. In the REST JSON response the field is `nextPageToken` (`GoogleCloudDatalabelingV1beta1ListAnnotationSpecSetsResponse`); pass its value as `pageToken`. |

### `datalabeling.projects.datasets.annotatedDatasets.dataItems.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the data item to get, format. Format for this method (from its `flatPath`): `projects/{projectsId}/datasets/{datasetsId}/annotatedDatasets/{annotatedDatasetsId}/dataItems/{dataItemsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `datalabeling.projects.datasets.annotatedDatasets.dataItems.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the dataset to list data items, format. Format for this method (from its `flatPath`): `projects/{projectsId}/datasets/{datasetsId}/annotatedDatasets/{annotatedDatasetsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `filter` | query | string | no | Optional. Filter is not supported at this moment. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer results than requested. Default value is 100. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results for the server to return. Typically obtained by ListDataItemsResponse.next_page_token of the previous \[DataLabelingService.ListDataItems\] call. Return first page if empty. In the REST JSON response the field is `nextPageToken` (`GoogleCloudDatalabelingV1beta1ListDataItemsResponse`); pass its value as `pageToken`. |

### `datalabeling.projects.datasets.annotatedDatasets.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the annotated dataset to delete, format/annotatedDatasets/ {annotated_dataset_id}. Format for this method (from its `flatPath`): `projects/{projectsId}/datasets/{datasetsId}/annotatedDatasets/{annotatedDatasetsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `datalabeling.projects.datasets.annotatedDatasets.examples.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of example, format/annotatedDatasets/ {annotated_dataset_id}/examples/{example_id}. Format for this method (from its `flatPath`): `projects/{projectsId}/datasets/{datasetsId}/annotatedDatasets/{annotatedDatasetsId}/examples/{examplesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `filter` | query | string | no | Optional. An expression for filtering Examples. Filter by annotation_spec.display_name is supported. Format "annotation_spec.display_name = {display_name}" |

### `datalabeling.projects.datasets.annotatedDatasets.examples.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Example resource parent. Format for this method (from its `flatPath`): `projects/{projectsId}/datasets/{datasetsId}/annotatedDatasets/{annotatedDatasetsId}`. |
| `filter` | query | string | no | Optional. An expression for filtering Examples. For annotated datasets that have annotation spec set, filter by annotation_spec.display_name is supported. Format "annotation_spec.display_name = {display_name}" |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer results than requested. Default value is 100. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results for the server to return. Typically obtained by ListExamplesResponse.next_page_token of the previous \[DataLabelingService.ListExamples\] call. Return first page if empty. In the REST JSON response the field is `nextPageToken` (`GoogleCloudDatalabelingV1beta1ListExamplesResponse`); pass its value as `pageToken`. |

### `datalabeling.projects.datasets.annotatedDatasets.feedbackThreads.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the FeedbackThread that is going to be deleted. Format: 'projects/{project_id}/datasets/{dataset_id}/annotatedDatasets/{annotated_dataset_id}/feedbackThreads/{feedback_thread_id}'. Format for this method (from its `flatPath`): `projects/{projectsId}/datasets/{datasetsId}/annotatedDatasets/{annotatedDatasetsId}/feedbackThreads/{feedbackThreadsId}`. |

### `datalabeling.projects.datasets.annotatedDatasets.feedbackThreads.feedbackMessages.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. FeedbackMessage resource parent, format: projects/{project_id}/datasets/{dataset_id}/annotatedDatasets/{annotated_dataset_id}/feedbackThreads/{feedback_thread_id}. |

### `datalabeling.projects.datasets.annotatedDatasets.feedbackThreads.feedbackMessages.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the FeedbackMessage that is going to be deleted. Format: 'projects/{project_id}/datasets/{dataset_id}/annotatedDatasets/{annotated_dataset_id}/feedbackThreads/{feedback_thread_id}/feedbackMessages/{feedback_message_id}'. Format for this method (from its `flatPath`): `projects/{projectsId}/datasets/{datasetsId}/annotatedDatasets/{annotatedDatasetsId}/feedbackThreads/{feedbackThreadsId}/feedbackMessages/{feedbackMessagesId}`. |

### `datalabeling.projects.datasets.annotatedDatasets.feedbackThreads.feedbackMessages.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the feedback. Format: 'projects/{project_id}/datasets/{dataset_id}/annotatedDatasets/{annotated_dataset_id}/feedbackThreads/{feedback_thread_id}/feedbackMessages/{feedback_message_id}'. Format for this method (from its `flatPath`): `projects/{projectsId}/datasets/{datasetsId}/annotatedDatasets/{annotatedDatasetsId}/feedbackThreads/{feedbackThreadsId}/feedbackMessages/{feedbackMessagesId}`. |

### `datalabeling.projects.datasets.annotatedDatasets.feedbackThreads.feedbackMessages.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. FeedbackMessage resource parent. Format: "projects/{project_id}/datasets/{dataset_id}/annotatedDatasets/{annotated_dataset_id}/feedbackThreads/{feedback_thread_id}" |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer results than requested. Default value is 100. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results for the server to return. Typically obtained by ListFeedbackMessages.next_page_token of the previous \[DataLabelingService.ListFeedbackMessages\] call. Return first page if empty. In the REST JSON response the field is `nextPageToken` (`GoogleCloudDatalabelingV1beta1ListFeedbackMessagesResponse`); pass its value as `pageToken`. |

### `datalabeling.projects.datasets.annotatedDatasets.feedbackThreads.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the feedback. Format: 'projects/{project_id}/datasets/{dataset_id}/annotatedDatasets/{annotated_dataset_id}/feedbackThreads/{feedback_thread_id}'. Format for this method (from its `flatPath`): `projects/{projectsId}/datasets/{datasetsId}/annotatedDatasets/{annotatedDatasetsId}/feedbackThreads/{feedbackThreadsId}`. |

### `datalabeling.projects.datasets.annotatedDatasets.feedbackThreads.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. FeedbackThread resource parent. Format: "projects/{project_id}/datasets/{dataset_id}/annotatedDatasets/{annotated_dataset_id}" |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer results than requested. Default value is 100. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results for the server to return. Typically obtained by ListFeedbackThreads.next_page_token of the previous \[DataLabelingService.ListFeedbackThreads\] call. Return first page if empty. In the REST JSON response the field is `nextPageToken` (`GoogleCloudDatalabelingV1beta1ListFeedbackThreadsResponse`); pass its value as `pageToken`. |

### `datalabeling.projects.datasets.annotatedDatasets.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the annotated dataset to get, format/annotatedDatasets/ {annotated_dataset_id}. Format for this method (from its `flatPath`): `projects/{projectsId}/datasets/{datasetsId}/annotatedDatasets/{annotatedDatasetsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `datalabeling.projects.datasets.annotatedDatasets.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the dataset to list annotated datasets, format: projects/{project_id}/datasets/{dataset_id} |
| `filter` | query | string | no | Optional. Filter is not supported at this moment. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer results than requested. Default value is 100. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results for the server to return. Typically obtained by ListAnnotatedDatasetsResponse.next_page_token of the previous \[DataLabelingService.ListAnnotatedDatasets\] call. Return first page if empty. In the REST JSON response the field is `nextPageToken` (`GoogleCloudDatalabelingV1beta1ListAnnotatedDatasetsResponse`); pass its value as `pageToken`. |

### `datalabeling.projects.datasets.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Dataset resource parent, format: projects/{project_id} |

### `datalabeling.projects.datasets.dataItems.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the data item to get, format: projects/{project_id}/datasets/{dataset_id}/dataItems/{data_item_id} Format for this method (from its `flatPath`): `projects/{projectsId}/datasets/{datasetsId}/dataItems/{dataItemsId}`. |

### `datalabeling.projects.datasets.dataItems.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the dataset to list data items, format: projects/{project_id}/datasets/{dataset_id} Format for this method (from its `flatPath`): `projects/{projectsId}/datasets/{datasetsId}`. |
| `filter` | query | string | no | Optional. Filter is not supported at this moment. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer results than requested. Default value is 100. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results for the server to return. Typically obtained by ListDataItemsResponse.next_page_token of the previous \[DataLabelingService.ListDataItems\] call. Return first page if empty. In the REST JSON response the field is `nextPageToken` (`GoogleCloudDatalabelingV1beta1ListDataItemsResponse`); pass its value as `pageToken`. |

### `datalabeling.projects.datasets.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Dataset resource name, format: projects/{project_id}/datasets/{dataset_id} Format for this method (from its `flatPath`): `projects/{projectsId}/datasets/{datasetsId}`. |

### `datalabeling.projects.datasets.evaluations.exampleComparisons.search` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the Evaluation resource to search for example comparisons from. Format: "projects/{project_id}/datasets/{dataset_id}/evaluations/ {evaluation_id}" |

### `datalabeling.projects.datasets.evaluations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the evaluation./datasets/ {dataset_id}/evaluations/{evaluation_id}'. Format for this method (from its `flatPath`): `projects/{projectsId}/datasets/{datasetsId}/evaluations/{evaluationsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `datalabeling.projects.datasets.exportData` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Dataset resource name, format: projects/{project_id}/datasets/{dataset_id} |

### `datalabeling.projects.datasets.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Dataset resource name, format: projects/{project_id}/datasets/{dataset_id} Format for this method (from its `flatPath`): `projects/{projectsId}/datasets/{datasetsId}`. |

### `datalabeling.projects.datasets.image.label` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the dataset to request labeling task, format: projects/{project_id}/datasets/{dataset_id} |

### `datalabeling.projects.datasets.importData` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Dataset resource name, format: projects/{project_id}/datasets/{dataset_id} |

### `datalabeling.projects.datasets.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Dataset resource parent, format: projects/{project_id} |
| `filter` | query | string | no | Optional. Filter on dataset is not supported at this moment. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer results than requested. Default value is 100. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results for the server to return. Typically obtained by ListDatasetsResponse.next_page_token of the previous \[DataLabelingService.ListDatasets\] call. Returns the first page if empty. In the REST JSON response the field is `nextPageToken` (`GoogleCloudDatalabelingV1beta1ListDatasetsResponse`); pass its value as `pageToken`. |

### `datalabeling.projects.datasets.text.label` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the data set to request labeling task, format: projects/{project_id}/datasets/{dataset_id} |

### `datalabeling.projects.datasets.video.label` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the dataset to request labeling task, format: projects/{project_id}/datasets/{dataset_id} |

### `datalabeling.projects.evaluationJobs.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Evaluation job resource parent. Format: "projects/{project_id}" |

### `datalabeling.projects.evaluationJobs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the evaluation job that is going to be deleted. Format: "projects/{project_id}/evaluationJobs/{evaluation_job_id}" Format for this method (from its `flatPath`): `projects/{projectsId}/evaluationJobs/{evaluationJobsId}`. |

### `datalabeling.projects.evaluationJobs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the evaluation job. /evaluationJobs/{evaluation_job_id}". Format for this method (from its `flatPath`): `projects/{projectsId}/evaluationJobs/{evaluationJobsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `datalabeling.projects.evaluationJobs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Evaluation job resource parent. Format: "projects/{project_id}" |
| `filter` | query | string | no | Optional. You can filter the jobs to list by model_id (also known as model_name, as described in EvaluationJob.modelVersion) or by evaluation job state (as described in EvaluationJob.state). To filter by both criteria, use the `AND` operator or the `OR` operator. For example, you can use the following string for your filter: "evaluation_job.model_id = {model_name} AND evaluation_job.state = {evaluation_job_state}" |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer results than requested. Default value is 100. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results for the server to return. Typically obtained by the nextPageToken in the response to the previous request. The request returns the first page if this is empty. |

### `datalabeling.projects.evaluationJobs.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. After you create a job, Data Labeling Service assigns a name to the job with the following format: "projects/{project_id}/evaluationJobs/ {evaluation_job_id}" |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Mask for which fields to update. You can only provide the following fields: \* `evaluationJobConfig.humanAnnotationConfig.instruction` \* `evaluationJobConfig.exampleCount` \* `evaluationJobConfig.exampleSamplePercentage` You can provide more than one of these fields by separating them with commas. |

### `datalabeling.projects.evaluationJobs.pause` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the evaluation job that is going to be paused. Format: "projects/{project_id}/evaluationJobs/{evaluation_job_id}" |

### `datalabeling.projects.evaluationJobs.resume` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the evaluation job that is going to be resumed. Format: "projects/{project_id}/evaluationJobs/{evaluation_job_id}" |

### `datalabeling.projects.evaluations.search` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Evaluation search parent (project ID). Format: "projects/ {project_id}" |
| `filter` | query | string | no | Optional. To search evaluations, you can filter by the following: \* evaluation_job.evaluation_job_id (the last part of EvaluationJob.name) \* evaluation_job.model_id (the {model_name} portion of EvaluationJob.modelVersion) \* evaluation_job.evaluation_job_run_time_start (Minimum threshold for the evaluationJobRunTime that created the evaluation) \* evaluation_job.evaluation_job_run_time_end (Maximum threshold for the evaluationJobRunTime that created the evaluation) \* evaluation_job.job_state (EvaluationJob.state) \* annotation_spec.display_name (the Evaluation contains a metric for the annotation spec with this displayName) To filter by multiple critiera, use the `AND` operator or the `OR` operator. The following examples shows a string that filters by several critiera: "evaluation_job.evaluation_job_id = {evaluation_job_id} AND evaluation_job.model_id = {model_name} AND evaluation_job.evaluation_job_run_time_start = {timestamp_1} AND evaluation_job.evaluation_job_run_time_end = {timestamp_2} AND annotation_spec.display_name = {display_name}" |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer results than requested. Default value is 100. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results for the server to return. Typically obtained by the nextPageToken of the response to a previous search request. If you don't specify this field, the API call requests the first page of the search. |

### `datalabeling.projects.instructions.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Instruction resource parent, format: projects/{project_id} |

### `datalabeling.projects.instructions.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Instruction resource name, format: projects/{project_id}/instructions/{instruction_id} Format for this method (from its `flatPath`): `projects/{projectsId}/instructions/{instructionsId}`. |

### `datalabeling.projects.instructions.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Instruction resource name, format: projects/{project_id}/instructions/{instruction_id} Format for this method (from its `flatPath`): `projects/{projectsId}/instructions/{instructionsId}`. |

### `datalabeling.projects.instructions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Instruction resource parent, format: projects/{project_id} |
| `filter` | query | string | no | Optional. Filter is not supported at this moment. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer results than requested. Default value is 100. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results for the server to return. Typically obtained by ListInstructionsResponse.next_page_token of the previous \[DataLabelingService.ListInstructions\] call. Return first page if empty. In the REST JSON response the field is `nextPageToken` (`GoogleCloudDatalabelingV1beta1ListInstructionsResponse`); pass its value as `pageToken`. |

### `datalabeling.projects.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/operations/{operationsId}`. |

### `datalabeling.projects.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/operations/{operationsId}`. |

### `datalabeling.projects.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/operations/{operationsId}`. |

### `datalabeling.projects.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

## Notes

- Generated from the Discovery document(s) v1beta1 of `datalabeling` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/datalabeling.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1beta1 (revision 20260201) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/datalabeling.v1beta1.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/datalabeling/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Path variables whose description starts with "Output only" are still required in the URL: they name the resource that the method acts on, so they are `yes` in the Required column: `name` in `datalabeling.projects.evaluationJobs.patch`. The Discovery document gives them the description of the resource field of the same name, and "Output only" applies to that field of the resource, not to the URL. In the parameter tables their description starts with "Required in the URL" in place of the leading "Output only".
- Corrected from the Discovery document: the description of `name` in `datalabeling.projects.datasets.annotatedDatasets.dataItems.get` gives the resource name format `projects/{project_id}/datasets/{dataset_id}/dataItems/{data_item_id}`, but the path pattern of `name` is `^projects/[^/]+/datasets/[^/]+/annotatedDatasets/[^/]+/dataItems/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `parent` in `datalabeling.projects.datasets.annotatedDatasets.dataItems.list` gives the resource name format `projects/{project_id}/datasets/{dataset_id}`, but the path pattern of `parent` is `^projects/[^/]+/datasets/[^/]+/annotatedDatasets/[^/]+$`; a value must match the pattern to reach the route.
- Shortened from the Discovery document: the `returnPartialSuccess` description of the `operations.list` methods marked "The generic example `projects/example/locations/-` of the text is omitted" is the common `google.longrunning` text, which says "This can only be `true` when reading across collections. For example, when `parent` is set to `"projects/example/locations/-"`." On those routes the example value does not match the method's `flatPath` (the form of `name` in the table), so it does not fit the route, and neither the Discovery document nor the official docs used here say whether these routes support reading across collections; leave `returnPartialSuccess` unset there unless the product documentation says otherwise (the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise").
- Shortened from the Discovery document: the path variables marked "Shortened from the Discovery description, which gives the resource-name format of another route" have a description whose resource-name format is that of another route of the API; the table omits that format and shows the format from the method's `flatPath`, which is the route that the method's URL takes. The original descriptions are in the Discovery documents under Source.
- Source: https://datalabeling.googleapis.com/$discovery/rest?version=v1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
