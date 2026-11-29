---
source:
  - https://documentai.googleapis.com/$discovery/rest?version=v1
  - https://documentai.googleapis.com/$discovery/rest?version=v1beta3
---

# Cloud Document AI API message schemas (documentai) (part 2/4)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/documentai/`.

### `GoogleCloudDocumentaiV1DocumentPageMatrix`

- Representation for transformation matrix, intended to be compatible and used with OpenCV format for image manipulation.
- Version: v1

### `GoogleCloudDocumentaiV1DocumentPageParagraph`

- A collection of lines that a human would perceive as a paragraph.
- Version: v1

### `GoogleCloudDocumentaiV1DocumentPageSymbol`

- A detected symbol.
- Version: v1

### `GoogleCloudDocumentaiV1DocumentPageTable`

- A table representation similar to HTML table structure.
- Version: v1

### `GoogleCloudDocumentaiV1DocumentPageTableTableCell`

- A cell representation inside the table.
- Version: v1

### `GoogleCloudDocumentaiV1DocumentPageTableTableRow`

- A row of table cells.
- Version: v1

### `GoogleCloudDocumentaiV1DocumentPageToken`

- A detected token.
- Version: v1

### `GoogleCloudDocumentaiV1DocumentPageTokenDetectedBreak`

- Detected break at the end of a Token.
- Version: v1

### `GoogleCloudDocumentaiV1DocumentPageTokenStyleInfo`

- Font and other text style attributes.
- Version: v1

### `GoogleCloudDocumentaiV1DocumentPageVisualElement`

- Detected non-text visual elements, for example, checkbox, signature etc. on the page.
- Version: v1

### `GoogleCloudDocumentaiV1DocumentProvenance`

- Structure to identify provenance relationships between annotations in different revisions.
- Version: v1

### `GoogleCloudDocumentaiV1DocumentProvenanceParent`

- The parent element the current element is based on. Used for referencing/aligning, removal and replacement operations.
- Version: v1

### `GoogleCloudDocumentaiV1DocumentRevision`

- Contains past or forward revisions of this document.
- Version: v1

### `GoogleCloudDocumentaiV1DocumentRevisionHumanReview`

- Human Review information of the document.
- Version: v1

### `GoogleCloudDocumentaiV1DocumentSchema`

- The schema defines the output of the processed document by a processor.
- Version: v1

### `GoogleCloudDocumentaiV1DocumentSchemaEntityType`

- EntityType is the wrapper of a label of the corresponding model with detailed attributes and limitations for entity-based processors. Multiple types can also compose a dependency tree to represent nested types.
- Version: v1

### `GoogleCloudDocumentaiV1DocumentSchemaEntityTypeEnumValues`

- Defines the a list of enum values.
- Version: v1

### `GoogleCloudDocumentaiV1DocumentSchemaEntityTypeProperty`

- Defines properties that can be part of the entity type.
- Version: v1

### `GoogleCloudDocumentaiV1DocumentSchemaMetadata`

- Metadata for global schema behavior.
- Version: v1

### `GoogleCloudDocumentaiV1DocumentShardInfo`

- For a large document, sharding may be performed to produce several document shards. Each document shard contains this field to detail which shard it is.
- Version: v1

### `GoogleCloudDocumentaiV1DocumentStyle`

- Annotation for common text style attributes. This adheres to CSS conventions as much as possible.
- Version: v1

### `GoogleCloudDocumentaiV1DocumentStyleFontSize`

- Font size with unit.
- Version: v1

### `GoogleCloudDocumentaiV1DocumentTextAnchor`

- Text reference indexing into the Document.text.
- Version: v1

### `GoogleCloudDocumentaiV1DocumentTextAnchorTextSegment`

- A text segment in the Document.text. The indices may be out of bounds which indicate that the text extends into another document shard for large sharded documents. See ShardInfo.text_offset
- Version: v1

### `GoogleCloudDocumentaiV1DocumentTextChange`

- This message is used for text changes aka. OCR corrections.
- Version: v1

### `GoogleCloudDocumentaiV1Documents`

- A set of inline documents.
- Version: v1

### `GoogleCloudDocumentaiV1EnableProcessorMetadata`

- The long-running operation metadata for the EnableProcessor method.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiV1EnableProcessorRequest`

- Request message for the EnableProcessor method.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDocumentaiV1EnableProcessorResponse`

- Response message for the EnableProcessor method. Intentionally empty proto for adding fields in future.
- Version: v1 (same fields in v1beta3)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDocumentaiV1EvaluateProcessorVersionMetadata`

- Metadata of the EvaluateProcessorVersion method.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiV1EvaluateProcessorVersionRequest`

- Evaluates the given ProcessorVersion against the supplied documents.
- Version: v1

### `GoogleCloudDocumentaiV1EvaluateProcessorVersionResponse`

- Response of the EvaluateProcessorVersion method.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiV1Evaluation`

- An evaluation of a ProcessorVersion's performance.
- Version: v1

### `GoogleCloudDocumentaiV1EvaluationConfidenceLevelMetrics`

- Evaluations metrics, at a specific confidence level.
- Version: v1

### `GoogleCloudDocumentaiV1EvaluationCounters`

- Evaluation counters for the documents that were used.
- Version: v1

### `GoogleCloudDocumentaiV1EvaluationEvaluationRevision`

- A revision of the evaluation.
- Version: v1

### `GoogleCloudDocumentaiV1EvaluationMetrics`

- Evaluation metrics, either in aggregate or about a specific entity.
- Version: v1

### `GoogleCloudDocumentaiV1EvaluationMultiConfidenceMetrics`

- Metrics across multiple confidence levels.
- Version: v1

### `GoogleCloudDocumentaiV1EvaluationReference`

- Gives a short summary of an evaluation, and links to the evaluation itself.
- Version: v1

### `GoogleCloudDocumentaiV1FetchProcessorTypesResponse`

- Response message for the FetchProcessorTypes method.
- Version: v1

### `GoogleCloudDocumentaiV1GcsDocument`

- Specifies a document stored on Cloud Storage.
- Version: v1

### `GoogleCloudDocumentaiV1GcsDocuments`

- Specifies a set of documents on Cloud Storage.
- Version: v1

### `GoogleCloudDocumentaiV1GcsPrefix`

- Specifies all documents on Cloud Storage with a common prefix.
- Version: v1

### `GoogleCloudDocumentaiV1GenerateSchemaVersionRequest`

- Request message for GenerateSchemaVersion.
- Version: v1

### `GoogleCloudDocumentaiV1GenerateSchemaVersionRequestGenerateSchemaVersionParams`

- The parameters for the schema generation.
- Version: v1

### `GoogleCloudDocumentaiV1GenerateSchemaVersionResponse`

- Response message for GenerateSchemaVersion.
- Version: v1

### `GoogleCloudDocumentaiV1HumanReviewStatus`

- The status of human review on a processed document.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiV1ListEvaluationsResponse`

- The response from `ListEvaluations`.
- Version: v1

### `GoogleCloudDocumentaiV1ListProcessorTypesResponse`

- Response message for the ListProcessorTypes method.
- Version: v1

### `GoogleCloudDocumentaiV1ListProcessorVersionsResponse`

- Response message for the ListProcessorVersions method.
- Version: v1

### `GoogleCloudDocumentaiV1ListProcessorsResponse`

- Response message for the ListProcessors method.
- Version: v1

### `GoogleCloudDocumentaiV1ListSchemaVersionsResponse`

- Response message for ListSchemaVersions.
- Version: v1

### `GoogleCloudDocumentaiV1ListSchemasResponse`

- Response message for ListSchemas.
- Version: v1

### `GoogleCloudDocumentaiV1NextSchema`

- NextSchema is a collection of SchemaVersions.
- Version: v1

### `GoogleCloudDocumentaiV1NormalizedVertex`

- A vertex represents a 2D point in the image. NOTE: the normalized vertex coordinates are relative to the original image and range from 0 to 1.
- Version: v1

### `GoogleCloudDocumentaiV1OcrConfig`

- Config for Document OCR.
- Version: v1

### `GoogleCloudDocumentaiV1OcrConfigHints`

- Hints for OCR Engine
- Version: v1

### `GoogleCloudDocumentaiV1OcrConfigPremiumFeatures`

- Configurations for premium OCR features.
- Version: v1

### `GoogleCloudDocumentaiV1ProcessOptions`

- Options for Process API
- Version: v1

### `GoogleCloudDocumentaiV1ProcessOptionsIndividualPageSelector`

- A list of individual page numbers.
- Version: v1

### `GoogleCloudDocumentaiV1ProcessOptionsLayoutConfig`

- Serving config for layout parser processor.
- Version: v1

### `GoogleCloudDocumentaiV1ProcessOptionsLayoutConfigChunkingConfig`

- Serving config for chunking.
- Version: v1

### `GoogleCloudDocumentaiV1ProcessRequest`

- Request message for the ProcessDocument method.
- Version: v1

### `GoogleCloudDocumentaiV1ProcessResponse`

- Response message for the ProcessDocument method.
- Version: v1

### `GoogleCloudDocumentaiV1Processor`

- The first-class citizen for Document AI. Each processor defines how to extract structural information from a document.
- Version: v1

### `GoogleCloudDocumentaiV1ProcessorType`

- A processor type is responsible for performing a certain document understanding task on a certain type of document.
- Version: v1

### `GoogleCloudDocumentaiV1ProcessorTypeLocationInfo`

- The location information about where the processor is available.
- Version: v1

### `GoogleCloudDocumentaiV1ProcessorVersion`

- A processor version is an implementation of a processor. Each processor can have multiple versions, pretrained by Google internally or uptrained by the customer. A processor can only have one default version at a time. Its document-processing behavior is defined by that version.
- Version: v1

### `GoogleCloudDocumentaiV1ProcessorVersionAlias`

- Contains the alias and the aliased resource name of processor version.
- Version: v1

### `GoogleCloudDocumentaiV1ProcessorVersionDeprecationInfo`

- Information about the upcoming deprecation of this processor version.
- Version: v1

### `GoogleCloudDocumentaiV1ProcessorVersionGenAiModelInfo`

- Information about Generative AI model-based processor versions.
- Version: v1

### `GoogleCloudDocumentaiV1ProcessorVersionGenAiModelInfoCustomGenAiModelInfo`

- Information for a custom Generative AI model created by the user. These are created with `Create New Version` in either the `Call foundation model` or `Fine tuning` tabs.
- Version: v1

### `GoogleCloudDocumentaiV1ProcessorVersionGenAiModelInfoFoundationGenAiModelInfo`

- Information for a pretrained Google-managed foundation model.
- Version: v1

### `GoogleCloudDocumentaiV1RawDocument`

- Payload message of raw document content (bytes).
- Version: v1

### `GoogleCloudDocumentaiV1RawDocuments`

- Specifies a set of raw documents.
- Version: v1

### `GoogleCloudDocumentaiV1ReviewDocumentOperationMetadata`

- The long-running operation metadata for the ReviewDocument method.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiV1ReviewDocumentRequest`

- Request message for the ReviewDocument method.
- Version: v1

### `GoogleCloudDocumentaiV1ReviewDocumentResponse`

- Response message for the ReviewDocument method.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiV1SchemaGenerationHistory`

- The history of schema generation iterations.
- Version: v1

### `GoogleCloudDocumentaiV1SchemaGenerationIteration`

- A single iteration of the schema generation.
- Version: v1

### `GoogleCloudDocumentaiV1SchemaVersion`

- SchemaVersion is a version of the Schema which is created in SchemaGroup.
- Version: v1

### `GoogleCloudDocumentaiV1SetDefaultProcessorVersionMetadata`

- The long-running operation metadata for the SetDefaultProcessorVersion method.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiV1SetDefaultProcessorVersionRequest`

- Request message for the SetDefaultProcessorVersion method.
- Version: v1

### `GoogleCloudDocumentaiV1SetDefaultProcessorVersionResponse`

- Response message for the SetDefaultProcessorVersion method.
- Version: v1 (same fields in v1beta3)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDocumentaiV1TrainProcessorVersionMetadata`

- The metadata that represents a processor version being created.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiV1TrainProcessorVersionMetadataDatasetValidation`

- The dataset validation information. This includes any and all errors with documents and the dataset.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiV1TrainProcessorVersionRequest`

- Request message for the TrainProcessorVersion method.
- Version: v1

### `GoogleCloudDocumentaiV1TrainProcessorVersionRequestCustomDocumentExtractionOptions`

- Options to control the training of the Custom Document Extraction (CDE) Processor.
- Version: v1

### `GoogleCloudDocumentaiV1TrainProcessorVersionRequestFoundationModelTuningOptions`

- Options to control foundation model tuning of the processor.
- Version: v1

