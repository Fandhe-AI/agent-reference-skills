---
source:
  - https://dialogflow.googleapis.com/$discovery/rest?version=v3
  - https://dialogflow.googleapis.com/$discovery/rest?version=v2
  - https://dialogflow.googleapis.com/$discovery/rest?version=v3beta1
  - https://dialogflow.googleapis.com/$discovery/rest?version=v2beta1
---

# Dialogflow API REST API (dialogflow) (part 2/4)

## Signature / Usage

Base URL: `https://dialogflow.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v3). The URL and parameters shown for a method come from the first version on its `Versions` line, and a parameter or parameter enum value that not every listed version has is marked with its versions ("Only in ...", "Values only in some versions"; "No enum values in ..." means that the parameter lists no values in those versions); a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and the other parameter details of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `dialogflow.projects.knowledgeBases.documents.reload`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+name}:reload`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2ReloadDocumentRequest` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2reloaddocumentrequest), [`GoogleCloudDialogflowV2beta1ReloadDocumentRequest` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-8.md#googleclouddialogflowv2beta1reloaddocumentrequest); Response: `GoogleLongrunningOperation`
- Request body fields that not every version has (Discovery documents): `contentUri`, `smartMessagingPartialUpdate` (v2 only); `gcsSource` (v2beta1 only). Send only the fields of the version you call.

### `dialogflow.projects.knowledgeBases.get`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowV2KnowledgeBase` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2knowledgebase), [`GoogleCloudDialogflowV2beta1KnowledgeBase` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-8.md#googleclouddialogflowv2beta1knowledgebase)

### `dialogflow.projects.knowledgeBases.list`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+parent}/knowledgeBases`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowV2ListKnowledgeBasesResponse` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2listknowledgebasesresponse), [`GoogleCloudDialogflowV2beta1ListKnowledgeBasesResponse` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-8.md#googleclouddialogflowv2beta1listknowledgebasesresponse)

### `dialogflow.projects.knowledgeBases.patch`

- Versions: v2, v2beta1
- `PATCH https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2KnowledgeBase` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2knowledgebase), [`GoogleCloudDialogflowV2beta1KnowledgeBase` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-8.md#googleclouddialogflowv2beta1knowledgebase); Response: [`GoogleCloudDialogflowV2KnowledgeBase` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2knowledgebase), [`GoogleCloudDialogflowV2beta1KnowledgeBase` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-8.md#googleclouddialogflowv2beta1knowledgebase)

### `dialogflow.projects.locations.agent.entityTypes.batchDelete`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/entityTypes:batchDelete`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2BatchDeleteEntityTypesRequest` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2batchdeleteentitytypesrequest), [`GoogleCloudDialogflowV2beta1BatchDeleteEntityTypesRequest` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1batchdeleteentitytypesrequest); Response: `GoogleLongrunningOperation`

### `dialogflow.projects.locations.agent.entityTypes.batchUpdate`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/entityTypes:batchUpdate`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2BatchUpdateEntityTypesRequest` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2batchupdateentitytypesrequest), [`GoogleCloudDialogflowV2beta1BatchUpdateEntityTypesRequest` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1batchupdateentitytypesrequest); Response: `GoogleLongrunningOperation`

### `dialogflow.projects.locations.agent.entityTypes.create`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/entityTypes`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2EntityType` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2entitytype), [`GoogleCloudDialogflowV2beta1EntityType` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1entitytype); Response: [`GoogleCloudDialogflowV2EntityType` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2entitytype), [`GoogleCloudDialogflowV2beta1EntityType` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1entitytype)

### `dialogflow.projects.locations.agent.entityTypes.delete`

- Versions: v2, v2beta1
- `DELETE https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleProtobufEmpty`

### `dialogflow.projects.locations.agent.entityTypes.entities.batchCreate`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/entities:batchCreate`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2BatchCreateEntitiesRequest` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2batchcreateentitiesrequest), [`GoogleCloudDialogflowV2beta1BatchCreateEntitiesRequest` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1batchcreateentitiesrequest); Response: `GoogleLongrunningOperation`

### `dialogflow.projects.locations.agent.entityTypes.entities.batchDelete`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/entities:batchDelete`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2BatchDeleteEntitiesRequest` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2batchdeleteentitiesrequest), [`GoogleCloudDialogflowV2beta1BatchDeleteEntitiesRequest` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1batchdeleteentitiesrequest); Response: `GoogleLongrunningOperation`

### `dialogflow.projects.locations.agent.entityTypes.entities.batchUpdate`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/entities:batchUpdate`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2BatchUpdateEntitiesRequest` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2batchupdateentitiesrequest), [`GoogleCloudDialogflowV2beta1BatchUpdateEntitiesRequest` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1batchupdateentitiesrequest); Response: `GoogleLongrunningOperation`

### `dialogflow.projects.locations.agent.entityTypes.get`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowV2EntityType` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2entitytype), [`GoogleCloudDialogflowV2beta1EntityType` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1entitytype)

### `dialogflow.projects.locations.agent.entityTypes.list`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+parent}/entityTypes`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowV2ListEntityTypesResponse` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2listentitytypesresponse), [`GoogleCloudDialogflowV2beta1ListEntityTypesResponse` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-8.md#googleclouddialogflowv2beta1listentitytypesresponse)

### `dialogflow.projects.locations.agent.entityTypes.patch`

- Versions: v2, v2beta1
- `PATCH https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2EntityType` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2entitytype), [`GoogleCloudDialogflowV2beta1EntityType` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1entitytype); Response: [`GoogleCloudDialogflowV2EntityType` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2entitytype), [`GoogleCloudDialogflowV2beta1EntityType` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1entitytype)

### `dialogflow.projects.locations.agent.environments.create`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/environments`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2Environment` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2environment), [`GoogleCloudDialogflowV2beta1Environment` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1environment); Response: [`GoogleCloudDialogflowV2Environment` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2environment), [`GoogleCloudDialogflowV2beta1Environment` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1environment)

### `dialogflow.projects.locations.agent.environments.delete`

- Versions: v2, v2beta1
- `DELETE https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleProtobufEmpty`

### `dialogflow.projects.locations.agent.environments.get`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowV2Environment` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2environment), [`GoogleCloudDialogflowV2beta1Environment` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1environment)

### `dialogflow.projects.locations.agent.environments.getHistory`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+parent}/history`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowV2EnvironmentHistory` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2environmenthistory), [`GoogleCloudDialogflowV2beta1EnvironmentHistory` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1environmenthistory)

### `dialogflow.projects.locations.agent.environments.intents.list`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+parent}/intents`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowV2ListIntentsResponse` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2listintentsresponse), [`GoogleCloudDialogflowV2beta1ListIntentsResponse` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-8.md#googleclouddialogflowv2beta1listintentsresponse)

### `dialogflow.projects.locations.agent.environments.list`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+parent}/environments`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowV2ListEnvironmentsResponse` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2listenvironmentsresponse), [`GoogleCloudDialogflowV2beta1ListEnvironmentsResponse` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-8.md#googleclouddialogflowv2beta1listenvironmentsresponse)

### `dialogflow.projects.locations.agent.environments.patch`

- Versions: v2, v2beta1
- `PATCH https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2Environment` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2environment), [`GoogleCloudDialogflowV2beta1Environment` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1environment); Response: [`GoogleCloudDialogflowV2Environment` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2environment), [`GoogleCloudDialogflowV2beta1Environment` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1environment)

### `dialogflow.projects.locations.agent.environments.users.sessions.contexts.create`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/contexts`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2Context` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2context), [`GoogleCloudDialogflowV2beta1Context` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1context); Response: [`GoogleCloudDialogflowV2Context` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2context), [`GoogleCloudDialogflowV2beta1Context` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1context)

