---
source:
  - https://documentai.googleapis.com/$discovery/rest?version=v1
  - https://documentai.googleapis.com/$discovery/rest?version=v1beta3
---

# Cloud Document AI API message schemas (documentai) (part 1/4)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/documentai/`.

### `CloudAiDocumentaiLabHifiaToolsValidationValidatorInput`

- Definition of the validation rules. Those are the input to the validator logic and they are used to validate a document. Next ID: 3
- Version: v1 (same fields in v1beta3)

### `CloudAiDocumentaiLabHifiaToolsValidationValidatorInputValidationRule`

- Next ID: 9
- Version: v1 (same fields in v1beta3)

### `CloudAiDocumentaiLabHifiaToolsValidationValidatorInputValidationRuleAlignmentRule`

- A rule for checking field alignment. Horizontal alignment checks if fields are on the same row by comparing y-coordinates of bounding box centers, while vertical alignment checks if fields are on the same column by comparing x-coordinates of bounding box centers.
- Version: v1 (same fields in v1beta3)

### `CloudAiDocumentaiLabHifiaToolsValidationValidatorInputValidationRuleChildAlignmentRule`

- A rule that aligns specified child fields with a parent field.
- Version: v1 (same fields in v1beta3)

### `CloudAiDocumentaiLabHifiaToolsValidationValidatorInputValidationRuleConstant`

- The constant value used in the validation rules.
- Version: v1 (same fields in v1beta3)

### `CloudAiDocumentaiLabHifiaToolsValidationValidatorInputValidationRuleEntityAlignmentRule`

- A rule that aligns specified fields with each other.
- Version: v1 (same fields in v1beta3)

### `CloudAiDocumentaiLabHifiaToolsValidationValidatorInputValidationRuleField`

- Version: v1 (same fields in v1beta3)

### `CloudAiDocumentaiLabHifiaToolsValidationValidatorInputValidationRuleFieldOccurrences`

- Version: v1 (same fields in v1beta3)

### `CloudAiDocumentaiLabHifiaToolsValidationValidatorInputValidationRuleFieldRegex`

- Version: v1 (same fields in v1beta3)

### `CloudAiDocumentaiLabHifiaToolsValidationValidatorInputValidationRuleFormValidation`

- Version: v1 (same fields in v1beta3)

### `CloudAiDocumentaiLabHifiaToolsValidationValidatorInputValidationRuleFormValidationOperation`

- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3AutoLabelDocumentsMetadata`

- Metadata of the auto-labeling documents operation.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3AutoLabelDocumentsMetadataIndividualAutoLabelStatus`

- The status of individual documents in the auto-labeling process.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3AutoLabelDocumentsResponse`

- The response proto of AutoLabelDocuments method.
- Version: v1 (same fields in v1beta3)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDocumentaiUiv1beta3BatchDeleteDocumentsMetadata`

- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3BatchDeleteDocumentsMetadataIndividualBatchDeleteStatus`

- The status of each individual document in the batch delete process.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3BatchDeleteDocumentsResponse`

- Response of the delete documents operation.
- Version: v1 (same fields in v1beta3)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDocumentaiUiv1beta3BatchMoveDocumentsMetadata`

- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3BatchMoveDocumentsMetadataIndividualBatchMoveStatus`

- The status of each individual document in the batch move process.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3BatchMoveDocumentsResponse`

- Response of the batch move documents operation.
- Version: v1 (same fields in v1beta3)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDocumentaiUiv1beta3BatchUpdateDocumentsMetadata`

- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3BatchUpdateDocumentsMetadataIndividualBatchUpdateStatus`

- The status of each individual document in the batch update process.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3BatchUpdateDocumentsResponse`

- Response of the batch update documents operation.
- Version: v1 (same fields in v1beta3)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDocumentaiUiv1beta3CommonOperationMetadata`

- The common metadata for long running operations.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3CreateLabelerPoolOperationMetadata`

- The long-running operation metadata for the CreateLabelerPool method.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3DeleteLabelerPoolOperationMetadata`

- The long-running operation metadata for DeleteLabelerPool.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3DeleteProcessorMetadata`

- The long-running operation metadata for the DeleteProcessor method.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3DeleteProcessorVersionMetadata`

- The long-running operation metadata for the DeleteProcessorVersion method.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3DeployProcessorVersionMetadata`

- The long-running operation metadata for the DeployProcessorVersion method.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3DeployProcessorVersionResponse`

- Response message for the DeployProcessorVersion method.
- Version: v1 (same fields in v1beta3)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDocumentaiUiv1beta3DisableProcessorMetadata`

- The long-running operation metadata for the DisableProcessor method.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3DisableProcessorResponse`

- Response message for the DisableProcessor method. Intentionally empty proto for adding fields in future.
- Version: v1 (same fields in v1beta3)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDocumentaiUiv1beta3DocumentId`

- Document Identifier.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3DocumentIdGCSManagedDocumentId`

- Identifies a document uniquely within the scope of a dataset in the user-managed Cloud Storage option.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3DocumentIdUnmanagedDocumentId`

- Identifies a document uniquely within the scope of a dataset in unmanaged option.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3DocumentSchema`

- The schema defines the output of the processed document by a processor.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3DocumentSchemaEntityType`

- EntityType is the wrapper of a label of the corresponding model with detailed attributes and limitations for entity-based processors. Multiple types can also compose a dependency tree to represent nested types.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3DocumentSchemaEntityTypeEnumValues`

- Defines the a list of enum values.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3DocumentSchemaEntityTypeProperty`

- Defines properties that can be part of the entity type.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3DocumentSchemaMetadata`

- Metadata for global schema behavior.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3EnableProcessorMetadata`

- The long-running operation metadata for the EnableProcessor method.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3EnableProcessorResponse`

- Response message for the EnableProcessor method. Intentionally empty proto for adding fields in future.
- Version: v1 (same fields in v1beta3)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDocumentaiUiv1beta3EntityTypeMetadata`

- Metadata about an entity type.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3EvaluateProcessorVersionMetadata`

- Metadata of the EvaluateProcessorVersion method.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3EvaluateProcessorVersionResponse`

- Response of the EvaluateProcessorVersion method.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3EvaluationMetrics`

- Evaluation metrics, either in aggregate or about a specific entity.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3EvaluationReference`

- Gives a short summary of an evaluation, and links to the evaluation itself.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3ExportDocumentsMetadata`

- Metadata of the batch export documents operation.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3ExportDocumentsMetadataIndividualExportStatus`

- The status of each individual document in the export process.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3ExportDocumentsMetadataSplitExportStat`

- The statistic representing a dataset split type for this export.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3ExportDocumentsResponse`

- The response proto of ExportDocuments method.
- Version: v1 (same fields in v1beta3)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDocumentaiUiv1beta3ExportProcessorVersionMetadata`

- Metadata message associated with the ExportProcessorVersion operation.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3ExportProcessorVersionResponse`

- Response message associated with the ExportProcessorVersion operation.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3FieldExtractionMetadata`

- Metadata for how this field value is extracted.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3FieldExtractionMetadataEntityQuery`

- Message for entity query.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3FieldTierMetadata`

- Metadata for the field tier of a property.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3GroundingSettings`

- Settings for grounding extractions.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3HumanReviewLabelingMetadata`

- Metadata for human review labeling config.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3HumanReviewValidationMetadata`

- Metadata for Human Review config.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3ImportDocumentsMetadata`

- Metadata of the import document operation.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3ImportDocumentsMetadataImportConfigValidationResult`

- The validation status of each import config. Status is set to an error if there are no documents to import in the `import_config`, or `OK` if the operation will try to proceed with at least one document.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3ImportDocumentsMetadataIndividualImportStatus`

- The status of each individual document in the import process.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3ImportDocumentsResponse`

- Response of the import document operation.
- Version: v1 (same fields in v1beta3)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDocumentaiUiv1beta3ImportProcessorVersionMetadata`

- The long-running operation metadata for the ImportProcessorVersion method.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3ImportProcessorVersionResponse`

- The response message for the ImportProcessorVersion method.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3Processor`

- The first-class citizen for Document AI. Each processor defines how to extract structural information from a document.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3ProcessorVersion`

- A processor version is an implementation of a processor. Each processor can have multiple versions, pretrained by Google internally or uptrained by the customer. A processor can only have one default version at a time. Its document-processing behavior is defined by that version.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3ProcessorVersionAlias`

- Contains the alias and the aliased resource name of processor version.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3ProcessorVersionDeprecationInfo`

- Information about the upcoming deprecation of this processor version.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3ProcessorVersionGenAiModelInfo`

- Information about Generative AI model-based processor versions.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3ProcessorVersionGenAiModelInfoCustomGenAiModelInfo`

- Information for a custom Generative AI model created by the user. These are created with `Create New Version` in either the `Call foundation model` or `Fine tuning` tabs.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3ProcessorVersionGenAiModelInfoFoundationGenAiModelInfo`

- Information for a pretrained Google-managed foundation model.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3PropertyMetadata`

- Metadata about a property.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3ResyncDatasetMetadata`

- The metadata proto of `ResyncDataset` method.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3ResyncDatasetMetadataDatasetResyncStatus`

- Resync status against inconsistency types on the dataset level.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3ResyncDatasetMetadataIndividualDocumentResyncStatus`

- Resync status for each document per inconsistency type.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3ResyncDatasetResponse`

- The response proto of ResyncDataset method.
- Version: v1 (same fields in v1beta3)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDocumentaiUiv1beta3RevisionRef`

- The revision reference specifies which revision on the document to read.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3SampleDocumentsMetadata`

- Metadata of the sample documents operation.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3SampleDocumentsResponse`

- Response of the sample documents operation.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3SampleDocumentsResponseSelectedDocument`

- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3Schema`

- The schema defines the output of the processed document by a processor.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3SchemaEditabilityMetadata`

- Metadata that specifies whether a label is editable and reasons why. These fields are read-only. Changing these fields has no impact on the backend.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3SchemaEntityType`

- EntityType is the wrapper of a label of the corresponding model with detailed attributes and limitations for entity-based processors. Multiple types can also compose a dependency tree to represent nested types.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3SchemaInferenceMetadata`

- Metadata for schema inference. Only used on dataset.schema for schema inference, can be safely ignored elsewhere.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3SetDefaultProcessorVersionMetadata`

- The long-running operation metadata for the SetDefaultProcessorVersion method.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3SetDefaultProcessorVersionResponse`

- Response message for the SetDefaultProcessorVersion method.
- Version: v1 (same fields in v1beta3)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDocumentaiUiv1beta3SummaryOptions`

- Metadata for document summarization.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3TrainProcessorVersionMetadata`

- The metadata that represents a processor version being created.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3TrainProcessorVersionMetadataDatasetValidation`

- The dataset validation information. This includes any and all errors with documents and the dataset.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3TrainProcessorVersionResponse`

- The response for TrainProcessorVersion.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3UndeployProcessorVersionMetadata`

- The long-running operation metadata for the UndeployProcessorVersion method.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3UndeployProcessorVersionResponse`

- Response message for the UndeployProcessorVersion method.
- Version: v1 (same fields in v1beta3)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDocumentaiUiv1beta3UpdateDatasetOperationMetadata`

- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3UpdateHumanReviewConfigMetadata`

- The long-running operation metadata for updating the human review configuration.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3UpdateLabelerPoolOperationMetadata`

- The long-running operation metadata for UpdateLabelerPool.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiUiv1beta3UpdateProcessorVersionMetadata`

- The long-running operation metadata for the UpdateProcessorVersion method.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiV1Barcode`

- Encodes the detailed information of a barcode.
- Version: v1

### `GoogleCloudDocumentaiV1BatchDocumentsInputConfig`

- The common config to specify a set of documents used as input.
- Version: v1

### `GoogleCloudDocumentaiV1BatchProcessMetadata`

- The long-running operation metadata for BatchProcessDocuments.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiV1BatchProcessMetadataIndividualProcessStatus`

- The status of a each individual document in the batch process.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiV1BatchProcessRequest`

- Request message for BatchProcessDocuments.
- Version: v1

### `GoogleCloudDocumentaiV1BatchProcessResponse`

- Response message for BatchProcessDocuments.
- Version: v1 (same fields in v1beta3)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDocumentaiV1BoundingPoly`

