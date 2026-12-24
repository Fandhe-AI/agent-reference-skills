---
source:
  - https://discoveryengine.googleapis.com/$discovery/rest?version=v1
  - https://discoveryengine.googleapis.com/$discovery/rest?version=v1beta
  - https://discoveryengine.googleapis.com/$discovery/rest?version=v1alpha
---

# Discovery Engine API REST API (discoveryengine) (part 2/4)

## Signature / Usage

Base URL: `https://discoveryengine.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line, and a parameter or parameter enum value that not every listed version has is marked with its versions ("Only in ...", "Values only in some versions"; "No enum values in ..." means that the parameter lists no values in those versions); a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and the other parameter details of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `discoveryengine.projects.locations.collections.dataStores.widgetConfigs.get`

- Versions: v1, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}`
- Gets a WidgetConfig.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1WidgetConfig` (v1)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1widgetconfig), [`GoogleCloudDiscoveryengineV1alphaWidgetConfig` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphawidgetconfig)

### `discoveryengine.projects.locations.collections.dataStores.widgetConfigs.patch`

- Versions: v1, v1alpha
- `PATCH https://discoveryengine.googleapis.com/v1/{+name}`
- Update a WidgetConfig.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1WidgetConfig` (v1)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1widgetconfig), [`GoogleCloudDiscoveryengineV1alphaWidgetConfig` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphawidgetconfig); Response: [`GoogleCloudDiscoveryengineV1WidgetConfig` (v1)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1widgetconfig), [`GoogleCloudDiscoveryengineV1alphaWidgetConfig` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphawidgetconfig)

### `discoveryengine.projects.locations.collections.delete`

- Versions: v1, v1alpha
- `DELETE https://discoveryengine.googleapis.com/v1/{+name}`
- Deletes a Collection.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.collections.engines.analytics.exportMetrics`

- Versions: v1alpha
- `POST https://discoveryengine.googleapis.com/v1alpha/{+analytics}:exportMetrics`
- Exports metrics.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudDiscoveryengineV1alphaExportMetricsRequest`; Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.collections.engines.analytics.getConfig`

- Versions: v1alpha
- `GET https://discoveryengine.googleapis.com/v1alpha/{+name}`
- Gets the AnalyticsConfig.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleCloudDiscoveryengineV1alphaAnalyticsConfig`

### `discoveryengine.projects.locations.collections.engines.analytics.updateConfig`

- Versions: v1alpha
- `PATCH https://discoveryengine.googleapis.com/v1alpha/{+name}`
- Updates the AnalyticsConfig for analytics.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudDiscoveryengineV1alphaAnalyticsConfig`; Response: `GoogleCloudDiscoveryengineV1alphaAnalyticsConfig`

### `discoveryengine.projects.locations.collections.engines.assistants.agents.a2a.v1.getCard`

- Versions: v1
- `GET https://discoveryengine.googleapis.com/v1/{+tenant}/a2a/v1/card`
- GetAgentCard returns the agent card for the agent.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `A2aV1AgentCard`

### `discoveryengine.projects.locations.collections.engines.assistants.agents.a2a.v1.message.send`

- Versions: v1
- `POST https://discoveryengine.googleapis.com/v1/{+tenant}/a2a/v1/message:send`
- Send a message to the agent. This is a blocking call that will return the task once it is completed, or a LRO if requested.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `A2aV1SendMessageRequest`; Response: `A2aV1SendMessageResponse`

### `discoveryengine.projects.locations.collections.engines.assistants.agents.a2a.v1.message.stream`

- Versions: v1
- `POST https://discoveryengine.googleapis.com/v1/{+tenant}/a2a/v1/message:stream`
- SendStreamingMessage is a streaming call that will return a stream of task update events until the Task is in an interrupted or terminal state.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `A2aV1SendMessageRequest`; Response: `A2aV1StreamResponse`

### `discoveryengine.projects.locations.collections.engines.assistants.agents.a2a.v1.tasks.cancel`

- Versions: v1
- `POST https://discoveryengine.googleapis.com/v1/{+tenant}/a2a/v1/{+name}:cancel`
- Cancel a task from the agent. If supported one should expect no more task updates for the task.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `A2aV1CancelTaskRequest`; Response: `A2aV1Task`

### `discoveryengine.projects.locations.collections.engines.assistants.agents.a2a.v1.tasks.get`

- Versions: v1
- `GET https://discoveryengine.googleapis.com/v1/{+tenant}/a2a/v1/{+name}`
- Get the current state of a task from the agent.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `A2aV1Task`

### `discoveryengine.projects.locations.collections.engines.assistants.agents.a2a.v1.tasks.pushNotificationConfigs.create`

- Versions: v1
- `POST https://discoveryengine.googleapis.com/v1/{+tenant}/a2a/v1/{+parent}`
- Set a push notification config for a task.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `A2aV1TaskPushNotificationConfig`; Response: `A2aV1TaskPushNotificationConfig`

### `discoveryengine.projects.locations.collections.engines.assistants.agents.a2a.v1.tasks.pushNotificationConfigs.delete`

- Versions: v1
- `DELETE https://discoveryengine.googleapis.com/v1/{+tenant}/a2a/v1/{+name}`
- Delete a push notification config for a task.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleProtobufEmpty`

### `discoveryengine.projects.locations.collections.engines.assistants.agents.a2a.v1.tasks.pushNotificationConfigs.get`

- Versions: v1
- `GET https://discoveryengine.googleapis.com/v1/{+tenant}/a2a/v1/{+name}`
- Get a push notification config for a task.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `A2aV1TaskPushNotificationConfig`

### `discoveryengine.projects.locations.collections.engines.assistants.agents.a2a.v1.tasks.pushNotificationConfigs.list`

- Versions: v1
- `GET https://discoveryengine.googleapis.com/v1/{+tenant}/a2a/v1/{+parent}/pushNotificationConfigs`
- Get a list of push notifications configured for a task.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `A2aV1ListTaskPushNotificationConfigResponse`

### `discoveryengine.projects.locations.collections.engines.assistants.agents.a2a.v1.tasks.subscribe`

- Versions: v1
- `GET https://discoveryengine.googleapis.com/v1/{+tenant}/a2a/v1/{+name}:subscribe`
- TaskSubscription is a streaming call that will return a stream of task update events. This attaches the stream to an existing in process task. If the task is complete the stream will return the completed task (like GetTask) and close the stream.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `A2aV1StreamResponse`

### `discoveryengine.projects.locations.collections.engines.assistants.agents.create`

- Versions: v1alpha
- `POST https://discoveryengine.googleapis.com/v1alpha/{+parent}/agents`
- Creates an Agent.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudDiscoveryengineV1alphaAgent`; Response: `GoogleCloudDiscoveryengineV1alphaAgent`

### `discoveryengine.projects.locations.collections.engines.assistants.agents.delete`

- Versions: v1alpha
- `DELETE https://discoveryengine.googleapis.com/v1alpha/{+name}`
- Deletes an Agent.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.collections.engines.assistants.agents.files.import`

- Versions: v1alpha
- `POST https://discoveryengine.googleapis.com/v1alpha/{+parent}/files:import`
- Imports a file to an Agent. Currently only No-Code agents are supported.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudDiscoveryengineV1alphaImportAgentFileRequest`; Response: `GoogleCloudDiscoveryengineV1alphaImportAgentFileResponse`

### `discoveryengine.projects.locations.collections.engines.assistants.agents.get`

- Versions: v1alpha
- `GET https://discoveryengine.googleapis.com/v1alpha/{+name}`
- Gets an Agent.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleCloudDiscoveryengineV1alphaAgent`

### `discoveryengine.projects.locations.collections.engines.assistants.agents.list`

- Versions: v1alpha
- `GET https://discoveryengine.googleapis.com/v1alpha/{+parent}/agents`
- Lists all Agents under an Assistant which were created by the caller.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleCloudDiscoveryengineV1alphaListAgentsResponse`

### `discoveryengine.projects.locations.collections.engines.assistants.agents.operations.get`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.collections.engines.assistants.agents.patch`

- Versions: v1alpha
- `PATCH https://discoveryengine.googleapis.com/v1alpha/{+name}`
- Updates an Agent
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudDiscoveryengineV1alphaAgent`; Response: `GoogleCloudDiscoveryengineV1alphaAgent`

### `discoveryengine.projects.locations.collections.engines.assistants.agents.transferAgentOwner`

- Versions: v1alpha
- `POST https://discoveryengine.googleapis.com/v1alpha/{+name}:transferAgentOwner`
- Transfers ownership of an Agent to a new owner. The new owner becomes the agent's only owner. The previous owner loses access unless `previous_owner_disposition` keeps them as a user. The previous owner's schedules and event triggers on the agent are disabled (their configuration stays on the agent), and the new owner is notified. Requires the `discoveryengine.agents.manage` permission on the agent. Private agents cannot be transferred. A failed call can be retried with the same request; the retry completes the transfer.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudDiscoveryengineV1alphaTransferAgentOwnerRequest`; Response: `GoogleCloudDiscoveryengineV1alphaTransferAgentOwnerResponse`

### `discoveryengine.projects.locations.collections.engines.assistants.cannedQueries.create`

- Versions: v1alpha
- `POST https://discoveryengine.googleapis.com/v1alpha/{+parent}/cannedQueries`
- Creates a CannedQuery.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudDiscoveryengineV1alphaCannedQuery`; Response: `GoogleCloudDiscoveryengineV1alphaCannedQuery`

### `discoveryengine.projects.locations.collections.engines.assistants.cannedQueries.delete`

- Versions: v1alpha
- `DELETE https://discoveryengine.googleapis.com/v1alpha/{+name}`
- Deletes a CannedQuery.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleProtobufEmpty`

### `discoveryengine.projects.locations.collections.engines.assistants.cannedQueries.get`

- Versions: v1alpha
- `GET https://discoveryengine.googleapis.com/v1alpha/{+name}`
- Gets a CannedQuery.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleCloudDiscoveryengineV1alphaCannedQuery`

### `discoveryengine.projects.locations.collections.engines.assistants.cannedQueries.list`

- Versions: v1alpha
- `GET https://discoveryengine.googleapis.com/v1alpha/{+parent}/cannedQueries`
- Lists all CannedQuerys under an Assistant.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleCloudDiscoveryengineV1alphaListCannedQueriesResponse`

### `discoveryengine.projects.locations.collections.engines.assistants.cannedQueries.patch`

- Versions: v1alpha
- `PATCH https://discoveryengine.googleapis.com/v1alpha/{+name}`
- Updates a CannedQuery.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudDiscoveryengineV1alphaCannedQuery`; Response: `GoogleCloudDiscoveryengineV1alphaCannedQuery`

### `discoveryengine.projects.locations.collections.engines.assistants.create`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+parent}/assistants`
- Creates an Assistant.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1Assistant` (v1)](../../rest-schemas/discoveryengine/discoveryengine-1.md#googleclouddiscoveryenginev1assistant), [`GoogleCloudDiscoveryengineV1betaAssistant` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-9.md#googleclouddiscoveryenginev1betaassistant), [`GoogleCloudDiscoveryengineV1alphaAssistant` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-5.md#googleclouddiscoveryenginev1alphaassistant); Response: [`GoogleCloudDiscoveryengineV1Assistant` (v1)](../../rest-schemas/discoveryengine/discoveryengine-1.md#googleclouddiscoveryenginev1assistant), [`GoogleCloudDiscoveryengineV1betaAssistant` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-9.md#googleclouddiscoveryenginev1betaassistant), [`GoogleCloudDiscoveryengineV1alphaAssistant` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-5.md#googleclouddiscoveryenginev1alphaassistant)
- Request body fields that not every version has (Discovery documents): `disableLocationContext`, `knowledgeCatalogEnabled` (v1alpha only). Send only the fields of the version you call.

### `discoveryengine.projects.locations.collections.engines.assistants.delete`

- Versions: v1, v1beta, v1alpha
- `DELETE https://discoveryengine.googleapis.com/v1/{+name}`
- Deletes an Assistant.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleProtobufEmpty`

### `discoveryengine.projects.locations.collections.engines.assistants.get`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}`
- Gets an Assistant.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1Assistant` (v1)](../../rest-schemas/discoveryengine/discoveryengine-1.md#googleclouddiscoveryenginev1assistant), [`GoogleCloudDiscoveryengineV1betaAssistant` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-9.md#googleclouddiscoveryenginev1betaassistant), [`GoogleCloudDiscoveryengineV1alphaAssistant` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-5.md#googleclouddiscoveryenginev1alphaassistant)

### `discoveryengine.projects.locations.collections.engines.assistants.list`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+parent}/assistants`
- Lists all Assistants under an Engine.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1ListAssistantsResponse` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1listassistantsresponse), [`GoogleCloudDiscoveryengineV1betaListAssistantsResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betalistassistantsresponse), [`GoogleCloudDiscoveryengineV1alphaListAssistantsResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphalistassistantsresponse)

### `discoveryengine.projects.locations.collections.engines.assistants.patch`

- Versions: v1, v1beta, v1alpha
- `PATCH https://discoveryengine.googleapis.com/v1/{+name}`
- Updates an Assistant
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1Assistant` (v1)](../../rest-schemas/discoveryengine/discoveryengine-1.md#googleclouddiscoveryenginev1assistant), [`GoogleCloudDiscoveryengineV1betaAssistant` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-9.md#googleclouddiscoveryenginev1betaassistant), [`GoogleCloudDiscoveryengineV1alphaAssistant` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-5.md#googleclouddiscoveryenginev1alphaassistant); Response: [`GoogleCloudDiscoveryengineV1Assistant` (v1)](../../rest-schemas/discoveryengine/discoveryengine-1.md#googleclouddiscoveryenginev1assistant), [`GoogleCloudDiscoveryengineV1betaAssistant` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-9.md#googleclouddiscoveryenginev1betaassistant), [`GoogleCloudDiscoveryengineV1alphaAssistant` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-5.md#googleclouddiscoveryenginev1alphaassistant)
- Request body fields that not every version has (Discovery documents): `disableLocationContext`, `knowledgeCatalogEnabled` (v1alpha only). Send only the fields of the version you call.

### `discoveryengine.projects.locations.collections.engines.assistants.streamAssist`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+name}:streamAssist`
- Assists the user with a query in a streaming fashion.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1StreamAssistRequest` (v1)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1streamassistrequest), [`GoogleCloudDiscoveryengineV1betaStreamAssistRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-12.md#googleclouddiscoveryenginev1betastreamassistrequest), [`GoogleCloudDiscoveryengineV1alphaStreamAssistRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphastreamassistrequest); Response: [`GoogleCloudDiscoveryengineV1StreamAssistResponse` (v1)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1streamassistresponse), [`GoogleCloudDiscoveryengineV1betaStreamAssistResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-12.md#googleclouddiscoveryenginev1betastreamassistresponse), [`GoogleCloudDiscoveryengineV1alphaStreamAssistResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphastreamassistresponse)
- Request body fields that not every version has (Discovery documents): `actionSpec` (v1alpha only). Send only the fields of the version you call.

### `discoveryengine.projects.locations.collections.engines.checkFeaturePolicyMembers`

- Versions: v1alpha
- `POST https://discoveryengine.googleapis.com/v1alpha/{+name}:checkFeaturePolicyMembers`
- Checks members for Engine.feature_policies against the project's directory, as EngineService.UpdateEngine does when it saves them, and saves nothing.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudDiscoveryengineV1alphaCheckFeaturePolicyMembersRequest`; Response: `GoogleCloudDiscoveryengineV1alphaCheckFeaturePolicyMembersResponse`

### `discoveryengine.projects.locations.collections.engines.completionConfig.completeQuery`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+completionConfig}:completeQuery`
- Completes the user input with advanced keyword suggestions.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud_search.query`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1AdvancedCompleteQueryRequest` (v1)](../../rest-schemas/discoveryengine/discoveryengine-1.md#googleclouddiscoveryenginev1advancedcompletequeryrequest), [`GoogleCloudDiscoveryengineV1betaAdvancedCompleteQueryRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-9.md#googleclouddiscoveryenginev1betaadvancedcompletequeryrequest), [`GoogleCloudDiscoveryengineV1alphaAdvancedCompleteQueryRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1alphaadvancedcompletequeryrequest); Response: [`GoogleCloudDiscoveryengineV1AdvancedCompleteQueryResponse` (v1)](../../rest-schemas/discoveryengine/discoveryengine-1.md#googleclouddiscoveryenginev1advancedcompletequeryresponse), [`GoogleCloudDiscoveryengineV1betaAdvancedCompleteQueryResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-9.md#googleclouddiscoveryenginev1betaadvancedcompletequeryresponse), [`GoogleCloudDiscoveryengineV1alphaAdvancedCompleteQueryResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1alphaadvancedcompletequeryresponse)

### `discoveryengine.projects.locations.collections.engines.completionConfig.removeSuggestion`

- Versions: v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1beta/{+completionConfig}:removeSuggestion`
- Removes the search history suggestion in an engine for a user. This will remove the suggestion from being returned in the AdvancedCompleteQueryResponse.recent_search_suggestions for this user. If the user searches the same suggestion again, the new history will override and suggest this suggestion again.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1betaRemoveSuggestionRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betaremovesuggestionrequest), [`GoogleCloudDiscoveryengineV1alphaRemoveSuggestionRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alpharemovesuggestionrequest); Response: [`GoogleCloudDiscoveryengineV1betaRemoveSuggestionResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betaremovesuggestionresponse), [`GoogleCloudDiscoveryengineV1alphaRemoveSuggestionResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alpharemovesuggestionresponse)