### `dialogflow.projects.locations.agent.environments.users.sessions.contexts.delete`

- Versions: v2, v2beta1
- `DELETE https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleProtobufEmpty`

### `dialogflow.projects.locations.agent.environments.users.sessions.contexts.get`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowV2Context` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2context), [`GoogleCloudDialogflowV2beta1Context` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1context)

### `dialogflow.projects.locations.agent.environments.users.sessions.contexts.list`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+parent}/contexts`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowV2ListContextsResponse` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2listcontextsresponse), [`GoogleCloudDialogflowV2beta1ListContextsResponse` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-8.md#googleclouddialogflowv2beta1listcontextsresponse)

### `dialogflow.projects.locations.agent.environments.users.sessions.contexts.patch`

- Versions: v2, v2beta1
- `PATCH https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2Context` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2context), [`GoogleCloudDialogflowV2beta1Context` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1context); Response: [`GoogleCloudDialogflowV2Context` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2context), [`GoogleCloudDialogflowV2beta1Context` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1context)

### `dialogflow.projects.locations.agent.environments.users.sessions.deleteContexts`

- Versions: v2, v2beta1
- `DELETE https://dialogflow.googleapis.com/v2/{+parent}/contexts`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleProtobufEmpty`

### `dialogflow.projects.locations.agent.environments.users.sessions.detectIntent`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+session}:detectIntent`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2DetectIntentRequest` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2detectintentrequest), [`GoogleCloudDialogflowV2beta1DetectIntentRequest` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1detectintentrequest); Response: [`GoogleCloudDialogflowV2DetectIntentResponse` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2detectintentresponse), [`GoogleCloudDialogflowV2beta1DetectIntentResponse` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1detectintentresponse)

### `dialogflow.projects.locations.agent.environments.users.sessions.entityTypes.create`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/entityTypes`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2SessionEntityType` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2sessionentitytype), [`GoogleCloudDialogflowV2beta1SessionEntityType` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-8.md#googleclouddialogflowv2beta1sessionentitytype); Response: [`GoogleCloudDialogflowV2SessionEntityType` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2sessionentitytype), [`GoogleCloudDialogflowV2beta1SessionEntityType` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-8.md#googleclouddialogflowv2beta1sessionentitytype)

### `dialogflow.projects.locations.agent.environments.users.sessions.entityTypes.delete`

- Versions: v2, v2beta1
- `DELETE https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleProtobufEmpty`

### `dialogflow.projects.locations.agent.environments.users.sessions.entityTypes.get`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowV2SessionEntityType` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2sessionentitytype), [`GoogleCloudDialogflowV2beta1SessionEntityType` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-8.md#googleclouddialogflowv2beta1sessionentitytype)

### `dialogflow.projects.locations.agent.environments.users.sessions.entityTypes.list`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+parent}/entityTypes`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowV2ListSessionEntityTypesResponse` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2listsessionentitytypesresponse), [`GoogleCloudDialogflowV2beta1ListSessionEntityTypesResponse` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-8.md#googleclouddialogflowv2beta1listsessionentitytypesresponse)

### `dialogflow.projects.locations.agent.environments.users.sessions.entityTypes.patch`

- Versions: v2, v2beta1
- `PATCH https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2SessionEntityType` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2sessionentitytype), [`GoogleCloudDialogflowV2beta1SessionEntityType` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-8.md#googleclouddialogflowv2beta1sessionentitytype); Response: [`GoogleCloudDialogflowV2SessionEntityType` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2sessionentitytype), [`GoogleCloudDialogflowV2beta1SessionEntityType` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-8.md#googleclouddialogflowv2beta1sessionentitytype)

### `dialogflow.projects.locations.agent.export`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/agent:export`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2ExportAgentRequest` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2exportagentrequest), [`GoogleCloudDialogflowV2beta1ExportAgentRequest` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1exportagentrequest); Response: `GoogleLongrunningOperation`

### `dialogflow.projects.locations.agent.getFulfillment`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowV2Fulfillment` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2fulfillment), [`GoogleCloudDialogflowV2beta1Fulfillment` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1fulfillment)

### `dialogflow.projects.locations.agent.getValidationResult`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+parent}/agent/validationResult`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowV2ValidationResult` (v2)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2validationresult), [`GoogleCloudDialogflowV2beta1ValidationResult` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-9.md#googleclouddialogflowv2beta1validationresult)

### `dialogflow.projects.locations.agent.import`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/agent:import`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2ImportAgentRequest` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2importagentrequest), [`GoogleCloudDialogflowV2beta1ImportAgentRequest` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-8.md#googleclouddialogflowv2beta1importagentrequest); Response: `GoogleLongrunningOperation`

### `dialogflow.projects.locations.agent.intents.batchDelete`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/intents:batchDelete`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2BatchDeleteIntentsRequest` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2batchdeleteintentsrequest), [`GoogleCloudDialogflowV2beta1BatchDeleteIntentsRequest` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1batchdeleteintentsrequest); Response: `GoogleLongrunningOperation`

### `dialogflow.projects.locations.agent.intents.batchUpdate`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/intents:batchUpdate`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2BatchUpdateIntentsRequest` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2batchupdateintentsrequest), [`GoogleCloudDialogflowV2beta1BatchUpdateIntentsRequest` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1batchupdateintentsrequest); Response: `GoogleLongrunningOperation`

### `dialogflow.projects.locations.agent.intents.create`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/intents`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2Intent` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2intent), [`GoogleCloudDialogflowV2beta1Intent` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-8.md#googleclouddialogflowv2beta1intent); Response: [`GoogleCloudDialogflowV2Intent` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2intent), [`GoogleCloudDialogflowV2beta1Intent` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-8.md#googleclouddialogflowv2beta1intent)
- Request body fields that not every version has (Discovery documents): `mlEnabled` (v2beta1 only). Send only the fields of the version you call.

### `dialogflow.projects.locations.agent.intents.delete`

- Versions: v2, v2beta1
- `DELETE https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleProtobufEmpty`

### `dialogflow.projects.locations.agent.intents.get`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowV2Intent` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2intent), [`GoogleCloudDialogflowV2beta1Intent` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-8.md#googleclouddialogflowv2beta1intent)

### `dialogflow.projects.locations.agent.intents.list`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+parent}/intents`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowV2ListIntentsResponse` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2listintentsresponse), [`GoogleCloudDialogflowV2beta1ListIntentsResponse` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-8.md#googleclouddialogflowv2beta1listintentsresponse)

### `dialogflow.projects.locations.agent.intents.patch`

- Versions: v2, v2beta1
- `PATCH https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2Intent` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2intent), [`GoogleCloudDialogflowV2beta1Intent` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-8.md#googleclouddialogflowv2beta1intent); Response: [`GoogleCloudDialogflowV2Intent` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2intent), [`GoogleCloudDialogflowV2beta1Intent` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-8.md#googleclouddialogflowv2beta1intent)
- Request body fields that not every version has (Discovery documents): `mlEnabled` (v2beta1 only). Send only the fields of the version you call.

### `dialogflow.projects.locations.agent.restore`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/agent:restore`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2RestoreAgentRequest` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2restoreagentrequest), [`GoogleCloudDialogflowV2beta1RestoreAgentRequest` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-8.md#googleclouddialogflowv2beta1restoreagentrequest); Response: `GoogleLongrunningOperation`

### `dialogflow.projects.locations.agent.search`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+parent}/agent:search`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowV2SearchAgentsResponse` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2searchagentsresponse), [`GoogleCloudDialogflowV2beta1SearchAgentsResponse` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-8.md#googleclouddialogflowv2beta1searchagentsresponse)

### `dialogflow.projects.locations.agent.sessions.contexts.create`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/contexts`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2Context` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2context), [`GoogleCloudDialogflowV2beta1Context` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1context); Response: [`GoogleCloudDialogflowV2Context` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2context), [`GoogleCloudDialogflowV2beta1Context` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1context)

### `dialogflow.projects.locations.agent.sessions.contexts.delete`

- Versions: v2, v2beta1
- `DELETE https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleProtobufEmpty`

### `dialogflow.projects.locations.agent.sessions.contexts.get`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowV2Context` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2context), [`GoogleCloudDialogflowV2beta1Context` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1context)

### `dialogflow.projects.locations.agent.sessions.contexts.list`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+parent}/contexts`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowV2ListContextsResponse` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2listcontextsresponse), [`GoogleCloudDialogflowV2beta1ListContextsResponse` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-8.md#googleclouddialogflowv2beta1listcontextsresponse)

### `dialogflow.projects.locations.agent.sessions.contexts.patch`

- Versions: v2, v2beta1
- `PATCH https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2Context` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2context), [`GoogleCloudDialogflowV2beta1Context` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1context); Response: [`GoogleCloudDialogflowV2Context` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2context), [`GoogleCloudDialogflowV2beta1Context` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1context)

