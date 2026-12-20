---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/translate/service/2017-07-01/translate-2017-07-01.json
---

# Amazon Translate operations (translate)

## Signature / Usage

Operations of `translate` (sdkId `Translate`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateParallelData`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: AWSShineFrontendService_20170701.CreateParallelData
```

## Options / Props

### `CreateParallelData`

- Creates a parallel data resource in Amazon Translate by importing an input file from Amazon S3. Parallel data files contain examples that show how you want segments of text to be translated. By adding parallel data, you can influence the style, tone, and word choice in your translation output.
- HTTP: `POST /` with `X-Amz-Target: AWSShineFrontendService_20170701.CreateParallelData`
- CLI: `aws translate create-parallel-data`
- boto3: `create_parallel_data` (client `translate`)
- IAM actions: `translate:CreateParallelData`, `translate:TagResource`

Request (`CreateParallelDataRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..256; pattern `^([A-Za-z0-9-]_?)+$` | A custom name for the parallel data resource in Amazon Translate. You must assign a name that is unique in the account and region. |
| `Description` | string | no | length 0..256; pattern `^[\P{M}\p{M}]{0,256}$` | A custom description for the parallel data resource in Amazon Translate. |
| `ParallelDataConfig` | [ParallelDataConfig](shapes-1.md#paralleldataconfig) | yes |  | Specifies the format and S3 location of the parallel data input file. |
| `EncryptionKey` | [EncryptionKey](shapes-1.md#encryptionkey) | no |  |  |
| `ClientToken` | string | yes | length 1..64; pattern `^[a-zA-Z0-9-]+$` | A unique identifier for the request. This token is automatically generated when you use Amazon Translate through an AWS SDK. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | Tags to be associated with this resource. A tag is a key-value pair that adds metadata to a resource. Each tag key for the resource must be unique. For more information, see [Tagging your resources](https://docs.aws.amazon.com/translate/latest/dg/tagging.html). |

Response (`CreateParallelDataResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Name` | string | length 1..256; pattern `^([A-Za-z0-9-]_?)+$` | The custom name that you assigned to the parallel data resource. |
| `Status` | [ParallelDataStatus](shapes-1.md#paralleldatastatus) |  | The status of the parallel data resource. When the resource is ready for you to use, the status is `ACTIVE`. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception)

### `DeleteParallelData`

- Deletes a parallel data resource in Amazon Translate.
- HTTP: `POST /` with `X-Amz-Target: AWSShineFrontendService_20170701.DeleteParallelData`
- CLI: `aws translate delete-parallel-data`
- boto3: `delete_parallel_data` (client `translate`)
- IAM actions: `translate:DeleteParallelData`

Request (`DeleteParallelDataRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..256; pattern `^([A-Za-z0-9-]_?)+$` | The name of the parallel data resource that is being deleted. |

Response (`DeleteParallelDataResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Name` | string | length 1..256; pattern `^([A-Za-z0-9-]_?)+$` | The name of the parallel data resource that is being deleted. |
| `Status` | [ParallelDataStatus](shapes-1.md#paralleldatastatus) |  | The status of the parallel data deletion. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DeleteTerminology`

- A synchronous action that deletes a custom terminology.
- HTTP: `POST /` with `X-Amz-Target: AWSShineFrontendService_20170701.DeleteTerminology`
- CLI: `aws translate delete-terminology`
- boto3: `delete_terminology` (client `translate`)
- IAM actions: `translate:DeleteTerminology`

Request (`DeleteTerminologyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..256; pattern `^([A-Za-z0-9-]_?)+$` | The name of the custom terminology being deleted. |

Response: none

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DescribeTextTranslationJob`

- Gets the properties associated with an asynchronous batch translation job including name, ID, status, source and target languages, input/output S3 buckets, and so on.
- HTTP: `POST /` with `X-Amz-Target: AWSShineFrontendService_20170701.DescribeTextTranslationJob`
- CLI: `aws translate describe-text-translation-job`
- boto3: `describe_text_translation_job` (client `translate`)
- IAM actions: `translate:DescribeTextTranslationJob`

Request (`DescribeTextTranslationJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | yes | length 1..32; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The identifier that Amazon Translate generated for the job. The StartTextTranslationJob operation returns this identifier in its response. |

Response (`DescribeTextTranslationJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TextTranslationJobProperties` | [TextTranslationJobProperties](shapes-1.md#texttranslationjobproperties) |  | An object that contains the properties associated with an asynchronous batch translation job. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetParallelData`

- Provides information about a parallel data resource.
- HTTP: `POST /` with `X-Amz-Target: AWSShineFrontendService_20170701.GetParallelData`
- CLI: `aws translate get-parallel-data`
- boto3: `get_parallel_data` (client `translate`)
- IAM actions: `translate:GetParallelData`

Request (`GetParallelDataRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..256; pattern `^([A-Za-z0-9-]_?)+$` | The name of the parallel data resource that is being retrieved. |

Response (`GetParallelDataResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ParallelDataProperties` | [ParallelDataProperties](shapes-1.md#paralleldataproperties) |  | The properties of the parallel data resource that is being retrieved. |
| `DataLocation` | [ParallelDataDataLocation](shapes-1.md#paralleldatadatalocation) |  | The Amazon S3 location of the most recent parallel data input file that was successfully imported into Amazon Translate. The location is returned as a presigned URL that has a 30-minute expiration.<br>Important:<br>Amazon Translate doesn't scan all input files for the risk of CSV injection attacks.<br>CSV injection occurs when a .csv or .tsv file is altered so that a record contains malicious code. The record begins with a special character, such as =, +, -, or @. When the file is opened in a spreadsheet program, the program might interpret the record as a formula and run the code within it.<br>Before you download an input file from Amazon S3, ensure that you recognize the file and trust its creator. |
| `AuxiliaryDataLocation` | [ParallelDataDataLocation](shapes-1.md#paralleldatadatalocation) |  | The Amazon S3 location of a file that provides any errors or warnings that were produced by your input file. This file was created when Amazon Translate attempted to create a parallel data resource. The location is returned as a presigned URL to that has a 30-minute expiration. |
| `LatestUpdateAttemptAuxiliaryDataLocation` | [ParallelDataDataLocation](shapes-1.md#paralleldatadatalocation) |  | The Amazon S3 location of a file that provides any errors or warnings that were produced by your input file. This file was created when Amazon Translate attempted to update a parallel data resource. The location is returned as a presigned URL to that has a 30-minute expiration. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetTerminology`

- Retrieves a custom terminology.
- HTTP: `POST /` with `X-Amz-Target: AWSShineFrontendService_20170701.GetTerminology`
- CLI: `aws translate get-terminology`
- boto3: `get_terminology` (client `translate`)
- IAM actions: `translate:GetTerminology`

Request (`GetTerminologyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..256; pattern `^([A-Za-z0-9-]_?)+$` | The name of the custom terminology being retrieved. |
| `TerminologyDataFormat` | [TerminologyDataFormat](shapes-1.md#terminologydataformat) | no |  | The data format of the custom terminology being retrieved.<br>If you don't specify this parameter, Amazon Translate returns a file with the same format as the file that was imported to create the terminology.<br>If you specify this parameter when you retrieve a multi-directional terminology resource, you must specify the same format as the input file that was imported to create it. Otherwise, Amazon Translate throws an error. |

Response (`GetTerminologyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TerminologyProperties` | [TerminologyProperties](shapes-1.md#terminologyproperties) |  | The properties of the custom terminology being retrieved. |
| `TerminologyDataLocation` | [TerminologyDataLocation](shapes-1.md#terminologydatalocation) |  | The Amazon S3 location of the most recent custom terminology input file that was successfully imported into Amazon Translate. The location is returned as a presigned URL that has a 30-minute expiration.<br>Important:<br>Amazon Translate doesn't scan all input files for the risk of CSV injection attacks.<br>CSV injection occurs when a .csv or .tsv file is altered so that a record contains malicious code. The record begins with a special character, such as =, +, -, or @. When the file is opened in a spreadsheet program, the program might interpret the record as a formula and run the code within it.<br>Before you download an input file from Amazon S3, ensure that you recognize the file and trust its creator. |
| `AuxiliaryDataLocation` | [TerminologyDataLocation](shapes-1.md#terminologydatalocation) |  | The Amazon S3 location of a file that provides any errors or warnings that were produced by your input file. This file was created when Amazon Translate attempted to create a terminology resource. The location is returned as a presigned URL to that has a 30-minute expiration. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ImportTerminology`

- Creates or updates a custom terminology, depending on whether one already exists for the given terminology name. Importing a terminology with the same name as an existing one will merge the terminologies based on the chosen merge strategy. The only supported merge strategy is OVERWRITE, where the imported terminology overwrites the existing terminology of the same name.<br>If you import a terminology that overwrites an existing one, the new terminology takes up to 10 minutes to fully propagate. After that, translations have access to the new terminology.
- HTTP: `POST /` with `X-Amz-Target: AWSShineFrontendService_20170701.ImportTerminology`
- CLI: `aws translate import-terminology`
- boto3: `import_terminology` (client `translate`)
- IAM actions: `translate:ImportTerminology`, `translate:TagResource`

Request (`ImportTerminologyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..256; pattern `^([A-Za-z0-9-]_?)+$` | The name of the custom terminology being imported. |
| `MergeStrategy` | [MergeStrategy](shapes-1.md#mergestrategy) | yes |  | The merge strategy of the custom terminology being imported. Currently, only the OVERWRITE merge strategy is supported. In this case, the imported terminology will overwrite an existing terminology of the same name. |
| `Description` | string | no | length 0..256; pattern `^[\P{M}\p{M}]{0,256}$` | The description of the custom terminology being imported. |
| `TerminologyData` | [TerminologyData](shapes-1.md#terminologydata) | yes |  | The terminology data for the custom terminology being imported. |
| `EncryptionKey` | [EncryptionKey](shapes-1.md#encryptionkey) | no |  | The encryption key for the custom terminology being imported. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | Tags to be associated with this resource. A tag is a key-value pair that adds metadata to a resource. Each tag key for the resource must be unique. For more information, see [Tagging your resources](https://docs.aws.amazon.com/translate/latest/dg/tagging.html). |

Response (`ImportTerminologyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TerminologyProperties` | [TerminologyProperties](shapes-1.md#terminologyproperties) |  | The properties of the custom terminology being imported. |
| `AuxiliaryDataLocation` | [TerminologyDataLocation](shapes-1.md#terminologydatalocation) |  | The Amazon S3 location of a file that provides any errors or warnings that were produced by your input file. This file was created when Amazon Translate attempted to create a terminology resource. The location is returned as a presigned URL to that has a 30 minute expiration. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception)

### `ListLanguages`

- Provides a list of languages (RFC-5646 codes and names) that Amazon Translate supports.
- HTTP: `POST /` with `X-Amz-Target: AWSShineFrontendService_20170701.ListLanguages`
- CLI: `aws translate list-languages`
- boto3: `list_languages` (client `translate`)
- IAM actions: `translate:ListLanguages`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListLanguagesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DisplayLanguageCode` | [DisplayLanguageCode](shapes-1.md#displaylanguagecode) | no |  | The language code for the language to use to display the language names in the response. The language code is `en` by default. |
| `NextToken` | string | no | length 0..8192; pattern `^\p{ASCII}{0,8192}$` | Include the NextToken value to fetch the next group of supported languages. |
| `MaxResults` | integer | no | range 1..500 | The maximum number of results to return in each response. |

Response (`ListLanguagesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Languages` | list<[Language](shapes-1.md#language)> |  | The list of supported languages. |
| `DisplayLanguageCode` | [DisplayLanguageCode](shapes-1.md#displaylanguagecode) |  | The language code passed in with the request. |
| `NextToken` | string | length 0..8192; pattern `^\p{ASCII}{0,8192}$` | If the response does not include all remaining results, use the NextToken in the next request to fetch the next group of supported languages. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedDisplayLanguageCodeException`](shapes-1.md#unsupporteddisplaylanguagecodeexception)

### `ListParallelData`

- Provides a list of your parallel data resources in Amazon Translate.
- HTTP: `POST /` with `X-Amz-Target: AWSShineFrontendService_20170701.ListParallelData`
- CLI: `aws translate list-parallel-data`
- boto3: `list_parallel_data` (client `translate`)
- IAM actions: `translate:ListParallelData`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListParallelDataRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 0..8192; pattern `^\p{ASCII}{0,8192}$` | A string that specifies the next page of results to return in a paginated response. |
| `MaxResults` | integer | no | range 1..500 | The maximum number of parallel data resources returned for each request. |

Response (`ListParallelDataResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ParallelDataPropertiesList` | list<[ParallelDataProperties](shapes-1.md#paralleldataproperties)> |  | The properties of the parallel data resources returned by this request. |
| `NextToken` | string | length 0..8192; pattern `^\p{ASCII}{0,8192}$` | The string to use in a subsequent request to get the next page of results in a paginated response. This value is null if there are no additional pages. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ListTagsForResource`

- Lists all tags associated with a given Amazon Translate resource. For more information, see [Tagging your resources](https://docs.aws.amazon.com/translate/latest/dg/tagging.html).
- HTTP: `POST /` with `X-Amz-Target: AWSShineFrontendService_20170701.ListTagsForResource`
- CLI: `aws translate list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `translate`)
- IAM actions: `translate:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..512 | The Amazon Resource Name (ARN) of the given Amazon Translate resource you are querying. |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | list<[Tag](shapes-1.md#tag)> | length 0..200 | Tags associated with the Amazon Translate resource being queried. A tag is a key-value pair that adds as a metadata to a resource used by Amazon Translate. For example, a tag with "Sales" as the key might be added to a resource to indicate its use by the sales department. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListTerminologies`

- Provides a list of custom terminologies associated with your account.
- HTTP: `POST /` with `X-Amz-Target: AWSShineFrontendService_20170701.ListTerminologies`
- CLI: `aws translate list-terminologies`
- boto3: `list_terminologies` (client `translate`)
- IAM actions: `translate:ListTerminologies`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListTerminologiesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 0..8192; pattern `^\p{ASCII}{0,8192}$` | If the result of the request to ListTerminologies was truncated, include the NextToken to fetch the next group of custom terminologies. |
| `MaxResults` | integer | no | range 1..500 | The maximum number of custom terminologies returned per list request. |

Response (`ListTerminologiesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TerminologyPropertiesList` | list<[TerminologyProperties](shapes-1.md#terminologyproperties)> |  | The properties list of the custom terminologies returned on the list request. |
| `NextToken` | string | length 0..8192; pattern `^\p{ASCII}{0,8192}$` | If the response to the ListTerminologies was truncated, the NextToken fetches the next group of custom terminologies. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ListTextTranslationJobs`

- Gets a list of the batch translation jobs that you have submitted.
- HTTP: `POST /` with `X-Amz-Target: AWSShineFrontendService_20170701.ListTextTranslationJobs`
- CLI: `aws translate list-text-translation-jobs`
- boto3: `list_text_translation_jobs` (client `translate`)
- IAM actions: `translate:ListTextTranslationJobs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListTextTranslationJobsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filter` | [TextTranslationJobFilter](shapes-1.md#texttranslationjobfilter) | no |  | The parameters that specify which batch translation jobs to retrieve. Filters include job name, job status, and submission time. You can only set one filter at a time. |
| `NextToken` | string | no | length 0..8192; pattern `^\p{ASCII}{0,8192}$` | The token to request the next page of results. |
| `MaxResults` | integer | no | range 1..500 | The maximum number of results to return in each page. The default value is 100. |

Response (`ListTextTranslationJobsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TextTranslationJobPropertiesList` | list<[TextTranslationJobProperties](shapes-1.md#texttranslationjobproperties)> |  | A list containing the properties of each job that is returned. |
| `NextToken` | string | length 0..8192; pattern `^\p{ASCII}{0,8192}$` | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidFilterException`](shapes-1.md#invalidfilterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `StartTextTranslationJob`

- Starts an asynchronous batch translation job. Use batch translation jobs to translate large volumes of text across multiple documents at once. For batch translation, you can input documents with different source languages (specify `auto` as the source language). You can specify one or more target languages. Batch translation translates each input document into each of the target languages. For more information, see [Asynchronous batch processing](https://docs.aws.amazon.com/translate/latest/dg/async.html).<br>Batch translation jobs can be described with the DescribeTextTranslationJob operation, listed with the ListTextTranslationJobs operation, and stopped with the StopTextTranslationJob operation.
- HTTP: `POST /` with `X-Amz-Target: AWSShineFrontendService_20170701.StartTextTranslationJob`
- CLI: `aws translate start-text-translation-job`
- boto3: `start_text_translation_job` (client `translate`)
- IAM actions: `translate:StartTextTranslationJob`, `iam:PassRole`

Request (`StartTextTranslationJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobName` | string | no | length 1..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The name of the batch translation job to be performed. |
| `InputDataConfig` | [InputDataConfig](shapes-1.md#inputdataconfig) | yes |  | Specifies the format and location of the input documents for the translation job. |
| `OutputDataConfig` | [OutputDataConfig](shapes-1.md#outputdataconfig) | yes |  | Specifies the S3 folder to which your job output will be saved. |
| `DataAccessRoleArn` | string | yes | length 20..2048; pattern `^arn:aws(-[^:]+)?:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of an AWS Identity Access and Management (IAM) role that grants Amazon Translate read access to your input data. For more information, see [Identity and access management](https://docs.aws.amazon.com/translate/latest/dg/identity-and-access-management.html). |
| `SourceLanguageCode` | string | yes | length 2..5 | The language code of the input language. Specify the language if all input documents share the same language. If you don't know the language of the source files, or your input documents contains different source languages, select `auto`. Amazon Translate auto detects the source language for each input document. For a list of supported language codes, see [Supported languages](https://docs.aws.amazon.com/translate/latest/dg/what-is-languages.html). |
| `TargetLanguageCodes` | list<string> | yes | length 1.. | The target languages of the translation job. Enter up to 10 language codes. Each input file is translated into each target language.<br>Each language code is 2 or 5 characters long. For a list of language codes, see [Supported languages](https://docs.aws.amazon.com/translate/latest/dg/what-is-languages.html). |
| `TerminologyNames` | list<string> | no |  | The name of a custom terminology resource to add to the translation job. This resource lists examples source terms and the desired translation for each term.<br>This parameter accepts only one custom terminology resource.<br>If you specify multiple target languages for the job, translate uses the designated terminology for each requested target language that has an entry for the source term in the terminology file.<br>For a list of available custom terminology resources, use the ListTerminologies operation.<br>For more information, see [Custom terminology](https://docs.aws.amazon.com/translate/latest/dg/how-custom-terminology.html). |
| `ParallelDataNames` | list<string> | no |  | The name of a parallel data resource to add to the translation job. This resource consists of examples that show how you want segments of text to be translated. If you specify multiple target languages for the job, the parallel data file must include translations for all the target languages.<br>When you add parallel data to a translation job, you create an Active Custom Translation job.<br>This parameter accepts only one parallel data resource.<br>Note:<br>Active Custom Translation jobs are priced at a higher rate than other jobs that don't use parallel data. For more information, see [Amazon Translate pricing](http://aws.amazon.com/translate/pricing/).<br>For a list of available parallel data resources, use the ListParallelData operation.<br>For more information, see [Customizing your translations with parallel data](https://docs.aws.amazon.com/translate/latest/dg/customizing-translations-parallel-data.html). |
| `ClientToken` | string | yes | length 1..64; pattern `^[a-zA-Z0-9-]+$` | A unique identifier for the request. This token is generated for you when using the Amazon Translate SDK. |
| `Settings` | [TranslationSettings](shapes-1.md#translationsettings) | no |  | Settings to configure your translation output. You can configure the following options:<br>- Brevity: not supported.<br>- Formality: sets the formality level of the output text.<br>- Profanity: masks profane words and phrases in your translation output. |

Response (`StartTextTranslationJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobId` | string | length 1..32; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The identifier generated for the job. To get the status of a job, use this ID with the DescribeTextTranslationJob operation. |
| `JobStatus` | [JobStatus](shapes-1.md#jobstatus) |  | The status of the job. Possible values include:<br>- `SUBMITTED` - The job has been received and is queued for processing.<br>- `IN_PROGRESS` - Amazon Translate is processing the job.<br>- `COMPLETED` - The job was successfully completed and the output is available.<br>- `COMPLETED_WITH_ERROR` - The job was completed with errors. The errors can be analyzed in the job's output.<br>- `FAILED` - The job did not complete. To get details, use the DescribeTextTranslationJob operation.<br>- `STOP_REQUESTED` - The user who started the job has requested that it be stopped.<br>- `STOPPED` - The job has been stopped. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedLanguagePairException`](shapes-1.md#unsupportedlanguagepairexception)

### `StopTextTranslationJob`

- Stops an asynchronous batch translation job that is in progress.<br>If the job's state is `IN_PROGRESS`, the job will be marked for termination and put into the `STOP_REQUESTED` state. If the job completes before it can be stopped, it is put into the `COMPLETED` state. Otherwise, the job is put into the `STOPPED` state.<br>Asynchronous batch translation jobs are started with the StartTextTranslationJob operation. You can use the DescribeTextTranslationJob or ListTextTranslationJobs operations to get a batch translation job's `JobId`.
- HTTP: `POST /` with `X-Amz-Target: AWSShineFrontendService_20170701.StopTextTranslationJob`
- CLI: `aws translate stop-text-translation-job`
- boto3: `stop_text_translation_job` (client `translate`)
- IAM actions: `translate:StopTextTranslationJob`

Request (`StopTextTranslationJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | yes | length 1..32; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The job ID of the job to be stopped. |

Response (`StopTextTranslationJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobId` | string | length 1..32; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The job ID of the stopped batch translation job. |
| `JobStatus` | [JobStatus](shapes-1.md#jobstatus) |  | The status of the designated job. Upon successful completion, the job's status will be `STOPPED`. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `TagResource`

- Associates a specific tag with a resource. A tag is a key-value pair that adds as a metadata to a resource. For more information, see [Tagging your resources](https://docs.aws.amazon.com/translate/latest/dg/tagging.html).
- HTTP: `POST /` with `X-Amz-Target: AWSShineFrontendService_20170701.TagResource`
- CLI: `aws translate tag-resource`
- boto3: `tag_resource` (client `translate`)
- IAM actions: `translate:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..512 | The Amazon Resource Name (ARN) of the given Amazon Translate resource to which you want to associate the tags. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | yes | length 0..200 | Tags being associated with a specific Amazon Translate resource. There can be a maximum of 50 tags (both existing and pending) associated with a specific resource. |

Response (`TagResourceResponse`):

(no members)

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception)

### `TranslateDocument`

- Translates the input document from the source language to the target language. This synchronous operation supports text, HTML, or Word documents as the input document. `TranslateDocument` supports translations from English to any supported language, and from any supported language to English. Therefore, specify either the source language code or the target language code as “en” (English).<br>If you set the `Formality` parameter, the request will fail if the target language does not support formality. For a list of target languages that support formality, see [Setting formality](https://docs.aws.amazon.com/translate/latest/dg/customizing-translations-formality.html).
- HTTP: `POST /` with `X-Amz-Target: AWSShineFrontendService_20170701.TranslateDocument`
- CLI: `aws translate translate-document`
- boto3: `translate_document` (client `translate`)
- IAM actions: `translate:TranslateDocument`

Request (`TranslateDocumentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Document` | [Document](shapes-1.md#document) | yes |  | The content and content type for the document to be translated. The document size must not exceed 100 KB. |
| `TerminologyNames` | list<string> | no |  | The name of a terminology list file to add to the translation job. This file provides source terms and the desired translation for each term. A terminology list can contain a maximum of 256 terms. You can use one custom terminology resource in your translation request.<br>Use the ListTerminologies operation to get the available terminology lists.<br>For more information about custom terminology lists, see [Custom terminology](https://docs.aws.amazon.com/translate/latest/dg/how-custom-terminology.html). |
| `SourceLanguageCode` | string | yes | length 2..5 | The language code for the language of the source text. For a list of supported language codes, see [Supported languages](https://docs.aws.amazon.com/translate/latest/dg/what-is-languages.html).<br>To have Amazon Translate determine the source language of your text, you can specify `auto` in the `SourceLanguageCode` field. If you specify `auto`, Amazon Translate will call [Amazon Comprehend](https://docs.aws.amazon.com/comprehend/latest/dg/comprehend-general.html) to determine the source language.<br>Note:<br>If you specify `auto`, you must send the `TranslateDocument` request in a region that supports Amazon Comprehend. Otherwise, the request returns an error indicating that autodetect is not supported. |
| `TargetLanguageCode` | string | yes | length 2..5 | The language code requested for the translated document. For a list of supported language codes, see [Supported languages](https://docs.aws.amazon.com/translate/latest/dg/what-is-languages.html). |
| `Settings` | [TranslationSettings](shapes-1.md#translationsettings) | no |  | Settings to configure your translation output. You can configure the following options:<br>- Brevity: not supported.<br>- Formality: sets the formality level of the output text.<br>- Profanity: masks profane words and phrases in your translation output. |

Response (`TranslateDocumentResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TranslatedDocument` | [TranslatedDocument](shapes-1.md#translateddocument) |  | The document containing the translated content. The document format matches the source document format. |
| `SourceLanguageCode` | string | length 2..5 | The language code of the source document. |
| `TargetLanguageCode` | string | length 2..5 | The language code of the translated document. |
| `AppliedTerminologies` | list<[AppliedTerminology](shapes-1.md#appliedterminology)> |  | The names of the custom terminologies applied to the input text by Amazon Translate to produce the translated text document. |
| `AppliedSettings` | [TranslationSettings](shapes-1.md#translationsettings) |  |  |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedLanguagePairException`](shapes-1.md#unsupportedlanguagepairexception)

### `TranslateText`

- Translates input text from the source language to the target language. For a list of available languages and language codes, see [Supported languages](https://docs.aws.amazon.com/translate/latest/dg/what-is-languages.html).
- HTTP: `POST /` with `X-Amz-Target: AWSShineFrontendService_20170701.TranslateText`
- CLI: `aws translate translate-text`
- boto3: `translate_text` (client `translate`)
- IAM actions: `translate:TranslateText`

Request (`TranslateTextRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Text` | string | yes | length 1..10000; pattern `^[\P{M}\p{M}]{1,10000}$` | The text to translate. The text string can be a maximum of 10,000 bytes long. Depending on your character set, this may be fewer than 10,000 characters. |
| `TerminologyNames` | list<string> | no |  | The name of a terminology list file to add to the translation job. This file provides source terms and the desired translation for each term. A terminology list can contain a maximum of 256 terms. You can use one custom terminology resource in your translation request.<br>Use the ListTerminologies operation to get the available terminology lists.<br>For more information about custom terminology lists, see [Custom terminology](https://docs.aws.amazon.com/translate/latest/dg/how-custom-terminology.html). |
| `SourceLanguageCode` | string | yes | length 2..5 | The language code for the language of the source text. For a list of language codes, see [Supported languages](https://docs.aws.amazon.com/translate/latest/dg/what-is-languages.html).<br>To have Amazon Translate determine the source language of your text, you can specify `auto` in the `SourceLanguageCode` field. If you specify `auto`, Amazon Translate will call [Amazon Comprehend](https://docs.aws.amazon.com/comprehend/latest/dg/comprehend-general.html) to determine the source language.<br>Note:<br>If you specify `auto`, you must send the `TranslateText` request in a region that supports Amazon Comprehend. Otherwise, the request returns an error indicating that autodetect is not supported. |
| `TargetLanguageCode` | string | yes | length 2..5 | The language code requested for the language of the target text. For a list of language codes, see [Supported languages](https://docs.aws.amazon.com/translate/latest/dg/what-is-languages.html). |
| `Settings` | [TranslationSettings](shapes-1.md#translationsettings) | no |  | Settings to configure your translation output. You can configure the following options:<br>- Brevity: reduces the length of the translated output for most translations.<br>- Formality: sets the formality level of the output text.<br>- Profanity: masks profane words and phrases in your translation output. |

Response (`TranslateTextResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TranslatedText` | string | length 0..20000; pattern `^[\P{M}\p{M}]{0,20000}$` | The translated text. |
| `SourceLanguageCode` | string | length 2..5 | The language code for the language of the source text. |
| `TargetLanguageCode` | string | length 2..5 | The language code for the language of the target text. |
| `AppliedTerminologies` | list<[AppliedTerminology](shapes-1.md#appliedterminology)> |  | The names of the custom terminologies applied to the input text by Amazon Translate for the translated text response. |
| `AppliedSettings` | [TranslationSettings](shapes-1.md#translationsettings) |  | Optional settings that modify the translation output. |

Errors: [`DetectedLanguageLowConfidenceException`](shapes-1.md#detectedlanguagelowconfidenceexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TextSizeLimitExceededException`](shapes-1.md#textsizelimitexceededexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedLanguagePairException`](shapes-1.md#unsupportedlanguagepairexception)

### `UntagResource`

- Removes a specific tag associated with an Amazon Translate resource. For more information, see [Tagging your resources](https://docs.aws.amazon.com/translate/latest/dg/tagging.html).
- HTTP: `POST /` with `X-Amz-Target: AWSShineFrontendService_20170701.UntagResource`
- CLI: `aws translate untag-resource`
- boto3: `untag_resource` (client `translate`)
- IAM actions: `translate:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..512 | The Amazon Resource Name (ARN) of the given Amazon Translate resource from which you want to remove the tags. |
| `TagKeys` | list<string> | yes | length 0..200 | The initial part of a key-value pair that forms a tag being removed from a given resource. Keys must be unique and cannot be duplicated for a particular resource. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UpdateParallelData`

- Updates a previously created parallel data resource by importing a new input file from Amazon S3.
- HTTP: `POST /` with `X-Amz-Target: AWSShineFrontendService_20170701.UpdateParallelData`
- CLI: `aws translate update-parallel-data`
- boto3: `update_parallel_data` (client `translate`)
- IAM actions: `translate:UpdateParallelData`

Request (`UpdateParallelDataRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..256; pattern `^([A-Za-z0-9-]_?)+$` | The name of the parallel data resource being updated. |
| `Description` | string | no | length 0..256; pattern `^[\P{M}\p{M}]{0,256}$` | A custom description for the parallel data resource in Amazon Translate. |
| `ParallelDataConfig` | [ParallelDataConfig](shapes-1.md#paralleldataconfig) | yes |  | Specifies the format and S3 location of the parallel data input file. |
| `ClientToken` | string | yes | length 1..64; pattern `^[a-zA-Z0-9-]+$` | A unique identifier for the request. This token is automatically generated when you use Amazon Translate through an AWS SDK. |

Response (`UpdateParallelDataResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Name` | string | length 1..256; pattern `^([A-Za-z0-9-]_?)+$` | The name of the parallel data resource being updated. |
| `Status` | [ParallelDataStatus](shapes-1.md#paralleldatastatus) |  | The status of the parallel data resource that you are attempting to update. Your update request is accepted only if this status is either `ACTIVE` or `FAILED`. |
| `LatestUpdateAttemptStatus` | [ParallelDataStatus](shapes-1.md#paralleldatastatus) |  | The status of the parallel data update attempt. When the updated parallel data resource is ready for you to use, the status is `ACTIVE`. |
| `LatestUpdateAttemptAt` | timestamp |  | The time that the most recent update was attempted. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/translate/service/2017-07-01/translate-2017-07-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_translate.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/translate/2017-07-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/translate/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
