---
source:
  - https://dialogflow.googleapis.com/$discovery/rest?version=v3
  - https://dialogflow.googleapis.com/$discovery/rest?version=v2
  - https://dialogflow.googleapis.com/$discovery/rest?version=v3beta1
  - https://dialogflow.googleapis.com/$discovery/rest?version=v2beta1
---

# Dialogflow API REST API (dialogflow) (part 4/4)

## Signature / Usage

Base URL: `https://dialogflow.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v3). The URL and parameters shown for a method come from the first version on its `Versions` line, and a parameter or parameter enum value that not every listed version has is marked with its versions ("Only in ...", "Values only in some versions"; "No enum values in ..." means that the parameter lists no values in those versions); a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and the other parameter details of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `dialogflow.projects.locations.conversations.participants.list`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+parent}/participants`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowV2ListParticipantsResponse` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2listparticipantsresponse), [`GoogleCloudDialogflowV2beta1ListParticipantsResponse` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-8.md#googleclouddialogflowv2beta1listparticipantsresponse)

### `dialogflow.projects.locations.conversations.participants.patch`

- Versions: v2, v2beta1
- `PATCH https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2Participant` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2participant), [`GoogleCloudDialogflowV2beta1Participant` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-8.md#googleclouddialogflowv2beta1participant); Response: [`GoogleCloudDialogflowV2Participant` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2participant), [`GoogleCloudDialogflowV2beta1Participant` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-8.md#googleclouddialogflowv2beta1participant)
- Request body fields that not every version has (Discovery documents): `sipRecordingMediaLabel` (v2 only). Send only the fields of the version you call.

### `dialogflow.projects.locations.conversations.participants.suggestions.suggestArticles`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/suggestions:suggestArticles`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2SuggestArticlesRequest` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2suggestarticlesrequest), [`GoogleCloudDialogflowV2beta1SuggestArticlesRequest` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-9.md#googleclouddialogflowv2beta1suggestarticlesrequest); Response: [`GoogleCloudDialogflowV2SuggestArticlesResponse` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2suggestarticlesresponse), [`GoogleCloudDialogflowV2beta1SuggestArticlesResponse` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-9.md#googleclouddialogflowv2beta1suggestarticlesresponse)

### `dialogflow.projects.locations.conversations.participants.suggestions.suggestFaqAnswers`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/suggestions:suggestFaqAnswers`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2SuggestFaqAnswersRequest` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2suggestfaqanswersrequest), [`GoogleCloudDialogflowV2beta1SuggestFaqAnswersRequest` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-9.md#googleclouddialogflowv2beta1suggestfaqanswersrequest); Response: [`GoogleCloudDialogflowV2SuggestFaqAnswersResponse` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2suggestfaqanswersresponse), [`GoogleCloudDialogflowV2beta1SuggestFaqAnswersResponse` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-9.md#googleclouddialogflowv2beta1suggestfaqanswersresponse)

### `dialogflow.projects.locations.conversations.participants.suggestions.suggestKnowledgeAssist`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/suggestions:suggestKnowledgeAssist`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2SuggestKnowledgeAssistRequest` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2suggestknowledgeassistrequest), [`GoogleCloudDialogflowV2beta1SuggestKnowledgeAssistRequest` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-9.md#googleclouddialogflowv2beta1suggestknowledgeassistrequest); Response: [`GoogleCloudDialogflowV2SuggestKnowledgeAssistResponse` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2suggestknowledgeassistresponse), [`GoogleCloudDialogflowV2beta1SuggestKnowledgeAssistResponse` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-9.md#googleclouddialogflowv2beta1suggestknowledgeassistresponse)

### `dialogflow.projects.locations.conversations.participants.suggestions.suggestSmartReplies`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/suggestions:suggestSmartReplies`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2SuggestSmartRepliesRequest` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2suggestsmartrepliesrequest), [`GoogleCloudDialogflowV2beta1SuggestSmartRepliesRequest` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-9.md#googleclouddialogflowv2beta1suggestsmartrepliesrequest); Response: [`GoogleCloudDialogflowV2SuggestSmartRepliesResponse` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2suggestsmartrepliesresponse), [`GoogleCloudDialogflowV2beta1SuggestSmartRepliesResponse` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-9.md#googleclouddialogflowv2beta1suggestsmartrepliesresponse)

### `dialogflow.projects.locations.conversations.suggestions.generate`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+conversation}/suggestions:generate`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2GenerateSuggestionsRequest` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2generatesuggestionsrequest), [`GoogleCloudDialogflowV2beta1GenerateSuggestionsRequest` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1generatesuggestionsrequest); Response: [`GoogleCloudDialogflowV2GenerateSuggestionsResponse` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2generatesuggestionsresponse), [`GoogleCloudDialogflowV2beta1GenerateSuggestionsResponse` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1generatesuggestionsresponse)

### `dialogflow.projects.locations.conversations.suggestions.searchKnowledge`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+conversation}/suggestions:searchKnowledge`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2SearchKnowledgeRequest` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2searchknowledgerequest), [`GoogleCloudDialogflowV2beta1SearchKnowledgeRequest` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-8.md#googleclouddialogflowv2beta1searchknowledgerequest); Response: [`GoogleCloudDialogflowV2SearchKnowledgeResponse` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2searchknowledgeresponse), [`GoogleCloudDialogflowV2beta1SearchKnowledgeResponse` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-8.md#googleclouddialogflowv2beta1searchknowledgeresponse)

### `dialogflow.projects.locations.conversations.suggestions.suggestConversationSummary`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+conversation}/suggestions:suggestConversationSummary`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2SuggestConversationSummaryRequest` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2suggestconversationsummaryrequest), [`GoogleCloudDialogflowV2beta1SuggestConversationSummaryRequest` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-9.md#googleclouddialogflowv2beta1suggestconversationsummaryrequest); Response: [`GoogleCloudDialogflowV2SuggestConversationSummaryResponse` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2suggestconversationsummaryresponse), [`GoogleCloudDialogflowV2beta1SuggestConversationSummaryResponse` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-9.md#googleclouddialogflowv2beta1suggestconversationsummaryresponse)

### `dialogflow.projects.locations.deleteAgent`

- Versions: v2, v2beta1
- `DELETE https://dialogflow.googleapis.com/v2/{+parent}/agent`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleProtobufEmpty`