### `dialogflow.projects.locations.agent.sessions.deleteContexts`

- Versions: v2, v2beta1
- `DELETE https://dialogflow.googleapis.com/v2/{+parent}/contexts`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleProtobufEmpty`

### `dialogflow.projects.locations.agent.sessions.detectIntent`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+session}:detectIntent`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2DetectIntentRequest` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2detectintentrequest), [`GoogleCloudDialogflowV2beta1DetectIntentRequest` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1detectintentrequest); Response: [`GoogleCloudDialogflowV2DetectIntentResponse` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2detectintentresponse), [`GoogleCloudDialogflowV2beta1DetectIntentResponse` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1detectintentresponse)

### `dialogflow.projects.locations.agent.sessions.entityTypes.create`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/entityTypes`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2SessionEntityType` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2sessionentitytype), [`GoogleCloudDialogflowV2beta1SessionEntityType` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-8.md#googleclouddialogflowv2beta1sessionentitytype); Response: [`GoogleCloudDialogflowV2SessionEntityType` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2sessionentitytype), [`GoogleCloudDialogflowV2beta1SessionEntityType` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-8.md#googleclouddialogflowv2beta1sessionentitytype)

### `dialogflow.projects.locations.agent.sessions.entityTypes.delete`

- Versions: v2, v2beta1
- `DELETE https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleProtobufEmpty`

### `dialogflow.projects.locations.agent.sessions.entityTypes.get`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowV2SessionEntityType` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2sessionentitytype), [`GoogleCloudDialogflowV2beta1SessionEntityType` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-8.md#googleclouddialogflowv2beta1sessionentitytype)

### `dialogflow.projects.locations.agent.sessions.entityTypes.list`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+parent}/entityTypes`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowV2ListSessionEntityTypesResponse` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2listsessionentitytypesresponse), [`GoogleCloudDialogflowV2beta1ListSessionEntityTypesResponse` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-8.md#googleclouddialogflowv2beta1listsessionentitytypesresponse)

### `dialogflow.projects.locations.agent.sessions.entityTypes.patch`

- Versions: v2, v2beta1
- `PATCH https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2SessionEntityType` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2sessionentitytype), [`GoogleCloudDialogflowV2beta1SessionEntityType` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-8.md#googleclouddialogflowv2beta1sessionentitytype); Response: [`GoogleCloudDialogflowV2SessionEntityType` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2sessionentitytype), [`GoogleCloudDialogflowV2beta1SessionEntityType` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-8.md#googleclouddialogflowv2beta1sessionentitytype)

### `dialogflow.projects.locations.agent.train`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/agent:train`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2TrainAgentRequest` (v2)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2trainagentrequest), [`GoogleCloudDialogflowV2beta1TrainAgentRequest` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-9.md#googleclouddialogflowv2beta1trainagentrequest); Response: `GoogleLongrunningOperation`

### `dialogflow.projects.locations.agent.updateFulfillment`

- Versions: v2, v2beta1
- `PATCH https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2Fulfillment` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2fulfillment), [`GoogleCloudDialogflowV2beta1Fulfillment` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1fulfillment); Response: [`GoogleCloudDialogflowV2Fulfillment` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2fulfillment), [`GoogleCloudDialogflowV2beta1Fulfillment` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1fulfillment)

### `dialogflow.projects.locations.agent.versions.create`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/versions`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2Version` (v2)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2version), [`GoogleCloudDialogflowV2beta1Version` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-9.md#googleclouddialogflowv2beta1version); Response: [`GoogleCloudDialogflowV2Version` (v2)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2version), [`GoogleCloudDialogflowV2beta1Version` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-9.md#googleclouddialogflowv2beta1version)

### `dialogflow.projects.locations.agent.versions.delete`

- Versions: v2, v2beta1
- `DELETE https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleProtobufEmpty`

### `dialogflow.projects.locations.agent.versions.get`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowV2Version` (v2)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2version), [`GoogleCloudDialogflowV2beta1Version` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-9.md#googleclouddialogflowv2beta1version)

### `dialogflow.projects.locations.agent.versions.list`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+parent}/versions`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowV2ListVersionsResponse` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2listversionsresponse), [`GoogleCloudDialogflowV2beta1ListVersionsResponse` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-8.md#googleclouddialogflowv2beta1listversionsresponse)

### `dialogflow.projects.locations.agent.versions.patch`

- Versions: v2, v2beta1
- `PATCH https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2Version` (v2)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2version), [`GoogleCloudDialogflowV2beta1Version` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-9.md#googleclouddialogflowv2beta1version); Response: [`GoogleCloudDialogflowV2Version` (v2)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2version), [`GoogleCloudDialogflowV2beta1Version` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-9.md#googleclouddialogflowv2beta1version)

### `dialogflow.projects.locations.agents.changelogs.get`

- Versions: v3, v3beta1
- `GET https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowCxV3Changelog` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3changelog), [`GoogleCloudDialogflowCxV3beta1Changelog` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1changelog)

### `dialogflow.projects.locations.agents.changelogs.list`

- Versions: v3, v3beta1
- `GET https://dialogflow.googleapis.com/v3/{+parent}/changelogs`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowCxV3ListChangelogsResponse` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3listchangelogsresponse), [`GoogleCloudDialogflowCxV3beta1ListChangelogsResponse` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1listchangelogsresponse)

### `dialogflow.projects.locations.agents.conversations.delete`

- Versions: v3beta1
- `DELETE https://dialogflow.googleapis.com/v3beta1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleProtobufEmpty`

### `dialogflow.projects.locations.agents.conversations.get`

- Versions: v3beta1
- `GET https://dialogflow.googleapis.com/v3beta1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleCloudDialogflowCxV3beta1Conversation`

### `dialogflow.projects.locations.agents.conversations.list`

- Versions: v3beta1
- `GET https://dialogflow.googleapis.com/v3beta1/{+parent}/conversations`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleCloudDialogflowCxV3beta1ListConversationsResponse`

### `dialogflow.projects.locations.agents.create`

- Versions: v3, v3beta1
- `POST https://dialogflow.googleapis.com/v3/{+parent}/agents`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3Agent` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3agent), [`GoogleCloudDialogflowCxV3beta1Agent` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3beta1agent); Response: [`GoogleCloudDialogflowCxV3Agent` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3agent), [`GoogleCloudDialogflowCxV3beta1Agent` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3beta1agent)
- Request body fields that not every version has (Discovery documents): `bigqueryExportSettings` (v3beta1 only). Send only the fields of the version you call.

