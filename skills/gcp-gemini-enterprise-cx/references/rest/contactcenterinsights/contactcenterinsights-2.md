---
source: https://contactcenterinsights.googleapis.com/$discovery/rest?version=v1
---

# Contact Center AI Insights API REST API (contactcenterinsights) (part 2/2)

## Signature / Usage

Base URL: `https://contactcenterinsights.googleapis.com`. With this global host, the resource location in the URL is `us-central1`; for a regional instance, change both the host and the location as listed on `regionalization.md` in the insights-quality-export-access category. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `contactcenterinsights.projects.locations.insightsdata.export`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+parent}/insightsdata:export`
- Export insights data to a destination defined in the request body.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1ExportInsightsDataRequest`; Response: `GoogleLongrunningOperation`

### `contactcenterinsights.projects.locations.issueModels.calculateIssueModelStats`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+issueModel}:calculateIssueModelStats`
- Gets an issue model's statistics.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudContactcenterinsightsV1CalculateIssueModelStatsResponse`

### `contactcenterinsights.projects.locations.issueModels.create`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+parent}/issueModels`
- Creates an issue model.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1IssueModel`; Response: `GoogleLongrunningOperation`

### `contactcenterinsights.projects.locations.issueModels.delete`

- Versions: v1
- `DELETE https://contactcenterinsights.googleapis.com/v1/{+name}`
- Deletes an issue model.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `contactcenterinsights.projects.locations.issueModels.deploy`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+name}:deploy`
- Deploys an issue model. Returns an error if a model is already deployed. An issue model can only be used in analysis after it has been deployed.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1DeployIssueModelRequest`; Response: `GoogleLongrunningOperation`

### `contactcenterinsights.projects.locations.issueModels.export`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+name}:export`
- Exports an issue model to the provided destination.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1ExportIssueModelRequest`; Response: `GoogleLongrunningOperation`

### `contactcenterinsights.projects.locations.issueModels.get`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+name}`
- Gets an issue model.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudContactcenterinsightsV1IssueModel`

### `contactcenterinsights.projects.locations.issueModels.import`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+parent}/issueModels:import`
- Imports an issue model from a Cloud Storage bucket.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1ImportIssueModelRequest`; Response: `GoogleLongrunningOperation`

### `contactcenterinsights.projects.locations.issueModels.issues.create`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+parent}/issues`
- Creates an issue.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1Issue`; Response: `GoogleLongrunningOperation`

### `contactcenterinsights.projects.locations.issueModels.issues.delete`

- Versions: v1
- `DELETE https://contactcenterinsights.googleapis.com/v1/{+name}`
- Deletes an issue.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `contactcenterinsights.projects.locations.issueModels.issues.get`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+name}`
- Gets an issue.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudContactcenterinsightsV1Issue`

### `contactcenterinsights.projects.locations.issueModels.issues.list`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+parent}/issues`
- Lists issues.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudContactcenterinsightsV1ListIssuesResponse`

### `contactcenterinsights.projects.locations.issueModels.issues.patch`

- Versions: v1
- `PATCH https://contactcenterinsights.googleapis.com/v1/{+name}`
- Updates an issue.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1Issue`; Response: `GoogleCloudContactcenterinsightsV1Issue`

### `contactcenterinsights.projects.locations.issueModels.list`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+parent}/issueModels`
- Lists issue models.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudContactcenterinsightsV1ListIssueModelsResponse`

### `contactcenterinsights.projects.locations.issueModels.patch`

- Versions: v1
- `PATCH https://contactcenterinsights.googleapis.com/v1/{+name}`
- Updates an issue model.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1IssueModel`; Response: `GoogleCloudContactcenterinsightsV1IssueModel`

### `contactcenterinsights.projects.locations.issueModels.undeploy`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+name}:undeploy`
- Undeploys an issue model. An issue model can not be used in analysis after it has been undeployed.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1UndeployIssueModelRequest`; Response: `GoogleLongrunningOperation`

### `contactcenterinsights.projects.locations.listAllFeedbackLabels`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+parent}:listAllFeedbackLabels`
- List all feedback labels by project number.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudContactcenterinsightsV1ListAllFeedbackLabelsResponse`

### `contactcenterinsights.projects.locations.operations.cancel`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `contactcenterinsights.projects.locations.operations.get`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `contactcenterinsights.projects.locations.operations.list`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `contactcenterinsights.projects.locations.phraseMatchers.create`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+parent}/phraseMatchers`
- Creates a phrase matcher.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1PhraseMatcher`; Response: `GoogleCloudContactcenterinsightsV1PhraseMatcher`

### `contactcenterinsights.projects.locations.phraseMatchers.delete`

- Versions: v1
- `DELETE https://contactcenterinsights.googleapis.com/v1/{+name}`
- Deletes a phrase matcher.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `contactcenterinsights.projects.locations.phraseMatchers.get`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+name}`
- Gets a phrase matcher.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudContactcenterinsightsV1PhraseMatcher`

