---
source: https://contactcenterinsights.googleapis.com/$discovery/rest?version=v1
---

# Contact Center AI Insights API REST API (contactcenterinsights) (part 1/2)

## Signature / Usage

Base URL: `https://contactcenterinsights.googleapis.com`. With this global host, the resource location in the URL is `us-central1`; for a regional instance, change both the host and the location as listed on `regionalization.md` in the insights-quality-export-access category. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `contactcenterinsights.projects.locations.analysisRules.create`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+parent}/analysisRules`
- Creates a analysis rule.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1AnalysisRule`; Response: `GoogleCloudContactcenterinsightsV1AnalysisRule`

### `contactcenterinsights.projects.locations.analysisRules.delete`

- Versions: v1
- `DELETE https://contactcenterinsights.googleapis.com/v1/{+name}`
- Deletes a analysis rule.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `contactcenterinsights.projects.locations.analysisRules.get`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+name}`
- Get a analysis rule.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudContactcenterinsightsV1AnalysisRule`

### `contactcenterinsights.projects.locations.analysisRules.list`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+parent}/analysisRules`
- Lists analysis rules.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudContactcenterinsightsV1ListAnalysisRulesResponse`

### `contactcenterinsights.projects.locations.analysisRules.patch`

- Versions: v1
- `PATCH https://contactcenterinsights.googleapis.com/v1/{+name}`
- Updates a analysis rule.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1AnalysisRule`; Response: `GoogleCloudContactcenterinsightsV1AnalysisRule`

### `contactcenterinsights.projects.locations.assessmentRules.create`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+parent}/assessmentRules`
- Creates an assessment rule.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1AssessmentRule`; Response: `GoogleCloudContactcenterinsightsV1AssessmentRule`

### `contactcenterinsights.projects.locations.assessmentRules.delete`

- Versions: v1
- `DELETE https://contactcenterinsights.googleapis.com/v1/{+name}`
- Deletes an assessment rule.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `contactcenterinsights.projects.locations.assessmentRules.get`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+name}`
- Get an assessment rule.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudContactcenterinsightsV1AssessmentRule`

### `contactcenterinsights.projects.locations.assessmentRules.list`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+parent}/assessmentRules`
- Lists assessment rules.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudContactcenterinsightsV1ListAssessmentRulesResponse`

### `contactcenterinsights.projects.locations.assessmentRules.patch`

- Versions: v1
- `PATCH https://contactcenterinsights.googleapis.com/v1/{+name}`
- Updates an assessment rule.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1AssessmentRule`; Response: `GoogleCloudContactcenterinsightsV1AssessmentRule`

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.conversations.assessments.appeal`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+name}:appeal`
- Appeal an Assessment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1AppealAssessmentRequest`; Response: `GoogleCloudContactcenterinsightsV1Assessment`

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.conversations.assessments.create`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+parent}/assessments`
- Create Assessment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1Assessment`; Response: `GoogleCloudContactcenterinsightsV1Assessment`

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.conversations.assessments.delete`

- Versions: v1
- `DELETE https://contactcenterinsights.googleapis.com/v1/{+name}`
- Delete an Assessment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.conversations.assessments.finalize`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+name}:finalize`
- Finalize an Assessment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1FinalizeAssessmentRequest`; Response: `GoogleCloudContactcenterinsightsV1Assessment`

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.conversations.assessments.get`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+name}`
- Get Assessment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudContactcenterinsightsV1Assessment`

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.conversations.assessments.list`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+parent}/assessments`
- List Assessments.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudContactcenterinsightsV1ListAssessmentsResponse`

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.conversations.assessments.notes.create`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+parent}/notes`
- Create Note.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1Note`; Response: `GoogleCloudContactcenterinsightsV1Note`

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.conversations.assessments.notes.delete`

- Versions: v1
- `DELETE https://contactcenterinsights.googleapis.com/v1/{+name}`
- Deletes a Note.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.conversations.assessments.notes.list`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+parent}/notes`
- List Notes.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudContactcenterinsightsV1ListNotesResponse`

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.conversations.assessments.notes.patch`

- Versions: v1
- `PATCH https://contactcenterinsights.googleapis.com/v1/{+name}`
- Update Note.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1Note`; Response: `GoogleCloudContactcenterinsightsV1Note`

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.conversations.assessments.publish`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+name}:publish`
- Publish an Assessment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1PublishAssessmentRequest`; Response: `GoogleCloudContactcenterinsightsV1Assessment`

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.conversations.calculateStats`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+location}/conversations:calculateStats`
- Gets conversation statistics.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudContactcenterinsightsV1CalculateStatsResponse`

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.conversations.delete`

- Versions: v1
- `DELETE https://contactcenterinsights.googleapis.com/v1/{+name}`
- Deletes a conversation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.conversations.feedbackLabels.create`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+parent}/feedbackLabels`
- Create feedback label.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1FeedbackLabel`; Response: `GoogleCloudContactcenterinsightsV1FeedbackLabel`

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.conversations.feedbackLabels.delete`

- Versions: v1
- `DELETE https://contactcenterinsights.googleapis.com/v1/{+name}`
- Delete feedback label.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.conversations.feedbackLabels.get`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+name}`
- Get feedback label.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudContactcenterinsightsV1FeedbackLabel`

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.conversations.feedbackLabels.list`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+parent}/feedbackLabels`
- List feedback labels.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudContactcenterinsightsV1ListFeedbackLabelsResponse`

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.conversations.feedbackLabels.patch`

- Versions: v1
- `PATCH https://contactcenterinsights.googleapis.com/v1/{+name}`
- Update feedback label.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1FeedbackLabel`; Response: `GoogleCloudContactcenterinsightsV1FeedbackLabel`

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.conversations.generateSignedAudio`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+name}:generateSignedAudio`
- Gets the signed URI for the audio for the given conversation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudContactcenterinsightsV1GenerateConversationSignedAudioResponse`

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.conversations.get`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+name}`
- Gets a conversation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudContactcenterinsightsV1Conversation`

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.conversations.list`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+parent}/conversations`
- Lists conversations.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudContactcenterinsightsV1ListConversationsResponse`

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.create`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+parent}/authorizedViews`
- Create AuthorizedView
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1AuthorizedView`; Response: `GoogleCloudContactcenterinsightsV1AuthorizedView`

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.delete`

- Versions: v1
- `DELETE https://contactcenterinsights.googleapis.com/v1/{+name}`
- Deletes an AuthorizedView.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.generativeInsights`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+location}:generativeInsights`
- Natural language based Insights which powers the next generation of dashboards in Insights. Next generation of QueryMetrics.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1GenerativeInsightsRequest`; Response: `GoogleLongrunningOperation`

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.get`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+name}`
- Get AuthorizedView
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudContactcenterinsightsV1AuthorizedView`

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.getIamPolicy`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleIamV1Policy`

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.list`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+parent}/authorizedViews`
- Lists the AuthorizedViews under the AuthorizedViewSet that `parent` names. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudContactcenterinsightsV1ListAuthorizedViewsResponse`

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.operations.cancel`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.operations.get`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.operations.list`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.patch`

- Versions: v1
- `PATCH https://contactcenterinsights.googleapis.com/v1/{+name}`
- Updates an AuthorizedView.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1AuthorizedView`; Response: `GoogleCloudContactcenterinsightsV1AuthorizedView`

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.queryMetrics`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+location}:queryMetrics`
- Query metrics.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1QueryMetricsRequest`; Response: `GoogleLongrunningOperation`

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.queryPerformanceOverview`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+parent}:queryPerformanceOverview`
- Generates a summary of predefined performance metrics for a set of conversations. Conversations can be specified by specifying a time window and an agent id, for now. The summary includes a comparison of metrics computed for conversations in the previous time period, and also a comparison with peers in the same time period.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1QueryPerformanceOverviewRequest`; Response: `GoogleLongrunningOperation`

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.search`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+parent}/authorizedViews:search`
- Searches the AuthorizedViews under the AuthorizedViewSet that `parent` names. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudContactcenterinsightsV1SearchAuthorizedViewsResponse`

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.setIamPolicy`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy. Can return `NOT_FOUND`, `INVALID_ARGUMENT`, and `PERMISSION_DENIED` errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleIamV1SetIamPolicyRequest`; Response: `GoogleIamV1Policy`

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.testIamPermissions`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a `NOT_FOUND` error. Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleIamV1TestIamPermissionsRequest`; Response: `GoogleIamV1TestIamPermissionsResponse`

### `contactcenterinsights.projects.locations.authorizedViewSets.create`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+parent}/authorizedViewSets`
- Create AuthorizedViewSet
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1AuthorizedViewSet`; Response: `GoogleCloudContactcenterinsightsV1AuthorizedViewSet`

### `contactcenterinsights.projects.locations.authorizedViewSets.delete`

- Versions: v1
- `DELETE https://contactcenterinsights.googleapis.com/v1/{+name}`
- Deletes an AuthorizedViewSet.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `contactcenterinsights.projects.locations.authorizedViewSets.get`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+name}`
- Get AuthorizedViewSet
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudContactcenterinsightsV1AuthorizedViewSet`

### `contactcenterinsights.projects.locations.authorizedViewSets.list`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+parent}/authorizedViewSets`
- List AuthorizedViewSets
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudContactcenterinsightsV1ListAuthorizedViewSetsResponse`

### `contactcenterinsights.projects.locations.authorizedViewSets.patch`

- Versions: v1
- `PATCH https://contactcenterinsights.googleapis.com/v1/{+name}`
- Updates an AuthorizedViewSet.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1AuthorizedViewSet`; Response: `GoogleCloudContactcenterinsightsV1AuthorizedViewSet`

### `contactcenterinsights.projects.locations.autoLabelingRules.create`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+parent}/autoLabelingRules`
- Creates an auto labeling rule.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1AutoLabelingRule`; Response: `GoogleCloudContactcenterinsightsV1AutoLabelingRule`

### `contactcenterinsights.projects.locations.autoLabelingRules.delete`

- Versions: v1
- `DELETE https://contactcenterinsights.googleapis.com/v1/{+name}`
- Deletes an auto labeling rule.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `contactcenterinsights.projects.locations.autoLabelingRules.get`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+name}`
- Gets an auto labeling rule.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudContactcenterinsightsV1AutoLabelingRule`

