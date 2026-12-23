---
source:
  - https://documentai.googleapis.com/$discovery/rest?version=v1
  - https://documentai.googleapis.com/$discovery/rest?version=v1beta3
---

# Cloud Document AI API message schemas (documentai) (part 3/4)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/documentai/`.

### `GoogleCloudDocumentaiV1beta3DocumentEntityValidationOutputValidationResult`

- Validation result for a single validation rule.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3DocumentId`

- Document Identifier.
- Version: v1 (the Discovery document version; the type name carries `V1beta3`, see Notes) (same fields in v1beta3)

### `GoogleCloudDocumentaiV1beta3DocumentIdGCSManagedDocumentId`

- Identifies a document uniquely within the scope of a dataset in the user-managed Cloud Storage option.
- Version: v1 (the Discovery document version; the type name carries `V1beta3`, see Notes) (same fields in v1beta3)

### `GoogleCloudDocumentaiV1beta3DocumentIdUnmanagedDocumentId`

- Identifies a document uniquely within the scope of a dataset in unmanaged option.
- Version: v1 (the Discovery document version; the type name carries `V1beta3`, see Notes) (same fields in v1beta3)

### `GoogleCloudDocumentaiV1beta3DocumentMetadata`

- Metadata about a document.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3DocumentOutputConfig`

- Config that controls the output of documents. All documents will be written as a JSON file.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3DocumentOutputConfigGcsOutputConfig`

- The configuration used when outputting documents.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3DocumentOutputConfigGcsOutputConfigShardingConfig`

- The sharding config for the output document.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3DocumentPage`

- A page in a Document.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3DocumentPageAnchor`

- Referencing the visual context of the entity in the Document.pages. Page anchors can be cross-page, consist of multiple bounding polygons and optionally reference specific layout element types.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3DocumentPageAnchorPageRef`

- Represents a weak reference to a page element within a document.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3DocumentPageBlock`

- A block has a set of lines (collected into paragraphs) that have a common line-spacing and orientation.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3DocumentPageDetectedBarcode`

- A detected barcode.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3DocumentPageDetectedLanguage`

- Detected language for a structural component.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3DocumentPageDimension`

- Dimension for the page.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3DocumentPageFormField`

- A form field detected on the page.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3DocumentPageImage`

- Rendered image contents for this page.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3DocumentPageImageQualityScores`

- Image quality scores for the page image.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3DocumentPageImageQualityScoresDetectedDefect`

- Image Quality Defects
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3DocumentPageLayout`

- Visual element describing a layout unit on a page.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3DocumentPageLine`

- A collection of tokens that a human would perceive as a line. Does not cross column boundaries, can be horizontal, vertical, etc.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3DocumentPageMatrix`

- Representation for transformation matrix, intended to be compatible and used with OpenCV format for image manipulation.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3DocumentPageParagraph`

- A collection of lines that a human would perceive as a paragraph.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3DocumentPageSymbol`

- A detected symbol.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3DocumentPageTable`

- A table representation similar to HTML table structure.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3DocumentPageTableTableCell`

- A cell representation inside the table.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3DocumentPageTableTableRow`

- A row of table cells.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3DocumentPageToken`

- A detected token.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3DocumentPageTokenDetectedBreak`

- Detected break at the end of a Token.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3DocumentPageTokenStyleInfo`

- Font and other text style attributes.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3DocumentPageVisualElement`

- Detected non-text visual elements, for example, checkbox, signature etc. on the page.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3DocumentProvenance`

- Structure to identify provenance relationships between annotations in different revisions.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3DocumentProvenanceParent`

- The parent element the current element is based on. Used for referencing/aligning, removal and replacement operations.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3DocumentRevision`

- Contains past or forward revisions of this document.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3DocumentRevisionHumanReview`

- Human Review information of the document.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3DocumentSchema`

- The schema defines the output of the processed document by a processor.
- Version: v1 (the Discovery document version; the type name carries `V1beta3`, see Notes) (same fields in v1beta3)

### `GoogleCloudDocumentaiV1beta3DocumentSchemaEntityType`

- EntityType is the wrapper of a label of the corresponding model with detailed attributes and limitations for entity-based processors. Multiple types can also compose a dependency tree to represent nested types.
- Version: v1 (the Discovery document version; the type name carries `V1beta3`, see Notes) (same fields in v1beta3)

### `GoogleCloudDocumentaiV1beta3DocumentSchemaEntityTypeEnumValues`

- Defines the a list of enum values.
- Version: v1 (the Discovery document version; the type name carries `V1beta3`, see Notes) (same fields in v1beta3)

### `GoogleCloudDocumentaiV1beta3DocumentSchemaEntityTypeProperty`

- Defines properties that can be part of the entity type.
- Version: v1 (the Discovery document version; the type name carries `V1beta3`, see Notes) (same fields in v1beta3)

### `GoogleCloudDocumentaiV1beta3DocumentSchemaMetadata`

- Metadata for global schema behavior.
- Version: v1 (the Discovery document version; the type name carries `V1beta3`, see Notes) (same fields in v1beta3)

### `GoogleCloudDocumentaiV1beta3DocumentShardInfo`

- For a large document, sharding may be performed to produce several document shards. Each document shard contains this field to detail which shard it is.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3DocumentStyle`

- Annotation for common text style attributes. This adheres to CSS conventions as much as possible.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3DocumentStyleFontSize`

- Font size with unit.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3DocumentTextAnchor`

- Text reference indexing into the Document.text.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3DocumentTextAnchorTextSegment`

- A text segment in the Document.text. The indices may be out of bounds which indicate that the text extends into another document shard for large sharded documents. See ShardInfo.text_offset
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3DocumentTextChange`

- This message is used for text changes aka. OCR corrections.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3Documents`

- A set of inline documents.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3EnableProcessorMetadata`

- The long-running operation metadata for the EnableProcessor method.
- Version: v1 (the Discovery document version; the type name carries `V1beta3`, see Notes) (same fields in v1beta3)

### `GoogleCloudDocumentaiV1beta3EnableProcessorRequest`

- Request message for the EnableProcessor method.
- Version: v1beta3
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDocumentaiV1beta3EnableProcessorResponse`

- Response message for the EnableProcessor method. Intentionally empty proto for adding fields in future.
- Version: v1 (the Discovery document version; the type name carries `V1beta3`, see Notes) (same fields in v1beta3)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDocumentaiV1beta3EntityTypeMetadata`

- Metadata about an entity type.
- Version: v1 (the Discovery document version; the type name carries `V1beta3`, see Notes) (same fields in v1beta3)

### `GoogleCloudDocumentaiV1beta3EvaluateProcessorVersionMetadata`

- Metadata of the EvaluateProcessorVersion method.
- Version: v1 (the Discovery document version; the type name carries `V1beta3`, see Notes) (same fields in v1beta3)

### `GoogleCloudDocumentaiV1beta3EvaluateProcessorVersionRequest`

- Evaluates the given ProcessorVersion against the supplied documents.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3EvaluateProcessorVersionResponse`

- Response of the EvaluateProcessorVersion method.
- Version: v1 (the Discovery document version; the type name carries `V1beta3`, see Notes) (same fields in v1beta3)

### `GoogleCloudDocumentaiV1beta3Evaluation`

- An evaluation of a ProcessorVersion's performance.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3EvaluationConfidenceLevelMetrics`

- Evaluations metrics, at a specific confidence level.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3EvaluationCounters`

- Evaluation counters for the documents that were used.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3EvaluationEvaluationRevision`

- A revision of the evaluation.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3EvaluationMetrics`

- Evaluation metrics, either in aggregate or about a specific entity.
- Version: v1 (the Discovery document version; the type name carries `V1beta3`, see Notes) (same fields in v1beta3)

### `GoogleCloudDocumentaiV1beta3EvaluationMultiConfidenceMetrics`

- Metrics across multiple confidence levels.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3EvaluationReference`

- Gives a short summary of an evaluation, and links to the evaluation itself.
- Version: v1 (the Discovery document version; the type name carries `V1beta3`, see Notes) (same fields in v1beta3)

### `GoogleCloudDocumentaiV1beta3FetchProcessorTypesResponse`

- Response message for the FetchProcessorTypes method.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3FieldExtractionMetadata`

- Metadata for how this field value is extracted.
- Version: v1 (the Discovery document version; the type name carries `V1beta3`, see Notes) (same fields in v1beta3)

### `GoogleCloudDocumentaiV1beta3GcsDocument`

- Specifies a document stored on Cloud Storage.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3GcsDocuments`

- Specifies a set of documents on Cloud Storage.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3GcsPrefix`

- Specifies all documents on Cloud Storage with a common prefix.
- Version: v1 (the Discovery document version; the type name carries `V1beta3`, see Notes) (same fields in v1beta3)

### `GoogleCloudDocumentaiV1beta3GenerateSchemaVersionRequest`

- Request message for GenerateSchemaVersion.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3GenerateSchemaVersionRequestGenerateSchemaVersionParams`

- The parameters for the schema generation.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3GenerateSchemaVersionResponse`

- Response message for GenerateSchemaVersion.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3GetDocumentResponse`

- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3GroundingSettings`

- Settings for grounding extractions.
- Version: v1 (the Discovery document version; the type name carries `V1beta3`, see Notes) (same fields in v1beta3)

### `GoogleCloudDocumentaiV1beta3HumanReviewStatus`

- The status of human review on a processed document.
- Version: v1 (the Discovery document version; the type name carries `V1beta3`, see Notes) (same fields in v1beta3)

### `GoogleCloudDocumentaiV1beta3ImportDocumentsMetadata`

- Metadata of the import document operation.
- Version: v1 (the Discovery document version; the type name carries `V1beta3`, see Notes) (same fields in v1beta3)

### `GoogleCloudDocumentaiV1beta3ImportDocumentsMetadataImportConfigValidationResult`

- The validation status of each import config. Status is set to an error if there are no documents to import in the `import_config`, or `OK` if the operation will try to proceed with at least one document.
- Version: v1 (the Discovery document version; the type name carries `V1beta3`, see Notes) (same fields in v1beta3)

### `GoogleCloudDocumentaiV1beta3ImportDocumentsMetadataIndividualImportStatus`

- The status of each individual document in the import process.
- Version: v1 (the Discovery document version; the type name carries `V1beta3`, see Notes) (same fields in v1beta3)

### `GoogleCloudDocumentaiV1beta3ImportDocumentsRequest`

- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3ImportDocumentsRequestBatchDocumentsImportConfig`

- Config for importing documents. Each batch can have its own dataset split type.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3ImportDocumentsRequestBatchDocumentsImportConfigAutoSplitConfig`

- The config for auto-split.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3ImportDocumentsResponse`

- Response of the import document operation.
- Version: v1 (the Discovery document version; the type name carries `V1beta3`, see Notes) (same fields in v1beta3)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDocumentaiV1beta3ImportProcessorVersionMetadata`

- The long-running operation metadata for the ImportProcessorVersion method.
- Version: v1 (the Discovery document version; the type name carries `V1beta3`, see Notes) (same fields in v1beta3)

### `GoogleCloudDocumentaiV1beta3ImportProcessorVersionRequest`

- The request message for the ImportProcessorVersion method. The Document AI Service Agent (https://cloud.google.com/iam/docs/service-agents) of the destination project must have Document AI Editor role (https://cloud.google.com/document-ai/docs/access-control/iam-roles) on the source project. The destination project is specified as part of the parent field. The source project is specified as part of the source or external_processor_version_source field.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3ImportProcessorVersionRequestExternalProcessorVersionSource`

- The external source processor version.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3ImportProcessorVersionResponse`

- The response message for the ImportProcessorVersion method.
- Version: v1 (the Discovery document version; the type name carries `V1beta3`, see Notes) (same fields in v1beta3)

### `GoogleCloudDocumentaiV1beta3ListDocumentsRequest`

- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3ListDocumentsResponse`

- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3ListEvaluationsResponse`

- The response from `ListEvaluations`.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3ListProcessorTypesResponse`

- Response message for the ListProcessorTypes method.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3ListProcessorVersionsResponse`

- Response message for the ListProcessorVersions method.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3ListProcessorsResponse`

- Response message for the ListProcessors method.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3ListSchemaVersionsResponse`

- Response message for ListSchemaVersions.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3ListSchemasResponse`

- Response message for ListSchemas.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3NextSchema`

- NextSchema is a collection of SchemaVersions.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3NormalizedVertex`

- A vertex represents a 2D point in the image. NOTE: the normalized vertex coordinates are relative to the original image and range from 0 to 1.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3OcrConfig`

- Config for Document OCR.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3OcrConfigHints`

- Hints for OCR Engine
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3OcrConfigPremiumFeatures`

- Configurations for premium OCR features.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3ProcessOptions`

- Options for Process API
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3ProcessOptionsIndividualPageSelector`

- A list of individual page numbers.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3ProcessOptionsLayoutConfig`

- Serving config for layout parser processor.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3ProcessOptionsLayoutConfigChunkingConfig`

- Serving config for chunking.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3ProcessRequest`

- Request message for the ProcessDocument method.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3ProcessResponse`

- Response message for the ProcessDocument method.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3Processor`

- The first-class citizen for Document AI. Each processor defines how to extract structural information from a document.
- Version: v1 (the Discovery document version; the type name carries `V1beta3`, see Notes) (same fields in v1beta3)

### `GoogleCloudDocumentaiV1beta3ProcessorType`

- A processor type is responsible for performing a certain document understanding task on a certain type of document.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3ProcessorTypeLocationInfo`

- The location information about where the processor is available.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3ProcessorVersion`

- A processor version is an implementation of a processor. Each processor can have multiple versions, pretrained by Google internally or uptrained by the customer. A processor can only have one default version at a time. Its document-processing behavior is defined by that version.
- Version: v1 (the Discovery document version; the type name carries `V1beta3`, see Notes) (same fields in v1beta3)