### `contactcenterinsights.projects.locations.phraseMatchers.list`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+parent}/phraseMatchers`
- Lists phrase matchers.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudContactcenterinsightsV1ListPhraseMatchersResponse`

### `contactcenterinsights.projects.locations.phraseMatchers.patch`

- Versions: v1
- `PATCH https://contactcenterinsights.googleapis.com/v1/{+name}`
- Updates a phrase matcher.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1PhraseMatcher`; Response: `GoogleCloudContactcenterinsightsV1PhraseMatcher`

### `contactcenterinsights.projects.locations.qaQuestionTags.create`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+parent}/qaQuestionTags`
- Creates a QaQuestionTag.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1QaQuestionTag`; Response: `GoogleCloudContactcenterinsightsV1QaQuestionTag`

### `contactcenterinsights.projects.locations.qaQuestionTags.delete`

- Versions: v1
- `DELETE https://contactcenterinsights.googleapis.com/v1/{+name}`
- Deletes a QaQuestionTag.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `contactcenterinsights.projects.locations.qaQuestionTags.get`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+name}`
- Gets a QaQuestionTag.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudContactcenterinsightsV1QaQuestionTag`

### `contactcenterinsights.projects.locations.qaQuestionTags.list`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+parent}/qaQuestionTags`
- Lists the question tags.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudContactcenterinsightsV1ListQaQuestionTagsResponse`

### `contactcenterinsights.projects.locations.qaQuestionTags.patch`

- Versions: v1
- `PATCH https://contactcenterinsights.googleapis.com/v1/{+name}`
- Updates a QaQuestionTag.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1QaQuestionTag`; Response: `GoogleLongrunningOperation`

### `contactcenterinsights.projects.locations.qaScorecards.create`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+parent}/qaScorecards`
- Create a QaScorecard.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1QaScorecard`; Response: `GoogleCloudContactcenterinsightsV1QaScorecard`

### `contactcenterinsights.projects.locations.qaScorecards.delete`

- Versions: v1
- `DELETE https://contactcenterinsights.googleapis.com/v1/{+name}`
- Deletes a QaScorecard.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `contactcenterinsights.projects.locations.qaScorecards.get`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+name}`
- Gets a QaScorecard.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudContactcenterinsightsV1QaScorecard`

### `contactcenterinsights.projects.locations.qaScorecards.list`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+parent}/qaScorecards`
- Lists QaScorecards.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudContactcenterinsightsV1ListQaScorecardsResponse`

### `contactcenterinsights.projects.locations.qaScorecards.patch`

- Versions: v1
- `PATCH https://contactcenterinsights.googleapis.com/v1/{+name}`
- Updates a QaScorecard.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1QaScorecard`; Response: `GoogleCloudContactcenterinsightsV1QaScorecard`

### `contactcenterinsights.projects.locations.qaScorecards.revisions.create`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+parent}/revisions`
- Creates a QaScorecardRevision.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1QaScorecardRevision`; Response: `GoogleCloudContactcenterinsightsV1QaScorecardRevision`

### `contactcenterinsights.projects.locations.qaScorecards.revisions.delete`

- Versions: v1
- `DELETE https://contactcenterinsights.googleapis.com/v1/{+name}`
- Deletes a QaScorecardRevision.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `contactcenterinsights.projects.locations.qaScorecards.revisions.deploy`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+name}:deploy`
- Deploy a QaScorecardRevision.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1DeployQaScorecardRevisionRequest`; Response: `GoogleCloudContactcenterinsightsV1QaScorecardRevision`