### `dialogflow.projects.locations.agents.delete`

- Versions: v3, v3beta1
- `DELETE https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleProtobufEmpty`

### `dialogflow.projects.locations.agents.entityTypes.create`

- Versions: v3, v3beta1
- `POST https://dialogflow.googleapis.com/v3/{+parent}/entityTypes`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3EntityType` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3entitytype), [`GoogleCloudDialogflowCxV3beta1EntityType` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1entitytype); Response: [`GoogleCloudDialogflowCxV3EntityType` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3entitytype), [`GoogleCloudDialogflowCxV3beta1EntityType` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1entitytype)

### `dialogflow.projects.locations.agents.entityTypes.delete`

- Versions: v3, v3beta1
- `DELETE https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleProtobufEmpty`

### `dialogflow.projects.locations.agents.entityTypes.export`

- Versions: v3, v3beta1
- `POST https://dialogflow.googleapis.com/v3/{+parent}/entityTypes:export`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3ExportEntityTypesRequest` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3exportentitytypesrequest), [`GoogleCloudDialogflowCxV3beta1ExportEntityTypesRequest` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1exportentitytypesrequest); Response: `GoogleLongrunningOperation`

### `dialogflow.projects.locations.agents.entityTypes.get`

- Versions: v3, v3beta1
- `GET https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowCxV3EntityType` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3entitytype), [`GoogleCloudDialogflowCxV3beta1EntityType` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1entitytype)

### `dialogflow.projects.locations.agents.entityTypes.import`

- Versions: v3, v3beta1
- `POST https://dialogflow.googleapis.com/v3/{+parent}/entityTypes:import`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3ImportEntityTypesRequest` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3importentitytypesrequest), [`GoogleCloudDialogflowCxV3beta1ImportEntityTypesRequest` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1importentitytypesrequest); Response: `GoogleLongrunningOperation`

### `dialogflow.projects.locations.agents.entityTypes.list`

- Versions: v3, v3beta1
- `GET https://dialogflow.googleapis.com/v3/{+parent}/entityTypes`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowCxV3ListEntityTypesResponse` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3listentitytypesresponse), [`GoogleCloudDialogflowCxV3beta1ListEntityTypesResponse` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1listentitytypesresponse)

### `dialogflow.projects.locations.agents.entityTypes.patch`

- Versions: v3, v3beta1
- `PATCH https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3EntityType` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3entitytype), [`GoogleCloudDialogflowCxV3beta1EntityType` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1entitytype); Response: [`GoogleCloudDialogflowCxV3EntityType` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3entitytype), [`GoogleCloudDialogflowCxV3beta1EntityType` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1entitytype)

### `dialogflow.projects.locations.agents.environments.continuousTestResults.list`

- Versions: v3, v3beta1
- `GET https://dialogflow.googleapis.com/v3/{+parent}/continuousTestResults`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowCxV3ListContinuousTestResultsResponse` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3listcontinuoustestresultsresponse), [`GoogleCloudDialogflowCxV3beta1ListContinuousTestResultsResponse` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1listcontinuoustestresultsresponse)

### `dialogflow.projects.locations.agents.environments.create`

- Versions: v3, v3beta1
- `POST https://dialogflow.googleapis.com/v3/{+parent}/environments`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3Environment` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3environment), [`GoogleCloudDialogflowCxV3beta1Environment` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1environment); Response: `GoogleLongrunningOperation`

### `dialogflow.projects.locations.agents.environments.delete`

- Versions: v3, v3beta1
- `DELETE https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleProtobufEmpty`

### `dialogflow.projects.locations.agents.environments.deployFlow`

- Versions: v3, v3beta1
- `POST https://dialogflow.googleapis.com/v3/{+environment}:deployFlow`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3DeployFlowRequest` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3deployflowrequest), [`GoogleCloudDialogflowCxV3beta1DeployFlowRequest` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1deployflowrequest); Response: `GoogleLongrunningOperation`

### `dialogflow.projects.locations.agents.environments.deployments.get`

- Versions: v3, v3beta1
- `GET https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowCxV3Deployment` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3deployment), [`GoogleCloudDialogflowCxV3beta1Deployment` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1deployment)

### `dialogflow.projects.locations.agents.environments.deployments.list`

- Versions: v3, v3beta1
- `GET https://dialogflow.googleapis.com/v3/{+parent}/deployments`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowCxV3ListDeploymentsResponse` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3listdeploymentsresponse), [`GoogleCloudDialogflowCxV3beta1ListDeploymentsResponse` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1listdeploymentsresponse)

### `dialogflow.projects.locations.agents.environments.experiments.create`

- Versions: v3, v3beta1
- `POST https://dialogflow.googleapis.com/v3/{+parent}/experiments`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3Experiment` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3experiment), [`GoogleCloudDialogflowCxV3beta1Experiment` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1experiment); Response: [`GoogleCloudDialogflowCxV3Experiment` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3experiment), [`GoogleCloudDialogflowCxV3beta1Experiment` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1experiment)

### `dialogflow.projects.locations.agents.environments.experiments.delete`

- Versions: v3, v3beta1
- `DELETE https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleProtobufEmpty`

### `dialogflow.projects.locations.agents.environments.experiments.get`

- Versions: v3, v3beta1
- `GET https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowCxV3Experiment` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3experiment), [`GoogleCloudDialogflowCxV3beta1Experiment` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1experiment)

### `dialogflow.projects.locations.agents.environments.experiments.list`

- Versions: v3, v3beta1
- `GET https://dialogflow.googleapis.com/v3/{+parent}/experiments`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowCxV3ListExperimentsResponse` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3listexperimentsresponse), [`GoogleCloudDialogflowCxV3beta1ListExperimentsResponse` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1listexperimentsresponse)

### `dialogflow.projects.locations.agents.environments.experiments.patch`

- Versions: v3, v3beta1
- `PATCH https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3Experiment` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3experiment), [`GoogleCloudDialogflowCxV3beta1Experiment` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1experiment); Response: [`GoogleCloudDialogflowCxV3Experiment` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3experiment), [`GoogleCloudDialogflowCxV3beta1Experiment` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1experiment)

### `dialogflow.projects.locations.agents.environments.experiments.start`

- Versions: v3, v3beta1
- `POST https://dialogflow.googleapis.com/v3/{+name}:start`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3StartExperimentRequest` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3startexperimentrequest), [`GoogleCloudDialogflowCxV3beta1StartExperimentRequest` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1startexperimentrequest); Response: [`GoogleCloudDialogflowCxV3Experiment` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3experiment), [`GoogleCloudDialogflowCxV3beta1Experiment` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1experiment)

### `dialogflow.projects.locations.agents.environments.experiments.stop`

- Versions: v3, v3beta1
- `POST https://dialogflow.googleapis.com/v3/{+name}:stop`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3StopExperimentRequest` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3stopexperimentrequest), [`GoogleCloudDialogflowCxV3beta1StopExperimentRequest` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1stopexperimentrequest); Response: [`GoogleCloudDialogflowCxV3Experiment` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3experiment), [`GoogleCloudDialogflowCxV3beta1Experiment` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1experiment)

### `dialogflow.projects.locations.agents.environments.get`

- Versions: v3, v3beta1
- `GET https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowCxV3Environment` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3environment), [`GoogleCloudDialogflowCxV3beta1Environment` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1environment)

### `dialogflow.projects.locations.agents.environments.list`