### `GoogleCloudDocumentaiV1beta3ProcessorVersionAlias`

- Contains the alias and the aliased resource name of processor version.
- Version: v1 (the Discovery document version; the type name carries `V1beta3`, see Notes) (same fields in v1beta3)

### `GoogleCloudDocumentaiV1beta3ProcessorVersionDeprecationInfo`

- Information about the upcoming deprecation of this processor version.
- Version: v1 (the Discovery document version; the type name carries `V1beta3`, see Notes) (same fields in v1beta3)

### `GoogleCloudDocumentaiV1beta3ProcessorVersionGenAiModelInfo`

- Information about Generative AI model-based processor versions.
- Version: v1 (the Discovery document version; the type name carries `V1beta3`, see Notes) (same fields in v1beta3)

### `GoogleCloudDocumentaiV1beta3ProcessorVersionGenAiModelInfoCustomGenAiModelInfo`

- Information for a custom Generative AI model created by the user. These are created with `Create New Version` in either the `Call foundation model` or `Fine tuning` tabs.
- Version: v1 (the Discovery document version; the type name carries `V1beta3`, see Notes) (same fields in v1beta3)

### `GoogleCloudDocumentaiV1beta3ProcessorVersionGenAiModelInfoFoundationGenAiModelInfo`

- Information for a pretrained Google-managed foundation model.
- Version: v1 (the Discovery document version; the type name carries `V1beta3`, see Notes) (same fields in v1beta3)

### `GoogleCloudDocumentaiV1beta3ProcessorVersionOverrides`

- Overrides to apply when creating a new processor version.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3PropertyMetadata`

- Metadata about a property.
- Version: v1 (the Discovery document version; the type name carries `V1beta3`, see Notes) (same fields in v1beta3)

### `GoogleCloudDocumentaiV1beta3RawDocument`

- Payload message of raw document content (bytes).
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3RawDocuments`

- Specifies a set of raw documents.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3ReviewDocumentOperationMetadata`

- The long-running operation metadata for the ReviewDocument method.
- Version: v1 (the Discovery document version; the type name carries `V1beta3`, see Notes) (same fields in v1beta3)

### `GoogleCloudDocumentaiV1beta3ReviewDocumentRequest`

- Request message for the ReviewDocument method.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3ReviewDocumentResponse`

- Response message for the ReviewDocument method.
- Version: v1 (the Discovery document version; the type name carries `V1beta3`, see Notes) (same fields in v1beta3)

### `GoogleCloudDocumentaiV1beta3RevisionRef`

- The revision reference specifies which revision on the document to read.
- Version: v1 (the Discovery document version; the type name carries `V1beta3`, see Notes) (same fields in v1beta3)

### `GoogleCloudDocumentaiV1beta3SchemaGenerationHistory`

- The history of schema generation iterations.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3SchemaGenerationIteration`

- A single iteration of the schema generation.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3SchemaVersion`

- SchemaVersion is a version of the Schema which is created in SchemaGroup.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3SetDefaultProcessorVersionMetadata`

- The long-running operation metadata for the SetDefaultProcessorVersion method.
- Version: v1 (the Discovery document version; the type name carries `V1beta3`, see Notes) (same fields in v1beta3)

### `GoogleCloudDocumentaiV1beta3SetDefaultProcessorVersionRequest`

- Request message for the SetDefaultProcessorVersion method.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3SetDefaultProcessorVersionResponse`

- Response message for the SetDefaultProcessorVersion method.
- Version: v1 (the Discovery document version; the type name carries `V1beta3`, see Notes) (same fields in v1beta3)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDocumentaiV1beta3SummaryOptions`

- Metadata for document summarization.
- Version: v1 (the Discovery document version; the type name carries `V1beta3`, see Notes) (same fields in v1beta3)

### `GoogleCloudDocumentaiV1beta3TrainProcessorVersionMetadata`

- The metadata that represents a processor version being created.
- Version: v1 (the Discovery document version; the type name carries `V1beta3`, see Notes) (same fields in v1beta3)

### `GoogleCloudDocumentaiV1beta3TrainProcessorVersionMetadataDatasetValidation`

- The dataset validation information. This includes any and all errors with documents and the dataset.
- Version: v1 (the Discovery document version; the type name carries `V1beta3`, see Notes) (same fields in v1beta3)

### `GoogleCloudDocumentaiV1beta3TrainProcessorVersionRequest`

- Request message for the TrainProcessorVersion method.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3TrainProcessorVersionRequestCustomDocumentExtractionOptions`

- Options to control the training of the Custom Document Extraction (CDE) Processor.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3TrainProcessorVersionRequestFoundationModelTuningOptions`

- Options to control foundation model tuning of the processor.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3TrainProcessorVersionRequestInputData`

- The input data used to train a new ProcessorVersion.
- Version: v1beta3

### `GoogleCloudDocumentaiV1beta3TrainProcessorVersionResponse`

- The response for TrainProcessorVersion.
- Version: v1 (the Discovery document version; the type name carries `V1beta3`, see Notes) (same fields in v1beta3)

### `GoogleCloudDocumentaiV1beta3UndeployProcessorVersionMetadata`

- The long-running operation metadata for the UndeployProcessorVersion method.
- Version: v1 (the Discovery document version; the type name carries `V1beta3`, see Notes) (same fields in v1beta3)

### `GoogleCloudDocumentaiV1beta3UndeployProcessorVersionRequest`

- Request message for the UndeployProcessorVersion method.
- Version: v1beta3
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDocumentaiV1beta3UndeployProcessorVersionResponse`

- Response message for the UndeployProcessorVersion method.
- Version: v1 (the Discovery document version; the type name carries `V1beta3`, see Notes) (same fields in v1beta3)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDocumentaiV1beta3UpdateDatasetOperationMetadata`

- Version: v1 (the Discovery document version; the type name carries `V1beta3`, see Notes) (same fields in v1beta3)

### `GoogleCloudDocumentaiV1beta3UpdateProcessorVersionMetadata`

- The long-running operation metadata for the UpdateProcessorVersion method.
- Version: v1 (the Discovery document version; the type name carries `V1beta3`, see Notes) (same fields in v1beta3)

### `GoogleCloudDocumentaiV1beta3Vertex`

- A vertex represents a 2D point in the image. NOTE: the vertex coordinates are in the same scale as the original image.
- Version: v1beta3

### `GoogleCloudLocationListLocationsResponse`

- The response message for Locations.ListLocations.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudLocationLocation`

- A resource that represents a Google Cloud location.
- Version: v1 (same fields in v1beta3)

### `GoogleLongrunningListOperationsResponse`

- The response message for Operations.ListOperations.
- Version: v1 (same fields in v1beta3)

### `GoogleLongrunningOperation`

- This resource represents a long-running operation that is the result of a network API call.
- Version: v1 (same fields in v1beta3)

### `GoogleProtobufEmpty`

- A generic empty message that you can re-use to avoid defining duplicated empty messages in your APIs. A typical example is to use it as the request or the response type of an API method. For instance: service Foo { rpc Bar(google.protobuf.Empty) returns (google.protobuf.Empty); }
- Version: v1 (same fields in v1beta3)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleRpcStatus`

- The `Status` type defines a logical error model that is suitable for different programming environments, including REST APIs and RPC APIs. It is used by gRPC (https://github.com/grpc). Each `Status` message contains three pieces of data: error code, error message, and error details. You can find out more about this error model and how to work with it in the API Design Guide (https://cloud.google.com/apis/design/errors).
- Version: v1 (same fields in v1beta3)

### `GoogleTypeColor`

- Represents a color in the RGBA color space. This representation is designed for simplicity of conversion to and from color representations in various languages over compactness. For example, the fields of this representation can be trivially provided to the constructor of `java.awt.Color` in Java; it can also be trivially provided to UIColor's `+colorWithRed:green:blue:alpha` method in iOS; and, with just a little work, it can be easily formatted into a CSS `rgba()` string in JavaScript. This reference page doesn't have information about the absolute color space that should be used to interpret the RGB value—for example, sRGB, Adobe RGB, DCI-P3, and BT.2020. By default, applications should assume the sRGB color space. When color equality needs to be decided, implementations, unless documented otherwise, treat two colors as equal if all their red, green, blue, and alpha values each differ by at most `1e-5`. Example (Java): import com.google.type.Color; // ... public static java.awt.Color fromProto(Color protocolor) { float alpha = protocolor.hasAlpha() ? protocolor.getAlpha().getValue() : 1.0; return new java.awt.Color( protocolor.getRed(), protocolor.getGreen(), protocolor.getBlue(), alpha); } public static Color toProto(java.awt.Color color) { float red = (float) color.getRed(); float green = (float) color.getGreen(); float blue = (float) color.getBlue(); float denominator = 255.0; Color.Builder resultBuilder = Color .newBuilder() .setRed(red / denominator) .setGreen(green / denominator) .setBlue(blue / denominator); int alpha = color.getAlpha(); if (alpha != 255) { result.setAlpha( FloatValue .newBuilder() .setValue(((float) alpha) / denominator) .build()); } return resultBuilder.build(); } // ... Example (iOS / Obj-C): // ... static UIColor\* fromProto(Color\* protocolor) { float red = \[protocolor red\]; float green = \[protocolor green\]; float blue = \[protocolor blue\]; FloatValue\* alpha_wrapper = \[protocolor alpha\]; float alpha = 1.0; if (alpha_wrapper != nil) { alpha = \[alpha_wrapper value\]; } return \[UIColor colorWithRed:red green:green blue:blue alpha:alpha\]; } static Color\* toProto(UIColor\* color) { CGFloat red, green, blue, alpha; if (!\[color getRed:&red green:&green blue:&blue alpha:&alpha\]) { return nil; } Color\* result = \[\[Color alloc\] init\]; \[result setRed:red\]; \[result setGreen:green\]; \[result setBlue:blue\]; if (alpha <= 0.9999) { \[result setAlpha:floatWrapperWithValue(alpha)\]; } \[result autorelease\]; return result; } // ... Example (JavaScript): // ... var protoToCssColor = function(rgb_color) { var redFrac = rgb_color.red || 0.0; var greenFrac = rgb_color.green || 0.0; var blueFrac = rgb_color.blue || 0.0; var red = Math.floor(redFrac \* 255); var green = Math.floor(greenFrac \* 255); var blue = Math.floor(blueFrac \* 255); if (!('alpha' in rgb_color)) { return rgbToCssColor(red, green, blue); } var alphaFrac = rgb_color.alpha.value || 0.0; var rgbParams = \[red, green, blue\].join(','); return \['rgba(', rgbParams, ',', alphaFrac, ')'\].join(''); }; var rgbToCssColor = function(red, green, blue) { var rgbNumber = new Number((red << 16) | (green << 8) | blue); var hexString = rgbNumber.toString(16); var missingZeros = 6 - hexString.length; var resultBuilder = \['#'\]; for (var i = 0; i < missingZeros; i++) { resultBuilder.push('0'); } resultBuilder.push(hexString); return resultBuilder.join(''); }; // ...
- Version: v1 (same fields in v1beta3)

### `GoogleTypeDate`

- Represents a whole or partial calendar date, such as a birthday. The time of day and time zone are either specified elsewhere or are insignificant. The date is relative to the Gregorian Calendar. This can represent one of the following: \* A full date, with non-zero year, month, and day values. \* A month and day, with a zero year (for example, an anniversary). \* A year on its own, with a zero month and a zero day. \* A year and month, with a zero day (for example, a credit card expiration date). Related types: \* google.type.TimeOfDay \* google.type.DateTime \* google.protobuf.Timestamp
- Version: v1 (same fields in v1beta3)

### `GoogleTypeDateTime`

- Represents civil time (or occasionally physical time). This type can represent a civil time in one of a few possible ways: \* When utc_offset is set and time_zone is unset: a civil time on a calendar day with a particular offset from UTC. \* When time_zone is set and utc_offset is unset: a civil time on a calendar day in a particular time zone. \* When neither time_zone nor utc_offset is set: a civil time on a calendar day in local time. The date is relative to the Proleptic Gregorian Calendar. If year, month, or day are 0, the DateTime is considered not to have a specific year, month, or day respectively. This type may also be used to represent a physical time if all the date and time fields are set and either case of the `time_offset` oneof is set. Consider using `Timestamp` message for physical time instead. If your use case also would like to store the user's timezone, that can be done in another field. This type is more flexible than some applications may want. Make sure to document and validate your application's limitations.
- Version: v1 (same fields in v1beta3)

### Shape of `GoogleCloudDocumentaiV1beta3DocumentEntityValidationOutputValidationResult`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "rule": "string",
  "ruleDescription": "string",
  "ruleName": "string",
  "validationDetails": "string",
  "validationResultType": "string enum"
}
```

### Example `GoogleCloudDocumentaiV1beta3DocumentEntityValidationOutputValidationResult` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "rule": "",
  "ruleDescription": "",
  "ruleName": "",
  "validationDetails": "",
  "validationResultType": "VALIDATION_RESULT_TYPE_VALID"
}
```

## Options / Props

### `GoogleCloudDocumentaiV1beta3DocumentEntityValidationOutputValidationResult` fields

| Field | Type | Description |
|---|---|---|
| `rule` | string | Optional. The name of the rule resource that is used for validation. Format: `projects/{project}/locations/{location}/rules/{rule}` |
| `ruleDescription` | string | The description of the validation rule. |
| `ruleName` | string | The display name of the validation rule. |
| `validationDetails` | string | The detailed information of the running the validation process using the entity from the document based on the validation rule. |
| `validationResultType` | string enum | The result of the validation rule. Values: `VALIDATION_RESULT_TYPE_UNSPECIFIED`, `VALIDATION_RESULT_TYPE_VALID`, `VALIDATION_RESULT_TYPE_INVALID`, `VALIDATION_RESULT_TYPE_SKIPPED`, `VALIDATION_RESULT_TYPE_NOT_APPLICABLE`. |