### `contactcenterinsights.projects.locations.qaScorecards.revisions.get`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+name}`
- Gets a QaScorecardRevision.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudContactcenterinsightsV1QaScorecardRevision`

### `contactcenterinsights.projects.locations.qaScorecards.revisions.list`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+parent}/revisions`
- Lists all revisions under the parent QaScorecard.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudContactcenterinsightsV1ListQaScorecardRevisionsResponse`

### `contactcenterinsights.projects.locations.qaScorecards.revisions.qaQuestions.create`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+parent}/qaQuestions`
- Create a QaQuestion.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1QaQuestion`; Response: `GoogleCloudContactcenterinsightsV1QaQuestion`

### `contactcenterinsights.projects.locations.qaScorecards.revisions.qaQuestions.delete`

- Versions: v1
- `DELETE https://contactcenterinsights.googleapis.com/v1/{+name}`
- Deletes a QaQuestion.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `contactcenterinsights.projects.locations.qaScorecards.revisions.qaQuestions.get`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+name}`
- Gets a QaQuestion.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudContactcenterinsightsV1QaQuestion`

### `contactcenterinsights.projects.locations.qaScorecards.revisions.qaQuestions.list`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+parent}/qaQuestions`
- Lists QaQuestions.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudContactcenterinsightsV1ListQaQuestionsResponse`

### `contactcenterinsights.projects.locations.qaScorecards.revisions.qaQuestions.patch`

- Versions: v1
- `PATCH https://contactcenterinsights.googleapis.com/v1/{+name}`
- Updates a QaQuestion.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1QaQuestion`; Response: `GoogleCloudContactcenterinsightsV1QaQuestion`

### `contactcenterinsights.projects.locations.qaScorecards.revisions.tuneQaScorecardRevision`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+parent}:tuneQaScorecardRevision`
- Fine tune one or more QaModels.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1TuneQaScorecardRevisionRequest`; Response: `GoogleLongrunningOperation`

### `contactcenterinsights.projects.locations.qaScorecards.revisions.undeploy`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+name}:undeploy`
- Undeploy a QaScorecardRevision.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1UndeployQaScorecardRevisionRequest`; Response: `GoogleCloudContactcenterinsightsV1QaScorecardRevision`

### `contactcenterinsights.projects.locations.queryMetrics`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+location}:queryMetrics`
- Query metrics.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1QueryMetricsRequest`; Response: `GoogleLongrunningOperation`

### `contactcenterinsights.projects.locations.queryPerformanceOverview`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+parent}:queryPerformanceOverview`
- Generates a summary of predefined performance metrics for a set of conversations. Conversations can be specified by specifying a time window and an agent id, for now. The summary includes a comparison of metrics computed for conversations in the previous time period, and also a comparison with peers in the same time period.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1QueryPerformanceOverviewRequest`; Response: `GoogleLongrunningOperation`

### `contactcenterinsights.projects.locations.testCorrelationConfig`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+location}:testCorrelationConfig`
- Tests correlation config on a conversation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1TestCorrelationConfigRequest`; Response: `GoogleLongrunningOperation`

### `contactcenterinsights.projects.locations.updateCorrelationConfig`

- Versions: v1
- `PATCH https://contactcenterinsights.googleapis.com/v1/{+name}`
- Updates correlation config.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1CorrelationConfig`; Response: `GoogleCloudContactcenterinsightsV1CorrelationConfig`

### `contactcenterinsights.projects.locations.updateSettings`

- Versions: v1
- `PATCH https://contactcenterinsights.googleapis.com/v1/{+name}`
- Updates project-level settings. CX Insights denies updates to the old analysis configuration settings (`analysisConfig` in `Settings`) and disregards that configuration in favor of analysis rules; use `analysis-rule.md` in the insights-ingest-analysis category instead (see Notes).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1Settings`; Response: `GoogleCloudContactcenterinsightsV1Settings`

### `contactcenterinsights.projects.locations.views.create`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+parent}/views`
- Creates a view.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1View`; Response: `GoogleCloudContactcenterinsightsV1View`

### `contactcenterinsights.projects.locations.views.delete`

- Versions: v1
- `DELETE https://contactcenterinsights.googleapis.com/v1/{+name}`
- Deletes a view.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `contactcenterinsights.projects.locations.views.get`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+name}`
- Gets a view.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudContactcenterinsightsV1View`