### `contactcenterinsights.projects.locations.autoLabelingRules.list`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+parent}/autoLabelingRules`
- Lists auto labeling rules.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudContactcenterinsightsV1ListAutoLabelingRulesResponse`

### `contactcenterinsights.projects.locations.autoLabelingRules.patch`

- Versions: v1
- `PATCH https://contactcenterinsights.googleapis.com/v1/{+name}`
- Updates an auto labeling rule.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1AutoLabelingRule`; Response: `GoogleCloudContactcenterinsightsV1AutoLabelingRule`

### `contactcenterinsights.projects.locations.autoLabelingRules.test`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+parent}/autoLabelingRules:test`
- Tests auto labeling rules against a conversation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1TestAutoLabelingRuleRequest`; Response: `GoogleCloudContactcenterinsightsV1TestAutoLabelingRuleResponse`

### `contactcenterinsights.projects.locations.bulkDeleteFeedbackLabels`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+parent}:bulkDeleteFeedbackLabels`
- Delete feedback labels in bulk using a filter.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1BulkDeleteFeedbackLabelsRequest`; Response: `GoogleLongrunningOperation`

### `contactcenterinsights.projects.locations.bulkDownloadFeedbackLabels`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+parent}:bulkDownloadFeedbackLabels`
- Download feedback labels in bulk from an external source. Currently supports exporting Quality AI example conversations with transcripts and question bodies.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1BulkDownloadFeedbackLabelsRequest`; Response: `GoogleLongrunningOperation`

### `contactcenterinsights.projects.locations.bulkUploadFeedbackLabels`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+parent}:bulkUploadFeedbackLabels`
- Upload feedback labels from an external source in bulk. Currently supports labeling Quality AI example conversations.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1BulkUploadFeedbackLabelsRequest`; Response: `GoogleLongrunningOperation`

### `contactcenterinsights.projects.locations.conversations.analyses.create`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+parent}/analyses`
- Creates an analysis. The long running operation is done when the analysis has completed.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1Analysis`; Response: `GoogleLongrunningOperation`

### `contactcenterinsights.projects.locations.conversations.analyses.delete`

- Versions: v1
- `DELETE https://contactcenterinsights.googleapis.com/v1/{+name}`
- Deletes an analysis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `contactcenterinsights.projects.locations.conversations.analyses.get`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+name}`
- Gets an analysis.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudContactcenterinsightsV1Analysis`

### `contactcenterinsights.projects.locations.conversations.analyses.list`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+parent}/analyses`
- Lists analyses.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudContactcenterinsightsV1ListAnalysesResponse`

### `contactcenterinsights.projects.locations.conversations.assessments.appeal`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+name}:appeal`
- Appeal an Assessment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1AppealAssessmentRequest`; Response: `GoogleCloudContactcenterinsightsV1Assessment`

### `contactcenterinsights.projects.locations.conversations.assessments.create`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+parent}/assessments`
- Create Assessment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1Assessment`; Response: `GoogleCloudContactcenterinsightsV1Assessment`

### `contactcenterinsights.projects.locations.conversations.assessments.delete`

- Versions: v1
- `DELETE https://contactcenterinsights.googleapis.com/v1/{+name}`
- Delete an Assessment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `contactcenterinsights.projects.locations.conversations.assessments.finalize`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+name}:finalize`
- Finalize an Assessment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1FinalizeAssessmentRequest`; Response: `GoogleCloudContactcenterinsightsV1Assessment`

### `contactcenterinsights.projects.locations.conversations.assessments.get`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+name}`
- Get Assessment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudContactcenterinsightsV1Assessment`

### `contactcenterinsights.projects.locations.conversations.assessments.list`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+parent}/assessments`
- List Assessments.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudContactcenterinsightsV1ListAssessmentsResponse`

### `contactcenterinsights.projects.locations.conversations.assessments.notes.create`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+parent}/notes`
- Create Note.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1Note`; Response: `GoogleCloudContactcenterinsightsV1Note`

### `contactcenterinsights.projects.locations.conversations.assessments.notes.delete`

- Versions: v1
- `DELETE https://contactcenterinsights.googleapis.com/v1/{+name}`
- Deletes a Note.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `contactcenterinsights.projects.locations.conversations.assessments.notes.list`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+parent}/notes`
- List Notes.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudContactcenterinsightsV1ListNotesResponse`

### `contactcenterinsights.projects.locations.conversations.assessments.notes.patch`

- Versions: v1
- `PATCH https://contactcenterinsights.googleapis.com/v1/{+name}`
- Update Note.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1Note`; Response: `GoogleCloudContactcenterinsightsV1Note`

### `contactcenterinsights.projects.locations.conversations.assessments.publish`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+name}:publish`
- Publish an Assessment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1PublishAssessmentRequest`; Response: `GoogleCloudContactcenterinsightsV1Assessment`

### `contactcenterinsights.projects.locations.conversations.bulkAnalyze`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+parent}/conversations:bulkAnalyze`
- Analyzes multiple conversations in a single request.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1BulkAnalyzeConversationsRequest`; Response: `GoogleLongrunningOperation`

### `contactcenterinsights.projects.locations.conversations.bulkDelete`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+parent}/conversations:bulkDelete`
- Deletes multiple conversations in a single request.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1BulkDeleteConversationsRequest`; Response: `GoogleLongrunningOperation`

### `contactcenterinsights.projects.locations.conversations.calculateStats`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+location}/conversations:calculateStats`
- Gets conversation statistics.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudContactcenterinsightsV1CalculateStatsResponse`

### `contactcenterinsights.projects.locations.conversations.create`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+parent}/conversations`
- Creates a conversation. Note that this method does not support audio transcription or redaction. Use `conversations.upload` instead.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1Conversation`; Response: `GoogleCloudContactcenterinsightsV1Conversation`

### `contactcenterinsights.projects.locations.conversations.delete`

- Versions: v1
- `DELETE https://contactcenterinsights.googleapis.com/v1/{+name}`
- Deletes a conversation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `contactcenterinsights.projects.locations.conversations.feedbackLabels.create`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+parent}/feedbackLabels`
- Create feedback label.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1FeedbackLabel`; Response: `GoogleCloudContactcenterinsightsV1FeedbackLabel`

### `contactcenterinsights.projects.locations.conversations.feedbackLabels.delete`

- Versions: v1
- `DELETE https://contactcenterinsights.googleapis.com/v1/{+name}`
- Delete feedback label.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `contactcenterinsights.projects.locations.conversations.feedbackLabels.get`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+name}`
- Get feedback label.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudContactcenterinsightsV1FeedbackLabel`

### `contactcenterinsights.projects.locations.conversations.feedbackLabels.list`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+parent}/feedbackLabels`
- List feedback labels.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudContactcenterinsightsV1ListFeedbackLabelsResponse`

### `contactcenterinsights.projects.locations.conversations.feedbackLabels.patch`

- Versions: v1
- `PATCH https://contactcenterinsights.googleapis.com/v1/{+name}`
- Update feedback label.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1FeedbackLabel`; Response: `GoogleCloudContactcenterinsightsV1FeedbackLabel`

### `contactcenterinsights.projects.locations.conversations.generateSignedAudio`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+name}:generateSignedAudio`
- Gets the signed URI for the audio for the given conversation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudContactcenterinsightsV1GenerateConversationSignedAudioResponse`

### `contactcenterinsights.projects.locations.conversations.get`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+name}`
- Gets a conversation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudContactcenterinsightsV1Conversation`

### `contactcenterinsights.projects.locations.conversations.ingest`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+parent}/conversations:ingest`
- Imports conversations and processes them according to the user's configuration.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1IngestConversationsRequest`; Response: `GoogleLongrunningOperation`

### `contactcenterinsights.projects.locations.conversations.list`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+parent}/conversations`
- Lists conversations.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudContactcenterinsightsV1ListConversationsResponse`

### `contactcenterinsights.projects.locations.conversations.patch`

- Versions: v1
- `PATCH https://contactcenterinsights.googleapis.com/v1/{+name}`
- Updates a conversation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1Conversation`; Response: `GoogleCloudContactcenterinsightsV1Conversation`

### `contactcenterinsights.projects.locations.conversations.sample`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+parent}/conversations:sample`
- Samples conversations based on user configuration and handles the sampled conversations for different use cases.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1SampleConversationsRequest`; Response: `GoogleLongrunningOperation`

### `contactcenterinsights.projects.locations.conversations.segments.bulkAnalyze`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+parent}/segments:bulkAnalyze`
- Analyzes multiple conversations in a single request.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1BulkAnalyzeConversationsRequest`; Response: `GoogleLongrunningOperation`

### `contactcenterinsights.projects.locations.conversations.upload`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+parent}/conversations:upload`
- Create a long-running conversation upload operation. This method differs from `CreateConversation` by allowing audio transcription and optional DLP redaction.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1UploadConversationRequest`; Response: `GoogleLongrunningOperation`

### `contactcenterinsights.projects.locations.dashboards.create`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+parent}/dashboards`
- Creates a Dashboard.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1Dashboard`; Response: `GoogleCloudContactcenterinsightsV1Dashboard`

### `contactcenterinsights.projects.locations.dashboards.delete`

- Versions: v1
- `DELETE https://contactcenterinsights.googleapis.com/v1/{+name}`
- Deletes a Dashboard.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `contactcenterinsights.projects.locations.dashboards.get`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+name}`
- Gets a Dashboard.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudContactcenterinsightsV1Dashboard`

