---
source:
  - https://dialogflow.googleapis.com/$discovery/rest?version=v3
  - https://dialogflow.googleapis.com/$discovery/rest?version=v2
  - https://dialogflow.googleapis.com/$discovery/rest?version=v3beta1
  - https://dialogflow.googleapis.com/$discovery/rest?version=v2beta1
---

# Dialogflow API REST API (dialogflow) (part 1/4)

## Signature / Usage

Base URL: `https://dialogflow.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v3). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version (look the type name up in the `schemas` section of the pinned Discovery document of that version, linked on the `Generated from` line in Notes), a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `dialogflow.projects.agent.entityTypes.batchDelete`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/entityTypes:batchDelete`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2BatchDeleteEntityTypesRequest` (v2), `GoogleCloudDialogflowV2beta1BatchDeleteEntityTypesRequest` (v2beta1); Response: `GoogleLongrunningOperation`

### `dialogflow.projects.agent.entityTypes.batchUpdate`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/entityTypes:batchUpdate`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2BatchUpdateEntityTypesRequest` (v2), `GoogleCloudDialogflowV2beta1BatchUpdateEntityTypesRequest` (v2beta1); Response: `GoogleLongrunningOperation`

### `dialogflow.projects.agent.entityTypes.create`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/entityTypes`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2EntityType` (v2), `GoogleCloudDialogflowV2beta1EntityType` (v2beta1); Response: `GoogleCloudDialogflowV2EntityType` (v2), `GoogleCloudDialogflowV2beta1EntityType` (v2beta1)

### `dialogflow.projects.agent.entityTypes.delete`

- Versions: v2, v2beta1
- `DELETE https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleProtobufEmpty`

### `dialogflow.projects.agent.entityTypes.entities.batchCreate`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/entities:batchCreate`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2BatchCreateEntitiesRequest` (v2), `GoogleCloudDialogflowV2beta1BatchCreateEntitiesRequest` (v2beta1); Response: `GoogleLongrunningOperation`

### `dialogflow.projects.agent.entityTypes.entities.batchDelete`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/entities:batchDelete`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2BatchDeleteEntitiesRequest` (v2), `GoogleCloudDialogflowV2beta1BatchDeleteEntitiesRequest` (v2beta1); Response: `GoogleLongrunningOperation`

### `dialogflow.projects.agent.entityTypes.entities.batchUpdate`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/entities:batchUpdate`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2BatchUpdateEntitiesRequest` (v2), `GoogleCloudDialogflowV2beta1BatchUpdateEntitiesRequest` (v2beta1); Response: `GoogleLongrunningOperation`

### `dialogflow.projects.agent.entityTypes.get`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleCloudDialogflowV2EntityType` (v2), `GoogleCloudDialogflowV2beta1EntityType` (v2beta1)

### `dialogflow.projects.agent.entityTypes.list`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+parent}/entityTypes`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleCloudDialogflowV2ListEntityTypesResponse` (v2), `GoogleCloudDialogflowV2beta1ListEntityTypesResponse` (v2beta1)

### `dialogflow.projects.agent.entityTypes.patch`

- Versions: v2, v2beta1
- `PATCH https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2EntityType` (v2), `GoogleCloudDialogflowV2beta1EntityType` (v2beta1); Response: `GoogleCloudDialogflowV2EntityType` (v2), `GoogleCloudDialogflowV2beta1EntityType` (v2beta1)

### `dialogflow.projects.agent.environments.create`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/environments`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2Environment` (v2), `GoogleCloudDialogflowV2beta1Environment` (v2beta1); Response: `GoogleCloudDialogflowV2Environment` (v2), `GoogleCloudDialogflowV2beta1Environment` (v2beta1)

### `dialogflow.projects.agent.environments.delete`

- Versions: v2, v2beta1
- `DELETE https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleProtobufEmpty`

### `dialogflow.projects.agent.environments.get`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleCloudDialogflowV2Environment` (v2), `GoogleCloudDialogflowV2beta1Environment` (v2beta1)

### `dialogflow.projects.agent.environments.getHistory`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+parent}/history`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleCloudDialogflowV2EnvironmentHistory` (v2), `GoogleCloudDialogflowV2beta1EnvironmentHistory` (v2beta1)

### `dialogflow.projects.agent.environments.intents.list`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+parent}/intents`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleCloudDialogflowV2ListIntentsResponse` (v2), `GoogleCloudDialogflowV2beta1ListIntentsResponse` (v2beta1)

### `dialogflow.projects.agent.environments.list`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+parent}/environments`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleCloudDialogflowV2ListEnvironmentsResponse` (v2), `GoogleCloudDialogflowV2beta1ListEnvironmentsResponse` (v2beta1)

### `dialogflow.projects.agent.environments.patch`

- Versions: v2, v2beta1
- `PATCH https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2Environment` (v2), `GoogleCloudDialogflowV2beta1Environment` (v2beta1); Response: `GoogleCloudDialogflowV2Environment` (v2), `GoogleCloudDialogflowV2beta1Environment` (v2beta1)

### `dialogflow.projects.agent.environments.users.sessions.contexts.create`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/contexts`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2Context` (v2), `GoogleCloudDialogflowV2beta1Context` (v2beta1); Response: `GoogleCloudDialogflowV2Context` (v2), `GoogleCloudDialogflowV2beta1Context` (v2beta1)

### `dialogflow.projects.agent.environments.users.sessions.contexts.delete`

- Versions: v2, v2beta1
- `DELETE https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleProtobufEmpty`

### `dialogflow.projects.agent.environments.users.sessions.contexts.get`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleCloudDialogflowV2Context` (v2), `GoogleCloudDialogflowV2beta1Context` (v2beta1)

### `dialogflow.projects.agent.environments.users.sessions.contexts.list`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+parent}/contexts`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleCloudDialogflowV2ListContextsResponse` (v2), `GoogleCloudDialogflowV2beta1ListContextsResponse` (v2beta1)

### `dialogflow.projects.agent.environments.users.sessions.contexts.patch`

- Versions: v2, v2beta1
- `PATCH https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2Context` (v2), `GoogleCloudDialogflowV2beta1Context` (v2beta1); Response: `GoogleCloudDialogflowV2Context` (v2), `GoogleCloudDialogflowV2beta1Context` (v2beta1)

### `dialogflow.projects.agent.environments.users.sessions.deleteContexts`