### `dialogflow.projects.locations.encryptionSpec.initialize`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+name}:initialize`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2InitializeEncryptionSpecRequest` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2initializeencryptionspecrequest), [`GoogleCloudDialogflowV2beta1InitializeEncryptionSpecRequest` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-8.md#googleclouddialogflowv2beta1initializeencryptionspecrequest); Response: `GoogleLongrunningOperation`

### `dialogflow.projects.locations.generators.create`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/generators`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2Generator` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2generator), [`GoogleCloudDialogflowV2beta1Generator` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1generator); Response: [`GoogleCloudDialogflowV2Generator` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2generator), [`GoogleCloudDialogflowV2beta1Generator` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1generator)

### `dialogflow.projects.locations.generators.delete`

- Versions: v2, v2beta1
- `DELETE https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleProtobufEmpty`

### `dialogflow.projects.locations.generators.evaluations.create`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/evaluations`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2GeneratorEvaluation` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2generatorevaluation), [`GoogleCloudDialogflowV2beta1GeneratorEvaluation` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1generatorevaluation); Response: `GoogleLongrunningOperation`

### `dialogflow.projects.locations.generators.evaluations.delete`

- Versions: v2, v2beta1
- `DELETE https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleProtobufEmpty`

### `dialogflow.projects.locations.generators.evaluations.get`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowV2GeneratorEvaluation` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2generatorevaluation), [`GoogleCloudDialogflowV2beta1GeneratorEvaluation` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1generatorevaluation)

### `dialogflow.projects.locations.generators.evaluations.list`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+parent}/evaluations`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowV2ListGeneratorEvaluationsResponse` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2listgeneratorevaluationsresponse), [`GoogleCloudDialogflowV2beta1ListGeneratorEvaluationsResponse` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-8.md#googleclouddialogflowv2beta1listgeneratorevaluationsresponse)

### `dialogflow.projects.locations.generators.get`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowV2Generator` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2generator), [`GoogleCloudDialogflowV2beta1Generator` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1generator)

### `dialogflow.projects.locations.generators.list`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+parent}/generators`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowV2ListGeneratorsResponse` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2listgeneratorsresponse), [`GoogleCloudDialogflowV2beta1ListGeneratorsResponse` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-8.md#googleclouddialogflowv2beta1listgeneratorsresponse)

### `dialogflow.projects.locations.generators.patch`

- Versions: v2, v2beta1
- `PATCH https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2Generator` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2generator), [`GoogleCloudDialogflowV2beta1Generator` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1generator); Response: [`GoogleCloudDialogflowV2Generator` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2generator), [`GoogleCloudDialogflowV2beta1Generator` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1generator)