### `contactcenterinsights.projects.locations.views.list`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+parent}/views`
- Lists views.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudContactcenterinsightsV1ListViewsResponse`

### `contactcenterinsights.projects.locations.views.patch`

- Versions: v1
- `PATCH https://contactcenterinsights.googleapis.com/v1/{+name}`
- Updates a view.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1View`; Response: `GoogleCloudContactcenterinsightsV1View`

### Example request

Generated from the Discovery entry of `contactcenterinsights.projects.locations.issueModels.calculateIssueModelStats` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. This block shows the HTTP form only. To run it from a shell, start from the REST example under "Create an analysis" on `create-analyze-conversation-api.md` in the insights-ingest-analysis category: keep `set +x`, `set +a`, `unset TOKEN`, the token command and `curl -q --fail-with-body`, change the HTTP method, the URL and the request body (remove `-d` and `Content-Type` for a method without a body), and replace its response check with one for this method. With the global host shown here, `LOCATION` is `us-central1`; for a regional instance, change both the host and `LOCATION` as listed on `regionalization.md` in the insights-quality-export-access category. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/projects/PROJECT/locations/LOCATION/issueModels/ISSUE_MODEL:calculateIssueModelStats HTTP/1.1
Host: contactcenterinsights.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `contactcenterinsights.projects.locations.insightsdata.export` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource to export data from. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `contactcenterinsights.projects.locations.issueModels.calculateIssueModelStats` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `issueModel` | path | string | yes | Required. The resource name of the issue model to query against. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/issueModels/{issueModelsId}`. |

### `contactcenterinsights.projects.locations.issueModels.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the issue model. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `contactcenterinsights.projects.locations.issueModels.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the issue model to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/issueModels/{issueModelsId}`. |

### `contactcenterinsights.projects.locations.issueModels.deploy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The issue model to deploy. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/issueModels/{issueModelsId}`. |

### `contactcenterinsights.projects.locations.issueModels.export` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The issue model to export. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/issueModels/{issueModelsId}`. |

### `contactcenterinsights.projects.locations.issueModels.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the issue model to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/issueModels/{issueModelsId}`. |

### `contactcenterinsights.projects.locations.issueModels.import` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the issue model. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `contactcenterinsights.projects.locations.issueModels.issues.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the issue. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/issueModels/{issueModelsId}`. |

### `contactcenterinsights.projects.locations.issueModels.issues.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the issue to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/issueModels/{issueModelsId}/issues/{issuesId}`. |

### `contactcenterinsights.projects.locations.issueModels.issues.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the issue to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/issueModels/{issueModelsId}/issues/{issuesId}`. |

### `contactcenterinsights.projects.locations.issueModels.issues.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the issue. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/issueModels/{issueModelsId}`. |

### `contactcenterinsights.projects.locations.issueModels.issues.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. The resource name of the issue. Format: projects/{project}/locations/{location}/issueModels/{issue_model}/issues/{issue} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/issueModels/{issueModelsId}/issues/{issuesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | The list of fields to be updated. |

### `contactcenterinsights.projects.locations.issueModels.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the issue model. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `contactcenterinsights.projects.locations.issueModels.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. The resource name of the issue model. Format: projects/{project}/locations/{location}/issueModels/{issue_model} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/issueModels/{issueModelsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | The list of fields to be updated. |

### `contactcenterinsights.projects.locations.issueModels.undeploy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The issue model to undeploy. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/issueModels/{issueModelsId}`. |

### `contactcenterinsights.projects.locations.listAllFeedbackLabels` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of all feedback labels per project. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | Optional. A filter to reduce results to a specific subset in the entire project. Supports disjunctions (OR) and conjunctions (AND). Supported fields: \* `issue_model_id` \* `qa_question_id` \* `min_create_time` \* `max_create_time` \* `min_update_time` \* `max_update_time` \* `feedback_label_type`: QUALITY_AI, TOPIC_MODELING |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of feedback labels to return in the response. A valid page size ranges from 0 to 100,000 inclusive. If the page size is zero or unspecified, a default page size of 100 will be chosen. Note that a call might return fewer results than the requested page size. |
| `pageToken` | query | string | no | Optional. The value returned by the last `ListAllFeedbackLabelsResponse`. This value indicates that this is a continuation of a prior `ListAllFeedbackLabels` call and that the system should return the next page of data. In the REST JSON response the field is `nextPageToken` (`GoogleCloudContactcenterinsightsV1ListAllFeedbackLabelsResponse`); pass its value as `pageToken`. |

### `contactcenterinsights.projects.locations.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `contactcenterinsights.projects.locations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `contactcenterinsights.projects.locations.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. For example, when `name` is set to `"projects/example/locations/-"`. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`.) The example `projects/example/locations/-` is the common `google.longrunning` text; whether this API supports `-` (reading across locations) is not documented, see Notes. |

### `contactcenterinsights.projects.locations.phraseMatchers.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the phrase matcher. Required. The location to create a phrase matcher for. Format: `projects/{project}/locations/{location}` (placeholders restored from the `flatPath`; see Notes). |