- Versions: v3, v3beta1
- `GET https://dialogflow.googleapis.com/v3/{+parent}/environments`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowCxV3ListEnvironmentsResponse` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3listenvironmentsresponse), [`GoogleCloudDialogflowCxV3beta1ListEnvironmentsResponse` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1listenvironmentsresponse)

### `dialogflow.projects.locations.agents.environments.lookupEnvironmentHistory`

- Versions: v3, v3beta1
- `GET https://dialogflow.googleapis.com/v3/{+name}:lookupEnvironmentHistory`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowCxV3LookupEnvironmentHistoryResponse` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3lookupenvironmenthistoryresponse), [`GoogleCloudDialogflowCxV3beta1LookupEnvironmentHistoryResponse` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1lookupenvironmenthistoryresponse)

### `dialogflow.projects.locations.agents.environments.patch`

- Versions: v3, v3beta1
- `PATCH https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3Environment` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3environment), [`GoogleCloudDialogflowCxV3beta1Environment` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1environment); Response: `GoogleLongrunningOperation`

### `dialogflow.projects.locations.agents.environments.runContinuousTest`

- Versions: v3, v3beta1
- `POST https://dialogflow.googleapis.com/v3/{+environment}:runContinuousTest`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3RunContinuousTestRequest` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3runcontinuoustestrequest), [`GoogleCloudDialogflowCxV3beta1RunContinuousTestRequest` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1runcontinuoustestrequest); Response: `GoogleLongrunningOperation`

### `dialogflow.projects.locations.agents.environments.sessions.detectIntent`

- Versions: v3, v3beta1
- `POST https://dialogflow.googleapis.com/v3/{+session}:detectIntent`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3DetectIntentRequest` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3detectintentrequest), [`GoogleCloudDialogflowCxV3beta1DetectIntentRequest` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1detectintentrequest); Response: [`GoogleCloudDialogflowCxV3DetectIntentResponse` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3detectintentresponse), [`GoogleCloudDialogflowCxV3beta1DetectIntentResponse` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1detectintentresponse)
- Request body fields that not every version has (Discovery documents): `session` (v3beta1 only). Send only the fields of the version you call.

### `dialogflow.projects.locations.agents.environments.sessions.entityTypes.create`

- Versions: v3, v3beta1
- `POST https://dialogflow.googleapis.com/v3/{+parent}/entityTypes`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3SessionEntityType` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3sessionentitytype), [`GoogleCloudDialogflowCxV3beta1SessionEntityType` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1sessionentitytype); Response: [`GoogleCloudDialogflowCxV3SessionEntityType` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3sessionentitytype), [`GoogleCloudDialogflowCxV3beta1SessionEntityType` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1sessionentitytype)

### `dialogflow.projects.locations.agents.environments.sessions.entityTypes.delete`

- Versions: v3, v3beta1
- `DELETE https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleProtobufEmpty`

### `dialogflow.projects.locations.agents.environments.sessions.entityTypes.get`

- Versions: v3, v3beta1
- `GET https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowCxV3SessionEntityType` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3sessionentitytype), [`GoogleCloudDialogflowCxV3beta1SessionEntityType` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1sessionentitytype)

### `dialogflow.projects.locations.agents.environments.sessions.entityTypes.list`

- Versions: v3, v3beta1
- `GET https://dialogflow.googleapis.com/v3/{+parent}/entityTypes`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowCxV3ListSessionEntityTypesResponse` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3listsessionentitytypesresponse), [`GoogleCloudDialogflowCxV3beta1ListSessionEntityTypesResponse` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1listsessionentitytypesresponse)

### `dialogflow.projects.locations.agents.environments.sessions.entityTypes.patch`

- Versions: v3, v3beta1
- `PATCH https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3SessionEntityType` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3sessionentitytype), [`GoogleCloudDialogflowCxV3beta1SessionEntityType` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1sessionentitytype); Response: [`GoogleCloudDialogflowCxV3SessionEntityType` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3sessionentitytype), [`GoogleCloudDialogflowCxV3beta1SessionEntityType` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1sessionentitytype)

### `dialogflow.projects.locations.agents.environments.sessions.fulfillIntent`

- Versions: v3, v3beta1
- `POST https://dialogflow.googleapis.com/v3/{+session}:fulfillIntent`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3FulfillIntentRequest` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3fulfillintentrequest), [`GoogleCloudDialogflowCxV3beta1FulfillIntentRequest` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1fulfillintentrequest); Response: [`GoogleCloudDialogflowCxV3FulfillIntentResponse` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3fulfillintentresponse), [`GoogleCloudDialogflowCxV3beta1FulfillIntentResponse` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1fulfillintentresponse)

### `dialogflow.projects.locations.agents.environments.sessions.matchIntent`

- Versions: v3, v3beta1
- `POST https://dialogflow.googleapis.com/v3/{+session}:matchIntent`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3MatchIntentRequest` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3matchintentrequest), [`GoogleCloudDialogflowCxV3beta1MatchIntentRequest` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1matchintentrequest); Response: [`GoogleCloudDialogflowCxV3MatchIntentResponse` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3matchintentresponse), [`GoogleCloudDialogflowCxV3beta1MatchIntentResponse` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1matchintentresponse)

### `dialogflow.projects.locations.agents.environments.sessions.serverStreamingDetectIntent`

- Versions: v3, v3beta1
- `POST https://dialogflow.googleapis.com/v3/{+session}:serverStreamingDetectIntent`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3DetectIntentRequest` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3detectintentrequest), [`GoogleCloudDialogflowCxV3beta1DetectIntentRequest` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1detectintentrequest); Response: [`GoogleCloudDialogflowCxV3DetectIntentResponse` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3detectintentresponse), [`GoogleCloudDialogflowCxV3beta1DetectIntentResponse` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1detectintentresponse)
- Request body fields that not every version has (Discovery documents): `session` (v3beta1 only). Send only the fields of the version you call.

### `dialogflow.projects.locations.agents.export`

- Versions: v3, v3beta1
- `POST https://dialogflow.googleapis.com/v3/{+name}:export`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3ExportAgentRequest` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3exportagentrequest), [`GoogleCloudDialogflowCxV3beta1ExportAgentRequest` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1exportagentrequest); Response: `GoogleLongrunningOperation`

### `dialogflow.projects.locations.agents.flows.create`

- Versions: v3, v3beta1
- `POST https://dialogflow.googleapis.com/v3/{+parent}/flows`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3Flow` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3flow), [`GoogleCloudDialogflowCxV3beta1Flow` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1flow); Response: [`GoogleCloudDialogflowCxV3Flow` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3flow), [`GoogleCloudDialogflowCxV3beta1Flow` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1flow)

### `dialogflow.projects.locations.agents.flows.delete`

- Versions: v3, v3beta1
- `DELETE https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleProtobufEmpty`

### `dialogflow.projects.locations.agents.flows.export`

- Versions: v3, v3beta1
- `POST https://dialogflow.googleapis.com/v3/{+name}:export`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3ExportFlowRequest` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3exportflowrequest), [`GoogleCloudDialogflowCxV3beta1ExportFlowRequest` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1exportflowrequest); Response: `GoogleLongrunningOperation`

### `dialogflow.projects.locations.agents.flows.get`

- Versions: v3, v3beta1
- `GET https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowCxV3Flow` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3flow), [`GoogleCloudDialogflowCxV3beta1Flow` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1flow)

### `dialogflow.projects.locations.agents.flows.getValidationResult`

- Versions: v3, v3beta1
- `GET https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowCxV3FlowValidationResult` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3flowvalidationresult), [`GoogleCloudDialogflowCxV3beta1FlowValidationResult` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1flowvalidationresult)

### `dialogflow.projects.locations.agents.flows.import`