### `discoveryengine.projects.locations.collections.engines.controls.create`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+parent}/controls`
- Creates a Control. By default 1000 controls are allowed for a data store. A request can be submitted to adjust this limit. If the Control to create already exists, an ALREADY_EXISTS error is returned.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1Control` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1control), [`GoogleCloudDiscoveryengineV1betaControl` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betacontrol), [`GoogleCloudDiscoveryengineV1alphaControl` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-5.md#googleclouddiscoveryenginev1alphacontrol); Response: [`GoogleCloudDiscoveryengineV1Control` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1control), [`GoogleCloudDiscoveryengineV1betaControl` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betacontrol), [`GoogleCloudDiscoveryengineV1alphaControl` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-5.md#googleclouddiscoveryenginev1alphacontrol)

### `discoveryengine.projects.locations.collections.engines.controls.delete`

- Versions: v1, v1beta, v1alpha
- `DELETE https://discoveryengine.googleapis.com/v1/{+name}`
- Deletes a Control. If the Control to delete does not exist, a NOT_FOUND error is returned.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleProtobufEmpty`

### `discoveryengine.projects.locations.collections.engines.controls.get`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}`
- Gets a Control.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1Control` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1control), [`GoogleCloudDiscoveryengineV1betaControl` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betacontrol), [`GoogleCloudDiscoveryengineV1alphaControl` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-5.md#googleclouddiscoveryenginev1alphacontrol)

### `discoveryengine.projects.locations.collections.engines.controls.list`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+parent}/controls`
- Lists all Controls by their parent Engine (corrected from the Discovery document, which names a data store; see Notes).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1ListControlsResponse` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1listcontrolsresponse), [`GoogleCloudDiscoveryengineV1betaListControlsResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betalistcontrolsresponse), [`GoogleCloudDiscoveryengineV1alphaListControlsResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphalistcontrolsresponse)

### `discoveryengine.projects.locations.collections.engines.controls.patch`

- Versions: v1, v1beta, v1alpha
- `PATCH https://discoveryengine.googleapis.com/v1/{+name}`
- Updates a Control. Control action type cannot be changed. If the Control to update does not exist, a NOT_FOUND error is returned.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1Control` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1control), [`GoogleCloudDiscoveryengineV1betaControl` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betacontrol), [`GoogleCloudDiscoveryengineV1alphaControl` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-5.md#googleclouddiscoveryenginev1alphacontrol); Response: [`GoogleCloudDiscoveryengineV1Control` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1control), [`GoogleCloudDiscoveryengineV1betaControl` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betacontrol), [`GoogleCloudDiscoveryengineV1alphaControl` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-5.md#googleclouddiscoveryenginev1alphacontrol)

### `discoveryengine.projects.locations.collections.engines.conversations.converse`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+name}:converse`
- Converses a conversation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1ConverseConversationRequest` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1converseconversationrequest), [`GoogleCloudDiscoveryengineV1betaConverseConversationRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betaconverseconversationrequest), [`GoogleCloudDiscoveryengineV1alphaConverseConversationRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-6.md#googleclouddiscoveryenginev1alphaconverseconversationrequest); Response: [`GoogleCloudDiscoveryengineV1ConverseConversationResponse` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1converseconversationresponse), [`GoogleCloudDiscoveryengineV1betaConverseConversationResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betaconverseconversationresponse), [`GoogleCloudDiscoveryengineV1alphaConverseConversationResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-6.md#googleclouddiscoveryenginev1alphaconverseconversationresponse)

### `discoveryengine.projects.locations.collections.engines.conversations.create`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+parent}/conversations`
- Creates a Conversation. If the Conversation to create already exists, an ALREADY_EXISTS error is returned.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1Conversation` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1conversation), [`GoogleCloudDiscoveryengineV1betaConversation` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betaconversation), [`GoogleCloudDiscoveryengineV1alphaConversation` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-6.md#googleclouddiscoveryenginev1alphaconversation); Response: [`GoogleCloudDiscoveryengineV1Conversation` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1conversation), [`GoogleCloudDiscoveryengineV1betaConversation` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betaconversation), [`GoogleCloudDiscoveryengineV1alphaConversation` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-6.md#googleclouddiscoveryenginev1alphaconversation)

### `discoveryengine.projects.locations.collections.engines.conversations.delete`

- Versions: v1, v1beta, v1alpha
- `DELETE https://discoveryengine.googleapis.com/v1/{+name}`
- Deletes a Conversation. If the Conversation to delete does not exist, a NOT_FOUND error is returned.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleProtobufEmpty`

### `discoveryengine.projects.locations.collections.engines.conversations.get`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}`
- Gets a Conversation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1Conversation` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1conversation), [`GoogleCloudDiscoveryengineV1betaConversation` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betaconversation), [`GoogleCloudDiscoveryengineV1alphaConversation` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-6.md#googleclouddiscoveryenginev1alphaconversation)

### `discoveryengine.projects.locations.collections.engines.conversations.list`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+parent}/conversations`
- Lists all Conversations by their parent Engine (corrected from the Discovery document, which names a data store; see Notes).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1ListConversationsResponse` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1listconversationsresponse), [`GoogleCloudDiscoveryengineV1betaListConversationsResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betalistconversationsresponse), [`GoogleCloudDiscoveryengineV1alphaListConversationsResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphalistconversationsresponse)

### `discoveryengine.projects.locations.collections.engines.conversations.patch`

- Versions: v1, v1beta, v1alpha
- `PATCH https://discoveryengine.googleapis.com/v1/{+name}`
- Updates a Conversation. If the Conversation to update does not exist, a NOT_FOUND error is returned. A sentence on the action type, copied from `controls.patch`, is omitted (corrected from the Discovery document; see Notes).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1Conversation` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1conversation), [`GoogleCloudDiscoveryengineV1betaConversation` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betaconversation), [`GoogleCloudDiscoveryengineV1alphaConversation` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-6.md#googleclouddiscoveryenginev1alphaconversation); Response: [`GoogleCloudDiscoveryengineV1Conversation` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1conversation), [`GoogleCloudDiscoveryengineV1betaConversation` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betaconversation), [`GoogleCloudDiscoveryengineV1alphaConversation` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-6.md#googleclouddiscoveryenginev1alphaconversation)

### `discoveryengine.projects.locations.collections.engines.create`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+parent}/engines`
- Creates an Engine.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1Engine` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1engine), [`GoogleCloudDiscoveryengineV1betaEngine` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betaengine), [`GoogleCloudDiscoveryengineV1alphaEngine` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-6.md#googleclouddiscoveryenginev1alphaengine); Response: `GoogleLongrunningOperation`
- Request body fields that not every version has (Discovery documents): `similarDocumentsConfig` (v1alpha only). Send only the fields of the version you call. Output-only response field that not every version has (Discovery documents): `recommendationMetadata` (v1alpha only; defined as `Output only` in the v1alpha schema, so do not send it in a request body).

### `discoveryengine.projects.locations.collections.engines.delete`

- Versions: v1, v1beta, v1alpha
- `DELETE https://discoveryengine.googleapis.com/v1/{+name}`
- Deletes an Engine.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.collections.engines.get`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}`
- Gets an Engine.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1Engine` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1engine), [`GoogleCloudDiscoveryengineV1betaEngine` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betaengine), [`GoogleCloudDiscoveryengineV1alphaEngine` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-6.md#googleclouddiscoveryenginev1alphaengine)

### `discoveryengine.projects.locations.collections.engines.getCompletionConfig`

- Versions: v1alpha
- `GET https://discoveryengine.googleapis.com/v1alpha/{+name}`
- Gets a CompletionConfig
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleCloudDiscoveryengineV1alphaCompletionConfig`

### `discoveryengine.projects.locations.collections.engines.getIamPolicy`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the IAM access control policy for an Engine. A `NOT_FOUND` error is returned if the resource does not exist. An empty policy is returned if the resource exists but does not have a policy set on it.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleIamV1Policy`

### `discoveryengine.projects.locations.collections.engines.getWorkspaceSettings`

- Versions: v1alpha
- `GET https://discoveryengine.googleapis.com/v1alpha/{+name}:getWorkspaceSettings`
- Get Workspace settings for the end user.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleCloudDiscoveryengineV1alphaWorkspaceSettings`

### `discoveryengine.projects.locations.collections.engines.list`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+parent}/engines`
- Lists all the Engines associated with the project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1ListEnginesResponse` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1listenginesresponse), [`GoogleCloudDiscoveryengineV1betaListEnginesResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betalistenginesresponse), [`GoogleCloudDiscoveryengineV1alphaListEnginesResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphalistenginesresponse)

### `discoveryengine.projects.locations.collections.engines.operations.cancel`

- Versions: v1
- `POST https://discoveryengine.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleLongrunningCancelOperationRequest`; Response: `GoogleProtobufEmpty`

### `discoveryengine.projects.locations.collections.engines.operations.get`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.collections.engines.operations.list`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `discoveryengine.projects.locations.collections.engines.patch`

- Versions: v1, v1beta, v1alpha
- `PATCH https://discoveryengine.googleapis.com/v1/{+name}`
- Updates an Engine
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1Engine` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1engine), [`GoogleCloudDiscoveryengineV1betaEngine` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betaengine), [`GoogleCloudDiscoveryengineV1alphaEngine` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-6.md#googleclouddiscoveryenginev1alphaengine); Response: [`GoogleCloudDiscoveryengineV1Engine` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1engine), [`GoogleCloudDiscoveryengineV1betaEngine` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betaengine), [`GoogleCloudDiscoveryengineV1alphaEngine` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-6.md#googleclouddiscoveryenginev1alphaengine)
- Request body fields that not every version has (Discovery documents): `similarDocumentsConfig` (v1alpha only). Send only the fields of the version you call. Output-only response field that not every version has (Discovery documents): `recommendationMetadata` (v1alpha only; defined as `Output only` in the v1alpha schema, so do not send it in a request body).

### `discoveryengine.projects.locations.collections.engines.pause`

- Versions: v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1beta/{+name}:pause`
- Pauses the training of an existing Engine. Only applicable if SolutionType is SOLUTION_TYPE_RECOMMENDATION.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1betaPauseEngineRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betapauseenginerequest), [`GoogleCloudDiscoveryengineV1alphaPauseEngineRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphapauseenginerequest); Response: [`GoogleCloudDiscoveryengineV1betaEngine` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betaengine), [`GoogleCloudDiscoveryengineV1alphaEngine` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-6.md#googleclouddiscoveryenginev1alphaengine)

### `discoveryengine.projects.locations.collections.engines.resume`

- Versions: v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1beta/{+name}:resume`
- Resumes the training of an existing Engine. Only applicable if SolutionType is SOLUTION_TYPE_RECOMMENDATION.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1betaResumeEngineRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betaresumeenginerequest), [`GoogleCloudDiscoveryengineV1alphaResumeEngineRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alpharesumeenginerequest); Response: [`GoogleCloudDiscoveryengineV1betaEngine` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betaengine), [`GoogleCloudDiscoveryengineV1alphaEngine` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-6.md#googleclouddiscoveryenginev1alphaengine)

### `discoveryengine.projects.locations.collections.engines.servingConfigs.answer`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+servingConfig}:answer`
- Answer query method.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1AnswerQueryRequest` (v1)](../../rest-schemas/discoveryengine/discoveryengine-1.md#googleclouddiscoveryenginev1answerqueryrequest), [`GoogleCloudDiscoveryengineV1betaAnswerQueryRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-9.md#googleclouddiscoveryenginev1betaanswerqueryrequest), [`GoogleCloudDiscoveryengineV1alphaAnswerQueryRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-5.md#googleclouddiscoveryenginev1alphaanswerqueryrequest); Response: [`GoogleCloudDiscoveryengineV1AnswerQueryResponse` (v1)](../../rest-schemas/discoveryengine/discoveryengine-1.md#googleclouddiscoveryenginev1answerqueryresponse), [`GoogleCloudDiscoveryengineV1betaAnswerQueryResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-9.md#googleclouddiscoveryenginev1betaanswerqueryresponse), [`GoogleCloudDiscoveryengineV1alphaAnswerQueryResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-5.md#googleclouddiscoveryenginev1alphaanswerqueryresponse)

### `discoveryengine.projects.locations.collections.engines.servingConfigs.create`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+parent}/servingConfigs`
- Creates a ServingConfig. Note: The Google Cloud console works only with the default serving config. Additional ServingConfigs can be created and managed only via the API. A maximum of 100 ServingConfigs are allowed in an Engine, otherwise a RESOURCE_EXHAUSTED error is returned.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1ServingConfig` (v1)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1servingconfig), [`GoogleCloudDiscoveryengineV1betaServingConfig` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betaservingconfig), [`GoogleCloudDiscoveryengineV1alphaServingConfig` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphaservingconfig); Response: [`GoogleCloudDiscoveryengineV1ServingConfig` (v1)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1servingconfig), [`GoogleCloudDiscoveryengineV1betaServingConfig` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betaservingconfig), [`GoogleCloudDiscoveryengineV1alphaServingConfig` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphaservingconfig)
- Request body fields that not every version has (Discovery documents): `customFineTuningSpec`, `guidedSearchSpec` (v1alpha only); `embeddingConfig`, `personalizationSpec` (v1beta, v1alpha only). Send only the fields of the version you call.

### `discoveryengine.projects.locations.collections.engines.servingConfigs.delete`

- Versions: v1, v1beta, v1alpha
- `DELETE https://discoveryengine.googleapis.com/v1/{+name}`
- Deletes a ServingConfig. Returns a NOT_FOUND error if the ServingConfig does not exist.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleProtobufEmpty`

### `discoveryengine.projects.locations.collections.engines.servingConfigs.get`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}`
- Gets a ServingConfig. Returns a NotFound error if the ServingConfig does not exist.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1ServingConfig` (v1)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1servingconfig), [`GoogleCloudDiscoveryengineV1betaServingConfig` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betaservingconfig), [`GoogleCloudDiscoveryengineV1alphaServingConfig` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphaservingconfig)

### `discoveryengine.projects.locations.collections.engines.servingConfigs.list`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+parent}/servingConfigs`
- Lists all ServingConfigs linked to this Engine (corrected from the Discovery document, which names a data store; see Notes).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1ListServingConfigsResponse` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1listservingconfigsresponse), [`GoogleCloudDiscoveryengineV1betaListServingConfigsResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betalistservingconfigsresponse), [`GoogleCloudDiscoveryengineV1alphaListServingConfigsResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphalistservingconfigsresponse)

### `discoveryengine.projects.locations.collections.engines.servingConfigs.patch`

- Versions: v1, v1beta, v1alpha
- `PATCH https://discoveryengine.googleapis.com/v1/{+name}`
- Updates a ServingConfig. Returns a NOT_FOUND error if the ServingConfig does not exist.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1ServingConfig` (v1)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1servingconfig), [`GoogleCloudDiscoveryengineV1betaServingConfig` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betaservingconfig), [`GoogleCloudDiscoveryengineV1alphaServingConfig` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphaservingconfig); Response: [`GoogleCloudDiscoveryengineV1ServingConfig` (v1)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1servingconfig), [`GoogleCloudDiscoveryengineV1betaServingConfig` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betaservingconfig), [`GoogleCloudDiscoveryengineV1alphaServingConfig` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphaservingconfig)
- Request body fields that not every version has (Discovery documents): `customFineTuningSpec`, `guidedSearchSpec` (v1alpha only); `embeddingConfig`, `personalizationSpec` (v1beta, v1alpha only). Send only the fields of the version you call.

### `discoveryengine.projects.locations.collections.engines.servingConfigs.recommend`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+servingConfig}:recommend`
- Makes a recommendation, which requires a contextual user event.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1RecommendRequest` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1recommendrequest), [`GoogleCloudDiscoveryengineV1betaRecommendRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betarecommendrequest), [`GoogleCloudDiscoveryengineV1alphaRecommendRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alpharecommendrequest); Response: [`GoogleCloudDiscoveryengineV1RecommendResponse` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1recommendresponse), [`GoogleCloudDiscoveryengineV1betaRecommendResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betarecommendresponse), [`GoogleCloudDiscoveryengineV1alphaRecommendResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alpharecommendresponse)

### `discoveryengine.projects.locations.collections.engines.servingConfigs.search`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+servingConfig}:search`
- Performs a search.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1SearchRequest` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1searchrequest), [`GoogleCloudDiscoveryengineV1betaSearchRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betasearchrequest), [`GoogleCloudDiscoveryengineV1alphaSearchRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphasearchrequest); Response: [`GoogleCloudDiscoveryengineV1SearchResponse` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1searchresponse), [`GoogleCloudDiscoveryengineV1betaSearchResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betasearchresponse), [`GoogleCloudDiscoveryengineV1alphaSearchResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphasearchresponse)
- Request body fields that not every version has (Discovery documents): `customFineTuningSpec`, `useLatestData` (v1alpha only); `embeddingSpec`, `personalizationSpec`, `regionCode`, `servingConfig` (v1beta, v1alpha only). Send only the fields of the version you call.

### `discoveryengine.projects.locations.collections.engines.servingConfigs.searchLite`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+servingConfig}:searchLite`
- Performs a search. Similar to the SearchService.Search method, but a lite version that allows API key for authentication, where OAuth and IAM checks are not required. Only public website search is supported by this method. If data stores and engines not associated with public website search are specified, a `FAILED_PRECONDITION` error is returned. This method can be used for easy onboarding without having to implement an authentication backend. However, it is strongly recommended to use SearchService.Search instead with required OAuth and IAM checks to provide better data security. With an API key, send it in the `X-Goog-Api-Key` header (or the `key` query parameter); the OAuth scopes listed below apply to OAuth calls (added; see Notes and `search-query-results/preview-search-results.md`).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1SearchRequest` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1searchrequest), [`GoogleCloudDiscoveryengineV1betaSearchRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betasearchrequest), [`GoogleCloudDiscoveryengineV1alphaSearchRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphasearchrequest); Response: [`GoogleCloudDiscoveryengineV1SearchResponse` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1searchresponse), [`GoogleCloudDiscoveryengineV1betaSearchResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betasearchresponse), [`GoogleCloudDiscoveryengineV1alphaSearchResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphasearchresponse)
- Request body fields that not every version has (Discovery documents): `customFineTuningSpec`, `useLatestData` (v1alpha only); `embeddingSpec`, `personalizationSpec`, `regionCode`, `servingConfig` (v1beta, v1alpha only). Send only the fields of the version you call.

### `discoveryengine.projects.locations.collections.engines.servingConfigs.streamAnswer`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+servingConfig}:streamAnswer`
- Answer query method (streaming). It takes one AnswerQueryRequest and returns multiple AnswerQueryResponse messages in a stream.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1AnswerQueryRequest` (v1)](../../rest-schemas/discoveryengine/discoveryengine-1.md#googleclouddiscoveryenginev1answerqueryrequest), [`GoogleCloudDiscoveryengineV1betaAnswerQueryRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-9.md#googleclouddiscoveryenginev1betaanswerqueryrequest), [`GoogleCloudDiscoveryengineV1alphaAnswerQueryRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-5.md#googleclouddiscoveryenginev1alphaanswerqueryrequest); Response: [`GoogleCloudDiscoveryengineV1AnswerQueryResponse` (v1)](../../rest-schemas/discoveryengine/discoveryengine-1.md#googleclouddiscoveryenginev1answerqueryresponse), [`GoogleCloudDiscoveryengineV1betaAnswerQueryResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-9.md#googleclouddiscoveryenginev1betaanswerqueryresponse), [`GoogleCloudDiscoveryengineV1alphaAnswerQueryResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-5.md#googleclouddiscoveryenginev1alphaanswerqueryresponse)

### `discoveryengine.projects.locations.collections.engines.sessions.alphaEvolveExperiments.acquirePrograms`

- Versions: v1alpha
- `POST https://discoveryengine.googleapis.com/v1alpha/{+parent}:acquirePrograms`
- Acquires one or more AlphaEvolveProgram from the generated queue of programs for evaluation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudDiscoveryengineV1alphaAcquireProgramsRequest`; Response: `GoogleCloudDiscoveryengineV1alphaAcquireProgramsResponse`

### `discoveryengine.projects.locations.collections.engines.sessions.alphaEvolveExperiments.alphaEvolvePrograms.create`

- Versions: v1alpha
- `POST https://discoveryengine.googleapis.com/v1alpha/{+parent}/alphaEvolvePrograms`
- Creates a new AlphaEvolveProgram.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudDiscoveryengineV1alphaAlphaEvolveProgram`; Response: `GoogleCloudDiscoveryengineV1alphaAlphaEvolveProgram`

### `discoveryengine.projects.locations.collections.engines.sessions.alphaEvolveExperiments.alphaEvolvePrograms.get`

- Versions: v1alpha
- `GET https://discoveryengine.googleapis.com/v1alpha/{+name}`
- Gets an existing AlphaEvolveProgram.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleCloudDiscoveryengineV1alphaAlphaEvolveProgram`

### `discoveryengine.projects.locations.collections.engines.sessions.alphaEvolveExperiments.alphaEvolvePrograms.list`

- Versions: v1alpha
- `GET https://discoveryengine.googleapis.com/v1alpha/{+parent}/alphaEvolvePrograms`
- List all AlphaEvolvePrograms in a given experiment that follow the criteria provided in the request.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleCloudDiscoveryengineV1alphaListAlphaEvolveProgramsResponse`

### `discoveryengine.projects.locations.collections.engines.sessions.alphaEvolveExperiments.create`

- Versions: v1alpha
- `POST https://discoveryengine.googleapis.com/v1alpha/{+parent}/alphaEvolveExperiments`
- Creates a new AlphaEvolveExperiment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudDiscoveryengineV1alphaAlphaEvolveExperiment`; Response: `GoogleCloudDiscoveryengineV1alphaAlphaEvolveExperiment`

### `discoveryengine.projects.locations.collections.engines.sessions.alphaEvolveExperiments.delete`

- Versions: v1alpha
- `DELETE https://discoveryengine.googleapis.com/v1alpha/{+name}`
- Deletes an experiment provided the experiment is in an end state (e.g. created, failed, succeeded).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleProtobufEmpty`

### `discoveryengine.projects.locations.collections.engines.sessions.alphaEvolveExperiments.get`

- Versions: v1alpha
- `GET https://discoveryengine.googleapis.com/v1alpha/{+name}`
- Get an existing AlphaEvolveExperiment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleCloudDiscoveryengineV1alphaAlphaEvolveExperiment`

### `discoveryengine.projects.locations.collections.engines.sessions.alphaEvolveExperiments.list`

- Versions: v1alpha
- `GET https://discoveryengine.googleapis.com/v1alpha/{+parent}/alphaEvolveExperiments`
- List all AlphaEvolveExperiments in a given session.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleCloudDiscoveryengineV1alphaListAlphaEvolveExperimentsResponse`

### `discoveryengine.projects.locations.collections.engines.sessions.alphaEvolveExperiments.operations.get`

- Versions: v1alpha
- `GET https://discoveryengine.googleapis.com/v1alpha/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.collections.engines.sessions.alphaEvolveExperiments.resume`

- Versions: v1alpha
- `POST https://discoveryengine.googleapis.com/v1alpha/{+name}:resume`
- Resumes a workflow to process the AlphaEvolveExperiment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudDiscoveryengineV1alphaResumeExperimentRequest`; Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.collections.engines.sessions.alphaEvolveExperiments.start`

- Versions: v1alpha
- `POST https://discoveryengine.googleapis.com/v1alpha/{+name}:start`
- Starts a workflow to process the AlphaEvolveExperiment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudDiscoveryengineV1alphaStartExperimentRequest`; Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.collections.engines.sessions.alphaEvolveExperiments.submitProgramsEvaluations`

- Versions: v1alpha
- `POST https://discoveryengine.googleapis.com/v1alpha/{+parent}:submitProgramsEvaluations`
- Adds an AlphaEvolveProgramEvaluation to the experiment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudDiscoveryengineV1alphaSubmitProgramsEvaluationsRequest`; Response: `GoogleCloudDiscoveryengineV1alphaSubmitProgramsEvaluationsResponse`

### `discoveryengine.projects.locations.collections.engines.sessions.answers.get`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}`
- Gets a Answer.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1Answer` (v1)](../../rest-schemas/discoveryengine/discoveryengine-1.md#googleclouddiscoveryenginev1answer), [`GoogleCloudDiscoveryengineV1betaAnswer` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-9.md#googleclouddiscoveryenginev1betaanswer), [`GoogleCloudDiscoveryengineV1alphaAnswer` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1alphaanswer)

### `discoveryengine.projects.locations.collections.engines.sessions.create`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+parent}/sessions`
- Creates a Session. If the Session to create already exists, an ALREADY_EXISTS error is returned.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1Session` (v1)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1session), [`GoogleCloudDiscoveryengineV1betaSession` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betasession), [`GoogleCloudDiscoveryengineV1alphaSession` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphasession); Response: [`GoogleCloudDiscoveryengineV1Session` (v1)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1session), [`GoogleCloudDiscoveryengineV1betaSession` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betasession), [`GoogleCloudDiscoveryengineV1alphaSession` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphasession)

### `discoveryengine.projects.locations.collections.engines.sessions.delete`

- Versions: v1, v1beta, v1alpha
- `DELETE https://discoveryengine.googleapis.com/v1/{+name}`
- Deletes a Session. If the Session to delete does not exist, a NOT_FOUND error is returned.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleProtobufEmpty`

### `discoveryengine.projects.locations.collections.engines.sessions.files.list`

- Versions: v1alpha
- `GET https://discoveryengine.googleapis.com/v1alpha/{+parent}/files`
- Lists metadata for all files in the current session.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleCloudDiscoveryengineV1alphaListFilesResponse`

### `discoveryengine.projects.locations.collections.engines.sessions.get`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}`
- Gets a Session.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1Session` (v1)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1session), [`GoogleCloudDiscoveryengineV1betaSession` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betasession), [`GoogleCloudDiscoveryengineV1alphaSession` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphasession)

### `discoveryengine.projects.locations.collections.engines.sessions.list`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+parent}/sessions`
- Lists all Sessions by their parent Engine (corrected from the Discovery document, which names a data store; see Notes).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1ListSessionsResponse` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1listsessionsresponse), [`GoogleCloudDiscoveryengineV1betaListSessionsResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betalistsessionsresponse), [`GoogleCloudDiscoveryengineV1alphaListSessionsResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphalistsessionsresponse)

### `discoveryengine.projects.locations.collections.engines.sessions.operations.get`

- Versions: v1alpha
- `GET https://discoveryengine.googleapis.com/v1alpha/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.collections.engines.sessions.patch`

- Versions: v1, v1beta, v1alpha
- `PATCH https://discoveryengine.googleapis.com/v1/{+name}`
- Updates a Session. If the Session to update does not exist, a NOT_FOUND error is returned. A sentence on the action type, copied from `controls.patch`, is omitted (corrected from the Discovery document; see Notes).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1Session` (v1)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1session), [`GoogleCloudDiscoveryengineV1betaSession` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betasession), [`GoogleCloudDiscoveryengineV1alphaSession` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphasession); Response: [`GoogleCloudDiscoveryengineV1Session` (v1)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1session), [`GoogleCloudDiscoveryengineV1betaSession` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betasession), [`GoogleCloudDiscoveryengineV1alphaSession` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphasession)

### `discoveryengine.projects.locations.collections.engines.sessions.validateUserAuthorization`

- Versions: v1alpha
- `POST https://discoveryengine.googleapis.com/v1alpha/{+session}:validateUserAuthorization`
- Validates an A2A 3-legged-OAuth (3LO) downstream-auth consent flow after the user returns from the third-party consent screen, and finalizes the downstream credential with Auth Manager.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudDiscoveryengineV1alphaValidateUserAuthorizationRequest`; Response: `GoogleCloudDiscoveryengineV1alphaValidateUserAuthorizationResponse`

### `discoveryengine.projects.locations.collections.engines.setIamPolicy`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the IAM access control policy for an Engine. A `NOT_FOUND` error is returned if the resource does not exist. \*\*Important:\*\* When setting a policy directly on an Engine resource, the only recommended roles in the bindings are: `roles/discoveryengine.admin`, `roles/discoveryengine.agentspaceAdmin`, `roles/discoveryengine.user`, `roles/discoveryengine.agentspaceUser`, `roles/discoveryengine.viewer`, `roles/discoveryengine.agentspaceViewer`. Attempting to grant any other role will result in a warning in logging. The `policy` sent replaces the whole existing policy: get it first with the matching `getIamPolicy` and `options.requestedPolicyVersion=3`, keep every binding to retain with its `condition`, and send `version: 3` and the `etag` from that response (added; see Notes).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleIamV1SetIamPolicyRequest`; Response: `GoogleIamV1Policy`

### `discoveryengine.projects.locations.collections.engines.tune`

- Versions: v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1beta/{+name}:tune`
- Tunes an existing Engine. Only applicable if SolutionType is SOLUTION_TYPE_RECOMMENDATION.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1betaTuneEngineRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-12.md#googleclouddiscoveryenginev1betatuneenginerequest), [`GoogleCloudDiscoveryengineV1alphaTuneEngineRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphatuneenginerequest); Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.collections.engines.updateCompletionConfig`

- Versions: v1alpha
- `PATCH https://discoveryengine.googleapis.com/v1alpha/{+name}`
- Updates the CompletionConfigs.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudDiscoveryengineV1alphaCompletionConfig`; Response: `GoogleCloudDiscoveryengineV1alphaCompletionConfig`

### `discoveryengine.projects.locations.collections.engines.widgetConfigs.get`

- Versions: v1, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}`
- Gets a WidgetConfig.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1WidgetConfig` (v1)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1widgetconfig), [`GoogleCloudDiscoveryengineV1alphaWidgetConfig` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphawidgetconfig)

### `discoveryengine.projects.locations.collections.engines.widgetConfigs.patch`

- Versions: v1, v1alpha
- `PATCH https://discoveryengine.googleapis.com/v1/{+name}`
- Update a WidgetConfig.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1WidgetConfig` (v1)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1widgetconfig), [`GoogleCloudDiscoveryengineV1alphaWidgetConfig` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphawidgetconfig); Response: [`GoogleCloudDiscoveryengineV1WidgetConfig` (v1)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1widgetconfig), [`GoogleCloudDiscoveryengineV1alphaWidgetConfig` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-8.md#googleclouddiscoveryenginev1alphawidgetconfig)

### `discoveryengine.projects.locations.collections.get`

- Versions: v1alpha
- `GET https://discoveryengine.googleapis.com/v1alpha/{+name}`
- Gets a Collection.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleCloudDiscoveryengineV1alphaCollection`

### `discoveryengine.projects.locations.collections.getDataConnector`

- Versions: v1, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}`
- Gets the DataConnector. DataConnector is a singleton resource for each Collection.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1DataConnector` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1dataconnector), [`GoogleCloudDiscoveryengineV1alphaDataConnector` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-6.md#googleclouddiscoveryenginev1alphadataconnector)

### `discoveryengine.projects.locations.collections.getIamPolicy`

- Versions: v1, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the IAM access control policy for a Collection. A `NOT_FOUND` error is returned if the resource does not exist. An empty policy is returned if the resource exists but does not have a policy set on it.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleIamV1Policy`