### `GoogleCloudDocumentaiV1beta3DocumentId` fields

| Field | Type | Description |
|---|---|---|
| `gcsManagedDocId` | GoogleCloudDocumentaiV1beta3DocumentIdGCSManagedDocumentId | A document ID within user-managed Cloud Storage. |
| `revisionRef` | GoogleCloudDocumentaiV1beta3RevisionRef | Points to a specific revision of the document if set. |
| `unmanagedDocId` | GoogleCloudDocumentaiV1beta3DocumentIdUnmanagedDocumentId | A document ID within unmanaged dataset. |

### `GoogleCloudDocumentaiV1beta3DocumentIdGCSManagedDocumentId` fields

| Field | Type | Description |
|---|---|---|
| `cwDocId` | string | ID of the document (indexed) managed by Content Warehouse. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `gcsUri` | string | Required. The Cloud Storage URI where the actual document is stored. |

### `GoogleCloudDocumentaiV1beta3DocumentIdUnmanagedDocumentId` fields

| Field | Type | Description |
|---|---|---|
| `docId` | string | Required. The ID of the document. |

### `GoogleCloudDocumentaiV1beta3DocumentMetadata` fields

| Field | Type | Description |
|---|---|---|
| `datasetType` | string enum | Type of the dataset split to which the document belongs. Values: `DATASET_SPLIT_TYPE_UNSPECIFIED`, `DATASET_SPLIT_TRAIN`, `DATASET_SPLIT_TEST`, `DATASET_SPLIT_UNASSIGNED`. |
| `displayName` | string | The display name of the document. |
| `documentId` | GoogleCloudDocumentaiV1beta3DocumentId | Document identifier. |
| `labelingState` | string enum | Labeling state of the document. Values: `DOCUMENT_LABELING_STATE_UNSPECIFIED`, `DOCUMENT_LABELED`, `DOCUMENT_UNLABELED`, `DOCUMENT_AUTO_LABELED`. |
| `pageCount` | integer (int32) | Number of pages in the document. |

### `GoogleCloudDocumentaiV1beta3DocumentOutputConfig` fields

| Field | Type | Description |
|---|---|---|
| `gcsOutputConfig` | GoogleCloudDocumentaiV1beta3DocumentOutputConfigGcsOutputConfig | Output config to write the results to Cloud Storage. |

### `GoogleCloudDocumentaiV1beta3DocumentOutputConfigGcsOutputConfig` fields

| Field | Type | Description |
|---|---|---|
| `fieldMask` | string (google-fieldmask) | Specifies which fields to include in the output documents. Only supports top level document and pages field so it must be in the form of `{document_field_name}` or `pages.{page_field_name}`. |
| `gcsUri` | string | The Cloud Storage uri (a directory) of the output. |
| `shardingConfig` | GoogleCloudDocumentaiV1beta3DocumentOutputConfigGcsOutputConfigShardingConfig | Specifies the sharding config for the output document. |

### `GoogleCloudDocumentaiV1beta3DocumentOutputConfigGcsOutputConfigShardingConfig` fields

| Field | Type | Description |
|---|---|---|
| `pagesOverlap` | integer (int32) | The number of overlapping pages between consecutive shards. |
| `pagesPerShard` | integer (int32) | The number of pages per shard. |

### `GoogleCloudDocumentaiV1beta3DocumentPage` fields

| Field | Type | Description |
|---|---|---|
| `blocks` | `array<GoogleCloudDocumentaiV1beta3DocumentPageBlock>` | A list of visually detected text blocks on the page. A block has a set of lines (collected into paragraphs) that have a common line-spacing and orientation. |
| `detectedBarcodes` | `array<GoogleCloudDocumentaiV1beta3DocumentPageDetectedBarcode>` | A list of detected barcodes. |
| `detectedLanguages` | `array<GoogleCloudDocumentaiV1beta3DocumentPageDetectedLanguage>` | A list of detected languages together with confidence. |
| `dimension` | GoogleCloudDocumentaiV1beta3DocumentPageDimension | Physical dimension of the page. |
| `formFields` | `array<GoogleCloudDocumentaiV1beta3DocumentPageFormField>` | A list of visually detected form fields on the page. |
| `image` | GoogleCloudDocumentaiV1beta3DocumentPageImage | Rendered image for this page. This image is preprocessed to remove any skew, rotation, and distortions such that the annotation bounding boxes can be upright and axis-aligned. |
| `imageQualityScores` | GoogleCloudDocumentaiV1beta3DocumentPageImageQualityScores | Image quality scores. |
| `layout` | GoogleCloudDocumentaiV1beta3DocumentPageLayout | Layout for the page. |
| `lines` | `array<GoogleCloudDocumentaiV1beta3DocumentPageLine>` | A list of visually detected text lines on the page. A collection of tokens that a human would perceive as a line. |
| `pageNumber` | integer (int32) | 1-based index for current Page in a parent Document. Useful when a page is taken out of a Document for individual processing. |
| `paragraphs` | `array<GoogleCloudDocumentaiV1beta3DocumentPageParagraph>` | A list of visually detected text paragraphs on the page. A collection of lines that a human would perceive as a paragraph. |
| `provenance` | GoogleCloudDocumentaiV1beta3DocumentProvenance | The history of this page. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `symbols` | `array<GoogleCloudDocumentaiV1beta3DocumentPageSymbol>` | A list of visually detected symbols on the page. |
| `tables` | `array<GoogleCloudDocumentaiV1beta3DocumentPageTable>` | A list of visually detected tables on the page. |
| `tokens` | `array<GoogleCloudDocumentaiV1beta3DocumentPageToken>` | A list of visually detected tokens on the page. |
| `transforms` | `array<GoogleCloudDocumentaiV1beta3DocumentPageMatrix>` | Transformation matrices that were applied to the original document image to produce Page.image. |
| `visualElements` | `array<GoogleCloudDocumentaiV1beta3DocumentPageVisualElement>` | A list of detected non-text visual elements, for example, checkbox, signature etc. on the page. |

### `GoogleCloudDocumentaiV1beta3DocumentPageAnchor` fields

| Field | Type | Description |
|---|---|---|
| `pageRefs` | `array<GoogleCloudDocumentaiV1beta3DocumentPageAnchorPageRef>` | One or more references to visual page elements |

### `GoogleCloudDocumentaiV1beta3DocumentPageAnchorPageRef` fields

| Field | Type | Description |
|---|---|---|
| `boundingPoly` | GoogleCloudDocumentaiV1beta3BoundingPoly | Optional. Identifies the bounding polygon of a layout element on the page. If `layout_type` is set, the bounding polygon must be exactly the same to the layout element it's referring to. |
| `confidence` | number (float) | Optional. Confidence of detected page element, if applicable. Range `[0, 1]`. |
| `layoutId` | string | Optional. Deprecated. Use PageRef.bounding_poly instead. REST JSON field name of the replacement (a separate field with its own type; see its row): `boundingPoly` (`bounding_poly` in the description). |
| `layoutType` | string enum | Optional. The type of the layout element that is being referenced if any. Values: `LAYOUT_TYPE_UNSPECIFIED`, `BLOCK`, `PARAGRAPH`, `LINE`, `TOKEN`, `VISUAL_ELEMENT`, `TABLE`, `FORM_FIELD`. |
| `page` | string (int64) | Required. Index into the Document.pages element, for example using `Document.pages` to locate the related page element. This field is skipped when its value is the default `0`. See https://developers.google.com/protocol-buffers/docs/proto3#json. |

### `GoogleCloudDocumentaiV1beta3DocumentPageBlock` fields

| Field | Type | Description |
|---|---|---|
| `detectedLanguages` | `array<GoogleCloudDocumentaiV1beta3DocumentPageDetectedLanguage>` | A list of detected languages together with confidence. |
| `layout` | GoogleCloudDocumentaiV1beta3DocumentPageLayout | Layout for Block. |
| `provenance` | GoogleCloudDocumentaiV1beta3DocumentProvenance | The history of this annotation. Deprecated (`deprecated: true` in the Discovery document; see Notes). |

### `GoogleCloudDocumentaiV1beta3DocumentPageDetectedBarcode` fields

| Field | Type | Description |
|---|---|---|
| `barcode` | GoogleCloudDocumentaiV1beta3Barcode | Detailed barcode information of the DetectedBarcode. |
| `layout` | GoogleCloudDocumentaiV1beta3DocumentPageLayout | Layout for DetectedBarcode. |