### `contactcenterinsights.projects.locations.dashboards.list`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+parent}/dashboards`
- Lists Dashboards.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudContactcenterinsightsV1ListDashboardsResponse`

### `contactcenterinsights.projects.locations.dashboards.patch`

- Versions: v1
- `PATCH https://contactcenterinsights.googleapis.com/v1/{+name}`
- Updates a Dashboard.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1Dashboard`; Response: `GoogleCloudContactcenterinsightsV1Dashboard`

### `contactcenterinsights.projects.locations.datasets.bulkDeleteFeedbackLabels`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+parent}:bulkDeleteFeedbackLabels`
- Delete feedback labels in bulk using a filter.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1BulkDeleteFeedbackLabelsRequest`; Response: `GoogleLongrunningOperation`

### `contactcenterinsights.projects.locations.datasets.bulkDownloadFeedbackLabels`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+parent}:bulkDownloadFeedbackLabels`
- Download feedback labels in bulk from an external source. Currently supports exporting Quality AI example conversations with transcripts and question bodies.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1BulkDownloadFeedbackLabelsRequest`; Response: `GoogleLongrunningOperation`

### `contactcenterinsights.projects.locations.datasets.bulkUploadFeedbackLabels`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+parent}:bulkUploadFeedbackLabels`
- Upload feedback labels from an external source in bulk. Currently supports labeling Quality AI example conversations.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1BulkUploadFeedbackLabelsRequest`; Response: `GoogleLongrunningOperation`

### `contactcenterinsights.projects.locations.datasets.conversations.bulkDelete`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+parent}/conversations:bulkDelete`
- Deletes multiple conversations in a single request.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1BulkDeleteConversationsRequest`; Response: `GoogleLongrunningOperation`

### `contactcenterinsights.projects.locations.datasets.conversations.calculateStats`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+location}/conversations:calculateStats`
- Gets conversation statistics.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1CalculateStatsRequest`; Response: `GoogleCloudContactcenterinsightsV1CalculateStatsResponse`

### `contactcenterinsights.projects.locations.datasets.conversations.delete`

- Versions: v1
- `DELETE https://contactcenterinsights.googleapis.com/v1/{+name}`
- Deletes a conversation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `contactcenterinsights.projects.locations.datasets.conversations.feedbackLabels.create`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+parent}/feedbackLabels`
- Create feedback label.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1FeedbackLabel`; Response: `GoogleCloudContactcenterinsightsV1FeedbackLabel`

### `contactcenterinsights.projects.locations.datasets.conversations.feedbackLabels.delete`

- Versions: v1
- `DELETE https://contactcenterinsights.googleapis.com/v1/{+name}`
- Delete feedback label.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `contactcenterinsights.projects.locations.datasets.conversations.feedbackLabels.get`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+name}`
- Get feedback label.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudContactcenterinsightsV1FeedbackLabel`

### `contactcenterinsights.projects.locations.datasets.conversations.feedbackLabels.list`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+parent}/feedbackLabels`
- List feedback labels.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudContactcenterinsightsV1ListFeedbackLabelsResponse`

### `contactcenterinsights.projects.locations.datasets.conversations.feedbackLabels.patch`

- Versions: v1
- `PATCH https://contactcenterinsights.googleapis.com/v1/{+name}`
- Update feedback label.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1FeedbackLabel`; Response: `GoogleCloudContactcenterinsightsV1FeedbackLabel`

### `contactcenterinsights.projects.locations.datasets.conversations.generateSignedAudio`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+name}:generateSignedAudio`
- Gets the signed URI for the audio for the given conversation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudContactcenterinsightsV1GenerateConversationSignedAudioResponse`

### `contactcenterinsights.projects.locations.datasets.conversations.get`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+name}`
- Gets a conversation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudContactcenterinsightsV1Conversation`

### `contactcenterinsights.projects.locations.datasets.conversations.ingest`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+parent}/conversations:ingest`
- Imports conversations and processes them according to the user's configuration.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1IngestConversationsRequest`; Response: `GoogleLongrunningOperation`

### `contactcenterinsights.projects.locations.datasets.conversations.list`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+parent}/conversations`
- Lists conversations.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudContactcenterinsightsV1ListConversationsResponse`

### `contactcenterinsights.projects.locations.datasets.conversations.sample`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+parent}/conversations:sample`
- Samples conversations based on user configuration and handles the sampled conversations for different use cases.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1SampleConversationsRequest`; Response: `GoogleLongrunningOperation`

### `contactcenterinsights.projects.locations.datasets.create`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+parent}/datasets`
- Creates a dataset.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1Dataset`; Response: `GoogleCloudContactcenterinsightsV1Dataset`

### `contactcenterinsights.projects.locations.datasets.delete`

- Versions: v1
- `DELETE https://contactcenterinsights.googleapis.com/v1/{+name}`
- Delete a dataset.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `contactcenterinsights.projects.locations.datasets.get`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+name}`
- Gets a dataset.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudContactcenterinsightsV1Dataset`

### `contactcenterinsights.projects.locations.datasets.insightsdata.export`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+parent}/insightsdata:export`
- Export insights data to a destination defined in the request body.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1ExportInsightsDataRequest`; Response: `GoogleLongrunningOperation`

### `contactcenterinsights.projects.locations.datasets.list`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+parent}/datasets`
- List datasets matching the input.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudContactcenterinsightsV1ListDatasetsResponse`

### `contactcenterinsights.projects.locations.datasets.listAllFeedbackLabels`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+parent}:listAllFeedbackLabels`
- Lists feedback labels through the route whose `parent` names a dataset. The result scope of this route is not documented; for a project-wide list, use `contactcenterinsights.projects.locations.listAllFeedbackLabels`. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudContactcenterinsightsV1ListAllFeedbackLabelsResponse`

### `contactcenterinsights.projects.locations.datasets.patch`

- Versions: v1
- `PATCH https://contactcenterinsights.googleapis.com/v1/{+name}`
- Updates a dataset.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1Dataset`; Response: `GoogleCloudContactcenterinsightsV1Dataset`

### `contactcenterinsights.projects.locations.encryptionSpec.initialize`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+name}:initialize`
- Initializes a location-level encryption key specification. An error will result if the location has resources already created before the initialization. After the encryption specification is initialized at a location, it is immutable and all newly created resources under the location will be encrypted with the existing specification.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1InitializeEncryptionSpecRequest`; Response: `GoogleLongrunningOperation`

### `contactcenterinsights.projects.locations.generativeInsights`

- Versions: v1
- `POST https://contactcenterinsights.googleapis.com/v1/{+location}:generativeInsights`
- Natural language based Insights which powers the next generation of dashboards in Insights. Next generation of QueryMetrics.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudContactcenterinsightsV1GenerativeInsightsRequest`; Response: `GoogleLongrunningOperation`

### `contactcenterinsights.projects.locations.getCorrelationConfig`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+name}`
- Gets correlation config.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudContactcenterinsightsV1CorrelationConfig`

### `contactcenterinsights.projects.locations.getEncryptionSpec`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+name}`
- Gets location-level encryption key specification.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudContactcenterinsightsV1EncryptionSpec`

### `contactcenterinsights.projects.locations.getSettings`

- Versions: v1
- `GET https://contactcenterinsights.googleapis.com/v1/{+name}`
- Gets project-level settings.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudContactcenterinsightsV1Settings`

### Example request

Generated from the Discovery entry of `contactcenterinsights.projects.locations.analysisRules.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. This block shows the HTTP form only. To run it from a shell, start from the REST example under "Create an analysis" on `create-analyze-conversation-api.md` in the insights-ingest-analysis category: keep `set +x`, `set +a`, `unset TOKEN`, the token command and `curl -q --fail-with-body`, change the HTTP method, the URL and the request body (remove `-d` and `Content-Type` for a method without a body), and replace its response check with one for this method. With the global host shown here, `LOCATION` is `us-central1`; for a regional instance, change both the host and `LOCATION` as listed on `regionalization.md` in the insights-quality-export-access category. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/projects/PROJECT/locations/LOCATION/analysisRules/ANALYSIS_RULE HTTP/1.1
Host: contactcenterinsights.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `contactcenterinsights.projects.locations.analysisRules.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the analysis rule. Required. The location to create a analysis rule for. Format: `projects/{project}/locations/{location}` (placeholders restored from the `flatPath`; see Notes). |

### `contactcenterinsights.projects.locations.analysisRules.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the analysis rule to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/analysisRules/{analysisRulesId}`. |

### `contactcenterinsights.projects.locations.analysisRules.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the AnalysisRule to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/analysisRules/{analysisRulesId}`. |

### `contactcenterinsights.projects.locations.analysisRules.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the analysis rules. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of analysis rule to return in the response. If this value is zero, the service will select a default size. A call may return fewer objects than requested. A non-empty `next_page_token` in the response indicates that more data is available. In the REST JSON response the field is `nextPageToken` (`GoogleCloudContactcenterinsightsV1ListAnalysisRulesResponse`). |
| `pageToken` | query | string | no | Optional. The value returned by the last `ListAnalysisRulesResponse`; indicates that this is a continuation of a prior `ListAnalysisRules` call and the system should return the next page of data. In the REST JSON response the field is `nextPageToken` (`GoogleCloudContactcenterinsightsV1ListAnalysisRulesResponse`); pass its value as `pageToken`. |

### `contactcenterinsights.projects.locations.analysisRules.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name of the analysis rule. Format: projects/{project}/locations/{location}/analysisRules/{analysis_rule} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/analysisRules/{analysisRulesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The list of fields to be updated. If the update_mask is not provided, the update will be applied to all fields. |

