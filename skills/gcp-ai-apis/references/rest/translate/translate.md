---
source:
  - https://translate.googleapis.com/$discovery/rest?version=v3
  - https://translate.googleapis.com/$discovery/rest?version=v2
  - https://translate.googleapis.com/$discovery/rest?version=v3beta1
---

# Cloud Translation API REST API (translate)

## Signature / Usage

Base URL: `https://translation.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v3). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `language.detections.detect`

- Versions: v2
- `POST https://translation.googleapis.com/language/translate/v2/detect`
- Detects the language of text within a request.
- Scopes: `https://www.googleapis.com/auth/cloud-translation`, `https://www.googleapis.com/auth/cloud-platform`
- Request: [`DetectLanguageRequest` (v2)](../../rest-schemas/translate/translate.md#detectlanguagerequest-v2); Response: `DetectionsListResponse`

### `language.detections.list`

- Versions: v2
- `GET https://translation.googleapis.com/language/translate/v2/detect`
- Detects the language of text within a request.
- Scopes: `https://www.googleapis.com/auth/cloud-translation`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `DetectionsListResponse`

### `language.languages.list`

- Versions: v2
- `GET https://translation.googleapis.com/language/translate/v2/languages`
- Returns a list of supported languages for translation.
- Scopes: `https://www.googleapis.com/auth/cloud-translation`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `LanguagesListResponse`

### `translate.projects.detectLanguage`

- Versions: v3, v3beta1
- `POST https://translation.googleapis.com/v3/{+parent}:detectLanguage`
- Detects the language of text within a request.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-translation`
- Request: [`DetectLanguageRequest` (v3)](../../rest-schemas/translate/translate.md#detectlanguagerequest), [`DetectLanguageRequest` (v3beta1)](../../rest-schemas/translate/translate.md#detectlanguagerequest-v3beta1); Response: `DetectLanguageResponse`
- Request body fields that not every version has (Discovery documents): `documentInputConfig` (v3 only). Send only the fields of the version you call.

### `translate.projects.getSupportedLanguages`

- Versions: v3, v3beta1
- `GET https://translation.googleapis.com/v3/{+parent}/supportedLanguages`
- Returns a list of supported languages for translation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-translation`
- Request: —; Response: `SupportedLanguages`

### `translate.projects.locations.adaptiveMtDatasets.adaptiveMtFiles.adaptiveMtSentences.list`

- Versions: v3
- `GET https://translation.googleapis.com/v3/{+parent}/adaptiveMtSentences`
- Lists all AdaptiveMtSentences under a given file/dataset.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-translation`
- Request: —; Response: `ListAdaptiveMtSentencesResponse`

### `translate.projects.locations.adaptiveMtDatasets.adaptiveMtFiles.delete`

- Versions: v3
- `DELETE https://translation.googleapis.com/v3/{+name}`
- Deletes an AdaptiveMtFile along with its sentences.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-translation`
- Request: —; Response: `Empty`

### `translate.projects.locations.adaptiveMtDatasets.adaptiveMtFiles.get`

- Versions: v3
- `GET https://translation.googleapis.com/v3/{+name}`
- Gets and AdaptiveMtFile
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-translation`
- Request: —; Response: `AdaptiveMtFile`

### `translate.projects.locations.adaptiveMtDatasets.adaptiveMtFiles.list`

- Versions: v3
- `GET https://translation.googleapis.com/v3/{+parent}/adaptiveMtFiles`
- Lists all AdaptiveMtFiles associated to an AdaptiveMtDataset.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-translation`
- Request: —; Response: `ListAdaptiveMtFilesResponse`

### `translate.projects.locations.adaptiveMtDatasets.adaptiveMtSentences.list`

- Versions: v3
- `GET https://translation.googleapis.com/v3/{+parent}/adaptiveMtSentences`
- Lists all AdaptiveMtSentences under a given file/dataset.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-translation`
- Request: —; Response: `ListAdaptiveMtSentencesResponse`

### `translate.projects.locations.adaptiveMtDatasets.create`

- Versions: v3
- `POST https://translation.googleapis.com/v3/{+parent}/adaptiveMtDatasets`
- Creates an Adaptive MT dataset.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-translation`
- Request: `AdaptiveMtDataset`; Response: `AdaptiveMtDataset`

### `translate.projects.locations.adaptiveMtDatasets.delete`

- Versions: v3
- `DELETE https://translation.googleapis.com/v3/{+name}`
- Deletes an Adaptive MT dataset, including all its entries and associated metadata.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-translation`
- Request: —; Response: `Empty`

### `translate.projects.locations.adaptiveMtDatasets.get`

- Versions: v3
- `GET https://translation.googleapis.com/v3/{+name}`
- Gets the Adaptive MT dataset.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-translation`
- Request: —; Response: `AdaptiveMtDataset`

### `translate.projects.locations.adaptiveMtDatasets.importAdaptiveMtFile`

- Versions: v3
- `POST https://translation.googleapis.com/v3/{+parent}:importAdaptiveMtFile`
- Imports an AdaptiveMtFile and adds all of its sentences into the AdaptiveMtDataset.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-translation`
- Request: `ImportAdaptiveMtFileRequest`; Response: `ImportAdaptiveMtFileResponse`

### `translate.projects.locations.adaptiveMtDatasets.list`

- Versions: v3
- `GET https://translation.googleapis.com/v3/{+parent}/adaptiveMtDatasets`
- Lists all Adaptive MT datasets for which the caller has read permission.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-translation`
- Request: —; Response: `ListAdaptiveMtDatasetsResponse`

### `translate.projects.locations.adaptiveMtTranslate`

- Versions: v3
- `POST https://translation.googleapis.com/v3/{+parent}:adaptiveMtTranslate`
- Translate text using Adaptive MT.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-translation`
- Request: `AdaptiveMtTranslateRequest`; Response: `AdaptiveMtTranslateResponse`

### `translate.projects.locations.batchTranslateDocument`

- Versions: v3, v3beta1
- `POST https://translation.googleapis.com/v3/{+parent}:batchTranslateDocument`
- Translates a large volume of document in asynchronous batch mode. This function provides real-time output as the inputs are being processed. If caller cancels a request, the partial results (for an input file, it's all or nothing) may still be available on the specified output location. This call returns immediately and you can use google.longrunning.Operation.name to poll the status of the call.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-translation`
- Request: `BatchTranslateDocumentRequest`; Response: `Operation`

### `translate.projects.locations.batchTranslateText`

- Versions: v3, v3beta1
- `POST https://translation.googleapis.com/v3/{+parent}:batchTranslateText`
- Translates a large volume of text in asynchronous batch mode. This function provides real-time output as the inputs are being processed. If caller cancels a request, the partial results (for an input file, it's all or nothing) may still be available on the specified output location. This call returns immediately and you can use google.longrunning.Operation.name to poll the status of the call.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-translation`
- Request: `BatchTranslateTextRequest`; Response: `Operation`

### `translate.projects.locations.datasets.create`

- Versions: v3
- `POST https://translation.googleapis.com/v3/{+parent}/datasets`
- Creates a Dataset.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-translation`
- Request: `Dataset`; Response: `Operation`

### `translate.projects.locations.datasets.delete`

- Versions: v3
- `DELETE https://translation.googleapis.com/v3/{+name}`
- Deletes a dataset and all of its contents.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-translation`
- Request: —; Response: `Operation`

### `translate.projects.locations.datasets.examples.list`

- Versions: v3
- `GET https://translation.googleapis.com/v3/{+parent}/examples`
- Lists sentence pairs in the dataset.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-translation`
- Request: —; Response: `ListExamplesResponse`

### `translate.projects.locations.datasets.exportData`

- Versions: v3
- `POST https://translation.googleapis.com/v3/{+dataset}:exportData`
- Exports dataset's data to the provided output location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-translation`
- Request: `ExportDataRequest`; Response: `Operation`

### `translate.projects.locations.datasets.get`

- Versions: v3
- `GET https://translation.googleapis.com/v3/{+name}`
- Gets a Dataset.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-translation`
- Request: —; Response: `Dataset`

### `translate.projects.locations.datasets.importData`

- Versions: v3
- `POST https://translation.googleapis.com/v3/{+dataset}:importData`
- Import sentence pairs into translation Dataset.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-translation`
- Request: `ImportDataRequest`; Response: `Operation`

### `translate.projects.locations.datasets.list`

- Versions: v3
- `GET https://translation.googleapis.com/v3/{+parent}/datasets`
- Lists datasets.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-translation`
- Request: —; Response: `ListDatasetsResponse`

### `translate.projects.locations.detectLanguage`

- Versions: v3, v3beta1
- `POST https://translation.googleapis.com/v3/{+parent}:detectLanguage`
- Detects the language of text within a request.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-translation`
- Request: [`DetectLanguageRequest` (v3)](../../rest-schemas/translate/translate.md#detectlanguagerequest), [`DetectLanguageRequest` (v3beta1)](../../rest-schemas/translate/translate.md#detectlanguagerequest-v3beta1); Response: `DetectLanguageResponse`
- Request body fields that not every version has (Discovery documents): `documentInputConfig` (v3 only). Send only the fields of the version you call.

### `translate.projects.locations.get`

- Versions: v3, v3beta1
- `GET https://translation.googleapis.com/v3/{+name}`
- Gets information about a location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-translation`
- Request: —; Response: `Location`

### `translate.projects.locations.getSupportedLanguages`

- Versions: v3, v3beta1
- `GET https://translation.googleapis.com/v3/{+parent}/supportedLanguages`
- Returns a list of supported languages for translation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-translation`
- Request: —; Response: `SupportedLanguages`

### `translate.projects.locations.glossaries.create`

- Versions: v3, v3beta1
- `POST https://translation.googleapis.com/v3/{+parent}/glossaries`
- Creates a glossary and returns the long-running operation. Returns NOT_FOUND, if the project doesn't exist.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-translation`
- Request: [`Glossary` (v3)](../../rest-schemas/translate/translate.md#glossary), [`Glossary` (v3beta1)](../../rest-schemas/translate/translate.md#glossary-v3beta1); Response: `Operation`
- Request body fields that not every version has (Discovery documents): `displayName` (v3 only). Send only the fields of the version you call.

### `translate.projects.locations.glossaries.delete`

- Versions: v3, v3beta1
- `DELETE https://translation.googleapis.com/v3/{+name}`
- Deletes a glossary, or cancels glossary construction if the glossary isn't created yet. Returns NOT_FOUND, if the glossary doesn't exist.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-translation`
- Request: —; Response: `Operation`

### `translate.projects.locations.glossaries.get`

- Versions: v3, v3beta1
- `GET https://translation.googleapis.com/v3/{+name}`
- Gets a glossary. Returns NOT_FOUND, if the glossary doesn't exist.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-translation`
- Request: —; Response: [`Glossary` (v3)](../../rest-schemas/translate/translate.md#glossary), [`Glossary` (v3beta1)](../../rest-schemas/translate/translate.md#glossary-v3beta1)

### `translate.projects.locations.glossaries.glossaryEntries.create`

- Versions: v3
- `POST https://translation.googleapis.com/v3/{+parent}/glossaryEntries`
- Creates a glossary entry.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-translation`
- Request: `GlossaryEntry`; Response: `GlossaryEntry`

### `translate.projects.locations.glossaries.glossaryEntries.delete`

- Versions: v3
- `DELETE https://translation.googleapis.com/v3/{+name}`
- Deletes a single entry from the glossary
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-translation`
- Request: —; Response: `Empty`

### `translate.projects.locations.glossaries.glossaryEntries.get`

- Versions: v3
- `GET https://translation.googleapis.com/v3/{+name}`
- Gets a single glossary entry by the given id.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-translation`
- Request: —; Response: `GlossaryEntry`

### `translate.projects.locations.glossaries.glossaryEntries.list`

- Versions: v3
- `GET https://translation.googleapis.com/v3/{+parent}/glossaryEntries`
- List the entries for the glossary.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-translation`
- Request: —; Response: `ListGlossaryEntriesResponse`

### `translate.projects.locations.glossaries.glossaryEntries.patch`

- Versions: v3
- `PATCH https://translation.googleapis.com/v3/{+name}`
- Updates a glossary entry.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-translation`
- Request: `GlossaryEntry`; Response: `GlossaryEntry`

### `translate.projects.locations.glossaries.list`

- Versions: v3, v3beta1
- `GET https://translation.googleapis.com/v3/{+parent}/glossaries`
- Lists glossaries in the parent `projects/{projectsId}/locations/{locationsId}`. Returns NOT_FOUND, if the project doesn't exist. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-translation`
- Request: —; Response: [`ListGlossariesResponse`](../../rest-schemas/translate/translate.md#listglossariesresponse) (same fields in v3, v3beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `translate.projects.locations.glossaries.patch`

- Versions: v3
- `PATCH https://translation.googleapis.com/v3/{+name}`
- Updates a glossary. A LRO is used since the update can be async if the glossary's entry file is updated.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-translation`
- Request: `Glossary`; Response: `Operation`

### `translate.projects.locations.list`

- Versions: v3, v3beta1
- `GET https://translation.googleapis.com/v3/{+name}/locations`
- Lists information about the supported locations for this service. This method lists locations based on the resource scope provided in the ListLocationsRequest.name field: \* \*\*Global locations\*\*: If `name` is empty, the method lists the public locations available to all projects. \* \*\*Project-specific locations\*\*: If `name` follows the format `projects/{project}`, the method lists locations visible to that specific project. This includes public, private, or other project-specific locations enabled for the project. For gRPC and client library implementations, the resource name is passed as the `name` field. For direct service calls, the resource name is incorporated into the request path based on the specific service implementation and version.
- In the REST route above, `name` is a required path variable: set it to the project (`projects/{project}`, path pattern `^projects/[^/]+$`). The Discovery document defines no URL for the empty-`name` case in the description above.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-translation`
- Request: —; Response: `ListLocationsResponse`

### `translate.projects.locations.models.create`

- Versions: v3
- `POST https://translation.googleapis.com/v3/{+parent}/models`
- Creates a Model.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-translation`
- Request: `Model`; Response: `Operation`

### `translate.projects.locations.models.delete`

- Versions: v3
- `DELETE https://translation.googleapis.com/v3/{+name}`
- Deletes a model.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-translation`
- Request: —; Response: `Operation`

### `translate.projects.locations.models.get`

- Versions: v3
- `GET https://translation.googleapis.com/v3/{+name}`
- Gets a model.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-translation`
- Request: —; Response: `Model`

### `translate.projects.locations.models.list`

- Versions: v3
- `GET https://translation.googleapis.com/v3/{+parent}/models`
- Lists models.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-translation`
- Request: —; Response: `ListModelsResponse`

### `translate.projects.locations.operations.cancel`

- Versions: v3, v3beta1
- `POST https://translation.googleapis.com/v3/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-translation`
- Request: `CancelOperationRequest`; Response: `Empty`

### `translate.projects.locations.operations.delete`

- Versions: v3, v3beta1
- `DELETE https://translation.googleapis.com/v3/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-translation`
- Request: —; Response: `Empty`

### `translate.projects.locations.operations.get`

- Versions: v3, v3beta1
- `GET https://translation.googleapis.com/v3/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-translation`
- Request: —; Response: `Operation`

### `translate.projects.locations.operations.list`

- Versions: v3, v3beta1
- `GET https://translation.googleapis.com/v3/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-translation`
- Request: —; Response: `ListOperationsResponse`

### `translate.projects.locations.operations.wait`

- Versions: v3, v3beta1
- `POST https://translation.googleapis.com/v3/{+name}:wait`
- Waits until the specified long-running operation is done or reaches at most a specified timeout, returning the latest state. If the operation is already done, the latest state is immediately returned. If the timeout specified is greater than the default HTTP/RPC timeout, the HTTP/RPC timeout is used. If the server does not support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Note that this method is on a best-effort basis. It may return the latest state before the specified timeout (including immediately), meaning even an immediate response is no guarantee that the operation is done.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-translation`
- Request: `WaitOperationRequest`; Response: `Operation`

### `translate.projects.locations.refineText`

- Versions: v3, v3beta1
- `POST https://translation.googleapis.com/v3/{+parent}:refineText`
- Refines the input translated text to improve the quality.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-translation`
- Request: `RefineTextRequest`; Response: `RefineTextResponse`

### `translate.projects.locations.romanizeText`

- Versions: v3
- `POST https://translation.googleapis.com/v3/{+parent}:romanizeText`
- Romanize input text written in non-Latin scripts to Latin text.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-translation`
- Request: `RomanizeTextRequest`; Response: `RomanizeTextResponse`

### `translate.projects.locations.translateDocument`

- Versions: v3, v3beta1
- `POST https://translation.googleapis.com/v3/{+parent}:translateDocument`
- Translates documents in synchronous mode.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-translation`
- Request: `TranslateDocumentRequest`; Response: `TranslateDocumentResponse`

### `translate.projects.locations.translateText`

- Versions: v3, v3beta1
- `POST https://translation.googleapis.com/v3/{+parent}:translateText`
- Translates input text and returns translated text.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-translation`
- Request: [`TranslateTextRequest` (v3)](../../rest-schemas/translate/translate.md#translatetextrequest), [`TranslateTextRequest` (v3beta1)](../../rest-schemas/translate/translate.md#translatetextrequest-v3beta1); Response: `TranslateTextResponse`
- Request body fields that not every version has (Discovery documents): `transliterationConfig` (v3 only). Send only the fields of the version you call.

### `translate.projects.romanizeText`

- Versions: v3
- `POST https://translation.googleapis.com/v3/{+parent}:romanizeText`
- Romanize input text written in non-Latin scripts to Latin text.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-translation`
- Request: `RomanizeTextRequest`; Response: `RomanizeTextResponse`

### `translate.projects.translateText`

- Versions: v3, v3beta1
- `POST https://translation.googleapis.com/v3/{+parent}:translateText`
- Translates input text and returns translated text.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-translation`
- Request: [`TranslateTextRequest` (v3)](../../rest-schemas/translate/translate.md#translatetextrequest), [`TranslateTextRequest` (v3beta1)](../../rest-schemas/translate/translate.md#translatetextrequest-v3beta1); Response: `TranslateTextResponse`
- Request body fields that not every version has (Discovery documents): `transliterationConfig` (v3 only). Send only the fields of the version you call.

### `language.translations.list`

- Versions: v2
- `GET https://translation.googleapis.com/language/translate/v2`
- Translates input text, returning translated text.
- Scopes: `https://www.googleapis.com/auth/cloud-translation`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `TranslationsListResponse`

### `language.translations.translate`

- Versions: v2
- `POST https://translation.googleapis.com/language/translate/v2`
- Translates input text, returning translated text.
- Scopes: `https://www.googleapis.com/auth/cloud-translation`, `https://www.googleapis.com/auth/cloud-platform`
- Request: [`TranslateTextRequest` (v2)](../../rest-schemas/translate/translate.md#translatetextrequest-v2); Response: `TranslationsListResponse`

### Example request

Generated from the Discovery entry of `translate.projects.getSupportedLanguages` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v3/projects/PROJECT/supportedLanguages HTTP/1.1
Host: translation.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `language.detections.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `q` | query | repeated string | yes | The input text upon which to perform language detection. Repeat this parameter to perform language detection on multiple text inputs. |

### `language.languages.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `model` | query | string | no | The model type for which supported languages should be returned. |
| `target` | query | string | no | The language to use to return localized, human readable names of supported languages. |

### `translate.projects.detectLanguage` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Project or location to make a call. Must refer to a caller's project. Only models within the same region (has same location-id) can be used. Otherwise an INVALID_ARGUMENT (400) error is returned. This route takes `projects/{projectsId}` (from its `flatPath`); for `projects/{projectsId}/locations/{locationsId}`, use `translate.projects.locations.detectLanguage`. (Shortened from the Discovery description, which lists the forms of both routes; see Notes.) |

### `translate.projects.getSupportedLanguages` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Project or location to make a call. Must refer to a caller's project. Non-global location is required for AutoML models. Only models within the same region (have same location-id) can be used, otherwise an INVALID_ARGUMENT (400) error is returned. This route takes `projects/{projectsId}` (from its `flatPath`); for `projects/{projectsId}/locations/{locationsId}`, use `translate.projects.locations.getSupportedLanguages`. (Shortened from the Discovery description, which lists the forms of both routes; see Notes.) |
| `displayLanguageCode` | query | string | no | Optional. The language to use to return localized, human readable names of supported languages. If missing, then display names are not returned in a response. |
| `model` | query | string | no | Optional. Get supported languages of this model. The format depends on model type: - AutoML Translation models: `projects/{project-number-or-id}/locations/{location-id}/models/{model-id}` - General (built-in) models: `projects/{project-number-or-id}/locations/{location-id}/models/general/nmt`, Returns languages supported by the specified model. If missing, we get supported languages of Google general NMT model. |

### `translate.projects.locations.adaptiveMtDatasets.adaptiveMtFiles.adaptiveMtSentences.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Adaptive MT file from which to list the sentences. The following format lists all sentences under a file. `projects/{project}/locations/{location}/adaptiveMtDatasets/{dataset}/adaptiveMtFiles/{file}` The following format lists all sentences within a dataset. `projects/{project}/locations/{location}/adaptiveMtDatasets/{dataset}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/adaptiveMtDatasets/{adaptiveMtDatasetsId}/adaptiveMtFiles/{adaptiveMtFilesId}`. In the text, `projects/{project}/locations/{location}/adaptiveMtDatasets/{dataset}` (route of `translate.projects.locations.adaptiveMtDatasets.adaptiveMtSentences.list`) names another route, not this method (see Notes). |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | A token identifying a page of results the server should return. Typically, this is the value of ListAdaptiveMtSentencesRequest.next_page_token returned from the previous call to `ListTranslationMemories` method. The first page is returned if `page_token` is empty or missing. In the REST JSON response the field is `nextPageToken` (`ListAdaptiveMtSentencesResponse`); pass its value as `pageToken`. |

### `translate.projects.locations.adaptiveMtDatasets.adaptiveMtFiles.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the file to delete, in form of `projects/{project-number-or-id}/locations/{location_id}/adaptiveMtDatasets/{dataset}/adaptiveMtFiles/{file}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/adaptiveMtDatasets/{adaptiveMtDatasetsId}/adaptiveMtFiles/{adaptiveMtFilesId}`. |

### `translate.projects.locations.adaptiveMtDatasets.adaptiveMtFiles.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the file, in form of `projects/{project-number-or-id}/locations/{location_id}/adaptiveMtDatasets/{dataset}/adaptiveMtFiles/{file}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/adaptiveMtDatasets/{adaptiveMtDatasetsId}/adaptiveMtFiles/{adaptiveMtFilesId}`. |

### `translate.projects.locations.adaptiveMtDatasets.adaptiveMtFiles.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the dataset from which to list the Adaptive MT files. `projects/{project}/locations/{location}/adaptiveMtDatasets/{dataset}` |
| `pageSize` | query | integer (int32) | no | Optional. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results the server should return. Typically, this is the value of ListAdaptiveMtFilesResponse.next_page_token returned from the previous call to `ListAdaptiveMtFiles` method. The first page is returned if `page_token`is empty or missing. In the REST JSON response the field is `nextPageToken` (`ListAdaptiveMtFilesResponse`); pass its value as `pageToken`. |

### `translate.projects.locations.adaptiveMtDatasets.adaptiveMtSentences.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the Adaptive MT file from which to list the sentences. The following format lists all sentences under a file. `projects/{project}/locations/{location}/adaptiveMtDatasets/{dataset}/adaptiveMtFiles/{file}` The following format lists all sentences within a dataset. `projects/{project}/locations/{location}/adaptiveMtDatasets/{dataset}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/adaptiveMtDatasets/{adaptiveMtDatasetsId}`. In the text, `projects/{project}/locations/{location}/adaptiveMtDatasets/{dataset}/adaptiveMtFiles/{file}` (route of `translate.projects.locations.adaptiveMtDatasets.adaptiveMtFiles.adaptiveMtSentences.list`) names another route, not this method (see Notes). |
| `pageSize` | query | integer (int32) | no | — |
| `pageToken` | query | string | no | A token identifying a page of results the server should return. Typically, this is the value of ListAdaptiveMtSentencesRequest.next_page_token returned from the previous call to `ListTranslationMemories` method. The first page is returned if `page_token` is empty or missing. In the REST JSON response the field is `nextPageToken` (`ListAdaptiveMtSentencesResponse`); pass its value as `pageToken`. |

### `translate.projects.locations.adaptiveMtDatasets.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the parent project. In form of `projects/{project-number-or-id}/locations/{location-id}` |

### `translate.projects.locations.adaptiveMtDatasets.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the dataset. In the form of `projects/{project-number-or-id}/locations/{location-id}/adaptiveMtDatasets/{adaptive-mt-dataset-id}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/adaptiveMtDatasets/{adaptiveMtDatasetsId}`. |

### `translate.projects.locations.adaptiveMtDatasets.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the dataset. In the form of `projects/{project-number-or-id}/locations/{location-id}/adaptiveMtDatasets/{adaptive-mt-dataset-id}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/adaptiveMtDatasets/{adaptiveMtDatasetsId}`. |

### `translate.projects.locations.adaptiveMtDatasets.importAdaptiveMtFile` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the file, in form of `projects/{project-number-or-id}/locations/{location_id}/adaptiveMtDatasets/{dataset}` |

### `translate.projects.locations.adaptiveMtDatasets.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the project from which to list the Adaptive MT datasets. `projects/{project-number-or-id}/locations/{location-id}` |
| `filter` | query | string | no | Optional. An expression for filtering the results of the request. Filter is not supported yet. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. The server may return fewer results than requested. If unspecified, the server picks an appropriate default. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results the server should return. Typically, this is the value of ListAdaptiveMtDatasetsResponse.next_page_token returned from the previous call to `ListAdaptiveMtDatasets` method. The first page is returned if `page_token`is empty or missing. In the REST JSON response the field is `nextPageToken` (`ListAdaptiveMtDatasetsResponse`); pass its value as `pageToken`. |

### `translate.projects.locations.adaptiveMtTranslate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Location to make a regional call. Format: `projects/{project-number-or-id}/locations/{location-id}`. |

### `translate.projects.locations.batchTranslateDocument` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Location to make a regional call. Format: `projects/{project-number-or-id}/locations/{location-id}`. The `global` location is not supported for batch translation. Only AutoML Translation models or glossaries within the same region (have the same location-id) can be used, otherwise an INVALID_ARGUMENT (400) error is returned. |

### `translate.projects.locations.batchTranslateText` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Location to make a call. Must refer to a caller's project. Format: `projects/{project-number-or-id}/locations/{location-id}`. The `global` location is not supported for batch translation. Only AutoML Translation models or glossaries within the same region (have the same location-id) can be used, otherwise an INVALID_ARGUMENT (400) error is returned. |

### `translate.projects.locations.datasets.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `translate.projects.locations.datasets.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the dataset to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/datasets/{datasetsId}`. |

### `translate.projects.locations.datasets.examples.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the parent dataset. In form of `projects/{project-number-or-id}/locations/{location-id}/datasets/{dataset-id}` |
| `filter` | query | string | no | Optional. An expression for filtering the examples that will be returned. Example filter: \* `usage=TRAIN` |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. The server can return fewer results than requested. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results for the server to return. Typically obtained from next_page_token field in the response of a ListExamples call. In the REST JSON response the field is `nextPageToken` (`ListExamplesResponse`); pass its value as `pageToken`. |

### `translate.projects.locations.datasets.exportData` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `dataset` | path | string | yes | Required. Name of the dataset. In form of `projects/{project-number-or-id}/locations/{location-id}/datasets/{dataset-id}` |

### `translate.projects.locations.datasets.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the dataset to retrieve. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/datasets/{datasetsId}`. |

### `translate.projects.locations.datasets.importData` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `dataset` | path | string | yes | Required. Name of the dataset. In form of `projects/{project-number-or-id}/locations/{location-id}/datasets/{dataset-id}` |

### `translate.projects.locations.datasets.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the parent project. In form of `projects/{project-number-or-id}/locations/{location-id}` |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. The server can return fewer results than requested. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results for the server to return. Typically obtained from next_page_token field in the response of a ListDatasets call. In the REST JSON response the field is `nextPageToken` (`ListDatasetsResponse`); pass its value as `pageToken`. |

### `translate.projects.locations.detectLanguage` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Project or location to make a call. Must refer to a caller's project. Only models within the same region (has same location-id) can be used. Otherwise an INVALID_ARGUMENT (400) error is returned. This route takes `projects/{projectsId}/locations/{locationsId}` (from its `flatPath`); for `projects/{projectsId}`, use `translate.projects.detectLanguage`. (Shortened from the Discovery description, which lists the forms of both routes; see Notes.) |

### `translate.projects.locations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Resource name for the location. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `translate.projects.locations.getSupportedLanguages` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Project or location to make a call. Must refer to a caller's project. Non-global location is required for AutoML models. Only models within the same region (have same location-id) can be used, otherwise an INVALID_ARGUMENT (400) error is returned. This route takes `projects/{projectsId}/locations/{locationsId}` (from its `flatPath`); for `projects/{projectsId}`, use `translate.projects.getSupportedLanguages`. (Shortened from the Discovery description, which lists the forms of both routes; see Notes.) |
| `displayLanguageCode` | query | string | no | Optional. The language to use to return localized, human readable names of supported languages. If missing, then display names are not returned in a response. |
| `model` | query | string | no | Optional. Get supported languages of this model. The format depends on model type: - AutoML Translation models: `projects/{project-number-or-id}/locations/{location-id}/models/{model-id}` - General (built-in) models: `projects/{project-number-or-id}/locations/{location-id}/models/general/nmt`, Returns languages supported by the specified model. If missing, we get supported languages of Google general NMT model. |

### `translate.projects.locations.glossaries.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `translate.projects.locations.glossaries.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the glossary to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/glossaries/{glossariesId}`. |

### `translate.projects.locations.glossaries.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the glossary to retrieve. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/glossaries/{glossariesId}`. |

### `translate.projects.locations.glossaries.glossaryEntries.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the glossary to create the entry under. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/glossaries/{glossariesId}`. |

### `translate.projects.locations.glossaries.glossaryEntries.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the glossary entry to delete Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/glossaries/{glossariesId}/glossaryEntries/{glossaryEntriesId}`. |

### `translate.projects.locations.glossaries.glossaryEntries.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the glossary entry to get Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/glossaries/{glossariesId}/glossaryEntries/{glossaryEntriesId}`. |

### `translate.projects.locations.glossaries.glossaryEntries.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent glossary resource name for listing the glossary's entries. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/glossaries/{glossariesId}`. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. The server may return fewer glossary entries than requested. If unspecified, the server picks an appropriate default. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results the server should return. Typically, this is the value of \[ListGlossaryEntriesResponse.next_page_token\] returned from the previous call. The first page is returned if `page_token`is empty or missing. In the REST JSON response the field is `nextPageToken` (`ListGlossaryEntriesResponse`); pass its value as `pageToken`. |

### `translate.projects.locations.glossaries.glossaryEntries.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name of the entry. Format: `projects/*/locations/*/glossaries/*/glossaryEntries/*` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/glossaries/{glossariesId}/glossaryEntries/{glossaryEntriesId}`. |

### `translate.projects.locations.glossaries.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the project from which to list all of the glossaries. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | Optional. Filter specifying constraints of a list operation. Specify the constraint by the format of "key=value", where key must be "src" or "tgt", and the value must be a valid language code. For multiple restrictions, concatenate them by "AND" (uppercase only), such as: "src=en-US AND tgt=zh-CN". Notice that the exact match is used here, which means using 'en-US' and 'en' can lead to different results, which depends on the language code you used when you create the glossary. For the unidirectional glossaries, the "src" and "tgt" add restrictions on the source and target language code separately. For the equivalent term set glossaries, the "src" and/or "tgt" add restrictions on the term set. For example: "src=en-US AND tgt=zh-CN" will only pick the unidirectional glossaries which exactly match the source language code as "en-US" and the target language code "zh-CN", but all equivalent term set glossaries which contain "en-US" and "zh-CN" in their language set will be picked. If missing, no filtering is performed. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. The server may return fewer glossaries than requested. If unspecified, the server picks an appropriate default. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results the server should return. Typically, this is the value of \[ListGlossariesResponse.next_page_token\] returned from the previous call to `ListGlossaries` method. The first page is returned if `page_token`is empty or missing. In the REST JSON response the field is `nextPageToken` (`ListGlossariesResponse`); pass its value as `pageToken`. |

### `translate.projects.locations.glossaries.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name of the glossary. Glossary names have the form `projects/{project-number-or-id}/locations/{location-id}/glossaries/{glossary-id}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/glossaries/{glossariesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | The list of fields to be updated. Currently, only `display_name` and `input_config` are supported. In the REST URL, send each path in lowerCamelCase: `displayName`, `inputConfig` (see Notes). |

### `translate.projects.locations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource that owns the locations collection, if applicable. Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `extraLocationTypes` | query | repeated string | no | Optional. Do not use this field unless explicitly documented otherwise. This is primarily for internal usage. |
| `filter` | query | string | no | A filter to narrow down results to a preferred subset. The filtering language accepts strings like `"displayName=tokyo"`, and is documented in more detail in AIP-160 (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return. If not set, the service selects a default. |
| `pageToken` | query | string | no | A page token received from the `next_page_token` field in the response. Send that page token to receive the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListLocationsResponse`); pass its value as `pageToken`. |

### `translate.projects.locations.models.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project name, in form of `projects/{project}/locations/{location}` |

### `translate.projects.locations.models.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the model to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/models/{modelsId}`. |

### `translate.projects.locations.models.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the model to retrieve. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/models/{modelsId}`. |

### `translate.projects.locations.models.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the parent project. In form of `projects/{project-number-or-id}/locations/{location-id}` |
| `filter` | query | string | no | Optional. An expression for filtering the models that will be returned. Supported filter: `dataset_id=${dataset_id}` |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. The server can return fewer results than requested. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results for the server to return. Typically obtained from next_page_token field in the response of a ListModels call. In the REST JSON response the field is `nextPageToken` (`ListModelsResponse`); pass its value as `pageToken`. |

### `translate.projects.locations.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `translate.projects.locations.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `translate.projects.locations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `translate.projects.locations.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. For example, when `name` is set to `"projects/example/locations/-"`. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`.) The example `projects/example/locations/-` is the common `google.longrunning` text; whether this API supports `-` (reading across locations) is not documented, see Notes. |

### `translate.projects.locations.operations.wait` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to wait on. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `translate.projects.locations.refineText` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Project or location to make a call. Must refer to a caller's project. Format: `projects/{project-number-or-id}/locations/{location-id}`. For global calls, use `projects/{project-number-or-id}/locations/global` or `projects/{project-number-or-id}`. |

### `translate.projects.locations.romanizeText` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Project or location to make a call. Must refer to a caller's project. This route takes `projects/{projectsId}/locations/{locationsId}` (from its `flatPath`); for `projects/{projectsId}`, use `translate.projects.romanizeText`. (Shortened from the Discovery description, which lists the forms of both routes; see Notes.) |

### `translate.projects.locations.translateDocument` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Location to make a regional call. Format: `projects/{project-number-or-id}/locations/{location-id}`. For global calls, use `projects/{project-number-or-id}/locations/global` or `projects/{project-number-or-id}`. Non-global location is required for requests using AutoML models or custom glossaries. Models and glossaries must be within the same region (have the same location-id), otherwise an INVALID_ARGUMENT (400) error is returned. |

### `translate.projects.locations.translateText` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Project or location to make a call. Must refer to a caller's project. Non-global location is required for requests using AutoML models or custom glossaries. Models and glossaries must be within the same region (have same location-id), otherwise an INVALID_ARGUMENT (400) error is returned. This route takes `projects/{projectsId}/locations/{locationsId}` (from its `flatPath`); for `projects/{projectsId}`, use `translate.projects.translateText`. (Shortened from the Discovery description, which lists the forms of both routes; see Notes.) |

### `translate.projects.romanizeText` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Project or location to make a call. Must refer to a caller's project. This route takes `projects/{projectsId}` (from its `flatPath`); for `projects/{projectsId}/locations/{locationsId}`, use `translate.projects.locations.romanizeText`. (Shortened from the Discovery description, which lists the forms of both routes; see Notes.) |

### `translate.projects.translateText` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Project or location to make a call. Must refer to a caller's project. Non-global location is required for requests using AutoML models or custom glossaries. Models and glossaries must be within the same region (have same location-id), otherwise an INVALID_ARGUMENT (400) error is returned. This route takes `projects/{projectsId}` (from its `flatPath`); for `projects/{projectsId}/locations/{locationsId}`, use `translate.projects.locations.translateText`. (Shortened from the Discovery description, which lists the forms of both routes; see Notes.) |

### `language.translations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `q` | query | repeated string | yes | The input text to translate. Repeat this parameter to perform translation operations on multiple text inputs. |
| `target` | query | string | yes | The language to use for translation of the input text, set to one of the language codes listed in Language Support. |
| `cid` | query | repeated string | no | The customization id for translate |
| `format` | query | string enum | no | The format of the source text, in either HTML (default) or plain-text. A value of "html" indicates HTML and a value of "text" indicates plain-text. Values: `html`, `text`. |
| `model` | query | string | no | The `model` type requested for this translation. Valid values are listed in public documentation. |
| `source` | query | string | no | The language of the source text, set to one of the language codes listed in Language Support. If the source language is not specified, the API will attempt to identify the source language automatically and return it within the response. |

## Notes

- Generated from the Discovery document(s) v3, v2, v3beta1 of `translate` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/translate.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v3 (revision 20260814) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/translate.v3.json, v2 (revision 20170525) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/translate.v2.json, v3beta1 (revision 20260814) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/translate.v3beta1.json). Resources on this page: detections, languages, projects, translations.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/translate/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Corrected from the Discovery document: the description of `translate.projects.locations.glossaries.list` is "Lists glossaries in a project. Returns NOT_FOUND, if the project doesn't exist.", but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+$`, so a call covers only that parent; the summary of this method on this page names that parent.
- Shortened from the Discovery document: the methods marked "Shortened from the Discovery description, which lists the forms of both routes" share their URL template with another route, and their path-variable descriptions list the resource-name forms of both routes (for example "Must be in the format projects/{project_id}/locations/{location_id} or projects/{project_id}." or "If you are using the regionless method ... If you are using the regionalized method ..."); the table removes those sentences and gives only the form of the route in the method's `flatPath`, with the method to use for the other form.
- Not confirmed: the `returnPartialSuccess` description of the `operations.list` methods marked "is the common `google.longrunning` text" keeps the example `projects/example/locations/-` because it matches the method's `flatPath`, but the example comes from the common `google.longrunning` text, and neither the Discovery document nor the official docs used here say whether this API supports `-` in place of a location; the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise".
- Clarified from the Discovery document: where a path variable's description lists resource-name forms of several routes, the sentence "In the text, `X` names another route, not this method" names the forms whose collections differ from the method's `flatPath`; where every form in the description belongs to another route, the cell starts with the format for this method and quotes the Discovery description after it ("The Discovery description reads ..."); substituting such a form into this method's URL sends the request to the other route. The method ID in parentheses is the one method of this Discovery document whose `flatPath` has those collections and that has the same resource and verb (or the same verb, or for a single resource such as `cmekConfig` the matching `get...` / `update...` method); without one, use only the format for this method.
- Field masks in a REST URL: the descriptions list proto field names in snake_case. In a REST URL the field mask is the JSON form, and the protobuf `field_mask.proto` (tag v33.1, https://github.com/protocolbuffers/protobuf/blob/v33.1/src/google/protobuf/field_mask.proto) says under "JSON Encoding of Field Masks": "In JSON, a field mask is encoded as a single string where paths are separated by a comma. Fields name in each path are converted to/from lower-camel naming conventions.".
- Source: https://translate.googleapis.com/$discovery/rest?version=v3, https://translate.googleapis.com/$discovery/rest?version=v2, https://translate.googleapis.com/$discovery/rest?version=v3beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