- Versions: v3, v3beta1
- `POST https://dialogflow.googleapis.com/v3/{+parent}/flows:import`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3ImportFlowRequest` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3importflowrequest), [`GoogleCloudDialogflowCxV3beta1ImportFlowRequest` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1importflowrequest); Response: `GoogleLongrunningOperation`

### `dialogflow.projects.locations.agents.flows.list`

- Versions: v3, v3beta1
- `GET https://dialogflow.googleapis.com/v3/{+parent}/flows`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowCxV3ListFlowsResponse` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3listflowsresponse), [`GoogleCloudDialogflowCxV3beta1ListFlowsResponse` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1listflowsresponse)

### `dialogflow.projects.locations.agents.flows.pages.create`

- Versions: v3, v3beta1
- `POST https://dialogflow.googleapis.com/v3/{+parent}/pages`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3Page` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3page), [`GoogleCloudDialogflowCxV3beta1Page` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1page); Response: [`GoogleCloudDialogflowCxV3Page` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3page), [`GoogleCloudDialogflowCxV3beta1Page` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1page)

### `dialogflow.projects.locations.agents.flows.pages.delete`

- Versions: v3, v3beta1
- `DELETE https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleProtobufEmpty`

### `dialogflow.projects.locations.agents.flows.pages.get`

- Versions: v3, v3beta1
- `GET https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowCxV3Page` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3page), [`GoogleCloudDialogflowCxV3beta1Page` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1page)

### `dialogflow.projects.locations.agents.flows.pages.list`

- Versions: v3, v3beta1
- `GET https://dialogflow.googleapis.com/v3/{+parent}/pages`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowCxV3ListPagesResponse` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3listpagesresponse), [`GoogleCloudDialogflowCxV3beta1ListPagesResponse` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1listpagesresponse)

### `dialogflow.projects.locations.agents.flows.pages.patch`

- Versions: v3, v3beta1
- `PATCH https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3Page` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3page), [`GoogleCloudDialogflowCxV3beta1Page` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1page); Response: [`GoogleCloudDialogflowCxV3Page` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3page), [`GoogleCloudDialogflowCxV3beta1Page` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1page)

### `dialogflow.projects.locations.agents.flows.patch`

- Versions: v3, v3beta1
- `PATCH https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3Flow` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3flow), [`GoogleCloudDialogflowCxV3beta1Flow` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1flow); Response: [`GoogleCloudDialogflowCxV3Flow` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3flow), [`GoogleCloudDialogflowCxV3beta1Flow` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1flow)

### `dialogflow.projects.locations.agents.flows.train`

- Versions: v3, v3beta1
- `POST https://dialogflow.googleapis.com/v3/{+name}:train`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3TrainFlowRequest` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3trainflowrequest), [`GoogleCloudDialogflowCxV3beta1TrainFlowRequest` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1trainflowrequest); Response: `GoogleLongrunningOperation`

### `dialogflow.projects.locations.agents.flows.transitionRouteGroups.create`

- Versions: v3, v3beta1
- `POST https://dialogflow.googleapis.com/v3/{+parent}/transitionRouteGroups`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3TransitionRouteGroup` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3transitionroutegroup), [`GoogleCloudDialogflowCxV3beta1TransitionRouteGroup` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1transitionroutegroup); Response: [`GoogleCloudDialogflowCxV3TransitionRouteGroup` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3transitionroutegroup), [`GoogleCloudDialogflowCxV3beta1TransitionRouteGroup` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1transitionroutegroup)

### `dialogflow.projects.locations.agents.flows.transitionRouteGroups.delete`

- Versions: v3, v3beta1
- `DELETE https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleProtobufEmpty`

### `dialogflow.projects.locations.agents.flows.transitionRouteGroups.get`

- Versions: v3, v3beta1
- `GET https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowCxV3TransitionRouteGroup` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3transitionroutegroup), [`GoogleCloudDialogflowCxV3beta1TransitionRouteGroup` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1transitionroutegroup)

### `dialogflow.projects.locations.agents.flows.transitionRouteGroups.list`