### `discoveryengine.projects.locations.collections.list`

- Versions: v1alpha
- `GET https://discoveryengine.googleapis.com/v1alpha/{+parent}/collections`
- Gets a list of Collections.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleCloudDiscoveryengineV1alphaListCollectionsResponse`

### `discoveryengine.projects.locations.collections.operations.get`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.collections.operations.list`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `discoveryengine.projects.locations.collections.patch`

- Versions: v1alpha
- `PATCH https://discoveryengine.googleapis.com/v1alpha/{+name}`
- Updates a Collection.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudDiscoveryengineV1alphaCollection`; Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.collections.setIamPolicy`

- Versions: v1, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the IAM access control policy for a Collection. A `NOT_FOUND` error is returned if the resource does not exist. \*\*Important:\*\* When setting a policy directly on a Collection resource, the only recommended roles in the bindings are: `roles/discoveryengine.admin` `roles/discoveryengine.agentspaceAdmin` `roles/discoveryengine.viewer` `roles/discoveryengine.agentspaceViewer` `roles/discoveryengine.user` `roles/discoveryengine.agentspaceUser` Attempting to grant any other role will result in a warning in logging. The `policy` sent replaces the whole existing policy: get it first with the matching `getIamPolicy` and `options.requestedPolicyVersion=3`, keep every binding to retain with its `condition`, and send `version: 3` and the `etag` from that response (added; see Notes).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleIamV1SetIamPolicyRequest`; Response: `GoogleIamV1Policy`

### `discoveryengine.projects.locations.collections.updateDataConnector`

- Versions: v1, v1alpha
- `PATCH https://discoveryengine.googleapis.com/v1/{+name}`
- Updates a DataConnector.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1DataConnector` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1dataconnector), [`GoogleCloudDiscoveryengineV1alphaDataConnector` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-6.md#googleclouddiscoveryenginev1alphadataconnector); Response: [`GoogleCloudDiscoveryengineV1DataConnector` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1dataconnector), [`GoogleCloudDiscoveryengineV1alphaDataConnector` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-6.md#googleclouddiscoveryenginev1alphadataconnector)

### `discoveryengine.projects.locations.completeExternalIdentities`

- Versions: v1alpha
- `GET https://discoveryengine.googleapis.com/v1alpha/{+parent}:completeExternalIdentities`
- This method provides suggestions for users and groups managed in an external identity provider, based on the provided prefix. See CompleteExternalIdentitiesRequest.prefix_query for the fields matched during completion.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleCloudDiscoveryengineV1alphaCompleteExternalIdentitiesResponse`

### `discoveryengine.projects.locations.dataStores.addPatientFilter`

- Versions: v1alpha
- `POST https://discoveryengine.googleapis.com/v1alpha/{+dataStore}:addPatientFilter`
- Adds a group of patient IDs as a patient filter for the data store. Patient filters are empty by default when a data store is created, and are stored in a separate table. The data store must first be created, and must be a healthcare data store. The filter group must be a FHIR resource name of type Group, and the filter will be constructed from the direct members of the group which are Patient resources.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleCloudDiscoveryengineV1alphaAddPatientFilterRequest`; Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.dataStores.branches.batchGetDocumentsMetadata`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+parent}/batchGetDocumentsMetadata`
- Gets index freshness metadata for Documents. Supported for website search only.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1BatchGetDocumentsMetadataResponse` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1batchgetdocumentsmetadataresponse), [`GoogleCloudDiscoveryengineV1betaBatchGetDocumentsMetadataResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-9.md#googleclouddiscoveryenginev1betabatchgetdocumentsmetadataresponse), [`GoogleCloudDiscoveryengineV1alphaBatchGetDocumentsMetadataResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-5.md#googleclouddiscoveryenginev1alphabatchgetdocumentsmetadataresponse)

### `discoveryengine.projects.locations.dataStores.branches.documents.chunks.get`

- Versions: v1alpha
- `GET https://discoveryengine.googleapis.com/v1alpha/{+name}`
- Gets a single Chunk: the chunk that `name` names (`projects/{project}/locations/{location}/dataStores/{data_store}/branches/{branch}/documents/{document}/chunks/{chunk}`, from the path pattern), not the whole Document. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleCloudDiscoveryengineV1alphaChunk`

### `discoveryengine.projects.locations.dataStores.branches.documents.chunks.list`

- Versions: v1alpha
- `GET https://discoveryengine.googleapis.com/v1alpha/{+parent}/chunks`
- Gets a list of Chunks.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleCloudDiscoveryengineV1alphaListChunksResponse`

### `discoveryengine.projects.locations.dataStores.branches.documents.create`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+parent}/documents`
- Creates a Document.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1Document` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1document), [`GoogleCloudDiscoveryengineV1betaDocument` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betadocument), [`GoogleCloudDiscoveryengineV1alphaDocument` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-6.md#googleclouddiscoveryenginev1alphadocument); Response: [`GoogleCloudDiscoveryengineV1Document` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1document), [`GoogleCloudDiscoveryengineV1betaDocument` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betadocument), [`GoogleCloudDiscoveryengineV1alphaDocument` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-6.md#googleclouddiscoveryenginev1alphadocument)

### `discoveryengine.projects.locations.dataStores.branches.documents.delete`

- Versions: v1, v1beta, v1alpha
- `DELETE https://discoveryengine.googleapis.com/v1/{+name}`
- Deletes a Document.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleProtobufEmpty`

### `discoveryengine.projects.locations.dataStores.branches.documents.get`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}`
- Gets a Document.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1Document` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1document), [`GoogleCloudDiscoveryengineV1betaDocument` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betadocument), [`GoogleCloudDiscoveryengineV1alphaDocument` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-6.md#googleclouddiscoveryenginev1alphadocument)

### `discoveryengine.projects.locations.dataStores.branches.documents.getProcessedDocument`

- Versions: v1alpha
- `GET https://discoveryengine.googleapis.com/v1alpha/{+name}:getProcessedDocument`
- Gets the parsed layout information for a Document.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleCloudDiscoveryengineV1alphaProcessedDocument`

### `discoveryengine.projects.locations.dataStores.branches.documents.import`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+parent}/documents:import`
- Bulk import of multiple Documents. Request processing may be synchronous. Non-existing items are created. Note: It is possible for a subset of the Documents to be successfully updated.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1ImportDocumentsRequest` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1importdocumentsrequest), [`GoogleCloudDiscoveryengineV1betaImportDocumentsRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betaimportdocumentsrequest), [`GoogleCloudDiscoveryengineV1alphaImportDocumentsRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphaimportdocumentsrequest); Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.dataStores.branches.documents.list`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+parent}/documents`
- Gets a list of Documents.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1ListDocumentsResponse` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1listdocumentsresponse), [`GoogleCloudDiscoveryengineV1betaListDocumentsResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betalistdocumentsresponse), [`GoogleCloudDiscoveryengineV1alphaListDocumentsResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphalistdocumentsresponse)