### `contactcenterinsights.projects.locations.phraseMatchers.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the phrase matcher to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/phraseMatchers/{phraseMatchersId}`. |

### `contactcenterinsights.projects.locations.phraseMatchers.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the phrase matcher to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/phraseMatchers/{phraseMatchersId}`. |

### `contactcenterinsights.projects.locations.phraseMatchers.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the phrase matcher. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | A filter to reduce results to a specific subset. Useful for querying phrase matchers with specific properties. |
| `pageSize` | query | integer (int32) | no | The maximum number of phrase matchers to return in the response. If this value is zero, the service will select a default size. A call might return fewer objects than requested. A non-empty `next_page_token` in the response indicates that more data is available. In the REST JSON response the field is `nextPageToken` (`GoogleCloudContactcenterinsightsV1ListPhraseMatchersResponse`). |
| `pageToken` | query | string | no | The value returned by the last `ListPhraseMatchersResponse`. This value indicates that this is a continuation of a prior `ListPhraseMatchers` call and that the system should return the next page of data. In the REST JSON response the field is `nextPageToken` (`GoogleCloudContactcenterinsightsV1ListPhraseMatchersResponse`); pass its value as `pageToken`. |

### `contactcenterinsights.projects.locations.phraseMatchers.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource name of the phrase matcher. Format: projects/{project}/locations/{location}/phraseMatchers/{phrase_matcher} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/phraseMatchers/{phraseMatchersId}`. |
| `updateMask` | query | string (google-fieldmask) | no | The list of fields to be updated. |

### `contactcenterinsights.projects.locations.qaQuestionTags.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the QaQuestionTag. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `qaQuestionTagId` | query | string | no | Optional. A unique ID for the new QaQuestionTag. This ID will become the final component of the QaQuestionTag's resource name. If no ID is specified, a server-generated ID will be used. This value should be 4-64 characters and must match the regular expression `^[a-z0-9-]{4,64}$`. Valid characters are lowercase letters, digits and `-` (digits restored; see Notes). |

### `contactcenterinsights.projects.locations.qaQuestionTags.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the QaQuestionTag to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/qaQuestionTags/{qaQuestionTagsId}`. |

### `contactcenterinsights.projects.locations.qaQuestionTags.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the QaQuestionTag to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/qaQuestionTags/{qaQuestionTagsId}`. |

### `contactcenterinsights.projects.locations.qaQuestionTags.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the QaQuestionTags. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | Optional. A filter to reduce results to a specific subset. Supports conjunctions (ie. AND operators). Supported fields include the following: \* `project_id` - id of the project to list tags for \* `qa_scorecard_id` - id of the scorecard to list tags for \* `revision_id` - id of the scorecard revision to list tags for \* `qa_question_id` - id of the question to list tags for (backticks corrected; see Notes) |

### `contactcenterinsights.projects.locations.qaQuestionTags.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Resource name for the QaQuestionTag Format projects/{project}/locations/{location}/qaQuestionTags/{qa_question_tag} In the above format, the last segment, i.e., qa_question_tag, is a server-generated ID corresponding to the tag resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/qaQuestionTags/{qaQuestionTagsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The list of fields to be updated. All possible fields can be updated by passing `*`, or a subset of the following updateable fields can be provided: `qaQuestionIds` (`qa_question_ids` in the description; REST JSON field masks use lowerCamelCase), the list of questions the tag applies to. The Discovery document also lists `qa_question_tag_name`, which `QaQuestionTag` does not define, so it is not a confirmed updatable field; see Notes. In the REST URL, send the listed field as `qaQuestionIds`. |

### `contactcenterinsights.projects.locations.qaScorecards.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the QaScorecard. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `qaScorecardId` | query | string | no | Optional. A unique ID for the new QaScorecard. This ID will become the final component of the QaScorecard's resource name. If no ID is specified, a server-generated ID will be used. This value should be 4-64 characters and must match the regular expression `^[a-z0-9-]{4,64}$`. Valid characters are lowercase letters, digits and `-` (digits restored; see Notes). |

### `contactcenterinsights.projects.locations.qaScorecards.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the QaScorecard to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/qaScorecards/{qaScorecardsId}`. |
| `force` | query | boolean | no | Optional. If set to true, all of this QaScorecard's child resources will also be deleted. Otherwise, the request will only succeed if it has none. |

### `contactcenterinsights.projects.locations.qaScorecards.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the QaScorecard to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/qaScorecards/{qaScorecardsId}`. |

