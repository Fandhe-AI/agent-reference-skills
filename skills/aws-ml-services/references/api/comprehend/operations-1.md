---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/comprehend/service/2017-11-27/comprehend-2017-11-27.json
---

# Amazon Comprehend operations (comprehend) (part 1/2)

## Signature / Usage

Operations of `comprehend` (sdkId `Comprehend`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `BatchDetectDominantLanguage`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: Comprehend_20171127.BatchDetectDominantLanguage
```

## Options / Props

### `BatchDetectDominantLanguage`

- Determines the dominant language of the input text for a batch of documents. For a list of languages that Amazon Comprehend can detect, see [Amazon Comprehend Supported Languages](https://docs.aws.amazon.com/comprehend/latest/dg/how-languages.html).
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.BatchDetectDominantLanguage`
- CLI: `aws comprehend batch-detect-dominant-language`
- boto3: `batch_detect_dominant_language` (client `comprehend`)
- IAM actions: `comprehend:BatchDetectDominantLanguage`

Request (`BatchDetectDominantLanguageRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TextList` | list<string> | yes | length 1..; sensitive | A list containing the UTF-8 encoded text of the input documents. The list can contain a maximum of 25 documents. Each document should contain at least 20 characters. The maximum size of each document is 5 KB. |

Response (`BatchDetectDominantLanguageResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResultList` | list<[BatchDetectDominantLanguageItemResult](shapes-1.md#batchdetectdominantlanguageitemresult)> |  | A list of [BatchDetectDominantLanguageItemResult](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_BatchDetectDominantLanguageItemResult.html) objects containing the results of the operation. The results are sorted in ascending order by the `Index` field and match the order of the documents in the input list. If all of the documents contain an error, the `ResultList` is empty. |
| `ErrorList` | list<[BatchItemError](shapes-1.md#batchitemerror)> |  | A list containing one [BatchItemError](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_BatchItemError.html) object for each document that contained an error. The results are sorted in ascending order by the `Index` field and match the order of the documents in the input list. If there are no errors in the batch, the `ErrorList` is empty. |

Errors: [`BatchSizeLimitExceededException`](shapes-1.md#batchsizelimitexceededexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`TextSizeLimitExceededException`](shapes-2.md#textsizelimitexceededexception)

### `BatchDetectEntities`

- Inspects the text of a batch of documents for named entities and returns information about them. For more information about named entities, see [Entities](https://docs.aws.amazon.com/comprehend/latest/dg/how-entities.html) in the Comprehend Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.BatchDetectEntities`
- CLI: `aws comprehend batch-detect-entities`
- boto3: `batch_detect_entities` (client `comprehend`)
- IAM actions: `comprehend:BatchDetectEntities`

Request (`BatchDetectEntitiesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TextList` | list<string> | yes | length 1..; sensitive | A list containing the UTF-8 encoded text of the input documents. The list can contain a maximum of 25 documents. The maximum size of each document is 5 KB. |
| `LanguageCode` | [LanguageCode](shapes-1.md#languagecode) | yes |  | The language of the input documents. You can specify any of the primary languages supported by Amazon Comprehend. All documents must be in the same language. |

Response (`BatchDetectEntitiesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResultList` | list<[BatchDetectEntitiesItemResult](shapes-1.md#batchdetectentitiesitemresult)> |  | A list of [BatchDetectEntitiesItemResult](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_BatchDetectEntitiesItemResult.html) objects containing the results of the operation. The results are sorted in ascending order by the `Index` field and match the order of the documents in the input list. If all of the documents contain an error, the `ResultList` is empty. |
| `ErrorList` | list<[BatchItemError](shapes-1.md#batchitemerror)> |  | A list containing one [BatchItemError](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_BatchItemError.html) object for each document that contained an error. The results are sorted in ascending order by the `Index` field and match the order of the documents in the input list. If there are no errors in the batch, the `ErrorList` is empty. |

Errors: [`BatchSizeLimitExceededException`](shapes-1.md#batchsizelimitexceededexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`TextSizeLimitExceededException`](shapes-2.md#textsizelimitexceededexception), [`UnsupportedLanguageException`](shapes-2.md#unsupportedlanguageexception)

### `BatchDetectKeyPhrases`

- Detects the key noun phrases found in a batch of documents.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.BatchDetectKeyPhrases`
- CLI: `aws comprehend batch-detect-key-phrases`
- boto3: `batch_detect_key_phrases` (client `comprehend`)
- IAM actions: `comprehend:BatchDetectKeyPhrases`

Request (`BatchDetectKeyPhrasesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TextList` | list<string> | yes | length 1..; sensitive | A list containing the UTF-8 encoded text of the input documents. The list can contain a maximum of 25 documents. The maximum size of each document is 5 KB. |
| `LanguageCode` | [LanguageCode](shapes-1.md#languagecode) | yes |  | The language of the input documents. You can specify any of the primary languages supported by Amazon Comprehend. All documents must be in the same language. |

Response (`BatchDetectKeyPhrasesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResultList` | list<[BatchDetectKeyPhrasesItemResult](shapes-1.md#batchdetectkeyphrasesitemresult)> |  | A list of [BatchDetectKeyPhrasesItemResult](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_BatchDetectKeyPhrasesItemResult.html) objects containing the results of the operation. The results are sorted in ascending order by the `Index` field and match the order of the documents in the input list. If all of the documents contain an error, the `ResultList` is empty. |
| `ErrorList` | list<[BatchItemError](shapes-1.md#batchitemerror)> |  | A list containing one [BatchItemError](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_BatchItemError.html) object for each document that contained an error. The results are sorted in ascending order by the `Index` field and match the order of the documents in the input list. If there are no errors in the batch, the `ErrorList` is empty. |

Errors: [`BatchSizeLimitExceededException`](shapes-1.md#batchsizelimitexceededexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`TextSizeLimitExceededException`](shapes-2.md#textsizelimitexceededexception), [`UnsupportedLanguageException`](shapes-2.md#unsupportedlanguageexception)

### `BatchDetectSentiment`

- Inspects a batch of documents and returns an inference of the prevailing sentiment, `POSITIVE`, `NEUTRAL`, `MIXED`, or `NEGATIVE`, in each one.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.BatchDetectSentiment`
- CLI: `aws comprehend batch-detect-sentiment`
- boto3: `batch_detect_sentiment` (client `comprehend`)
- IAM actions: `comprehend:BatchDetectSentiment`

Request (`BatchDetectSentimentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TextList` | list<string> | yes | length 1..; sensitive | A list containing the UTF-8 encoded text of the input documents. The list can contain a maximum of 25 documents. The maximum size of each document is 5 KB. |
| `LanguageCode` | [LanguageCode](shapes-1.md#languagecode) | yes |  | The language of the input documents. You can specify any of the primary languages supported by Amazon Comprehend. All documents must be in the same language. |

Response (`BatchDetectSentimentResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResultList` | list<[BatchDetectSentimentItemResult](shapes-1.md#batchdetectsentimentitemresult)> |  | A list of [BatchDetectSentimentItemResult](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_BatchDetectSentimentItemResult.html) objects containing the results of the operation. The results are sorted in ascending order by the `Index` field and match the order of the documents in the input list. If all of the documents contain an error, the `ResultList` is empty. |
| `ErrorList` | list<[BatchItemError](shapes-1.md#batchitemerror)> |  | A list containing one [BatchItemError](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_BatchItemError.html) object for each document that contained an error. The results are sorted in ascending order by the `Index` field and match the order of the documents in the input list. If there are no errors in the batch, the `ErrorList` is empty. |

Errors: [`BatchSizeLimitExceededException`](shapes-1.md#batchsizelimitexceededexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`TextSizeLimitExceededException`](shapes-2.md#textsizelimitexceededexception), [`UnsupportedLanguageException`](shapes-2.md#unsupportedlanguageexception)

### `BatchDetectSyntax`

- Inspects the text of a batch of documents for the syntax and part of speech of the words in the document and returns information about them. For more information, see [Syntax](https://docs.aws.amazon.com/comprehend/latest/dg/how-syntax.html) in the Comprehend Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.BatchDetectSyntax`
- CLI: `aws comprehend batch-detect-syntax`
- boto3: `batch_detect_syntax` (client `comprehend`)
- IAM actions: `comprehend:BatchDetectSyntax`

Request (`BatchDetectSyntaxRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TextList` | list<string> | yes | length 1..; sensitive | A list containing the UTF-8 encoded text of the input documents. The list can contain a maximum of 25 documents. The maximum size for each document is 5 KB. |
| `LanguageCode` | [SyntaxLanguageCode](shapes-2.md#syntaxlanguagecode) | yes |  | The language of the input documents. You can specify any of the following languages supported by Amazon Comprehend: German ("de"), English ("en"), Spanish ("es"), French ("fr"), Italian ("it"), or Portuguese ("pt"). All documents must be in the same language. |

Response (`BatchDetectSyntaxResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResultList` | list<[BatchDetectSyntaxItemResult](shapes-2.md#batchdetectsyntaxitemresult)> |  | A list of [BatchDetectSyntaxItemResult](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_BatchDetectSyntaxItemResult.html) objects containing the results of the operation. The results are sorted in ascending order by the `Index` field and match the order of the documents in the input list. If all of the documents contain an error, the `ResultList` is empty. |
| `ErrorList` | list<[BatchItemError](shapes-1.md#batchitemerror)> |  | A list containing one [BatchItemError](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_BatchItemError.html) object for each document that contained an error. The results are sorted in ascending order by the `Index` field and match the order of the documents in the input list. If there are no errors in the batch, the `ErrorList` is empty. |

Errors: [`BatchSizeLimitExceededException`](shapes-1.md#batchsizelimitexceededexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`TextSizeLimitExceededException`](shapes-2.md#textsizelimitexceededexception), [`UnsupportedLanguageException`](shapes-2.md#unsupportedlanguageexception)

### `BatchDetectTargetedSentiment`

- Inspects a batch of documents and returns a sentiment analysis for each entity identified in the documents.<br>For more information about targeted sentiment, see [Targeted sentiment](https://docs.aws.amazon.com/comprehend/latest/dg/how-targeted-sentiment.html) in the Amazon Comprehend Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.BatchDetectTargetedSentiment`
- CLI: `aws comprehend batch-detect-targeted-sentiment`
- boto3: `batch_detect_targeted_sentiment` (client `comprehend`)
- IAM actions: `comprehend:BatchDetectTargetedSentiment`

Request (`BatchDetectTargetedSentimentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TextList` | list<string> | yes | length 1..; sensitive | A list containing the UTF-8 encoded text of the input documents. The list can contain a maximum of 25 documents. The maximum size of each document is 5 KB. |
| `LanguageCode` | [LanguageCode](shapes-1.md#languagecode) | yes |  | The language of the input documents. Currently, English is the only supported language. |

Response (`BatchDetectTargetedSentimentResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResultList` | list<[BatchDetectTargetedSentimentItemResult](shapes-2.md#batchdetecttargetedsentimentitemresult)> |  | A list of [BatchDetectTargetedSentimentItemResult](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_BatchDetectTargetedSentimentItemResult.html) objects containing the results of the operation. The results are sorted in ascending order by the `Index` field and match the order of the documents in the input list. If all of the documents contain an error, the `ResultList` is empty. |
| `ErrorList` | list<[BatchItemError](shapes-1.md#batchitemerror)> |  | List of errors that the operation can return. |

Errors: [`BatchSizeLimitExceededException`](shapes-1.md#batchsizelimitexceededexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`TextSizeLimitExceededException`](shapes-2.md#textsizelimitexceededexception), [`UnsupportedLanguageException`](shapes-2.md#unsupportedlanguageexception)

### `ClassifyDocument`

- Creates a classification request to analyze a single document in real-time. `ClassifyDocument` supports the following model types:<br>- Custom classifier - a custom model that you have created and trained. For input, you can provide plain text, a single-page document (PDF, Word, or image), or Amazon Textract API output. For more information, see [Custom classification](https://docs.aws.amazon.com/comprehend/latest/dg/how-document-classification.html) in the Amazon Comprehend Developer Guide.<br>- Prompt safety classifier - Amazon Comprehend provides a pre-trained model for classifying input prompts for generative AI applications. For input, you provide English plain text input. For prompt safety classification, the response includes only the `Classes` field. For more information about prompt safety classifiers, see [Prompt safety classification](https://docs.aws.amazon.com/comprehend/latest/dg/trust-safety.html#prompt-classification) in the Amazon Comprehend Developer Guide.<br>If the system detects errors while processing a page in the input document, the API response includes an `Errors` field that describes the errors.<br>If the system detects a document-level error in your input document, the API returns an `InvalidRequestException` error response. For details about this exception, see [Errors in semi-structured documents](https://docs.aws.amazon.com/comprehend/latest/dg/idp-inputs-sync-err.html) in the Comprehend Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.ClassifyDocument`
- CLI: `aws comprehend classify-document`
- boto3: `classify_document` (client `comprehend`)
- IAM actions: `comprehend:ClassifyDocument`

Request (`ClassifyDocumentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Text` | string | no | length 1..; sensitive | The document text to be analyzed. If you enter text using this parameter, do not use the `Bytes` parameter. |
| `EndpointArn` | string | yes | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:([0-9]{12}\|aws):document-classifier-endpoint/[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The Amazon Resource Number (ARN) of the endpoint.<br>For prompt safety classification, Amazon Comprehend provides the endpoint ARN. For more information about prompt safety classifiers, see [Prompt safety classification](https://docs.aws.amazon.com/comprehend/latest/dg/trust-safety.html#prompt-classification) in the Amazon Comprehend Developer Guide<br>For custom classification, you create an endpoint for your custom model. For more information, see [Using Amazon Comprehend endpoints](https://docs.aws.amazon.com/comprehend/latest/dg/using-endpoints.html). |
| `Bytes` | blob | no | length 1.. | Use the `Bytes` parameter to input a text, PDF, Word or image file.<br>When you classify a document using a custom model, you can also use the `Bytes` parameter to input an Amazon Textract `DetectDocumentText` or `AnalyzeDocument` output file.<br>To classify a document using the prompt safety classifier, use the `Text` parameter for input.<br>Provide the input document as a sequence of base64-encoded bytes. If your code uses an Amazon Web Services SDK to classify documents, the SDK may encode the document file bytes for you.<br>The maximum length of this field depends on the input document type. For details, see [Inputs for real-time custom analysis](https://docs.aws.amazon.com/comprehend/latest/dg/idp-inputs-sync.html) in the Comprehend Developer Guide.<br>If you use the `Bytes` parameter, do not use the `Text` parameter. |
| `DocumentReaderConfig` | [DocumentReaderConfig](shapes-1.md#documentreaderconfig) | no |  | Provides configuration parameters to override the default actions for extracting text from PDF documents and image files. |

Response (`ClassifyDocumentResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Classes` | list<[DocumentClass](shapes-1.md#documentclass)> |  | The classes used by the document being analyzed. These are used for models trained in multi-class mode. Individual classes are mutually exclusive and each document is expected to have only a single class assigned to it. For example, an animal can be a dog or a cat, but not both at the same time.<br>For prompt safety classification, the response includes only two classes (SAFE_PROMPT and UNSAFE_PROMPT), along with a confidence score for each class. The value range of the score is zero to one, where one is the highest confidence. |
| `Labels` | list<[DocumentLabel](shapes-1.md#documentlabel)> |  | The labels used in the document being analyzed. These are used for multi-label trained models. Individual labels represent different categories that are related in some manner and are not mutually exclusive. For example, a movie can be just an action movie, or it can be an action movie, a science fiction movie, and a comedy, all at the same time. |
| `DocumentMetadata` | [DocumentMetadata](shapes-1.md#documentmetadata) |  | Extraction information about the document. This field is present in the response only if your request includes the `Byte` parameter. |
| `DocumentType` | list<[DocumentTypeListItem](shapes-1.md#documenttypelistitem)> |  | The document type for each page in the input document. This field is present in the response only if your request includes the `Byte` parameter. |
| `Errors` | list<[ErrorsListItem](shapes-1.md#errorslistitem)> |  | Page-level errors that the system detected while processing the input document. The field is empty if the system encountered no errors. |
| `Warnings` | list<[WarningsListItem](shapes-2.md#warningslistitem)> |  | Warnings detected while processing the input document. The response includes a warning if there is a mismatch between the input document type and the model type associated with the endpoint that you specified. The response can also include warnings for individual pages that have a mismatch.<br>The field is empty if the system generated no warnings. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceUnavailableException`](shapes-1.md#resourceunavailableexception), [`TextSizeLimitExceededException`](shapes-2.md#textsizelimitexceededexception)

### `ContainsPiiEntities`

- Analyzes input text for the presence of personally identifiable information (PII) and returns the labels of identified PII entity types such as name, address, bank account number, or phone number.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.ContainsPiiEntities`
- CLI: `aws comprehend contains-pii-entities`
- boto3: `contains_pii_entities` (client `comprehend`)
- IAM actions: `comprehend:ContainsPiiEntities`

Request (`ContainsPiiEntitiesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Text` | string | yes | length 1.. | A UTF-8 text string. The maximum string size is 100 KB. |
| `LanguageCode` | [LanguageCode](shapes-1.md#languagecode) | yes |  | The language of the input documents. |

Response (`ContainsPiiEntitiesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Labels` | list<[EntityLabel](shapes-1.md#entitylabel)> |  | The labels used in the document being analyzed. Individual labels represent personally identifiable information (PII) entity types. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`TextSizeLimitExceededException`](shapes-2.md#textsizelimitexceededexception), [`UnsupportedLanguageException`](shapes-2.md#unsupportedlanguageexception)

### `CreateDataset`

- Creates a dataset to upload training or test data for a model associated with a flywheel. For more information about datasets, see [Flywheel overview](https://docs.aws.amazon.com/comprehend/latest/dg/flywheels-about.html) in the Amazon Comprehend Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.CreateDataset`
- CLI: `aws comprehend create-dataset`
- boto3: `create_dataset` (client `comprehend`)
- IAM actions: `comprehend:CreateDataset`, `comprehend:TagResource`

Request (`CreateDatasetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FlywheelArn` | string | yes | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:flywheel/[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The Amazon Resource Number (ARN) of the flywheel of the flywheel to receive the data. |
| `DatasetName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | Name of the dataset. |
| `DatasetType` | [DatasetType](shapes-1.md#datasettype) | no |  | The dataset type. You can specify that the data in a dataset is for training the model or for testing the model. |
| `Description` | string | no | length 0..2048; pattern `^([a-zA-Z0-9_])[\\a-zA-Z0-9_@#%*+=:?./!\s-]*$` | Description of the dataset. |
| `InputDataConfig` | [DatasetInputDataConfig](shapes-1.md#datasetinputdataconfig) | yes |  | Information about the input data configuration. The type of input data varies based on the format of the input and whether the data is for a classifier model or an entity recognition model. |
| `ClientRequestToken` | string | no | length 1..64; pattern `^[a-zA-Z0-9-]+$` | A unique identifier for the request. If you don't set the client request token, Amazon Comprehend generates one. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | Tags for the dataset. |

Response (`CreateDatasetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DatasetArn` | string | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:flywheel/[a-zA-Z0-9](-*[a-zA-Z0-9])*/dataset/[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The ARN of the dataset. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceLimitExceededException`](shapes-1.md#resourcelimitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`TooManyTagsException`](shapes-2.md#toomanytagsexception)

### `CreateDocumentClassifier`

- Creates a new document classifier that you can use to categorize documents. To create a classifier, you provide a set of training documents that are labeled with the categories that you want to use. For more information, see [Training classifier models](https://docs.aws.amazon.com/comprehend/latest/dg/training-classifier-model.html) in the Comprehend Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.CreateDocumentClassifier`
- CLI: `aws comprehend create-document-classifier`
- boto3: `create_document_classifier` (client `comprehend`)
- IAM actions: `comprehend:CreateDocumentClassifier`, `comprehend:TagResource`, `iam:PassRole`

Request (`CreateDocumentClassifierRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DocumentClassifierName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The name of the document classifier. |
| `VersionName` | string | no | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The version name given to the newly created classifier. Version names can have a maximum of 256 characters. Alphanumeric characters, hyphens (-) and underscores (\_) are allowed. The version name must be unique among all models with the same classifier name in the Amazon Web Services account/Amazon Web Services Region. |
| `DataAccessRoleArn` | string | yes | length 20..2048; pattern `^arn:aws(-[^:]+)?:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the IAM role that grants Amazon Comprehend read access to your input data. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | Tags to associate with the document classifier. A tag is a key-value pair that adds as a metadata to a resource used by Amazon Comprehend. For example, a tag with "Sales" as the key might be added to a resource to indicate its use by the sales department. |
| `InputDataConfig` | [DocumentClassifierInputDataConfig](shapes-1.md#documentclassifierinputdataconfig) | yes |  | Specifies the format and location of the input data for the job. |
| `OutputDataConfig` | [DocumentClassifierOutputDataConfig](shapes-1.md#documentclassifieroutputdataconfig) | no |  | Specifies the location for the output files from a custom classifier job. This parameter is required for a request that creates a native document model. |
| `ClientRequestToken` | string | no | length 1..64; pattern `^[a-zA-Z0-9-]+$` | A unique identifier for the request. If you don't set the client request token, Amazon Comprehend generates one. |
| `LanguageCode` | [LanguageCode](shapes-1.md#languagecode) | yes |  | The language of the input documents. You can specify any of the languages supported by Amazon Comprehend. All documents must be in the same language. |
| `VolumeKmsKeyId` | string | no | length 0..2048; pattern `^\p{ASCII}+$` | ID for the Amazon Web Services Key Management Service (KMS) key that Amazon Comprehend uses to encrypt data on the storage volume attached to the ML compute instance(s) that process the analysis job. The VolumeKmsKeyId can be either of the following formats:<br>- KMS Key ID: `"1234abcd-12ab-34cd-56ef-1234567890ab"`<br>- Amazon Resource Name (ARN) of a KMS Key: `"arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab"` |
| `VpcConfig` | [VpcConfig](shapes-2.md#vpcconfig) | no |  | Configuration parameters for an optional private Virtual Private Cloud (VPC) containing the resources you are using for your custom classifier. For more information, see [Amazon VPC](https://docs.aws.amazon.com/vpc/latest/userguide/what-is-amazon-vpc.html). |
| `Mode` | [DocumentClassifierMode](shapes-1.md#documentclassifiermode) | no |  | Indicates the mode in which the classifier will be trained. The classifier can be trained in multi-class (single-label) mode or multi-label mode. Multi-class mode identifies a single class label for each document and multi-label mode identifies one or more class labels for each document. Multiple labels for an individual document are separated by a delimiter. The default delimiter between labels is a pipe (\|). |
| `ModelKmsKeyId` | string | no | length 0..2048; pattern `^\p{ASCII}+$` | ID for the KMS key that Amazon Comprehend uses to encrypt trained custom models. The ModelKmsKeyId can be either of the following formats:<br>- KMS Key ID: `"1234abcd-12ab-34cd-56ef-1234567890ab"`<br>- Amazon Resource Name (ARN) of a KMS Key: `"arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab"` |
| `ModelPolicy` | string | no | length 1..20000; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | The resource-based policy to attach to your custom document classifier model. You can use this policy to allow another Amazon Web Services account to import your custom model.<br>Provide your policy as a JSON body that you enter as a UTF-8 encoded string without line breaks. To provide valid JSON, enclose the attribute names and values in double quotes. If the JSON body is also enclosed in double quotes, then you must escape the double quotes that are inside the policy:<br>`"{\"attribute\": \"value\", \"attribute\": [\"value\"]}"`<br>To avoid escaping quotes, you can use single quotes to enclose the policy and double quotes to enclose the JSON names and values:<br>`'{"attribute": "value", "attribute": ["value"]}'` |

Response (`CreateDocumentClassifierResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DocumentClassifierArn` | string | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:document-classifier/[a-zA-Z0-9](-*[a-zA-Z0-9])*(/version/[a-zA-Z0-9](-*[a-zA-Z0-9])*)?$` | The Amazon Resource Name (ARN) that identifies the document classifier. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`KmsKeyValidationException`](shapes-1.md#kmskeyvalidationexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceLimitExceededException`](shapes-1.md#resourcelimitexceededexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`TooManyTagsException`](shapes-2.md#toomanytagsexception), [`UnsupportedLanguageException`](shapes-2.md#unsupportedlanguageexception)

### `CreateEndpoint`

- Creates a model-specific endpoint for synchronous inference for a previously trained custom model For information about endpoints, see [Managing endpoints](https://docs.aws.amazon.com/comprehend/latest/dg/manage-endpoints.html).
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.CreateEndpoint`
- CLI: `aws comprehend create-endpoint`
- boto3: `create_endpoint` (client `comprehend`)
- IAM actions: `comprehend:CreateEndpoint`, `comprehend:TagResource`, `iam:PassRole`

Request (`CreateEndpointRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointName` | string | yes | length 0..40; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | This is the descriptive suffix that becomes part of the `EndpointArn` used for all subsequent requests to this resource. |
| `ModelArn` | string | no | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:(document-classifier\|entity-recognizer)/[a-zA-Z0-9](-*[a-zA-Z0-9])*(/version/[a-zA-Z0-9](-*[a-zA-Z0-9])*)?$` | The Amazon Resource Number (ARN) of the model to which the endpoint will be attached. |
| `DesiredInferenceUnits` | integer | yes | range 1.. | The desired number of inference units to be used by the model using this endpoint. Each inference unit represents of a throughput of 100 characters per second. |
| `ClientRequestToken` | string | no | length 1..64; pattern `^[a-zA-Z0-9-]+$` | An idempotency token provided by the customer. If this token matches a previous endpoint creation request, Amazon Comprehend will not return a `ResourceInUseException`. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | Tags to associate with the endpoint. A tag is a key-value pair that adds metadata to the endpoint. For example, a tag with "Sales" as the key might be added to an endpoint to indicate its use by the sales department. |
| `DataAccessRoleArn` | string | no | length 20..2048; pattern `^arn:aws(-[^:]+)?:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the IAM role that grants Amazon Comprehend read access to trained custom models encrypted with a customer managed key (ModelKmsKeyId). |
| `FlywheelArn` | string | no | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:flywheel/[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The Amazon Resource Number (ARN) of the flywheel to which the endpoint will be attached. |

Response (`CreateEndpointResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EndpointArn` | string | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:(document-classifier-endpoint\|entity-recognizer-endpoint)/[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The Amazon Resource Number (ARN) of the endpoint being created. |
| `ModelArn` | string | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:(document-classifier\|entity-recognizer)/[a-zA-Z0-9](-*[a-zA-Z0-9])*(/version/[a-zA-Z0-9](-*[a-zA-Z0-9])*)?$` | The Amazon Resource Number (ARN) of the model to which the endpoint is attached. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceLimitExceededException`](shapes-1.md#resourcelimitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-1.md#resourceunavailableexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`TooManyTagsException`](shapes-2.md#toomanytagsexception)

### `CreateEntityRecognizer`

- Creates an entity recognizer using submitted files. After your `CreateEntityRecognizer` request is submitted, you can check job status using the `DescribeEntityRecognizer` API.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.CreateEntityRecognizer`
- CLI: `aws comprehend create-entity-recognizer`
- boto3: `create_entity_recognizer` (client `comprehend`)
- IAM actions: `comprehend:CreateEntityRecognizer`, `comprehend:TagResource`, `iam:PassRole`

Request (`CreateEntityRecognizerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RecognizerName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The name given to the newly created recognizer. Recognizer names can be a maximum of 256 characters. Alphanumeric characters, hyphens (-) and underscores (\_) are allowed. The name must be unique in the account/Region. |
| `VersionName` | string | no | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The version name given to the newly created recognizer. Version names can be a maximum of 256 characters. Alphanumeric characters, hyphens (-) and underscores (\_) are allowed. The version name must be unique among all models with the same recognizer name in the account/Region. |
| `DataAccessRoleArn` | string | yes | length 20..2048; pattern `^arn:aws(-[^:]+)?:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the IAM role that grants Amazon Comprehend read access to your input data. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | Tags to associate with the entity recognizer. A tag is a key-value pair that adds as a metadata to a resource used by Amazon Comprehend. For example, a tag with "Sales" as the key might be added to a resource to indicate its use by the sales department. |
| `InputDataConfig` | [EntityRecognizerInputDataConfig](shapes-1.md#entityrecognizerinputdataconfig) | yes |  | Specifies the format and location of the input data. The S3 bucket containing the input data must be located in the same Region as the entity recognizer being created. |
| `ClientRequestToken` | string | no | length 1..64; pattern `^[a-zA-Z0-9-]+$` | A unique identifier for the request. If you don't set the client request token, Amazon Comprehend generates one. |
| `LanguageCode` | [LanguageCode](shapes-1.md#languagecode) | yes |  | You can specify any of the following languages: English ("en"), Spanish ("es"), French ("fr"), Italian ("it"), German ("de"), or Portuguese ("pt"). If you plan to use this entity recognizer with PDF, Word, or image input files, you must specify English as the language. All training documents must be in the same language. |
| `VolumeKmsKeyId` | string | no | length 0..2048; pattern `^\p{ASCII}+$` | ID for the Amazon Web Services Key Management Service (KMS) key that Amazon Comprehend uses to encrypt data on the storage volume attached to the ML compute instance(s) that process the analysis job. The VolumeKmsKeyId can be either of the following formats:<br>- KMS Key ID: `"1234abcd-12ab-34cd-56ef-1234567890ab"`<br>- Amazon Resource Name (ARN) of a KMS Key: `"arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab"` |
| `VpcConfig` | [VpcConfig](shapes-2.md#vpcconfig) | no |  | Configuration parameters for an optional private Virtual Private Cloud (VPC) containing the resources you are using for your custom entity recognizer. For more information, see [Amazon VPC](https://docs.aws.amazon.com/vpc/latest/userguide/what-is-amazon-vpc.html). |
| `ModelKmsKeyId` | string | no | length 0..2048; pattern `^\p{ASCII}+$` | ID for the KMS key that Amazon Comprehend uses to encrypt trained custom models. The ModelKmsKeyId can be either of the following formats:<br>- KMS Key ID: `"1234abcd-12ab-34cd-56ef-1234567890ab"`<br>- Amazon Resource Name (ARN) of a KMS Key: `"arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab"` |
| `ModelPolicy` | string | no | length 1..20000; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | The JSON resource-based policy to attach to your custom entity recognizer model. You can use this policy to allow another Amazon Web Services account to import your custom model.<br>Provide your JSON as a UTF-8 encoded string without line breaks. To provide valid JSON for your policy, enclose the attribute names and values in double quotes. If the JSON body is also enclosed in double quotes, then you must escape the double quotes that are inside the policy:<br>`"{\"attribute\": \"value\", \"attribute\": [\"value\"]}"`<br>To avoid escaping quotes, you can use single quotes to enclose the policy and double quotes to enclose the JSON names and values:<br>`'{"attribute": "value", "attribute": ["value"]}'` |

Response (`CreateEntityRecognizerResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EntityRecognizerArn` | string | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:entity-recognizer/[a-zA-Z0-9](-*[a-zA-Z0-9])*(/version/[a-zA-Z0-9](-*[a-zA-Z0-9])*)?$` | The Amazon Resource Name (ARN) that identifies the entity recognizer. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`KmsKeyValidationException`](shapes-1.md#kmskeyvalidationexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceLimitExceededException`](shapes-1.md#resourcelimitexceededexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`TooManyTagsException`](shapes-2.md#toomanytagsexception), [`UnsupportedLanguageException`](shapes-2.md#unsupportedlanguageexception)

### `CreateFlywheel`

- A flywheel is an Amazon Web Services resource that orchestrates the ongoing training of a model for custom classification or custom entity recognition. You can create a flywheel to start with an existing trained model, or Comprehend can create and train a new model.<br>When you create the flywheel, Comprehend creates a data lake in your account. The data lake holds the training data and test data for all versions of the model.<br>To use a flywheel with an existing trained model, you specify the active model version. Comprehend copies the model's training data and test data into the flywheel's data lake.<br>To use the flywheel with a new model, you need to provide a dataset for training data (and optional test data) when you create the flywheel.<br>For more information about flywheels, see [Flywheel overview](https://docs.aws.amazon.com/comprehend/latest/dg/flywheels-about.html) in the Amazon Comprehend Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.CreateFlywheel`
- CLI: `aws comprehend create-flywheel`
- boto3: `create_flywheel` (client `comprehend`)
- IAM actions: `comprehend:CreateFlywheel`, `comprehend:TagResource`, `iam:PassRole`

Request (`CreateFlywheelRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FlywheelName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | Name for the flywheel. |
| `ActiveModelArn` | string | no | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:(document-classifier\|entity-recognizer)/[a-zA-Z0-9](-*[a-zA-Z0-9])*(/version/[a-zA-Z0-9](-*[a-zA-Z0-9])*)?$` | To associate an existing model with the flywheel, specify the Amazon Resource Number (ARN) of the model version. Do not set `TaskConfig` or `ModelType` if you specify an `ActiveModelArn`. |
| `DataAccessRoleArn` | string | yes | length 20..2048; pattern `^arn:aws(-[^:]+)?:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the IAM role that grants Amazon Comprehend the permissions required to access the flywheel data in the data lake. |
| `TaskConfig` | [TaskConfig](shapes-2.md#taskconfig) | no |  | Configuration about the model associated with the flywheel. You need to set `TaskConfig` if you are creating a flywheel for a new model. |
| `ModelType` | [ModelType](shapes-1.md#modeltype) | no |  | The model type. You need to set `ModelType` if you are creating a flywheel for a new model. |
| `DataLakeS3Uri` | string | yes | length 0..512; pattern `^s3://[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9](/.*)?$` | Enter the S3 location for the data lake. You can specify a new S3 bucket or a new folder of an existing S3 bucket. The flywheel creates the data lake at this location. |
| `DataSecurityConfig` | [DataSecurityConfig](shapes-2.md#datasecurityconfig) | no |  | Data security configurations. |
| `ClientRequestToken` | string | no | length 1..64; pattern `^[a-zA-Z0-9-]+$` | A unique identifier for the request. If you don't set the client request token, Amazon Comprehend generates one. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | The tags to associate with this flywheel. |

Response (`CreateFlywheelResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FlywheelArn` | string | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:flywheel/[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The Amazon Resource Number (ARN) of the flywheel. |
| `ActiveModelArn` | string | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:(document-classifier\|entity-recognizer)/[a-zA-Z0-9](-*[a-zA-Z0-9])*(/version/[a-zA-Z0-9](-*[a-zA-Z0-9])*)?$` | The Amazon Resource Number (ARN) of the active model version. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`KmsKeyValidationException`](shapes-1.md#kmskeyvalidationexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceLimitExceededException`](shapes-1.md#resourcelimitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-1.md#resourceunavailableexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`TooManyTagsException`](shapes-2.md#toomanytagsexception), [`UnsupportedLanguageException`](shapes-2.md#unsupportedlanguageexception)

### `DeleteDocumentClassifier`

- Deletes a previously created document classifier<br>Only those classifiers that are in terminated states (IN_ERROR, TRAINED) will be deleted. If an active inference job is using the model, a `ResourceInUseException` will be returned.<br>This is an asynchronous action that puts the classifier into a DELETING state, and it is then removed by a background job. Once removed, the classifier disappears from your account and is no longer available for use.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.DeleteDocumentClassifier`
- CLI: `aws comprehend delete-document-classifier`
- boto3: `delete_document_classifier` (client `comprehend`)
- IAM actions: `comprehend:DeleteDocumentClassifier`

Request (`DeleteDocumentClassifierRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DocumentClassifierArn` | string | yes | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:document-classifier/[a-zA-Z0-9](-*[a-zA-Z0-9])*(/version/[a-zA-Z0-9](-*[a-zA-Z0-9])*)?$` | The Amazon Resource Name (ARN) that identifies the document classifier. |

Response (`DeleteDocumentClassifierResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-1.md#resourceunavailableexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `DeleteEndpoint`

- Deletes a model-specific endpoint for a previously-trained custom model. All endpoints must be deleted in order for the model to be deleted. For information about endpoints, see [Managing endpoints](https://docs.aws.amazon.com/comprehend/latest/dg/manage-endpoints.html).
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.DeleteEndpoint`
- CLI: `aws comprehend delete-endpoint`
- boto3: `delete_endpoint` (client `comprehend`)
- IAM actions: `comprehend:DeleteEndpoint`

Request (`DeleteEndpointRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointArn` | string | yes | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:(document-classifier-endpoint\|entity-recognizer-endpoint)/[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The Amazon Resource Number (ARN) of the endpoint being deleted. |

Response (`DeleteEndpointResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `DeleteEntityRecognizer`

- Deletes an entity recognizer.<br>Only those recognizers that are in terminated states (IN_ERROR, TRAINED) will be deleted. If an active inference job is using the model, a `ResourceInUseException` will be returned.<br>This is an asynchronous action that puts the recognizer into a DELETING state, and it is then removed by a background job. Once removed, the recognizer disappears from your account and is no longer available for use.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.DeleteEntityRecognizer`
- CLI: `aws comprehend delete-entity-recognizer`
- boto3: `delete_entity_recognizer` (client `comprehend`)
- IAM actions: `comprehend:DeleteEntityRecognizer`

Request (`DeleteEntityRecognizerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EntityRecognizerArn` | string | yes | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:entity-recognizer/[a-zA-Z0-9](-*[a-zA-Z0-9])*(/version/[a-zA-Z0-9](-*[a-zA-Z0-9])*)?$` | The Amazon Resource Name (ARN) that identifies the entity recognizer. |

Response (`DeleteEntityRecognizerResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-1.md#resourceunavailableexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `DeleteFlywheel`

- Deletes a flywheel. When you delete the flywheel, Amazon Comprehend does not delete the data lake or the model associated with the flywheel.<br>For more information about flywheels, see [Flywheel overview](https://docs.aws.amazon.com/comprehend/latest/dg/flywheels-about.html) in the Amazon Comprehend Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.DeleteFlywheel`
- CLI: `aws comprehend delete-flywheel`
- boto3: `delete_flywheel` (client `comprehend`)
- IAM actions: `comprehend:DeleteFlywheel`

Request (`DeleteFlywheelRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FlywheelArn` | string | yes | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:flywheel/[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The Amazon Resource Number (ARN) of the flywheel to delete. |

Response (`DeleteFlywheelResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-1.md#resourceunavailableexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `DeleteResourcePolicy`

- Deletes a resource-based policy that is attached to a custom model.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.DeleteResourcePolicy`
- CLI: `aws comprehend delete-resource-policy`
- boto3: `delete_resource_policy` (client `comprehend`)
- IAM actions: `comprehend:DeleteResourcePolicy`

Request (`DeleteResourcePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:(document-classifier\|entity-recognizer)/[a-zA-Z0-9](-*[a-zA-Z0-9])*(/version/[a-zA-Z0-9](-*[a-zA-Z0-9])*)?$` | The Amazon Resource Name (ARN) of the custom model version that has the policy to delete. |
| `PolicyRevisionId` | string | no | length 0..64; pattern `^[0-9A-Fa-f]+$` | The revision ID of the policy to delete. |

Response (`DeleteResourcePolicyResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeDataset`

- Returns information about the dataset that you specify. For more information about datasets, see [Flywheel overview](https://docs.aws.amazon.com/comprehend/latest/dg/flywheels-about.html) in the Amazon Comprehend Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.DescribeDataset`
- CLI: `aws comprehend describe-dataset`
- boto3: `describe_dataset` (client `comprehend`)
- IAM actions: `comprehend:DescribeDataset`

Request (`DescribeDatasetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatasetArn` | string | yes | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:flywheel/[a-zA-Z0-9](-*[a-zA-Z0-9])*/dataset/[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The ARN of the dataset. |

Response (`DescribeDatasetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DatasetProperties` | [DatasetProperties](shapes-1.md#datasetproperties) |  | The dataset properties. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `DescribeDocumentClassificationJob`

- Gets the properties associated with a document classification job. Use this operation to get the status of a classification job.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.DescribeDocumentClassificationJob`
- CLI: `aws comprehend describe-document-classification-job`
- boto3: `describe_document_classification_job` (client `comprehend`)
- IAM actions: `comprehend:DescribeDocumentClassificationJob`

Request (`DescribeDocumentClassificationJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | yes | length 1..32; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The identifier that Amazon Comprehend generated for the job. The `StartDocumentClassificationJob` operation returns this identifier in its response. |

Response (`DescribeDocumentClassificationJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DocumentClassificationJobProperties` | [DocumentClassificationJobProperties](shapes-2.md#documentclassificationjobproperties) |  | An object that describes the properties associated with the document classification job. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`JobNotFoundException`](shapes-1.md#jobnotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `DescribeDocumentClassifier`

- Gets the properties associated with a document classifier.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.DescribeDocumentClassifier`
- CLI: `aws comprehend describe-document-classifier`
- boto3: `describe_document_classifier` (client `comprehend`)
- IAM actions: `comprehend:DescribeDocumentClassifier`

Request (`DescribeDocumentClassifierRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DocumentClassifierArn` | string | yes | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:document-classifier/[a-zA-Z0-9](-*[a-zA-Z0-9])*(/version/[a-zA-Z0-9](-*[a-zA-Z0-9])*)?$` | The Amazon Resource Name (ARN) that identifies the document classifier. The `CreateDocumentClassifier` operation returns this identifier in its response. |

Response (`DescribeDocumentClassifierResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DocumentClassifierProperties` | [DocumentClassifierProperties](shapes-2.md#documentclassifierproperties) |  | An object that contains the properties associated with a document classifier. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `DescribeDominantLanguageDetectionJob`

- Gets the properties associated with a dominant language detection job. Use this operation to get the status of a detection job.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.DescribeDominantLanguageDetectionJob`
- CLI: `aws comprehend describe-dominant-language-detection-job`
- boto3: `describe_dominant_language_detection_job` (client `comprehend`)
- IAM actions: `comprehend:DescribeDominantLanguageDetectionJob`

Request (`DescribeDominantLanguageDetectionJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | yes | length 1..32; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The identifier that Amazon Comprehend generated for the job. The `StartDominantLanguageDetectionJob` operation returns this identifier in its response. |

Response (`DescribeDominantLanguageDetectionJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DominantLanguageDetectionJobProperties` | [DominantLanguageDetectionJobProperties](shapes-2.md#dominantlanguagedetectionjobproperties) |  | An object that contains the properties associated with a dominant language detection job. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`JobNotFoundException`](shapes-1.md#jobnotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `DescribeEndpoint`

- Gets the properties associated with a specific endpoint. Use this operation to get the status of an endpoint. For information about endpoints, see [Managing endpoints](https://docs.aws.amazon.com/comprehend/latest/dg/manage-endpoints.html).
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.DescribeEndpoint`
- CLI: `aws comprehend describe-endpoint`
- boto3: `describe_endpoint` (client `comprehend`)
- IAM actions: `comprehend:DescribeEndpoint`

Request (`DescribeEndpointRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointArn` | string | yes | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:(document-classifier-endpoint\|entity-recognizer-endpoint)/[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The Amazon Resource Number (ARN) of the endpoint being described. |

Response (`DescribeEndpointResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EndpointProperties` | [EndpointProperties](shapes-1.md#endpointproperties) |  | Describes information associated with the specific endpoint. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `DescribeEntitiesDetectionJob`

- Gets the properties associated with an entities detection job. Use this operation to get the status of a detection job.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.DescribeEntitiesDetectionJob`
- CLI: `aws comprehend describe-entities-detection-job`
- boto3: `describe_entities_detection_job` (client `comprehend`)
- IAM actions: `comprehend:DescribeEntitiesDetectionJob`

Request (`DescribeEntitiesDetectionJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | yes | length 1..32; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The identifier that Amazon Comprehend generated for the job. The `StartEntitiesDetectionJob` operation returns this identifier in its response. |

Response (`DescribeEntitiesDetectionJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EntitiesDetectionJobProperties` | [EntitiesDetectionJobProperties](shapes-2.md#entitiesdetectionjobproperties) |  | An object that contains the properties associated with an entities detection job. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`JobNotFoundException`](shapes-1.md#jobnotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `DescribeEntityRecognizer`

- Provides details about an entity recognizer including status, S3 buckets containing training data, recognizer metadata, metrics, and so on.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.DescribeEntityRecognizer`
- CLI: `aws comprehend describe-entity-recognizer`
- boto3: `describe_entity_recognizer` (client `comprehend`)
- IAM actions: `comprehend:DescribeEntityRecognizer`

Request (`DescribeEntityRecognizerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EntityRecognizerArn` | string | yes | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:entity-recognizer/[a-zA-Z0-9](-*[a-zA-Z0-9])*(/version/[a-zA-Z0-9](-*[a-zA-Z0-9])*)?$` | The Amazon Resource Name (ARN) that identifies the entity recognizer. |

Response (`DescribeEntityRecognizerResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EntityRecognizerProperties` | [EntityRecognizerProperties](shapes-2.md#entityrecognizerproperties) |  | Describes information associated with an entity recognizer. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `DescribeEventsDetectionJob`

- Gets the status and details of an events detection job.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.DescribeEventsDetectionJob`
- CLI: `aws comprehend describe-events-detection-job`
- boto3: `describe_events_detection_job` (client `comprehend`)
- IAM actions: `comprehend:DescribeEventsDetectionJob`

Request (`DescribeEventsDetectionJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | yes | length 1..32; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The identifier of the events detection job. |

Response (`DescribeEventsDetectionJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EventsDetectionJobProperties` | [EventsDetectionJobProperties](shapes-1.md#eventsdetectionjobproperties) |  | An object that contains the properties associated with an event detection job. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`JobNotFoundException`](shapes-1.md#jobnotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `DescribeFlywheel`

- Provides configuration information about the flywheel. For more information about flywheels, see [Flywheel overview](https://docs.aws.amazon.com/comprehend/latest/dg/flywheels-about.html) in the Amazon Comprehend Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.DescribeFlywheel`
- CLI: `aws comprehend describe-flywheel`
- boto3: `describe_flywheel` (client `comprehend`)
- IAM actions: `comprehend:DescribeFlywheel`

Request (`DescribeFlywheelRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FlywheelArn` | string | yes | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:flywheel/[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The Amazon Resource Number (ARN) of the flywheel. |

Response (`DescribeFlywheelResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FlywheelProperties` | [FlywheelProperties](shapes-2.md#flywheelproperties) |  | The flywheel properties. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `DescribeFlywheelIteration`

- Retrieve the configuration properties of a flywheel iteration. For more information about flywheels, see [Flywheel overview](https://docs.aws.amazon.com/comprehend/latest/dg/flywheels-about.html) in the Amazon Comprehend Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.DescribeFlywheelIteration`
- CLI: `aws comprehend describe-flywheel-iteration`
- boto3: `describe_flywheel_iteration` (client `comprehend`)
- IAM actions: `comprehend:DescribeFlywheelIteration`

Request (`DescribeFlywheelIterationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FlywheelArn` | string | yes | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:flywheel/[a-zA-Z0-9](-*[a-zA-Z0-9])*$` |  |
| `FlywheelIterationId` | string | yes | length 0..63; pattern `^[0-9]{8}T[0-9]{6}Z$` |  |

Response (`DescribeFlywheelIterationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FlywheelIterationProperties` | [FlywheelIterationProperties](shapes-1.md#flywheeliterationproperties) |  | The configuration properties of a flywheel iteration. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `DescribeKeyPhrasesDetectionJob`

- Gets the properties associated with a key phrases detection job. Use this operation to get the status of a detection job.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.DescribeKeyPhrasesDetectionJob`
- CLI: `aws comprehend describe-key-phrases-detection-job`
- boto3: `describe_key_phrases_detection_job` (client `comprehend`)
- IAM actions: `comprehend:DescribeKeyPhrasesDetectionJob`

Request (`DescribeKeyPhrasesDetectionJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | yes | length 1..32; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The identifier that Amazon Comprehend generated for the job. The `StartKeyPhrasesDetectionJob` operation returns this identifier in its response. |

Response (`DescribeKeyPhrasesDetectionJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `KeyPhrasesDetectionJobProperties` | [KeyPhrasesDetectionJobProperties](shapes-2.md#keyphrasesdetectionjobproperties) |  | An object that contains the properties associated with a key phrases detection job. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`JobNotFoundException`](shapes-1.md#jobnotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `DescribePiiEntitiesDetectionJob`

- Gets the properties associated with a PII entities detection job. For example, you can use this operation to get the job status.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.DescribePiiEntitiesDetectionJob`
- CLI: `aws comprehend describe-pii-entities-detection-job`
- boto3: `describe_pii_entities_detection_job` (client `comprehend`)
- IAM actions: `comprehend:DescribePiiEntitiesDetectionJob`

Request (`DescribePiiEntitiesDetectionJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | yes | length 1..32; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The identifier that Amazon Comprehend generated for the job. The [StartPiiEntitiesDetectionJob](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_StartPiiEntitiesDetectionJob.html) operation returns this identifier in its response. |

Response (`DescribePiiEntitiesDetectionJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PiiEntitiesDetectionJobProperties` | [PiiEntitiesDetectionJobProperties](shapes-1.md#piientitiesdetectionjobproperties) |  |  |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`JobNotFoundException`](shapes-1.md#jobnotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `DescribeResourcePolicy`

- Gets the details of a resource-based policy that is attached to a custom model, including the JSON body of the policy.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.DescribeResourcePolicy`
- CLI: `aws comprehend describe-resource-policy`
- boto3: `describe_resource_policy` (client `comprehend`)
- IAM actions: `comprehend:DescribeResourcePolicy`

Request (`DescribeResourcePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:(document-classifier\|entity-recognizer)/[a-zA-Z0-9](-*[a-zA-Z0-9])*(/version/[a-zA-Z0-9](-*[a-zA-Z0-9])*)?$` | The Amazon Resource Name (ARN) of the custom model version that has the resource policy. |

Response (`DescribeResourcePolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourcePolicy` | string | length 1..20000; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | The JSON body of the resource-based policy. |
| `CreationTime` | timestamp |  | The time at which the policy was created. |
| `LastModifiedTime` | timestamp |  | The time at which the policy was last modified. |
| `PolicyRevisionId` | string | length 0..64; pattern `^[0-9A-Fa-f]+$` | The revision ID of the policy. Each time you modify a policy, Amazon Comprehend assigns a new revision ID, and it deletes the prior version of the policy. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeSentimentDetectionJob`

- Gets the properties associated with a sentiment detection job. Use this operation to get the status of a detection job.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.DescribeSentimentDetectionJob`
- CLI: `aws comprehend describe-sentiment-detection-job`
- boto3: `describe_sentiment_detection_job` (client `comprehend`)
- IAM actions: `comprehend:DescribeSentimentDetectionJob`

Request (`DescribeSentimentDetectionJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | yes | length 1..32; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The identifier that Amazon Comprehend generated for the job. The [StartSentimentDetectionJob](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_StartSentimentDetectionJob.html) operation returns this identifier in its response. |

Response (`DescribeSentimentDetectionJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SentimentDetectionJobProperties` | [SentimentDetectionJobProperties](shapes-2.md#sentimentdetectionjobproperties) |  | An object that contains the properties associated with a sentiment detection job. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`JobNotFoundException`](shapes-1.md#jobnotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `DescribeTargetedSentimentDetectionJob`

- Gets the properties associated with a targeted sentiment detection job. Use this operation to get the status of the job.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.DescribeTargetedSentimentDetectionJob`
- CLI: `aws comprehend describe-targeted-sentiment-detection-job`
- boto3: `describe_targeted_sentiment_detection_job` (client `comprehend`)
- IAM actions: `comprehend:DescribeTargetedSentimentDetectionJob`

Request (`DescribeTargetedSentimentDetectionJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | yes | length 1..32; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The identifier that Amazon Comprehend generated for the job. The `StartTargetedSentimentDetectionJob` operation returns this identifier in its response. |

Response (`DescribeTargetedSentimentDetectionJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TargetedSentimentDetectionJobProperties` | [TargetedSentimentDetectionJobProperties](shapes-2.md#targetedsentimentdetectionjobproperties) |  | An object that contains the properties associated with a targeted sentiment detection job. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`JobNotFoundException`](shapes-1.md#jobnotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `DescribeTopicsDetectionJob`

- Gets the properties associated with a topic detection job. Use this operation to get the status of a detection job.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.DescribeTopicsDetectionJob`
- CLI: `aws comprehend describe-topics-detection-job`
- boto3: `describe_topics_detection_job` (client `comprehend`)
- IAM actions: `comprehend:DescribeTopicsDetectionJob`

Request (`DescribeTopicsDetectionJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | yes | length 1..32; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The identifier assigned by the user to the detection job. |

Response (`DescribeTopicsDetectionJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TopicsDetectionJobProperties` | [TopicsDetectionJobProperties](shapes-2.md#topicsdetectionjobproperties) |  | The list of properties for the requested job. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`JobNotFoundException`](shapes-1.md#jobnotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `DetectDominantLanguage`

- Determines the dominant language of the input text. For a list of languages that Amazon Comprehend can detect, see [Amazon Comprehend Supported Languages](https://docs.aws.amazon.com/comprehend/latest/dg/how-languages.html).
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.DetectDominantLanguage`
- CLI: `aws comprehend detect-dominant-language`
- boto3: `detect_dominant_language` (client `comprehend`)
- IAM actions: `comprehend:DetectDominantLanguage`

Request (`DetectDominantLanguageRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Text` | string | yes | length 1..; sensitive | A UTF-8 text string. The string must contain at least 20 characters. The maximum string size is 100 KB. |

Response (`DetectDominantLanguageResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Languages` | list<[DominantLanguage](shapes-1.md#dominantlanguage)> |  | Array of languages that Amazon Comprehend detected in the input text. The array is sorted in descending order of the score (the dominant language is always the first element in the array).<br>For each language, the response returns the RFC 5646 language code and the level of confidence that Amazon Comprehend has in the accuracy of its inference. For more information about RFC 5646, see [Tags for Identifying Languages](https://tools.ietf.org/html/rfc5646) on the IETF Tools web site. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`TextSizeLimitExceededException`](shapes-2.md#textsizelimitexceededexception)

### `DetectEntities`

- Detects named entities in input text when you use the pre-trained model. Detects custom entities if you have a custom entity recognition model.<br>When detecting named entities using the pre-trained model, use plain text as the input. For more information about named entities, see [Entities](https://docs.aws.amazon.com/comprehend/latest/dg/how-entities.html) in the Comprehend Developer Guide.<br>When you use a custom entity recognition model, you can input plain text or you can upload a single-page input document (text, PDF, Word, or image).<br>If the system detects errors while processing a page in the input document, the API response includes an entry in `Errors` for each error.<br>If the system detects a document-level error in your input document, the API returns an `InvalidRequestException` error response. For details about this exception, see [Errors in semi-structured documents](https://docs.aws.amazon.com/comprehend/latest/dg/idp-inputs-sync-err.html) in the Comprehend Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.DetectEntities`
- CLI: `aws comprehend detect-entities`
- boto3: `detect_entities` (client `comprehend`)
- IAM actions: `comprehend:DetectEntities`

Request (`DetectEntitiesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Text` | string | no | length 1..; sensitive | A UTF-8 text string. The maximum string size is 100 KB. If you enter text using this parameter, do not use the `Bytes` parameter. |
| `LanguageCode` | [LanguageCode](shapes-1.md#languagecode) | no |  | The language of the input documents. You can specify any of the primary languages supported by Amazon Comprehend. If your request includes the endpoint for a custom entity recognition model, Amazon Comprehend uses the language of your custom model, and it ignores any language code that you specify here.<br>All input documents must be in the same language. |
| `EndpointArn` | string | no | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:entity-recognizer-endpoint/[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The Amazon Resource Name of an endpoint that is associated with a custom entity recognition model. Provide an endpoint if you want to detect entities by using your own custom model instead of the default model that is used by Amazon Comprehend.<br>If you specify an endpoint, Amazon Comprehend uses the language of your custom model, and it ignores any language code that you provide in your request.<br>For information about endpoints, see [Managing endpoints](https://docs.aws.amazon.com/comprehend/latest/dg/manage-endpoints.html). |
| `Bytes` | blob | no | length 1.. | This field applies only when you use a custom entity recognition model that was trained with PDF annotations. For other cases, enter your text input in the `Text` field.<br>Use the `Bytes` parameter to input a text, PDF, Word or image file. Using a plain-text file in the `Bytes` parameter is equivelent to using the `Text` parameter (the `Entities` field in the response is identical).<br>You can also use the `Bytes` parameter to input an Amazon Textract `DetectDocumentText` or `AnalyzeDocument` output file.<br>Provide the input document as a sequence of base64-encoded bytes. If your code uses an Amazon Web Services SDK to detect entities, the SDK may encode the document file bytes for you.<br>The maximum length of this field depends on the input document type. For details, see [Inputs for real-time custom analysis](https://docs.aws.amazon.com/comprehend/latest/dg/idp-inputs-sync.html) in the Comprehend Developer Guide.<br>If you use the `Bytes` parameter, do not use the `Text` parameter. |
| `DocumentReaderConfig` | [DocumentReaderConfig](shapes-1.md#documentreaderconfig) | no |  | Provides configuration parameters to override the default actions for extracting text from PDF documents and image files. |

Response (`DetectEntitiesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Entities` | list<[Entity](shapes-1.md#entity)> |  | A collection of entities identified in the input text. For each entity, the response provides the entity text, entity type, where the entity text begins and ends, and the level of confidence that Amazon Comprehend has in the detection.<br>If your request uses a custom entity recognition model, Amazon Comprehend detects the entities that the model is trained to recognize. Otherwise, it detects the default entity types. For a list of default entity types, see [Entities](https://docs.aws.amazon.com/comprehend/latest/dg/how-entities.html) in the Comprehend Developer Guide. |
| `DocumentMetadata` | [DocumentMetadata](shapes-1.md#documentmetadata) |  | Information about the document, discovered during text extraction. This field is present in the response only if your request used the `Byte` parameter. |
| `DocumentType` | list<[DocumentTypeListItem](shapes-1.md#documenttypelistitem)> |  | The document type for each page in the input document. This field is present in the response only if your request used the `Byte` parameter. |
| `Blocks` | list<[Block](shapes-1.md#block)> |  | Information about each block of text in the input document. Blocks are nested. A page block contains a block for each line of text, which contains a block for each word.<br>The `Block` content for a Word input document does not include a `Geometry` field.<br>The `Block` field is not present in the response for plain-text inputs. |
| `Errors` | list<[ErrorsListItem](shapes-1.md#errorslistitem)> |  | Page-level errors that the system detected while processing the input document. The field is empty if the system encountered no errors. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceUnavailableException`](shapes-1.md#resourceunavailableexception), [`TextSizeLimitExceededException`](shapes-2.md#textsizelimitexceededexception), [`UnsupportedLanguageException`](shapes-2.md#unsupportedlanguageexception)

### `DetectKeyPhrases`

- Detects the key noun phrases found in the text.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.DetectKeyPhrases`
- CLI: `aws comprehend detect-key-phrases`
- boto3: `detect_key_phrases` (client `comprehend`)
- IAM actions: `comprehend:DetectKeyPhrases`

Request (`DetectKeyPhrasesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Text` | string | yes | length 1..; sensitive | A UTF-8 text string. The string must contain less than 100 KB of UTF-8 encoded characters. |
| `LanguageCode` | [LanguageCode](shapes-1.md#languagecode) | yes |  | The language of the input documents. You can specify any of the primary languages supported by Amazon Comprehend. All documents must be in the same language. |

Response (`DetectKeyPhrasesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `KeyPhrases` | list<[KeyPhrase](shapes-1.md#keyphrase)> |  | A collection of key phrases that Amazon Comprehend identified in the input text. For each key phrase, the response provides the text of the key phrase, where the key phrase begins and ends, and the level of confidence that Amazon Comprehend has in the accuracy of the detection. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`TextSizeLimitExceededException`](shapes-2.md#textsizelimitexceededexception), [`UnsupportedLanguageException`](shapes-2.md#unsupportedlanguageexception)

### `DetectPiiEntities`

- Inspects the input text for entities that contain personally identifiable information (PII) and returns information about them.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.DetectPiiEntities`
- CLI: `aws comprehend detect-pii-entities`
- boto3: `detect_pii_entities` (client `comprehend`)
- IAM actions: `comprehend:DetectPiiEntities`

Request (`DetectPiiEntitiesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Text` | string | yes | length 1.. | A UTF-8 text string. The maximum string size is 100 KB. |
| `LanguageCode` | [LanguageCode](shapes-1.md#languagecode) | yes |  | The language of the input text. Enter the language code for English (en) or Spanish (es). |

Response (`DetectPiiEntitiesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Entities` | list<[PiiEntity](shapes-1.md#piientity)> |  | A collection of PII entities identified in the input text. For each entity, the response provides the entity type, where the entity text begins and ends, and the level of confidence that Amazon Comprehend has in the detection. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`TextSizeLimitExceededException`](shapes-2.md#textsizelimitexceededexception), [`UnsupportedLanguageException`](shapes-2.md#unsupportedlanguageexception)

### `DetectSentiment`

- Inspects text and returns an inference of the prevailing sentiment (`POSITIVE`, `NEUTRAL`, `MIXED`, or `NEGATIVE`).
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.DetectSentiment`
- CLI: `aws comprehend detect-sentiment`
- boto3: `detect_sentiment` (client `comprehend`)
- IAM actions: `comprehend:DetectSentiment`

Request (`DetectSentimentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Text` | string | yes | length 1..; sensitive | A UTF-8 text string. The maximum string size is 5 KB. |
| `LanguageCode` | [LanguageCode](shapes-1.md#languagecode) | yes |  | The language of the input documents. You can specify any of the primary languages supported by Amazon Comprehend. All documents must be in the same language. |

Response (`DetectSentimentResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Sentiment` | [SentimentType](shapes-1.md#sentimenttype) |  | The inferred sentiment that Amazon Comprehend has the highest level of confidence in. |
| `SentimentScore` | [SentimentScore](shapes-1.md#sentimentscore) |  | An object that lists the sentiments, and their corresponding confidence levels. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`TextSizeLimitExceededException`](shapes-2.md#textsizelimitexceededexception), [`UnsupportedLanguageException`](shapes-2.md#unsupportedlanguageexception)

### `DetectSyntax`

- Inspects text for syntax and the part of speech of words in the document. For more information, see [Syntax](https://docs.aws.amazon.com/comprehend/latest/dg/how-syntax.html) in the Comprehend Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.DetectSyntax`
- CLI: `aws comprehend detect-syntax`
- boto3: `detect_syntax` (client `comprehend`)
- IAM actions: `comprehend:DetectSyntax`

Request (`DetectSyntaxRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Text` | string | yes | length 1..; sensitive | A UTF-8 string. The maximum string size is 5 KB. |
| `LanguageCode` | [SyntaxLanguageCode](shapes-2.md#syntaxlanguagecode) | yes |  | The language code of the input documents. You can specify any of the following languages supported by Amazon Comprehend: German ("de"), English ("en"), Spanish ("es"), French ("fr"), Italian ("it"), or Portuguese ("pt"). |

Response (`DetectSyntaxResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SyntaxTokens` | list<[SyntaxToken](shapes-2.md#syntaxtoken)> |  | A collection of syntax tokens describing the text. For each token, the response provides the text, the token type, where the text begins and ends, and the level of confidence that Amazon Comprehend has that the token is correct. For a list of token types, see [Syntax](https://docs.aws.amazon.com/comprehend/latest/dg/how-syntax.html) in the Comprehend Developer Guide. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`TextSizeLimitExceededException`](shapes-2.md#textsizelimitexceededexception), [`UnsupportedLanguageException`](shapes-2.md#unsupportedlanguageexception)

### `DetectTargetedSentiment`

- Inspects the input text and returns a sentiment analysis for each entity identified in the text.<br>For more information about targeted sentiment, see [Targeted sentiment](https://docs.aws.amazon.com/comprehend/latest/dg/how-targeted-sentiment.html) in the Amazon Comprehend Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.DetectTargetedSentiment`
- CLI: `aws comprehend detect-targeted-sentiment`
- boto3: `detect_targeted_sentiment` (client `comprehend`)
- IAM actions: `comprehend:DetectTargetedSentiment`

Request (`DetectTargetedSentimentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Text` | string | yes | length 1..; sensitive | A UTF-8 text string. The maximum string length is 5 KB. |
| `LanguageCode` | [LanguageCode](shapes-1.md#languagecode) | yes |  | The language of the input documents. Currently, English is the only supported language. |

Response (`DetectTargetedSentimentResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Entities` | list<[TargetedSentimentEntity](shapes-2.md#targetedsentimententity)> |  | Targeted sentiment analysis for each of the entities identified in the input text. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`TextSizeLimitExceededException`](shapes-2.md#textsizelimitexceededexception), [`UnsupportedLanguageException`](shapes-2.md#unsupportedlanguageexception)

### `DetectToxicContent`

- Performs toxicity analysis on the list of text strings that you provide as input. The API response contains a results list that matches the size of the input list. For more information about toxicity detection, see [Toxicity detection](https://docs.aws.amazon.com/comprehend/latest/dg/toxicity-detection.html) in the Amazon Comprehend Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.DetectToxicContent`
- CLI: `aws comprehend detect-toxic-content`
- boto3: `detect_toxic_content` (client `comprehend`)
- IAM actions: `comprehend:DetectToxicContent`

Request (`DetectToxicContentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TextSegments` | list<[TextSegment](shapes-2.md#textsegment)> | yes | length 1..; sensitive | A list of up to 10 text strings. Each string has a maximum size of 1 KB, and the maximum size of the list is 10 KB. |
| `LanguageCode` | [LanguageCode](shapes-1.md#languagecode) | yes |  | The language of the input text. Currently, English is the only supported language. |

Response (`DetectToxicContentResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResultList` | list<[ToxicLabels](shapes-2.md#toxiclabels)> |  | Results of the content moderation analysis. Each entry in the results list contains a list of toxic content types identified in the text, along with a confidence score for each content type. The results list also includes a toxicity score for each entry in the results list. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`TextSizeLimitExceededException`](shapes-2.md#textsizelimitexceededexception), [`UnsupportedLanguageException`](shapes-2.md#unsupportedlanguageexception)

### `ImportModel`

- Creates a new custom model that replicates a source custom model that you import. The source model can be in your Amazon Web Services account or another one.<br>If the source model is in another Amazon Web Services account, then it must have a resource-based policy that authorizes you to import it.<br>The source model must be in the same Amazon Web Services Region that you're using when you import. You can't import a model that's in a different Region.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.ImportModel`
- CLI: `aws comprehend import-model`
- boto3: `import_model` (client `comprehend`)
- IAM actions: `comprehend:ImportModel`, `comprehend:TagResource`, `iam:PassRole`

Request (`ImportModelRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceModelArn` | string | yes | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:(document-classifier\|entity-recognizer)/[a-zA-Z0-9](-*[a-zA-Z0-9])*(/version/[a-zA-Z0-9](-*[a-zA-Z0-9])*)?$` | The Amazon Resource Name (ARN) of the custom model to import. |
| `ModelName` | string | no | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The name to assign to the custom model that is created in Amazon Comprehend by this import. |
| `VersionName` | string | no | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The version name given to the custom model that is created by this import. Version names can have a maximum of 256 characters. Alphanumeric characters, hyphens (-) and underscores (\_) are allowed. The version name must be unique among all models with the same classifier name in the account/Region. |
| `ModelKmsKeyId` | string | no | length 0..2048; pattern `^\p{ASCII}+$` | ID for the KMS key that Amazon Comprehend uses to encrypt trained custom models. The ModelKmsKeyId can be either of the following formats:<br>- KMS Key ID: `"1234abcd-12ab-34cd-56ef-1234567890ab"`<br>- Amazon Resource Name (ARN) of a KMS Key: `"arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab"` |
| `DataAccessRoleArn` | string | no | length 20..2048; pattern `^arn:aws(-[^:]+)?:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the IAM role that grants Amazon Comprehend permission to use Amazon Key Management Service (KMS) to encrypt or decrypt the custom model. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | Tags to associate with the custom model that is created by this import. A tag is a key-value pair that adds as a metadata to a resource used by Amazon Comprehend. For example, a tag with "Sales" as the key might be added to a resource to indicate its use by the sales department. |

Response (`ImportModelResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ModelArn` | string | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:(document-classifier\|entity-recognizer)/[a-zA-Z0-9](-*[a-zA-Z0-9])*(/version/[a-zA-Z0-9](-*[a-zA-Z0-9])*)?$` | The Amazon Resource Name (ARN) of the custom model being imported. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`KmsKeyValidationException`](shapes-1.md#kmskeyvalidationexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceLimitExceededException`](shapes-1.md#resourcelimitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-1.md#resourceunavailableexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`TooManyTagsException`](shapes-2.md#toomanytagsexception)

### `ListDatasets`

- List the datasets that you have configured in this Region. For more information about datasets, see [Flywheel overview](https://docs.aws.amazon.com/comprehend/latest/dg/flywheels-about.html) in the Amazon Comprehend Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.ListDatasets`
- CLI: `aws comprehend list-datasets`
- boto3: `list_datasets` (client `comprehend`)
- IAM actions: `comprehend:ListDatasets`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListDatasetsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FlywheelArn` | string | no | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:flywheel/[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The Amazon Resource Number (ARN) of the flywheel. |
| `Filter` | [DatasetFilter](shapes-1.md#datasetfilter) | no |  | Filters the datasets to be returned in the response. |
| `NextToken` | string | no | length 1.. | Identifies the next page of results to return. |
| `MaxResults` | integer | no | range 1..500 | Maximum number of results to return in a response. The default is 100. |

Response (`ListDatasetsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DatasetPropertiesList` | list<[DatasetProperties](shapes-1.md#datasetproperties)> |  | The dataset properties list. |
| `NextToken` | string | length 1.. | Identifies the next page of results to return. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidFilterException`](shapes-1.md#invalidfilterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `ListDocumentClassificationJobs`

- Gets a list of the documentation classification jobs that you have submitted.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.ListDocumentClassificationJobs`
- CLI: `aws comprehend list-document-classification-jobs`
- boto3: `list_document_classification_jobs` (client `comprehend`)
- IAM actions: `comprehend:ListDocumentClassificationJobs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListDocumentClassificationJobsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filter` | [DocumentClassificationJobFilter](shapes-1.md#documentclassificationjobfilter) | no |  | Filters the jobs that are returned. You can filter jobs on their names, status, or the date and time that they were submitted. You can only set one filter at a time. |
| `NextToken` | string | no | length 1.. | Identifies the next page of results to return. |
| `MaxResults` | integer | no | range 1..500 | The maximum number of results to return in each page. The default is 100. |

Response (`ListDocumentClassificationJobsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DocumentClassificationJobPropertiesList` | list<[DocumentClassificationJobProperties](shapes-2.md#documentclassificationjobproperties)> |  | A list containing the properties of each job returned. |
| `NextToken` | string | length 1.. | Identifies the next page of results to return. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidFilterException`](shapes-1.md#invalidfilterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `ListDocumentClassifierSummaries`

- Gets a list of summaries of the document classifiers that you have created
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.ListDocumentClassifierSummaries`
- CLI: `aws comprehend list-document-classifier-summaries`
- boto3: `list_document_classifier_summaries` (client `comprehend`)
- IAM actions: `comprehend:ListDocumentClassifierSummaries`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListDocumentClassifierSummariesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 1.. | Identifies the next page of results to return. |
| `MaxResults` | integer | no | range 1..500 | The maximum number of results to return on each page. The default is 100. |

Response (`ListDocumentClassifierSummariesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DocumentClassifierSummariesList` | list<[DocumentClassifierSummary](shapes-1.md#documentclassifiersummary)> |  | The list of summaries of document classifiers. |
| `NextToken` | string | length 1.. | Identifies the next page of results to return. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `ListDocumentClassifiers`

- Gets a list of the document classifiers that you have created.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.ListDocumentClassifiers`
- CLI: `aws comprehend list-document-classifiers`
- boto3: `list_document_classifiers` (client `comprehend`)
- IAM actions: `comprehend:ListDocumentClassifiers`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListDocumentClassifiersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filter` | [DocumentClassifierFilter](shapes-1.md#documentclassifierfilter) | no |  | Filters the jobs that are returned. You can filter jobs on their name, status, or the date and time that they were submitted. You can only set one filter at a time. |
| `NextToken` | string | no | length 1.. | Identifies the next page of results to return. |
| `MaxResults` | integer | no | range 1..500 | The maximum number of results to return in each page. The default is 100. |

Response (`ListDocumentClassifiersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DocumentClassifierPropertiesList` | list<[DocumentClassifierProperties](shapes-2.md#documentclassifierproperties)> |  | A list containing the properties of each job returned. |
| `NextToken` | string | length 1.. | Identifies the next page of results to return. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidFilterException`](shapes-1.md#invalidfilterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `ListDominantLanguageDetectionJobs`

- Gets a list of the dominant language detection jobs that you have submitted.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.ListDominantLanguageDetectionJobs`
- CLI: `aws comprehend list-dominant-language-detection-jobs`
- boto3: `list_dominant_language_detection_jobs` (client `comprehend`)
- IAM actions: `comprehend:ListDominantLanguageDetectionJobs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListDominantLanguageDetectionJobsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filter` | [DominantLanguageDetectionJobFilter](shapes-1.md#dominantlanguagedetectionjobfilter) | no |  | Filters that jobs that are returned. You can filter jobs on their name, status, or the date and time that they were submitted. You can only set one filter at a time. |
| `NextToken` | string | no | length 1.. | Identifies the next page of results to return. |
| `MaxResults` | integer | no | range 1..500 | The maximum number of results to return in each page. The default is 100. |

Response (`ListDominantLanguageDetectionJobsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DominantLanguageDetectionJobPropertiesList` | list<[DominantLanguageDetectionJobProperties](shapes-2.md#dominantlanguagedetectionjobproperties)> |  | A list containing the properties of each job that is returned. |
| `NextToken` | string | length 1.. | Identifies the next page of results to return. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidFilterException`](shapes-1.md#invalidfilterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `ListEndpoints`

- Gets a list of all existing endpoints that you've created. For information about endpoints, see [Managing endpoints](https://docs.aws.amazon.com/comprehend/latest/dg/manage-endpoints.html).
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.ListEndpoints`
- CLI: `aws comprehend list-endpoints`
- boto3: `list_endpoints` (client `comprehend`)
- IAM actions: `comprehend:ListEndpoints`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `EndpointPropertiesList`, pageSize `MaxResults`

Request (`ListEndpointsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filter` | [EndpointFilter](shapes-1.md#endpointfilter) | no |  | Filters the endpoints that are returned. You can filter endpoints on their name, model, status, or the date and time that they were created. You can only set one filter at a time. |
| `NextToken` | string | no | length 1.. | Identifies the next page of results to return. |
| `MaxResults` | integer | no | range 1..500 | The maximum number of results to return in each page. The default is 100. |

Response (`ListEndpointsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EndpointPropertiesList` | list<[EndpointProperties](shapes-1.md#endpointproperties)> |  | Displays a list of endpoint properties being retrieved by the service in response to the request. |
| `NextToken` | string | length 1.. | Identifies the next page of results to return. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `ListEntitiesDetectionJobs`

- Gets a list of the entity detection jobs that you have submitted.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.ListEntitiesDetectionJobs`
- CLI: `aws comprehend list-entities-detection-jobs`
- boto3: `list_entities_detection_jobs` (client `comprehend`)
- IAM actions: `comprehend:ListEntitiesDetectionJobs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListEntitiesDetectionJobsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filter` | [EntitiesDetectionJobFilter](shapes-1.md#entitiesdetectionjobfilter) | no |  | Filters the jobs that are returned. You can filter jobs on their name, status, or the date and time that they were submitted. You can only set one filter at a time. |
| `NextToken` | string | no | length 1.. | Identifies the next page of results to return. |
| `MaxResults` | integer | no | range 1..500 | The maximum number of results to return in each page. The default is 100. |

Response (`ListEntitiesDetectionJobsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EntitiesDetectionJobPropertiesList` | list<[EntitiesDetectionJobProperties](shapes-2.md#entitiesdetectionjobproperties)> |  | A list containing the properties of each job that is returned. |
| `NextToken` | string | length 1.. | Identifies the next page of results to return. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidFilterException`](shapes-1.md#invalidfilterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `ListEntityRecognizerSummaries`

- Gets a list of summaries for the entity recognizers that you have created.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.ListEntityRecognizerSummaries`
- CLI: `aws comprehend list-entity-recognizer-summaries`
- boto3: `list_entity_recognizer_summaries` (client `comprehend`)
- IAM actions: `comprehend:ListEntityRecognizerSummaries`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListEntityRecognizerSummariesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 1.. | Identifies the next page of results to return. |
| `MaxResults` | integer | no | range 1..500 | The maximum number of results to return on each page. The default is 100. |

Response (`ListEntityRecognizerSummariesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EntityRecognizerSummariesList` | list<[EntityRecognizerSummary](shapes-1.md#entityrecognizersummary)> |  | The list entity recognizer summaries. |
| `NextToken` | string | length 1.. | Identifies the next page of results to return. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `ListEntityRecognizers`

- Gets a list of the properties of all entity recognizers that you created, including recognizers currently in training. Allows you to filter the list of recognizers based on criteria such as status and submission time. This call returns up to 500 entity recognizers in the list, with a default number of 100 recognizers in the list.<br>The results of this list are not in any particular order. Please get the list and sort locally if needed.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.ListEntityRecognizers`
- CLI: `aws comprehend list-entity-recognizers`
- boto3: `list_entity_recognizers` (client `comprehend`)
- IAM actions: `comprehend:ListEntityRecognizers`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListEntityRecognizersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filter` | [EntityRecognizerFilter](shapes-1.md#entityrecognizerfilter) | no |  | Filters the list of entities returned. You can filter on `Status`, `SubmitTimeBefore`, or `SubmitTimeAfter`. You can only set one filter at a time. |
| `NextToken` | string | no | length 1.. | Identifies the next page of results to return. |
| `MaxResults` | integer | no | range 1..500 | The maximum number of results to return on each page. The default is 100. |

Response (`ListEntityRecognizersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EntityRecognizerPropertiesList` | list<[EntityRecognizerProperties](shapes-2.md#entityrecognizerproperties)> |  | The list of properties of an entity recognizer. |
| `NextToken` | string | length 1.. | Identifies the next page of results to return. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidFilterException`](shapes-1.md#invalidfilterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `ListEventsDetectionJobs`

- Gets a list of the events detection jobs that you have submitted.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.ListEventsDetectionJobs`
- CLI: `aws comprehend list-events-detection-jobs`
- boto3: `list_events_detection_jobs` (client `comprehend`)
- IAM actions: `comprehend:ListEventsDetectionJobs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListEventsDetectionJobsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filter` | [EventsDetectionJobFilter](shapes-1.md#eventsdetectionjobfilter) | no |  | Filters the jobs that are returned. You can filter jobs on their name, status, or the date and time that they were submitted. You can only set one filter at a time. |
| `NextToken` | string | no | length 1.. | Identifies the next page of results to return. |
| `MaxResults` | integer | no | range 1..500 | The maximum number of results to return in each page. |

Response (`ListEventsDetectionJobsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EventsDetectionJobPropertiesList` | list<[EventsDetectionJobProperties](shapes-1.md#eventsdetectionjobproperties)> |  | A list containing the properties of each job that is returned. |
| `NextToken` | string | length 1.. | Identifies the next page of results to return. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidFilterException`](shapes-1.md#invalidfilterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `ListFlywheelIterationHistory`

- Information about the history of a flywheel iteration. For more information about flywheels, see [Flywheel overview](https://docs.aws.amazon.com/comprehend/latest/dg/flywheels-about.html) in the Amazon Comprehend Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.ListFlywheelIterationHistory`
- CLI: `aws comprehend list-flywheel-iteration-history`
- boto3: `list_flywheel_iteration_history` (client `comprehend`)
- IAM actions: `comprehend:ListFlywheelIterationHistory`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListFlywheelIterationHistoryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FlywheelArn` | string | yes | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:flywheel/[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The ARN of the flywheel. |
| `Filter` | [FlywheelIterationFilter](shapes-1.md#flywheeliterationfilter) | no |  | Filter the flywheel iteration history based on creation time. |
| `NextToken` | string | no | length 1.. | Next token |
| `MaxResults` | integer | no | range 1..500 | Maximum number of iteration history results to return |

Response (`ListFlywheelIterationHistoryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FlywheelIterationPropertiesList` | list<[FlywheelIterationProperties](shapes-1.md#flywheeliterationproperties)> |  | List of flywheel iteration properties |
| `NextToken` | string | length 1.. | Next token |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidFilterException`](shapes-1.md#invalidfilterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `ListFlywheels`

- Gets a list of the flywheels that you have created.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.ListFlywheels`
- CLI: `aws comprehend list-flywheels`
- boto3: `list_flywheels` (client `comprehend`)
- IAM actions: `comprehend:ListFlywheels`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListFlywheelsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filter` | [FlywheelFilter](shapes-1.md#flywheelfilter) | no |  | Filters the flywheels that are returned. You can filter flywheels on their status, or the date and time that they were submitted. You can only set one filter at a time. |
| `NextToken` | string | no | length 1.. | Identifies the next page of results to return. |
| `MaxResults` | integer | no | range 1..500 | Maximum number of results to return in a response. The default is 100. |

Response (`ListFlywheelsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FlywheelSummaryList` | list<[FlywheelSummary](shapes-1.md#flywheelsummary)> |  | A list of flywheel properties retrieved by the service in response to the request. |
| `NextToken` | string | length 1.. | Identifies the next page of results to return. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidFilterException`](shapes-1.md#invalidfilterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `ListKeyPhrasesDetectionJobs`

- Get a list of key phrase detection jobs that you have submitted.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.ListKeyPhrasesDetectionJobs`
- CLI: `aws comprehend list-key-phrases-detection-jobs`
- boto3: `list_key_phrases_detection_jobs` (client `comprehend`)
- IAM actions: `comprehend:ListKeyPhrasesDetectionJobs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListKeyPhrasesDetectionJobsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filter` | [KeyPhrasesDetectionJobFilter](shapes-1.md#keyphrasesdetectionjobfilter) | no |  | Filters the jobs that are returned. You can filter jobs on their name, status, or the date and time that they were submitted. You can only set one filter at a time. |
| `NextToken` | string | no | length 1.. | Identifies the next page of results to return. |
| `MaxResults` | integer | no | range 1..500 | The maximum number of results to return in each page. The default is 100. |

Response (`ListKeyPhrasesDetectionJobsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `KeyPhrasesDetectionJobPropertiesList` | list<[KeyPhrasesDetectionJobProperties](shapes-2.md#keyphrasesdetectionjobproperties)> |  | A list containing the properties of each job that is returned. |
| `NextToken` | string | length 1.. | Identifies the next page of results to return. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidFilterException`](shapes-1.md#invalidfilterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `ListPiiEntitiesDetectionJobs`

- Gets a list of the PII entity detection jobs that you have submitted.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.ListPiiEntitiesDetectionJobs`
- CLI: `aws comprehend list-pii-entities-detection-jobs`
- boto3: `list_pii_entities_detection_jobs` (client `comprehend`)
- IAM actions: `comprehend:ListPiiEntitiesDetectionJobs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `PiiEntitiesDetectionJobPropertiesList`, pageSize `MaxResults`

Request (`ListPiiEntitiesDetectionJobsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filter` | [PiiEntitiesDetectionJobFilter](shapes-1.md#piientitiesdetectionjobfilter) | no |  | Filters the jobs that are returned. You can filter jobs on their name, status, or the date and time that they were submitted. You can only set one filter at a time. |
| `NextToken` | string | no | length 1.. | Identifies the next page of results to return. |
| `MaxResults` | integer | no | range 1..500 | The maximum number of results to return in each page. |

Response (`ListPiiEntitiesDetectionJobsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PiiEntitiesDetectionJobPropertiesList` | list<[PiiEntitiesDetectionJobProperties](shapes-1.md#piientitiesdetectionjobproperties)> |  | A list containing the properties of each job that is returned. |
| `NextToken` | string | length 1.. | Identifies the next page of results to return. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidFilterException`](shapes-1.md#invalidfilterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `ListSentimentDetectionJobs`

- Gets a list of sentiment detection jobs that you have submitted.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.ListSentimentDetectionJobs`
- CLI: `aws comprehend list-sentiment-detection-jobs`
- boto3: `list_sentiment_detection_jobs` (client `comprehend`)
- IAM actions: `comprehend:ListSentimentDetectionJobs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListSentimentDetectionJobsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filter` | [SentimentDetectionJobFilter](shapes-1.md#sentimentdetectionjobfilter) | no |  | Filters the jobs that are returned. You can filter jobs on their name, status, or the date and time that they were submitted. You can only set one filter at a time. |
| `NextToken` | string | no | length 1.. | Identifies the next page of results to return. |
| `MaxResults` | integer | no | range 1..500 | The maximum number of results to return in each page. The default is 100. |

Response (`ListSentimentDetectionJobsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SentimentDetectionJobPropertiesList` | list<[SentimentDetectionJobProperties](shapes-2.md#sentimentdetectionjobproperties)> |  | A list containing the properties of each job that is returned. |
| `NextToken` | string | length 1.. | Identifies the next page of results to return. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidFilterException`](shapes-1.md#invalidfilterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `ListTagsForResource`

- Lists all tags associated with a given Amazon Comprehend resource.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.ListTagsForResource`
- CLI: `aws comprehend list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `comprehend`)
- IAM actions: `comprehend:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:[a-zA-Z0-9-]{1,64}/[a-zA-Z0-9](-*[a-zA-Z0-9])*((/dataset/[a-zA-Z0-9](-*[a-zA-Z0-9])*)\|(/version/[a-zA-Z0-9](-*[a-zA-Z0-9])*))?$` | The Amazon Resource Name (ARN) of the given Amazon Comprehend resource you are querying. |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceArn` | string | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:[a-zA-Z0-9-]{1,64}/[a-zA-Z0-9](-*[a-zA-Z0-9])*((/dataset/[a-zA-Z0-9](-*[a-zA-Z0-9])*)\|(/version/[a-zA-Z0-9](-*[a-zA-Z0-9])*))?$` | The Amazon Resource Name (ARN) of the given Amazon Comprehend resource you are querying. |
| `Tags` | list<[Tag](shapes-2.md#tag)> |  | Tags associated with the Amazon Comprehend resource being queried. A tag is a key-value pair that adds as a metadata to a resource used by Amazon Comprehend. For example, a tag with "Sales" as the key might be added to a resource to indicate its use by the sales department. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/comprehend/service/2017-11-27/comprehend-2017-11-27.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_comprehend.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/comprehend/2017-11-27/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Corrected from the official docs: the model documentation of `BatchDetectDominantLanguageResponse.ResultList` says "A list of objects containing the results of the operation."; the pinned model has no data type name at that place (only the two spaces around it remain); the API Reference page has the name, as a link to the data type page. The Amazon Comprehend API Reference (BatchDetectDominantLanguage, `ResultList`) (https://docs.aws.amazon.com/comprehend/latest/APIReference/API_BatchDetectDominantLanguage.html, retrieved 2026-12-17) states "A list of BatchDetectDominantLanguageItemResult objects containing the results of the operation.". The table shows the corrected text "A list of [BatchDetectDominantLanguageItemResult](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_BatchDetectDominantLanguageItemResult.html) objects containing the results of the operation. The results are sorted in ascending order by the `Index` field and match the order of the documents in the input list. If all of the documents contain an error, the `ResultList` is empty." instead of the model text.
- Corrected from the official docs: the model documentation of `BatchDetectDominantLanguageResponse.ErrorList` says "A list containing one object for each document that contained an error."; the pinned model has no data type name at that place (only the two spaces around it remain); the API Reference page has the name, as a link to the data type page. The Amazon Comprehend API Reference (BatchDetectDominantLanguage, `ErrorList`) (https://docs.aws.amazon.com/comprehend/latest/APIReference/API_BatchDetectDominantLanguage.html, retrieved 2026-12-17) states "A list containing one BatchItemError object for each document that contained an error.". The table shows the corrected text "A list containing one [BatchItemError](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_BatchItemError.html) object for each document that contained an error. The results are sorted in ascending order by the `Index` field and match the order of the documents in the input list. If there are no errors in the batch, the `ErrorList` is empty." instead of the model text.
- Corrected from the official docs: the model documentation of `BatchDetectEntitiesResponse.ResultList` says "A list of objects containing the results of the operation."; the pinned model has no data type name at that place (only the two spaces around it remain); the API Reference page has the name, as a link to the data type page. The Amazon Comprehend API Reference (BatchDetectEntities, `ResultList`) (https://docs.aws.amazon.com/comprehend/latest/APIReference/API_BatchDetectEntities.html, retrieved 2026-12-17) states "A list of BatchDetectEntitiesItemResult objects containing the results of the operation.". The table shows the corrected text "A list of [BatchDetectEntitiesItemResult](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_BatchDetectEntitiesItemResult.html) objects containing the results of the operation. The results are sorted in ascending order by the `Index` field and match the order of the documents in the input list. If all of the documents contain an error, the `ResultList` is empty." instead of the model text.
- Corrected from the official docs: the model documentation of `BatchDetectEntitiesResponse.ErrorList` says "A list containing one object for each document that contained an error."; the pinned model has no data type name at that place (only the two spaces around it remain); the API Reference page has the name, as a link to the data type page. The Amazon Comprehend API Reference (BatchDetectEntities, `ErrorList`) (https://docs.aws.amazon.com/comprehend/latest/APIReference/API_BatchDetectEntities.html, retrieved 2026-12-17) states "A list containing one BatchItemError object for each document that contained an error.". The table shows the corrected text "A list containing one [BatchItemError](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_BatchItemError.html) object for each document that contained an error. The results are sorted in ascending order by the `Index` field and match the order of the documents in the input list. If there are no errors in the batch, the `ErrorList` is empty." instead of the model text.
- Corrected from the official docs: the model documentation of `BatchDetectKeyPhrasesResponse.ResultList` says "A list of objects containing the results of the operation."; the pinned model has no data type name at that place (only the two spaces around it remain); the API Reference page has the name, as a link to the data type page. The Amazon Comprehend API Reference (BatchDetectKeyPhrases, `ResultList`) (https://docs.aws.amazon.com/comprehend/latest/APIReference/API_BatchDetectKeyPhrases.html, retrieved 2026-12-17) states "A list of BatchDetectKeyPhrasesItemResult objects containing the results of the operation.". The table shows the corrected text "A list of [BatchDetectKeyPhrasesItemResult](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_BatchDetectKeyPhrasesItemResult.html) objects containing the results of the operation. The results are sorted in ascending order by the `Index` field and match the order of the documents in the input list. If all of the documents contain an error, the `ResultList` is empty." instead of the model text.
- Corrected from the official docs: the model documentation of `BatchDetectKeyPhrasesResponse.ErrorList` says "A list containing one object for each document that contained an error."; the pinned model has no data type name at that place (only the two spaces around it remain); the API Reference page has the name, as a link to the data type page. The Amazon Comprehend API Reference (BatchDetectKeyPhrases, `ErrorList`) (https://docs.aws.amazon.com/comprehend/latest/APIReference/API_BatchDetectKeyPhrases.html, retrieved 2026-12-17) states "A list containing one BatchItemError object for each document that contained an error.". The table shows the corrected text "A list containing one [BatchItemError](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_BatchItemError.html) object for each document that contained an error. The results are sorted in ascending order by the `Index` field and match the order of the documents in the input list. If there are no errors in the batch, the `ErrorList` is empty." instead of the model text.
- Corrected from the official docs: the model documentation of `BatchDetectSentimentResponse.ResultList` says "A list of objects containing the results of the operation."; the pinned model has no data type name at that place (only the two spaces around it remain); the API Reference page has the name, as a link to the data type page. The Amazon Comprehend API Reference (BatchDetectSentiment, `ResultList`) (https://docs.aws.amazon.com/comprehend/latest/APIReference/API_BatchDetectSentiment.html, retrieved 2026-12-17) states "A list of BatchDetectSentimentItemResult objects containing the results of the operation.". The table shows the corrected text "A list of [BatchDetectSentimentItemResult](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_BatchDetectSentimentItemResult.html) objects containing the results of the operation. The results are sorted in ascending order by the `Index` field and match the order of the documents in the input list. If all of the documents contain an error, the `ResultList` is empty." instead of the model text.
- Corrected from the official docs: the model documentation of `BatchDetectSentimentResponse.ErrorList` says "A list containing one object for each document that contained an error."; the pinned model has no data type name at that place (only the two spaces around it remain); the API Reference page has the name, as a link to the data type page. The Amazon Comprehend API Reference (BatchDetectSentiment, `ErrorList`) (https://docs.aws.amazon.com/comprehend/latest/APIReference/API_BatchDetectSentiment.html, retrieved 2026-12-17) states "A list containing one BatchItemError object for each document that contained an error.". The table shows the corrected text "A list containing one [BatchItemError](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_BatchItemError.html) object for each document that contained an error. The results are sorted in ascending order by the `Index` field and match the order of the documents in the input list. If there are no errors in the batch, the `ErrorList` is empty." instead of the model text.
- Corrected from the official docs: the model documentation of `BatchDetectSyntaxResponse.ResultList` says "A list of objects containing the results of the operation."; the pinned model has no data type name at that place (only the two spaces around it remain); the API Reference page has the name, as a link to the data type page. The Amazon Comprehend API Reference (BatchDetectSyntax, `ResultList`) (https://docs.aws.amazon.com/comprehend/latest/APIReference/API_BatchDetectSyntax.html, retrieved 2026-12-17) states "A list of BatchDetectSyntaxItemResult objects containing the results of the operation.". The table shows the corrected text "A list of [BatchDetectSyntaxItemResult](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_BatchDetectSyntaxItemResult.html) objects containing the results of the operation. The results are sorted in ascending order by the `Index` field and match the order of the documents in the input list. If all of the documents contain an error, the `ResultList` is empty." instead of the model text.
- Corrected from the official docs: the model documentation of `BatchDetectSyntaxResponse.ErrorList` says "A list containing one object for each document that contained an error."; the pinned model has no data type name at that place (only the two spaces around it remain); the API Reference page has the name, as a link to the data type page. The Amazon Comprehend API Reference (BatchDetectSyntax, `ErrorList`) (https://docs.aws.amazon.com/comprehend/latest/APIReference/API_BatchDetectSyntax.html, retrieved 2026-12-17) states "A list containing one BatchItemError object for each document that contained an error.". The table shows the corrected text "A list containing one [BatchItemError](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_BatchItemError.html) object for each document that contained an error. The results are sorted in ascending order by the `Index` field and match the order of the documents in the input list. If there are no errors in the batch, the `ErrorList` is empty." instead of the model text.
- Corrected from the official docs: the model documentation of `BatchDetectTargetedSentimentResponse.ResultList` says "A list of objects containing the results of the operation."; the pinned model has no data type name at that place (only the two spaces around it remain); the API Reference page has the same gap, and its own `Type` line for `ResultList` names the data type. The Amazon Comprehend API Reference (BatchDetectTargetedSentiment, `ResultList`) (https://docs.aws.amazon.com/comprehend/latest/APIReference/API_BatchDetectTargetedSentiment.html, retrieved 2026-12-17) states "Type: Array of BatchDetectTargetedSentimentItemResult objects". The table shows the corrected text "A list of [BatchDetectTargetedSentimentItemResult](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_BatchDetectTargetedSentimentItemResult.html) objects containing the results of the operation. The results are sorted in ascending order by the `Index` field and match the order of the documents in the input list. If all of the documents contain an error, the `ResultList` is empty." instead of the model text.
- Corrected from the official docs: the model documentation of `DescribePiiEntitiesDetectionJobRequest.JobId` says "The operation returns this identifier in its response."; the pinned model has no operation name at that place (only the two spaces around it remain), so the sentence names no API there; the API Reference page has the name, as a link to the operation page. The Amazon Comprehend API Reference (DescribePiiEntitiesDetectionJob, `JobId`) (https://docs.aws.amazon.com/comprehend/latest/APIReference/API_DescribePiiEntitiesDetectionJob.html, retrieved 2026-12-17) states "The StartPiiEntitiesDetectionJob operation returns this identifier in its response.". The table shows the corrected text "The identifier that Amazon Comprehend generated for the job. The [StartPiiEntitiesDetectionJob](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_StartPiiEntitiesDetectionJob.html) operation returns this identifier in its response." instead of the model text.
- Corrected from the official docs: the model documentation of `DescribeSentimentDetectionJobRequest.JobId` says "The operation returns this identifier in its response."; the pinned model has no operation name at that place (only the two spaces around it remain), so the sentence names no API there; the API Reference page has the name, as a link to the operation page. The Amazon Comprehend API Reference (DescribeSentimentDetectionJob, `JobId`) (https://docs.aws.amazon.com/comprehend/latest/APIReference/API_DescribeSentimentDetectionJob.html, retrieved 2026-12-17) states "The StartSentimentDetectionJob operation returns this identifier in its response.". The table shows the corrected text "The identifier that Amazon Comprehend generated for the job. The [StartSentimentDetectionJob](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_StartSentimentDetectionJob.html) operation returns this identifier in its response." instead of the model text.
- Source: https://docs.aws.amazon.com/cli/latest/reference/comprehend/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