### `discoveryengine.projects.locations.dataStores.branches.documents.patch`

- Versions: v1, v1beta, v1alpha
- `PATCH https://discoveryengine.googleapis.com/v1/{+name}`
- Updates a Document.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1Document` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1document), [`GoogleCloudDiscoveryengineV1betaDocument` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betadocument), [`GoogleCloudDiscoveryengineV1alphaDocument` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-6.md#googleclouddiscoveryenginev1alphadocument); Response: [`GoogleCloudDiscoveryengineV1Document` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1document), [`GoogleCloudDiscoveryengineV1betaDocument` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-10.md#googleclouddiscoveryenginev1betadocument), [`GoogleCloudDiscoveryengineV1alphaDocument` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-6.md#googleclouddiscoveryenginev1alphadocument)

### `discoveryengine.projects.locations.dataStores.branches.documents.purge`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+parent}/documents:purge`
- Permanently deletes all selected Documents in a branch. This process is asynchronous. Depending on the number of Documents to be deleted, this operation can take hours to complete. Before the delete operation completes, some Documents might still be returned by DocumentService.GetDocument or DocumentService.ListDocuments. With PurgeDocumentsRequest.force set to false, the result lists only a sample: `purgeSample` in `PurgeDocumentsResponse` holds at most 100 names, chosen at random, so do not judge the scope of the deletion from it alone (corrected; see Notes).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1PurgeDocumentsRequest` (v1)](../../rest-schemas/discoveryengine/discoveryengine-3.md#googleclouddiscoveryenginev1purgedocumentsrequest), [`GoogleCloudDiscoveryengineV1betaPurgeDocumentsRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-11.md#googleclouddiscoveryenginev1betapurgedocumentsrequest), [`GoogleCloudDiscoveryengineV1alphaPurgeDocumentsRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-7.md#googleclouddiscoveryenginev1alphapurgedocumentsrequest); Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.dataStores.branches.get`

- Versions: v1alpha
- `GET https://discoveryengine.googleapis.com/v1alpha/{+name}`
- Retrieves a Branch.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleCloudDiscoveryengineV1alphaBranch`

### `discoveryengine.projects.locations.dataStores.branches.list`

- Versions: v1alpha
- `GET https://discoveryengine.googleapis.com/v1alpha/{+parent}/branches`
- Lists all Branchs under the specified parent DataStore.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleCloudDiscoveryengineV1alphaListBranchesResponse`

### `discoveryengine.projects.locations.dataStores.branches.operations.cancel`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: `GoogleLongrunningCancelOperationRequest`; Response: `GoogleProtobufEmpty`

### `discoveryengine.projects.locations.dataStores.branches.operations.get`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningOperation`

### `discoveryengine.projects.locations.dataStores.branches.operations.list`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `discoveryengine.projects.locations.dataStores.completeQuery`