### `GoogleCloudDocumentaiV1TrainProcessorVersionRequestInputData`

- The input data used to train a new ProcessorVersion.
- Version: v1

### `GoogleCloudDocumentaiV1TrainProcessorVersionResponse`

- The response for TrainProcessorVersion.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiV1UndeployProcessorVersionMetadata`

- The long-running operation metadata for the UndeployProcessorVersion method.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiV1UndeployProcessorVersionRequest`

- Request message for the UndeployProcessorVersion method.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDocumentaiV1UndeployProcessorVersionResponse`

- Response message for the UndeployProcessorVersion method.
- Version: v1 (same fields in v1beta3)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDocumentaiV1Vertex`

- A vertex represents a 2D point in the image. NOTE: the vertex coordinates are in the same scale as the original image.
- Version: v1

### `GoogleCloudDocumentaiV1beta3Barcode`

- Encodes the detailed information of a barcode.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3BatchDatasetDocuments`

- Dataset documents that the batch operation will be applied to.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3BatchDatasetDocumentsIndividualDocumentIds`

- List of individual DocumentIds.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3BatchDeleteDocumentsMetadata`

- Version: v1 (the Discovery document version; the type name carries `V1beta3`, see Notes) (same fields in v1beta3)

### `GoogleCloudDocumentaiV1beta3BatchDeleteDocumentsMetadataIndividualBatchDeleteStatus`

- The status of each individual document in the batch delete process.
- Version: v1 (the Discovery document version; the type name carries `V1beta3`, see Notes) (same fields in v1beta3)

### `GoogleCloudDocumentaiV1beta3BatchDeleteDocumentsRequest`

- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3BatchDeleteDocumentsResponse`

- Response of the delete documents operation.
- Version: v1 (the Discovery document version; the type name carries `V1beta3`, see Notes) (same fields in v1beta3)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDocumentaiV1beta3BatchDocumentsInputConfig`

- The common config to specify a set of documents used as input.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3BatchProcessMetadata`

- The long-running operation metadata for BatchProcessDocuments.
- Version: v1 (the Discovery document version; the type name carries `V1beta3`, see Notes) (same fields in v1beta3)

### `GoogleCloudDocumentaiV1beta3BatchProcessMetadataIndividualProcessStatus`

- The status of a each individual document in the batch process.
- Version: v1 (the Discovery document version; the type name carries `V1beta3`, see Notes) (same fields in v1beta3)

### `GoogleCloudDocumentaiV1beta3BatchProcessRequest`

- Request message for BatchProcessDocuments.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3BatchProcessRequestBatchInputConfig`

- The message for input config in batch process.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3BatchProcessRequestBatchOutputConfig`

- The output configuration in the BatchProcessDocuments method.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3BatchProcessResponse`

- Response message for BatchProcessDocuments.
- Version: v1 (the Discovery document version; the type name carries `V1beta3`, see Notes) (same fields in v1beta3)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDocumentaiV1beta3BoundingPoly`

- A bounding polygon for the detected image annotation.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3CommonOperationMetadata`

- The common metadata for long running operations.
- Version: v1 (the Discovery document version; the type name carries `V1beta3`, see Notes) (same fields in v1beta3)

### `GoogleCloudDocumentaiV1beta3Dataset`

- A singleton resource under a Processor which configures a collection of documents.
- Version: v1 (the Discovery document version; the type name carries `V1beta3`, see Notes) (same fields in v1beta3)

### `GoogleCloudDocumentaiV1beta3DatasetDocumentWarehouseConfig`

- Configuration specific to the Document AI Warehouse-based implementation.
- Version: v1 (the Discovery document version; the type name carries `V1beta3`, see Notes) (same fields in v1beta3)

### `GoogleCloudDocumentaiV1beta3DatasetGCSManagedConfig`

- Configuration specific to the Cloud Storage-based implementation.
- Version: v1 (the Discovery document version; the type name carries `V1beta3`, see Notes) (same fields in v1beta3)

### `GoogleCloudDocumentaiV1beta3DatasetSchema`

- Dataset Schema.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3DatasetUnmanagedDatasetConfig`

- Configuration specific to an unmanaged dataset.
- Version: v1 (the Discovery document version; the type name carries `V1beta3`, see Notes) (same fields in v1beta3)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDocumentaiV1beta3DeleteProcessorMetadata`

- The long-running operation metadata for the DeleteProcessor method.
- Version: v1 (the Discovery document version; the type name carries `V1beta3`, see Notes) (same fields in v1beta3)

### `GoogleCloudDocumentaiV1beta3DeleteProcessorVersionMetadata`

- The long-running operation metadata for the DeleteProcessorVersion method.
- Version: v1 (the Discovery document version; the type name carries `V1beta3`, see Notes) (same fields in v1beta3)

### `GoogleCloudDocumentaiV1beta3DeployProcessorVersionMetadata`

- The long-running operation metadata for the DeployProcessorVersion method.
- Version: v1 (the Discovery document version; the type name carries `V1beta3`, see Notes) (same fields in v1beta3)

### `GoogleCloudDocumentaiV1beta3DeployProcessorVersionRequest`

- Request message for the DeployProcessorVersion method.
- Version: v1beta3
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDocumentaiV1beta3DeployProcessorVersionResponse`

- Response message for the DeployProcessorVersion method.
- Version: v1 (the Discovery document version; the type name carries `V1beta3`, see Notes) (same fields in v1beta3)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDocumentaiV1beta3DisableProcessorMetadata`

- The long-running operation metadata for the DisableProcessor method.
- Version: v1 (the Discovery document version; the type name carries `V1beta3`, see Notes) (same fields in v1beta3)

### `GoogleCloudDocumentaiV1beta3DisableProcessorRequest`

- Request message for the DisableProcessor method.
- Version: v1beta3
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDocumentaiV1beta3DisableProcessorResponse`

- Response message for the DisableProcessor method. Intentionally empty proto for adding fields in future.
- Version: v1 (the Discovery document version; the type name carries `V1beta3`, see Notes) (same fields in v1beta3)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDocumentaiV1beta3Document`

- Document represents the canonical document resource in Document AI. It is an interchange format that provides insights into documents and allows for collaboration between users and Document AI to iterate and optimize for quality.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3DocumentAnnotations`

- Represents the annotation of a block or a chunk.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3DocumentBlobAsset`

- Represents a blob asset. It's used to store the content of the inline blob in this document, for example, image bytes, such that it can be referenced by other fields in the document via asset ID.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3DocumentChunkedDocument`

- Represents the chunks that the document is divided into.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3DocumentChunkedDocumentChunk`

- Represents a chunk.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3DocumentChunkedDocumentChunkChunkField`

- The chunk field in the chunk. A chunk field could be one of the various types (for example, image, table) supported.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3DocumentChunkedDocumentChunkChunkPageFooter`

- Represents the page footer associated with the chunk.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3DocumentChunkedDocumentChunkChunkPageHeader`

- Represents the page header associated with the chunk.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3DocumentChunkedDocumentChunkChunkPageSpan`

- Represents where the chunk starts and ends in the document.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3DocumentChunkedDocumentChunkImageChunkField`

- The image chunk field in the chunk.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3DocumentChunkedDocumentChunkTableChunkField`

- The table chunk field in the chunk.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3DocumentDocumentLayout`

- Represents the parsed layout of a document as a collection of blocks that the document is divided into.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3DocumentDocumentLayoutDocumentLayoutBlock`

- Represents a block. A block could be one of the various types (text, table, list) supported.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3DocumentDocumentLayoutDocumentLayoutBlockLayoutImageBlock`

- Represents an image type block.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3DocumentDocumentLayoutDocumentLayoutBlockLayoutListBlock`

- Represents a list type block.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3DocumentDocumentLayoutDocumentLayoutBlockLayoutListEntry`

- Represents an entry in the list.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3DocumentDocumentLayoutDocumentLayoutBlockLayoutPageSpan`

- Represents where the block starts and ends in the document.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3DocumentDocumentLayoutDocumentLayoutBlockLayoutTableBlock`

- Represents a table type block.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3DocumentDocumentLayoutDocumentLayoutBlockLayoutTableCell`

- Represents a cell in a table row.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3DocumentDocumentLayoutDocumentLayoutBlockLayoutTableRow`

- Represents a row in a table.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3DocumentDocumentLayoutDocumentLayoutBlockLayoutTextBlock`

- Represents a text type block.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3DocumentEntitiesRevision`

- Entity revision.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3DocumentEntity`

- An entity that could be a phrase in the text or a property that belongs to the document. It is a known entity type, such as a person, an organization, or location.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3DocumentEntityNormalizedValue`

- Parsed and normalized entity value.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3DocumentEntityRelation`

- Relationship between Entities.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3DocumentEntityValidationOutput`

- The output of the validation given the document and the validation rules.
- Version: v1beta3

### Shape of `GoogleCloudDocumentaiV1DocumentPageMatrix`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "cols": "integer (int32)",
  "data": "string (byte)",
  "rows": "integer (int32)",
  "type": "integer (int32)"
}
```

### Example `GoogleCloudDocumentaiV1DocumentPageMatrix` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "cols": 0,
  "data": "",
  "rows": 0,
  "type": 0
}
```

## Options / Props

### `GoogleCloudDocumentaiV1DocumentPageMatrix` fields

| Field | Type | Description |
|---|---|---|
| `cols` | integer (int32) | Number of columns in the matrix. |
| `data` | string (byte) | The matrix data. |
| `rows` | integer (int32) | Number of rows in the matrix. |
| `type` | integer (int32) | This encodes information about what data type the matrix uses. For example, 0 (CV_8U) is an unsigned 8-bit image. For the full list of OpenCV primitive data types, please refer to https://docs.opencv.org/4.3.0/d1/d1b/group__core__hal__interface.html |

### `GoogleCloudDocumentaiV1DocumentPageParagraph` fields

| Field | Type | Description |
|---|---|---|
| `detectedLanguages` | `array<GoogleCloudDocumentaiV1DocumentPageDetectedLanguage>` | A list of detected languages together with confidence. |
| `layout` | GoogleCloudDocumentaiV1DocumentPageLayout | Layout for Paragraph. |
| `provenance` | GoogleCloudDocumentaiV1DocumentProvenance | The history of this annotation. Deprecated (`deprecated: true` in the Discovery document; see Notes). |

### `GoogleCloudDocumentaiV1DocumentPageSymbol` fields

| Field | Type | Description |
|---|---|---|
| `detectedLanguages` | `array<GoogleCloudDocumentaiV1DocumentPageDetectedLanguage>` | A list of detected languages together with confidence. |
| `layout` | GoogleCloudDocumentaiV1DocumentPageLayout | Layout for Symbol. |

### `GoogleCloudDocumentaiV1DocumentPageTable` fields

| Field | Type | Description |
|---|---|---|
| `bodyRows` | `array<GoogleCloudDocumentaiV1DocumentPageTableTableRow>` | Body rows of the table. |
| `detectedLanguages` | `array<GoogleCloudDocumentaiV1DocumentPageDetectedLanguage>` | A list of detected languages together with confidence. |
| `headerRows` | `array<GoogleCloudDocumentaiV1DocumentPageTableTableRow>` | Header rows of the table. |
| `layout` | GoogleCloudDocumentaiV1DocumentPageLayout | Layout for Table. |
| `provenance` | GoogleCloudDocumentaiV1DocumentProvenance | The history of this table. Deprecated (`deprecated: true` in the Discovery document; see Notes). |

### `GoogleCloudDocumentaiV1DocumentPageTableTableCell` fields

| Field | Type | Description |
|---|---|---|
| `colSpan` | integer (int32) | How many columns this cell spans. |
| `detectedLanguages` | `array<GoogleCloudDocumentaiV1DocumentPageDetectedLanguage>` | A list of detected languages together with confidence. |
| `layout` | GoogleCloudDocumentaiV1DocumentPageLayout | Layout for TableCell. |
| `rowSpan` | integer (int32) | How many rows this cell spans. |

### `GoogleCloudDocumentaiV1DocumentPageTableTableRow` fields

| Field | Type | Description |
|---|---|---|
| `cells` | `array<GoogleCloudDocumentaiV1DocumentPageTableTableCell>` | Cells that make up this row. |

### `GoogleCloudDocumentaiV1DocumentPageToken` fields

| Field | Type | Description |
|---|---|---|
| `detectedBreak` | GoogleCloudDocumentaiV1DocumentPageTokenDetectedBreak | Detected break at the end of a Token. |
| `detectedLanguages` | `array<GoogleCloudDocumentaiV1DocumentPageDetectedLanguage>` | A list of detected languages together with confidence. |
| `layout` | GoogleCloudDocumentaiV1DocumentPageLayout | Layout for Token. |
| `provenance` | GoogleCloudDocumentaiV1DocumentProvenance | The history of this annotation. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `styleInfo` | GoogleCloudDocumentaiV1DocumentPageTokenStyleInfo | Text style attributes. |

