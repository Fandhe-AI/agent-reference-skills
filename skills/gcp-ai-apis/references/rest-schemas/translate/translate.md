---
source:
  - https://translate.googleapis.com/$discovery/rest?version=v3
  - https://translate.googleapis.com/$discovery/rest?version=v2
  - https://translate.googleapis.com/$discovery/rest?version=v3beta1
---

# Cloud Translation API message schemas (translate)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/translate/`.

### `AdaptiveMtDataset`

- An Adaptive MT Dataset.
- Version: v3

### `AdaptiveMtFile`

- An AdaptiveMtFile.
- Version: v3

### `AdaptiveMtSentence`

- An AdaptiveMt sentence entry.
- Version: v3

### `AdaptiveMtTranslateRequest`

- The request for sending an AdaptiveMt translation query.
- Version: v3

### `AdaptiveMtTranslateResponse`

- An AdaptiveMtTranslate response.
- Version: v3

### `AdaptiveMtTranslation`

- An AdaptiveMt translation.
- Version: v3

### `BatchDocumentInputConfig`

- Input configuration for BatchTranslateDocument request.
- Version: v3 (same fields in v3beta1)

### `BatchDocumentOutputConfig`

- Output configuration for BatchTranslateDocument request.
- Version: v3 (same fields in v3beta1)

### `BatchTranslateDocumentRequest`

- The BatchTranslateDocument request.
- Version: v3 (same fields in v3beta1)

### `BatchTranslateTextRequest`

- The batch translation request.
- Version: v3 (same fields in v3beta1)

### `CancelOperationRequest`

