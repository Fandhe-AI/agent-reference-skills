---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/comprehend/service/2017-11-27/comprehend-2017-11-27.json
---

# Amazon Comprehend data types (comprehend) (part 1/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `comprehend`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/comprehend/service/2017-11-27/comprehend-2017-11-27.json#L7864-L7874 (shape `InvalidRequestReason`, lines 7864-7874 of the model file, verbatim):

```json
    "com.amazonaws.comprehend#InvalidRequestReason": {
      "type": "enum",
      "members": {
        "INVALID_DOCUMENT": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "INVALID_DOCUMENT"
          }
        }
      }
    },
```

## Options / Props

### AugmentedManifestsDocumentTypeFormat

- Kind: enum

| Value | Description |
|---|---|
| `PLAIN_TEXT_DOCUMENT` |  |
| `SEMI_STRUCTURED_DOCUMENT` |  |

### AugmentedManifestsListItem

- Kind: structure
- An augmented manifest file that provides training data for your custom model. An augmented manifest file is a labeled dataset that is produced by Amazon SageMaker Ground Truth.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Uri` | string | yes | length 0..1024; pattern `^s3://[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9](/.*)?$` | The Amazon S3 location of the augmented manifest file. |
| `Split` | [Split](shapes-1.md#split) | no |  | The purpose of the data you've provided in the augmented manifest. You can either train or test this data. If you don't specify, the default is train.<br>TRAIN - all of the documents in the manifest will be used for training. If no test documents are provided, Amazon Comprehend will automatically reserve a portion of the training documents for testing.<br>TEST - all of the documents in the manifest will be used for testing. |
| `AttributeNames` | list<string> | yes |  | The JSON attribute that contains the annotations for your training documents. The number of attribute names that you specify depends on whether your augmented manifest file is the output of a single labeling job or a chained labeling job.<br>If your file is the output of a single labeling job, specify the LabelAttributeName key that was used when the job was created in Ground Truth.<br>If your file is the output of a chained labeling job, specify the LabelAttributeName key for one or more jobs in the chain. Each LabelAttributeName key provides the annotations from an individual job. |
| `AnnotationDataS3Uri` | string | no | length 0..1024; pattern `^s3://[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9](/.*)?$` | The S3 prefix to the annotation files that are referred in the augmented manifest file. |
| `SourceDocumentsS3Uri` | string | no | length 0..1024; pattern `^s3://[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9](/.*)?$` | The S3 prefix to the source files (PDFs) that are referred to in the augmented manifest file. |
| `DocumentType` | [AugmentedManifestsDocumentTypeFormat](shapes-1.md#augmentedmanifestsdocumenttypeformat) | no |  | The type of augmented manifest. PlainTextDocument or SemiStructuredDocument. If you don't specify, the default is PlainTextDocument.<br>- `PLAIN_TEXT_DOCUMENT` A document type that represents any unicode text that is encoded in UTF-8.<br>- `SEMI_STRUCTURED_DOCUMENT` A document type with positional and structural context, like a PDF. For training with Amazon Comprehend, only PDFs are supported. For inference, Amazon Comprehend support PDFs, DOCX and TXT. |

### BatchDetectDominantLanguageItemResult

- Kind: structure
- The result of calling the [BatchDetectDominantLanguage](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_BatchDetectDominantLanguage.html) operation. The operation returns one object for each document that is successfully processed by the operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Index` | integer | no |  | The zero-based index of the document in the input list. |
| `Languages` | list<[DominantLanguage](shapes-1.md#dominantlanguage)> | no |  | One or more DominantLanguage objects describing the dominant languages in the document. |

### BatchDetectEntitiesItemResult

- Kind: structure
- The result of calling the [BatchDetectEntities](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_BatchDetectEntities.html) operation. The operation returns one object for each document that is successfully processed by the operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Index` | integer | no |  | The zero-based index of the document in the input list. |
| `Entities` | list<[Entity](shapes-1.md#entity)> | no |  | One or more Entity objects, one for each entity detected in the document. |

### BatchDetectKeyPhrasesItemResult

- Kind: structure
- The result of calling the [BatchDetectKeyPhrases](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_BatchDetectKeyPhrases.html) operation. The operation returns one object for each document that is successfully processed by the operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Index` | integer | no |  | The zero-based index of the document in the input list. |
| `KeyPhrases` | list<[KeyPhrase](shapes-1.md#keyphrase)> | no |  | One or more KeyPhrase objects, one for each key phrase detected in the document. |

### BatchDetectSentimentItemResult

- Kind: structure
- The result of calling the [BatchDetectSentiment](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_BatchDetectSentiment.html) operation. The operation returns one object for each document that is successfully processed by the operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Index` | integer | no |  | The zero-based index of the document in the input list. |
| `Sentiment` | [SentimentType](shapes-1.md#sentimenttype) | no |  | The sentiment detected in the document. |
| `SentimentScore` | [SentimentScore](shapes-1.md#sentimentscore) | no |  | The level of confidence that Amazon Comprehend has in the accuracy of its sentiment detection. |

### BatchItemError

- Kind: structure
- Describes an error that occurred while processing a document in a batch. The operation returns on `BatchItemError` object for each document that contained an error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Index` | integer | no |  | The zero-based index of the document in the input list. |
| `ErrorCode` | string | no | length 1.. | The numeric error code of the error. |
| `ErrorMessage` | string | no | length 1.. | A text description of the error. |

### BatchSizeLimitExceededException

- Kind: structure (error, client, HTTP 400)
- The number of documents in the request exceeds the limit of 25. Try your request again with fewer documents.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1.. |  |

### Block

- Kind: structure
- Information about each word or line of text in the input document.<br>For additional information, see [Block](https://docs.aws.amazon.com/textract/latest/dg/API_Block.html) in the Amazon Textract API reference.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1.. | Unique identifier for the block. |
| `BlockType` | [BlockType](shapes-1.md#blocktype) | no |  | The block represents a line of text or one word of text.<br>- WORD - A word that's detected on a document page. A word is one or more ISO basic Latin script characters that aren't separated by spaces.<br>- LINE - A string of tab-delimited, contiguous words that are detected on a document page |
| `Text` | string | no | length 1.. | The word or line of text extracted from the block. |
| `Page` | integer | no |  | Page number where the block appears. |
| `Geometry` | [Geometry](shapes-1.md#geometry) | no |  | Co-ordinates of the rectangle or polygon that contains the text. |
| `Relationships` | list<[RelationshipsListItem](shapes-1.md#relationshipslistitem)> | no |  | A list of child blocks of the current block. For example, a LINE object has child blocks for each WORD block that's part of the line of text. |

### BlockReference

- Kind: structure
- A reference to a block.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BlockId` | string | no | length 1.. | Unique identifier for the block. |
| `BeginOffset` | integer | no |  | Offset of the start of the block within its parent block. |
| `EndOffset` | integer | no |  | Offset of the end of the block within its parent block. |
| `ChildBlocks` | list<[ChildBlock](shapes-1.md#childblock)> | no |  | List of child blocks within this block. |

### BlockType

- Kind: enum

| Value | Description |
|---|---|
| `LINE` |  |
| `WORD` |  |

### BoundingBox

- Kind: structure
- The bounding box around the detected page or around an element on a document page. The left (x-coordinate) and top (y-coordinate) are coordinates that represent the top and left sides of the bounding box. Note that the upper-left corner of the image is the origin (0,0).<br>For additional information, see [BoundingBox](https://docs.aws.amazon.com/textract/latest/dg/API_BoundingBox.html) in the Amazon Textract API reference.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Height` | float | no |  | The height of the bounding box as a ratio of the overall document page height. |
| `Left` | float | no |  | The left coordinate of the bounding box as a ratio of overall document page width. |
| `Top` | float | no |  | The top coordinate of the bounding box as a ratio of overall document page height. |
| `Width` | float | no |  | The width of the bounding box as a ratio of the overall document page width. |

### ChildBlock

- Kind: structure
- Nested block contained within a block.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ChildBlockId` | string | no | length 1.. | Unique identifier for the child block. |
| `BeginOffset` | integer | no |  | Offset of the start of the child block within its parent block. |
| `EndOffset` | integer | no |  | Offset of the end of the child block within its parent block. |

### ClassifierEvaluationMetrics

- Kind: structure
- Describes the result metrics for the test data associated with an documentation classifier.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Accuracy` | double | no |  | The fraction of the labels that were correct recognized. It is computed by dividing the number of labels in the test documents that were correctly recognized by the total number of labels in the test documents. |
| `Precision` | double | no |  | A measure of the usefulness of the classifier results in the test data. High precision means that the classifier returned substantially more relevant results than irrelevant ones. |
| `Recall` | double | no |  | A measure of how complete the classifier results are for the test data. High recall means that the classifier returned most of the relevant results. |
| `F1Score` | double | no |  | A measure of how accurate the classifier results are for the test data. It is derived from the `Precision` and `Recall` values. The `F1Score` is the harmonic average of the two scores. The highest score is 1, and the worst score is 0. |
| `MicroPrecision` | double | no |  | A measure of the usefulness of the recognizer results in the test data. High precision means that the recognizer returned substantially more relevant results than irrelevant ones. Unlike the Precision metric which comes from averaging the precision of all available labels, this is based on the overall score of all precision scores added together. |
| `MicroRecall` | double | no |  | A measure of how complete the classifier results are for the test data. High recall means that the classifier returned most of the relevant results. Specifically, this indicates how many of the correct categories in the text that the model can predict. It is a percentage of correct categories in the text that can found. Instead of averaging the recall scores of all labels (as with Recall), micro Recall is based on the overall score of all recall scores added together. |
| `MicroF1Score` | double | no |  | A measure of how accurate the classifier results are for the test data. It is a combination of the `Micro Precision` and `Micro Recall` values. The `Micro F1Score` is the harmonic mean of the two scores. The highest score is 1, and the worst score is 0. |
| `HammingLoss` | double | no |  | Indicates the fraction of labels that are incorrectly predicted. Also seen as the fraction of wrong labels compared to the total number of labels. Scores closer to zero are better. |

### ClassifierMetadata

- Kind: structure
- Provides information about a document classifier.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NumberOfLabels` | integer | no |  | The number of labels in the input data. |
| `NumberOfTrainedDocuments` | integer | no |  | The number of documents in the input data that were used to train the classifier. Typically this is 80 to 90 percent of the input documents. |
| `NumberOfTestDocuments` | integer | no |  | The number of documents in the input data that were used to test the classifier. Typically this is 10 to 20 percent of the input documents, up to 10,000 documents. |
| `EvaluationMetrics` | [ClassifierEvaluationMetrics](shapes-1.md#classifierevaluationmetrics) | no |  | Describes the result metrics for the test data associated with an documentation classifier. |

### ConcurrentModificationException

- Kind: structure (error, client, HTTP 400)
- Concurrent modification of the tags associated with an Amazon Comprehend resource is not supported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1.. |  |

### DatasetAugmentedManifestsListItem

- Kind: structure
- An augmented manifest file that provides training data for your custom model. An augmented manifest file is a labeled dataset that is produced by Amazon SageMaker Ground Truth.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttributeNames` | list<string> | yes |  | The JSON attribute that contains the annotations for your training documents. The number of attribute names that you specify depends on whether your augmented manifest file is the output of a single labeling job or a chained labeling job.<br>If your file is the output of a single labeling job, specify the LabelAttributeName key that was used when the job was created in Ground Truth.<br>If your file is the output of a chained labeling job, specify the LabelAttributeName key for one or more jobs in the chain. Each LabelAttributeName key provides the annotations from an individual job. |
| `S3Uri` | string | yes | length 0..1024; pattern `^s3://[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9](/.*)?$` | The Amazon S3 location of the augmented manifest file. |
| `AnnotationDataS3Uri` | string | no | length 0..1024; pattern `^s3://[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9](/.*)?$` | The S3 prefix to the annotation files that are referred in the augmented manifest file. |
| `SourceDocumentsS3Uri` | string | no | length 0..1024; pattern `^s3://[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9](/.*)?$` | The S3 prefix to the source files (PDFs) that are referred to in the augmented manifest file. |
| `DocumentType` | [AugmentedManifestsDocumentTypeFormat](shapes-1.md#augmentedmanifestsdocumenttypeformat) | no |  | The type of augmented manifest. If you don't specify, the default is PlainTextDocument.<br>`PLAIN_TEXT_DOCUMENT` A document type that represents any unicode text that is encoded in UTF-8. |

### DatasetDataFormat

- Kind: enum

| Value | Description |
|---|---|
| `COMPREHEND_CSV` |  |
| `AUGMENTED_MANIFEST` |  |

### DatasetDocumentClassifierInputDataConfig

- Kind: structure
- Describes the dataset input data configuration for a document classifier model.<br>For more information on how the input file is formatted, see [Preparing training data](https://docs.aws.amazon.com/comprehend/latest/dg/prep-classifier-data.html) in the Comprehend Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Uri` | string | yes | length 0..1024; pattern `^s3://[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9](/.*)?$` | The Amazon S3 URI for the input data. The S3 bucket must be in the same Region as the API endpoint that you are calling. The URI can point to a single input file or it can provide the prefix for a collection of input files.<br>For example, if you use the URI `S3://bucketName/prefix`, if the prefix is a single file, Amazon Comprehend uses that file as input. If more than one file begins with the prefix, Amazon Comprehend uses all of them as input.<br>This parameter is required if you set `DataFormat` to `COMPREHEND_CSV`. |
| `LabelDelimiter` | string | no | length 1..1; pattern `^[ ~!@#$%^*\-_+=\|\\:;\t>?/]$` | Indicates the delimiter used to separate each label for training a multi-label classifier. The default delimiter between labels is a pipe (\|). You can use a different character as a delimiter (if it's an allowed character) by specifying it under Delimiter for labels. If the training documents use a delimiter other than the default or the delimiter you specify, the labels on that line will be combined to make a single unique label, such as LABELLABELLABEL. |

### DatasetEntityRecognizerAnnotations

- Kind: structure
- Describes the annotations associated with a entity recognizer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Uri` | string | yes | length 0..1024; pattern `^s3://[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9](/.*)?$` | Specifies the Amazon S3 location where the training documents for an entity recognizer are located. The URI must be in the same Region as the API endpoint that you are calling. |

### DatasetEntityRecognizerDocuments

- Kind: structure
- Describes the documents submitted with a dataset for an entity recognizer model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Uri` | string | yes | length 0..1024; pattern `^s3://[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9](/.*)?$` | Specifies the Amazon S3 location where the documents for the dataset are located. |
| `InputFormat` | [InputFormat](shapes-1.md#inputformat) | no |  | Specifies how the text in an input file should be processed. This is optional, and the default is ONE_DOC_PER_LINE. ONE_DOC_PER_FILE - Each file is considered a separate document. Use this option when you are processing large documents, such as newspaper articles or scientific papers. ONE_DOC_PER_LINE - Each line in a file is considered a separate document. Use this option when you are processing many short documents, such as text messages. |

### DatasetEntityRecognizerEntityList

- Kind: structure
- Describes the dataset entity list for an entity recognizer model.<br>For more information on how the input file is formatted, see [Preparing training data](https://docs.aws.amazon.com/comprehend/latest/dg/prep-training-data-cer.html) in the Comprehend Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Uri` | string | yes | length 0..1024; pattern `^s3://[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9](/.*)?$` | Specifies the Amazon S3 location where the entity list is located. |

### DatasetEntityRecognizerInputDataConfig

- Kind: structure
- Specifies the format and location of the input data. You must provide either the `Annotations` parameter or the `EntityList` parameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Annotations` | [DatasetEntityRecognizerAnnotations](shapes-1.md#datasetentityrecognizerannotations) | no |  | The S3 location of the annotation documents for your custom entity recognizer. |
| `Documents` | [DatasetEntityRecognizerDocuments](shapes-1.md#datasetentityrecognizerdocuments) | yes |  | The format and location of the training documents for your custom entity recognizer. |
| `EntityList` | [DatasetEntityRecognizerEntityList](shapes-1.md#datasetentityrecognizerentitylist) | no |  | The S3 location of the entity list for your custom entity recognizer. |

### DatasetFilter

- Kind: structure
- Filter the datasets based on creation time or dataset status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [DatasetStatus](shapes-1.md#datasetstatus) | no |  | Filter the datasets based on the dataset status. |
| `DatasetType` | [DatasetType](shapes-1.md#datasettype) | no |  | Filter the datasets based on the dataset type. |
| `CreationTimeAfter` | timestamp | no |  | Filter the datasets to include datasets created after the specified time. |
| `CreationTimeBefore` | timestamp | no |  | Filter the datasets to include datasets created before the specified time. |

### DatasetInputDataConfig

- Kind: structure
- Specifies the format and location of the input data for the dataset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AugmentedManifests` | list<[DatasetAugmentedManifestsListItem](shapes-1.md#datasetaugmentedmanifestslistitem)> | no |  | A list of augmented manifest files that provide training data for your custom model. An augmented manifest file is a labeled dataset that is produced by Amazon SageMaker Ground Truth. |
| `DataFormat` | [DatasetDataFormat](shapes-1.md#datasetdataformat) | no |  | `COMPREHEND_CSV`: The data format is a two-column CSV file, where the first column contains labels and the second column contains documents.<br>`AUGMENTED_MANIFEST`: The data format |
| `DocumentClassifierInputDataConfig` | [DatasetDocumentClassifierInputDataConfig](shapes-1.md#datasetdocumentclassifierinputdataconfig) | no |  | The input properties for training a document classifier model.<br>For more information on how the input file is formatted, see [Preparing training data](https://docs.aws.amazon.com/comprehend/latest/dg/prep-classifier-data.html) in the Comprehend Developer Guide. |
| `EntityRecognizerInputDataConfig` | [DatasetEntityRecognizerInputDataConfig](shapes-1.md#datasetentityrecognizerinputdataconfig) | no |  | The input properties for training an entity recognizer model. |

### DatasetProperties

- Kind: structure
- Properties associated with the dataset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatasetArn` | string | no | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:flywheel/[a-zA-Z0-9](-*[a-zA-Z0-9])*/dataset/[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The ARN of the dataset. |
| `DatasetName` | string | no | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The name of the dataset. |
| `DatasetType` | [DatasetType](shapes-1.md#datasettype) | no |  | The dataset type (training data or test data). |
| `DatasetS3Uri` | string | no | length 0..1024; pattern `^s3://[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9](/.*)?$` | The S3 URI where the dataset is stored. |
| `Description` | string | no | length 0..2048; pattern `^([a-zA-Z0-9_])[\\a-zA-Z0-9_@#%*+=:?./!\s-]*$` | Description of the dataset. |
| `Status` | [DatasetStatus](shapes-1.md#datasetstatus) | no |  | The dataset status. While the system creates the dataset, the status is `CREATING`. When the dataset is ready to use, the status changes to `COMPLETED`. |
| `Message` | string | no |  | A description of the status of the dataset. |
| `NumberOfDocuments` | long | no |  | The number of documents in the dataset. |
| `CreationTime` | timestamp | no |  | Creation time of the dataset. |
| `EndTime` | timestamp | no |  | Time when the data from the dataset becomes available in the data lake. |

### DatasetStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `COMPLETED` |  |
| `FAILED` |  |

### DatasetType

- Kind: enum

| Value | Description |
|---|---|
| `TRAIN` |  |
| `TEST` |  |

### DocumentClass

- Kind: structure
- Specifies the class that categorizes the document being analyzed

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1.. | The name of the class. |
| `Score` | float | no |  | The confidence score that Amazon Comprehend has this class correctly attributed. |
| `Page` | integer | no |  | Page number in the input document. This field is present in the response only if your request includes the `Byte` parameter. |

### DocumentClassificationConfig

- Kind: structure
- Configuration required for a document classification model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Mode` | [DocumentClassifierMode](shapes-1.md#documentclassifiermode) | yes |  | Classification mode indicates whether the documents are `MULTI_CLASS` or `MULTI_LABEL`. |
| `Labels` | list<string> | no | length 0..1000 | One or more labels to associate with the custom classifier. |

### DocumentClassificationJobFilter

- Kind: structure
- Provides information for filtering a list of document classification jobs. For more information, see the [ListDocumentClassificationJobs](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_ListDocumentClassificationJobs.html) operation. You can provide only one filter parameter in each request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobName` | string | no | length 1..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | Filters on the name of the job. |
| `JobStatus` | [JobStatus](shapes-1.md#jobstatus) | no |  | Filters the list based on job status. Returns only jobs with the specified status. |
| `SubmitTimeBefore` | timestamp | no |  | Filters the list of jobs based on the time that the job was submitted for processing. Returns only jobs submitted before the specified time. Jobs are returned in ascending order, oldest to newest. |
| `SubmitTimeAfter` | timestamp | no |  | Filters the list of jobs based on the time that the job was submitted for processing. Returns only jobs submitted after the specified time. Jobs are returned in descending order, newest to oldest. |

### DocumentClassifierDataFormat

- Kind: enum

| Value | Description |
|---|---|
| `COMPREHEND_CSV` |  |
| `AUGMENTED_MANIFEST` |  |

### DocumentClassifierDocumentTypeFormat

- Kind: enum

| Value | Description |
|---|---|
| `PLAIN_TEXT_DOCUMENT` |  |
| `SEMI_STRUCTURED_DOCUMENT` |  |

### DocumentClassifierDocuments

- Kind: structure
- The location of the training documents. This parameter is required in a request to create a semi-structured document classification model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Uri` | string | yes | length 0..1024; pattern `^s3://[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9](/.*)?$` | The S3 URI location of the training documents specified in the S3Uri CSV file. |
| `TestS3Uri` | string | no | length 0..1024; pattern `^s3://[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9](/.*)?$` | The S3 URI location of the test documents included in the TestS3Uri CSV file. This field is not required if you do not specify a test CSV file. |

### DocumentClassifierFilter

- Kind: structure
- Provides information for filtering a list of document classifiers. You can only specify one filtering parameter in a request. For more information, see the `ListDocumentClassifiers` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [ModelStatus](shapes-1.md#modelstatus) | no |  | Filters the list of classifiers based on status. |
| `DocumentClassifierName` | string | no | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The name that you assigned to the document classifier |
| `SubmitTimeBefore` | timestamp | no |  | Filters the list of classifiers based on the time that the classifier was submitted for processing. Returns only classifiers submitted before the specified time. Classifiers are returned in ascending order, oldest to newest. |
| `SubmitTimeAfter` | timestamp | no |  | Filters the list of classifiers based on the time that the classifier was submitted for processing. Returns only classifiers submitted after the specified time. Classifiers are returned in descending order, newest to oldest. |

### DocumentClassifierInputDataConfig

- Kind: structure
- The input properties for training a document classifier.<br>For more information on how the input file is formatted, see [Preparing training data](https://docs.aws.amazon.com/comprehend/latest/dg/prep-classifier-data.html) in the Comprehend Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataFormat` | [DocumentClassifierDataFormat](shapes-1.md#documentclassifierdataformat) | no |  | The format of your training data:<br>- `COMPREHEND_CSV`: A two-column CSV file, where labels are provided in the first column, and documents are provided in the second. If you use this value, you must provide the `S3Uri` parameter in your request.<br>- `AUGMENTED_MANIFEST`: A labeled dataset that is produced by Amazon SageMaker Ground Truth. This file is in JSON lines format. Each line is a complete JSON object that contains a training document and its associated labels.<br>If you use this value, you must provide the `AugmentedManifests` parameter in your request.<br>If you don't specify a value, Amazon Comprehend uses `COMPREHEND_CSV` as the default. |
| `S3Uri` | string | no | length 0..1024; pattern `^s3://[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9](/.*)?$` | The Amazon S3 URI for the input data. The S3 bucket must be in the same Region as the API endpoint that you are calling. The URI can point to a single input file or it can provide the prefix for a collection of input files.<br>For example, if you use the URI `S3://bucketName/prefix`, if the prefix is a single file, Amazon Comprehend uses that file as input. If more than one file begins with the prefix, Amazon Comprehend uses all of them as input.<br>This parameter is required if you set `DataFormat` to `COMPREHEND_CSV`. |
| `TestS3Uri` | string | no | length 0..1024; pattern `^s3://[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9](/.*)?$` | This specifies the Amazon S3 location that contains the test annotations for the document classifier. The URI must be in the same Amazon Web Services Region as the API endpoint that you are calling. |
| `LabelDelimiter` | string | no | length 1..1; pattern `^[ ~!@#$%^*\-_+=\|\\:;\t>?/]$` | Indicates the delimiter used to separate each label for training a multi-label classifier. The default delimiter between labels is a pipe (\|). You can use a different character as a delimiter (if it's an allowed character) by specifying it under Delimiter for labels. If the training documents use a delimiter other than the default or the delimiter you specify, the labels on that line will be combined to make a single unique label, such as LABELLABELLABEL. |
| `AugmentedManifests` | list<[AugmentedManifestsListItem](shapes-1.md#augmentedmanifestslistitem)> | no |  | A list of augmented manifest files that provide training data for your custom model. An augmented manifest file is a labeled dataset that is produced by Amazon SageMaker Ground Truth.<br>This parameter is required if you set `DataFormat` to `AUGMENTED_MANIFEST`. |
| `DocumentType` | [DocumentClassifierDocumentTypeFormat](shapes-1.md#documentclassifierdocumenttypeformat) | no |  | The type of input documents for training the model. Provide plain-text documents to create a plain-text model, and provide semi-structured documents to create a native document model. |
| `Documents` | [DocumentClassifierDocuments](shapes-1.md#documentclassifierdocuments) | no |  | The S3 location of the training documents. This parameter is required in a request to create a native document model. |
| `DocumentReaderConfig` | [DocumentReaderConfig](shapes-1.md#documentreaderconfig) | no |  |  |

### DocumentClassifierMode

- Kind: enum

| Value | Description |
|---|---|
| `MULTI_CLASS` |  |
| `MULTI_LABEL` |  |

### DocumentClassifierOutputDataConfig

- Kind: structure
- Provide the location for output data from a custom classifier job. This field is mandatory if you are training a native document model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Uri` | string | no | length 0..1024; pattern `^s3://[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9](/.*)?$` | When you use the `OutputDataConfig` object while creating a custom classifier, you specify the Amazon S3 location where you want to write the confusion matrix and other output files. The URI must be in the same Region as the API endpoint that you are calling. The location is used as the prefix for the actual location of this output file.<br>When the custom classifier job is finished, the service creates the output file in a directory specific to the job. The `S3Uri` field contains the location of the output file, called `output.tar.gz`. It is a compressed archive that contains the confusion matrix. |
| `KmsKeyId` | string | no | length 0..2048; pattern `^\p{ASCII}+$` | ID for the Amazon Web Services Key Management Service (KMS) key that Amazon Comprehend uses to encrypt the output results from an analysis job. The KmsKeyId can be one of the following formats:<br>- KMS Key ID: `"1234abcd-12ab-34cd-56ef-1234567890ab"`<br>- Amazon Resource Name (ARN) of a KMS Key: `"arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab"`<br>- KMS Key Alias: `"alias/ExampleAlias"`<br>- ARN of a KMS Key Alias: `"arn:aws:kms:us-west-2:111122223333:alias/ExampleAlias"` |
| `FlywheelStatsS3Prefix` | string | no | length 0..1024; pattern `^s3://[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9](/.*)?$` | The Amazon S3 prefix for the data lake location of the flywheel statistics. |

### DocumentClassifierSummary

- Kind: structure
- Describes information about a document classifier and its versions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DocumentClassifierName` | string | no | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The name that you assigned the document classifier. |
| `NumberOfVersions` | integer | no |  | The number of versions you created. |
| `LatestVersionCreatedAt` | timestamp | no |  | The time that the latest document classifier version was submitted for processing. |
| `LatestVersionName` | string | no | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The version name you assigned to the latest document classifier version. |
| `LatestVersionStatus` | [ModelStatus](shapes-1.md#modelstatus) | no |  | Provides the status of the latest document classifier version. |

### DocumentLabel

- Kind: structure
- Specifies one of the label or labels that categorize the document being analyzed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1.. | The name of the label. |
| `Score` | float | no |  | The confidence score that Amazon Comprehend has this label correctly attributed. |
| `Page` | integer | no |  | Page number where the label occurs. This field is present in the response only if your request includes the `Byte` parameter. |

### DocumentMetadata

- Kind: structure
- Information about the document, discovered during text extraction.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Pages` | integer | no |  | Number of pages in the document. |
| `ExtractedCharacters` | list<[ExtractedCharactersListItem](shapes-1.md#extractedcharacterslistitem)> | no |  | List of pages in the document, with the number of characters extracted from each page. |

### DocumentReadAction

- Kind: enum

| Value | Description |
|---|---|
| `TEXTRACT_DETECT_DOCUMENT_TEXT` |  |
| `TEXTRACT_ANALYZE_DOCUMENT` |  |

### DocumentReadFeatureTypes

- Kind: enum
- TABLES or FORMS

| Value | Description |
|---|---|
| `TABLES` |  |
| `FORMS` |  |

### DocumentReadMode

- Kind: enum

| Value | Description |
|---|---|
| `SERVICE_DEFAULT` |  |
| `FORCE_DOCUMENT_READ_ACTION` |  |

### DocumentReaderConfig

- Kind: structure
- Provides configuration parameters to override the default actions for extracting text from PDF documents and image files.<br>By default, Amazon Comprehend performs the following actions to extract text from files, based on the input file type:<br>- Word files - Amazon Comprehend parser extracts the text.<br>- Digital PDF files - Amazon Comprehend parser extracts the text.<br>- Image files and scanned PDF files - Amazon Comprehend uses the Amazon Textract `DetectDocumentText` API to extract the text.<br>`DocumentReaderConfig` does not apply to plain text files or Word files.<br>For image files and PDF documents, you can override these default actions using the fields listed below. For more information, see [Setting text extraction options](https://docs.aws.amazon.com/comprehend/latest/dg/idp-set-textract-options.html) in the Comprehend Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DocumentReadAction` | [DocumentReadAction](shapes-1.md#documentreadaction) | yes |  | This field defines the Amazon Textract API operation that Amazon Comprehend uses to extract text from PDF files and image files. Enter one of the following values:<br>- `TEXTRACT_DETECT_DOCUMENT_TEXT` - The Amazon Comprehend service uses the `DetectDocumentText` API operation.<br>- `TEXTRACT_ANALYZE_DOCUMENT` - The Amazon Comprehend service uses the `AnalyzeDocument` API operation. |
| `DocumentReadMode` | [DocumentReadMode](shapes-1.md#documentreadmode) | no |  | Determines the text extraction actions for PDF files. Enter one of the following values:<br>- `SERVICE_DEFAULT` - use the Amazon Comprehend service defaults for PDF files.<br>- `FORCE_DOCUMENT_READ_ACTION` - Amazon Comprehend uses the Textract API specified by DocumentReadAction for all PDF files, including digital PDF files. |
| `FeatureTypes` | list<[DocumentReadFeatureTypes](shapes-1.md#documentreadfeaturetypes)> | no | length 1..2 | Specifies the type of Amazon Textract features to apply. If you chose `TEXTRACT_ANALYZE_DOCUMENT` as the read action, you must specify one or both of the following values:<br>- `TABLES` - Returns additional information about any tables that are detected in the input document.<br>- `FORMS` - Returns additional information about any forms that are detected in the input document. |

### DocumentType

- Kind: enum

| Value | Description |
|---|---|
| `NATIVE_PDF` |  |
| `SCANNED_PDF` |  |
| `MS_WORD` |  |
| `IMAGE` |  |
| `PLAIN_TEXT` |  |
| `TEXTRACT_DETECT_DOCUMENT_TEXT_JSON` |  |
| `TEXTRACT_ANALYZE_DOCUMENT_JSON` |  |

### DocumentTypeListItem

- Kind: structure
- Document type for each page in the document.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Page` | integer | no |  | Page number. |
| `Type` | [DocumentType](shapes-1.md#documenttype) | no |  | Document type. |

### DominantLanguage

- Kind: structure
- Returns the code for the dominant language in the input text and the level of confidence that Amazon Comprehend has in the accuracy of the detection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LanguageCode` | string | no | length 1.. | The RFC 5646 language code for the dominant language. For more information about RFC 5646, see [Tags for Identifying Languages](https://tools.ietf.org/html/rfc5646) on the IETF Tools web site. |
| `Score` | float | no |  | The level of confidence that Amazon Comprehend has in the accuracy of the detection. |

### DominantLanguageDetectionJobFilter

- Kind: structure
- Provides information for filtering a list of dominant language detection jobs. For more information, see the [ListDominantLanguageDetectionJobs](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_ListDominantLanguageDetectionJobs.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobName` | string | no | length 1..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | Filters on the name of the job. |
| `JobStatus` | [JobStatus](shapes-1.md#jobstatus) | no |  | Filters the list of jobs based on job status. Returns only jobs with the specified status. |
| `SubmitTimeBefore` | timestamp | no |  | Filters the list of jobs based on the time that the job was submitted for processing. Returns only jobs submitted before the specified time. Jobs are returned in ascending order, oldest to newest. |
| `SubmitTimeAfter` | timestamp | no |  | Filters the list of jobs based on the time that the job was submitted for processing. Returns only jobs submitted after the specified time. Jobs are returned in descending order, newest to oldest. |

### EndpointFilter

- Kind: structure
- The filter used to determine which endpoints are returned. You can filter jobs on their name, model, status, or the date and time that they were created. You can only set one filter at a time.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelArn` | string | no | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:(document-classifier\|entity-recognizer)/[a-zA-Z0-9](-*[a-zA-Z0-9])*(/version/[a-zA-Z0-9](-*[a-zA-Z0-9])*)?$` | The Amazon Resource Number (ARN) of the model to which the endpoint is attached. |
| `Status` | [EndpointStatus](shapes-1.md#endpointstatus) | no |  | Specifies the status of the endpoint being returned. Possible values are: Creating, Ready, Updating, Deleting, Failed. |
| `CreationTimeBefore` | timestamp | no |  | Specifies a date before which the returned endpoint or endpoints were created. |
| `CreationTimeAfter` | timestamp | no |  | Specifies a date after which the returned endpoint or endpoints were created. |

### EndpointProperties

- Kind: structure
- Specifies information about the specified endpoint. For information about endpoints, see [Managing endpoints](https://docs.aws.amazon.com/comprehend/latest/dg/manage-endpoints.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointArn` | string | no | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:(document-classifier-endpoint\|entity-recognizer-endpoint)/[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The Amazon Resource Number (ARN) of the endpoint. |
| `Status` | [EndpointStatus](shapes-1.md#endpointstatus) | no |  | Specifies the status of the endpoint. Because the endpoint updates and creation are asynchronous, so customers will need to wait for the endpoint to be `Ready` status before making inference requests. |
| `Message` | string | no |  | Specifies a reason for failure in cases of `Failed` status. |
| `ModelArn` | string | no | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:(document-classifier\|entity-recognizer)/[a-zA-Z0-9](-*[a-zA-Z0-9])*(/version/[a-zA-Z0-9](-*[a-zA-Z0-9])*)?$` | The Amazon Resource Number (ARN) of the model to which the endpoint is attached. |
| `DesiredModelArn` | string | no | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:(document-classifier\|entity-recognizer)/[a-zA-Z0-9](-*[a-zA-Z0-9])*(/version/[a-zA-Z0-9](-*[a-zA-Z0-9])*)?$` | ARN of the new model to use for updating an existing endpoint. This ARN is going to be different from the model ARN when the update is in progress |
| `DesiredInferenceUnits` | integer | no | range 1.. | The desired number of inference units to be used by the model using this endpoint. Each inference unit represents of a throughput of 100 characters per second. |
| `CurrentInferenceUnits` | integer | no | range 1.. | The number of inference units currently used by the model using this endpoint. |
| `CreationTime` | timestamp | no |  | The creation date and time of the endpoint. |
| `LastModifiedTime` | timestamp | no |  | The date and time that the endpoint was last modified. |
| `DataAccessRoleArn` | string | no | length 20..2048; pattern `^arn:aws(-[^:]+)?:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the IAM role that grants Amazon Comprehend read access to trained custom models encrypted with a customer managed key (ModelKmsKeyId). |
| `DesiredDataAccessRoleArn` | string | no | length 20..2048; pattern `^arn:aws(-[^:]+)?:iam::[0-9]{12}:role/.+$` | Data access role ARN to use in case the new model is encrypted with a customer KMS key. |
| `FlywheelArn` | string | no | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:flywheel/[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The Amazon Resource Number (ARN) of the flywheel |

### EndpointStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `DELETING` |  |
| `FAILED` |  |
| `IN_SERVICE` |  |
| `UPDATING` |  |

### EntitiesDetectionJobFilter

- Kind: structure
- Provides information for filtering a list of entity detection jobs. For more information, see the [ListEntitiesDetectionJobs](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_ListEntitiesDetectionJobs.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobName` | string | no | length 1..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | Filters on the name of the job. |
| `JobStatus` | [JobStatus](shapes-1.md#jobstatus) | no |  | Filters the list of jobs based on job status. Returns only jobs with the specified status. |
| `SubmitTimeBefore` | timestamp | no |  | Filters the list of jobs based on the time that the job was submitted for processing. Returns only jobs submitted before the specified time. Jobs are returned in ascending order, oldest to newest. |
| `SubmitTimeAfter` | timestamp | no |  | Filters the list of jobs based on the time that the job was submitted for processing. Returns only jobs submitted after the specified time. Jobs are returned in descending order, newest to oldest. |

### Entity

- Kind: structure
- Provides information about an entity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Score` | float | no |  | The level of confidence that Amazon Comprehend has in the accuracy of the detection. |
| `Type` | [EntityType](shapes-1.md#entitytype) | no |  | The entity type. For entity detection using the built-in model, this field contains one of the standard entity types listed below.<br>For custom entity detection, this field contains one of the entity types that you specified when you trained your custom model. |
| `Text` | string | no | length 1.. | The text of the entity. |
| `BeginOffset` | integer | no |  | The zero-based offset from the beginning of the source text to the first character in the entity.<br>This field is empty for non-text input. |
| `EndOffset` | integer | no |  | The zero-based offset from the beginning of the source text to the last character in the entity.<br>This field is empty for non-text input. |
| `BlockReferences` | list<[BlockReference](shapes-1.md#blockreference)> | no |  | A reference to each block for this entity. This field is empty for plain-text input. |

### EntityLabel

- Kind: structure
- Specifies one of the label or labels that categorize the personally identifiable information (PII) entity being analyzed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [PiiEntityType](shapes-1.md#piientitytype) | no |  | The name of the label. |
| `Score` | float | no |  | The level of confidence that Amazon Comprehend has in the accuracy of the detection. |

### EntityRecognitionConfig

- Kind: structure
- Configuration required for an entity recognition model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EntityTypes` | list<[EntityTypesListItem](shapes-1.md#entitytypeslistitem)> | yes |  | Up to 25 entity types that the model is trained to recognize. |

### EntityRecognizerAnnotations

- Kind: structure
- Describes the annotations associated with a entity recognizer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Uri` | string | yes | length 0..1024; pattern `^s3://[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9](/.*)?$` | Specifies the Amazon S3 location where the annotations for an entity recognizer are located. The URI must be in the same Region as the API endpoint that you are calling. |
| `TestS3Uri` | string | no | length 0..1024; pattern `^s3://[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9](/.*)?$` | Specifies the Amazon S3 location where the test annotations for an entity recognizer are located. The URI must be in the same Region as the API endpoint that you are calling. |

### EntityRecognizerDataFormat

- Kind: enum

| Value | Description |
|---|---|
| `COMPREHEND_CSV` |  |
| `AUGMENTED_MANIFEST` |  |

### EntityRecognizerDocuments

- Kind: structure
- Describes the training documents submitted with an entity recognizer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Uri` | string | yes | length 0..1024; pattern `^s3://[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9](/.*)?$` | Specifies the Amazon S3 location where the training documents for an entity recognizer are located. The URI must be in the same Region as the API endpoint that you are calling. |
| `TestS3Uri` | string | no | length 0..1024; pattern `^s3://[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9](/.*)?$` | Specifies the Amazon S3 location where the test documents for an entity recognizer are located. The URI must be in the same Amazon Web Services Region as the API endpoint that you are calling. |
| `InputFormat` | [InputFormat](shapes-1.md#inputformat) | no |  | Specifies how the text in an input file should be processed. This is optional, and the default is ONE_DOC_PER_LINE. ONE_DOC_PER_FILE - Each file is considered a separate document. Use this option when you are processing large documents, such as newspaper articles or scientific papers. ONE_DOC_PER_LINE - Each line in a file is considered a separate document. Use this option when you are processing many short documents, such as text messages. |

### EntityRecognizerEntityList

- Kind: structure
- Describes the entity list submitted with an entity recognizer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Uri` | string | yes | length 0..1024; pattern `^s3://[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9](/.*)?$` | Specifies the Amazon S3 location where the entity list is located. The URI must be in the same Region as the API endpoint that you are calling. |

### EntityRecognizerEvaluationMetrics

- Kind: structure
- Detailed information about the accuracy of an entity recognizer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Precision` | double | no |  | A measure of the usefulness of the recognizer results in the test data. High precision means that the recognizer returned substantially more relevant results than irrelevant ones. |
| `Recall` | double | no |  | A measure of how complete the recognizer results are for the test data. High recall means that the recognizer returned most of the relevant results. |
| `F1Score` | double | no |  | A measure of how accurate the recognizer results are for the test data. It is derived from the `Precision` and `Recall` values. The `F1Score` is the harmonic average of the two scores. For plain text entity recognizer models, the range is 0 to 100, where 100 is the best score. For PDF/Word entity recognizer models, the range is 0 to 1, where 1 is the best score. |

### EntityRecognizerFilter

- Kind: structure
- Provides information for filtering a list of entity recognizers. You can only specify one filtering parameter in a request. For more information, see the `ListEntityRecognizers` operation./>

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [ModelStatus](shapes-1.md#modelstatus) | no |  | The status of an entity recognizer. |
| `RecognizerName` | string | no | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The name that you assigned the entity recognizer. |
| `SubmitTimeBefore` | timestamp | no |  | Filters the list of entities based on the time that the list was submitted for processing. Returns only jobs submitted before the specified time. Jobs are returned in descending order, newest to oldest. |
| `SubmitTimeAfter` | timestamp | no |  | Filters the list of entities based on the time that the list was submitted for processing. Returns only jobs submitted after the specified time. Jobs are returned in ascending order, oldest to newest. |

### EntityRecognizerInputDataConfig

- Kind: structure
- Specifies the format and location of the input data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataFormat` | [EntityRecognizerDataFormat](shapes-1.md#entityrecognizerdataformat) | no |  | The format of your training data:<br>- `COMPREHEND_CSV`: A CSV file that supplements your training documents. The CSV file contains information about the custom entities that your trained model will detect. The required format of the file depends on whether you are providing annotations or an entity list.<br>If you use this value, you must provide your CSV file by using either the `Annotations` or `EntityList` parameters. You must provide your training documents by using the `Documents` parameter.<br>- `AUGMENTED_MANIFEST`: A labeled dataset that is produced by Amazon SageMaker Ground Truth. This file is in JSON lines format. Each line is a complete JSON object that contains a training document and its labels. Each label annotates a named entity in the training document.<br>If you use this value, you must provide the `AugmentedManifests` parameter in your request.<br>If you don't specify a value, Amazon Comprehend uses `COMPREHEND_CSV` as the default. |
| `EntityTypes` | list<[EntityTypesListItem](shapes-1.md#entitytypeslistitem)> | yes |  | The entity types in the labeled training data that Amazon Comprehend uses to train the custom entity recognizer. Any entity types that you don't specify are ignored.<br>A maximum of 25 entity types can be used at one time to train an entity recognizer. Entity types must not contain the following invalid characters: \n (line break), \\n (escaped line break), \r (carriage return), \\r (escaped carriage return), \t (tab), \\t (escaped tab), space, and , (comma). |
| `Documents` | [EntityRecognizerDocuments](shapes-1.md#entityrecognizerdocuments) | no |  | The S3 location of the folder that contains the training documents for your custom entity recognizer.<br>This parameter is required if you set `DataFormat` to `COMPREHEND_CSV`. |
| `Annotations` | [EntityRecognizerAnnotations](shapes-1.md#entityrecognizerannotations) | no |  | The S3 location of the CSV file that annotates your training documents. |
| `EntityList` | [EntityRecognizerEntityList](shapes-1.md#entityrecognizerentitylist) | no |  | The S3 location of the CSV file that has the entity list for your custom entity recognizer. |
| `AugmentedManifests` | list<[AugmentedManifestsListItem](shapes-1.md#augmentedmanifestslistitem)> | no |  | A list of augmented manifest files that provide training data for your custom model. An augmented manifest file is a labeled dataset that is produced by Amazon SageMaker Ground Truth.<br>This parameter is required if you set `DataFormat` to `AUGMENTED_MANIFEST`. |

### EntityRecognizerMetadata

- Kind: structure
- Detailed information about an entity recognizer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NumberOfTrainedDocuments` | integer | no |  | The number of documents in the input data that were used to train the entity recognizer. Typically this is 80 to 90 percent of the input documents. |
| `NumberOfTestDocuments` | integer | no |  | The number of documents in the input data that were used to test the entity recognizer. Typically this is 10 to 20 percent of the input documents. |
| `EvaluationMetrics` | [EntityRecognizerEvaluationMetrics](shapes-1.md#entityrecognizerevaluationmetrics) | no |  | Detailed information about the accuracy of an entity recognizer. |
| `EntityTypes` | list<[EntityRecognizerMetadataEntityTypesListItem](shapes-1.md#entityrecognizermetadataentitytypeslistitem)> | no |  | Entity types from the metadata of an entity recognizer. |

### EntityRecognizerMetadataEntityTypesListItem

- Kind: structure
- Individual item from the list of entity types in the metadata of an entity recognizer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  | Type of entity from the list of entity types in the metadata of an entity recognizer. |
| `EvaluationMetrics` | [EntityTypesEvaluationMetrics](shapes-1.md#entitytypesevaluationmetrics) | no |  | Detailed information about the accuracy of the entity recognizer for a specific item on the list of entity types. |
| `NumberOfTrainMentions` | integer | no |  | Indicates the number of times the given entity type was seen in the training data. |

### EntityRecognizerOutputDataConfig

- Kind: structure
- Output data configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FlywheelStatsS3Prefix` | string | no | length 0..1024; pattern `^s3://[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9](/.*)?$` | The Amazon S3 prefix for the data lake location of the flywheel statistics. |

### EntityRecognizerSummary

- Kind: structure
- Describes the information about an entity recognizer and its versions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RecognizerName` | string | no | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The name that you assigned the entity recognizer. |
| `NumberOfVersions` | integer | no |  | The number of versions you created. |
| `LatestVersionCreatedAt` | timestamp | no |  | The time that the latest entity recognizer version was submitted for processing. |
| `LatestVersionName` | string | no | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The version name you assigned to the latest entity recognizer version. |
| `LatestVersionStatus` | [ModelStatus](shapes-1.md#modelstatus) | no |  | Provides the status of the latest entity recognizer version. |

### EntityType

- Kind: enum

| Value | Description |
|---|---|
| `PERSON` |  |
| `LOCATION` |  |
| `ORGANIZATION` |  |
| `COMMERCIAL_ITEM` |  |
| `EVENT` |  |
| `DATE` |  |
| `QUANTITY` |  |
| `TITLE` |  |
| `OTHER` |  |

### EntityTypesEvaluationMetrics

- Kind: structure
- Detailed information about the accuracy of an entity recognizer for a specific entity type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Precision` | double | no |  | A measure of the usefulness of the recognizer results for a specific entity type in the test data. High precision means that the recognizer returned substantially more relevant results than irrelevant ones. |
| `Recall` | double | no |  | A measure of how complete the recognizer results are for a specific entity type in the test data. High recall means that the recognizer returned most of the relevant results. |
| `F1Score` | double | no |  | A measure of how accurate the recognizer results are for a specific entity type in the test data. It is derived from the `Precision` and `Recall` values. The `F1Score` is the harmonic average of the two scores. The highest score is 1, and the worst score is 0. |

### EntityTypesListItem

- Kind: structure
- An entity type within a labeled training dataset that Amazon Comprehend uses to train a custom entity recognizer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | yes | length 0..64; pattern `^(?![^\n\r\t,]*\\n\|\\r\|\\t)[^\n\r\t,]+$` | An entity type within a labeled training dataset that Amazon Comprehend uses to train a custom entity recognizer.<br>Entity types must not contain the following invalid characters: \n (line break), \\n (escaped line break, \r (carriage return), \\r (escaped carriage return), \t (tab), \\t (escaped tab), and , (comma). |

### ErrorsListItem

- Kind: structure
- Text extraction encountered one or more page-level errors in the input document.<br>The `ErrorCode` contains one of the following values:<br>- TEXTRACT_BAD_PAGE - Amazon Textract cannot read the page. For more information about page limits in Amazon Textract, see [Page Quotas in Amazon Textract](https://docs.aws.amazon.com/textract/latest/dg/limits-document.html).<br>- TEXTRACT_PROVISIONED_THROUGHPUT_EXCEEDED - The number of requests exceeded your throughput limit. For more information about throughput quotas in Amazon Textract, see [Default quotas in Amazon Textract](https://docs.aws.amazon.com/textract/latest/dg/limits-quotas-explained.html).<br>- PAGE_CHARACTERS_EXCEEDED - Too many text characters on the page (10,000 characters maximum).<br>- PAGE_SIZE_EXCEEDED - The maximum page size is 10 MB.<br>- INTERNAL_SERVER_ERROR - The request encountered a service issue. Try the API request again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Page` | integer | no |  | Page number where the error occurred. |
| `ErrorCode` | [PageBasedErrorCode](shapes-1.md#pagebasederrorcode) | no |  | Error code for the cause of the error. |
| `ErrorMessage` | string | no | length 1.. | Text message explaining the reason for the error. |

### EventsDetectionJobFilter

- Kind: structure
- Provides information for filtering a list of event detection jobs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobName` | string | no | length 1..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | Filters on the name of the events detection job. |
| `JobStatus` | [JobStatus](shapes-1.md#jobstatus) | no |  | Filters the list of jobs based on job status. Returns only jobs with the specified status. |
| `SubmitTimeBefore` | timestamp | no |  | Filters the list of jobs based on the time that the job was submitted for processing. Returns only jobs submitted before the specified time. Jobs are returned in ascending order, oldest to newest. |
| `SubmitTimeAfter` | timestamp | no |  | Filters the list of jobs based on the time that the job was submitted for processing. Returns only jobs submitted after the specified time. Jobs are returned in descending order, newest to oldest. |

### EventsDetectionJobProperties

- Kind: structure
- Provides information about an events detection job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | no | length 1..32; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The identifier assigned to the events detection job. |
| `JobArn` | string | no | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:[a-zA-Z0-9-]{1,64}/[a-zA-Z0-9](-*[a-zA-Z0-9])*((/dataset/[a-zA-Z0-9](-*[a-zA-Z0-9])*)\|(/version/[a-zA-Z0-9](-*[a-zA-Z0-9])*))?$` | The Amazon Resource Name (ARN) of the events detection job. It is a unique, fully qualified identifier for the job. It includes the Amazon Web Services account, Amazon Web Services Region, and the job ID. The format of the ARN is as follows:<br>`arn:<partition>:comprehend:<region>:<account-id>:events-detection-job/<job-id>`<br>The following is an example job ARN:<br>`arn:aws:comprehend:us-west-2:111122223333:events-detection-job/1234abcd12ab34cd56ef1234567890ab` |
| `JobName` | string | no | length 1..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The name you assigned the events detection job. |
| `JobStatus` | [JobStatus](shapes-1.md#jobstatus) | no |  | The current status of the events detection job. |
| `Message` | string | no |  | A description of the status of the events detection job. |
| `SubmitTime` | timestamp | no |  | The time that the events detection job was submitted for processing. |
| `EndTime` | timestamp | no |  | The time that the events detection job completed. |
| `InputDataConfig` | [InputDataConfig](shapes-1.md#inputdataconfig) | no |  | The input data configuration that you supplied when you created the events detection job. |
| `OutputDataConfig` | [OutputDataConfig](shapes-1.md#outputdataconfig) | no |  | The output data configuration that you supplied when you created the events detection job. |
| `LanguageCode` | [LanguageCode](shapes-1.md#languagecode) | no |  | The language code of the input documents. |
| `DataAccessRoleArn` | string | no | length 20..2048; pattern `^arn:aws(-[^:]+)?:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the IAM role that grants Amazon Comprehend read access to your input data. |
| `TargetEventTypes` | list<string> | no | length 1.. | The types of events that are detected by the job. |

### ExtractedCharactersListItem

- Kind: structure
- Array of the number of characters extracted from each page.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Page` | integer | no |  | Page number. |
| `Count` | integer | no |  | Number of characters extracted from each page. |

### FlywheelFilter

- Kind: structure
- Filter the flywheels based on creation time or flywheel status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [FlywheelStatus](shapes-1.md#flywheelstatus) | no |  | Filter the flywheels based on the flywheel status. |
| `CreationTimeAfter` | timestamp | no |  | Filter the flywheels to include flywheels created after the specified time. |
| `CreationTimeBefore` | timestamp | no |  | Filter the flywheels to include flywheels created before the specified time. |

### FlywheelIterationFilter

- Kind: structure
- Filter the flywheel iterations based on creation time.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreationTimeAfter` | timestamp | no |  | Filter the flywheel iterations to include iterations created after the specified time. |
| `CreationTimeBefore` | timestamp | no |  | Filter the flywheel iterations to include iterations created before the specified time. |

### FlywheelIterationProperties

- Kind: structure
- The configuration properties of a flywheel iteration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FlywheelArn` | string | no | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:flywheel/[a-zA-Z0-9](-*[a-zA-Z0-9])*$` |  |
| `FlywheelIterationId` | string | no | length 0..63; pattern `^[0-9]{8}T[0-9]{6}Z$` |  |
| `CreationTime` | timestamp | no |  | The creation start time of the flywheel iteration. |
| `EndTime` | timestamp | no |  | The completion time of this flywheel iteration. |
| `Status` | [FlywheelIterationStatus](shapes-1.md#flywheeliterationstatus) | no |  | The status of the flywheel iteration. |
| `Message` | string | no |  | A description of the status of the flywheel iteration. |
| `EvaluatedModelArn` | string | no | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:(document-classifier\|entity-recognizer)/[a-zA-Z0-9](-*[a-zA-Z0-9])*(/version/[a-zA-Z0-9](-*[a-zA-Z0-9])*)?$` | The ARN of the evaluated model associated with this flywheel iteration. |
| `EvaluatedModelMetrics` | [FlywheelModelEvaluationMetrics](shapes-1.md#flywheelmodelevaluationmetrics) | no |  |  |
| `TrainedModelArn` | string | no | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:(document-classifier\|entity-recognizer)/[a-zA-Z0-9](-*[a-zA-Z0-9])*(/version/[a-zA-Z0-9](-*[a-zA-Z0-9])*)?$` | The ARN of the trained model associated with this flywheel iteration. |
| `TrainedModelMetrics` | [FlywheelModelEvaluationMetrics](shapes-1.md#flywheelmodelevaluationmetrics) | no |  | The metrics associated with the trained model. |
| `EvaluationManifestS3Prefix` | string | no | length 0..1024; pattern `^s3://[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9](/.*)?$` |  |

### FlywheelIterationStatus

- Kind: enum

| Value | Description |
|---|---|
| `TRAINING` |  |
| `EVALUATING` |  |
| `COMPLETED` |  |
| `FAILED` |  |
| `STOP_REQUESTED` |  |
| `STOPPED` |  |

### FlywheelModelEvaluationMetrics

- Kind: structure
- The evaluation metrics associated with the evaluated model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AverageF1Score` | double | no |  | The average F1 score from the evaluation metrics. |
| `AveragePrecision` | double | no |  | Average precision metric for the model. |
| `AverageRecall` | double | no |  | Average recall metric for the model. |
| `AverageAccuracy` | double | no |  | Average accuracy metric for the model. |

### FlywheelStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `ACTIVE` |  |
| `UPDATING` |  |
| `DELETING` |  |
| `FAILED` |  |

### FlywheelSummary

- Kind: structure
- Flywheel summary information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FlywheelArn` | string | no | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:flywheel/[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The Amazon Resource Number (ARN) of the flywheel |
| `ActiveModelArn` | string | no | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:(document-classifier\|entity-recognizer)/[a-zA-Z0-9](-*[a-zA-Z0-9])*(/version/[a-zA-Z0-9](-*[a-zA-Z0-9])*)?$` | ARN of the active model version for the flywheel. |
| `DataLakeS3Uri` | string | no | length 0..1024; pattern `^s3://[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9](/.*)?$` | Amazon S3 URI of the data lake location. |
| `Status` | [FlywheelStatus](shapes-1.md#flywheelstatus) | no |  | The status of the flywheel. |
| `ModelType` | [ModelType](shapes-1.md#modeltype) | no |  | Model type of the flywheel's model. |
| `Message` | string | no |  | A description of the status of the flywheel. |
| `CreationTime` | timestamp | no |  | Creation time of the flywheel. |
| `LastModifiedTime` | timestamp | no |  | Last modified time for the flywheel. |
| `LatestFlywheelIteration` | string | no | length 0..63; pattern `^[0-9]{8}T[0-9]{6}Z$` | The most recent flywheel iteration. |

### Geometry

- Kind: structure
- Information about the location of items on a document page.<br>For additional information, see [Geometry](https://docs.aws.amazon.com/textract/latest/dg/API_Geometry.html) in the Amazon Textract API reference.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BoundingBox` | [BoundingBox](shapes-1.md#boundingbox) | no |  | An axis-aligned coarse representation of the location of the recognized item on the document page. |
| `Polygon` | list<[Point](shapes-1.md#point)> | no |  | Within the bounding box, a fine-grained polygon around the recognized item. |

### InputDataConfig

- Kind: structure
- The input properties for an inference job. The document reader config field applies only to non-text inputs for custom analysis.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Uri` | string | yes | length 0..1024; pattern `^s3://[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9](/.*)?$` | The Amazon S3 URI for the input data. The URI must be in same Region as the API endpoint that you are calling. The URI can point to a single input file or it can provide the prefix for a collection of data files.<br>For example, if you use the URI `S3://bucketName/prefix`, if the prefix is a single file, Amazon Comprehend uses that file as input. If more than one file begins with the prefix, Amazon Comprehend uses all of them as input. |
| `InputFormat` | [InputFormat](shapes-1.md#inputformat) | no |  | Specifies how the text in an input file should be processed:<br>- `ONE_DOC_PER_FILE` - Each file is considered a separate document. Use this option when you are processing large documents, such as newspaper articles or scientific papers.<br>- `ONE_DOC_PER_LINE` - Each line in a file is considered a separate document. Use this option when you are processing many short documents, such as text messages. |
| `DocumentReaderConfig` | [DocumentReaderConfig](shapes-1.md#documentreaderconfig) | no |  | Provides configuration parameters to override the default actions for extracting text from PDF documents and image files. |

### InputFormat

- Kind: enum

| Value | Description |
|---|---|
| `ONE_DOC_PER_FILE` |  |
| `ONE_DOC_PER_LINE` |  |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An internal server error occurred. Retry your request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1.. |  |

### InvalidFilterException

- Kind: structure (error, client, HTTP 400)
- The filter specified for the operation is invalid. Specify a different filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1.. |  |

### InvalidRequestDetail

- Kind: structure
- Provides additional detail about why the request failed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Reason` | [InvalidRequestDetailReason](shapes-1.md#invalidrequestdetailreason) | no |  | Reason codes include the following values:<br>- DOCUMENT_SIZE_EXCEEDED - Document size is too large. Check the size of your file and resubmit the request.<br>- UNSUPPORTED_DOC_TYPE - Document type is not supported. Check the file type and resubmit the request.<br>- PAGE_LIMIT_EXCEEDED - Too many pages in the document. Check the number of pages in your file and resubmit the request.<br>- TEXTRACT_ACCESS_DENIED - Access denied to Amazon Textract. Verify that your account has permission to use Amazon Textract API operations and resubmit the request.<br>- NOT_TEXTRACT_JSON - Document is not Amazon Textract JSON format. Verify the format and resubmit the request.<br>- MISMATCHED_TOTAL_PAGE_COUNT - Check the number of pages in your file and resubmit the request.<br>- INVALID_DOCUMENT - Invalid document. Check the file and resubmit the request. |

### InvalidRequestDetailReason

- Kind: enum

| Value | Description |
|---|---|
| `DOCUMENT_SIZE_EXCEEDED` |  |
| `UNSUPPORTED_DOC_TYPE` |  |
| `PAGE_LIMIT_EXCEEDED` |  |
| `TEXTRACT_ACCESS_DENIED` |  |

### InvalidRequestException

- Kind: structure (error, client, HTTP 400)
- The request is invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1.. |  |
| `Reason` | [InvalidRequestReason](shapes-1.md#invalidrequestreason) | no |  |  |
| `Detail` | [InvalidRequestDetail](shapes-1.md#invalidrequestdetail) | no |  |  |

### InvalidRequestReason

- Kind: enum

| Value | Description |
|---|---|
| `INVALID_DOCUMENT` |  |

### JobNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified job was not found. Check the job ID and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1.. |  |

### JobStatus

- Kind: enum

| Value | Description |
|---|---|
| `SUBMITTED` |  |
| `IN_PROGRESS` |  |
| `COMPLETED` |  |
| `FAILED` |  |
| `STOP_REQUESTED` |  |
| `STOPPED` |  |

### KeyPhrase

- Kind: structure
- Describes a key noun phrase.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Score` | float | no |  | The level of confidence that Amazon Comprehend has in the accuracy of the detection. |
| `Text` | string | no | length 1.. | The text of a key noun phrase. |
| `BeginOffset` | integer | no |  | The zero-based offset from the beginning of the source text to the first character in the key phrase. |
| `EndOffset` | integer | no |  | The zero-based offset from the beginning of the source text to the last character in the key phrase. |

### KeyPhrasesDetectionJobFilter

- Kind: structure
- Provides information for filtering a list of key phrase detection jobs. For more information, see the [ListKeyPhrasesDetectionJobs](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_ListKeyPhrasesDetectionJobs.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobName` | string | no | length 1..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | Filters on the name of the job. |
| `JobStatus` | [JobStatus](shapes-1.md#jobstatus) | no |  | Filters the list of jobs based on job status. Returns only jobs with the specified status. |
| `SubmitTimeBefore` | timestamp | no |  | Filters the list of jobs based on the time that the job was submitted for processing. Returns only jobs submitted before the specified time. Jobs are returned in ascending order, oldest to newest. |
| `SubmitTimeAfter` | timestamp | no |  | Filters the list of jobs based on the time that the job was submitted for processing. Returns only jobs submitted after the specified time. Jobs are returned in descending order, newest to oldest. |

### KmsKeyValidationException

- Kind: structure (error, client, HTTP 400)
- The KMS customer managed key (CMK) entered cannot be validated. Verify the key and re-enter it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1.. |  |

### LanguageCode

- Kind: enum

| Value | Description |
|---|---|
| `en` |  |
| `es` |  |
| `fr` |  |
| `de` |  |
| `it` |  |
| `pt` |  |
| `ar` |  |
| `hi` |  |
| `ja` |  |
| `ko` |  |
| `zh` |  |
| `zh-TW` |  |

### MentionSentiment

- Kind: structure
- Contains the sentiment and sentiment score for one mention of an entity.<br>For more information about targeted sentiment, see [Targeted sentiment](https://docs.aws.amazon.com/comprehend/latest/dg/how-targeted-sentiment.html) in the Amazon Comprehend Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Sentiment` | [SentimentType](shapes-1.md#sentimenttype) | no |  | The sentiment of the mention. |
| `SentimentScore` | [SentimentScore](shapes-1.md#sentimentscore) | no |  |  |

### ModelStatus

- Kind: enum

| Value | Description |
|---|---|
| `SUBMITTED` |  |
| `TRAINING` |  |
| `DELETING` |  |
| `STOP_REQUESTED` |  |
| `STOPPED` |  |
| `IN_ERROR` |  |
| `TRAINED` |  |
| `TRAINED_WITH_WARNING` |  |

### ModelType

- Kind: enum

| Value | Description |
|---|---|
| `DOCUMENT_CLASSIFIER` |  |
| `ENTITY_RECOGNIZER` |  |

### OutputDataConfig

- Kind: structure
- Provides configuration parameters for the output of inference jobs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Uri` | string | yes | length 0..1024; pattern `^s3://[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9](/.*)?$` | When you use the `OutputDataConfig` object with asynchronous operations, you specify the Amazon S3 location where you want to write the output data. The URI must be in the same Region as the API endpoint that you are calling. The location is used as the prefix for the actual location of the output file.<br>When the topic detection job is finished, the service creates an output file in a directory specific to the job. The `S3Uri` field contains the location of the output file, called `output.tar.gz`. It is a compressed archive that contains the ouput of the operation.<br>For a PII entity detection job, the output file is plain text, not a compressed archive. The output file name is the same as the input file, with `.out` appended at the end. |
| `KmsKeyId` | string | no | length 0..2048; pattern `^\p{ASCII}+$` | ID for the Amazon Web Services Key Management Service (KMS) key that Amazon Comprehend uses to encrypt the output results from an analysis job. Specify the Key Id of a symmetric key, because you cannot use an asymmetric key for uploading data to S3.<br>The KmsKeyId can be one of the following formats:<br>- KMS Key ID: `"1234abcd-12ab-34cd-56ef-1234567890ab"`<br>- Amazon Resource Name (ARN) of a KMS Key: `"arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab"`<br>- KMS Key Alias: `"alias/ExampleAlias"`<br>- ARN of a KMS Key Alias: `"arn:aws:kms:us-west-2:111122223333:alias/ExampleAlias"` |

### PageBasedErrorCode

- Kind: enum

| Value | Description |
|---|---|
| `TEXTRACT_BAD_PAGE` |  |
| `TEXTRACT_PROVISIONED_THROUGHPUT_EXCEEDED` |  |
| `PAGE_CHARACTERS_EXCEEDED` |  |
| `PAGE_SIZE_EXCEEDED` |  |
| `INTERNAL_SERVER_ERROR` |  |

### PageBasedWarningCode

- Kind: enum

| Value | Description |
|---|---|
| `INFERENCING_PLAINTEXT_WITH_NATIVE_TRAINED_MODEL` |  |
| `INFERENCING_NATIVE_DOCUMENT_WITH_PLAINTEXT_TRAINED_MODEL` |  |

### PartOfSpeechTag

- Kind: structure
- Identifies the part of speech represented by the token and gives the confidence that Amazon Comprehend has that the part of speech was correctly identified. For more information about the parts of speech that Amazon Comprehend can identify, see [Syntax](https://docs.aws.amazon.com/comprehend/latest/dg/how-syntax.html) in the Comprehend Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Tag` | [PartOfSpeechTagType](shapes-1.md#partofspeechtagtype) | no |  | Identifies the part of speech that the token represents. |
| `Score` | float | no |  | The confidence that Amazon Comprehend has that the part of speech was correctly identified. |

### PartOfSpeechTagType

- Kind: enum

| Value | Description |
|---|---|
| `ADJ` |  |
| `ADP` |  |
| `ADV` |  |
| `AUX` |  |
| `CONJ` |  |
| `CCONJ` |  |
| `DET` |  |
| `INTJ` |  |
| `NOUN` |  |
| `NUM` |  |
| `O` |  |
| `PART` |  |
| `PRON` |  |
| `PROPN` |  |
| `PUNCT` |  |
| `SCONJ` |  |
| `SYM` |  |
| `VERB` |  |

### PiiEntitiesDetectionJobFilter

- Kind: structure
- Provides information for filtering a list of PII entity detection jobs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobName` | string | no | length 1..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | Filters on the name of the job. |
| `JobStatus` | [JobStatus](shapes-1.md#jobstatus) | no |  | Filters the list of jobs based on job status. Returns only jobs with the specified status. |
| `SubmitTimeBefore` | timestamp | no |  | Filters the list of jobs based on the time that the job was submitted for processing. Returns only jobs submitted before the specified time. Jobs are returned in ascending order, oldest to newest. |
| `SubmitTimeAfter` | timestamp | no |  | Filters the list of jobs based on the time that the job was submitted for processing. Returns only jobs submitted after the specified time. Jobs are returned in descending order, newest to oldest. |

### PiiEntitiesDetectionJobProperties

- Kind: structure
- Provides information about a PII entities detection job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | no | length 1..32; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The identifier assigned to the PII entities detection job. |
| `JobArn` | string | no | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:[a-zA-Z0-9-]{1,64}/[a-zA-Z0-9](-*[a-zA-Z0-9])*((/dataset/[a-zA-Z0-9](-*[a-zA-Z0-9])*)\|(/version/[a-zA-Z0-9](-*[a-zA-Z0-9])*))?$` | The Amazon Resource Name (ARN) of the PII entities detection job. It is a unique, fully qualified identifier for the job. It includes the Amazon Web Services account, Amazon Web Services Region, and the job ID. The format of the ARN is as follows:<br>`arn:<partition>:comprehend:<region>:<account-id>:pii-entities-detection-job/<job-id>`<br>The following is an example job ARN:<br>`arn:aws:comprehend:us-west-2:111122223333:pii-entities-detection-job/1234abcd12ab34cd56ef1234567890ab` |
| `JobName` | string | no | length 1..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The name that you assigned the PII entities detection job. |
| `JobStatus` | [JobStatus](shapes-1.md#jobstatus) | no |  | The current status of the PII entities detection job. If the status is `FAILED`, the `Message` field shows the reason for the failure. |
| `Message` | string | no |  | A description of the status of a job. |
| `SubmitTime` | timestamp | no |  | The time that the PII entities detection job was submitted for processing. |
| `EndTime` | timestamp | no |  | The time that the PII entities detection job completed. |
| `InputDataConfig` | [InputDataConfig](shapes-1.md#inputdataconfig) | no |  | The input properties for a PII entities detection job. |
| `OutputDataConfig` | [PiiOutputDataConfig](shapes-1.md#piioutputdataconfig) | no |  | The output data configuration that you supplied when you created the PII entities detection job. |
| `RedactionConfig` | [RedactionConfig](shapes-1.md#redactionconfig) | no |  | Provides configuration parameters for PII entity redaction.<br>This parameter is required if you set the `Mode` parameter to `ONLY_REDACTION`. In that case, you must provide a `RedactionConfig` definition that includes the `PiiEntityTypes` parameter. |
| `LanguageCode` | [LanguageCode](shapes-1.md#languagecode) | no |  | The language code of the input documents. |
| `DataAccessRoleArn` | string | no | length 20..2048; pattern `^arn:aws(-[^:]+)?:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the IAM role that grants Amazon Comprehend read access to your input data. |
| `Mode` | [PiiEntitiesDetectionMode](shapes-1.md#piientitiesdetectionmode) | no |  | Specifies whether the output provides the locations (offsets) of PII entities or a file in which PII entities are redacted. |

### PiiEntitiesDetectionMaskMode

- Kind: enum

| Value | Description |
|---|---|
| `MASK` |  |
| `REPLACE_WITH_PII_ENTITY_TYPE` |  |

### PiiEntitiesDetectionMode

- Kind: enum

| Value | Description |
|---|---|
| `ONLY_REDACTION` |  |
| `ONLY_OFFSETS` |  |

### PiiEntity

- Kind: structure
- Provides information about a PII entity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Score` | float | no |  | The level of confidence that Amazon Comprehend has in the accuracy of the detection. |
| `Type` | [PiiEntityType](shapes-1.md#piientitytype) | no |  | The entity's type. |
| `BeginOffset` | integer | no |  | The zero-based offset from the beginning of the source text to the first character in the entity. |
| `EndOffset` | integer | no |  | The zero-based offset from the beginning of the source text to the last character in the entity. |

### PiiEntityType

- Kind: enum

| Value | Description |
|---|---|
| `BANK_ACCOUNT_NUMBER` |  |
| `BANK_ROUTING` |  |
| `CREDIT_DEBIT_NUMBER` |  |
| `CREDIT_DEBIT_CVV` |  |
| `CREDIT_DEBIT_EXPIRY` |  |
| `PIN` |  |
| `EMAIL` |  |
| `ADDRESS` |  |
| `NAME` |  |
| `PHONE` |  |
| `SSN` |  |
| `DATE_TIME` |  |
| `PASSPORT_NUMBER` |  |
| `DRIVER_ID` |  |
| `URL` |  |
| `AGE` |  |
| `USERNAME` |  |
| `PASSWORD` |  |
| `AWS_ACCESS_KEY` |  |
| `AWS_SECRET_KEY` |  |
| `IP_ADDRESS` |  |
| `MAC_ADDRESS` |  |
| `ALL` |  |
| `LICENSE_PLATE` |  |
| `VEHICLE_IDENTIFICATION_NUMBER` |  |
| `UK_NATIONAL_INSURANCE_NUMBER` |  |
| `CA_SOCIAL_INSURANCE_NUMBER` |  |
| `US_INDIVIDUAL_TAX_IDENTIFICATION_NUMBER` |  |
| `UK_UNIQUE_TAXPAYER_REFERENCE_NUMBER` |  |
| `IN_PERMANENT_ACCOUNT_NUMBER` |  |
| `IN_NREGA` |  |
| `INTERNATIONAL_BANK_ACCOUNT_NUMBER` |  |
| `SWIFT_CODE` |  |
| `UK_NATIONAL_HEALTH_SERVICE_NUMBER` |  |
| `CA_HEALTH_NUMBER` |  |
| `IN_AADHAAR` |  |
| `IN_VOTER_NUMBER` |  |

### PiiOutputDataConfig

- Kind: structure
- Provides configuration parameters for the output of PII entity detection jobs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Uri` | string | yes | length 0..1024; pattern `^s3://[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9](/.*)?$` | When you use the `PiiOutputDataConfig` object with asynchronous operations, you specify the Amazon S3 location where you want to write the output data.<br>For a PII entity detection job, the output file is plain text, not a compressed archive. The output file name is the same as the input file, with `.out` appended at the end. |
| `KmsKeyId` | string | no | length 0..2048; pattern `^\p{ASCII}+$` | ID for the Amazon Web Services Key Management Service (KMS) key that Amazon Comprehend uses to encrypt the output results from an analysis job. |

### Point

- Kind: structure
- The X and Y coordinates of a point on a document page.<br>For additional information, see [Point](https://docs.aws.amazon.com/textract/latest/dg/API_Point.html) in the Amazon Textract API reference.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `X` | float | no |  | The value of the X coordinate for a point on a polygon |
| `Y` | float | no |  | The value of the Y coordinate for a point on a polygon |

### RedactionConfig

- Kind: structure
- Provides configuration parameters for PII entity redaction.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PiiEntityTypes` | list<[PiiEntityType](shapes-1.md#piientitytype)> | no |  | An array of the types of PII entities that Amazon Comprehend detects in the input text for your request. |
| `MaskMode` | [PiiEntitiesDetectionMaskMode](shapes-1.md#piientitiesdetectionmaskmode) | no |  | Specifies whether the PII entity is redacted with the mask character or the entity type. |
| `MaskCharacter` | string | no | length 1..1; pattern `^[!@#$%&*]$` | A character that replaces each character in the redacted PII entity. |

### RelationshipType

- Kind: enum

| Value | Description |
|---|---|
| `CHILD` |  |

### RelationshipsListItem

- Kind: structure
- List of child blocks for the current block.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Ids` | list<string> | no |  | Identifers of the child blocks. |
| `Type` | [RelationshipType](shapes-1.md#relationshiptype) | no |  | Only supported relationship is a child relationship. |

### ResourceInUseException

- Kind: structure (error, client, HTTP 400)
- The specified resource name is already in use. Use a different name and try your request again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1.. |  |

### ResourceLimitExceededException

- Kind: structure (error, client, HTTP 400)
- The maximum number of resources per account has been exceeded. Review the resources, and then try your request again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1.. |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified resource ARN was not found. Check the ARN and try your request again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1.. |  |

### ResourceUnavailableException

- Kind: structure (error, client, HTTP 404)
- The specified resource is not available. Check the resource and try your request again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1.. |  |

### SentimentDetectionJobFilter

- Kind: structure
- Provides information for filtering a list of sentiment detection jobs. For more information, see the [ListSentimentDetectionJobs](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_ListSentimentDetectionJobs.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobName` | string | no | length 1..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | Filters on the name of the job. |
| `JobStatus` | [JobStatus](shapes-1.md#jobstatus) | no |  | Filters the list of jobs based on job status. Returns only jobs with the specified status. |
| `SubmitTimeBefore` | timestamp | no |  | Filters the list of jobs based on the time that the job was submitted for processing. Returns only jobs submitted before the specified time. Jobs are returned in ascending order, oldest to newest. |
| `SubmitTimeAfter` | timestamp | no |  | Filters the list of jobs based on the time that the job was submitted for processing. Returns only jobs submitted after the specified time. Jobs are returned in descending order, newest to oldest. |

### SentimentScore

- Kind: structure
- Describes the level of confidence that Amazon Comprehend has in the accuracy of its detection of sentiments.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Positive` | float | no |  | The level of confidence that Amazon Comprehend has in the accuracy of its detection of the `POSITIVE` sentiment. |
| `Negative` | float | no |  | The level of confidence that Amazon Comprehend has in the accuracy of its detection of the `NEGATIVE` sentiment. |
| `Neutral` | float | no |  | The level of confidence that Amazon Comprehend has in the accuracy of its detection of the `NEUTRAL` sentiment. |
| `Mixed` | float | no |  | The level of confidence that Amazon Comprehend has in the accuracy of its detection of the `MIXED` sentiment. |

### SentimentType

- Kind: enum

| Value | Description |
|---|---|
| `POSITIVE` |  |
| `NEGATIVE` |  |
| `NEUTRAL` |  |
| `MIXED` |  |

### Split

- Kind: enum

| Value | Description |
|---|---|
| `TRAIN` |  |
| `TEST` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/comprehend/service/2017-11-27/comprehend-2017-11-27.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Corrected from the official docs: the model documentation of `BatchDetectDominantLanguageItemResult` says "The result of calling the operation."; the pinned model has no operation name at that place (only the two spaces around it remain), so the sentence names no API there; the API Reference page has the name, as a link to the operation page. The Amazon Comprehend API Reference (BatchDetectDominantLanguageItemResult) (https://docs.aws.amazon.com/comprehend/latest/APIReference/API_BatchDetectDominantLanguageItemResult.html, retrieved 2026-12-17) states "The result of calling the BatchDetectDominantLanguage operation.". The page shows the corrected text "The result of calling the [BatchDetectDominantLanguage](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_BatchDetectDominantLanguage.html) operation. The operation returns one object for each document that is successfully processed by the operation." instead of the model text.
- Corrected from the official docs: the model documentation of `BatchDetectEntitiesItemResult` says "The result of calling the operation."; the pinned model has no operation name at that place (only the two spaces around it remain), so the sentence names no API there; the API Reference page has the name, as a link to the operation page. The Amazon Comprehend API Reference (BatchDetectEntitiesItemResult) (https://docs.aws.amazon.com/comprehend/latest/APIReference/API_BatchDetectEntitiesItemResult.html, retrieved 2026-12-17) states "The result of calling the BatchDetectEntities operation.". The page shows the corrected text "The result of calling the [BatchDetectEntities](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_BatchDetectEntities.html) operation. The operation returns one object for each document that is successfully processed by the operation." instead of the model text.
- Corrected from the official docs: the model documentation of `BatchDetectKeyPhrasesItemResult` says "The result of calling the operation."; the pinned model has no operation name at that place (only the two spaces around it remain), so the sentence names no API there; the API Reference page has the name, as a link to the operation page. The Amazon Comprehend API Reference (BatchDetectKeyPhrasesItemResult) (https://docs.aws.amazon.com/comprehend/latest/APIReference/API_BatchDetectKeyPhrasesItemResult.html, retrieved 2026-12-17) states "The result of calling the BatchDetectKeyPhrases operation.". The page shows the corrected text "The result of calling the [BatchDetectKeyPhrases](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_BatchDetectKeyPhrases.html) operation. The operation returns one object for each document that is successfully processed by the operation." instead of the model text.
- Corrected from the official docs: the model documentation of `BatchDetectSentimentItemResult` says "The result of calling the operation."; the pinned model has no operation name at that place (only the two spaces around it remain), so the sentence names no API there; the API Reference page has the name, as a link to the operation page. The Amazon Comprehend API Reference (BatchDetectSentimentItemResult) (https://docs.aws.amazon.com/comprehend/latest/APIReference/API_BatchDetectSentimentItemResult.html, retrieved 2026-12-17) states "The result of calling the BatchDetectSentiment operation.". The page shows the corrected text "The result of calling the [BatchDetectSentiment](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_BatchDetectSentiment.html) operation. The operation returns one object for each document that is successfully processed by the operation." instead of the model text.
- Corrected from the official docs: the model documentation of `DocumentClassificationJobFilter` says "For more information, see the operation."; the pinned model has no operation name at that place (only the two spaces around it remain), so the sentence names no API there; the API Reference page has the name, as a link to the operation page. The Amazon Comprehend API Reference (DocumentClassificationJobFilter) (https://docs.aws.amazon.com/comprehend/latest/APIReference/API_DocumentClassificationJobFilter.html, retrieved 2026-12-17) states "For more information, see the ListDocumentClassificationJobs operation.". The page shows the corrected text "Provides information for filtering a list of document classification jobs. For more information, see the [ListDocumentClassificationJobs](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_ListDocumentClassificationJobs.html) operation. You can provide only one filter parameter in each request." instead of the model text.
- Corrected from the official docs: the model documentation of `DominantLanguageDetectionJobFilter` says "For more information, see the operation."; the pinned model has no operation name at that place (only the two spaces around it remain), so the sentence names no API there; the API Reference page has the name, as a link to the operation page. The Amazon Comprehend API Reference (DominantLanguageDetectionJobFilter) (https://docs.aws.amazon.com/comprehend/latest/APIReference/API_DominantLanguageDetectionJobFilter.html, retrieved 2026-12-17) states "For more information, see the ListDominantLanguageDetectionJobs operation.". The page shows the corrected text "Provides information for filtering a list of dominant language detection jobs. For more information, see the [ListDominantLanguageDetectionJobs](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_ListDominantLanguageDetectionJobs.html) operation." instead of the model text.
- Corrected from the official docs: the model documentation of `EntitiesDetectionJobFilter` says "filtering a list of dominant language detection jobs. For more information, see the operation."; the pinned model has no operation name at that place (only the two spaces around it remain), so the sentence names no API there; the API Reference page has the name, as a link to the operation page; the sentence also says "dominant language detection jobs", while this filter is for entity detection jobs, as the operation that takes it says. The API Reference page of the data type has the operation name but repeats "dominant language detection jobs". The Amazon Comprehend API Reference (ListEntitiesDetectionJobs) (https://docs.aws.amazon.com/comprehend/latest/APIReference/API_ListEntitiesDetectionJobs.html, retrieved 2026-12-17) states "Gets a list of the entity detection jobs that you have submitted.". The page shows the corrected text "Provides information for filtering a list of entity detection jobs. For more information, see the [ListEntitiesDetectionJobs](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_ListEntitiesDetectionJobs.html) operation." instead of the model text.
- Corrected from the official docs: the model documentation of `KeyPhrasesDetectionJobFilter` says "filtering a list of dominant language detection jobs. For more information, see the operation."; the pinned model has no operation name at that place (only the two spaces around it remain), so the sentence names no API there; the API Reference page has the name, as a link to the operation page; the sentence also says "dominant language detection jobs", while this filter is for key phrase detection jobs, as the operation that takes it says. The API Reference page of the data type has the operation name but repeats "dominant language detection jobs". The Amazon Comprehend API Reference (ListKeyPhrasesDetectionJobs) (https://docs.aws.amazon.com/comprehend/latest/APIReference/API_ListKeyPhrasesDetectionJobs.html, retrieved 2026-12-17) states "Get a list of key phrase detection jobs that you have submitted.". The page shows the corrected text "Provides information for filtering a list of key phrase detection jobs. For more information, see the [ListKeyPhrasesDetectionJobs](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_ListKeyPhrasesDetectionJobs.html) operation." instead of the model text.
- Corrected from the official docs: the model documentation of `SentimentDetectionJobFilter` says "filtering a list of dominant language detection jobs. For more information, see the operation."; the pinned model has no operation name at that place (only the two spaces around it remain), so the sentence names no API there; the API Reference page has the name, as a link to the operation page; the sentence also says "dominant language detection jobs", while this filter is for sentiment detection jobs, as the operation that takes it says. The API Reference page of the data type has the operation name but repeats "dominant language detection jobs". The Amazon Comprehend API Reference (ListSentimentDetectionJobs) (https://docs.aws.amazon.com/comprehend/latest/APIReference/API_ListSentimentDetectionJobs.html, retrieved 2026-12-17) states "Gets a list of sentiment detection jobs that you have submitted.". The page shows the corrected text "Provides information for filtering a list of sentiment detection jobs. For more information, see the [ListSentimentDetectionJobs](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_ListSentimentDetectionJobs.html) operation." instead of the model text.

## Related

- [README](README.md)