- Versions: v2, v2beta1
- `DELETE https://dialogflow.googleapis.com/v2/{+parent}/contexts`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleProtobufEmpty`

### `dialogflow.projects.agent.environments.users.sessions.detectIntent`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+session}:detectIntent`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2DetectIntentRequest` (v2), `GoogleCloudDialogflowV2beta1DetectIntentRequest` (v2beta1); Response: `GoogleCloudDialogflowV2DetectIntentResponse` (v2), `GoogleCloudDialogflowV2beta1DetectIntentResponse` (v2beta1)

### `dialogflow.projects.agent.environments.users.sessions.entityTypes.create`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/entityTypes`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2SessionEntityType` (v2), `GoogleCloudDialogflowV2beta1SessionEntityType` (v2beta1); Response: `GoogleCloudDialogflowV2SessionEntityType` (v2), `GoogleCloudDialogflowV2beta1SessionEntityType` (v2beta1)

### `dialogflow.projects.agent.environments.users.sessions.entityTypes.delete`

- Versions: v2, v2beta1
- `DELETE https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleProtobufEmpty`

### `dialogflow.projects.agent.environments.users.sessions.entityTypes.get`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleCloudDialogflowV2SessionEntityType` (v2), `GoogleCloudDialogflowV2beta1SessionEntityType` (v2beta1)

### `dialogflow.projects.agent.environments.users.sessions.entityTypes.list`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+parent}/entityTypes`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleCloudDialogflowV2ListSessionEntityTypesResponse` (v2), `GoogleCloudDialogflowV2beta1ListSessionEntityTypesResponse` (v2beta1)

### `dialogflow.projects.agent.environments.users.sessions.entityTypes.patch`

- Versions: v2, v2beta1
- `PATCH https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2SessionEntityType` (v2), `GoogleCloudDialogflowV2beta1SessionEntityType` (v2beta1); Response: `GoogleCloudDialogflowV2SessionEntityType` (v2), `GoogleCloudDialogflowV2beta1SessionEntityType` (v2beta1)

### `dialogflow.projects.agent.export`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/agent:export`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2ExportAgentRequest` (v2), `GoogleCloudDialogflowV2beta1ExportAgentRequest` (v2beta1); Response: `GoogleLongrunningOperation`

### `dialogflow.projects.agent.getFulfillment`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleCloudDialogflowV2Fulfillment` (v2), `GoogleCloudDialogflowV2beta1Fulfillment` (v2beta1)

### `dialogflow.projects.agent.getValidationResult`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+parent}/agent/validationResult`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleCloudDialogflowV2ValidationResult` (v2), `GoogleCloudDialogflowV2beta1ValidationResult` (v2beta1)

### `dialogflow.projects.agent.import`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/agent:import`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2ImportAgentRequest` (v2), `GoogleCloudDialogflowV2beta1ImportAgentRequest` (v2beta1); Response: `GoogleLongrunningOperation`

### `dialogflow.projects.agent.intents.batchDelete`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/intents:batchDelete`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2BatchDeleteIntentsRequest` (v2), `GoogleCloudDialogflowV2beta1BatchDeleteIntentsRequest` (v2beta1); Response: `GoogleLongrunningOperation`

### `dialogflow.projects.agent.intents.batchUpdate`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/intents:batchUpdate`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2BatchUpdateIntentsRequest` (v2), `GoogleCloudDialogflowV2beta1BatchUpdateIntentsRequest` (v2beta1); Response: `GoogleLongrunningOperation`

### `dialogflow.projects.agent.intents.create`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/intents`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2Intent` (v2), `GoogleCloudDialogflowV2beta1Intent` (v2beta1); Response: `GoogleCloudDialogflowV2Intent` (v2), `GoogleCloudDialogflowV2beta1Intent` (v2beta1)
- Request body fields that not every version has (Discovery documents): `mlEnabled` (v2beta1 only). Send only the fields of the version you call.

### `dialogflow.projects.agent.intents.delete`

- Versions: v2, v2beta1
- `DELETE https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleProtobufEmpty`

### `dialogflow.projects.agent.intents.get`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleCloudDialogflowV2Intent` (v2), `GoogleCloudDialogflowV2beta1Intent` (v2beta1)

### `dialogflow.projects.agent.intents.list`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+parent}/intents`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleCloudDialogflowV2ListIntentsResponse` (v2), `GoogleCloudDialogflowV2beta1ListIntentsResponse` (v2beta1)

### `dialogflow.projects.agent.intents.patch`

- Versions: v2, v2beta1
- `PATCH https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2Intent` (v2), `GoogleCloudDialogflowV2beta1Intent` (v2beta1); Response: `GoogleCloudDialogflowV2Intent` (v2), `GoogleCloudDialogflowV2beta1Intent` (v2beta1)
- Request body fields that not every version has (Discovery documents): `mlEnabled` (v2beta1 only). Send only the fields of the version you call.

### `dialogflow.projects.agent.knowledgeBases.create`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/knowledgeBases`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2KnowledgeBase` (v2), `GoogleCloudDialogflowV2beta1KnowledgeBase` (v2beta1); Response: `GoogleCloudDialogflowV2KnowledgeBase` (v2), `GoogleCloudDialogflowV2beta1KnowledgeBase` (v2beta1)

### `dialogflow.projects.agent.knowledgeBases.delete`

- Versions: v2, v2beta1
- `DELETE https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleProtobufEmpty`

### `dialogflow.projects.agent.knowledgeBases.documents.create`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/documents`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2Document` (v2), `GoogleCloudDialogflowV2beta1Document` (v2beta1); Response: `GoogleLongrunningOperation`
- Request body fields that not every version has (Discovery documents): `content` (v2beta1 only). Send only the fields of the version you call.

### `dialogflow.projects.agent.knowledgeBases.documents.delete`

- Versions: v2, v2beta1
- `DELETE https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleLongrunningOperation`

### `dialogflow.projects.agent.knowledgeBases.documents.get`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleCloudDialogflowV2Document` (v2), `GoogleCloudDialogflowV2beta1Document` (v2beta1)

### `dialogflow.projects.agent.knowledgeBases.documents.list`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+parent}/documents`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleCloudDialogflowV2ListDocumentsResponse` (v2), `GoogleCloudDialogflowV2beta1ListDocumentsResponse` (v2beta1)

### `dialogflow.projects.agent.knowledgeBases.documents.patch`

- Versions: v2, v2beta1
- `PATCH https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2Document` (v2), `GoogleCloudDialogflowV2beta1Document` (v2beta1); Response: `GoogleLongrunningOperation`
- Request body fields that not every version has (Discovery documents): `content` (v2beta1 only). Send only the fields of the version you call.

