---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/textract/service/2018-06-27/textract-2018-06-27.json
---

# Amazon Textract data types (textract)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `textract`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/textract/service/2018-06-27/textract-2018-06-27.json#L172-L182 (shape `AdapterVersionDatasetConfig`, lines 172-182 of the model file, verbatim):

```json
    "com.amazonaws.textract#AdapterVersionDatasetConfig": {
      "type": "structure",
      "members": {
        "ManifestS3Object": {
          "target": "com.amazonaws.textract#S3Object"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>The dataset configuration options for a given version of an adapter. \n         Can include an Amazon S3 bucket if specified.</p>"
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client)
- You aren't authorized to perform the action. Use the Amazon Resource Name (ARN) of an authorized user or IAM role to perform the operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Code` | string | no |  |  |

### Adapter

- Kind: structure
- An adapter selected for use when analyzing documents. Contains an adapter ID and a version number. Contains information on pages selected for analysis when analyzing documents asychronously.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AdapterId` | string | yes | length 12..1011 | A unique identifier for the adapter resource. |
| `Pages` | list<string> | no | length 1.. | Pages is a parameter that the user inputs to specify which pages to apply an adapter to. The following is a list of rules for using this parameter.<br>- If a page is not specified, it is set to `["1"]` by default.<br>- The following characters are allowed in the parameter's string: `0 1 2 3 4 5 6 7 8 9 - *`. No whitespace is allowed.<br>- When using \* to indicate all pages, it must be the only element in the list.<br>- You can use page intervals, such as `["1-3", "1-1", "4-*"]`. Where `*` indicates last page of document.<br>- Specified pages must be greater than 0 and less than or equal to the number of pages in the document. |
| `Version` | string | yes | length 1..128 | A string that identifies the version of the adapter. |

### AdapterOverview

- Kind: structure
- Contains information on the adapter, including the adapter ID, Name, Creation time, and feature types.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AdapterId` | string | no | length 12..1011 | A unique identifier for the adapter resource. |
| `AdapterName` | string | no | length 1..128; pattern `^[a-zA-Z0-9-_]+$` | A string naming the adapter resource. |
| `CreationTime` | timestamp | no |  | The date and time that the adapter was created. |
| `FeatureTypes` | list<[FeatureType](shapes-1.md#featuretype)> | no |  | The feature types that the adapter is operating on. |

### AdapterVersionDatasetConfig

- Kind: structure
- The dataset configuration options for a given version of an adapter. Can include an Amazon S3 bucket if specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ManifestS3Object` | [S3Object](shapes-1.md#s3object) | no |  |  |

### AdapterVersionEvaluationMetric

- Kind: structure
- Contains information on the metrics used to evalute the peformance of a given adapter version. Includes data for baseline model performance and individual adapter version perfromance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Baseline` | [EvaluationMetric](shapes-1.md#evaluationmetric) | no |  | The F1 score, precision, and recall metrics for the baseline model. |
| `AdapterVersion` | [EvaluationMetric](shapes-1.md#evaluationmetric) | no |  | The F1 score, precision, and recall metrics for the baseline model. |
| `FeatureType` | [FeatureType](shapes-1.md#featuretype) | no |  | Indicates the feature type being analyzed by a given adapter version. |

### AdapterVersionOverview

- Kind: structure
- Summary info for an adapter version. Contains information on the AdapterId, AdapterVersion, CreationTime, FeatureTypes, and Status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AdapterId` | string | no | length 12..1011 | A unique identifier for the adapter associated with a given adapter version. |
| `AdapterVersion` | string | no | length 1..128 | An identified for a given adapter version. |
| `CreationTime` | timestamp | no |  | The date and time that a given adapter version was created. |
| `FeatureTypes` | list<[FeatureType](shapes-1.md#featuretype)> | no |  | The feature types that the adapter version is operating on. |
| `Status` | [AdapterVersionStatus](shapes-1.md#adapterversionstatus) | no |  | Contains information on the status of a given adapter version. |
| `StatusMessage` | string | no | length 1..256; pattern `` ^[a-zA-Z0-9\s!"\#\$%'&\(\)\*\+\,\-\./:;=\?@\[\\\]\^_`\{\\|\}~><]+$ `` | A message explaining the status of a given adapter vesion. |

### AdapterVersionStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `AT_RISK` |  |
| `DEPRECATED` |  |
| `CREATION_ERROR` |  |
| `CREATION_IN_PROGRESS` |  |

### AdaptersConfig

- Kind: structure
- Contains information about adapters used when analyzing a document, with each adapter specified using an AdapterId and version

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Adapters` | list<[Adapter](shapes-1.md#adapter)> | yes | length 1..100 | A list of adapters to be used when analyzing the specified document. |

### AnalyzeIDDetections

- Kind: structure
- Used to contain the information detected by an AnalyzeID operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Text` | string | yes |  | Text of either the normalized field or value associated with it. |
| `NormalizedValue` | [NormalizedValue](shapes-1.md#normalizedvalue) | no |  | Only returned for dates, returns the type of value detected and the date written in a more machine readable way. |
| `Confidence` | float | no | range 0..100 | The confidence score of the detected text. |

### AutoUpdate

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### BadDocumentException

- Kind: structure (error, client)
- Amazon Textract isn't able to read the document. For more information on the document limits in Amazon Textract, see [Hard limits](https://docs.aws.amazon.com/textract/latest/dg/limits.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Code` | string | no |  |  |

### Block

- Kind: structure
- A `Block` represents items that are recognized in a document within a group of pixels close to each other. The information returned in a `Block` object depends on the type of operation. In text detection for documents (for example DetectDocumentText), you get information about the detected words and lines of text. In text analysis (for example AnalyzeDocument), you can also get information about the fields, tables, and selection elements that are detected in the document.<br>An array of `Block` objects is returned by both synchronous and asynchronous operations. In synchronous operations, such as DetectDocumentText, the array of `Block` objects is the entire set of results. In asynchronous operations, such as GetDocumentAnalysis, the array is returned over one or more responses.<br>For more information, see [How Amazon Textract Works](https://docs.aws.amazon.com/textract/latest/dg/how-it-works.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BlockType` | [BlockType](shapes-1.md#blocktype) | no |  | The type of text item that's recognized. In operations for text detection, the following types are returned:<br>- PAGE - Contains a list of the LINE `Block` objects that are detected on a document page.<br>- WORD - A word detected on a document page. A word is one or more ISO basic Latin script characters that aren't separated by spaces.<br>- LINE - A string of space-delimited, contiguous words that are detected on a document page.<br>In text analysis operations, the following types are returned:<br>- PAGE - Contains a list of child `Block` objects that are detected on a document page.<br>- KEY_VALUE_SET - Stores the KEY and VALUE `Block` objects for linked text that's detected on a document page. Use the `EntityType` field to determine if a KEY_VALUE_SET object is a KEY `Block` object or a VALUE `Block` object.<br>- WORD - A word that's detected on a document page. A word is one or more ISO basic Latin script characters that aren't separated by spaces.<br>- LINE - A string of tab-delimited, contiguous words that are detected on a document page.<br>- TABLE - A table that's detected on a document page. A table is grid-based information with two or more rows or columns, with a cell span of one row and one column each.<br>- TABLE_TITLE - The title of a table. A title is typically a line of text above or below a table, or embedded as the first row of a table.<br>- TABLE_FOOTER - The footer associated with a table. A footer is typically a line or lines of text below a table or embedded as the last row of a table.<br>- CELL - A cell within a detected table. The cell is the parent of the block that contains the text in the cell.<br>- MERGED_CELL - A cell in a table whose content spans more than one row or column. The `Relationships` array for this cell contain data from individual cells.<br>- SELECTION_ELEMENT - A selection element such as an option button (radio button) or a check box that's detected on a document page. Use the value of `SelectionStatus` to determine the status of the selection element.<br>- SIGNATURE - The location and confidence score of a signature detected on a document page. Can be returned as part of a Key-Value pair or a detected cell.<br>- QUERY - A question asked during the call of AnalyzeDocument. Contains an alias and an ID that attaches it to its answer.<br>- QUERY_RESULT - A response to a question asked during the call of analyze document. Comes with an alias and ID for ease of locating in a response. Also contains location and confidence score.<br>The following BlockTypes are only returned for Amazon Textract Layout.<br>- `LAYOUT_TITLE` - The main title of the document.<br>- `LAYOUT_HEADER` - Text located in the top margin of the document.<br>- `LAYOUT_FOOTER` - Text located in the bottom margin of the document.<br>- `LAYOUT_SECTION_HEADER` - The titles of sections within a document.<br>- `LAYOUT_PAGE_NUMBER` - The page number of the documents.<br>- `LAYOUT_LIST` - Any information grouped together in list form.<br>- `LAYOUT_FIGURE` - Indicates the location of an image in a document.<br>- `LAYOUT_TABLE` - Indicates the location of a table in the document.<br>- `LAYOUT_KEY_VALUE` - Indicates the location of form key-values in a document.<br>- `LAYOUT_TEXT` - Text that is present typically as a part of paragraphs in documents. |
| `Confidence` | float | no | range 0..100 | The confidence score that Amazon Textract has in the accuracy of the recognized text and the accuracy of the geometry points around the recognized text. |
| `Text` | string | no |  | The word or line of text that's recognized by Amazon Textract. |
| `TextType` | [TextType](shapes-1.md#texttype) | no |  | The kind of text that Amazon Textract has detected. Can check for handwritten text and printed text. |
| `RowIndex` | integer | no | range 0.. | The row in which a table cell is located. The first row position is 1. `RowIndex` isn't returned by `DetectDocumentText` and `GetDocumentTextDetection`. |
| `ColumnIndex` | integer | no | range 0.. | The column in which a table cell appears. The first column position is 1. `ColumnIndex` isn't returned by `DetectDocumentText` and `GetDocumentTextDetection`. |
| `RowSpan` | integer | no | range 0.. | The number of rows that a table cell spans. `RowSpan` isn't returned by `DetectDocumentText` and `GetDocumentTextDetection`. |
| `ColumnSpan` | integer | no | range 0.. | The number of columns that a table cell spans. `ColumnSpan` isn't returned by `DetectDocumentText` and `GetDocumentTextDetection`. |
| `Geometry` | [Geometry](shapes-1.md#geometry) | no |  | The location of the recognized text on the image. It includes an axis-aligned, coarse bounding box that surrounds the text, and a finer-grain polygon for more accurate spatial information. |
| `Id` | string | no | pattern `\S` | The identifier for the recognized text. The identifier is only unique for a single operation. |
| `Relationships` | list<[Relationship](shapes-1.md#relationship)> | no |  | A list of relationship objects that describe how blocks are related to each other. For example, a LINE block object contains a CHILD relationship type with the WORD blocks that make up the line of text. There aren't Relationship objects in the list for relationships that don't exist, such as when the current block has no child blocks. |
| `EntityTypes` | list<[EntityType](shapes-1.md#entitytype)> | no |  | The type of entity.<br>The following entity types can be returned by FORMS analysis:<br>- KEY - An identifier for a field on the document.<br>- VALUE - The field text.<br>The following entity types can be returned by TABLES analysis:<br>- COLUMN_HEADER - Identifies a cell that is a header of a column.<br>- TABLE_TITLE - Identifies a cell that is a title within the table.<br>- TABLE_SECTION_TITLE - Identifies a cell that is a title of a section within a table. A section title is a cell that typically spans an entire row above a section.<br>- TABLE_FOOTER - Identifies a cell that is a footer of a table.<br>- TABLE_SUMMARY - Identifies a summary cell of a table. A summary cell can be a row of a table or an additional, smaller table that contains summary information for another table.<br>- STRUCTURED_TABLE - Identifies a table with column headers where the content of each row corresponds to the headers.<br>- SEMI_STRUCTURED_TABLE - Identifies a non-structured table.<br>`EntityTypes` isn't returned by `DetectDocumentText` and `GetDocumentTextDetection`. |
| `SelectionStatus` | [SelectionStatus](shapes-1.md#selectionstatus) | no |  | The selection status of a selection element, such as an option button or check box. |
| `Page` | integer | no | range 0.. | The page on which a block was detected. `Page` is returned by synchronous and asynchronous operations. Page values greater than 1 are only returned for multipage documents that are in PDF or TIFF format. A scanned image (JPEG/PNG) provided to an asynchronous operation, even if it contains multiple document pages, is considered a single-page document. This means that for scanned images the value of `Page` is always 1. |
| `Query` | [Query](shapes-1.md#query) | no |  |  |

### BlockType

- Kind: enum

| Value | Description |
|---|---|
| `KEY_VALUE_SET` |  |
| `PAGE` |  |
| `LINE` |  |
| `WORD` |  |
| `TABLE` |  |
| `CELL` |  |
| `SELECTION_ELEMENT` |  |
| `MERGED_CELL` |  |
| `TITLE` |  |
| `QUERY` |  |
| `QUERY_RESULT` |  |
| `SIGNATURE` |  |
| `TABLE_TITLE` |  |
| `TABLE_FOOTER` |  |
| `LAYOUT_TEXT` |  |
| `LAYOUT_TITLE` |  |
| `LAYOUT_HEADER` |  |
| `LAYOUT_FOOTER` |  |
| `LAYOUT_SECTION_HEADER` |  |
| `LAYOUT_PAGE_NUMBER` |  |
| `LAYOUT_LIST` |  |
| `LAYOUT_FIGURE` |  |
| `LAYOUT_TABLE` |  |
| `LAYOUT_KEY_VALUE` |  |

### BlueprintFilter

- Kind: structure
- A filter used to limit results to a specific blueprint, and optionally a specific version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BlueprintArn` | string | yes | length 1..128; pattern `^arn:aws(\|-cn\|-iso\|-iso-[a-z]\|-us-gov):textract:[a-zA-Z0-9-]*:(aws\|[0-9]{12}):blueprint/(public-[a-zA-Z0-9-_]{1,30}\|[a-zA-Z0-9-]{12,36})$` | The Amazon Resource Name (ARN) of the blueprint to filter by. |
| `BlueprintVersion` | string | no | length 1..128; pattern `^[0-9]*$` | The version of the blueprint to filter by. |

### BlueprintItem

- Kind: structure
- Associates a blueprint, and optionally a specific blueprint version, with a project for custom output extraction.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BlueprintArn` | string | yes | length 1..128; pattern `^arn:aws(\|-cn\|-iso\|-iso-[a-z]\|-us-gov):textract:[a-zA-Z0-9-]*:(aws\|[0-9]{12}):blueprint/(public-[a-zA-Z0-9-_]{1,30}\|[a-zA-Z0-9-]{12,36})$` | The Amazon Resource Name (ARN) of the blueprint. |
| `BlueprintVersion` | string | no | length 1..128; pattern `^[0-9]*$` | The version of the blueprint. If omitted, the latest version is used. |

### BlueprintSummary

- Kind: structure
- A summary of a blueprint, returned in the results of `ListBlueprints`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BlueprintArn` | string | yes | length 1..128; pattern `^arn:aws(\|-cn\|-iso\|-iso-[a-z]\|-us-gov):textract:[a-zA-Z0-9-]*:(aws\|[0-9]{12}):blueprint/(public-[a-zA-Z0-9-_]{1,30}\|[a-zA-Z0-9-]{12,36})$` | The Amazon Resource Name (ARN) of the blueprint. |
| `BlueprintName` | string | no | length 1..128; pattern `^[a-zA-Z0-9-_]+$` | The name of the blueprint. |
| `BlueprintVersion` | string | no | length 1..128; pattern `^[0-9]*$` | The version of the blueprint. |
| `ResourceOwner` | [ResourceOwner](shapes-1.md#resourceowner) | no |  | Whether the blueprint is owned by your account or provided by Amazon Textract. |
| `CreationTime` | timestamp | yes |  | The date and time that the blueprint was created. |
| `LastModifiedTime` | timestamp | no |  | The date and time that the blueprint was last modified. |

### BoundingBox

- Kind: structure
- The bounding box around the detected page, text, key-value pair, table, table cell, or selection element on a document page. The `left` (x-coordinate) and `top` (y-coordinate) are coordinates that represent the top and left sides of the bounding box. Note that the upper-left corner of the image is the origin (0,0).<br>The `top` and `left` values returned are ratios of the overall document page size. For example, if the input image is 700 x 200 pixels, and the top-left coordinate of the bounding box is 350 x 50 pixels, the API returns a `left` value of 0.5 (350/700) and a `top` value of 0.25 (50/200).<br>The `width` and `height` values represent the dimensions of the bounding box as a ratio of the overall document page dimension. For example, if the document page size is 700 x 200 pixels, and the bounding box width is 70 pixels, the width returned is 0.1.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Width` | float | no | model default `0` | The width of the bounding box as a ratio of the overall document page width. |
| `Height` | float | no | model default `0` | The height of the bounding box as a ratio of the overall document page height. |
| `Left` | float | no | model default `0` | The left coordinate of the bounding box as a ratio of overall document page width. |
| `Top` | float | no | model default `0` | The top coordinate of the bounding box as a ratio of overall document page height. |

### BoundingBoxConfiguration

- Kind: structure
- Controls whether bounding box geometry is returned in the extraction output.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `State` | [State](shapes-1.md#state) | yes |  | Set to `ENABLED` to return bounding box geometry, or `DISABLED` to omit it. |

### ConflictException

- Kind: structure (error, client)
- Updating or deleting a resource can cause an inconsistent state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Code` | string | no |  |  |

### ContentClassifier

- Kind: enum

| Value | Description |
|---|---|
| `FreeOfPersonallyIdentifiableInformation` |  |
| `FreeOfAdultContent` |  |

### CustomConfiguration

- Kind: structure
- Associates blueprints with a project to produce custom structured output. A fallback blueprint can be supplied for documents that do not match a primary blueprint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Blueprints` | list<[BlueprintItem](shapes-1.md#blueprintitem)> | yes | length 0..1000 | The blueprints used to extract custom structured output. |
| `FallbackBlueprints` | list<[BlueprintItem](shapes-1.md#blueprintitem)> | no | length 0..1 | The blueprint used when a document does not match any of the primary blueprints. Requires at least one blueprint in `Blueprints`. |

### DetectedSignature

- Kind: structure
- A structure that holds information regarding a detected signature on a page.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Page` | integer | no | range 0.. | The page a detected signature was found on. |

### Document

- Kind: structure
- The input document, either as bytes or as an S3 object.<br>You pass image bytes to an Amazon Textract API operation by using the `Bytes` property. For example, you would use the `Bytes` property to pass a document loaded from a local file system. Image bytes passed by using the `Bytes` property must be base64 encoded. Your code might not need to encode document file bytes if you're using an AWS SDK to call Amazon Textract API operations.<br>You pass images stored in an S3 bucket to an Amazon Textract API operation by using the `S3Object` property. Documents stored in an S3 bucket don't need to be base64 encoded.<br>The AWS Region for the S3 bucket that contains the S3 object must match the AWS Region that you use for Amazon Textract operations.<br>If you use the AWS CLI to call Amazon Textract operations, passing image bytes using the Bytes property isn't supported. You must first upload the document to an Amazon S3 bucket, and then call the operation using the S3Object property.<br>For Amazon Textract to process an S3 object, the user must have permission to access the S3 object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Bytes` | blob | no | length 1..10485760 | A blob of base64-encoded document bytes. The maximum size of a document that's provided in a blob of bytes is 5 MB. The document bytes must be in PNG or JPEG format.<br>If you're using an AWS SDK to call Amazon Textract, you might not need to base64-encode image bytes passed using the `Bytes` field. |
| `S3Object` | [S3Object](shapes-1.md#s3object) | no |  | Identifies an S3 object as the document source. The maximum size of a document that's stored in an S3 bucket is 5 MB. |

### DocumentGroup

- Kind: structure
- Summary information about documents grouped by the same document type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no | pattern `\S` | The type of document that Amazon Textract has detected. See [Analyze Lending Response Objects](https://docs.aws.amazon.com/textract/latest/dg/lending-response-objects.html) for a list of all types returned by Textract. |
| `SplitDocuments` | list<[SplitDocument](shapes-1.md#splitdocument)> | no |  | An array that contains information about the pages of a document, defined by logical boundary. |
| `DetectedSignatures` | list<[DetectedSignature](shapes-1.md#detectedsignature)> | no |  | A list of the detected signatures found in a document group. |
| `UndetectedSignatures` | list<[UndetectedSignature](shapes-1.md#undetectedsignature)> | no |  | A list of any expected signatures not found in a document group. |

### DocumentLocation

- Kind: structure
- The Amazon S3 bucket that contains the document to be processed. It's used by asynchronous operations.<br>The input document can be an image file in JPEG or PNG format. It can also be a file in PDF format.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Object` | [S3Object](shapes-1.md#s3object) | no |  | The Amazon S3 bucket that contains the input document. |

### DocumentMetadata

- Kind: structure
- Information about the input document.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Pages` | integer | no | range 0.. | The number of pages that are detected in the document. |

### DocumentTooLargeException

- Kind: structure (error, client)
- The document can't be processed because it's too large. The maximum document size for synchronous operations 10 MB. The maximum document size for asynchronous operations is 500 MB for PDF files.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Code` | string | no |  |  |

### EncryptionConfiguration

- Kind: structure
- Specifies the AWS Key Management Service (AWS KMS) key and encryption context used to encrypt a resource at rest. When omitted, Amazon Textract encrypts the resource using an AWS owned key.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KmsKeyId` | string | yes | length 0..2048; pattern `^([A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,2047})?$` | The identifier of the AWS KMS key to use for encryption. This can be a key ID, key ARN, alias name, or alias ARN. |
| `KmsEncryptionContext` | map<string, string> | no | length 0..10 | A set of key-value pairs that Amazon Textract includes as the AWS KMS encryption context when encrypting and decrypting the resource.<br>On `UpdateProject` and `UpdateBlueprint`, this member is the one exception to replacing a supplied configuration whole. If you omit it, the stored encryption context is kept. To clear a custom encryption context, specify an empty map (`{}`). |

### EntityType

- Kind: enum

| Value | Description |
|---|---|
| `KEY` |  |
| `VALUE` |  |
| `COLUMN_HEADER` |  |
| `TABLE_TITLE` |  |
| `TABLE_FOOTER` |  |
| `TABLE_SECTION_TITLE` |  |
| `TABLE_SUMMARY` |  |
| `STRUCTURED_TABLE` |  |
| `SEMI_STRUCTURED_TABLE` |  |

### EvaluationMetric

- Kind: structure
- The evaluation metrics (F1 score, Precision, and Recall) for an adapter version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `F1Score` | float | no | model default `0` | The F1 score for an adapter version. |
| `Precision` | float | no | model default `0` | The Precision score for an adapter version. |
| `Recall` | float | no | model default `0` | The Recall score for an adapter version. |

### EventBridgeConfiguration

- Kind: structure
- Event bus settings for a job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `State` | [State](shapes-1.md#state) | yes |  | Set to `ENABLED` to send events to an event bus, or `DISABLED` to not send them. |

### ExpenseCurrency

- Kind: structure
- Returns the kind of currency detected.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | string | no |  | Currency code for detected currency. the current supported codes are:<br>- USD<br>- EUR<br>- GBP<br>- CAD<br>- INR<br>- JPY<br>- CHF<br>- AUD<br>- CNY<br>- BZR<br>- SEK<br>- HKD |
| `Confidence` | float | no | range 0..100 | Percentage confideence in the detected currency. |

### ExpenseDetection

- Kind: structure
- An object used to store information about the Value or Label detected by Amazon Textract.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Text` | string | no |  | The word or line of text recognized by Amazon Textract |
| `Geometry` | [Geometry](shapes-1.md#geometry) | no |  |  |
| `Confidence` | float | no | range 0..100 | The confidence in detection, as a percentage |

### ExpenseDocument

- Kind: structure
- The structure holding all the information returned by AnalyzeExpense

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExpenseIndex` | integer | no | range 0.. | Denotes which invoice or receipt in the document the information is coming from. First document will be 1, the second 2, and so on. |
| `SummaryFields` | list<[ExpenseField](shapes-1.md#expensefield)> | no |  | Any information found outside of a table by Amazon Textract. |
| `LineItemGroups` | list<[LineItemGroup](shapes-1.md#lineitemgroup)> | no |  | Information detected on each table of a document, seperated into `LineItems`. |
| `Blocks` | list<[Block](shapes-1.md#block)> | no |  | This is a block object, the same as reported when DetectDocumentText is run on a document. It provides word level recognition of text. |

### ExpenseField

- Kind: structure
- Breakdown of detected information, seperated into the catagories Type, LabelDetection, and ValueDetection

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [ExpenseType](shapes-1.md#expensetype) | no |  | The implied label of a detected element. Present alongside LabelDetection for explicit elements. |
| `LabelDetection` | [ExpenseDetection](shapes-1.md#expensedetection) | no |  | The explicitly stated label of a detected element. |
| `ValueDetection` | [ExpenseDetection](shapes-1.md#expensedetection) | no |  | The value of a detected element. Present in explicit and implicit elements. |
| `PageNumber` | integer | no | range 0.. | The page number the value was detected on. |
| `Currency` | [ExpenseCurrency](shapes-1.md#expensecurrency) | no |  | Shows the kind of currency, both the code and confidence associated with any monatary value detected. |
| `GroupProperties` | list<[ExpenseGroupProperty](shapes-1.md#expensegroupproperty)> | no |  | Shows which group a response object belongs to, such as whether an address line belongs to the vendor's address or the recipent's address. |

### ExpenseGroupProperty

- Kind: structure
- Shows the group that a certain key belongs to. This helps differentiate between names and addresses for different organizations, that can be hard to determine via JSON response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Types` | list<string> | no |  | Informs you on whether the expense group is a name or an address. |
| `Id` | string | no |  | Provides a group Id number, which will be the same for each in the group. |

### ExpenseType

- Kind: structure
- An object used to store information about the Type detected by Amazon Textract.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Text` | string | no |  | The word or line of text detected by Amazon Textract. |
| `Confidence` | float | no | range 0..100 | The confidence of accuracy, as a percentage. |

### Extraction

- Kind: structure
- Contains information extracted by an analysis operation after using StartLendingAnalysis.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LendingDocument` | [LendingDocument](shapes-1.md#lendingdocument) | no |  | Holds the structured data returned by AnalyzeDocument for lending documents. |
| `ExpenseDocument` | [ExpenseDocument](shapes-1.md#expensedocument) | no |  |  |
| `IdentityDocument` | [IdentityDocument](shapes-1.md#identitydocument) | no |  |  |

### ExtractionConfiguration

- Kind: structure
- Controls how Amazon Textract extracts content from a document, including whether bounding boxes are returned, the granularity of extraction, and the output format.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BoundingBox` | [BoundingBoxConfiguration](shapes-1.md#boundingboxconfiguration) | yes |  | Controls whether bounding box geometry is included in the extraction output. |
| `Granularity` | [ExtractionGranularity](shapes-1.md#extractiongranularity) | yes |  | Controls the granularity levels at which content is extracted. |
| `OutputFormat` | [OutputFormat](shapes-1.md#outputformat) | yes |  | Controls the format of the extraction output. |

### ExtractionGranularity

- Kind: structure
- Specifies the granularity levels at which Amazon Textract extracts content from a document.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Types` | list<[ExtractionGranularityType](shapes-1.md#extractiongranularitytype)> | no | length 1..5 | The granularity levels at which Amazon Textract extracts content, from the whole document down to individual lines of text. Each type can appear only once. |

### ExtractionGranularityType

- Kind: enum

| Value | Description |
|---|---|
| `DOCUMENT` |  |
| `PAGE` |  |
| `ELEMENT` |  |
| `WORD` |  |
| `LINE` |  |

### FeatureType

- Kind: enum

| Value | Description |
|---|---|
| `TABLES` |  |
| `FORMS` |  |
| `QUERIES` |  |
| `SIGNATURES` |  |
| `LAYOUT` |  |

### FigureCaptionConfiguration

- Kind: structure
- Controls whether generative captions are produced for figures detected in the document.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `State` | [State](shapes-1.md#state) | yes |  | Set to `ENABLED` to produce figure captions, or `DISABLED` to omit them. |

### GenerativeConfiguration

- Kind: structure
- Controls the generative capabilities applied during a document insights job, such as summarization and figure captioning.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Summarization` | [SummarizationConfiguration](shapes-1.md#summarizationconfiguration) | no |  | Controls whether a generative summary of the document is produced. If you omit it, no summary is produced. |
| `FigureCaption` | [FigureCaptionConfiguration](shapes-1.md#figurecaptionconfiguration) | no |  | Controls whether generative captions are produced for figures detected in the document. If you omit it, no figure captions are produced. |

### Geometry

- Kind: structure
- Information about where the following items are located on a document page: detected page, text, key-value pairs, tables, table cells, and selection elements.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BoundingBox` | [BoundingBox](shapes-1.md#boundingbox) | no |  | An axis-aligned coarse representation of the location of the recognized item on the document page. |
| `Polygon` | list<[Point](shapes-1.md#point)> | no |  | Within the bounding box, a fine-grained polygon around the recognized item. |
| `RotationAngle` | float | no |  | Provides a numerical value corresponding to the rotation of the WORD block. Possible values are 0, 90, 180, and 270. |

### HumanLoopActivationOutput

- Kind: structure
- Shows the results of the human in the loop evaluation. If there is no HumanLoopArn, the input did not trigger human review.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HumanLoopArn` | string | no | length 0..256 | The Amazon Resource Name (ARN) of the HumanLoop created. |
| `HumanLoopActivationReasons` | list<string> | no | length 1.. | Shows if and why human review was needed. |
| `HumanLoopActivationConditionsEvaluationResults` | string | no | length 0..10240 | Shows the result of condition evaluations, including those conditions which activated a human review. |

### HumanLoopConfig

- Kind: structure
- Sets up the human review workflow the document will be sent to if one of the conditions is met. You can also set certain attributes of the image before review.<br>Note:<br>Amazon Textract uses Amazon Augmented AI (A2I) to run the human review workflows that you specify in `HumanLoopConfig`. A2I entered maintenance mode in July 2026 and no longer accepts new customers. If your account is not an existing A2I customer, requests fail with an `InvalidParameterException`. For more information, see [AWS service availability](https://aws.amazon.com/about-aws/whats-new/2026/06/aws-service-availability/). If you're an existing A2I customer but receive this error, contact AWS Support and request assistance from the A2I team.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HumanLoopName` | string | yes | length 1..63; pattern `^[a-z0-9](-*[a-z0-9])*$` | The name of the human workflow used for this image. This should be kept unique within a region. |
| `FlowDefinitionArn` | string | yes | length 0..256 | The Amazon Resource Name (ARN) of the flow definition. |
| `DataAttributes` | [HumanLoopDataAttributes](shapes-1.md#humanloopdataattributes) | no |  | Sets attributes of the input data. |

### HumanLoopDataAttributes

- Kind: structure
- Allows you to set attributes of the image. Currently, you can declare an image as free of personally identifiable information and adult content.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContentClassifiers` | list<[ContentClassifier](shapes-1.md#contentclassifier)> | no | length 0..256 | Sets whether the input image is free of personally identifiable information or adult content. |

### HumanLoopQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- Indicates you have exceeded the maximum number of active human in the loop workflows available

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceType` | string | no |  | The resource type. |
| `QuotaCode` | string | no |  | The quota code. |
| `ServiceCode` | string | no |  | The service code. |
| `Message` | string | no |  |  |
| `Code` | string | no |  |  |

### IdempotentParameterMismatchException

- Kind: structure (error, client)
- A `ClientRequestToken` input parameter was reused with an operation, but at least one of the other input parameters is different from the previous call to the operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Code` | string | no |  |  |

### IdentityDocument

- Kind: structure
- The structure that lists each document processed in an AnalyzeID operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DocumentIndex` | integer | no | range 0.. | Denotes the placement of a document in the IdentityDocument list. The first document is marked 1, the second 2 and so on. |
| `IdentityDocumentFields` | list<[IdentityDocumentField](shapes-1.md#identitydocumentfield)> | no |  | The structure used to record information extracted from identity documents. Contains both normalized field and value of the extracted text. |
| `Blocks` | list<[Block](shapes-1.md#block)> | no |  | Individual word recognition, as returned by document detection. |

### IdentityDocumentField

- Kind: structure
- Structure containing both the normalized type of the extracted information and the text associated with it. These are extracted as Type and Value respectively.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [AnalyzeIDDetections](shapes-1.md#analyzeiddetections) | no |  |  |
| `ValueDetection` | [AnalyzeIDDetections](shapes-1.md#analyzeiddetections) | no |  |  |

### InputConfiguration

- Kind: structure
- The Amazon S3 location of the input document for a document insights job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Uri` | string | yes | length 1..1024; pattern `^s3://[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9](/.*)?$` | The Amazon S3 URI of the input document. |

### InternalServerError

- Kind: structure (error, server)
- Amazon Textract experienced a service issue. Try your call again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Code` | string | no |  |  |

### InvalidJobIdException

- Kind: structure (error, client)
- An invalid job identifier was passed to an asynchronous analysis operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Code` | string | no |  |  |

### InvalidKMSKeyException

- Kind: structure (error, client)
- Indicates you do not have decrypt permissions with the KMS key entered, or the KMS key was entered incorrectly.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Code` | string | no |  |  |

### InvalidParameterException

- Kind: structure (error, client)
- An input parameter violated a constraint. For example, in synchronous operations, an `InvalidParameterException` exception occurs when neither of the `S3Object` or `Bytes` values are supplied in the `Document` request parameter. Validate your parameter before calling the API operation again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Code` | string | no |  |  |

### InvalidS3ObjectException

- Kind: structure (error, client)
- Amazon Textract is unable to access the S3 object that's specified in the request. for more information, [Configure Access to Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/dev/s3-access-control.html) For troubleshooting information, see [Troubleshooting Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/dev/troubleshooting.html)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Code` | string | no |  |  |

### JobStatus

- Kind: enum

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `SUCCEEDED` |  |
| `FAILED` |  |
| `PARTIAL_SUCCESS` |  |

### LendingDetection

- Kind: structure
- The results extracted for a lending document.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Text` | string | no |  | The text extracted for a detected value in a lending document. |
| `SelectionStatus` | [SelectionStatus](shapes-1.md#selectionstatus) | no |  | The selection status of a selection element, such as an option button or check box. |
| `Geometry` | [Geometry](shapes-1.md#geometry) | no |  |  |
| `Confidence` | float | no | range 0..100 | The confidence level for the text of a detected value in a lending document. |

### LendingDocument

- Kind: structure
- Holds the structured data returned by AnalyzeDocument for lending documents.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LendingFields` | list<[LendingField](shapes-1.md#lendingfield)> | no |  | An array of LendingField objects. |
| `SignatureDetections` | list<[SignatureDetection](shapes-1.md#signaturedetection)> | no |  | A list of signatures detected in a lending document. |

### LendingField

- Kind: structure
- Holds the normalized key-value pairs returned by AnalyzeDocument, including the document type, detected text, and geometry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  | The type of the lending document. |
| `KeyDetection` | [LendingDetection](shapes-1.md#lendingdetection) | no |  |  |
| `ValueDetections` | list<[LendingDetection](shapes-1.md#lendingdetection)> | no |  | An array of LendingDetection objects. |

### LendingResult

- Kind: structure
- Contains the detections for each page analyzed through the Analyze Lending API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Page` | integer | no | range 0.. | The page number for a page, with regard to whole submission. |
| `PageClassification` | [PageClassification](shapes-1.md#pageclassification) | no |  | The classifier result for a given page. |
| `Extractions` | list<[Extraction](shapes-1.md#extraction)> | no |  | An array of Extraction to hold structured data. e.g. normalized key value pairs instead of raw OCR detections . |

### LendingSummary

- Kind: structure
- Contains information regarding DocumentGroups and UndetectedDocumentTypes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DocumentGroups` | list<[DocumentGroup](shapes-1.md#documentgroup)> | no |  | Contains an array of all DocumentGroup objects. |
| `UndetectedDocumentTypes` | list<string> | no |  | UndetectedDocumentTypes. |

### LimitExceededException

- Kind: structure (error, client)
- An Amazon Textract service limit was exceeded. For example, if you start too many asynchronous jobs concurrently, calls to start operations (`StartDocumentTextDetection`, for example) raise a LimitExceededException exception (HTTP status code: 400) until the number of concurrently running jobs is below the Amazon Textract service limit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Code` | string | no |  |  |

### LineItemFields

- Kind: structure
- A structure that holds information about the different lines found in a document's tables.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LineItemExpenseFields` | list<[ExpenseField](shapes-1.md#expensefield)> | no |  | ExpenseFields used to show information from detected lines on a table. |

### LineItemGroup

- Kind: structure
- A grouping of tables which contain LineItems, with each table identified by the table's `LineItemGroupIndex`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LineItemGroupIndex` | integer | no | range 0.. | The number used to identify a specific table in a document. The first table encountered will have a LineItemGroupIndex of 1, the second 2, etc. |
| `LineItems` | list<[LineItemFields](shapes-1.md#lineitemfields)> | no |  | The breakdown of information on a particular line of a table. |

### NormalizedValue

- Kind: structure
- Contains information relating to dates in a document, including the type of value, and the value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | string | no |  | The value of the date, written as Year-Month-DayTHour:Minute:Second. |
| `ValueType` | [ValueType](shapes-1.md#valuetype) | no |  | The normalized type of the value detected. In this case, DATE. |

### NotificationChannel

- Kind: structure
- The Amazon Simple Notification Service (Amazon SNS) topic to which Amazon Textract publishes the completion status of an asynchronous document operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SNSTopicArn` | string | yes | length 20..1024; pattern `^(^arn:([a-z\d-]+):sns:[a-zA-Z\d-]{1,20}:\w{12}:.+$)$` | The Amazon SNS topic that Amazon Textract posts the completion status to. |
| `RoleArn` | string | yes | length 20..2048; pattern `^arn:([a-z\d-]+):iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of an IAM role that gives Amazon Textract publishing permissions to the Amazon SNS topic. |

### NotificationConfiguration

- Kind: structure
- Notification settings for a job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventBridgeConfiguration` | [EventBridgeConfiguration](shapes-1.md#eventbridgeconfiguration) | yes |  | Event bus settings. |

### OutputAdditionalFileFormat

- Kind: structure
- Controls whether an additional file format is produced alongside the primary extraction output.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `State` | [State](shapes-1.md#state) | yes |  | Set to `ENABLED` to produce an additional file format, or `DISABLED` to omit it. |

### OutputConfig

- Kind: structure
- Sets whether or not your output will go to a user created bucket. Used to set the name of the bucket, and the prefix on the output file.<br>`OutputConfig` is an optional parameter which lets you adjust where your output will be placed. By default, Amazon Textract will store the results internally and can only be accessed by the Get API operations. With `OutputConfig` enabled, you can set the name of the bucket the output will be sent to the file prefix of the results where you can download your results. Additionally, you can set the `KMSKeyID` parameter to a customer master key (CMK) to encrypt your output. Without this parameter set Amazon Textract will encrypt server-side using the AWS managed CMK for Amazon S3.<br>Decryption of Customer Content is necessary for processing of the documents by Amazon Textract. If your account is opted out under an AI services opt out policy then all unencrypted Customer Content is immediately and permanently deleted after the Customer Content has been processed by the service. No copy of of the output is retained by Amazon Textract. For information about how to opt out, see [Managing AI services opt-out policy.](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_ai-opt-out.html)<br>For more information on data privacy, see the [Data Privacy FAQ](https://aws.amazon.com/compliance/data-privacy-faq/).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Bucket` | string | yes | length 3..255; pattern `^[0-9A-Za-z\.\-_]*$` | The name of the bucket your output will go to. |
| `S3Prefix` | string | no | length 1..1024; pattern `\S` | The prefix of the object key that the output will be saved to. When not enabled, the prefix will be “textract_output". |

### OutputConfiguration

- Kind: structure
- The Amazon S3 location where the results of a document insights job are written.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Uri` | string | yes | length 1..1024; pattern `^s3://[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9](/.*)?$` | The Amazon S3 URI where the analysis results are written. |

### OutputFormat

- Kind: structure
- Controls the format of the extraction output, including the text format and any additional file formats.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AdditionalFileFormat` | [OutputAdditionalFileFormat](shapes-1.md#outputadditionalfileformat) | yes |  | Controls whether an additional file format is produced alongside the primary output. |
| `TextFormat` | [OutputTextFormat](shapes-1.md#outputtextformat) | yes |  | Controls the text formats produced in the extraction output. |

### OutputTextFormat

- Kind: structure
- Specifies the text formats produced in the extraction output.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Types` | list<[OutputTextFormatType](shapes-1.md#outputtextformattype)> | no | length 1..4 | The text formats produced in the extraction output. Each type can appear only once, and `CSV` can't be the only type. |

### OutputTextFormatType

- Kind: enum

| Value | Description |
|---|---|
| `PLAIN_TEXT` |  |
| `MARKDOWN` |  |
| `HTML` |  |
| `CSV` |  |

### PIIEntitiesConfiguration

- Kind: structure
- Specifies which personally identifiable information (PII) entity types to detect and how to mask them.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PiiEntityTypes` | list<[PIIEntityType](shapes-1.md#piientitytype)> | yes | length 1..32 | The list of PII entity types to detect. Each type can appear only once. |
| `RedactionMaskMode` | [PIIRedactionMaskMode](shapes-1.md#piiredactionmaskmode) | yes |  | How detected PII is masked in the redacted output. |

### PIIEntityType

- Kind: enum

| Value | Description |
|---|---|
| `ALL` |  |
| `ADDRESS` |  |
| `AGE` |  |
| `NAME` |  |
| `EMAIL` |  |
| `PHONE` |  |
| `USERNAME` |  |
| `PASSWORD` |  |
| `DRIVER_ID` |  |
| `LICENSE_PLATE` |  |
| `VEHICLE_IDENTIFICATION_NUMBER` |  |
| `CREDIT_DEBIT_CARD_CVV` |  |
| `CREDIT_DEBIT_CARD_EXPIRY` |  |
| `CREDIT_DEBIT_CARD_NUMBER` |  |
| `PIN` |  |
| `INTERNATIONAL_BANK_ACCOUNT_NUMBER` |  |
| `SWIFT_CODE` |  |
| `IP_ADDRESS` |  |
| `MAC_ADDRESS` |  |
| `URL` |  |
| `AWS_ACCESS_KEY` |  |
| `AWS_SECRET_KEY` |  |
| `US_BANK_ACCOUNT_NUMBER` |  |
| `US_BANK_ROUTING_NUMBER` |  |
| `US_INDIVIDUAL_TAX_IDENTIFICATION_NUMBER` |  |
| `US_PASSPORT_NUMBER` |  |
| `US_SOCIAL_SECURITY_NUMBER` |  |
| `CA_HEALTH_NUMBER` |  |
| `CA_SOCIAL_INSURANCE_NUMBER` |  |
| `UK_NATIONAL_HEALTH_SERVICE_NUMBER` |  |
| `UK_NATIONAL_INSURANCE_NUMBER` |  |
| `UK_UNIQUE_TAXPAYER_REFERENCE_NUMBER` |  |

### PIIRedactionMaskMode

- Kind: enum

| Value | Description |
|---|---|
| `PII` |  |
| `ENTITY_TYPE` |  |

### PageClassification

- Kind: structure
- The class assigned to a Page object detected in an input document. Contains information regarding the predicted type/class of a document's page and the page number that the Page object was detected on.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PageType` | list<[Prediction](shapes-1.md#prediction)> | yes |  | The class, or document type, assigned to a detected Page object. The class, or document type, assigned to a detected Page object. |
| `PageNumber` | list<[Prediction](shapes-1.md#prediction)> | yes |  | The page number the value was detected on, relative to Amazon Textract's starting position. |

### Point

- Kind: structure
- The X and Y coordinates of a point on a document page. The X and Y values that are returned are ratios of the overall document page size. For example, if the input document is 700 x 200 and the operation returns X=0.5 and Y=0.25, then the point is at the (350,50) pixel coordinate on the document page.<br>An array of `Point` objects, `Polygon`, is returned by DetectDocumentText. `Polygon` represents a fine-grained polygon around detected text. For more information, see Geometry in the Amazon Textract Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `X` | float | no | model default `0` | The value of the X coordinate for a point on a `Polygon`. |
| `Y` | float | no | model default `0` | The value of the Y coordinate for a point on a `Polygon`. |

### Prediction

- Kind: structure
- Contains information regarding predicted values returned by Amazon Textract operations, including the predicted value and the confidence in the predicted value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | string | no | pattern `\S` | The predicted value of a detected object. |
| `Confidence` | float | no | range 0..100 | Amazon Textract's confidence in its predicted value. |

### ProjectFilter

- Kind: structure
- A filter used to limit results to a specific project.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProjectArn` | string | yes | length 1..128; pattern `^arn:aws(\|-cn\|-iso\|-iso-[a-z]\|-us-gov):textract:[a-zA-Z0-9-]*:(aws\|[0-9]{12}):project/[a-zA-Z0-9-]{12,36}$` | The Amazon Resource Name (ARN) of the project to filter by. |

### ProjectStatus

- Kind: enum

| Value | Description |
|---|---|
| `COMPLETED` |  |
| `FAILED` |  |

### ProjectSummary

- Kind: structure
- A summary of a project, returned in the results of `ListProjects`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProjectArn` | string | yes | length 1..128; pattern `^arn:aws(\|-cn\|-iso\|-iso-[a-z]\|-us-gov):textract:[a-zA-Z0-9-]*:(aws\|[0-9]{12}):project/[a-zA-Z0-9-]{12,36}$` | The Amazon Resource Name (ARN) of the project. |
| `ProjectName` | string | no | length 1..128; pattern `^[a-zA-Z0-9-_]+$` | The name of the project. |
| `CreationTime` | timestamp | yes |  | The date and time that the project was created. |
| `LastModifiedTime` | timestamp | no |  | The date and time that the project was last modified. |

### ProvisionedThroughputExceededException

- Kind: structure (error, client)
- The number of requests exceeded your throughput limit. If you want to increase this limit, contact Amazon Textract.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Code` | string | no |  |  |

### QueriesConfig

- Kind: structure
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Queries` | list<[Query](shapes-1.md#query)> | yes | length 1.. |  |

### Query

- Kind: structure
- Each query contains the question you want to ask in the Text and the alias you want to associate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Text` | string | yes | length 1..200; pattern `` ^[a-zA-Z0-9\s!"\#\$%'&\(\)\*\+\,\-\./:;=\?@\[\\\]\^_`\{\\|\}~><]+$ `` | Question that Amazon Textract will apply to the document. An example would be "What is the customer's SSN?" |
| `Alias` | string | no | length 1..200; pattern `` ^[a-zA-Z0-9\s!"\#\$%'&\(\)\*\+\,\-\./:;=\?@\[\\\]\^_`\{\\|\}~><]+$ `` | Alias attached to the query, for ease of location. |
| `Pages` | list<string> | no | length 1.. | Pages is a parameter that the user inputs to specify which pages to apply a query to. The following is a list of rules for using this parameter.<br>- If a page is not specified, it is set to `["1"]` by default.<br>- The following characters are allowed in the parameter's string: `0 1 2 3 4 5 6 7 8 9 - *`. No whitespace is allowed.<br>- When using \* to indicate all pages, it must be the only element in the list.<br>- You can use page intervals, such as `[“1-3”, “1-1”, “4-*”]`. Where `*` indicates last page of document.<br>- Specified pages must be greater than 0 and less than or equal to the number of pages in the document. |

### Relationship

- Kind: structure
- Information about how blocks are related to each other. A `Block` object contains 0 or more `Relation` objects in a list, `Relationships`. For more information, see Block.<br>The `Type` element provides the type of the relationship for all blocks in the `IDs` array.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [RelationshipType](shapes-1.md#relationshiptype) | no |  | The type of relationship between the blocks in the IDs array and the current block. The following list describes the relationship types that can be returned.<br>- VALUE - A list that contains the ID of the VALUE block that's associated with the KEY of a key-value pair.<br>- CHILD - A list of IDs that identify blocks found within the current block object. For example, WORD blocks have a CHILD relationship to the LINE block type.<br>- MERGED_CELL - A list of IDs that identify each of the MERGED_CELL block types in a table.<br>- ANSWER - A list that contains the ID of the QUERY_RESULT block that’s associated with the corresponding QUERY block.<br>- TABLE - A list of IDs that identify associated TABLE block types.<br>- TABLE_TITLE - A list that contains the ID for the TABLE_TITLE block type in a table.<br>- TABLE_FOOTER - A list of IDs that identify the TABLE_FOOTER block types in a table. |
| `Ids` | list<string> | no |  | An array of IDs for related blocks. You can get the type of the relationship from the `Type` element. |

### RelationshipType

- Kind: enum

| Value | Description |
|---|---|
| `VALUE` |  |
| `CHILD` |  |
| `COMPLEX_FEATURES` |  |
| `MERGED_CELL` |  |
| `TITLE` |  |
| `ANSWER` |  |
| `TABLE` |  |
| `TABLE_TITLE` |  |
| `TABLE_FOOTER` |  |

### ResourceNotFoundException

- Kind: structure (error, client)
- Returned when an operation tried to access a nonexistent resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Code` | string | no |  |  |

### ResourceOwner

- Kind: enum

| Value | Description |
|---|---|
| `ACCOUNT` |  |
| `SERVICE` |  |

### S3Object

- Kind: structure
- The S3 bucket name and file name that identifies the document.<br>The AWS Region for the S3 bucket that contains the document must match the Region that you use for Amazon Textract operations.<br>For Amazon Textract to process a file in an S3 bucket, the user must have permission to access the S3 bucket and file.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Bucket` | string | no | length 3..255; pattern `^[0-9A-Za-z\.\-_]*$` | The name of the S3 bucket. Note that the # character is not valid in the file name. |
| `Name` | string | no | length 1..1024; pattern `\S` | The file name of the input document. Image files may be in PDF, TIFF, JPEG, or PNG format. |
| `Version` | string | no | length 1..1024; pattern `\S` | If the bucket has versioning enabled, you can specify the object version. |

### SelectionStatus

- Kind: enum

| Value | Description |
|---|---|
| `SELECTED` |  |
| `NOT_SELECTED` |  |

### SensitiveDataConfiguration

- Kind: structure
- Controls detection and redaction of sensitive data, such as personally identifiable information (PII), in the output.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DetectionMode` | [SensitiveDataDetectionMode](shapes-1.md#sensitivedatadetectionmode) | yes |  | The detection mode. Valid values:<br>- `DETECTION` - Only detects sensitive data.<br>- `DETECTION_AND_REDACTION` - Detects and redacts sensitive data in the output.<br>- `DISABLED` - Does not detect sensitive data. |
| `PiiEntitiesConfiguration` | [PIIEntitiesConfiguration](shapes-1.md#piientitiesconfiguration) | no |  | The configuration that specifies which PII entity types to detect and how to mask them. If you omit it, Amazon Textract detects all PII entity types (`ALL`) and masks them with `ENTITY_TYPE`. |

### SensitiveDataDetectionMode

- Kind: enum

| Value | Description |
|---|---|
| `DETECTION` |  |
| `DETECTION_AND_REDACTION` |  |
| `DISABLED` |  |

### ServiceQuotaExceededException

- Kind: structure (error, client)
- Returned when a request cannot be completed as it would exceed a maximum service quota.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Code` | string | no |  |  |

### SignatureDetection

- Kind: structure
- Information regarding a detected signature on a page.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Confidence` | float | no | range 0..100 | The confidence, from 0 to 100, in the predicted values for a detected signature. |
| `Geometry` | [Geometry](shapes-1.md#geometry) | no |  |  |

### SplitDocument

- Kind: structure
- Contains information about the pages of a document, defined by logical boundary.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Index` | integer | no | range 0.. | The index for a given document in a DocumentGroup of a specific Type. |
| `Pages` | list<integer> | no |  | An array of page numbers for a for a given document, ordered by logical boundary. |

### SplitterConfiguration

- Kind: structure
- Controls whether a multi-document packet is split into individual documents before analysis.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `State` | [State](shapes-1.md#state) | yes |  | Set to `ENABLED` to split multi-document packets, or `DISABLED` to treat the input as a single document. |

### State

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### SummarizationConfiguration

- Kind: structure
- Controls whether a generative summary of the document is produced.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `State` | [State](shapes-1.md#state) | yes |  | Set to `ENABLED` to produce a summary, or `DISABLED` to omit it. |

### TextType

- Kind: enum

| Value | Description |
|---|---|
| `HANDWRITING` |  |
| `PRINTED` |  |

### ThrottlingException

- Kind: structure (error, server)
- Amazon Textract is temporarily unable to process the request. Try your call again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Code` | string | no |  |  |

### UndetectedSignature

- Kind: structure
- A structure containing information about an undetected signature on a page where it was expected but not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Page` | integer | no | range 0.. | The page where a signature was expected but not found. |

### UnsupportedDocumentException

- Kind: structure (error, client)
- The format of the input document isn't supported. Documents for operations can be in PNG, JPEG, PDF, or TIFF format.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Code` | string | no |  |  |

### ValidationException

- Kind: structure (error, client)
- Indicates that a request was not valid. Check request for proper formatting.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Code` | string | no |  |  |

### ValueType

- Kind: enum

| Value | Description |
|---|---|
| `DATE` |  |

### Warning

- Kind: structure
- A warning about an issue that occurred during asynchronous text analysis (StartDocumentAnalysis) or asynchronous document text detection (StartDocumentTextDetection).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | no |  | The error code for the warning. |
| `Pages` | list<integer> | no |  | A list of the pages that the warning applies to. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/textract/service/2018-06-27/textract-2018-06-27.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