- A bounding polygon for the detected image annotation.
- Version: v1

### `GoogleCloudDocumentaiV1CommonOperationMetadata`

- The common metadata for long running operations.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiV1DeleteProcessorMetadata`

- The long-running operation metadata for the DeleteProcessor method.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiV1DeleteProcessorVersionMetadata`

- The long-running operation metadata for the DeleteProcessorVersion method.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiV1DeployProcessorVersionMetadata`

- The long-running operation metadata for the DeployProcessorVersion method.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiV1DeployProcessorVersionRequest`

- Request message for the DeployProcessorVersion method.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDocumentaiV1DeployProcessorVersionResponse`

- Response message for the DeployProcessorVersion method.
- Version: v1 (same fields in v1beta3)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDocumentaiV1DisableProcessorMetadata`

- The long-running operation metadata for the DisableProcessor method.
- Version: v1 (same fields in v1beta3)

### `GoogleCloudDocumentaiV1DisableProcessorRequest`

- Request message for the DisableProcessor method.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDocumentaiV1DisableProcessorResponse`

- Response message for the DisableProcessor method. Intentionally empty proto for adding fields in future.
- Version: v1 (same fields in v1beta3)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDocumentaiV1Document`

- Document represents the canonical document resource in Document AI. It is an interchange format that provides insights into documents and allows for collaboration between users and Document AI to iterate and optimize for quality.
- Version: v1

### `GoogleCloudDocumentaiV1DocumentAnnotations`

- Represents the annotation of a block or a chunk.
- Version: v1

### `GoogleCloudDocumentaiV1DocumentBlobAsset`

- Represents a blob asset. It's used to store the content of the inline blob in this document, for example, image bytes, such that it can be referenced by other fields in the document via asset ID.
- Version: v1

### `GoogleCloudDocumentaiV1DocumentChunkedDocument`

- Represents the chunks that the document is divided into.
- Version: v1

### `GoogleCloudDocumentaiV1DocumentChunkedDocumentChunk`

- Represents a chunk.
- Version: v1

### `GoogleCloudDocumentaiV1DocumentChunkedDocumentChunkChunkField`

- The chunk field in the chunk. A chunk field could be one of the various types (for example, image, table) supported.
- Version: v1

### `GoogleCloudDocumentaiV1DocumentChunkedDocumentChunkChunkPageFooter`

- Represents the page footer associated with the chunk.
- Version: v1

### `GoogleCloudDocumentaiV1DocumentChunkedDocumentChunkChunkPageHeader`

- Represents the page header associated with the chunk.
- Version: v1

### `GoogleCloudDocumentaiV1DocumentChunkedDocumentChunkChunkPageSpan`

- Represents where the chunk starts and ends in the document.
- Version: v1

### `GoogleCloudDocumentaiV1DocumentChunkedDocumentChunkImageChunkField`

- The image chunk field in the chunk.
- Version: v1

### `GoogleCloudDocumentaiV1DocumentChunkedDocumentChunkTableChunkField`

- The table chunk field in the chunk.
- Version: v1

### `GoogleCloudDocumentaiV1DocumentDocumentLayout`

- Represents the parsed layout of a document as a collection of blocks that the document is divided into.
- Version: v1

### `GoogleCloudDocumentaiV1DocumentDocumentLayoutDocumentLayoutBlock`

- Represents a block. A block could be one of the various types (text, table, list) supported.
- Version: v1

### `GoogleCloudDocumentaiV1DocumentDocumentLayoutDocumentLayoutBlockLayoutImageBlock`

- Represents an image type block.
- Version: v1

### `GoogleCloudDocumentaiV1DocumentDocumentLayoutDocumentLayoutBlockLayoutListBlock`

- Represents a list type block.
- Version: v1

### `GoogleCloudDocumentaiV1DocumentDocumentLayoutDocumentLayoutBlockLayoutListEntry`

- Represents an entry in the list.
- Version: v1

### `GoogleCloudDocumentaiV1DocumentDocumentLayoutDocumentLayoutBlockLayoutPageSpan`

- Represents where the block starts and ends in the document.
- Version: v1

### `GoogleCloudDocumentaiV1DocumentDocumentLayoutDocumentLayoutBlockLayoutTableBlock`

- Represents a table type block.
- Version: v1

### `GoogleCloudDocumentaiV1DocumentDocumentLayoutDocumentLayoutBlockLayoutTableCell`

- Represents a cell in a table row.
- Version: v1

### `GoogleCloudDocumentaiV1DocumentDocumentLayoutDocumentLayoutBlockLayoutTableRow`

- Represents a row in a table.
- Version: v1

### `GoogleCloudDocumentaiV1DocumentDocumentLayoutDocumentLayoutBlockLayoutTextBlock`

- Represents a text type block.
- Version: v1

### `GoogleCloudDocumentaiV1DocumentEntitiesRevision`

- Entity revision.
- Version: v1

### `GoogleCloudDocumentaiV1DocumentEntity`

- An entity that could be a phrase in the text or a property that belongs to the document. It is a known entity type, such as a person, an organization, or location.
- Version: v1

### `GoogleCloudDocumentaiV1DocumentEntityNormalizedValue`

- Parsed and normalized entity value.
- Version: v1

### `GoogleCloudDocumentaiV1DocumentEntityRelation`

- Relationship between Entities.
- Version: v1

### `GoogleCloudDocumentaiV1DocumentEntityValidationOutput`

- The output of the validation given the document and the validation rules.
- Version: v1

### `GoogleCloudDocumentaiV1DocumentEntityValidationOutputValidationResult`

- Validation result for a single validation rule.
- Version: v1

### `GoogleCloudDocumentaiV1DocumentOutputConfig`

- Config that controls the output of documents. All documents will be written as a JSON file.
- Version: v1

### `GoogleCloudDocumentaiV1DocumentOutputConfigGcsOutputConfig`

- The configuration used when outputting documents.
- Version: v1

### `GoogleCloudDocumentaiV1DocumentOutputConfigGcsOutputConfigShardingConfig`

- The sharding config for the output document.
- Version: v1

### `GoogleCloudDocumentaiV1DocumentPage`

- A page in a Document.
- Version: v1

### `GoogleCloudDocumentaiV1DocumentPageAnchor`

- Referencing the visual context of the entity in the Document.pages. Page anchors can be cross-page, consist of multiple bounding polygons and optionally reference specific layout element types.
- Version: v1

### `GoogleCloudDocumentaiV1DocumentPageAnchorPageRef`

- Represents a weak reference to a page element within a document.
- Version: v1

### `GoogleCloudDocumentaiV1DocumentPageBlock`

- A block has a set of lines (collected into paragraphs) that have a common line-spacing and orientation.
- Version: v1

### `GoogleCloudDocumentaiV1DocumentPageDetectedBarcode`

- A detected barcode.
- Version: v1

### `GoogleCloudDocumentaiV1DocumentPageDetectedLanguage`

- Detected language for a structural component.
- Version: v1

### `GoogleCloudDocumentaiV1DocumentPageDimension`

- Dimension for the page.
- Version: v1

### `GoogleCloudDocumentaiV1DocumentPageFormField`

- A form field detected on the page.
- Version: v1

### `GoogleCloudDocumentaiV1DocumentPageImage`

- Rendered image contents for this page.
- Version: v1

### `GoogleCloudDocumentaiV1DocumentPageImageQualityScores`

- Image quality scores for the page image.
- Version: v1

### `GoogleCloudDocumentaiV1DocumentPageImageQualityScoresDetectedDefect`

- Image Quality Defects
- Version: v1

### `GoogleCloudDocumentaiV1DocumentPageLayout`

- Visual element describing a layout unit on a page.
- Version: v1

### `GoogleCloudDocumentaiV1DocumentPageLine`

- A collection of tokens that a human would perceive as a line. Does not cross column boundaries, can be horizontal, vertical, etc.
- Version: v1

### Shape of `CloudAiDocumentaiLabHifiaToolsValidationValidatorInput`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "validationRules": "array<CloudAiDocumentaiLabHifiaToolsValidationValidatorInputValidationRule>"
}
```

### Example `CloudAiDocumentaiLabHifiaToolsValidationValidatorInput` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "validationRules": []
}
```

## Options / Props

### `CloudAiDocumentaiLabHifiaToolsValidationValidatorInput` fields

| Field | Type | Description |
|---|---|---|
| `validationRules` | `array<CloudAiDocumentaiLabHifiaToolsValidationValidatorInputValidationRule>` | — |

### `CloudAiDocumentaiLabHifiaToolsValidationValidatorInputValidationRule` fields

| Field | Type | Description |
|---|---|---|
| `childAlignmentRule` | CloudAiDocumentaiLabHifiaToolsValidationValidatorInputValidationRuleChildAlignmentRule | — |
| `description` | string | Description of the validation rule. This has no use but for documentation. |
| `entityAlignmentRule` | CloudAiDocumentaiLabHifiaToolsValidationValidatorInputValidationRuleEntityAlignmentRule | — |
| `fieldOccurrences` | CloudAiDocumentaiLabHifiaToolsValidationValidatorInputValidationRuleFieldOccurrences | — |
| `fieldRegex` | CloudAiDocumentaiLabHifiaToolsValidationValidatorInputValidationRuleFieldRegex | — |
| `formValidation` | CloudAiDocumentaiLabHifiaToolsValidationValidatorInputValidationRuleFormValidation | — |
| `name` | string | Name of the validation rule. |
| `ruleId` | string | Unique identifier of the rule. Optional. |

### `CloudAiDocumentaiLabHifiaToolsValidationValidatorInputValidationRuleAlignmentRule` fields

| Field | Type | Description |
|---|---|---|
| `alignmentType` | string enum | — Values: `ALIGNMENT_TYPE_UNSPECIFIED`, `ALIGNMENT_TYPE_HORIZONTAL`, `ALIGNMENT_TYPE_VERTICAL`. |
| `tolerance` | number (float) | The tolerance to use when comparing coordinates. |

### `CloudAiDocumentaiLabHifiaToolsValidationValidatorInputValidationRuleChildAlignmentRule` fields

| Field | Type | Description |
|---|---|---|
| `alignmentRule` | CloudAiDocumentaiLabHifiaToolsValidationValidatorInputValidationRuleAlignmentRule | The alignment rule to apply to the child fields. |
| `childFields` | `array<CloudAiDocumentaiLabHifiaToolsValidationValidatorInputValidationRuleField>` | The child fields to be aligned within the parent field. |
| `parentField` | CloudAiDocumentaiLabHifiaToolsValidationValidatorInputValidationRuleField | The full path of the parent field. |

### `CloudAiDocumentaiLabHifiaToolsValidationValidatorInputValidationRuleConstant` fields

| Field | Type | Description |
|---|---|---|
| `floatValue` | number (float) | — |

### `CloudAiDocumentaiLabHifiaToolsValidationValidatorInputValidationRuleEntityAlignmentRule` fields

| Field | Type | Description |
|---|---|---|
| `alignmentRule` | CloudAiDocumentaiLabHifiaToolsValidationValidatorInputValidationRuleAlignmentRule | The alignment rule to apply to the fields. |
| `fields` | `array<CloudAiDocumentaiLabHifiaToolsValidationValidatorInputValidationRuleField>` | The fields to be aligned. |

### `CloudAiDocumentaiLabHifiaToolsValidationValidatorInputValidationRuleField` fields

| Field | Type | Description |
|---|---|---|
| `defaultValue` | CloudAiDocumentaiLabHifiaToolsValidationValidatorInputValidationRuleConstant | Default value to use if the field is not present. If the field is missing and the default value is not set, the validation run as if the field is not present in the validation logic. |
| `fieldName` | string | The field name to validate. This can be a simple field name or a nested field one using the ':' (meant as an aggregator) or '\*' (meant as foreach) operators. |

### `CloudAiDocumentaiLabHifiaToolsValidationValidatorInputValidationRuleFieldOccurrences` fields

| Field | Type | Description |
|---|---|---|
| `field` | CloudAiDocumentaiLabHifiaToolsValidationValidatorInputValidationRuleField | — |
| `maxOccurrences` | integer (uint32) | — |
| `minOccurrences` | integer (uint32) | Min and max occurrences of the field. If not set, there is limit set. The defined interval is a closed-closed interval, i.e. \[min, max\]. |