### `contactcenterinsights.projects.locations.qaScorecards.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the scorecards. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of scorecards to return in the response. If the value is zero, the service will select a default size. A call might return fewer objects than requested. A non-empty `next_page_token` in the response indicates that more data is available. In the REST JSON response the field is `nextPageToken` (`GoogleCloudContactcenterinsightsV1ListQaScorecardsResponse`). |
| `pageToken` | query | string | no | Optional. The value returned by the last `ListQaScorecardsResponse`. This value indicates that this is a continuation of a prior `ListQaScorecards` call and that the system should return the next page of data. In the REST JSON response the field is `nextPageToken` (`GoogleCloudContactcenterinsightsV1ListQaScorecardsResponse`); pass its value as `pageToken`. |
| `qaScorecardSources` | query | repeated string enum | no | Optional. The source of scorecards are based on how those Scorecards were created, e.g., a customer-defined scorecard, a predefined scorecard, etc. This field is used to retrieve Scorecards of one or more sources. Values: `QA_SCORECARD_SOURCE_UNSPECIFIED`, `QA_SCORECARD_SOURCE_CUSTOMER_DEFINED`, `QA_SCORECARD_SOURCE_DISCOVERY_ENGINE`, `QA_SCORECARD_SOURCE_INTENT_TAXONOMY`. `QA_SCORECARD_SOURCE_UNSPECIFIED` defaults to `QA_SCORECARD_SOURCE_CUSTOMER_DEFINED`. |

### `contactcenterinsights.projects.locations.qaScorecards.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The scorecard name. Format: projects/{project}/locations/{location}/qaScorecards/{qa_scorecard} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/qaScorecards/{qaScorecardsId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. The list of fields to be updated. All possible fields can be updated by passing `*`, or a subset of the following updateable fields can be provided: \* `description` \* `display_name` In the REST URL, send each path in lowerCamelCase: `displayName` (see Notes). |

### `contactcenterinsights.projects.locations.qaScorecards.revisions.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the QaScorecardRevision. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/qaScorecards/{qaScorecardsId}`. |
| `qaScorecardRevisionId` | query | string | no | Optional. A unique ID for the new QaScorecardRevision. This ID will become the final component of the QaScorecardRevision's resource name. If no ID is specified, a server-generated ID will be used. This value should be 4-64 characters and must match the regular expression `^[a-z0-9-]{4,64}$`. Valid characters are lowercase letters, digits and `-` (digits restored; see Notes). |

### `contactcenterinsights.projects.locations.qaScorecards.revisions.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the QaScorecardRevision to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/qaScorecards/{qaScorecardsId}/revisions/{revisionsId}`. |
| `force` | query | boolean | no | Optional. If set to true, all of this QaScorecardRevision's child resources will also be deleted. Otherwise, the request will only succeed if it has none. |

### `contactcenterinsights.projects.locations.qaScorecards.revisions.deploy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the QaScorecardRevision to deploy. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/qaScorecards/{qaScorecardsId}/revisions/{revisionsId}`. |

### `contactcenterinsights.projects.locations.qaScorecards.revisions.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the QaScorecardRevision to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/qaScorecards/{qaScorecardsId}/revisions/{revisionsId}`. |

### `contactcenterinsights.projects.locations.qaScorecards.revisions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the scorecard revisions. To list all revisions of all scorecards, substitute the QaScorecard ID with a '-' character. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/qaScorecards/{qaScorecardsId}`. |
| `filter` | query | string | no | Optional. A filter to reduce results to a specific subset. Useful for querying scorecard revisions with specific properties. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of scorecard revisions to return in the response. If the value is zero, the service will select a default size. A call might return fewer objects than requested. A non-empty `next_page_token` in the response indicates that more data is available. In the REST JSON response the field is `nextPageToken` (`GoogleCloudContactcenterinsightsV1ListQaScorecardRevisionsResponse`). |
| `pageToken` | query | string | no | Optional. The value returned by the last `ListQaScorecardRevisionsResponse`. This value indicates that this is a continuation of a prior `ListQaScorecardRevisions` call and that the system should return the next page of data. In the REST JSON response the field is `nextPageToken` (`GoogleCloudContactcenterinsightsV1ListQaScorecardRevisionsResponse`); pass its value as `pageToken`. |
| `qaScorecardSources` | query | repeated string enum | no | Optional. The source of scorecards are based on how those Scorecards were created, e.g., a customer-defined scorecard, a predefined scorecard, etc. This field is used to retrieve Scorecards Revisions from Scorecards of one or more sources. Values: `QA_SCORECARD_SOURCE_UNSPECIFIED`, `QA_SCORECARD_SOURCE_CUSTOMER_DEFINED`, `QA_SCORECARD_SOURCE_DISCOVERY_ENGINE`, `QA_SCORECARD_SOURCE_INTENT_TAXONOMY`. `QA_SCORECARD_SOURCE_UNSPECIFIED` defaults to `QA_SCORECARD_SOURCE_CUSTOMER_DEFINED`. |