### `dialogflow.projects.agent.knowledgeBases.documents.reload`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+name}:reload`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2ReloadDocumentRequest` (v2), `GoogleCloudDialogflowV2beta1ReloadDocumentRequest` (v2beta1); Response: `GoogleLongrunningOperation`
- Request body fields that not every version has (Discovery documents): `contentUri`, `smartMessagingPartialUpdate` (v2 only); `gcsSource` (v2beta1 only). Send only the fields of the version you call.

### `dialogflow.projects.agent.knowledgeBases.get`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleCloudDialogflowV2KnowledgeBase` (v2), `GoogleCloudDialogflowV2beta1KnowledgeBase` (v2beta1)

### `dialogflow.projects.agent.knowledgeBases.list`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+parent}/knowledgeBases`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleCloudDialogflowV2ListKnowledgeBasesResponse` (v2), `GoogleCloudDialogflowV2beta1ListKnowledgeBasesResponse` (v2beta1)

### `dialogflow.projects.agent.knowledgeBases.patch`

- Versions: v2, v2beta1
- `PATCH https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2KnowledgeBase` (v2), `GoogleCloudDialogflowV2beta1KnowledgeBase` (v2beta1); Response: `GoogleCloudDialogflowV2KnowledgeBase` (v2), `GoogleCloudDialogflowV2beta1KnowledgeBase` (v2beta1)

### `dialogflow.projects.agent.restore`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/agent:restore`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2RestoreAgentRequest` (v2), `GoogleCloudDialogflowV2beta1RestoreAgentRequest` (v2beta1); Response: `GoogleLongrunningOperation`

### `dialogflow.projects.agent.search`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+parent}/agent:search`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleCloudDialogflowV2SearchAgentsResponse` (v2), `GoogleCloudDialogflowV2beta1SearchAgentsResponse` (v2beta1)

### `dialogflow.projects.agent.sessions.contexts.create`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/contexts`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2Context` (v2), `GoogleCloudDialogflowV2beta1Context` (v2beta1); Response: `GoogleCloudDialogflowV2Context` (v2), `GoogleCloudDialogflowV2beta1Context` (v2beta1)

### `dialogflow.projects.agent.sessions.contexts.delete`

- Versions: v2, v2beta1
- `DELETE https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleProtobufEmpty`

### `dialogflow.projects.agent.sessions.contexts.get`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleCloudDialogflowV2Context` (v2), `GoogleCloudDialogflowV2beta1Context` (v2beta1)

### `dialogflow.projects.agent.sessions.contexts.list`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+parent}/contexts`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleCloudDialogflowV2ListContextsResponse` (v2), `GoogleCloudDialogflowV2beta1ListContextsResponse` (v2beta1)

### `dialogflow.projects.agent.sessions.contexts.patch`

- Versions: v2, v2beta1
- `PATCH https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2Context` (v2), `GoogleCloudDialogflowV2beta1Context` (v2beta1); Response: `GoogleCloudDialogflowV2Context` (v2), `GoogleCloudDialogflowV2beta1Context` (v2beta1)

### `dialogflow.projects.agent.sessions.deleteContexts`

- Versions: v2, v2beta1
- `DELETE https://dialogflow.googleapis.com/v2/{+parent}/contexts`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleProtobufEmpty`

### `dialogflow.projects.agent.sessions.detectIntent`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+session}:detectIntent`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2DetectIntentRequest` (v2), `GoogleCloudDialogflowV2beta1DetectIntentRequest` (v2beta1); Response: `GoogleCloudDialogflowV2DetectIntentResponse` (v2), `GoogleCloudDialogflowV2beta1DetectIntentResponse` (v2beta1)

### `dialogflow.projects.agent.sessions.entityTypes.create`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/entityTypes`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2SessionEntityType` (v2), `GoogleCloudDialogflowV2beta1SessionEntityType` (v2beta1); Response: `GoogleCloudDialogflowV2SessionEntityType` (v2), `GoogleCloudDialogflowV2beta1SessionEntityType` (v2beta1)

### `dialogflow.projects.agent.sessions.entityTypes.delete`

- Versions: v2, v2beta1
- `DELETE https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleProtobufEmpty`

### `dialogflow.projects.agent.sessions.entityTypes.get`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleCloudDialogflowV2SessionEntityType` (v2), `GoogleCloudDialogflowV2beta1SessionEntityType` (v2beta1)

### `dialogflow.projects.agent.sessions.entityTypes.list`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+parent}/entityTypes`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleCloudDialogflowV2ListSessionEntityTypesResponse` (v2), `GoogleCloudDialogflowV2beta1ListSessionEntityTypesResponse` (v2beta1)

### `dialogflow.projects.agent.sessions.entityTypes.patch`

- Versions: v2, v2beta1
- `PATCH https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2SessionEntityType` (v2), `GoogleCloudDialogflowV2beta1SessionEntityType` (v2beta1); Response: `GoogleCloudDialogflowV2SessionEntityType` (v2), `GoogleCloudDialogflowV2beta1SessionEntityType` (v2beta1)

### `dialogflow.projects.agent.train`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/agent:train`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2TrainAgentRequest` (v2), `GoogleCloudDialogflowV2beta1TrainAgentRequest` (v2beta1); Response: `GoogleLongrunningOperation`

### `dialogflow.projects.agent.updateFulfillment`

- Versions: v2, v2beta1
- `PATCH https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2Fulfillment` (v2), `GoogleCloudDialogflowV2beta1Fulfillment` (v2beta1); Response: `GoogleCloudDialogflowV2Fulfillment` (v2), `GoogleCloudDialogflowV2beta1Fulfillment` (v2beta1)

### `dialogflow.projects.agent.versions.create`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/versions`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2Version` (v2), `GoogleCloudDialogflowV2beta1Version` (v2beta1); Response: `GoogleCloudDialogflowV2Version` (v2), `GoogleCloudDialogflowV2beta1Version` (v2beta1)

### `dialogflow.projects.agent.versions.delete`

- Versions: v2, v2beta1
- `DELETE https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleProtobufEmpty`

### `dialogflow.projects.agent.versions.get`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleCloudDialogflowV2Version` (v2), `GoogleCloudDialogflowV2beta1Version` (v2beta1)

### `dialogflow.projects.agent.versions.list`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+parent}/versions`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleCloudDialogflowV2ListVersionsResponse` (v2), `GoogleCloudDialogflowV2beta1ListVersionsResponse` (v2beta1)

### `dialogflow.projects.agent.versions.patch`

- Versions: v2, v2beta1
- `PATCH https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2Version` (v2), `GoogleCloudDialogflowV2beta1Version` (v2beta1); Response: `GoogleCloudDialogflowV2Version` (v2), `GoogleCloudDialogflowV2beta1Version` (v2beta1)