### `CloudAiDocumentaiLabHifiaToolsValidationValidatorInputValidationRuleFieldRegex` fields

| Field | Type | Description |
|---|---|---|
| `field` | CloudAiDocumentaiLabHifiaToolsValidationValidatorInputValidationRuleField | — |
| `pattern` | string | Python regex to validate the field values. |

### `CloudAiDocumentaiLabHifiaToolsValidationValidatorInputValidationRuleFormValidation` fields

| Field | Type | Description |
|---|---|---|
| `leftOperand` | CloudAiDocumentaiLabHifiaToolsValidationValidatorInputValidationRuleFormValidationOperation | — |
| `rightOperand` | CloudAiDocumentaiLabHifiaToolsValidationValidatorInputValidationRuleFormValidationOperation | — |
| `validationOperator` | string enum | The relational operator to be applied to the operands. Values: `OPERATION_TYPE_UNSPECIFIED`, `OPERATION_TYPE_EQ`, `OPERATION_TYPE_NE`, `OPERATION_TYPE_LT`, `OPERATION_TYPE_LE`, `OPERATION_TYPE_GT`, `OPERATION_TYPE_GE`. |

### `CloudAiDocumentaiLabHifiaToolsValidationValidatorInputValidationRuleFormValidationOperation` fields

| Field | Type | Description |
|---|---|---|
| `constants` | `array<CloudAiDocumentaiLabHifiaToolsValidationValidatorInputValidationRuleConstant>` | A list of constants to be used as operands. |
| `fields` | `array<CloudAiDocumentaiLabHifiaToolsValidationValidatorInputValidationRuleField>` | A list of fields to be used as operands. |
| `operationType` | string enum | The operation type to be applied to all the operands. Values: `OPERATION_TYPE_UNSPECIFIED`, `OPERATION_TYPE_SUM`, `OPERATION_TYPE_SUB`, `OPERATION_TYPE_MUL`, `OPERATION_TYPE_DIV`, `OPERATION_TYPE_MAX`, `OPERATION_TYPE_MIN`, `OPERATION_TYPE_ABS`, `OPERATION_TYPE_UNIQUE`, `OPERATION_TYPE_COUNT`. |
| `operations` | `array<CloudAiDocumentaiLabHifiaToolsValidationValidatorInputValidationRuleFormValidationOperation>` | A list of recursive operations to be used as operands. |

### `GoogleCloudDocumentaiUiv1beta3AutoLabelDocumentsMetadata` fields

| Field | Type | Description |
|---|---|---|
| `commonMetadata` | GoogleCloudDocumentaiUiv1beta3CommonOperationMetadata | The basic metadata of the long-running operation. |
| `individualAutoLabelStatuses` | `array<GoogleCloudDocumentaiUiv1beta3AutoLabelDocumentsMetadataIndividualAutoLabelStatus>` | The list of individual auto-labeling statuses of the dataset documents. |
| `totalDocumentCount` | integer (int32) | Total number of the auto-labeling documents. |

### `GoogleCloudDocumentaiUiv1beta3AutoLabelDocumentsMetadataIndividualAutoLabelStatus` fields

| Field | Type | Description |
|---|---|---|
| `documentId` | GoogleCloudDocumentaiUiv1beta3DocumentId | The document ID of the auto-labeled document. This will replace the gcs_uri. |
| `status` | GoogleRpcStatus | The status of the document auto-labeling. |

### `GoogleCloudDocumentaiUiv1beta3BatchDeleteDocumentsMetadata` fields

| Field | Type | Description |
|---|---|---|
| `commonMetadata` | GoogleCloudDocumentaiUiv1beta3CommonOperationMetadata | The basic metadata of the long-running operation. |
| `errorDocumentCount` | integer (int32) | Total number of documents that failed to be deleted in storage. |
| `individualBatchDeleteStatuses` | `array<GoogleCloudDocumentaiUiv1beta3BatchDeleteDocumentsMetadataIndividualBatchDeleteStatus>` | The list of response details of each document. |
| `totalDocumentCount` | integer (int32) | Total number of documents deleting from dataset. |

### `GoogleCloudDocumentaiUiv1beta3BatchDeleteDocumentsMetadataIndividualBatchDeleteStatus` fields

| Field | Type | Description |
|---|---|---|
| `documentId` | GoogleCloudDocumentaiUiv1beta3DocumentId | The document ID of the document. |
| `status` | GoogleRpcStatus | The status of deleting the document in storage. |

### `GoogleCloudDocumentaiUiv1beta3BatchMoveDocumentsMetadata` fields

| Field | Type | Description |
|---|---|---|
| `commonMetadata` | GoogleCloudDocumentaiUiv1beta3CommonOperationMetadata | The basic metadata of the long-running operation. |
| `destDatasetType` | string enum | The destination dataset split type. Deprecated (`deprecated: true` in the Discovery document; see Notes). Values: `DATASET_SPLIT_TYPE_UNSPECIFIED`, `DATASET_SPLIT_TRAIN`, `DATASET_SPLIT_TEST`, `DATASET_SPLIT_UNASSIGNED`. |
| `destSplitType` | string enum | The destination dataset split type. Values: `DATASET_SPLIT_TYPE_UNSPECIFIED`, `DATASET_SPLIT_TRAIN`, `DATASET_SPLIT_TEST`, `DATASET_SPLIT_UNASSIGNED`. |
| `individualBatchMoveStatuses` | `array<GoogleCloudDocumentaiUiv1beta3BatchMoveDocumentsMetadataIndividualBatchMoveStatus>` | The list of response details of each document. |

### `GoogleCloudDocumentaiUiv1beta3BatchMoveDocumentsMetadataIndividualBatchMoveStatus` fields

| Field | Type | Description |
|---|---|---|
| `documentId` | GoogleCloudDocumentaiUiv1beta3DocumentId | The document ID of the document. |
| `status` | GoogleRpcStatus | The status of moving the document. |

### `GoogleCloudDocumentaiUiv1beta3BatchUpdateDocumentsMetadata` fields

| Field | Type | Description |
|---|---|---|
| `commonMetadata` | GoogleCloudDocumentaiUiv1beta3CommonOperationMetadata | The basic metadata of the long-running operation. |
| `individualBatchUpdateStatuses` | `array<GoogleCloudDocumentaiUiv1beta3BatchUpdateDocumentsMetadataIndividualBatchUpdateStatus>` | The list of response details of each document. |

### `GoogleCloudDocumentaiUiv1beta3BatchUpdateDocumentsMetadataIndividualBatchUpdateStatus` fields

| Field | Type | Description |
|---|---|---|
| `documentId` | GoogleCloudDocumentaiUiv1beta3DocumentId | The document ID of the document. |
| `status` | GoogleRpcStatus | The status of updating the document in storage. |

### `GoogleCloudDocumentaiUiv1beta3CommonOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | The creation time of the operation. |
| `resource` | string | A related resource to this operation. |
| `state` | string enum | The state of the operation. Values: `STATE_UNSPECIFIED`, `RUNNING`, `CANCELLING`, `SUCCEEDED`, `FAILED`, `CANCELLED`. |
| `stateMessage` | string | A message providing more details about the current state of processing. |
| `updateTime` | string (google-datetime) | The last update time of the operation. |

### `GoogleCloudDocumentaiUiv1beta3CreateLabelerPoolOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `commonMetadata` | GoogleCloudDocumentaiUiv1beta3CommonOperationMetadata | The basic metadata of the long-running operation. |

### `GoogleCloudDocumentaiUiv1beta3DeleteLabelerPoolOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `commonMetadata` | GoogleCloudDocumentaiUiv1beta3CommonOperationMetadata | The basic metadata of the long-running operation. |

### `GoogleCloudDocumentaiUiv1beta3DeleteProcessorMetadata` fields

| Field | Type | Description |
|---|---|---|
| `commonMetadata` | GoogleCloudDocumentaiUiv1beta3CommonOperationMetadata | The basic metadata of the long-running operation. |

### `GoogleCloudDocumentaiUiv1beta3DeleteProcessorVersionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `commonMetadata` | GoogleCloudDocumentaiUiv1beta3CommonOperationMetadata | The basic metadata of the long-running operation. |

### `GoogleCloudDocumentaiUiv1beta3DeployProcessorVersionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `commonMetadata` | GoogleCloudDocumentaiUiv1beta3CommonOperationMetadata | The basic metadata of the long-running operation. |

### `GoogleCloudDocumentaiUiv1beta3DisableProcessorMetadata` fields

| Field | Type | Description |
|---|---|---|
| `commonMetadata` | GoogleCloudDocumentaiUiv1beta3CommonOperationMetadata | The basic metadata of the long-running operation. |

### `GoogleCloudDocumentaiUiv1beta3DocumentId` fields

| Field | Type | Description |
|---|---|---|
| `gcsManagedDocId` | GoogleCloudDocumentaiUiv1beta3DocumentIdGCSManagedDocumentId | A document ID within user-managed Cloud Storage. |
| `revisionRef` | GoogleCloudDocumentaiUiv1beta3RevisionRef | Points to a specific revision of the document if set. |
| `unmanagedDocId` | GoogleCloudDocumentaiUiv1beta3DocumentIdUnmanagedDocumentId | A document ID within unmanaged dataset. |

### `GoogleCloudDocumentaiUiv1beta3DocumentIdGCSManagedDocumentId` fields

| Field | Type | Description |
|---|---|---|
| `cwDocId` | string | ID of the document (indexed) managed by Content Warehouse. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `gcsUri` | string | Required. The Cloud Storage URI where the actual document is stored. |

### `GoogleCloudDocumentaiUiv1beta3DocumentIdUnmanagedDocumentId` fields

| Field | Type | Description |
|---|---|---|
| `docId` | string | Required. The ID of the document. |

### `GoogleCloudDocumentaiUiv1beta3DocumentSchema` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Description of the schema. |
| `displayName` | string | Display name to show users. |
| `documentPrompt` | string | Optional. Document-level prompt provided by the user. This custom text is injected into the AI model's prompt to provide extra, document-wide guidance for processing. |
| `entityTypes` | `array<GoogleCloudDocumentaiUiv1beta3DocumentSchemaEntityType>` | Entity types of the schema. |
| `metadata` | GoogleCloudDocumentaiUiv1beta3DocumentSchemaMetadata | Metadata of the schema. |

### `GoogleCloudDocumentaiUiv1beta3DocumentSchemaEntityType` fields

| Field | Type | Description |
|---|---|---|
| `baseTypes` | `array<string>` | The entity type that this type is derived from. For now, one and only one should be set. |
| `description` | string | The description of the entity type. Could be used to provide more information about the entity type for model calls. |
| `displayName` | string | User defined name for the type. |
| `entityTypeMetadata` | GoogleCloudDocumentaiUiv1beta3EntityTypeMetadata | Metadata for the entity type. |
| `enumValues` | GoogleCloudDocumentaiUiv1beta3DocumentSchemaEntityTypeEnumValues | If specified, lists all the possible values for this entity. This should not be more than a handful of values. If the number of values is >10 or could change frequently, use the `EntityType.value_ontology` field and specify a list of all possible values in a value ontology file. |
| `name` | string | Name of the type. It must be unique within the schema file and cannot be a "Common Type". The following naming conventions are used: - Use `snake_casing`. - Name matching is case-sensitive. - Maximum 64 characters. - Must start with a letter. - Allowed characters: ASCII letters `[a-z0-9_-]`. (For backward compatibility, internal infrastructure and tooling can handle any ASCII character.) - The `/` is sometimes used to denote a property of a type. For example, `line_item/amount`. This convention is deprecated, but will still be honored for backward compatibility. |
| `properties` | `array<GoogleCloudDocumentaiUiv1beta3DocumentSchemaEntityTypeProperty>` | Description the nested structure, or composition of an entity. |

### `GoogleCloudDocumentaiUiv1beta3DocumentSchemaEntityTypeEnumValues` fields

| Field | Type | Description |
|---|---|---|
| `values` | `array<string>` | The individual values that this enum values type can include. |