### `dialogflow.projects.locations.get`

- Versions: v3, v2, v3beta1, v2beta1
- `GET https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleCloudLocationLocation`

### `dialogflow.projects.locations.getAgent`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+parent}/agent`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowV2Agent` (v2)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowv2agent), [`GoogleCloudDialogflowV2beta1Agent` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1agent)

### `dialogflow.projects.locations.getEncryptionSpec`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowV2EncryptionSpec` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2encryptionspec), [`GoogleCloudDialogflowV2beta1EncryptionSpec` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1encryptionspec)

### `dialogflow.projects.locations.knowledgeBases.create`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/knowledgeBases`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2KnowledgeBase` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2knowledgebase), [`GoogleCloudDialogflowV2beta1KnowledgeBase` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-8.md#googleclouddialogflowv2beta1knowledgebase); Response: [`GoogleCloudDialogflowV2KnowledgeBase` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2knowledgebase), [`GoogleCloudDialogflowV2beta1KnowledgeBase` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-8.md#googleclouddialogflowv2beta1knowledgebase)

### `dialogflow.projects.locations.knowledgeBases.delete`

- Versions: v2, v2beta1
- `DELETE https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleProtobufEmpty`

### `dialogflow.projects.locations.knowledgeBases.documents.create`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/documents`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2Document` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2document), [`GoogleCloudDialogflowV2beta1Document` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1document); Response: `GoogleLongrunningOperation`
- Request body fields that not every version has (Discovery documents): `content` (v2beta1 only). Send only the fields of the version you call.

### `dialogflow.projects.locations.knowledgeBases.documents.delete`

- Versions: v2, v2beta1
- `DELETE https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleLongrunningOperation`

### `dialogflow.projects.locations.knowledgeBases.documents.export`

- Versions: v2
- `POST https://dialogflow.googleapis.com/v2/{+name}:export`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2ExportDocumentRequest`; Response: `GoogleLongrunningOperation`

### `dialogflow.projects.locations.knowledgeBases.documents.get`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowV2Document` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2document), [`GoogleCloudDialogflowV2beta1Document` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1document)

### `dialogflow.projects.locations.knowledgeBases.documents.import`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/documents:import`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2ImportDocumentsRequest` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2importdocumentsrequest), [`GoogleCloudDialogflowV2beta1ImportDocumentsRequest` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-8.md#googleclouddialogflowv2beta1importdocumentsrequest); Response: `GoogleLongrunningOperation`

### `dialogflow.projects.locations.knowledgeBases.documents.list`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+parent}/documents`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowV2ListDocumentsResponse` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2listdocumentsresponse), [`GoogleCloudDialogflowV2beta1ListDocumentsResponse` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-8.md#googleclouddialogflowv2beta1listdocumentsresponse)

### `dialogflow.projects.locations.knowledgeBases.documents.patch`

- Versions: v2, v2beta1
- `PATCH https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2Document` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2document), [`GoogleCloudDialogflowV2beta1Document` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1document); Response: `GoogleLongrunningOperation`
- Request body fields that not every version has (Discovery documents): `content` (v2beta1 only). Send only the fields of the version you call.

### `dialogflow.projects.locations.knowledgeBases.documents.reload`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+name}:reload`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2ReloadDocumentRequest` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2reloaddocumentrequest), [`GoogleCloudDialogflowV2beta1ReloadDocumentRequest` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-8.md#googleclouddialogflowv2beta1reloaddocumentrequest); Response: `GoogleLongrunningOperation`
- Request body fields that not every version has (Discovery documents): `contentUri`, `smartMessagingPartialUpdate` (v2 only); `gcsSource` (v2beta1 only). Send only the fields of the version you call.

### `dialogflow.projects.locations.knowledgeBases.get`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowV2KnowledgeBase` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2knowledgebase), [`GoogleCloudDialogflowV2beta1KnowledgeBase` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-8.md#googleclouddialogflowv2beta1knowledgebase)

### `dialogflow.projects.locations.knowledgeBases.list`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+parent}/knowledgeBases`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowV2ListKnowledgeBasesResponse` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2listknowledgebasesresponse), [`GoogleCloudDialogflowV2beta1ListKnowledgeBasesResponse` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-8.md#googleclouddialogflowv2beta1listknowledgebasesresponse)

### `dialogflow.projects.locations.knowledgeBases.patch`