### `contactcenterinsights.projects.locations.assessmentRules.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the assessment rule. Required. The location to create a assessment rule for. Format: `projects/{project}/locations/{location}` (placeholders restored from the `flatPath`; see Notes). |
| `assessmentRuleId` | query | string | no | Optional. A unique ID for the new AssessmentRule. This ID will become the final component of the AssessmentRule's resource name. If no ID is specified, a server-generated ID will be used. This value should be 4-64 characters and must match the regular expression `^[a-z]([a-z0-9-]{0,61}[a-z0-9])?$`. Send an ID of 4-63 characters that matches the pattern: the pattern accepts 1-63 characters, while the text says 4-64 (source inconsistency; see Notes). |

### `contactcenterinsights.projects.locations.assessmentRules.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the assessment rule to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/assessmentRules/{assessmentRulesId}`. |

### `contactcenterinsights.projects.locations.assessmentRules.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the assessment rule to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/assessmentRules/{assessmentRulesId}`. |

### `contactcenterinsights.projects.locations.assessmentRules.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the assessment rules. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of assessment rule to return in the response. If this value is zero, the service will select a default size. A call may return fewer objects than requested. A non-empty `next_page_token` in the response indicates that more data is available. In the REST JSON response the field is `nextPageToken` (`GoogleCloudContactcenterinsightsV1ListAssessmentRulesResponse`). |
| `pageToken` | query | string | no | Optional. The value returned by the last `ListAssessmentRulesResponse`; indicates that this is a continuation of a prior `ListAssessmentRules` call and the system should return the next page of data. In the REST JSON response the field is `nextPageToken` (`GoogleCloudContactcenterinsightsV1ListAssessmentRulesResponse`); pass its value as `pageToken`. |