### `GoogleCloudDocumentaiV1beta3DocumentPageDetectedLanguage` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | Confidence of detected language. Range `[0, 1]`. |
| `languageCode` | string | The BCP-47 language code (https://www.unicode.org/reports/tr35/#Unicode_locale_identifier), such as `en-US` or `sr-Latn`. |

### `GoogleCloudDocumentaiV1beta3DocumentPageDimension` fields

| Field | Type | Description |
|---|---|---|
| `height` | number (float) | Page height. |
| `unit` | string | Dimension unit. |
| `width` | number (float) | Page width. |

### `GoogleCloudDocumentaiV1beta3DocumentPageFormField` fields

| Field | Type | Description |
|---|---|---|
| `correctedKeyText` | string | Created for Labeling UI to export key text. If corrections were made to the text identified by the `field_name.text_anchor`, this field will contain the correction. |
| `correctedValueText` | string | Created for Labeling UI to export value text. If corrections were made to the text identified by the `field_value.text_anchor`, this field will contain the correction. |
| `fieldName` | GoogleCloudDocumentaiV1beta3DocumentPageLayout | Layout for the FormField name. For example, `Address`, `Email`, `Grand total`, `Phone number`, etc. |
| `fieldValue` | GoogleCloudDocumentaiV1beta3DocumentPageLayout | Layout for the FormField value. |
| `nameDetectedLanguages` | `array<GoogleCloudDocumentaiV1beta3DocumentPageDetectedLanguage>` | A list of detected languages for name together with confidence. |
| `provenance` | GoogleCloudDocumentaiV1beta3DocumentProvenance | The history of this annotation. |
| `valueDetectedLanguages` | `array<GoogleCloudDocumentaiV1beta3DocumentPageDetectedLanguage>` | A list of detected languages for value together with confidence. |
| `valueType` | string | If the value is non-textual, this field represents the type. Current valid values are: - blank (this indicates the `field_value` is normal text) - `unfilled_checkbox` - `filled_checkbox` |

### `GoogleCloudDocumentaiV1beta3DocumentPageImage` fields

| Field | Type | Description |
|---|---|---|
| `content` | string (byte) | Raw byte content of the image. |
| `height` | integer (int32) | Height of the image in pixels. |
| `mimeType` | string | Encoding media type (MIME type) (https://www.iana.org/assignments/media-types/media-types.xhtml) for the image. |
| `width` | integer (int32) | Width of the image in pixels. |

### `GoogleCloudDocumentaiV1beta3DocumentPageImageQualityScores` fields

| Field | Type | Description |
|---|---|---|
| `detectedDefects` | `array<GoogleCloudDocumentaiV1beta3DocumentPageImageQualityScoresDetectedDefect>` | A list of detected defects. |
| `qualityScore` | number (float) | The overall quality score. Range `[0, 1]` where `1` is perfect quality. |

### `GoogleCloudDocumentaiV1beta3DocumentPageImageQualityScoresDetectedDefect` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | Confidence of detected defect. Range `[0, 1]` where `1` indicates strong confidence that the defect exists. |
| `type` | string | Name of the defect type. Supported values are: - `quality/defect_blurry` - `quality/defect_noisy` - `quality/defect_dark` - `quality/defect_faint` - `quality/defect_text_too_small` - `quality/defect_document_cutoff` - `quality/defect_text_cutoff` - `quality/defect_glare` |

### `GoogleCloudDocumentaiV1beta3DocumentPageLayout` fields

| Field | Type | Description |
|---|---|---|
| `boundingPoly` | GoogleCloudDocumentaiV1beta3BoundingPoly | The bounding polygon for the Layout. |
| `confidence` | number (float) | Confidence of the current Layout within context of the object this layout is for. For example, confidence can be for a single token, a table, a visual element, etc. depending on context. Range `[0, 1]`. |
| `orientation` | string enum | Detected orientation for the Layout. Values: `ORIENTATION_UNSPECIFIED`, `PAGE_UP`, `PAGE_RIGHT`, `PAGE_DOWN`, `PAGE_LEFT`. |
| `textAnchor` | GoogleCloudDocumentaiV1beta3DocumentTextAnchor | Text anchor indexing into the Document.text. |

### `GoogleCloudDocumentaiV1beta3DocumentPageLine` fields

| Field | Type | Description |
|---|---|---|
| `detectedLanguages` | `array<GoogleCloudDocumentaiV1beta3DocumentPageDetectedLanguage>` | A list of detected languages together with confidence. |
| `layout` | GoogleCloudDocumentaiV1beta3DocumentPageLayout | Layout for Line. |
| `provenance` | GoogleCloudDocumentaiV1beta3DocumentProvenance | The history of this annotation. Deprecated (`deprecated: true` in the Discovery document; see Notes). |

### `GoogleCloudDocumentaiV1beta3DocumentPageMatrix` fields

| Field | Type | Description |
|---|---|---|
| `cols` | integer (int32) | Number of columns in the matrix. |
| `data` | string (byte) | The matrix data. |
| `rows` | integer (int32) | Number of rows in the matrix. |
| `type` | integer (int32) | This encodes information about what data type the matrix uses. For example, 0 (CV_8U) is an unsigned 8-bit image. For the full list of OpenCV primitive data types, please refer to https://docs.opencv.org/4.3.0/d1/d1b/group__core__hal__interface.html |

### `GoogleCloudDocumentaiV1beta3DocumentPageParagraph` fields

| Field | Type | Description |
|---|---|---|
| `detectedLanguages` | `array<GoogleCloudDocumentaiV1beta3DocumentPageDetectedLanguage>` | A list of detected languages together with confidence. |
| `layout` | GoogleCloudDocumentaiV1beta3DocumentPageLayout | Layout for Paragraph. |
| `provenance` | GoogleCloudDocumentaiV1beta3DocumentProvenance | The history of this annotation. Deprecated (`deprecated: true` in the Discovery document; see Notes). |

### `GoogleCloudDocumentaiV1beta3DocumentPageSymbol` fields

| Field | Type | Description |
|---|---|---|
| `detectedLanguages` | `array<GoogleCloudDocumentaiV1beta3DocumentPageDetectedLanguage>` | A list of detected languages together with confidence. |
| `layout` | GoogleCloudDocumentaiV1beta3DocumentPageLayout | Layout for Symbol. |

### `GoogleCloudDocumentaiV1beta3DocumentPageTable` fields

| Field | Type | Description |
|---|---|---|
| `bodyRows` | `array<GoogleCloudDocumentaiV1beta3DocumentPageTableTableRow>` | Body rows of the table. |
| `detectedLanguages` | `array<GoogleCloudDocumentaiV1beta3DocumentPageDetectedLanguage>` | A list of detected languages together with confidence. |
| `headerRows` | `array<GoogleCloudDocumentaiV1beta3DocumentPageTableTableRow>` | Header rows of the table. |
| `layout` | GoogleCloudDocumentaiV1beta3DocumentPageLayout | Layout for Table. |
| `provenance` | GoogleCloudDocumentaiV1beta3DocumentProvenance | The history of this table. Deprecated (`deprecated: true` in the Discovery document; see Notes). |

### `GoogleCloudDocumentaiV1beta3DocumentPageTableTableCell` fields

| Field | Type | Description |
|---|---|---|
| `colSpan` | integer (int32) | How many columns this cell spans. |
| `detectedLanguages` | `array<GoogleCloudDocumentaiV1beta3DocumentPageDetectedLanguage>` | A list of detected languages together with confidence. |
| `layout` | GoogleCloudDocumentaiV1beta3DocumentPageLayout | Layout for TableCell. |
| `rowSpan` | integer (int32) | How many rows this cell spans. |

### `GoogleCloudDocumentaiV1beta3DocumentPageTableTableRow` fields

| Field | Type | Description |
|---|---|---|
| `cells` | `array<GoogleCloudDocumentaiV1beta3DocumentPageTableTableCell>` | Cells that make up this row. |

### `GoogleCloudDocumentaiV1beta3DocumentPageToken` fields

| Field | Type | Description |
|---|---|---|
| `detectedBreak` | GoogleCloudDocumentaiV1beta3DocumentPageTokenDetectedBreak | Detected break at the end of a Token. |
| `detectedLanguages` | `array<GoogleCloudDocumentaiV1beta3DocumentPageDetectedLanguage>` | A list of detected languages together with confidence. |
| `layout` | GoogleCloudDocumentaiV1beta3DocumentPageLayout | Layout for Token. |
| `provenance` | GoogleCloudDocumentaiV1beta3DocumentProvenance | The history of this annotation. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `styleInfo` | GoogleCloudDocumentaiV1beta3DocumentPageTokenStyleInfo | Text style attributes. |

### `GoogleCloudDocumentaiV1beta3DocumentPageTokenDetectedBreak` fields

| Field | Type | Description |
|---|---|---|
| `type` | string enum | Detected break type. Values: `TYPE_UNSPECIFIED`, `SPACE`, `WIDE_SPACE`, `HYPHEN`. |

### `GoogleCloudDocumentaiV1beta3DocumentPageTokenStyleInfo` fields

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

### `GoogleCloudDocumentaiV1beta3DocumentPageVisualElement` fields

| Field | Type | Description |
|---|---|---|
| `detectedLanguages` | `array<GoogleCloudDocumentaiV1beta3DocumentPageDetectedLanguage>` | A list of detected languages together with confidence. |
| `layout` | GoogleCloudDocumentaiV1beta3DocumentPageLayout | Layout for VisualElement. |
| `type` | string | Type of the VisualElement. |

### `GoogleCloudDocumentaiV1beta3DocumentProvenance` fields

| Field | Type | Description |
|---|---|---|
| `id` | integer (int32) | The ID of this operation. Needs to be unique within the scope of the revision. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `parents` | `array<GoogleCloudDocumentaiV1beta3DocumentProvenanceParent>` | References to the original elements that are replaced. |
| `revision` | integer (int32) | The index of the revision that produced this element. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `type` | string enum | The type of provenance operation. Values: `OPERATION_TYPE_UNSPECIFIED`, `ADD`, `REMOVE`, `UPDATE`, `REPLACE`, `EVAL_REQUESTED` (deprecated, see Notes), `EVAL_APPROVED` (deprecated, see Notes), `EVAL_SKIPPED` (deprecated, see Notes). |

### `GoogleCloudDocumentaiV1beta3DocumentProvenanceParent` fields

| Field | Type | Description |
|---|---|---|
| `id` | integer (int32) | The ID of the parent provenance. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `index` | integer (int32) | The index of the parent item in the corresponding item list (eg. list of entities, properties within entities, etc.) in the parent revision. |
| `revision` | integer (int32) | The index of the index into current revision's parent_ids list. |

### `GoogleCloudDocumentaiV1beta3DocumentRevision` fields

| Field | Type | Description |
|---|---|---|
| `agent` | string | If the change was made by a person specify the name or ID of that person. |
| `createTime` | string (google-datetime) | The time that the revision was created, internally generated by doc proto storage at the time of create. |
| `humanReview` | GoogleCloudDocumentaiV1beta3DocumentRevisionHumanReview | Human Review information of this revision. |
| `id` | string | ID of the revision, internally generated by doc proto storage. Unique within the context of the document. |
| `parent` | `array<integer (int32)>` | The revisions that this revision is based on. This can include one or more parent (when documents are merged.) This field represents the index into the `revisions` field. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `parentIds` | `array<string>` | The revisions that this revision is based on. Must include all the ids that have anything to do with this revision - eg. there are `provenance.parent.revision` fields that index into this field. |
| `processor` | string | If the annotation was made by processor identify the processor by its resource name. |

### `GoogleCloudDocumentaiV1beta3DocumentRevisionHumanReview` fields

| Field | Type | Description |
|---|---|---|
| `state` | string | Human review state. For example, `requested`, `succeeded`, `rejected`. |
| `stateMessage` | string | A message providing more details about the current state of processing. For example, the rejection reason when the state is `rejected`. |

### `GoogleCloudDocumentaiV1beta3DocumentSchema` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Description of the schema. |
| `displayName` | string | Display name to show users. |
| `documentPrompt` | string | Optional. Document-level prompt provided by the user. This custom text is injected into the AI model's prompt to provide extra, document-wide guidance for processing. |
| `entityTypes` | `array<GoogleCloudDocumentaiV1beta3DocumentSchemaEntityType>` | Entity types of the schema. |
| `metadata` | GoogleCloudDocumentaiV1beta3DocumentSchemaMetadata | Metadata of the schema. |

### `GoogleCloudDocumentaiV1beta3DocumentSchemaEntityType` fields

| Field | Type | Description |
|---|---|---|
| `baseTypes` | `array<string>` | The entity type that this type is derived from. For now, one and only one should be set. |
| `description` | string | The description of the entity type. Could be used to provide more information about the entity type for model calls. |
| `displayName` | string | User defined name for the type. |
| `entityTypeMetadata` | GoogleCloudDocumentaiV1beta3EntityTypeMetadata | Metadata for the entity type. |
| `enumValues` | GoogleCloudDocumentaiV1beta3DocumentSchemaEntityTypeEnumValues | If specified, lists all the possible values for this entity. This should not be more than a handful of values. If the number of values is >10 or could change frequently, use the `EntityType.value_ontology` field and specify a list of all possible values in a value ontology file. |
| `name` | string | Name of the type. It must be unique within the schema file and cannot be a "Common Type". The following naming conventions are used: - Use `snake_casing`. - Name matching is case-sensitive. - Maximum 64 characters. - Must start with a letter. - Allowed characters: ASCII letters `[a-z0-9_-]`. (For backward compatibility, internal infrastructure and tooling can handle any ASCII character.) - The `/` is sometimes used to denote a property of a type. For example, `line_item/amount`. This convention is deprecated, but will still be honored for backward compatibility. |
| `properties` | `array<GoogleCloudDocumentaiV1beta3DocumentSchemaEntityTypeProperty>` | Description the nested structure, or composition of an entity. |

### `GoogleCloudDocumentaiV1beta3DocumentSchemaEntityTypeEnumValues` fields

| Field | Type | Description |
|---|---|---|
| `values` | `array<string>` | The individual values that this enum values type can include. |

### `GoogleCloudDocumentaiV1beta3DocumentSchemaEntityTypeProperty` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | The description of the property. Could be used to provide more information about the property for model calls. |
| `displayName` | string | User defined name for the property. |
| `method` | string enum | Specifies how the entity's value is obtained. Values: `METHOD_UNSPECIFIED`, `EXTRACT`, `DERIVE`, `RELAXED_EXTRACT`. `METHOD_UNSPECIFIED` defaults to `EXTRACT`. |
| `name` | string | The name of the property. Follows the same guidelines as the EntityType name. |
| `occurrenceType` | string enum | Occurrence type limits the number of instances an entity type appears in the document. Values: `OCCURRENCE_TYPE_UNSPECIFIED`, `OPTIONAL_ONCE`, `OPTIONAL_MULTIPLE`, `REQUIRED_ONCE`, `REQUIRED_MULTIPLE`. |
| `propertyMetadata` | GoogleCloudDocumentaiV1beta3PropertyMetadata | Any additional metadata about the property can be added here. |
| `valueType` | string | A reference to the value type of the property. This type is subject to the same conventions as the `Entity.base_types` field. |

### `GoogleCloudDocumentaiV1beta3DocumentSchemaMetadata` fields

| Field | Type | Description |
|---|---|---|
| `documentAllowMultipleLabels` | boolean | If true, on a given page, there can be multiple `document` annotations covering it. |
| `documentSplitter` | boolean | If true, a `document` entity type can be applied to subdocument (splitting). Otherwise, it can only be applied to the entire document (classification). |
| `prefixedNamingOnProperties` | boolean | If set, all the nested entities must be prefixed with the parents. |
| `skipNamingValidation` | boolean | If set, this will skip the naming format validation in the schema. So the string values in `DocumentSchema.EntityType.name` and `DocumentSchema.EntityType.Property.name` will not be checked. |

### `GoogleCloudDocumentaiV1beta3DocumentShardInfo` fields

| Field | Type | Description |
|---|---|---|
| `pageOffset` | integer (int32) | The index of the first page in Document.pages in the overall document global pages. Available for document shards created by the document splitter. |
| `shardCount` | string (int64) | Total number of shards. |
| `shardIndex` | string (int64) | The 0-based index of this shard. |
| `textOffset` | string (int64) | The index of the first character in Document.text in the overall document global text. |

### `GoogleCloudDocumentaiV1beta3DocumentStyle` fields

| Field | Type | Description |
|---|---|---|
| `backgroundColor` | GoogleTypeColor | Text background color. |
| `color` | GoogleTypeColor | Text color. |
| `fontFamily` | string | Font family such as `Arial`, `Times New Roman`. https://www.w3schools.com/cssref/pr_font_font-family.asp |
| `fontSize` | GoogleCloudDocumentaiV1beta3DocumentStyleFontSize | Font size. |
| `fontWeight` | string | Font weight (https://www.w3schools.com/cssref/pr_font_weight.asp). Possible values are `normal`, `bold`, `bolder`, and `lighter`. |
| `textAnchor` | GoogleCloudDocumentaiV1beta3DocumentTextAnchor | Text anchor indexing into the Document.text. |
| `textDecoration` | string | Text decoration (https://www.w3schools.com/cssref/pr_text_text-decoration.asp). Follows CSS standard. |
| `textStyle` | string | Text style (https://www.w3schools.com/cssref/pr_font_font-style.asp). Possible values are `normal`, `italic`, and `oblique`. |

### `GoogleCloudDocumentaiV1beta3DocumentStyleFontSize` fields

| Field | Type | Description |
|---|---|---|
| `size` | number (float) | Font size for the text. |
| `unit` | string | Unit for the font size. Follows CSS naming (such as `in`, `px`, and `pt`). |

### `GoogleCloudDocumentaiV1beta3DocumentTextAnchor` fields

| Field | Type | Description |
|---|---|---|
| `content` | string | Contains the content of the text span so that users do not have to look it up in the text_segments. It is always populated for formFields. |
| `textSegments` | `array<GoogleCloudDocumentaiV1beta3DocumentTextAnchorTextSegment>` | The text segments from the Document.text. |

### `GoogleCloudDocumentaiV1beta3DocumentTextAnchorTextSegment` fields

| Field | Type | Description |
|---|---|---|
| `endIndex` | string (int64) | TextSegment half open end UTF-8 char index in the Document.text. |
| `startIndex` | string (int64) | TextSegment start UTF-8 char index in the Document.text. |

### `GoogleCloudDocumentaiV1beta3DocumentTextChange` fields

| Field | Type | Description |
|---|---|---|
| `changedText` | string | The text that replaces the text identified in the `text_anchor`. |
| `provenance` | `array<GoogleCloudDocumentaiV1beta3DocumentProvenance>` | The history of this annotation. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `textAnchor` | GoogleCloudDocumentaiV1beta3DocumentTextAnchor | Provenance of the correction. Text anchor indexing into the Document.text. There can only be a single `TextAnchor.text_segments` element. If the start and end index of the text segment are the same, the text change is inserted before that index. |

### `GoogleCloudDocumentaiV1beta3Documents` fields

| Field | Type | Description |
|---|---|---|
| `documents` | `array<GoogleCloudDocumentaiV1beta3Document>` | The list of documents. |

### `GoogleCloudDocumentaiV1beta3EnableProcessorMetadata` fields

| Field | Type | Description |
|---|---|---|
| `commonMetadata` | GoogleCloudDocumentaiV1beta3CommonOperationMetadata | The basic metadata of the long-running operation. |

### `GoogleCloudDocumentaiV1beta3EntityTypeMetadata` fields

| Field | Type | Description |
|---|---|---|
| `inactive` | boolean | Whether the entity type should be considered inactive. |

### `GoogleCloudDocumentaiV1beta3EvaluateProcessorVersionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `commonMetadata` | GoogleCloudDocumentaiV1beta3CommonOperationMetadata | The basic metadata of the long-running operation. |

### `GoogleCloudDocumentaiV1beta3EvaluateProcessorVersionRequest` fields

| Field | Type | Description |
|---|---|---|
| `evaluationDocuments` | GoogleCloudDocumentaiV1beta3BatchDocumentsInputConfig | Optional. The documents used in the evaluation. If unspecified, use the processor's dataset as evaluation input. |

### `GoogleCloudDocumentaiV1beta3EvaluateProcessorVersionResponse` fields

| Field | Type | Description |
|---|---|---|
| `evaluation` | string | The resource name of the created evaluation. |

### `GoogleCloudDocumentaiV1beta3Evaluation` fields

| Field | Type | Description |
|---|---|---|
| `allEntitiesMetrics` | GoogleCloudDocumentaiV1beta3EvaluationMultiConfidenceMetrics | Metrics for all the entities in aggregate. |
| `createTime` | string (google-datetime) | The time that the evaluation was created. |
| `documentCounters` | GoogleCloudDocumentaiV1beta3EvaluationCounters | Counters for the documents used in the evaluation. |
| `entityMetrics` | `map<string, GoogleCloudDocumentaiV1beta3EvaluationMultiConfidenceMetrics>` | Metrics across confidence levels, for different entities. |
| `kmsKeyName` | string | The KMS key name used for encryption. |
| `kmsKeyVersionName` | string | The KMS key version with which data is encrypted. |
| `name` | string | The resource name of the evaluation. Format: `projects/{project}/locations/{location}/processors/{processor}/processorVersions/{processor_version}/evaluations/{evaluation}` |
| `revisions` | `array<GoogleCloudDocumentaiV1beta3EvaluationEvaluationRevision>` | Contains all revisions of the evaluation, excluding the latest one. |

### `GoogleCloudDocumentaiV1beta3EvaluationConfidenceLevelMetrics` fields

| Field | Type | Description |
|---|---|---|
| `confidenceLevel` | number (float) | The confidence level. |
| `metrics` | GoogleCloudDocumentaiV1beta3EvaluationMetrics | The metrics at the specific confidence level. |

### `GoogleCloudDocumentaiV1beta3EvaluationCounters` fields

| Field | Type | Description |
|---|---|---|
| `evaluatedDocumentsCount` | integer (int32) | How many documents were used in the evaluation. |
| `failedDocumentsCount` | integer (int32) | How many documents were not included in the evaluation as Document AI failed to process them. |
| `inputDocumentsCount` | integer (int32) | How many documents were sent for evaluation. |
| `invalidDocumentsCount` | integer (int32) | How many documents were not included in the evaluation as they didn't pass validation. |

### `GoogleCloudDocumentaiV1beta3EvaluationEvaluationRevision` fields

| Field | Type | Description |
|---|---|---|
| `allEntitiesMetrics` | GoogleCloudDocumentaiV1beta3EvaluationMultiConfidenceMetrics | Output only. Metrics for all the entities in aggregate. |
| `documentCounters` | GoogleCloudDocumentaiV1beta3EvaluationCounters | Output only. Counters for the documents used in the evaluation. |
| `entityMetrics` | `map<string, GoogleCloudDocumentaiV1beta3EvaluationMultiConfidenceMetrics>` | Output only. Metrics across confidence levels, for different entities. |
| `revisionId` | string | Output only. The revision ID of the evaluation. |

### `GoogleCloudDocumentaiV1beta3EvaluationMetrics` fields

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

### `GoogleCloudDocumentaiV1beta3EvaluationMultiConfidenceMetrics` fields

| Field | Type | Description |
|---|---|---|
| `auprc` | number (float) | The calculated area under the precision recall curve (AUPRC), computed by integrating over all confidence thresholds. |
| `auprcExact` | number (float) | The AUPRC for metrics with fuzzy matching disabled, i.e., exact matching only. |
| `confidenceLevelMetrics` | `array<GoogleCloudDocumentaiV1beta3EvaluationConfidenceLevelMetrics>` | Metrics across confidence levels with fuzzy matching enabled. |
| `confidenceLevelMetricsExact` | `array<GoogleCloudDocumentaiV1beta3EvaluationConfidenceLevelMetrics>` | Metrics across confidence levels with only exact matching. |
| `estimatedCalibrationError` | number (float) | The Estimated Calibration Error (ECE) of the confidence of the predicted entities. |
| `estimatedCalibrationErrorExact` | number (float) | The ECE for the predicted entities with fuzzy matching disabled, i.e., exact matching only. |
| `metricsType` | string enum | The metrics type for the label. Values: `METRICS_TYPE_UNSPECIFIED`, `AGGREGATE`. |

### `GoogleCloudDocumentaiV1beta3EvaluationReference` fields

| Field | Type | Description |
|---|---|---|
| `aggregateMetrics` | GoogleCloudDocumentaiV1beta3EvaluationMetrics | An aggregate of the statistics for the evaluation with fuzzy matching on. |
| `aggregateMetricsExact` | GoogleCloudDocumentaiV1beta3EvaluationMetrics | An aggregate of the statistics for the evaluation with fuzzy matching off. |
| `evaluation` | string | The resource name of the evaluation. |
| `operation` | string | The resource name of the Long Running Operation for the evaluation. |

### `GoogleCloudDocumentaiV1beta3FetchProcessorTypesResponse` fields

| Field | Type | Description |
|---|---|---|
| `processorTypes` | `array<GoogleCloudDocumentaiV1beta3ProcessorType>` | The list of processor types. |

### `GoogleCloudDocumentaiV1beta3FieldExtractionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `summaryOptions` | GoogleCloudDocumentaiV1beta3SummaryOptions | Summary options config. |

### `GoogleCloudDocumentaiV1beta3GcsDocument` fields

| Field | Type | Description |
|---|---|---|
| `gcsUri` | string | The Cloud Storage object uri. |
| `mimeType` | string | An IANA MIME type (RFC6838) of the content. |

### `GoogleCloudDocumentaiV1beta3GcsDocuments` fields

| Field | Type | Description |
|---|---|---|
| `documents` | `array<GoogleCloudDocumentaiV1beta3GcsDocument>` | The list of documents. |

### `GoogleCloudDocumentaiV1beta3GcsPrefix` fields

| Field | Type | Description |
|---|---|---|
| `gcsUriPrefix` | string | The URI prefix. |

### `GoogleCloudDocumentaiV1beta3GenerateSchemaVersionRequest` fields

| Field | Type | Description |
|---|---|---|
| `baseSchemaVersion` | string | The base schema version name to use for the schema generation. Format: `projects/{project}/locations/{location}/schemas/{schema}/schemaVersions/{schema_version}` |
| `gcsDocuments` | GoogleCloudDocumentaiV1beta3GcsDocuments | The set of documents placed on Cloud Storage. |
| `gcsPrefix` | GoogleCloudDocumentaiV1beta3GcsPrefix | The common prefix of documents placed on Cloud Storage. |
| `generateSchemaVersionParams` | GoogleCloudDocumentaiV1beta3GenerateSchemaVersionRequestGenerateSchemaVersionParams | Optional. User specified parameters for the schema generation. |
| `inlineDocuments` | GoogleCloudDocumentaiV1beta3Documents | The set of documents specified inline. For each document, its `uri` or `content` field must be set. |
| `rawDocuments` | GoogleCloudDocumentaiV1beta3RawDocuments | The set of raw documents. |

### `GoogleCloudDocumentaiV1beta3GenerateSchemaVersionRequestGenerateSchemaVersionParams` fields

| Field | Type | Description |
|---|---|---|
| `history` | GoogleCloudDocumentaiV1beta3SchemaGenerationHistory | Optional. Previous prompt-answers in a chronological order. |
| `prompt` | string | Optional. The prompt used for the schema generation. |

### `GoogleCloudDocumentaiV1beta3GenerateSchemaVersionResponse` fields

| Field | Type | Description |
|---|---|---|
| `schemaVersion` | GoogleCloudDocumentaiV1beta3SchemaVersion | The schema version generated by the model. |

### `GoogleCloudDocumentaiV1beta3GetDocumentResponse` fields

| Field | Type | Description |
|---|---|---|
| `document` | GoogleCloudDocumentaiV1beta3Document | — |

### `GoogleCloudDocumentaiV1beta3GroundingSettings` fields

| Field | Type | Description |
|---|---|---|
| `groundingType` | string enum | The type of grounding to apply. Values: `GROUNDING_TYPE_UNSPECIFIED`, `HARD`, `OCR_RELAXED`, `NO_GROUNDING`. |

### `GoogleCloudDocumentaiV1beta3HumanReviewStatus` fields

| Field | Type | Description |
|---|---|---|
| `humanReviewOperation` | string | The name of the operation triggered by the processed document. This field is populated only when the state is `HUMAN_REVIEW_IN_PROGRESS`. It has the same response type and metadata as the long-running operation returned by ReviewDocument. |
| `state` | string enum | The state of human review on the processing request. Values: `STATE_UNSPECIFIED`, `SKIPPED`, `VALIDATION_PASSED`, `IN_PROGRESS`, `ERROR`. |
| `stateMessage` | string | A message providing more details about the human review state. |

### `GoogleCloudDocumentaiV1beta3ImportDocumentsMetadata` fields

| Field | Type | Description |
|---|---|---|
| `commonMetadata` | GoogleCloudDocumentaiV1beta3CommonOperationMetadata | The basic metadata of the long-running operation. |
| `importConfigValidationResults` | `array<GoogleCloudDocumentaiV1beta3ImportDocumentsMetadataImportConfigValidationResult>` | Validation statuses of the batch documents import config. |
| `individualImportStatuses` | `array<GoogleCloudDocumentaiV1beta3ImportDocumentsMetadataIndividualImportStatus>` | The list of response details of each document. |
| `totalDocumentCount` | integer (int32) | Total number of the documents that are qualified for importing. |

### `GoogleCloudDocumentaiV1beta3ImportDocumentsMetadataImportConfigValidationResult` fields

| Field | Type | Description |
|---|---|---|
| `inputGcsSource` | string | The source Cloud Storage URI specified in the import config. |
| `status` | GoogleRpcStatus | The validation status of import config. |

### `GoogleCloudDocumentaiV1beta3ImportDocumentsMetadataIndividualImportStatus` fields

| Field | Type | Description |
|---|---|---|
| `inputGcsSource` | string | The source Cloud Storage URI of the document. |
| `outputDocumentId` | GoogleCloudDocumentaiV1beta3DocumentId | The document ID of imported document if it was successful, otherwise empty. |
| `status` | GoogleRpcStatus | The status of the importing of the document. |

### `GoogleCloudDocumentaiV1beta3ImportDocumentsRequest` fields

| Field | Type | Description |
|---|---|---|
| `batchDocumentsImportConfigs` | `array<GoogleCloudDocumentaiV1beta3ImportDocumentsRequestBatchDocumentsImportConfig>` | Required. The Cloud Storage uri containing raw documents that must be imported. |

### `GoogleCloudDocumentaiV1beta3ImportDocumentsRequestBatchDocumentsImportConfig` fields

| Field | Type | Description |
|---|---|---|
| `autoSplitConfig` | GoogleCloudDocumentaiV1beta3ImportDocumentsRequestBatchDocumentsImportConfigAutoSplitConfig | If set, documents will be automatically split into training and test split category with the specified ratio. |
| `batchInputConfig` | GoogleCloudDocumentaiV1beta3BatchDocumentsInputConfig | The common config to specify a set of documents used as input. |
| `datasetSplit` | string enum | Target dataset split where the documents must be stored. Values: `DATASET_SPLIT_TYPE_UNSPECIFIED`, `DATASET_SPLIT_TRAIN`, `DATASET_SPLIT_TEST`, `DATASET_SPLIT_UNASSIGNED`. |
| `documentType` | string | Optional. If set, determines the type of the documents to be imported in this batch. It can be used to auto-label the documents with a single entity of the provided type. This field can only be used with a classifier or splitter processor. Providing this field is mutually exclusive with `entities` and `auto_labeling_config`. |

### `GoogleCloudDocumentaiV1beta3ImportDocumentsRequestBatchDocumentsImportConfigAutoSplitConfig` fields

| Field | Type | Description |
|---|---|---|
| `trainingSplitRatio` | number (float) | Ratio of training dataset split. |

### `GoogleCloudDocumentaiV1beta3ImportProcessorVersionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `commonMetadata` | GoogleCloudDocumentaiV1beta3CommonOperationMetadata | The basic metadata for the long-running operation. |

### `GoogleCloudDocumentaiV1beta3ImportProcessorVersionRequest` fields

| Field | Type | Description |
|---|---|---|
| `externalProcessorVersionSource` | GoogleCloudDocumentaiV1beta3ImportProcessorVersionRequestExternalProcessorVersionSource | The source processor version to import from. It can be from a different environment and region than the destination processor. |
| `processorVersionSource` | string | The source processor version to import from. The source processor version and destination processor need to be in the same environment and region. |

### `GoogleCloudDocumentaiV1beta3ImportProcessorVersionRequestExternalProcessorVersionSource` fields

| Field | Type | Description |
|---|---|---|
| `processorVersion` | string | Required. The processor version name. Format: `projects/{project}/locations/{location}/processors/{processor}/processorVersions/{processorVersion}` |
| `serviceEndpoint` | string | Optional. The Document AI service endpoint. For example, 'https://us-documentai.googleapis.com' |

### `GoogleCloudDocumentaiV1beta3ImportProcessorVersionResponse` fields

| Field | Type | Description |
|---|---|---|
| `processorVersion` | string | The destination processor version name. |

### `GoogleCloudDocumentaiV1beta3ListDocumentsRequest` fields

| Field | Type | Description |
|---|---|---|
| `filter` | string | Optional. Query to filter the documents based on https://google.aip.dev/160. ## Currently support query strings are: `SplitType=DATASET_SPLIT_TEST\|DATASET_SPLIT_TRAIN\|DATASET_SPLIT_UNASSIGNED` - `LabelingState=DOCUMENT_LABELED\|DOCUMENT_UNLABELED\|DOCUMENT_AUTO_LABELED` - `DisplayName=\"file_name.pdf\"` - `EntityType=abc/def` - `TagName=\"auto-labeling-running\"\|\"sampled\"` Note: - Only `AND`, `=` and `!=` are supported. e.g. `DisplayName=file_name AND EntityType!=abc` IS supported. - Wildcard `*` is supported only in `DisplayName` filter - No duplicate filter keys are allowed, e.g. `EntityType=a AND EntityType=b` is NOT supported. - String match is case sensitive (for filter `DisplayName` & `EntityType`). |
| `pageSize` | integer (int32) | The maximum number of documents to return. The service may return fewer than this value. If unspecified, at most 20 documents will be returned. The maximum value is 100; values above 100 will be coerced to 100. |
| `pageToken` | string | A page token, received from a previous `ListDocuments` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListDocuments` must match the call that provided the page token. |
| `returnTotalSize` | boolean | Optional. Controls if the request requires a total size of matched documents. See ListDocumentsResponse.total_size. Enabling this flag may adversely impact performance. Defaults to false. |
| `skip` | integer (int32) | Optional. Number of results to skip beginning from the `page_token` if provided. https://google.aip.dev/158#skipping-results. It must be a non-negative integer. Negative values will be rejected. Note that this is not the number of pages to skip. If this value causes the cursor to move past the end of results, ListDocumentsResponse.document_metadata and ListDocumentsResponse.next_page_token will be empty. |

### `GoogleCloudDocumentaiV1beta3ListDocumentsResponse` fields

| Field | Type | Description |
|---|---|---|
| `documentMetadata` | `array<GoogleCloudDocumentaiV1beta3DocumentMetadata>` | Document metadata corresponding to the listed documents. |
| `nextPageToken` | string | A token, which can be sent as ListDocumentsRequest.page_token to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` field of the request body of the next request to the same method (`page_token` is the proto field name). |
| `totalSize` | integer (int32) | Total count of documents queried. |

### `GoogleCloudDocumentaiV1beta3ListEvaluationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `evaluations` | `array<GoogleCloudDocumentaiV1beta3Evaluation>` | The evaluations requested. |
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudDocumentaiV1beta3ListProcessorTypesResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | Points to the next page, otherwise empty. |
| `processorTypes` | `array<GoogleCloudDocumentaiV1beta3ProcessorType>` | The processor types. |

### `GoogleCloudDocumentaiV1beta3ListProcessorVersionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | Points to the next processor, otherwise empty. |
| `processorVersions` | `array<GoogleCloudDocumentaiV1beta3ProcessorVersion>` | The list of processors. |

### `GoogleCloudDocumentaiV1beta3ListProcessorsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | Points to the next processor, otherwise empty. |
| `processors` | `array<GoogleCloudDocumentaiV1beta3Processor>` | The list of processors. |

### `GoogleCloudDocumentaiV1beta3ListSchemaVersionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | Points to the next SchemaVersion, otherwise empty. |
| `schemaVersions` | `array<GoogleCloudDocumentaiV1beta3SchemaVersion>` | The list of SchemaVersions. |

### `GoogleCloudDocumentaiV1beta3ListSchemasResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | Points to the next Schema, otherwise empty. |
| `schemas` | `array<GoogleCloudDocumentaiV1beta3NextSchema>` | The list of Schemas. |

### `GoogleCloudDocumentaiV1beta3NextSchema` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time when the Schema was created. |
| `displayName` | string | Required. The user-defined name of the Schema. |
| `labels` | `map<string, string>` | Optional. The {{gcp_name_short}} labels for the Schema. |
| `name` | string | Identifier. The resource name of the Schema. Format: `projects/{project}/locations/{location}/schemas/{schema}` |
| `updateTime` | string (google-datetime) | Output only. The time when the Schema was last updated. |

### `GoogleCloudDocumentaiV1beta3NormalizedVertex` fields

| Field | Type | Description |
|---|---|---|
| `x` | number (float) | X coordinate. |
| `y` | number (float) | Y coordinate (starts from the top of the image). |

### `GoogleCloudDocumentaiV1beta3OcrConfig` fields

| Field | Type | Description |
|---|---|---|
| `advancedOcrOptions` | `array<string>` | A list of advanced OCR options to further fine-tune OCR behavior. Current valid values are: - `legacy_layout`: a heuristics layout detection algorithm, which serves as an alternative to the current ML-based layout detection algorithm. Customers can choose the best suitable layout algorithm based on their situation. |
| `computeStyleInfo` | boolean | Turn on font identification model and return font style information. Deprecated, use PremiumFeatures.compute_style_info instead. |
| `disableCharacterBoxesDetection` | boolean | Turn off character box detector in OCR engine. Character box detection is enabled by default in OCR 2.0 (and later) processors. |
| `enableImageQualityScores` | boolean | Enables intelligent document quality scores after OCR. Can help with diagnosing why OCR responses are of poor quality for a given input. Adds additional latency comparable to regular OCR to the process call. |
| `enableNativePdfParsing` | boolean | Enables special handling for PDFs with existing text information. Results in better text extraction quality in such PDF inputs. |
| `enableSymbol` | boolean | Includes symbol level OCR information if set to true. |
| `hints` | GoogleCloudDocumentaiV1beta3OcrConfigHints | Hints for the OCR model. |
| `premiumFeatures` | GoogleCloudDocumentaiV1beta3OcrConfigPremiumFeatures | Configurations for premium OCR features. |

### `GoogleCloudDocumentaiV1beta3OcrConfigHints` fields

| Field | Type | Description |
|---|---|---|
| `languageHints` | `array<string>` | List of BCP-47 language codes to use for OCR. In most cases, not specifying it yields the best results since it enables automatic language detection. For languages based on the Latin alphabet, setting hints is not needed. In rare cases, when the language of the text in the image is known, setting a hint will help get better results (although it will be a significant hindrance if the hint is wrong). |

### `GoogleCloudDocumentaiV1beta3OcrConfigPremiumFeatures` fields

| Field | Type | Description |
|---|---|---|
| `computeStyleInfo` | boolean | Turn on font identification model and return font style information. |
| `enableMathOcr` | boolean | Turn on the model that can extract LaTeX math formulas. |
| `enableSelectionMarkDetection` | boolean | Turn on selection mark detector in OCR engine. Only available in OCR 2.0 (and later) processors. |

### `GoogleCloudDocumentaiV1beta3ProcessOptions` fields

| Field | Type | Description |
|---|---|---|
| `fromEnd` | integer (int32) | Only process certain pages from the end, same as above. |
| `fromStart` | integer (int32) | Only process certain pages from the start. Process all if the document has fewer pages. |
| `individualPageSelector` | GoogleCloudDocumentaiV1beta3ProcessOptionsIndividualPageSelector | Which pages to process (1-indexed). |
| `layoutConfig` | GoogleCloudDocumentaiV1beta3ProcessOptionsLayoutConfig | Optional. Only applicable to `LAYOUT_PARSER_PROCESSOR`. Returns error if set on other processor types. |
| `ocrConfig` | GoogleCloudDocumentaiV1beta3OcrConfig | Only applicable to `OCR_PROCESSOR` and `FORM_PARSER_PROCESSOR`. Returns error if set on other processor types. |
| `schemaOverride` | GoogleCloudDocumentaiV1beta3DocumentSchema | Optional. Override the schema of the ProcessorVersion. Will return an Invalid Argument error if this field is set when the underlying ProcessorVersion doesn't support schema override. |

### `GoogleCloudDocumentaiV1beta3ProcessOptionsIndividualPageSelector` fields

| Field | Type | Description |
|---|---|---|
| `pages` | `array<integer (int32)>` | Optional. Indices of the pages (starting from 1). |

### `GoogleCloudDocumentaiV1beta3ProcessOptionsLayoutConfig` fields

| Field | Type | Description |
|---|---|---|
| `chunkingConfig` | GoogleCloudDocumentaiV1beta3ProcessOptionsLayoutConfigChunkingConfig | Optional. Config for chunking in layout parser processor. |
| `enableImageAnnotation` | boolean | Optional. Whether to include image annotations in layout parser response. |
| `enableImageExtraction` | boolean | Optional. Whether to extract images in layout parser response. |
| `enableLlmLayoutParsing` | boolean | Optional. Whether to refine PDF layout using LLM. |
| `enableTableAnnotation` | boolean | Optional. Whether to include table annotations in layout parser response. |
| `enableTableSplit` | boolean | Optional. Whether to split table. |
| `returnBoundingBoxes` | boolean | Optional. Whether to include bounding boxes in layout parser processor response. |
| `returnImages` | boolean | Optional. Whether to include images in layout parser processor response. |

### `GoogleCloudDocumentaiV1beta3ProcessOptionsLayoutConfigChunkingConfig` fields

| Field | Type | Description |
|---|---|---|
| `breakpointPercentileThreshold` | integer (int32) | Optional. The percentile of cosine dissimilarity that must be exceeded between a group of tokens and the next. The smaller this number is, the more chunks will be generated. \*\*Note:\*\* This field is not yet used. |
| `chunkSize` | integer (int32) | Optional. The chunk sizes to use when splitting documents, in order of level. |
| `includeAncestorHeadings` | boolean | Optional. Whether or not to include ancestor headings when splitting. |
| `semanticChunkingGroupSize` | boolean | Optional. The number of tokens to group together when evaluating semantic similarity. \*\*Note:\*\* This field is not yet used. |

### `GoogleCloudDocumentaiV1beta3ProcessRequest` fields

| Field | Type | Description |
|---|---|---|
| `document` | GoogleCloudDocumentaiV1beta3Document | The document payload, the content and mime_type fields must be set. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `fieldMask` | string (google-fieldmask) | Specifies which fields to include in the ProcessResponse.document output. Only supports top-level document and pages field, so it must be in the form of `{document_field_name}` or `pages.{page_field_name}`. |
| `gcsDocument` | GoogleCloudDocumentaiV1beta3GcsDocument | A raw document on Google Cloud Storage. |
| `imagelessMode` | boolean | Optional. Option to remove images from the document. |
| `inlineDocument` | GoogleCloudDocumentaiV1beta3Document | An inline document proto. |
| `labels` | `map<string, string>` | Optional. The labels with user-defined metadata for the request. Label keys and values can be no longer than 63 characters (Unicode codepoints) and can only contain lowercase letters, numeric characters, underscores, and dashes. International characters are allowed. Label values are optional. Label keys must start with a letter. |
| `processOptions` | GoogleCloudDocumentaiV1beta3ProcessOptions | Inference-time options for the process API |
| `rawDocument` | GoogleCloudDocumentaiV1beta3RawDocument | A raw document content (bytes). |
| `skipHumanReview` | boolean | Whether human review should be skipped for this request. Default to `false`. Deprecated (`deprecated: true` in the Discovery document; see Notes). |

### `GoogleCloudDocumentaiV1beta3ProcessResponse` fields

| Field | Type | Description |
|---|---|---|
| `document` | GoogleCloudDocumentaiV1beta3Document | The document payload, will populate fields based on the processor's behavior. |
| `humanReviewOperation` | string | The name of the operation triggered by the processed document. If the human review process isn't triggered, this field is empty. It has the same response type and metadata as the long-running operation returned by ReviewDocument. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `humanReviewStatus` | GoogleCloudDocumentaiV1beta3HumanReviewStatus | The status of human review on the processed document. |

### `GoogleCloudDocumentaiV1beta3Processor` fields

| Field | Type | Description |
|---|---|---|
| `activeSchemaVersion` | string | Optional. SchemaVersion used by the Processor. It is the same as Processor's DatasetSchema.schema_version Format is \`projects/{project}/locations/{location}/schemas/{schema}/schemaVersions/{schema_version}. |
| `createTime` | string (google-datetime) | Output only. The time the processor was created. |
| `defaultProcessorVersion` | string | The default processor version. |
| `displayName` | string | The display name of the processor. |
| `kmsKeyName` | string | The KMS key (https://cloud.google.com/security-key-management) used for encryption and decryption in CMEK scenarios. |
| `name` | string | Output only. Immutable. The resource name of the processor. Format: `projects/{project}/locations/{location}/processors/{processor}` |
| `processEndpoint` | string | Output only. Immutable. The http endpoint that can be called to invoke processing. |
| `processorVersionAliases` | `array<GoogleCloudDocumentaiV1beta3ProcessorVersionAlias>` | Output only. The processor version aliases. |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. Reserved for future use. |
| `state` | string enum | Output only. The state of the processor. Values: `STATE_UNSPECIFIED`, `ENABLED`, `DISABLED`, `ENABLING`, `DISABLING`, `CREATING`, `FAILED`, `DELETING`. |
| `type` | string | The processor type, such as: `OCR_PROCESSOR`, `INVOICE_PROCESSOR`. To get a list of processor types, see FetchProcessorTypes. |

### `GoogleCloudDocumentaiV1beta3ProcessorType` fields

| Field | Type | Description |
|---|---|---|
| `allowCreation` | boolean | Whether the processor type allows creation. If true, users can create a processor of this processor type. Otherwise, users need to request access. |
| `availableLocations` | `array<GoogleCloudDocumentaiV1beta3ProcessorTypeLocationInfo>` | The locations in which this processor is available. |
| `category` | string | The processor category, used by UI to group processor types. |
| `launchStage` | string enum | Launch stage of the processor type Values: `LAUNCH_STAGE_UNSPECIFIED`, `UNIMPLEMENTED`, `PRELAUNCH`, `EARLY_ACCESS`, `ALPHA`, `BETA`, `GA`, `DEPRECATED` (deprecated, see Notes). |
| `name` | string | The resource name of the processor type. Format: `projects/{project}/processorTypes/{processor_type}` |
| `sampleDocumentUris` | `array<string>` | A set of Cloud Storage URIs of sample documents for this processor. |
| `type` | string | The processor type, such as: `OCR_PROCESSOR`, `INVOICE_PROCESSOR`. |

### `GoogleCloudDocumentaiV1beta3ProcessorTypeLocationInfo` fields

| Field | Type | Description |
|---|---|---|
| `locationId` | string | The location ID. For supported locations, refer to regional and multi-regional support. |

### `GoogleCloudDocumentaiV1beta3ProcessorVersion` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time the processor version was created. |
| `deprecationInfo` | GoogleCloudDocumentaiV1beta3ProcessorVersionDeprecationInfo | Output only. If set, information about the eventual deprecation of this version. |
| `displayName` | string | The display name of the processor version. |
| `documentSchema` | GoogleCloudDocumentaiV1beta3DocumentSchema | Output only. The schema of the processor version. Describes the output. |
| `genAiModelInfo` | GoogleCloudDocumentaiV1beta3ProcessorVersionGenAiModelInfo | Output only. Information about Generative AI model-based processor versions. |
| `googleManaged` | boolean | Output only. Denotes that this `ProcessorVersion` is managed by Google. |
| `groundingSettings` | GoogleCloudDocumentaiV1beta3GroundingSettings | Output only. The grounding settings of the processor version. This can only be set using TrainProcessorVersionRequest to override the default grounding settings. |
| `kmsKeyName` | string | Output only. The KMS key name used for encryption. |
| `kmsKeyVersionName` | string | Output only. The KMS key version with which data is encrypted. |
| `latestEvaluation` | GoogleCloudDocumentaiV1beta3EvaluationReference | Output only. The most recently invoked evaluation for the processor version. |
| `modelType` | string enum | Output only. The model type of this processor version. Values: `MODEL_TYPE_UNSPECIFIED`, `MODEL_TYPE_GENERATIVE`, `MODEL_TYPE_CUSTOM`. |
| `name` | string | Identifier. The resource name of the processor version. Format: `projects/{project}/locations/{location}/processors/{processor}/processorVersions/{processor_version}` |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. Reserved for future use. |
| `state` | string enum | Output only. The state of the processor version. Values: `STATE_UNSPECIFIED`, `DEPLOYED`, `DEPLOYING`, `UNDEPLOYED`, `UNDEPLOYING`, `CREATING`, `DELETING`, `FAILED`, `IMPORTING`. |

### `GoogleCloudDocumentaiV1beta3ProcessorVersionAlias` fields

| Field | Type | Description |
|---|---|---|
| `alias` | string | The alias in the form of `processor_version` resource name. |
| `processorVersion` | string | The resource name of aliased processor version. |

### `GoogleCloudDocumentaiV1beta3ProcessorVersionDeprecationInfo` fields

| Field | Type | Description |
|---|---|---|
| `deprecationTime` | string (google-datetime) | The time at which this processor version will be deprecated. |
| `replacementProcessorVersion` | string | If set, the processor version that will be used as a replacement. |

### `GoogleCloudDocumentaiV1beta3ProcessorVersionGenAiModelInfo` fields

| Field | Type | Description |
|---|---|---|
| `customGenAiModelInfo` | GoogleCloudDocumentaiV1beta3ProcessorVersionGenAiModelInfoCustomGenAiModelInfo | Information for a custom Generative AI model created by the user. |
| `foundationGenAiModelInfo` | GoogleCloudDocumentaiV1beta3ProcessorVersionGenAiModelInfoFoundationGenAiModelInfo | Information for a pretrained Google-managed foundation model. |

### `GoogleCloudDocumentaiV1beta3ProcessorVersionGenAiModelInfoCustomGenAiModelInfo` fields

| Field | Type | Description |
|---|---|---|
| `baseProcessorVersionId` | string | The base processor version ID for the custom model. |
| `customModelType` | string enum | The type of custom model created by the user. Values: `CUSTOM_MODEL_TYPE_UNSPECIFIED`, `VERSIONED_FOUNDATION`, `FINE_TUNED`. |

### `GoogleCloudDocumentaiV1beta3ProcessorVersionGenAiModelInfoFoundationGenAiModelInfo` fields

| Field | Type | Description |
|---|---|---|
| `finetuningAllowed` | boolean | Whether fine tuning is allowed for this base processor version. |
| `minTrainLabeledDocuments` | integer (int32) | The minimum number of labeled documents in the training dataset required for fine tuning. |

### `GoogleCloudDocumentaiV1beta3ProcessorVersionOverrides` fields

| Field | Type | Description |
|---|---|---|
| `groundingSettings` | GoogleCloudDocumentaiV1beta3GroundingSettings | Optional. Grounding settings to override the default values. |

### `GoogleCloudDocumentaiV1beta3PropertyMetadata` fields

| Field | Type | Description |
|---|---|---|
| `fieldExtractionMetadata` | GoogleCloudDocumentaiV1beta3FieldExtractionMetadata | Field extraction metadata on the property. |
| `inactive` | boolean | Whether the property should be considered as "inactive". |

### `GoogleCloudDocumentaiV1beta3RawDocument` fields

| Field | Type | Description |
|---|---|---|
| `content` | string (byte) | Inline document content. |
| `displayName` | string | The display name of the document, it supports all Unicode characters except the following: `*`, `?`, `[`, `]`, `%`, `{`, `}`,`'`, `\"`, `,` `~`, `=` and `:` are reserved. If not specified, a default ID is generated. |
| `mimeType` | string | An IANA MIME type (RFC6838) indicating the nature and format of the content. |

### `GoogleCloudDocumentaiV1beta3RawDocuments` fields

| Field | Type | Description |
|---|---|---|
| `documents` | `array<GoogleCloudDocumentaiV1beta3RawDocument>` | Specifies raw document content and mime type. |

### `GoogleCloudDocumentaiV1beta3ReviewDocumentOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `commonMetadata` | GoogleCloudDocumentaiV1beta3CommonOperationMetadata | The basic metadata of the long-running operation. |
| `createTime` | string (google-datetime) | The creation time of the operation. |
| `questionId` | string | The Crowd Compute question ID. |
| `state` | string enum | Used only when Operation.done is false. Values: `STATE_UNSPECIFIED`, `RUNNING`, `CANCELLING`, `SUCCEEDED`, `FAILED`, `CANCELLED`. |
| `stateMessage` | string | A message providing more details about the current state of processing. For example, the error message if the operation is failed. |
| `updateTime` | string (google-datetime) | The last update time of the operation. |

### `GoogleCloudDocumentaiV1beta3ReviewDocumentRequest` fields

| Field | Type | Description |
|---|---|---|
| `document` | GoogleCloudDocumentaiV1beta3Document | The document that needs human review. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `documentSchema` | GoogleCloudDocumentaiV1beta3DocumentSchema | The document schema of the human review task. |
| `enableSchemaValidation` | boolean | Whether the validation should be performed on the ad-hoc review request. |
| `inlineDocument` | GoogleCloudDocumentaiV1beta3Document | An inline document proto. |
| `priority` | string enum | The priority of the human review task. Values: `DEFAULT`, `URGENT`. |

### `GoogleCloudDocumentaiV1beta3ReviewDocumentResponse` fields

| Field | Type | Description |
|---|---|---|
| `gcsDestination` | string | The Cloud Storage uri for the human reviewed document if the review is succeeded. |
| `rejectionReason` | string | The reason why the review is rejected by reviewer. |
| `state` | string enum | The state of the review operation. Values: `STATE_UNSPECIFIED`, `REJECTED`, `SUCCEEDED`. |

### `GoogleCloudDocumentaiV1beta3RevisionRef` fields

| Field | Type | Description |
|---|---|---|
| `latestProcessorVersion` | string | Reads the revision generated by the processor version. The format takes the full resource name of processor version. `projects/{project}/locations/{location}/processors/{processor}/processorVersions/{processorVersion}` |
| `revisionCase` | string enum | Reads the revision by the predefined case. Values: `REVISION_CASE_UNSPECIFIED`, `LATEST_HUMAN_REVIEW`, `LATEST_TIMESTAMP`, `BASE_OCR_REVISION`. |
| `revisionId` | string | Reads the revision given by the id. |

### `GoogleCloudDocumentaiV1beta3SchemaGenerationHistory` fields

| Field | Type | Description |
|---|---|---|
| `iterations` | `array<GoogleCloudDocumentaiV1beta3SchemaGenerationIteration>` | Required. Previous prompt-answers in a chronological order. |

### `GoogleCloudDocumentaiV1beta3SchemaGenerationIteration` fields

| Field | Type | Description |
|---|---|---|
| `adjustedSchema` | GoogleCloudDocumentaiV1beta3SchemaVersion | Optional. The previous schema version adjusted by the model. |
| `generatedSchema` | GoogleCloudDocumentaiV1beta3SchemaVersion | Required. The schema version generated by the model. |
| `prompt` | string | Optional. The prompt used for the iteration. |

### `GoogleCloudDocumentaiV1beta3SchemaVersion` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time when the SchemaVersion was created. |
| `displayName` | string | Required. The user-defined name of the SchemaVersion. |
| `labels` | `map<string, string>` | Optional. The {{gcp_name_short}} labels for the SchemaVersion. |
| `name` | string | Identifier. The resource name of the SchemaVersion. Format: `projects/{project}/locations/{location}/schemas/{schema}/schemaVersions/{schema_version}` |
| `schema` | GoogleCloudDocumentaiV1beta3DocumentSchema | Required. The schema of the SchemaVersion. |

### `GoogleCloudDocumentaiV1beta3SetDefaultProcessorVersionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `commonMetadata` | GoogleCloudDocumentaiV1beta3CommonOperationMetadata | The basic metadata of the long-running operation. |

### `GoogleCloudDocumentaiV1beta3SetDefaultProcessorVersionRequest` fields

| Field | Type | Description |
|---|---|---|
| `defaultProcessorVersion` | string | Required. The resource name of child ProcessorVersion to use as default. Format: `projects/{project}/locations/{location}/processors/{processor}/processorVersions/{version}` |

### `GoogleCloudDocumentaiV1beta3SummaryOptions` fields

| Field | Type | Description |
|---|---|---|
| `format` | string enum | The format the summary should be in. Values: `FORMAT_UNSPECIFIED`, `PARAGRAPH`, `BULLETS`. |
| `length` | string enum | How long the summary should be. Values: `LENGTH_UNSPECIFIED`, `BRIEF`, `MODERATE`, `COMPREHENSIVE`. |

### `GoogleCloudDocumentaiV1beta3TrainProcessorVersionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `commonMetadata` | GoogleCloudDocumentaiV1beta3CommonOperationMetadata | The basic metadata of the long-running operation. |
| `testDatasetValidation` | GoogleCloudDocumentaiV1beta3TrainProcessorVersionMetadataDatasetValidation | The test dataset validation information. |
| `trainingDatasetValidation` | GoogleCloudDocumentaiV1beta3TrainProcessorVersionMetadataDatasetValidation | The training dataset validation information. |

### `GoogleCloudDocumentaiV1beta3TrainProcessorVersionMetadataDatasetValidation` fields

| Field | Type | Description |
|---|---|---|
| `datasetErrorCount` | integer (int32) | The total number of dataset errors. |
| `datasetErrors` | `array<GoogleRpcStatus>` | Error information for the dataset as a whole. A maximum of 10 dataset errors will be returned. A single dataset error is terminal for training. |
| `documentErrorCount` | integer (int32) | The total number of document errors. |
| `documentErrors` | `array<GoogleRpcStatus>` | Error information pertaining to specific documents. A maximum of 10 document errors will be returned. Any document with errors will not be used throughout training. |

### `GoogleCloudDocumentaiV1beta3TrainProcessorVersionRequest` fields

| Field | Type | Description |
|---|---|---|
| `baseProcessorVersion` | string | Optional. The processor version to use as a base for training. This processor version must be a child of `parent`. Format: `projects/{project}/locations/{location}/processors/{processor}/processorVersions/{processorVersion}`. |
| `customDocumentExtractionOptions` | GoogleCloudDocumentaiV1beta3TrainProcessorVersionRequestCustomDocumentExtractionOptions | Options to control Custom Document Extraction (CDE) Processor. |
| `documentSchema` | GoogleCloudDocumentaiV1beta3DocumentSchema | Optional. The schema the processor version will be trained with. |
| `foundationModelTuningOptions` | GoogleCloudDocumentaiV1beta3TrainProcessorVersionRequestFoundationModelTuningOptions | Options to control foundation model tuning of a processor. |
| `inputData` | GoogleCloudDocumentaiV1beta3TrainProcessorVersionRequestInputData | Optional. The input data used to train the ProcessorVersion. |
| `processorVersion` | GoogleCloudDocumentaiV1beta3ProcessorVersion | Required. The processor version to be created. |
| `processorVersionOverrides` | GoogleCloudDocumentaiV1beta3ProcessorVersionOverrides | Optional. Options to override structures in the base processor version. |

### `GoogleCloudDocumentaiV1beta3TrainProcessorVersionRequestCustomDocumentExtractionOptions` fields

| Field | Type | Description |
|---|---|---|
| `trainingMethod` | string enum | Optional. Training method to use for CDE training. Values: `TRAINING_METHOD_UNSPECIFIED`, `MODEL_BASED`, `TEMPLATE_BASED`. |

### `GoogleCloudDocumentaiV1beta3TrainProcessorVersionRequestFoundationModelTuningOptions` fields

| Field | Type | Description |
|---|---|---|
| `learningRateMultiplier` | number (float) | Optional. The multiplier to apply to the recommended learning rate. Valid values are between 0.1 and 10. If not provided, recommended learning rate will be used. |
| `previousFineTunedProcessorVersionName` | string | Optional. Resource name of a previously fine tuned version ID to copy the overwritten configs from. The base_processor_version should be newer than the base processor version used to fine tune this provided processor version. Format: `projects/{project}/locations/{location}/processors/{processor}/processorVersions/{processorVersion}`. |
| `trainSteps` | integer (int32) | Optional. The number of steps to run for model tuning. Valid values are between 1 and 400. If not provided, recommended steps will be used. |

### `GoogleCloudDocumentaiV1beta3TrainProcessorVersionRequestInputData` fields

| Field | Type | Description |
|---|---|---|
| `testDocuments` | GoogleCloudDocumentaiV1beta3BatchDocumentsInputConfig | The documents used for testing the trained version. |
| `trainingDocuments` | GoogleCloudDocumentaiV1beta3BatchDocumentsInputConfig | The documents used for training the new version. |

### `GoogleCloudDocumentaiV1beta3TrainProcessorVersionResponse` fields

| Field | Type | Description |
|---|---|---|
| `processorVersion` | string | The resource name of the processor version produced by training. |

### `GoogleCloudDocumentaiV1beta3UndeployProcessorVersionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `commonMetadata` | GoogleCloudDocumentaiV1beta3CommonOperationMetadata | The basic metadata of the long-running operation. |

### `GoogleCloudDocumentaiV1beta3UpdateDatasetOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `commonMetadata` | GoogleCloudDocumentaiV1beta3CommonOperationMetadata | The basic metadata of the long-running operation. |

### `GoogleCloudDocumentaiV1beta3UpdateProcessorVersionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `commonMetadata` | GoogleCloudDocumentaiV1beta3CommonOperationMetadata | The basic metadata for the long-running operation. |

### `GoogleCloudDocumentaiV1beta3Vertex` fields

| Field | Type | Description |
|---|---|---|
| `x` | integer (int32) | X coordinate. |
| `y` | integer (int32) | Y coordinate (starts from the top of the image). |

### `GoogleCloudLocationListLocationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `locations` | `array<GoogleCloudLocationLocation>` | A list of locations that matches the specified filter in the request. |
| `nextPageToken` | string | The standard List next-page token. |

### `GoogleCloudLocationLocation` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | The friendly name for this location, typically a nearby city name. For example, "Tokyo". |
| `labels` | `map<string, string>` | Cross-service attributes for the location. For example {"cloud.googleapis.com/region": "us-east1"} |
| `locationId` | string | The canonical id for this location. For example: `"us-east1"`. |
| `metadata` | `map<string, any>` | Service-specific metadata. For example the available capacity at the given location. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `name` | string | Resource name for the location, which may vary between implementations. For example: `"projects/example-project/locations/us-east1"` |

### `GoogleLongrunningListOperationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | The standard List next-page token. |
| `operations` | `array<GoogleLongrunningOperation>` | A list of operations that matches the specified filter in the request. |
| `unreachable` | `array<string>` | Unordered list. Unreachable resources. Populated when the request sets `ListOperationsRequest.return_partial_success` and reads across collections. For example, when attempting to list all resources across all supported locations. |

### `GoogleLongrunningOperation` fields

| Field | Type | Description |
|---|---|---|
| `done` | boolean | If the value is `false`, it means the operation is still in progress. If `true`, the operation is completed, and either `error` or `response` is available. |
| `error` | GoogleRpcStatus | The error result of the operation in case of failure or cancellation. |
| `metadata` | `map<string, any>` | Service-specific metadata associated with the operation. It typically contains progress information and common metadata such as create time. Some services might not provide such metadata. Any method that returns a long-running operation should document the metadata type, if any. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `name` | string | The server-assigned name, which is only unique within the same service that originally returns it. If you use the default HTTP mapping, the `name` should be a resource name ending with `operations/{unique_id}`. |
| `response` | `map<string, any>` | The normal, successful response of the operation. If the original method returns no data on success, such as `Delete`, the response is `google.protobuf.Empty`. If the original method is standard `Get`/`Create`/`Update`, the response should be the resource. For other methods, the response should have the type `XxxResponse`, where `Xxx` is the original method name. For example, if the original method name is `TakeSnapshot()`, the inferred response type is `TakeSnapshotResponse`. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |

### `GoogleRpcStatus` fields

| Field | Type | Description |
|---|---|---|
| `code` | integer (int32) | The status code, which should be an enum value of google.rpc.Code. |
| `details` | `array<map<string, any>>` | A list of messages that carry the error details. There is a common set of message types for APIs to use. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `message` | string | A developer-facing error message, which should be in English. Any user-facing error message should be localized and sent in the google.rpc.Status.details field, or localized by the client. |

### `GoogleTypeColor` fields

| Field | Type | Description |
|---|---|---|
| `alpha` | number (float) | The fraction of this color that should be applied to the pixel. That is, the final pixel color is defined by the equation: `pixel color = alpha * (this color) + (1.0 - alpha) * (background color)` This means that a value of 1.0 corresponds to a solid color, whereas a value of 0.0 corresponds to a completely transparent color. This uses a wrapper message rather than a simple float scalar so that it is possible to distinguish between a default value and the value being unset. If omitted, this color object is rendered as a solid color (as if the alpha value had been explicitly given a value of 1.0). |
| `blue` | number (float) | The amount of blue in the color as a value in the interval \[0, 1\]. |
| `green` | number (float) | The amount of green in the color as a value in the interval \[0, 1\]. |
| `red` | number (float) | The amount of red in the color as a value in the interval \[0, 1\]. |

### `GoogleTypeDate` fields

| Field | Type | Description |
|---|---|---|
| `day` | integer (int32) | Day of a month. Must be from 1 to 31 and valid for the year and month, or 0 to specify a year by itself or a year and month where the day isn't significant. |
| `month` | integer (int32) | Month of a year. Must be from 1 to 12, or 0 to specify a year without a month and day. |
| `year` | integer (int32) | Year of the date. Must be from 1 to 9999, or 0 to specify a date without a year. |

### `GoogleTypeDateTime` fields

| Field | Type | Description |
|---|---|---|
| `day` | integer (int32) | Optional. Day of month. Must be from 1 to 31 and valid for the year and month, or 0 if specifying a datetime without a day. |
| `hours` | integer (int32) | Optional. Hours of day in 24 hour format. Should be from 0 to 23, defaults to 0 (midnight). An API may choose to allow the value "24:00:00" for scenarios like business closing time. |
| `minutes` | integer (int32) | Optional. Minutes of hour of day. Must be from 0 to 59, defaults to 0. |
| `month` | integer (int32) | Optional. Month of year. Must be from 1 to 12, or 0 if specifying a datetime without a month. |
| `nanos` | integer (int32) | Optional. Fractions of seconds in nanoseconds. Must be from 0 to 999,999,999, defaults to 0. |
| `seconds` | integer (int32) | Optional. Seconds of minutes of the time. Must normally be from 0 to 59, defaults to 0. An API may allow the value 60 if it allows leap-seconds. |
| `timeZone` | GoogleTypeTimeZone | Time zone. |
| `utcOffset` | string (google-duration) | UTC offset. Must be whole seconds, between -18 hours and +18 hours. For example, a UTC offset of -4:00 would be represented as { seconds: -14400 } (in REST JSON, the string `"-14400s"`; see Notes). |
| `year` | integer (int32) | Optional. Year of date. Must be from 1 to 9999, or 0 if specifying a datetime without a year. |

## Notes

- Generated from the Discovery document(s) v1, v1beta3 of `documentai` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/documentai.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20260929) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/documentai.v1.json, v1beta3 (revision 20260929) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/documentai.v1beta3.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Added to the Discovery description: the `nextPageToken` row of `GoogleCloudDocumentaiV1beta3ListEvaluationsResponse` ends with "In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name)."; the Discovery description does not say this. It restates the `pageToken` query parameter that the list methods define in the same Discovery document.
- Added to the Discovery description: the `nextPageToken` row of `GoogleCloudDocumentaiV1beta3ListDocumentsResponse` ends with "In REST, pass the value as the `pageToken` field of the request body of the next request to the same method (`page_token` is the proto field name)."; the Discovery description does not say this. It restates the `pageToken` field that the request body type of the method returning this type defines in the same Discovery document.
- Added to the Discovery description: the `GoogleCloudDocumentaiV1beta3DocumentPageAnchorPageRef.layoutId` row ends with a sentence that starts "REST JSON field name of the replacement" and names the REST JSON (camelCase) field of the replacement that the Discovery description names with its proto (snake_case) name; the Discovery description does not have this sentence.
- Type names and versions: the `Version` line of a type names the Discovery document it was taken from. A type name carries the API version the type belongs to (for example `V1`, `V1alpha` or `V1beta`), and a Discovery document can also define types of other versions, so a `v1` document can contain a type whose name carries `V1beta`. A method uses the exact type name its request or response names in the REST reference; search this category's pages for that exact type name (README.md lists only the first and last type of each page), if it is not there, search the `schemas` of the pinned Discovery document that the referencing type came from (its `Version` line and the `Generated from` line) for the full `$ref` name, and do not assume that a type of another version applies to the method.
- Deprecated enum values: a value marked "(deprecated)" in a Values list is marked deprecated in the Discovery document (its `enumDeprecated` entry, or an `enumDescriptions` entry that begins with "Deprecated"); where that entry reads "Deprecated: Use `X` instead.", the mark names `X`. Use the named replacement, or a value that is not deprecated, in new requests.
- Source inconsistency: `ProcessorType.name` (v1 and v1beta3) gives the format `projects/{project}/processorTypes/{processor_type}` (no `locations`; the proto comments in google/cloud/documentai/v1/processor_type.proto and v1beta3/processor_type.proto at googleapis commit `97f6460` have the same text), while the resource pattern in the same protos is `projects/{project}/locations/{location}/processorTypes/{processor_type}` and the Discovery path pattern of `documentai.projects.locations.processorTypes.get` is `^projects/[^/]+/locations/[^/]+/processorTypes/[^/]+$`.
- Adapted from the Discovery document: `utcOffset` of `DateTime` is a `google.protobuf.Duration` (`format: google-duration`); the example `{ seconds: -14400 }` is the proto message form, and in REST JSON a Duration is a string of seconds ending in `s` (the protobuf JSON mapping, https://protobuf.dev/programming-guides/json/), so this page adds `"-14400s"`.
- A field marked `google.protobuf.Any` is `map<string, any>` in the Discovery document, whose definition says "Contains field @type with type URL". The protobuf JSON mapping (https://protobuf.dev/programming-guides/json/) writes it as an object with `@type` and the fields of the embedded message; a message with a special JSON form (such as `Duration`) goes in a `value` field next to `@type`.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `GoogleCloudDocumentaiV1beta3DocumentIdGCSManagedDocumentId.cwDocId` (v1, v1beta3) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDocumentaiV1beta3DocumentPage.provenance` (v1beta3) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDocumentaiV1beta3DocumentPageAnchorPageRef.layoutId` (v1beta3) (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "Use PageRef.bounding_poly instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `boundingPoly` (`bounding_poly` in the description).
- Deprecated: `GoogleCloudDocumentaiV1beta3DocumentPageBlock.provenance` (v1beta3) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDocumentaiV1beta3DocumentPageLine.provenance` (v1beta3) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDocumentaiV1beta3DocumentPageParagraph.provenance` (v1beta3) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDocumentaiV1beta3DocumentPageTable.provenance` (v1beta3) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDocumentaiV1beta3DocumentPageToken.provenance` (v1beta3) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDocumentaiV1beta3DocumentProvenance.id` (v1beta3) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDocumentaiV1beta3DocumentProvenance.revision` (v1beta3) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDocumentaiV1beta3DocumentProvenanceParent.id` (v1beta3) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDocumentaiV1beta3DocumentRevision.parent` (v1beta3) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDocumentaiV1beta3DocumentTextChange.provenance` (v1beta3) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDocumentaiV1beta3OcrConfig.computeStyleInfo` (v1beta3) (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "Deprecated, use PremiumFeatures.compute_style_info instead."
- Deprecated: `GoogleCloudDocumentaiV1beta3ProcessRequest.document` (v1beta3) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDocumentaiV1beta3ProcessRequest.skipHumanReview` (v1beta3) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDocumentaiV1beta3ProcessResponse.humanReviewOperation` (v1beta3) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDocumentaiV1beta3ReviewDocumentRequest.document` (v1beta3) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Source: https://documentai.googleapis.com/$discovery/rest?version=v1, https://documentai.googleapis.com/$discovery/rest?version=v1beta3 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