### `GoogleCloudDocumentaiV1DocumentPageTokenDetectedBreak` fields

| Field | Type | Description |
|---|---|---|
| `type` | string enum | Detected break type. Values: `TYPE_UNSPECIFIED`, `SPACE`, `WIDE_SPACE`, `HYPHEN`. |

### `GoogleCloudDocumentaiV1DocumentPageTokenStyleInfo` fields

| Field | Type | Description |
|---|---|---|
| `backgroundColor` | GoogleTypeColor | Color of the background. |
| `bold` | boolean | Whether the text is bold (equivalent to font_weight is at least `700`). |
| `fontSize` | integer (int32) | Font size in points (`1` point is `¹⁄₇₂` inches). |
| `fontType` | string | Name or style of the font. |
| `fontWeight` | integer (int32) | TrueType weight on a scale `100` (thin) to `1000` (ultra-heavy). Normal is `400`, bold is `700`. |
| `handwritten` | boolean | Whether the text is handwritten. |
| `italic` | boolean | Whether the text is italic. |
| `letterSpacing` | number (double) | Letter spacing in points. |
| `pixelFontSize` | number (double) | Font size in pixels, equal to \_unrounded font_size\_ \* \_resolution\_ ÷ `72.0`. |
| `smallcaps` | boolean | Whether the text is in small caps. This feature is not supported yet. |
| `strikeout` | boolean | Whether the text is strikethrough. This feature is not supported yet. |
| `subscript` | boolean | Whether the text is a subscript. This feature is not supported yet. |
| `superscript` | boolean | Whether the text is a superscript. This feature is not supported yet. |
| `textColor` | GoogleTypeColor | Color of the text. |
| `underlined` | boolean | Whether the text is underlined. |

### `GoogleCloudDocumentaiV1DocumentPageVisualElement` fields

| Field | Type | Description |
|---|---|---|
| `detectedLanguages` | `array<GoogleCloudDocumentaiV1DocumentPageDetectedLanguage>` | A list of detected languages together with confidence. |
| `layout` | GoogleCloudDocumentaiV1DocumentPageLayout | Layout for VisualElement. |
| `type` | string | Type of the VisualElement. |

### `GoogleCloudDocumentaiV1DocumentProvenance` fields

| Field | Type | Description |
|---|---|---|
| `id` | integer (int32) | The ID of this operation. Needs to be unique within the scope of the revision. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `parents` | `array<GoogleCloudDocumentaiV1DocumentProvenanceParent>` | References to the original elements that are replaced. |
| `revision` | integer (int32) | The index of the revision that produced this element. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `type` | string enum | The type of provenance operation. Values: `OPERATION_TYPE_UNSPECIFIED`, `ADD`, `REMOVE`, `UPDATE`, `REPLACE`, `EVAL_REQUESTED` (deprecated, see Notes), `EVAL_APPROVED` (deprecated, see Notes), `EVAL_SKIPPED` (deprecated, see Notes). |

### `GoogleCloudDocumentaiV1DocumentProvenanceParent` fields

| Field | Type | Description |
|---|---|---|
| `id` | integer (int32) | The ID of the parent provenance. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `index` | integer (int32) | The index of the parent item in the corresponding item list (eg. list of entities, properties within entities, etc.) in the parent revision. |
| `revision` | integer (int32) | The index of the index into current revision's parent_ids list. |

### `GoogleCloudDocumentaiV1DocumentRevision` fields

| Field | Type | Description |
|---|---|---|
| `agent` | string | If the change was made by a person specify the name or ID of that person. |
| `createTime` | string (google-datetime) | The time that the revision was created, internally generated by doc proto storage at the time of create. |
| `humanReview` | GoogleCloudDocumentaiV1DocumentRevisionHumanReview | Human Review information of this revision. |
| `id` | string | ID of the revision, internally generated by doc proto storage. Unique within the context of the document. |
| `parent` | `array<integer (int32)>` | The revisions that this revision is based on. This can include one or more parent (when documents are merged.) This field represents the index into the `revisions` field. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `parentIds` | `array<string>` | The revisions that this revision is based on. Must include all the ids that have anything to do with this revision - eg. there are `provenance.parent.revision` fields that index into this field. |
| `processor` | string | If the annotation was made by processor identify the processor by its resource name. |

### `GoogleCloudDocumentaiV1DocumentRevisionHumanReview` fields

| Field | Type | Description |
|---|---|---|
| `state` | string | Human review state. For example, `requested`, `succeeded`, `rejected`. |
| `stateMessage` | string | A message providing more details about the current state of processing. For example, the rejection reason when the state is `rejected`. |

### `GoogleCloudDocumentaiV1DocumentSchema` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Description of the schema. |
| `displayName` | string | Display name to show users. |
| `documentPrompt` | string | Optional. Document-level prompt provided by the user. This custom text is injected into the AI model's prompt to provide extra, document-wide guidance for processing. |
| `entityTypes` | `array<GoogleCloudDocumentaiV1DocumentSchemaEntityType>` | Entity types of the schema. |
| `metadata` | GoogleCloudDocumentaiV1DocumentSchemaMetadata | Metadata of the schema. |

### `GoogleCloudDocumentaiV1DocumentSchemaEntityType` fields

| Field | Type | Description |
|---|---|---|
| `baseTypes` | `array<string>` | The entity type that this type is derived from. For now, one and only one should be set. |
| `displayName` | string | User defined name for the type. |
| `enumValues` | GoogleCloudDocumentaiV1DocumentSchemaEntityTypeEnumValues | If specified, lists all the possible values for this entity. This should not be more than a handful of values. If the number of values is >10 or could change frequently, use the `EntityType.value_ontology` field and specify a list of all possible values in a value ontology file. |
| `name` | string | Name of the type. It must be unique within the schema file and cannot be a "Common Type". The following naming conventions are used: - Use `snake_casing`. - Name matching is case-sensitive. - Maximum 64 characters. - Must start with a letter. - Allowed characters: ASCII letters `[a-z0-9_-]`. (For backward compatibility, internal infrastructure and tooling can handle any ASCII character.) - The `/` is sometimes used to denote a property of a type. For example, `line_item/amount`. This convention is deprecated, but will still be honored for backward compatibility. |
| `properties` | `array<GoogleCloudDocumentaiV1DocumentSchemaEntityTypeProperty>` | Description the nested structure, or composition of an entity. |

### `GoogleCloudDocumentaiV1DocumentSchemaEntityTypeEnumValues` fields

| Field | Type | Description |
|---|---|---|
| `values` | `array<string>` | The individual values that this enum values type can include. |

### `GoogleCloudDocumentaiV1DocumentSchemaEntityTypeProperty` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | User defined name for the property. |
| `method` | string enum | Specifies how the entity's value is obtained. Values: `METHOD_UNSPECIFIED`, `EXTRACT`, `DERIVE`, `RELAXED_EXTRACT`. `METHOD_UNSPECIFIED` defaults to `EXTRACT`. |
| `name` | string | The name of the property. Follows the same guidelines as the EntityType name. |
| `occurrenceType` | string enum | Occurrence type limits the number of instances an entity type appears in the document. Values: `OCCURRENCE_TYPE_UNSPECIFIED`, `OPTIONAL_ONCE`, `OPTIONAL_MULTIPLE`, `REQUIRED_ONCE`, `REQUIRED_MULTIPLE`. |
| `valueType` | string | A reference to the value type of the property. This type is subject to the same conventions as the `Entity.base_types` field. |

### `GoogleCloudDocumentaiV1DocumentSchemaMetadata` fields

| Field | Type | Description |
|---|---|---|
| `documentAllowMultipleLabels` | boolean | If true, on a given page, there can be multiple `document` annotations covering it. |
| `documentSplitter` | boolean | If true, a `document` entity type can be applied to subdocument (splitting). Otherwise, it can only be applied to the entire document (classification). |
| `prefixedNamingOnProperties` | boolean | If set, all the nested entities must be prefixed with the parents. |
| `skipNamingValidation` | boolean | If set, this will skip the naming format validation in the schema. So the string values in `DocumentSchema.EntityType.name` and `DocumentSchema.EntityType.Property.name` will not be checked. |

### `GoogleCloudDocumentaiV1DocumentShardInfo` fields

| Field | Type | Description |
|---|---|---|
| `pageOffset` | integer (int32) | The index of the first page in Document.pages in the overall document global pages. Available for document shards created by the document splitter. |
| `shardCount` | string (int64) | Total number of shards. |
| `shardIndex` | string (int64) | The 0-based index of this shard. |
| `textOffset` | string (int64) | The index of the first character in Document.text in the overall document global text. |

### `GoogleCloudDocumentaiV1DocumentStyle` fields