### `dialogflow.projects.answerRecords.get`

- Versions: v2beta1
- `GET https://dialogflow.googleapis.com/v2beta1/{+name}`
-
- Deprecated: `deprecated: true` in the Discovery document
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleCloudDialogflowV2beta1AnswerRecord`

### `dialogflow.projects.answerRecords.list`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+parent}/answerRecords`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleCloudDialogflowV2ListAnswerRecordsResponse` (v2), `GoogleCloudDialogflowV2beta1ListAnswerRecordsResponse` (v2beta1)

### `dialogflow.projects.answerRecords.patch`

- Versions: v2, v2beta1
- `PATCH https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2AnswerRecord` (v2), `GoogleCloudDialogflowV2beta1AnswerRecord` (v2beta1); Response: `GoogleCloudDialogflowV2AnswerRecord` (v2), `GoogleCloudDialogflowV2beta1AnswerRecord` (v2beta1)

### `dialogflow.projects.conversationDatasets.get`

- Versions: v2
- `GET https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleCloudDialogflowV2ConversationDataset`

### `dialogflow.projects.conversationDatasets.importConversationData`

- Versions: v2
- `POST https://dialogflow.googleapis.com/v2/{+name}:importConversationData`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2ImportConversationDataRequest`; Response: `GoogleLongrunningOperation`

### `dialogflow.projects.conversationDatasets.list`

- Versions: v2
- `GET https://dialogflow.googleapis.com/v2/{+parent}/conversationDatasets`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleCloudDialogflowV2ListConversationDatasetsResponse`

### `dialogflow.projects.conversationModels.create`

- Versions: v2
- `POST https://dialogflow.googleapis.com/v2/{+parent}/conversationModels`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2ConversationModel`; Response: `GoogleLongrunningOperation`

### `dialogflow.projects.conversationModels.delete`

- Versions: v2
- `DELETE https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleLongrunningOperation`

### `dialogflow.projects.conversationModels.deploy`

- Versions: v2
- `POST https://dialogflow.googleapis.com/v2/{+name}:deploy`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2DeployConversationModelRequest`; Response: `GoogleLongrunningOperation`

### `dialogflow.projects.conversationModels.evaluations.get`

- Versions: v2
- `GET https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleCloudDialogflowV2ConversationModelEvaluation`

### `dialogflow.projects.conversationModels.evaluations.list`

- Versions: v2
- `GET https://dialogflow.googleapis.com/v2/{+parent}/evaluations`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleCloudDialogflowV2ListConversationModelEvaluationsResponse`

### `dialogflow.projects.conversationModels.get`

- Versions: v2
- `GET https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleCloudDialogflowV2ConversationModel`

### `dialogflow.projects.conversationModels.list`

- Versions: v2
- `GET https://dialogflow.googleapis.com/v2/{+parent}/conversationModels`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleCloudDialogflowV2ListConversationModelsResponse`

### `dialogflow.projects.conversationModels.undeploy`

- Versions: v2
- `POST https://dialogflow.googleapis.com/v2/{+name}:undeploy`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2UndeployConversationModelRequest`; Response: `GoogleLongrunningOperation`

### `dialogflow.projects.conversationProfiles.clearSuggestionFeatureConfig`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+conversationProfile}:clearSuggestionFeatureConfig`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2ClearSuggestionFeatureConfigRequest` (v2), `GoogleCloudDialogflowV2beta1ClearSuggestionFeatureConfigRequest` (v2beta1); Response: `GoogleLongrunningOperation`

### `dialogflow.projects.conversationProfiles.create`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/conversationProfiles`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2ConversationProfile` (v2), `GoogleCloudDialogflowV2beta1ConversationProfile` (v2beta1); Response: `GoogleCloudDialogflowV2ConversationProfile` (v2), `GoogleCloudDialogflowV2beta1ConversationProfile` (v2beta1)
- Request body fields that not every version has (Discovery documents): `useBidiStreaming` (v2beta1 only). Send only the fields of the version you call.

### `dialogflow.projects.conversationProfiles.delete`

- Versions: v2, v2beta1
- `DELETE https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleProtobufEmpty`

### `dialogflow.projects.conversationProfiles.get`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleCloudDialogflowV2ConversationProfile` (v2), `GoogleCloudDialogflowV2beta1ConversationProfile` (v2beta1)

### `dialogflow.projects.conversationProfiles.list`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+parent}/conversationProfiles`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleCloudDialogflowV2ListConversationProfilesResponse` (v2), `GoogleCloudDialogflowV2beta1ListConversationProfilesResponse` (v2beta1)

### `dialogflow.projects.conversationProfiles.patch`

- Versions: v2, v2beta1
- `PATCH https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2ConversationProfile` (v2), `GoogleCloudDialogflowV2beta1ConversationProfile` (v2beta1); Response: `GoogleCloudDialogflowV2ConversationProfile` (v2), `GoogleCloudDialogflowV2beta1ConversationProfile` (v2beta1)
- Request body fields that not every version has (Discovery documents): `useBidiStreaming` (v2beta1 only). Send only the fields of the version you call.

### `dialogflow.projects.conversationProfiles.setSuggestionFeatureConfig`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+conversationProfile}:setSuggestionFeatureConfig`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2SetSuggestionFeatureConfigRequest` (v2), `GoogleCloudDialogflowV2beta1SetSuggestionFeatureConfigRequest` (v2beta1); Response: `GoogleLongrunningOperation`

### `dialogflow.projects.conversations.complete`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+name}:complete`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2CompleteConversationRequest` (v2), `GoogleCloudDialogflowV2beta1CompleteConversationRequest` (v2beta1); Response: `GoogleCloudDialogflowV2Conversation` (v2), `GoogleCloudDialogflowV2beta1Conversation` (v2beta1)

### `dialogflow.projects.conversations.create`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/conversations`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2Conversation` (v2), `GoogleCloudDialogflowV2beta1Conversation` (v2beta1); Response: `GoogleCloudDialogflowV2Conversation` (v2), `GoogleCloudDialogflowV2beta1Conversation` (v2beta1)

### `dialogflow.projects.conversations.get`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleCloudDialogflowV2Conversation` (v2), `GoogleCloudDialogflowV2beta1Conversation` (v2beta1)

### `dialogflow.projects.conversations.list`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+parent}/conversations`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleCloudDialogflowV2ListConversationsResponse` (v2), `GoogleCloudDialogflowV2beta1ListConversationsResponse` (v2beta1)

### `dialogflow.projects.conversations.messages.batchCreate`