### `GoogleCloudDocumentaiUiv1beta3DocumentSchemaEntityTypeProperty` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | The description of the property. Could be used to provide more information about the property for model calls. |
| `displayName` | string | User defined name for the property. |
| `method` | string enum | Specifies how the entity's value is obtained. Values: `METHOD_UNSPECIFIED`, `EXTRACT`, `DERIVE`, `RELAXED_EXTRACT`. `METHOD_UNSPECIFIED` defaults to `EXTRACT`. |
| `name` | string | The name of the property. Follows the same guidelines as the EntityType name. |
| `occurrenceType` | string enum | Occurrence type limits the number of instances an entity type appears in the document. Values: `OCCURRENCE_TYPE_UNSPECIFIED`, `OPTIONAL_ONCE`, `OPTIONAL_MULTIPLE`, `REQUIRED_ONCE`, `REQUIRED_MULTIPLE`. |
| `propertyMetadata` | GoogleCloudDocumentaiUiv1beta3PropertyMetadata | Any additional metadata about the property can be added here. |
| `valueType` | string | A reference to the value type of the property. This type is subject to the same conventions as the `Entity.base_types` field. |

### `GoogleCloudDocumentaiUiv1beta3DocumentSchemaMetadata` fields

| Field | Type | Description |
|---|---|---|
| `documentAllowMultipleLabels` | boolean | If true, on a given page, there can be multiple `document` annotations covering it. |
| `documentSplitter` | boolean | If true, a `document` entity type can be applied to subdocument (splitting). Otherwise, it can only be applied to the entire document (classification). |
| `prefixedNamingOnProperties` | boolean | If set, all the nested entities must be prefixed with the parents. |
| `skipNamingValidation` | boolean | If set, this will skip the naming format validation in the schema. So the string values in `DocumentSchema.EntityType.name` and `DocumentSchema.EntityType.Property.name` will not be checked. |

### `GoogleCloudDocumentaiUiv1beta3EnableProcessorMetadata` fields

| Field | Type | Description |
|---|---|---|
| `commonMetadata` | GoogleCloudDocumentaiUiv1beta3CommonOperationMetadata | The basic metadata of the long-running operation. |

### `GoogleCloudDocumentaiUiv1beta3EntityTypeMetadata` fields

| Field | Type | Description |
|---|---|---|
| `fieldTierMetadata` | GoogleCloudDocumentaiUiv1beta3FieldTierMetadata | Field tier metadata on the property |
| `humanReviewLabelingMetadata` | GoogleCloudDocumentaiUiv1beta3HumanReviewLabelingMetadata | Human review labeling config on the entity. |
| `humanReviewMetadata` | GoogleCloudDocumentaiUiv1beta3HumanReviewValidationMetadata | Human review config on the entity. |
| `inactive` | boolean | Whether the entity type should be considered inactive. |
| `schemaEditabilityMetadata` | GoogleCloudDocumentaiUiv1beta3SchemaEditabilityMetadata | Schema editability metadata on the entity. |
| `schemaInferenceMetadata` | GoogleCloudDocumentaiUiv1beta3SchemaInferenceMetadata | Schema inference metadata on the entity. |

### `GoogleCloudDocumentaiUiv1beta3EvaluateProcessorVersionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `commonMetadata` | GoogleCloudDocumentaiUiv1beta3CommonOperationMetadata | The basic metadata of the long-running operation. |

### `GoogleCloudDocumentaiUiv1beta3EvaluateProcessorVersionResponse` fields

| Field | Type | Description |
|---|---|---|
| `evaluation` | string | The resource name of the created evaluation. |

### `GoogleCloudDocumentaiUiv1beta3EvaluationMetrics` fields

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

### `GoogleCloudDocumentaiUiv1beta3EvaluationReference` fields

| Field | Type | Description |
|---|---|---|
| `aggregateMetrics` | GoogleCloudDocumentaiUiv1beta3EvaluationMetrics | An aggregate of the statistics for the evaluation with fuzzy matching on. |
| `aggregateMetricsExact` | GoogleCloudDocumentaiUiv1beta3EvaluationMetrics | An aggregate of the statistics for the evaluation with fuzzy matching off. |
| `evaluation` | string | The resource name of the evaluation. |
| `operation` | string | The resource name of the Long Running Operation for the evaluation. |

### `GoogleCloudDocumentaiUiv1beta3ExportDocumentsMetadata` fields

| Field | Type | Description |
|---|---|---|
| `commonMetadata` | GoogleCloudDocumentaiUiv1beta3CommonOperationMetadata | The basic metadata of the long-running operation. |
| `individualExportStatuses` | `array<GoogleCloudDocumentaiUiv1beta3ExportDocumentsMetadataIndividualExportStatus>` | The list of response details of each document. |
| `splitExportStats` | `array<GoogleCloudDocumentaiUiv1beta3ExportDocumentsMetadataSplitExportStat>` | The list of statistics for each dataset split type. |

### `GoogleCloudDocumentaiUiv1beta3ExportDocumentsMetadataIndividualExportStatus` fields

| Field | Type | Description |
|---|---|---|
| `documentId` | GoogleCloudDocumentaiUiv1beta3DocumentId | The path to source docproto of the document. |
| `outputGcsDestination` | string | The output_gcs_destination of the exported document if it was successful, otherwise empty. |
| `status` | GoogleRpcStatus | The status of the exporting of the document. |

### `GoogleCloudDocumentaiUiv1beta3ExportDocumentsMetadataSplitExportStat` fields

| Field | Type | Description |
|---|---|---|
| `splitType` | string enum | The dataset split type. Values: `DATASET_SPLIT_TYPE_UNSPECIFIED`, `DATASET_SPLIT_TRAIN`, `DATASET_SPLIT_TEST`, `DATASET_SPLIT_UNASSIGNED`. |
| `totalDocumentCount` | integer (int32) | Total number of documents with the given dataset split type to be exported. |

### `GoogleCloudDocumentaiUiv1beta3ExportProcessorVersionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `commonMetadata` | GoogleCloudDocumentaiUiv1beta3CommonOperationMetadata | The common metadata about the operation. |

### `GoogleCloudDocumentaiUiv1beta3ExportProcessorVersionResponse` fields

| Field | Type | Description |
|---|---|---|
| `gcsUri` | string | The Cloud Storage URI containing the output artifacts. |

### `GoogleCloudDocumentaiUiv1beta3FieldExtractionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `entityQuery` | GoogleCloudDocumentaiUiv1beta3FieldExtractionMetadataEntityQuery | Entity query config. |
| `summaryOptions` | GoogleCloudDocumentaiUiv1beta3SummaryOptions | Summary options config. |

### `GoogleCloudDocumentaiUiv1beta3FieldExtractionMetadataEntityQuery` fields

| Field | Type | Description |
|---|---|---|
| `userEntityQuery` | string | The original entity query inputed by the user. |

### `GoogleCloudDocumentaiUiv1beta3FieldTierMetadata` fields

| Field | Type | Description |
|---|---|---|
| `tierLevel` | integer (int32) | Integer that indicates the tier of a property. e.g. Invoice has entities that are classified as tier 1 which is the most important, while tier 2 and tier 3 less so. This attribute can be used to filter schema attributes before running eval. e.g. compute F1 score for only tier 1 entities. If not present this attribute should be inferred as 1. |

### `GoogleCloudDocumentaiUiv1beta3GroundingSettings` fields

| Field | Type | Description |
|---|---|---|
| `groundingType` | string enum | The type of grounding to apply. Values: `GROUNDING_TYPE_UNSPECIFIED`, `HARD`, `OCR_RELAXED`, `NO_GROUNDING`. |

### `GoogleCloudDocumentaiUiv1beta3HumanReviewLabelingMetadata` fields

| Field | Type | Description |
|---|---|---|
| `enableNormalizationEditing` | boolean | Whether to enable normalization editing. |

### `GoogleCloudDocumentaiUiv1beta3HumanReviewValidationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `confidenceThreshold` | number (float) | The confidence threshold if human review validation is enabled. |
| `enableValidation` | boolean | Whether to enable human review validation. |

### `GoogleCloudDocumentaiUiv1beta3ImportDocumentsMetadata` fields

| Field | Type | Description |
|---|---|---|
| `commonMetadata` | GoogleCloudDocumentaiUiv1beta3CommonOperationMetadata | The basic metadata of the long-running operation. |
| `importConfigValidationResults` | `array<GoogleCloudDocumentaiUiv1beta3ImportDocumentsMetadataImportConfigValidationResult>` | Validation statuses of the batch documents import config. |
| `individualImportStatuses` | `array<GoogleCloudDocumentaiUiv1beta3ImportDocumentsMetadataIndividualImportStatus>` | The list of response details of each document. |
| `totalDocumentCount` | integer (int32) | Total number of the documents that are qualified for importing. |

### `GoogleCloudDocumentaiUiv1beta3ImportDocumentsMetadataImportConfigValidationResult` fields

| Field | Type | Description |
|---|---|---|
| `inputGcsSource` | string | The source Cloud Storage URI specified in the import config. |
| `status` | GoogleRpcStatus | The validation status of import config. |

### `GoogleCloudDocumentaiUiv1beta3ImportDocumentsMetadataIndividualImportStatus` fields

| Field | Type | Description |
|---|---|---|
| `inputGcsSource` | string | The source Cloud Storage URI of the document. |
| `outputDocumentId` | GoogleCloudDocumentaiUiv1beta3DocumentId | The document ID of imported document if it was successful, otherwise empty. |
| `outputGcsDestination` | string | The output_gcs_destination of the processed document if it was successful, otherwise empty. |
| `status` | GoogleRpcStatus | The status of the importing of the document. |

### `GoogleCloudDocumentaiUiv1beta3ImportProcessorVersionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `commonMetadata` | GoogleCloudDocumentaiUiv1beta3CommonOperationMetadata | The basic metadata for the long-running operation. |

### `GoogleCloudDocumentaiUiv1beta3ImportProcessorVersionResponse` fields

| Field | Type | Description |
|---|---|---|
| `processorVersion` | string | The destination processor version name. |

### `GoogleCloudDocumentaiUiv1beta3Processor` fields