### `contactcenterinsights.projects.locations.qaScorecards.revisions.qaQuestions.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the QaQuestion. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/qaScorecards/{qaScorecardsId}/revisions/{revisionsId}`. |
| `qaQuestionId` | query | string | no | Optional. A unique ID for the new question. This ID will become the final component of the question's resource name. If no ID is specified, a server-generated ID will be used. This value should be 4-64 characters and must match the regular expression `^[a-z0-9-]{4,64}$`. Valid characters are lowercase letters, digits and `-` (digits restored; see Notes). |

### `contactcenterinsights.projects.locations.qaScorecards.revisions.qaQuestions.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the QaQuestion to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/qaScorecards/{qaScorecardsId}/revisions/{revisionsId}/qaQuestions/{qaQuestionsId}`. |

### `contactcenterinsights.projects.locations.qaScorecards.revisions.qaQuestions.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the QaQuestion to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/qaScorecards/{qaScorecardsId}/revisions/{revisionsId}/qaQuestions/{qaQuestionsId}`. |

### `contactcenterinsights.projects.locations.qaScorecards.revisions.qaQuestions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the questions. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/qaScorecards/{qaScorecardsId}/revisions/{revisionsId}`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of questions to return in the response. If the value is zero, the service will select a default size. A call might return fewer objects than requested. A non-empty `next_page_token` in the response indicates that more data is available. In the REST JSON response the field is `nextPageToken` (`GoogleCloudContactcenterinsightsV1ListQaQuestionsResponse`). |
| `pageToken` | query | string | no | Optional. The value returned by the last `ListQaQuestionsResponse`. This value indicates that this is a continuation of a prior `ListQaQuestions` call and that the system should return the next page of data. In the REST JSON response the field is `nextPageToken` (`GoogleCloudContactcenterinsightsV1ListQaQuestionsResponse`); pass its value as `pageToken`. |

### `contactcenterinsights.projects.locations.qaScorecards.revisions.qaQuestions.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name of the question. Format: projects/{project}/locations/{location}/qaScorecards/{qa_scorecard}/revisions/{revision}/qaQuestions/{qa_question} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/qaScorecards/{qaScorecardsId}/revisions/{revisionsId}/qaQuestions/{qaQuestionsId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. The list of fields to be updated. All possible fields can be updated by passing `*`, or a subset of the following updateable fields can be provided: \* `abbreviation` \* `answer_choices` \* `answer_instructions` \* `order` \* `question_body` \* `tags` In the REST URL, send each path in lowerCamelCase: `answerChoices`, `answerInstructions`, `questionBody` (see Notes). |

### `contactcenterinsights.projects.locations.qaScorecards.revisions.tuneQaScorecardRevision` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource for new fine tuning job instance. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/qaScorecards/{qaScorecardsId}/revisions/{revisionsId}`. |

### `contactcenterinsights.projects.locations.qaScorecards.revisions.undeploy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the QaScorecardRevision to undeploy. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/qaScorecards/{qaScorecardsId}/revisions/{revisionsId}`. |

### `contactcenterinsights.projects.locations.queryMetrics` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `location` | path | string | yes | Required. The location of the data. "projects/{project}/locations/{location}" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `contactcenterinsights.projects.locations.queryPerformanceOverview` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the conversations to derive performance stats from. "projects/{project}/locations/{location}" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `contactcenterinsights.projects.locations.testCorrelationConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `location` | path | string | yes | Required. The location to test correlation config. Format: projects/{project}/locations/{location} |

### `contactcenterinsights.projects.locations.updateCorrelationConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. Identifier. The resource name of the correlation config./correlationConfig. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/correlationConfig`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The list of fields to be updated. |

### `contactcenterinsights.projects.locations.updateSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. The resource name of the settings resource./settings. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/settings`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `updateMask` | query | string (google-fieldmask) | yes | Required. The list of fields to be updated. |