- Versions: v2beta1
- `POST https://dialogflow.googleapis.com/v2beta1/{+parent}/messages:batchCreate`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2beta1BatchCreateMessagesRequest`; Response: `GoogleCloudDialogflowV2beta1BatchCreateMessagesResponse`

### `dialogflow.projects.conversations.messages.list`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+parent}/messages`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleCloudDialogflowV2ListMessagesResponse` (v2), `GoogleCloudDialogflowV2beta1ListMessagesResponse` (v2beta1)

### `dialogflow.projects.conversations.participants.analyzeContent`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+participant}:analyzeContent`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2AnalyzeContentRequest` (v2), `GoogleCloudDialogflowV2beta1AnalyzeContentRequest` (v2beta1); Response: `GoogleCloudDialogflowV2AnalyzeContentResponse` (v2), `GoogleCloudDialogflowV2beta1AnalyzeContentResponse` (v2beta1)
- Request body fields that not every version has (Discovery documents): `cxCurrentPage`, `intentInput`, `messageSendTime` (v2beta1 only). Send only the fields of the version you call.

### `dialogflow.projects.conversations.participants.create`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/participants`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2Participant` (v2), `GoogleCloudDialogflowV2beta1Participant` (v2beta1); Response: `GoogleCloudDialogflowV2Participant` (v2), `GoogleCloudDialogflowV2beta1Participant` (v2beta1)
- Request body fields that not every version has (Discovery documents): `sipRecordingMediaLabel` (v2 only). Send only the fields of the version you call.

### `dialogflow.projects.conversations.participants.get`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleCloudDialogflowV2Participant` (v2), `GoogleCloudDialogflowV2beta1Participant` (v2beta1)

### `dialogflow.projects.conversations.participants.list`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+parent}/participants`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleCloudDialogflowV2ListParticipantsResponse` (v2), `GoogleCloudDialogflowV2beta1ListParticipantsResponse` (v2beta1)

### `dialogflow.projects.conversations.participants.patch`

- Versions: v2, v2beta1
- `PATCH https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2Participant` (v2), `GoogleCloudDialogflowV2beta1Participant` (v2beta1); Response: `GoogleCloudDialogflowV2Participant` (v2), `GoogleCloudDialogflowV2beta1Participant` (v2beta1)
- Request body fields that not every version has (Discovery documents): `sipRecordingMediaLabel` (v2 only). Send only the fields of the version you call.

### `dialogflow.projects.conversations.participants.suggestions.compile`

- Versions: v2beta1
- `POST https://dialogflow.googleapis.com/v2beta1/{+parent}/suggestions:compile`
-
- Deprecated: `deprecated: true` in the Discovery document
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2beta1CompileSuggestionRequest`; Response: `GoogleCloudDialogflowV2beta1CompileSuggestionResponse`

### `dialogflow.projects.conversations.participants.suggestions.list`

- Versions: v2beta1
- `GET https://dialogflow.googleapis.com/v2beta1/{+parent}/suggestions`
-
- Deprecated: `deprecated: true` in the Discovery document
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleCloudDialogflowV2beta1ListSuggestionsResponse`

### `dialogflow.projects.conversations.participants.suggestions.suggestArticles`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/suggestions:suggestArticles`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2SuggestArticlesRequest` (v2), `GoogleCloudDialogflowV2beta1SuggestArticlesRequest` (v2beta1); Response: `GoogleCloudDialogflowV2SuggestArticlesResponse` (v2), `GoogleCloudDialogflowV2beta1SuggestArticlesResponse` (v2beta1)

### `dialogflow.projects.conversations.participants.suggestions.suggestFaqAnswers`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/suggestions:suggestFaqAnswers`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2SuggestFaqAnswersRequest` (v2), `GoogleCloudDialogflowV2beta1SuggestFaqAnswersRequest` (v2beta1); Response: `GoogleCloudDialogflowV2SuggestFaqAnswersResponse` (v2), `GoogleCloudDialogflowV2beta1SuggestFaqAnswersResponse` (v2beta1)

### `dialogflow.projects.conversations.participants.suggestions.suggestKnowledgeAssist`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/suggestions:suggestKnowledgeAssist`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2SuggestKnowledgeAssistRequest` (v2), `GoogleCloudDialogflowV2beta1SuggestKnowledgeAssistRequest` (v2beta1); Response: `GoogleCloudDialogflowV2SuggestKnowledgeAssistResponse` (v2), `GoogleCloudDialogflowV2beta1SuggestKnowledgeAssistResponse` (v2beta1)

### `dialogflow.projects.conversations.participants.suggestions.suggestSmartReplies`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/suggestions:suggestSmartReplies`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2SuggestSmartRepliesRequest` (v2), `GoogleCloudDialogflowV2beta1SuggestSmartRepliesRequest` (v2beta1); Response: `GoogleCloudDialogflowV2SuggestSmartRepliesResponse` (v2), `GoogleCloudDialogflowV2beta1SuggestSmartRepliesResponse` (v2beta1)

### `dialogflow.projects.conversations.suggestions.generate`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+conversation}/suggestions:generate`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2GenerateSuggestionsRequest` (v2), `GoogleCloudDialogflowV2beta1GenerateSuggestionsRequest` (v2beta1); Response: `GoogleCloudDialogflowV2GenerateSuggestionsResponse` (v2), `GoogleCloudDialogflowV2beta1GenerateSuggestionsResponse` (v2beta1)

### `dialogflow.projects.conversations.suggestions.searchKnowledge`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+conversation}/suggestions:searchKnowledge`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2SearchKnowledgeRequest` (v2), `GoogleCloudDialogflowV2beta1SearchKnowledgeRequest` (v2beta1); Response: `GoogleCloudDialogflowV2SearchKnowledgeResponse` (v2), `GoogleCloudDialogflowV2beta1SearchKnowledgeResponse` (v2beta1)

### `dialogflow.projects.conversations.suggestions.suggestConversationSummary`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+conversation}/suggestions:suggestConversationSummary`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2SuggestConversationSummaryRequest` (v2), `GoogleCloudDialogflowV2beta1SuggestConversationSummaryRequest` (v2beta1); Response: `GoogleCloudDialogflowV2SuggestConversationSummaryResponse` (v2), `GoogleCloudDialogflowV2beta1SuggestConversationSummaryResponse` (v2beta1)

### `dialogflow.projects.deleteAgent`

- Versions: v2, v2beta1
- `DELETE https://dialogflow.googleapis.com/v2/{+parent}/agent`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleProtobufEmpty`

### `dialogflow.projects.generators.create`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/generators`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2Generator` (v2), `GoogleCloudDialogflowV2beta1Generator` (v2beta1); Response: `GoogleCloudDialogflowV2Generator` (v2), `GoogleCloudDialogflowV2beta1Generator` (v2beta1)