- Versions: v1, v1beta, v1alpha
- `GET https://discoveryengine.googleapis.com/v1/{+dataStore}:completeQuery`
- Completes the specified user input with keyword suggestions.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: —; Response: [`GoogleCloudDiscoveryengineV1CompleteQueryResponse` (v1)](../../rest-schemas/discoveryengine/discoveryengine-2.md#googleclouddiscoveryenginev1completequeryresponse), [`GoogleCloudDiscoveryengineV1betaCompleteQueryResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-9.md#googleclouddiscoveryenginev1betacompletequeryresponse), [`GoogleCloudDiscoveryengineV1alphaCompleteQueryResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-5.md#googleclouddiscoveryenginev1alphacompletequeryresponse)

### `discoveryengine.projects.locations.dataStores.completionConfig.completeQuery`

- Versions: v1, v1beta, v1alpha
- `POST https://discoveryengine.googleapis.com/v1/{+completionConfig}:completeQuery`
- Completes the user input with advanced keyword suggestions.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud_search.query`, `https://www.googleapis.com/auth/discoveryengine.assist.readwrite`, `https://www.googleapis.com/auth/discoveryengine.readwrite`, `https://www.googleapis.com/auth/discoveryengine.serving.readwrite`
- Request: [`GoogleCloudDiscoveryengineV1AdvancedCompleteQueryRequest` (v1)](../../rest-schemas/discoveryengine/discoveryengine-1.md#googleclouddiscoveryenginev1advancedcompletequeryrequest), [`GoogleCloudDiscoveryengineV1betaAdvancedCompleteQueryRequest` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-9.md#googleclouddiscoveryenginev1betaadvancedcompletequeryrequest), [`GoogleCloudDiscoveryengineV1alphaAdvancedCompleteQueryRequest` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1alphaadvancedcompletequeryrequest); Response: [`GoogleCloudDiscoveryengineV1AdvancedCompleteQueryResponse` (v1)](../../rest-schemas/discoveryengine/discoveryengine-1.md#googleclouddiscoveryenginev1advancedcompletequeryresponse), [`GoogleCloudDiscoveryengineV1betaAdvancedCompleteQueryResponse` (v1beta)](../../rest-schemas/discoveryengine/discoveryengine-9.md#googleclouddiscoveryenginev1betaadvancedcompletequeryresponse), [`GoogleCloudDiscoveryengineV1alphaAdvancedCompleteQueryResponse` (v1alpha)](../../rest-schemas/discoveryengine/discoveryengine-4.md#googleclouddiscoveryenginev1alphaadvancedcompletequeryresponse)

### Example request

Generated from the Discovery entry of `discoveryengine.projects.locations.collections.dataStores.widgetConfigs.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. For a `us` or `eu` resource, send the request to `https://us-discoveryengine.googleapis.com` or `https://eu-discoveryengine.googleapis.com` (connect to that host and set `Host` to it) with `locations/us` or `locations/eu` in the path (Notes). `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/projects/PROJECT/locations/LOCATION/collections/COLLECTION/dataStores/DATA_STORE/widgetConfigs/WIDGET_CONFIG HTTP/1.1
Host: discoveryengine.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `discoveryengine.projects.locations.collections.dataStores.widgetConfigs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Full WidgetConfig resource name. Format: `projects/{project}/locations/{location}/collections/{collection_id}/dataStores/{data_store_id}/widgetConfigs/{widget_config_id}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/widgetConfigs/{widgetConfigsId}`. |
| `acceptCache` | query | boolean | no | Optional. Whether it's acceptable to load the widget config from cache. If set to true, recent changes on widget configs may take a few minutes to reflect on the end user's view. It's recommended to set to true for maturely developed widgets, as it improves widget performance. Set to false to see changes reflected in prod right away, if your widget is under development. |
| `getWidgetConfigRequestOption.turnOffCollectionComponents` | query | boolean | no | Optional. Whether to turn off collection_components in WidgetConfig to reduce latency and data transmission. |
| `languageCode` | query | string | no | Optional. BCP-47 language tag (e.g. "en", "fr-CA"). Used to localize human-readable strings in the response, such as the model selector `display_name` / `description` on `WidgetConfig.UiSettings.ModelConfigInfo`. Empty / unset falls back to the default language (English). |
| `modelInfoView` | query | string enum | no | Optional. Selects which view of `WidgetConfig.UiSettings.ModelConfigInfo` the backend computes. `ADMIN` is set by the Cloud Console admin "Feature Management" page to receive the admin-surfaced model set with `ResolvedModel.admin_view` populated; `END_USER_MOBILE` is set by the Gemini Enterprise mobile app to receive the mobile model set; unset / `END_USER_WEB` returns the end-user web selector. Values: `MODEL_INFO_VIEW_UNSPECIFIED`, `END_USER_WEB`, `ADMIN`, `END_USER_MOBILE`. |

### `discoveryengine.projects.locations.collections.dataStores.widgetConfigs.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. The full resource name of the widget config. Format: `projects/{project}/locations/{location}/collections/{collection_id}/dataStores/{data_store_id}/widgetConfigs/{widget_config_id}`. This field must be a UTF-8 encoded string with a length limit of 1024 characters. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataStores/{dataStoresId}/widgetConfigs/{widgetConfigsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Indicates which fields in the provided WidgetConfig to update. The following are the only supported fields: \* WidgetConfig.enable_autocomplete If not set, all supported fields are updated. |

### `discoveryengine.projects.locations.collections.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource name of the Collection, in the format of `projects/{project}/locations/{location}/collections/{collection}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}`. |

### `discoveryengine.projects.locations.collections.engines.analytics.exportMetrics` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `analytics` | path | string | yes | Required. The analytics resource name under the engine where the metrics are created. The format is `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/analytics`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}/analytics`. |

### `discoveryengine.projects.locations.collections.engines.analytics.getConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the analytics customer config. Format: `projects/{project}/locations/{location}/collections/{collection_id}/engines/{engine_id}/analytics/config` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}/analytics/config`. |

### `discoveryengine.projects.locations.collections.engines.analytics.updateConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the analytics customer config. Format: `projects/{project}/locations/{location}/collections/{collection_id}/engines/{engine_id}/analytics/config` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}/analytics/config`. |
| `updateMask` | query | string (google-fieldmask) | no | The list of fields of AnalyticsConfig to update. If not specified, the method will perform a full replacement. |

### `discoveryengine.projects.locations.collections.engines.assistants.agents.a2a.v1.getCard` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `tenant` | path | string | yes | The tenant, provided as a path parameter: required on these routes, whose URL templates contain `{+tenant}` (corrected from the Discovery document, which says "Optional tenant"; see Notes). Experimental, might still change for 1.0 release. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}/assistants/{assistantsId}/agents/{agentsId}`. |

### `discoveryengine.projects.locations.collections.engines.assistants.agents.a2a.v1.message.send` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `tenant` | path | string | yes | The tenant, provided as a path parameter: required on these routes, whose URL templates contain `{+tenant}` (corrected from the Discovery document, which says "Optional tenant"; see Notes). Experimental, might still change for 1.0 release. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}/assistants/{assistantsId}/agents/{agentsId}`. |

### `discoveryengine.projects.locations.collections.engines.assistants.agents.a2a.v1.message.stream` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `tenant` | path | string | yes | The tenant, provided as a path parameter: required on these routes, whose URL templates contain `{+tenant}` (corrected from the Discovery document, which says "Optional tenant"; see Notes). Experimental, might still change for 1.0 release. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}/assistants/{assistantsId}/agents/{agentsId}`. |

### `discoveryengine.projects.locations.collections.engines.assistants.agents.a2a.v1.tasks.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `tenant` | path | string | yes | The tenant, provided as a path parameter: required on these routes, whose URL templates contain `{+tenant}` (corrected from the Discovery document, which says "Optional tenant"; see Notes). Experimental, might still change for 1.0 release. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}/assistants/{assistantsId}/agents/{agentsId}`. |
| `name` | path | string | yes | The resource name of the task to cancel. Format: tasks/{task_id} |

### `discoveryengine.projects.locations.collections.engines.assistants.agents.a2a.v1.tasks.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `tenant` | path | string | yes | The tenant, provided as a path parameter: required on these routes, whose URL templates contain `{+tenant}` (corrected from the Discovery document, which says "Optional tenant"; see Notes). Experimental, might still change for 1.0 release. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}/assistants/{assistantsId}/agents/{agentsId}`. |
| `name` | path | string | yes | Required. The resource name of the task. Format: tasks/{task_id} Format for this method (from its `flatPath`): `tasks/{tasksId}`. |
| `historyLength` | query | integer (int32) | no | The number of most recent messages from the task's history to retrieve. |

### `discoveryengine.projects.locations.collections.engines.assistants.agents.a2a.v1.tasks.pushNotificationConfigs.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `tenant` | path | string | yes | The tenant, provided as a path parameter: required on these routes, whose URL templates contain `{+tenant}` (corrected from the Discovery document, which says "Optional tenant"; see Notes). Experimental, might still change for 1.0 release. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}/assistants/{assistantsId}/agents/{agentsId}`. |
| `parent` | path | string | yes | Required. The parent task resource for this config, written with the collection: `tasks/{task_id}/pushNotificationConfigs` (the path pattern of `parent` is `^tasks/[^/]+/pushNotificationConfigs$`; corrected from the Discovery document, which gives `tasks/{task_id}`; see Notes). Format for this method (from its `flatPath`): `tasks/{tasksId}/pushNotificationConfigs`. |
| `configId` | query | string | yes | Required. The ID for the new config. |

### `discoveryengine.projects.locations.collections.engines.assistants.agents.a2a.v1.tasks.pushNotificationConfigs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `tenant` | path | string | yes | The tenant, provided as a path parameter: required on these routes, whose URL templates contain `{+tenant}` (corrected from the Discovery document, which says "Optional tenant"; see Notes). Experimental, might still change for 1.0 release. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}/assistants/{assistantsId}/agents/{agentsId}`. |
| `name` | path | string | yes | The resource name of the config to delete. Format: tasks/{task_id}/pushNotificationConfigs/{config_id} |

### `discoveryengine.projects.locations.collections.engines.assistants.agents.a2a.v1.tasks.pushNotificationConfigs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `tenant` | path | string | yes | The tenant, provided as a path parameter: required on these routes, whose URL templates contain `{+tenant}` (corrected from the Discovery document, which says "Optional tenant"; see Notes). Experimental, might still change for 1.0 release. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}/assistants/{assistantsId}/agents/{agentsId}`. |
| `name` | path | string | yes | The resource name of the config to retrieve. Format: tasks/{task_id}/pushNotificationConfigs/{config_id} Format for this method (from its `flatPath`): `tasks/{tasksId}/pushNotificationConfigs/{pushNotificationConfigsId}`. |

### `discoveryengine.projects.locations.collections.engines.assistants.agents.a2a.v1.tasks.pushNotificationConfigs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `tenant` | path | string | yes | The tenant, provided as a path parameter: required on these routes, whose URL templates contain `{+tenant}` (corrected from the Discovery document, which says "Optional tenant"; see Notes). Experimental, might still change for 1.0 release. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}/assistants/{assistantsId}/agents/{agentsId}`. |
| `parent` | path | string | yes | The parent task resource. Format: tasks/{task_id} |
| `pageSize` | query | integer (int32) | no | For AIP-158 these fields are present. Usually not used/needed. The maximum number of configurations to return. If unspecified, all configs will be returned. |
| `pageToken` | query | string | no | A page token received from a previous ListTaskPushNotificationConfigRequest call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListTaskPushNotificationConfigRequest` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`A2aV1ListTaskPushNotificationConfigResponse`); pass its value as `pageToken`. |

### `discoveryengine.projects.locations.collections.engines.assistants.agents.a2a.v1.tasks.subscribe` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `tenant` | path | string | yes | The tenant, provided as a path parameter: required on these routes, whose URL templates contain `{+tenant}` (corrected from the Discovery document, which says "Optional tenant"; see Notes). Experimental, might still change for 1.0 release. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}/assistants/{assistantsId}/agents/{agentsId}`. |
| `name` | path | string | yes | The resource name of the task to subscribe to. Format: tasks/{task_id} |

### `discoveryengine.projects.locations.collections.engines.assistants.agents.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/assistants/{assistant}` |

### `discoveryengine.projects.locations.collections.engines.assistants.agents.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of Agent. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/assistants/{assistant}/agents/{agent}` If the caller does not have permission to delete the agent, regardless of whether or not it exists, a `PERMISSION_DENIED` error is returned. If the agent to delete does not exist, a `NOT_FOUND` error is returned. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}/assistants/{assistantsId}/agents/{agentsId}`. |

### `discoveryengine.projects.locations.collections.engines.assistants.agents.files.import` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Agent. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/assistants/{assistant}/agents/{agent}` |

### `discoveryengine.projects.locations.collections.engines.assistants.agents.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of Agent. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/assistants/{assistant}/agents/{agent}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}/assistants/{assistantsId}/agents/{agentsId}`. |

### `discoveryengine.projects.locations.collections.engines.assistants.agents.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/assistants/{assistant}` |
| `filter` | query | string | no | Optional. Filters the Agents list. Supported fields: \* `display_name`: display name of the agent. Supports `=`, `:`. \* `id`: ID of the agent. Supports `=`. \* `state`: state of the agent. Supports `=`. \* `create_time`: timestamp when the agent was created. Supports `=`, `>`, `<`, `>=`, `<=`. \* `update_time`: timestamp when the agent was last updated. Supports `=`, `>`, `<`, `>=`, `<=`. Examples: \* `display_name = "My Agent"` \* `create_time > "2023-01-01T00:00:00Z"` |
| `orderBy` | query | string | no | Optional. A comma-separated list of fields to order by, sorted in ascending order. Use "desc" after a field name for descending. Supported fields: \* `update_time` \* `is_pinned` Example: \* "update_time desc" \* "is_pinned desc,update_time desc": list agents by is_pinned first, then by update_time. |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of Agents to return. If unspecified, defaults to 100. The maximum allowed value is 1000; anything above that will be coerced down to 1000. |
| `pageToken` | query | string | no | Optional. A page token ListAgentsResponse.next_page_token, received from a previous AgentService.ListAgents call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to ListAgents must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudDiscoveryengineV1alphaListAgentsResponse`); pass its value as `pageToken`. |

### `discoveryengine.projects.locations.collections.engines.assistants.agents.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}/assistants/{assistantsId}/agents/{agentsId}/operations/{operationsId}`. |

### `discoveryengine.projects.locations.collections.engines.assistants.agents.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Resource name of the agent. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/assistants/{assistant}/agents/{agent}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}/assistants/{assistantsId}/agents/{agentsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The list of fields to update. |

### `discoveryengine.projects.locations.collections.engines.assistants.agents.transferAgentOwner` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the Agent whose ownership is being transferred. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/assistants/{assistant}/agents/{agent}` |

### `discoveryengine.projects.locations.collections.engines.assistants.cannedQueries.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/assistants/{assistant}` |
| `cannedQueryId` | query | string | yes | Required. The ID to use for the canned query, which will become the final component of the canned query's resource name. This field must conform to RFC-1034 (https://tools.ietf.org/html/rfc1034) with a length limit of 63 characters. |

### `discoveryengine.projects.locations.collections.engines.assistants.cannedQueries.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of CannedQuery. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/assistants/{assistant}/cannedQueries/{canned_query}` If the caller does not have permission to delete the canned query, regardless of whether or not it exists, a `PERMISSION_DENIED` error is returned. If the canned query to delete does not exist, a `NOT_FOUND` error is returned. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}/assistants/{assistantsId}/cannedQueries/{cannedQueriesId}`. |

### `discoveryengine.projects.locations.collections.engines.assistants.cannedQueries.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of CannedQuery. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/assistants/{assistant}/cannedQueries/{canned_query}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}/assistants/{assistantsId}/cannedQueries/{cannedQueriesId}`. |

### `discoveryengine.projects.locations.collections.engines.assistants.cannedQueries.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/assistants/{assistant}` |
| `filter` | query | string | no | Optional. The filter expression. Supported fields: \* `enabled` \* `google_defined` Examples: \* `enabled=true` \* `google_defined=true` \* `enabled=true AND google_defined=true` |
| `pageSize` | query | integer (int32) | no | Maximum number of canned queries to return. If unspecified, defaults to 100. The maximum allowed value is 1000; anything above that will be coerced down to 1000. |
| `pageToken` | query | string | no | A page token received from a previous CannedQueryService.ListCannedQueries call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to CannedQueryService.ListCannedQueries must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudDiscoveryengineV1alphaListCannedQueriesResponse`); pass its value as `pageToken`. |

### `discoveryengine.projects.locations.collections.engines.assistants.cannedQueries.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. Resource name of the canned query. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/assistants/{assistant}/cannedQueries/{canned_query}` It must be a UTF-8 encoded string with a length limit of 1024 characters. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}/assistants/{assistantsId}/cannedQueries/{cannedQueriesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | The list of fields to update. |

### `discoveryengine.projects.locations.collections.engines.assistants.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}` |
| `assistantId` | query | string | yes | Required. The ID to use for the Assistant, which will become the final component of the Assistant's resource name. This field must conform to RFC-1034 (https://tools.ietf.org/html/rfc1034) with a length limit of 63 characters. |

### `discoveryengine.projects.locations.collections.engines.assistants.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of Assistant. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/assistants/{assistant}` If the caller does not have permission to delete the Assistant, regardless of whether or not it exists, a PERMISSION_DENIED error is returned. If the Assistant to delete does not exist, a NOT_FOUND error is returned. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}/assistants/{assistantsId}`. |

### `discoveryengine.projects.locations.collections.engines.assistants.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of Assistant. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/assistants/{assistant}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}/assistants/{assistantsId}`. |

### `discoveryengine.projects.locations.collections.engines.assistants.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}` |
| `pageSize` | query | integer (int32) | no | Maximum number of Assistants to return. If unspecified, defaults to 100. The maximum allowed value is 1000; anything above that will be coerced down to 1000. |
| `pageToken` | query | string | no | A page token ListAssistantsResponse.next_page_token, received from a previous AssistantService.ListAssistants call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to ListAssistants must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudDiscoveryengineV1ListAssistantsResponse`); pass its value as `pageToken`. |

### `discoveryengine.projects.locations.collections.engines.assistants.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. Resource name of the assistant. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/assistants/{assistant}` It must be a UTF-8 encoded string with a length limit of 1024 characters. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}/assistants/{assistantsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | The list of fields to update. |

### `discoveryengine.projects.locations.collections.engines.assistants.streamAssist` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the Assistant. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/assistants/{assistant}` |

### `discoveryengine.projects.locations.collections.engines.checkFeaturePolicyMembers` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The engine resource name. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}` |

### `discoveryengine.projects.locations.collections.engines.completionConfig.completeQuery` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `completionConfig` | path | string | yes | Required. The completion_config of the parent dataStore or engine resource name for which the completion is performed, such as `projects/*/locations/global/collections/default_collection/dataStores/*/completionConfig` `projects/*/locations/global/collections/default_collection/engines/*/completionConfig`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}/completionConfig`. In the text, `projects/*/locations/global/collections/default_collection/dataStores/*/completionConfig` (route of `discoveryengine.projects.locations.collections.dataStores.completionConfig.completeQuery`) names another route, not this method (see Notes). |

### `discoveryengine.projects.locations.collections.engines.completionConfig.removeSuggestion` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `completionConfig` | path | string | yes | Required. The completion_config of the parent engine resource name for which the search history suggestion is to be removed, such as `projects/*/locations/global/collections/default_collection/engines/*/completionConfig`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}/completionConfig`. |

### `discoveryengine.projects.locations.collections.engines.controls.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Full resource name of the parent Engine (corrected from the Discovery document, which names a data store; see Notes). Format: `projects/{project}/locations/{location}/collections/{collection_id}/dataStores/{data_store_id}` or `projects/{project}/locations/{location}/collections/{collection_id}/engines/{engine_id}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}`. In the text, `projects/{project}/locations/{location}/collections/{collection_id}/dataStores/{data_store_id}` (route of `discoveryengine.projects.locations.collections.dataStores.controls.create`) names another route, not this method (see Notes). |
| `controlId` | query | string | yes | Required. The ID to use for the Control, which will become the final component of the Control's resource name. This value must be within 1-63 characters. Valid characters are /a-z-\_/. |

### `discoveryengine.projects.locations.collections.engines.controls.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the Control to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}/controls/{controlsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `discoveryengine.projects.locations.collections.engines.controls.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the Control to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}/controls/{controlsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `discoveryengine.projects.locations.collections.engines.controls.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The Engine resource name (corrected from the Discovery document, which names a data store; see Notes). Format: `projects/{project}/locations/{location}/collections/{collection_id}/dataStores/{data_store_id}` or `projects/{project}/locations/{location}/collections/{collection_id}/engines/{engine_id}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}`. In the text, `projects/{project}/locations/{location}/collections/{collection_id}/dataStores/{data_store_id}` (route of `discoveryengine.projects.locations.collections.dataStores.controls.list`) names another route, not this method (see Notes). |
| `filter` | query | string | no | Optional. A filter to apply on the list results. Currently this field is unsupported; omit it (corrected from the Discovery document, which also says it lists the products under the parent branch; see Notes). |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of results to return. If unspecified, defaults to 50. Max allowed value is 1000. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListControls` call. Provide this to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`GoogleCloudDiscoveryengineV1ListControlsResponse`); pass its value as `pageToken`. |

### `discoveryengine.projects.locations.collections.engines.controls.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. Fully qualified name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}/controls/{controlsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Indicates which fields in the provided Control to update. The following are NOT supported: \* Control.name \* Control.solution_type If not set or empty, all supported fields are updated. |

### `discoveryengine.projects.locations.collections.engines.conversations.converse` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the Conversation to converse in (corrected from the Discovery document, which says "to get"; see Notes). Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}/conversations/{conversationsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) Auto session mode (a `name` ending in `/conversations/-`) is documented only for the `dataStores` route (`discoveryengine.projects.locations.collections.dataStores.conversations.converse`); for this route it is not documented (see Notes). |

### `discoveryengine.projects.locations.collections.engines.conversations.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Full resource name of the parent Engine (corrected from the Discovery document, which names a data store; see Notes). Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `discoveryengine.projects.locations.collections.engines.conversations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the Conversation to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}/conversations/{conversationsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `discoveryengine.projects.locations.collections.engines.conversations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the Conversation to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}/conversations/{conversationsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `discoveryengine.projects.locations.collections.engines.conversations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The Engine resource name (corrected from the Discovery document, which names a data store; see Notes). Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `filter` | query | string | no | A filter to apply on the list results. The supported features are: user_pseudo_id, state. Example: "user_pseudo_id = some_id" |
| `orderBy` | query | string | no | A comma-separated list of fields to order by, sorted in ascending order. Use "desc" after a field name for descending. Supported fields: \* `update_time` \* `create_time` \* `conversation_name` Example: `update_time desc,create_time` (corrected from the Discovery document, which shows two quoted strings; see Notes) |
| `pageSize` | query | integer (int32) | no | Maximum number of results to return. If unspecified, defaults to 50. Max allowed value is 1000. |
| `pageToken` | query | string | no | A page token, received from a previous `ListConversations` call. Provide this to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`GoogleCloudDiscoveryengineV1ListConversationsResponse`); pass its value as `pageToken`. |

### `discoveryengine.projects.locations.collections.engines.conversations.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. Fully qualified name `projects/{project}/locations/global/collections/{collection}/dataStores/*/conversations/*` (corrected from the Discovery document, which writes `dataStore`; see Notes) or `projects/{project}/locations/global/collections/{collection}/engines/*/conversations/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}/conversations/{conversationsId}`. In the text, `projects/{project}/locations/global/collections/{collection}/dataStores/*/conversations/*` (route of `discoveryengine.projects.locations.collections.dataStores.conversations.patch`) names another route, not this method (see Notes). |
| `updateMask` | query | string (google-fieldmask) | no | Indicates which fields in the provided Conversation to update. The following are NOT supported: \* Conversation.name If not set or empty, all supported fields are updated. |

### `discoveryengine.projects.locations.collections.engines.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name, such as `projects/{project}/locations/{location}/collections/{collection}`. |
| `engineId` | query | string | yes | Required. The ID to use for the Engine, which will become the final component of the Engine's resource name. This field must conform to RFC-1034 (https://tools.ietf.org/html/rfc1034) standard with a length limit of 63 characters. Otherwise, an INVALID_ARGUMENT error is returned. |

### `discoveryengine.projects.locations.collections.engines.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Full resource name of Engine, such as `projects/{project}/locations/{location}/collections/{collection_id}/engines/{engine_id}`. If the caller does not have permission to delete the Engine, regardless of whether or not it exists, a PERMISSION_DENIED error is returned. If the Engine to delete does not exist, a NOT_FOUND error is returned. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}`. |

### `discoveryengine.projects.locations.collections.engines.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Full resource name of Engine, such as `projects/{project}/locations/{location}/collections/{collection_id}/engines/{engine_id}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}`. |

### `discoveryengine.projects.locations.collections.engines.getCompletionConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Full CompletionConfig resource name. Format: `projects/*/locations/*/dataStores/*/completionConfig` `projects/*/locations/*/collections/*/dataStores/*/completionConfig` `projects/*/locations/*/collections/*/engines/*/completionConfig` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}/completionConfig`. In the text, `projects/*/locations/*/dataStores/*/completionConfig` (route of `discoveryengine.projects.locations.dataStores.getCompletionConfig`), `projects/*/locations/*/collections/*/dataStores/*/completionConfig` (route of `discoveryengine.projects.locations.collections.dataStores.getCompletionConfig`) name other routes, not this method (see Notes). |