### `contactcenterinsights.projects.locations.views.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the view. Required. The location to create a view for. Format: `projects/{project}/locations/{location}` (placeholders restored from the `flatPath`; see Notes). |

### `contactcenterinsights.projects.locations.views.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the view to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/views/{viewsId}`. |

### `contactcenterinsights.projects.locations.views.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the view to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/views/{viewsId}`. |

### `contactcenterinsights.projects.locations.views.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the views. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `pageSize` | query | integer (int32) | no | The maximum number of views to return in the response. If this value is zero, the service will select a default size. A call may return fewer objects than requested. A non-empty `next_page_token` in the response indicates that more data is available. In the REST JSON response the field is `nextPageToken` (`GoogleCloudContactcenterinsightsV1ListViewsResponse`). |
| `pageToken` | query | string | no | The value returned by the last `ListViewsResponse`; indicates that this is a continuation of a prior `ListViews` call and the system should return the next page of data. In the REST JSON response the field is `nextPageToken` (`GoogleCloudContactcenterinsightsV1ListViewsResponse`); pass its value as `pageToken`. |

### `contactcenterinsights.projects.locations.views.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. The resource name of the view. Format: projects/{project}/locations/{location}/views/{view} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/views/{viewsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | The list of fields to be updated. |

## Notes

- Generated from the Discovery document(s) v1 of `contactcenterinsights` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/contactcenterinsights.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20261104) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/contactcenterinsights.v1.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/contactcenterinsights/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Not confirmed: the `returnPartialSuccess` description of the `operations.list` methods marked "is the common `google.longrunning` text" keeps the example `projects/example/locations/-` because it matches the method's `flatPath`, but the example comes from the common `google.longrunning` text, and neither the Discovery document nor the official docs used here say whether this API supports `-` in place of a location; the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise".
- Shortened from the Discovery document: the path variables marked "Shortened from the Discovery description, which gives the resource-name format of another route" have a description whose resource-name format is that of another route of the API; the table omits that format and shows the format from the method's `flatPath`, which is the route that the method's URL takes. The original descriptions are in the Discovery documents under Source.
- Added from the official docs: `updateSettings` is limited by this note on the analysis rules page (https://docs.cloud.google.com/gemini-enterprise-cx/insights/analysis-rule): "CX Insights denies any updates to the old analysis configuration settings, and that configuration is disregarded in favor of the analysis rules.".
- Corrected from the Discovery document: the `filter` description of `qaQuestionTags.list` puts a closing backtick after the `revision_id` text and opens the last code span before `qa_question_id` without closing it after the name. The table encloses only each field name.
- Field masks in a REST URL: the descriptions list proto field names in snake_case. In a REST URL the field mask is the JSON form, and the protobuf `field_mask.proto` (tag v33.1, https://github.com/protocolbuffers/protobuf/blob/v33.1/src/google/protobuf/field_mask.proto) says under "JSON Encoding of Field Masks": "In JSON, a field mask is encoded as a single string where paths are separated by a comma. Fields name in each path are converted to/from lower-camel naming conventions.".
- Corrected from the Discovery document: the `parent` description of the `create` methods marked "placeholders restored from the `flatPath`" reads "Format: `projects//locations/` or `projects//locations/`", with the placeholders dropped; the table shows the form of each method's `flatPath`.
- Source inconsistency: the `updateMask` description of `UpdateQaQuestionTagRequest` and of `qaQuestionTags.patch` lists "`qa_question_tag_name` - the name of the tag", but `QaQuestionTag` has `name` and `displayName` and no such field. The type is not in the public protos (https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/contact_center_insights.proto, https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/resources.proto), so which field it stands for is not confirmed. The other listed path, `qaQuestionIds`, is a field of `QaQuestionTag`. No update was sent to the API, so whether the server accepts either path is not measured.
- Corrected from the Discovery document: the ID descriptions marked "digits restored" read "Valid characters are `a-z-`", which contradicts their own regular expression `^[a-z0-9-]{4,64}$`. The [v1 proto at commit `2ebce05`](https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/contact_center_insights.proto) has `[a-z][0-9]-` (lowercase letters, digits and `-`) for `conversation_id`, `qa_question_id`, `qa_scorecard_id` and `qa_scorecard_revision_id`; `qaQuestionTagId` and the `V1alpha1` and `V1main` copies of `UploadConversationRequest` are not in that proto, so for them the correction follows the regular expression of the same description.
- Source: https://contactcenterinsights.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
