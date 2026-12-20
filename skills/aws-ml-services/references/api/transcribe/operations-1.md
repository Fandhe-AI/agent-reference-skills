---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/transcribe/service/2017-10-26/transcribe-2017-10-26.json
---

# Amazon Transcribe Service operations (transcribe)

## Signature / Usage

Operations of `transcribe` (sdkId `Transcribe`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateCallAnalyticsCategory`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: Transcribe.CreateCallAnalyticsCategory
```

## Options / Props

### `CreateCallAnalyticsCategory`

- Creates a new Call Analytics category.<br>All categories are automatically applied to your Call Analytics transcriptions. Note that in order to apply categories to your transcriptions, you must create them before submitting your transcription request, as categories cannot be applied retroactively.<br>When creating a new category, you can use the `InputType` parameter to label the category as a `POST_CALL` or a `REAL_TIME` category. `POST_CALL` categories can only be applied to post-call transcriptions and `REAL_TIME` categories can only be applied to real-time transcriptions. If you do not include `InputType`, your category is created as a `POST_CALL` category by default.<br>Call Analytics categories are composed of rules. For each category, you must create between 1 and 20 rules. Rules can include these parameters: , , , and .<br>To update an existing category, see .<br>To learn more about Call Analytics categories, see [Creating categories for post-call transcriptions](https://docs.aws.amazon.com/transcribe/latest/dg/tca-categories-batch.html) and [Creating categories for real-time transcriptions](https://docs.aws.amazon.com/transcribe/latest/dg/tca-categories-stream.html).
- HTTP: `POST /` with `X-Amz-Target: Transcribe.CreateCallAnalyticsCategory`
- CLI: `aws transcribe create-call-analytics-category`
- boto3: `create_call_analytics_category` (client `transcribe`)
- IAM actions: `transcribe:CreateCallAnalyticsCategory`, `transcribe:TagResource`

Request (`CreateCallAnalyticsCategoryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CategoryName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | A unique name, chosen by you, for your Call Analytics category. It's helpful to use a detailed naming system that will make sense to you in the future. For example, it's better to use `sentiment-positive-last30seconds` for a category over a generic name like `test-category`.<br>Category names are case sensitive. |
| `Rules` | list<[Rule](shapes-1.md#rule)> | yes | length 1..20 | Rules define a Call Analytics category. When creating a new category, you must create between 1 and 20 rules for that category. For each rule, you specify a filter you want applied to the attributes of a call. For example, you can choose a sentiment filter that detects if a customer's sentiment was positive during the last 30 seconds of the call. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 1..200 | Adds one or more custom tags, each in the form of a key:value pair, to a new call analytics category at the time you start this new job.<br>To learn more about using tags with Amazon Transcribe, refer to [Tagging resources](https://docs.aws.amazon.com/transcribe/latest/dg/tagging.html). |
| `InputType` | [InputType](shapes-1.md#inputtype) | no |  | Choose whether you want to create a real-time or a post-call category for your Call Analytics transcription.<br>Specifying `POST_CALL` assigns your category to post-call transcriptions; categories with this input type cannot be applied to streaming (real-time) transcriptions.<br>Specifying `REAL_TIME` assigns your category to streaming transcriptions; categories with this input type cannot be applied to post-call transcriptions.<br>If you do not include `InputType`, your category is created as a post-call category by default. |

Response (`CreateCallAnalyticsCategoryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CategoryProperties` | [CategoryProperties](shapes-1.md#categoryproperties) |  | Provides you with the properties of your new category, including its associated rules. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `CreateLanguageModel`

- Creates a new custom language model.<br>When creating a new custom language model, you must specify:<br>- If you want a Wideband (audio sample rates over 16,000 Hz) or Narrowband (audio sample rates under 16,000 Hz) base model<br>- The location of your training and tuning files (this must be an Amazon S3 URI)<br>- The language of your model<br>- A unique name for your model
- HTTP: `POST /` with `X-Amz-Target: Transcribe.CreateLanguageModel`
- CLI: `aws transcribe create-language-model`
- boto3: `create_language_model` (client `transcribe`)
- IAM actions: `transcribe:CreateLanguageModel`, `transcribe:TagResource`, `iam:PassRole`

Request (`CreateLanguageModelRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LanguageCode` | [CLMLanguageCode](shapes-1.md#clmlanguagecode) | yes |  | The language code that represents the language of your model. Each custom language model must contain terms in only one language, and the language you select for your custom language model must match the language of your training and tuning data.<br>For a list of supported languages and their associated language codes, refer to the [Supported languages](https://docs.aws.amazon.com/transcribe/latest/dg/supported-languages.html) table. Note that US English (`en-US`) is the only language supported with Amazon Transcribe Medical.<br>A custom language model can only be used to transcribe files in the same language as the model. For example, if you create a custom language model using US English (`en-US`), you can only apply this model to files that contain English audio. |
| `BaseModelName` | [BaseModelName](shapes-1.md#basemodelname) | yes |  | The Amazon Transcribe standard language model, or base model, used to create your custom language model. Amazon Transcribe offers two options for base models: Wideband and Narrowband.<br>If the audio you want to transcribe has a sample rate of 16,000 Hz or greater, choose `WideBand`. To transcribe audio with a sample rate less than 16,000 Hz, choose `NarrowBand`. |
| `ModelName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | A unique name, chosen by you, for your custom language model.<br>This name is case sensitive, cannot contain spaces, and must be unique within an Amazon Web Services account. If you try to create a new custom language model with the same name as an existing custom language model, you get a `ConflictException` error. |
| `InputDataConfig` | [InputDataConfig](shapes-1.md#inputdataconfig) | yes |  | Contains the Amazon S3 location of the training data you want to use to create a new custom language model, and permissions to access this location.<br>When using `InputDataConfig`, you must include these sub-parameters: `S3Uri`, which is the Amazon S3 location of your training data, and `DataAccessRoleArn`, which is the Amazon Resource Name (ARN) of the role that has permission to access your specified Amazon S3 location. You can optionally include `TuningDataS3Uri`, which is the Amazon S3 location of your tuning data. If you specify different Amazon S3 locations for training and tuning data, the ARN you use must have permissions to access both locations. |
| `EncryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | no |  | Specifies the encryption configuration for your custom language model. Your model artifacts are encrypted with the specified KMS key or with an Amazon Web Services owned key if a key is not supplied. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 1..200 | Adds one or more custom tags, each in the form of a key:value pair, to a new custom language model at the time you create this new model.<br>To learn more about using tags with Amazon Transcribe, refer to [Tagging resources](https://docs.aws.amazon.com/transcribe/latest/dg/tagging.html). |

Response (`CreateLanguageModelResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LanguageCode` | [CLMLanguageCode](shapes-1.md#clmlanguagecode) |  | The language code you selected for your custom language model. |
| `BaseModelName` | [BaseModelName](shapes-1.md#basemodelname) |  | The Amazon Transcribe standard language model, or base model, you specified when creating your custom language model. |
| `ModelName` | string | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | The name of your custom language model. |
| `InputDataConfig` | [InputDataConfig](shapes-1.md#inputdataconfig) |  | Lists your data access role ARN (Amazon Resource Name) and the Amazon S3 locations you provided for your training (`S3Uri`) and tuning (`TuningDataS3Uri`) data. |
| `ModelStatus` | [ModelStatus](shapes-1.md#modelstatus) |  | The status of your custom language model. When the status displays as `COMPLETED`, your model is ready to use. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `CreateMedicalVocabulary`

- Creates a new custom medical vocabulary.<br>Before creating a new custom medical vocabulary, you must first upload a text file that contains your vocabulary table into an Amazon S3 bucket. Note that this differs from , where you can include a list of terms within your request using the `Phrases` flag; `CreateMedicalVocabulary` does not support the `Phrases` flag and only accepts vocabularies in table format.<br>Each language has a character set that contains all allowed characters for that specific language. If you use unsupported characters, your custom vocabulary request fails. Refer to [Character Sets for Custom Vocabularies](https://docs.aws.amazon.com/transcribe/latest/dg/charsets.html) to get the character set for your language.<br>For more information, see [Custom vocabularies](https://docs.aws.amazon.com/transcribe/latest/dg/custom-vocabulary.html).
- HTTP: `POST /` with `X-Amz-Target: Transcribe.CreateMedicalVocabulary`
- CLI: `aws transcribe create-medical-vocabulary`
- boto3: `create_medical_vocabulary` (client `transcribe`)
- IAM actions: `transcribe:CreateMedicalVocabulary`, `transcribe:TagResource`

Request (`CreateMedicalVocabularyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VocabularyName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | A unique name, chosen by you, for your new custom medical vocabulary.<br>This name is case sensitive, cannot contain spaces, and must be unique within an Amazon Web Services account. If you try to create a new custom medical vocabulary with the same name as an existing custom medical vocabulary, you get a `ConflictException` error. |
| `LanguageCode` | [LanguageCode](shapes-1.md#languagecode) | yes |  | The language code that represents the language of the entries in your custom vocabulary. US English (`en-US`) is the only language supported with Amazon Transcribe Medical. |
| `VocabularyFileUri` | string | yes | length 1..2000; pattern `^(s3://\|http(s*)://).+$` | The Amazon S3 location (URI) of the text file that contains your custom medical vocabulary. The URI must be in the same Amazon Web Services Region as the resource you're calling.<br>Here's an example URI path: `s3://DOC-EXAMPLE-BUCKET/my-vocab-file.txt` |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 1..200 | Adds one or more custom tags, each in the form of a key:value pair, to a new custom medical vocabulary at the time you create this new custom vocabulary.<br>To learn more about using tags with Amazon Transcribe, refer to [Tagging resources](https://docs.aws.amazon.com/transcribe/latest/dg/tagging.html). |

Response (`CreateMedicalVocabularyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VocabularyName` | string | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | The name you chose for your custom medical vocabulary. |
| `LanguageCode` | [LanguageCode](shapes-1.md#languagecode) |  | The language code you selected for your custom medical vocabulary. US English (`en-US`) is the only language supported with Amazon Transcribe Medical. |
| `VocabularyState` | [VocabularyState](shapes-1.md#vocabularystate) |  | The processing state of your custom medical vocabulary. If the state is `READY`, you can use the custom vocabulary in a `StartMedicalTranscriptionJob` request. |
| `LastModifiedTime` | timestamp |  | The date and time you created your custom medical vocabulary.<br>Timestamps are in the format `YYYY-MM-DD'T'HH:MM:SS.SSSSSS-UTC`. For example, `2022-05-04T12:32:58.761000-07:00` represents 12:32 PM UTC-7 on May 4, 2022. |
| `FailureReason` | string |  | If `VocabularyState` is `FAILED`, `FailureReason` contains information about why the medical transcription job request failed. See also: [Common Errors](https://docs.aws.amazon.com/transcribe/latest/APIReference/CommonErrors.html). |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `CreateVocabulary`

- Creates a new custom vocabulary.<br>When creating a new custom vocabulary, you can either upload a text file that contains your new entries, phrases, and terms into an Amazon S3 bucket and include the URI in your request. Or you can include a list of terms directly in your request using the `Phrases` flag.<br>Each language has a character set that contains all allowed characters for that specific language. If you use unsupported characters, your custom vocabulary request fails. Refer to [Character Sets for Custom Vocabularies](https://docs.aws.amazon.com/transcribe/latest/dg/charsets.html) to get the character set for your language.<br>For more information, see [Custom vocabularies](https://docs.aws.amazon.com/transcribe/latest/dg/custom-vocabulary.html).
- HTTP: `POST /` with `X-Amz-Target: Transcribe.CreateVocabulary`
- CLI: `aws transcribe create-vocabulary`
- boto3: `create_vocabulary` (client `transcribe`)
- IAM actions: `transcribe:CreateVocabulary`, `transcribe:TagResource`, `iam:PassRole`

Request (`CreateVocabularyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VocabularyName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | A unique name, chosen by you, for your new custom vocabulary.<br>This name is case sensitive, cannot contain spaces, and must be unique within an Amazon Web Services account. If you try to create a new custom vocabulary with the same name as an existing custom vocabulary, you get a `ConflictException` error. |
| `LanguageCode` | [LanguageCode](shapes-1.md#languagecode) | yes |  | The language code that represents the language of the entries in your custom vocabulary. Each custom vocabulary must contain terms in only one language.<br>A custom vocabulary can only be used to transcribe files in the same language as the custom vocabulary. For example, if you create a custom vocabulary using US English (`en-US`), you can only apply this custom vocabulary to files that contain English audio.<br>For a list of supported languages and their associated language codes, refer to the [Supported languages](https://docs.aws.amazon.com/transcribe/latest/dg/supported-languages.html) table. |
| `Phrases` | list<string> | no |  | Use this parameter if you want to create your custom vocabulary by including all desired terms, as comma-separated values, within your request. The other option for creating your custom vocabulary is to save your entries in a text file and upload them to an Amazon S3 bucket, then specify the location of your file using the `VocabularyFileUri` parameter.<br>Note that if you include `Phrases` in your request, you cannot use `VocabularyFileUri`; you must choose one or the other.<br>Each language has a character set that contains all allowed characters for that specific language. If you use unsupported characters, your custom vocabulary filter request fails. Refer to [Character Sets for Custom Vocabularies](https://docs.aws.amazon.com/transcribe/latest/dg/charsets.html) to get the character set for your language. |
| `VocabularyFileUri` | string | no | length 1..2000; pattern `^(s3://\|http(s*)://).+$` | The Amazon S3 location of the text file that contains your custom vocabulary. The URI must be located in the same Amazon Web Services Region as the resource you're calling.<br>Here's an example URI path: `s3://DOC-EXAMPLE-BUCKET/my-vocab-file.txt`<br>Note that if you include `VocabularyFileUri` in your request, you cannot use the `Phrases` flag; you must choose one or the other. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 1..200 | Adds one or more custom tags, each in the form of a key:value pair, to a new custom vocabulary at the time you create this new custom vocabulary.<br>To learn more about using tags with Amazon Transcribe, refer to [Tagging resources](https://docs.aws.amazon.com/transcribe/latest/dg/tagging.html). |
| `DataAccessRoleArn` | string | no | length 20..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):iam::[0-9]{0,63}:role/[A-Za-z0-9:_/+=,@.-]{0,1024}$` | The Amazon Resource Name (ARN) of an IAM role that has permissions to access the Amazon S3 bucket that contains your input files (in this case, your custom vocabulary). If you include `EncryptionConfiguration` in your request, this role must also have permissions to access the specified KMS key. If the role that you specify doesn’t have the appropriate permissions, your request fails.<br>IAM role ARNs have the format `arn:partition:iam::account:role/role-name-with-path`. For example: `arn:aws:iam::111122223333:role/Admin`.<br>For more information, see [IAM ARNs](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_identifiers.html#identifiers-arns). |
| `EncryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | no |  | Specifies the encryption configuration for your custom vocabulary. Your vocabulary artifacts are encrypted with the specified KMS key or with an Amazon Web Services owned key if a key is not supplied. |

Response (`CreateVocabularyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VocabularyName` | string | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | The name you chose for your custom vocabulary. |
| `LanguageCode` | [LanguageCode](shapes-1.md#languagecode) |  | The language code you selected for your custom vocabulary. |
| `VocabularyState` | [VocabularyState](shapes-1.md#vocabularystate) |  | The processing state of your custom vocabulary. If the state is `READY`, you can use the custom vocabulary in a `StartTranscriptionJob` request. |
| `LastModifiedTime` | timestamp |  | The date and time you created your custom vocabulary.<br>Timestamps are in the format `YYYY-MM-DD'T'HH:MM:SS.SSSSSS-UTC`. For example, `2022-05-04T12:32:58.761000-07:00` represents 12:32 PM UTC-7 on May 4, 2022. |
| `FailureReason` | string |  | If `VocabularyState` is `FAILED`, `FailureReason` contains information about why the custom vocabulary request failed. See also: [Common Errors](https://docs.aws.amazon.com/transcribe/latest/APIReference/CommonErrors.html). |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `CreateVocabularyFilter`

- Creates a new custom vocabulary filter.<br>You can use custom vocabulary filters to mask, delete, or flag specific words from your transcript. Custom vocabulary filters are commonly used to mask profanity in transcripts.<br>Each language has a character set that contains all allowed characters for that specific language. If you use unsupported characters, your custom vocabulary filter request fails. Refer to [Character Sets for Custom Vocabularies](https://docs.aws.amazon.com/transcribe/latest/dg/charsets.html) to get the character set for your language.<br>For more information, see [Vocabulary filtering](https://docs.aws.amazon.com/transcribe/latest/dg/vocabulary-filtering.html).
- HTTP: `POST /` with `X-Amz-Target: Transcribe.CreateVocabularyFilter`
- CLI: `aws transcribe create-vocabulary-filter`
- boto3: `create_vocabulary_filter` (client `transcribe`)
- IAM actions: `transcribe:CreateVocabularyFilter`, `transcribe:TagResource`, `iam:PassRole`

Request (`CreateVocabularyFilterRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VocabularyFilterName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | A unique name, chosen by you, for your new custom vocabulary filter.<br>This name is case sensitive, cannot contain spaces, and must be unique within an Amazon Web Services account. If you try to create a new custom vocabulary filter with the same name as an existing custom vocabulary filter, you get a `ConflictException` error. |
| `LanguageCode` | [LanguageCode](shapes-1.md#languagecode) | yes |  | The language code that represents the language of the entries in your vocabulary filter. Each custom vocabulary filter must contain terms in only one language.<br>A custom vocabulary filter can only be used to transcribe files in the same language as the filter. For example, if you create a custom vocabulary filter using US English (`en-US`), you can only apply this filter to files that contain English audio.<br>For a list of supported languages and their associated language codes, refer to the [Supported languages](https://docs.aws.amazon.com/transcribe/latest/dg/supported-languages.html) table. |
| `Words` | list<string> | no | length 1.. | Use this parameter if you want to create your custom vocabulary filter by including all desired terms, as comma-separated values, within your request. The other option for creating your vocabulary filter is to save your entries in a text file and upload them to an Amazon S3 bucket, then specify the location of your file using the `VocabularyFilterFileUri` parameter.<br>Note that if you include `Words` in your request, you cannot use `VocabularyFilterFileUri`; you must choose one or the other.<br>Each language has a character set that contains all allowed characters for that specific language. If you use unsupported characters, your custom vocabulary filter request fails. Refer to [Character Sets for Custom Vocabularies](https://docs.aws.amazon.com/transcribe/latest/dg/charsets.html) to get the character set for your language. |
| `VocabularyFilterFileUri` | string | no | length 1..2000; pattern `^(s3://\|http(s*)://).+$` | The Amazon S3 location of the text file that contains your custom vocabulary filter terms. The URI must be located in the same Amazon Web Services Region as the resource you're calling.<br>Here's an example URI path: `s3://DOC-EXAMPLE-BUCKET/my-vocab-filter-file.txt`<br>Note that if you include `VocabularyFilterFileUri` in your request, you cannot use `Words`; you must choose one or the other. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 1..200 | Adds one or more custom tags, each in the form of a key:value pair, to a new custom vocabulary filter at the time you create this new vocabulary filter.<br>To learn more about using tags with Amazon Transcribe, refer to [Tagging resources](https://docs.aws.amazon.com/transcribe/latest/dg/tagging.html). |
| `DataAccessRoleArn` | string | no | length 20..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):iam::[0-9]{0,63}:role/[A-Za-z0-9:_/+=,@.-]{0,1024}$` | The Amazon Resource Name (ARN) of an IAM role that has permissions to access the Amazon S3 bucket that contains your input files (in this case, your custom vocabulary filter). If you include `EncryptionConfiguration` in your request, this role must also have permissions to access the specified KMS key. If the role that you specify doesn’t have the appropriate permissions, your request fails.<br>IAM role ARNs have the format `arn:partition:iam::account:role/role-name-with-path`. For example: `arn:aws:iam::111122223333:role/Admin`.<br>For more information, see [IAM ARNs](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_identifiers.html#identifiers-arns). |
| `EncryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | no |  | Specifies the encryption configuration for your custom vocabulary filter. Your vocabulary filter artifacts are encrypted with the specified KMS key or with an Amazon Web Services owned key if a key is not supplied. |

Response (`CreateVocabularyFilterResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VocabularyFilterName` | string | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | The name you chose for your custom vocabulary filter. |
| `LanguageCode` | [LanguageCode](shapes-1.md#languagecode) |  | The language code you selected for your custom vocabulary filter. |
| `LastModifiedTime` | timestamp |  | The date and time you created your custom vocabulary filter.<br>Timestamps are in the format `YYYY-MM-DD'T'HH:MM:SS.SSSSSS-UTC`. For example, `2022-05-04T12:32:58.761000-07:00` represents 12:32 PM UTC-7 on May 4, 2022. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `DeleteCallAnalyticsCategory`

- Deletes a Call Analytics category. To use this operation, specify the name of the category you want to delete using `CategoryName`. Category names are case sensitive.
- HTTP: `POST /` with `X-Amz-Target: Transcribe.DeleteCallAnalyticsCategory`
- CLI: `aws transcribe delete-call-analytics-category`
- boto3: `delete_call_analytics_category` (client `transcribe`)
- IAM actions: `transcribe:DeleteCallAnalyticsCategory`

Request (`DeleteCallAnalyticsCategoryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CategoryName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | The name of the Call Analytics category you want to delete. Category names are case sensitive. |

Response (`DeleteCallAnalyticsCategoryResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `DeleteCallAnalyticsJob`

- Deletes a Call Analytics job. To use this operation, specify the name of the job you want to delete using `CallAnalyticsJobName`. Job names are case sensitive.
- HTTP: `POST /` with `X-Amz-Target: Transcribe.DeleteCallAnalyticsJob`
- CLI: `aws transcribe delete-call-analytics-job`
- boto3: `delete_call_analytics_job` (client `transcribe`)
- IAM actions: `transcribe:DeleteCallAnalyticsJob`

Request (`DeleteCallAnalyticsJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CallAnalyticsJobName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | The name of the Call Analytics job you want to delete. Job names are case sensitive. |

Response (`DeleteCallAnalyticsJobResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `DeleteLanguageModel`

- Deletes a custom language model. To use this operation, specify the name of the language model you want to delete using `ModelName`. custom language model names are case sensitive.
- HTTP: `POST /` with `X-Amz-Target: Transcribe.DeleteLanguageModel`
- CLI: `aws transcribe delete-language-model`
- boto3: `delete_language_model` (client `transcribe`)
- IAM actions: `transcribe:DeleteLanguageModel`

Request (`DeleteLanguageModelRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | The name of the custom language model you want to delete. Model names are case sensitive. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `DeleteMedicalScribeJob`

- Deletes a Medical Scribe job. To use this operation, specify the name of the job you want to delete using `MedicalScribeJobName`. Job names are case sensitive.
- HTTP: `POST /` with `X-Amz-Target: Transcribe.DeleteMedicalScribeJob`
- CLI: `aws transcribe delete-medical-scribe-job`
- boto3: `delete_medical_scribe_job` (client `transcribe`)
- IAM actions: `transcribe:DeleteMedicalScribeJob`

Request (`DeleteMedicalScribeJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MedicalScribeJobName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | The name of the Medical Scribe job you want to delete. Job names are case sensitive. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `DeleteMedicalTranscriptionJob`

- Deletes a medical transcription job. To use this operation, specify the name of the job you want to delete using `MedicalTranscriptionJobName`. Job names are case sensitive.
- HTTP: `POST /` with `X-Amz-Target: Transcribe.DeleteMedicalTranscriptionJob`
- CLI: `aws transcribe delete-medical-transcription-job`
- boto3: `delete_medical_transcription_job` (client `transcribe`)
- IAM actions: `transcribe:DeleteMedicalTranscriptionJob`

Request (`DeleteMedicalTranscriptionJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MedicalTranscriptionJobName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | The name of the medical transcription job you want to delete. Job names are case sensitive. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `DeleteMedicalVocabulary`

- Deletes a custom medical vocabulary. To use this operation, specify the name of the custom vocabulary you want to delete using `VocabularyName`. Custom vocabulary names are case sensitive.
- HTTP: `POST /` with `X-Amz-Target: Transcribe.DeleteMedicalVocabulary`
- CLI: `aws transcribe delete-medical-vocabulary`
- boto3: `delete_medical_vocabulary` (client `transcribe`)
- IAM actions: `transcribe:DeleteMedicalVocabulary`

Request (`DeleteMedicalVocabularyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VocabularyName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | The name of the custom medical vocabulary you want to delete. Custom medical vocabulary names are case sensitive. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `DeleteTranscriptionJob`

- Deletes a transcription job. To use this operation, specify the name of the job you want to delete using `TranscriptionJobName`. Job names are case sensitive.
- HTTP: `POST /` with `X-Amz-Target: Transcribe.DeleteTranscriptionJob`
- CLI: `aws transcribe delete-transcription-job`
- boto3: `delete_transcription_job` (client `transcribe`)
- IAM actions: `transcribe:DeleteTranscriptionJob`

Request (`DeleteTranscriptionJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TranscriptionJobName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | The name of the transcription job you want to delete. Job names are case sensitive. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `DeleteVocabulary`

- Deletes a custom vocabulary. To use this operation, specify the name of the custom vocabulary you want to delete using `VocabularyName`. Custom vocabulary names are case sensitive.
- HTTP: `POST /` with `X-Amz-Target: Transcribe.DeleteVocabulary`
- CLI: `aws transcribe delete-vocabulary`
- boto3: `delete_vocabulary` (client `transcribe`)
- IAM actions: `transcribe:DeleteVocabulary`

Request (`DeleteVocabularyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VocabularyName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | The name of the custom vocabulary you want to delete. Custom vocabulary names are case sensitive. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `DeleteVocabularyFilter`

- Deletes a custom vocabulary filter. To use this operation, specify the name of the custom vocabulary filter you want to delete using `VocabularyFilterName`. Custom vocabulary filter names are case sensitive.
- HTTP: `POST /` with `X-Amz-Target: Transcribe.DeleteVocabularyFilter`
- CLI: `aws transcribe delete-vocabulary-filter`
- boto3: `delete_vocabulary_filter` (client `transcribe`)
- IAM actions: `transcribe:DeleteVocabularyFilter`

Request (`DeleteVocabularyFilterRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VocabularyFilterName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | The name of the custom vocabulary filter you want to delete. Custom vocabulary filter names are case sensitive. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `DescribeLanguageModel`

- Provides information about the specified custom language model.<br>This operation also shows if the base language model that you used to create your custom language model has been updated. If Amazon Transcribe has updated the base model, you can create a new custom language model using the updated base model.<br>If you tried to create a new custom language model and the request wasn't successful, you can use `DescribeLanguageModel` to help identify the reason for this failure.
- HTTP: `POST /` with `X-Amz-Target: Transcribe.DescribeLanguageModel`
- CLI: `aws transcribe describe-language-model`
- boto3: `describe_language_model` (client `transcribe`)
- IAM actions: `transcribe:DescribeLanguageModel`

Request (`DescribeLanguageModelRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | The name of the custom language model you want information about. Model names are case sensitive. |

Response (`DescribeLanguageModelResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LanguageModel` | [LanguageModel](shapes-1.md#languagemodel) |  | Provides information about the specified custom language model.<br>This parameter also shows if the base language model you used to create your custom language model has been updated. If Amazon Transcribe has updated the base model, you can create a new custom language model using the updated base model.<br>If you tried to create a new custom language model and the request wasn't successful, you can use this `DescribeLanguageModel` to help identify the reason for this failure. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `GetCallAnalyticsCategory`

- Provides information about the specified Call Analytics category.<br>To get a list of your Call Analytics categories, use the operation.
- HTTP: `POST /` with `X-Amz-Target: Transcribe.GetCallAnalyticsCategory`
- CLI: `aws transcribe get-call-analytics-category`
- boto3: `get_call_analytics_category` (client `transcribe`)
- IAM actions: `transcribe:GetCallAnalyticsCategory`

Request (`GetCallAnalyticsCategoryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CategoryName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | The name of the Call Analytics category you want information about. Category names are case sensitive. |

Response (`GetCallAnalyticsCategoryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CategoryProperties` | [CategoryProperties](shapes-1.md#categoryproperties) |  | Provides you with the properties of the Call Analytics category you specified in your `GetCallAnalyticsCategory` request. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `GetCallAnalyticsJob`

- Provides information about the specified Call Analytics job.<br>To view the job's status, refer to `CallAnalyticsJobStatus`. If the status is `COMPLETED`, the job is finished. You can find your completed transcript at the URI specified in `TranscriptFileUri`. If the status is `FAILED`, `FailureReason` provides details on why your transcription job failed.<br>If you enabled personally identifiable information (PII) redaction, the redacted transcript appears at the location specified in `RedactedTranscriptFileUri`.<br>If you chose to redact the audio in your media file, you can find your redacted media file at the location specified in `RedactedMediaFileUri`.<br>To get a list of your Call Analytics jobs, use the operation.
- HTTP: `POST /` with `X-Amz-Target: Transcribe.GetCallAnalyticsJob`
- CLI: `aws transcribe get-call-analytics-job`
- boto3: `get_call_analytics_job` (client `transcribe`)
- IAM actions: `transcribe:GetCallAnalyticsJob`

Request (`GetCallAnalyticsJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CallAnalyticsJobName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | The name of the Call Analytics job you want information about. Job names are case sensitive. |

Response (`GetCallAnalyticsJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CallAnalyticsJob` | [CallAnalyticsJob](shapes-1.md#callanalyticsjob) |  | Provides detailed information about the specified Call Analytics job, including job status and, if applicable, failure reason. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `GetMedicalScribeJob`

- Provides information about the specified Medical Scribe job.<br>To view the status of the specified medical transcription job, check the `MedicalScribeJobStatus` field. If the status is `COMPLETED`, the job is finished. You can find the results at the location specified in `MedicalScribeOutput`. If the status is `FAILED`, `FailureReason` provides details on why your Medical Scribe job failed.<br>To get a list of your Medical Scribe jobs, use the operation.
- HTTP: `POST /` with `X-Amz-Target: Transcribe.GetMedicalScribeJob`
- CLI: `aws transcribe get-medical-scribe-job`
- boto3: `get_medical_scribe_job` (client `transcribe`)
- IAM actions: `transcribe:GetMedicalScribeJob`

Request (`GetMedicalScribeJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MedicalScribeJobName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | The name of the Medical Scribe job you want information about. Job names are case sensitive. |

Response (`GetMedicalScribeJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MedicalScribeJob` | [MedicalScribeJob](shapes-1.md#medicalscribejob) |  | Provides detailed information about the specified Medical Scribe job, including job status and, if applicable, failure reason |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `GetMedicalTranscriptionJob`

- Provides information about the specified medical transcription job.<br>To view the status of the specified medical transcription job, check the `TranscriptionJobStatus` field. If the status is `COMPLETED`, the job is finished. You can find the results at the location specified in `TranscriptFileUri`. If the status is `FAILED`, `FailureReason` provides details on why your transcription job failed.<br>To get a list of your medical transcription jobs, use the operation.
- HTTP: `POST /` with `X-Amz-Target: Transcribe.GetMedicalTranscriptionJob`
- CLI: `aws transcribe get-medical-transcription-job`
- boto3: `get_medical_transcription_job` (client `transcribe`)
- IAM actions: `transcribe:GetMedicalTranscriptionJob`

Request (`GetMedicalTranscriptionJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MedicalTranscriptionJobName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | The name of the medical transcription job you want information about. Job names are case sensitive. |

Response (`GetMedicalTranscriptionJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MedicalTranscriptionJob` | [MedicalTranscriptionJob](shapes-1.md#medicaltranscriptionjob) |  | Provides detailed information about the specified medical transcription job, including job status and, if applicable, failure reason. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `GetMedicalVocabulary`

- Provides information about the specified custom medical vocabulary.<br>To view the status of the specified custom medical vocabulary, check the `VocabularyState` field. If the status is `READY`, your custom vocabulary is available to use. If the status is `FAILED`, `FailureReason` provides details on why your vocabulary failed.<br>To get a list of your custom medical vocabularies, use the operation.
- HTTP: `POST /` with `X-Amz-Target: Transcribe.GetMedicalVocabulary`
- CLI: `aws transcribe get-medical-vocabulary`
- boto3: `get_medical_vocabulary` (client `transcribe`)
- IAM actions: `transcribe:GetMedicalVocabulary`

Request (`GetMedicalVocabularyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VocabularyName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | The name of the custom medical vocabulary you want information about. Custom medical vocabulary names are case sensitive. |

Response (`GetMedicalVocabularyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VocabularyName` | string | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | The name of the custom medical vocabulary you requested information about. |
| `LanguageCode` | [LanguageCode](shapes-1.md#languagecode) |  | The language code you selected for your custom medical vocabulary. US English (`en-US`) is the only language supported with Amazon Transcribe Medical. |
| `VocabularyState` | [VocabularyState](shapes-1.md#vocabularystate) |  | The processing state of your custom medical vocabulary. If the state is `READY`, you can use the custom vocabulary in a `StartMedicalTranscriptionJob` request. |
| `LastModifiedTime` | timestamp |  | The date and time the specified custom medical vocabulary was last modified.<br>Timestamps are in the format `YYYY-MM-DD'T'HH:MM:SS.SSSSSS-UTC`. For example, `2022-05-04T12:32:58.761000-07:00` represents 12:32 PM UTC-7 on May 4, 2022. |
| `FailureReason` | string |  | If `VocabularyState` is `FAILED`, `FailureReason` contains information about why the custom medical vocabulary request failed. See also: [Common Errors](https://docs.aws.amazon.com/transcribe/latest/APIReference/CommonErrors.html). |
| `DownloadUri` | string | length 1..2000; pattern `^(s3://\|http(s*)://).+$` | The Amazon S3 location where the specified custom medical vocabulary is stored; use this URI to view or download the custom vocabulary. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `GetTranscriptionJob`

- Provides information about the specified transcription job.<br>To view the status of the specified transcription job, check the `TranscriptionJobStatus` field. If the status is `COMPLETED`, the job is finished. You can find the results at the location specified in `TranscriptFileUri`. If the status is `FAILED`, `FailureReason` provides details on why your transcription job failed.<br>If you enabled content redaction, the redacted transcript can be found at the location specified in `RedactedTranscriptFileUri`.<br>To get a list of your transcription jobs, use the operation.
- HTTP: `POST /` with `X-Amz-Target: Transcribe.GetTranscriptionJob`
- CLI: `aws transcribe get-transcription-job`
- boto3: `get_transcription_job` (client `transcribe`)
- IAM actions: `transcribe:GetTranscriptionJob`

Request (`GetTranscriptionJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TranscriptionJobName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | The name of the transcription job you want information about. Job names are case sensitive. |

Response (`GetTranscriptionJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TranscriptionJob` | [TranscriptionJob](shapes-1.md#transcriptionjob) |  | Provides detailed information about the specified transcription job, including job status and, if applicable, failure reason. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `GetVocabulary`

- Provides information about the specified custom vocabulary.<br>To view the status of the specified custom vocabulary, check the `VocabularyState` field. If the status is `READY`, your custom vocabulary is available to use. If the status is `FAILED`, `FailureReason` provides details on why your custom vocabulary failed.<br>To get a list of your custom vocabularies, use the operation.
- HTTP: `POST /` with `X-Amz-Target: Transcribe.GetVocabulary`
- CLI: `aws transcribe get-vocabulary`
- boto3: `get_vocabulary` (client `transcribe`)
- IAM actions: `transcribe:GetVocabulary`

Request (`GetVocabularyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VocabularyName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | The name of the custom vocabulary you want information about. Custom vocabulary names are case sensitive. |

Response (`GetVocabularyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VocabularyName` | string | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | The name of the custom vocabulary you requested information about. |
| `LanguageCode` | [LanguageCode](shapes-1.md#languagecode) |  | The language code you selected for your custom vocabulary. |
| `VocabularyState` | [VocabularyState](shapes-1.md#vocabularystate) |  | The processing state of your custom vocabulary. If the state is `READY`, you can use the custom vocabulary in a `StartTranscriptionJob` request. |
| `LastModifiedTime` | timestamp |  | The date and time the specified custom vocabulary was last modified.<br>Timestamps are in the format `YYYY-MM-DD'T'HH:MM:SS.SSSSSS-UTC`. For example, `2022-05-04T12:32:58.761000-07:00` represents 12:32 PM UTC-7 on May 4, 2022. |
| `FailureReason` | string |  | If `VocabularyState` is `FAILED`, `FailureReason` contains information about why the custom vocabulary request failed. See also: [Common Errors](https://docs.aws.amazon.com/transcribe/latest/APIReference/CommonErrors.html). |
| `DownloadUri` | string | length 1..2000; pattern `^(s3://\|http(s*)://).+$` | The Amazon S3 location where the custom vocabulary is stored; use this URI to view or download the custom vocabulary. |
| `DataAccessRoleArn` | string | length 20..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):iam::[0-9]{0,63}:role/[A-Za-z0-9:_/+=,@.-]{0,1024}$` | The Amazon Resource Name (ARN) of the IAM role used to access the Amazon S3 bucket that contains your input files and, if applicable, the KMS key specified in `EncryptionConfiguration`. |
| `EncryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) |  | The encryption configuration used for your custom vocabulary. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `GetVocabularyFilter`

- Provides information about the specified custom vocabulary filter.<br>To get a list of your custom vocabulary filters, use the operation.
- HTTP: `POST /` with `X-Amz-Target: Transcribe.GetVocabularyFilter`
- CLI: `aws transcribe get-vocabulary-filter`
- boto3: `get_vocabulary_filter` (client `transcribe`)
- IAM actions: `transcribe:GetVocabularyFilter`

Request (`GetVocabularyFilterRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VocabularyFilterName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | The name of the custom vocabulary filter you want information about. Custom vocabulary filter names are case sensitive. |

Response (`GetVocabularyFilterResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VocabularyFilterName` | string | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | The name of the custom vocabulary filter you requested information about. |
| `LanguageCode` | [LanguageCode](shapes-1.md#languagecode) |  | The language code you selected for your custom vocabulary filter. |
| `LastModifiedTime` | timestamp |  | The date and time the specified custom vocabulary filter was last modified.<br>Timestamps are in the format `YYYY-MM-DD'T'HH:MM:SS.SSSSSS-UTC`. For example, `2022-05-04T12:32:58.761000-07:00` represents 12:32 PM UTC-7 on May 4, 2022. |
| `DownloadUri` | string | length 1..2000; pattern `^(s3://\|http(s*)://).+$` | The Amazon S3 location where the custom vocabulary filter is stored; use this URI to view or download the custom vocabulary filter. |
| `DataAccessRoleArn` | string | length 20..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):iam::[0-9]{0,63}:role/[A-Za-z0-9:_/+=,@.-]{0,1024}$` | The Amazon Resource Name (ARN) of the IAM role used to access the Amazon S3 bucket that contains your input files and, if applicable, the KMS key specified in `EncryptionConfiguration`. |
| `EncryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) |  | The encryption configuration used for your custom vocabulary filter. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `ListCallAnalyticsCategories`

- Provides a list of Call Analytics categories, including all rules that make up each category.<br>To get detailed information about a specific Call Analytics category, use the operation.
- HTTP: `POST /` with `X-Amz-Target: Transcribe.ListCallAnalyticsCategories`
- CLI: `aws transcribe list-call-analytics-categories`
- boto3: `list_call_analytics_categories` (client `transcribe`)
- IAM actions: `transcribe:ListCallAnalyticsCategories`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListCallAnalyticsCategoriesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 0..8192; pattern `^.+$` | If your `ListCallAnalyticsCategories` request returns more results than can be displayed, `NextToken` is displayed in the response with an associated string. To get the next page of results, copy this string and repeat your request, including `NextToken` with the value of the copied string. Repeat as needed to view all your results. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of Call Analytics categories to return in each page of results. If there are fewer results than the value that you specify, only the actual results are returned. If you do not specify a value, a default of 5 is used. |

Response (`ListCallAnalyticsCategoriesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 0..8192; pattern `^.+$` | If `NextToken` is present in your response, it indicates that not all results are displayed. To view the next set of results, copy the string associated with the `NextToken` parameter in your results output, then run your request again including `NextToken` with the value of the copied string. Repeat as needed to view all your results. |
| `Categories` | list<[CategoryProperties](shapes-1.md#categoryproperties)> |  | Provides detailed information about your Call Analytics categories, including all the rules associated with each category. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `ListCallAnalyticsJobs`

- Provides a list of Call Analytics jobs that match the specified criteria. If no criteria are specified, all Call Analytics jobs are returned.<br>To get detailed information about a specific Call Analytics job, use the operation.
- HTTP: `POST /` with `X-Amz-Target: Transcribe.ListCallAnalyticsJobs`
- CLI: `aws transcribe list-call-analytics-jobs`
- boto3: `list_call_analytics_jobs` (client `transcribe`)
- IAM actions: `transcribe:ListCallAnalyticsJobs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListCallAnalyticsJobsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [CallAnalyticsJobStatus](shapes-1.md#callanalyticsjobstatus) | no |  | Returns only Call Analytics jobs with the specified status. Jobs are ordered by creation date, with the newest job first. If you do not include `Status`, all Call Analytics jobs are returned. |
| `JobNameContains` | string | no | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | Returns only the Call Analytics jobs that contain the specified string. The search is not case sensitive. |
| `NextToken` | string | no | length 0..8192; pattern `^.+$` | If your `ListCallAnalyticsJobs` request returns more results than can be displayed, `NextToken` is displayed in the response with an associated string. To get the next page of results, copy this string and repeat your request, including `NextToken` with the value of the copied string. Repeat as needed to view all your results. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of Call Analytics jobs to return in each page of results. If there are fewer results than the value that you specify, only the actual results are returned. If you do not specify a value, a default of 5 is used. |

Response (`ListCallAnalyticsJobsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Status` | [CallAnalyticsJobStatus](shapes-1.md#callanalyticsjobstatus) |  | Lists all Call Analytics jobs that have the status specified in your request. Jobs are ordered by creation date, with the newest job first. |
| `NextToken` | string | length 0..8192; pattern `^.+$` | If `NextToken` is present in your response, it indicates that not all results are displayed. To view the next set of results, copy the string associated with the `NextToken` parameter in your results output, then run your request again including `NextToken` with the value of the copied string. Repeat as needed to view all your results. |
| `CallAnalyticsJobSummaries` | list<[CallAnalyticsJobSummary](shapes-1.md#callanalyticsjobsummary)> |  | Provides a summary of information about each result. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `ListLanguageModels`

- Provides a list of custom language models that match the specified criteria. If no criteria are specified, all custom language models are returned.<br>To get detailed information about a specific custom language model, use the operation.
- HTTP: `POST /` with `X-Amz-Target: Transcribe.ListLanguageModels`
- CLI: `aws transcribe list-language-models`
- boto3: `list_language_models` (client `transcribe`)
- IAM actions: `transcribe:ListLanguageModels`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListLanguageModelsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StatusEquals` | [ModelStatus](shapes-1.md#modelstatus) | no |  | Returns only custom language models with the specified status. Language models are ordered by creation date, with the newest model first. If you do not include `StatusEquals`, all custom language models are returned. |
| `NameContains` | string | no | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | Returns only the custom language models that contain the specified string. The search is not case sensitive. |
| `NextToken` | string | no | length 0..8192; pattern `^.+$` | If your `ListLanguageModels` request returns more results than can be displayed, `NextToken` is displayed in the response with an associated string. To get the next page of results, copy this string and repeat your request, including `NextToken` with the value of the copied string. Repeat as needed to view all your results. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of custom language models to return in each page of results. If there are fewer results than the value that you specify, only the actual results are returned. If you do not specify a value, a default of 5 is used. |

Response (`ListLanguageModelsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 0..8192; pattern `^.+$` | If `NextToken` is present in your response, it indicates that not all results are displayed. To view the next set of results, copy the string associated with the `NextToken` parameter in your results output, then run your request again including `NextToken` with the value of the copied string. Repeat as needed to view all your results. |
| `Models` | list<[LanguageModel](shapes-1.md#languagemodel)> |  | Provides information about the custom language models that match the criteria specified in your request. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `ListMedicalScribeJobs`

- Provides a list of Medical Scribe jobs that match the specified criteria. If no criteria are specified, all Medical Scribe jobs are returned.<br>To get detailed information about a specific Medical Scribe job, use the operation.
- HTTP: `POST /` with `X-Amz-Target: Transcribe.ListMedicalScribeJobs`
- CLI: `aws transcribe list-medical-scribe-jobs`
- boto3: `list_medical_scribe_jobs` (client `transcribe`)
- IAM actions: `transcribe:ListMedicalScribeJobs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListMedicalScribeJobsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [MedicalScribeJobStatus](shapes-1.md#medicalscribejobstatus) | no |  | Returns only Medical Scribe jobs with the specified status. Jobs are ordered by creation date, with the newest job first. If you do not include `Status`, all Medical Scribe jobs are returned. |
| `JobNameContains` | string | no | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | Returns only the Medical Scribe jobs that contain the specified string. The search is not case sensitive. |
| `NextToken` | string | no | length 0..8192; pattern `^.+$` | If your `ListMedicalScribeJobs` request returns more results than can be displayed, `NextToken` is displayed in the response with an associated string. To get the next page of results, copy this string and repeat your request, including `NextToken` with the value of the copied string. Repeat as needed to view all your results. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of Medical Scribe jobs to return in each page of results. If there are fewer results than the value that you specify, only the actual results are returned. If you do not specify a value, a default of 5 is used. |

Response (`ListMedicalScribeJobsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Status` | [MedicalScribeJobStatus](shapes-1.md#medicalscribejobstatus) |  | Lists all Medical Scribe jobs that have the status specified in your request. Jobs are ordered by creation date, with the newest job first. |
| `NextToken` | string | length 0..8192; pattern `^.+$` | If `NextToken` is present in your response, it indicates that not all results are displayed. To view the next set of results, copy the string associated with the `NextToken` parameter in your results output, then run your request again including `NextToken` with the value of the copied string. Repeat as needed to view all your results. |
| `MedicalScribeJobSummaries` | list<[MedicalScribeJobSummary](shapes-1.md#medicalscribejobsummary)> |  | Provides a summary of information about each result. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `ListMedicalTranscriptionJobs`

- Provides a list of medical transcription jobs that match the specified criteria. If no criteria are specified, all medical transcription jobs are returned.<br>To get detailed information about a specific medical transcription job, use the operation.
- HTTP: `POST /` with `X-Amz-Target: Transcribe.ListMedicalTranscriptionJobs`
- CLI: `aws transcribe list-medical-transcription-jobs`
- boto3: `list_medical_transcription_jobs` (client `transcribe`)
- IAM actions: `transcribe:ListMedicalTranscriptionJobs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListMedicalTranscriptionJobsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [TranscriptionJobStatus](shapes-1.md#transcriptionjobstatus) | no |  | Returns only medical transcription jobs with the specified status. Jobs are ordered by creation date, with the newest job first. If you do not include `Status`, all medical transcription jobs are returned. |
| `JobNameContains` | string | no | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | Returns only the medical transcription jobs that contain the specified string. The search is not case sensitive. |
| `NextToken` | string | no | length 0..8192; pattern `^.+$` | If your `ListMedicalTranscriptionJobs` request returns more results than can be displayed, `NextToken` is displayed in the response with an associated string. To get the next page of results, copy this string and repeat your request, including `NextToken` with the value of the copied string. Repeat as needed to view all your results. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of medical transcription jobs to return in each page of results. If there are fewer results than the value that you specify, only the actual results are returned. If you do not specify a value, a default of 5 is used. |

Response (`ListMedicalTranscriptionJobsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Status` | [TranscriptionJobStatus](shapes-1.md#transcriptionjobstatus) |  | Lists all medical transcription jobs that have the status specified in your request. Jobs are ordered by creation date, with the newest job first. |
| `NextToken` | string | length 0..8192; pattern `^.+$` | If `NextToken` is present in your response, it indicates that not all results are displayed. To view the next set of results, copy the string associated with the `NextToken` parameter in your results output, then run your request again including `NextToken` with the value of the copied string. Repeat as needed to view all your results. |
| `MedicalTranscriptionJobSummaries` | list<[MedicalTranscriptionJobSummary](shapes-1.md#medicaltranscriptionjobsummary)> |  | Provides a summary of information about each result. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `ListMedicalVocabularies`

- Provides a list of custom medical vocabularies that match the specified criteria. If no criteria are specified, all custom medical vocabularies are returned.<br>To get detailed information about a specific custom medical vocabulary, use the operation.
- HTTP: `POST /` with `X-Amz-Target: Transcribe.ListMedicalVocabularies`
- CLI: `aws transcribe list-medical-vocabularies`
- boto3: `list_medical_vocabularies` (client `transcribe`)
- IAM actions: `transcribe:ListMedicalVocabularies`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListMedicalVocabulariesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 0..8192; pattern `^.+$` | If your `ListMedicalVocabularies` request returns more results than can be displayed, `NextToken` is displayed in the response with an associated string. To get the next page of results, copy this string and repeat your request, including `NextToken` with the value of the copied string. Repeat as needed to view all your results. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of custom medical vocabularies to return in each page of results. If there are fewer results than the value that you specify, only the actual results are returned. If you do not specify a value, a default of 5 is used. |
| `StateEquals` | [VocabularyState](shapes-1.md#vocabularystate) | no |  | Returns only custom medical vocabularies with the specified state. Custom vocabularies are ordered by creation date, with the newest vocabulary first. If you do not include `StateEquals`, all custom medical vocabularies are returned. |
| `NameContains` | string | no | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | Returns only the custom medical vocabularies that contain the specified string. The search is not case sensitive. |

Response (`ListMedicalVocabulariesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Status` | [VocabularyState](shapes-1.md#vocabularystate) |  | Lists all custom medical vocabularies that have the status specified in your request. Custom vocabularies are ordered by creation date, with the newest vocabulary first. |
| `NextToken` | string | length 0..8192; pattern `^.+$` | If `NextToken` is present in your response, it indicates that not all results are displayed. To view the next set of results, copy the string associated with the `NextToken` parameter in your results output, then run your request again including `NextToken` with the value of the copied string. Repeat as needed to view all your results. |
| `Vocabularies` | list<[VocabularyInfo](shapes-1.md#vocabularyinfo)> |  | Provides information about the custom medical vocabularies that match the criteria specified in your request. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `ListTagsForResource`

- Lists all tags associated with the specified transcription job, vocabulary, model, or resource.<br>To learn more about using tags with Amazon Transcribe, refer to [Tagging resources](https://docs.aws.amazon.com/transcribe/latest/dg/tagging.html).
- HTTP: `POST /` with `X-Amz-Target: Transcribe.ListTagsForResource`
- CLI: `aws transcribe list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `transcribe`)
- IAM actions: `transcribe:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..1011; pattern `^arn:aws(-[^:]+)?:transcribe:[a-zA-Z0-9-]*:[0-9]{12}:[a-zA-Z-]*/[0-9a-zA-Z._-]+$` | Returns a list of all tags associated with the specified Amazon Resource Name (ARN). ARNs have the format `arn:partition:service:region:account-id:resource-type/resource-id`.<br>For example, `arn:aws:transcribe:us-west-2:111122223333:transcription-job/transcription-job-name`.<br>Valid values for `resource-type` are: `transcription-job`, `medical-transcription-job`, `vocabulary`, `medical-vocabulary`, `vocabulary-filter`, and `language-model`. |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceArn` | string | length 1..1011; pattern `^arn:aws(-[^:]+)?:transcribe:[a-zA-Z0-9-]*:[0-9]{12}:[a-zA-Z-]*/[0-9a-zA-Z._-]+$` | The Amazon Resource Name (ARN) specified in your request. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | length 1..200 | Lists all tags associated with the given transcription job, vocabulary, model, or resource. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `ListTranscriptionJobs`

- Provides a list of transcription jobs that match the specified criteria. If no criteria are specified, all transcription jobs are returned.<br>To get detailed information about a specific transcription job, use the operation.
- HTTP: `POST /` with `X-Amz-Target: Transcribe.ListTranscriptionJobs`
- CLI: `aws transcribe list-transcription-jobs`
- boto3: `list_transcription_jobs` (client `transcribe`)
- IAM actions: `transcribe:ListTranscriptionJobs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListTranscriptionJobsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [TranscriptionJobStatus](shapes-1.md#transcriptionjobstatus) | no |  | Returns only transcription jobs with the specified status. Jobs are ordered by creation date, with the newest job first. If you do not include `Status`, all transcription jobs are returned. |
| `JobNameContains` | string | no | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | Returns only the transcription jobs that contain the specified string. The search is not case sensitive. |
| `NextToken` | string | no | length 0..8192; pattern `^.+$` | If your `ListTranscriptionJobs` request returns more results than can be displayed, `NextToken` is displayed in the response with an associated string. To get the next page of results, copy this string and repeat your request, including `NextToken` with the value of the copied string. Repeat as needed to view all your results. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of transcription jobs to return in each page of results. If there are fewer results than the value that you specify, only the actual results are returned. If you do not specify a value, a default of 5 is used. |

Response (`ListTranscriptionJobsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Status` | [TranscriptionJobStatus](shapes-1.md#transcriptionjobstatus) |  | Lists all transcription jobs that have the status specified in your request. Jobs are ordered by creation date, with the newest job first. |
| `NextToken` | string | length 0..8192; pattern `^.+$` | If `NextToken` is present in your response, it indicates that not all results are displayed. To view the next set of results, copy the string associated with the `NextToken` parameter in your results output, then run your request again including `NextToken` with the value of the copied string. Repeat as needed to view all your results. |
| `TranscriptionJobSummaries` | list<[TranscriptionJobSummary](shapes-1.md#transcriptionjobsummary)> |  | Provides a summary of information about each result. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `ListVocabularies`

- Provides a list of custom vocabularies that match the specified criteria. If no criteria are specified, all custom vocabularies are returned.<br>To get detailed information about a specific custom vocabulary, use the operation.
- HTTP: `POST /` with `X-Amz-Target: Transcribe.ListVocabularies`
- CLI: `aws transcribe list-vocabularies`
- boto3: `list_vocabularies` (client `transcribe`)
- IAM actions: `transcribe:ListVocabularies`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListVocabulariesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 0..8192; pattern `^.+$` | If your `ListVocabularies` request returns more results than can be displayed, `NextToken` is displayed in the response with an associated string. To get the next page of results, copy this string and repeat your request, including `NextToken` with the value of the copied string. Repeat as needed to view all your results. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of custom vocabularies to return in each page of results. If there are fewer results than the value that you specify, only the actual results are returned. If you do not specify a value, a default of 5 is used. |
| `StateEquals` | [VocabularyState](shapes-1.md#vocabularystate) | no |  | Returns only custom vocabularies with the specified state. Vocabularies are ordered by creation date, with the newest vocabulary first. If you do not include `StateEquals`, all custom medical vocabularies are returned. |
| `NameContains` | string | no | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | Returns only the custom vocabularies that contain the specified string. The search is not case sensitive. |

Response (`ListVocabulariesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Status` | [VocabularyState](shapes-1.md#vocabularystate) |  | Lists all custom vocabularies that have the status specified in your request. Vocabularies are ordered by creation date, with the newest vocabulary first. |
| `NextToken` | string | length 0..8192; pattern `^.+$` | If `NextToken` is present in your response, it indicates that not all results are displayed. To view the next set of results, copy the string associated with the `NextToken` parameter in your results output, then run your request again including `NextToken` with the value of the copied string. Repeat as needed to view all your results. |
| `Vocabularies` | list<[VocabularyInfo](shapes-1.md#vocabularyinfo)> |  | Provides information about the custom vocabularies that match the criteria specified in your request. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `ListVocabularyFilters`

- Provides a list of custom vocabulary filters that match the specified criteria. If no criteria are specified, all custom vocabularies are returned.<br>To get detailed information about a specific custom vocabulary filter, use the operation.
- HTTP: `POST /` with `X-Amz-Target: Transcribe.ListVocabularyFilters`
- CLI: `aws transcribe list-vocabulary-filters`
- boto3: `list_vocabulary_filters` (client `transcribe`)
- IAM actions: `transcribe:ListVocabularyFilters`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListVocabularyFiltersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 0..8192; pattern `^.+$` | If your `ListVocabularyFilters` request returns more results than can be displayed, `NextToken` is displayed in the response with an associated string. To get the next page of results, copy this string and repeat your request, including `NextToken` with the value of the copied string. Repeat as needed to view all your results. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of custom vocabulary filters to return in each page of results. If there are fewer results than the value that you specify, only the actual results are returned. If you do not specify a value, a default of 5 is used. |
| `NameContains` | string | no | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | Returns only the custom vocabulary filters that contain the specified string. The search is not case sensitive. |

Response (`ListVocabularyFiltersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 0..8192; pattern `^.+$` | If `NextToken` is present in your response, it indicates that not all results are displayed. To view the next set of results, copy the string associated with the `NextToken` parameter in your results output, then run your request again including `NextToken` with the value of the copied string. Repeat as needed to view all your results. |
| `VocabularyFilters` | list<[VocabularyFilterInfo](shapes-1.md#vocabularyfilterinfo)> |  | Provides information about the custom vocabulary filters that match the criteria specified in your request. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `StartCallAnalyticsJob`

- Transcribes the audio from a customer service call and applies any additional Request Parameters you choose to include in your request.<br>In addition to many standard transcription features, Call Analytics provides you with call characteristics, call summarization, speaker sentiment, and optional redaction of your text transcript and your audio file. You can also apply custom categories to flag specified conditions. To learn more about these features and insights, refer to [Analyzing call center audio with Call Analytics](https://docs.aws.amazon.com/transcribe/latest/dg/call-analytics.html).<br>If you want to apply categories to your Call Analytics job, you must create them before submitting your job request. Categories cannot be retroactively applied to a job. To create a new category, use the operation. To learn more about Call Analytics categories, see [Creating categories for post-call transcriptions](https://docs.aws.amazon.com/transcribe/latest/dg/tca-categories-batch.html) and [Creating categories for real-time transcriptions](https://docs.aws.amazon.com/transcribe/latest/dg/tca-categories-stream.html).<br>To make a `StartCallAnalyticsJob` request, you must first upload your media file into an Amazon S3 bucket; you can then specify the Amazon S3 location of the file using the `Media` parameter.<br>Job queuing is available for Call Analytics jobs. If you pass a `DataAccessRoleArn` in your request and you exceed your Concurrent Job Limit, your job will automatically be added to a queue to be processed once your concurrent job count is below the limit.<br>You must include the following parameters in your `StartCallAnalyticsJob` request:<br>- `region`: The Amazon Web Services Region where you are making your request. For a list of Amazon Web Services Regions supported with Amazon Transcribe, refer to [Amazon Transcribe endpoints and quotas](https://docs.aws.amazon.com/general/latest/gr/transcribe.html).<br>- `CallAnalyticsJobName`: A custom name that you create for your transcription job that's unique within your Amazon Web Services account.<br>- `Media` (`MediaFileUri` or `RedactedMediaFileUri`): The Amazon S3 location of your media file.<br>Note:<br>With Call Analytics, you can redact the audio contained in your media file by including `RedactedMediaFileUri`, instead of `MediaFileUri`, to specify the location of your input audio. If you choose to redact your audio, you can find your redacted media at the location specified in the `RedactedMediaFileUri` field of your response.
- HTTP: `POST /` with `X-Amz-Target: Transcribe.StartCallAnalyticsJob`
- CLI: `aws transcribe start-call-analytics-job`
- boto3: `start_call_analytics_job` (client `transcribe`)
- IAM actions: `transcribe:StartCallAnalyticsJob`, `transcribe:TagResource`, `iam:PassRole`

Request (`StartCallAnalyticsJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CallAnalyticsJobName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | A unique name, chosen by you, for your Call Analytics job.<br>This name is case sensitive, cannot contain spaces, and must be unique within an Amazon Web Services account. If you try to create a new job with the same name as an existing job, you get a `ConflictException` error. |
| `Media` | [Media](shapes-1.md#media) | yes |  | Describes the Amazon S3 location of the media file you want to use in your Call Analytics request. |
| `OutputLocation` | string | no | length 1..2000; pattern `^(s3://\|http(s*)://).+$` | The Amazon S3 location where you want your Call Analytics transcription output stored. You can use any of the following formats to specify the output location:<br>- s3://DOC-EXAMPLE-BUCKET<br>- s3://DOC-EXAMPLE-BUCKET/my-output-folder/<br>- s3://DOC-EXAMPLE-BUCKET/my-output-folder/my-call-analytics-job.json<br>Unless you specify a file name (option 3), the name of your output file has a default value that matches the name you specified for your transcription job using the `CallAnalyticsJobName` parameter.<br>You can specify a KMS key to encrypt your output using the `OutputEncryptionKMSKeyId` parameter. If you do not specify a KMS key, Amazon Transcribe uses the default Amazon S3 key for server-side encryption.<br>If you do not specify `OutputLocation`, your transcript is placed in a service-managed Amazon S3 bucket and you are provided with a URI to access your transcript. |
| `OutputEncryptionKMSKeyId` | string | no | length 1..2048; pattern `^[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,2048}$` | The Amazon Resource Name (ARN) of a KMS key that you want to use to encrypt your Call Analytics output.<br>KMS key ARNs have the format `arn:partition:kms:region:account:key/key-id`. For example: `arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`. For more information, see [KMS key ARNs](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#key-id-key-ARN).<br>If you do not specify an encryption key, your output is encrypted with the default Amazon S3 key (SSE-S3).<br>Note that the role making the request and the role specified in the `DataAccessRoleArn` request parameter (if present) must have permission to use the specified KMS key. |
| `DataAccessRoleArn` | string | no | length 20..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):iam::[0-9]{0,63}:role/[A-Za-z0-9:_/+=,@.-]{0,1024}$` | The Amazon Resource Name (ARN) of an IAM role that has permissions to access the Amazon S3 bucket that contains your input files. If the role that you specify doesn’t have the appropriate permissions to access the specified Amazon S3 location, your request fails.<br>IAM role ARNs have the format `arn:partition:iam::account:role/role-name-with-path`. For example: `arn:aws:iam::111122223333:role/Admin`.<br>For more information, see [IAM ARNs](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_identifiers.html#identifiers-arns). |
| `Settings` | [CallAnalyticsJobSettings](shapes-1.md#callanalyticsjobsettings) | no |  | Specify additional optional settings in your request, including content redaction; allows you to apply custom language models, vocabulary filters, and custom vocabularies to your Call Analytics job. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 1..200 | Adds one or more custom tags, each in the form of a key:value pair, to a new call analytics job at the time you start this new job.<br>To learn more about using tags with Amazon Transcribe, refer to [Tagging resources](https://docs.aws.amazon.com/transcribe/latest/dg/tagging.html). |
| `ChannelDefinitions` | list<[ChannelDefinition](shapes-1.md#channeldefinition)> | no | length 2..2 | Makes it possible to specify which speaker is on which channel. For example, if your agent is the first participant to speak, you would set `ChannelId` to `0` (to indicate the first channel) and `ParticipantRole` to `AGENT` (to indicate that it's the agent speaking). |

Response (`StartCallAnalyticsJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CallAnalyticsJob` | [CallAnalyticsJob](shapes-1.md#callanalyticsjob) |  | Provides detailed information about the current Call Analytics job, including job status and, if applicable, failure reason. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `StartMedicalScribeJob`

- Transcribes patient-clinician conversations and generates clinical notes.<br>Amazon Web Services HealthScribe automatically provides rich conversation transcripts, identifies speaker roles, classifies dialogues, extracts medical terms, and generates preliminary clinical notes. To learn more about these features, refer to [Amazon Web Services HealthScribe](https://docs.aws.amazon.com/transcribe/latest/dg/health-scribe.html).<br>To make a `StartMedicalScribeJob` request, you must first upload your media file into an Amazon S3 bucket; you can then specify the Amazon S3 location of the file using the `Media` parameter.<br>You must include the following parameters in your `StartMedicalTranscriptionJob` request:<br>- `DataAccessRoleArn`: The ARN of an IAM role with the these minimum permissions: read permission on input file Amazon S3 bucket specified in `Media`, write permission on the Amazon S3 bucket specified in `OutputBucketName`, and full permissions on the KMS key specified in `OutputEncryptionKMSKeyId` (if set). The role should also allow `transcribe.amazonaws.com` to assume it.<br>- `Media` (`MediaFileUri`): The Amazon S3 location of your media file.<br>- `MedicalScribeJobName`: A custom name you create for your MedicalScribe job that is unique within your Amazon Web Services account.<br>- `OutputBucketName`: The Amazon S3 bucket where you want your output files stored.<br>- `Settings`: A `MedicalScribeSettings` object that must set exactly one of `ShowSpeakerLabels` or `ChannelIdentification` to true. If `ShowSpeakerLabels` is true, `MaxSpeakerLabels` must also be set.<br>- `ChannelDefinitions`: A `MedicalScribeChannelDefinitions` array should be set if and only if the `ChannelIdentification` value of `Settings` is set to true.
- HTTP: `POST /` with `X-Amz-Target: Transcribe.StartMedicalScribeJob`
- CLI: `aws transcribe start-medical-scribe-job`
- boto3: `start_medical_scribe_job` (client `transcribe`)
- IAM actions: `transcribe:StartMedicalScribeJob`, `transcribe:TagResource`, `iam:PassRole`

Request (`StartMedicalScribeJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MedicalScribeJobName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | A unique name, chosen by you, for your Medical Scribe job.<br>This name is case sensitive, cannot contain spaces, and must be unique within an Amazon Web Services account. If you try to create a new job with the same name as an existing job, you get a `ConflictException` error. |
| `Media` | [Media](shapes-1.md#media) | yes |  |  |
| `OutputBucketName` | string | yes | length 0..64; pattern `^[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9]$` | The name of the Amazon S3 bucket where you want your Medical Scribe output stored. Do not include the `S3://` prefix of the specified bucket.<br>Note that the role specified in the `DataAccessRoleArn` request parameter must have permission to use the specified location. You can change Amazon S3 permissions using the [Amazon Web Services Management Console](https://console.aws.amazon.com/s3). See also [Permissions Required for IAM User Roles](https://docs.aws.amazon.com/transcribe/latest/dg/security_iam_id-based-policy-examples.html#auth-role-iam-user). |
| `OutputEncryptionKMSKeyId` | string | no | length 1..2048; pattern `^[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,2048}$` | The Amazon Resource Name (ARN) of a KMS key that you want to use to encrypt your Medical Scribe output.<br>KMS key ARNs have the format `arn:partition:kms:region:account:key/key-id`. For example: `arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`. For more information, see [KMS key ARNs](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#key-id-key-ARN).<br>If you do not specify an encryption key, your output is encrypted with the default Amazon S3 key (SSE-S3).<br>Note that the role making the request and the role specified in the `DataAccessRoleArn` request parameter (if present) must have permission to use the specified KMS key. |
| `KMSEncryptionContext` | map<string, string> | no | length 1..10 | A map of plain text, non-secret key:value pairs, known as encryption context pairs, that provide an added layer of security for your data. For more information, see [KMS encryption context](https://docs.aws.amazon.com/transcribe/latest/dg/key-management.html#kms-context) and [Asymmetric keys in KMS](https://docs.aws.amazon.com/transcribe/latest/dg/symmetric-asymmetric.html). |
| `DataAccessRoleArn` | string | yes | length 20..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):iam::[0-9]{0,63}:role/[A-Za-z0-9:_/+=,@.-]{0,1024}$` | The Amazon Resource Name (ARN) of an IAM role that has permissions to access the Amazon S3 bucket that contains your input files, write to the output bucket, and use your KMS key if supplied. If the role that you specify doesn’t have the appropriate permissions your request fails.<br>IAM role ARNs have the format `arn:partition:iam::account:role/role-name-with-path`. For example: `arn:aws:iam::111122223333:role/Admin`.<br>For more information, see [IAM ARNs](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_identifiers.html#identifiers-arns). |
| `Settings` | [MedicalScribeSettings](shapes-1.md#medicalscribesettings) | yes |  | Makes it possible to control how your Medical Scribe job is processed using a `MedicalScribeSettings` object. Specify `ChannelIdentification` if `ChannelDefinitions` are set. Enabled `ShowSpeakerLabels` if `ChannelIdentification` and `ChannelDefinitions` are not set. One and only one of `ChannelIdentification` and `ShowSpeakerLabels` must be set. If `ShowSpeakerLabels` is set, `MaxSpeakerLabels` must also be set. Use `Settings` to specify a vocabulary or vocabulary filter or both using `VocabularyName`, `VocabularyFilterName`. `VocabularyFilterMethod` must be specified if `VocabularyFilterName` is set. |
| `ChannelDefinitions` | list<[MedicalScribeChannelDefinition](shapes-1.md#medicalscribechanneldefinition)> | no | length 2..2 | Makes it possible to specify which speaker is on which channel. For example, if the clinician is the first participant to speak, you would set `ChannelId` of the first `ChannelDefinition` in the list to `0` (to indicate the first channel) and `ParticipantRole` to `CLINICIAN` (to indicate that it's the clinician speaking). Then you would set the `ChannelId` of the second `ChannelDefinition` in the list to `1` (to indicate the second channel) and `ParticipantRole` to `PATIENT` (to indicate that it's the patient speaking). |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 1..200 | Adds one or more custom tags, each in the form of a key:value pair, to the Medical Scribe job.<br>To learn more about using tags with Amazon Transcribe, refer to [Tagging resources](https://docs.aws.amazon.com/transcribe/latest/dg/tagging.html). |
| `MedicalScribeContext` | [MedicalScribeContext](shapes-1.md#medicalscribecontext) | no |  | The `MedicalScribeContext` object that contains contextual information which is used during clinical note generation to add relevant context to the note. |

Response (`StartMedicalScribeJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MedicalScribeJob` | [MedicalScribeJob](shapes-1.md#medicalscribejob) |  | Provides detailed information about the current Medical Scribe job, including job status and, if applicable, failure reason. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `StartMedicalTranscriptionJob`

- Transcribes the audio from a medical dictation or conversation and applies any additional Request Parameters you choose to include in your request.<br>In addition to many standard transcription features, Amazon Transcribe Medical provides you with a robust medical vocabulary and, optionally, content identification, which adds flags to personal health information (PHI). To learn more about these features, refer to [How Amazon Transcribe Medical works](https://docs.aws.amazon.com/transcribe/latest/dg/how-it-works-med.html).<br>To make a `StartMedicalTranscriptionJob` request, you must first upload your media file into an Amazon S3 bucket; you can then specify the Amazon S3 location of the file using the `Media` parameter.<br>You must include the following parameters in your `StartMedicalTranscriptionJob` request:<br>- `region`: The Amazon Web Services Region where you are making your request. For a list of Amazon Web Services Regions supported with Amazon Transcribe, refer to [Amazon Transcribe endpoints and quotas](https://docs.aws.amazon.com/general/latest/gr/transcribe.html).<br>- `MedicalTranscriptionJobName`: A custom name you create for your transcription job that is unique within your Amazon Web Services account.<br>- `Media` (`MediaFileUri`): The Amazon S3 location of your media file.<br>- `LanguageCode`: This must be `en-US`.<br>- `OutputBucketName`: The Amazon S3 bucket where you want your transcript stored. If you want your output stored in a sub-folder of this bucket, you must also include `OutputKey`.<br>- `Specialty`: This must be `PRIMARYCARE`.<br>- `Type`: Choose whether your audio is a conversation or a dictation.
- HTTP: `POST /` with `X-Amz-Target: Transcribe.StartMedicalTranscriptionJob`
- CLI: `aws transcribe start-medical-transcription-job`
- boto3: `start_medical_transcription_job` (client `transcribe`)
- IAM actions: `transcribe:StartMedicalTranscriptionJob`, `transcribe:TagResource`

Request (`StartMedicalTranscriptionJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MedicalTranscriptionJobName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | A unique name, chosen by you, for your medical transcription job. The name that you specify is also used as the default name of your transcription output file. If you want to specify a different name for your transcription output, use the `OutputKey` parameter.<br>This name is case sensitive, cannot contain spaces, and must be unique within an Amazon Web Services account. If you try to create a new job with the same name as an existing job, you get a `ConflictException` error. |
| `LanguageCode` | [LanguageCode](shapes-1.md#languagecode) | yes |  | The language code that represents the language spoken in the input media file. US English (`en-US`) is the only valid value for medical transcription jobs. Any other value you enter for language code results in a `BadRequestException` error. |
| `MediaSampleRateHertz` | integer | no | range 16000..48000 | The sample rate, in hertz, of the audio track in your input media file.<br>If you do not specify the media sample rate, Amazon Transcribe Medical determines it for you. If you specify the sample rate, it must match the rate detected by Amazon Transcribe Medical; if there's a mismatch between the value that you specify and the value detected, your job fails. Therefore, in most cases, it's advised to omit `MediaSampleRateHertz` and let Amazon Transcribe Medical determine the sample rate. |
| `MediaFormat` | [MediaFormat](shapes-1.md#mediaformat) | no |  | Specify the format of your input media file. |
| `Media` | [Media](shapes-1.md#media) | yes |  |  |
| `OutputBucketName` | string | yes | length 0..64; pattern `^[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9]$` | The name of the Amazon S3 bucket where you want your medical transcription output stored. Do not include the `S3://` prefix of the specified bucket.<br>If you want your output to go to a sub-folder of this bucket, specify it using the `OutputKey` parameter; `OutputBucketName` only accepts the name of a bucket.<br>For example, if you want your output stored in `S3://DOC-EXAMPLE-BUCKET`, set `OutputBucketName` to `DOC-EXAMPLE-BUCKET`. However, if you want your output stored in `S3://DOC-EXAMPLE-BUCKET/test-files/`, set `OutputBucketName` to `DOC-EXAMPLE-BUCKET` and `OutputKey` to `test-files/`.<br>Note that Amazon Transcribe must have permission to use the specified location. You can change Amazon S3 permissions using the [Amazon Web Services Management Console](https://console.aws.amazon.com/s3). See also [Permissions Required for IAM User Roles](https://docs.aws.amazon.com/transcribe/latest/dg/security_iam_id-based-policy-examples.html#auth-role-iam-user). |
| `OutputKey` | string | no | length 1..1024; pattern `^[a-zA-Z0-9-_.!*'()/]{1,1024}$` | Use in combination with `OutputBucketName` to specify the output location of your transcript and, optionally, a unique name for your output file. The default name for your transcription output is the same as the name you specified for your medical transcription job (`MedicalTranscriptionJobName`).<br>Here are some examples of how you can use `OutputKey`:<br>- If you specify 'DOC-EXAMPLE-BUCKET' as the `OutputBucketName` and 'my-transcript.json' as the `OutputKey`, your transcription output path is `s3://DOC-EXAMPLE-BUCKET/my-transcript.json`.<br>- If you specify 'my-first-transcription' as the `MedicalTranscriptionJobName`, 'DOC-EXAMPLE-BUCKET' as the `OutputBucketName`, and 'my-transcript' as the `OutputKey`, your transcription output path is `s3://DOC-EXAMPLE-BUCKET/my-transcript/my-first-transcription.json`.<br>- If you specify 'DOC-EXAMPLE-BUCKET' as the `OutputBucketName` and 'test-files/my-transcript.json' as the `OutputKey`, your transcription output path is `s3://DOC-EXAMPLE-BUCKET/test-files/my-transcript.json`.<br>- If you specify 'my-first-transcription' as the `MedicalTranscriptionJobName`, 'DOC-EXAMPLE-BUCKET' as the `OutputBucketName`, and 'test-files/my-transcript' as the `OutputKey`, your transcription output path is `s3://DOC-EXAMPLE-BUCKET/test-files/my-transcript/my-first-transcription.json`.<br>If you specify the name of an Amazon S3 bucket sub-folder that doesn't exist, one is created for you. |
| `OutputEncryptionKMSKeyId` | string | no | length 1..2048; pattern `^[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,2048}$` | The Amazon Resource Name (ARN) of a KMS key that you want to use to encrypt your medical transcription output.<br>KMS key ARNs have the format `arn:partition:kms:region:account:key/key-id`. For example: `arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`. For more information, see [KMS key ARNs](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#key-id-key-ARN).<br>If you do not specify an encryption key, your output is encrypted with the default Amazon S3 key (SSE-S3).<br>Note that the role making the request and the role specified in the `DataAccessRoleArn` request parameter (if present) must have permission to use the specified KMS key. |
| `KMSEncryptionContext` | map<string, string> | no | length 1..10 | A map of plain text, non-secret key:value pairs, known as encryption context pairs, that provide an added layer of security for your data. For more information, see [KMS encryption context](https://docs.aws.amazon.com/transcribe/latest/dg/key-management.html#kms-context) and [Asymmetric keys in KMS](https://docs.aws.amazon.com/transcribe/latest/dg/symmetric-asymmetric.html). |
| `Settings` | [MedicalTranscriptionSetting](shapes-1.md#medicaltranscriptionsetting) | no |  | Specify additional optional settings in your request, including channel identification, alternative transcriptions, and speaker partitioning. You can use that to apply custom vocabularies to your transcription job. |
| `ContentIdentificationType` | [MedicalContentIdentificationType](shapes-1.md#medicalcontentidentificationtype) | no |  | Labels all personal health information (PHI) identified in your transcript. For more information, see [Identifying personal health information (PHI) in a transcription](https://docs.aws.amazon.com/transcribe/latest/dg/phi-id.html). |
| `Specialty` | [Specialty](shapes-1.md#specialty) | yes |  | Specify the predominant medical specialty represented in your media. For batch transcriptions, `PRIMARYCARE` is the only valid value. If you require additional specialties, refer to . |
| `Type` | [Type](shapes-1.md#type) | yes |  | Specify whether your input media contains only one person (`DICTATION`) or contains a conversation between two people (`CONVERSATION`).<br>For example, `DICTATION` could be used for a medical professional wanting to transcribe voice memos; `CONVERSATION` could be used for transcribing the doctor-patient dialogue during the patient's office visit. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 1..200 | Adds one or more custom tags, each in the form of a key:value pair, to a new medical transcription job at the time you start this new job.<br>To learn more about using tags with Amazon Transcribe, refer to [Tagging resources](https://docs.aws.amazon.com/transcribe/latest/dg/tagging.html). |

Response (`StartMedicalTranscriptionJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MedicalTranscriptionJob` | [MedicalTranscriptionJob](shapes-1.md#medicaltranscriptionjob) |  | Provides detailed information about the current medical transcription job, including job status and, if applicable, failure reason. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `StartTranscriptionJob`

- Transcribes the audio from a media file and applies any additional Request Parameters you choose to include in your request.<br>To make a `StartTranscriptionJob` request, you must first upload your media file into an Amazon S3 bucket; you can then specify the Amazon S3 location of the file using the `Media` parameter.<br>You must include the following parameters in your `StartTranscriptionJob` request:<br>- `region`: The Amazon Web Services Region where you are making your request. For a list of Amazon Web Services Regions supported with Amazon Transcribe, refer to [Amazon Transcribe endpoints and quotas](https://docs.aws.amazon.com/general/latest/gr/transcribe.html).<br>- `TranscriptionJobName`: A custom name you create for your transcription job that is unique within your Amazon Web Services account.<br>- `Media` (`MediaFileUri`): The Amazon S3 location of your media file.<br>- One of `LanguageCode`, `IdentifyLanguage`, or `IdentifyMultipleLanguages`: If you know the language of your media file, specify it using the `LanguageCode` parameter; you can find all valid language codes in the [Supported languages](https://docs.aws.amazon.com/transcribe/latest/dg/supported-languages.html) table. If you do not know the languages spoken in your media, use either `IdentifyLanguage` or `IdentifyMultipleLanguages` and let Amazon Transcribe identify the languages for you.
- HTTP: `POST /` with `X-Amz-Target: Transcribe.StartTranscriptionJob`
- CLI: `aws transcribe start-transcription-job`
- boto3: `start_transcription_job` (client `transcribe`)
- IAM actions: `transcribe:StartTranscriptionJob`, `transcribe:TagResource`, `iam:PassRole`

Request (`StartTranscriptionJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TranscriptionJobName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | A unique name, chosen by you, for your transcription job. The name that you specify is also used as the default name of your transcription output file. If you want to specify a different name for your transcription output, use the `OutputKey` parameter.<br>This name is case sensitive, cannot contain spaces, and must be unique within an Amazon Web Services account. If you try to create a new job with the same name as an existing job, you get a `ConflictException` error. |
| `LanguageCode` | [LanguageCode](shapes-1.md#languagecode) | no |  | The language code that represents the language spoken in the input media file.<br>If you're unsure of the language spoken in your media file, consider using `IdentifyLanguage` or `IdentifyMultipleLanguages` to enable automatic language identification.<br>Note that you must include one of `LanguageCode`, `IdentifyLanguage`, or `IdentifyMultipleLanguages` in your request. If you include more than one of these parameters, your transcription job fails.<br>For a list of supported languages and their associated language codes, refer to the [Supported languages](https://docs.aws.amazon.com/transcribe/latest/dg/supported-languages.html) table.<br>Note:<br>To transcribe speech in Modern Standard Arabic (`ar-SA`) in Amazon Web Services GovCloud (US) (US-West, us-gov-west-1), Amazon Web Services GovCloud (US) (US-East, us-gov-east-1), Canada (Calgary, ca-west-1) and Africa (Cape Town, af-south-1), your media file must be encoded at a sample rate of 16,000 Hz or higher. |
| `MediaSampleRateHertz` | integer | no | range 8000..48000 | The sample rate, in hertz, of the audio track in your input media file.<br>If you do not specify the media sample rate, Amazon Transcribe determines it for you. If you specify the sample rate, it must match the rate detected by Amazon Transcribe. If there's a mismatch between the value that you specify and the value detected, your job fails. In most cases, you can omit `MediaSampleRateHertz` and let Amazon Transcribe determine the sample rate. |
| `MediaFormat` | [MediaFormat](shapes-1.md#mediaformat) | no |  | Specify the format of your input media file. |
| `Media` | [Media](shapes-1.md#media) | yes |  | Describes the Amazon S3 location of the media file you want to use in your request. |
| `OutputBucketName` | string | no | length 0..64; pattern `^[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9]$` | The name of the Amazon S3 bucket where you want your transcription output stored. Do not include the `S3://` prefix of the specified bucket.<br>If you want your output to go to a sub-folder of this bucket, specify it using the `OutputKey` parameter; `OutputBucketName` only accepts the name of a bucket.<br>For example, if you want your output stored in `S3://DOC-EXAMPLE-BUCKET`, set `OutputBucketName` to `DOC-EXAMPLE-BUCKET`. However, if you want your output stored in `S3://DOC-EXAMPLE-BUCKET/test-files/`, set `OutputBucketName` to `DOC-EXAMPLE-BUCKET` and `OutputKey` to `test-files/`.<br>Note that Amazon Transcribe must have permission to use the specified location. You can change Amazon S3 permissions using the [Amazon Web Services Management Console](https://console.aws.amazon.com/s3). See also [Permissions Required for IAM User Roles](https://docs.aws.amazon.com/transcribe/latest/dg/security_iam_id-based-policy-examples.html#auth-role-iam-user).<br>If you do not specify `OutputBucketName`, your transcript is placed in a service-managed Amazon S3 bucket and you are provided with a URI to access your transcript. |
| `OutputKey` | string | no | length 1..1024; pattern `^[a-zA-Z0-9-_.!*'()/]{1,1024}$` | Use in combination with `OutputBucketName` to specify the output location of your transcript and, optionally, a unique name for your output file. The default name for your transcription output is the same as the name you specified for your transcription job (`TranscriptionJobName`).<br>Here are some examples of how you can use `OutputKey`:<br>- If you specify 'DOC-EXAMPLE-BUCKET' as the `OutputBucketName` and 'my-transcript.json' as the `OutputKey`, your transcription output path is `s3://DOC-EXAMPLE-BUCKET/my-transcript.json`.<br>- If you specify 'my-first-transcription' as the `TranscriptionJobName`, 'DOC-EXAMPLE-BUCKET' as the `OutputBucketName`, and 'my-transcript' as the `OutputKey`, your transcription output path is `s3://DOC-EXAMPLE-BUCKET/my-transcript/my-first-transcription.json`.<br>- If you specify 'DOC-EXAMPLE-BUCKET' as the `OutputBucketName` and 'test-files/my-transcript.json' as the `OutputKey`, your transcription output path is `s3://DOC-EXAMPLE-BUCKET/test-files/my-transcript.json`.<br>- If you specify 'my-first-transcription' as the `TranscriptionJobName`, 'DOC-EXAMPLE-BUCKET' as the `OutputBucketName`, and 'test-files/my-transcript' as the `OutputKey`, your transcription output path is `s3://DOC-EXAMPLE-BUCKET/test-files/my-transcript/my-first-transcription.json`.<br>If you specify the name of an Amazon S3 bucket sub-folder that doesn't exist, one is created for you. |
| `OutputEncryptionKMSKeyId` | string | no | length 1..2048; pattern `^[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,2048}$` | The Amazon Resource Name (ARN) of a KMS key that you want to use to encrypt your transcription output.<br>KMS key ARNs have the format `arn:partition:kms:region:account:key/key-id`. For example: `arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`. For more information, see [KMS key ARNs](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#key-id-key-ARN).<br>If you do not specify an encryption key, your output is encrypted with the default Amazon S3 key (SSE-S3).<br>Note that the role making the request and the role specified in the `DataAccessRoleArn` request parameter (if present) must have permission to use the specified KMS key. |
| `KMSEncryptionContext` | map<string, string> | no | length 1..10 | A map of plain text, non-secret key:value pairs, known as encryption context pairs, that provide an added layer of security for your data. For more information, see [KMS encryption context](https://docs.aws.amazon.com/transcribe/latest/dg/key-management.html#kms-context) and [Asymmetric keys in KMS](https://docs.aws.amazon.com/transcribe/latest/dg/symmetric-asymmetric.html). |
| `Settings` | [Settings](shapes-1.md#settings) | no |  | Specify additional optional settings in your request, including channel identification, alternative transcriptions, speaker partitioning. You can use that to apply custom vocabularies and vocabulary filters.<br>If you want to include a custom vocabulary or a custom vocabulary filter (or both) with your request but do not want to use automatic language identification, use `Settings` with the `VocabularyName` or `VocabularyFilterName` (or both) sub-parameter.<br>If you're using automatic language identification with your request and want to include a custom language model, a custom vocabulary, or a custom vocabulary filter, use instead the  parameter with the `LanguageModelName`, `VocabularyName` or `VocabularyFilterName` sub-parameters. |
| `ModelSettings` | [ModelSettings](shapes-1.md#modelsettings) | no |  | Specify the custom language model you want to include with your transcription job. If you include `ModelSettings` in your request, you must include the `LanguageModelName` sub-parameter.<br>For more information, see [Custom language models](https://docs.aws.amazon.com/transcribe/latest/dg/custom-language-models.html). |
| `JobExecutionSettings` | [JobExecutionSettings](shapes-1.md#jobexecutionsettings) | no |  | Makes it possible to control how your transcription job is processed. Currently, the only `JobExecutionSettings` modification you can choose is enabling job queueing using the `AllowDeferredExecution` sub-parameter.<br>If you include `JobExecutionSettings` in your request, you must also include the sub-parameters: `AllowDeferredExecution` and `DataAccessRoleArn`. |
| `ContentRedaction` | [ContentRedaction](shapes-1.md#contentredaction) | no |  | Makes it possible to redact specified personally identifiable information (PII) in your transcript. If you use `ContentRedaction`, you must also include the sub-parameters: `RedactionOutput` and `RedactionType`. You can optionally include `PiiEntityTypes` to choose which types of PII you want to redact. If you do not include `PiiEntityTypes` in your request, all PII is redacted. |
| `IdentifyLanguage` | boolean | no |  | Enables automatic language identification in your transcription job request. Use this parameter if your media file contains only one language. If your media contains multiple languages, use `IdentifyMultipleLanguages` instead.<br>If you include `IdentifyLanguage`, you can optionally include a list of language codes, using `LanguageOptions`, that you think may be present in your media file. Including `LanguageOptions` restricts `IdentifyLanguage` to only the language options that you specify, which can improve transcription accuracy.<br>If you want to apply a custom language model, a custom vocabulary, or a custom vocabulary filter to your automatic language identification request, include `LanguageIdSettings` with the relevant sub-parameters (`VocabularyName`, `LanguageModelName`, and `VocabularyFilterName`). If you include `LanguageIdSettings`, also include `LanguageOptions`.<br>Note that you must include one of `LanguageCode`, `IdentifyLanguage`, or `IdentifyMultipleLanguages` in your request. If you include more than one of these parameters, your transcription job fails. |
| `IdentifyMultipleLanguages` | boolean | no |  | Enables automatic multi-language identification in your transcription job request. Use this parameter if your media file contains more than one language. If your media contains only one language, use `IdentifyLanguage` instead.<br>If you include `IdentifyMultipleLanguages`, you can optionally include a list of language codes, using `LanguageOptions`, that you think may be present in your media file. Including `LanguageOptions` restricts `IdentifyLanguage` to only the language options that you specify, which can improve transcription accuracy.<br>If you want to apply a custom vocabulary or a custom vocabulary filter to your automatic language identification request, include `LanguageIdSettings` with the relevant sub-parameters (`VocabularyName` and `VocabularyFilterName`). If you include `LanguageIdSettings`, also include `LanguageOptions`.<br>Note that you must include one of `LanguageCode`, `IdentifyLanguage`, or `IdentifyMultipleLanguages` in your request. If you include more than one of these parameters, your transcription job fails. |
| `LanguageOptions` | list<[LanguageCode](shapes-1.md#languagecode)> | no | length 1.. | You can specify two or more language codes that represent the languages you think may be present in your media. Including more than five is not recommended. If you're unsure what languages are present, do not include this parameter.<br>If you include `LanguageOptions` in your request, you must also include `IdentifyLanguage`.<br>For more information, refer to [Supported languages](https://docs.aws.amazon.com/transcribe/latest/dg/supported-languages.html).<br>To transcribe speech in Modern Standard Arabic (`ar-SA`)in Amazon Web Services GovCloud (US) (US-West, us-gov-west-1), Amazon Web Services GovCloud (US) (US-East, us-gov-east-1), in Canada (Calgary) ca-west-1 and Africa (Cape Town) af-south-1, your media file must be encoded at a sample rate of 16,000 Hz or higher. |
| `Subtitles` | [Subtitles](shapes-1.md#subtitles) | no |  | Produces subtitle files for your input media. You can specify WebVTT (\*.vtt) and SubRip (\*.srt) formats. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 1..200 | Adds one or more custom tags, each in the form of a key:value pair, to a new transcription job at the time you start this new job.<br>To learn more about using tags with Amazon Transcribe, refer to [Tagging resources](https://docs.aws.amazon.com/transcribe/latest/dg/tagging.html). |
| `LanguageIdSettings` | map<[LanguageCode](shapes-1.md#languagecode), [LanguageIdSettings](shapes-1.md#languageidsettings)> | no | length 1..5 | If using automatic language identification in your request and you want to apply a custom language model, a custom vocabulary, or a custom vocabulary filter, include `LanguageIdSettings` with the relevant sub-parameters (`VocabularyName`, `LanguageModelName`, and `VocabularyFilterName`). Note that multi-language identification (`IdentifyMultipleLanguages`) doesn't support custom language models.<br>`LanguageIdSettings` supports two to five language codes. Each language code you include can have an associated custom language model, custom vocabulary, and custom vocabulary filter. The language codes that you specify must match the languages of the associated custom language models, custom vocabularies, and custom vocabulary filters.<br>It's recommended that you include `LanguageOptions` when using `LanguageIdSettings` to ensure that the correct language dialect is identified. For example, if you specify a custom vocabulary that is in `en-US` but Amazon Transcribe determines that the language spoken in your media is `en-AU`, your custom vocabulary is not applied to your transcription. If you include `LanguageOptions` and include `en-US` as the only English language dialect, your custom vocabulary is applied to your transcription.<br>If you want to include a custom language model with your request but do not want to use automatic language identification, use instead the  parameter with the `LanguageModelName` sub-parameter. If you want to include a custom vocabulary or a custom vocabulary filter (or both) with your request but do not want to use automatic language identification, use instead the  parameter with the `VocabularyName` or `VocabularyFilterName` (or both) sub-parameter. |
| `ToxicityDetection` | list<[ToxicityDetectionSettings](shapes-1.md#toxicitydetectionsettings)> | no | length 1..1 | Enables toxic speech detection in your transcript. If you include `ToxicityDetection` in your request, you must also include `ToxicityCategories`.<br>For information on the types of toxic speech Amazon Transcribe can detect, see [Detecting toxic speech](https://docs.aws.amazon.com/transcribe/latest/dg/toxic-language.html). |

Response (`StartTranscriptionJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TranscriptionJob` | [TranscriptionJob](shapes-1.md#transcriptionjob) |  | Provides detailed information about the current transcription job, including job status and, if applicable, failure reason. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `TagResource`

- Adds one or more custom tags, each in the form of a key:value pair, to the specified resource.<br>To learn more about using tags with Amazon Transcribe, refer to [Tagging resources](https://docs.aws.amazon.com/transcribe/latest/dg/tagging.html).
- HTTP: `POST /` with `X-Amz-Target: Transcribe.TagResource`
- CLI: `aws transcribe tag-resource`
- boto3: `tag_resource` (client `transcribe`)
- IAM actions: `transcribe:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..1011; pattern `^arn:aws(-[^:]+)?:transcribe:[a-zA-Z0-9-]*:[0-9]{12}:[a-zA-Z-]*/[0-9a-zA-Z._-]+$` | The Amazon Resource Name (ARN) of the resource you want to tag. ARNs have the format `arn:partition:service:region:account-id:resource-type/resource-id`.<br>For example, `arn:aws:transcribe:us-west-2:111122223333:transcription-job/transcription-job-name`.<br>Valid values for `resource-type` are: `transcription-job`, `medical-transcription-job`, `vocabulary`, `medical-vocabulary`, `vocabulary-filter`, and `language-model`. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | yes | length 1..200 | Adds one or more custom tags, each in the form of a key:value pair, to the specified resource.<br>To learn more about using tags with Amazon Transcribe, refer to [Tagging resources](https://docs.aws.amazon.com/transcribe/latest/dg/tagging.html). |

Response (`TagResourceResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `TranscribeAudio`

- Transcribes a media file and returns the transcript in the same response. There is no job to start and no status to poll.<br>Use `TranscribeAudio` when you already have a complete media file and want the transcript right away. For large files, long audio, or bulk processing, use .<br>You must include the following parameters in your `TranscribeAudio` request:<br>- `Media`: Your audio, either as inline bytes (`MediaBytes`) or as the Amazon S3 location of a media file (`MediaFileUri`).<br>- One of `Language` or `LanguageDetectionMode`: Specify the language of your audio, or have Amazon Transcribe identify it.<br>Your audio must be between 0.5 seconds and 1 hour long. Supported formats are WAV, MP3, FLAC, M4A, MP4, Ogg, WebM, and AMR.<br>If you send your audio in the request (`MediaBytes`), the file can be up to 25 MB. If you provide an Amazon S3 location (`MediaFileUri`), the file can be up to 500 MB.<br>Amazon Transcribe always turns on smart formatting, also known as inverse text normalization (ITN). It writes numbers, dates, currency, and similar items in their usual written form. For example, "one hundred" becomes "100". You can't turn smart formatting off.<br>By default, Amazon Transcribe returns the transcript in `TranscriptResponse`. If you include `OutputConfiguration`, Amazon Transcribe writes the transcript to the Amazon S3 location you specify instead, and the response contains only that location.
- HTTP: `POST /` with `X-Amz-Target: Transcribe.TranscribeAudio`
- CLI: `aws transcribe transcribe-audio`
- boto3: `transcribe_audio` (client `transcribe`)
- IAM actions: `transcribe:TranscribeAudio`

Request (`TranscribeAudioRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Media` | [SyncMedia](shapes-1.md#syncmedia) | yes |  | The audio to transcribe. Specify exactly one of `MediaBytes` or `MediaFileUri`.<br>Audio sent in the request (`MediaBytes`) can be up to 25 MB. Audio in Amazon S3 (`MediaFileUri`) can be up to 500 MB. |
| `Language` | [SyncLanguage](shapes-1.md#synclanguage) | no |  | The language spoken in your audio, as a base language code (for example, `en` or `es`).<br>Include either `Language` or `LanguageDetectionMode` in your request, but not both. |
| `LanguageDetectionMode` | [LanguageDetectionMode](shapes-1.md#languagedetectionmode) | no |  | Enables automatic language identification. Use `IDENTIFY_LANGUAGE` if your audio contains a single language that you don't know in advance.<br>You can optionally include `LanguageOptions` to limit identification to languages you think may be present, which can improve accuracy.<br>Amazon Transcribe returns the identified language, as a locale (for example, `en-US`), in the response metadata.<br>Include either `Language` or `LanguageDetectionMode` in your request, but not both. |
| `LanguageOptions` | list<[SyncLanguage](shapes-1.md#synclanguage)> | no | length 1.. | A list of two or more languages that you think may be present in your audio, as base language codes (for example, `en` and `es`). Each language can appear only once. A list with only one language returns a `BadRequestException`.<br>You can use `LanguageOptions` only with `LanguageDetectionMode`. |
| `ChannelIdentification` | boolean | no |  | Enables channel identification in multi-channel audio. Each channel is transcribed independently, and each item in the transcript is labeled with its channel.<br>Channel identification supports up to two channels. |
| `ShowSpeakerLabels` | boolean | no |  | Enables speaker partitioning (diarization) in your transcript. Speaker partitioning labels the speech from individual speakers in your media file.<br>If you set `ShowSpeakerLabels` to `true`, you must also include `MaxSpeakerLabels`.<br>For more information, see [Partitioning speakers (diarization)](https://docs.aws.amazon.com/transcribe/latest/dg/diarization.html). |
| `MaxSpeakerLabels` | integer | no | range 2..30 | Specify the maximum number of speakers you want to partition in your media.<br>Note that if your media contains more speakers than the specified number, Amazon Transcribe treats multiple speakers as a single speaker.<br>You can set `MaxSpeakerLabels` only if `ShowSpeakerLabels` is `true`. |
| `VocabularySettings` | list<[VocabularySettingsEntry](shapes-1.md#vocabularysettingsentry)> | no | length 1..5 | Custom vocabularies to apply to your transcript, with one entry per language. In each entry, you can reference a custom vocabulary you created or provide phrases inline. All entries must use the same type, either all by name or all inline.<br>If you specify `Language`, include exactly one entry, and its `Language` must match. If you use `LanguageDetectionMode`, you can include one entry for each language in `LanguageOptions`. |
| `VocabularyFilterSettings` | [VocabularyFilterSettings](shapes-1.md#vocabularyfiltersettings) | no |  | Custom vocabulary filters to apply to your transcript, and how to apply them. |
| `ContentRedaction` | [ContentRedaction](shapes-1.md#contentredaction) | no |  | Redacts personally identifiable information (PII) from your transcript. Amazon Transcribe returns the redacted transcript in `RedactedResults`.<br>If you set `RedactionOutput` to `redacted_and_unredacted`, Amazon Transcribe also returns the unredacted transcript in `Results`.<br>In Sync, content redaction has these limits:<br>- Languages: English (`en`), Spanish (`es`), French (`fr`), Italian (`it`), German (`de`), and Portuguese (`pt`).<br>- Language identification: If you use `LanguageDetectionMode`, you must also include `LanguageOptions`, and every language in it must be one of the languages above. A request that has no `LanguageOptions`, or that lists a language that isn't supported, returns a `BadRequestException`.<br>- Regions: Content redaction isn't available in the South America (São Paulo) Region (`sa-east-1`). It's available in the other Amazon Web Services Regions where Sync is available. |
| `OutputConfiguration` | [SyncOutputConfiguration](shapes-1.md#syncoutputconfiguration) | no |  | Writes the transcript to an Amazon S3 location instead of returning it in the response. If you include `OutputConfiguration`, the response contains only the output location.<br>You must have write permission for the location you specify. |

Response (`TranscribeAudioResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OutputConfiguration` | [SyncOutputConfiguration](shapes-1.md#syncoutputconfiguration) |  | The Amazon S3 location where your transcript was written. Present only if you included `OutputConfiguration` in your request. In that case, `TranscriptResponse` isn't returned. |
| `TranscriptResponse` | [TranscriptResponse](shapes-1.md#transcriptresponse) |  | Your transcript and information about your audio. Present only if you didn't include `OutputConfiguration` in your request. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `UntagResource`

- Removes the specified tags from the specified Amazon Transcribe resource.<br>If you include `UntagResource` in your request, you must also include `ResourceArn` and `TagKeys`.
- HTTP: `POST /` with `X-Amz-Target: Transcribe.UntagResource`
- CLI: `aws transcribe untag-resource`
- boto3: `untag_resource` (client `transcribe`)
- IAM actions: `transcribe:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..1011; pattern `^arn:aws(-[^:]+)?:transcribe:[a-zA-Z0-9-]*:[0-9]{12}:[a-zA-Z-]*/[0-9a-zA-Z._-]+$` | The Amazon Resource Name (ARN) of the Amazon Transcribe resource you want to remove tags from. ARNs have the format `arn:partition:service:region:account-id:resource-type/resource-id`.<br>For example, `arn:aws:transcribe:us-west-2:111122223333:transcription-job/transcription-job-name`.<br>Valid values for `resource-type` are: `transcription-job`, `medical-transcription-job`, `vocabulary`, `medical-vocabulary`, `vocabulary-filter`, and `language-model`. |
| `TagKeys` | list<string> | yes | length 1..200 | Removes the specified tag keys from the specified Amazon Transcribe resource. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `UpdateCallAnalyticsCategory`

- Updates the specified Call Analytics category with new rules. Note that the `UpdateCallAnalyticsCategory` operation overwrites all existing rules contained in the specified category. You cannot append additional rules onto an existing category.<br>To create a new category, see .
- HTTP: `POST /` with `X-Amz-Target: Transcribe.UpdateCallAnalyticsCategory`
- CLI: `aws transcribe update-call-analytics-category`
- boto3: `update_call_analytics_category` (client `transcribe`)
- IAM actions: `transcribe:UpdateCallAnalyticsCategory`

Request (`UpdateCallAnalyticsCategoryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CategoryName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | The name of the Call Analytics category you want to update. Category names are case sensitive. |
| `Rules` | list<[Rule](shapes-1.md#rule)> | yes | length 1..20 | The rules used for the updated Call Analytics category. The rules you provide in this field replace the ones that are currently being used in the specified category. |
| `InputType` | [InputType](shapes-1.md#inputtype) | no |  | Choose whether you want to update a real-time or a post-call category. The input type you specify must match the input type specified when the category was created. For example, if you created a category with the `POST_CALL` input type, you must use `POST_CALL` as the input type when updating this category. |

Response (`UpdateCallAnalyticsCategoryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CategoryProperties` | [CategoryProperties](shapes-1.md#categoryproperties) |  | Provides you with the properties of the Call Analytics category you specified in your `UpdateCallAnalyticsCategory` request. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `UpdateLanguageModel`

- Updates the encryption configuration for an existing custom language model. You can use this operation to change the KMS key used to encrypt your model artifacts. The model artifacts are re-encrypted in place. No model training is required.<br>Your custom language model must not be in the `IN_PROGRESS` state when you call this operation. You cannot submit another update while a previous update is in progress. Use to check the current state of your model.<br>Your custom language model remains available for transcription jobs while the update is being processed.
- HTTP: `POST /` with `X-Amz-Target: Transcribe.UpdateLanguageModel`
- CLI: `aws transcribe update-language-model`
- boto3: `update_language_model` (client `transcribe`)
- IAM actions: `transcribe:UpdateLanguageModel`, `iam:PassRole`

Request (`UpdateLanguageModelRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | The name of the custom language model you want to update. Model names are case sensitive. |
| `DataAccessRoleArn` | string | no | length 20..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):iam::[0-9]{0,63}:role/[A-Za-z0-9:_/+=,@.-]{0,1024}$` | The Amazon Resource Name (ARN) of an IAM role. If you include `EncryptionConfiguration` in your request, this role must have permissions to access the specified KMS key. If the role that you specify doesn't have the appropriate permissions, your request fails.<br>IAM role ARNs have the format `arn:partition:iam::account:role/role-name-with-path`. For example: `arn:aws:iam::111122223333:role/Admin`.<br>For more information, see [IAM ARNs](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_identifiers.html#identifiers-arns). |
| `EncryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | no |  | Specifies the new encryption configuration for your custom language model. The model artifacts are re-encrypted in place using the specified KMS key or with an Amazon Web Services owned key if a key is not supplied. |

Response (`UpdateLanguageModelResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ModelName` | string | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | The name of the custom language model that was updated. |
| `ModelStatus` | [ModelStatus](shapes-1.md#modelstatus) |  | The status of the specified custom language model. |
| `LastModifiedTime` | timestamp |  | The date and time the specified custom language model was last modified. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `UpdateMedicalVocabulary`

- Updates an existing custom medical vocabulary with new values. This operation overwrites all existing information with your new values; you cannot append new terms onto an existing custom vocabulary.
- HTTP: `POST /` with `X-Amz-Target: Transcribe.UpdateMedicalVocabulary`
- CLI: `aws transcribe update-medical-vocabulary`
- boto3: `update_medical_vocabulary` (client `transcribe`)
- IAM actions: `transcribe:UpdateMedicalVocabulary`

Request (`UpdateMedicalVocabularyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VocabularyName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | The name of the custom medical vocabulary you want to update. Custom medical vocabulary names are case sensitive. |
| `LanguageCode` | [LanguageCode](shapes-1.md#languagecode) | yes |  | The language code that represents the language of the entries in the custom vocabulary you want to update. US English (`en-US`) is the only language supported with Amazon Transcribe Medical. |
| `VocabularyFileUri` | string | yes | length 1..2000; pattern `^(s3://\|http(s*)://).+$` | The Amazon S3 location of the text file that contains your custom medical vocabulary. The URI must be located in the same Amazon Web Services Region as the resource you're calling.<br>Here's an example URI path: `s3://DOC-EXAMPLE-BUCKET/my-vocab-file.txt` |

Response (`UpdateMedicalVocabularyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VocabularyName` | string | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | The name of the updated custom medical vocabulary. |
| `LanguageCode` | [LanguageCode](shapes-1.md#languagecode) |  | The language code you selected for your custom medical vocabulary. US English (`en-US`) is the only language supported with Amazon Transcribe Medical. |
| `LastModifiedTime` | timestamp |  | The date and time the specified custom medical vocabulary was last updated.<br>Timestamps are in the format `YYYY-MM-DD'T'HH:MM:SS.SSSSSS-UTC`. For example, `2022-05-04T12:32:58.761000-07:00` represents 12:32 PM UTC-7 on May 4, 2022. |
| `VocabularyState` | [VocabularyState](shapes-1.md#vocabularystate) |  | The processing state of your custom medical vocabulary. If the state is `READY`, you can use the custom vocabulary in a `StartMedicalTranscriptionJob` request. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `UpdateVocabulary`

- Updates an existing custom vocabulary with new values. This operation overwrites all existing information with your new values; you cannot append new terms onto an existing custom vocabulary.<br>Your custom vocabulary must be in a terminal state (`READY` or `FAILED`) before you can update it. You must include either `Phrases` or `VocabularyFileUri` in your request.
- HTTP: `POST /` with `X-Amz-Target: Transcribe.UpdateVocabulary`
- CLI: `aws transcribe update-vocabulary`
- boto3: `update_vocabulary` (client `transcribe`)
- IAM actions: `transcribe:UpdateVocabulary`, `iam:PassRole`

Request (`UpdateVocabularyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VocabularyName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | The name of the custom vocabulary you want to update. Custom vocabulary names are case sensitive. |
| `LanguageCode` | [LanguageCode](shapes-1.md#languagecode) | yes |  | The language code that represents the language of the entries in the custom vocabulary you want to update. Each custom vocabulary must contain terms in only one language.<br>A custom vocabulary can only be used to transcribe files in the same language as the custom vocabulary. For example, if you create a custom vocabulary using US English (`en-US`), you can only apply this custom vocabulary to files that contain English audio.<br>For a list of supported languages and their associated language codes, refer to the [Supported languages](https://docs.aws.amazon.com/transcribe/latest/dg/supported-languages.html) table. |
| `Phrases` | list<string> | no |  | Use this parameter if you want to update your custom vocabulary by including all desired terms, as comma-separated values, within your request. The other option for updating your custom vocabulary is to save your entries in a text file and upload them to an Amazon S3 bucket, then specify the location of your file using the `VocabularyFileUri` parameter.<br>Note that if you include `Phrases` in your request, you cannot use `VocabularyFileUri`; you must choose one or the other.<br>Each language has a character set that contains all allowed characters for that specific language. If you use unsupported characters, your custom vocabulary filter request fails. Refer to [Character Sets for Custom Vocabularies](https://docs.aws.amazon.com/transcribe/latest/dg/charsets.html) to get the character set for your language. |
| `VocabularyFileUri` | string | no | length 1..2000; pattern `^(s3://\|http(s*)://).+$` | The Amazon S3 location of the text file that contains your custom vocabulary. The URI must be located in the same Amazon Web Services Region as the resource you're calling.<br>Here's an example URI path: `s3://DOC-EXAMPLE-BUCKET/my-vocab-file.txt`<br>Note that if you include `VocabularyFileUri` in your request, you cannot use the `Phrases` flag; you must choose one or the other. |
| `DataAccessRoleArn` | string | no | length 20..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):iam::[0-9]{0,63}:role/[A-Za-z0-9:_/+=,@.-]{0,1024}$` | The Amazon Resource Name (ARN) of an IAM role that has permissions to access the Amazon S3 bucket that contains your input files (in this case, your custom vocabulary). If you include `EncryptionConfiguration` in your request, this role must also have permissions to access the specified KMS key. If the role that you specify doesn’t have the appropriate permissions, your request fails.<br>IAM role ARNs have the format `arn:partition:iam::account:role/role-name-with-path`. For example: `arn:aws:iam::111122223333:role/Admin`.<br>For more information, see [IAM ARNs](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_identifiers.html#identifiers-arns). |
| `EncryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | no |  | Specifies the encryption configuration for your custom vocabulary. Your vocabulary artifacts are encrypted with the specified KMS key or with an Amazon Web Services owned key if a key is not supplied. |

Response (`UpdateVocabularyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VocabularyName` | string | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | The name of the updated custom vocabulary. |
| `LanguageCode` | [LanguageCode](shapes-1.md#languagecode) |  | The language code you selected for your custom vocabulary. |
| `LastModifiedTime` | timestamp |  | The date and time the specified custom vocabulary was last updated.<br>Timestamps are in the format `YYYY-MM-DD'T'HH:MM:SS.SSSSSS-UTC`. For example, `2022-05-04T12:32:58.761000-07:00` represents 12:32 PM UTC-7 on May 4, 2022. |
| `VocabularyState` | [VocabularyState](shapes-1.md#vocabularystate) |  | The processing state of your custom vocabulary. If the state is `READY`, you can use the custom vocabulary in a `StartTranscriptionJob` request. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `UpdateVocabularyFilter`

- Updates an existing custom vocabulary filter with a new list of words. The new list you provide overwrites all previous entries; you cannot append new terms onto an existing custom vocabulary filter.<br>You must include either `Words` or `VocabularyFilterFileUri` in your request.
- HTTP: `POST /` with `X-Amz-Target: Transcribe.UpdateVocabularyFilter`
- CLI: `aws transcribe update-vocabulary-filter`
- boto3: `update_vocabulary_filter` (client `transcribe`)
- IAM actions: `transcribe:UpdateVocabularyFilter`, `iam:PassRole`

Request (`UpdateVocabularyFilterRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VocabularyFilterName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | The name of the custom vocabulary filter you want to update. Custom vocabulary filter names are case sensitive. |
| `Words` | list<string> | no | length 1.. | Use this parameter if you want to update your custom vocabulary filter by including all desired terms, as comma-separated values, within your request. The other option for updating your vocabulary filter is to save your entries in a text file and upload them to an Amazon S3 bucket, then specify the location of your file using the `VocabularyFilterFileUri` parameter.<br>Note that if you include `Words` in your request, you cannot use `VocabularyFilterFileUri`; you must choose one or the other.<br>Each language has a character set that contains all allowed characters for that specific language. If you use unsupported characters, your custom vocabulary filter request fails. Refer to [Character Sets for Custom Vocabularies](https://docs.aws.amazon.com/transcribe/latest/dg/charsets.html) to get the character set for your language. |
| `VocabularyFilterFileUri` | string | no | length 1..2000; pattern `^(s3://\|http(s*)://).+$` | The Amazon S3 location of the text file that contains your custom vocabulary filter terms. The URI must be located in the same Amazon Web Services Region as the resource you're calling.<br>Here's an example URI path: `s3://DOC-EXAMPLE-BUCKET/my-vocab-filter-file.txt`<br>Note that if you include `VocabularyFilterFileUri` in your request, you cannot use `Words`; you must choose one or the other. |
| `DataAccessRoleArn` | string | no | length 20..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):iam::[0-9]{0,63}:role/[A-Za-z0-9:_/+=,@.-]{0,1024}$` | The Amazon Resource Name (ARN) of an IAM role that has permissions to access the Amazon S3 bucket that contains your input files (in this case, your custom vocabulary filter). If you include `EncryptionConfiguration` in your request, this role must also have permissions to access the specified KMS key. If the role that you specify doesn’t have the appropriate permissions, your request fails.<br>IAM role ARNs have the format `arn:partition:iam::account:role/role-name-with-path`. For example: `arn:aws:iam::111122223333:role/Admin`.<br>For more information, see [IAM ARNs](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_identifiers.html#identifiers-arns). |
| `EncryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | no |  | Specifies the encryption configuration for your custom vocabulary filter. Your vocabulary filter artifacts are encrypted with the specified KMS key or with an Amazon Web Services owned key if a key is not supplied. |

Response (`UpdateVocabularyFilterResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VocabularyFilterName` | string | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | The name of the updated custom vocabulary filter. |
| `LanguageCode` | [LanguageCode](shapes-1.md#languagecode) |  | The language code you selected for your custom vocabulary filter. |
| `LastModifiedTime` | timestamp |  | The date and time the specified custom vocabulary filter was last updated.<br>Timestamps are in the format `YYYY-MM-DD'T'HH:MM:SS.SSSSSS-UTC`. For example, `2022-05-04T12:32:58.761000-07:00` represents 12:32 PM UTC-7 on May 4, 2022. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/transcribe/service/2017-10-26/transcribe-2017-10-26.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_transcribe.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/transcribe/2017-10-26/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/transcribe/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