### `dialogflow.projects.generators.list`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+parent}/generators`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleCloudDialogflowV2ListGeneratorsResponse` (v2), `GoogleCloudDialogflowV2beta1ListGeneratorsResponse` (v2beta1)

### `dialogflow.projects.getAgent`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+parent}/agent`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleCloudDialogflowV2Agent` (v2), `GoogleCloudDialogflowV2beta1Agent` (v2beta1)

### `dialogflow.projects.knowledgeBases.create`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/knowledgeBases`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2KnowledgeBase` (v2), `GoogleCloudDialogflowV2beta1KnowledgeBase` (v2beta1); Response: `GoogleCloudDialogflowV2KnowledgeBase` (v2), `GoogleCloudDialogflowV2beta1KnowledgeBase` (v2beta1)

### `dialogflow.projects.knowledgeBases.delete`

- Versions: v2, v2beta1
- `DELETE https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleProtobufEmpty`

### `dialogflow.projects.knowledgeBases.documents.create`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/documents`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2Document` (v2), `GoogleCloudDialogflowV2beta1Document` (v2beta1); Response: `GoogleLongrunningOperation`
- Request body fields that not every version has (Discovery documents): `content` (v2beta1 only). Send only the fields of the version you call.

### `dialogflow.projects.knowledgeBases.documents.delete`

- Versions: v2, v2beta1
- `DELETE https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleLongrunningOperation`

### `dialogflow.projects.knowledgeBases.documents.export`

- Versions: v2
- `POST https://dialogflow.googleapis.com/v2/{+name}:export`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2ExportDocumentRequest`; Response: `GoogleLongrunningOperation`

### `dialogflow.projects.knowledgeBases.documents.get`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleCloudDialogflowV2Document` (v2), `GoogleCloudDialogflowV2beta1Document` (v2beta1)

### `dialogflow.projects.knowledgeBases.documents.import`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/documents:import`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2ImportDocumentsRequest` (v2), `GoogleCloudDialogflowV2beta1ImportDocumentsRequest` (v2beta1); Response: `GoogleLongrunningOperation`

### `dialogflow.projects.knowledgeBases.documents.list`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+parent}/documents`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleCloudDialogflowV2ListDocumentsResponse` (v2), `GoogleCloudDialogflowV2beta1ListDocumentsResponse` (v2beta1)

### `dialogflow.projects.knowledgeBases.documents.patch`

- Versions: v2, v2beta1
- `PATCH https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2Document` (v2), `GoogleCloudDialogflowV2beta1Document` (v2beta1); Response: `GoogleLongrunningOperation`
- Request body fields that not every version has (Discovery documents): `content` (v2beta1 only). Send only the fields of the version you call.

### Example request

Generated from the Discovery entry of `dialogflow.projects.agent.entityTypes.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v2/projects/PROJECT/agent/entityTypes/ENTITY_TYPE HTTP/1.1
Host: dialogflow.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `dialogflow.projects.agent.entityTypes.batchDelete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent`. |

### `dialogflow.projects.agent.entityTypes.batchUpdate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent`. |

### `dialogflow.projects.agent.entityTypes.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent`. |
| `languageCode` | query | string | no | — |

### `dialogflow.projects.agent.entityTypes.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent/entityTypes/{entityTypesId}`. |

### `dialogflow.projects.agent.entityTypes.entities.batchCreate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent/entityTypes/{entityTypesId}`. |

### `dialogflow.projects.agent.entityTypes.entities.batchDelete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent/entityTypes/{entityTypesId}`. |

### `dialogflow.projects.agent.entityTypes.entities.batchUpdate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent/entityTypes/{entityTypesId}`. |

### `dialogflow.projects.agent.entityTypes.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent/entityTypes/{entityTypesId}`. |
| `languageCode` | query | string | no | — |

### `dialogflow.projects.agent.entityTypes.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent`. |
| `languageCode` | query | string | no | — |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowV2ListEntityTypesResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.agent.entityTypes.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent/entityTypes/{entityTypesId}`. |
| `languageCode` | query | string | no | — |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `dialogflow.projects.agent.environments.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent`. |
| `environmentId` | query | string | no | — |

### `dialogflow.projects.agent.environments.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent/environments/{environmentsId}`. |

### `dialogflow.projects.agent.environments.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent/environments/{environmentsId}`. |

### `dialogflow.projects.agent.environments.getHistory` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent/environments/{environmentsId}`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowV2EnvironmentHistory`); pass its value as `pageToken`. |

### `dialogflow.projects.agent.environments.intents.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent/environments/{environmentsId}`. |
| `intentView` | query | string enum | no | — Values: `INTENT_VIEW_UNSPECIFIED`, `INTENT_VIEW_FULL`. |
| `languageCode` | query | string | no | — |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowV2ListIntentsResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.agent.environments.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowV2ListEnvironmentsResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.agent.environments.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent/environments/{environmentsId}`. |
| `allowLoadToDraftAndDiscardChanges` | query | boolean | no | — |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `dialogflow.projects.agent.environments.users.sessions.contexts.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent/environments/{environmentsId}/users/{usersId}/sessions/{sessionsId}`. |

### `dialogflow.projects.agent.environments.users.sessions.contexts.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent/environments/{environmentsId}/users/{usersId}/sessions/{sessionsId}/contexts/{contextsId}`. |

### `dialogflow.projects.agent.environments.users.sessions.contexts.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent/environments/{environmentsId}/users/{usersId}/sessions/{sessionsId}/contexts/{contextsId}`. |

### `dialogflow.projects.agent.environments.users.sessions.contexts.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent/environments/{environmentsId}/users/{usersId}/sessions/{sessionsId}`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowV2ListContextsResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.agent.environments.users.sessions.contexts.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent/environments/{environmentsId}/users/{usersId}/sessions/{sessionsId}/contexts/{contextsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `dialogflow.projects.agent.environments.users.sessions.deleteContexts` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent/environments/{environmentsId}/users/{usersId}/sessions/{sessionsId}`. |

### `dialogflow.projects.agent.environments.users.sessions.detectIntent` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `session` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent/environments/{environmentsId}/users/{usersId}/sessions/{sessionsId}`. |

### `dialogflow.projects.agent.environments.users.sessions.entityTypes.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent/environments/{environmentsId}/users/{usersId}/sessions/{sessionsId}`. |