| Field | Type | Description |
|---|---|---|
| `backgroundColor` | GoogleTypeColor | Text background color. |
| `color` | GoogleTypeColor | Text color. |
| `fontFamily` | string | Font family such as `Arial`, `Times New Roman`. https://www.w3schools.com/cssref/pr_font_font-family.asp |
| `fontSize` | GoogleCloudDocumentaiV1DocumentStyleFontSize | Font size. |
| `fontWeight` | string | Font weight (https://www.w3schools.com/cssref/pr_font_weight.asp). Possible values are `normal`, `bold`, `bolder`, and `lighter`. |
| `textAnchor` | GoogleCloudDocumentaiV1DocumentTextAnchor | Text anchor indexing into the Document.text. |
| `textDecoration` | string | Text decoration (https://www.w3schools.com/cssref/pr_text_text-decoration.asp). Follows CSS standard. |
| `textStyle` | string | Text style (https://www.w3schools.com/cssref/pr_font_font-style.asp). Possible values are `normal`, `italic`, and `oblique`. |

### `GoogleCloudDocumentaiV1DocumentStyleFontSize` fields

| Field | Type | Description |
|---|---|---|
| `size` | number (float) | Font size for the text. |
| `unit` | string | Unit for the font size. Follows CSS naming (such as `in`, `px`, and `pt`). |

### `GoogleCloudDocumentaiV1DocumentTextAnchor` fields

| Field | Type | Description |
|---|---|---|
| `content` | string | Contains the content of the text span so that users do not have to look it up in the text_segments. It is always populated for formFields. |
| `textSegments` | `array<GoogleCloudDocumentaiV1DocumentTextAnchorTextSegment>` | The text segments from the Document.text. |

### `GoogleCloudDocumentaiV1DocumentTextAnchorTextSegment` fields

| Field | Type | Description |
|---|---|---|
| `endIndex` | string (int64) | TextSegment half open end UTF-8 char index in the Document.text. |
| `startIndex` | string (int64) | TextSegment start UTF-8 char index in the Document.text. |

### `GoogleCloudDocumentaiV1DocumentTextChange` fields

| Field | Type | Description |
|---|---|---|
| `changedText` | string | The text that replaces the text identified in the `text_anchor`. |
| `provenance` | `array<GoogleCloudDocumentaiV1DocumentProvenance>` | The history of this annotation. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `textAnchor` | GoogleCloudDocumentaiV1DocumentTextAnchor | Provenance of the correction. Text anchor indexing into the Document.text. There can only be a single `TextAnchor.text_segments` element. If the start and end index of the text segment are the same, the text change is inserted before that index. |

### `GoogleCloudDocumentaiV1Documents` fields

| Field | Type | Description |
|---|---|---|
| `documents` | `array<GoogleCloudDocumentaiV1Document>` | The list of documents. |

### `GoogleCloudDocumentaiV1EnableProcessorMetadata` fields

| Field | Type | Description |
|---|---|---|
| `commonMetadata` | GoogleCloudDocumentaiV1CommonOperationMetadata | The basic metadata of the long-running operation. |

### `GoogleCloudDocumentaiV1EvaluateProcessorVersionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `commonMetadata` | GoogleCloudDocumentaiV1CommonOperationMetadata | The basic metadata of the long-running operation. |

### `GoogleCloudDocumentaiV1EvaluateProcessorVersionRequest` fields

| Field | Type | Description |
|---|---|---|
| `evaluationDocuments` | GoogleCloudDocumentaiV1BatchDocumentsInputConfig | Optional. The documents used in the evaluation. If unspecified, use the processor's dataset as evaluation input. |

### `GoogleCloudDocumentaiV1EvaluateProcessorVersionResponse` fields

| Field | Type | Description |
|---|---|---|
| `evaluation` | string | The resource name of the created evaluation. |

### `GoogleCloudDocumentaiV1Evaluation` fields

| Field | Type | Description |
|---|---|---|
| `allEntitiesMetrics` | GoogleCloudDocumentaiV1EvaluationMultiConfidenceMetrics | Metrics for all the entities in aggregate. |
| `createTime` | string (google-datetime) | The time that the evaluation was created. |
| `documentCounters` | GoogleCloudDocumentaiV1EvaluationCounters | Counters for the documents used in the evaluation. |
| `entityMetrics` | `map<string, GoogleCloudDocumentaiV1EvaluationMultiConfidenceMetrics>` | Metrics across confidence levels, for different entities. |
| `kmsKeyName` | string | The KMS key name used for encryption. |
| `kmsKeyVersionName` | string | The KMS key version with which data is encrypted. |
| `name` | string | The resource name of the evaluation. Format: `projects/{project}/locations/{location}/processors/{processor}/processorVersions/{processor_version}/evaluations/{evaluation}` |
| `revisions` | `array<GoogleCloudDocumentaiV1EvaluationEvaluationRevision>` | Contains all revisions of the evaluation, excluding the latest one. |

### `GoogleCloudDocumentaiV1EvaluationConfidenceLevelMetrics` fields

| Field | Type | Description |
|---|---|---|
| `confidenceLevel` | number (float) | The confidence level. |
| `metrics` | GoogleCloudDocumentaiV1EvaluationMetrics | The metrics at the specific confidence level. |

### `GoogleCloudDocumentaiV1EvaluationCounters` fields

| Field | Type | Description |
|---|---|---|
| `evaluatedDocumentsCount` | integer (int32) | How many documents were used in the evaluation. |
| `failedDocumentsCount` | integer (int32) | How many documents were not included in the evaluation as Document AI failed to process them. |
| `inputDocumentsCount` | integer (int32) | How many documents were sent for evaluation. |
| `invalidDocumentsCount` | integer (int32) | How many documents were not included in the evaluation as they didn't pass validation. |

### `GoogleCloudDocumentaiV1EvaluationEvaluationRevision` fields

| Field | Type | Description |
|---|---|---|
| `allEntitiesMetrics` | GoogleCloudDocumentaiV1EvaluationMultiConfidenceMetrics | Output only. Metrics for all the entities in aggregate. |
| `documentCounters` | GoogleCloudDocumentaiV1EvaluationCounters | Output only. Counters for the documents used in the evaluation. |
| `entityMetrics` | `map<string, GoogleCloudDocumentaiV1EvaluationMultiConfidenceMetrics>` | Output only. Metrics across confidence levels, for different entities. |
| `revisionId` | string | Output only. The revision ID of the evaluation. |

### `GoogleCloudDocumentaiV1EvaluationMetrics` fields

| Field | Type | Description |
|---|---|---|
| `f1Score` | number (float) | The calculated F1 score. |
| `falseNegativesCount` | integer (int32) | The amount of false negatives. |
| `falsePositivesCount` | integer (int32) | The amount of false positives. |
| `groundTruthDocumentCount` | integer (int32) | The amount of documents with a ground truth occurrence. |
| `groundTruthOccurrencesCount` | integer (int32) | The amount of occurrences in ground truth documents. |
| `precision` | number (float) | The calculated precision. |
| `predictedDocumentCount` | integer (int32) | The amount of documents with a predicted occurrence. |
| `predictedOccurrencesCount` | integer (int32) | The amount of occurrences in predicted documents. |
| `recall` | number (float) | The calculated recall. |
| `totalDocumentsCount` | integer (int32) | The amount of documents that had an occurrence of this label. |
| `truePositivesCount` | integer (int32) | The amount of true positives. |

### `GoogleCloudDocumentaiV1EvaluationMultiConfidenceMetrics` fields

| Field | Type | Description |
|---|---|---|
| `auprc` | number (float) | The calculated area under the precision recall curve (AUPRC), computed by integrating over all confidence thresholds. |
| `auprcExact` | number (float) | The AUPRC for metrics with fuzzy matching disabled, i.e., exact matching only. |
| `confidenceLevelMetrics` | `array<GoogleCloudDocumentaiV1EvaluationConfidenceLevelMetrics>` | Metrics across confidence levels with fuzzy matching enabled. |
| `confidenceLevelMetricsExact` | `array<GoogleCloudDocumentaiV1EvaluationConfidenceLevelMetrics>` | Metrics across confidence levels with only exact matching. |
| `estimatedCalibrationError` | number (float) | The Estimated Calibration Error (ECE) of the confidence of the predicted entities. |
| `estimatedCalibrationErrorExact` | number (float) | The ECE for the predicted entities with fuzzy matching disabled, i.e., exact matching only. |
| `metricsType` | string enum | The metrics type for the label. Values: `METRICS_TYPE_UNSPECIFIED`, `AGGREGATE`. |

### `GoogleCloudDocumentaiV1EvaluationReference` fields

| Field | Type | Description |
|---|---|---|
| `aggregateMetrics` | GoogleCloudDocumentaiV1EvaluationMetrics | An aggregate of the statistics for the evaluation with fuzzy matching on. |
| `aggregateMetricsExact` | GoogleCloudDocumentaiV1EvaluationMetrics | An aggregate of the statistics for the evaluation with fuzzy matching off. |
| `evaluation` | string | The resource name of the evaluation. |
| `operation` | string | The resource name of the Long Running Operation for the evaluation. |

### `GoogleCloudDocumentaiV1FetchProcessorTypesResponse` fields

| Field | Type | Description |
|---|---|---|
| `processorTypes` | `array<GoogleCloudDocumentaiV1ProcessorType>` | The list of processor types. |

### `GoogleCloudDocumentaiV1GcsDocument` fields

| Field | Type | Description |
|---|---|---|
| `gcsUri` | string | The Cloud Storage object uri. |
| `mimeType` | string | An IANA MIME type (RFC6838) of the content. |

### `GoogleCloudDocumentaiV1GcsDocuments` fields

| Field | Type | Description |
|---|---|---|
| `documents` | `array<GoogleCloudDocumentaiV1GcsDocument>` | The list of documents. |

### `GoogleCloudDocumentaiV1GcsPrefix` fields

| Field | Type | Description |
|---|---|---|
| `gcsUriPrefix` | string | The URI prefix. |

### `GoogleCloudDocumentaiV1GenerateSchemaVersionRequest` fields

| Field | Type | Description |
|---|---|---|
| `baseSchemaVersion` | string | The base schema version name to use for the schema generation. Format: `projects/{project}/locations/{location}/schemas/{schema}/schemaVersions/{schema_version}` |
| `gcsDocuments` | GoogleCloudDocumentaiV1GcsDocuments | The set of documents placed on Cloud Storage. |
| `gcsPrefix` | GoogleCloudDocumentaiV1GcsPrefix | The common prefix of documents placed on Cloud Storage. |
| `generateSchemaVersionParams` | GoogleCloudDocumentaiV1GenerateSchemaVersionRequestGenerateSchemaVersionParams | Optional. User specified parameters for the schema generation. |
| `inlineDocuments` | GoogleCloudDocumentaiV1Documents | The set of documents specified inline. For each document, its `uri` or `content` field must be set. |
| `rawDocuments` | GoogleCloudDocumentaiV1RawDocuments | The set of raw documents. |

### `GoogleCloudDocumentaiV1GenerateSchemaVersionRequestGenerateSchemaVersionParams` fields

| Field | Type | Description |
|---|---|---|
| `history` | GoogleCloudDocumentaiV1SchemaGenerationHistory | Optional. Previous prompt-answers in a chronological order. |
| `prompt` | string | Optional. The prompt used for the schema generation. |

### `GoogleCloudDocumentaiV1GenerateSchemaVersionResponse` fields

| Field | Type | Description |
|---|---|---|
| `schemaVersion` | GoogleCloudDocumentaiV1SchemaVersion | The schema version generated by the model. |

### `GoogleCloudDocumentaiV1HumanReviewStatus` fields

| Field | Type | Description |
|---|---|---|
| `humanReviewOperation` | string | The name of the operation triggered by the processed document. This field is populated only when the state is `HUMAN_REVIEW_IN_PROGRESS`. It has the same response type and metadata as the long-running operation returned by ReviewDocument. |
| `state` | string enum | The state of human review on the processing request. Values: `STATE_UNSPECIFIED`, `SKIPPED`, `VALIDATION_PASSED`, `IN_PROGRESS`, `ERROR`. |
| `stateMessage` | string | A message providing more details about the human review state. |

### `GoogleCloudDocumentaiV1ListEvaluationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `evaluations` | `array<GoogleCloudDocumentaiV1Evaluation>` | The evaluations requested. |
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudDocumentaiV1ListProcessorTypesResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | Points to the next page, otherwise empty. |
| `processorTypes` | `array<GoogleCloudDocumentaiV1ProcessorType>` | The processor types. |

### `GoogleCloudDocumentaiV1ListProcessorVersionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | Points to the next processor, otherwise empty. |
| `processorVersions` | `array<GoogleCloudDocumentaiV1ProcessorVersion>` | The list of processors. |

### `GoogleCloudDocumentaiV1ListProcessorsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | Points to the next processor, otherwise empty. |
| `processors` | `array<GoogleCloudDocumentaiV1Processor>` | The list of processors. |

### `GoogleCloudDocumentaiV1ListSchemaVersionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | Points to the next SchemaVersion, otherwise empty. |
| `schemaVersions` | `array<GoogleCloudDocumentaiV1SchemaVersion>` | The list of SchemaVersions. |

### `GoogleCloudDocumentaiV1ListSchemasResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | Points to the next Schema, otherwise empty. |
| `schemas` | `array<GoogleCloudDocumentaiV1NextSchema>` | The list of Schemas. |

### `GoogleCloudDocumentaiV1NextSchema` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time when the Schema was created. |
| `displayName` | string | Required. The user-defined name of the Schema. |
| `labels` | `map<string, string>` | Optional. The {{gcp_name_short}} labels for the Schema. |
| `name` | string | Identifier. The resource name of the Schema. Format: `projects/{project}/locations/{location}/schemas/{schema}` |
| `updateTime` | string (google-datetime) | Output only. The time when the Schema was last updated. |

### `GoogleCloudDocumentaiV1NormalizedVertex` fields

| Field | Type | Description |
|---|---|---|
| `x` | number (float) | X coordinate. |
| `y` | number (float) | Y coordinate (starts from the top of the image). |

### `GoogleCloudDocumentaiV1OcrConfig` fields

| Field | Type | Description |
|---|---|---|
| `advancedOcrOptions` | `array<string>` | A list of advanced OCR options to further fine-tune OCR behavior. Current valid values are: - `legacy_layout`: a heuristics layout detection algorithm, which serves as an alternative to the current ML-based layout detection algorithm. Customers can choose the best suitable layout algorithm based on their situation. |
| `computeStyleInfo` | boolean | Turn on font identification model and return font style information. Deprecated, use PremiumFeatures.compute_style_info instead. |
| `disableCharacterBoxesDetection` | boolean | Turn off character box detector in OCR engine. Character box detection is enabled by default in OCR 2.0 (and later) processors. |
| `enableImageQualityScores` | boolean | Enables intelligent document quality scores after OCR. Can help with diagnosing why OCR responses are of poor quality for a given input. Adds additional latency comparable to regular OCR to the process call. |
| `enableNativePdfParsing` | boolean | Enables special handling for PDFs with existing text information. Results in better text extraction quality in such PDF inputs. |
| `enableSymbol` | boolean | Includes symbol level OCR information if set to true. |
| `hints` | GoogleCloudDocumentaiV1OcrConfigHints | Hints for the OCR model. |
| `premiumFeatures` | GoogleCloudDocumentaiV1OcrConfigPremiumFeatures | Configurations for premium OCR features. |

### `GoogleCloudDocumentaiV1OcrConfigHints` fields

| Field | Type | Description |
|---|---|---|
| `languageHints` | `array<string>` | List of BCP-47 language codes to use for OCR. In most cases, not specifying it yields the best results since it enables automatic language detection. For languages based on the Latin alphabet, setting hints is not needed. In rare cases, when the language of the text in the image is known, setting a hint will help get better results (although it will be a significant hindrance if the hint is wrong). |

### `GoogleCloudDocumentaiV1OcrConfigPremiumFeatures` fields

| Field | Type | Description |
|---|---|---|
| `computeStyleInfo` | boolean | Turn on font identification model and return font style information. |
| `enableMathOcr` | boolean | Turn on the model that can extract LaTeX math formulas. |
| `enableSelectionMarkDetection` | boolean | Turn on selection mark detector in OCR engine. Only available in OCR 2.0 (and later) processors. |

### `GoogleCloudDocumentaiV1ProcessOptions` fields

| Field | Type | Description |
|---|---|---|
| `fromEnd` | integer (int32) | Only process certain pages from the end, same as above. |
| `fromStart` | integer (int32) | Only process certain pages from the start. Process all if the document has fewer pages. |
| `individualPageSelector` | GoogleCloudDocumentaiV1ProcessOptionsIndividualPageSelector | Which pages to process (1-indexed). |
| `layoutConfig` | GoogleCloudDocumentaiV1ProcessOptionsLayoutConfig | Optional. Only applicable to `LAYOUT_PARSER_PROCESSOR`. Returns error if set on other processor types. |
| `ocrConfig` | GoogleCloudDocumentaiV1OcrConfig | Only applicable to `OCR_PROCESSOR` and `FORM_PARSER_PROCESSOR`. Returns error if set on other processor types. |
| `schemaOverride` | GoogleCloudDocumentaiV1DocumentSchema | Optional. Override the schema of the ProcessorVersion. Will return an Invalid Argument error if this field is set when the underlying ProcessorVersion doesn't support schema override. |

### `GoogleCloudDocumentaiV1ProcessOptionsIndividualPageSelector` fields

| Field | Type | Description |
|---|---|---|
| `pages` | `array<integer (int32)>` | Optional. Indices of the pages (starting from 1). |

### `GoogleCloudDocumentaiV1ProcessOptionsLayoutConfig` fields

| Field | Type | Description |
|---|---|---|
| `chunkingConfig` | GoogleCloudDocumentaiV1ProcessOptionsLayoutConfigChunkingConfig | Optional. Config for chunking in layout parser processor. |
| `enableImageAnnotation` | boolean | Optional. Whether to include image annotations in layout parser response. |
| `enableTableAnnotation` | boolean | Optional. Whether to include table annotations in layout parser response. |
| `returnBoundingBoxes` | boolean | Optional. Whether to include bounding boxes in layout parser processor response. |
| `returnImages` | boolean | Optional. Whether to include images in layout parser processor response. |

### `GoogleCloudDocumentaiV1ProcessOptionsLayoutConfigChunkingConfig` fields

| Field | Type | Description |
|---|---|---|
| `chunkSize` | integer (int32) | Optional. The chunk sizes to use when splitting documents, in order of level. |
| `includeAncestorHeadings` | boolean | Optional. Whether or not to include ancestor headings when splitting. |

### `GoogleCloudDocumentaiV1ProcessRequest` fields

| Field | Type | Description |
|---|---|---|
| `fieldMask` | string (google-fieldmask) | Specifies which fields to include in the ProcessResponse.document output. Only supports top-level document and pages field, so it must be in the form of `{document_field_name}` or `pages.{page_field_name}`. |
| `gcsDocument` | GoogleCloudDocumentaiV1GcsDocument | A raw document on Google Cloud Storage. |
| `imagelessMode` | boolean | Optional. Option to remove images from the document. |
| `inlineDocument` | GoogleCloudDocumentaiV1Document | An inline document proto. |
| `labels` | `map<string, string>` | Optional. The labels with user-defined metadata for the request. Label keys and values can be no longer than 63 characters (Unicode codepoints) and can only contain lowercase letters, numeric characters, underscores, and dashes. International characters are allowed. Label values are optional. Label keys must start with a letter. |
| `processOptions` | GoogleCloudDocumentaiV1ProcessOptions | Inference-time options for the process API |
| `rawDocument` | GoogleCloudDocumentaiV1RawDocument | A raw document content (bytes). |
| `skipHumanReview` | boolean | Whether human review should be skipped for this request. Default to `false`. Deprecated (`deprecated: true` in the Discovery document; see Notes). |

### `GoogleCloudDocumentaiV1ProcessResponse` fields

| Field | Type | Description |
|---|---|---|
| `document` | GoogleCloudDocumentaiV1Document | The document payload, will populate fields based on the processor's behavior. |
| `humanReviewStatus` | GoogleCloudDocumentaiV1HumanReviewStatus | The status of human review on the processed document. |

### `GoogleCloudDocumentaiV1Processor` fields

| Field | Type | Description |
|---|---|---|
| `activeSchemaVersion` | string | Optional. SchemaVersion used by the Processor. It is the same as Processor's DatasetSchema.schema_version Format is \`projects/{project}/locations/{location}/schemas/{schema}/schemaVersions/{schema_version}. |
| `createTime` | string (google-datetime) | Output only. The time the processor was created. |
| `defaultProcessorVersion` | string | The default processor version. |
| `displayName` | string | The display name of the processor. |
| `kmsKeyName` | string | The KMS key (https://cloud.google.com/security-key-management) used for encryption and decryption in CMEK scenarios. |
| `name` | string | Output only. Immutable. The resource name of the processor. Format: `projects/{project}/locations/{location}/processors/{processor}` |
| `processEndpoint` | string | Output only. Immutable. The http endpoint that can be called to invoke processing. |
| `processorVersionAliases` | `array<GoogleCloudDocumentaiV1ProcessorVersionAlias>` | Output only. The processor version aliases. |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. Reserved for future use. |
| `state` | string enum | Output only. The state of the processor. Values: `STATE_UNSPECIFIED`, `ENABLED`, `DISABLED`, `ENABLING`, `DISABLING`, `CREATING`, `FAILED`, `DELETING`. |
| `type` | string | The processor type, such as: `OCR_PROCESSOR`, `INVOICE_PROCESSOR`. To get a list of processor types, see FetchProcessorTypes. |

### `GoogleCloudDocumentaiV1ProcessorType` fields

| Field | Type | Description |
|---|---|---|
| `allowCreation` | boolean | Whether the processor type allows creation. If true, users can create a processor of this processor type. Otherwise, users need to request access. |
| `availableLocations` | `array<GoogleCloudDocumentaiV1ProcessorTypeLocationInfo>` | The locations in which this processor is available. |
| `category` | string | The processor category, used by UI to group processor types. |
| `launchStage` | string enum | Launch stage of the processor type Values: `LAUNCH_STAGE_UNSPECIFIED`, `UNIMPLEMENTED`, `PRELAUNCH`, `EARLY_ACCESS`, `ALPHA`, `BETA`, `GA`, `DEPRECATED` (deprecated, see Notes). |
| `name` | string | The resource name of the processor type. Format: `projects/{project}/processorTypes/{processor_type}` |
| `sampleDocumentUris` | `array<string>` | A set of Cloud Storage URIs of sample documents for this processor. |
| `type` | string | The processor type, such as: `OCR_PROCESSOR`, `INVOICE_PROCESSOR`. |

### `GoogleCloudDocumentaiV1ProcessorTypeLocationInfo` fields

| Field | Type | Description |
|---|---|---|
| `locationId` | string | The location ID. For supported locations, refer to regional and multi-regional support. |

### `GoogleCloudDocumentaiV1ProcessorVersion` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time the processor version was created. |
| `deprecationInfo` | GoogleCloudDocumentaiV1ProcessorVersionDeprecationInfo | Output only. If set, information about the eventual deprecation of this version. |
| `displayName` | string | The display name of the processor version. |
| `documentSchema` | GoogleCloudDocumentaiV1DocumentSchema | Output only. The schema of the processor version. Describes the output. |
| `genAiModelInfo` | GoogleCloudDocumentaiV1ProcessorVersionGenAiModelInfo | Output only. Information about Generative AI model-based processor versions. |
| `googleManaged` | boolean | Output only. Denotes that this `ProcessorVersion` is managed by Google. |
| `kmsKeyName` | string | Output only. The KMS key name used for encryption. |
| `kmsKeyVersionName` | string | Output only. The KMS key version with which data is encrypted. |
| `latestEvaluation` | GoogleCloudDocumentaiV1EvaluationReference | Output only. The most recently invoked evaluation for the processor version. |
| `modelType` | string enum | Output only. The model type of this processor version. Values: `MODEL_TYPE_UNSPECIFIED`, `MODEL_TYPE_GENERATIVE`, `MODEL_TYPE_CUSTOM`. |
| `name` | string | Identifier. The resource name of the processor version. Format: `projects/{project}/locations/{location}/processors/{processor}/processorVersions/{processor_version}` |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. Reserved for future use. |
| `state` | string enum | Output only. The state of the processor version. Values: `STATE_UNSPECIFIED`, `DEPLOYED`, `DEPLOYING`, `UNDEPLOYED`, `UNDEPLOYING`, `CREATING`, `DELETING`, `FAILED`, `IMPORTING`. |

### `GoogleCloudDocumentaiV1ProcessorVersionAlias` fields

| Field | Type | Description |
|---|---|---|
| `alias` | string | The alias in the form of `processor_version` resource name. |
| `processorVersion` | string | The resource name of aliased processor version. |

### `GoogleCloudDocumentaiV1ProcessorVersionDeprecationInfo` fields

| Field | Type | Description |
|---|---|---|
| `deprecationTime` | string (google-datetime) | The time at which this processor version will be deprecated. |
| `replacementProcessorVersion` | string | If set, the processor version that will be used as a replacement. |

### `GoogleCloudDocumentaiV1ProcessorVersionGenAiModelInfo` fields

| Field | Type | Description |
|---|---|---|
| `customGenAiModelInfo` | GoogleCloudDocumentaiV1ProcessorVersionGenAiModelInfoCustomGenAiModelInfo | Information for a custom Generative AI model created by the user. |
| `foundationGenAiModelInfo` | GoogleCloudDocumentaiV1ProcessorVersionGenAiModelInfoFoundationGenAiModelInfo | Information for a pretrained Google-managed foundation model. |

### `GoogleCloudDocumentaiV1ProcessorVersionGenAiModelInfoCustomGenAiModelInfo` fields

| Field | Type | Description |
|---|---|---|
| `baseProcessorVersionId` | string | The base processor version ID for the custom model. |
| `customModelType` | string enum | The type of custom model created by the user. Values: `CUSTOM_MODEL_TYPE_UNSPECIFIED`, `VERSIONED_FOUNDATION`, `FINE_TUNED`. |

### `GoogleCloudDocumentaiV1ProcessorVersionGenAiModelInfoFoundationGenAiModelInfo` fields

| Field | Type | Description |
|---|---|---|
| `finetuningAllowed` | boolean | Whether fine tuning is allowed for this base processor version. |
| `minTrainLabeledDocuments` | integer (int32) | The minimum number of labeled documents in the training dataset required for fine tuning. |

### `GoogleCloudDocumentaiV1RawDocument` fields

| Field | Type | Description |
|---|---|---|
| `content` | string (byte) | Inline document content. |
| `displayName` | string | The display name of the document, it supports all Unicode characters except the following: `*`, `?`, `[`, `]`, `%`, `{`, `}`,`'`, `\"`, `,` `~`, `=` and `:` are reserved. If not specified, a default ID is generated. |
| `mimeType` | string | An IANA MIME type (RFC6838) indicating the nature and format of the content. |

### `GoogleCloudDocumentaiV1RawDocuments` fields

| Field | Type | Description |
|---|---|---|
| `documents` | `array<GoogleCloudDocumentaiV1RawDocument>` | Specifies raw document content and mime type. |

### `GoogleCloudDocumentaiV1ReviewDocumentOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `commonMetadata` | GoogleCloudDocumentaiV1CommonOperationMetadata | The basic metadata of the long-running operation. |
| `questionId` | string | The Crowd Compute question ID. |

### `GoogleCloudDocumentaiV1ReviewDocumentRequest` fields

| Field | Type | Description |
|---|---|---|
| `documentSchema` | GoogleCloudDocumentaiV1DocumentSchema | The document schema of the human review task. |
| `enableSchemaValidation` | boolean | Whether the validation should be performed on the ad-hoc review request. |
| `inlineDocument` | GoogleCloudDocumentaiV1Document | An inline document proto. |
| `priority` | string enum | The priority of the human review task. Values: `DEFAULT`, `URGENT`. |

### `GoogleCloudDocumentaiV1ReviewDocumentResponse` fields

| Field | Type | Description |
|---|---|---|
| `gcsDestination` | string | The Cloud Storage uri for the human reviewed document if the review is succeeded. |
| `rejectionReason` | string | The reason why the review is rejected by reviewer. |
| `state` | string enum | The state of the review operation. Values: `STATE_UNSPECIFIED`, `REJECTED`, `SUCCEEDED`. |

### `GoogleCloudDocumentaiV1SchemaGenerationHistory` fields

| Field | Type | Description |
|---|---|---|
| `iterations` | `array<GoogleCloudDocumentaiV1SchemaGenerationIteration>` | Required. Previous prompt-answers in a chronological order. |

### `GoogleCloudDocumentaiV1SchemaGenerationIteration` fields

| Field | Type | Description |
|---|---|---|
| `adjustedSchema` | GoogleCloudDocumentaiV1SchemaVersion | Optional. The previous schema version adjusted by the model. |
| `generatedSchema` | GoogleCloudDocumentaiV1SchemaVersion | Required. The schema version generated by the model. |
| `prompt` | string | Optional. The prompt used for the iteration. |

### `GoogleCloudDocumentaiV1SchemaVersion` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time when the SchemaVersion was created. |
| `displayName` | string | Required. The user-defined name of the SchemaVersion. |
| `labels` | `map<string, string>` | Optional. The {{gcp_name_short}} labels for the SchemaVersion. |
| `name` | string | Identifier. The resource name of the SchemaVersion. Format: `projects/{project}/locations/{location}/schemas/{schema}/schemaVersions/{schema_version}` |
| `schema` | GoogleCloudDocumentaiV1DocumentSchema | Required. The schema of the SchemaVersion. |

### `GoogleCloudDocumentaiV1SetDefaultProcessorVersionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `commonMetadata` | GoogleCloudDocumentaiV1CommonOperationMetadata | The basic metadata of the long-running operation. |

### `GoogleCloudDocumentaiV1SetDefaultProcessorVersionRequest` fields

| Field | Type | Description |
|---|---|---|
| `defaultProcessorVersion` | string | Required. The resource name of child ProcessorVersion to use as default. Format: `projects/{project}/locations/{location}/processors/{processor}/processorVersions/{version}` |

### `GoogleCloudDocumentaiV1TrainProcessorVersionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `commonMetadata` | GoogleCloudDocumentaiV1CommonOperationMetadata | The basic metadata of the long-running operation. |
| `testDatasetValidation` | GoogleCloudDocumentaiV1TrainProcessorVersionMetadataDatasetValidation | The test dataset validation information. |
| `trainingDatasetValidation` | GoogleCloudDocumentaiV1TrainProcessorVersionMetadataDatasetValidation | The training dataset validation information. |

### `GoogleCloudDocumentaiV1TrainProcessorVersionMetadataDatasetValidation` fields

| Field | Type | Description |
|---|---|---|
| `datasetErrorCount` | integer (int32) | The total number of dataset errors. |
| `datasetErrors` | `array<GoogleRpcStatus>` | Error information for the dataset as a whole. A maximum of 10 dataset errors will be returned. A single dataset error is terminal for training. |
| `documentErrorCount` | integer (int32) | The total number of document errors. |
| `documentErrors` | `array<GoogleRpcStatus>` | Error information pertaining to specific documents. A maximum of 10 document errors will be returned. Any document with errors will not be used throughout training. |

### `GoogleCloudDocumentaiV1TrainProcessorVersionRequest` fields

| Field | Type | Description |
|---|---|---|
| `baseProcessorVersion` | string | Optional. The processor version to use as a base for training. This processor version must be a child of `parent`. Format: `projects/{project}/locations/{location}/processors/{processor}/processorVersions/{processorVersion}`. |
| `customDocumentExtractionOptions` | GoogleCloudDocumentaiV1TrainProcessorVersionRequestCustomDocumentExtractionOptions | Options to control Custom Document Extraction (CDE) Processor. |
| `documentSchema` | GoogleCloudDocumentaiV1DocumentSchema | Optional. The schema the processor version will be trained with. |
| `foundationModelTuningOptions` | GoogleCloudDocumentaiV1TrainProcessorVersionRequestFoundationModelTuningOptions | Options to control foundation model tuning of a processor. |
| `inputData` | GoogleCloudDocumentaiV1TrainProcessorVersionRequestInputData | Optional. The input data used to train the ProcessorVersion. |
| `processorVersion` | GoogleCloudDocumentaiV1ProcessorVersion | Required. The processor version to be created. |

### `GoogleCloudDocumentaiV1TrainProcessorVersionRequestCustomDocumentExtractionOptions` fields

| Field | Type | Description |
|---|---|---|
| `trainingMethod` | string enum | Optional. Training method to use for CDE training. Values: `TRAINING_METHOD_UNSPECIFIED`, `MODEL_BASED`, `TEMPLATE_BASED`. |

### `GoogleCloudDocumentaiV1TrainProcessorVersionRequestFoundationModelTuningOptions` fields

| Field | Type | Description |
|---|---|---|
| `learningRateMultiplier` | number (float) | Optional. The multiplier to apply to the recommended learning rate. Valid values are between 0.1 and 10. If not provided, recommended learning rate will be used. |
| `previousFineTunedProcessorVersionName` | string | Optional. Resource name of a previously fine tuned version ID to copy the overwritten configs from. The base_processor_version should be newer than the base processor version used to fine tune this provided processor version. Format: `projects/{project}/locations/{location}/processors/{processor}/processorVersions/{processorVersion}`. |
| `trainSteps` | integer (int32) | Optional. The number of steps to run for model tuning. Valid values are between 1 and 400. If not provided, recommended steps will be used. |

### `GoogleCloudDocumentaiV1TrainProcessorVersionRequestInputData` fields

| Field | Type | Description |
|---|---|---|
| `testDocuments` | GoogleCloudDocumentaiV1BatchDocumentsInputConfig | The documents used for testing the trained version. |
| `trainingDocuments` | GoogleCloudDocumentaiV1BatchDocumentsInputConfig | The documents used for training the new version. |

### `GoogleCloudDocumentaiV1TrainProcessorVersionResponse` fields

| Field | Type | Description |
|---|---|---|
| `processorVersion` | string | The resource name of the processor version produced by training. |

### `GoogleCloudDocumentaiV1UndeployProcessorVersionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `commonMetadata` | GoogleCloudDocumentaiV1CommonOperationMetadata | The basic metadata of the long-running operation. |

### `GoogleCloudDocumentaiV1Vertex` fields

| Field | Type | Description |
|---|---|---|
| `x` | integer (int32) | X coordinate. |
| `y` | integer (int32) | Y coordinate (starts from the top of the image). |

### `GoogleCloudDocumentaiV1beta3Barcode` fields

| Field | Type | Description |
|---|---|---|
| `format` | string | Format of a barcode. The supported formats are: - `CODE_128`: Code 128 type. - `CODE_39`: Code 39 type. - `CODE_93`: Code 93 type. - `CODABAR`: Codabar type. - `DATA_MATRIX`: 2D Data Matrix type. - `ITF`: ITF type. - `EAN_13`: EAN-13 type. - `EAN_8`: EAN-8 type. - `QR_CODE`: 2D QR code type. - `UPC_A`: UPC-A type. - `UPC_E`: UPC-E type. - `PDF417`: PDF417 type. - `AZTEC`: 2D Aztec code type. - `DATABAR`: GS1 DataBar code type. |
| `rawValue` | string | Raw value encoded in the barcode. For example: `'MEBKM:TITLE:Google;URL:https://www.google.com;;'`. |
| `valueFormat` | string | Value format describes the format of the value that a barcode encodes. The supported formats are: - `CONTACT_INFO`: Contact information. - `EMAIL`: Email address. - `ISBN`: ISBN identifier. - `PHONE`: Phone number. - `PRODUCT`: Product. - `SMS`: SMS message. - `TEXT`: Text string. - `URL`: URL address. - `WIFI`: Wifi information. - `GEO`: Geo-localization. - `CALENDAR_EVENT`: Calendar event. - `DRIVER_LICENSE`: Driver's license. |

### `GoogleCloudDocumentaiV1beta3BatchDatasetDocuments` fields

| Field | Type | Description |
|---|---|---|
| `filter` | string | A filter matching the documents. Follows the same format and restriction as \[google.cloud.documentai.master.ListDocumentsRequest.filter\]. |
| `individualDocumentIds` | GoogleCloudDocumentaiV1beta3BatchDatasetDocumentsIndividualDocumentIds | Document identifiers. |

### `GoogleCloudDocumentaiV1beta3BatchDatasetDocumentsIndividualDocumentIds` fields

| Field | Type | Description |
|---|---|---|
| `documentIds` | `array<GoogleCloudDocumentaiV1beta3DocumentId>` | Required. List of Document IDs indicating where the actual documents are stored. |

### `GoogleCloudDocumentaiV1beta3BatchDeleteDocumentsMetadata` fields

| Field | Type | Description |
|---|---|---|
| `commonMetadata` | GoogleCloudDocumentaiV1beta3CommonOperationMetadata | The basic metadata of the long-running operation. |
| `errorDocumentCount` | integer (int32) | Total number of documents that failed to be deleted in storage. |
| `individualBatchDeleteStatuses` | `array<GoogleCloudDocumentaiV1beta3BatchDeleteDocumentsMetadataIndividualBatchDeleteStatus>` | The list of response details of each document. |
| `totalDocumentCount` | integer (int32) | Total number of documents deleting from dataset. |

### `GoogleCloudDocumentaiV1beta3BatchDeleteDocumentsMetadataIndividualBatchDeleteStatus` fields

| Field | Type | Description |
|---|---|---|
| `documentId` | GoogleCloudDocumentaiV1beta3DocumentId | The document ID of the document. |
| `status` | GoogleRpcStatus | The status of deleting the document in storage. |

### `GoogleCloudDocumentaiV1beta3BatchDeleteDocumentsRequest` fields

| Field | Type | Description |
|---|---|---|
| `datasetDocuments` | GoogleCloudDocumentaiV1beta3BatchDatasetDocuments | Required. Dataset documents input. If given `filter`, all documents satisfying the filter will be deleted. If given documentIds, a maximum of 50 documents can be deleted in a batch. The request will be rejected if more than 50 document_ids are provided. |

### `GoogleCloudDocumentaiV1beta3BatchDocumentsInputConfig` fields

| Field | Type | Description |
|---|---|---|
| `gcsDocuments` | GoogleCloudDocumentaiV1beta3GcsDocuments | The set of documents individually specified on Cloud Storage. |
| `gcsPrefix` | GoogleCloudDocumentaiV1beta3GcsPrefix | The set of documents that match the specified Cloud Storage `gcs_prefix`. |

### `GoogleCloudDocumentaiV1beta3BatchProcessMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | The creation time of the operation. |
| `individualProcessStatuses` | `array<GoogleCloudDocumentaiV1beta3BatchProcessMetadataIndividualProcessStatus>` | The list of response details of each document. |
| `state` | string enum | The state of the current batch processing. Values: `STATE_UNSPECIFIED`, `WAITING`, `RUNNING`, `SUCCEEDED`, `CANCELLING`, `CANCELLED`, `FAILED`. |
| `stateMessage` | string | A message providing more details about the current state of processing. For example, the error message if the operation is failed. |
| `updateTime` | string (google-datetime) | The last update time of the operation. |

### `GoogleCloudDocumentaiV1beta3BatchProcessMetadataIndividualProcessStatus` fields

| Field | Type | Description |
|---|---|---|
| `humanReviewOperation` | string | The name of the operation triggered by the processed document. If the human review process isn't triggered, this field will be empty. It has the same response type and metadata as the long-running operation returned by the ReviewDocument method. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `humanReviewStatus` | GoogleCloudDocumentaiV1beta3HumanReviewStatus | The status of human review on the processed document. |
| `inputGcsSource` | string | The source of the document, same as the input_gcs_source field in the request when the batch process started. |
| `outputGcsDestination` | string | The Cloud Storage output destination (in the request as DocumentOutputConfig.GcsOutputConfig.gcs_uri) of the processed document if it was successful, otherwise empty. |
| `status` | GoogleRpcStatus | The status processing the document. |

### `GoogleCloudDocumentaiV1beta3BatchProcessRequest` fields

| Field | Type | Description |
|---|---|---|
| `documentOutputConfig` | GoogleCloudDocumentaiV1beta3DocumentOutputConfig | The output configuration for the BatchProcessDocuments method. |
| `inputConfigs` | `array<GoogleCloudDocumentaiV1beta3BatchProcessRequestBatchInputConfig>` | The input config for each single document in the batch process. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `inputDocuments` | GoogleCloudDocumentaiV1beta3BatchDocumentsInputConfig | The input documents for the BatchProcessDocuments method. |
| `labels` | `map<string, string>` | Optional. The labels with user-defined metadata for the request. Label keys and values can be no longer than 63 characters (Unicode codepoints) and can only contain lowercase letters, numeric characters, underscores, and dashes. International characters are allowed. Label values are optional. Label keys must start with a letter. |
| `outputConfig` | GoogleCloudDocumentaiV1beta3BatchProcessRequestBatchOutputConfig | The overall output config for batch process. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `processOptions` | GoogleCloudDocumentaiV1beta3ProcessOptions | Inference-time options for the process API |
| `skipHumanReview` | boolean | Whether human review should be skipped for this request. Default to `false`. Deprecated (`deprecated: true` in the Discovery document; see Notes). |

### `GoogleCloudDocumentaiV1beta3BatchProcessRequestBatchInputConfig` fields

| Field | Type | Description |
|---|---|---|
| `gcsSource` | string | The Cloud Storage location as the source of the document. |
| `mimeType` | string | An IANA published media type (MIME type) (https://www.iana.org/assignments/media-types/media-types.xhtml) of the input. If the input is a raw document, refer to supported file types (https://cloud.google.com/document-ai/docs/file-types) for the list of media types. If the input is a Document, the type should be `application/json`. |

### `GoogleCloudDocumentaiV1beta3BatchProcessRequestBatchOutputConfig` fields

| Field | Type | Description |
|---|---|---|
| `gcsDestination` | string | The output Cloud Storage directory to put the processed documents. |

### `GoogleCloudDocumentaiV1beta3BoundingPoly` fields

| Field | Type | Description |
|---|---|---|
| `normalizedVertices` | `array<GoogleCloudDocumentaiV1beta3NormalizedVertex>` | The bounding polygon normalized vertices. |
| `vertices` | `array<GoogleCloudDocumentaiV1beta3Vertex>` | The bounding polygon vertices. |

### `GoogleCloudDocumentaiV1beta3CommonOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | The creation time of the operation. |
| `resource` | string | A related resource to this operation. |
| `state` | string enum | The state of the operation. Values: `STATE_UNSPECIFIED`, `RUNNING`, `CANCELLING`, `SUCCEEDED`, `FAILED`, `CANCELLED`. |
| `stateMessage` | string | A message providing more details about the current state of processing. |
| `updateTime` | string (google-datetime) | The last update time of the operation. |

### `GoogleCloudDocumentaiV1beta3Dataset` fields

| Field | Type | Description |
|---|---|---|
| `documentWarehouseConfig` | GoogleCloudDocumentaiV1beta3DatasetDocumentWarehouseConfig | Optional. Deprecated. Warehouse-based dataset configuration is not supported. |
| `gcsManagedConfig` | GoogleCloudDocumentaiV1beta3DatasetGCSManagedConfig | Optional. User-managed Cloud Storage dataset configuration. Use this configuration if the dataset documents are stored under a user-managed Cloud Storage location. |
| `name` | string | Dataset resource name. Format: `projects/{project}/locations/{location}/processors/{processor}/dataset` |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. Reserved for future use. |
| `state` | string enum | Required. State of the dataset. Ignored when updating dataset. Values: `STATE_UNSPECIFIED`, `UNINITIALIZED`, `INITIALIZING`, `INITIALIZED`. |
| `unmanagedDatasetConfig` | GoogleCloudDocumentaiV1beta3DatasetUnmanagedDatasetConfig | Optional. Unmanaged dataset configuration. Use this configuration if the dataset documents are managed by the document service internally (not user-managed). |

### `GoogleCloudDocumentaiV1beta3DatasetDocumentWarehouseConfig` fields

| Field | Type | Description |
|---|---|---|
| `collection` | string | Output only. The collection in Document AI Warehouse associated with the dataset. |
| `schema` | string | Output only. The schema in Document AI Warehouse associated with the dataset. |

### `GoogleCloudDocumentaiV1beta3DatasetGCSManagedConfig` fields

| Field | Type | Description |
|---|---|---|
| `gcsPrefix` | GoogleCloudDocumentaiV1beta3GcsPrefix | Required. The Cloud Storage URI (a directory) where the documents belonging to the dataset must be stored. |

### `GoogleCloudDocumentaiV1beta3DatasetSchema` fields

| Field | Type | Description |
|---|---|---|
| `documentSchema` | GoogleCloudDocumentaiV1beta3DocumentSchema | Optional. Schema of the dataset. |
| `name` | string | Dataset schema resource name. Format: `projects/{project}/locations/{location}/processors/{processor}/dataset/datasetSchema` |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. Reserved for future use. |

### `GoogleCloudDocumentaiV1beta3DeleteProcessorMetadata` fields

| Field | Type | Description |
|---|---|---|
| `commonMetadata` | GoogleCloudDocumentaiV1beta3CommonOperationMetadata | The basic metadata of the long-running operation. |

### `GoogleCloudDocumentaiV1beta3DeleteProcessorVersionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `commonMetadata` | GoogleCloudDocumentaiV1beta3CommonOperationMetadata | The basic metadata of the long-running operation. |

### `GoogleCloudDocumentaiV1beta3DeployProcessorVersionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `commonMetadata` | GoogleCloudDocumentaiV1beta3CommonOperationMetadata | The basic metadata of the long-running operation. |

### `GoogleCloudDocumentaiV1beta3DisableProcessorMetadata` fields

| Field | Type | Description |
|---|---|---|
| `commonMetadata` | GoogleCloudDocumentaiV1beta3CommonOperationMetadata | The basic metadata of the long-running operation. |

### `GoogleCloudDocumentaiV1beta3Document` fields

| Field | Type | Description |
|---|---|---|
| `blobAssets` | `array<GoogleCloudDocumentaiV1beta3DocumentBlobAsset>` | Optional. The blob assets in this document. This is used to store the content of the inline blobs in this document, for example, image bytes, such that it can be referenced by other fields in the document via asset ID. |
| `chunkedDocument` | GoogleCloudDocumentaiV1beta3DocumentChunkedDocument | Document chunked based on chunking config. |
| `content` | string (byte) | Optional. Inline document content, represented as a stream of bytes. Note: As with all `bytes` fields, protobuffers use a pure binary representation, whereas JSON representations use base64. |
| `docid` | string | Optional. An internal identifier for document. Should be loggable (no PII). |
| `documentLayout` | GoogleCloudDocumentaiV1beta3DocumentDocumentLayout | Parsed layout of the document. |
| `entities` | `array<GoogleCloudDocumentaiV1beta3DocumentEntity>` | A list of entities detected on Document.text. For document shards, entities in this list may cross shard boundaries. |
| `entitiesRevisionId` | string | The entity revision ID that `document.entities` field is based on. If this field and `entities_revisions` are set, the entities in `document.entities` are the entities in the entity revision with this ID. The `document.entity_validation_output` field is the `entity_validation_output` field in this entity revision. |
| `entitiesRevisions` | `array<GoogleCloudDocumentaiV1beta3DocumentEntitiesRevision>` | A list of entity revisions. The entity revisions are appended to the document in the processing order. This field can be used for comparing the entity extraction results at different stages of the processing. |
| `entityRelations` | `array<GoogleCloudDocumentaiV1beta3DocumentEntityRelation>` | Placeholder. Relationship among Document.entities. |
| `entityValidationOutput` | GoogleCloudDocumentaiV1beta3DocumentEntityValidationOutput | The entity validation output for the document. This is the validation output for `document.entities` field. |
| `error` | GoogleRpcStatus | Any error that occurred while processing this document. |
| `mimeType` | string | An IANA published media type (MIME type) (https://www.iana.org/assignments/media-types/media-types.xhtml). |
| `pages` | `array<GoogleCloudDocumentaiV1beta3DocumentPage>` | Visual page layout for the Document. |
| `revisions` | `array<GoogleCloudDocumentaiV1beta3DocumentRevision>` | Placeholder. Revision history of this document. |
| `shardInfo` | GoogleCloudDocumentaiV1beta3DocumentShardInfo | Information about the sharding if this document is sharded part of a larger document. If the document is not sharded, this message is not specified. |
| `text` | string | Optional. UTF-8 encoded text in reading order from the document. |
| `textChanges` | `array<GoogleCloudDocumentaiV1beta3DocumentTextChange>` | Placeholder. A list of text corrections made to Document.text. This is usually used for annotating corrections to OCR mistakes. Text changes for a given revision may not overlap with each other. |
| `textStyles` | `array<GoogleCloudDocumentaiV1beta3DocumentStyle>` | Styles for the Document.text. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `uri` | string | Optional. Currently supports Google Cloud Storage URI of the form `gs://bucket_name/object_name`. Object versioning is not supported. For more information, refer to Google Cloud Storage Request URIs (https://cloud.google.com/storage/docs/reference-uris). |

### `GoogleCloudDocumentaiV1beta3DocumentAnnotations` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | The description of the content with this annotation. |

### `GoogleCloudDocumentaiV1beta3DocumentBlobAsset` fields

| Field | Type | Description |
|---|---|---|
| `assetId` | string | Optional. The ID of the blob asset. |
| `content` | string (byte) | Optional. The content of the blob asset, for example, image bytes. |
| `mimeType` | string | The mime type of the blob asset. An IANA published media type (MIME type) (https://www.iana.org/assignments/media-types/media-types.xhtml). |

### `GoogleCloudDocumentaiV1beta3DocumentChunkedDocument` fields

| Field | Type | Description |
|---|---|---|
| `chunks` | `array<GoogleCloudDocumentaiV1beta3DocumentChunkedDocumentChunk>` | List of chunks. |

### `GoogleCloudDocumentaiV1beta3DocumentChunkedDocumentChunk` fields

| Field | Type | Description |
|---|---|---|
| `chunkFields` | `array<GoogleCloudDocumentaiV1beta3DocumentChunkedDocumentChunkChunkField>` | Chunk fields inside this chunk. |
| `chunkId` | string | ID of the chunk. |
| `content` | string | Text content of the chunk. |
| `pageFooters` | `array<GoogleCloudDocumentaiV1beta3DocumentChunkedDocumentChunkChunkPageFooter>` | Page footers associated with the chunk. |
| `pageHeaders` | `array<GoogleCloudDocumentaiV1beta3DocumentChunkedDocumentChunkChunkPageHeader>` | Page headers associated with the chunk. |
| `pageSpan` | GoogleCloudDocumentaiV1beta3DocumentChunkedDocumentChunkChunkPageSpan | Page span of the chunk. |
| `sourceBlockIds` | `array<string>` | Unused. |

### `GoogleCloudDocumentaiV1beta3DocumentChunkedDocumentChunkChunkField` fields

| Field | Type | Description |
|---|---|---|
| `imageChunkField` | GoogleCloudDocumentaiV1beta3DocumentChunkedDocumentChunkImageChunkField | The image chunk field in the chunk. |
| `tableChunkField` | GoogleCloudDocumentaiV1beta3DocumentChunkedDocumentChunkTableChunkField | The table chunk field in the chunk. |

### `GoogleCloudDocumentaiV1beta3DocumentChunkedDocumentChunkChunkPageFooter` fields

| Field | Type | Description |
|---|---|---|
| `pageSpan` | GoogleCloudDocumentaiV1beta3DocumentChunkedDocumentChunkChunkPageSpan | Page span of the footer. |
| `text` | string | Footer in text format. |

### `GoogleCloudDocumentaiV1beta3DocumentChunkedDocumentChunkChunkPageHeader` fields

| Field | Type | Description |
|---|---|---|
| `pageSpan` | GoogleCloudDocumentaiV1beta3DocumentChunkedDocumentChunkChunkPageSpan | Page span of the header. |
| `text` | string | Header in text format. |

### `GoogleCloudDocumentaiV1beta3DocumentChunkedDocumentChunkChunkPageSpan` fields

| Field | Type | Description |
|---|---|---|
| `pageEnd` | integer (int32) | Page where chunk ends in the document. |
| `pageStart` | integer (int32) | Page where chunk starts in the document. |

### `GoogleCloudDocumentaiV1beta3DocumentChunkedDocumentChunkImageChunkField` fields

| Field | Type | Description |
|---|---|---|
| `annotations` | GoogleCloudDocumentaiV1beta3DocumentAnnotations | Annotation of the image chunk field. |
| `blobAssetId` | string | Optional. Asset ID of the inline image. If set, find the image content in the blob_assets field. |
| `dataUri` | string | Optional. Data URI of the image. It is composed of four parts: a prefix (data:), a MIME type indicating the type of data, an optional base64 token if non-textual, and the data itself: data:, |
| `gcsUri` | string | Optional. Google Cloud Storage URI of the image. |

### `GoogleCloudDocumentaiV1beta3DocumentChunkedDocumentChunkTableChunkField` fields

| Field | Type | Description |
|---|---|---|
| `annotations` | GoogleCloudDocumentaiV1beta3DocumentAnnotations | Annotation of the table chunk field. |

### `GoogleCloudDocumentaiV1beta3DocumentDocumentLayout` fields

| Field | Type | Description |
|---|---|---|
| `blocks` | `array<GoogleCloudDocumentaiV1beta3DocumentDocumentLayoutDocumentLayoutBlock>` | List of blocks in the document. |

### `GoogleCloudDocumentaiV1beta3DocumentDocumentLayoutDocumentLayoutBlock` fields

| Field | Type | Description |
|---|---|---|
| `blockId` | string | ID of the block. |
| `boundingBox` | GoogleCloudDocumentaiV1beta3BoundingPoly | Identifies the bounding box for the block. |
| `imageBlock` | GoogleCloudDocumentaiV1beta3DocumentDocumentLayoutDocumentLayoutBlockLayoutImageBlock | Block consisting of image content. |
| `listBlock` | GoogleCloudDocumentaiV1beta3DocumentDocumentLayoutDocumentLayoutBlockLayoutListBlock | Block consisting of list content/structure. |
| `pageSpan` | GoogleCloudDocumentaiV1beta3DocumentDocumentLayoutDocumentLayoutBlockLayoutPageSpan | Page span of the block. |
| `tableBlock` | GoogleCloudDocumentaiV1beta3DocumentDocumentLayoutDocumentLayoutBlockLayoutTableBlock | Block consisting of table content/structure. |
| `textBlock` | GoogleCloudDocumentaiV1beta3DocumentDocumentLayoutDocumentLayoutBlockLayoutTextBlock | Block consisting of text content. |

### `GoogleCloudDocumentaiV1beta3DocumentDocumentLayoutDocumentLayoutBlockLayoutImageBlock` fields

| Field | Type | Description |
|---|---|---|
| `annotations` | GoogleCloudDocumentaiV1beta3DocumentAnnotations | Annotation of the image block. |
| `blobAssetId` | string | Optional. Asset ID of the inline image. If set, find the image content in the blob_assets field. |
| `dataUri` | string | Optional. Data URI of the image. It is composed of four parts: a prefix (data:), a MIME type indicating the type of data, an optional base64 token if non-textual, and the data itself: data:, |
| `gcsUri` | string | Optional. Google Cloud Storage URI of the image. |
| `imageText` | string | Text extracted from the image using OCR or alt text describing the image. |
| `mimeType` | string | Mime type of the image. An IANA published media type (MIME type) (https://www.iana.org/assignments/media-types/media-types.xhtml). |

### `GoogleCloudDocumentaiV1beta3DocumentDocumentLayoutDocumentLayoutBlockLayoutListBlock` fields

| Field | Type | Description |
|---|---|---|
| `listEntries` | `array<GoogleCloudDocumentaiV1beta3DocumentDocumentLayoutDocumentLayoutBlockLayoutListEntry>` | List entries that constitute a list block. |
| `type` | string | Type of the list_entries (if exist). Available options are `ordered` and `unordered`. |

### `GoogleCloudDocumentaiV1beta3DocumentDocumentLayoutDocumentLayoutBlockLayoutListEntry` fields

| Field | Type | Description |
|---|---|---|
| `blocks` | `array<GoogleCloudDocumentaiV1beta3DocumentDocumentLayoutDocumentLayoutBlock>` | A list entry is a list of blocks. Repeated blocks support further hierarchies and nested blocks. |

### `GoogleCloudDocumentaiV1beta3DocumentDocumentLayoutDocumentLayoutBlockLayoutPageSpan` fields

| Field | Type | Description |
|---|---|---|
| `pageEnd` | integer (int32) | Page where block ends in the document. |
| `pageStart` | integer (int32) | Page where block starts in the document. |

### `GoogleCloudDocumentaiV1beta3DocumentDocumentLayoutDocumentLayoutBlockLayoutTableBlock` fields

| Field | Type | Description |
|---|---|---|
| `annotations` | GoogleCloudDocumentaiV1beta3DocumentAnnotations | Annotation of the table block. |
| `bodyRows` | `array<GoogleCloudDocumentaiV1beta3DocumentDocumentLayoutDocumentLayoutBlockLayoutTableRow>` | Body rows containing main table content. |
| `caption` | string | Table caption/title. |
| `headerRows` | `array<GoogleCloudDocumentaiV1beta3DocumentDocumentLayoutDocumentLayoutBlockLayoutTableRow>` | Header rows at the top of the table. |

### `GoogleCloudDocumentaiV1beta3DocumentDocumentLayoutDocumentLayoutBlockLayoutTableCell` fields

| Field | Type | Description |
|---|---|---|
| `blocks` | `array<GoogleCloudDocumentaiV1beta3DocumentDocumentLayoutDocumentLayoutBlock>` | A table cell is a list of blocks. Repeated blocks support further hierarchies and nested blocks. |
| `colSpan` | integer (int32) | How many columns this cell spans. |
| `rowSpan` | integer (int32) | How many rows this cell spans. |

### `GoogleCloudDocumentaiV1beta3DocumentDocumentLayoutDocumentLayoutBlockLayoutTableRow` fields

| Field | Type | Description |
|---|---|---|
| `cells` | `array<GoogleCloudDocumentaiV1beta3DocumentDocumentLayoutDocumentLayoutBlockLayoutTableCell>` | A table row is a list of table cells. |

### `GoogleCloudDocumentaiV1beta3DocumentDocumentLayoutDocumentLayoutBlockLayoutTextBlock` fields

| Field | Type | Description |
|---|---|---|
| `annotations` | GoogleCloudDocumentaiV1beta3DocumentAnnotations | Annotation of the text block. |
| `blocks` | `array<GoogleCloudDocumentaiV1beta3DocumentDocumentLayoutDocumentLayoutBlock>` | A text block could further have child blocks. Repeated blocks support further hierarchies and nested blocks. |
| `text` | string | Text content stored in the block. |
| `type` | string | Type of the text in the block. Available options are: `paragraph`, `subtitle`, `heading-1`, `heading-2`, `heading-3`, `heading-4`, `heading-5`, `header`, `footer`. |

### `GoogleCloudDocumentaiV1beta3DocumentEntitiesRevision` fields

| Field | Type | Description |
|---|---|---|
| `entities` | `array<GoogleCloudDocumentaiV1beta3DocumentEntity>` | The entities in this revision. |
| `entityValidationOutput` | GoogleCloudDocumentaiV1beta3DocumentEntityValidationOutput | The entity validation output for this revision. |
| `provenance` | GoogleCloudDocumentaiV1beta3DocumentProvenance | Optional. The history of this revision. |
| `revisionId` | string | The revision id. |

### `GoogleCloudDocumentaiV1beta3DocumentEntity` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | Optional. Confidence of detected Schema entity. Range `[0, 1]`. |
| `id` | string | Optional. Canonical id. This will be a unique value in the entity list for this document. |
| `mentionId` | string | Optional. Deprecated. Use `id` field instead. |
| `mentionText` | string | Optional. Text value of the entity, for example, `1600 Amphitheatre Pkwy`. |
| `method` | string enum | Optional. Specifies how the entity's value is obtained. Values: `METHOD_UNSPECIFIED`, `EXTRACT`, `DERIVE`. |
| `normalizedValue` | GoogleCloudDocumentaiV1beta3DocumentEntityNormalizedValue | Optional. Normalized entity value. Absent if the extracted value could not be converted or the type (for example, address) is not supported for certain parsers. This field is also only populated for certain supported document types. |
| `pageAnchor` | GoogleCloudDocumentaiV1beta3DocumentPageAnchor | Optional. Represents the provenance of this entity wrt. the location on the page where it was found. |
| `properties` | `array<GoogleCloudDocumentaiV1beta3DocumentEntity>` | Optional. Entities can be nested to form a hierarchical data structure representing the content in the document. |
| `provenance` | GoogleCloudDocumentaiV1beta3DocumentProvenance | Optional. The history of this annotation. |
| `redacted` | boolean | Optional. Whether the entity will be redacted for de-identification purposes. |
| `textAnchor` | GoogleCloudDocumentaiV1beta3DocumentTextAnchor | Optional. Provenance of the entity. Text anchor indexing into the Document.text. |
| `type` | string | Required. Entity type from a schema, for example, `Address`. |

### `GoogleCloudDocumentaiV1beta3DocumentEntityNormalizedValue` fields

| Field | Type | Description |
|---|---|---|
| `addressValue` | GoogleTypePostalAddress | Postal address. See also: https://github.com/googleapis/googleapis/blob/master/google/type/postal_address.proto |
| `booleanValue` | boolean | Boolean value. Can be used for entities with binary values, or for checkboxes. |
| `dateValue` | GoogleTypeDate | Date value. Includes year, month, day. See also: https://github.com/googleapis/googleapis/blob/master/google/type/date.proto |
| `datetimeValue` | GoogleTypeDateTime | DateTime value. Includes date, time, and timezone. See also: https://github.com/googleapis/googleapis/blob/master/google/type/datetime.proto |
| `floatValue` | number (float) | Float value. |
| `integerValue` | integer (int32) | Integer value. |
| `moneyValue` | GoogleTypeMoney | Money value. See also: https://github.com/googleapis/googleapis/blob/master/google/type/money.proto |
| `signatureValue` | boolean | A signature, which is a graphical representation of a person's name, often used to sign a document. |
| `text` | string | Optional. An optional field to store a normalized string. For some entity types, one of respective `structured_value` fields may also be populated. Also not all the types of `structured_value` will be normalized. For example, some processors may not generate `float` or `integer` normalized text by default. Below are sample formats mapped to structured values. - Money/Currency type (`money_value`) is in the ISO 4217 text format. - Date type (`date_value`) is in the ISO 8601 text format. - Datetime type (`datetime_value`) is in the ISO 8601 text format. |

### `GoogleCloudDocumentaiV1beta3DocumentEntityRelation` fields

| Field | Type | Description |
|---|---|---|
| `objectId` | string | Object entity id. |
| `relation` | string | Relationship description. |
| `subjectId` | string | Subject entity id. |

### `GoogleCloudDocumentaiV1beta3DocumentEntityValidationOutput` fields

| Field | Type | Description |
|---|---|---|
| `passAllRules` | boolean | The overall result of the validation, true if all applicable rules are valid. |
| `validationResults` | `array<GoogleCloudDocumentaiV1beta3DocumentEntityValidationOutputValidationResult>` | The result of each validation rule. |

## Notes

- Generated from the Discovery document(s) v1, v1beta3 of `documentai` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/documentai.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20260929) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/documentai.v1.json, v1beta3 (revision 20260929) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/documentai.v1beta3.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Type names and versions: the `Version` line of a type names the Discovery document it was taken from. A type name carries the API version the type belongs to (for example `V1`, `V1alpha` or `V1beta`), and a Discovery document can also define types of other versions, so a `v1` document can contain a type whose name carries `V1beta`. A method uses the exact type name its request or response names in the REST reference; search this category's pages for that exact type name (README.md lists only the first and last type of each page), if it is not there, search the `schemas` of the pinned Discovery document that the referencing type came from (its `Version` line and the `Generated from` line) for the full `$ref` name, and do not assume that a type of another version applies to the method.
- Deprecated enum values: a value marked "(deprecated)" in a Values list is marked deprecated in the Discovery document (its `enumDeprecated` entry, or an `enumDescriptions` entry that begins with "Deprecated"); where that entry reads "Deprecated: Use `X` instead.", the mark names `X`. Use the named replacement, or a value that is not deprecated, in new requests.
- Source inconsistency: `ProcessorType.name` (v1 and v1beta3) gives the format `projects/{project}/processorTypes/{processor_type}` (no `locations`; the proto comments in google/cloud/documentai/v1/processor_type.proto and v1beta3/processor_type.proto at googleapis commit `97f6460` have the same text), while the resource pattern in the same protos is `projects/{project}/locations/{location}/processorTypes/{processor_type}` and the Discovery path pattern of `documentai.projects.locations.processorTypes.get` is `^projects/[^/]+/locations/[^/]+/processorTypes/[^/]+$`.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `GoogleCloudDocumentaiV1DocumentPageParagraph.provenance` (v1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDocumentaiV1DocumentPageTable.provenance` (v1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDocumentaiV1DocumentPageToken.provenance` (v1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDocumentaiV1DocumentProvenance.id` (v1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDocumentaiV1DocumentProvenance.revision` (v1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDocumentaiV1DocumentProvenanceParent.id` (v1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDocumentaiV1DocumentRevision.parent` (v1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDocumentaiV1DocumentTextChange.provenance` (v1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDocumentaiV1OcrConfig.computeStyleInfo` (v1) (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "Deprecated, use PremiumFeatures.compute_style_info instead."
- Deprecated: `GoogleCloudDocumentaiV1ProcessRequest.skipHumanReview` (v1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDocumentaiV1beta3BatchProcessMetadataIndividualProcessStatus.humanReviewOperation` (v1, v1beta3) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDocumentaiV1beta3BatchProcessRequest.inputConfigs` (v1beta3) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDocumentaiV1beta3BatchProcessRequest.outputConfig` (v1beta3) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDocumentaiV1beta3BatchProcessRequest.skipHumanReview` (v1beta3) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDocumentaiV1beta3Dataset.documentWarehouseConfig` (v1, v1beta3) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDocumentaiV1beta3Document.textStyles` (v1beta3) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Source: https://documentai.googleapis.com/$discovery/rest?version=v1, https://documentai.googleapis.com/$discovery/rest?version=v1beta3 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
