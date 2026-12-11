---
source:
  - https://ces.googleapis.com/$discovery/rest?version=v1
  - https://ces.googleapis.com/$discovery/rest?version=v1beta
---

# Gemini Enterprise for Customer Experience API REST API (ces)

## Signature / Usage

Base URL: `https://ces.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `ces.projects.locations.apps.agents.create`

- Versions: v1, v1beta
- `POST https://ces.googleapis.com/v1/{+parent}/agents`
- Creates a new agent in the given app.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `Agent`; Response: `Agent`

### `ces.projects.locations.apps.agents.delete`

- Versions: v1, v1beta
- `DELETE https://ces.googleapis.com/v1/{+name}`
- Deletes the specified agent.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `ces.projects.locations.apps.agents.get`

- Versions: v1, v1beta
- `GET https://ces.googleapis.com/v1/{+name}`
- Gets details of the specified agent.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Agent`

### `ces.projects.locations.apps.agents.list`

- Versions: v1, v1beta
- `GET https://ces.googleapis.com/v1/{+parent}/agents`
- Lists agents in the given app.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListAgentsResponse`

### `ces.projects.locations.apps.agents.patch`

- Versions: v1, v1beta
- `PATCH https://ces.googleapis.com/v1/{+name}`
- Updates the specified agent.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `Agent`; Response: `Agent`

### `ces.projects.locations.apps.assistantSessions.cancelAssistantTurn`

- Versions: v1, v1beta
- `POST https://ces.googleapis.com/v1/{+name}:cancelAssistantTurn`
- Cancels the assistant session's in-flight turn, if any: the explicit user stop for a turn running detached from any stream. A cancel landing on a task that does not host the turn preempts it through the session turn epoch instead, ending it within one lease renewal.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `CancelAssistantTurnRequest`; Response: `CancelAssistantTurnResponse`

### `ces.projects.locations.apps.assistantSessions.create`

- Versions: v1beta
- `POST https://ces.googleapis.com/v1beta/{+parent}/assistantSessions`
- Creates a new assistant session in the given app.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `CreateAssistantSessionRequest`; Response: `AssistantSession`

### `ces.projects.locations.apps.assistantSessions.delete`

- Versions: v1beta
- `DELETE https://ces.googleapis.com/v1beta/{+name}`
- Deletes the specified assistant session.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `ces.projects.locations.apps.assistantSessions.get`

- Versions: v1beta
- `GET https://ces.googleapis.com/v1beta/{+name}`
- Gets details of the specified assistant session.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `AssistantSession`

### `ces.projects.locations.apps.assistantSessions.list`

- Versions: v1beta
- `GET https://ces.googleapis.com/v1beta/{+parent}/assistantSessions`
- Lists all assistant sessions in the given app.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListAssistantSessionsResponse`

### `ces.projects.locations.apps.assistantSessions.streamChatAiAssistant`

- Versions: v1, v1beta
- `POST https://ces.googleapis.com/v1/{+name}:streamChatAiAssistant`
- Runs Arc, the AI assistant, for the specified assistant session in a streaming fashion.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `StreamChatAiAssistantRequest`; Response: `StreamChatAiAssistantResponse`

### `ces.projects.locations.apps.changelogs.get`

- Versions: v1, v1beta
- `GET https://ces.googleapis.com/v1/{+name}`
- Gets the specified changelog.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Changelog`

### `ces.projects.locations.apps.changelogs.list`

- Versions: v1, v1beta
- `GET https://ces.googleapis.com/v1/{+parent}/changelogs`
- Lists the changelogs of the specified app.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListChangelogsResponse`

### `ces.projects.locations.apps.chatAiAssistant`

- Versions: v1beta
- `POST https://ces.googleapis.com/v1beta/{+app}:chatAiAssistant`
- Runs Arc, the AI assistant, for the specified assistant session.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `ChatAiAssistantRequest`; Response: `ChatAiAssistantResponse`

### `ces.projects.locations.apps.conversations.batchDelete`

- Versions: v1, v1beta
- `POST https://ces.googleapis.com/v1/{+parent}/conversations:batchDelete`
- Batch deletes the specified conversations.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `BatchDeleteConversationsRequest`; Response: `Operation`

### `ces.projects.locations.apps.conversations.delete`

- Versions: v1, v1beta
- `DELETE https://ces.googleapis.com/v1/{+name}`
- Deletes the specified conversation.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `ces.projects.locations.apps.conversations.generateEvaluation`