### `dialogflow.projects.agent.environments.users.sessions.entityTypes.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent/environments/{environmentsId}/users/{usersId}/sessions/{sessionsId}/entityTypes/{entityTypesId}`. |

### `dialogflow.projects.agent.environments.users.sessions.entityTypes.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent/environments/{environmentsId}/users/{usersId}/sessions/{sessionsId}/entityTypes/{entityTypesId}`. |

### `dialogflow.projects.agent.environments.users.sessions.entityTypes.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent/environments/{environmentsId}/users/{usersId}/sessions/{sessionsId}`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowV2ListSessionEntityTypesResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.agent.environments.users.sessions.entityTypes.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent/environments/{environmentsId}/users/{usersId}/sessions/{sessionsId}/entityTypes/{entityTypesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `dialogflow.projects.agent.export` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}`. |

### `dialogflow.projects.agent.getFulfillment` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent/fulfillment`. |

### `dialogflow.projects.agent.getValidationResult` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `languageCode` | query | string | no | — |

### `dialogflow.projects.agent.import` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}`. |

### `dialogflow.projects.agent.intents.batchDelete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent`. |

### `dialogflow.projects.agent.intents.batchUpdate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent`. |

### `dialogflow.projects.agent.intents.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent`. |
| `intentView` | query | string enum | no | — Values: `INTENT_VIEW_UNSPECIFIED`, `INTENT_VIEW_FULL`. |
| `languageCode` | query | string | no | — |

### `dialogflow.projects.agent.intents.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent/intents/{intentsId}`. |

### `dialogflow.projects.agent.intents.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent/intents/{intentsId}`. |
| `intentView` | query | string enum | no | — Values: `INTENT_VIEW_UNSPECIFIED`, `INTENT_VIEW_FULL`. |
| `languageCode` | query | string | no | — |

### `dialogflow.projects.agent.intents.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent`. |
| `intentView` | query | string enum | no | — Values: `INTENT_VIEW_UNSPECIFIED`, `INTENT_VIEW_FULL`. |
| `languageCode` | query | string | no | — |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowV2ListIntentsResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.agent.intents.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent/intents/{intentsId}`. |
| `intentView` | query | string enum | no | — Values: `INTENT_VIEW_UNSPECIFIED`, `INTENT_VIEW_FULL`. |
| `languageCode` | query | string | no | — |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `dialogflow.projects.agent.knowledgeBases.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent`. |

### `dialogflow.projects.agent.knowledgeBases.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent/knowledgeBases/{knowledgeBasesId}`. |
| `force` | query | boolean | no | — |

### `dialogflow.projects.agent.knowledgeBases.documents.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent/knowledgeBases/{knowledgeBasesId}`. |

### `dialogflow.projects.agent.knowledgeBases.documents.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent/knowledgeBases/{knowledgeBasesId}/documents/{documentsId}`. |

### `dialogflow.projects.agent.knowledgeBases.documents.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent/knowledgeBases/{knowledgeBasesId}/documents/{documentsId}`. |

### `dialogflow.projects.agent.knowledgeBases.documents.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent/knowledgeBases/{knowledgeBasesId}`. |
| `filter` | query | string | no | — |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowV2ListDocumentsResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.agent.knowledgeBases.documents.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent/knowledgeBases/{knowledgeBasesId}/documents/{documentsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `dialogflow.projects.agent.knowledgeBases.documents.reload` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent/knowledgeBases/{knowledgeBasesId}/documents/{documentsId}`. |

### `dialogflow.projects.agent.knowledgeBases.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent/knowledgeBases/{knowledgeBasesId}`. |

### `dialogflow.projects.agent.knowledgeBases.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent`. |
| `filter` | query | string | no | — |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowV2ListKnowledgeBasesResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.agent.knowledgeBases.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent/knowledgeBases/{knowledgeBasesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `dialogflow.projects.agent.restore` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}`. |

### `dialogflow.projects.agent.search` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowV2SearchAgentsResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.agent.sessions.contexts.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent/sessions/{sessionsId}`. |

### `dialogflow.projects.agent.sessions.contexts.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent/sessions/{sessionsId}/contexts/{contextsId}`. |

### `dialogflow.projects.agent.sessions.contexts.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent/sessions/{sessionsId}/contexts/{contextsId}`. |

### `dialogflow.projects.agent.sessions.contexts.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent/sessions/{sessionsId}`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowV2ListContextsResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.agent.sessions.contexts.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent/sessions/{sessionsId}/contexts/{contextsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `dialogflow.projects.agent.sessions.deleteContexts` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent/sessions/{sessionsId}`. |

### `dialogflow.projects.agent.sessions.detectIntent` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `session` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent/sessions/{sessionsId}`. |

### `dialogflow.projects.agent.sessions.entityTypes.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent/sessions/{sessionsId}`. |

### `dialogflow.projects.agent.sessions.entityTypes.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent/sessions/{sessionsId}/entityTypes/{entityTypesId}`. |

### `dialogflow.projects.agent.sessions.entityTypes.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent/sessions/{sessionsId}/entityTypes/{entityTypesId}`. |

### `dialogflow.projects.agent.sessions.entityTypes.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent/sessions/{sessionsId}`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowV2ListSessionEntityTypesResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.agent.sessions.entityTypes.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent/sessions/{sessionsId}/entityTypes/{entityTypesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `dialogflow.projects.agent.train` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}`. |

### `dialogflow.projects.agent.updateFulfillment` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent/fulfillment`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `dialogflow.projects.agent.versions.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent`. |

### `dialogflow.projects.agent.versions.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent/versions/{versionsId}`. |

### `dialogflow.projects.agent.versions.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent/versions/{versionsId}`. |

### `dialogflow.projects.agent.versions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowV2ListVersionsResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.agent.versions.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/agent/versions/{versionsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `dialogflow.projects.answerRecords.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/answerRecords/{answerRecordsId}`. |

### `dialogflow.projects.answerRecords.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `filter` | query | string | no | — |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowV2ListAnswerRecordsResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.answerRecords.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/answerRecords/{answerRecordsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `dialogflow.projects.conversationDatasets.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/conversationDatasets/{conversationDatasetsId}`. |

### `dialogflow.projects.conversationDatasets.importConversationData` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/conversationDatasets/{conversationDatasetsId}`. |

### `dialogflow.projects.conversationDatasets.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowV2ListConversationDatasetsResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.conversationModels.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}`. |

### `dialogflow.projects.conversationModels.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/conversationModels/{conversationModelsId}`. |

### `dialogflow.projects.conversationModels.deploy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/conversationModels/{conversationModelsId}`. |