- Versions: v3, v3beta1
- `GET https://dialogflow.googleapis.com/v3/{+parent}/transitionRouteGroups`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowCxV3ListTransitionRouteGroupsResponse` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3listtransitionroutegroupsresponse), [`GoogleCloudDialogflowCxV3beta1ListTransitionRouteGroupsResponse` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1listtransitionroutegroupsresponse)

### `dialogflow.projects.locations.agents.flows.transitionRouteGroups.patch`

- Versions: v3, v3beta1
- `PATCH https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3TransitionRouteGroup` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3transitionroutegroup), [`GoogleCloudDialogflowCxV3beta1TransitionRouteGroup` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1transitionroutegroup); Response: [`GoogleCloudDialogflowCxV3TransitionRouteGroup` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3transitionroutegroup), [`GoogleCloudDialogflowCxV3beta1TransitionRouteGroup` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1transitionroutegroup)

### Example request

Generated from the Discovery entry of `dialogflow.projects.locations.agents.changelogs.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v3/projects/PROJECT/locations/LOCATION/agents/AGENT/changelogs/CHANGELOG HTTP/1.1
Host: dialogflow.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `dialogflow.projects.knowledgeBases.documents.reload` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/knowledgeBases/{knowledgeBasesId}/documents/{documentsId}`. |

### `dialogflow.projects.knowledgeBases.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/knowledgeBases/{knowledgeBasesId}`. |

### `dialogflow.projects.knowledgeBases.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `filter` | query | string | no | — |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowV2ListKnowledgeBasesResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.knowledgeBases.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/knowledgeBases/{knowledgeBasesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `dialogflow.projects.locations.agent.entityTypes.batchDelete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agent`. |

### `dialogflow.projects.locations.agent.entityTypes.batchUpdate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agent`. |

### `dialogflow.projects.locations.agent.entityTypes.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agent`. |
| `languageCode` | query | string | no | — |

### `dialogflow.projects.locations.agent.entityTypes.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agent/entityTypes/{entityTypesId}`. |

### `dialogflow.projects.locations.agent.entityTypes.entities.batchCreate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agent/entityTypes/{entityTypesId}`. |

### `dialogflow.projects.locations.agent.entityTypes.entities.batchDelete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agent/entityTypes/{entityTypesId}`. |

### `dialogflow.projects.locations.agent.entityTypes.entities.batchUpdate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agent/entityTypes/{entityTypesId}`. |

### `dialogflow.projects.locations.agent.entityTypes.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agent/entityTypes/{entityTypesId}`. |
| `languageCode` | query | string | no | — |

### `dialogflow.projects.locations.agent.entityTypes.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agent`. |
| `languageCode` | query | string | no | — |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowV2ListEntityTypesResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.locations.agent.entityTypes.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agent/entityTypes/{entityTypesId}`. |
| `languageCode` | query | string | no | — |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `dialogflow.projects.locations.agent.environments.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agent`. |
| `environmentId` | query | string | no | — |

### `dialogflow.projects.locations.agent.environments.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agent/environments/{environmentsId}`. |

### `dialogflow.projects.locations.agent.environments.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agent/environments/{environmentsId}`. |

### `dialogflow.projects.locations.agent.environments.getHistory` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agent/environments/{environmentsId}`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowV2EnvironmentHistory`); pass its value as `pageToken`. |

### `dialogflow.projects.locations.agent.environments.intents.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agent/environments/{environmentsId}`. |
| `intentView` | query | string enum | no | — Values: `INTENT_VIEW_UNSPECIFIED`, `INTENT_VIEW_FULL`. |
| `languageCode` | query | string | no | — |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowV2ListIntentsResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.locations.agent.environments.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agent`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowV2ListEnvironmentsResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.locations.agent.environments.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agent/environments/{environmentsId}`. |
| `allowLoadToDraftAndDiscardChanges` | query | boolean | no | — |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `dialogflow.projects.locations.agent.environments.users.sessions.contexts.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agent/environments/{environmentsId}/users/{usersId}/sessions/{sessionsId}`. |

### `dialogflow.projects.locations.agent.environments.users.sessions.contexts.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agent/environments/{environmentsId}/users/{usersId}/sessions/{sessionsId}/contexts/{contextsId}`. |

### `dialogflow.projects.locations.agent.environments.users.sessions.contexts.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agent/environments/{environmentsId}/users/{usersId}/sessions/{sessionsId}/contexts/{contextsId}`. |

### `dialogflow.projects.locations.agent.environments.users.sessions.contexts.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agent/environments/{environmentsId}/users/{usersId}/sessions/{sessionsId}`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowV2ListContextsResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.locations.agent.environments.users.sessions.contexts.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agent/environments/{environmentsId}/users/{usersId}/sessions/{sessionsId}/contexts/{contextsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `dialogflow.projects.locations.agent.environments.users.sessions.deleteContexts` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agent/environments/{environmentsId}/users/{usersId}/sessions/{sessionsId}`. |

### `dialogflow.projects.locations.agent.environments.users.sessions.detectIntent` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `session` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agent/environments/{environmentsId}/users/{usersId}/sessions/{sessionsId}`. |

### `dialogflow.projects.locations.agent.environments.users.sessions.entityTypes.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agent/environments/{environmentsId}/users/{usersId}/sessions/{sessionsId}`. |

### `dialogflow.projects.locations.agent.environments.users.sessions.entityTypes.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agent/environments/{environmentsId}/users/{usersId}/sessions/{sessionsId}/entityTypes/{entityTypesId}`. |

### `dialogflow.projects.locations.agent.environments.users.sessions.entityTypes.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agent/environments/{environmentsId}/users/{usersId}/sessions/{sessionsId}/entityTypes/{entityTypesId}`. |

### `dialogflow.projects.locations.agent.environments.users.sessions.entityTypes.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agent/environments/{environmentsId}/users/{usersId}/sessions/{sessionsId}`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowV2ListSessionEntityTypesResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.locations.agent.environments.users.sessions.entityTypes.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agent/environments/{environmentsId}/users/{usersId}/sessions/{sessionsId}/entityTypes/{entityTypesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `dialogflow.projects.locations.agent.export` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `dialogflow.projects.locations.agent.getFulfillment` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agent/fulfillment`. |

### `dialogflow.projects.locations.agent.getValidationResult` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `languageCode` | query | string | no | — |

### `dialogflow.projects.locations.agent.import` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `dialogflow.projects.locations.agent.intents.batchDelete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agent`. |

### `dialogflow.projects.locations.agent.intents.batchUpdate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agent`. |

### `dialogflow.projects.locations.agent.intents.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agent`. |
| `intentView` | query | string enum | no | — Values: `INTENT_VIEW_UNSPECIFIED`, `INTENT_VIEW_FULL`. |
| `languageCode` | query | string | no | — |

### `dialogflow.projects.locations.agent.intents.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agent/intents/{intentsId}`. |

### `dialogflow.projects.locations.agent.intents.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agent/intents/{intentsId}`. |
| `intentView` | query | string enum | no | — Values: `INTENT_VIEW_UNSPECIFIED`, `INTENT_VIEW_FULL`. |
| `languageCode` | query | string | no | — |

### `dialogflow.projects.locations.agent.intents.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agent`. |
| `intentView` | query | string enum | no | — Values: `INTENT_VIEW_UNSPECIFIED`, `INTENT_VIEW_FULL`. |
| `languageCode` | query | string | no | — |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowV2ListIntentsResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.locations.agent.intents.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agent/intents/{intentsId}`. |
| `intentView` | query | string enum | no | — Values: `INTENT_VIEW_UNSPECIFIED`, `INTENT_VIEW_FULL`. |
| `languageCode` | query | string | no | — |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `dialogflow.projects.locations.agent.restore` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `dialogflow.projects.locations.agent.search` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowV2SearchAgentsResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.locations.agent.sessions.contexts.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agent/sessions/{sessionsId}`. |

### `dialogflow.projects.locations.agent.sessions.contexts.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agent/sessions/{sessionsId}/contexts/{contextsId}`. |

### `dialogflow.projects.locations.agent.sessions.contexts.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agent/sessions/{sessionsId}/contexts/{contextsId}`. |

### `dialogflow.projects.locations.agent.sessions.contexts.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agent/sessions/{sessionsId}`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowV2ListContextsResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.locations.agent.sessions.contexts.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agent/sessions/{sessionsId}/contexts/{contextsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `dialogflow.projects.locations.agent.sessions.deleteContexts` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agent/sessions/{sessionsId}`. |

### `dialogflow.projects.locations.agent.sessions.detectIntent` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `session` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agent/sessions/{sessionsId}`. |

### `dialogflow.projects.locations.agent.sessions.entityTypes.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agent/sessions/{sessionsId}`. |

### `dialogflow.projects.locations.agent.sessions.entityTypes.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agent/sessions/{sessionsId}/entityTypes/{entityTypesId}`. |

### `dialogflow.projects.locations.agent.sessions.entityTypes.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agent/sessions/{sessionsId}/entityTypes/{entityTypesId}`. |

### `dialogflow.projects.locations.agent.sessions.entityTypes.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agent/sessions/{sessionsId}`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowV2ListSessionEntityTypesResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.locations.agent.sessions.entityTypes.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agent/sessions/{sessionsId}/entityTypes/{entityTypesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `dialogflow.projects.locations.agent.train` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `dialogflow.projects.locations.agent.updateFulfillment` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agent/fulfillment`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `dialogflow.projects.locations.agent.versions.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agent`. |

### `dialogflow.projects.locations.agent.versions.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agent/versions/{versionsId}`. |

### `dialogflow.projects.locations.agent.versions.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agent/versions/{versionsId}`. |

### `dialogflow.projects.locations.agent.versions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agent`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowV2ListVersionsResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.locations.agent.versions.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agent/versions/{versionsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `dialogflow.projects.locations.agents.changelogs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/changelogs/{changelogsId}`. |

### `dialogflow.projects.locations.agents.changelogs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}`. |
| `filter` | query | string | no | — |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowCxV3ListChangelogsResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.locations.agents.conversations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/conversations/{conversationsId}`. |

### `dialogflow.projects.locations.agents.conversations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/conversations/{conversationsId}`. |

### `dialogflow.projects.locations.agents.conversations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}`. |
| `filter` | query | string | no | — |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowCxV3beta1ListConversationsResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.locations.agents.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `dialogflow.projects.locations.agents.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}`. |

### `dialogflow.projects.locations.agents.entityTypes.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}`. |
| `languageCode` | query | string | no | — |

### `dialogflow.projects.locations.agents.entityTypes.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/entityTypes/{entityTypesId}`. |
| `force` | query | boolean | no | — |

### `dialogflow.projects.locations.agents.entityTypes.export` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}`. |

### `dialogflow.projects.locations.agents.entityTypes.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/entityTypes/{entityTypesId}`. |
| `languageCode` | query | string | no | — |

### `dialogflow.projects.locations.agents.entityTypes.import` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}`. |

### `dialogflow.projects.locations.agents.entityTypes.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}`. |
| `languageCode` | query | string | no | — |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowCxV3ListEntityTypesResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.locations.agents.entityTypes.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/entityTypes/{entityTypesId}`. |
| `languageCode` | query | string | no | — |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `dialogflow.projects.locations.agents.environments.continuousTestResults.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/environments/{environmentsId}`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowCxV3ListContinuousTestResultsResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.locations.agents.environments.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}`. |