- Versions: v1beta
- `POST https://ces.googleapis.com/v1beta/{+conversation}:generateEvaluation`
- Creates a golden evaluation from a conversation.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GenerateEvaluationRequest`; Response: `Operation`

### `ces.projects.locations.apps.conversations.get`

- Versions: v1, v1beta
- `GET https://ces.googleapis.com/v1/{+name}`
- Gets details of the specified conversation.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Conversation`

### `ces.projects.locations.apps.conversations.list`

- Versions: v1, v1beta
- `GET https://ces.googleapis.com/v1/{+parent}/conversations`
- Lists conversations in the given app.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListConversationsResponse`

### `ces.projects.locations.apps.create`

- Versions: v1, v1beta
- `POST https://ces.googleapis.com/v1/{+parent}/apps`
- Creates a new app in the given project and location.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: [`App` (v1)](../../rest-schemas/ces/ces-1.md#app), [`App` (v1beta)](../../rest-schemas/ces/ces-1.md#app-v1beta); Response: `Operation`
- Request body fields that not every version has (Discovery documents): `evaluationPersonas`, `evaluationSettings` (v1beta only). Send only the fields of the version you call.

### `ces.projects.locations.apps.delete`

- Versions: v1, v1beta
- `DELETE https://ces.googleapis.com/v1/{+name}`
- Deletes the specified app.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `ces.projects.locations.apps.deployments.create`

- Versions: v1, v1beta
- `POST https://ces.googleapis.com/v1/{+parent}/deployments`
- Creates a new deployment in the given app.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `Deployment`; Response: `Deployment`

### `ces.projects.locations.apps.deployments.delete`

- Versions: v1, v1beta
- `DELETE https://ces.googleapis.com/v1/{+name}`
- Deletes the specified deployment.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `ces.projects.locations.apps.deployments.get`

- Versions: v1, v1beta
- `GET https://ces.googleapis.com/v1/{+name}`
- Gets details of the specified deployment.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Deployment`

### `ces.projects.locations.apps.deployments.getExtendedAgentCard`

- Versions: v1, v1beta
- `GET https://ces.googleapis.com/v1/{+tenant}/extendedAgentCard`
- Gets the extended agent card for the authenticated agent.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `LfA2aV1AgentCard`

### `ces.projects.locations.apps.deployments.list`

- Versions: v1, v1beta
- `GET https://ces.googleapis.com/v1/{+parent}/deployments`
- Lists deployments in the given app.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListDeploymentsResponse`

### `ces.projects.locations.apps.deployments.message.send`

- Versions: v1, v1beta
- `POST https://ces.googleapis.com/v1/{+tenant}/message:send`
- Sends a message to an agent.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `LfA2aV1SendMessageRequest`; Response: `LfA2aV1SendMessageResponse`

### `ces.projects.locations.apps.deployments.message.stream`

- Versions: v1, v1beta
- `POST https://ces.googleapis.com/v1/{+tenant}/message:stream`
- Sends a streaming message to an agent, allowing for real-time interaction and status updates. Streaming version of `SendMessage`
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `LfA2aV1SendMessageRequest`; Response: `LfA2aV1StreamResponse`

### `ces.projects.locations.apps.deployments.patch`

- Versions: v1, v1beta
- `PATCH https://ces.googleapis.com/v1/{+name}`
- Updates the specified deployment.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `Deployment`; Response: `Deployment`

### `ces.projects.locations.apps.evaluationDatasets.create`

- Versions: v1beta
- `POST https://ces.googleapis.com/v1beta/{+parent}/evaluationDatasets`
- Creates an evaluation dataset.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `EvaluationDataset`; Response: `EvaluationDataset`

### `ces.projects.locations.apps.evaluationDatasets.delete`

- Versions: v1beta
- `DELETE https://ces.googleapis.com/v1beta/{+name}`
- Deletes an evaluation dataset.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `ces.projects.locations.apps.evaluationDatasets.get`

- Versions: v1beta
- `GET https://ces.googleapis.com/v1beta/{+name}`
- Gets details of the specified evaluation dataset.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `EvaluationDataset`

### `ces.projects.locations.apps.evaluationDatasets.list`

- Versions: v1beta
- `GET https://ces.googleapis.com/v1beta/{+parent}/evaluationDatasets`
- Lists all evaluation datasets in the given app.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListEvaluationDatasetsResponse`

### `ces.projects.locations.apps.evaluationDatasets.patch`

- Versions: v1beta
- `PATCH https://ces.googleapis.com/v1beta/{+name}`
- Updates an evaluation dataset.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `EvaluationDataset`; Response: `EvaluationDataset`

### `ces.projects.locations.apps.evaluationExpectations.create`

- Versions: v1beta
- `POST https://ces.googleapis.com/v1beta/{+parent}/evaluationExpectations`
- Creates an evaluation expectation.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `EvaluationExpectation`; Response: `EvaluationExpectation`

### `ces.projects.locations.apps.evaluationExpectations.delete`

- Versions: v1beta
- `DELETE https://ces.googleapis.com/v1beta/{+name}`
- Deletes an evaluation expectation.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `ces.projects.locations.apps.evaluationExpectations.get`

- Versions: v1beta
- `GET https://ces.googleapis.com/v1beta/{+name}`
- Gets details of the specified evaluation expectation.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `EvaluationExpectation`

### `ces.projects.locations.apps.evaluationExpectations.list`

- Versions: v1beta
- `GET https://ces.googleapis.com/v1beta/{+parent}/evaluationExpectations`
- Lists all evaluation expectations in the given app.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListEvaluationExpectationsResponse`

### `ces.projects.locations.apps.evaluationExpectations.patch`

- Versions: v1beta
- `PATCH https://ces.googleapis.com/v1beta/{+name}`
- Updates an evaluation expectation.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `EvaluationExpectation`; Response: `EvaluationExpectation`

### `ces.projects.locations.apps.evaluationRuns.delete`

- Versions: v1beta
- `DELETE https://ces.googleapis.com/v1beta/{+name}`
- Deletes an evaluation run.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `ces.projects.locations.apps.evaluationRuns.export`

- Versions: v1beta
- `POST https://ces.googleapis.com/v1beta/{+parent}/evaluationRuns:export`
- Exports evaluations runs.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `ExportEvaluationRunsRequest`; Response: `Operation`

### `ces.projects.locations.apps.evaluationRuns.get`

- Versions: v1beta
- `GET https://ces.googleapis.com/v1beta/{+name}`
- Gets details of the specified evaluation run.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `EvaluationRun`

### `ces.projects.locations.apps.evaluationRuns.list`

- Versions: v1beta
- `GET https://ces.googleapis.com/v1beta/{+parent}/evaluationRuns`
- Lists all evaluation runs in the given app.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListEvaluationRunsResponse`

### `ces.projects.locations.apps.evaluations.create`

- Versions: v1beta
- `POST https://ces.googleapis.com/v1beta/{+parent}/evaluations`
- Creates an evaluation.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `Evaluation`; Response: `Evaluation`

### `ces.projects.locations.apps.evaluations.delete`

- Versions: v1beta
- `DELETE https://ces.googleapis.com/v1beta/{+name}`
- Deletes an evaluation.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `ces.projects.locations.apps.evaluations.export`

- Versions: v1beta
- `POST https://ces.googleapis.com/v1beta/{+parent}/evaluations:export`
- Exports evaluations.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `ExportEvaluationsRequest`; Response: `Operation`

### `ces.projects.locations.apps.evaluations.get`

- Versions: v1beta
- `GET https://ces.googleapis.com/v1beta/{+name}`
- Gets details of the specified evaluation.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Evaluation`

### `ces.projects.locations.apps.evaluations.list`

- Versions: v1beta
- `GET https://ces.googleapis.com/v1beta/{+parent}/evaluations`
- Lists all evaluations in the given app.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListEvaluationsResponse`

### `ces.projects.locations.apps.evaluations.patch`

- Versions: v1beta
- `PATCH https://ces.googleapis.com/v1beta/{+name}`
- Updates an evaluation.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `Evaluation`; Response: `Evaluation`

### `ces.projects.locations.apps.evaluations.results.delete`

- Versions: v1beta
- `DELETE https://ces.googleapis.com/v1beta/{+name}`
- Deletes an evaluation result.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `ces.projects.locations.apps.evaluations.results.export`

- Versions: v1beta
- `POST https://ces.googleapis.com/v1beta/{+parent}/results:export`
- Exports evaluations results.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `ExportEvaluationResultsRequest`; Response: `Operation`

### `ces.projects.locations.apps.evaluations.results.get`

- Versions: v1beta
- `GET https://ces.googleapis.com/v1beta/{+name}`
- Gets details of the specified evaluation result.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `EvaluationResult`

### `ces.projects.locations.apps.evaluations.results.list`

- Versions: v1beta
- `GET https://ces.googleapis.com/v1beta/{+parent}/results`
- Lists all evaluation results for a given evaluation.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListEvaluationResultsResponse`

### `ces.projects.locations.apps.evaluations.results.runEvaluationResultMetrics`

- Versions: v1beta
- `POST https://ces.googleapis.com/v1beta/{+evaluationResultId}:runEvaluationResultMetrics`
- Runs metrics on an existing evaluation result.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `RunEvaluationResultMetricsRequest`; Response: `Operation`

### `ces.projects.locations.apps.evaluations.uploadEvaluationAudio`

- Versions: v1beta
- `POST https://ces.googleapis.com/v1beta/{+name}:uploadEvaluationAudio`
- Uploads audio for use in Golden Evaluations. Stores the audio in the Cloud Storage bucket defined in 'App.logging_settings.evaluation_audio_recording_config.gcs_bucket' and returns a transcript.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `UploadEvaluationAudioRequest`; Response: `UploadEvaluationAudioResponse`

### `ces.projects.locations.apps.examples.create`

- Versions: v1, v1beta
- `POST https://ces.googleapis.com/v1/{+parent}/examples`
- Creates a new example in the given app.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `Example`; Response: `Example`

### `ces.projects.locations.apps.examples.delete`

- Versions: v1, v1beta
- `DELETE https://ces.googleapis.com/v1/{+name}`
- Deletes the specified example.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `ces.projects.locations.apps.examples.get`

- Versions: v1, v1beta
- `GET https://ces.googleapis.com/v1/{+name}`
- Gets details of the specified example.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Example`

### `ces.projects.locations.apps.examples.list`

- Versions: v1, v1beta
- `GET https://ces.googleapis.com/v1/{+parent}/examples`
- Lists examples in the given app.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListExamplesResponse`

### `ces.projects.locations.apps.examples.patch`

- Versions: v1, v1beta
- `PATCH https://ces.googleapis.com/v1/{+name}`
- Updates the specified example.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `Example`; Response: `Example`

### `ces.projects.locations.apps.executeTool`

- Versions: v1, v1beta
- `POST https://ces.googleapis.com/v1/{+parent}:executeTool`
- Executes the given tool with the given arguments.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `ExecuteToolRequest`; Response: `ExecuteToolResponse`

### `ces.projects.locations.apps.exportApp`

- Versions: v1, v1beta
- `POST https://ces.googleapis.com/v1/{+name}:exportApp`
- Exports the specified app.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `ExportAppRequest`; Response: `Operation`

### `ces.projects.locations.apps.generateAppResource`

- Versions: v1beta
- `POST https://ces.googleapis.com/v1beta/{+parent}:generateAppResource`
- Generates specific resources (e.g. agent) in the app using LLM assistant.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GenerateAppResourceRequest`; Response: `Operation`

### `ces.projects.locations.apps.generateOnboardingSuggestions`

- Versions: v1, v1beta
- `POST https://ces.googleapis.com/v1/{+name}:generateOnboardingSuggestions`
- Generates personalized onboarding suggestions for the Arc zero state: classifies the requesting user (new / exploring / returning) from their assistant-session history in the app and returns suggestion chips (resume a session, continue work, or start something new) to render before any message is sent.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GenerateOnboardingSuggestionsRequest`; Response: `GenerateOnboardingSuggestionsResponse`

### `ces.projects.locations.apps.get`

- Versions: v1, v1beta
- `GET https://ces.googleapis.com/v1/{+name}`
- Gets details of the specified app.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`App` (v1)](../../rest-schemas/ces/ces-1.md#app), [`App` (v1beta)](../../rest-schemas/ces/ces-1.md#app-v1beta)

### `ces.projects.locations.apps.getExtendedAgentCard`

- Versions: v1, v1beta
- `GET https://ces.googleapis.com/v1/{+tenant}/extendedAgentCard`
- Gets the extended agent card for the authenticated agent.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `LfA2aV1AgentCard`

### `ces.projects.locations.apps.guardrails.create`

- Versions: v1, v1beta
- `POST https://ces.googleapis.com/v1/{+parent}/guardrails`
- Creates a new guardrail in the given app.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `Guardrail`; Response: `Guardrail`

### `ces.projects.locations.apps.guardrails.delete`

- Versions: v1, v1beta
- `DELETE https://ces.googleapis.com/v1/{+name}`
- Deletes the specified guardrail.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `ces.projects.locations.apps.guardrails.get`

- Versions: v1, v1beta
- `GET https://ces.googleapis.com/v1/{+name}`
- Gets details of the specified guardrail.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Guardrail`

### `ces.projects.locations.apps.guardrails.list`

- Versions: v1, v1beta
- `GET https://ces.googleapis.com/v1/{+parent}/guardrails`
- Lists guardrails in the given app.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListGuardrailsResponse`

### `ces.projects.locations.apps.guardrails.patch`

- Versions: v1, v1beta
- `PATCH https://ces.googleapis.com/v1/{+name}`
- Updates the specified guardrail.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `Guardrail`; Response: `Guardrail`

### `ces.projects.locations.apps.importApp`

- Versions: v1, v1beta
- `POST https://ces.googleapis.com/v1/{+parent}/apps:importApp`
- Imports the specified app.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `ImportAppRequest`; Response: `Operation`

### `ces.projects.locations.apps.importEvaluations`

- Versions: v1beta
- `POST https://ces.googleapis.com/v1beta/{+parent}:importEvaluations`
- Imports evaluations into the app.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `ImportEvaluationsRequest`; Response: `Operation`

### `ces.projects.locations.apps.list`

- Versions: v1, v1beta
- `GET https://ces.googleapis.com/v1/{+parent}/apps`
- Lists apps in the given project and location.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListAppsResponse`](../../rest-schemas/ces/ces-2.md#listappsresponse) (same fields in v1, v1beta; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `ces.projects.locations.apps.message.send`

- Versions: v1, v1beta
- `POST https://ces.googleapis.com/v1/{+tenant}/message:send`
- Sends a message to an agent.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `LfA2aV1SendMessageRequest`; Response: `LfA2aV1SendMessageResponse`

### `ces.projects.locations.apps.message.stream`

- Versions: v1, v1beta
- `POST https://ces.googleapis.com/v1/{+tenant}/message:stream`
- Sends a streaming message to an agent, allowing for real-time interaction and status updates. Streaming version of `SendMessage`
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `LfA2aV1SendMessageRequest`; Response: `LfA2aV1StreamResponse`

### `ces.projects.locations.apps.patch`

- Versions: v1, v1beta
- `PATCH https://ces.googleapis.com/v1/{+name}`
- Updates the specified app.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: [`App` (v1)](../../rest-schemas/ces/ces-1.md#app), [`App` (v1beta)](../../rest-schemas/ces/ces-1.md#app-v1beta); Response: [`App` (v1)](../../rest-schemas/ces/ces-1.md#app), [`App` (v1beta)](../../rest-schemas/ces/ces-1.md#app-v1beta)
- Request body fields that not every version has (Discovery documents): `evaluationPersonas`, `evaluationSettings` (v1beta only). Send only the fields of the version you call.

### `ces.projects.locations.apps.retrieveToolSchema`

- Versions: v1, v1beta
- `POST https://ces.googleapis.com/v1/{+parent}:retrieveToolSchema`
- Retrieve the schema of the given tool. The schema is computed on the fly for the given instance of the tool.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `RetrieveToolSchemaRequest`; Response: `RetrieveToolSchemaResponse`

### `ces.projects.locations.apps.runAssistant`

- Versions: v1beta
- `POST https://ces.googleapis.com/v1beta/{+app}:runAssistant`
- Runs the assistant agent for the specified assistant session.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `RunAssistantRequest`; Response: `RunAssistantResponse`

### `ces.projects.locations.apps.runEvaluation`

- Versions: v1beta
- `POST https://ces.googleapis.com/v1beta/{+app}:runEvaluation`
- Runs an evaluation of the app.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `RunEvaluationRequest`; Response: `Operation`

### `ces.projects.locations.apps.scheduledEvaluationRuns.create`

- Versions: v1beta
- `POST https://ces.googleapis.com/v1beta/{+parent}/scheduledEvaluationRuns`
- Creates a scheduled evaluation run.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `ScheduledEvaluationRun`; Response: `ScheduledEvaluationRun`

### `ces.projects.locations.apps.scheduledEvaluationRuns.delete`

- Versions: v1beta
- `DELETE https://ces.googleapis.com/v1beta/{+name}`
- Deletes a scheduled evaluation run.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `ces.projects.locations.apps.scheduledEvaluationRuns.get`

- Versions: v1beta
- `GET https://ces.googleapis.com/v1beta/{+name}`
- Gets details of the specified scheduled evaluation run.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ScheduledEvaluationRun`

### `ces.projects.locations.apps.scheduledEvaluationRuns.list`

- Versions: v1beta
- `GET https://ces.googleapis.com/v1beta/{+parent}/scheduledEvaluationRuns`
- Lists all scheduled evaluation runs in the given app.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListScheduledEvaluationRunsResponse`

### `ces.projects.locations.apps.scheduledEvaluationRuns.patch`

- Versions: v1beta
- `PATCH https://ces.googleapis.com/v1beta/{+name}`
- Updates a scheduled evaluation run.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `ScheduledEvaluationRun`; Response: `ScheduledEvaluationRun`

### `ces.projects.locations.apps.sessions.generateChatToken`

- Versions: v1, v1beta
- `POST https://ces.googleapis.com/v1/{+name}:generateChatToken`
- Generates a session scoped token for chat widget to authenticate with Session APIs.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GenerateChatTokenRequest`; Response: `GenerateChatTokenResponse`

### `ces.projects.locations.apps.sessions.runSession`

- Versions: v1, v1beta
- `POST https://ces.googleapis.com/v1/{+session}:runSession`
- Initiates a single-turn interaction with the CES agent within a session.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `RunSessionRequest`; Response: `RunSessionResponse`

### `ces.projects.locations.apps.sessions.streamRunSession`

- Versions: v1, v1beta
- `POST https://ces.googleapis.com/v1/{+session}:streamRunSession`
- Initiates a single-turn interaction with the CES agent. Uses server-side streaming to deliver incremental results and partial responses as they are generated. By default, complete responses (e.g., messages from callbacks or full LLM responses) are sent to the client as soon as they are available. To enable streaming individual text chunks directly from the model, set enable_text_streaming to true.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `RunSessionRequest`; Response: `RunSessionResponse`

### `ces.projects.locations.apps.testPersonaVoice`

- Versions: v1beta
- `POST https://ces.googleapis.com/v1beta/{+app}:testPersonaVoice`
- Tests the voice of a persona. Also accepts a default persona.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `TestPersonaVoiceRequest`; Response: `TestPersonaVoiceResponse`

### `ces.projects.locations.apps.tools.create`

- Versions: v1, v1beta
- `POST https://ces.googleapis.com/v1/{+parent}/tools`
- Creates a new tool in the given app.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `Tool`; Response: `Tool`

### `ces.projects.locations.apps.tools.delete`

- Versions: v1, v1beta
- `DELETE https://ces.googleapis.com/v1/{+name}`
- Deletes the specified tool.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `ces.projects.locations.apps.tools.get`

- Versions: v1, v1beta
- `GET https://ces.googleapis.com/v1/{+name}`
- Gets details of the specified tool.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Tool`

### `ces.projects.locations.apps.tools.list`

- Versions: v1, v1beta
- `GET https://ces.googleapis.com/v1/{+parent}/tools`
- Lists tools in the given app.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListToolsResponse`

### `ces.projects.locations.apps.tools.patch`

- Versions: v1, v1beta
- `PATCH https://ces.googleapis.com/v1/{+name}`
- Updates the specified tool.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `Tool`; Response: `Tool`

### `ces.projects.locations.apps.toolsets.create`

- Versions: v1, v1beta
- `POST https://ces.googleapis.com/v1/{+parent}/toolsets`
- Creates a new toolset in the given app.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `Toolset`; Response: `Toolset`

### `ces.projects.locations.apps.toolsets.delete`

- Versions: v1, v1beta
- `DELETE https://ces.googleapis.com/v1/{+name}`
- Deletes the specified toolset.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `ces.projects.locations.apps.toolsets.get`

- Versions: v1, v1beta
- `GET https://ces.googleapis.com/v1/{+name}`
- Gets details of the specified toolset.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Toolset`

### `ces.projects.locations.apps.toolsets.list`

- Versions: v1, v1beta
- `GET https://ces.googleapis.com/v1/{+parent}/toolsets`
- Lists toolsets in the given app.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListToolsetsResponse`

### `ces.projects.locations.apps.toolsets.patch`

- Versions: v1, v1beta
- `PATCH https://ces.googleapis.com/v1/{+name}`
- Updates the specified toolset.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `Toolset`; Response: `Toolset`

### `ces.projects.locations.apps.toolsets.retrieveTools`

- Versions: v1, v1beta
- `POST https://ces.googleapis.com/v1/{+toolset}:retrieveTools`
- Retrieve the list of tools included in the specified toolset.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `RetrieveToolsRequest`; Response: `RetrieveToolsResponse`

### `ces.projects.locations.apps.versions.create`

- Versions: v1, v1beta
- `POST https://ces.googleapis.com/v1/{+parent}/versions`
- Creates a new app version in the given app.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: [`AppVersion`](../../rest-schemas/ces/ces-1.md#appversion) (same fields in v1, v1beta; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes)); Response: [`AppVersion`](../../rest-schemas/ces/ces-1.md#appversion) (same fields in v1, v1beta; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `ces.projects.locations.apps.versions.delete`

- Versions: v1, v1beta
- `DELETE https://ces.googleapis.com/v1/{+name}`
- Deletes the specified app version.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `ces.projects.locations.apps.versions.get`

- Versions: v1, v1beta
- `GET https://ces.googleapis.com/v1/{+name}`
- Gets details of the specified app version.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`AppVersion`](../../rest-schemas/ces/ces-1.md#appversion) (same fields in v1, v1beta; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `ces.projects.locations.apps.versions.getExtendedAgentCard`

- Versions: v1, v1beta
- `GET https://ces.googleapis.com/v1/{+tenant}/extendedAgentCard`
- Gets the extended agent card for the authenticated agent.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `LfA2aV1AgentCard`

### `ces.projects.locations.apps.versions.list`

- Versions: v1, v1beta
- `GET https://ces.googleapis.com/v1/{+parent}/versions`
- Lists all app versions in the given app.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListAppVersionsResponse`](../../rest-schemas/ces/ces-2.md#listappversionsresponse) (same fields in v1, v1beta; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `ces.projects.locations.apps.versions.message.send`

- Versions: v1, v1beta
- `POST https://ces.googleapis.com/v1/{+tenant}/message:send`
- Sends a message to an agent.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `LfA2aV1SendMessageRequest`; Response: `LfA2aV1SendMessageResponse`

### `ces.projects.locations.apps.versions.message.stream`

- Versions: v1, v1beta
- `POST https://ces.googleapis.com/v1/{+tenant}/message:stream`
- Sends a streaming message to an agent, allowing for real-time interaction and status updates. Streaming version of `SendMessage`
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `LfA2aV1SendMessageRequest`; Response: `LfA2aV1StreamResponse`

### `ces.projects.locations.apps.versions.patch`

- Versions: v1, v1beta
- `PATCH https://ces.googleapis.com/v1/{+name}`
- Updates the specified app version.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: [`AppVersion`](../../rest-schemas/ces/ces-1.md#appversion) (same fields in v1, v1beta; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes)); Response: [`AppVersion`](../../rest-schemas/ces/ces-1.md#appversion) (same fields in v1, v1beta; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `ces.projects.locations.apps.versions.restore`

- Versions: v1, v1beta
- `POST https://ces.googleapis.com/v1/{+name}:restore`
- Restores the specified app version. This will create a new app version from the current draft app and overwrite the current draft with the specified app version.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `RestoreAppVersionRequest`; Response: `Operation`

### `ces.projects.locations.get`

- Versions: v1, v1beta
- `GET https://ces.googleapis.com/v1/{+name}`
- Gets information about a location.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Location`

### `ces.projects.locations.getSecuritySettings`

- Versions: v1beta
- `GET https://ces.googleapis.com/v1beta/{+name}`
- Retrieves the security settings for the project and location.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `SecuritySettings`

### `ces.projects.locations.list`

- Versions: v1, v1beta
- `GET https://ces.googleapis.com/v1/{+name}/locations`
- Lists information about the supported locations for this service. This method lists locations based on the resource scope provided in the ListLocationsRequest.name field: \* \*\*Global locations\*\*: If `name` is empty, the method lists the public locations available to all projects. \* \*\*Project-specific locations\*\*: If `name` follows the format `projects/{project}`, the method lists locations visible to that specific project. This includes public, private, or other project-specific locations enabled for the project. For gRPC and client library implementations, the resource name is passed as the `name` field. For direct service calls, the resource name is incorporated into the request path based on the specific service implementation and version.
- In the REST route above, `name` is a required path variable: set it to the project (`projects/{project}`, path pattern `^projects/[^/]+$`). The Discovery document defines no URL for the empty-`name` case in the description above.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListLocationsResponse`

### `ces.projects.locations.operations.cancel`

- Versions: v1, v1beta
- `POST https://ces.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `CancelOperationRequest`; Response: `Empty`

### `ces.projects.locations.operations.delete`

- Versions: v1, v1beta
- `DELETE https://ces.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `ces.projects.locations.operations.get`

- Versions: v1, v1beta
- `GET https://ces.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `ces.projects.locations.operations.list`

- Versions: v1, v1beta
- `GET https://ces.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListOperationsResponse`

### `ces.projects.locations.updateSecuritySettings`

- Versions: v1beta
- `PATCH https://ces.googleapis.com/v1beta/{+name}`
- Updates the security settings for the project and location.
- Scopes: `https://www.googleapis.com/auth/ces`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `SecuritySettings`; Response: `SecuritySettings`

### Example request

Generated from the Discovery entry of `ces.projects.locations.apps.agents.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. This block shows the HTTP form only. To run it, copy the whole subshell of the curl example on `api-access.md` in the cx-agent-studio-deploy-evaluate-access category, keeping `set +x`, `set +a`, `unset TOKEN`, the token command and `curl -q --fail-with-body`, and change only the HTTP method, the URL and the request body (remove `-d` and `Content-Type` for a method without a body). `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/projects/PROJECT/locations/LOCATION/apps/APP/agents/AGENT HTTP/1.1
Host: ces.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `ces.projects.locations.apps.agents.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the app to create an agent in. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}`. |
| `agentId` | query | string | no | Optional. The ID to use for the agent, which will become the final component of the agent's resource name. If not provided, a unique ID will be automatically assigned for the agent. |

### `ces.projects.locations.apps.agents.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the agent to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}/agents/{agentsId}`. |
| `etag` | query | string | no | Optional. The current etag of the agent. If an etag is not provided, the deletion will overwrite any concurrent changes. If an etag is provided and does not match the current etag of the agent, deletion will be blocked and an ABORTED error will be returned. |
| `force` | query | boolean | no | Optional. Indicates whether to forcefully delete the agent, even if it is still referenced by other app/agents/examples. \* If `force = false`, the deletion fails if other agents/examples reference it. \* If `force = true`, delete the agent and remove it from all referencing apps/agents/examples. |

### `ces.projects.locations.apps.agents.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the agent to retrieve. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}/agents/{agentsId}`. |

### `ces.projects.locations.apps.agents.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the app to list agents from. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}`. |
| `filter` | query | string | no | Optional. Filter to be applied when listing the agents. See https://google.aip.dev/160 for more details. |
| `orderBy` | query | string | no | Optional. Field to sort by. Only "name" and "create_time" is supported. See https://google.aip.dev/132#ordering for more details. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. The next_page_token value returned from a previous list AgentService.ListAgents call. In the REST JSON response the field is `nextPageToken` (`ListAgentsResponse`); pass its value as `pageToken`. |

### `ces.projects.locations.apps.agents.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The unique identifier of the agent. Format: `projects/{project}/locations/{location}/apps/{app}/agents/{agent}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}/agents/{agentsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask is used to control which fields get updated. If the mask is not present, all fields will be updated. |

### `ces.projects.locations.apps.assistantSessions.cancelAssistantTurn` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The assistant session whose in-flight turn to cancel. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}/assistantSessions/{assistantSessionsId}`. |

### `ces.projects.locations.apps.assistantSessions.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The app to create the assistant session in Format: `projects/{project}/locations/{location}/apps/{app}` |

### `ces.projects.locations.apps.assistantSessions.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the assistant session to delete. Format: `projects/{project}/locations/{location}/apps/{app}/assistantSessions/{assistant_session}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}/assistantSessions/{assistantSessionsId}`. |

### `ces.projects.locations.apps.assistantSessions.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the assistant session to retrieve. Format: `projects/{project}/locations/{location}/apps/{app}/assistantSessions/{assistant_session}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}/assistantSessions/{assistantSessionsId}`. |

### `ces.projects.locations.apps.assistantSessions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The app to list assistant sessions from. Format: `projects/{project}/locations/{location}/apps/{app}` |
| `filter` | query | string | no | Optional. Filter to be applied when listing the assistant sessions. See https://google.aip.dev/160 for more details. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. The next_page_token value returned from a previous list AssistantService.ListAssistantSessions call. In the REST JSON response the field is `nextPageToken` (`ListAssistantSessionsResponse`); pass its value as `pageToken`. |

### `ces.projects.locations.apps.assistantSessions.streamChatAiAssistant` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The assistant session to be used to run the assistant. Format: `projects/{project}/locations/{location}/apps/{app}/assistantSessions/{assistant_session}` |

### `ces.projects.locations.apps.changelogs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the changelog to retrieve. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}/changelogs/{changelogsId}`. |

### `ces.projects.locations.apps.changelogs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the app to list changelogs from. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}`. |
| `filter` | query | string | no | Optional. Filter to be applied when listing the changelogs. See https://google.aip.dev/160 for more details. The filter string can be used to filter by `action`, `resource_type`, `resource_name`, `author`, and `create_time`. The `:` comparator can be used for case-insensitive partial matching on string fields, while `=` performs an exact case-sensitive match. Examples: \* `action:update` (case-insensitive partial match) \* `action="Create"` (case-sensitive exact match) \* `resource_type:agent` \* `resource_name:my-agent` \* `author:me@example.com` \* `create_time > "2025-01-01T00:00:00Z"` \* `create_time <= "2025-01-01T00:00:00Z" AND resource_type:tool` |
| `orderBy` | query | string | no | Optional. Field to sort by. Only "name" and "create_time" is supported. See https://google.aip.dev/132#ordering for more details. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. The next_page_token value returned from a previous list AgentService.ListChangelogs call. In the REST JSON response the field is `nextPageToken` (`ListChangelogsResponse`); pass its value as `pageToken`. |

### `ces.projects.locations.apps.chatAiAssistant` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `app` | path | string | yes | Required. The app to run assistant for. Format: `projects/{project}/locations/{location}/apps/{app}` |

### `ces.projects.locations.apps.conversations.batchDelete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the app to delete conversations from. Format: `projects/{project}/locations/{location}/apps/{app}` |

### `ces.projects.locations.apps.conversations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the conversation to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}/conversations/{conversationsId}`. |
| `source` | query | string enum | no | Optional. Indicate the source of the conversation. If not set, Source.Live will be applied by default. Values: `SOURCE_UNSPECIFIED`, `LIVE`, `SIMULATOR`, `EVAL`, `AGENT_TOOL`. |

### `ces.projects.locations.apps.conversations.generateEvaluation` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `conversation` | path | string | yes | Required. The conversation to create the golden evaluation for. Format: `projects/{project}/locations/{location}/apps/{app}/conversations/{conversation}` |

### `ces.projects.locations.apps.conversations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the conversation to retrieve. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}/conversations/{conversationsId}`. |
| `source` | query | string enum | no | Optional. Indicate the source of the conversation. If not set, all source will be searched. Values: `SOURCE_UNSPECIFIED`, `LIVE`, `SIMULATOR`, `EVAL`, `AGENT_TOOL`. |

### `ces.projects.locations.apps.conversations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the app to list conversations from. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}`. |
| `filter` | query | string | no | Optional. Filter to be applied when listing the conversations. See https://google.aip.dev/160 for more details. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. The next_page_token value returned from a previous list AgentService.ListConversations call. In the REST JSON response the field is `nextPageToken` (`ListConversationsResponse`); pass its value as `pageToken`. |
| `source` | query | string enum | no | Optional. Indicate the source of the conversation. If not set, Source.Live will be applied by default. Will be deprecated in favor of `sources` field. Values: `SOURCE_UNSPECIFIED`, `LIVE`, `SIMULATOR`, `EVAL`, `AGENT_TOOL`. |
| `sources` | query | repeated string enum | no | Optional. Indicate the sources of the conversations. If not set, all available sources will be applied by default. Values: `SOURCE_UNSPECIFIED`, `LIVE`, `SIMULATOR`, `EVAL`, `AGENT_TOOL`. |

### `ces.projects.locations.apps.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the location to create an app in. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `appId` | query | string | no | Optional. The ID to use for the app, which will become the final component of the app's resource name. If not provided, a unique ID will be automatically assigned for the app. |

### `ces.projects.locations.apps.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the app to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}`. |
| `etag` | query | string | no | Optional. The current etag of the app. If an etag is not provided, the deletion will overwrite any concurrent changes. If an etag is provided and does not match the current etag of the app, deletion will be blocked and an ABORTED error will be returned. |

### `ces.projects.locations.apps.deployments.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent app. Format: `projects/{project}/locations/{location}/apps/{app}` |
| `deploymentId` | query | string | no | Optional. The ID to use for the deployment, which will become the final component of the deployment's resource name. If not provided, a unique ID will be automatically assigned for the deployment. |

### `ces.projects.locations.apps.deployments.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the deployment to delete. Format: `projects/{project}/locations/{location}/apps/{app}/deployments/{deployment}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}/deployments/{deploymentsId}`. |
| `etag` | query | string | no | Optional. The etag of the deployment. If an etag is provided and does not match the current etag of the deployment, deletion will be blocked and an ABORTED error will be returned. |

### `ces.projects.locations.apps.deployments.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the deployment. Format: `projects/{project}/locations/{location}/apps/{app}/deployments/{deployment}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}/deployments/{deploymentsId}`. |

### `ces.projects.locations.apps.deployments.getExtendedAgentCard` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `tenant` | path | string | yes | Resource name in the URL, required on this route (format below). When the selected `AgentInterface` in the Agent Card sets `tenant`, this value must match it (see Notes). Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}/deployments/{deploymentsId}`. |

### `ces.projects.locations.apps.deployments.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent app. Format: `projects/{project}/locations/{location}/apps/{app}` |
| `orderBy` | query | string | no | Optional. Field to sort by. Only "name" and "create_time" is supported. See https://google.aip.dev/132#ordering for more details. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of deployments to return. The service may return fewer than this value. If unspecified, at most 50 deployments will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListDeployments` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListDeployments` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListDeploymentsResponse`); pass its value as `pageToken`. |

### `ces.projects.locations.apps.deployments.message.send` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `tenant` | path | string | yes | Resource name in the URL, required on this route (format below). When the selected `AgentInterface` in the Agent Card sets `tenant`, this value must match it (see Notes). Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}/deployments/{deploymentsId}`. |

### `ces.projects.locations.apps.deployments.message.stream` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `tenant` | path | string | yes | Resource name in the URL, required on this route (format below). When the selected `AgentInterface` in the Agent Card sets `tenant`, this value must match it (see Notes). Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}/deployments/{deploymentsId}`. |

### `ces.projects.locations.apps.deployments.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name of the deployment. Format: `projects/{project}/locations/{location}/apps/{app}/deployments/{deployment}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}/deployments/{deploymentsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The list of fields to update. |

### `ces.projects.locations.apps.evaluationDatasets.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The app to create the evaluation for. Format: `projects/{project}/locations/{location}/apps/{app}` |
| `evaluationDatasetId` | query | string | no | Optional. The ID to use for the evaluation dataset, which will become the final component of the evaluation dataset's resource name. If not provided, a unique ID will be automatically assigned for the evaluation dataset (corrected; see Notes). |

### `ces.projects.locations.apps.evaluationDatasets.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the evaluation dataset to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}/evaluationDatasets/{evaluationDatasetsId}`. |
| `etag` | query | string | no | Optional. The current etag of the evaluation dataset. If an etag is not provided, the deletion will overwrite any concurrent changes. If an etag is provided and does not match the current etag of the evaluation dataset, deletion will be blocked and an ABORTED error will be returned. |

### `ces.projects.locations.apps.evaluationDatasets.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the evaluation dataset to retrieve. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}/evaluationDatasets/{evaluationDatasetsId}`. |

### `ces.projects.locations.apps.evaluationDatasets.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the app to list evaluation datasets from. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}`. |
| `filter` | query | string | no | Optional. Filter to be applied when listing the evaluation datasets. See https://google.aip.dev/160 for more details. |
| `orderBy` | query | string | no | Optional. Field to sort by. Only "name" and "create_time", and "update_time" are supported. Time fields are ordered in descending order, and the name field is ordered in ascending order. If not included, "update_time" will be the default. See https://google.aip.dev/132#ordering for more details. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. The next_page_token value returned from a previous list EvaluationService.ListEvaluationDatasets call. In the REST JSON response the field is `nextPageToken` (`ListEvaluationDatasetsResponse`); pass its value as `pageToken`. |

### `ces.projects.locations.apps.evaluationDatasets.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The unique identifier of this evaluation dataset. Format: `projects/{project}/locations/{location}/apps/{app}/evaluationDatasets/{evaluationDataset}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}/evaluationDatasets/{evaluationDatasetsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask is used to control which fields get updated. If the mask is not present, all fields will be updated. |

### `ces.projects.locations.apps.evaluationExpectations.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The app to create the evaluation expectation for. Format: `projects/{project}/locations/{location}/apps/{app}` |
| `evaluationExpectationId` | query | string | no | Optional. The ID to use for the evaluation expectation, which will become the final component of the evaluation expectation's resource name. If not provided, a unique ID will be automatically assigned for the evaluation expectation. |

### `ces.projects.locations.apps.evaluationExpectations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the evaluation expectation to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}/evaluationExpectations/{evaluationExpectationsId}`. |
| `etag` | query | string | no | Optional. The current etag of the evaluation expectation. If an etag is not provided, the deletion will overwrite any concurrent changes. If an etag is provided and does not match the current etag of the evaluation expectation, deletion will be blocked and an ABORTED error will be returned. |

### `ces.projects.locations.apps.evaluationExpectations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the evaluation expectation to retrieve. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}/evaluationExpectations/{evaluationExpectationsId}`. |

### `ces.projects.locations.apps.evaluationExpectations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the app to list evaluation expectations from. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}`. |
| `filter` | query | string | no | Optional. Filter to be applied when listing the evaluation expectations. See https://google.aip.dev/160 for more details. |
| `orderBy` | query | string | no | Optional. Field to sort by. Only "name" and "create_time", and "update_time" are supported. Time fields are ordered in descending order, and the name field is ordered in ascending order. If not included, "update_time" will be the default. See https://google.aip.dev/132#ordering for more details. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. The next_page_token value returned from a previous list EvaluationService.ListEvaluationExpectations call. In the REST JSON response the field is `nextPageToken` (`ListEvaluationExpectationsResponse`); pass its value as `pageToken`. |

### `ces.projects.locations.apps.evaluationExpectations.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The unique identifier of this evaluation expectation. Format: `projects/{project}/locations/{location}/apps/{app}/evaluationExpectations/{evaluation_expectation}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}/evaluationExpectations/{evaluationExpectationsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask is used to control which fields get updated. If the mask is not present, all fields will be updated. |

### `ces.projects.locations.apps.evaluationRuns.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the evaluation run to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}/evaluationRuns/{evaluationRunsId}`. |

### `ces.projects.locations.apps.evaluationRuns.export` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the app to export evaluation runs from. Format: `projects/{project}/locations/{location}/apps/{app}` |

### `ces.projects.locations.apps.evaluationRuns.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the evaluation run to retrieve. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}/evaluationRuns/{evaluationRunsId}`. |

### `ces.projects.locations.apps.evaluationRuns.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the app to list evaluation runs from. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}`. |
| `filter` | query | string | no | Optional. Filter to be applied when listing the evaluation runs. See https://google.aip.dev/160 for more details. |
| `orderBy` | query | string | no | Optional. Field to sort by. Only "name" and "create_time", and "update_time" are supported. Time fields are ordered in descending order, and the name field is ordered in ascending order. If not included, "update_time" will be the default. See https://google.aip.dev/132#ordering for more details. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. The next_page_token value returned from a previous list EvaluationService.ListEvaluationRuns call. In the REST JSON response the field is `nextPageToken` (`ListEvaluationRunsResponse`); pass its value as `pageToken`. |

### `ces.projects.locations.apps.evaluations.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The app to create the evaluation for. Format: `projects/{project}/locations/{location}/apps/{app}` |
| `evaluationId` | query | string | no | Optional. The ID to use for the evaluation, which will become the final component of the evaluation's resource name. If not provided, a unique ID will be automatically assigned for the evaluation. |

### `ces.projects.locations.apps.evaluations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the evaluation to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}/evaluations/{evaluationsId}`. |
| `etag` | query | string | no | Optional. The current etag of the evaluation. If an etag is not provided, the deletion will overwrite any concurrent changes. If an etag is provided and does not match the current etag of the evaluation, deletion will be blocked and an ABORTED error will be returned. |
| `force` | query | boolean | no | Optional. Indicates whether to forcefully delete the evaluation, even if it is still referenced by evaluation datasets. \* If `force = false`, the deletion will fail if any datasets still reference the evaluation. \* If `force = true`, all existing references from datasets will be removed and the evaluation will be deleted. |

### `ces.projects.locations.apps.evaluations.export` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the app to export evaluations from. Format: `projects/{project}/locations/{location}/apps/{app}` |

### `ces.projects.locations.apps.evaluations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the evaluation to retrieve. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}/evaluations/{evaluationsId}`. |

### `ces.projects.locations.apps.evaluations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the app to list evaluations from. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}`. |
| `evaluationFilter` | query | string | no | Optional. Filter to be applied on the evaluation when listing the evaluations. See https://google.aip.dev/160 for more details. Supported fields: evaluation_datasets |
| `evaluationRunFilter` | query | string | no | Optional. Filter string for fields on the associated EvaluationRun resources. See https://google.aip.dev/160 for more details. Supported fields: create_time, initiated_by, app_version_display_name |
| `filter` | query | string | no | Optional. Deprecated: Use evaluation_filter and evaluation_run_filter instead. |
| `lastTenResults` | query | boolean | no | Optional. Whether to include the last 10 evaluation results for each evaluation in the response. |
| `orderBy` | query | string | no | Optional. Field to sort by. Only "name" and "create_time", and "update_time" are supported. Time fields are ordered in descending order, and the name field is ordered in ascending order. If not included, "update_time" will be the default. See https://google.aip.dev/132#ordering for more details. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. The next_page_token value returned from a previous list EvaluationService.ListEvaluations call. In the REST JSON response the field is `nextPageToken` (`ListEvaluationsResponse`); pass its value as `pageToken`. |

### `ces.projects.locations.apps.evaluations.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The unique identifier of this evaluation. Format: `projects/{project}/locations/{location}/apps/{app}/evaluations/{evaluation}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}/evaluations/{evaluationsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask is used to control which fields get updated. If the mask is not present, all fields will be updated. |

### `ces.projects.locations.apps.evaluations.results.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the evaluation result to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}/evaluations/{evaluationsId}/results/{resultsId}`. |

### `ces.projects.locations.apps.evaluations.results.export` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the evaluation to export evaluation results from. Format: `projects/{project}/locations/{location}/apps/{app}/evaluations/{evaluation}` |

### `ces.projects.locations.apps.evaluations.results.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the evaluation result to retrieve. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}/evaluations/{evaluationsId}/results/{resultsId}`. |

### `ces.projects.locations.apps.evaluations.results.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the evaluation to list evaluation results from. To filter by evaluation run, use `-` as the evaluation ID and specify the evaluation run ID in the filter. For example: `projects/{project}/locations/{location}/apps/{app}/evaluations/-` |
| `filter` | query | string | no | Optional. Filter to be applied when listing the evaluation results. See https://google.aip.dev/160 for more details. |
| `orderBy` | query | string | no | Optional. Field to sort by. Only "name" and "create_time", and "update_time" are supported. Time fields are ordered in descending order, and the name field is ordered in ascending order. If not included, "update_time" will be the default. See https://google.aip.dev/132#ordering for more details. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. The next_page_token value returned from a previous list EvaluationService.ListEvaluationResults call. In the REST JSON response the field is `nextPageToken` (`ListEvaluationResultsResponse`); pass its value as `pageToken`. |

### `ces.projects.locations.apps.evaluations.results.runEvaluationResultMetrics` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `evaluationResultId` | path | string | yes | Required. The evaluation result to run metrics for. Format: `projects/{project}/locations/{location}/apps/{app}/evaluations/{evaluation}/results/{evaluation_result_id}` |

### `ces.projects.locations.apps.evaluations.uploadEvaluationAudio` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the Evaluation for which to upload the evaluation audio. Format: `projects/{project}/locations/{location}/apps/{app}/evaluations/{evaluation}` |

### `ces.projects.locations.apps.examples.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the app to create an example in. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}`. |
| `exampleId` | query | string | no | Optional. The ID to use for the example, which will become the final component of the example's resource name. If not provided, a unique ID will be automatically assigned for the example. |

### `ces.projects.locations.apps.examples.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the example to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}/examples/{examplesId}`. |
| `etag` | query | string | no | Optional. The current etag of the example. If an etag is not provided, the deletion will overwrite any concurrent changes. If an etag is provided and does not match the current etag of the example, deletion will be blocked and an ABORTED error will be returned. |

### `ces.projects.locations.apps.examples.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the example to retrieve. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}/examples/{examplesId}`. |

### `ces.projects.locations.apps.examples.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the app to list examples from. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}`. |
| `filter` | query | string | no | Optional. Filter to be applied when listing the examples. See https://google.aip.dev/160 for more details. |
| `orderBy` | query | string | no | Optional. Field to sort by. Only "name" and "create_time" is supported. See https://google.aip.dev/132#ordering for more details. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. The next_page_token value returned from a previous list AgentService.ListExamples call. In the REST JSON response the field is `nextPageToken` (`ListExamplesResponse`); pass its value as `pageToken`. |

### `ces.projects.locations.apps.examples.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The unique identifier of the example. Format: `projects/{project}/locations/{location}/apps/{app}/examples/{example}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}/examples/{examplesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask is used to control which fields get updated. If the mask is not present, all fields will be updated. |

### `ces.projects.locations.apps.executeTool` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the app which the tool/toolset belongs to. Format: `projects/{project}/locations/{location}/apps/{app}` |

### `ces.projects.locations.apps.exportApp` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the app to export. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}`. |

### `ces.projects.locations.apps.generateAppResource` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the app to generate the resource for. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}`. |

### `ces.projects.locations.apps.generateOnboardingSuggestions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The app whose zero state is being rendered. Format: `projects/{project}/locations/{location}/apps/{app}` |

### `ces.projects.locations.apps.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the app to retrieve. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}`. |

### `ces.projects.locations.apps.getExtendedAgentCard` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `tenant` | path | string | yes | Resource name in the URL, required on this route (format below). When the selected `AgentInterface` in the Agent Card sets `tenant`, this value must match it (see Notes). Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}`. |

### `ces.projects.locations.apps.guardrails.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the app to create a guardrail in. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}`. |
| `guardrailId` | query | string | no | Optional. The ID to use for the guardrail, which will become the final component of the guardrail's resource name. If not provided, a unique ID will be automatically assigned for the guardrail. |

### `ces.projects.locations.apps.guardrails.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the guardrail to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}/guardrails/{guardrailsId}`. |
| `etag` | query | string | no | Optional. The current etag of the guardrail. If an etag is not provided, the deletion will overwrite any concurrent changes. If an etag is provided and does not match the current etag of the guardrail, deletion will be blocked and an ABORTED error will be returned. |
| `force` | query | boolean | no | Optional. Indicates whether to forcefully delete the guardrail, even if it is still referenced by app/agents. \* If `force = false`, the deletion fails if any apps/agents still reference the guardrail. \* If `force = true`, all existing references from apps/agents will be removed and the guardrail will be deleted. |

### `ces.projects.locations.apps.guardrails.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the guardrail to retrieve. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}/guardrails/{guardrailsId}`. |

### `ces.projects.locations.apps.guardrails.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the app to list guardrails from. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}`. |
| `filter` | query | string | no | Optional. Filter to be applied when listing the guardrails. See https://google.aip.dev/160 for more details. |
| `orderBy` | query | string | no | Optional. Field to sort by. Only "name" and "create_time" is supported. See https://google.aip.dev/132#ordering for more details. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. The next_page_token value returned from a previous list AgentService.ListGuardrails call. In the REST JSON response the field is `nextPageToken` (`ListGuardrailsResponse`); pass its value as `pageToken`. |

### `ces.projects.locations.apps.guardrails.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The unique identifier of the guardrail. Format: `projects/{project}/locations/{location}/apps/{app}/guardrails/{guardrail}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}/guardrails/{guardrailsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask is used to control which fields get updated. If the mask is not present, all fields will be updated. |

### `ces.projects.locations.apps.importApp` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name with the location of the app to import. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `ces.projects.locations.apps.importEvaluations` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The app to import the evaluations into. Format: `projects/{project}/locations/{location}/apps/{app}` |

### `ces.projects.locations.apps.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the location to list apps from. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | Optional. Filter to be applied when listing the apps. See https://google.aip.dev/160 for more details. |
| `orderBy` | query | string | no | Optional. Field to sort by. Only "name" and "create_time" is supported. See https://google.aip.dev/132#ordering for more details. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. The next_page_token value returned from a previous list AgentService.ListApps call. In the REST JSON response the field is `nextPageToken` (`ListAppsResponse`); pass its value as `pageToken`. |

### `ces.projects.locations.apps.message.send` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `tenant` | path | string | yes | Resource name in the URL, required on this route (format below). When the selected `AgentInterface` in the Agent Card sets `tenant`, this value must match it (see Notes). Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}`. |

### `ces.projects.locations.apps.message.stream` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `tenant` | path | string | yes | Resource name in the URL, required on this route (format below). When the selected `AgentInterface` in the Agent Card sets `tenant`, this value must match it (see Notes). Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}`. |

### `ces.projects.locations.apps.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The unique identifier of the app. Format: `projects/{project}/locations/{location}/apps/{app}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask is used to control which fields get updated. If the mask is not present, all fields will be updated. |

### `ces.projects.locations.apps.retrieveToolSchema` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the app which the tool/toolset belongs to. Format: `projects/{project}/locations/{location}/apps/{app}` |

### `ces.projects.locations.apps.runAssistant` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `app` | path | string | yes | Required. The app to run assistant for. Format: `projects/{project}/locations/{location}/apps/{app}` |

### `ces.projects.locations.apps.runEvaluation` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `app` | path | string | yes | Required. The app to evaluate. Format: `projects/{project}/locations/{location}/apps/{app}` |

### `ces.projects.locations.apps.scheduledEvaluationRuns.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The app to create the scheduled evaluation run for. Format: `projects/{project}/locations/{location}/apps/{app}` |
| `scheduledEvaluationRunId` | query | string | no | Optional. The ID to use for the scheduled evaluation run, which will become the final component of the scheduled evaluation run's resource name. If not provided, a unique ID will be automatically assigned. |

### `ces.projects.locations.apps.scheduledEvaluationRuns.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the scheduled evaluation run to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}/scheduledEvaluationRuns/{scheduledEvaluationRunsId}`. |
| `etag` | query | string | no | Optional. The etag of the ScheduledEvaluationRun. If provided, it must match the server's etag. |

### `ces.projects.locations.apps.scheduledEvaluationRuns.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the scheduled evaluation run to retrieve. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}/scheduledEvaluationRuns/{scheduledEvaluationRunsId}`. |

### `ces.projects.locations.apps.scheduledEvaluationRuns.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the app to list scheduled evaluation runs from. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}`. |
| `filter` | query | string | no | Optional. Filter to be applied when listing the scheduled evaluation runs. See https://google.aip.dev/160 for more details. Currently supports filtering by: \* request.evaluations:evaluation_id \* request.evaluation_dataset:evaluation_dataset_id |
| `orderBy` | query | string | no | Optional. Field to sort by. Supported fields are: "name" (ascending), "create_time" (descending), "update_time" (descending), "next_scheduled_execution" (ascending), and "last_completed_run.create_time" (descending). If not included, "update_time" will be the default. See https://google.aip.dev/132#ordering for more details. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. The next_page_token value returned from a previous list EvaluationService.ListScheduledEvaluationRuns call. In the REST JSON response the field is `nextPageToken` (`ListScheduledEvaluationRunsResponse`); pass its value as `pageToken`. |

### `ces.projects.locations.apps.scheduledEvaluationRuns.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The unique identifier of the scheduled evaluation run config. Format: projects/{projectId}/locations/{locationId}/apps/{appId}/scheduledEvaluationRuns/{scheduledEvaluationRunId} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}/scheduledEvaluationRuns/{scheduledEvaluationRunsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask is used to control which fields get updated. If the mask is not present, all fields will be updated. |

### `ces.projects.locations.apps.sessions.generateChatToken` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The session name to generate the chat token for. Format: projects/{project}/locations/{location}/apps/{app}/sessions/{session} |

### `ces.projects.locations.apps.sessions.runSession` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `session` | path | string | yes | Required. The unique identifier of the session. Format: `projects/{project}/locations/{location}/apps/{app}/sessions/{session}` |

### `ces.projects.locations.apps.sessions.streamRunSession` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `session` | path | string | yes | Required. The unique identifier of the session. Format: `projects/{project}/locations/{location}/apps/{app}/sessions/{session}`. For SSE, add `?alt=sse` and the header `Accept: text/event-stream` (from the official A2A guide, not the Discovery `alt` enum; see the `streamRunSession` line in Notes). |

### `ces.projects.locations.apps.testPersonaVoice` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `app` | path | string | yes | Required. the resource name of the app to test the persona voice for. Format: `projects/{project}/locations/{location}/apps/{app}` |

### `ces.projects.locations.apps.tools.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the app to create a tool in. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}`. |
| `toolId` | query | string | no | Optional. The ID to use for the tool, which will become the final component of the tool's resource name. If not provided, a unique ID will be automatically assigned for the tool. |

### `ces.projects.locations.apps.tools.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the tool to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}/tools/{toolsId}`. |
| `etag` | query | string | no | Optional. The current etag of the tool. If an etag is not provided, the deletion will overwrite any concurrent changes. If an etag is provided and does not match the current etag of the tool, deletion will be blocked and an ABORTED error will be returned. |
| `force` | query | boolean | no | Optional. Indicates whether to forcefully delete the tool, even if it is still referenced by agents/examples. \* If `force = false`, the deletion will fail if any agents still reference the tool. \* If `force = true`, all existing references from agents will be removed and the tool will be deleted. |

### `ces.projects.locations.apps.tools.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the tool to retrieve. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}/tools/{toolsId}`. |

### `ces.projects.locations.apps.tools.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the app to list tools from. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}`. |
| `filter` | query | string | no | Optional. Filter to be applied when listing the tools. Use "include_system_tools=true" to include system tools in the response. See https://google.aip.dev/160 for more details. |
| `orderBy` | query | string | no | Optional. Field to sort by. Only "name" and "create_time" is supported. See https://google.aip.dev/132#ordering for more details. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. The next_page_token value returned from a previous list AgentService.ListTools call. In the REST JSON response the field is `nextPageToken` (`ListToolsResponse`); pass its value as `pageToken`. |

### `ces.projects.locations.apps.tools.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name of the tool. Format: \* `projects/{project}/locations/{location}/apps/{app}/tools/{tool}` for standalone tools. \* `projects/{project}/locations/{location}/apps/{app}/toolsets/{toolset}/tools/{tool}` for tools retrieved from a toolset. These tools are dynamic and output-only; they cannot be referenced directly where a tool is expected. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}/tools/{toolsId}`. In the text, `projects/{project}/locations/{location}/apps/{app}/toolsets/{toolset}/tools/{tool}` names another route, not this method (see Notes). |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask is used to control which fields get updated. If the mask is not present, all fields will be updated. |

### `ces.projects.locations.apps.toolsets.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the app to create a toolset in. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}`. |
| `toolsetId` | query | string | no | Optional. The ID to use for the toolset, which will become the final component of the toolset's resource name. If not provided, a unique ID will be automatically assigned for the toolset. |

### `ces.projects.locations.apps.toolsets.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the toolset to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}/toolsets/{toolsetsId}`. |
| `etag` | query | string | no | Optional. The current etag of the toolset. If an etag is not provided, the deletion will overwrite any concurrent changes. If an etag is provided and does not match the current etag of the toolset, deletion will be blocked and an ABORTED error will be returned. |
| `force` | query | boolean | no | Optional. Indicates whether to forcefully delete the toolset, even if it is still referenced by app/agents. \* If `force = false`, the deletion fails if any agents still reference the toolset. \* If `force = true`, all existing references from agents will be removed and the toolset will be deleted. |

### `ces.projects.locations.apps.toolsets.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the toolset to retrieve. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}/toolsets/{toolsetsId}`. |

### `ces.projects.locations.apps.toolsets.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the app to list toolsets from. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}`. |
| `filter` | query | string | no | Optional. Filter to be applied when listing the toolsets. See https://google.aip.dev/160 for more details. |
| `orderBy` | query | string | no | Optional. Field to sort by. Only "name" and "create_time" is supported. See https://google.aip.dev/132#ordering for more details. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. The next_page_token value returned from a previous list AgentService.ListToolsets call. In the REST JSON response the field is `nextPageToken` (`ListToolsetsResponse`); pass its value as `pageToken`. |

### `ces.projects.locations.apps.toolsets.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The unique identifier of the toolset. Format: `projects/{project}/locations/{location}/apps/{app}/toolsets/{toolset}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}/toolsets/{toolsetsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask is used to control which fields get updated. If the mask is not present, all fields will be updated. |

### `ces.projects.locations.apps.toolsets.retrieveTools` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `toolset` | path | string | yes | Required. The name of the toolset to retrieve the tools for. Format: `projects/{project}/locations/{location}/apps/{app}/toolsets/{toolset}` |

### `ces.projects.locations.apps.versions.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the app to create an app version in. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}`. |
| `appVersionId` | query | string | no | Optional. The ID to use for the app version, which will become the final component of the app version's resource name. If not provided, a unique ID will be automatically assigned for the app version. |

### `ces.projects.locations.apps.versions.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the app version to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}/versions/{versionsId}`. |
| `etag` | query | string | no | Optional. The current etag of the app version. If an etag is not provided, the deletion will overwrite any concurrent changes. If an etag is provided and does not match the current etag of the app version, deletion will be blocked and an ABORTED error will be returned. |

### `ces.projects.locations.apps.versions.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the app version to retrieve. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}/versions/{versionsId}`. |

### `ces.projects.locations.apps.versions.getExtendedAgentCard` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `tenant` | path | string | yes | Resource name in the URL, required on this route (format below). When the selected `AgentInterface` in the Agent Card sets `tenant`, this value must match it (see Notes). Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}/versions/{versionsId}`. |

### `ces.projects.locations.apps.versions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the app to list app versions from. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}`. |
| `filter` | query | string | no | Optional. Filter to be applied when listing the app versions. See https://google.aip.dev/160 for more details. |
| `orderBy` | query | string | no | Optional. Field to sort by. Only "name" and "create_time" is supported. See https://google.aip.dev/132#ordering for more details. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. The next_page_token value returned from a previous list AgentService.ListAppVersions call. In the REST JSON response the field is `nextPageToken` (`ListAppVersionsResponse`); pass its value as `pageToken`. |

### `ces.projects.locations.apps.versions.message.send` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `tenant` | path | string | yes | Resource name in the URL, required on this route (format below). When the selected `AgentInterface` in the Agent Card sets `tenant`, this value must match it (see Notes). Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}/versions/{versionsId}`. |

### `ces.projects.locations.apps.versions.message.stream` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `tenant` | path | string | yes | Resource name in the URL, required on this route (format below). When the selected `AgentInterface` in the Agent Card sets `tenant`, this value must match it (see Notes). Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}/versions/{versionsId}`. |

### `ces.projects.locations.apps.versions.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The unique identifier of the app version. Format: `projects/{project}/locations/{location}/apps/{app}/versions/{version}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}/versions/{versionsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The list of fields to update. If empty, fields `display_name` and `description` will be updated. In the REST URL, send each path in lowerCamelCase: `displayName` (see Notes). |

### `ces.projects.locations.apps.versions.restore` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the app version to restore. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/apps/{appsId}/versions/{versionsId}`. |

### `ces.projects.locations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Resource name for the location. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `ces.projects.locations.getSecuritySettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the security settings to retrieve. Format: `projects/{project}/locations/{location}/securitySettings` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/securitySettings`. |

### `ces.projects.locations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource that owns the locations collection, if applicable. Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `extraLocationTypes` | query | repeated string | no | Optional. Do not use this field unless explicitly documented otherwise. This is primarily for internal usage. |
| `filter` | query | string | no | A filter to narrow down results to a preferred subset. The filtering language accepts strings like `"displayName=tokyo"`, and is documented in more detail in AIP-160 (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return. If not set, the service selects a default. |
| `pageToken` | query | string | no | A page token received from the `next_page_token` field in the response. Send that page token to receive the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListLocationsResponse`); pass its value as `pageToken`. |

### `ces.projects.locations.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `ces.projects.locations.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `ces.projects.locations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `ces.projects.locations.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. For example, when `name` is set to `"projects/example/locations/-"`. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`.) The example `projects/example/locations/-` is the common `google.longrunning` text; whether this API supports `-` (reading across locations) is not documented, see Notes. |

### `ces.projects.locations.updateSecuritySettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The unique identifier of the security settings. Format: `projects/{project}/locations/{location}/securitySettings` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/securitySettings`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask is used to control which fields get updated. If the mask is not present, all fields will be updated. |

## Notes

- Generated from the Discovery document(s) v1, v1beta of `ces` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/ces.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20261016) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/ces.v1.json, v1beta (revision 20261016) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/ces.v1beta.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/ces/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Path variables described as "Optional" in the Discovery document are still required by the route shown, so they are `yes` in the Required column: `tenant` in `ces.projects.locations.apps.deployments.getExtendedAgentCard`, `tenant` in `ces.projects.locations.apps.deployments.message.send`, `tenant` in `ces.projects.locations.apps.deployments.message.stream`, `tenant` in `ces.projects.locations.apps.getExtendedAgentCard`, `tenant` in `ces.projects.locations.apps.message.send`, `tenant` in `ces.projects.locations.apps.message.stream`, `tenant` in `ces.projects.locations.apps.versions.getExtendedAgentCard`, `tenant` in `ces.projects.locations.apps.versions.message.send`, `tenant` in `ces.projects.locations.apps.versions.message.stream`. Their "Optional" disagrees with the URL template, and the Discovery document defines no URL without that segment; their descriptions in the table are corrected to say that they are required. Where a sibling method covers an alternative parent (another resource's method listed separately), call that method's route instead.
- Regional endpoints: the Discovery documents (`ces` v1 revision 20261016, v1beta revision 20261016) each list 2 endpoints of the form `https://ces.LOCATION.rep.googleapis.com/` (Regional Endpoint), for LOCATION in `eu`, `us`. The method URLs above use the global host `https://ces.googleapis.com/`; to send a request through one of these endpoints, replace the host with the endpoint for the resource's location (for example `https://ces.us.rep.googleapis.com/`) and keep the path.
- Not confirmed: the `returnPartialSuccess` description of the `operations.list` methods marked "is the common `google.longrunning` text" keeps the example `projects/example/locations/-` because it matches the method's `flatPath`, but the example comes from the common `google.longrunning` text, and neither the Discovery document nor the official docs used here say whether this API supports `-` in place of a location; the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise".
- Clarified from the Discovery document: where a path variable's description lists resource-name forms of several routes, the sentence "In the text, `X` names another route, not this method" names the forms whose collections differ from the method's `flatPath`; where every form in the description belongs to another route, the cell starts with the format for this method and quotes the Discovery description after it ("The Discovery description reads ..."); substituting such a form into this method's URL sends the request to the other route. The method ID in parentheses is the one method of this Discovery document whose `flatPath` has those collections and that has the same resource and verb (or the same verb, or for a single resource such as `cmekConfig` the matching `get...` / `update...` method); without one, use only the format for this method.
- Source inconsistency: for `ces.projects.locations.apps.conversations.list` (v1 and v1beta, revision 20261016), `source` says "If not set, Source.Live will be applied by default. Will be deprecated in favor of `sources` field." and `sources` says "If not set, all available sources will be applied by default." Neither the Discovery documents nor the source proto (`google/cloud/ces/v1/agent_service.proto` and its `v1beta` counterpart, googleapis commit `5ce0245`) says which default applies when both are omitted, or which wins when both are set, so set `sources` explicitly and leave out `source`. On this method `source` is announced as deprecated but is not marked `deprecated: true`. The `source` parameter of `conversations.get` and `conversations.delete` is `deprecated: true` in v1 and v1beta, with no replacement stated.
- Deprecated: `filter` of `ces.projects.locations.apps.evaluations.list` (the method is in v1beta only; `deprecated: true`) says "Deprecated: Use evaluation_filter and evaluation_run_filter instead."; the REST query parameters are `evaluationFilter` and `evaluationRunFilter`.
- `ces.projects.locations.apps.sessions.streamRunSession`: the official A2A guide (https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio/tool/a2a-protocol) calls this method with `?alt=sse` and `Accept: text/event-stream`, although the `alt` enum in the Discovery documents lists only `json`, `media` and `proto`. `enable_text_streaming` in the description is the JSON field `config.enableTextStreaming` (`SessionConfig`). The full request is on `a2a-pass-through.md` in the cx-agent-studio-tools category.
- Field masks in a REST URL: the descriptions list proto field names in snake_case. In a REST URL the field mask is the JSON form, and the protobuf `field_mask.proto` (tag v33.1, https://github.com/protocolbuffers/protobuf/blob/v33.1/src/google/protobuf/field_mask.proto) says under "JSON Encoding of Field Masks": "In JSON, a field mask is encoded as a single string where paths are separated by a comma. Fields name in each path are converted to/from lower-camel naming conventions.".
- `tenant` of the A2A methods: the Discovery description is "Optional. Opaque routing identifier. Must match the `tenant` value from the selected `AgentInterface` in the Agent Card when that field is set."; the table states the URL use first because these routes contain `{+tenant}`. A `message:send` request with the app resource name in the URL is on `a2a-protocol.md` in the cx-agent-studio-tools category.
- Corrected from the Discovery document: `evaluationDatasetId` of `ces.projects.locations.apps.evaluationDatasets.create` (v1beta) says "If not provided, a unique ID will be automatically assigned for the evaluation."; the same description says this ID becomes the final component of the evaluation dataset's resource name, so the table says "evaluation dataset".
- Source: https://ces.googleapis.com/$discovery/rest?version=v1, https://ces.googleapis.com/$discovery/rest?version=v1beta (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