### `contactcenterinsights.projects.locations.assessmentRules.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name of the assessment rule. Format: projects/{project}/locations/{location}/assessmentRules/{assessment_rule} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/assessmentRules/{assessmentRulesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The list of fields to be updated. If the update_mask is not provided, the update will be applied to all fields. |

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.conversations.assessments.appeal` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the assessment to appeal. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/authorizedViewSets/{authorizedViewSetsId}/authorizedViews/{authorizedViewsId}/conversations/{conversationsId}/assessments/{assessmentsId}`. |

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.conversations.assessments.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the assessment. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/authorizedViewSets/{authorizedViewSetsId}/authorizedViews/{authorizedViewsId}/conversations/{conversationsId}`. |

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.conversations.assessments.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the assessment to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/authorizedViewSets/{authorizedViewSetsId}/authorizedViews/{authorizedViewsId}/conversations/{conversationsId}/assessments/{assessmentsId}`. |
| `force` | query | boolean | no | Optional. If set to true, all of this assessment's notes will also be deleted. Otherwise, the request will only succeed if it has no notes. |

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.conversations.assessments.finalize` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the assessment to finalize. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/authorizedViewSets/{authorizedViewSetsId}/authorizedViews/{authorizedViewsId}/conversations/{conversationsId}/assessments/{assessmentsId}`. |

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.conversations.assessments.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the assessment to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/authorizedViewSets/{authorizedViewSetsId}/authorizedViews/{authorizedViewsId}/conversations/{conversationsId}/assessments/{assessmentsId}`. |

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.conversations.assessments.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the assessments. To list all assessments in a location, substitute the conversation ID with a '-' character. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/authorizedViewSets/{authorizedViewSetsId}/authorizedViews/{authorizedViewsId}/conversations/{conversationsId}`. |
| `filter` | query | string | no | Optional. A filter to reduce results to a specific subset. Supported filters include: \* `state` - The state of the assessment \* `agent_info.agent_id` - The ID of the agent the assessment is for |
| `pageSize` | query | integer (int32) | no | The maximum number of assessments to list. If zero, the service will select a default size. A call may return fewer objects than requested. A non-empty `next_page_token` in the response indicates that more data is available. In the REST JSON response the field is `nextPageToken` (`GoogleCloudContactcenterinsightsV1ListAssessmentsResponse`). |
| `pageToken` | query | string | no | Optional. The value returned by the last `ListAssessmentsResponse`; indicates that this is a continuation of a prior `ListAssessments` call (method name corrected; see Notes) and the system should return the next page of data. In the REST JSON response the field is `nextPageToken` (`GoogleCloudContactcenterinsightsV1ListAssessmentsResponse`); pass its value as `pageToken`. |

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.conversations.assessments.notes.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the note. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/authorizedViewSets/{authorizedViewSetsId}/authorizedViews/{authorizedViewsId}/conversations/{conversationsId}/assessments/{assessmentsId}`. |

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.conversations.assessments.notes.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the note to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/authorizedViewSets/{authorizedViewSetsId}/authorizedViews/{authorizedViewsId}/conversations/{conversationsId}/assessments/{assessmentsId}/notes/{notesId}`. |

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.conversations.assessments.notes.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the notes. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/authorizedViewSets/{authorizedViewSetsId}/authorizedViews/{authorizedViewsId}/conversations/{conversationsId}/assessments/{assessmentsId}`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of notes to return in the response. If zero the service will select a default size. A call might return fewer objects than requested. A non-empty `next_page_token` in the response indicates that more data is available. In the REST JSON response the field is `nextPageToken` (`GoogleCloudContactcenterinsightsV1ListNotesResponse`). |
| `pageToken` | query | string | no | Optional. The value returned by the last `ListNotesResponse`. This value indicates that this is a continuation of a prior `ListNotes` call and that the system should return the next page of data. In the REST JSON response the field is `nextPageToken` (`GoogleCloudContactcenterinsightsV1ListNotesResponse`); pass its value as `pageToken`. |

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.conversations.assessments.notes.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name of the note. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/authorizedViewSets/{authorizedViewSetsId}/authorizedViews/{authorizedViewsId}/conversations/{conversationsId}/assessments/{assessmentsId}/notes/{notesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The list of fields to be updated. If the update_mask is empty, all updateable fields will be updated. Acceptable fields include: \* `content` |

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.conversations.assessments.publish` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the assessment to publish. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/authorizedViewSets/{authorizedViewSetsId}/authorizedViews/{authorizedViewsId}/conversations/{conversationsId}/assessments/{assessmentsId}`. |

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.conversations.calculateStats` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `location` | path | string | yes | Required. The location of the conversations. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/authorizedViewSets/{authorizedViewSetsId}/authorizedViews/{authorizedViewsId}`. |
| `filter` | query | string | no | A filter to reduce results to a specific subset. This field is useful for getting statistics about conversations with specific properties. |

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.conversations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the conversation to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/authorizedViewSets/{authorizedViewSetsId}/authorizedViews/{authorizedViewsId}/conversations/{conversationsId}`. |
| `force` | query | boolean | no | If set to true, all of this conversation's analyses will also be deleted. Otherwise, the request will only succeed if the conversation has no analyses. |

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.conversations.feedbackLabels.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the feedback label. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/authorizedViewSets/{authorizedViewSetsId}/authorizedViews/{authorizedViewsId}/conversations/{conversationsId}`. |
| `feedbackLabelId` | query | string | no | Optional. The ID of the feedback label to create. If one is not specified it will be generated by the server. |

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.conversations.feedbackLabels.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the feedback label to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/authorizedViewSets/{authorizedViewSetsId}/authorizedViews/{authorizedViewsId}/conversations/{conversationsId}/feedbackLabels/{feedbackLabelsId}`. |

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.conversations.feedbackLabels.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the feedback label to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/authorizedViewSets/{authorizedViewSetsId}/authorizedViews/{authorizedViewsId}/conversations/{conversationsId}/feedbackLabels/{feedbackLabelsId}`. |

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.conversations.feedbackLabels.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the feedback labels. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/authorizedViewSets/{authorizedViewSetsId}/authorizedViews/{authorizedViewsId}/conversations/{conversationsId}`. |
| `filter` | query | string | no | Optional. A filter to reduce results to a specific subset. Supports disjunctions (OR) and conjunctions (AND). Automatically sorts by conversation ID. To sort by all feedback labels in a project see ListAllFeedbackLabels. Supported fields: \* `issue_model_id` \* `qa_question_id` \* `qa_scorecard_id` \* `min_create_time` \* `max_create_time` \* `min_update_time` \* `max_update_time` \* `feedback_label_type`: QUALITY_AI, TOPIC_MODELING |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of feedback labels to return in the response. A valid page size ranges from 0 to 100,000 inclusive. If the page size is zero or unspecified, a default page size of 100 will be chosen. Note that a call might return fewer results than the requested page size. |
| `pageToken` | query | string | no | Optional. The value returned by the last `ListFeedbackLabelsResponse`. This value indicates that this is a continuation of a prior `ListFeedbackLabels` call and that the system should return the next page of data. In the REST JSON response the field is `nextPageToken` (`GoogleCloudContactcenterinsightsV1ListFeedbackLabelsResponse`); pass its value as `pageToken`. |

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.conversations.feedbackLabels.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. Resource name of the FeedbackLabel. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/authorizedViewSets/{authorizedViewSetsId}/authorizedViews/{authorizedViewsId}/conversations/{conversationsId}/feedbackLabels/{feedbackLabelsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `updateMask` | query | string (google-fieldmask) | yes | Required. The list of fields to be updated. |

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.conversations.generateSignedAudio` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the conversation to sign. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/authorizedViewSets/{authorizedViewSetsId}/authorizedViews/{authorizedViewsId}/conversations/{conversationsId}`. |

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.conversations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the conversation to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/authorizedViewSets/{authorizedViewSetsId}/authorizedViews/{authorizedViewsId}/conversations/{conversationsId}`. |
| `view` | query | string enum | no | The level of details of the conversation. Default is `FULL`. Values: `CONVERSATION_VIEW_UNSPECIFIED`, `FULL`, `BASIC`, `FULL_WITH_STRUCTURED_TRANSCRIPT`. `CONVERSATION_VIEW_UNSPECIFIED` defaults to `FULL`. |

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.conversations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the conversation. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/authorizedViewSets/{authorizedViewSetsId}/authorizedViews/{authorizedViewsId}`. |
| `filter` | query | string | no | A filter to reduce results to a specific subset. Useful for querying conversations with specific properties. |
| `orderBy` | query | string | no | Optional. The attribute by which to order conversations in the response. If empty, conversations will be ordered by descending creation time. Supported values are one of the following: \* create_time \* customer_satisfaction_rating \* duration \* latest_analysis \* start_time \* turn_count The default sort order is ascending. To specify order, append `asc` or `desc` (`create_time desc`). For more details, see Google AIPs Ordering (https://google.aip.dev/132#ordering). |
| `pageSize` | query | integer (int32) | no | The maximum number of conversations to return in the response. A valid page size ranges from 0 to 100,000 inclusive. If the page size is zero or unspecified, a default page size of 100 will be chosen. Note that a call might return fewer results than the requested page size. |
| `pageToken` | query | string | no | The value returned by the last `ListConversationsResponse`. This value indicates that this is a continuation of a prior `ListConversations` call and that the system should return the next page of data. In the REST JSON response the field is `nextPageToken` (`GoogleCloudContactcenterinsightsV1ListConversationsResponse`); pass its value as `pageToken`. |
| `view` | query | string enum | no | The level of details of the conversation. Default is `BASIC`. Values: `CONVERSATION_VIEW_UNSPECIFIED`, `FULL`, `BASIC`, `FULL_WITH_STRUCTURED_TRANSCRIPT`. `CONVERSATION_VIEW_UNSPECIFIED` defaults to `BASIC`. |

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the AuthorizedView. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/authorizedViewSets/{authorizedViewSetsId}`. |
| `authorizedViewId` | query | string | no | Optional. A unique ID for the new AuthorizedView. This ID will become the final component of the AuthorizedView's resource name. If no ID is specified, a server-generated ID will be used. This value should be 4-64 characters and must match the regular expression `^[a-z]([a-z0-9-]{0,61}[a-z0-9])?$`. See https://google.aip.dev/122#resource-id-segments Send an ID of 4-63 characters that matches the pattern: the pattern accepts 1-63 characters, while the text says 4-64 (source inconsistency; see Notes). |

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the AuthorizedView to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/authorizedViewSets/{authorizedViewSetsId}/authorizedViews/{authorizedViewsId}`. |

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.generativeInsights` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `location` | path | string | yes | Required. The location of the data. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/authorizedViewSets/{authorizedViewSetsId}/authorizedViews/{authorizedViewsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the AuthorizedView to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/authorizedViewSets/{authorizedViewSetsId}/authorizedViews/{authorizedViewsId}`. |

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/authorizedViewSets/{authorizedViewSetsId}/authorizedViews/{authorizedViewsId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the AuthorizedViews. If the parent is set to `-`, all AuthorizedViews under the location will be returned. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/authorizedViewSets/{authorizedViewSetsId}`. |
| `filter` | query | string | no | Optional. The filter expression to filter authorized views listed in the response. |
| `orderBy` | query | string | no | Optional. The order by expression to order authorized views listed in the response. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of view to return in the response. If the value is zero, the service will select a default size. A call might return fewer objects than requested. A non-empty `next_page_token` in the response indicates that more data is available. In the REST JSON response the field is `nextPageToken` (`GoogleCloudContactcenterinsightsV1ListAuthorizedViewsResponse`). |
| `pageToken` | query | string | no | Optional. The value returned by the last `ListAuthorizedViewsResponse`. This value indicates that this is a continuation of a prior `ListAuthorizedViews` call and that the system should return the next page of data. In the REST JSON response the field is `nextPageToken` (`GoogleCloudContactcenterinsightsV1ListAuthorizedViewsResponse`); pass its value as `pageToken`. |

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/authorizedViewSets/{authorizedViewSetsId}/authorizedViews/{authorizedViewsId}/operations/{operationsId}`. |

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/authorizedViewSets/{authorizedViewSetsId}/authorizedViews/{authorizedViewsId}/operations/{operationsId}`. |

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/authorizedViewSets/{authorizedViewSetsId}/authorizedViews/{authorizedViewsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name of the AuthorizedView. Format: projects/{project}/locations/{location}/authorizedViewSets/{authorized_view_set}/authorizedViews/{authorized_view} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/authorizedViewSets/{authorizedViewSetsId}/authorizedViews/{authorizedViewsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The list of fields to be updated. All possible fields can be updated by passing `*`, or a subset of the following updateable fields can be provided: \* `conversation_filter` \* `display_name` In the REST URL, send each path in lowerCamelCase: `conversationFilter`, `displayName` (see Notes). |

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.queryMetrics` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `location` | path | string | yes | Required. The location of the data. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/authorizedViewSets/{authorizedViewSetsId}/authorizedViews/{authorizedViewsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.queryPerformanceOverview` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the conversations to derive performance stats from. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/authorizedViewSets/{authorizedViewSetsId}/authorizedViews/{authorizedViewsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.search` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the AuthorizedViews. If the parent is set to `-`, all AuthorizedViews under the location will be returned. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/authorizedViewSets/{authorizedViewSetsId}`. |
| `orderBy` | query | string | no | Optional. The order by expression to order authorized views listed in the response. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of view to return in the response. If the value is zero, the service will select a default size. A call might return fewer objects than requested. A non-empty `next_page_token` in the response indicates that more data is available. In the REST JSON response the field is `nextPageToken` (`GoogleCloudContactcenterinsightsV1SearchAuthorizedViewsResponse`). |
| `pageToken` | query | string | no | Optional. The value returned by the last `SearchAuthorizedViewsResponse`. This value indicates that this is a continuation of a prior `SearchAuthorizedViews` call (method name corrected; see Notes) and that the system should return the next page of data. In the REST JSON response the field is `nextPageToken` (`GoogleCloudContactcenterinsightsV1SearchAuthorizedViewsResponse`); pass its value as `pageToken`. |
| `query` | query | string | no | Optional. The query expression to search authorized views. |

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/authorizedViewSets/{authorizedViewSetsId}/authorizedViews/{authorizedViewsId}`. |

### `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/authorizedViewSets/{authorizedViewSetsId}/authorizedViews/{authorizedViewsId}`. |

### `contactcenterinsights.projects.locations.authorizedViewSets.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the AuthorizedViewSet. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `authorizedViewSetId` | query | string | no | Optional. A unique ID for the new AuthorizedViewSet. This ID will become the final component of the AuthorizedViewSet's resource name. If no ID is specified, a server-generated ID will be used. This value should be 4-64 characters and must match the regular expression `^[a-z]([a-z0-9-]{0,61}[a-z0-9])?$`. See https://google.aip.dev/122#resource-id-segments Send an ID of 4-63 characters that matches the pattern: the pattern accepts 1-63 characters, while the text says 4-64 (source inconsistency; see Notes). |

### `contactcenterinsights.projects.locations.authorizedViewSets.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the AuthorizedViewSet to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/authorizedViewSets/{authorizedViewSetsId}`. |
| `force` | query | boolean | no | Optional. If set to true, all of this AuthorizedViewSet's child resources will also be deleted. Otherwise, the request will only succeed if it has none. |

### `contactcenterinsights.projects.locations.authorizedViewSets.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the AuthorizedViewSet to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/authorizedViewSets/{authorizedViewSetsId}`. |

### `contactcenterinsights.projects.locations.authorizedViewSets.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the AuthorizedViewSets. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | Optional. The filter expression to filter authorized view sets listed in the response. |
| `orderBy` | query | string | no | Optional. The order by expression to order authorized view sets listed in the response. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of view sets to return in the response. If the value is zero, the service will select a default size. A call might return fewer objects than requested. A non-empty `next_page_token` in the response indicates that more data is available. In the REST JSON response the field is `nextPageToken` (`GoogleCloudContactcenterinsightsV1ListAuthorizedViewSetsResponse`). |
| `pageToken` | query | string | no | Optional. The value returned by the last `ListAuthorizedViewSetsResponse`. This value indicates that this is a continuation of a prior `ListAuthorizedViewSets` call and that the system should return the next page of data. In the REST JSON response the field is `nextPageToken` (`GoogleCloudContactcenterinsightsV1ListAuthorizedViewSetsResponse`); pass its value as `pageToken`. |

### `contactcenterinsights.projects.locations.authorizedViewSets.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name of the AuthorizedViewSet. Format: projects/{project}/locations/{location}/authorizedViewSets/{authorized_view_set} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/authorizedViewSets/{authorizedViewSetsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The list of fields to be updated. All possible fields can be updated by passing `*`, or a subset of the following updateable fields can be provided: \* `display_name` In the REST URL, send each path in lowerCamelCase: `displayName` (see Notes). |

### `contactcenterinsights.projects.locations.autoLabelingRules.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project and location to create the auto labeling rule in. Format: projects/{project}/locations/{location} |
| `autoLabelingRuleId` | query | string | yes | Required. The ID to use for the auto labeling rule, which will become the final component of the auto labeling rule's resource name. |

### `contactcenterinsights.projects.locations.autoLabelingRules.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the auto labeling rule to delete. Format: projects/{project}/locations/{location}/autoLabelingRules/{auto_labeling_rule} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/autoLabelingRules/{autoLabelingRulesId}`. |

### `contactcenterinsights.projects.locations.autoLabelingRules.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the auto labeling rule to get. Format: projects/{project}/locations/{location}/autoLabelingRules/{auto_labeling_rule} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/autoLabelingRules/{autoLabelingRulesId}`. |

### `contactcenterinsights.projects.locations.autoLabelingRules.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project and location to list auto labeling rules from. Format: projects/{project}/locations/{location} |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of auto labeling rules to return in a single response. If unspecified, at most 100 rules will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | Optional. The next_page_token value returned from a previous List request, if any. In the REST JSON response the field is `nextPageToken` (`GoogleCloudContactcenterinsightsV1ListAutoLabelingRulesResponse`); pass its value as `pageToken`. |

### `contactcenterinsights.projects.locations.autoLabelingRules.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name of the auto-labeling rule. Format: projects/{project}/locations/{location}/autoLabelingRules/{auto_labeling_rule} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/autoLabelingRules/{autoLabelingRulesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The list of fields to be updated. |

### `contactcenterinsights.projects.locations.autoLabelingRules.test` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent project and location. Format: projects/{project}/locations/{location} |

### `contactcenterinsights.projects.locations.bulkDeleteFeedbackLabels` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the existing feedback labels to delete (corrected; see Notes). Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `contactcenterinsights.projects.locations.bulkDownloadFeedbackLabels` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the existing feedback labels to download (corrected; see Notes). Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `contactcenterinsights.projects.locations.bulkUploadFeedbackLabels` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource for new feedback labels. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `contactcenterinsights.projects.locations.conversations.analyses.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the analysis. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/conversations/{conversationsId}`. |

### `contactcenterinsights.projects.locations.conversations.analyses.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the analysis to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/conversations/{conversationsId}/analyses/{analysesId}`. |

### `contactcenterinsights.projects.locations.conversations.analyses.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the analysis to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/conversations/{conversationsId}/analyses/{analysesId}`. |

### `contactcenterinsights.projects.locations.conversations.analyses.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the analyses. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/conversations/{conversationsId}`. |
| `filter` | query | string | no | A filter to reduce results to a specific subset. Useful for querying conversations with specific properties. |
| `pageSize` | query | integer (int32) | no | The maximum number of analyses to return in the response. If this value is zero, the service will select a default size. A call might return fewer objects than requested. A non-empty `next_page_token` in the response indicates that more data is available. In the REST JSON response the field is `nextPageToken` (`GoogleCloudContactcenterinsightsV1ListAnalysesResponse`). |
| `pageToken` | query | string | no | The value returned by the last `ListAnalysesResponse`; indicates that this is a continuation of a prior `ListAnalyses` call and the system should return the next page of data. In the REST JSON response the field is `nextPageToken` (`GoogleCloudContactcenterinsightsV1ListAnalysesResponse`); pass its value as `pageToken`. |

### `contactcenterinsights.projects.locations.conversations.assessments.appeal` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the assessment to appeal. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/conversations/{conversationsId}/assessments/{assessmentsId}`. |

### `contactcenterinsights.projects.locations.conversations.assessments.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the assessment. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/conversations/{conversationsId}`. |

### `contactcenterinsights.projects.locations.conversations.assessments.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the assessment to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/conversations/{conversationsId}/assessments/{assessmentsId}`. |
| `force` | query | boolean | no | Optional. If set to true, all of this assessment's notes will also be deleted. Otherwise, the request will only succeed if it has no notes. |

### `contactcenterinsights.projects.locations.conversations.assessments.finalize` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the assessment to finalize. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/conversations/{conversationsId}/assessments/{assessmentsId}`. |

### `contactcenterinsights.projects.locations.conversations.assessments.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the assessment to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/conversations/{conversationsId}/assessments/{assessmentsId}`. |

### `contactcenterinsights.projects.locations.conversations.assessments.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the assessments. To list all assessments in a location, substitute the conversation ID with a '-' character. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/conversations/{conversationsId}`. |
| `filter` | query | string | no | Optional. A filter to reduce results to a specific subset. Supported filters include: \* `state` - The state of the assessment \* `agent_info.agent_id` - The ID of the agent the assessment is for |
| `pageSize` | query | integer (int32) | no | The maximum number of assessments to list. If zero, the service will select a default size. A call may return fewer objects than requested. A non-empty `next_page_token` in the response indicates that more data is available. In the REST JSON response the field is `nextPageToken` (`GoogleCloudContactcenterinsightsV1ListAssessmentsResponse`). |
| `pageToken` | query | string | no | Optional. The value returned by the last `ListAssessmentsResponse`; indicates that this is a continuation of a prior `ListAssessments` call (method name corrected; see Notes) and the system should return the next page of data. In the REST JSON response the field is `nextPageToken` (`GoogleCloudContactcenterinsightsV1ListAssessmentsResponse`); pass its value as `pageToken`. |

### `contactcenterinsights.projects.locations.conversations.assessments.notes.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the note. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/conversations/{conversationsId}/assessments/{assessmentsId}`. |

### `contactcenterinsights.projects.locations.conversations.assessments.notes.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the note to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/conversations/{conversationsId}/assessments/{assessmentsId}/notes/{notesId}`. |

### `contactcenterinsights.projects.locations.conversations.assessments.notes.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the notes. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/conversations/{conversationsId}/assessments/{assessmentsId}`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of notes to return in the response. If zero the service will select a default size. A call might return fewer objects than requested. A non-empty `next_page_token` in the response indicates that more data is available. In the REST JSON response the field is `nextPageToken` (`GoogleCloudContactcenterinsightsV1ListNotesResponse`). |
| `pageToken` | query | string | no | Optional. The value returned by the last `ListNotesResponse`. This value indicates that this is a continuation of a prior `ListNotes` call and that the system should return the next page of data. In the REST JSON response the field is `nextPageToken` (`GoogleCloudContactcenterinsightsV1ListNotesResponse`); pass its value as `pageToken`. |

### `contactcenterinsights.projects.locations.conversations.assessments.notes.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name of the note. Format: projects/{project}/locations/{location}/conversations/{conversation}/assessments/{assessment}/notes/{note} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/conversations/{conversationsId}/assessments/{assessmentsId}/notes/{notesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The list of fields to be updated. If the update_mask is empty, all updateable fields will be updated. Acceptable fields include: \* `content` |

### `contactcenterinsights.projects.locations.conversations.assessments.publish` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the assessment to publish. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/conversations/{conversationsId}/assessments/{assessmentsId}`. |

### `contactcenterinsights.projects.locations.conversations.bulkAnalyze` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource to create analyses in. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `contactcenterinsights.projects.locations.conversations.bulkDelete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource to delete conversations from. Format: projects/{project}/locations/{location} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `contactcenterinsights.projects.locations.conversations.calculateStats` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `location` | path | string | yes | Required. The location of the conversations. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | A filter to reduce results to a specific subset. This field is useful for getting statistics about conversations with specific properties. |

### `contactcenterinsights.projects.locations.conversations.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the conversation. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `conversationId` | query | string | no | A unique ID for the new conversation. This ID will become the final component of the conversation's resource name. If no ID is specified, a server-generated ID will be used. This value should be 4-64 characters and must match the regular expression `^[a-z0-9-]{4,64}$`. Valid characters are lowercase letters, digits and `-` (digits restored; see Notes) |

### `contactcenterinsights.projects.locations.conversations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the conversation to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/conversations/{conversationsId}`. |
| `force` | query | boolean | no | If set to true, all of this conversation's analyses will also be deleted. Otherwise, the request will only succeed if the conversation has no analyses. |

### `contactcenterinsights.projects.locations.conversations.feedbackLabels.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the feedback label. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/conversations/{conversationsId}`. |
| `feedbackLabelId` | query | string | no | Optional. The ID of the feedback label to create. If one is not specified it will be generated by the server. |

### `contactcenterinsights.projects.locations.conversations.feedbackLabels.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the feedback label to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/conversations/{conversationsId}/feedbackLabels/{feedbackLabelsId}`. |

### `contactcenterinsights.projects.locations.conversations.feedbackLabels.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the feedback label to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/conversations/{conversationsId}/feedbackLabels/{feedbackLabelsId}`. |

### `contactcenterinsights.projects.locations.conversations.feedbackLabels.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the feedback labels. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/conversations/{conversationsId}`. |
| `filter` | query | string | no | Optional. A filter to reduce results to a specific subset. Supports disjunctions (OR) and conjunctions (AND). Automatically sorts by conversation ID. To sort by all feedback labels in a project see ListAllFeedbackLabels. Supported fields: \* `issue_model_id` \* `qa_question_id` \* `qa_scorecard_id` \* `min_create_time` \* `max_create_time` \* `min_update_time` \* `max_update_time` \* `feedback_label_type`: QUALITY_AI, TOPIC_MODELING |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of feedback labels to return in the response. A valid page size ranges from 0 to 100,000 inclusive. If the page size is zero or unspecified, a default page size of 100 will be chosen. Note that a call might return fewer results than the requested page size. |
| `pageToken` | query | string | no | Optional. The value returned by the last `ListFeedbackLabelsResponse`. This value indicates that this is a continuation of a prior `ListFeedbackLabels` call and that the system should return the next page of data. In the REST JSON response the field is `nextPageToken` (`GoogleCloudContactcenterinsightsV1ListFeedbackLabelsResponse`); pass its value as `pageToken`. |

### `contactcenterinsights.projects.locations.conversations.feedbackLabels.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. Resource name of the FeedbackLabel. Format: projects/{project}/locations/{location}/conversations/{conversation}/feedbackLabels/{feedback_label} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/conversations/{conversationsId}/feedbackLabels/{feedbackLabelsId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. The list of fields to be updated. |

### `contactcenterinsights.projects.locations.conversations.generateSignedAudio` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the conversation to sign. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/conversations/{conversationsId}`. |

### `contactcenterinsights.projects.locations.conversations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the conversation to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/conversations/{conversationsId}`. |
| `view` | query | string enum | no | The level of details of the conversation. Default is `FULL`. Values: `CONVERSATION_VIEW_UNSPECIFIED`, `FULL`, `BASIC`, `FULL_WITH_STRUCTURED_TRANSCRIPT`. `CONVERSATION_VIEW_UNSPECIFIED` defaults to `FULL`. |

### `contactcenterinsights.projects.locations.conversations.ingest` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource for new conversations. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `contactcenterinsights.projects.locations.conversations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the conversation. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | A filter to reduce results to a specific subset. Useful for querying conversations with specific properties. |
| `orderBy` | query | string | no | Optional. The attribute by which to order conversations in the response. If empty, conversations will be ordered by descending creation time. Supported values are one of the following: \* create_time \* customer_satisfaction_rating \* duration \* latest_analysis \* start_time \* turn_count The default sort order is ascending. To specify order, append `asc` or `desc` (`create_time desc`). For more details, see Google AIPs Ordering (https://google.aip.dev/132#ordering). |
| `pageSize` | query | integer (int32) | no | The maximum number of conversations to return in the response. A valid page size ranges from 0 to 100,000 inclusive. If the page size is zero or unspecified, a default page size of 100 will be chosen. Note that a call might return fewer results than the requested page size. |
| `pageToken` | query | string | no | The value returned by the last `ListConversationsResponse`. This value indicates that this is a continuation of a prior `ListConversations` call and that the system should return the next page of data. In the REST JSON response the field is `nextPageToken` (`GoogleCloudContactcenterinsightsV1ListConversationsResponse`); pass its value as `pageToken`. |
| `view` | query | string enum | no | The level of details of the conversation. Default is `BASIC`. Values: `CONVERSATION_VIEW_UNSPECIFIED`, `FULL`, `BASIC`, `FULL_WITH_STRUCTURED_TRANSCRIPT`. `CONVERSATION_VIEW_UNSPECIFIED` defaults to `BASIC`. |

### `contactcenterinsights.projects.locations.conversations.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. The resource name of the conversation. Format: projects/{project}/locations/{location}/conversations/{conversation} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/conversations/{conversationsId}`. |
| `allowMissing` | query | boolean | no | Optional. Defaults to false. If set to true, and the conversation is not found, a new conversation will be created. In this situation, `update_mask` is ignored. |
| `conversationAutoLabelingUpdateConfig.allowAutoLabelingUpdate` | query | boolean | no | Optional. If set to true, the conversation will be updated with auto labeling results. |
| `updateMask` | query | string (google-fieldmask) | no | The list of fields to be updated. All possible fields can be updated by passing `*`, or a subset of the following updateable fields can be provided: \* `agent_id` \* `language_code` \* `labels` \* `metadata` \* `quality_metadata` \* `call_metadata` \* `start_time` \* `expire_time` or `ttl` \* `data_source.gcs_source.audio_uri` or \* `data_source.dialogflow_source.audio_uri` \* `data_source.screen_recordings` In the REST URL, send each path in lowerCamelCase: `agentId`, `languageCode`, `qualityMetadata`, `callMetadata`, `startTime`, `expireTime`, `dataSource.gcsSource.audioUri`, `dataSource.dialogflowSource.audioUri`, `dataSource.screenRecordings` (see Notes). |

### `contactcenterinsights.projects.locations.conversations.sample` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the dataset. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `contactcenterinsights.projects.locations.conversations.segments.bulkAnalyze` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource to create analyses in. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/conversations/{conversationsId}`. |

### `contactcenterinsights.projects.locations.conversations.upload` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the conversation. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `contactcenterinsights.projects.locations.dashboards.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the dashboard. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `dashboardId` | query | string | no | Optional. A unique ID for the new Dashboard. This ID will become the final component of the Dashboard's resource name. If no ID is specified, a server-generated ID will be used. This value should be 4-64 characters and must match the regular expression `^[a-z]([a-z0-9-]{0,61}[a-z0-9])?$`. Send an ID of 4-63 characters that matches the pattern: the pattern accepts 1-63 characters, while the text says 4-64 (source inconsistency; see Notes). |

### `contactcenterinsights.projects.locations.dashboards.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the dashboard to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dashboards/{dashboardsId}`. |

### `contactcenterinsights.projects.locations.dashboards.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the dashboard to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dashboards/{dashboardsId}`. |

### `contactcenterinsights.projects.locations.dashboards.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the dashboards. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | Optional. The filter expression to filter dashboards listed in the response. |
| `orderBy` | query | string | no | Optional. The order by expression to order dashboards listed in the response. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of dashboards to return. The service may return fewer than this value. The default and maximum value is 100. |
| `pageToken` | query | string | no | Optional. The value returned by the last `ListDashboardsResponse`. This value indicates that this is a continuation of a prior `ListDashboards` call and that the system should return the next page of data. In the REST JSON response the field is `nextPageToken` (`GoogleCloudContactcenterinsightsV1ListDashboardsResponse`); pass its value as `pageToken`. |

### `contactcenterinsights.projects.locations.dashboards.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Dashboard resource name. Format: projects/{project}/locations/{location}/dashboards/{dashboard} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dashboards/{dashboardsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. List of fields to be updated. All possible fields can be updated by passing `*`, or a subset of the following updateable fields can be provided: \* `display_name` \* `root_container` \* `description` In the REST URL, send each path in lowerCamelCase: `displayName`, `rootContainer` (see Notes). |

### `contactcenterinsights.projects.locations.datasets.bulkDeleteFeedbackLabels` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the existing feedback labels to delete (corrected; see Notes). Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/datasets/{datasetsId}`. |

### `contactcenterinsights.projects.locations.datasets.bulkDownloadFeedbackLabels` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the existing feedback labels to download (corrected; see Notes). Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/datasets/{datasetsId}`. |

### `contactcenterinsights.projects.locations.datasets.bulkUploadFeedbackLabels` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource for new feedback labels. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/datasets/{datasetsId}`. |

### `contactcenterinsights.projects.locations.datasets.conversations.bulkDelete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource to delete conversations from. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/datasets/{datasetsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `contactcenterinsights.projects.locations.datasets.conversations.calculateStats` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `location` | path | string | yes | Required. The location of the conversations. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/datasets/{datasetsId}`. |

### `contactcenterinsights.projects.locations.datasets.conversations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the conversation to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/datasets/{datasetsId}/conversations/{conversationsId}`. |
| `force` | query | boolean | no | If set to true, all of this conversation's analyses will also be deleted. Otherwise, the request will only succeed if the conversation has no analyses. |

### `contactcenterinsights.projects.locations.datasets.conversations.feedbackLabels.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the feedback label. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/datasets/{datasetsId}/conversations/{conversationsId}`. |
| `feedbackLabelId` | query | string | no | Optional. The ID of the feedback label to create. If one is not specified it will be generated by the server. |

### `contactcenterinsights.projects.locations.datasets.conversations.feedbackLabels.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the feedback label to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/datasets/{datasetsId}/conversations/{conversationsId}/feedbackLabels/{feedbackLabelsId}`. |

### `contactcenterinsights.projects.locations.datasets.conversations.feedbackLabels.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the feedback label to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/datasets/{datasetsId}/conversations/{conversationsId}/feedbackLabels/{feedbackLabelsId}`. |

### `contactcenterinsights.projects.locations.datasets.conversations.feedbackLabels.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the feedback labels. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/datasets/{datasetsId}/conversations/{conversationsId}`. |
| `filter` | query | string | no | Optional. A filter to reduce results to a specific subset. Supports disjunctions (OR) and conjunctions (AND). Automatically sorts by conversation ID. To sort by all feedback labels in a project see ListAllFeedbackLabels. Supported fields: \* `issue_model_id` \* `qa_question_id` \* `qa_scorecard_id` \* `min_create_time` \* `max_create_time` \* `min_update_time` \* `max_update_time` \* `feedback_label_type`: QUALITY_AI, TOPIC_MODELING |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of feedback labels to return in the response. A valid page size ranges from 0 to 100,000 inclusive. If the page size is zero or unspecified, a default page size of 100 will be chosen. Note that a call might return fewer results than the requested page size. |
| `pageToken` | query | string | no | Optional. The value returned by the last `ListFeedbackLabelsResponse`. This value indicates that this is a continuation of a prior `ListFeedbackLabels` call and that the system should return the next page of data. In the REST JSON response the field is `nextPageToken` (`GoogleCloudContactcenterinsightsV1ListFeedbackLabelsResponse`); pass its value as `pageToken`. |

### `contactcenterinsights.projects.locations.datasets.conversations.feedbackLabels.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. Resource name of the FeedbackLabel. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/datasets/{datasetsId}/conversations/{conversationsId}/feedbackLabels/{feedbackLabelsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `updateMask` | query | string (google-fieldmask) | yes | Required. The list of fields to be updated. |

### `contactcenterinsights.projects.locations.datasets.conversations.generateSignedAudio` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the conversation to sign. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/datasets/{datasetsId}/conversations/{conversationsId}`. |

### `contactcenterinsights.projects.locations.datasets.conversations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the conversation to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/datasets/{datasetsId}/conversations/{conversationsId}`. |
| `view` | query | string enum | no | The level of details of the conversation. Default is `FULL`. Values: `CONVERSATION_VIEW_UNSPECIFIED`, `FULL`, `BASIC`, `FULL_WITH_STRUCTURED_TRANSCRIPT`. `CONVERSATION_VIEW_UNSPECIFIED` defaults to `FULL`. |

### `contactcenterinsights.projects.locations.datasets.conversations.ingest` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource for new conversations. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/datasets/{datasetsId}`. |

### `contactcenterinsights.projects.locations.datasets.conversations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the conversation. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/datasets/{datasetsId}`. |
| `filter` | query | string | no | A filter to reduce results to a specific subset. Useful for querying conversations with specific properties. |
| `orderBy` | query | string | no | Optional. The attribute by which to order conversations in the response. If empty, conversations will be ordered by descending creation time. Supported values are one of the following: \* create_time \* customer_satisfaction_rating \* duration \* latest_analysis \* start_time \* turn_count The default sort order is ascending. To specify order, append `asc` or `desc` (`create_time desc`). For more details, see Google AIPs Ordering (https://google.aip.dev/132#ordering). |
| `pageSize` | query | integer (int32) | no | The maximum number of conversations to return in the response. A valid page size ranges from 0 to 100,000 inclusive. If the page size is zero or unspecified, a default page size of 100 will be chosen. Note that a call might return fewer results than the requested page size. |
| `pageToken` | query | string | no | The value returned by the last `ListConversationsResponse`. This value indicates that this is a continuation of a prior `ListConversations` call and that the system should return the next page of data. In the REST JSON response the field is `nextPageToken` (`GoogleCloudContactcenterinsightsV1ListConversationsResponse`); pass its value as `pageToken`. |
| `view` | query | string enum | no | The level of details of the conversation. Default is `BASIC`. Values: `CONVERSATION_VIEW_UNSPECIFIED`, `FULL`, `BASIC`, `FULL_WITH_STRUCTURED_TRANSCRIPT`. `CONVERSATION_VIEW_UNSPECIFIED` defaults to `BASIC`. |

### `contactcenterinsights.projects.locations.datasets.conversations.sample` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the dataset. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/datasets/{datasetsId}`. |

### `contactcenterinsights.projects.locations.datasets.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the dataset. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `datasetId` | query | string | no | Optional. The ID to use for the dataset. |

### `contactcenterinsights.projects.locations.datasets.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the dataset to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/datasets/{datasetsId}`. |

### `contactcenterinsights.projects.locations.datasets.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the dataset to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/datasets/{datasetsId}`. |

### `contactcenterinsights.projects.locations.datasets.insightsdata.export` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource to export data from. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/datasets/{datasetsId}`. |

### `contactcenterinsights.projects.locations.datasets.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource of the dataset. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | Optional. A filter to reduce results to a specific subset. Useful for querying datasets with specific properties. Supported fields include, for Q2 though we only support list by project: - `type` - `description` - `project_number` |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of datasets to return in the response. If this value is zero, the service will select a default size. A call might return fewer objects than requested. A non-empty `next_page_token` in the response indicates that more data is available. In the REST JSON response the field is `nextPageToken` (`GoogleCloudContactcenterinsightsV1ListDatasetsResponse`). |
| `pageToken` | query | string | no | Optional. The value returned by the last `ListDatasetsResponse`; indicates that this is a continuation of a prior `ListDatasets` call and the system should return the next page of data. In the REST JSON response the field is `nextPageToken` (`GoogleCloudContactcenterinsightsV1ListDatasetsResponse`); pass its value as `pageToken`. |

### `contactcenterinsights.projects.locations.datasets.listAllFeedbackLabels` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The dataset that this route names (the text on a project is omitted; see Notes). Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/datasets/{datasetsId}`. |
| `filter` | query | string | no | Optional. A filter to reduce results to a specific subset (the text on the entire project is omitted; see Notes). Supports disjunctions (OR) and conjunctions (AND). Supported fields: \* `issue_model_id` \* `qa_question_id` \* `min_create_time` \* `max_create_time` \* `min_update_time` \* `max_update_time` \* `feedback_label_type`: QUALITY_AI, TOPIC_MODELING |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of feedback labels to return in the response. A valid page size ranges from 0 to 100,000 inclusive. If the page size is zero or unspecified, a default page size of 100 will be chosen. Note that a call might return fewer results than the requested page size. |
| `pageToken` | query | string | no | Optional. The value returned by the last `ListAllFeedbackLabelsResponse`. This value indicates that this is a continuation of a prior `ListAllFeedbackLabels` call and that the system should return the next page of data. In the REST JSON response the field is `nextPageToken` (`GoogleCloudContactcenterinsightsV1ListAllFeedbackLabelsResponse`); pass its value as `pageToken`. |

### `contactcenterinsights.projects.locations.datasets.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. Identifier. Resource name of the dataset. Format: projects/{project}/locations/{location}/datasets/{dataset} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/datasets/{datasetsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The list of fields to update. |

### `contactcenterinsights.projects.locations.encryptionSpec.initialize` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. The resource name of the encryption key specification resource./encryptionSpec. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/encryptionSpec`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `contactcenterinsights.projects.locations.generativeInsights` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `location` | path | string | yes | Required. The location of the data. "projects/{project}/locations/{location}" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `contactcenterinsights.projects.locations.getCorrelationConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the correlation config resource to get./correlationConfig. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/correlationConfig`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `contactcenterinsights.projects.locations.getEncryptionSpec` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the encryption spec resource to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/encryptionSpec`. |

### `contactcenterinsights.projects.locations.getSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the settings resource to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/settings`. |

## Notes

- Generated from the Discovery document(s) v1 of `contactcenterinsights` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/contactcenterinsights.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20261104) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/contactcenterinsights.v1.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/contactcenterinsights/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Corrected from the Discovery document: the description of `name` in `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.conversations.assessments.notes.patch` gives the resource name format `projects/{project}/locations/{location}/conversations/{conversation}/assessments/{assessment}/notes/{note}`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/authorizedViewSets/[^/]+/authorizedViews/[^/]+/conversations/[^/]+/assessments/[^/]+/notes/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.conversations.feedbackLabels.patch` gives the resource name format `projects/{project}/locations/{location}/conversations/{conversation}/feedbackLabels/{feedback_label}`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/authorizedViewSets/[^/]+/authorizedViews/[^/]+/conversations/[^/]+/feedbackLabels/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `parent` in `contactcenterinsights.projects.locations.datasets.conversations.bulkDelete` gives the resource name format `projects/{project}/locations/{location}`, but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/datasets/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `contactcenterinsights.projects.locations.datasets.conversations.feedbackLabels.patch` gives the resource name format `projects/{project}/locations/{location}/conversations/{conversation}/feedbackLabels/{feedback_label}`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/datasets/[^/]+/conversations/[^/]+/feedbackLabels/[^/]+$`; a value must match the pattern to reach the route.
- Shortened from the Discovery document: the `returnPartialSuccess` description of the `operations.list` methods marked "The generic example `projects/example/locations/-` of the text is omitted" is the common `google.longrunning` text, which says "This can only be `true` when reading across collections. For example, when `parent` is set to `"projects/example/locations/-"`." On those routes the example value does not match the method's `flatPath` (the form of `name` in the table), so it does not fit the route, and neither the Discovery document nor the official docs used here say whether these routes support reading across collections; leave `returnPartialSuccess` unset there unless the product documentation says otherwise (the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise").
- Shortened from the Discovery document: the path variables marked "Shortened from the Discovery description, which gives the resource-name format of another route" have a description whose resource-name format is that of another route of the API; the table omits that format and shows the format from the method's `flatPath`, which is the route that the method's URL takes. The original descriptions are in the Discovery documents under Source.
- Corrected from the Discovery document: the `pageToken` descriptions of `assessments.list` and `authorizedViews.search` name another method (`ListAssessmentRules` and `ListAuthorizedViews`); their responses are `GoogleCloudContactcenterinsightsV1ListAssessmentsResponse` and `GoogleCloudContactcenterinsightsV1SearchAuthorizedViewsResponse`, so pass the `nextPageToken` of the previous response of the same method.
- Corrected from the Discovery document: the descriptions of `authorizedViews.list` and `authorizedViews.search` read "List AuthorizedViewSets" and "SearchAuthorizedViewSets", but their paths end in `/authorizedViews` and `/authorizedViews:search` and their responses are `GoogleCloudContactcenterinsightsV1ListAuthorizedViewsResponse` and `GoogleCloudContactcenterinsightsV1SearchAuthorizedViewsResponse`.
- Corrected from the Discovery document: the `parent` descriptions of `bulkDeleteFeedbackLabels` and `bulkDownloadFeedbackLabels` (location and dataset routes) read "The parent resource for new feedback labels", the same text as `bulkUploadFeedbackLabels`. These two methods act on existing labels, so the table says so.
- Source inconsistency: the Discovery descriptions of `datasets.listAllFeedbackLabels` ("List all feedback labels by project number.", "The parent resource of all feedback labels per project.", "A filter to reduce results to a specific subset in the entire project.") are those of `projects.locations.listAllFeedbackLabels`, but its `flatPath` ends in `/datasets/{datasetsId}`. The public v1 proto at googleapis commit `2ebce05` defines only the location route, so the result scope of the dataset route is not confirmed and the table omits the project wording. For a project-wide list, use the location route.
- Source inconsistency: the descriptions of `assessmentRuleId`, `authorizedViewId`, `authorizedViewSetId` and `dashboardId` say the value "should be 4-64 characters" and give the regular expression `^[a-z]([a-z0-9-]{0,61}[a-z0-9])?$`, which accepts 1-63 characters. The public v1 proto at googleapis commit `2ebce05` does not contain this expression, so the limit that the server enforces is not confirmed. An ID of 4-63 characters that matches the expression satisfies both statements; check the length separately if you reuse the expression for validation.
- Field masks in a REST URL: the descriptions list proto field names in snake_case. In a REST URL the field mask is the JSON form, and the protobuf `field_mask.proto` (tag v33.1, https://github.com/protocolbuffers/protobuf/blob/v33.1/src/google/protobuf/field_mask.proto) says under "JSON Encoding of Field Masks": "In JSON, a field mask is encoded as a single string where paths are separated by a comma. Fields name in each path are converted to/from lower-camel naming conventions.".
- Corrected from the Discovery document: the `parent` description of the `create` methods marked "placeholders restored from the `flatPath`" reads "Format: `projects//locations/` or `projects//locations/`", with the placeholders dropped; the table shows the form of each method's `flatPath`.
- Corrected from the Discovery document: the ID descriptions marked "digits restored" read "Valid characters are `a-z-`", which contradicts their own regular expression `^[a-z0-9-]{4,64}$`. The [v1 proto at commit `2ebce05`](https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/contact_center_insights.proto) has `[a-z][0-9]-` (lowercase letters, digits and `-`) for `conversation_id`, `qa_question_id`, `qa_scorecard_id` and `qa_scorecard_revision_id`; `qaQuestionTagId` and the `V1alpha1` and `V1main` copies of `UploadConversationRequest` are not in that proto, so for them the correction follows the regular expression of the same description.
- Source: https://contactcenterinsights.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