- The request message for Operations.CancelOperation.
- Version: v3 (same fields in v3beta1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `Dataset`

- A dataset that hosts the examples (sentence pairs) used for translation models.
- Version: v3

### `DatasetInputConfig`

- Input configuration for datasets.
- Version: v3

### `DatasetOutputConfig`

- Output configuration for datasets.
- Version: v3

### `DetectLanguageRequest`

- The request message for language detection.
- Version: v3

### `DetectLanguageRequest` (v2)

- The request message for language detection.
- Version: v2

### `DetectLanguageRequest` (v3beta1)

- The request message for language detection.
- Version: v3beta1

### `DetectLanguageResponse`

- The response message for language detection.
- Version: v3 (same fields in v3beta1)

### `DetectedLanguage`

- The response message for language detection.
- Version: v3 (same fields in v3beta1)

### `DetectionsListResponse`

- Version: v2

### `DetectionsResource`

- An array of languages which we detect for the given text The most likely language list first.
- Version: v2
- Type: array; each element is an object with the fields in the table below (`[]` stands for an element of the array)

### `DocumentInputConfig`

- A document translation request input config.
- Version: v3 (same fields in v3beta1)

### `DocumentOutputConfig`

- A document translation request output config.
- Version: v3 (same fields in v3beta1)

### `DocumentTranslation`

- A translated document message.
- Version: v3 (same fields in v3beta1)

### `Empty`

- A generic empty message that you can re-use to avoid defining duplicated empty messages in your APIs. A typical example is to use it as the request or the response type of an API method. For instance: service Foo { rpc Bar(google.protobuf.Empty) returns (google.protobuf.Empty); }
- Version: v3 (same fields in v3beta1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `Example`

- A sentence pair.
- Version: v3

### `ExportDataRequest`

- Request message for ExportData.
- Version: v3

### `FileInputSource`

- An inlined file.
- Version: v3

### `GcsDestination`

- The Google Cloud Storage location for the output content.
- Version: v3 (same fields in v3beta1)

### `GcsInputSource`

- The Google Cloud Storage location for the input content.
- Version: v3

### `GcsOutputDestination`

- The Google Cloud Storage location for the output content.
- Version: v3

### `GcsSource`

- The Google Cloud Storage location for the input content.
- Version: v3 (same fields in v3beta1)

### `GetSupportedLanguagesRequest`

- The request message for discovering supported languages.
- Version: v2

### `Glossary`

- Represents a glossary built from user-provided data.
- Version: v3

### `Glossary` (v3beta1)

- Represents a glossary built from user provided data.
- Version: v3beta1

### `GlossaryConfig`

- Configures which glossary is used for a specific target language and defines options for applying that glossary.
- Version: v3

### `GlossaryEntry`

- Represents a single entry in a glossary.
- Version: v3

### `GlossaryInputConfig`

- Input configuration for glossaries.
- Version: v3 (same fields in v3beta1)

### `GlossaryTerm`

- Represents a single glossary term
- Version: v3

### `GlossaryTermsPair`

- Represents a single entry for an unidirectional glossary.
- Version: v3

### `GlossaryTermsSet`

- Represents a single entry for an equivalent term set glossary. This is used for equivalent term sets where each term can be replaced by the other terms in the set.
- Version: v3

### `ImportAdaptiveMtFileRequest`

- The request for importing an AdaptiveMt file along with its sentences.
- Version: v3

### `ImportAdaptiveMtFileResponse`

- The response for importing an AdaptiveMtFile
- Version: v3

### `ImportDataRequest`

- Request message for ImportData.
- Version: v3

### `InputConfig`

- Input configuration for BatchTranslateText request.
- Version: v3 (same fields in v3beta1)

### `InputFile`

- An input file.
- Version: v3

### `LanguageCodePair`

- Used with unidirectional glossaries.
- Version: v3 (same fields in v3beta1)

### `LanguageCodesSet`

- Used with equivalent term set glossaries.
- Version: v3 (same fields in v3beta1)

### `LanguagesListResponse`

- Version: v2

### `LanguagesResource`

- Version: v2

### `ListAdaptiveMtDatasetsResponse`

- A list of AdaptiveMtDatasets.
- Version: v3

### `ListAdaptiveMtFilesResponse`

- The response for listing all AdaptiveMt files under a given dataset.
- Version: v3

### `ListAdaptiveMtSentencesResponse`

- List AdaptiveMt sentences response.
- Version: v3

### `ListDatasetsResponse`

- Response message for ListDatasets.
- Version: v3

### `ListExamplesResponse`

- Response message for ListExamples.
- Version: v3

### `ListGlossariesResponse`

- Response message for ListGlossaries.
- Version: v3 (same fields in v3beta1)

### `ListGlossaryEntriesResponse`

- Response message for ListGlossaryEntries
- Version: v3

### `ListLocationsResponse`

- The response message for Locations.ListLocations.
- Version: v3 (same fields in v3beta1)

### `ListModelsResponse`

- Response message for ListModels.
- Version: v3

### `ListOperationsResponse`

- The response message for Operations.ListOperations.
- Version: v3 (same fields in v3beta1)

### `Location`

- A resource that represents a Google Cloud location.
- Version: v3 (same fields in v3beta1)

### `Model`

- A trained translation model.
- Version: v3

### `Operation`

- This resource represents a long-running operation that is the result of a network API call.
- Version: v3 (same fields in v3beta1)

### `OutputConfig`

- Output configuration for BatchTranslateText request.
- Version: v3 (same fields in v3beta1)

### `ReferenceSentenceConfig`

- Message of caller-provided reference configuration.
- Version: v3

### `ReferenceSentencePair`

- A pair of sentences used as reference in source and target languages.
- Version: v3

### `ReferenceSentencePairList`

- A list of reference sentence pairs.
- Version: v3

### `RefineTextRequest`

- Request message for RefineText.
- Version: v3 (same fields in v3beta1)

### `RefineTextResponse`

- Response message for RefineText.
- Version: v3 (same fields in v3beta1)

### `RefinementEntry`

- A single refinement entry for RefineTextRequest.
- Version: v3 (same fields in v3beta1)

### `Romanization`

- A single romanization response.
- Version: v3

### `RomanizeTextRequest`

- The request message for synchronous romanization.
- Version: v3

### `RomanizeTextResponse`

- The response message for synchronous romanization.
- Version: v3

### `Status`

- The `Status` type defines a logical error model that is suitable for different programming environments, including REST APIs and RPC APIs. It is used by gRPC (https://github.com/grpc). Each `Status` message contains three pieces of data: error code, error message, and error details. You can find out more about this error model and how to work with it in the API Design Guide (https://cloud.google.com/apis/design/errors).
- Version: v3 (same fields in v3beta1)

### `SupportedLanguage`

- A single supported language response corresponds to information related to one supported language.
- Version: v3 (same fields in v3beta1)

### `SupportedLanguages`

- The response message for discovering supported languages.
- Version: v3 (same fields in v3beta1)

### `TranslateDocumentRequest`

- A document translation request.
- Version: v3 (same fields in v3beta1)

### `TranslateDocumentResponse`

- A translated document response message.
- Version: v3 (same fields in v3beta1)

### `TranslateTextGlossaryConfig`

- Configures which glossary is used for a specific target language and defines options for applying that glossary.
- Version: v3 (same fields in v3beta1)

### `TranslateTextRequest`

- The request message for synchronous translation.
- Version: v3

### `TranslateTextRequest` (v2)

- The main translation request message for the Cloud Translation API.
- Version: v2

### `TranslateTextRequest` (v3beta1)

- The request message for synchronous translation.
- Version: v3beta1

### `TranslateTextResponse`

- Version: v3 (same fields in v3beta1)

### `Translation`

- A single translation response.
- Version: v3 (same fields in v3beta1)

### `TranslationsListResponse`

- The main language translation response message.
- Version: v2

### `TranslationsResource`

- Version: v2

### `TransliterationConfig`

- Configures transliteration feature on top of translation.
- Version: v3

### `WaitOperationRequest`

- The request message for Operations.WaitOperation.
- Version: v3 (same fields in v3beta1)

### Shape of `AdaptiveMtDataset`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "createTime": "string (google-datetime)",
  "displayName": "string",
  "exampleCount": "integer (int32)",
  "name": "string",
  "sourceLanguageCode": "string",
  "targetLanguageCode": "string",
  "updateTime": "string (google-datetime)"
}
```

### Example `AdaptiveMtDataset` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "createTime": "2026-01-01T00:00:00Z",
  "displayName": "",
  "exampleCount": 0,
  "name": "",
  "sourceLanguageCode": "",
  "targetLanguageCode": "",
  "updateTime": "2026-01-01T00:00:00Z"
}
```

## Options / Props

### `AdaptiveMtDataset` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when this dataset was created. |
| `displayName` | string | The name of the dataset to show in the interface. The name can be up to 32 characters long and can consist only of ASCII Latin letters A-Z and a-z, underscores (\_), and ASCII digits 0-9. |
| `exampleCount` | integer (int32) | The number of examples in the dataset. |
| `name` | string | Identifier. The resource name of the dataset, in form of `projects/{project-number-or-id}/locations/{location_id}/adaptiveMtDatasets/{dataset_id}` |
| `sourceLanguageCode` | string | The BCP-47 language code of the source language. |
| `targetLanguageCode` | string | The BCP-47 language code of the target language. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this dataset was last updated. |

### `AdaptiveMtFile` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when this file was created. |
| `displayName` | string | The file's display name. |
| `entryCount` | integer (int32) | The number of entries that the file contains. |
| `name` | string | Identifier. The resource name of the file, in form of `projects/{project-number-or-id}/locations/{location_id}/adaptiveMtDatasets/{dataset}/adaptiveMtFiles/{file}` |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this file was last updated. |

### `AdaptiveMtSentence` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when this sentence was created. |
| `name` | string | Identifier. The resource name of the file, in form of `projects/{project-number-or-id}/locations/{location_id}/adaptiveMtDatasets/{dataset}/adaptiveMtFiles/{file}/adaptiveMtSentences/{sentence}` |
| `sourceSentence` | string | Required. The source sentence. |
| `targetSentence` | string | Required. The target sentence. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this sentence was last updated. |

### `AdaptiveMtTranslateRequest` fields

| Field | Type | Description |
|---|---|---|
| `content` | `array<string>` | Required. The content of the input in string format. |
| `dataset` | string | Required. The resource name for the dataset to use for adaptive MT translation. `projects/{project}/locations/{location-id}/adaptiveMtDatasets/{dataset}` |
| `glossaryConfig` | GlossaryConfig | Optional. Glossary to be applied. The glossary must be within the same region (have the same location-id) as the model, otherwise an INVALID_ARGUMENT (400) error is returned. |
| `mimeType` | string | The format of the source text. Currently only text/plain is supported. |
| `referenceSentenceConfig` | ReferenceSentenceConfig | Configuration for caller provided reference sentences. |

### `AdaptiveMtTranslateResponse` fields

| Field | Type | Description |
|---|---|---|
| `glossaryTranslations` | `array<AdaptiveMtTranslation>` | Text translation response if a glossary is provided in the request. This could be the same as 'translation' above if no terms apply. |
| `languageCode` | string | Output only. The translation's language code. |
| `translations` | `array<AdaptiveMtTranslation>` | Output only. The translation. |

### `AdaptiveMtTranslation` fields

| Field | Type | Description |
|---|---|---|
| `translatedText` | string | Output only. The translated text. |

### `BatchDocumentInputConfig` fields

| Field | Type | Description |
|---|---|---|
| `gcsSource` | GcsSource | Google Cloud Storage location for the source input. This can be a single file (for example, `gs://translation-test/input.docx`) or a wildcard (for example, `gs://translation-test/*`). File mime type is determined based on extension. Supported mime type includes: - `pdf`, application/pdf - `docx`, application/vnd.openxmlformats-officedocument.wordprocessingml.document - `pptx`, application/vnd.openxmlformats-officedocument.presentationml.presentation - `xlsx`, application/vnd.openxmlformats-officedocument.spreadsheetml.sheet The max file size to support for `.docx`, `.pptx` and `.xlsx` is 100MB. The max file size to support for `.pdf` is 1GB and the max page limit is 1000 pages. The max file size to support for all input documents is 1GB. |

### `BatchDocumentOutputConfig` fields

| Field | Type | Description |
|---|---|---|
| `gcsDestination` | GcsDestination | Google Cloud Storage destination for output content. For every single input document (for example, gs://a/b/c.\[extension\]), we generate at most 2 \* n output files. (n is the # of target_language_codes in the BatchTranslateDocumentRequest). While the input documents are being processed, we write/update an index file `index.csv` under `gcs_destination.output_uri_prefix` (for example, gs://translation_output/index.csv) The index file is generated/updated as new files are being translated. The format is: input_document,target_language_code,translation_output,error_output, glossary_translation_output,glossary_error_output `input_document` is one file we matched using gcs_source.input_uri. `target_language_code` is provided in the request. `translation_output` contains the translations. (details provided below) `error_output` contains the error message during processing of the file. Both translations_file and errors_file could be empty strings if we have no content to output. `glossary_translation_output` and `glossary_error_output` are the translated output/error when we apply glossaries. They could also be empty if we have no content to output. Once a row is present in index.csv, the input/output matching never changes. Callers should also expect all the content in input_file are processed and ready to be consumed (that is, no partial output file is written). Since index.csv will be keeping updated during the process, please make sure there is no custom retention policy applied on the output bucket that may avoid file updating. (https://cloud.google.com/storage/docs/bucket-lock#retention-policy) The naming format of translation output files follows (for target language code \[trg\]): `translation_output`: `gs://translation_output/a_b_c_[trg]_translation.[extension]` `glossary_translation_output`: `gs://translation_test/a_b_c_[trg]_glossary_translation.[extension]`. The output document will maintain the same file format as the input document. The naming format of error output files follows (for target language code \[trg\]): `error_output`: `gs://translation_test/a_b_c_[trg]_errors.txt` `glossary_error_output`: `gs://translation_test/a_b_c_[trg]_glossary_translation.txt`. The error output is a txt file containing error details. |

### `BatchTranslateDocumentRequest` fields

| Field | Type | Description |
|---|---|---|
| `customizedAttribution` | string | Optional. This flag is to support user customized attribution. If not provided, the default is `Machine Translated by Google`. Customized attribution should follow rules in https://cloud.google.com/translate/attribution#attribution_and_logos |
| `enableRotationCorrection` | boolean | Optional. If true, enable auto rotation correction in DVS. |
| `enableShadowRemovalNativePdf` | boolean | Optional. If true, use the text removal server to remove the shadow text on background image for native pdf translation. Shadow removal feature can only be enabled when is_translate_native_pdf_only: false && pdf_native_only: false |
| `formatConversions` | `map<string, string>` | Optional. The file format conversion map that is applied to all input files. The map key is the original mime_type. The map value is the target mime_type of translated documents. Supported file format conversion includes: - `application/pdf` to `application/vnd.openxmlformats-officedocument.wordprocessingml.document` If nothing specified, output files will be in the same format as the original file. |
| `glossaries` | `map<string, TranslateTextGlossaryConfig>` | Optional. Glossaries to be applied. It's keyed by target language code. |
| `inputConfigs` | `array<BatchDocumentInputConfig>` | Required. Input configurations. The total number of files matched should be <= 100. The total content size to translate should be <= 100M Unicode codepoints. The files must use UTF-8 encoding. |
| `models` | `map<string, string>` | Optional. The models to use for translation. Map's key is target language code. Map's value is the model name. Value can be a built-in general model, or an AutoML Translation model. The value format depends on model type: - AutoML Translation models: `projects/{project-number-or-id}/locations/{location-id}/models/{model-id}` - General (built-in) models: `projects/{project-number-or-id}/locations/{location-id}/models/general/nmt`, If the map is empty or a specific model is not requested for a language pair, then default google model (nmt) is used. |
| `outputConfig` | BatchDocumentOutputConfig | Required. Output configuration. If 2 input configs match to the same file (that is, same input path), we don't generate output for duplicate inputs. |
| `pdfNativeOnly` | boolean | Optional. If true, only native pdf pages will be translated. |
| `sourceLanguageCode` | string | Required. The ISO-639 language code of the input document if known, for example, "en-US" or "sr-Latn". Supported language codes are listed in Language Support (https://cloud.google.com/translate/docs/languages). |
| `targetLanguageCodes` | `array<string>` | Required. The ISO-639 language code to use for translation of the input document. Specify up to 10 language codes here. Supported language codes are listed in Language Support (https://cloud.google.com/translate/docs/languages). |

### `BatchTranslateTextRequest` fields

| Field | Type | Description |
|---|---|---|
| `glossaries` | `map<string, TranslateTextGlossaryConfig>` | Optional. Glossaries to be applied for translation. It's keyed by target language code. |
| `inputConfigs` | `array<InputConfig>` | Required. Input configurations. The total number of files matched should be <= 100. The total content size should be <= 100M Unicode codepoints. The files must use UTF-8 encoding. |
| `labels` | `map<string, string>` | Optional. The labels with user-defined metadata for the request. Label keys and values can be no longer than 63 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. Label values are optional. Label keys must start with a letter. See https://cloud.google.com/translate/docs/advanced/labels for more information. |
| `models` | `map<string, string>` | Optional. The models to use for translation. Map's key is target language code. Map's value is model name. Value can be a built-in general model, or an AutoML Translation model. The value format depends on model type: - AutoML Translation models: `projects/{project-number-or-id}/locations/{location-id}/models/{model-id}` - General (built-in) models: `projects/{project-number-or-id}/locations/{location-id}/models/general/nmt`, If the map is empty or a specific model is not requested for a language pair, then default google model (nmt) is used. |
| `outputConfig` | OutputConfig | Required. Output configuration. If 2 input configs match to the same file (that is, same input path), we don't generate output for duplicate inputs. |
| `sourceLanguageCode` | string | Required. Source language code. Supported language codes are listed in Language Support (https://cloud.google.com/translate/docs/languages). |
| `targetLanguageCodes` | `array<string>` | Required. Specify up to 10 language codes here. Supported language codes are listed in Language Support (https://cloud.google.com/translate/docs/languages). |

### `Dataset` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when this dataset was created. |
| `displayName` | string | The name of the dataset to show in the interface. The name can be up to 32 characters long and can consist only of ASCII Latin letters A-Z and a-z, underscores (\_), and ASCII digits 0-9. |
| `exampleCount` | integer (int32) | Output only. The number of examples in the dataset. |
| `name` | string | The resource name of the dataset, in form of `projects/{project-number-or-id}/locations/{location_id}/datasets/{dataset_id}` |
| `sourceLanguageCode` | string | The BCP-47 language code of the source language. |
| `targetLanguageCode` | string | The BCP-47 language code of the target language. |
| `testExampleCount` | integer (int32) | Output only. Number of test examples (sentence pairs). |
| `trainExampleCount` | integer (int32) | Output only. Number of training examples (sentence pairs). |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this dataset was last updated. |
| `validateExampleCount` | integer (int32) | Output only. Number of validation examples (sentence pairs). |

### `DatasetInputConfig` fields

| Field | Type | Description |
|---|---|---|
| `inputFiles` | `array<InputFile>` | Files containing the sentence pairs to be imported to the dataset. |

### `DatasetOutputConfig` fields

| Field | Type | Description |
|---|---|---|
| `gcsDestination` | GcsOutputDestination | Google Cloud Storage destination to write the output. |

### `DetectLanguageRequest` fields

| Field | Type | Description |
|---|---|---|
| `content` | string | The content of the input stored as a string. |
| `documentInputConfig` | DocumentInputConfig | Optional. The document configuration of the input. |
| `labels` | `map<string, string>` | Optional. The labels with user-defined metadata for the request. Label keys and values can be no longer than 63 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. Label values are optional. Label keys must start with a letter. See https://cloud.google.com/translate/docs/advanced/labels for more information. |
| `mimeType` | string | Optional. The format of the source text, for example, "text/html", "text/plain". If left blank, the MIME type defaults to "text/html". |
| `model` | string | Optional. The language detection model to be used. Format: `projects/{project-number-or-id}/locations/{location-id}/models/language-detection/{model-id}` Only one language detection model is currently supported: `projects/{project-number-or-id}/locations/{location-id}/models/language-detection/default`. If not specified, the default model is used. |

### `DetectLanguageRequest` (v2) fields

| Field | Type | Description |
|---|---|---|
| `q` | `array<string>` | The input text upon which to perform language detection. Repeat this parameter to perform language detection on multiple text inputs. |

### `DetectLanguageRequest` (v3beta1) fields

| Field | Type | Description |
|---|---|---|
| `content` | string | The content of the input stored as a string. |
| `labels` | `map<string, string>` | Optional. The labels with user-defined metadata for the request. Label keys and values can be no longer than 63 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. Label values are optional. Label keys must start with a letter. See https://cloud.google.com/translate/docs/labels for more information. |
| `mimeType` | string | Optional. The format of the source text, for example, "text/html", "text/plain". If left blank, the MIME type defaults to "text/html". |
| `model` | string | Optional. The language detection model to be used. Format: `projects/{project-number-or-id}/locations/{location-id}/models/language-detection/{model-id}` Only one language detection model is currently supported: `projects/{project-number-or-id}/locations/{location-id}/models/language-detection/default`. If not specified, the default model is used. |

### `DetectLanguageResponse` fields

| Field | Type | Description |
|---|---|---|
| `languages` | `array<DetectedLanguage>` | The most probable language detected by the Translation API. For each request, the Translation API will always return only one result. |

### `DetectedLanguage` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | The confidence of the detection result for this language. |
| `languageCode` | string | The ISO-639 language code of the source content in the request, detected automatically. |

### `DetectionsListResponse` fields

| Field | Type | Description |
|---|---|---|
| `detections` | `array<DetectionsResource>` | A detections contains detection results of several text |

### `DetectionsResource` fields

| Field | Type | Description |
|---|---|---|
| `[].confidence` | number (float) | The confidence of the detection result of this language. |
| `[].isReliable` | boolean | A boolean to indicate is the language detection result reliable. |
| `[].language` | string | The language we detected. |

### `DocumentInputConfig` fields

| Field | Type | Description |
|---|---|---|
| `content` | string (byte) | Document's content represented as a stream of bytes. |
| `gcsSource` | GcsSource | Google Cloud Storage location. This must be a single file. For example: gs://example_bucket/example_file.pdf |
| `mimeType` | string | Specifies the input document's mime_type. If not specified it will be determined using the file extension for gcs_source provided files. For a file provided through bytes content the mime_type must be provided. Currently supported mime types are: - application/pdf - application/vnd.openxmlformats-officedocument.wordprocessingml.document - application/vnd.openxmlformats-officedocument.presentationml.presentation - application/vnd.openxmlformats-officedocument.spreadsheetml.sheet |

### `DocumentOutputConfig` fields

| Field | Type | Description |
|---|---|---|
| `gcsDestination` | GcsDestination | Optional. Google Cloud Storage destination for the translation output, e.g., `gs://my_bucket/my_directory/`. The destination directory provided does not have to be empty, but the bucket must exist. If a file with the same name as the output file already exists in the destination an error will be returned. For a DocumentInputConfig.contents provided document, the output file will have the name "output\_\[trg\]\_translations.\[ext\]", where - \[trg\] corresponds to the translated file's language code, - \[ext\] corresponds to the translated file's extension according to its mime type. For a DocumentInputConfig.gcs_uri provided document, the output file will have a name according to its URI. For example: an input file with URI: `gs://a/b/c.[extension]` stored in a gcs_destination bucket with name "my_bucket" will have an output URI: `gs://my_bucket/a_b_c_[trg]_translations.[ext]`, where - \[trg\] corresponds to the translated file's language code, - \[ext\] corresponds to the translated file's extension according to its mime type. If the document was directly provided through the request, then the output document will have the format: `gs://my_bucket/translated_document_[trg]_translations.[ext]`, where - \[trg\] corresponds to the translated file's language code, - \[ext\] corresponds to the translated file's extension according to its mime type. If a glossary was provided, then the output URI for the glossary translation will be equal to the default output URI but have `glossary_translations` instead of `translations`. For the previous example, its glossary URI would be: `gs://my_bucket/a_b_c_[trg]_glossary_translations.[ext]`. Thus the max number of output files will be 2 (Translated document, Glossary translated document). Callers should expect no partial outputs. If there is any error during document translation, no output will be stored in the Cloud Storage bucket. |
| `mimeType` | string | Optional. Specifies the translated document's mime_type. If not specified, the translated file's mime type will be the same as the input file's mime type. Currently only support the output mime type to be the same as input mime type. - application/pdf - application/vnd.openxmlformats-officedocument.wordprocessingml.document - application/vnd.openxmlformats-officedocument.presentationml.presentation - application/vnd.openxmlformats-officedocument.spreadsheetml.sheet |

### `DocumentTranslation` fields

| Field | Type | Description |
|---|---|---|
| `byteStreamOutputs` | `array<string (byte)>` | The array of translated documents. It is expected to be size 1 for now. We may produce multiple translated documents in the future for other type of file formats. |
| `detectedLanguageCode` | string | The detected language for the input document. If the user did not provide the source language for the input document, this field will have the language code automatically detected. If the source language was passed, auto-detection of the language does not occur and this field is empty. |
| `mimeType` | string | The translated document's mime type. |

### `Example` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Output only. The resource name of the example, in form of `projects/{project-number-or-id}/locations/{location_id}/datasets/{dataset_id}/examples/{example_id}` |
| `sourceText` | string | Sentence in source language. |
| `targetText` | string | Sentence in target language. |
| `usage` | string | Output only. Usage of the sentence pair. Options are TRAIN\|VALIDATION\|TEST. |

### `ExportDataRequest` fields

| Field | Type | Description |
|---|---|---|
| `outputConfig` | DatasetOutputConfig | Required. The config for the output content. |

### `FileInputSource` fields

| Field | Type | Description |
|---|---|---|
| `content` | string (byte) | Required. The file's byte contents. |
| `displayName` | string | Required. The file's display name. |
| `mimeType` | string | Required. The file's mime type. |

### `GcsDestination` fields

| Field | Type | Description |
|---|---|---|
| `outputUriPrefix` | string | Required. The bucket used in 'output_uri_prefix' must exist and there must be no files under 'output_uri_prefix'. 'output_uri_prefix' must end with "/" and start with "gs://". One 'output_uri_prefix' can only be used by one batch translation job at a time. Otherwise an INVALID_ARGUMENT (400) error is returned. |

### `GcsInputSource` fields

| Field | Type | Description |
|---|---|---|
| `inputUri` | string | Required. Source data URI. For example, `gs://my_bucket/my_object`. |

### `GcsOutputDestination` fields

| Field | Type | Description |
|---|---|---|
| `outputUriPrefix` | string | Required. Google Cloud Storage URI to output directory. For example, `gs://bucket/directory`. The requesting user must have write permission to the bucket. The directory will be created if it doesn't exist. |

### `GcsSource` fields

| Field | Type | Description |
|---|---|---|
| `inputUri` | string | Required. Source data URI. For example, `gs://my_bucket/my_object`. |

### `GetSupportedLanguagesRequest` fields

| Field | Type | Description |
|---|---|---|
| `target` | string | The language to use to return localized, human readable names of supported languages. |

### `Glossary` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | Optional. The display name of the glossary. |
| `endTime` | string (google-datetime) | Output only. When the glossary creation was finished. |
| `entryCount` | integer (int32) | Output only. The number of entries defined in the glossary. |
| `inputConfig` | GlossaryInputConfig | Required. Provides examples to build the glossary from. Total glossary must not exceed 10M Unicode codepoints. |
| `languageCodesSet` | LanguageCodesSet | Used with equivalent term set glossaries. |
| `languagePair` | LanguageCodePair | Used with unidirectional glossaries. |
| `name` | string | Identifier. The resource name of the glossary. Glossary names have the form `projects/{project-number-or-id}/locations/{location-id}/glossaries/{glossary-id}`. |
| `submitTime` | string (google-datetime) | Output only. When CreateGlossary was called. |

### `Glossary` (v3beta1) fields

| Field | Type | Description |
|---|---|---|
| `endTime` | string (google-datetime) | Output only. When the glossary creation was finished. |
| `entryCount` | integer (int32) | Output only. The number of entries defined in the glossary. |
| `inputConfig` | GlossaryInputConfig | Required. Provides examples to build the glossary from. Total glossary must not exceed 10M Unicode codepoints. |
| `languageCodesSet` | LanguageCodesSet | Used with equivalent term set glossaries. |
| `languagePair` | LanguageCodePair | Used with unidirectional glossaries. |
| `name` | string | Required. The resource name of the glossary. Glossary names have the form `projects/{project-number-or-id}/locations/{location-id}/glossaries/{glossary-id}`. |
| `submitTime` | string (google-datetime) | Output only. When CreateGlossary was called. |

### `GlossaryConfig` fields

| Field | Type | Description |
|---|---|---|
| `contextualTranslationEnabled` | boolean | Optional. If set to true, the glossary will be used for contextual translation. |
| `glossary` | string | Required. The `glossary` to be applied for this translation. The format depends on the glossary: - User-provided custom glossary: `projects/{project-number-or-id}/locations/{location-id}/glossaries/{glossary-id}` |
| `ignoreCase` | boolean | Optional. Indicates match is case insensitive. The default value is `false` if missing. |

### `GlossaryEntry` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Describes the glossary entry. |
| `name` | string | Identifier. The resource name of the entry. Format: `projects/*/locations/*/glossaries/*/glossaryEntries/*` |
| `termsPair` | GlossaryTermsPair | Used for an unidirectional glossary. |
| `termsSet` | GlossaryTermsSet | Used for an equivalent term sets glossary. |

### `GlossaryInputConfig` fields

| Field | Type | Description |
|---|---|---|
| `gcsSource` | GcsSource | Required. Google Cloud Storage location of glossary data. File format is determined based on the filename extension. API returns \[google.rpc.Code.INVALID_ARGUMENT\] for unsupported URI-s and file formats. Wildcards are not allowed. This must be a single file in one of the following formats: For unidirectional glossaries: - TSV/CSV (`.tsv`/`.csv`): Two column file, tab- or comma-separated. The first column is source text. The second column is target text. No headers in this file. The first row contains data and not column names. - TMX (`.tmx`): TMX file with parallel data defining source/target term pairs. For equivalent term sets glossaries: - CSV (`.csv`): Multi-column CSV file defining equivalent glossary terms in multiple languages. See documentation for more information - glossaries (https://cloud.google.com/translate/docs/advanced/glossary). |

### `GlossaryTerm` fields

| Field | Type | Description |
|---|---|---|
| `languageCode` | string | The language for this glossary term. |
| `text` | string | The text for the glossary term. |

### `GlossaryTermsPair` fields

| Field | Type | Description |
|---|---|---|
| `sourceTerm` | GlossaryTerm | The source term is the term that will get match in the text, |
| `targetTerm` | GlossaryTerm | The term that will replace the match source term. |

### `GlossaryTermsSet` fields

| Field | Type | Description |
|---|---|---|
| `terms` | `array<GlossaryTerm>` | Each term in the set represents a term that can be replaced by the other terms. |

### `ImportAdaptiveMtFileRequest` fields

| Field | Type | Description |
|---|---|---|
| `fileInputSource` | FileInputSource | Inline file source. |
| `gcsInputSource` | GcsInputSource | Google Cloud Storage file source. |

### `ImportAdaptiveMtFileResponse` fields

| Field | Type | Description |
|---|---|---|
| `adaptiveMtFile` | AdaptiveMtFile | Output only. The Adaptive MT file that was imported. |

### `ImportDataRequest` fields

| Field | Type | Description |
|---|---|---|
| `inputConfig` | DatasetInputConfig | Required. The config for the input content. |

### `InputConfig` fields

| Field | Type | Description |
|---|---|---|
| `gcsSource` | GcsSource | Required. Google Cloud Storage location for the source input. This can be a single file (for example, `gs://translation-test/input.tsv`) or a wildcard (for example, `gs://translation-test/*`). If a file extension is `.tsv`, it can contain either one or two columns. The first column (optional) is the id of the text request. If the first column is missing, we use the row number (0-based) from the input file as the ID in the output file. The second column is the actual text to be translated. We recommend each row be <= 10K Unicode codepoints, otherwise an error might be returned. Note that the input tsv must be RFC 4180 compliant. You could use https://github.com/Clever/csvlint to check potential formatting errors in your tsv file. csvlint --delimiter='\t' your_input_file.tsv The other supported file extensions are `.txt` or `.html`, which is treated as a single large chunk of text. |
| `mimeType` | string | Optional. Can be "text/plain" or "text/html". For `.tsv`, "text/html" is used if mime_type is missing. For `.html`, this field must be "text/html" or empty. For `.txt`, this field must be "text/plain" or empty. |

### `InputFile` fields

| Field | Type | Description |
|---|---|---|
| `gcsSource` | GcsInputSource | Google Cloud Storage file source. |
| `usage` | string | Optional. Usage of the file contents. Options are TRAIN\|VALIDATION\|TEST, or UNASSIGNED (by default) for auto split. |

### `LanguageCodePair` fields

| Field | Type | Description |
|---|---|---|
| `sourceLanguageCode` | string | Required. The ISO-639 language code of the input text, for example, "en-US". Expected to be an exact match for GlossaryTerm.language_code. |
| `targetLanguageCode` | string | Required. The ISO-639 language code for translation output, for example, "zh-CN". Expected to be an exact match for GlossaryTerm.language_code. |

### `LanguageCodesSet` fields

| Field | Type | Description |
|---|---|---|
| `languageCodes` | `array<string>` | Optional. The ISO-639 language code(s) for terms defined in the glossary. All entries are unique. The list contains at least two entries. Expected to be an exact match for GlossaryTerm.language_code. |

### `LanguagesListResponse` fields

| Field | Type | Description |
|---|---|---|
| `languages` | `array<LanguagesResource>` | List of source/target languages supported by the translation API. If target parameter is unspecified, the list is sorted by the ASCII code point order of the language code. If target parameter is specified, the list is sorted by the collation order of the language name in the target language. |

### `LanguagesResource` fields

| Field | Type | Description |
|---|---|---|
| `language` | string | Supported language code, generally consisting of its ISO 639-1 identifier. (E.g. 'en', 'ja'). In certain cases, BCP-47 codes including language + region identifiers are returned (e.g. 'zh-TW' and 'zh-CH') |
| `name` | string | Human readable name of the language localized to the target language. |

### `ListAdaptiveMtDatasetsResponse` fields

| Field | Type | Description |
|---|---|---|
| `adaptiveMtDatasets` | `array<AdaptiveMtDataset>` | Output only. A list of Adaptive MT datasets. |
| `nextPageToken` | string | Optional. A token to retrieve a page of results. Pass this value in the \[ListAdaptiveMtDatasetsRequest.page_token\] field in the subsequent call to `ListAdaptiveMtDatasets` method to retrieve the next page of results. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `ListAdaptiveMtFilesResponse` fields

| Field | Type | Description |
|---|---|---|
| `adaptiveMtFiles` | `array<AdaptiveMtFile>` | Output only. The Adaptive MT files. |
| `nextPageToken` | string | Optional. A token to retrieve a page of results. Pass this value in the ListAdaptiveMtFilesRequest.page_token field in the subsequent call to `ListAdaptiveMtFiles` method to retrieve the next page of results. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `ListAdaptiveMtSentencesResponse` fields

| Field | Type | Description |
|---|---|---|
| `adaptiveMtSentences` | `array<AdaptiveMtSentence>` | Output only. The list of AdaptiveMtSentences. |
| `nextPageToken` | string | Optional. |

### `ListDatasetsResponse` fields

| Field | Type | Description |
|---|---|---|
| `datasets` | `array<Dataset>` | The datasets read. |
| `nextPageToken` | string | A token to retrieve next page of results. Pass this token to the page_token field in the ListDatasetsRequest to obtain the corresponding page. |

### `ListExamplesResponse` fields

| Field | Type | Description |
|---|---|---|
| `examples` | `array<Example>` | The sentence pairs. |
| `nextPageToken` | string | A token to retrieve next page of results. Pass this token to the page_token field in the ListExamplesRequest to obtain the corresponding page. |

### `ListGlossariesResponse` fields

| Field | Type | Description |
|---|---|---|
| `glossaries` | `array<Glossary>` (definitions by version: [`Glossary` (v3)](#glossary), [`Glossary` (v3beta1)](#glossary-v3beta1)) | The list of glossaries for a project. |
| `nextPageToken` | string | A token to retrieve a page of results. Pass this value in the \[ListGlossariesRequest.page_token\] field in the subsequent call to `ListGlossaries` method to retrieve the next page of results. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `ListGlossaryEntriesResponse` fields

| Field | Type | Description |
|---|---|---|
| `glossaryEntries` | `array<GlossaryEntry>` | Optional. The Glossary Entries |
| `nextPageToken` | string | Optional. A token to retrieve a page of results. Pass this value in the \[ListGLossaryEntriesRequest.page_token\] field in the subsequent calls. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `ListLocationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `locations` | `array<Location>` | A list of locations that matches the specified filter in the request. |
| `nextPageToken` | string | The standard List next-page token. |

### `ListModelsResponse` fields

| Field | Type | Description |
|---|---|---|
| `models` | `array<Model>` | The models read. |
| `nextPageToken` | string | A token to retrieve next page of results. Pass this token to the page_token field in the ListModelsRequest to obtain the corresponding page. |

### `ListOperationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | The standard List next-page token. |
| `operations` | `array<Operation>` | A list of operations that matches the specified filter in the request. |
| `unreachable` | `array<string>` | Unordered list. Unreachable resources. Populated when the request sets `ListOperationsRequest.return_partial_success` and reads across collections. For example, when attempting to list all resources across all supported locations. |

### `Location` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | The friendly name for this location, typically a nearby city name. For example, "Tokyo". |
| `labels` | `map<string, string>` | Cross-service attributes for the location. For example {"cloud.googleapis.com/region": "us-east1"} |
| `locationId` | string | The canonical id for this location. For example: `"us-east1"`. |
| `metadata` | `map<string, any>` | Service-specific metadata. For example the available capacity at the given location. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `name` | string | Resource name for the location, which may vary between implementations. For example: `"projects/example-project/locations/us-east1"` |

### `Model` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when the model resource was created, which is also when the training started. |
| `dataset` | string | Required. The dataset from which the model is trained, in form of `projects/{project-number-or-id}/locations/{location_id}/datasets/{dataset_id}` |
| `displayName` | string | The name of the model to show in the interface. The name can be up to 32 characters long and can consist only of ASCII Latin letters A-Z and a-z, underscores (\_), and ASCII digits 0-9. |
| `name` | string | The resource name of the model, in form of `projects/{project-number-or-id}/locations/{location_id}/models/{model_id}` |
| `sourceLanguageCode` | string | Output only. The BCP-47 language code of the source language. |
| `targetLanguageCode` | string | Output only. The BCP-47 language code of the target language. |
| `testExampleCount` | integer (int32) | Output only. Number of examples (sentence pairs) used to test the model. |
| `trainExampleCount` | integer (int32) | Output only. Number of examples (sentence pairs) used to train the model. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this model was last updated. |
| `validateExampleCount` | integer (int32) | Output only. Number of examples (sentence pairs) used to validate the model. |

### `Operation` fields

| Field | Type | Description |
|---|---|---|
| `done` | boolean | If the value is `false`, it means the operation is still in progress. If `true`, the operation is completed, and either `error` or `response` is available. |
| `error` | Status | The error result of the operation in case of failure or cancellation. |
| `metadata` | `map<string, any>` | Service-specific metadata associated with the operation. It typically contains progress information and common metadata such as create time. Some services might not provide such metadata. Any method that returns a long-running operation should document the metadata type, if any. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `name` | string | The server-assigned name, which is only unique within the same service that originally returns it. If you use the default HTTP mapping, the `name` should be a resource name ending with `operations/{unique_id}`. |
| `response` | `map<string, any>` | The normal, successful response of the operation. If the original method returns no data on success, such as `Delete`, the response is `google.protobuf.Empty`. If the original method is standard `Get`/`Create`/`Update`, the response should be the resource. For other methods, the response should have the type `XxxResponse`, where `Xxx` is the original method name. For example, if the original method name is `TakeSnapshot()`, the inferred response type is `TakeSnapshotResponse`. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |

### `OutputConfig` fields

| Field | Type | Description |
|---|---|---|
| `gcsDestination` | GcsDestination | Google Cloud Storage destination for output content. For every single input file (for example, gs://a/b/c.\[extension\]), we generate at most 2 \* n output files. (n is the # of target_language_codes in the BatchTranslateTextRequest). Output files (tsv) generated are compliant with RFC 4180 except that record delimiters are '\n' instead of '\r\n'. We don't provide any way to change record delimiters. While the input files are being processed, we write/update an index file 'index.csv' under 'output_uri_prefix' (for example, gs://translation-test/index.csv) The index file is generated/updated as new files are being translated. The format is: input_file,target_language_code,translations_file,errors_file, glossary_translations_file,glossary_errors_file input_file is one file we matched using gcs_source.input_uri. target_language_code is provided in the request. translations_file contains the translations. (details provided below) errors_file contains the errors during processing of the file. (details below). Both translations_file and errors_file could be empty strings if we have no content to output. glossary_translations_file and glossary_errors_file are always empty strings if the input_file is tsv. They could also be empty if we have no content to output. Once a row is present in index.csv, the input/output matching never changes. Callers should also expect all the content in input_file are processed and ready to be consumed (that is, no partial output file is written). Since index.csv will be keeping updated during the process, please make sure there is no custom retention policy applied on the output bucket that may avoid file updating. (https://cloud.google.com/storage/docs/bucket-lock#retention-policy) The format of translations_file (for target language code 'trg') is: `gs://translation_test/a_b_c_'trg'_translations.[extension]` If the input file extension is tsv, the output has the following columns: Column 1: ID of the request provided in the input, if it's not provided in the input, then the input row number is used (0-based). Column 2: source sentence. Column 3: translation without applying a glossary. Empty string if there is an error. Column 4 (only present if a glossary is provided in the request): translation after applying the glossary. Empty string if there is an error applying the glossary. Could be same string as column 3 if there is no glossary applied. If input file extension is a txt or html, the translation is directly written to the output file. If glossary is requested, a separate glossary_translations_file has format of `gs://translation_test/a_b_c_'trg'_glossary_translations.[extension]` The format of errors file (for target language code 'trg') is: `gs://translation_test/a_b_c_'trg'_errors.[extension]` If the input file extension is tsv, errors_file contains the following: Column 1: ID of the request provided in the input, if it's not provided in the input, then the input row number is used (0-based). Column 2: source sentence. Column 3: Error detail for the translation. Could be empty. Column 4 (only present if a glossary is provided in the request): Error when applying the glossary. If the input file extension is txt or html, glossary_error_file will be generated that contains error details. glossary_error_file has format of `gs://translation_test/a_b_c_'trg'_glossary_errors.[extension]` |

### `ReferenceSentenceConfig` fields

| Field | Type | Description |
|---|---|---|
| `referenceSentencePairLists` | `array<ReferenceSentencePairList>` | Reference sentences pair lists. Each list will be used as the references to translate the sentence under "content" field at the corresponding index. Length of the list is required to be equal to the length of "content" field. |
| `sourceLanguageCode` | string | Source language code. |
| `targetLanguageCode` | string | Target language code. |

### `ReferenceSentencePair` fields

| Field | Type | Description |
|---|---|---|
| `sourceSentence` | string | Source sentence in the sentence pair. |
| `targetSentence` | string | Target sentence in the sentence pair. |

### `ReferenceSentencePairList` fields

| Field | Type | Description |
|---|---|---|
| `referenceSentencePairs` | `array<ReferenceSentencePair>` | Reference sentence pairs. |

### `RefineTextRequest` fields

| Field | Type | Description |
|---|---|---|
| `refinementEntries` | `array<RefinementEntry>` | Required. The source texts and original translations in the source and target languages. |
| `sourceLanguageCode` | string | Required. The BCP-47 language code of the source text in the request, for example, "en-US". |
| `targetLanguageCode` | string | Required. The BCP-47 language code for translation output, for example, "zh-CN". |

### `RefineTextResponse` fields

| Field | Type | Description |
|---|---|---|
| `refinedTranslations` | `array<string>` | The refined translations obtained from the original translations. |

### `RefinementEntry` fields

| Field | Type | Description |
|---|---|---|
| `originalTranslation` | string | Required. The original translation of the source text. |
| `sourceText` | string | Required. The source text to be refined. |

### `Romanization` fields

| Field | Type | Description |
|---|---|---|
| `detectedLanguageCode` | string | The ISO-639 language code of source text in the initial request, detected automatically, if no source language was passed within the initial request. If the source language was passed, auto-detection of the language does not occur and this field is empty. |
| `romanizedText` | string | Romanized text. If an error occurs during romanization, this field might be excluded from the response. |

### `RomanizeTextRequest` fields

| Field | Type | Description |
|---|---|---|
| `contents` | `array<string>` | Required. The content of the input in string format. |
| `sourceLanguageCode` | string | Optional. The ISO-639 language code of the input text if known, for example, "hi" or "zh". Supported language codes are listed in Language Support (https://cloud.google.com/translate/docs/languages#roman). If the source language isn't specified, the API attempts to identify the source language automatically and returns the source language for each content in the response. |

### `RomanizeTextResponse` fields

| Field | Type | Description |
|---|---|---|
| `romanizations` | `array<Romanization>` | Text romanization responses. This field has the same length as `contents`. |

### `Status` fields

| Field | Type | Description |
|---|---|---|
| `code` | integer (int32) | The status code, which should be an enum value of google.rpc.Code. |
| `details` | `array<map<string, any>>` | A list of messages that carry the error details. There is a common set of message types for APIs to use. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `message` | string | A developer-facing error message, which should be in English. Any user-facing error message should be localized and sent in the google.rpc.Status.details field, or localized by the client. |

### `SupportedLanguage` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | Human-readable name of the language localized in the display language specified in the request. |
| `languageCode` | string | Supported language code, generally consisting of its ISO 639-1 identifier, for example, 'en', 'ja'. In certain cases, ISO-639 codes including language and region identifiers are returned (for example, 'zh-TW' and 'zh-CN'). |
| `supportSource` | boolean | Can be used as a source language. |
| `supportTarget` | boolean | Can be used as a target language. |

### `SupportedLanguages` fields

| Field | Type | Description |
|---|---|---|
| `languages` | `array<SupportedLanguage>` | A list of supported language responses. This list contains an entry for each language the Translation API supports. |

### `TranslateDocumentRequest` fields

| Field | Type | Description |
|---|---|---|
| `customizedAttribution` | string | Optional. This flag is to support user customized attribution. If not provided, the default is `Machine Translated by Google`. Customized attribution should follow rules in https://cloud.google.com/translate/attribution#attribution_and_logos |
| `documentInputConfig` | DocumentInputConfig | Required. Input configurations. |
| `documentOutputConfig` | DocumentOutputConfig | Optional. Output configurations. Defines if the output file should be stored within Cloud Storage as well as the desired output format. If not provided the translated file will only be returned through a byte-stream and its output mime type will be the same as the input file's mime type. |
| `enableRotationCorrection` | boolean | Optional. If true, enable auto rotation correction in DVS. |
| `enableShadowRemovalNativePdf` | boolean | Optional. If true, use the text removal server to remove the shadow text on background image for native pdf translation. Shadow removal feature can only be enabled when is_translate_native_pdf_only: false && pdf_native_only: false |
| `glossaryConfig` | TranslateTextGlossaryConfig | Optional. Glossary to be applied. The glossary must be within the same region (have the same location-id) as the model, otherwise an INVALID_ARGUMENT (400) error is returned. |
| `isTranslateNativePdfOnly` | boolean | Optional. is_translate_native_pdf_only field for external customers. If true, the page limit of online native pdf translation is 300 and only native pdf pages will be translated. |
| `labels` | `map<string, string>` | Optional. The labels with user-defined metadata for the request. Label keys and values can be no longer than 63 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. Label values are optional. Label keys must start with a letter. See https://cloud.google.com/translate/docs/advanced/labels for more information. |
| `model` | string | Optional. The `model` type requested for this translation. The format depends on model type: - AutoML Translation models: `projects/{project-number-or-id}/locations/{location-id}/models/{model-id}` - General (built-in) models: `projects/{project-number-or-id}/locations/{location-id}/models/general/nmt`, If not provided, the default Google model (NMT) will be used for translation. |
| `sourceLanguageCode` | string | Optional. The ISO-639 language code of the input document if known, for example, "en-US" or "sr-Latn". Supported language codes are listed in Language Support (https://cloud.google.com/translate/docs/languages). If the source language isn't specified, the API attempts to identify the source language automatically and returns the source language within the response. Source language must be specified if the request contains a glossary or a custom model. |
| `targetLanguageCode` | string | Required. The ISO-639 language code to use for translation of the input document, set to one of the language codes listed in Language Support (https://cloud.google.com/translate/docs/languages). |

### `TranslateDocumentResponse` fields

| Field | Type | Description |
|---|---|---|
| `documentTranslation` | DocumentTranslation | Translated document. |
| `glossaryConfig` | TranslateTextGlossaryConfig | The `glossary_config` used for this translation. |
| `glossaryDocumentTranslation` | DocumentTranslation | The document's translation output if a glossary is provided in the request. This can be the same as \[TranslateDocumentResponse.document_translation\] if no glossary terms apply. |
| `model` | string | Only present when 'model' is present in the request. 'model' is normalized to have a project number. For example: If the 'model' field in TranslateDocumentRequest is: `projects/{project-id}/locations/{location-id}/models/general/nmt` then `model` here would be normalized to `projects/{project-number}/locations/{location-id}/models/general/nmt`. |

### `TranslateTextGlossaryConfig` fields

| Field | Type | Description |
|---|---|---|
| `contextualTranslationEnabled` | boolean | Optional. If set to true, the glossary will be used for contextual translation. |
| `glossary` | string | Required. The `glossary` to be applied for this translation. The format depends on the glossary: - User-provided custom glossary: `projects/{project-number-or-id}/locations/{location-id}/glossaries/{glossary-id}` |
| `ignoreCase` | boolean | Optional. Indicates match is case insensitive. The default value is `false` if missing. |

### `TranslateTextRequest` fields

| Field | Type | Description |
|---|---|---|
| `contents` | `array<string>` | Required. The content of the input in string format. We recommend the total content be less than 30,000 codepoints. The max length of this field is 1024. Use BatchTranslateText for larger text. |
| `glossaryConfig` | TranslateTextGlossaryConfig | Optional. Glossary to be applied. The glossary must be within the same region (have the same location-id) as the model, otherwise an INVALID_ARGUMENT (400) error is returned. |
| `labels` | `map<string, string>` | Optional. The labels with user-defined metadata for the request. Label keys and values can be no longer than 63 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. Label values are optional. Label keys must start with a letter. See https://cloud.google.com/translate/docs/advanced/labels for more information. |
| `mimeType` | string | Optional. The format of the source text, for example, "text/html", "text/plain". If left blank, the MIME type defaults to "text/html". |
| `model` | string | Optional. The `model` type requested for this translation. The format depends on model type: - AutoML Translation models: `projects/{project-number-or-id}/locations/{location-id}/models/{model-id}` - General (built-in) models: `projects/{project-number-or-id}/locations/{location-id}/models/general/nmt`, - Translation LLM models: `projects/{project-number-or-id}/locations/{location-id}/models/general/translation-llm`, For global (non-regionalized) requests, use `location-id` `global`. For example, `projects/{project-number-or-id}/locations/global/models/general/nmt`. If not provided, the default Google model (NMT) will be used |
| `sourceLanguageCode` | string | Optional. The ISO-639 language code of the input text if known, for example, "en-US" or "sr-Latn". Supported language codes are listed in Language Support (https://cloud.google.com/translate/docs/languages). If the source language isn't specified, the API attempts to identify the source language automatically and returns the source language within the response. |
| `targetLanguageCode` | string | Required. The ISO-639 language code to use for translation of the input text, set to one of the language codes listed in Language Support (https://cloud.google.com/translate/docs/languages). |
| `transliterationConfig` | TransliterationConfig | Optional. Transliteration to be applied. |

### `TranslateTextRequest` (v2) fields

| Field | Type | Description |
|---|---|---|
| `format` | string | The format of the source text, in either HTML (default) or plain-text. A value of "html" indicates HTML and a value of "text" indicates plain-text. |
| `model` | string | The `model` type requested for this translation. Valid values are listed in public documentation. |
| `q` | `array<string>` | The input text to translate. Repeat this parameter to perform translation operations on multiple text inputs. |
| `source` | string | The language of the source text, set to one of the language codes listed in Language Support. If the source language is not specified, the API will attempt to identify the source language automatically and return it within the response. |
| `target` | string | The language to use for translation of the input text, set to one of the language codes listed in Language Support. |

### `TranslateTextRequest` (v3beta1) fields

| Field | Type | Description |
|---|---|---|
| `contents` | `array<string>` | Required. The content of the input in string format. We recommend the total content be less than 30k codepoints. The max length of this field is 1024. Use BatchTranslateText for larger text. |
| `glossaryConfig` | TranslateTextGlossaryConfig | Optional. Glossary to be applied. The glossary must be within the same region (have the same location-id) as the model, otherwise an INVALID_ARGUMENT (400) error is returned. |
| `labels` | `map<string, string>` | Optional. The labels with user-defined metadata for the request. Label keys and values can be no longer than 63 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. Label values are optional. Label keys must start with a letter. See https://cloud.google.com/translate/docs/labels for more information. |
| `mimeType` | string | Optional. The format of the source text, for example, "text/html", "text/plain". If left blank, the MIME type defaults to "text/html". |
| `model` | string | Optional. The `model` type requested for this translation. The format depends on model type: - AutoML Translation models: `projects/{project-number-or-id}/locations/{location-id}/models/{model-id}` - General (built-in) models: `projects/{project-number-or-id}/locations/{location-id}/models/general/nmt`, For global (non-regionalized) requests, use `location-id` `global`. For example, `projects/{project-number-or-id}/locations/global/models/general/nmt`. If not provided, the default Google model (NMT) will be used |
| `sourceLanguageCode` | string | Optional. The BCP-47 language code of the input text if known, for example, "en-US" or "sr-Latn". Supported language codes are listed in Language Support (https://cloud.google.com/translate/docs/languages). If the source language isn't specified, the API attempts to identify the source language automatically and returns the source language within the response. |
| `targetLanguageCode` | string | Required. The BCP-47 language code to use for translation of the input text, set to one of the language codes listed in Language Support (https://cloud.google.com/translate/docs/languages). |

### `TranslateTextResponse` fields

| Field | Type | Description |
|---|---|---|
| `glossaryTranslations` | `array<Translation>` | Text translation responses if a glossary is provided in the request. This can be the same as `translations` if no terms apply. This field has the same length as `contents`. |
| `translations` | `array<Translation>` | Text translation responses with no glossary applied. This field has the same length as `contents`. |

### `Translation` fields

| Field | Type | Description |
|---|---|---|
| `detectedLanguageCode` | string | The ISO-639 language code of source text in the initial request, detected automatically, if no source language was passed within the initial request. If the source language was passed, auto-detection of the language does not occur and this field is empty. |
| `glossaryConfig` | TranslateTextGlossaryConfig | The `glossary_config` used for this translation. |
| `model` | string | Only present when `model` is present in the request. `model` here is normalized to have project number. For example: If the `model` requested in TranslationTextRequest is `projects/{project-id}/locations/{location-id}/models/general/nmt` then `model` here would be normalized to `projects/{project-number}/locations/{location-id}/models/general/nmt`. |
| `translatedText` | string | Text translated into the target language. If an error occurs during translation, this field might be excluded from the response. |

### `TranslationsListResponse` fields

| Field | Type | Description |
|---|---|---|
| `translations` | `array<TranslationsResource>` | Translations contains list of translation results of given text |

### `TranslationsResource` fields

| Field | Type | Description |
|---|---|---|
| `detectedSourceLanguage` | string | The source language of the initial request, detected automatically, if no source language was passed within the initial request. If the source language was passed, auto-detection of the language will not occur and this field will be empty. |
| `model` | string | The `model` type used for this translation. Valid values are listed in public documentation. Can be different from requested `model`. Present only if specific model type was explicitly requested. |
| `translatedText` | string | Text translated into the target language. |

### `TransliterationConfig` fields

| Field | Type | Description |
|---|---|---|
| `enableTransliteration` | boolean | If true, source text in romanized form can be translated to the target language. |

### `WaitOperationRequest` fields

| Field | Type | Description |
|---|---|---|
| `timeout` | string (google-duration) | The maximum duration to wait before timing out. If left blank, the wait will be at most the time permitted by the underlying HTTP/RPC protocol. If RPC context deadline is also specified, the shorter one will be used. |

## Notes

- Generated from the Discovery document(s) v3, v2, v3beta1 of `translate` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/translate.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v3 (revision 20260814) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/translate.v3.json, v2 (revision 20170525) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/translate.v2.json, v3beta1 (revision 20260814) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/translate.v3beta1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- A field marked `google.protobuf.Any` is `map<string, any>` in the Discovery document, whose definition says "Contains field @type with type URL". The protobuf JSON mapping (https://protobuf.dev/programming-guides/json/) writes it as an object with `@type` and the fields of the embedded message; a message with a special JSON form (such as `Duration`) goes in a `value` field next to `@type`.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Source: https://translate.googleapis.com/$discovery/rest?version=v3, https://translate.googleapis.com/$discovery/rest?version=v2, https://translate.googleapis.com/$discovery/rest?version=v3beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