### `discoveryengine.projects.locations.collections.engines.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `discoveryengine.projects.locations.collections.engines.getWorkspaceSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Full Engine resource name. Format: `projects/{project}/locations/{location}/collections/{collection_id}/engines/{engine_id}` |

### `discoveryengine.projects.locations.collections.engines.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name, such as `projects/{project}/locations/{location}/collections/{collection_id}`. |
| `filter` | query | string | no | Optional. Filter by solution type. For example: solution_type=SOLUTION_TYPE_SEARCH |
| `pageSize` | query | integer (int32) | no | Optional. Not supported. |
| `pageToken` | query | string | no | Optional. Not supported. |

### `discoveryengine.projects.locations.collections.engines.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}/operations/{operationsId}`. |

### `discoveryengine.projects.locations.collections.engines.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}/operations/{operationsId}`. |

### `discoveryengine.projects.locations.collections.engines.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `discoveryengine.projects.locations.collections.engines.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. Identifier. The fully qualified resource name of the engine. This field must be a UTF-8 encoded string with a length limit of 1024 characters. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}` engine should be 1-63 characters, and valid characters are `/[a-z0-9][a-z0-9-_]*/` (pattern restored from the source proto; see Notes). Otherwise, an INVALID_ARGUMENT error is returned. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Indicates which fields in the provided Engine to update. If an unsupported or unknown field is provided, an INVALID_ARGUMENT error is returned. |

### `discoveryengine.projects.locations.collections.engines.pause` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the engine to pause. Format: `projects/{project}/locations/{location}/collections/{collection_id}/engines/{engine_id}` |

### `discoveryengine.projects.locations.collections.engines.resume` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the engine to resume. Format: `projects/{project}/locations/{location}/collections/{collection_id}/engines/{engine_id}` |

### `discoveryengine.projects.locations.collections.engines.servingConfigs.answer` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `servingConfig` | path | string | yes | Required. The resource name of the Search serving config, such as `projects/*/locations/global/collections/default_collection/engines/*/servingConfigs/default_search`, or `projects/*/locations/global/collections/default_collection/dataStores/*/servingConfigs/default_serving_config`. Or the resource name of the agent engine serving config, such as: `projects/*/locations/global/collections/default_collection/engines/*/servingConfigs/default_agent_answer`. (use when `enable_agent_invocation` set to true, and you have custom `AI_MODE` agent engine configured) This field is used to identify the serving configuration name, set of models used to make the search. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}/servingConfigs/{servingConfigsId}`. In the text, `projects/*/locations/global/collections/default_collection/dataStores/*/servingConfigs/default_serving_config` (route of `discoveryengine.projects.locations.collections.dataStores.servingConfigs.answer`) names another route, not this method (see Notes). The search app example uses `default_search`, the default serving config ID of a search app, not the Discovery document's `default_serving_config` (corrected; see Notes). |

### `discoveryengine.projects.locations.collections.engines.servingConfigs.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Full resource name of parent. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}`. |
| `servingConfigId` | query | string | yes | Required. The ID to use for the ServingConfig, which will become the final component of the ServingConfig's resource name. This value should be 4-63 characters, and valid characters are /a-zA-Z0-9+/. |

### `discoveryengine.projects.locations.collections.engines.servingConfigs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the ServingConfig to delete. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/servingConfigs/{serving_config_id}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}/servingConfigs/{servingConfigsId}`. |

### `discoveryengine.projects.locations.collections.engines.servingConfigs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the ServingConfig to get. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/servingConfigs/{serving_config_id}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}/servingConfigs/{servingConfigsId}`. |

### `discoveryengine.projects.locations.collections.engines.servingConfigs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Full resource name of the parent resource. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}`. |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of results to return. If unspecified, defaults to 100. If a value greater than 100 is provided, at most 100 results are returned. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListServingConfigs` call. Provide this to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`GoogleCloudDiscoveryengineV1ListServingConfigsResponse`); pass its value as `pageToken`. |

### `discoveryengine.projects.locations.collections.engines.servingConfigs.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. Fully qualified name `projects/{project}/locations/{location}/collections/{collection_id}/engines/{engine_id}/servingConfigs/{serving_config_id}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}/servingConfigs/{servingConfigsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Indicates which fields in the provided ServingConfig to update. The following are NOT supported: \* ServingConfig.name If not set, all supported fields are updated. |

### `discoveryengine.projects.locations.collections.engines.servingConfigs.recommend` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `servingConfig` | path | string | yes | Required. Full resource name of a ServingConfig: `projects/*/locations/global/collections/*/engines/*/servingConfigs/*`, or `projects/*/locations/global/collections/*/dataStores/*/servingConfigs/*` One default serving config is created along with your recommendation engine creation. The engine ID is used as the ID of the default serving config. For example, for Engine `projects/*/locations/global/collections/*/engines/my-engine`, you can use `projects/*/locations/global/collections/*/engines/my-engine/servingConfigs/my-engine` for your RecommendationService.Recommend requests. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}/servingConfigs/{servingConfigsId}`. In the text, `projects/*/locations/global/collections/*/dataStores/*/servingConfigs/*` (route of `discoveryengine.projects.locations.collections.dataStores.servingConfigs.recommend`) names another route, not this method (see Notes). |

### `discoveryengine.projects.locations.collections.engines.servingConfigs.search` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `servingConfig` | path | string | yes | Required. The resource name of the Search serving config, such as `projects/*/locations/global/collections/default_collection/engines/*/servingConfigs/default_search`, or `projects/*/locations/global/collections/default_collection/dataStores/default_data_store/servingConfigs/default_serving_config`. This field is used to identify the serving configuration name, set of models used to make the search. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}/servingConfigs/{servingConfigsId}`. In the text, `projects/*/locations/global/collections/default_collection/dataStores/default_data_store/servingConfigs/default_serving_config` (route of `discoveryengine.projects.locations.collections.dataStores.servingConfigs.search`) names another route, not this method (see Notes). The search app example uses `default_search`, the default serving config ID of a search app, not the Discovery document's `default_serving_config` (corrected; see Notes). |

### `discoveryengine.projects.locations.collections.engines.servingConfigs.searchLite` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `servingConfig` | path | string | yes | Required. The resource name of the Search serving config, such as `projects/*/locations/global/collections/default_collection/engines/*/servingConfigs/default_search`, or `projects/*/locations/global/collections/default_collection/dataStores/default_data_store/servingConfigs/default_serving_config`. This field is used to identify the serving configuration name, set of models used to make the search. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}/servingConfigs/{servingConfigsId}`. In the text, `projects/*/locations/global/collections/default_collection/dataStores/default_data_store/servingConfigs/default_serving_config` (route of `discoveryengine.projects.locations.collections.dataStores.servingConfigs.searchLite`) names another route, not this method (see Notes). The search app example uses `default_search`, the default serving config ID of a search app, not the Discovery document's `default_serving_config` (corrected; see Notes). |

### `discoveryengine.projects.locations.collections.engines.servingConfigs.streamAnswer` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `servingConfig` | path | string | yes | Required. The resource name of the Search serving config, such as `projects/*/locations/global/collections/default_collection/engines/*/servingConfigs/default_search`, or `projects/*/locations/global/collections/default_collection/dataStores/*/servingConfigs/default_serving_config`. Or the resource name of the agent engine serving config, such as: `projects/*/locations/global/collections/default_collection/engines/*/servingConfigs/default_agent_answer`. (use when `enable_agent_invocation` set to true, and you have custom `AI_MODE` agent engine configured) This field is used to identify the serving configuration name, set of models used to make the search. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}/servingConfigs/{servingConfigsId}`. In the text, `projects/*/locations/global/collections/default_collection/dataStores/*/servingConfigs/default_serving_config` (route of `discoveryengine.projects.locations.collections.dataStores.servingConfigs.streamAnswer`) names another route, not this method (see Notes). The search app example uses `default_search`, the default serving config ID of a search app, not the Discovery document's `default_serving_config` (corrected; see Notes). |

### `discoveryengine.projects.locations.collections.engines.sessions.alphaEvolveExperiments.acquirePrograms` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name (AlphaEvolveExperiment) of the AlphaEvolveExperiment. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/sessions/{session}/alphaEvolveExperiments/{alpha_evolve_experiment}` |

### `discoveryengine.projects.locations.collections.engines.sessions.alphaEvolveExperiments.alphaEvolvePrograms.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name (AlphaEvolveExperiment) of the AlphaEvolveProgram. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/sessions/{session}/alphaEvolveExperiments/{alpha_evolve_experiment}` |

### `discoveryengine.projects.locations.collections.engines.sessions.alphaEvolveExperiments.alphaEvolvePrograms.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource name of the program. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/sessions/{session}/alphaEvolveExperiments/{alpha_evolve_experiment}/alphaEvolvePrograms/{alpha_evolve_program}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}/sessions/{sessionsId}/alphaEvolveExperiments/{alphaEvolveExperimentsId}/alphaEvolvePrograms/{alphaEvolveProgramsId}`. |

### `discoveryengine.projects.locations.collections.engines.sessions.alphaEvolveExperiments.alphaEvolvePrograms.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name (AlphaEvolveExperiment) of the experiment. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/sessions/{session}/alphaEvolveExperiments/{alpha_evolve_experiment}` |
| `orderBy` | query | string | no | Optional. Sorting criterion for the programs. Comma separated list of metrics to sort by and optionally sort order, e.g. "score1 desc, score2". The criteria are applied in the order listed in the field. An implicit criterion of sorting by create_time descending is always applied as the final tie-breaker after all other specified criteria. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of programs to return. The service may return fewer than this value. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListAlphaEvolvePrograms` call. Provide this to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`GoogleCloudDiscoveryengineV1alphaListAlphaEvolveProgramsResponse`); pass its value as `pageToken`. |
| `stateFilter` | query | string enum | no | Optional. Filter to apply to the programs. Send one of the values listed below, for example `stateFilter=COMPLETED` (corrected from the Discovery document, whose examples are `state_filter = ...` expressions with unbalanced quotes; see Notes). If empty, the behavior defaults to listing programs in REGISTRATION_COMPLETE state or processing state is NULL. Values: `PROGRAM_STATE_UNSPECIFIED`, `INITIALIZED`, `GENERATING`, `EVALUATING`, `COMPLETED`. |

### `discoveryengine.projects.locations.collections.engines.sessions.alphaEvolveExperiments.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name (Session) of the experiment. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/sessions/{session}` |

### `discoveryengine.projects.locations.collections.engines.sessions.alphaEvolveExperiments.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource name of the experiment to delete. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/sessions/{session}/alphaEvolveExperiments/{alpha_evolve_experiment}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}/sessions/{sessionsId}/alphaEvolveExperiments/{alphaEvolveExperimentsId}`. |

### `discoveryengine.projects.locations.collections.engines.sessions.alphaEvolveExperiments.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource name of the experiment. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/sessions/{session}/alphaEvolveExperiments/{alpha_evolve_experiment}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}/sessions/{sessionsId}/alphaEvolveExperiments/{alphaEvolveExperimentsId}`. |

### `discoveryengine.projects.locations.collections.engines.sessions.alphaEvolveExperiments.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name (Session) of the Session. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/sessions/{session}` |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of experiments to return. The service may return fewer than this value. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListAlphaEvolveExperiments` call. Provide this to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`GoogleCloudDiscoveryengineV1alphaListAlphaEvolveExperimentsResponse`); pass its value as `pageToken`. |

### `discoveryengine.projects.locations.collections.engines.sessions.alphaEvolveExperiments.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}/sessions/{sessionsId}/alphaEvolveExperiments/{alphaEvolveExperimentsId}/operations/{operationsId}`. |

### `discoveryengine.projects.locations.collections.engines.sessions.alphaEvolveExperiments.resume` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Experiment to resume. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/sessions/{session}/alphaEvolveExperiments/{alpha_evolve_experiment}` |

### `discoveryengine.projects.locations.collections.engines.sessions.alphaEvolveExperiments.start` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Experiment to start. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/sessions/{session}/alphaEvolveExperiments/{alpha_evolve_experiment}` |

### `discoveryengine.projects.locations.collections.engines.sessions.alphaEvolveExperiments.submitProgramsEvaluations` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name (AlphaEvolveExperiment) of the Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/sessions/{session}/alphaEvolveExperiments/{alpha_evolve_experiment}` |

### `discoveryengine.projects.locations.collections.engines.sessions.answers.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the Answer to get. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine_id}/sessions/{session_id}/answers/{answer_id}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}/sessions/{sessionsId}/answers/{answersId}`. |

### `discoveryengine.projects.locations.collections.engines.sessions.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Full resource name of the parent Engine (corrected from the Discovery document, which names a data store; see Notes). Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `sessionId` | query | string | no | Optional. The ID to use for the session, which will become the final component of the session's resource name. This value should be 1-63 characters, and valid characters are /a-z0-9{0,61}\[a-z0-9\]/. If not specified, a unique ID will be generated. |

### `discoveryengine.projects.locations.collections.engines.sessions.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the Session to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}/sessions/{sessionsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `discoveryengine.projects.locations.collections.engines.sessions.files.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Session. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/sessions/{session}` Name of the session resource to which the file belong. |
| `filter` | query | string | no | Optional. The filter syntax consists of an expression language for constructing a predicate from one or more fields of the files being filtered. Filter expression is case-sensitive. Currently supported field names are: \* upload_time \* last_add_time \* last_use_time \* file_name \* mime_type Some examples of filters would be: \* "file_name = 'file_1'" \* "file_name = 'file_1' AND mime_type = 'text/plain'" \* "last_use_time > '2025-06-14T12:00:00Z'" For a full description of the filter format, please see https://google.aip.dev/160. |
| `orderBy` | query | string | no | Optional. Specifies the order in which files are returned. The value is a comma-separated string of fields to sort by. For ascending order - just the field name is used. For descending order - the field name is suffixed with ` desc`. Sorting is stable and applied sequentially according to the order of fields provided in the string. Supported fields for ordering: \* `upload_time`: The time the file was uploaded. \* `file_name`: The name of the file. \* `mime_type`: The MIME type of the file. \* `session_name`: The name of the session the file belongs to. Default Behavior: If the `order_by` field is not specified, files will be returned sorted by creation time in descending order. Examples: 1. Sort by file name in ascending order: `file_name` 2. Sort by upload time in descending order: `upload_time desc` 3. Sort by file name (ascending), then by content type (MIME type) (descending), and finally by upload time (ascending): `file_name, mime_type desc, upload_time` |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of files to return. The service may return fewer than this value. If unspecified, at most 100 files will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. If user specifies a value less than or equal to 0 - the request will be rejected with an INVALID_ARGUMENT error. |
| `pageToken` | query | string | no | Optional. A page token received from a previous `ListFiles` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListFiles` must match the call that provided the page token (except `page_size`, which may differ). In the REST JSON response the field is `nextPageToken` (`GoogleCloudDiscoveryengineV1alphaListFilesResponse`); pass its value as `pageToken`. `page_size` in the description is the `pageSize` parameter. |

### `discoveryengine.projects.locations.collections.engines.sessions.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the Session to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}/sessions/{sessionsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `includeAnswerDetails` | query | boolean | no | Optional. If set to true, the full session including all answer details will be returned. |

### `discoveryengine.projects.locations.collections.engines.sessions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The Engine resource name (corrected from the Discovery document, which names a data store; see Notes). Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `filter` | query | string | no | A comma-separated list of fields to filter by, in EBNF grammar. The supported fields are: \* `user_pseudo_id` \* `state` \* `display_name` \* `starred` \* `is_pinned` \* `labels` \* `create_time` \* `update_time` \* `collaborative_project` Examples: \* `user_pseudo_id = some_id` \* `display_name = "some_name"` \* `starred = true` \* `is_pinned=true AND (NOT labels:hidden)` \* `create_time > "1970-01-01T12:00:00Z"` \* `collaborative_project = "projects/123/locations/global/collections/default_collection/engines/default_engine/collaborative_projects/cp1"` (corrected from the Discovery document, which splits the name into two quoted strings; see Notes) |
| `orderBy` | query | string | no | A comma-separated list of fields to order by, sorted in ascending order. Use "desc" after a field name for descending. Supported fields: \* `update_time` \* `create_time` \* `session_name` \* `is_pinned` \* `display_name` Example: \* `update_time desc` \* `create_time` \* `is_pinned desc,update_time desc`: list sessions by is_pinned first, then by update_time. |
| `pageSize` | query | integer (int32) | no | Maximum number of results to return. If unspecified, defaults to 50. Max allowed value is 1000. |
| `pageToken` | query | string | no | A page token, received from a previous `ListSessions` call. Provide this to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`GoogleCloudDiscoveryengineV1ListSessionsResponse`); pass its value as `pageToken`. |