- Versions: v2, v2beta1
- `PATCH https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2KnowledgeBase` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2knowledgebase), [`GoogleCloudDialogflowV2beta1KnowledgeBase` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-8.md#googleclouddialogflowv2beta1knowledgebase); Response: [`GoogleCloudDialogflowV2KnowledgeBase` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2knowledgebase), [`GoogleCloudDialogflowV2beta1KnowledgeBase` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-8.md#googleclouddialogflowv2beta1knowledgebase)

### `dialogflow.projects.locations.list`

- Versions: v3, v2, v3beta1, v2beta1
- `GET https://dialogflow.googleapis.com/v3/{+name}/locations`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleCloudLocationListLocationsResponse`

### `dialogflow.projects.locations.operations.cancel`

- Versions: v3, v2, v3beta1, v2beta1
- `POST https://dialogflow.googleapis.com/v3/{+name}:cancel`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleProtobufEmpty`

### `dialogflow.projects.locations.operations.get`

- Versions: v3, v2, v3beta1, v2beta1
- `GET https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleLongrunningOperation`

### `dialogflow.projects.locations.operations.list`

- Versions: v3, v2, v3beta1, v2beta1
- `GET https://dialogflow.googleapis.com/v3/{+name}/operations`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `dialogflow.projects.locations.phoneNumbers.delete`

- Versions: v2beta1
- `DELETE https://dialogflow.googleapis.com/v2beta1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleCloudDialogflowV2beta1PhoneNumber`

### `dialogflow.projects.locations.phoneNumbers.list`

- Versions: v2beta1
- `GET https://dialogflow.googleapis.com/v2beta1/{+parent}/phoneNumbers`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleCloudDialogflowV2beta1ListPhoneNumbersResponse`

### `dialogflow.projects.locations.phoneNumbers.patch`

- Versions: v2beta1
- `PATCH https://dialogflow.googleapis.com/v2beta1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2beta1PhoneNumber`; Response: `GoogleCloudDialogflowV2beta1PhoneNumber`

### `dialogflow.projects.locations.phoneNumbers.undelete`

- Versions: v2beta1
- `POST https://dialogflow.googleapis.com/v2beta1/{+name}:undelete`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2beta1UndeletePhoneNumberRequest`; Response: `GoogleCloudDialogflowV2beta1PhoneNumber`

### `dialogflow.projects.locations.securitySettings.create`

- Versions: v3, v3beta1
- `POST https://dialogflow.googleapis.com/v3/{+parent}/securitySettings`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3SecuritySettings` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3securitysettings), [`GoogleCloudDialogflowCxV3beta1SecuritySettings` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1securitysettings); Response: [`GoogleCloudDialogflowCxV3SecuritySettings` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3securitysettings), [`GoogleCloudDialogflowCxV3beta1SecuritySettings` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1securitysettings)

### `dialogflow.projects.locations.securitySettings.delete`

- Versions: v3, v3beta1
- `DELETE https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleProtobufEmpty`

### `dialogflow.projects.locations.securitySettings.get`

- Versions: v3, v3beta1
- `GET https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowCxV3SecuritySettings` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3securitysettings), [`GoogleCloudDialogflowCxV3beta1SecuritySettings` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1securitysettings)

### `dialogflow.projects.locations.securitySettings.list`