| Field | Type | Description |
|---|---|---|
| `activeSchemaVersion` | string | Optional. SchemaVersion used by the Processor. It is the same as Processor's DatasetSchema.schema_version Format is \`projects/{project}/locations/{location}/schemas/{schema}/schemaVersions/{schema_version}. |
| `createTime` | string (google-datetime) | Output only. The time the processor was created. |
| `defaultProcessorVersion` | string | The default processor version. |
| `displayName` | string | The display name of the processor. |
| `kmsKeyName` | string | The KMS key (https://cloud.google.com/security-key-management) used for encryption and decryption in CMEK scenarios. |
| `name` | string | Output only. Immutable. The resource name of the processor. Format: `projects/{project}/locations/{location}/processors/{processor}` |
| `processEndpoint` | string | Output only. Immutable. The http endpoint that can be called to invoke processing. |
| `processorVersionAliases` | `array<GoogleCloudDocumentaiUiv1beta3ProcessorVersionAlias>` | Output only. The processor version aliases. |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. Reserved for future use. |
| `state` | string enum | Output only. The state of the processor. Values: `STATE_UNSPECIFIED`, `ENABLED`, `DISABLED`, `ENABLING`, `DISABLING`, `CREATING`, `FAILED`, `DELETING`. |
| `type` | string | The processor type, such as: `OCR_PROCESSOR`, `INVOICE_PROCESSOR`. To get a list of processor types, see FetchProcessorTypes. |

### `GoogleCloudDocumentaiUiv1beta3ProcessorVersion` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time the processor version was created. |
| `deploymentAllowed` | boolean | Output only. Denotes that this `ProcessorVersion` can be deployed and undeployed. |
| `deprecationInfo` | GoogleCloudDocumentaiUiv1beta3ProcessorVersionDeprecationInfo | Output only. If set, information about the eventual deprecation of this version. |
| `displayName` | string | The display name of the processor version. |
| `documentSchema` | GoogleCloudDocumentaiUiv1beta3DocumentSchema | Output only. The schema of the processor version. Describes the output. |
| `genAiModelInfo` | GoogleCloudDocumentaiUiv1beta3ProcessorVersionGenAiModelInfo | Output only. Information about Generative AI model-based processor versions. |
| `googleManaged` | boolean | Output only. Denotes that this `ProcessorVersion` is managed by Google. |
| `groundingSettings` | GoogleCloudDocumentaiUiv1beta3GroundingSettings | Output only. The grounding settings of the processor version. This can only be set using TrainProcessorVersionRequest to override the default grounding settings. |
| `kmsKeyName` | string | Output only. The KMS key name used for encryption. |
| `kmsKeyVersionName` | string | Output only. The KMS key version with which data is encrypted. |
| `latestEvaluation` | GoogleCloudDocumentaiUiv1beta3EvaluationReference | Output only. The most recently invoked evaluation for the processor version. |
| `modelType` | string enum | Output only. The model type of this processor version. Values: `MODEL_TYPE_UNSPECIFIED`, `MODEL_TYPE_GENERATIVE`, `MODEL_TYPE_CUSTOM`. |
| `name` | string | Identifier. The resource name of the processor version. Format: `projects/{project}/locations/{location}/processors/{processor}/processorVersions/{processor_version}` |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. Reserved for future use. |
| `schema` | GoogleCloudDocumentaiUiv1beta3Schema | The schema of the processor version. Describes the output. |
| `state` | string enum | Output only. The state of the processor version. Values: `STATE_UNSPECIFIED`, `DEPLOYED`, `DEPLOYING`, `UNDEPLOYED`, `UNDEPLOYING`, `CREATING`, `DELETING`, `FAILED`, `IMPORTING`. |

### `GoogleCloudDocumentaiUiv1beta3ProcessorVersionAlias` fields

| Field | Type | Description |
|---|---|---|
| `alias` | string | The alias in the form of `processor_version` resource name. |
| `processorVersion` | string | The resource name of aliased processor version. |

### `GoogleCloudDocumentaiUiv1beta3ProcessorVersionDeprecationInfo` fields

| Field | Type | Description |
|---|---|---|
| `deprecationTime` | string (google-datetime) | The time at which this processor version will be deprecated. |
| `replacementProcessorVersion` | string | If set, the processor version that will be used as a replacement. |

### `GoogleCloudDocumentaiUiv1beta3ProcessorVersionGenAiModelInfo` fields

| Field | Type | Description |
|---|---|---|
| `customGenAiModelInfo` | GoogleCloudDocumentaiUiv1beta3ProcessorVersionGenAiModelInfoCustomGenAiModelInfo | Information for a custom Generative AI model created by the user. |
| `foundationGenAiModelInfo` | GoogleCloudDocumentaiUiv1beta3ProcessorVersionGenAiModelInfoFoundationGenAiModelInfo | Information for a pretrained Google-managed foundation model. |

### `GoogleCloudDocumentaiUiv1beta3ProcessorVersionGenAiModelInfoCustomGenAiModelInfo` fields

| Field | Type | Description |
|---|---|---|
| `baseProcessorVersionId` | string | The base processor version ID for the custom model. |
| `customModelType` | string enum | The type of custom model created by the user. Values: `CUSTOM_MODEL_TYPE_UNSPECIFIED`, `VERSIONED_FOUNDATION`, `FINE_TUNED`. |

### `GoogleCloudDocumentaiUiv1beta3ProcessorVersionGenAiModelInfoFoundationGenAiModelInfo` fields

| Field | Type | Description |
|---|---|---|
| `finetuningAllowed` | boolean | Whether fine tuning is allowed for this base processor version. |
| `minTrainLabeledDocuments` | integer (int32) | The minimum number of labeled documents in the training dataset required for fine tuning. |

### `GoogleCloudDocumentaiUiv1beta3PropertyMetadata` fields

| Field | Type | Description |
|---|---|---|
| `fieldExtractionMetadata` | GoogleCloudDocumentaiUiv1beta3FieldExtractionMetadata | Field extraction metadata on the property. |
| `fieldTierMetadata` | GoogleCloudDocumentaiUiv1beta3FieldTierMetadata | Field tier metadata on the property |
| `humanReviewLabelingMetadata` | GoogleCloudDocumentaiUiv1beta3HumanReviewLabelingMetadata | Human review labeling config on the property. |
| `humanReviewMetadata` | GoogleCloudDocumentaiUiv1beta3HumanReviewValidationMetadata | Human review validation config on the property. |
| `inactive` | boolean | Whether the property should be considered as "inactive". |
| `schemaEditabilityMetadata` | GoogleCloudDocumentaiUiv1beta3SchemaEditabilityMetadata | Schema editability metadata on the property. |
| `schemaInferenceMetadata` | GoogleCloudDocumentaiUiv1beta3SchemaInferenceMetadata | Schema inference metadata on the property. |

### `GoogleCloudDocumentaiUiv1beta3ResyncDatasetMetadata` fields

| Field | Type | Description |
|---|---|---|
| `commonMetadata` | GoogleCloudDocumentaiUiv1beta3CommonOperationMetadata | The basic metadata of the long-running operation. |
| `datasetResyncStatuses` | `array<GoogleCloudDocumentaiUiv1beta3ResyncDatasetMetadataDatasetResyncStatus>` | The list of dataset resync statuses. Not checked when ResyncDatasetRequest.dataset_documents is specified. |
| `individualDocumentResyncStatuses` | `array<GoogleCloudDocumentaiUiv1beta3ResyncDatasetMetadataIndividualDocumentResyncStatus>` | The list of document resync statuses. The same document could have multiple `individual_document_resync_statuses` if it has multiple inconsistencies. |

### `GoogleCloudDocumentaiUiv1beta3ResyncDatasetMetadataDatasetResyncStatus` fields

| Field | Type | Description |
|---|---|---|
| `datasetInconsistencyType` | string enum | The type of the inconsistency of the dataset. Values: `DATASET_INCONSISTENCY_TYPE_UNSPECIFIED`, `DATASET_INCONSISTENCY_TYPE_NO_STORAGE_MARKER`. |
| `status` | GoogleRpcStatus | The status of resyncing the dataset with regards to the detected inconsistency. Empty if ResyncDatasetRequest.validate_only is `true`. |

### `GoogleCloudDocumentaiUiv1beta3ResyncDatasetMetadataIndividualDocumentResyncStatus` fields

| Field | Type | Description |
|---|---|---|
| `documentId` | GoogleCloudDocumentaiUiv1beta3DocumentId | The document identifier. |
| `documentInconsistencyType` | string enum | The type of document inconsistency. Values: `DOCUMENT_INCONSISTENCY_TYPE_UNSPECIFIED`, `DOCUMENT_INCONSISTENCY_TYPE_INVALID_DOCPROTO`, `DOCUMENT_INCONSISTENCY_TYPE_MISMATCHED_METADATA`, `DOCUMENT_INCONSISTENCY_TYPE_NO_PAGE_IMAGE`. |
| `status` | GoogleRpcStatus | The status of resyncing the document with regards to the detected inconsistency. Empty if ResyncDatasetRequest.validate_only is `true`. |

### `GoogleCloudDocumentaiUiv1beta3RevisionRef` fields

| Field | Type | Description |
|---|---|---|
| `latestProcessorVersion` | string | Reads the revision generated by the processor version. The format takes the full resource name of processor version. `projects/{project}/locations/{location}/processors/{processor}/processorVersions/{processorVersion}` |
| `revisionCase` | string enum | Reads the revision by the predefined case. Values: `REVISION_CASE_UNSPECIFIED`, `LATEST_HUMAN_REVIEW`, `LATEST_TIMESTAMP`, `BASE_OCR_REVISION`. |
| `revisionId` | string | Reads the revision given by the id. |

### `GoogleCloudDocumentaiUiv1beta3SampleDocumentsMetadata` fields

| Field | Type | Description |
|---|---|---|
| `commonMetadata` | GoogleCloudDocumentaiUiv1beta3CommonOperationMetadata | The basic metadata of the long-running operation. |

### `GoogleCloudDocumentaiUiv1beta3SampleDocumentsResponse` fields

| Field | Type | Description |
|---|---|---|
| `sampleTestStatus` | GoogleRpcStatus | The status of sampling documents in test split. |
| `sampleTrainingStatus` | GoogleRpcStatus | The status of sampling documents in training split. |
| `selectedDocuments` | `array<GoogleCloudDocumentaiUiv1beta3SampleDocumentsResponseSelectedDocument>` | The result of the sampling process. |

### `GoogleCloudDocumentaiUiv1beta3SampleDocumentsResponseSelectedDocument` fields

| Field | Type | Description |
|---|---|---|
| `documentId` | string | An internal identifier for document. |

### `GoogleCloudDocumentaiUiv1beta3Schema` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Description of the schema. |
| `displayName` | string | Display name to show users. |
| `entityTypes` | `array<GoogleCloudDocumentaiUiv1beta3SchemaEntityType>` | Entity types of the schema. |

### `GoogleCloudDocumentaiUiv1beta3SchemaEditabilityMetadata` fields

| Field | Type | Description |
|---|---|---|
| `editable` | boolean | Explicit flag that controls whether the label is editable. |
| `processorVersions` | `array<string>` | Full resource name of processor versions that contain this label. e.g. `projects/{project}/locations/{location}/processors/{processor}/processorVersions/{processorVersion}` |

### `GoogleCloudDocumentaiUiv1beta3SchemaEntityType` fields

| Field | Type | Description |
|---|---|---|
| `baseType` | string | — |
| `description` | string | Description of the entity type. |
| `enumValues` | `array<string>` | If specified, lists all the possible values for this entity. |
| `hide` | boolean | If the entity type is hidden in the schema. This provides the functionality to temporally "disable" an entity without deleting it. |
| `method` | string enum | Specifies how the entity's value is obtained. Values: `METHOD_UNSPECIFIED`, `EXTRACT`, `DERIVE`, `RELAXED_EXTRACT`. `METHOD_UNSPECIFIED` defaults to `EXTRACT`. |
| `occurrenceType` | string enum | Occurrence type limits the number of times an entity type appears in the document. Values: `OCCURRENCE_TYPE_UNSPECIFIED`, `OPTIONAL_ONCE`, `OPTIONAL_MULTIPLE`, `REQUIRED_ONCE`, `REQUIRED_MULTIPLE`. |
| `properties` | `array<GoogleCloudDocumentaiUiv1beta3SchemaEntityType>` | Describing the nested structure of an entity. An EntityType may consist of several other EntityTypes. For example, in a document there can be an EntityType `ID`, which consists of EntityType `name` and `address`, with corresponding attributes, such as TEXT for both types and ONCE for occurrence types. |
| `source` | string enum | Source of this entity type. Values: `SOURCE_UNSPECIFIED`, `PREDEFINED`, `USER_INPUT`. |
| `type` | string | Name of the type. It must satisfy the following constraints: 1. Must be unique within the set of same level types (with case-insensitive match). 2. Maximum 64 characters. 3. Must start with a letter. 4. Allowed characters: ASCII letters \[a-zA-Z\], ASCII digits \[0-9\], or one of the following punctuation characters: \* underscore '\_' (recommended) \* hyphen '-' (allowed, not recommended) \* colon ':' (allowed, not recommended) NOTE: Whitespace characters are not allowed. 5. Cannot end with a punctuation character. 6. Cannot contain the following restricted strings: "google", "DocumentAI" (case-insensitive match). 7. A slash character '/' is reserved as a separator in flattened representations of nested entity types (e.g., "line_item/amount") in which case each part (e.g., "line_item", "amount") must comply with the rules defined above. We recommend using the snake case ("snake_case") in entity type names. |

### `GoogleCloudDocumentaiUiv1beta3SchemaInferenceMetadata` fields

| Field | Type | Description |
|---|---|---|
| `inferred` | boolean | True if is inferred by schema inference. |

### `GoogleCloudDocumentaiUiv1beta3SetDefaultProcessorVersionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `commonMetadata` | GoogleCloudDocumentaiUiv1beta3CommonOperationMetadata | The basic metadata of the long-running operation. |

### `GoogleCloudDocumentaiUiv1beta3SummaryOptions` fields

| Field | Type | Description |
|---|---|---|
| `format` | string enum | The format the summary should be in. Values: `FORMAT_UNSPECIFIED`, `PARAGRAPH`, `BULLETS`. |
| `length` | string enum | How long the summary should be. Values: `LENGTH_UNSPECIFIED`, `BRIEF`, `MODERATE`, `COMPREHENSIVE`. |

### `GoogleCloudDocumentaiUiv1beta3TrainProcessorVersionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `commonMetadata` | GoogleCloudDocumentaiUiv1beta3CommonOperationMetadata | The basic metadata of the long-running operation. |
| `testDatasetValidation` | GoogleCloudDocumentaiUiv1beta3TrainProcessorVersionMetadataDatasetValidation | The test dataset validation information. |
| `trainingDatasetValidation` | GoogleCloudDocumentaiUiv1beta3TrainProcessorVersionMetadataDatasetValidation | The training dataset validation information. |

### `GoogleCloudDocumentaiUiv1beta3TrainProcessorVersionMetadataDatasetValidation` fields

| Field | Type | Description |
|---|---|---|
| `datasetErrorCount` | integer (int32) | The total number of dataset errors. |
| `datasetErrors` | `array<GoogleRpcStatus>` | Error information for the dataset as a whole. A maximum of 10 dataset errors will be returned. A single dataset error is terminal for training. |
| `documentErrorCount` | integer (int32) | The total number of document errors. |
| `documentErrors` | `array<GoogleRpcStatus>` | Error information pertaining to specific documents. A maximum of 10 document errors will be returned. Any document with errors will not be used throughout training. |

### `GoogleCloudDocumentaiUiv1beta3TrainProcessorVersionResponse` fields

| Field | Type | Description |
|---|---|---|
| `processorVersion` | string | The resource name of the processor version produced by training. |

### `GoogleCloudDocumentaiUiv1beta3UndeployProcessorVersionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `commonMetadata` | GoogleCloudDocumentaiUiv1beta3CommonOperationMetadata | The basic metadata of the long-running operation. |

### `GoogleCloudDocumentaiUiv1beta3UpdateDatasetOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `commonMetadata` | GoogleCloudDocumentaiUiv1beta3CommonOperationMetadata | The basic metadata of the long-running operation. |

### `GoogleCloudDocumentaiUiv1beta3UpdateHumanReviewConfigMetadata` fields

| Field | Type | Description |
|---|---|---|
| `commonMetadata` | GoogleCloudDocumentaiUiv1beta3CommonOperationMetadata | The basic metadata of the long-running operation. |

### `GoogleCloudDocumentaiUiv1beta3UpdateLabelerPoolOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `commonMetadata` | GoogleCloudDocumentaiUiv1beta3CommonOperationMetadata | The basic metadata of the long-running operation. |

### `GoogleCloudDocumentaiUiv1beta3UpdateProcessorVersionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `commonMetadata` | GoogleCloudDocumentaiUiv1beta3CommonOperationMetadata | The basic metadata for the long-running operation. |

### `GoogleCloudDocumentaiV1Barcode` fields

| Field | Type | Description |
|---|---|---|
| `format` | string | Format of a barcode. The supported formats are: - `CODE_128`: Code 128 type. - `CODE_39`: Code 39 type. - `CODE_93`: Code 93 type. - `CODABAR`: Codabar type. - `DATA_MATRIX`: 2D Data Matrix type. - `ITF`: ITF type. - `EAN_13`: EAN-13 type. - `EAN_8`: EAN-8 type. - `QR_CODE`: 2D QR code type. - `UPC_A`: UPC-A type. - `UPC_E`: UPC-E type. - `PDF417`: PDF417 type. - `AZTEC`: 2D Aztec code type. - `DATABAR`: GS1 DataBar code type. |
| `rawValue` | string | Raw value encoded in the barcode. For example: `'MEBKM:TITLE:Google;URL:https://www.google.com;;'`. |
| `valueFormat` | string | Value format describes the format of the value that a barcode encodes. The supported formats are: - `CONTACT_INFO`: Contact information. - `EMAIL`: Email address. - `ISBN`: ISBN identifier. - `PHONE`: Phone number. - `PRODUCT`: Product. - `SMS`: SMS message. - `TEXT`: Text string. - `URL`: URL address. - `WIFI`: Wifi information. - `GEO`: Geo-localization. - `CALENDAR_EVENT`: Calendar event. - `DRIVER_LICENSE`: Driver's license. |

### `GoogleCloudDocumentaiV1BatchDocumentsInputConfig` fields

| Field | Type | Description |
|---|---|---|
| `gcsDocuments` | GoogleCloudDocumentaiV1GcsDocuments | The set of documents individually specified on Cloud Storage. |
| `gcsPrefix` | GoogleCloudDocumentaiV1GcsPrefix | The set of documents that match the specified Cloud Storage `gcs_prefix`. |

### `GoogleCloudDocumentaiV1BatchProcessMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | The creation time of the operation. |
| `individualProcessStatuses` | `array<GoogleCloudDocumentaiV1BatchProcessMetadataIndividualProcessStatus>` | The list of response details of each document. |
| `state` | string enum | The state of the current batch processing. Values: `STATE_UNSPECIFIED`, `WAITING`, `RUNNING`, `SUCCEEDED`, `CANCELLING`, `CANCELLED`, `FAILED`. |
| `stateMessage` | string | A message providing more details about the current state of processing. For example, the error message if the operation is failed. |
| `updateTime` | string (google-datetime) | The last update time of the operation. |

### `GoogleCloudDocumentaiV1BatchProcessMetadataIndividualProcessStatus` fields

| Field | Type | Description |
|---|---|---|
| `humanReviewStatus` | GoogleCloudDocumentaiV1HumanReviewStatus | The status of human review on the processed document. |
| `inputGcsSource` | string | The source of the document, same as the input_gcs_source field in the request when the batch process started. |
| `outputGcsDestination` | string | The Cloud Storage output destination (in the request as DocumentOutputConfig.GcsOutputConfig.gcs_uri) of the processed document if it was successful, otherwise empty. |
| `status` | GoogleRpcStatus | The status processing the document. |

### `GoogleCloudDocumentaiV1BatchProcessRequest` fields

| Field | Type | Description |
|---|---|---|
| `documentOutputConfig` | GoogleCloudDocumentaiV1DocumentOutputConfig | The output configuration for the BatchProcessDocuments method. |
| `inputDocuments` | GoogleCloudDocumentaiV1BatchDocumentsInputConfig | The input documents for the BatchProcessDocuments method. |
| `labels` | `map<string, string>` | Optional. The labels with user-defined metadata for the request. Label keys and values can be no longer than 63 characters (Unicode codepoints) and can only contain lowercase letters, numeric characters, underscores, and dashes. International characters are allowed. Label values are optional. Label keys must start with a letter. |
| `processOptions` | GoogleCloudDocumentaiV1ProcessOptions | Inference-time options for the process API |
| `skipHumanReview` | boolean | Whether human review should be skipped for this request. Default to `false`. Deprecated (`deprecated: true` in the Discovery document; see Notes). |

### `GoogleCloudDocumentaiV1BoundingPoly` fields

| Field | Type | Description |
|---|---|---|
| `normalizedVertices` | `array<GoogleCloudDocumentaiV1NormalizedVertex>` | The bounding polygon normalized vertices. |
| `vertices` | `array<GoogleCloudDocumentaiV1Vertex>` | The bounding polygon vertices. |

### `GoogleCloudDocumentaiV1CommonOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | The creation time of the operation. |
| `resource` | string | A related resource to this operation. |
| `state` | string enum | The state of the operation. Values: `STATE_UNSPECIFIED`, `RUNNING`, `CANCELLING`, `SUCCEEDED`, `FAILED`, `CANCELLED`. |
| `stateMessage` | string | A message providing more details about the current state of processing. |
| `updateTime` | string (google-datetime) | The last update time of the operation. |

### `GoogleCloudDocumentaiV1DeleteProcessorMetadata` fields

| Field | Type | Description |
|---|---|---|
| `commonMetadata` | GoogleCloudDocumentaiV1CommonOperationMetadata | The basic metadata of the long-running operation. |

### `GoogleCloudDocumentaiV1DeleteProcessorVersionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `commonMetadata` | GoogleCloudDocumentaiV1CommonOperationMetadata | The basic metadata of the long-running operation. |

### `GoogleCloudDocumentaiV1DeployProcessorVersionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `commonMetadata` | GoogleCloudDocumentaiV1CommonOperationMetadata | The basic metadata of the long-running operation. |

### `GoogleCloudDocumentaiV1DisableProcessorMetadata` fields

| Field | Type | Description |
|---|---|---|
| `commonMetadata` | GoogleCloudDocumentaiV1CommonOperationMetadata | The basic metadata of the long-running operation. |

### `GoogleCloudDocumentaiV1Document` fields

| Field | Type | Description |
|---|---|---|
| `blobAssets` | `array<GoogleCloudDocumentaiV1DocumentBlobAsset>` | Optional. The blob assets in this document. This is used to store the content of the inline blobs in this document, for example, image bytes, such that it can be referenced by other fields in the document via asset ID. |
| `chunkedDocument` | GoogleCloudDocumentaiV1DocumentChunkedDocument | Document chunked based on chunking config. |
| `content` | string (byte) | Optional. Inline document content, represented as a stream of bytes. Note: As with all `bytes` fields, protobuffers use a pure binary representation, whereas JSON representations use base64. |
| `docid` | string | Optional. An internal identifier for document. Should be loggable (no PII). |
| `documentLayout` | GoogleCloudDocumentaiV1DocumentDocumentLayout | Parsed layout of the document. |
| `entities` | `array<GoogleCloudDocumentaiV1DocumentEntity>` | A list of entities detected on Document.text. For document shards, entities in this list may cross shard boundaries. |
| `entitiesRevisionId` | string | The entity revision ID that `document.entities` field is based on. If this field and `entities_revisions` are set, the entities in `document.entities` are the entities in the entity revision with this ID. The `document.entity_validation_output` field is the `entity_validation_output` field in this entity revision. |
| `entitiesRevisions` | `array<GoogleCloudDocumentaiV1DocumentEntitiesRevision>` | A list of entity revisions. The entity revisions are appended to the document in the processing order. This field can be used for comparing the entity extraction results at different stages of the processing. |
| `entityRelations` | `array<GoogleCloudDocumentaiV1DocumentEntityRelation>` | Placeholder. Relationship among Document.entities. |
| `entityValidationOutput` | GoogleCloudDocumentaiV1DocumentEntityValidationOutput | The entity validation output for the document. This is the validation output for `document.entities` field. |
| `error` | GoogleRpcStatus | Any error that occurred while processing this document. |
| `mimeType` | string | An IANA published media type (MIME type) (https://www.iana.org/assignments/media-types/media-types.xhtml). |
| `pages` | `array<GoogleCloudDocumentaiV1DocumentPage>` | Visual page layout for the Document. |
| `revisions` | `array<GoogleCloudDocumentaiV1DocumentRevision>` | Placeholder. Revision history of this document. |
| `shardInfo` | GoogleCloudDocumentaiV1DocumentShardInfo | Information about the sharding if this document is sharded part of a larger document. If the document is not sharded, this message is not specified. |
| `text` | string | Optional. UTF-8 encoded text in reading order from the document. |
| `textChanges` | `array<GoogleCloudDocumentaiV1DocumentTextChange>` | Placeholder. A list of text corrections made to Document.text. This is usually used for annotating corrections to OCR mistakes. Text changes for a given revision may not overlap with each other. |
| `textStyles` | `array<GoogleCloudDocumentaiV1DocumentStyle>` | Styles for the Document.text. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `uri` | string | Optional. Currently supports Google Cloud Storage URI of the form `gs://bucket_name/object_name`. Object versioning is not supported. For more information, refer to Google Cloud Storage Request URIs (https://cloud.google.com/storage/docs/reference-uris). |

### `GoogleCloudDocumentaiV1DocumentAnnotations` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | The description of the content with this annotation. |

### `GoogleCloudDocumentaiV1DocumentBlobAsset` fields

| Field | Type | Description |
|---|---|---|
| `assetId` | string | Optional. The ID of the blob asset. |
| `content` | string (byte) | Optional. The content of the blob asset, for example, image bytes. |
| `mimeType` | string | The mime type of the blob asset. An IANA published media type (MIME type) (https://www.iana.org/assignments/media-types/media-types.xhtml). |

### `GoogleCloudDocumentaiV1DocumentChunkedDocument` fields

| Field | Type | Description |
|---|---|---|
| `chunks` | `array<GoogleCloudDocumentaiV1DocumentChunkedDocumentChunk>` | List of chunks. |

### `GoogleCloudDocumentaiV1DocumentChunkedDocumentChunk` fields

| Field | Type | Description |
|---|---|---|
| `chunkFields` | `array<GoogleCloudDocumentaiV1DocumentChunkedDocumentChunkChunkField>` | Chunk fields inside this chunk. |
| `chunkId` | string | ID of the chunk. |
| `content` | string | Text content of the chunk. |
| `pageFooters` | `array<GoogleCloudDocumentaiV1DocumentChunkedDocumentChunkChunkPageFooter>` | Page footers associated with the chunk. |
| `pageHeaders` | `array<GoogleCloudDocumentaiV1DocumentChunkedDocumentChunkChunkPageHeader>` | Page headers associated with the chunk. |
| `pageSpan` | GoogleCloudDocumentaiV1DocumentChunkedDocumentChunkChunkPageSpan | Page span of the chunk. |
| `sourceBlockIds` | `array<string>` | Unused. |

### `GoogleCloudDocumentaiV1DocumentChunkedDocumentChunkChunkField` fields

| Field | Type | Description |
|---|---|---|
| `imageChunkField` | GoogleCloudDocumentaiV1DocumentChunkedDocumentChunkImageChunkField | The image chunk field in the chunk. |
| `tableChunkField` | GoogleCloudDocumentaiV1DocumentChunkedDocumentChunkTableChunkField | The table chunk field in the chunk. |

### `GoogleCloudDocumentaiV1DocumentChunkedDocumentChunkChunkPageFooter` fields

| Field | Type | Description |
|---|---|---|
| `pageSpan` | GoogleCloudDocumentaiV1DocumentChunkedDocumentChunkChunkPageSpan | Page span of the footer. |
| `text` | string | Footer in text format. |

### `GoogleCloudDocumentaiV1DocumentChunkedDocumentChunkChunkPageHeader` fields

| Field | Type | Description |
|---|---|---|
| `pageSpan` | GoogleCloudDocumentaiV1DocumentChunkedDocumentChunkChunkPageSpan | Page span of the header. |
| `text` | string | Header in text format. |

### `GoogleCloudDocumentaiV1DocumentChunkedDocumentChunkChunkPageSpan` fields

| Field | Type | Description |
|---|---|---|
| `pageEnd` | integer (int32) | Page where chunk ends in the document. |
| `pageStart` | integer (int32) | Page where chunk starts in the document. |

### `GoogleCloudDocumentaiV1DocumentChunkedDocumentChunkImageChunkField` fields

| Field | Type | Description |
|---|---|---|
| `annotations` | GoogleCloudDocumentaiV1DocumentAnnotations | Annotation of the image chunk field. |
| `blobAssetId` | string | Optional. Asset ID of the inline image. If set, find the image content in the blob_assets field. |
| `dataUri` | string | Optional. Data URI of the image. It is composed of four parts: a prefix (data:), a MIME type indicating the type of data, an optional base64 token if non-textual, and the data itself: data:, |
| `gcsUri` | string | Optional. Google Cloud Storage URI of the image. |

### `GoogleCloudDocumentaiV1DocumentChunkedDocumentChunkTableChunkField` fields

| Field | Type | Description |
|---|---|---|
| `annotations` | GoogleCloudDocumentaiV1DocumentAnnotations | Annotation of the table chunk field. |

### `GoogleCloudDocumentaiV1DocumentDocumentLayout` fields

| Field | Type | Description |
|---|---|---|
| `blocks` | `array<GoogleCloudDocumentaiV1DocumentDocumentLayoutDocumentLayoutBlock>` | List of blocks in the document. |

### `GoogleCloudDocumentaiV1DocumentDocumentLayoutDocumentLayoutBlock` fields

| Field | Type | Description |
|---|---|---|
| `blockId` | string | ID of the block. |
| `boundingBox` | GoogleCloudDocumentaiV1BoundingPoly | Identifies the bounding box for the block. |
| `imageBlock` | GoogleCloudDocumentaiV1DocumentDocumentLayoutDocumentLayoutBlockLayoutImageBlock | Block consisting of image content. |
| `listBlock` | GoogleCloudDocumentaiV1DocumentDocumentLayoutDocumentLayoutBlockLayoutListBlock | Block consisting of list content/structure. |
| `pageSpan` | GoogleCloudDocumentaiV1DocumentDocumentLayoutDocumentLayoutBlockLayoutPageSpan | Page span of the block. |
| `tableBlock` | GoogleCloudDocumentaiV1DocumentDocumentLayoutDocumentLayoutBlockLayoutTableBlock | Block consisting of table content/structure. |
| `textBlock` | GoogleCloudDocumentaiV1DocumentDocumentLayoutDocumentLayoutBlockLayoutTextBlock | Block consisting of text content. |

### `GoogleCloudDocumentaiV1DocumentDocumentLayoutDocumentLayoutBlockLayoutImageBlock` fields

| Field | Type | Description |
|---|---|---|
| `annotations` | GoogleCloudDocumentaiV1DocumentAnnotations | Annotation of the image block. |
| `blobAssetId` | string | Optional. Asset ID of the inline image. If set, find the image content in the blob_assets field. |
| `dataUri` | string | Optional. Data URI of the image. It is composed of four parts: a prefix (data:), a MIME type indicating the type of data, an optional base64 token if non-textual, and the data itself: data:, |
| `gcsUri` | string | Optional. Google Cloud Storage URI of the image. |
| `imageText` | string | Text extracted from the image using OCR or alt text describing the image. |
| `mimeType` | string | Mime type of the image. An IANA published media type (MIME type) (https://www.iana.org/assignments/media-types/media-types.xhtml). |

### `GoogleCloudDocumentaiV1DocumentDocumentLayoutDocumentLayoutBlockLayoutListBlock` fields

| Field | Type | Description |
|---|---|---|
| `listEntries` | `array<GoogleCloudDocumentaiV1DocumentDocumentLayoutDocumentLayoutBlockLayoutListEntry>` | List entries that constitute a list block. |
| `type` | string | Type of the list_entries (if exist). Available options are `ordered` and `unordered`. |

### `GoogleCloudDocumentaiV1DocumentDocumentLayoutDocumentLayoutBlockLayoutListEntry` fields

| Field | Type | Description |
|---|---|---|
| `blocks` | `array<GoogleCloudDocumentaiV1DocumentDocumentLayoutDocumentLayoutBlock>` | A list entry is a list of blocks. Repeated blocks support further hierarchies and nested blocks. |

### `GoogleCloudDocumentaiV1DocumentDocumentLayoutDocumentLayoutBlockLayoutPageSpan` fields

| Field | Type | Description |
|---|---|---|
| `pageEnd` | integer (int32) | Page where block ends in the document. |
| `pageStart` | integer (int32) | Page where block starts in the document. |

### `GoogleCloudDocumentaiV1DocumentDocumentLayoutDocumentLayoutBlockLayoutTableBlock` fields

| Field | Type | Description |
|---|---|---|
| `annotations` | GoogleCloudDocumentaiV1DocumentAnnotations | Annotation of the table block. |
| `bodyRows` | `array<GoogleCloudDocumentaiV1DocumentDocumentLayoutDocumentLayoutBlockLayoutTableRow>` | Body rows containing main table content. |
| `caption` | string | Table caption/title. |
| `headerRows` | `array<GoogleCloudDocumentaiV1DocumentDocumentLayoutDocumentLayoutBlockLayoutTableRow>` | Header rows at the top of the table. |

### `GoogleCloudDocumentaiV1DocumentDocumentLayoutDocumentLayoutBlockLayoutTableCell` fields

| Field | Type | Description |
|---|---|---|
| `blocks` | `array<GoogleCloudDocumentaiV1DocumentDocumentLayoutDocumentLayoutBlock>` | A table cell is a list of blocks. Repeated blocks support further hierarchies and nested blocks. |
| `colSpan` | integer (int32) | How many columns this cell spans. |
| `rowSpan` | integer (int32) | How many rows this cell spans. |

### `GoogleCloudDocumentaiV1DocumentDocumentLayoutDocumentLayoutBlockLayoutTableRow` fields

| Field | Type | Description |
|---|---|---|
| `cells` | `array<GoogleCloudDocumentaiV1DocumentDocumentLayoutDocumentLayoutBlockLayoutTableCell>` | A table row is a list of table cells. |

### `GoogleCloudDocumentaiV1DocumentDocumentLayoutDocumentLayoutBlockLayoutTextBlock` fields

| Field | Type | Description |
|---|---|---|
| `annotations` | GoogleCloudDocumentaiV1DocumentAnnotations | Annotation of the text block. |
| `blocks` | `array<GoogleCloudDocumentaiV1DocumentDocumentLayoutDocumentLayoutBlock>` | A text block could further have child blocks. Repeated blocks support further hierarchies and nested blocks. |
| `text` | string | Text content stored in the block. |
| `type` | string | Type of the text in the block. Available options are: `paragraph`, `subtitle`, `heading-1`, `heading-2`, `heading-3`, `heading-4`, `heading-5`, `header`, `footer`. |

### `GoogleCloudDocumentaiV1DocumentEntitiesRevision` fields

| Field | Type | Description |
|---|---|---|
| `entities` | `array<GoogleCloudDocumentaiV1DocumentEntity>` | The entities in this revision. |
| `entityValidationOutput` | GoogleCloudDocumentaiV1DocumentEntityValidationOutput | The entity validation output for this revision. |
| `provenance` | GoogleCloudDocumentaiV1DocumentProvenance | Optional. The history of this revision. |
| `revisionId` | string | The revision id. |

### `GoogleCloudDocumentaiV1DocumentEntity` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | Optional. Confidence of detected Schema entity. Range `[0, 1]`. |
| `id` | string | Optional. Canonical id. This will be a unique value in the entity list for this document. |
| `mentionId` | string | Optional. Deprecated. Use `id` field instead. |
| `mentionText` | string | Optional. Text value of the entity, for example, `1600 Amphitheatre Pkwy`. |
| `method` | string enum | Optional. Specifies how the entity's value is obtained. Values: `METHOD_UNSPECIFIED`, `EXTRACT`, `DERIVE`. |
| `normalizedValue` | GoogleCloudDocumentaiV1DocumentEntityNormalizedValue | Optional. Normalized entity value. Absent if the extracted value could not be converted or the type (for example, address) is not supported for certain parsers. This field is also only populated for certain supported document types. |
| `pageAnchor` | GoogleCloudDocumentaiV1DocumentPageAnchor | Optional. Represents the provenance of this entity wrt. the location on the page where it was found. |
| `properties` | `array<GoogleCloudDocumentaiV1DocumentEntity>` | Optional. Entities can be nested to form a hierarchical data structure representing the content in the document. |
| `provenance` | GoogleCloudDocumentaiV1DocumentProvenance | Optional. The history of this annotation. |
| `redacted` | boolean | Optional. Whether the entity will be redacted for de-identification purposes. |
| `textAnchor` | GoogleCloudDocumentaiV1DocumentTextAnchor | Optional. Provenance of the entity. Text anchor indexing into the Document.text. |
| `type` | string | Required. Entity type from a schema, for example, `Address`. |

### `GoogleCloudDocumentaiV1DocumentEntityNormalizedValue` fields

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

### `GoogleCloudDocumentaiV1DocumentEntityRelation` fields

| Field | Type | Description |
|---|---|---|
| `objectId` | string | Object entity id. |
| `relation` | string | Relationship description. |
| `subjectId` | string | Subject entity id. |

### `GoogleCloudDocumentaiV1DocumentEntityValidationOutput` fields

| Field | Type | Description |
|---|---|---|
| `passAllRules` | boolean | The overall result of the validation, true if all applicable rules are valid. |
| `validationResults` | `array<GoogleCloudDocumentaiV1DocumentEntityValidationOutputValidationResult>` | The result of each validation rule. |

### `GoogleCloudDocumentaiV1DocumentEntityValidationOutputValidationResult` fields

| Field | Type | Description |
|---|---|---|
| `rule` | string | Optional. The name of the rule resource that is used for validation. Format: `projects/{project}/locations/{location}/rules/{rule}` |
| `ruleDescription` | string | The description of the validation rule. |
| `ruleName` | string | The display name of the validation rule. |
| `validationDetails` | string | The detailed information of the running the validation process using the entity from the document based on the validation rule. |
| `validationResultType` | string enum | The result of the validation rule. Values: `VALIDATION_RESULT_TYPE_UNSPECIFIED`, `VALIDATION_RESULT_TYPE_VALID`, `VALIDATION_RESULT_TYPE_INVALID`, `VALIDATION_RESULT_TYPE_SKIPPED`, `VALIDATION_RESULT_TYPE_NOT_APPLICABLE`. |

### `GoogleCloudDocumentaiV1DocumentOutputConfig` fields

| Field | Type | Description |
|---|---|---|
| `gcsOutputConfig` | GoogleCloudDocumentaiV1DocumentOutputConfigGcsOutputConfig | Output config to write the results to Cloud Storage. |

### `GoogleCloudDocumentaiV1DocumentOutputConfigGcsOutputConfig` fields

| Field | Type | Description |
|---|---|---|
| `fieldMask` | string (google-fieldmask) | Specifies which fields to include in the output documents. Only supports top level document and pages field so it must be in the form of `{document_field_name}` or `pages.{page_field_name}`. |
| `gcsUri` | string | The Cloud Storage uri (a directory) of the output. |
| `shardingConfig` | GoogleCloudDocumentaiV1DocumentOutputConfigGcsOutputConfigShardingConfig | Specifies the sharding config for the output document. |

### `GoogleCloudDocumentaiV1DocumentOutputConfigGcsOutputConfigShardingConfig` fields

| Field | Type | Description |
|---|---|---|
| `pagesOverlap` | integer (int32) | The number of overlapping pages between consecutive shards. |
| `pagesPerShard` | integer (int32) | The number of pages per shard. |

### `GoogleCloudDocumentaiV1DocumentPage` fields

| Field | Type | Description |
|---|---|---|
| `blocks` | `array<GoogleCloudDocumentaiV1DocumentPageBlock>` | A list of visually detected text blocks on the page. A block has a set of lines (collected into paragraphs) that have a common line-spacing and orientation. |
| `detectedBarcodes` | `array<GoogleCloudDocumentaiV1DocumentPageDetectedBarcode>` | A list of detected barcodes. |
| `detectedLanguages` | `array<GoogleCloudDocumentaiV1DocumentPageDetectedLanguage>` | A list of detected languages together with confidence. |
| `dimension` | GoogleCloudDocumentaiV1DocumentPageDimension | Physical dimension of the page. |
| `formFields` | `array<GoogleCloudDocumentaiV1DocumentPageFormField>` | A list of visually detected form fields on the page. |
| `image` | GoogleCloudDocumentaiV1DocumentPageImage | Rendered image for this page. This image is preprocessed to remove any skew, rotation, and distortions such that the annotation bounding boxes can be upright and axis-aligned. |
| `imageQualityScores` | GoogleCloudDocumentaiV1DocumentPageImageQualityScores | Image quality scores. |
| `layout` | GoogleCloudDocumentaiV1DocumentPageLayout | Layout for the page. |
| `lines` | `array<GoogleCloudDocumentaiV1DocumentPageLine>` | A list of visually detected text lines on the page. A collection of tokens that a human would perceive as a line. |
| `pageNumber` | integer (int32) | 1-based index for current Page in a parent Document. Useful when a page is taken out of a Document for individual processing. |
| `paragraphs` | `array<GoogleCloudDocumentaiV1DocumentPageParagraph>` | A list of visually detected text paragraphs on the page. A collection of lines that a human would perceive as a paragraph. |
| `provenance` | GoogleCloudDocumentaiV1DocumentProvenance | The history of this page. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `symbols` | `array<GoogleCloudDocumentaiV1DocumentPageSymbol>` | A list of visually detected symbols on the page. |
| `tables` | `array<GoogleCloudDocumentaiV1DocumentPageTable>` | A list of visually detected tables on the page. |
| `tokens` | `array<GoogleCloudDocumentaiV1DocumentPageToken>` | A list of visually detected tokens on the page. |
| `transforms` | `array<GoogleCloudDocumentaiV1DocumentPageMatrix>` | Transformation matrices that were applied to the original document image to produce Page.image. |
| `visualElements` | `array<GoogleCloudDocumentaiV1DocumentPageVisualElement>` | A list of detected non-text visual elements, for example, checkbox, signature etc. on the page. |

### `GoogleCloudDocumentaiV1DocumentPageAnchor` fields

| Field | Type | Description |
|---|---|---|
| `pageRefs` | `array<GoogleCloudDocumentaiV1DocumentPageAnchorPageRef>` | One or more references to visual page elements |

### `GoogleCloudDocumentaiV1DocumentPageAnchorPageRef` fields

| Field | Type | Description |
|---|---|---|
| `boundingPoly` | GoogleCloudDocumentaiV1BoundingPoly | Optional. Identifies the bounding polygon of a layout element on the page. If `layout_type` is set, the bounding polygon must be exactly the same to the layout element it's referring to. |
| `confidence` | number (float) | Optional. Confidence of detected page element, if applicable. Range `[0, 1]`. |
| `layoutId` | string | Optional. Deprecated. Use PageRef.bounding_poly instead. REST JSON field name of the replacement (a separate field with its own type; see its row): `boundingPoly` (`bounding_poly` in the description). |
| `layoutType` | string enum | Optional. The type of the layout element that is being referenced if any. Values: `LAYOUT_TYPE_UNSPECIFIED`, `BLOCK`, `PARAGRAPH`, `LINE`, `TOKEN`, `VISUAL_ELEMENT`, `TABLE`, `FORM_FIELD`. |
| `page` | string (int64) | Required. Index into the Document.pages element, for example using `Document.pages` to locate the related page element. This field is skipped when its value is the default `0`. See https://developers.google.com/protocol-buffers/docs/proto3#json. |

### `GoogleCloudDocumentaiV1DocumentPageBlock` fields

| Field | Type | Description |
|---|---|---|
| `detectedLanguages` | `array<GoogleCloudDocumentaiV1DocumentPageDetectedLanguage>` | A list of detected languages together with confidence. |
| `layout` | GoogleCloudDocumentaiV1DocumentPageLayout | Layout for Block. |
| `provenance` | GoogleCloudDocumentaiV1DocumentProvenance | The history of this annotation. Deprecated (`deprecated: true` in the Discovery document; see Notes). |

### `GoogleCloudDocumentaiV1DocumentPageDetectedBarcode` fields

| Field | Type | Description |
|---|---|---|
| `barcode` | GoogleCloudDocumentaiV1Barcode | Detailed barcode information of the DetectedBarcode. |
| `layout` | GoogleCloudDocumentaiV1DocumentPageLayout | Layout for DetectedBarcode. |

### `GoogleCloudDocumentaiV1DocumentPageDetectedLanguage` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | Confidence of detected language. Range `[0, 1]`. |
| `languageCode` | string | The BCP-47 language code (https://www.unicode.org/reports/tr35/#Unicode_locale_identifier), such as `en-US` or `sr-Latn`. |

### `GoogleCloudDocumentaiV1DocumentPageDimension` fields

| Field | Type | Description |
|---|---|---|
| `height` | number (float) | Page height. |
| `unit` | string | Dimension unit. |
| `width` | number (float) | Page width. |

### `GoogleCloudDocumentaiV1DocumentPageFormField` fields

| Field | Type | Description |
|---|---|---|
| `correctedKeyText` | string | Created for Labeling UI to export key text. If corrections were made to the text identified by the `field_name.text_anchor`, this field will contain the correction. |
| `correctedValueText` | string | Created for Labeling UI to export value text. If corrections were made to the text identified by the `field_value.text_anchor`, this field will contain the correction. |
| `fieldName` | GoogleCloudDocumentaiV1DocumentPageLayout | Layout for the FormField name. For example, `Address`, `Email`, `Grand total`, `Phone number`, etc. |
| `fieldValue` | GoogleCloudDocumentaiV1DocumentPageLayout | Layout for the FormField value. |
| `nameDetectedLanguages` | `array<GoogleCloudDocumentaiV1DocumentPageDetectedLanguage>` | A list of detected languages for name together with confidence. |
| `provenance` | GoogleCloudDocumentaiV1DocumentProvenance | The history of this annotation. |
| `valueDetectedLanguages` | `array<GoogleCloudDocumentaiV1DocumentPageDetectedLanguage>` | A list of detected languages for value together with confidence. |
| `valueType` | string | If the value is non-textual, this field represents the type. Current valid values are: - blank (this indicates the `field_value` is normal text) - `unfilled_checkbox` - `filled_checkbox` |

### `GoogleCloudDocumentaiV1DocumentPageImage` fields

| Field | Type | Description |
|---|---|---|
| `content` | string (byte) | Raw byte content of the image. |
| `height` | integer (int32) | Height of the image in pixels. |
| `mimeType` | string | Encoding media type (MIME type) (https://www.iana.org/assignments/media-types/media-types.xhtml) for the image. |
| `width` | integer (int32) | Width of the image in pixels. |

### `GoogleCloudDocumentaiV1DocumentPageImageQualityScores` fields

| Field | Type | Description |
|---|---|---|
| `detectedDefects` | `array<GoogleCloudDocumentaiV1DocumentPageImageQualityScoresDetectedDefect>` | A list of detected defects. |
| `qualityScore` | number (float) | The overall quality score. Range `[0, 1]` where `1` is perfect quality. |

### `GoogleCloudDocumentaiV1DocumentPageImageQualityScoresDetectedDefect` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | Confidence of detected defect. Range `[0, 1]` where `1` indicates strong confidence that the defect exists. |
| `type` | string | Name of the defect type. Supported values are: - `quality/defect_blurry` - `quality/defect_noisy` - `quality/defect_dark` - `quality/defect_faint` - `quality/defect_text_too_small` - `quality/defect_document_cutoff` - `quality/defect_text_cutoff` - `quality/defect_glare` |

### `GoogleCloudDocumentaiV1DocumentPageLayout` fields

| Field | Type | Description |
|---|---|---|
| `boundingPoly` | GoogleCloudDocumentaiV1BoundingPoly | The bounding polygon for the Layout. |
| `confidence` | number (float) | Confidence of the current Layout within context of the object this layout is for. For example, confidence can be for a single token, a table, a visual element, etc. depending on context. Range `[0, 1]`. |
| `orientation` | string enum | Detected orientation for the Layout. Values: `ORIENTATION_UNSPECIFIED`, `PAGE_UP`, `PAGE_RIGHT`, `PAGE_DOWN`, `PAGE_LEFT`. |
| `textAnchor` | GoogleCloudDocumentaiV1DocumentTextAnchor | Text anchor indexing into the Document.text. |

### `GoogleCloudDocumentaiV1DocumentPageLine` fields

| Field | Type | Description |
|---|---|---|
| `detectedLanguages` | `array<GoogleCloudDocumentaiV1DocumentPageDetectedLanguage>` | A list of detected languages together with confidence. |
| `layout` | GoogleCloudDocumentaiV1DocumentPageLayout | Layout for Line. |
| `provenance` | GoogleCloudDocumentaiV1DocumentProvenance | The history of this annotation. Deprecated (`deprecated: true` in the Discovery document; see Notes). |

## Notes

- Generated from the Discovery document(s) v1, v1beta3 of `documentai` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/documentai.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20260929) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/documentai.v1.json, v1beta3 (revision 20260929) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/documentai.v1beta3.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `GoogleCloudDocumentaiUiv1beta3BatchMoveDocumentsMetadata.destDatasetType` (v1, v1beta3) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDocumentaiUiv1beta3DocumentIdGCSManagedDocumentId.cwDocId` (v1, v1beta3) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDocumentaiV1BatchProcessRequest.skipHumanReview` (v1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDocumentaiV1Document.textStyles` (v1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDocumentaiV1DocumentPage.provenance` (v1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDocumentaiV1DocumentPageAnchorPageRef.layoutId` (v1) (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "Use PageRef.bounding_poly instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `boundingPoly` (`bounding_poly` in the description).
- Deprecated: `GoogleCloudDocumentaiV1DocumentPageBlock.provenance` (v1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDocumentaiV1DocumentPageLine.provenance` (v1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Source: https://documentai.googleapis.com/$discovery/rest?version=v1, https://documentai.googleapis.com/$discovery/rest?version=v1beta3 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