### `discoveryengine.projects.locations.collections.engines.sessions.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}/sessions/{sessionsId}/operations/{operationsId}`. |

### `discoveryengine.projects.locations.collections.engines.sessions.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. Fully qualified name `projects/{project}/locations/global/collections/{collection}/engines/{engine}/sessions/*` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}/sessions/{sessionsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Indicates which fields in the provided Session to update. The following are NOT supported: \* Session.name If not set or empty, all supported fields are updated. |

### `discoveryengine.projects.locations.collections.engines.sessions.validateUserAuthorization` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `session` | path | string | yes | Required. The resource name of the assist Session that initiated the consent flow. Used together with `downstream_connector` to recover the server-stored `consent_nonce`. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/sessions/{session}` |

### `discoveryengine.projects.locations.collections.engines.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}`. |

### `discoveryengine.projects.locations.collections.engines.tune` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the engine to tune. Format: `projects/{project}/locations/{location}/collections/{collection_id}/engines/{engine_id}` |

### `discoveryengine.projects.locations.collections.engines.updateCompletionConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Immutable. Fully qualified name `projects/*/locations/*/dataStores/*/completionConfig` `projects/*/locations/*/collections/*/dataStores/*/completionConfig` `projects/*/locations/*/collections/*/engines/*/completionConfig` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}/completionConfig`. In the text, `projects/*/locations/*/dataStores/*/completionConfig` (route of `discoveryengine.projects.locations.dataStores.updateCompletionConfig`), `projects/*/locations/*/collections/*/dataStores/*/completionConfig` (route of `discoveryengine.projects.locations.collections.dataStores.updateCompletionConfig`) name other routes, not this method (see Notes). |
| `updateMask` | query | string (google-fieldmask) | no | Indicates which fields in the provided CompletionConfig to update. The following are the only supported fields: \* CompletionConfig.matching_order \* CompletionConfig.max_suggestions \* CompletionConfig.min_prefix_length \* CompletionConfig.query_model \* CompletionConfig.enable_mode \* CompletionConfig.query_frequency_threshold \* CompletionConfig.num_unique_users_threshold \* CompletionConfig.should_serve_content_suggestions \* CompletionConfig.filter_pii_suggestions_using_dlp If not set, all supported fields are updated. |

### `discoveryengine.projects.locations.collections.engines.widgetConfigs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Full WidgetConfig resource name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}/widgetConfigs/{widgetConfigsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `acceptCache` | query | boolean | no | Optional. Whether it's acceptable to load the widget config from cache. If set to true, recent changes on widget configs may take a few minutes to reflect on the end user's view. It's recommended to set to true for maturely developed widgets, as it improves widget performance. Set to false to see changes reflected in prod right away, if your widget is under development. |
| `getWidgetConfigRequestOption.turnOffCollectionComponents` | query | boolean | no | Optional. Whether to turn off collection_components in WidgetConfig to reduce latency and data transmission. |
| `languageCode` | query | string | no | Optional. BCP-47 language tag (e.g. "en", "fr-CA"). Used to localize human-readable strings in the response, such as the model selector `display_name` / `description` on `WidgetConfig.UiSettings.ModelConfigInfo`. Empty / unset falls back to the default language (English). |
| `modelInfoView` | query | string enum | no | Optional. Selects which view of `WidgetConfig.UiSettings.ModelConfigInfo` the backend computes. `ADMIN` is set by the Cloud Console admin "Feature Management" page to receive the admin-surfaced model set with `ResolvedModel.admin_view` populated; `END_USER_MOBILE` is set by the Gemini Enterprise mobile app to receive the mobile model set; unset / `END_USER_WEB` returns the end-user web selector. Values: `MODEL_INFO_VIEW_UNSPECIFIED`, `END_USER_WEB`, `ADMIN`, `END_USER_MOBILE`. |

### `discoveryengine.projects.locations.collections.engines.widgetConfigs.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. The full resource name of the widget config. This field must be a UTF-8 encoded string with a length limit of 1024 characters. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}/widgetConfigs/{widgetConfigsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `updateMask` | query | string (google-fieldmask) | no | Indicates which fields in the provided WidgetConfig to update. The following are the only supported fields: \* WidgetConfig.enable_autocomplete If not set, all supported fields are updated. |

### `discoveryengine.projects.locations.collections.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource name, in the format of `projects/{project}/locations/{location}/collections/{collection}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}`. |

### `discoveryengine.projects.locations.collections.getDataConnector` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Full resource name of DataConnector, such as `projects/{project}/locations/{location}/collections/{collection_id}/dataConnector`. If the caller does not have permission to access the DataConnector, regardless of whether or not it exists, a `PERMISSION_DENIED` error is returned. If the requested DataConnector does not exist, a `NOT_FOUND` error is returned. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataConnector`. |