### `dialogflow.projects.conversationModels.evaluations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/conversationModels/{conversationModelsId}/evaluations/{evaluationsId}`. |

### `dialogflow.projects.conversationModels.evaluations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/conversationModels/{conversationModelsId}`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowV2ListConversationModelEvaluationsResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.conversationModels.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/conversationModels/{conversationModelsId}`. |

### `dialogflow.projects.conversationModels.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowV2ListConversationModelsResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.conversationModels.undeploy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/conversationModels/{conversationModelsId}`. |

### `dialogflow.projects.conversationProfiles.clearSuggestionFeatureConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `conversationProfile` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/conversationProfiles/{conversationProfilesId}`. |

### `dialogflow.projects.conversationProfiles.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}`. |

### `dialogflow.projects.conversationProfiles.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/conversationProfiles/{conversationProfilesId}`. |

### `dialogflow.projects.conversationProfiles.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/conversationProfiles/{conversationProfilesId}`. |

### `dialogflow.projects.conversationProfiles.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowV2ListConversationProfilesResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.conversationProfiles.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/conversationProfiles/{conversationProfilesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `dialogflow.projects.conversationProfiles.setSuggestionFeatureConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `conversationProfile` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/conversationProfiles/{conversationProfilesId}`. |

### `dialogflow.projects.conversations.complete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/conversations/{conversationsId}`. |

### `dialogflow.projects.conversations.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `conversationId` | query | string | no | — |

### `dialogflow.projects.conversations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/conversations/{conversationsId}`. |

### `dialogflow.projects.conversations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `filter` | query | string | no | — |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowV2ListConversationsResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.conversations.messages.batchCreate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/conversations/{conversationsId}`. |

### `dialogflow.projects.conversations.messages.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/conversations/{conversationsId}`. |
| `filter` | query | string | no | — |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowV2ListMessagesResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.conversations.participants.analyzeContent` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `participant` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/conversations/{conversationsId}/participants/{participantsId}`. |

### `dialogflow.projects.conversations.participants.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/conversations/{conversationsId}`. |

### `dialogflow.projects.conversations.participants.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/conversations/{conversationsId}/participants/{participantsId}`. |

### `dialogflow.projects.conversations.participants.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/conversations/{conversationsId}`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowV2ListParticipantsResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.conversations.participants.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/conversations/{conversationsId}/participants/{participantsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `dialogflow.projects.conversations.participants.suggestions.compile` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/conversations/{conversationsId}/participants/{participantsId}`. |

### `dialogflow.projects.conversations.participants.suggestions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/conversations/{conversationsId}/participants/{participantsId}`. |
| `filter` | query | string | no | — |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowV2beta1ListSuggestionsResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.conversations.participants.suggestions.suggestArticles` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/conversations/{conversationsId}/participants/{participantsId}`. |

### `dialogflow.projects.conversations.participants.suggestions.suggestFaqAnswers` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/conversations/{conversationsId}/participants/{participantsId}`. |

### `dialogflow.projects.conversations.participants.suggestions.suggestKnowledgeAssist` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/conversations/{conversationsId}/participants/{participantsId}`. |

### `dialogflow.projects.conversations.participants.suggestions.suggestSmartReplies` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/conversations/{conversationsId}/participants/{participantsId}`. |

### `dialogflow.projects.conversations.suggestions.generate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `conversation` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/conversations/{conversationsId}`. |

### `dialogflow.projects.conversations.suggestions.searchKnowledge` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `conversation` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/conversations/{conversationsId}`. |

### `dialogflow.projects.conversations.suggestions.suggestConversationSummary` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `conversation` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/conversations/{conversationsId}`. |

### `dialogflow.projects.deleteAgent` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}`. |

### `dialogflow.projects.generators.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `generatorId` | query | string | no | — |

### `dialogflow.projects.generators.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowV2ListGeneratorsResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.getAgent` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}`. |

### `dialogflow.projects.knowledgeBases.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}`. |

### `dialogflow.projects.knowledgeBases.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/knowledgeBases/{knowledgeBasesId}`. |
| `force` | query | boolean | no | — |

### `dialogflow.projects.knowledgeBases.documents.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/knowledgeBases/{knowledgeBasesId}`. |

### `dialogflow.projects.knowledgeBases.documents.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/knowledgeBases/{knowledgeBasesId}/documents/{documentsId}`. |

### `dialogflow.projects.knowledgeBases.documents.export` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/knowledgeBases/{knowledgeBasesId}/documents/{documentsId}`. |

### `dialogflow.projects.knowledgeBases.documents.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/knowledgeBases/{knowledgeBasesId}/documents/{documentsId}`. |

### `dialogflow.projects.knowledgeBases.documents.import` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/knowledgeBases/{knowledgeBasesId}`. |

### `dialogflow.projects.knowledgeBases.documents.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/knowledgeBases/{knowledgeBasesId}`. |
| `filter` | query | string | no | — |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowV2ListDocumentsResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.knowledgeBases.documents.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/knowledgeBases/{knowledgeBasesId}/documents/{documentsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

## Notes

- Generated from the Discovery document(s) v3, v2, v3beta1, v2beta1 of `dialogflow` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/dialogflow.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v3 (revision 20261106) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/dialogflow.v3.json, v2 (revision 20261106) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/dialogflow.v2.json, v3beta1 (revision 20261106) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/dialogflow.v3beta1.json, v2beta1 (revision 20261106) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/dialogflow.v2beta1.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are defined in the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Deprecated methods (`deprecated: true` in Discovery): `dialogflow.projects.answerRecords.get`, `dialogflow.projects.conversations.participants.suggestions.compile`, `dialogflow.projects.conversations.participants.suggestions.list`. Avoid them in new code.
- Regional endpoints: the Discovery documents (`dialogflow` v3 revision 20261106, v2 revision 20261106, v3beta1 revision 20261106, v2beta1 revision 20261106) each list 1 endpoint of the form `https://dialogflow.LOCATION.rep.googleapis.com/` (Regional Endpoint), for LOCATION in `us`. The method URLs above use the global host `https://dialogflow.googleapis.com/`; to send a request through one of these endpoints, replace the host with the endpoint for the resource's location (for example `https://dialogflow.us.rep.googleapis.com/`) and keep the path.
- Source: https://dialogflow.googleapis.com/$discovery/rest?version=v3, https://dialogflow.googleapis.com/$discovery/rest?version=v2, https://dialogflow.googleapis.com/$discovery/rest?version=v3beta1, https://dialogflow.googleapis.com/$discovery/rest?version=v2beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