- Versions: v3, v3beta1
- `GET https://dialogflow.googleapis.com/v3/{+parent}/securitySettings`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowCxV3ListSecuritySettingsResponse` (v3)](../../rest-schemas/dialogflow/dialogflow-1.md#googleclouddialogflowcxv3listsecuritysettingsresponse), [`GoogleCloudDialogflowCxV3beta1ListSecuritySettingsResponse` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-3.md#googleclouddialogflowcxv3beta1listsecuritysettingsresponse)

### `dialogflow.projects.locations.securitySettings.patch`

- Versions: v3, v3beta1
- `PATCH https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowCxV3SecuritySettings` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3securitysettings), [`GoogleCloudDialogflowCxV3beta1SecuritySettings` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1securitysettings); Response: [`GoogleCloudDialogflowCxV3SecuritySettings` (v3)](../../rest-schemas/dialogflow/dialogflow-2.md#googleclouddialogflowcxv3securitysettings), [`GoogleCloudDialogflowCxV3beta1SecuritySettings` (v3beta1)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowcxv3beta1securitysettings)

### `dialogflow.projects.locations.setAgent`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/agent`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2Agent` (v2)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowv2agent), [`GoogleCloudDialogflowV2beta1Agent` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1agent); Response: [`GoogleCloudDialogflowV2Agent` (v2)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowv2agent), [`GoogleCloudDialogflowV2beta1Agent` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1agent)

### `dialogflow.projects.locations.sipTrunks.create`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/sipTrunks`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2SipTrunk` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2siptrunk), [`GoogleCloudDialogflowV2beta1SipTrunk` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-9.md#googleclouddialogflowv2beta1siptrunk); Response: [`GoogleCloudDialogflowV2SipTrunk` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2siptrunk), [`GoogleCloudDialogflowV2beta1SipTrunk` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-9.md#googleclouddialogflowv2beta1siptrunk)

### `dialogflow.projects.locations.sipTrunks.delete`

- Versions: v2, v2beta1
- `DELETE https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleProtobufEmpty`

### `dialogflow.projects.locations.sipTrunks.get`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowV2SipTrunk` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2siptrunk), [`GoogleCloudDialogflowV2beta1SipTrunk` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-9.md#googleclouddialogflowv2beta1siptrunk)

### `dialogflow.projects.locations.sipTrunks.list`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+parent}/sipTrunks`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowV2ListSipTrunksResponse` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2listsiptrunksresponse), [`GoogleCloudDialogflowV2beta1ListSipTrunksResponse` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-8.md#googleclouddialogflowv2beta1listsiptrunksresponse)

### `dialogflow.projects.locations.sipTrunks.patch`

- Versions: v2, v2beta1
- `PATCH https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2SipTrunk` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2siptrunk), [`GoogleCloudDialogflowV2beta1SipTrunk` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-9.md#googleclouddialogflowv2beta1siptrunk); Response: [`GoogleCloudDialogflowV2SipTrunk` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2siptrunk), [`GoogleCloudDialogflowV2beta1SipTrunk` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-9.md#googleclouddialogflowv2beta1siptrunk)

### `dialogflow.projects.locations.statelessSuggestion.generate`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/statelessSuggestion:generate`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2GenerateStatelessSuggestionRequest` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2generatestatelesssuggestionrequest), [`GoogleCloudDialogflowV2beta1GenerateStatelessSuggestionRequest` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1generatestatelesssuggestionrequest); Response: [`GoogleCloudDialogflowV2GenerateStatelessSuggestionResponse` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2generatestatelesssuggestionresponse), [`GoogleCloudDialogflowV2beta1GenerateStatelessSuggestionResponse` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1generatestatelesssuggestionresponse)

### `dialogflow.projects.locations.suggestions.generateStatelessSummary`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/suggestions:generateStatelessSummary`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2GenerateStatelessSummaryRequest` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2generatestatelesssummaryrequest), [`GoogleCloudDialogflowV2beta1GenerateStatelessSummaryRequest` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1generatestatelesssummaryrequest); Response: [`GoogleCloudDialogflowV2GenerateStatelessSummaryResponse` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2generatestatelesssummaryresponse), [`GoogleCloudDialogflowV2beta1GenerateStatelessSummaryResponse` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1generatestatelesssummaryresponse)

### `dialogflow.projects.locations.suggestions.searchKnowledge`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/suggestions:searchKnowledge`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2SearchKnowledgeRequest` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2searchknowledgerequest), [`GoogleCloudDialogflowV2beta1SearchKnowledgeRequest` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-8.md#googleclouddialogflowv2beta1searchknowledgerequest); Response: [`GoogleCloudDialogflowV2SearchKnowledgeResponse` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2searchknowledgeresponse), [`GoogleCloudDialogflowV2beta1SearchKnowledgeResponse` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-8.md#googleclouddialogflowv2beta1searchknowledgeresponse)

### `dialogflow.projects.locations.tools.create`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/tools`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2Tool` (v2)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2tool), [`GoogleCloudDialogflowV2beta1Tool` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-9.md#googleclouddialogflowv2beta1tool); Response: [`GoogleCloudDialogflowV2Tool` (v2)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2tool), [`GoogleCloudDialogflowV2beta1Tool` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-9.md#googleclouddialogflowv2beta1tool)

### `dialogflow.projects.locations.tools.delete`

- Versions: v2, v2beta1
- `DELETE https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleProtobufEmpty`

### `dialogflow.projects.locations.tools.get`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowV2Tool` (v2)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2tool), [`GoogleCloudDialogflowV2beta1Tool` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-9.md#googleclouddialogflowv2beta1tool)

### `dialogflow.projects.locations.tools.list`

- Versions: v2, v2beta1
- `GET https://dialogflow.googleapis.com/v2/{+parent}/tools`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: [`GoogleCloudDialogflowV2ListToolsResponse` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2listtoolsresponse), [`GoogleCloudDialogflowV2beta1ListToolsResponse` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-8.md#googleclouddialogflowv2beta1listtoolsresponse)

### `dialogflow.projects.locations.tools.patch`

- Versions: v2, v2beta1
- `PATCH https://dialogflow.googleapis.com/v2/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2Tool` (v2)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2tool), [`GoogleCloudDialogflowV2beta1Tool` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-9.md#googleclouddialogflowv2beta1tool); Response: [`GoogleCloudDialogflowV2Tool` (v2)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2tool), [`GoogleCloudDialogflowV2beta1Tool` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-9.md#googleclouddialogflowv2beta1tool)

### `dialogflow.projects.operations.cancel`

- Versions: v3, v2, v3beta1, v2beta1
- `POST https://dialogflow.googleapis.com/v3/{+name}:cancel`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleProtobufEmpty`

### `dialogflow.projects.operations.get`

- Versions: v3, v2, v3beta1, v2beta1
- `GET https://dialogflow.googleapis.com/v3/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleLongrunningOperation`

### `dialogflow.projects.operations.list`

- Versions: v3, v2, v3beta1, v2beta1
- `GET https://dialogflow.googleapis.com/v3/{+name}/operations`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `dialogflow.projects.phoneNumbers.delete`

- Versions: v2beta1
- `DELETE https://dialogflow.googleapis.com/v2beta1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleCloudDialogflowV2beta1PhoneNumber`

### `dialogflow.projects.phoneNumbers.list`

- Versions: v2beta1
- `GET https://dialogflow.googleapis.com/v2beta1/{+parent}/phoneNumbers`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: —; Response: `GoogleCloudDialogflowV2beta1ListPhoneNumbersResponse`

### `dialogflow.projects.phoneNumbers.patch`

- Versions: v2beta1
- `PATCH https://dialogflow.googleapis.com/v2beta1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2beta1PhoneNumber`; Response: `GoogleCloudDialogflowV2beta1PhoneNumber`

### `dialogflow.projects.phoneNumbers.undelete`

- Versions: v2beta1
- `POST https://dialogflow.googleapis.com/v2beta1/{+name}:undelete`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: `GoogleCloudDialogflowV2beta1UndeletePhoneNumberRequest`; Response: `GoogleCloudDialogflowV2beta1PhoneNumber`

### `dialogflow.projects.setAgent`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/agent`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2Agent` (v2)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowv2agent), [`GoogleCloudDialogflowV2beta1Agent` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1agent); Response: [`GoogleCloudDialogflowV2Agent` (v2)](../../rest-schemas/dialogflow/dialogflow-4.md#googleclouddialogflowv2agent), [`GoogleCloudDialogflowV2beta1Agent` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1agent)

### `dialogflow.projects.suggestions.generateStatelessSummary`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/suggestions:generateStatelessSummary`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2GenerateStatelessSummaryRequest` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2generatestatelesssummaryrequest), [`GoogleCloudDialogflowV2beta1GenerateStatelessSummaryRequest` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1generatestatelesssummaryrequest); Response: [`GoogleCloudDialogflowV2GenerateStatelessSummaryResponse` (v2)](../../rest-schemas/dialogflow/dialogflow-5.md#googleclouddialogflowv2generatestatelesssummaryresponse), [`GoogleCloudDialogflowV2beta1GenerateStatelessSummaryResponse` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-7.md#googleclouddialogflowv2beta1generatestatelesssummaryresponse)

### `dialogflow.projects.suggestions.searchKnowledge`

- Versions: v2, v2beta1
- `POST https://dialogflow.googleapis.com/v2/{+parent}/suggestions:searchKnowledge`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/dialogflow`
- Request: [`GoogleCloudDialogflowV2SearchKnowledgeRequest` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2searchknowledgerequest), [`GoogleCloudDialogflowV2beta1SearchKnowledgeRequest` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-8.md#googleclouddialogflowv2beta1searchknowledgerequest); Response: [`GoogleCloudDialogflowV2SearchKnowledgeResponse` (v2)](../../rest-schemas/dialogflow/dialogflow-6.md#googleclouddialogflowv2searchknowledgeresponse), [`GoogleCloudDialogflowV2beta1SearchKnowledgeResponse` (v2beta1)](../../rest-schemas/dialogflow/dialogflow-8.md#googleclouddialogflowv2beta1searchknowledgeresponse)

### Example request

Generated from the Discovery entry of `dialogflow.projects.locations.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v3/projects/PROJECT/locations/LOCATION HTTP/1.1
Host: dialogflow.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `dialogflow.projects.locations.conversations.participants.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/conversations/{conversationsId}`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowV2ListParticipantsResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.locations.conversations.participants.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/conversations/{conversationsId}/participants/{participantsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `dialogflow.projects.locations.conversations.participants.suggestions.suggestArticles` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/conversations/{conversationsId}/participants/{participantsId}`. |

### `dialogflow.projects.locations.conversations.participants.suggestions.suggestFaqAnswers` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/conversations/{conversationsId}/participants/{participantsId}`. |

### `dialogflow.projects.locations.conversations.participants.suggestions.suggestKnowledgeAssist` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/conversations/{conversationsId}/participants/{participantsId}`. |

### `dialogflow.projects.locations.conversations.participants.suggestions.suggestSmartReplies` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/conversations/{conversationsId}/participants/{participantsId}`. |

### `dialogflow.projects.locations.conversations.suggestions.generate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `conversation` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/conversations/{conversationsId}`. |

### `dialogflow.projects.locations.conversations.suggestions.searchKnowledge` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `conversation` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/conversations/{conversationsId}`. |

### `dialogflow.projects.locations.conversations.suggestions.suggestConversationSummary` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `conversation` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/conversations/{conversationsId}`. |

### `dialogflow.projects.locations.deleteAgent` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `dialogflow.projects.locations.encryptionSpec.initialize` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/encryptionSpec`. |

### `dialogflow.projects.locations.generators.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `generatorId` | query | string | no | — |

### `dialogflow.projects.locations.generators.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/generators/{generatorsId}`. |

### `dialogflow.projects.locations.generators.evaluations.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/generators/{generatorsId}`. |

### `dialogflow.projects.locations.generators.evaluations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/generators/{generatorsId}/evaluations/{evaluationsId}`. |

### `dialogflow.projects.locations.generators.evaluations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/generators/{generatorsId}/evaluations/{evaluationsId}`. |

### `dialogflow.projects.locations.generators.evaluations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/generators/{generatorsId}`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowV2ListGeneratorEvaluationsResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.locations.generators.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/generators/{generatorsId}`. |

### `dialogflow.projects.locations.generators.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowV2ListGeneratorsResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.locations.generators.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/generators/{generatorsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `dialogflow.projects.locations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `dialogflow.projects.locations.getAgent` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `dialogflow.projects.locations.getEncryptionSpec` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/encryptionSpec`. |

### `dialogflow.projects.locations.knowledgeBases.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `dialogflow.projects.locations.knowledgeBases.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/knowledgeBases/{knowledgeBasesId}`. |
| `force` | query | boolean | no | — |

### `dialogflow.projects.locations.knowledgeBases.documents.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/knowledgeBases/{knowledgeBasesId}`. |
| `importGcsCustomMetadata` | query | boolean | no | — Only in v2beta1 (not in v2). |

### `dialogflow.projects.locations.knowledgeBases.documents.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/knowledgeBases/{knowledgeBasesId}/documents/{documentsId}`. |

### `dialogflow.projects.locations.knowledgeBases.documents.export` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/knowledgeBases/{knowledgeBasesId}/documents/{documentsId}`. |

### `dialogflow.projects.locations.knowledgeBases.documents.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/knowledgeBases/{knowledgeBasesId}/documents/{documentsId}`. |

### `dialogflow.projects.locations.knowledgeBases.documents.import` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/knowledgeBases/{knowledgeBasesId}`. |

### `dialogflow.projects.locations.knowledgeBases.documents.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/knowledgeBases/{knowledgeBasesId}`. |
| `filter` | query | string | no | — |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowV2ListDocumentsResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.locations.knowledgeBases.documents.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/knowledgeBases/{knowledgeBasesId}/documents/{documentsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `dialogflow.projects.locations.knowledgeBases.documents.reload` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/knowledgeBases/{knowledgeBasesId}/documents/{documentsId}`. |

### `dialogflow.projects.locations.knowledgeBases.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/knowledgeBases/{knowledgeBasesId}`. |

### `dialogflow.projects.locations.knowledgeBases.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | — |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowV2ListKnowledgeBasesResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.locations.knowledgeBases.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/knowledgeBases/{knowledgeBasesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `dialogflow.projects.locations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `extraLocationTypes` | query | repeated string | no | — |
| `filter` | query | string | no | — |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudLocationListLocationsResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.locations.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `dialogflow.projects.locations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `dialogflow.projects.locations.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | — |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | — |

### `dialogflow.projects.locations.phoneNumbers.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/phoneNumbers/{phoneNumbersId}`. |

### `dialogflow.projects.locations.phoneNumbers.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowV2beta1ListPhoneNumbersResponse`); pass its value as `pageToken`. |
| `showDeleted` | query | boolean | no | — |

### `dialogflow.projects.locations.phoneNumbers.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/phoneNumbers/{phoneNumbersId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `dialogflow.projects.locations.phoneNumbers.undelete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/phoneNumbers/{phoneNumbersId}`. |

### `dialogflow.projects.locations.securitySettings.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `dialogflow.projects.locations.securitySettings.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/securitySettings/{securitySettingsId}`. |

### `dialogflow.projects.locations.securitySettings.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/securitySettings/{securitySettingsId}`. |

### `dialogflow.projects.locations.securitySettings.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowCxV3ListSecuritySettingsResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.locations.securitySettings.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/securitySettings/{securitySettingsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `dialogflow.projects.locations.setAgent` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `dialogflow.projects.locations.sipTrunks.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `dialogflow.projects.locations.sipTrunks.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sipTrunks/{sipTrunksId}`. |

### `dialogflow.projects.locations.sipTrunks.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sipTrunks/{sipTrunksId}`. |

### `dialogflow.projects.locations.sipTrunks.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowV2ListSipTrunksResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.locations.sipTrunks.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/sipTrunks/{sipTrunksId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `dialogflow.projects.locations.statelessSuggestion.generate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `dialogflow.projects.locations.suggestions.generateStatelessSummary` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `dialogflow.projects.locations.suggestions.searchKnowledge` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `dialogflow.projects.locations.tools.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `toolId` | query | string | no | — |

### `dialogflow.projects.locations.tools.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/tools/{toolsId}`. |

### `dialogflow.projects.locations.tools.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/tools/{toolsId}`. |

### `dialogflow.projects.locations.tools.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowV2ListToolsResponse`); pass its value as `pageToken`. |

### `dialogflow.projects.locations.tools.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/tools/{toolsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `dialogflow.projects.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/operations/{operationsId}`. |

### `dialogflow.projects.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/operations/{operationsId}`. |

### `dialogflow.projects.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `filter` | query | string | no | — |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | — |

### `dialogflow.projects.phoneNumbers.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/phoneNumbers/{phoneNumbersId}`. |

### `dialogflow.projects.phoneNumbers.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | — In the REST JSON response the field is `nextPageToken` (`GoogleCloudDialogflowV2beta1ListPhoneNumbersResponse`); pass its value as `pageToken`. |
| `showDeleted` | query | boolean | no | — |

### `dialogflow.projects.phoneNumbers.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/phoneNumbers/{phoneNumbersId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `dialogflow.projects.phoneNumbers.undelete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}/phoneNumbers/{phoneNumbersId}`. |

### `dialogflow.projects.setAgent` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | — |

### `dialogflow.projects.suggestions.generateStatelessSummary` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}`. |

### `dialogflow.projects.suggestions.searchKnowledge` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Format for this method (from its `flatPath`): `projects/{projectsId}`. |

## Notes

- Generated from the Discovery document(s) v3, v2, v3beta1, v2beta1 of `dialogflow` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/dialogflow.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v3 (revision 20261106) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/dialogflow.v3.json, v2 (revision 20261106) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/dialogflow.v2.json, v3beta1 (revision 20261106) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/dialogflow.v3beta1.json, v2beta1 (revision 20261106) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/dialogflow.v2beta1.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/dialogflow/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Regional endpoints: the Discovery documents (`dialogflow` v3 revision 20261106, v2 revision 20261106, v3beta1 revision 20261106, v2beta1 revision 20261106) each list 1 endpoint of the form `https://dialogflow.LOCATION.rep.googleapis.com/` (Regional Endpoint), for LOCATION in `us`. The method URLs above use the global host `https://dialogflow.googleapis.com/`; to send a request through one of these endpoints, replace the host with the endpoint for the resource's location (for example `https://dialogflow.us.rep.googleapis.com/`) and keep the path.
- Source: https://dialogflow.googleapis.com/$discovery/rest?version=v3, https://dialogflow.googleapis.com/$discovery/rest?version=v2, https://dialogflow.googleapis.com/$discovery/rest?version=v3beta1, https://dialogflow.googleapis.com/$discovery/rest?version=v2beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
