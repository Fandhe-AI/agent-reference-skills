---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/translate/service/2017-07-01/translate-2017-07-01.json
---

# Amazon Translate data types (translate)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `translate`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/translate/service/2017-07-01/translate-2017-07-01.json#L1166-L1176 (shape `Brevity`, lines 1166-1176 of the model file, verbatim):

```json
    "com.amazonaws.translate#Brevity": {
      "type": "enum",
      "members": {
        "ON": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "ON"
          }
        }
      }
    },
```

## Options / Props

### AppliedTerminology

- Kind: structure
- The custom terminology applied to the input text by Amazon Translate for the translated text response. This is optional in the response and will only be present if you specified terminology input in the request. Currently, only one terminology can be applied per TranslateText request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..256; pattern `^([A-Za-z0-9-]_?)+$` | The name of the custom terminology applied to the input text by Amazon Translate for the translated text response. |
| `Terms` | list<[Term](shapes-1.md#term)> | no |  | The specific terms of the custom terminology applied to the input text by Amazon Translate for the translated text response. A maximum of 250 terms will be returned, and the specific terms applied will be the first 250 terms in the source text. |

### Brevity

- Kind: enum

| Value | Description |
|---|---|
| `ON` |  |

### ConcurrentModificationException

- Kind: structure (error, client, HTTP 409)
- Another modification is being made. That modification must complete before you can make your change.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..10000; pattern `^[\P{M}\p{M}]{0,10000}$` |  |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- There was a conflict processing the request. Try your request again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..10000; pattern `^[\P{M}\p{M}]{0,10000}$` |  |

### DetectedLanguageLowConfidenceException

- Kind: structure (error, client, HTTP 400)
- The confidence that Amazon Comprehend accurately detected the source language is low. If a low confidence level is acceptable for your application, you can use the language in the exception to call Amazon Translate again. For more information, see the [DetectDominantLanguage](https://docs.aws.amazon.com/comprehend/latest/dg/API_DetectDominantLanguage.html) operation in the Amazon Comprehend Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..10000; pattern `^[\P{M}\p{M}]{0,10000}$` |  |
| `DetectedLanguageCode` | string | no | length 2..5 | The language code of the auto-detected language from Amazon Comprehend. |

### Directionality

- Kind: enum

| Value | Description |
|---|---|
| `UNI` |  |
| `MULTI` |  |

### DisplayLanguageCode

- Kind: enum

| Value | Description |
|---|---|
| `de` |  |
| `en` |  |
| `es` |  |
| `fr` |  |
| `it` |  |
| `ja` |  |
| `ko` |  |
| `pt` |  |
| `zh` |  |
| `zh-TW` |  |

### Document

- Kind: structure
- The content and content type of a document.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Content` | blob | yes | length 0..102400; sensitive | The `Content`field type is Binary large object (blob). This object contains the document content converted into base64-encoded binary data. If you use one of the AWS SDKs, the SDK performs the Base64-encoding on this field before sending the request. |
| `ContentType` | string | yes | length 0..256; pattern `^[-\w.]+\/[-\w.+]+$` | Describes the format of the document. You can specify one of the following:<br>- `text/html` - The input data consists of HTML content. Amazon Translate translates only the text in the HTML element.<br>- `text/plain` - The input data consists of unformatted text. Amazon Translate translates every character in the content.<br>- `application/vnd.openxmlformats-officedocument.wordprocessingml.document` - The input data consists of a Word document (.docx). |

### EncryptionKey

- Kind: structure
- The encryption key used to encrypt this object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [EncryptionKeyType](shapes-1.md#encryptionkeytype) | yes |  | The type of encryption key used by Amazon Translate to encrypt this object. |
| `Id` | string | yes | length 1..400; pattern `^(arn:aws((-us-gov)\|(-iso)\|(-iso-b)\|(-cn))?:kms:)?([a-z]{2}-[a-z]+(-[a-z]+)?-\d:)?(\d{12}:)?(((key/)?[a-zA-Z0-9-_]+)\|(alias/[a-zA-Z0-9:/_-]+))$` | The Amazon Resource Name (ARN) of the encryption key being used to encrypt this object. |

### EncryptionKeyType

- Kind: enum

| Value | Description |
|---|---|
| `KMS` |  |

### Formality

- Kind: enum

| Value | Description |
|---|---|
| `FORMAL` |  |
| `INFORMAL` |  |

### InputDataConfig

- Kind: structure
- The input configuration properties for requesting a batch translation job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Uri` | string | yes | length 0..1024; pattern `^s3://[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9](/.*)?$` | The URI of the AWS S3 folder that contains the input files. Amazon Translate translates all the files in the folder and all its sub-folders. The folder must be in the same Region as the API endpoint you are calling. |
| `ContentType` | string | yes | length 0..256; pattern `^[-\w.]+\/[-\w.+]+$` | Describes the format of the data that you submit to Amazon Translate as input. You can specify one of the following multipurpose internet mail extension (MIME) types:<br>- `text/html`: The input data consists of one or more HTML files. Amazon Translate translates only the text that resides in the `html` element in each file.<br>- `text/plain`: The input data consists of one or more unformatted text files. Amazon Translate translates every character in this type of input.<br>- `application/vnd.openxmlformats-officedocument.wordprocessingml.document`: The input data consists of one or more Word documents (.docx).<br>- `application/vnd.openxmlformats-officedocument.presentationml.presentation`: The input data consists of one or more PowerPoint Presentation files (.pptx).<br>- `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet`: The input data consists of one or more Excel Workbook files (.xlsx).<br>- `application/x-xliff+xml`: The input data consists of one or more XML Localization Interchange File Format (XLIFF) files (.xlf). Amazon Translate supports only XLIFF version 1.2.<br>Important:<br>If you structure your input data as HTML, ensure that you set this parameter to `text/html`. By doing so, you cut costs by limiting the translation to the contents of the `html` element in each file. Otherwise, if you set this parameter to `text/plain`, your costs will cover the translation of every character. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An internal server error occurred. Retry your request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..10000; pattern `^[\P{M}\p{M}]{0,10000}$` |  |

### InvalidFilterException

- Kind: structure (error, client, HTTP 400)
- The filter specified for the operation is not valid. Specify a different filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..10000; pattern `^[\P{M}\p{M}]{0,10000}$` |  |

### InvalidParameterValueException

- Kind: structure (error, client, HTTP 400)
- The value of the parameter is not valid. Review the value of the parameter you are using to correct it, and then retry your operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..10000; pattern `^[\P{M}\p{M}]{0,10000}$` |  |

### InvalidRequestException

- Kind: structure (error, client, HTTP 400)
- The request that you made is not valid. Check your request to determine why it's not valid and then retry the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..10000; pattern `^[\P{M}\p{M}]{0,10000}$` |  |

### JobDetails

- Kind: structure
- The number of documents successfully and unsuccessfully processed during a translation job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TranslatedDocumentsCount` | integer | no |  | The number of documents successfully processed during a translation job. |
| `DocumentsWithErrorsCount` | integer | no |  | The number of documents that could not be processed during a translation job. |
| `InputDocumentsCount` | integer | no |  | The number of documents used as input in a translation job. |

### JobStatus

- Kind: enum

| Value | Description |
|---|---|
| `SUBMITTED` |  |
| `IN_PROGRESS` |  |
| `COMPLETED` |  |
| `COMPLETED_WITH_ERROR` |  |
| `FAILED` |  |
| `STOP_REQUESTED` |  |
| `STOPPED` |  |

### Language

- Kind: structure
- A supported language.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LanguageName` | string | yes | length 1..256 | Language name of the supported language. |
| `LanguageCode` | string | yes | length 2..5 | Language code for the supported language. |

### LimitExceededException

- Kind: structure (error, client, HTTP 400)
- The specified limit has been exceeded. Review your request and retry it with a quantity below the stated limit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..10000; pattern `^[\P{M}\p{M}]{0,10000}$` |  |

### MergeStrategy

- Kind: enum

| Value | Description |
|---|---|
| `OVERWRITE` |  |

### OutputDataConfig

- Kind: structure
- The output configuration properties for a batch translation job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Uri` | string | yes | length 0..1024; pattern `^s3://[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9](/.*)?$` | The URI of the S3 folder that contains a translation job's output file. The folder must be in the same Region as the API endpoint that you are calling. |
| `EncryptionKey` | [EncryptionKey](shapes-1.md#encryptionkey) | no |  |  |

### ParallelDataConfig

- Kind: structure
- Specifies the format and S3 location of the parallel data input file.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Uri` | string | no | length 0..1024; pattern `^s3://[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9](/.*)?$` | The URI of the Amazon S3 folder that contains the parallel data input file. The folder must be in the same Region as the API endpoint you are calling. |
| `Format` | [ParallelDataFormat](shapes-1.md#paralleldataformat) | no |  | The format of the parallel data input file. |

### ParallelDataDataLocation

- Kind: structure
- The location of the most recent parallel data input file that was successfully imported into Amazon Translate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RepositoryType` | string | yes | length 0..10000; pattern `^[\P{M}\p{M}]{0,10000}$` | Describes the repository that contains the parallel data input file. |
| `Location` | string | yes | length 0..10000; pattern `^[\P{M}\p{M}]{0,10000}$` | The Amazon S3 location of the parallel data input file. The location is returned as a presigned URL to that has a 30-minute expiration.<br>Important:<br>Amazon Translate doesn't scan all input files for the risk of CSV injection attacks.<br>CSV injection occurs when a .csv or .tsv file is altered so that a record contains malicious code. The record begins with a special character, such as =, +, -, or @. When the file is opened in a spreadsheet program, the program might interpret the record as a formula and run the code within it.<br>Before you download an input file from Amazon S3, ensure that you recognize the file and trust its creator. |

### ParallelDataFormat

- Kind: enum

| Value | Description |
|---|---|
| `TSV` |  |
| `CSV` |  |
| `TMX` |  |

### ParallelDataProperties

- Kind: structure
- The properties of a parallel data resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..256; pattern `^([A-Za-z0-9-]_?)+$` | The custom name assigned to the parallel data resource. |
| `Arn` | string | no | length 1..512 | The Amazon Resource Name (ARN) of the parallel data resource. |
| `Description` | string | no | length 0..256; pattern `^[\P{M}\p{M}]{0,256}$` | The description assigned to the parallel data resource. |
| `Status` | [ParallelDataStatus](shapes-1.md#paralleldatastatus) | no |  | The status of the parallel data resource. When the parallel data is ready for you to use, the status is `ACTIVE`. |
| `SourceLanguageCode` | string | no | length 2..5 | The source language of the translations in the parallel data file. |
| `TargetLanguageCodes` | list<string> | no |  | The language codes for the target languages available in the parallel data file. All possible target languages are returned as an array. |
| `ParallelDataConfig` | [ParallelDataConfig](shapes-1.md#paralleldataconfig) | no |  | Specifies the format and S3 location of the parallel data input file. |
| `Message` | string | no |  | Additional information from Amazon Translate about the parallel data resource. |
| `ImportedDataSize` | long | no |  | The number of UTF-8 characters that Amazon Translate imported from the parallel data input file. This number includes only the characters in your translation examples. It does not include characters that are used to format your file. For example, if you provided a Translation Memory Exchange (.tmx) file, this number does not include the tags. |
| `ImportedRecordCount` | long | no |  | The number of records successfully imported from the parallel data input file. |
| `FailedRecordCount` | long | no |  | The number of records unsuccessfully imported from the parallel data input file. |
| `SkippedRecordCount` | long | no |  | The number of items in the input file that Amazon Translate skipped when you created or updated the parallel data resource. For example, Amazon Translate skips empty records, empty target texts, and empty lines. |
| `EncryptionKey` | [EncryptionKey](shapes-1.md#encryptionkey) | no |  |  |
| `CreatedAt` | timestamp | no |  | The time at which the parallel data resource was created. |
| `LastUpdatedAt` | timestamp | no |  | The time at which the parallel data resource was last updated. |
| `LatestUpdateAttemptStatus` | [ParallelDataStatus](shapes-1.md#paralleldatastatus) | no |  | The status of the most recent update attempt for the parallel data resource. |
| `LatestUpdateAttemptAt` | timestamp | no |  | The time that the most recent update was attempted. |

### ParallelDataStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `UPDATING` |  |
| `ACTIVE` |  |
| `DELETING` |  |
| `FAILED` |  |

### Profanity

- Kind: enum

| Value | Description |
|---|---|
| `MASK` |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The resource you are looking for has not been found. Review the resource you're looking for and see if a different resource will accomplish your needs before retrying the revised request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..10000; pattern `^[\P{M}\p{M}]{0,10000}$` |  |

### ServiceUnavailableException

- Kind: structure (error, server, HTTP 503)
- The Amazon Translate service is temporarily unavailable. Wait a bit and then retry your request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..10000; pattern `^[\P{M}\p{M}]{0,10000}$` |  |

### Tag

- Kind: structure
- A key-value pair that adds as a metadata to a resource used by Amazon Translate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128 | The initial part of a key-value pair that forms a tag associated with a given resource. |
| `Value` | string | yes | length 0..256 | The second part of a key-value pair that forms a tag associated with a given resource. |

### Term

- Kind: structure
- The term being translated by the custom terminology.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceText` | string | no | length 0..10000; pattern `^[\P{M}\p{M}]{0,10000}$` | The source text of the term being translated by the custom terminology. |
| `TargetText` | string | no | length 0..10000; pattern `^[\P{M}\p{M}]{0,10000}$` | The target text of the term being translated by the custom terminology. |

### TerminologyData

- Kind: structure
- The data associated with the custom terminology. For information about the custom terminology file, see [Creating a Custom Terminology](https://docs.aws.amazon.com/translate/latest/dg/creating-custom-terminology.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `File` | blob | yes | length 0..10485760; sensitive | The file containing the custom terminology data. Your version of the AWS SDK performs a Base64-encoding on this field before sending a request to the AWS service. Users of the SDK should not perform Base64-encoding themselves. |
| `Format` | [TerminologyDataFormat](shapes-1.md#terminologydataformat) | yes |  | The data format of the custom terminology. |
| `Directionality` | [Directionality](shapes-1.md#directionality) | no |  | The directionality of your terminology resource indicates whether it has one source language (uni-directional) or multiple (multi-directional).<br>UNI<br>The terminology resource has one source language (for example, the first column in a CSV file), and all of its other languages are target languages.<br>MULTI<br>Any language in the terminology resource can be the source language or a target language. A single multi-directional terminology resource can be used for jobs that translate different language pairs. For example, if the terminology contains English and Spanish terms, it can be used for jobs that translate English to Spanish and Spanish to English.<br>When you create a custom terminology resource without specifying the directionality, it behaves as uni-directional terminology, although this parameter will have a null value. |

### TerminologyDataFormat

- Kind: enum

| Value | Description |
|---|---|
| `CSV` |  |
| `TMX` |  |
| `TSV` |  |

### TerminologyDataLocation

- Kind: structure
- The location of the custom terminology data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RepositoryType` | string | yes | length 0..10000; pattern `^[\P{M}\p{M}]{0,10000}$` | The repository type for the custom terminology data. |
| `Location` | string | yes | length 0..10000; pattern `^[\P{M}\p{M}]{0,10000}$` | The Amazon S3 location of the most recent custom terminology input file that was successfully imported into Amazon Translate. The location is returned as a presigned URL that has a 30-minute expiration .<br>Important:<br>Amazon Translate doesn't scan all input files for the risk of CSV injection attacks.<br>CSV injection occurs when a .csv or .tsv file is altered so that a record contains malicious code. The record begins with a special character, such as =, +, -, or @. When the file is opened in a spreadsheet program, the program might interpret the record as a formula and run the code within it.<br>Before you download an input file from Amazon S3, ensure that you recognize the file and trust its creator. |

### TerminologyProperties

- Kind: structure
- The properties of the custom terminology.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..256; pattern `^([A-Za-z0-9-]_?)+$` | The name of the custom terminology. |
| `Description` | string | no | length 0..256; pattern `^[\P{M}\p{M}]{0,256}$` | The description of the custom terminology properties. |
| `Arn` | string | no | length 1..512 | The Amazon Resource Name (ARN) of the custom terminology. |
| `SourceLanguageCode` | string | no | length 2..5 | The language code for the source text of the translation request for which the custom terminology is being used. |
| `TargetLanguageCodes` | list<string> | no |  | The language codes for the target languages available with the custom terminology resource. All possible target languages are returned in array. |
| `EncryptionKey` | [EncryptionKey](shapes-1.md#encryptionkey) | no |  | The encryption key for the custom terminology. |
| `SizeBytes` | integer | no |  | The size of the file used when importing a custom terminology. |
| `TermCount` | integer | no |  | The number of terms included in the custom terminology. |
| `CreatedAt` | timestamp | no |  | The time at which the custom terminology was created, based on the timestamp. |
| `LastUpdatedAt` | timestamp | no |  | The time at which the custom terminology was last update, based on the timestamp. |
| `Directionality` | [Directionality](shapes-1.md#directionality) | no |  | The directionality of your terminology resource indicates whether it has one source language (uni-directional) or multiple (multi-directional).<br>UNI<br>The terminology resource has one source language (the first column in a CSV file), and all of its other languages are target languages.<br>MULTI<br>Any language in the terminology resource can be the source language. |
| `Message` | string | no |  | Additional information from Amazon Translate about the terminology resource. |
| `SkippedTermCount` | integer | no |  | The number of terms in the input file that Amazon Translate skipped when you created or updated the terminology resource. |
| `Format` | [TerminologyDataFormat](shapes-1.md#terminologydataformat) | no |  | The format of the custom terminology input file. |

### TextSizeLimitExceededException

- Kind: structure (error, client, HTTP 400)
- The size of the text you submitted exceeds the size limit. Reduce the size of the text or use a smaller document and then retry your request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..10000; pattern `^[\P{M}\p{M}]{0,10000}$` |  |

### TextTranslationJobFilter

- Kind: structure
- Provides information for filtering a list of translation jobs. For more information, see ListTextTranslationJobs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobName` | string | no | length 1..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | Filters the list of jobs by name. |
| `JobStatus` | [JobStatus](shapes-1.md#jobstatus) | no |  | Filters the list of jobs based by job status. |
| `SubmittedBeforeTime` | timestamp | no |  | Filters the list of jobs based on the time that the job was submitted for processing and returns only the jobs submitted before the specified time. Jobs are returned in ascending order, oldest to newest. |
| `SubmittedAfterTime` | timestamp | no |  | Filters the list of jobs based on the time that the job was submitted for processing and returns only the jobs submitted after the specified time. Jobs are returned in descending order, newest to oldest. |

### TextTranslationJobProperties

- Kind: structure
- Provides information about a translation job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | no | length 1..32; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The ID of the translation job. |
| `JobName` | string | no | length 1..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The user-defined name of the translation job. |
| `JobStatus` | [JobStatus](shapes-1.md#jobstatus) | no |  | The status of the translation job. |
| `JobDetails` | [JobDetails](shapes-1.md#jobdetails) | no |  | The number of documents successfully and unsuccessfully processed during the translation job. |
| `SourceLanguageCode` | string | no | length 2..5 | The language code of the language of the source text. The language must be a language supported by Amazon Translate. |
| `TargetLanguageCodes` | list<string> | no | length 1.. | The language code of the language of the target text. The language must be a language supported by Amazon Translate. |
| `TerminologyNames` | list<string> | no |  | A list containing the names of the terminologies applied to a translation job. Only one terminology can be applied per StartTextTranslationJob request at this time. |
| `ParallelDataNames` | list<string> | no |  | A list containing the names of the parallel data resources applied to the translation job. |
| `Message` | string | no |  | An explanation of any errors that may have occurred during the translation job. |
| `SubmittedTime` | timestamp | no |  | The time at which the translation job was submitted. |
| `EndTime` | timestamp | no |  | The time at which the translation job ended. |
| `InputDataConfig` | [InputDataConfig](shapes-1.md#inputdataconfig) | no |  | The input configuration properties that were specified when the job was requested. |
| `OutputDataConfig` | [OutputDataConfig](shapes-1.md#outputdataconfig) | no |  | The output configuration properties that were specified when the job was requested. |
| `DataAccessRoleArn` | string | no | length 20..2048; pattern `^arn:aws(-[^:]+)?:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of an AWS Identity Access and Management (IAM) role that granted Amazon Translate read access to the job's input data. |
| `Settings` | [TranslationSettings](shapes-1.md#translationsettings) | no |  | Settings that modify the translation output. |

### TooManyRequestsException

- Kind: structure (error, client, HTTP 429)
- You have made too many requests within a short period of time. Wait for a short time and then try your request again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..10000; pattern `^[\P{M}\p{M}]{0,10000}$` |  |

### TooManyTagsException

- Kind: structure (error, client, HTTP 400)
- You have added too many tags to this resource. The maximum is 50 tags.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 0..10000; pattern `^[\P{M}\p{M}]{0,10000}$` |  |
| `ResourceArn` | string | no | length 1..512 |  |

### TranslatedDocument

- Kind: structure
- The translated content.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Content` | blob | yes | sensitive | The document containing the translated content. |

### TranslationSettings

- Kind: structure
- Settings to configure your translation output. You can configure the following options:<br>- Brevity: reduces the length of the translation output for most translations. Available for `TranslateText` only.<br>- Formality: sets the formality level of the translation output.<br>- Profanity: masks profane words and phrases in the translation output.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Formality` | [Formality](shapes-1.md#formality) | no |  | You can specify the desired level of formality for translations to supported target languages. The formality setting controls the level of formal language usage (also known as [register](https://en.wikipedia.org/wiki/Register\_(sociolinguistics))) in the translation output. You can set the value to informal or formal. If you don't specify a value for formality, or if the target language doesn't support formality, the translation will ignore the formality setting.<br>If you specify multiple target languages for the job, translate ignores the formality setting for any unsupported target language.<br>For a list of target languages that support formality, see [Supported languages](https://docs.aws.amazon.com/translate/latest/dg/customizing-translations-formality.html#customizing-translations-formality-languages) in the Amazon Translate Developer Guide. |
| `Profanity` | [Profanity](shapes-1.md#profanity) | no |  | You can enable the profanity setting if you want to mask profane words and phrases in your translation output.<br>To mask profane words and phrases, Amazon Translate replaces them with the grawlix string “?$#@$“. This 5-character sequence is used for each profane word or phrase, regardless of the length or number of words.<br>Amazon Translate doesn't detect profanity in all of its supported languages. For languages that don't support profanity detection, see [Unsupported languages](https://docs.aws.amazon.com/translate/latest/dg/customizing-translations-profanity.html#customizing-translations-profanity-languages) in the Amazon Translate Developer Guide.<br>If you specify multiple target languages for the job, all the target languages must support profanity masking. If any of the target languages don't support profanity masking, the translation job won't mask profanity for any target language. |
| `Brevity` | [Brevity](shapes-1.md#brevity) | no |  | When you turn on brevity, Amazon Translate reduces the length of the translation output for most translations (when compared with the same translation with brevity turned off). By default, brevity is turned off.<br>If you turn on brevity for a translation request with an unsupported language pair, the translation proceeds with the brevity setting turned off.<br>For the language pairs that brevity supports, see [Using brevity](https://docs.aws.amazon.com/translate/latest/dg/customizing-translations-brevity) in the Amazon Translate Developer Guide. |

### UnsupportedDisplayLanguageCodeException

- Kind: structure (error, client, HTTP 400)
- Requested display language code is not supported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..10000; pattern `^[\P{M}\p{M}]{0,10000}$` |  |
| `DisplayLanguageCode` | string | no | length 2..5 | Language code passed in with the request. |

### UnsupportedLanguagePairException

- Kind: structure (error, client, HTTP 400)
- Amazon Translate does not support translation from the language of the source text into the requested target language. For more information, see [Supported languages](https://docs.aws.amazon.com/translate/latest/dg/what-is-languages.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..10000; pattern `^[\P{M}\p{M}]{0,10000}$` |  |
| `SourceLanguageCode` | string | no | length 2..5 | The language code for the language of the input text. |
| `TargetLanguageCode` | string | no | length 2..5 | The language code for the language of the translated text. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/translate/service/2017-07-01/translate-2017-07-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
