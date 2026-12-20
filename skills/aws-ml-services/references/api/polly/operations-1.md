---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/polly/service/2016-06-10/polly-2016-06-10.json
---

# Amazon Polly operations (polly)

## Signature / Usage

Operations of `polly` (sdkId `Polly`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `CreateVoice`

- Creates a custom voice from recordings of a speaker and returns it in `pending` status. Use `GetVoice` to check the status. When the status is `active`, you can use the voice ID in `SynthesizeSpeech`, `StartSpeechSynthesisTask`, and `StartSpeechSynthesisStream`.<br>The `custom-voice-max-count` service quota limits the number of custom voices in your account in each Region. If you reach the quota, the request fails with `ServiceQuotaExceededException`.<br>This operation requires permissions to perform the `polly:CreateVoice` action. You also need `s3:GetObject` permission on each recording that you specify by `S3Url`. If you specify a customer managed key, you also need `kms:DescribeKey`, `kms:GenerateDataKey`, and `kms:Decrypt` permissions on the key. If you specify `Tags`, you also need the `polly:TagResource` permission.
- HTTP: `POST /v1/voices` (success 200)
- CLI: `aws polly create-voice`
- boto3: `create_voice` (client `polly`)
- IAM actions: `polly:CreateVoice`, `polly:TagResource`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `s3:GetObject`, `kms:DescribeKey`, `kms:GenerateDataKey`, `kms:Decrypt`

Request (`CreateVoiceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | body | yes | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | The name of the voice. Use the name to identify the voice in your application. The name can contain letters, digits, hyphens, and underscores, and can be up to 64 characters long. The name doesn't have to be unique. The name isn't the voice ID, which Amazon Polly assigns. |
| `LanguageCode` | [CustomVoiceLanguageCode](shapes-1.md#customvoicelanguagecode) | body | yes |  | The language of the recordings, for example, `en-US`. Amazon Polly doesn't detect the language from the recordings. |
| `TermsAccepted` | boolean | body | yes | model default `false` | Confirms the following two statements:<br>- "I confirm that I have obtained all necessary consents required under any applicable laws and regulations, including biometric privacy laws, from the owner of this voice to clone these voice samples."<br>- "I confirm that I will not use the generated content for any illegal, fraudulent, or harmful purpose and reaffirm my obligation to abide by the AWS Service Terms, Biometric Notice and Consent Terms, AWS Responsible AI Policy, and AWS Acceptable Use Policy."<br>You can read the [AWS Service Terms](https://aws.amazon.com/service-terms/), the [Biometric Notice and Consent Terms](https://aws.amazon.com/legal/biometric-notice-and-consent-terms/), the [AWS Responsible AI Policy](https://aws.amazon.com/ai/responsible-ai/policy/), and the [AWS Acceptable Use Policy](https://aws.amazon.com/aup/) on the Amazon Web Services website.<br>You must set this parameter to `true` to create a voice. Otherwise, the request fails with `ValidationException`. |
| `VoiceCreationData` | [VoiceCreationData](shapes-1.md#voicecreationdata) | body | yes |  | The recordings that Amazon Polly uses to create the voice. |
| `CustomerManagedEncryption` | [CustomerManagedEncryption](shapes-1.md#customermanagedencryption) | body | no |  | The customer managed key that you want Amazon Polly to encrypt the voice with. If you omit this parameter, Amazon Polly encrypts the voice with an Amazon Web Services owned key. |
| `Tags` | map<string, string> | body | no | length 1..200 | The tags that you apply to the voice to help you categorize and organize it. Each tag consists of a key and an optional value, both of which you define. |
| `ClientToken` | string | body | no | length 1..64; pattern `^[!-~]+$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you don't specify a client token, the Amazon Web Services SDKs generate one for you. If you retry a request that succeeded with the same client token and the same parameters, Amazon Polly returns the voice that the first request created and doesn't create a second voice. |

Response (`CreateVoiceOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Voice` | [Voice](shapes-1.md#voice) | body |  | The new voice, in `pending` status. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidTagParameterException`](shapes-1.md#invalidtagparameterexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteLexicon`

- Deletes the specified pronunciation lexicon stored in an Amazon Web Services Region. A lexicon which has been deleted is not available for speech synthesis, nor is it possible to retrieve it using either the `GetLexicon` or `ListLexicon` APIs.<br>For more information, see [Managing Lexicons](https://docs.aws.amazon.com/polly/latest/dg/managing-lexicons.html).
- HTTP: `DELETE /v1/lexicons/{Name}` (success 200)
- CLI: `aws polly delete-lexicon`
- boto3: `delete_lexicon` (client `polly`)
- IAM actions: `polly:DeleteLexicon`

Request (`DeleteLexiconInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | pattern `^[0-9A-Za-z]{1,20}$` | The name of the lexicon to delete. Must be an existing lexicon in the region. |

Response (`DeleteLexiconOutput`):

(no members)

Errors: [`LexiconNotFoundException`](shapes-1.md#lexiconnotfoundexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

Example from the model (`smithy.api#examples` of `DeleteLexicon`, lines 393-400 of the model file, verbatim): To delete a lexicon

```json
          {
            "title": "To delete a lexicon",
            "documentation": "Deletes a specified pronunciation lexicon stored in an AWS Region.",
            "input": {
              "Name": "example"
            },
            "output": {}
          }
```

### `DeleteVoice`

- Deletes a custom voice. `DescribeVoices` and `GetVoice` stop returning the voice immediately. You can't restore a deleted voice.<br>You can delete a voice in `active` or `failed` status. If the voice is in `pending` status, the request fails with `ConflictException`. If no custom voice with the specified ID exists in your account and Region, the request fails with `ResourceNotFoundException`. You can delete the voice even if you disabled its Amazon Web Services KMS key or scheduled it for deletion.<br>This operation requires permissions to perform the `polly:DeleteVoice` action.
- HTTP: `DELETE /v1/voices/{VoiceId}` (success 200)
- CLI: `aws polly delete-voice`
- boto3: `delete_voice` (client `polly`)
- IAM actions: `polly:DeleteVoice`
- Idempotent

Request (`DeleteVoiceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `VoiceId` | string | uri | yes | length 0..32; pattern `^vc-[0-9a-f]+$` | The ID of the custom voice to delete, for example, `vc-9a8fa85dd3`. You can't specify the ARN of the voice. |

Response (`DeleteVoiceOutput`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeVoices`

- Returns the list of voices: the voices that Amazon Polly provides and the custom voices in your account. Each voice speaks a specified language and is identified by an ID. A voice that Amazon Polly provides is either male or female, and its ID is the ASCII version of the voice name.<br>When synthesizing speech (`SynthesizeSpeech`), you provide the voice ID for the voice you want from the list of voices returned by `DescribeVoices`.<br>For example, your news reader application reads news in a specific language, and you want to give users the option to choose the voice. With the `DescribeVoices` operation, you can provide a list of available voices for users to choose from.<br>You can optionally specify a language code to filter the available voices. For example, if you specify `en-US`, the operation returns a list of all available US English voices.<br>The list includes custom voices in every status. For each voice, `Origin` indicates whether Amazon Polly provides the voice or you created it. You can use a custom voice for synthesis only when its status is `active`. A voice in `failed` status stays in the list until you delete it.<br>For a custom voice, `DescribeVoices` returns `Origin`, `Id`, `Name`, `Status`, `LanguageCode`, `LanguageName`, `SupportedEngines`, and `CreationTime`. To get `Arn`, `StatusReason`, `VoiceCreationData`, and `CustomerManagedEncryption`, use `GetVoice`.<br>The `LanguageCode` and `Engine` filters apply to custom voices in the same way as to voices that Amazon Polly provides.<br>This operation requires permissions to perform the `polly:DescribeVoices` action.
- HTTP: `GET /v1/voices` (success 200)
- CLI: `aws polly describe-voices`
- boto3: `describe_voices` (client `polly`)
- IAM actions: `polly:DescribeVoices`

Request (`DescribeVoicesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Engine` | [Engine](shapes-1.md#engine) | query `Engine` | no |  | Specifies the engine (`standard`, `neural`, `long-form` or `generative`) used by Amazon Polly when processing input text for speech synthesis. |
| `LanguageCode` | [LanguageCode](shapes-1.md#languagecode) | query `LanguageCode` | no |  | The language identification tag (ISO 639 code for the language name-ISO 3166 country code) for filtering the list of voices returned. If you don't specify this optional parameter, all available voices are returned. |
| `IncludeAdditionalLanguageCodes` | boolean | query `IncludeAdditionalLanguageCodes` | no | model default `false` | Boolean value indicating whether to return any bilingual voices that use the specified language as an additional language. For instance, if you request all languages that use US English (es-US), and there is an Italian voice that speaks both Italian (it-IT) and US English, that voice will be included if you specify `yes` but not if you specify `no`. |
| `NextToken` | string | query `NextToken` | no | length 0..4096 | An opaque pagination token returned from the previous `DescribeVoices` operation. If present, this indicates where to continue the listing. |

Response (`DescribeVoicesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Voices` | list<[Voice](shapes-1.md#voice)> | body |  | A list of voices with their properties. |
| `NextToken` | string | body | length 0..4096 | The pagination token to use in the next request to continue the listing of voices. `NextToken` is returned only if the response is truncated. |

Errors: [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

Example from the model (`smithy.api#examples` of `DescribeVoices`, lines 509-540 of the model file, verbatim): To describe available voices

```json
          {
            "title": "To describe available voices",
            "documentation": "Returns the list of voices that are available for use when requesting speech synthesis. Displayed languages are those within the specified language code. If no language code is specified, voices for all available languages are displayed.",
            "input": {
              "LanguageCode": "en-GB"
            },
            "output": {
              "Voices": [
                {
                  "Gender": "Female",
                  "Name": "Emma",
                  "LanguageName": "British English",
                  "Id": "Emma",
                  "LanguageCode": "en-GB"
                },
                {
                  "Gender": "Male",
                  "Name": "Brian",
                  "LanguageName": "British English",
                  "Id": "Brian",
                  "LanguageCode": "en-GB"
                },
                {
                  "Gender": "Female",
                  "Name": "Amy",
                  "LanguageName": "British English",
                  "Id": "Amy",
                  "LanguageCode": "en-GB"
                }
              ]
            }
          }
```

### `GetLexicon`

- Returns the content of the specified pronunciation lexicon stored in an Amazon Web Services Region. For more information, see [Managing Lexicons](https://docs.aws.amazon.com/polly/latest/dg/managing-lexicons.html).
- HTTP: `GET /v1/lexicons/{Name}` (success 200)
- CLI: `aws polly get-lexicon`
- boto3: `get_lexicon` (client `polly`)
- IAM actions: `polly:GetLexicon`

Request (`GetLexiconInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | pattern `^[0-9A-Za-z]{1,20}$` | Name of the lexicon. |

Response (`GetLexiconOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Lexicon` | [Lexicon](shapes-1.md#lexicon) | body |  | Lexicon object that provides name and the string content of the lexicon. |
| `LexiconAttributes` | [LexiconAttributes](shapes-1.md#lexiconattributes) | body |  | Metadata of the lexicon, including phonetic alphabetic used, language code, lexicon ARN, number of lexemes defined in the lexicon, and size of lexicon in bytes. |

Errors: [`LexiconNotFoundException`](shapes-1.md#lexiconnotfoundexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `GetSpeechSynthesisTask`

- Retrieves a specific SpeechSynthesisTask object based on its TaskID. This object contains information about the given speech synthesis task, including the status of the task, and a link to the S3 bucket containing the output of the task.
- HTTP: `GET /v1/synthesisTasks/{TaskId}` (success 200)
- CLI: `aws polly get-speech-synthesis-task`
- boto3: `get_speech_synthesis_task` (client `polly`)
- IAM actions: `polly:GetSpeechSynthesisTask`

Request (`GetSpeechSynthesisTaskInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TaskId` | string | uri | yes | pattern `^[a-zA-Z0-9_-]{1,100}$` | The Amazon Polly generated identifier for a speech synthesis task. |

Response (`GetSpeechSynthesisTaskOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SynthesisTask` | [SynthesisTask](shapes-1.md#synthesistask) | body |  | SynthesisTask object that provides information from the requested task, including output format, creation time, task status, and so on. |

Errors: [`InvalidTaskIdException`](shapes-1.md#invalidtaskidexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception), [`SynthesisTaskNotFoundException`](shapes-1.md#synthesistasknotfoundexception)

### `GetVoice`

- Returns the status and properties of a custom voice. Use this operation after `CreateVoice` to check whether the status of the voice is `active` or `failed`. Unlike `DescribeVoices`, `GetVoice` also returns `Arn`, `VoiceCreationData`, `CustomerManagedEncryption`, and `StatusReason`. If no custom voice with the specified ID exists in your account and Region, the request fails with `ResourceNotFoundException`.<br>This operation requires permissions to perform the `polly:GetVoice` action.
- HTTP: `GET /v1/voices/{VoiceId}` (success 200)
- CLI: `aws polly get-voice`
- boto3: `get_voice` (client `polly`)
- IAM actions: `polly:GetVoice`
- Read-only

Request (`GetVoiceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `VoiceId` | string | uri | yes | length 0..32; pattern `^vc-[0-9a-f]+$` | The ID of the custom voice that `CreateVoice` returned, for example, `vc-9a8fa85dd3`. You can't specify the ARN of the voice. |

Response (`GetVoiceOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Voice` | [Voice](shapes-1.md#voice) | body |  | The custom voice. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListLexicons`

- Returns a list of pronunciation lexicons stored in an Amazon Web Services Region. For more information, see [Managing Lexicons](https://docs.aws.amazon.com/polly/latest/dg/managing-lexicons.html).
- HTTP: `GET /v1/lexicons` (success 200)
- CLI: `aws polly list-lexicons`
- boto3: `list_lexicons` (client `polly`)
- IAM actions: `polly:ListLexicons`

Request (`ListLexiconsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | query `NextToken` | no | length 0..4096 | An opaque pagination token returned from previous `ListLexicons` operation. If present, indicates where to continue the list of lexicons. |

Response (`ListLexiconsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Lexicons` | list<[LexiconDescription](shapes-1.md#lexicondescription)> | body |  | A list of lexicon names and attributes. |
| `NextToken` | string | body | length 0..4096 | The pagination token to use in the next request to continue the listing of lexicons. `NextToken` is returned only if the response is truncated. |

Errors: [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

Example from the model (`smithy.api#examples` of `ListLexicons`, lines 1538-1556 of the model file, verbatim): To list all lexicons in a region

```json
          {
            "title": "To list all lexicons in a region",
            "documentation": "Returns a list of pronunciation lexicons stored in an AWS Region.",
            "output": {
              "Lexicons": [
                {
                  "Attributes": {
                    "LanguageCode": "en-US",
                    "LastModified": 1478542980.117,
                    "Alphabet": "ipa",
                    "LexemesCount": 1,
                    "LexiconArn": "arn:aws:polly:us-east-1:123456789012:lexicon/example",
                    "Size": 503
                  },
                  "Name": "example"
                }
              ]
            }
          }
```

### `ListSpeechSynthesisTasks`

- Returns a list of SpeechSynthesisTask objects ordered by their creation date. This operation can filter the tasks by their status, for example, allowing users to list only tasks that are completed.
- HTTP: `GET /v1/synthesisTasks` (success 200)
- CLI: `aws polly list-speech-synthesis-tasks`
- boto3: `list_speech_synthesis_tasks` (client `polly`)
- IAM actions: `polly:ListSpeechSynthesisTasks`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListSpeechSynthesisTasksInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `MaxResults` | no | range 1..100 | Maximum number of speech synthesis tasks returned in a List operation. |
| `NextToken` | string | query `NextToken` | no | length 0..4096 | The pagination token to use in the next request to continue the listing of speech synthesis tasks. |
| `Status` | [TaskStatus](shapes-1.md#taskstatus) | query `Status` | no |  | Status of the speech synthesis tasks returned in a List operation |

Response (`ListSpeechSynthesisTasksOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body | length 0..4096 | An opaque pagination token returned from the previous List operation in this request. If present, this indicates where to continue the listing. |
| `SynthesisTasks` | list<[SynthesisTask](shapes-1.md#synthesistask)> | body |  | List of SynthesisTask objects that provides information from the specified task in the list request, including output format, creation time, task status, and so on. |

Errors: [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception)

### `ListTagsForResource`

- Lists the tags for an Amazon Polly resource.
- HTTP: `GET /v1/listTagsForResource` (success 200)
- CLI: `aws polly list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `polly`)
- IAM actions: `polly:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | query `arn` | yes | length 1..1011 | The Amazon Resource Name (ARN) of the resource to list the tags for. You can tag Amazon Polly lexicons and custom voices. |

Response (`ListTagsForResourceOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Tags` | map<string, string> | body | length 1..200 | The tags for the resource. |

Errors: [`InvalidTagParameterException`](shapes-1.md#invalidtagparameterexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `ListTagsForResource`, lines 1707-1719 of the model file, verbatim): To list the tags on a lexicon

```json
          {
            "title": "To list the tags on a lexicon",
            "documentation": "The following example lists the tags associated with a pronunciation lexicon.",
            "input": {
              "ResourceArn": "arn:aws:polly:us-east-1:111122223333:lexicon/example"
            },
            "output": {
              "Tags": {
                "Project": "Narration",
                "Environment": "Production"
              }
            }
          }
```

### `PutLexicon`

- Stores a pronunciation lexicon in an Amazon Web Services Region. If a lexicon with the same name already exists in the region, it is overwritten by the new lexicon. Lexicon operations have eventual consistency, therefore, it might take some time before the lexicon is available to the SynthesizeSpeech operation.<br>Overwriting a lexicon keeps its existing tags. You can specify tags only when you create a lexicon. If you specify tags for a lexicon that already exists, the request fails with a `ValidationException`. To change the tags of an existing lexicon, use `TagResource` and `UntagResource`.<br>For more information, see [Managing Lexicons](https://docs.aws.amazon.com/polly/latest/dg/managing-lexicons.html).
- HTTP: `PUT /v1/lexicons/{Name}` (success 200)
- CLI: `aws polly put-lexicon`
- boto3: `put_lexicon` (client `polly`)
- IAM actions: `polly:PutLexicon`, `polly:TagResource`

Request (`PutLexiconInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | pattern `^[0-9A-Za-z]{1,20}$` | Name of the lexicon. The name must follow the regular expression format [0-9A-Za-z]{1,20}. That is, the name is a case-sensitive alphanumeric string up to 20 characters long. |
| `Content` | string | body | yes | sensitive | Content of the PLS lexicon as string data. |
| `Tags` | map<string, string> | body | no | length 1..200 | The metadata that you apply to the lexicon to help you categorize and organize it. Each tag consists of a key and an optional value, both of which you define. Tag keys can have a maximum character length of 128 characters, and tag values can have a maximum length of 256 characters. You can't replace the tags of an existing lexicon by overwriting it with PutLexicon. |

Response (`PutLexiconOutput`):

(no members)

Errors: [`InvalidLexiconException`](shapes-1.md#invalidlexiconexception), [`InvalidTagParameterException`](shapes-1.md#invalidtagparameterexception), [`LexiconSizeExceededException`](shapes-1.md#lexiconsizeexceededexception), [`MaxLexemeLengthExceededException`](shapes-1.md#maxlexemelengthexceededexception), [`MaxLexiconsNumberExceededException`](shapes-1.md#maxlexiconsnumberexceededexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception), [`UnsupportedPlsAlphabetException`](shapes-1.md#unsupportedplsalphabetexception), [`UnsupportedPlsLanguageException`](shapes-1.md#unsupportedplslanguageexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `PutLexicon`, lines 3085-3093 of the model file, verbatim): To save a lexicon

```json
          {
            "title": "To save a lexicon",
            "documentation": "Stores a pronunciation lexicon in an AWS Region.",
            "input": {
              "Name": "W3C",
              "Content": "<Lexicon Content>"
            },
            "output": {}
          }
```

### `StartSpeechSynthesisStream`

- Synthesizes UTF-8 input, plain text, or SSML over a bidirectional streaming connection. Specify synthesis parameters in HTTP/2 headers, send text incrementally as events on the input stream, and receive synthesized audio as it becomes available.<br>This operation serves as a bidirectional counterpart to `SynthesizeSpeech`:<br>- [SynthesizeSpeech](https://docs.aws.amazon.com/polly/latest/dg/API_SynthesizeSpeech.html)<br>To use a custom voice, specify its ID in `VoiceId`. The voice must be in `active` status. If the voice is in `pending` or `failed` status, the request fails with `ConflictException`. If no custom voice with the specified ID exists in your account and Region, the request fails with `ResourceNotFoundException`. If the custom voice uses a customer managed key, you need `kms:Decrypt` permission on the key. If you disabled the key or scheduled it for deletion, the request fails with `ValidationException`. If you don't have permission to use the key, the request fails with `AccessDeniedException`. If Amazon Web Services KMS throttles Amazon Polly's request to use the key, the request fails with `ThrottlingException`.
- HTTP: `POST /v1/synthesisStream` (success 200)
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: not listed (botocore 1.44.15 removes the client method `start_speech_synthesis_stream` (client `polly`); see Notes)
- IAM actions: `polly:StartSpeechSynthesisStream`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `kms:Decrypt`

Request (`StartSpeechSynthesisStreamInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Engine` | [Engine](shapes-1.md#engine) | header `x-amzn-Engine` | yes |  | Specifies the engine for Amazon Polly to use when processing input text for speech synthesis. Currently, only the `generative` engine is supported. If you specify a voice that the selected engine doesn't support, Amazon Polly returns an error. |
| `LanguageCode` | [LanguageCode](shapes-1.md#languagecode) | header `x-amzn-LanguageCode` | no |  | An optional parameter that sets the language code for the speech synthesis request. Specify this parameter only when using a bilingual voice. If a bilingual voice is used and no language code is specified, Amazon Polly uses the default language of the bilingual voice. |
| `LexiconNames` | list<string> | header `x-amzn-LexiconNames` | no | length 0..5 | The names of one or more pronunciation lexicons for the service to apply during synthesis. Amazon Polly applies lexicons only when the lexicon language matches the voice language. |
| `OutputFormat` | [OutputFormat](shapes-1.md#outputformat) | header `x-amzn-OutputFormat` | yes |  | The audio format for the synthesized speech. Currently, Amazon Polly does not support JSON speech marks. |
| `SampleRate` | string | header `x-amzn-SampleRate` | no |  | The audio frequency, specified in Hz. |
| `VoiceId` | [VoiceId](shapes-1.md#voiceid) | header `x-amzn-VoiceId` | yes |  | The voice ID to use for the synthesis. To get a list of available voice IDs, use the [DescribeVoices](https://docs.aws.amazon.com/polly/latest/dg/API_DescribeVoices.html) operation. To use a custom voice, specify the voice ID that `CreateVoice` returned, for example, `vc-9a8fa85dd3`. You can't specify the ARN of a voice. |
| `ActionStream` | [StartSpeechSynthesisStreamActionStream](shapes-1.md#startspeechsynthesisstreamactionstream) | payload | no |  | The input event stream that contains text events and stream control events. |

Response (`StartSpeechSynthesisStreamOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `EventStream` | [StartSpeechSynthesisStreamEventStream](shapes-1.md#startspeechsynthesisstreameventstream) | payload |  | The output event stream that contains synthesized audio events and stream status events. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartSpeechSynthesisTask`

- Starts an asynchronous synthesis task by creating a new `SpeechSynthesisTask`. This operation requires all the standard information needed for speech synthesis, plus the name of an Amazon S3 bucket for the service to store the output of the synthesis task and two optional parameters (`OutputS3KeyPrefix` and `SnsTopicArn`). After Amazon Polly creates the synthesis task, the operation returns a `SpeechSynthesisTask` object that includes an identifier for the task and its current status. The `SpeechSynthesisTask` object is available for 72 hours after you start the asynchronous synthesis task.<br>To use a custom voice, specify its ID in `VoiceId`. The voice must be in `active` status. If the voice is in `pending` or `failed` status, the request fails with `ConflictException`. If no custom voice with the specified ID exists in your account and Region, the request fails with `ResourceNotFoundException`. If the custom voice uses a customer managed key, you need `kms:Decrypt` permission on the key. If you disable the key or schedule it for deletion before the task runs, the task fails and `TaskStatusReason` describes the cause.
- HTTP: `POST /v1/synthesisTasks` (success 200)
- CLI: `aws polly start-speech-synthesis-task`
- boto3: `start_speech_synthesis_task` (client `polly`)
- IAM actions: `polly:StartSpeechSynthesisTask`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `kms:Decrypt`

Request (`StartSpeechSynthesisTaskInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Engine` | [Engine](shapes-1.md#engine) | body | no |  | Specifies the engine (`standard`, `neural`, `long-form` or `generative`) for Amazon Polly to use when processing input text for speech synthesis. Using a voice that is not supported for the engine selected will result in an error. |
| `LanguageCode` | [LanguageCode](shapes-1.md#languagecode) | body | no |  | Optional language code for the Speech Synthesis request. This is only necessary if using a bilingual voice, such as Aditi, which can be used for either Indian English (en-IN) or Hindi (hi-IN).<br>If a bilingual voice is used and no language code is specified, Amazon Polly uses the default language of the bilingual voice. The default language for any voice is the one returned by the [DescribeVoices](https://docs.aws.amazon.com/polly/latest/dg/API_DescribeVoices.html) operation for the `LanguageCode` parameter. For example, if no language code is specified, Aditi will use Indian English rather than Hindi. |
| `LexiconNames` | list<string> | body | no | length 0..5 | List of one or more pronunciation lexicon names you want the service to apply during synthesis. Lexicons are applied only if the language of the lexicon is the same as the language of the voice. |
| `OutputFormat` | [OutputFormat](shapes-1.md#outputformat) | body | yes |  | The format in which the returned output will be encoded. For audio stream, this will be mp3, ogg_vorbis, ogg_opus, mu-law, a-law, or pcm. For speech marks, this will be json. |
| `OutputS3BucketName` | string | body | yes | pattern `^[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9]$` | Amazon S3 bucket name to which the output file will be saved. |
| `OutputS3KeyPrefix` | string | body | no | pattern `^[0-9a-zA-Z\/\!\-_\.\*\'\(\):;\$@=+\,\?&]{0,800}$` | The Amazon S3 key prefix for the output speech file. |
| `SampleRate` | string | body | no |  | The audio frequency specified in Hz.<br>The valid values for mp3 and ogg_vorbis are "8000", "16000", "22050", and "24000". The default value for standard voices is "22050". The default value for neural voices is "24000". The default value for long-form voices is "24000". The default value for generative voices is "24000".<br>Valid values for pcm are "8000" and "16000" The default value is "16000".<br>Valid value for ogg_opus is "48000".<br>Valid value for mu-law and a-law is "8000". |
| `SnsTopicArn` | string | body | no | pattern `^arn:aws(-(cn\|iso(-b)?\|us-gov\|eusc))?:sns:[a-z0-9_-]{1,50}:\d{12}:[a-zA-Z0-9_-]{1,251}([a-zA-Z0-9_-]{0,5}\|\.fifo)$` | ARN for the SNS topic optionally used for providing status notification for a speech synthesis task. |
| `SpeechMarkTypes` | list<[SpeechMarkType](shapes-1.md#speechmarktype)> | body | no | length 0..4 | The type of speech marks returned for the input text. |
| `Text` | string | body | yes |  | The input text to synthesize. If you specify ssml as the TextType, follow the SSML format for the input text. |
| `TextType` | [TextType](shapes-1.md#texttype) | body | no |  | Specifies whether the input text is plain text or SSML. The default value is plain text. |
| `VoiceId` | [VoiceId](shapes-1.md#voiceid) | body | yes |  | The voice ID to use for the synthesis. To use a custom voice, specify the voice ID that `CreateVoice` returned, for example, `vc-9a8fa85dd3`. You can't specify the ARN of a voice. |

Response (`StartSpeechSynthesisTaskOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SynthesisTask` | [SynthesisTask](shapes-1.md#synthesistask) | body |  | SynthesisTask object that provides information and attributes about a newly submitted speech synthesis task. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`EngineNotSupportedException`](shapes-1.md#enginenotsupportedexception), [`InvalidS3BucketException`](shapes-1.md#invalids3bucketexception), [`InvalidS3KeyException`](shapes-1.md#invalids3keyexception), [`InvalidSampleRateException`](shapes-1.md#invalidsamplerateexception), [`InvalidSnsTopicArnException`](shapes-1.md#invalidsnstopicarnexception), [`InvalidSsmlException`](shapes-1.md#invalidssmlexception), [`LanguageNotSupportedException`](shapes-1.md#languagenotsupportedexception), [`LexiconNotFoundException`](shapes-1.md#lexiconnotfoundexception), [`MarksNotSupportedForFormatException`](shapes-1.md#marksnotsupportedforformatexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception), [`SsmlMarksNotSupportedForTextTypeException`](shapes-1.md#ssmlmarksnotsupportedfortexttypeexception), [`TextLengthExceededException`](shapes-1.md#textlengthexceededexception)

### `SynthesizeSpeech`

- Synthesizes UTF-8 input, plain text or SSML, to a stream of bytes. SSML input must be valid, well-formed SSML. Some alphabets might not be available with all the voices (for example, Cyrillic might not be read at all by English voices) unless phoneme mapping is used. For more information, see [How it Works](https://docs.aws.amazon.com/polly/latest/dg/how-text-to-speech-works.html).<br>To use a custom voice, specify its ID in `VoiceId`. The voice must be in `active` status. If the voice is in `pending` or `failed` status, the request fails with `ConflictException`. If no custom voice with the specified ID exists in your account and Region, the request fails with `ResourceNotFoundException`.<br>If the custom voice uses a customer managed key, you need `kms:Decrypt` permission on the key. If you disabled the key or scheduled it for deletion, the request fails with `ValidationException`. If you don't have permission to use the key, the request fails with `AccessDeniedException`. If Amazon Web Services KMS throttles Amazon Polly's request to use the key, the request fails with `ThrottlingException`.
- HTTP: `POST /v1/speech` (success 200)
- CLI: `aws polly synthesize-speech`
- boto3: `synthesize_speech` (client `polly`)
- IAM actions: `polly:SynthesizeSpeech`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `kms:Decrypt`

Request (`SynthesizeSpeechInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Engine` | [Engine](shapes-1.md#engine) | body | no |  | Specifies the engine (`standard`, `neural`, `long-form`, or `generative`) for Amazon Polly to use when processing input text for speech synthesis. Provide an engine that is supported by the voice you select. If you don't provide an engine, the standard engine is selected by default. If a chosen voice isn't supported by the standard engine, this will result in an error. For information on Amazon Polly voices and which voices are available for each engine, see [Available Voices](https://docs.aws.amazon.com/polly/latest/dg/voicelist.html). |
| `LanguageCode` | [LanguageCode](shapes-1.md#languagecode) | body | no |  | Optional language code for the Synthesize Speech request. This is only necessary if using a bilingual voice, such as Aditi, which can be used for either Indian English (en-IN) or Hindi (hi-IN).<br>If a bilingual voice is used and no language code is specified, Amazon Polly uses the default language of the bilingual voice. The default language for any voice is the one returned by the [DescribeVoices](https://docs.aws.amazon.com/polly/latest/dg/API_DescribeVoices.html) operation for the `LanguageCode` parameter. For example, if no language code is specified, Aditi will use Indian English rather than Hindi. |
| `LexiconNames` | list<string> | body | no | length 0..5 | List of one or more pronunciation lexicon names you want the service to apply during synthesis. Lexicons are applied only if the language of the lexicon is the same as the language of the voice. For information about storing lexicons, see [PutLexicon](https://docs.aws.amazon.com/polly/latest/dg/API_PutLexicon.html). |
| `OutputFormat` | [OutputFormat](shapes-1.md#outputformat) | body | yes |  | The format in which the returned output will be encoded. For audio stream, this will be mp3, ogg_vorbis, ogg_opus, mu-law, a-law or pcm. For speech marks, this will be json.<br>When pcm is used, the content returned is audio/pcm in a signed 16-bit, 1 channel (mono), little-endian format. |
| `SampleRate` | string | body | no |  | The audio frequency specified in Hz.<br>The valid values for mp3 and ogg_vorbis are "8000", "16000", "22050", "24000", "44100" and "48000". The default value for standard voices is "22050". The default value for neural voices is "24000". The default value for long-form voices is "24000". The default value for generative voices is "24000".<br>Valid values for pcm are "8000" and "16000" The default value is "16000".<br>Valid value for ogg_opus is "48000".<br>Valid value for mu-law and a-law is "8000". |
| `SpeechMarkTypes` | list<[SpeechMarkType](shapes-1.md#speechmarktype)> | body | no | length 0..4 | The type of speech marks returned for the input text. |
| `Text` | string | body | yes |  | Input text to synthesize. If you specify `ssml` as the `TextType`, follow the SSML format for the input text. |
| `TextType` | [TextType](shapes-1.md#texttype) | body | no |  | Specifies whether the input text is plain text or SSML. The default value is plain text. For more information, see [Using SSML](https://docs.aws.amazon.com/polly/latest/dg/ssml.html). |
| `VoiceId` | [VoiceId](shapes-1.md#voiceid) | body | yes |  | The voice ID to use for the synthesis. You can get a list of available voice IDs by calling the [DescribeVoices](https://docs.aws.amazon.com/polly/latest/dg/API_DescribeVoices.html) operation. To use a custom voice, specify the voice ID that `CreateVoice` returned, for example, `vc-9a8fa85dd3`. You can't specify the ARN of a voice. |

Response (`SynthesizeSpeechOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AudioStream` | blob | payload | model default `""` | Stream containing the synthesized speech. |
| `ContentType` | string | header `Content-Type` |  | Specifies the type audio stream. This should reflect the `OutputFormat` parameter in your request.<br>- If you request `mp3` as the `OutputFormat`, the `ContentType` returned is audio/mpeg.<br>- If you request `ogg_vorbis` as the `OutputFormat`, the `ContentType` returned is audio/ogg.<br>- If you request `ogg_opus` as the `OutputFormat`, the `ContentType` returned is audio/ogg.<br>- If you request `pcm` as the `OutputFormat`, the `ContentType` returned is audio/pcm in a signed 16-bit, 1 channel (mono), little-endian format.<br>- If you request `mu-law` as the `OutputFormat`, the `ContentType` returned is audio/mulaw.<br>- If you request `a-law` as the `OutputFormat`, the `ContentType` returned is audio/alaw.<br>- If you request `json` as the `OutputFormat`, the `ContentType` returned is application/x-json-stream. |
| `RequestCharacters` | integer | header `x-amzn-RequestCharacters` | model default `0` | Number of characters synthesized. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`EngineNotSupportedException`](shapes-1.md#enginenotsupportedexception), [`InvalidSampleRateException`](shapes-1.md#invalidsamplerateexception), [`InvalidSsmlException`](shapes-1.md#invalidssmlexception), [`LanguageNotSupportedException`](shapes-1.md#languagenotsupportedexception), [`LexiconNotFoundException`](shapes-1.md#lexiconnotfoundexception), [`MarksNotSupportedForFormatException`](shapes-1.md#marksnotsupportedforformatexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception), [`SsmlMarksNotSupportedForTextTypeException`](shapes-1.md#ssmlmarksnotsupportedfortexttypeexception), [`TextLengthExceededException`](shapes-1.md#textlengthexceededexception)

Example from the model (`smithy.api#examples` of `SynthesizeSpeech`, lines 3933-3951 of the model file, verbatim): To synthesize speech

```json
          {
            "title": "To synthesize speech",
            "documentation": "Synthesizes plain text or SSML into a file of human-like speech.",
            "input": {
              "LexiconNames": [
                "example"
              ],
              "OutputFormat": "mp3",
              "SampleRate": "8000",
              "Text": "All Gaul is divided into three parts",
              "TextType": "text",
              "VoiceId": "Joanna"
            },
            "output": {
              "AudioStream": "TEXT",
              "ContentType": "audio/mpeg",
              "RequestCharacters": 37
            }
          }
```

### `TagResource`

- Adds specified tags to a resource with the specified ARN. Existing tags on a resource are not changed if they are not specified in the request parameters. If you specify a tag key that already exists on the resource, the value in the request replaces the existing value.
- HTTP: `POST /v1/tagResource` (success 200)
- CLI: `aws polly tag-resource`
- boto3: `tag_resource` (client `polly`)
- IAM actions: `polly:TagResource`

Request (`TagResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | body | yes | length 1..1011 | The Amazon Resource Name (ARN) of the resource to add tags to. You can tag Amazon Polly lexicons and custom voices. |
| `Tags` | map<string, string> | body | yes | length 1..200 | The tags to add to the resource, as key-value pairs. Tag keys can have a maximum character length of 128 characters, and tag values can have a maximum length of 256 characters. |

Response (`TagResourceOutput`):

(no members)

Errors: [`InvalidTagParameterException`](shapes-1.md#invalidtagparameterexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `TagResource`, lines 4123-4134 of the model file, verbatim): To add tags to a lexicon

```json
          {
            "title": "To add tags to a lexicon",
            "documentation": "The following example adds the specified tags to a pronunciation lexicon.",
            "input": {
              "ResourceArn": "arn:aws:polly:us-east-1:111122223333:lexicon/example",
              "Tags": {
                "Project": "Narration",
                "Environment": "Production"
              }
            },
            "output": {}
          }
```

### `UntagResource`

- Deletes specified tags from a resource.
- HTTP: `POST /v1/untagResource` (success 200)
- CLI: `aws polly untag-resource`
- boto3: `untag_resource` (client `polly`)
- IAM actions: `polly:UntagResource`

Request (`UntagResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | body | yes | length 1..1011 | The Amazon Resource Name (ARN) of the resource to remove tags from. You can tag Amazon Polly lexicons and custom voices. |
| `TagKeys` | list<string> | body | yes | length 1..200 | The keys of the tags to be removed. |

Response (`UntagResourceOutput`):

(no members)

Errors: [`InvalidTagParameterException`](shapes-1.md#invalidtagparameterexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceFailureException`](shapes-1.md#servicefailureexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `UntagResource`, lines 4401-4411 of the model file, verbatim): To remove tags from a lexicon

```json
          {
            "title": "To remove tags from a lexicon",
            "documentation": "The following example removes the tags with the specified keys from a pronunciation lexicon.",
            "input": {
              "ResourceArn": "arn:aws:polly:us-east-1:111122223333:lexicon/example",
              "TagKeys": [
                "Environment"
              ]
            },
            "output": {}
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/polly/service/2016-06-10/polly-2016-06-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_polly.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/polly/2016-06-10/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- boto3: `StartSpeechSynthesisStream`: botocore 1.44.15 `botocore/handlers.py` (https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/handlers.py) deletes the client method `start_speech_synthesis_stream` when the client class is created (`remove_polly_start_speech_synthesis_stream`, registered for `creating-client-class.polly`; docstring "Operation requires h2 which is currently unsupported in Python"), so the operation is in `service-2.json` but the boto3 client has no such method.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/polly/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