### `discoveryengine.projects.locations.collections.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `discoveryengine.projects.locations.collections.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent location resource name (corrected from the Discovery document, which says "data store"; see Notes), in the format of `projects/{project}/locations/{location}`. |
| `filter` | query | string | no | Filter returned collections by associated data connector data sources. For example: `filter = 'data_source:jira confluence'`. If the filter is empty, we return all collections under a project and location. |
| `pageSize` | query | integer (int32) | no | The maximum number of Collections to return. The service may return fewer than this value. If unspecified, at most 100 Collections will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | A page token, received from a previous CollectionService.ListCollections call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to CollectionService.ListCollections must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudDiscoveryengineV1alphaListCollectionsResponse`); pass its value as `pageToken`. |

### `discoveryengine.projects.locations.collections.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/operations/{operationsId}`. |

### `discoveryengine.projects.locations.collections.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `discoveryengine.projects.locations.collections.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. The full resource name of the Collection. Format: `projects/{project}/locations/{location}/collections/{collection_id}`. This field must be a UTF-8 encoded string with a length limit of 1024 characters. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The list of fields to be updated. |

### `discoveryengine.projects.locations.collections.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}`. |

### `discoveryengine.projects.locations.collections.updateDataConnector` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The full resource name of the Data Connector. Format: `projects/*/locations/*/collections/*/dataConnector`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/dataConnector`. |
| `updateMask` | query | string (google-fieldmask) | no | Indicates which fields in the provided DataConnector to update. Supported field paths include: - `refresh_interval` - `params` - `auto_run_disabled` - `action_config` - `action_config.action_params` - `action_config.service_name` - `destination_configs` - `blocking_reasons` - `sync_mode` - `incremental_sync_disabled` - `incremental_refresh_interval` - `data_protection_policy` Note: Support for these fields may vary depending on the connector type. For example, not all connectors support `destination_configs`. If an unsupported or unknown field path is provided, the request will return an `INVALID_ARGUMENT` error. In the REST URL, send each path in lowerCamelCase: `refreshInterval`, `autoRunDisabled`, `actionConfig`, `actionConfig.actionParams`, `actionConfig.serviceName`, `destinationConfigs`, `blockingReasons`, `syncMode`, `incrementalSyncDisabled`, `incrementalRefreshInterval`, `dataProtectionPolicy` (see Notes). |

### `discoveryengine.projects.locations.completeExternalIdentities` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent location resource name, such as `projects/*/locations/global`. |
| `entityTypeFilter` | query | string enum | no | Optional. The type of entities to fetch. If not set, all entity types will be returned. Values: `ENTITY_TYPE_FILTER_UNSPECIFIED`, `USERS`, `GROUPS`. |
| `maxSuggestions` | query | integer (int32) | no | Optional. The maximum number of user and group results to return. The service may return fewer than this value. If unspecified, at most 6 results will be returned. The limit is distributed as evenly as possible across users and groups. For example, if max_suggestions is 7, the service may return 4 users and 3 groups. If there are fewer suggestions of one type than half the limit, the other type may return more suggestions up to the max_suggestions limit. |
| `prefixQuery` | query | string | yes | Required. The prefix to search for. The matching is case-insensitive. \* Users: \* Supported: `primary_email` (SCIM `emails[type=work]` only), `given_name`, and `family_name` by leading prefix, and `display_name` per word. \* Not supported: `subject`, `external_id`, and SCIM `userName` (not stored; only used to derive `subject` when `google.subject` maps `user.userName`). \* Groups: \* Supported: `display_name` per word. |
| `useScimIdentities` | query | boolean | no | Optional. Whether to use scim identities for external identity completion. If false, we will call the Microsoft graph API to fetch the external identities. |

### `discoveryengine.projects.locations.dataStores.addPatientFilter` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `dataStore` | path | string | yes | Required. Full resource name of DataStore. If the caller does not have permission to access the DataStore, regardless of whether or not it exists, a PERMISSION_DENIED error is returned. If the requested DataStore does not exist, a NOT_FOUND error is returned. If the requested DataStore already has a patient filter, an ALREADY_EXISTS error will be returned. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `discoveryengine.projects.locations.dataStores.branches.batchGetDocumentsMetadata` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent branch resource name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}/branches/{branchesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `matcher.fhirMatcher.fhirResources` | query | repeated string | conditional | Required. The FHIR resources to match by. Format: projects/{project}/locations/{location}/datasets/{dataset}/fhirStores/{fhir_store}/fhir/{resource_type}/{fhir_resource_id} |
| `matcher.urisMatcher.uris` | query | repeated string | no | The exact URIs to match by. |

### `discoveryengine.projects.locations.dataStores.branches.documents.chunks.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Full resource name of Chunk. If the caller does not have permission to access the Chunk, regardless of whether or not it exists, a `PERMISSION_DENIED` error is returned. If the requested Chunk does not exist, a `NOT_FOUND` error is returned. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}/branches/{branchesId}/documents/{documentsId}/chunks/{chunksId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `discoveryengine.projects.locations.dataStores.branches.documents.chunks.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent document resource name. If the caller does not have permission to list Chunks under this document, regardless of whether or not this document exists, a `PERMISSION_DENIED` error is returned. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}/branches/{branchesId}/documents/{documentsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `pageSize` | query | integer (int32) | no | Maximum number of Chunks to return. If unspecified, defaults to 100. The maximum allowed value is 1000. Values above 1000 will be coerced to 1000. If this field is negative, an `INVALID_ARGUMENT` error is returned. |
| `pageToken` | query | string | no | A page token ListChunksResponse.next_page_token, received from a previous ChunkService.ListChunks call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to ChunkService.ListChunks must match the call that provided the page token. Otherwise, an `INVALID_ARGUMENT` error is returned. In the REST JSON response the field is `nextPageToken` (`GoogleCloudDiscoveryengineV1alphaListChunksResponse`); pass its value as `pageToken`. |

### `discoveryengine.projects.locations.dataStores.branches.documents.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}/branches/{branchesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `documentId` | query | string | yes | Required. The ID to use for the Document, which becomes the final component of the Document.name. If the caller does not have permission to create the Document, regardless of whether or not it exists, a `PERMISSION_DENIED` error is returned. This field must be unique among all Documents with the same parent. Otherwise, an `ALREADY_EXISTS` error is returned. This field must conform to RFC-1034 (https://tools.ietf.org/html/rfc1034) standard with a length limit of 128 characters. Otherwise, an `INVALID_ARGUMENT` error is returned. |

### `discoveryengine.projects.locations.dataStores.branches.documents.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Full resource name of Document. If the caller does not have permission to delete the Document, regardless of whether or not it exists, a `PERMISSION_DENIED` error is returned. If the Document to delete does not exist, a `NOT_FOUND` error is returned. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}/branches/{branchesId}/documents/{documentsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `discoveryengine.projects.locations.dataStores.branches.documents.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Full resource name of Document. If the caller does not have permission to access the Document, regardless of whether or not it exists, a `PERMISSION_DENIED` error is returned. If the requested Document does not exist, a `NOT_FOUND` error is returned. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}/branches/{branchesId}/documents/{documentsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `discoveryengine.projects.locations.dataStores.branches.documents.getProcessedDocument` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Full resource name of Document. If the caller does not have permission to access the Document, regardless of whether or not it exists, a `PERMISSION_DENIED` error is returned. If the requested Document does not exist, a `NOT_FOUND` error is returned. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}/branches/{branchesId}/documents/{documentsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `imageId` | query | string | no | Optional. Specifies config for IMAGE_BYTES. |
| `processedDocumentFormat` | query | string enum | no | What format output should be. If unspecified, defaults to JSON. Values: `PROCESSED_DOCUMENT_FORMAT_UNSPECIFIED`, `JSON`. |
| `processedDocumentType` | query | string enum | yes | Required. What type of processing to return. Values: `PROCESSED_DOCUMENT_TYPE_UNSPECIFIED`, `PARSED_DOCUMENT`, `CHUNKED_DOCUMENT`, `IMAGE_CONVERTED_DOCUMENT`, `IMAGE_BYTES`. |

### `discoveryengine.projects.locations.dataStores.branches.documents.import` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent branch resource name. Requires create/update permission. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}/branches/{branchesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `discoveryengine.projects.locations.dataStores.branches.documents.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent branch resource name. Use `default_branch` as the branch ID, to list documents under the default branch. If the caller does not have permission to list Documents under this branch, regardless of whether or not this branch exists, a `PERMISSION_DENIED` error is returned. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}/branches/{branchesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `pageSize` | query | integer (int32) | no | Maximum number of Documents to return. If unspecified, defaults to 100. The maximum allowed value is 1000. Values above 1000 are set to 1000. If this field is negative, an `INVALID_ARGUMENT` error is returned. |
| `pageToken` | query | string | no | A page token ListDocumentsResponse.next_page_token, received from a previous DocumentService.ListDocuments call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to DocumentService.ListDocuments must match the call that provided the page token. Otherwise, an `INVALID_ARGUMENT` error is returned. In the REST JSON response the field is `nextPageToken` (`GoogleCloudDiscoveryengineV1ListDocumentsResponse`); pass its value as `pageToken`. |

### `discoveryengine.projects.locations.dataStores.branches.documents.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. The full resource name of the document. This field must be a UTF-8 encoded string with a length limit of 1024 characters. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}/branches/{branchesId}/documents/{documentsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `allowMissing` | query | boolean | no | If set to `true` and the Document is not found, a new Document is be created. |
| `updateMask` | query | string (google-fieldmask) | no | Indicates which fields in the provided imported 'document' to update. If not set, by default updates all fields. |

### `discoveryengine.projects.locations.dataStores.branches.documents.purge` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}/branches/{branchesId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `discoveryengine.projects.locations.dataStores.branches.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the branch to retrieve. Format: `projects/*/locations/global/dataStores/default_data_store/branches/some_branch_id`. "default_branch" can be used as a special branch_id, it returns the default branch that has been set for the document. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}/branches/{branchesId}`. |
| `view` | query | string enum | no | The view to apply to the returned Branch. Defaults to BranchView.BRANCH_VIEW_BASIC if unspecified. Values: `BRANCH_VIEW_UNSPECIFIED`, `BRANCH_VIEW_BASIC`, `BRANCH_VIEW_FULL`. |

### `discoveryengine.projects.locations.dataStores.branches.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent data store resource name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}`. |
| `view` | query | string enum | no | The view to apply to the returned Branch. Defaults to BranchView.BRANCH_VIEW_BASIC if unspecified. Values: `BRANCH_VIEW_UNSPECIFIED`, `BRANCH_VIEW_BASIC`, `BRANCH_VIEW_FULL`. |

### `discoveryengine.projects.locations.dataStores.branches.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}/branches/{branchesId}/operations/{operationsId}`. |

### `discoveryengine.projects.locations.dataStores.branches.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}/branches/{branchesId}/operations/{operationsId}`. |

### `discoveryengine.projects.locations.dataStores.branches.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}/branches/{branchesId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `discoveryengine.projects.locations.dataStores.completeQuery` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `dataStore` | path | string | yes | Required. The parent data store resource name for which the completion is performed. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `includeTailSuggestions` | query | boolean | no | Indicates if tail suggestions should be returned if there are no suggestions that match the full query. Even if set to true, if there are suggestions that match the full query, those are returned and no tail suggestions are returned. |
| `query` | query | string | yes | Required. The typeahead input used to fetch suggestions. Maximum length is 128 characters. |
| `queryModel` | query | string | no | Specifies the autocomplete data model. This overrides any model specified in the Configuration > Autocomplete section of the Cloud console. Currently supported values: \* `document` - Using suggestions generated from user-imported documents. \* `search-history` - Using suggestions generated from the past history of SearchService.Search API calls. Do not use it when there is no traffic for Search API. \* `user-event` - Using suggestions generated from user-imported search events. \* `document-completable` - Using suggestions taken directly from user-imported document fields marked as completable. Default values: \* `document` is the default model for regular dataStores. \* `search-history` is the default model for site search dataStores. |
| `userPseudoId` | query | string | no | Optional. A unique identifier for tracking visitors. For example, this could be implemented with an HTTP cookie, which should be able to uniquely identify a visitor on a single device. This unique identifier should not change if the visitor logs in or out of the website. This field should NOT have a fixed value such as `unknown_visitor`. This should be the same identifier as UserEvent.user_pseudo_id and SearchRequest.user_pseudo_id. The field must be a UTF-8 encoded string with a length limit of 128 characters. Otherwise, an `INVALID_ARGUMENT` error is returned. |

### `discoveryengine.projects.locations.dataStores.completionConfig.completeQuery` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `completionConfig` | path | string | yes | Required. The completion_config of the parent dataStore or engine resource name for which the completion is performed. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}/completionConfig`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

## Notes

- Generated from the Discovery document(s) v1, v1beta, v1alpha of `discoveryengine` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/discoveryengine.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261202) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/discoveryengine.v1.json, v1beta (revision 20261202) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/discoveryengine.v1beta.json, v1alpha (revision 20261202) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/discoveryengine.v1alpha.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/discoveryengine/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Path variables described as "Optional" in the Discovery document are still required by the route shown, so they are `yes` in the Required column: `tenant` in `discoveryengine.projects.locations.collections.engines.assistants.agents.a2a.v1.getCard`, `tenant` in `discoveryengine.projects.locations.collections.engines.assistants.agents.a2a.v1.message.send`, `tenant` in `discoveryengine.projects.locations.collections.engines.assistants.agents.a2a.v1.message.stream`, `tenant` in `discoveryengine.projects.locations.collections.engines.assistants.agents.a2a.v1.tasks.cancel`, `tenant` in `discoveryengine.projects.locations.collections.engines.assistants.agents.a2a.v1.tasks.get`, `tenant` in `discoveryengine.projects.locations.collections.engines.assistants.agents.a2a.v1.tasks.pushNotificationConfigs.create`, `tenant` in `discoveryengine.projects.locations.collections.engines.assistants.agents.a2a.v1.tasks.pushNotificationConfigs.delete`, `tenant` in `discoveryengine.projects.locations.collections.engines.assistants.agents.a2a.v1.tasks.pushNotificationConfigs.get`, `tenant` in `discoveryengine.projects.locations.collections.engines.assistants.agents.a2a.v1.tasks.pushNotificationConfigs.list`, `tenant` in `discoveryengine.projects.locations.collections.engines.assistants.agents.a2a.v1.tasks.subscribe`. Their "Optional" disagrees with the URL template, and the Discovery document defines no URL without that segment; their descriptions in the table are corrected to say that they are required. Where a sibling method covers an alternative parent (another resource's method listed separately), call that method's route instead.
- Corrected from the Discovery document: the description of `name` in `discoveryengine.projects.locations.collections.engines.controls.delete` gives the resource name format `projects/{project}/locations/{location}/collections/{collection_id}/dataStores/{data_store_id}/controls/{control_id}`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/collections/[^/]+/engines/[^/]+/controls/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `discoveryengine.projects.locations.collections.engines.controls.get` gives the resource name format `projects/{project}/locations/{location}/collections/{collection_id}/dataStores/{data_store_id}/controls/{control_id}`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/collections/[^/]+/engines/[^/]+/controls/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `discoveryengine.projects.locations.collections.engines.conversations.converse` gives the resource name format `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store_id}/conversations/{conversation_id}`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/collections/[^/]+/engines/[^/]+/conversations/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `parent` in `discoveryengine.projects.locations.collections.engines.conversations.create` gives the resource name format `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store_id}`, but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/collections/[^/]+/engines/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `discoveryengine.projects.locations.collections.engines.conversations.delete` gives the resource name format `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store_id}/conversations/{conversation_id}`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/collections/[^/]+/engines/[^/]+/conversations/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `discoveryengine.projects.locations.collections.engines.conversations.get` gives the resource name format `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store_id}/conversations/{conversation_id}`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/collections/[^/]+/engines/[^/]+/conversations/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `parent` in `discoveryengine.projects.locations.collections.engines.conversations.list` gives the resource name format `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store_id}`, but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/collections/[^/]+/engines/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `parent` in `discoveryengine.projects.locations.collections.engines.sessions.create` gives the resource name format `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store_id}`, but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/collections/[^/]+/engines/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `discoveryengine.projects.locations.collections.engines.sessions.delete` gives the resource name format `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store_id}/sessions/{session_id}`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/collections/[^/]+/engines/[^/]+/sessions/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `discoveryengine.projects.locations.collections.engines.sessions.get` gives the resource name format `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store_id}/sessions/{session_id}`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/collections/[^/]+/engines/[^/]+/sessions/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `parent` in `discoveryengine.projects.locations.collections.engines.sessions.list` gives the resource name format `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store_id}`, but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/collections/[^/]+/engines/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `discoveryengine.projects.locations.collections.engines.widgetConfigs.get` gives the resource name format `projects/{project}/locations/{location}/collections/{collection_id}/dataStores/{data_store_id}/widgetConfigs/{widget_config_id}`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/collections/[^/]+/engines/[^/]+/widgetConfigs/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `discoveryengine.projects.locations.collections.engines.widgetConfigs.patch` gives the resource name format `projects/{project}/locations/{location}/collections/{collection_id}/dataStores/{data_store_id}/widgetConfigs/{widget_config_id}`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/collections/[^/]+/engines/[^/]+/widgetConfigs/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `discoveryengine.projects.locations.dataStores.branches.documents.patch` gives the resource name format `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}/branches/{branch}/documents/{document_id}`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/dataStores/[^/]+/branches/[^/]+/documents/[^/]+$`; a value must match the pattern to reach the route.
- Regional endpoints: the Discovery documents (`discoveryengine` v1 revision 20261202, v1beta revision 20261202, v1alpha revision 20261202) each list 1 endpoint of the form `https://discoveryengine.LOCATION.rep.googleapis.com/` (Regional Endpoint), for LOCATION in `us`. The method URLs above use the global host `https://discoveryengine.googleapis.com/`; to send a request through one of these endpoints, replace the host with the endpoint for the resource's location (for example `https://discoveryengine.us.rep.googleapis.com/`) and keep the path.
- Corrected from the Discovery document: the `chunks.get` description says "Gets a Document.", but the response is `GoogleCloudDiscoveryengineV1alphaChunk` and the `name` path pattern ends in `/documents/[^/]+/chunks/[^/]+$` (v1alpha), so the method gets one chunk of a document.
- Shortened from the Discovery document: the `returnPartialSuccess` description of the `operations.list` methods marked "The generic example `projects/example/locations/-` of the text is omitted" is the common `google.longrunning` text, which says "This can only be `true` when reading across collections. For example, when `parent` is set to `"projects/example/locations/-"`." On those routes the example value does not match the method's `flatPath` (the form of `name` in the table), so it does not fit the route, and neither the Discovery document nor the official docs used here say whether these routes support reading across collections; leave `returnPartialSuccess` unset there unless the product documentation says otherwise (the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise").
- Shortened from the Discovery document: the path variables marked "Shortened from the Discovery description, which gives the resource-name format of another route" have a description whose resource-name format is that of another route of the API; the table omits that format and shows the format from the method's `flatPath`, which is the route that the method's URL takes. The original descriptions are in the Discovery documents under Source.
- Clarified from the Discovery document: where a path variable's description lists resource-name forms of several routes, the sentence "In the text, `X` names another route, not this method" names the forms whose collections differ from the method's `flatPath`; where every form in the description belongs to another route, the cell starts with the format for this method and quotes the Discovery description after it ("The Discovery description reads ..."); substituting such a form into this method's URL sends the request to the other route. The method ID in parentheses is the one method of this Discovery document whose `flatPath` has those collections and that has the same resource and verb (or the same verb, or for a single resource such as `cmekConfig` the matching `get...` / `update...` method); without one, use only the format for this method.
- Corrected from the Discovery document: the `filter` description of the `controls.list` methods reads "Supported features: * List all the products under the parent branch if filter is unset. Currently this field is unsupported.", text that describes product listing, while these methods list the controls of the data store or engine in `parent`; the table keeps only that the field is unsupported.
- Corrected from the Discovery document: the `orderBy` example of the `conversations.list` methods reads `"update_time desc" "create_time"`, while the text asks for a comma-separated list; the table gives the single value `update_time desc,create_time`.
- Added to the Discovery document: the `setIamPolicy` descriptions do not say that the request replaces the existing policy. The official guide says "The `setIamPolicy` method replaces the existing policy. To avoid removing existing permissions, your request must include all the policy bindings you want to retain, in addition to any new or modified bindings." and, for the `getIamPolicy` response, "Copy the `etag` value from the response. This value is required to update the IAM policy." (https://docs.cloud.google.com/gemini/enterprise/docs/iam-policy-for-apps , retrieved 2026-11-21; see `gemini-enterprise-agents-admin/iam-policy-for-apps.md`). For conditions, this Discovery document says for `options.requestedPolicyVersion` "Requests for policies with any conditional role bindings must specify version 3." and for `GoogleIamV1Policy.version` "Any operation that affects conditional role bindings must specify version `3`." and "If you use IAM Conditions, you must include the `etag` field whenever you call `setIamPolicy`. If you omit this field, then IAM allows you to overwrite a version `3` policy with a version `1` policy, and all of the conditions in the version `3` policy are lost.".
- Added to the Discovery document: the `searchLite` entries list only OAuth scopes. The official guide calls `searchLite` with `?key=API_KEY` (https://docs.cloud.google.com/generative-ai-app-builder/docs/preview-search-results , retrieved 2026-11-21), and the Google Cloud system parameters page maps the `key` URL query parameter to the `X-Goog-Api-Key` HTTP header (https://docs.cloud.google.com/apis/docs/system-parameters , retrieved 2026-11-22; see `search-query-results/preview-search-results.md`).
- Corrected from the Discovery document: `name` of the `conversations.converse` methods is described as "Required. The resource name of the Conversation to get.", but these methods (`POST .../conversations/*:converse`) converse in the conversation that `name` names; getting a conversation is `conversations.get`.
- Corrected from the Discovery document: the `documents.purge` descriptions say "To get a list of the Documents to be deleted, set PurgeDocumentsRequest.force to false.", but the `PurgeDocumentsResponse` schema (v1, v1beta and v1alpha) describes `purgeSample` as "A sample of document names that will be deleted. Only populated if `force` is set to false. A max of 100 names will be returned and the names are chosen at random." and `purgeCount` as "The total count of documents purged as a result of the operation.".
- Corrected from the Discovery document: the `servingConfig` descriptions of the `engines.servingConfigs` methods give examples ending in `servingConfigs/default_serving_config`, while the official serving configs page says "For search apps, the default serving config's ID is `default_search`." (https://docs.cloud.google.com/generative-ai-app-builder/docs/serving-configs , retrieved 2026-11-21; see `agent-search-overview-setup/serving-configs.md`). The Engine example in these descriptions is shown with `default_search` on this page; for a search app created with the defaults, use `servingConfigs/default_search`, or the ID of a serving config you created.
- Corrected from the Discovery document: the descriptions of the `conversations.patch` and `sessions.patch` methods read "Updates a Conversation. Conversation action type cannot be changed. ..." and "Updates a Session. Session action type cannot be changed. ...", the sentence of `controls.patch` ("Control action type cannot be changed.") with the resource name changed; the `Conversation` and `Session` schemas have no action type, so that sentence is omitted on this page.
- Corrected from the Discovery document: `parent` of `a2a.v1.tasks.pushNotificationConfigs.create` is described as "Required. The parent task resource for this config. Format: tasks/{task_id}", but its path pattern is `^tasks/[^/]+/pushNotificationConfigs$` and the URL template `{+tenant}/a2a/v1/{+parent}` adds no `/pushNotificationConfigs`, so the value in the URL is `tasks/TASK_ID/pushNotificationConfigs` (the route's `flatPath` ends in `/a2a/v1/tasks/{tasksId}/pushNotificationConfigs`).
- Corrected from the Discovery document: the `name` description of the `conversations.patch` methods gives `projects/{project}/locations/global/collections/{collection}/dataStore/*/conversations/*`; the collection is `dataStores` (the path pattern of `discoveryengine.projects.locations.collections.dataStores.conversations.patch` is `^projects/[^/]+/locations/[^/]+/collections/[^/]+/dataStores/[^/]+/conversations/[^/]+$`).
- The `name` description of `discoveryengine.projects.locations.collections.engines.conversations.converse` is the text of the `dataStores` route: "Format: `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store_id}/conversations/{conversation_id}`. Use `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store_id}/conversations/-` to activate auto session mode, which automatically creates a new conversation inside a ConverseConversation session." Its path pattern (`.../engines/[^/]+/conversations/[^/]+$`) accepts `-` as the conversation ID, but no Discovery document says that `-` starts auto session mode on the Engine route; use the `dataStores` route for the documented procedure.
- Corrected from the Discovery document: `tenant` of the `a2a.v1` methods is described as "Optional tenant, provided as a path parameter.", but it is a path parameter marked `required` whose `{+tenant}` is part of every URL template of these methods, so a request without it does not match the route.
- Corrected from the Discovery document: on the `discoveryengine.projects.locations.collections.engines.*` routes, some method descriptions ("by their parent DataStore", "linked to this dataStore") and `parent` descriptions ("parent data store", "The data store resource name") name a data store, but the `flatPath` of `parent` on these routes ends in `/engines/{enginesId}`, so `parent` is an Engine (`projects/{project}/locations/{location}/collections/{collection}/engines/{engine}`). A data store name in their text belongs to the `dataStores` routes of the same methods.
- Corrected from the Discovery document: the `parent` description of `collections.list` reads "The parent data store resource name, in the format of `projects/{project}/locations/{location}`.", while its path pattern is `^projects/[^/]+/locations/[^/]+$`: `parent` is a location, not a data store.
- Corrected from the Discovery document: `stateFilter` of `alphaEvolvePrograms.list` is a query parameter of type string with the enum values `PROGRAM_STATE_UNSPECIFIED`, `INITIALIZED`, `GENERATING`, `EVALUATING` and `COMPLETED`, but its description gives the examples "state_filter = \'COMPLETED\'" "state_filter = \'INITIALIZED\' OR "state_filter = \'EVALUATING\'" (quoted as in the document), expressions whose quotes do not pair; the table asks for one enum value.
- Corrected from the Discovery document: in the `filter` description of the `sessions.list` methods, the `collaborative_project` example reads `"projects/123/locations/global/collections/default_collection/engines/" "default_engine/collaborative_projects/cp1"`, which splits one resource name into two quoted strings; the table joins them into one quoted resource name.
- Deprecated: the patient filter methods marked "must be a healthcare data store" (`addPatientFilter`, `deletePatientFilter`, `removePatientFilter`, `replacePatientFilter`) need a healthcare data store, and "Agent Search for healthcare is deprecated and won't be available after May 15, 2027." (https://docs.cloud.google.com/generative-ai-app-builder/docs/prepare-data , retrieved 2026-11-21); do not adopt them in new implementations.
- Multi-region hosts (from the official docs, not in the Discovery documents): resources in the `us` or `eu` multi-region are reached through `us-discoveryengine.googleapis.com` or `eu-discoveryengine.googleapis.com`, with `locations/us` or `locations/eu` in the path, and `global` resources through `discoveryengine.googleapis.com` (the official streamAssist page, https://docs.cloud.google.com/gemini/enterprise/docs/invoke-agent-streamassist: "The multi-region for both the hostname and resource path (`global`, `us`, or `eu`). If your app resides in the `global` location, omit the location prefix from the hostname (`discoveryengine.googleapis.com`)."). The `us-` host is written out in the official CMEK examples; the `eu-` host is the same form with `eu`. These multi-region hosts are separate from the regional endpoint form `discoveryengine.LOCATION.rep.googleapis.com` that the Discovery document lists.
- Field masks in a REST URL: the descriptions list proto field names in snake_case. In a REST URL the field mask is the JSON form, and the protobuf `field_mask.proto` (tag v33.1, https://github.com/protocolbuffers/protobuf/blob/v33.1/src/google/protobuf/field_mask.proto) says under "JSON Encoding of Field Masks": "In JSON, a field mask is encoded as a single string where paths are separated by a comma. Fields name in each path are converted to/from lower-camel naming conventions.".
- Corrected from the Discovery document: the `Engine.name` descriptions give the ID pattern as `/a-z0-9*/`, with the brackets dropped; google/cloud/discoveryengine/v1/engine.proto (googleapis commit 56eddd2, https://github.com/googleapis/googleapis/blob/56eddd2a45213efec86ad4a36246923b0b7a1a58/google/cloud/discoveryengine/v1/engine.proto) reads `/[a-z0-9][a-z0-9-_]*/`: a lowercase letter or digit, then lowercase letters, digits, `-` or `_`, 1 to 63 characters in all.
- Source: https://discoveryengine.googleapis.com/$discovery/rest?version=v1, https://discoveryengine.googleapis.com/$discovery/rest?version=v1beta, https://discoveryengine.googleapis.com/$discovery/rest?version=v1alpha (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
