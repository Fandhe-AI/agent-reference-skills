---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/textract/service/2018-06-27/textract-2018-06-27.json
---

# Amazon Textract operations (textract)

## Signature / Usage

Operations of `textract` (sdkId `Textract`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AnalyzeDocument`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: Textract.AnalyzeDocument
```

## Options / Props

### `AnalyzeDocument`

- Analyzes an input document for relationships between detected items.<br>The types of information returned are as follows:<br>- Form data (key-value pairs). The related information is returned in two Block objects, each of type `KEY_VALUE_SET`: a KEY `Block` object and a VALUE `Block` object. For example, Name: Ana Silva Carolina contains a key and value. Name: is the key. Ana Silva Carolina is the value.<br>- Table and table cell data. A TABLE `Block` object contains information about a detected table. A CELL `Block` object is returned for each cell in a table.<br>- Lines and words of text. A LINE `Block` object contains one or more WORD `Block` objects. All lines and words that are detected in the document are returned (including text that doesn't have a relationship with the value of `FeatureTypes`).<br>- Signatures. A SIGNATURE `Block` object contains the location information of a signature in a document. If used in conjunction with forms or tables, a signature can be given a Key-Value pairing or be detected in the cell of a table.<br>- Query. A QUERY Block object contains the query text, alias and link to the associated Query results block object.<br>- Query Result. A QUERY_RESULT Block object contains the answer to the query and an ID that connects it to the query asked. This Block also contains a confidence score.<br>Selection elements such as check boxes and option buttons (radio buttons) can be detected in form data and in tables. A SELECTION_ELEMENT `Block` object contains information about a selection element, including the selection status.<br>You can choose which type of analysis to perform by specifying the `FeatureTypes` list.<br>The output is returned in a list of `Block` objects.<br>`AnalyzeDocument` is a synchronous operation. To analyze documents asynchronously, use StartDocumentAnalysis.<br>For more information, see [Document Text Analysis](https://docs.aws.amazon.com/textract/latest/dg/how-it-works-analyzing.html).
- HTTP: `POST /` with `X-Amz-Target: Textract.AnalyzeDocument`
- CLI: `aws textract analyze-document`
- boto3: `analyze_document` (client `textract`)
- IAM actions: `textract:AnalyzeDocument`

Request (`AnalyzeDocumentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Document` | [Document](shapes-1.md#document) | yes |  | The input document as base64-encoded bytes or an Amazon S3 object. If you use the AWS CLI to call Amazon Textract operations, you can't pass image bytes. The document must be an image in JPEG, PNG, PDF, or TIFF format.<br>If you're using an AWS SDK to call Amazon Textract, you might not need to base64-encode image bytes that are passed using the `Bytes` field. |
| `FeatureTypes` | list<[FeatureType](shapes-1.md#featuretype)> | yes |  | A list of the types of analysis to perform. Add TABLES to the list to return information about the tables that are detected in the input document. Add FORMS to return detected form data. Add SIGNATURES to return the locations of detected signatures. Add LAYOUT to the list to return information about the layout of the document. All lines and words detected in the document are included in the response (including text that isn't related to the value of `FeatureTypes`). |
| `HumanLoopConfig` | [HumanLoopConfig](shapes-1.md#humanloopconfig) | no |  | Sets the configuration for the human in the loop workflow for analyzing documents.<br>Note:<br>Amazon Textract uses Amazon Augmented AI (A2I) to run the human review workflows that you specify in `HumanLoopConfig`. A2I entered maintenance mode in July 2026 and no longer accepts new customers. If your account is not an existing A2I customer, requests fail with an `InvalidParameterException`. For more information, see [AWS service availability](https://aws.amazon.com/about-aws/whats-new/2026/06/aws-service-availability/). If you're an existing A2I customer but receive this error, contact AWS Support and request assistance from the A2I team. |
| `QueriesConfig` | [QueriesConfig](shapes-1.md#queriesconfig) | no |  | Contains Queries and the alias for those Queries, as determined by the input. |
| `AdaptersConfig` | [AdaptersConfig](shapes-1.md#adaptersconfig) | no |  | Specifies the adapter to be used when analyzing a document. |

Response (`AnalyzeDocumentResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DocumentMetadata` | [DocumentMetadata](shapes-1.md#documentmetadata) |  | Metadata about the analyzed document. An example is the number of pages. |
| `Blocks` | list<[Block](shapes-1.md#block)> |  | The items that are detected and analyzed by `AnalyzeDocument`. |
| `HumanLoopActivationOutput` | [HumanLoopActivationOutput](shapes-1.md#humanloopactivationoutput) |  | Shows the results of the human in the loop evaluation. |
| `AnalyzeDocumentModelVersion` | string |  | The version of the model used to analyze the document. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadDocumentException`](shapes-1.md#baddocumentexception), [`DocumentTooLargeException`](shapes-1.md#documenttoolargeexception), [`HumanLoopQuotaExceededException`](shapes-1.md#humanloopquotaexceededexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidS3ObjectException`](shapes-1.md#invalids3objectexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnsupportedDocumentException`](shapes-1.md#unsupporteddocumentexception)

### `AnalyzeExpense`

- `AnalyzeExpense` synchronously analyzes an input document for financially related relationships between text.<br>Information is returned as `ExpenseDocuments` and seperated as follows:<br>- `LineItemGroups`- A data set containing `LineItems` which store information about the lines of text, such as an item purchased and its price on a receipt.<br>- `SummaryFields`- Contains all other information a receipt, such as header information or the vendors name.
- HTTP: `POST /` with `X-Amz-Target: Textract.AnalyzeExpense`
- CLI: `aws textract analyze-expense`
- boto3: `analyze_expense` (client `textract`)
- IAM actions: `textract:AnalyzeExpense`

Request (`AnalyzeExpenseRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Document` | [Document](shapes-1.md#document) | yes |  |  |

Response (`AnalyzeExpenseResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DocumentMetadata` | [DocumentMetadata](shapes-1.md#documentmetadata) |  |  |
| `ExpenseDocuments` | list<[ExpenseDocument](shapes-1.md#expensedocument)> |  | The expenses detected by Amazon Textract. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadDocumentException`](shapes-1.md#baddocumentexception), [`DocumentTooLargeException`](shapes-1.md#documenttoolargeexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidS3ObjectException`](shapes-1.md#invalids3objectexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnsupportedDocumentException`](shapes-1.md#unsupporteddocumentexception)

### `AnalyzeID`

- Analyzes identity documents for relevant information. This information is extracted and returned as `IdentityDocumentFields`, which records both the normalized field and value of the extracted text. Unlike other Amazon Textract operations, `AnalyzeID` doesn't return any Geometry data.
- HTTP: `POST /` with `X-Amz-Target: Textract.AnalyzeID`
- CLI: `aws textract analyze-id`
- boto3: `analyze_id` (client `textract`)
- IAM actions: `textract:AnalyzeID`

Request (`AnalyzeIDRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DocumentPages` | list<[Document](shapes-1.md#document)> | yes | length 1..2 | The document being passed to AnalyzeID. |

Response (`AnalyzeIDResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IdentityDocuments` | list<[IdentityDocument](shapes-1.md#identitydocument)> |  | The list of documents processed by AnalyzeID. Includes a number denoting their place in the list and the response structure for the document. |
| `DocumentMetadata` | [DocumentMetadata](shapes-1.md#documentmetadata) |  |  |
| `AnalyzeIDModelVersion` | string |  | The version of the AnalyzeIdentity API being used to process documents. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadDocumentException`](shapes-1.md#baddocumentexception), [`DocumentTooLargeException`](shapes-1.md#documenttoolargeexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidS3ObjectException`](shapes-1.md#invalids3objectexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnsupportedDocumentException`](shapes-1.md#unsupporteddocumentexception)

### `CreateAdapter`

- Creates an adapter, which can be fine-tuned for enhanced performance on user provided documents. Takes an AdapterName and FeatureType. Currently the only supported feature type is `QUERIES`. You can also provide a Description, Tags, and a ClientRequestToken. You can choose whether or not the adapter should be AutoUpdated with the AutoUpdate argument. By default, AutoUpdate is set to DISABLED.
- HTTP: `POST /` with `X-Amz-Target: Textract.CreateAdapter`
- CLI: `aws textract create-adapter`
- boto3: `create_adapter` (client `textract`)
- IAM actions: `textract:CreateAdapter`, `textract:TagResource`
- Idempotent

Request (`CreateAdapterRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AdapterName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9-_]+$` | The name to be assigned to the adapter being created. |
| `ClientRequestToken` | string | no | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | Idempotent token is used to recognize the request. If the same token is used with multiple CreateAdapter requests, the same session is returned. This token is employed to avoid unintentionally creating the same session multiple times. |
| `Description` | string | no | length 1..256; pattern `` ^[a-zA-Z0-9\s!"\#\$%'&\(\)\*\+\,\-\./:;=\?@\[\\\]\^_`\{\\|\}~><]+$ `` | The description to be assigned to the adapter being created. |
| `FeatureTypes` | list<[FeatureType](shapes-1.md#featuretype)> | yes |  | The type of feature that the adapter is being trained on. Currrenly, supported feature types are: `QUERIES` |
| `AutoUpdate` | [AutoUpdate](shapes-1.md#autoupdate) | no |  | Controls whether or not the adapter should automatically update. |
| `Tags` | map<string, string> | no | length 0..200 | A list of tags to be added to the adapter. |

Response (`CreateAdapterResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AdapterId` | string | length 12..1011 | A string containing the unique ID for the adapter that has been created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateAdapterVersion`

- Creates a new version of an adapter. Operates on a provided AdapterId and a specified dataset provided via the DatasetConfig argument. Requires that you specify an Amazon S3 bucket with the OutputConfig argument. You can provide an optional KMSKeyId, an optional ClientRequestToken, and optional tags.
- HTTP: `POST /` with `X-Amz-Target: Textract.CreateAdapterVersion`
- CLI: `aws textract create-adapter-version`
- boto3: `create_adapter_version` (client `textract`)
- IAM actions: `textract:CreateAdapterVersion`, `textract:TagResource`
- Idempotent

Request (`CreateAdapterVersionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AdapterId` | string | yes | length 12..1011 | A string containing a unique ID for the adapter that will receive a new version. |
| `ClientRequestToken` | string | no | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | Idempotent token is used to recognize the request. If the same token is used with multiple CreateAdapterVersion requests, the same session is returned. This token is employed to avoid unintentionally creating the same session multiple times. |
| `DatasetConfig` | [AdapterVersionDatasetConfig](shapes-1.md#adapterversiondatasetconfig) | yes |  | Specifies a dataset used to train a new adapter version. Takes a ManifestS3Object as the value. |
| `KMSKeyId` | string | no | length 1..2048; pattern `^[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,2048}$` | The identifier for your AWS Key Management Service key (AWS KMS key). Used to encrypt your documents. |
| `OutputConfig` | [OutputConfig](shapes-1.md#outputconfig) | yes |  |  |
| `Tags` | map<string, string> | no | length 0..200 | A set of tags (key-value pairs) that you want to attach to the adapter version. |

Response (`CreateAdapterVersionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AdapterId` | string | length 12..1011 | A string containing the unique ID for the adapter that has received a new version. |
| `AdapterVersion` | string | length 1..128 | A string describing the new version of the adapter. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidKMSKeyException`](shapes-1.md#invalidkmskeyexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidS3ObjectException`](shapes-1.md#invalids3objectexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateBlueprint`

- Creates a blueprint that defines the schema Amazon Textract uses to extract structured data from a document during a document insights job. A blueprint describes the fields to extract and how to normalize them.
- HTTP: `POST /` with `X-Amz-Target: Textract.CreateBlueprint`
- CLI: `aws textract create-blueprint`
- boto3: `create_blueprint` (client `textract`)
- IAM actions: `textract:CreateBlueprint`, `textract:TagResource`
- Idempotent

Request (`CreateBlueprintRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientRequestToken` | string | no | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If you use the same token for a request that matches a previous request, the service ignores the request, but does not return an error. |
| `BlueprintName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9-_]+$` | A unique name for the blueprint. |
| `Schema` | string | yes | length 1..100000; pattern `` ^[a-zA-Z0-9\s!"\#\$%'&\(\)\*\+\,\-\./:;=\?@\[\\\]\^_`\{\\|\}~><À-ÖØ-Üßà-öø-üẞ¿¡Œ-œ°£¥₹€§©ª®™¹±-µ✓⑆-⑉฿₽₱₦₣₩₫₺\u4E00-\u9FFF\u3040-\u309F\u30A0-\u30FF\uAC00-\uD7AF\u3400-\u4DBF]+$ `` | The schema of the blueprint, which defines the fields to extract and their expected structure. |
| `EncryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | no |  | The AWS KMS encryption configuration used to encrypt the blueprint at rest. |
| `Tags` | map<string, string> | no | length 0..200 | A set of tags (key-value pairs) to assign to the blueprint. |

Response (`CreateBlueprintResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `BlueprintArn` | string | length 1..128; pattern `^arn:aws(\|-cn\|-iso\|-iso-[a-z]\|-us-gov):textract:[a-zA-Z0-9-]*:(aws\|[0-9]{12}):blueprint/(public-[a-zA-Z0-9-_]{1,30}\|[a-zA-Z0-9-]{12,36})$` | The Amazon Resource Name (ARN) of the blueprint that was created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateBlueprintVersion`

- Creates a new, immutable version of an existing blueprint so that projects can pin to a specific version.
- HTTP: `POST /` with `X-Amz-Target: Textract.CreateBlueprintVersion`
- CLI: `aws textract create-blueprint-version`
- boto3: `create_blueprint_version` (client `textract`)
- IAM actions: `textract:CreateBlueprintVersion`
- Idempotent

Request (`CreateBlueprintVersionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BlueprintArn` | string | yes | length 1..128; pattern `^arn:aws(\|-cn\|-iso\|-iso-[a-z]\|-us-gov):textract:[a-zA-Z0-9-]*:(aws\|[0-9]{12}):blueprint/(public-[a-zA-Z0-9-_]{1,30}\|[a-zA-Z0-9-]{12,36})$` | The Amazon Resource Name (ARN) of the blueprint to create a new version of. |
| `ClientRequestToken` | string | no | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If you use the same token for a request that matches a previous request, the service ignores the request, but does not return an error. |

Response (`CreateBlueprintVersionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `BlueprintArn` | string | length 1..128; pattern `^arn:aws(\|-cn\|-iso\|-iso-[a-z]\|-us-gov):textract:[a-zA-Z0-9-]*:(aws\|[0-9]{12}):blueprint/(public-[a-zA-Z0-9-_]{1,30}\|[a-zA-Z0-9-]{12,36})$` | The Amazon Resource Name (ARN) of the blueprint. |
| `BlueprintVersion` | string | length 1..128; pattern `^[0-9]*$` | The version of the blueprint that was created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateProject`

- Creates a project that groups the configuration used to run document insights jobs.
- HTTP: `POST /` with `X-Amz-Target: Textract.CreateProject`
- CLI: `aws textract create-project`
- boto3: `create_project` (client `textract`)
- IAM actions: `textract:CreateProject`, `textract:TagResource`
- Idempotent

Request (`CreateProjectRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientRequestToken` | string | no | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If you use the same token for a request that matches a previous request, the service ignores the request, but does not return an error. |
| `ProjectName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9-_]+$` | A unique name for the project. |
| `ProjectDescription` | string | no | length 0..300; pattern `` ^[a-zA-Z0-9\s!"\#\$%'&\(\)\*\+\,\-\./:;=\?@\[\\\]\^_`\{\\|\}~><À-ÖØ-Üßà-öø-üẞ¿¡Œ-œ°£¥₹€§©ª®™¹±-µ✓⑆-⑉฿₽₱₦₣₩₫₺]*$ `` | A description of the project. |
| `ExtractionConfiguration` | [ExtractionConfiguration](shapes-1.md#extractionconfiguration) | yes |  | The configuration that controls how Amazon Textract extracts content from the document, including bounding boxes, granularity, and output format. |
| `GenerativeConfiguration` | [GenerativeConfiguration](shapes-1.md#generativeconfiguration) | no |  | The configuration that controls generative capabilities such as summarization and figure captioning. |
| `CustomConfiguration` | [CustomConfiguration](shapes-1.md#customconfiguration) | no |  | The configuration that associates blueprints with the project for custom output extraction. |
| `SplitterConfiguration` | [SplitterConfiguration](shapes-1.md#splitterconfiguration) | no |  | The configuration that controls whether multi-document packets are split into individual documents. |
| `SensitiveDataConfiguration` | [SensitiveDataConfiguration](shapes-1.md#sensitivedataconfiguration) | no |  | The configuration that controls detection and redaction of sensitive data, such as personally identifiable information (PII). |
| `EncryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | no |  | The AWS KMS encryption configuration used to encrypt the project at rest. If you don't specify a value, Amazon Textract encrypts the project using an AWS owned key. |
| `Tags` | map<string, string> | no | length 0..200 | A set of tags (key-value pairs) to assign to the project. |

Response (`CreateProjectResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProjectArn` | string | length 1..128; pattern `^arn:aws(\|-cn\|-iso\|-iso-[a-z]\|-us-gov):textract:[a-zA-Z0-9-]*:(aws\|[0-9]{12}):project/[a-zA-Z0-9-]{12,36}$` | The Amazon Resource Name (ARN) of the project that was created. |
| `Status` | [ProjectStatus](shapes-1.md#projectstatus) |  | The status of the project, indicating whether creation completed successfully or failed. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteAdapter`

- Deletes an Amazon Textract adapter. Takes an AdapterId and deletes the adapter specified by the ID.
- HTTP: `POST /` with `X-Amz-Target: Textract.DeleteAdapter`
- CLI: `aws textract delete-adapter`
- boto3: `delete_adapter` (client `textract`)
- IAM actions: `textract:DeleteAdapter`
- Idempotent

Request (`DeleteAdapterRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AdapterId` | string | yes | length 12..1011 | A string containing a unique ID for the adapter to be deleted. |

Response (`DeleteAdapterResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteAdapterVersion`

- Deletes an Amazon Textract adapter version. Requires that you specify both an AdapterId and a AdapterVersion. Deletes the adapter version specified by the AdapterId and the AdapterVersion.
- HTTP: `POST /` with `X-Amz-Target: Textract.DeleteAdapterVersion`
- CLI: `aws textract delete-adapter-version`
- boto3: `delete_adapter_version` (client `textract`)
- IAM actions: `textract:DeleteAdapterVersion`
- Idempotent

Request (`DeleteAdapterVersionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AdapterId` | string | yes | length 12..1011 | A string containing a unique ID for the adapter version that will be deleted. |
| `AdapterVersion` | string | yes | length 1..128 | Specifies the adapter version to be deleted. |

Response (`DeleteAdapterVersionResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteBlueprint`

- Deletes a blueprint, or a specific version of a blueprint.
- HTTP: `POST /` with `X-Amz-Target: Textract.DeleteBlueprint`
- CLI: `aws textract delete-blueprint`
- boto3: `delete_blueprint` (client `textract`)
- IAM actions: `textract:DeleteBlueprint`
- Idempotent

Request (`DeleteBlueprintRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BlueprintArn` | string | yes | length 1..128; pattern `^arn:aws(\|-cn\|-iso\|-iso-[a-z]\|-us-gov):textract:[a-zA-Z0-9-]*:(aws\|[0-9]{12}):blueprint/(public-[a-zA-Z0-9-_]{1,30}\|[a-zA-Z0-9-]{12,36})$` | The Amazon Resource Name (ARN) of the blueprint to delete. |
| `BlueprintVersion` | string | no | length 1..128; pattern `^[0-9]*$` | The version of the blueprint to delete. If omitted, the entire blueprint and all of its versions are deleted. |

Response (`DeleteBlueprintResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteProject`

- Deletes a project.
- HTTP: `POST /` with `X-Amz-Target: Textract.DeleteProject`
- CLI: `aws textract delete-project`
- boto3: `delete_project` (client `textract`)
- IAM actions: `textract:DeleteProject`
- Idempotent

Request (`DeleteProjectRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProjectArn` | string | yes | length 1..128; pattern `^arn:aws(\|-cn\|-iso\|-iso-[a-z]\|-us-gov):textract:[a-zA-Z0-9-]*:(aws\|[0-9]{12}):project/[a-zA-Z0-9-]{12,36}$` | The Amazon Resource Name (ARN) of the project to delete. |

Response (`DeleteProjectResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DetectDocumentText`

- Detects text in the input document. Amazon Textract can detect lines of text and the words that make up a line of text. The input document must be in one of the following image formats: JPEG, PNG, PDF, or TIFF. `DetectDocumentText` returns the detected text in an array of Block objects.<br>Each document page has as an associated `Block` of type PAGE. Each PAGE `Block` object is the parent of LINE `Block` objects that represent the lines of detected text on a page. A LINE `Block` object is a parent for each word that makes up the line. Words are represented by `Block` objects of type WORD.<br>`DetectDocumentText` is a synchronous operation. To analyze documents asynchronously, use StartDocumentTextDetection.<br>For more information, see [Document Text Detection](https://docs.aws.amazon.com/textract/latest/dg/how-it-works-detecting.html).
- HTTP: `POST /` with `X-Amz-Target: Textract.DetectDocumentText`
- CLI: `aws textract detect-document-text`
- boto3: `detect_document_text` (client `textract`)
- IAM actions: `textract:DetectDocumentText`

Request (`DetectDocumentTextRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Document` | [Document](shapes-1.md#document) | yes |  | The input document as base64-encoded bytes or an Amazon S3 object. If you use the AWS CLI to call Amazon Textract operations, you can't pass image bytes. The document must be an image in JPEG or PNG format.<br>If you're using an AWS SDK to call Amazon Textract, you might not need to base64-encode image bytes that are passed using the `Bytes` field. |

Response (`DetectDocumentTextResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DocumentMetadata` | [DocumentMetadata](shapes-1.md#documentmetadata) |  | Metadata about the document. It contains the number of pages that are detected in the document. |
| `Blocks` | list<[Block](shapes-1.md#block)> |  | An array of `Block` objects that contain the text that's detected in the document. |
| `DetectDocumentTextModelVersion` | string |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadDocumentException`](shapes-1.md#baddocumentexception), [`DocumentTooLargeException`](shapes-1.md#documenttoolargeexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidS3ObjectException`](shapes-1.md#invalids3objectexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnsupportedDocumentException`](shapes-1.md#unsupporteddocumentexception)

### `GetAdapter`

- Gets configuration information for an adapter specified by an AdapterId, returning information on AdapterName, Description, CreationTime, AutoUpdate status, and FeatureTypes.
- HTTP: `POST /` with `X-Amz-Target: Textract.GetAdapter`
- CLI: `aws textract get-adapter`
- boto3: `get_adapter` (client `textract`)
- IAM actions: `textract:GetAdapter`

Request (`GetAdapterRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AdapterId` | string | yes | length 12..1011 | A string containing a unique ID for the adapter. |

Response (`GetAdapterResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AdapterId` | string | length 12..1011 | A string identifying the adapter that information has been retrieved for. |
| `AdapterName` | string | length 1..128; pattern `^[a-zA-Z0-9-_]+$` | The name of the requested adapter. |
| `CreationTime` | timestamp |  | The date and time the requested adapter was created at. |
| `Description` | string | length 1..256; pattern `` ^[a-zA-Z0-9\s!"\#\$%'&\(\)\*\+\,\-\./:;=\?@\[\\\]\^_`\{\\|\}~><]+$ `` | The description for the requested adapter. |
| `FeatureTypes` | list<[FeatureType](shapes-1.md#featuretype)> |  | List of the targeted feature types for the requested adapter. |
| `AutoUpdate` | [AutoUpdate](shapes-1.md#autoupdate) |  | Binary value indicating if the adapter is being automatically updated or not. |
| `Tags` | map<string, string> | length 0..200 | A set of tags (key-value pairs) associated with the adapter that has been retrieved. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetAdapterVersion`

- Gets configuration information for the specified adapter version, including: AdapterId, AdapterVersion, FeatureTypes, Status, StatusMessage, DatasetConfig, KMSKeyId, OutputConfig, Tags and EvaluationMetrics.
- HTTP: `POST /` with `X-Amz-Target: Textract.GetAdapterVersion`
- CLI: `aws textract get-adapter-version`
- boto3: `get_adapter_version` (client `textract`)
- IAM actions: `textract:GetAdapterVersion`

Request (`GetAdapterVersionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AdapterId` | string | yes | length 12..1011 | A string specifying a unique ID for the adapter version you want to retrieve information for. |
| `AdapterVersion` | string | yes | length 1..128 | A string specifying the adapter version you want to retrieve information for. |

Response (`GetAdapterVersionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AdapterId` | string | length 12..1011 | A string containing a unique ID for the adapter version being retrieved. |
| `AdapterVersion` | string | length 1..128 | A string containing the adapter version that has been retrieved. |
| `CreationTime` | timestamp |  | The time that the adapter version was created. |
| `FeatureTypes` | list<[FeatureType](shapes-1.md#featuretype)> |  | List of the targeted feature types for the requested adapter version. |
| `Status` | [AdapterVersionStatus](shapes-1.md#adapterversionstatus) |  | The status of the adapter version that has been requested. |
| `StatusMessage` | string | length 1..256; pattern `` ^[a-zA-Z0-9\s!"\#\$%'&\(\)\*\+\,\-\./:;=\?@\[\\\]\^_`\{\\|\}~><]+$ `` | A message that describes the status of the requested adapter version. |
| `DatasetConfig` | [AdapterVersionDatasetConfig](shapes-1.md#adapterversiondatasetconfig) |  | Specifies a dataset used to train a new adapter version. Takes a ManifestS3Objec as the value. |
| `KMSKeyId` | string | length 1..2048; pattern `^[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,2048}$` | The identifier for your AWS Key Management Service key (AWS KMS key). Used to encrypt your documents. |
| `OutputConfig` | [OutputConfig](shapes-1.md#outputconfig) |  |  |
| `EvaluationMetrics` | list<[AdapterVersionEvaluationMetric](shapes-1.md#adapterversionevaluationmetric)> |  | The evaluation metrics (F1 score, Precision, and Recall) for the requested version, grouped by baseline metrics and adapter version. |
| `Tags` | map<string, string> | length 0..200 | A set of tags (key-value pairs) that are associated with the adapter version. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetBlueprint`

- Gets the details of a blueprint, including its schema, encryption settings, and timestamps.
- HTTP: `POST /` with `X-Amz-Target: Textract.GetBlueprint`
- CLI: `aws textract get-blueprint`
- boto3: `get_blueprint` (client `textract`)
- IAM actions: `textract:GetBlueprint`

Request (`GetBlueprintRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BlueprintArn` | string | yes | length 1..128; pattern `^arn:aws(\|-cn\|-iso\|-iso-[a-z]\|-us-gov):textract:[a-zA-Z0-9-]*:(aws\|[0-9]{12}):blueprint/(public-[a-zA-Z0-9-_]{1,30}\|[a-zA-Z0-9-]{12,36})$` | The Amazon Resource Name (ARN) of the blueprint to retrieve. |
| `BlueprintVersion` | string | no | length 1..128; pattern `^[0-9]*$` | The version of the blueprint to retrieve. If omitted, the latest version is returned. |

Response (`GetBlueprintResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `BlueprintArn` | string | length 1..128; pattern `^arn:aws(\|-cn\|-iso\|-iso-[a-z]\|-us-gov):textract:[a-zA-Z0-9-]*:(aws\|[0-9]{12}):blueprint/(public-[a-zA-Z0-9-_]{1,30}\|[a-zA-Z0-9-]{12,36})$` | The Amazon Resource Name (ARN) of the blueprint. |
| `BlueprintName` | string | length 1..128; pattern `^[a-zA-Z0-9-_]+$` | The name of the blueprint. |
| `BlueprintVersion` | string | length 1..128; pattern `^[0-9]*$` | The version of the blueprint. |
| `Schema` | string | length 1..100000; pattern `` ^[a-zA-Z0-9\s!"\#\$%'&\(\)\*\+\,\-\./:;=\?@\[\\\]\^_`\{\\|\}~><À-ÖØ-Üßà-öø-üẞ¿¡Œ-œ°£¥₹€§©ª®™¹±-µ✓⑆-⑉฿₽₱₦₣₩₫₺\u4E00-\u9FFF\u3040-\u309F\u30A0-\u30FF\uAC00-\uD7AF\u3400-\u4DBF]+$ `` | The schema of the blueprint, which defines the fields to extract and their expected structure. |
| `KmsKeyId` | string | length 1..2048; pattern `^[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,2048}$` | The identifier of the AWS KMS key used to encrypt the blueprint. |
| `KmsEncryptionContext` | map<string, string> | length 0..10 | The AWS KMS encryption context used when encrypting the blueprint. |
| `CreationTime` | timestamp |  | The date and time that the blueprint was created. |
| `LastModifiedTime` | timestamp |  | The date and time that the blueprint was last modified. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetDocumentAnalysis`

- Gets the results for an Amazon Textract asynchronous operation that analyzes text in a document.<br>You start asynchronous text analysis by calling StartDocumentAnalysis, which returns a job identifier (`JobId`). When the text analysis operation finishes, Amazon Textract publishes a completion status to the Amazon Simple Notification Service (Amazon SNS) topic that's registered in the initial call to `StartDocumentAnalysis`. To get the results of the text-detection operation, first check that the status value published to the Amazon SNS topic is `SUCCEEDED`. If so, call `GetDocumentAnalysis`, and pass the job identifier (`JobId`) from the initial call to `StartDocumentAnalysis`.<br>`GetDocumentAnalysis` returns an array of Block objects. The following types of information are returned:<br>- Form data (key-value pairs). The related information is returned in two Block objects, each of type `KEY_VALUE_SET`: a KEY `Block` object and a VALUE `Block` object. For example, Name: Ana Silva Carolina contains a key and value. Name: is the key. Ana Silva Carolina is the value.<br>- Table and table cell data. A TABLE `Block` object contains information about a detected table. A CELL `Block` object is returned for each cell in a table.<br>- Lines and words of text. A LINE `Block` object contains one or more WORD `Block` objects. All lines and words that are detected in the document are returned (including text that doesn't have a relationship with the value of the `StartDocumentAnalysis` `FeatureTypes` input parameter).<br>- Query. A QUERY Block object contains the query text, alias and link to the associated Query results block object.<br>- Query Results. A QUERY_RESULT Block object contains the answer to the query and an ID that connects it to the query asked. This Block also contains a confidence score.<br>Note:<br>While processing a document with queries, look out for `INVALID_REQUEST_PARAMETERS` output. This indicates that either the per page query limit has been exceeded or that the operation is trying to query a page in the document which doesn’t exist.<br>Selection elements such as check boxes and option buttons (radio buttons) can be detected in form data and in tables. A SELECTION_ELEMENT `Block` object contains information about a selection element, including the selection status.<br>Use the `MaxResults` parameter to limit the number of blocks that are returned. If there are more results than specified in `MaxResults`, the value of `NextToken` in the operation response contains a pagination token for getting the next set of results. To get the next page of results, call `GetDocumentAnalysis`, and populate the `NextToken` request parameter with the token value that's returned from the previous call to `GetDocumentAnalysis`.<br>For more information, see [Document Text Analysis](https://docs.aws.amazon.com/textract/latest/dg/how-it-works-analyzing.html).
- HTTP: `POST /` with `X-Amz-Target: Textract.GetDocumentAnalysis`
- CLI: `aws textract get-document-analysis`
- boto3: `get_document_analysis` (client `textract`)
- IAM actions: `textract:GetDocumentAnalysis`

Request (`GetDocumentAnalysisRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | A unique identifier for the text-detection job. The `JobId` is returned from `StartDocumentAnalysis`. A `JobId` value is only valid for 7 days. |
| `MaxResults` | integer | no | range 1.. | The maximum number of results to return per paginated call. The largest value that you can specify is 1,000. If you specify a value greater than 1,000, a maximum of 1,000 results is returned. The default value is 1,000. |
| `NextToken` | string | no | length 1..1024; pattern `\S` | If the previous response was incomplete (because there are more blocks to retrieve), Amazon Textract returns a pagination token in the response. You can use this pagination token to retrieve the next set of blocks. |

Response (`GetDocumentAnalysisResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DocumentMetadata` | [DocumentMetadata](shapes-1.md#documentmetadata) |  | Information about a document that Amazon Textract processed. `DocumentMetadata` is returned in every page of paginated responses from an Amazon Textract video operation. |
| `JobStatus` | [JobStatus](shapes-1.md#jobstatus) |  | The current status of the text detection job. |
| `NextToken` | string | length 1..1024; pattern `\S` | If the response is truncated, Amazon Textract returns this token. You can use this token in the subsequent request to retrieve the next set of text detection results. |
| `Blocks` | list<[Block](shapes-1.md#block)> |  | The results of the text-analysis operation. |
| `Warnings` | list<[Warning](shapes-1.md#warning)> |  | A list of warnings that occurred during the document-analysis operation. |
| `StatusMessage` | string |  | Returns if the detection job could not be completed. Contains explanation for what error occured. |
| `AnalyzeDocumentModelVersion` | string |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidJobIdException`](shapes-1.md#invalidjobidexception), [`InvalidKMSKeyException`](shapes-1.md#invalidkmskeyexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidS3ObjectException`](shapes-1.md#invalids3objectexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `GetDocumentInsights`

- Gets the status and results of a document insights job that was started by StartDocumentInsights.
- HTTP: `POST /` with `X-Amz-Target: Textract.GetDocumentInsights`
- CLI: `aws textract get-document-insights`
- boto3: `get_document_insights` (client `textract`)
- IAM actions: `textract:GetDocumentInsights`

Request (`GetDocumentInsightsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobArn` | string | yes | length 1..128; pattern `^arn:aws(\|-cn\|-iso\|-iso-[a-z]\|-us-gov):textract:[a-zA-Z0-9-]*:[0-9]{12}:job/[a-zA-Z0-9-_]+$` | The Amazon Resource Name (ARN) of the document insights job to retrieve. |

Response (`GetDocumentInsightsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Status` | [JobStatus](shapes-1.md#jobstatus) |  | The current status of the document insights job, indicating whether it is still running, has completed, or has failed. When the job has failed, inspect `ErrorType` and `ErrorMessage` for details. |
| `OutputConfiguration` | [OutputConfiguration](shapes-1.md#outputconfiguration) |  | The Amazon S3 location where the analysis results are written. |
| `ErrorType` | string |  | The type of error that caused the job to fail. Present only when the job status is a failure state. |
| `ErrorMessage` | string |  | A human-readable description of the error that caused the job to fail. Present only when the job status is a failure state. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidJobIdException`](shapes-1.md#invalidjobidexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetDocumentTextDetection`

- Gets the results for an Amazon Textract asynchronous operation that detects text in a document. Amazon Textract can detect lines of text and the words that make up a line of text.<br>You start asynchronous text detection by calling StartDocumentTextDetection, which returns a job identifier (`JobId`). When the text detection operation finishes, Amazon Textract publishes a completion status to the Amazon Simple Notification Service (Amazon SNS) topic that's registered in the initial call to `StartDocumentTextDetection`. To get the results of the text-detection operation, first check that the status value published to the Amazon SNS topic is `SUCCEEDED`. If so, call `GetDocumentTextDetection`, and pass the job identifier (`JobId`) from the initial call to `StartDocumentTextDetection`.<br>`GetDocumentTextDetection` returns an array of Block objects.<br>Each document page has as an associated `Block` of type PAGE. Each PAGE `Block` object is the parent of LINE `Block` objects that represent the lines of detected text on a page. A LINE `Block` object is a parent for each word that makes up the line. Words are represented by `Block` objects of type WORD.<br>Use the MaxResults parameter to limit the number of blocks that are returned. If there are more results than specified in `MaxResults`, the value of `NextToken` in the operation response contains a pagination token for getting the next set of results. To get the next page of results, call `GetDocumentTextDetection`, and populate the `NextToken` request parameter with the token value that's returned from the previous call to `GetDocumentTextDetection`.<br>For more information, see [Document Text Detection](https://docs.aws.amazon.com/textract/latest/dg/how-it-works-detecting.html).
- HTTP: `POST /` with `X-Amz-Target: Textract.GetDocumentTextDetection`
- CLI: `aws textract get-document-text-detection`
- boto3: `get_document_text_detection` (client `textract`)
- IAM actions: `textract:GetDocumentTextDetection`

Request (`GetDocumentTextDetectionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | A unique identifier for the text detection job. The `JobId` is returned from `StartDocumentTextDetection`. A `JobId` value is only valid for 7 days. |
| `MaxResults` | integer | no | range 1.. | The maximum number of results to return per paginated call. The largest value you can specify is 1,000. If you specify a value greater than 1,000, a maximum of 1,000 results is returned. The default value is 1,000. |
| `NextToken` | string | no | length 1..1024; pattern `\S` | If the previous response was incomplete (because there are more blocks to retrieve), Amazon Textract returns a pagination token in the response. You can use this pagination token to retrieve the next set of blocks. |

Response (`GetDocumentTextDetectionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DocumentMetadata` | [DocumentMetadata](shapes-1.md#documentmetadata) |  | Information about a document that Amazon Textract processed. `DocumentMetadata` is returned in every page of paginated responses from an Amazon Textract video operation. |
| `JobStatus` | [JobStatus](shapes-1.md#jobstatus) |  | The current status of the text detection job. |
| `NextToken` | string | length 1..1024; pattern `\S` | If the response is truncated, Amazon Textract returns this token. You can use this token in the subsequent request to retrieve the next set of text-detection results. |
| `Blocks` | list<[Block](shapes-1.md#block)> |  | The results of the text-detection operation. |
| `Warnings` | list<[Warning](shapes-1.md#warning)> |  | A list of warnings that occurred during the text-detection operation for the document. |
| `StatusMessage` | string |  | Returns if the detection job could not be completed. Contains explanation for what error occured. |
| `DetectDocumentTextModelVersion` | string |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidJobIdException`](shapes-1.md#invalidjobidexception), [`InvalidKMSKeyException`](shapes-1.md#invalidkmskeyexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidS3ObjectException`](shapes-1.md#invalids3objectexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `GetExpenseAnalysis`

- Gets the results for an Amazon Textract asynchronous operation that analyzes invoices and receipts. Amazon Textract finds contact information, items purchased, and vendor name, from input invoices and receipts.<br>You start asynchronous invoice/receipt analysis by calling StartExpenseAnalysis, which returns a job identifier (`JobId`). Upon completion of the invoice/receipt analysis, Amazon Textract publishes the completion status to the Amazon Simple Notification Service (Amazon SNS) topic. This topic must be registered in the initial call to `StartExpenseAnalysis`. To get the results of the invoice/receipt analysis operation, first ensure that the status value published to the Amazon SNS topic is `SUCCEEDED`. If so, call `GetExpenseAnalysis`, and pass the job identifier (`JobId`) from the initial call to `StartExpenseAnalysis`.<br>Use the MaxResults parameter to limit the number of blocks that are returned. If there are more results than specified in `MaxResults`, the value of `NextToken` in the operation response contains a pagination token for getting the next set of results. To get the next page of results, call `GetExpenseAnalysis`, and populate the `NextToken` request parameter with the token value that's returned from the previous call to `GetExpenseAnalysis`.<br>For more information, see [Analyzing Invoices and Receipts](https://docs.aws.amazon.com/textract/latest/dg/invoices-receipts.html).
- HTTP: `POST /` with `X-Amz-Target: Textract.GetExpenseAnalysis`
- CLI: `aws textract get-expense-analysis`
- boto3: `get_expense_analysis` (client `textract`)
- IAM actions: `textract:GetExpenseAnalysis`

Request (`GetExpenseAnalysisRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | A unique identifier for the text detection job. The `JobId` is returned from `StartExpenseAnalysis`. A `JobId` value is only valid for 7 days. |
| `MaxResults` | integer | no | range 1.. | The maximum number of results to return per paginated call. The largest value you can specify is 20. If you specify a value greater than 20, a maximum of 20 results is returned. The default value is 20. |
| `NextToken` | string | no | length 1..1024; pattern `\S` | If the previous response was incomplete (because there are more blocks to retrieve), Amazon Textract returns a pagination token in the response. You can use this pagination token to retrieve the next set of blocks. |

Response (`GetExpenseAnalysisResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DocumentMetadata` | [DocumentMetadata](shapes-1.md#documentmetadata) |  | Information about a document that Amazon Textract processed. `DocumentMetadata` is returned in every page of paginated responses from an Amazon Textract operation. |
| `JobStatus` | [JobStatus](shapes-1.md#jobstatus) |  | The current status of the text detection job. |
| `NextToken` | string | length 1..1024; pattern `\S` | If the response is truncated, Amazon Textract returns this token. You can use this token in the subsequent request to retrieve the next set of text-detection results. |
| `ExpenseDocuments` | list<[ExpenseDocument](shapes-1.md#expensedocument)> |  | The expenses detected by Amazon Textract. |
| `Warnings` | list<[Warning](shapes-1.md#warning)> |  | A list of warnings that occurred during the text-detection operation for the document. |
| `StatusMessage` | string |  | Returns if the detection job could not be completed. Contains explanation for what error occured. |
| `AnalyzeExpenseModelVersion` | string |  | The current model version of AnalyzeExpense. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidJobIdException`](shapes-1.md#invalidjobidexception), [`InvalidKMSKeyException`](shapes-1.md#invalidkmskeyexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidS3ObjectException`](shapes-1.md#invalids3objectexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `GetLendingAnalysis`

- Gets the results for an Amazon Textract asynchronous operation that analyzes text in a lending document.<br>You start asynchronous text analysis by calling `StartLendingAnalysis`, which returns a job identifier (`JobId`). When the text analysis operation finishes, Amazon Textract publishes a completion status to the Amazon Simple Notification Service (Amazon SNS) topic that's registered in the initial call to `StartLendingAnalysis`.<br>To get the results of the text analysis operation, first check that the status value published to the Amazon SNS topic is SUCCEEDED. If so, call GetLendingAnalysis, and pass the job identifier (`JobId`) from the initial call to `StartLendingAnalysis`.
- HTTP: `POST /` with `X-Amz-Target: Textract.GetLendingAnalysis`
- CLI: `aws textract get-lending-analysis`
- boto3: `get_lending_analysis` (client `textract`)
- IAM actions: `textract:GetLendingAnalysis`

Request (`GetLendingAnalysisRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | A unique identifier for the lending or text-detection job. The `JobId` is returned from `StartLendingAnalysis`. A `JobId` value is only valid for 7 days. |
| `MaxResults` | integer | no | range 1.. | The maximum number of results to return per paginated call. The largest value that you can specify is 30. If you specify a value greater than 30, a maximum of 30 results is returned. The default value is 30. |
| `NextToken` | string | no | length 1..1024; pattern `\S` | If the previous response was incomplete, Amazon Textract returns a pagination token in the response. You can use this pagination token to retrieve the next set of lending results. |

Response (`GetLendingAnalysisResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DocumentMetadata` | [DocumentMetadata](shapes-1.md#documentmetadata) |  |  |
| `JobStatus` | [JobStatus](shapes-1.md#jobstatus) |  | The current status of the lending analysis job. |
| `NextToken` | string | length 1..1024; pattern `\S` | If the response is truncated, Amazon Textract returns this token. You can use this token in the subsequent request to retrieve the next set of lending results. |
| `Results` | list<[LendingResult](shapes-1.md#lendingresult)> |  | Holds the information returned by one of AmazonTextract's document analysis operations for the pinstripe. |
| `Warnings` | list<[Warning](shapes-1.md#warning)> |  | A list of warnings that occurred during the lending analysis operation. |
| `StatusMessage` | string |  | Returns if the lending analysis job could not be completed. Contains explanation for what error occurred. |
| `AnalyzeLendingModelVersion` | string |  | The current model version of the Analyze Lending API. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidJobIdException`](shapes-1.md#invalidjobidexception), [`InvalidKMSKeyException`](shapes-1.md#invalidkmskeyexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidS3ObjectException`](shapes-1.md#invalids3objectexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `GetLendingAnalysisSummary`

- Gets summarized results for the `StartLendingAnalysis` operation, which analyzes text in a lending document. The returned summary consists of information about documents grouped together by a common document type. Information like detected signatures, page numbers, and split documents is returned with respect to the type of grouped document.<br>You start asynchronous text analysis by calling `StartLendingAnalysis`, which returns a job identifier (`JobId`). When the text analysis operation finishes, Amazon Textract publishes a completion status to the Amazon Simple Notification Service (Amazon SNS) topic that's registered in the initial call to `StartLendingAnalysis`.<br>To get the results of the text analysis operation, first check that the status value published to the Amazon SNS topic is SUCCEEDED. If so, call `GetLendingAnalysisSummary`, and pass the job identifier (`JobId`) from the initial call to `StartLendingAnalysis`.
- HTTP: `POST /` with `X-Amz-Target: Textract.GetLendingAnalysisSummary`
- CLI: `aws textract get-lending-analysis-summary`
- boto3: `get_lending_analysis_summary` (client `textract`)
- IAM actions: `textract:GetLendingAnalysisSummary`

Request (`GetLendingAnalysisSummaryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | A unique identifier for the lending or text-detection job. The `JobId` is returned from StartLendingAnalysis. A `JobId` value is only valid for 7 days. |

Response (`GetLendingAnalysisSummaryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DocumentMetadata` | [DocumentMetadata](shapes-1.md#documentmetadata) |  |  |
| `JobStatus` | [JobStatus](shapes-1.md#jobstatus) |  | The current status of the lending analysis job. |
| `Summary` | [LendingSummary](shapes-1.md#lendingsummary) |  | Contains summary information for documents grouped by type. |
| `Warnings` | list<[Warning](shapes-1.md#warning)> |  | A list of warnings that occurred during the lending analysis operation. |
| `StatusMessage` | string |  | Returns if the lending analysis could not be completed. Contains explanation for what error occurred. |
| `AnalyzeLendingModelVersion` | string |  | The current model version of the Analyze Lending API. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidJobIdException`](shapes-1.md#invalidjobidexception), [`InvalidKMSKeyException`](shapes-1.md#invalidkmskeyexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidS3ObjectException`](shapes-1.md#invalids3objectexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `GetProject`

- Gets the details of a project, including its configuration, status, and timestamps.
- HTTP: `POST /` with `X-Amz-Target: Textract.GetProject`
- CLI: `aws textract get-project`
- boto3: `get_project` (client `textract`)
- IAM actions: `textract:GetProject`

Request (`GetProjectRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProjectArn` | string | yes | length 1..128; pattern `^arn:aws(\|-cn\|-iso\|-iso-[a-z]\|-us-gov):textract:[a-zA-Z0-9-]*:(aws\|[0-9]{12}):project/[a-zA-Z0-9-]{12,36}$` | The Amazon Resource Name (ARN) of the project to retrieve. |

Response (`GetProjectResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProjectArn` | string | length 1..128; pattern `^arn:aws(\|-cn\|-iso\|-iso-[a-z]\|-us-gov):textract:[a-zA-Z0-9-]*:(aws\|[0-9]{12}):project/[a-zA-Z0-9-]{12,36}$` | The Amazon Resource Name (ARN) of the project. |
| `ProjectName` | string | length 1..128; pattern `^[a-zA-Z0-9-_]+$` | The name of the project. |
| `ProjectDescription` | string | length 0..300; pattern `` ^[a-zA-Z0-9\s!"\#\$%'&\(\)\*\+\,\-\./:;=\?@\[\\\]\^_`\{\\|\}~><À-ÖØ-Üßà-öø-üẞ¿¡Œ-œ°£¥₹€§©ª®™¹±-µ✓⑆-⑉฿₽₱₦₣₩₫₺]*$ `` | The description of the project. |
| `Status` | [ProjectStatus](shapes-1.md#projectstatus) |  | The status of the project, indicating whether it was created successfully or failed. |
| `ExtractionConfiguration` | [ExtractionConfiguration](shapes-1.md#extractionconfiguration) |  | The configuration that controls how Amazon Textract extracts content from the document, including bounding boxes, granularity, and output format. |
| `GenerativeConfiguration` | [GenerativeConfiguration](shapes-1.md#generativeconfiguration) |  | The configuration that controls generative capabilities such as summarization and figure captioning. |
| `CustomConfiguration` | [CustomConfiguration](shapes-1.md#customconfiguration) |  | The configuration that associates blueprints with the project for custom output extraction. |
| `SplitterConfiguration` | [SplitterConfiguration](shapes-1.md#splitterconfiguration) |  | The configuration that controls whether multi-document packets are split into individual documents. |
| `SensitiveDataConfiguration` | [SensitiveDataConfiguration](shapes-1.md#sensitivedataconfiguration) |  | The configuration that controls detection and redaction of sensitive data, such as personally identifiable information (PII). |
| `EncryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) |  | The AWS KMS encryption configuration used to encrypt the project at rest. |
| `CreationTime` | timestamp |  | The date and time that the project was created. |
| `LastModifiedTime` | timestamp |  | The date and time that the project was last modified. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListAdapterVersions`

- List all version of an adapter that meet the specified filtration criteria.
- HTTP: `POST /` with `X-Amz-Target: Textract.ListAdapterVersions`
- CLI: `aws textract list-adapter-versions`
- boto3: `list_adapter_versions` (client `textract`)
- IAM actions: `textract:ListAdapterVersions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `AdapterVersions`, pageSize `MaxResults`

Request (`ListAdapterVersionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AdapterId` | string | no | length 12..1011 | A string containing a unique ID for the adapter to match for when listing adapter versions. |
| `AfterCreationTime` | timestamp | no |  | Specifies the lower bound for the ListAdapterVersions operation. Ensures ListAdapterVersions returns only adapter versions created after the specified creation time. |
| `BeforeCreationTime` | timestamp | no |  | Specifies the upper bound for the ListAdapterVersions operation. Ensures ListAdapterVersions returns only adapter versions created after the specified creation time. |
| `MaxResults` | integer | no | range 1.. | The maximum number of results to return when listing adapter versions. |
| `NextToken` | string | no | length 1..1024; pattern `\S` | Identifies the next page of results to return when listing adapter versions. |

Response (`ListAdapterVersionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AdapterVersions` | list<[AdapterVersionOverview](shapes-1.md#adapterversionoverview)> |  | Adapter versions that match the filtering criteria specified when calling ListAdapters. |
| `NextToken` | string | length 1..1024; pattern `\S` | Identifies the next page of results to return when listing adapter versions. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListAdapters`

- Lists all adapters that match the specified filtration criteria.
- HTTP: `POST /` with `X-Amz-Target: Textract.ListAdapters`
- CLI: `aws textract list-adapters`
- boto3: `list_adapters` (client `textract`)
- IAM actions: `textract:ListAdapters`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Adapters`, pageSize `MaxResults`

Request (`ListAdaptersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AfterCreationTime` | timestamp | no |  | Specifies the lower bound for the ListAdapters operation. Ensures ListAdapters returns only adapters created after the specified creation time. |
| `BeforeCreationTime` | timestamp | no |  | Specifies the upper bound for the ListAdapters operation. Ensures ListAdapters returns only adapters created before the specified creation time. |
| `MaxResults` | integer | no | range 1.. | The maximum number of results to return when listing adapters. |
| `NextToken` | string | no | length 1..1024; pattern `\S` | Identifies the next page of results to return when listing adapters. |

Response (`ListAdaptersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Adapters` | list<[AdapterOverview](shapes-1.md#adapteroverview)> |  | A list of adapters that matches the filtering criteria specified when calling ListAdapters. |
| `NextToken` | string | length 1..1024; pattern `\S` | Identifies the next page of results to return when listing adapters. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListBlueprints`

- Lists the blueprints that are available to the caller, with optional filtering by project and resource owner. The results are paginated. If the response includes a `NextToken` value, pass it in a subsequent call to retrieve the next page of results.
- HTTP: `POST /` with `X-Amz-Target: Textract.ListBlueprints`
- CLI: `aws textract list-blueprints`
- boto3: `list_blueprints` (client `textract`)
- IAM actions: `textract:ListBlueprints`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Blueprints`, pageSize `MaxResults`

Request (`ListBlueprintsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1.. | The maximum number of blueprints to return in each page of results. If you don't specify a value, the service selects a default page size. Use the `NextToken` value in the response to retrieve any remaining results. |
| `NextToken` | string | no | length 1..2048; pattern `\S` | A pagination token returned from a previous call to `ListBlueprints`. Use it to retrieve the next page of results. |
| `BlueprintArn` | string | no | length 1..128; pattern `^arn:aws(\|-cn\|-iso\|-iso-[a-z]\|-us-gov):textract:[a-zA-Z0-9-]*:(aws\|[0-9]{12}):blueprint/(public-[a-zA-Z0-9-_]{1,30}\|[a-zA-Z0-9-]{12,36})$` | The Amazon Resource Name (ARN) of a blueprint to filter the results by. |
| `ProjectFilter` | [ProjectFilter](shapes-1.md#projectfilter) | no |  | A filter that limits the results to blueprints associated with the specified project. |
| `ResourceOwner` | [ResourceOwner](shapes-1.md#resourceowner) | no |  | A filter that limits the results to blueprints owned by your account or to blueprints provided by Amazon Textract. |

Response (`ListBlueprintsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Blueprints` | list<[BlueprintSummary](shapes-1.md#blueprintsummary)> |  | A list of blueprint summaries that match the request. |
| `NextToken` | string | length 1..2048; pattern `\S` | A pagination token to use in a subsequent call to `ListBlueprints` to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListProjects`

- Lists the projects that are available to the caller, with optional filtering by blueprint. The results are paginated. If the response includes a `NextToken` value, pass it in a subsequent call to retrieve the next page of results.
- HTTP: `POST /` with `X-Amz-Target: Textract.ListProjects`
- CLI: `aws textract list-projects`
- boto3: `list_projects` (client `textract`)
- IAM actions: `textract:ListProjects`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Projects`, pageSize `MaxResults`

Request (`ListProjectsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1.. | The maximum number of projects to return in each page of results. If you don't specify a value, the service selects a default page size. Use the `NextToken` value in the response to retrieve any remaining results. |
| `NextToken` | string | no | length 1..2048; pattern `\S` | A pagination token returned from a previous call to `ListProjects`. Use it to retrieve the next page of results. |
| `BlueprintFilter` | [BlueprintFilter](shapes-1.md#blueprintfilter) | no |  | A filter that limits the results to projects associated with the specified blueprint. |

Response (`ListProjectsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Projects` | list<[ProjectSummary](shapes-1.md#projectsummary)> |  | A list of project summaries that match the request. |
| `NextToken` | string | length 1..2048; pattern `\S` | A pagination token to use in a subsequent call to `ListProjects` to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Lists all tags for an Amazon Textract resource.
- HTTP: `POST /` with `X-Amz-Target: Textract.ListTagsForResource`
- CLI: `aws textract list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `textract`)
- IAM actions: `textract:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..1011 | The Amazon Resource Name (ARN) that specifies the resource to list tags for. |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | map<string, string> | length 0..200 | A set of tags (key-value pairs) that are part of the requested resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartDocumentAnalysis`

- Starts the asynchronous analysis of an input document for relationships between detected items such as key-value pairs, tables, and selection elements.<br>`StartDocumentAnalysis` can analyze text in documents that are in JPEG, PNG, TIFF, and PDF format. The documents are stored in an Amazon S3 bucket. Use DocumentLocation to specify the bucket name and file name of the document.<br>`StartDocumentAnalysis` returns a job identifier (`JobId`) that you use to get the results of the operation. When text analysis is finished, Amazon Textract publishes a completion status to the Amazon Simple Notification Service (Amazon SNS) topic that you specify in `NotificationChannel`. To get the results of the text analysis operation, first check that the status value published to the Amazon SNS topic is `SUCCEEDED`. If so, call GetDocumentAnalysis, and pass the job identifier (`JobId`) from the initial call to `StartDocumentAnalysis`.<br>For more information, see [Document Text Analysis](https://docs.aws.amazon.com/textract/latest/dg/how-it-works-analyzing.html).
- HTTP: `POST /` with `X-Amz-Target: Textract.StartDocumentAnalysis`
- CLI: `aws textract start-document-analysis`
- boto3: `start_document_analysis` (client `textract`)
- IAM actions: `textract:StartDocumentAnalysis`, `iam:PassRole`

Request (`StartDocumentAnalysisRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DocumentLocation` | [DocumentLocation](shapes-1.md#documentlocation) | yes |  | The location of the document to be processed. |
| `FeatureTypes` | list<[FeatureType](shapes-1.md#featuretype)> | yes |  | A list of the types of analysis to perform. Add TABLES to the list to return information about the tables that are detected in the input document. Add FORMS to return detected form data. To perform both types of analysis, add TABLES and FORMS to `FeatureTypes`. All lines and words detected in the document are included in the response (including text that isn't related to the value of `FeatureTypes`). |
| `ClientRequestToken` | string | no | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | The idempotent token that you use to identify the start request. If you use the same token with multiple `StartDocumentAnalysis` requests, the same `JobId` is returned. Use `ClientRequestToken` to prevent the same job from being accidentally started more than once. For more information, see [Calling Amazon Textract Asynchronous Operations](https://docs.aws.amazon.com/textract/latest/dg/api-async.html). |
| `JobTag` | string | no | length 1..64; pattern `^[a-zA-Z0-9_.\-:]+$` | An identifier that you specify that's included in the completion notification published to the Amazon SNS topic. For example, you can use `JobTag` to identify the type of document that the completion notification corresponds to (such as a tax form or a receipt). |
| `NotificationChannel` | [NotificationChannel](shapes-1.md#notificationchannel) | no |  | The Amazon SNS topic ARN that you want Amazon Textract to publish the completion status of the operation to. |
| `OutputConfig` | [OutputConfig](shapes-1.md#outputconfig) | no |  | Sets if the output will go to a customer defined bucket. By default, Amazon Textract will save the results internally to be accessed by the GetDocumentAnalysis operation. |
| `KMSKeyId` | string | no | length 1..2048; pattern `^[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,2048}$` | The KMS key used to encrypt the inference results. This can be in either Key ID or Key Alias format. When a KMS key is provided, the KMS key will be used for server-side encryption of the objects in the customer bucket. When this parameter is not enabled, the result will be encrypted server side,using SSE-S3. |
| `QueriesConfig` | [QueriesConfig](shapes-1.md#queriesconfig) | no |  |  |
| `AdaptersConfig` | [AdaptersConfig](shapes-1.md#adaptersconfig) | no |  | Specifies the adapter to be used when analyzing a document. |

Response (`StartDocumentAnalysisResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobId` | string | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | The identifier for the document text detection job. Use `JobId` to identify the job in a subsequent call to `GetDocumentAnalysis`. A `JobId` value is only valid for 7 days. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadDocumentException`](shapes-1.md#baddocumentexception), [`DocumentTooLargeException`](shapes-1.md#documenttoolargeexception), [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidKMSKeyException`](shapes-1.md#invalidkmskeyexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidS3ObjectException`](shapes-1.md#invalids3objectexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnsupportedDocumentException`](shapes-1.md#unsupporteddocumentexception)

### `StartDocumentInsights`

- Starts an asynchronous job that analyzes a document using the configuration defined by a project or a set of blueprints. Use GetDocumentInsights to retrieve the results of the job.
- HTTP: `POST /` with `X-Amz-Target: Textract.StartDocumentInsights`
- CLI: `aws textract start-document-insights`
- boto3: `start_document_insights` (client `textract`)
- IAM actions: `textract:StartDocumentInsights`, `textract:TagResource`

Request (`StartDocumentInsightsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InputConfiguration` | [InputConfiguration](shapes-1.md#inputconfiguration) | yes |  | The Amazon S3 location of the input document to analyze. |
| `OutputConfiguration` | [OutputConfiguration](shapes-1.md#outputconfiguration) | yes |  | The Amazon S3 location where the analysis results are written. |
| `ProjectArn` | string | no | length 1..128; pattern `^arn:aws(\|-cn\|-iso\|-iso-[a-z]\|-us-gov):textract:[a-zA-Z0-9-]*:(aws\|[0-9]{12}):project/[a-zA-Z0-9-]{12,36}$` | The Amazon Resource Name (ARN) of the project whose configuration is used to analyze the document. |
| `Blueprints` | list<[BlueprintItem](shapes-1.md#blueprintitem)> | no | length 0..1000 | The blueprints used to extract custom structured output from the document. |
| `EncryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | no |  | The AWS KMS encryption configuration used to encrypt the analysis output. If you don't specify a value, Amazon Textract encrypts the output using an AWS owned key. |
| `NotificationConfiguration` | [NotificationConfiguration](shapes-1.md#notificationconfiguration) | no |  | Notification settings for the job. |
| `Tags` | map<string, string> | no | length 0..200 | A set of tags (key-value pairs) to assign to the document insights job. |

Response (`StartDocumentInsightsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobArn` | string | length 1..128; pattern `^arn:aws(\|-cn\|-iso\|-iso-[a-z]\|-us-gov):textract:[a-zA-Z0-9-]*:[0-9]{12}:job/[a-zA-Z0-9-_]+$` | The Amazon Resource Name (ARN) of the document insights job that was started. Use it with GetDocumentInsights to retrieve the results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartDocumentTextDetection`

- Starts the asynchronous detection of text in a document. Amazon Textract can detect lines of text and the words that make up a line of text.<br>`StartDocumentTextDetection` can analyze text in documents that are in JPEG, PNG, TIFF, and PDF format. The documents are stored in an Amazon S3 bucket. Use DocumentLocation to specify the bucket name and file name of the document.<br>`StartDocumentTextDetection` returns a job identifier (`JobId`) that you use to get the results of the operation. When text detection is finished, Amazon Textract publishes a completion status to the Amazon Simple Notification Service (Amazon SNS) topic that you specify in `NotificationChannel`. To get the results of the text detection operation, first check that the status value published to the Amazon SNS topic is `SUCCEEDED`. If so, call GetDocumentTextDetection, and pass the job identifier (`JobId`) from the initial call to `StartDocumentTextDetection`.<br>For more information, see [Document Text Detection](https://docs.aws.amazon.com/textract/latest/dg/how-it-works-detecting.html).
- HTTP: `POST /` with `X-Amz-Target: Textract.StartDocumentTextDetection`
- CLI: `aws textract start-document-text-detection`
- boto3: `start_document_text_detection` (client `textract`)
- IAM actions: `textract:StartDocumentTextDetection`, `iam:PassRole`

Request (`StartDocumentTextDetectionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DocumentLocation` | [DocumentLocation](shapes-1.md#documentlocation) | yes |  | The location of the document to be processed. |
| `ClientRequestToken` | string | no | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | The idempotent token that's used to identify the start request. If you use the same token with multiple `StartDocumentTextDetection` requests, the same `JobId` is returned. Use `ClientRequestToken` to prevent the same job from being accidentally started more than once. For more information, see [Calling Amazon Textract Asynchronous Operations](https://docs.aws.amazon.com/textract/latest/dg/api-async.html). |
| `JobTag` | string | no | length 1..64; pattern `^[a-zA-Z0-9_.\-:]+$` | An identifier that you specify that's included in the completion notification published to the Amazon SNS topic. For example, you can use `JobTag` to identify the type of document that the completion notification corresponds to (such as a tax form or a receipt). |
| `NotificationChannel` | [NotificationChannel](shapes-1.md#notificationchannel) | no |  | The Amazon SNS topic ARN that you want Amazon Textract to publish the completion status of the operation to. |
| `OutputConfig` | [OutputConfig](shapes-1.md#outputconfig) | no |  | Sets if the output will go to a customer defined bucket. By default Amazon Textract will save the results internally to be accessed with the GetDocumentTextDetection operation. |
| `KMSKeyId` | string | no | length 1..2048; pattern `^[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,2048}$` | The KMS key used to encrypt the inference results. This can be in either Key ID or Key Alias format. When a KMS key is provided, the KMS key will be used for server-side encryption of the objects in the customer bucket. When this parameter is not enabled, the result will be encrypted server side,using SSE-S3. |

Response (`StartDocumentTextDetectionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobId` | string | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | The identifier of the text detection job for the document. Use `JobId` to identify the job in a subsequent call to `GetDocumentTextDetection`. A `JobId` value is only valid for 7 days. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadDocumentException`](shapes-1.md#baddocumentexception), [`DocumentTooLargeException`](shapes-1.md#documenttoolargeexception), [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidKMSKeyException`](shapes-1.md#invalidkmskeyexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidS3ObjectException`](shapes-1.md#invalids3objectexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnsupportedDocumentException`](shapes-1.md#unsupporteddocumentexception)

### `StartExpenseAnalysis`

- Starts the asynchronous analysis of invoices or receipts for data like contact information, items purchased, and vendor names.<br>`StartExpenseAnalysis` can analyze text in documents that are in JPEG, PNG, and PDF format. The documents must be stored in an Amazon S3 bucket. Use the DocumentLocation parameter to specify the name of your S3 bucket and the name of the document in that bucket.<br>`StartExpenseAnalysis` returns a job identifier (`JobId`) that you will provide to `GetExpenseAnalysis` to retrieve the results of the operation. When the analysis of the input invoices/receipts is finished, Amazon Textract publishes a completion status to the Amazon Simple Notification Service (Amazon SNS) topic that you provide to the `NotificationChannel`. To obtain the results of the invoice and receipt analysis operation, ensure that the status value published to the Amazon SNS topic is `SUCCEEDED`. If so, call GetExpenseAnalysis, and pass the job identifier (`JobId`) that was returned by your call to `StartExpenseAnalysis`.<br>For more information, see [Analyzing Invoices and Receipts](https://docs.aws.amazon.com/textract/latest/dg/invoice-receipts.html).
- HTTP: `POST /` with `X-Amz-Target: Textract.StartExpenseAnalysis`
- CLI: `aws textract start-expense-analysis`
- boto3: `start_expense_analysis` (client `textract`)
- IAM actions: `textract:StartExpenseAnalysis`, `iam:PassRole`

Request (`StartExpenseAnalysisRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DocumentLocation` | [DocumentLocation](shapes-1.md#documentlocation) | yes |  | The location of the document to be processed. |
| `ClientRequestToken` | string | no | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | The idempotent token that's used to identify the start request. If you use the same token with multiple `StartDocumentTextDetection` requests, the same `JobId` is returned. Use `ClientRequestToken` to prevent the same job from being accidentally started more than once. For more information, see [Calling Amazon Textract Asynchronous Operations](https://docs.aws.amazon.com/textract/latest/dg/api-async.html) |
| `JobTag` | string | no | length 1..64; pattern `^[a-zA-Z0-9_.\-:]+$` | An identifier you specify that's included in the completion notification published to the Amazon SNS topic. For example, you can use `JobTag` to identify the type of document that the completion notification corresponds to (such as a tax form or a receipt). |
| `NotificationChannel` | [NotificationChannel](shapes-1.md#notificationchannel) | no |  | The Amazon SNS topic ARN that you want Amazon Textract to publish the completion status of the operation to. |
| `OutputConfig` | [OutputConfig](shapes-1.md#outputconfig) | no |  | Sets if the output will go to a customer defined bucket. By default, Amazon Textract will save the results internally to be accessed by the `GetExpenseAnalysis` operation. |
| `KMSKeyId` | string | no | length 1..2048; pattern `^[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,2048}$` | The KMS key used to encrypt the inference results. This can be in either Key ID or Key Alias format. When a KMS key is provided, the KMS key will be used for server-side encryption of the objects in the customer bucket. When this parameter is not enabled, the result will be encrypted server side,using SSE-S3. |

Response (`StartExpenseAnalysisResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobId` | string | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | A unique identifier for the text detection job. The `JobId` is returned from `StartExpenseAnalysis`. A `JobId` value is only valid for 7 days. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadDocumentException`](shapes-1.md#baddocumentexception), [`DocumentTooLargeException`](shapes-1.md#documenttoolargeexception), [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidKMSKeyException`](shapes-1.md#invalidkmskeyexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidS3ObjectException`](shapes-1.md#invalids3objectexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnsupportedDocumentException`](shapes-1.md#unsupporteddocumentexception)

### `StartLendingAnalysis`

- Starts the classification and analysis of an input document. `StartLendingAnalysis` initiates the classification and analysis of a packet of lending documents. `StartLendingAnalysis` operates on a document file located in an Amazon S3 bucket.<br>`StartLendingAnalysis` can analyze text in documents that are in one of the following formats: JPEG, PNG, TIFF, PDF. Use `DocumentLocation` to specify the bucket name and the file name of the document.<br>`StartLendingAnalysis` returns a job identifier (`JobId`) that you use to get the results of the operation. When the text analysis is finished, Amazon Textract publishes a completion status to the Amazon Simple Notification Service (Amazon SNS) topic that you specify in `NotificationChannel`. To get the results of the text analysis operation, first check that the status value published to the Amazon SNS topic is SUCCEEDED. If the status is SUCCEEDED you can call either `GetLendingAnalysis` or `GetLendingAnalysisSummary` and provide the `JobId` to obtain the results of the analysis.<br>If using `OutputConfig` to specify an Amazon S3 bucket, the output will be contained within the specified prefix in a directory labeled with the job-id. In the directory there are 3 sub-directories:<br>- detailedResponse (contains the GetLendingAnalysis response)<br>- summaryResponse (for the GetLendingAnalysisSummary response)<br>- splitDocuments (documents split across logical boundaries)
- HTTP: `POST /` with `X-Amz-Target: Textract.StartLendingAnalysis`
- CLI: `aws textract start-lending-analysis`
- boto3: `start_lending_analysis` (client `textract`)
- IAM actions: `textract:StartLendingAnalysis`, `iam:PassRole`

Request (`StartLendingAnalysisRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DocumentLocation` | [DocumentLocation](shapes-1.md#documentlocation) | yes |  |  |
| `ClientRequestToken` | string | no | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | The idempotent token that you use to identify the start request. If you use the same token with multiple `StartLendingAnalysis` requests, the same `JobId` is returned. Use `ClientRequestToken` to prevent the same job from being accidentally started more than once. For more information, see [Calling Amazon Textract Asynchronous Operations](https://docs.aws.amazon.com/textract/latest/dg/api-sync.html). |
| `JobTag` | string | no | length 1..64; pattern `^[a-zA-Z0-9_.\-:]+$` | An identifier that you specify to be included in the completion notification published to the Amazon SNS topic. For example, you can use `JobTag` to identify the type of document that the completion notification corresponds to (such as a tax form or a receipt). |
| `NotificationChannel` | [NotificationChannel](shapes-1.md#notificationchannel) | no |  |  |
| `OutputConfig` | [OutputConfig](shapes-1.md#outputconfig) | no |  |  |
| `KMSKeyId` | string | no | length 1..2048; pattern `^[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,2048}$` | The KMS key used to encrypt the inference results. This can be in either Key ID or Key Alias format. When a KMS key is provided, the KMS key will be used for server-side encryption of the objects in the customer bucket. When this parameter is not enabled, the result will be encrypted server side, using SSE-S3. |

Response (`StartLendingAnalysisResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobId` | string | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | A unique identifier for the lending or text-detection job. The `JobId` is returned from `StartLendingAnalysis`. A `JobId` value is only valid for 7 days. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadDocumentException`](shapes-1.md#baddocumentexception), [`DocumentTooLargeException`](shapes-1.md#documenttoolargeexception), [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidKMSKeyException`](shapes-1.md#invalidkmskeyexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidS3ObjectException`](shapes-1.md#invalids3objectexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnsupportedDocumentException`](shapes-1.md#unsupporteddocumentexception)

### `TagResource`

- Adds one or more tags to the specified resource.
- HTTP: `POST /` with `X-Amz-Target: Textract.TagResource`
- CLI: `aws textract tag-resource`
- boto3: `tag_resource` (client `textract`)
- IAM actions: `textract:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..1011 | The Amazon Resource Name (ARN) that specifies the resource to be tagged. |
| `Tags` | map<string, string> | yes | length 0..200 | A set of tags (key-value pairs) that you want to assign to the resource. |

Response (`TagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Removes any tags with the specified keys from the specified resource.
- HTTP: `POST /` with `X-Amz-Target: Textract.UntagResource`
- CLI: `aws textract untag-resource`
- boto3: `untag_resource` (client `textract`)
- IAM actions: `textract:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..1011 | The Amazon Resource Name (ARN) that specifies the resource to be untagged. |
| `TagKeys` | list<string> | yes | length 0..200 | Specifies the tags to be removed from the resource specified by the ResourceARN. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateAdapter`

- Update the configuration for an adapter. FeatureTypes configurations cannot be updated. At least one new parameter must be specified as an argument.
- HTTP: `POST /` with `X-Amz-Target: Textract.UpdateAdapter`
- CLI: `aws textract update-adapter`
- boto3: `update_adapter` (client `textract`)
- IAM actions: `textract:UpdateAdapter`

Request (`UpdateAdapterRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AdapterId` | string | yes | length 12..1011 | A string containing a unique ID for the adapter that will be updated. |
| `Description` | string | no | length 1..256; pattern `` ^[a-zA-Z0-9\s!"\#\$%'&\(\)\*\+\,\-\./:;=\?@\[\\\]\^_`\{\\|\}~><]+$ `` | The new description to be applied to the adapter. |
| `AdapterName` | string | no | length 1..128; pattern `^[a-zA-Z0-9-_]+$` | The new name to be applied to the adapter. |
| `AutoUpdate` | [AutoUpdate](shapes-1.md#autoupdate) | no |  | The new auto-update status to be applied to the adapter. |

Response (`UpdateAdapterResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AdapterId` | string | length 12..1011 | A string containing a unique ID for the adapter that has been updated. |
| `AdapterName` | string | length 1..128; pattern `^[a-zA-Z0-9-_]+$` | A string containing the name of the adapter that has been updated. |
| `CreationTime` | timestamp |  | An object specifying the creation time of the the adapter that has been updated. |
| `Description` | string | length 1..256; pattern `` ^[a-zA-Z0-9\s!"\#\$%'&\(\)\*\+\,\-\./:;=\?@\[\\\]\^_`\{\\|\}~><]+$ `` | A string containing the description of the adapter that has been updated. |
| `FeatureTypes` | list<[FeatureType](shapes-1.md#featuretype)> |  | List of the targeted feature types for the updated adapter. |
| `AutoUpdate` | [AutoUpdate](shapes-1.md#autoupdate) |  | The auto-update status of the adapter that has been updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateBlueprint`

- Updates an existing blueprint, replacing its schema and, optionally, its encryption configuration.
- HTTP: `POST /` with `X-Amz-Target: Textract.UpdateBlueprint`
- CLI: `aws textract update-blueprint`
- boto3: `update_blueprint` (client `textract`)
- IAM actions: `textract:UpdateBlueprint`
- Idempotent

Request (`UpdateBlueprintRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BlueprintArn` | string | yes | length 1..128; pattern `^arn:aws(\|-cn\|-iso\|-iso-[a-z]\|-us-gov):textract:[a-zA-Z0-9-]*:(aws\|[0-9]{12}):blueprint/(public-[a-zA-Z0-9-_]{1,30}\|[a-zA-Z0-9-]{12,36})$` | The Amazon Resource Name (ARN) of the blueprint to update. |
| `Schema` | string | no | length 1..100000; pattern `` ^[a-zA-Z0-9\s!"\#\$%'&\(\)\*\+\,\-\./:;=\?@\[\\\]\^_`\{\\|\}~><À-ÖØ-Üßà-öø-üẞ¿¡Œ-œ°£¥₹€§©ª®™¹±-µ✓⑆-⑉฿₽₱₦₣₩₫₺\u4E00-\u9FFF\u3040-\u309F\u30A0-\u30FF\uAC00-\uD7AF\u3400-\u4DBF]+$ `` | The updated schema of the blueprint, which defines the fields to extract and their expected structure. |
| `EncryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | no |  | The AWS KMS encryption configuration used to encrypt the blueprint at rest. |

Response (`UpdateBlueprintResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `BlueprintArn` | string | length 1..128; pattern `^arn:aws(\|-cn\|-iso\|-iso-[a-z]\|-us-gov):textract:[a-zA-Z0-9-]*:(aws\|[0-9]{12}):blueprint/(public-[a-zA-Z0-9-_]{1,30}\|[a-zA-Z0-9-]{12,36})$` | The Amazon Resource Name (ARN) of the blueprint that was updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateProject`

- Updates the configuration of an existing project. If you omit a configuration, UpdateProject leaves it unchanged. A configuration that you supply replaces the stored one, so include every setting that you want to keep.
- HTTP: `POST /` with `X-Amz-Target: Textract.UpdateProject`
- CLI: `aws textract update-project`
- boto3: `update_project` (client `textract`)
- IAM actions: `textract:UpdateProject`
- Idempotent

Request (`UpdateProjectRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProjectArn` | string | yes | length 1..128; pattern `^arn:aws(\|-cn\|-iso\|-iso-[a-z]\|-us-gov):textract:[a-zA-Z0-9-]*:(aws\|[0-9]{12}):project/[a-zA-Z0-9-]{12,36}$` | The Amazon Resource Name (ARN) of the project to update. |
| `ProjectDescription` | string | no | length 0..300; pattern `` ^[a-zA-Z0-9\s!"\#\$%'&\(\)\*\+\,\-\./:;=\?@\[\\\]\^_`\{\\|\}~><À-ÖØ-Üßà-öø-üẞ¿¡Œ-œ°£¥₹€§©ª®™¹±-µ✓⑆-⑉฿₽₱₦₣₩₫₺]*$ `` | The updated description of the project. |
| `ExtractionConfiguration` | [ExtractionConfiguration](shapes-1.md#extractionconfiguration) | no |  | The configuration that controls how Amazon Textract extracts content from the document, including bounding boxes, granularity, and output format. Replaces the stored extraction configuration. |
| `GenerativeConfiguration` | [GenerativeConfiguration](shapes-1.md#generativeconfiguration) | no |  | The configuration that controls generative capabilities such as summarization and figure captioning. Replaces the stored generative configuration, so a capability that you omit is turned off. |
| `CustomConfiguration` | [CustomConfiguration](shapes-1.md#customconfiguration) | no |  | The configuration that associates blueprints with the project for custom output extraction. Replaces the stored custom configuration. To disable custom configuration, specify an empty `Blueprints` list. |
| `SplitterConfiguration` | [SplitterConfiguration](shapes-1.md#splitterconfiguration) | no |  | The configuration that controls whether multi-document packets are split into individual documents. Replaces the stored splitter configuration. |
| `SensitiveDataConfiguration` | [SensitiveDataConfiguration](shapes-1.md#sensitivedataconfiguration) | no |  | The configuration that controls detection and redaction of sensitive data, such as personally identifiable information (PII). Replaces the stored sensitive data configuration. To turn off detection, set `DetectionMode` to `DISABLED`. |
| `EncryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | no |  | The AWS KMS encryption configuration used to encrypt the project at rest. |

Response (`UpdateProjectResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProjectArn` | string | length 1..128; pattern `^arn:aws(\|-cn\|-iso\|-iso-[a-z]\|-us-gov):textract:[a-zA-Z0-9-]*:(aws\|[0-9]{12}):project/[a-zA-Z0-9-]{12,36}$` | The Amazon Resource Name (ARN) of the project that was updated. |
| `Status` | [ProjectStatus](shapes-1.md#projectstatus) |  | The status of the project after the update. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerError`](shapes-1.md#internalservererror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ProvisionedThroughputExceededException`](shapes-1.md#provisionedthroughputexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/textract/service/2018-06-27/textract-2018-06-27.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_textract.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/textract/2018-06-27/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/textract/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