### `dialogflow.projects.locations.agents.environments.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/environments/{environmentsId}`. |

### `dialogflow.projects.locations.agents.environments.deployFlow` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `environment` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/environments/{environmentsId}`. |

### `dialogflow.projects.locations.agents.environments.deployments.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/environments/{environmentsId}/deployments/{deploymentsId}`. |

### `dialogflow.projects.locations.agents.environments.deployments.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/environments/{environmentsId}`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowCxV3ListDeploymentsResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.locations.agents.environments.experiments.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/environments/{environmentsId}`. |

### `dialogflow.projects.locations.agents.environments.experiments.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/environments/{environmentsId}/experiments/{experimentsId}`. |

### `dialogflow.projects.locations.agents.environments.experiments.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/environments/{environmentsId}/experiments/{experimentsId}`. |

### `dialogflow.projects.locations.agents.environments.experiments.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/environments/{environmentsId}`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowCxV3ListExperimentsResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.locations.agents.environments.experiments.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/environments/{environmentsId}/experiments/{experimentsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `dialogflow.projects.locations.agents.environments.experiments.start` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/environments/{environmentsId}/experiments/{experimentsId}`. |

### `dialogflow.projects.locations.agents.environments.experiments.stop` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/environments/{environmentsId}/experiments/{experimentsId}`. |

### `dialogflow.projects.locations.agents.environments.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/environments/{environmentsId}`. |

### `dialogflow.projects.locations.agents.environments.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowCxV3ListEnvironmentsResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.locations.agents.environments.lookupEnvironmentHistory` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/environments/{environmentsId}`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowCxV3LookupEnvironmentHistoryResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.locations.agents.environments.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/environments/{environmentsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `dialogflow.projects.locations.agents.environments.runContinuousTest` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `environment` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/environments/{environmentsId}`. |

### `dialogflow.projects.locations.agents.environments.sessions.detectIntent` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `session` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/environments/{environmentsId}/sessions/{sessionsId}`. |

### `dialogflow.projects.locations.agents.environments.sessions.entityTypes.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/environments/{environmentsId}/sessions/{sessionsId}`. |

### `dialogflow.projects.locations.agents.environments.sessions.entityTypes.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/environments/{environmentsId}/sessions/{sessionsId}/entityTypes/{entityTypesId}`. |

### `dialogflow.projects.locations.agents.environments.sessions.entityTypes.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/environments/{environmentsId}/sessions/{sessionsId}/entityTypes/{entityTypesId}`. |

### `dialogflow.projects.locations.agents.environments.sessions.entityTypes.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/environments/{environmentsId}/sessions/{sessionsId}`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowCxV3ListSessionEntityTypesResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.locations.agents.environments.sessions.entityTypes.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/environments/{environmentsId}/sessions/{sessionsId}/entityTypes/{entityTypesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `dialogflow.projects.locations.agents.environments.sessions.fulfillIntent` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `session` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/environments/{environmentsId}/sessions/{sessionsId}`. |

### `dialogflow.projects.locations.agents.environments.sessions.matchIntent` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `session` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/environments/{environmentsId}/sessions/{sessionsId}`. |

### `dialogflow.projects.locations.agents.environments.sessions.serverStreamingDetectIntent` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `session` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/environments/{environmentsId}/sessions/{sessionsId}`. |

### `dialogflow.projects.locations.agents.export` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}`. |

### `dialogflow.projects.locations.agents.flows.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}`. |
| `languageCode` | query | string | no | — |

### `dialogflow.projects.locations.agents.flows.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/flows/{flowsId}`. |
| `force` | query | boolean | no | — |

### `dialogflow.projects.locations.agents.flows.export` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/flows/{flowsId}`. |

### `dialogflow.projects.locations.agents.flows.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/flows/{flowsId}`. |
| `languageCode` | query | string | no | — |

### `dialogflow.projects.locations.agents.flows.getValidationResult` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/flows/{flowsId}/validationResult`. |
| `languageCode` | query | string | no | — |

### `dialogflow.projects.locations.agents.flows.import` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}`. |

### `dialogflow.projects.locations.agents.flows.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}`. |
| `languageCode` | query | string | no | — |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowCxV3ListFlowsResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.locations.agents.flows.pages.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/flows/{flowsId}`. |
| `languageCode` | query | string | no | — |

### `dialogflow.projects.locations.agents.flows.pages.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/flows/{flowsId}/pages/{pagesId}`. |
| `force` | query | boolean | no | — |

### `dialogflow.projects.locations.agents.flows.pages.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/flows/{flowsId}/pages/{pagesId}`. |
| `languageCode` | query | string | no | — |

### `dialogflow.projects.locations.agents.flows.pages.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/flows/{flowsId}`. |
| `languageCode` | query | string | no | — |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowCxV3ListPagesResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.locations.agents.flows.pages.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/flows/{flowsId}/pages/{pagesId}`. |
| `languageCode` | query | string | no | — |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `dialogflow.projects.locations.agents.flows.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/flows/{flowsId}`. |
| `languageCode` | query | string | no | — |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `dialogflow.projects.locations.agents.flows.train` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/flows/{flowsId}`. |

### `dialogflow.projects.locations.agents.flows.transitionRouteGroups.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/flows/{flowsId}`. |
| `languageCode` | query | string | no | — |

### `dialogflow.projects.locations.agents.flows.transitionRouteGroups.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/flows/{flowsId}/transitionRouteGroups/{transitionRouteGroupsId}`. |
| `force` | query | boolean | no | — |

### `dialogflow.projects.locations.agents.flows.transitionRouteGroups.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/flows/{flowsId}/transitionRouteGroups/{transitionRouteGroupsId}`. |
| `languageCode` | query | string | no | — |

### `dialogflow.projects.locations.agents.flows.transitionRouteGroups.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/flows/{flowsId}`. |
| `languageCode` | query | string | no | — |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowCxV3ListTransitionRouteGroupsResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.locations.agents.flows.transitionRouteGroups.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}/flows/{flowsId}/transitionRouteGroups/{transitionRouteGroupsId}`. |
| `languageCode` | query | string | no | — |
| `updateMask` | query | string (google-fieldmask) | no | — |

## Notes

- Generated from the Discovery document(s) v3, v2, v3beta1, v2beta1 of `dialogflow` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/dialogflow.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v3 (revision 20261106) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/dialogflow.v3.json, v2 (revision 20261106) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/dialogflow.v2.json, v3beta1 (revision 20261106) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/dialogflow.v3beta1.json, v2beta1 (revision 20261106) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/dialogflow.v2beta1.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/dialogflow/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Regional endpoints: the Discovery documents (`dialogflow` v3 revision 20261106, v2 revision 20261106, v3beta1 revision 20261106, v2beta1 revision 20261106) each list 1 endpoint of the form `https://dialogflow.LOCATION.rep.googleapis.com/` (Regional Endpoint), for LOCATION in `us`. The method URLs above use the global host `https://dialogflow.googleapis.com/`; to send a request through one of these endpoints, replace the host with the endpoint for the resource's location (for example `https://dialogflow.us.rep.googleapis.com/`) and keep the path.
- Source: https://dialogflow.googleapis.com/$discovery/rest?version=v3, https://dialogflow.googleapis.com/$discovery/rest?version=v2, https://dialogflow.googleapis.com/$discovery/rest?version=v3beta1, https://dialogflow.googleapis.com/$discovery/rest?version=v2beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
