---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/bedrock-data-automation/service/2023-07-26/bedrock-data-automation-2023-07-26.json
---

# Data Automation for Amazon Bedrock data types (bedrock-data-automation)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `bedrock-data-automation`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/bedrock-data-automation/service/2023-07-26/bedrock-data-automation-2023-07-26.json#L926-L936 (shape `AudioExtractionCategoryTypeConfiguration`, lines 926-936 of the model file, verbatim):

```json
    "com.amazonaws.bedrockdataautomation#AudioExtractionCategoryTypeConfiguration": {
      "type": "structure",
      "members": {
        "transcript": {
          "target": "com.amazonaws.bedrockdataautomation#TranscriptConfiguration"
        }
      },
      "traits": {
        "smithy.api#documentation": "Configuration for different audio extraction category types"
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- This exception is thrown when a request is denied per access permissions

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]+$` |  |

### AudioExtractionCategory

- Kind: structure
- Category of Audio Extraction

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `state` | [State](shapes-1.md#state) | yes |  |  |
| `types` | list<[AudioExtractionCategoryType](shapes-1.md#audioextractioncategorytype)> | no |  |  |
| `typeConfiguration` | [AudioExtractionCategoryTypeConfiguration](shapes-1.md#audioextractioncategorytypeconfiguration) | no |  |  |

### AudioExtractionCategoryType

- Kind: enum

| Value | Description |
|---|---|
| `AUDIO_CONTENT_MODERATION` |  |
| `TRANSCRIPT` |  |
| `TOPIC_CONTENT_MODERATION` |  |

### AudioExtractionCategoryTypeConfiguration

- Kind: structure
- Configuration for different audio extraction category types

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `transcript` | [TranscriptConfiguration](shapes-1.md#transcriptconfiguration) | no |  |  |

### AudioGenerativeOutputLanguage

- Kind: enum
- Configuration for Audio output language

| Value | Description |
|---|---|
| `DEFAULT` |  |
| `EN` |  |

### AudioLanguageConfiguration

- Kind: structure
- Optional configuration for audio language settings

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `inputLanguages` | list<[Language](shapes-1.md#language)> | no |  |  |
| `generativeOutputLanguage` | [AudioGenerativeOutputLanguage](shapes-1.md#audiogenerativeoutputlanguage) | no |  |  |
| `identifyMultipleLanguages` | boolean | no |  | Enable multiple language identification in audio |

### AudioOverrideConfiguration

- Kind: structure
- Override Configuration of Audio

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modalityProcessing` | [ModalityProcessingConfiguration](shapes-1.md#modalityprocessingconfiguration) | no |  |  |
| `languageConfiguration` | [AudioLanguageConfiguration](shapes-1.md#audiolanguageconfiguration) | no |  |  |
| `sensitiveDataConfiguration` | [SensitiveDataConfiguration](shapes-1.md#sensitivedataconfiguration) | no |  |  |

### AudioStandardExtraction

- Kind: structure
- Standard Extraction Configuration of Audio

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `category` | [AudioExtractionCategory](shapes-1.md#audioextractioncategory) | yes |  |  |

### AudioStandardGenerativeField

- Kind: structure
- Standard Generative Field Configuration of Audio

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `state` | [State](shapes-1.md#state) | yes |  |  |
| `types` | list<[AudioStandardGenerativeFieldType](shapes-1.md#audiostandardgenerativefieldtype)> | no |  |  |

### AudioStandardGenerativeFieldType

- Kind: enum

| Value | Description |
|---|---|
| `AUDIO_SUMMARY` |  |
| `IAB` |  |
| `TOPIC_SUMMARY` |  |

### AudioStandardOutputConfiguration

- Kind: structure
- Standard Output Configuration of Audio

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `extraction` | [AudioStandardExtraction](shapes-1.md#audiostandardextraction) | no |  |  |
| `generativeField` | [AudioStandardGenerativeField](shapes-1.md#audiostandardgenerativefield) | no |  |  |

### Blueprint

- Kind: structure
- Contains the information of a Blueprint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `blueprintArn` | string | yes | length ..128; pattern `^arn:aws(\|-cn\|-us-gov):bedrock:[a-zA-Z0-9-]*:(aws\|[0-9]{12}):blueprint/(bedrock-data-automation-public-[a-zA-Z0-9-_]{1,30}\|[a-zA-Z0-9-]{12,36})$` |  |
| `schema` | string | yes | length 1..100000; sensitive |  |
| `type` | [Type](shapes-1.md#type) | yes |  |  |
| `creationTime` | timestamp | yes |  |  |
| `lastModifiedTime` | timestamp | yes |  |  |
| `blueprintName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9-_]+$`; sensitive |  |
| `blueprintVersion` | string | no | length 1..128; pattern `^[0-9]*$` |  |
| `blueprintStage` | [BlueprintStage](shapes-1.md#blueprintstage) | no |  |  |
| `kmsKeyId` | string | no | length 1..2048; pattern `^[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]+$` |  |
| `kmsEncryptionContext` | map<string, string> | no | length 1.. |  |
| `optimizationSamples` | list<[BlueprintOptimizationSample](shapes-1.md#blueprintoptimizationsample)> | no |  |  |
| `optimizationTime` | timestamp | no |  |  |

### BlueprintFilter

- Kind: structure
- Blueprint Filter

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `blueprintArn` | string | yes | length ..128; pattern `^arn:aws(\|-cn\|-us-gov):bedrock:[a-zA-Z0-9-]*:(aws\|[0-9]{12}):blueprint/(bedrock-data-automation-public-[a-zA-Z0-9-_]{1,30}\|[a-zA-Z0-9-]{12,36})$` |  |
| `blueprintVersion` | string | no | length 1..128; pattern `^[0-9]*$` |  |
| `blueprintStage` | [BlueprintStage](shapes-1.md#blueprintstage) | no |  |  |

### BlueprintItem

- Kind: structure
- Blueprint Item

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `blueprintArn` | string | yes | length ..128; pattern `^arn:aws(\|-cn\|-us-gov):bedrock:[a-zA-Z0-9-]*:(aws\|[0-9]{12}):blueprint/(bedrock-data-automation-public-[a-zA-Z0-9-_]{1,30}\|[a-zA-Z0-9-]{12,36})$` |  |
| `blueprintVersion` | string | no | length 1..128; pattern `^[0-9]*$` |  |
| `blueprintStage` | [BlueprintStage](shapes-1.md#blueprintstage) | no |  |  |

### BlueprintOptimizationJobStatus

- Kind: enum
- List of status supported by optimization jobs

| Value | Description |
|---|---|
| `Created` |  |
| `InProgress` |  |
| `Success` |  |
| `ServiceError` |  |
| `ClientError` |  |

### BlueprintOptimizationObject

- Kind: structure
- Structure for single blueprint entity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `blueprintArn` | string | yes | length ..128; pattern `^arn:aws(\|-cn\|-us-gov):bedrock:[a-zA-Z0-9-]*:(aws\|[0-9]{12}):blueprint/(bedrock-data-automation-public-[a-zA-Z0-9-_]{1,30}\|[a-zA-Z0-9-]{12,36})$` | Arn of blueprint. |
| `stage` | [BlueprintStage](shapes-1.md#blueprintstage) | no |  | Stage of blueprint. |

### BlueprintOptimizationOutputConfiguration

- Kind: structure
- Blueprint Optimization Output configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3Object` | [S3Object](shapes-1.md#s3object) | yes |  | S3 object. |

### BlueprintOptimizationSample

- Kind: structure
- Blueprint Recommendation Sample

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `assetS3Object` | [S3Object](shapes-1.md#s3object) | yes |  | S3 Object of the asset |
| `groundTruthS3Object` | [S3Object](shapes-1.md#s3object) | yes |  | Ground truth for the Blueprint and Asset combination |

### BlueprintStage

- Kind: enum
- Stage of the Blueprint

| Value | Description |
|---|---|
| `DEVELOPMENT` |  |
| `LIVE` |  |

### BlueprintStageFilter

- Kind: enum
- Blueprint Stage filter

| Value | Description |
|---|---|
| `DEVELOPMENT` |  |
| `LIVE` |  |
| `ALL` |  |

### BlueprintSummary

- Kind: structure
- Summary of a Blueprint

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `blueprintArn` | string | yes | length ..128; pattern `^arn:aws(\|-cn\|-us-gov):bedrock:[a-zA-Z0-9-]*:(aws\|[0-9]{12}):blueprint/(bedrock-data-automation-public-[a-zA-Z0-9-_]{1,30}\|[a-zA-Z0-9-]{12,36})$` |  |
| `blueprintVersion` | string | no | length 1..128; pattern `^[0-9]*$` |  |
| `blueprintStage` | [BlueprintStage](shapes-1.md#blueprintstage) | no |  |  |
| `blueprintName` | string | no | length 1..128; pattern `^[a-zA-Z0-9-_]+$`; sensitive |  |
| `creationTime` | timestamp | yes |  |  |
| `lastModifiedTime` | timestamp | no |  |  |

### ChannelLabelingConfiguration

- Kind: structure
- Channel labeling configuration

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `state` | [State](shapes-1.md#state) | yes |  |  |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- This exception is thrown when there is a conflict performing an operation

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]+$` |  |

### CustomOutputConfiguration

- Kind: structure
- Custom output configuration

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `blueprints` | list<[BlueprintItem](shapes-1.md#blueprintitem)> | no |  |  |
| `document` | [DocumentCustomOutputConfiguration](shapes-1.md#documentcustomoutputconfiguration) | no |  |  |

### DataAutomationLibrary

- Kind: structure
- Contains the information of a DataAutomationLibrary.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `libraryArn` | string | yes | length ..128; pattern `^arn:aws(\|-cn\|-iso\|-iso-[a-z]\|-us-gov):bedrock:[a-zA-Z0-9-]*:[0-9]{12}:data-automation-library/[a-zA-Z0-9-]{12,36}$` |  |
| `creationTime` | timestamp | yes |  |  |
| `libraryName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9-_]+$`; sensitive |  |
| `libraryDescription` | string | no | length 0..300; pattern `` ^[a-zA-Z0-9\s!"\#\$%'&\(\)\*\+\,\-\./:;=\?@\[\\\]\^_`\{\\|\}~><À-ÖØ-Üßà-öø-üẞ¿¡Œ-œ°£¥₹€§©ª®™¹±-µ✓⑆-⑉฿₽₱₦₣₩₫₺]*$ ``; sensitive |  |
| `status` | [DataAutomationLibraryStatus](shapes-1.md#dataautomationlibrarystatus) | yes |  |  |
| `entityTypes` | list<[EntityTypeInfo](shapes-1.md#entitytypeinfo)> | no |  |  |
| `kmsKeyId` | string | no | length 1..2048; pattern `^[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]+$` |  |
| `kmsEncryptionContext` | map<string, string> | no | length 1.. |  |

### DataAutomationLibraryConfiguration

- Kind: structure
- DataAutomation Library configuration

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `libraries` | list<[DataAutomationLibraryItem](shapes-1.md#dataautomationlibraryitem)> | no | length 0..1 |  |

### DataAutomationLibraryEntitySummary

- Kind: union
- Summarized information about an entity

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `vocabulary` | [VocabularyEntitySummary](shapes-1.md#vocabularyentitysummary) | no |  |  |

### DataAutomationLibraryFilter

- Kind: structure
- Data Automation Library Filter

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `libraryArn` | string | yes | length ..128; pattern `^arn:aws(\|-cn\|-iso\|-iso-[a-z]\|-us-gov):bedrock:[a-zA-Z0-9-]*:[0-9]{12}:data-automation-library/[a-zA-Z0-9-]{12,36}$` |  |

### DataAutomationLibraryIngestionJob

- Kind: structure
- Contains the information of a DataAutomationLibraryIngestionJob

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jobArn` | string | yes | length ..128; pattern `^arn:aws(\|-cn\|-iso\|-iso-[a-z]\|-us-gov):bedrock:[a-zA-Z0-9-]*:[0-9]{12}:data-automation-library-ingestion-job/[a-zA-Z0-9-]{12,36}$` | ARN of the DataAutomationLibraryIngestionJob |
| `creationTime` | timestamp | yes |  | Timestamp when the DataAutomationLibraryIngestionJob was created |
| `entityType` | [EntityType](shapes-1.md#entitytype) | yes |  | The entity type associated with DataAutomationLibraryIngestionJob |
| `operationType` | [LibraryIngestionJobOperationType](shapes-1.md#libraryingestionjoboperationtype) | yes |  | The operation associated with DataAutomationLibraryIngestionJob |
| `jobStatus` | [LibraryIngestionJobStatus](shapes-1.md#libraryingestionjobstatus) | yes |  | The status of the DataAutomationLibraryIngestionJob |
| `outputConfiguration` | [OutputConfiguration](shapes-1.md#outputconfiguration) | yes |  | Output configuration of DataAutomationLibraryIngestionJob |
| `completionTime` | timestamp | no |  | Timestamp when the DataAutomationLibraryIngestionJob was completed |
| `errorMessage` | string | no |  | Error message |
| `errorType` | string | no |  | Error type |

### DataAutomationLibraryIngestionJobSummary

- Kind: structure
- Summary of a DataAutomationLibraryIngestionJob

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jobArn` | string | yes | length ..128; pattern `^arn:aws(\|-cn\|-iso\|-iso-[a-z]\|-us-gov):bedrock:[a-zA-Z0-9-]*:[0-9]{12}:data-automation-library-ingestion-job/[a-zA-Z0-9-]{12,36}$` |  |
| `jobStatus` | [LibraryIngestionJobStatus](shapes-1.md#libraryingestionjobstatus) | yes |  |  |
| `entityType` | [EntityType](shapes-1.md#entitytype) | yes |  |  |
| `operationType` | [LibraryIngestionJobOperationType](shapes-1.md#libraryingestionjoboperationtype) | yes |  |  |
| `creationTime` | timestamp | yes |  |  |
| `completionTime` | timestamp | no |  |  |

### DataAutomationLibraryItem

- Kind: structure
- DataAutomationLibrary Item

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `libraryArn` | string | yes | length ..128; pattern `^arn:aws(\|-cn\|-iso\|-iso-[a-z]\|-us-gov):bedrock:[a-zA-Z0-9-]*:[0-9]{12}:data-automation-library/[a-zA-Z0-9-]{12,36}$` |  |

### DataAutomationLibraryStatus

- Kind: enum
- Status of DataAutomationLibrary

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `DELETING` |  |

### DataAutomationLibrarySummary

- Kind: structure
- Summary of a DataAutomationLibrary

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `libraryArn` | string | yes | length ..128; pattern `^arn:aws(\|-cn\|-iso\|-iso-[a-z]\|-us-gov):bedrock:[a-zA-Z0-9-]*:[0-9]{12}:data-automation-library/[a-zA-Z0-9-]{12,36}$` |  |
| `libraryName` | string | no | length 1..128; pattern `^[a-zA-Z0-9-_]+$`; sensitive |  |
| `creationTime` | timestamp | yes |  |  |

### DataAutomationProject

- Kind: structure
- Contains the information of a DataAutomationProject.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `projectArn` | string | yes | length ..128; pattern `^arn:aws(\|-cn\|-us-gov):bedrock:[a-zA-Z0-9-]*:(aws\|[0-9]{12}):data-automation-project/[a-zA-Z0-9-]{12,36}$` |  |
| `creationTime` | timestamp | yes |  |  |
| `lastModifiedTime` | timestamp | yes |  |  |
| `projectName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9-_]+$`; sensitive |  |
| `projectStage` | [DataAutomationProjectStage](shapes-1.md#dataautomationprojectstage) | no |  |  |
| `projectType` | [DataAutomationProjectType](shapes-1.md#dataautomationprojecttype) | no |  |  |
| `projectDescription` | string | no | length 0..300; sensitive |  |
| `standardOutputConfiguration` | [StandardOutputConfiguration](shapes-1.md#standardoutputconfiguration) | no |  |  |
| `customOutputConfiguration` | [CustomOutputConfiguration](shapes-1.md#customoutputconfiguration) | no |  |  |
| `overrideConfiguration` | [OverrideConfiguration](shapes-1.md#overrideconfiguration) | no |  |  |
| `dataAutomationLibraryConfiguration` | [DataAutomationLibraryConfiguration](shapes-1.md#dataautomationlibraryconfiguration) | no |  |  |
| `status` | [DataAutomationProjectStatus](shapes-1.md#dataautomationprojectstatus) | yes |  |  |
| `kmsKeyId` | string | no | length 1..2048; pattern `^[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]+$` |  |
| `kmsEncryptionContext` | map<string, string> | no | length 1.. |  |

### DataAutomationProjectFilter

- Kind: structure
- Data Automation Project Filter

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `projectArn` | string | yes | length ..128; pattern `^arn:aws(\|-cn\|-us-gov):bedrock:[a-zA-Z0-9-]*:(aws\|[0-9]{12}):data-automation-project/[a-zA-Z0-9-]{12,36}$` |  |
| `projectStage` | [DataAutomationProjectStage](shapes-1.md#dataautomationprojectstage) | no |  |  |

### DataAutomationProjectStage

- Kind: enum
- Stage of the Project

| Value | Description |
|---|---|
| `DEVELOPMENT` |  |
| `LIVE` |  |

### DataAutomationProjectStageFilter

- Kind: enum
- Project Stage filter

| Value | Description |
|---|---|
| `DEVELOPMENT` |  |
| `LIVE` |  |
| `ALL` |  |

### DataAutomationProjectStatus

- Kind: enum
- Status of Data Automation Project

| Value | Description |
|---|---|
| `COMPLETED` |  |
| `IN_PROGRESS` |  |
| `FAILED` |  |

### DataAutomationProjectSummary

- Kind: structure
- Summary of a DataAutomationProject

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `projectArn` | string | yes | length ..128; pattern `^arn:aws(\|-cn\|-us-gov):bedrock:[a-zA-Z0-9-]*:(aws\|[0-9]{12}):data-automation-project/[a-zA-Z0-9-]{12,36}$` |  |
| `projectStage` | [DataAutomationProjectStage](shapes-1.md#dataautomationprojectstage) | no |  |  |
| `projectType` | [DataAutomationProjectType](shapes-1.md#dataautomationprojecttype) | no |  |  |
| `projectName` | string | no | length 1..128; pattern `^[a-zA-Z0-9-_]+$`; sensitive |  |
| `creationTime` | timestamp | yes |  |  |

### DataAutomationProjectType

- Kind: enum
- Type of the DataAutomationProject

| Value | Description |
|---|---|
| `ASYNC` |  |
| `SYNC` |  |

### DeleteEntitiesInfo

- Kind: structure
- Input for entities needed to be deleted

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `entityIds` | list<string> | yes | length 1..1000 |  |

### DesiredModality

- Kind: enum
- Desired Modality types

| Value | Description |
|---|---|
| `IMAGE` |  |
| `DOCUMENT` |  |
| `AUDIO` |  |
| `VIDEO` |  |

### DocumentBoundingBox

- Kind: structure
- Bounding Box Configuration of Document Extraction

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `state` | [State](shapes-1.md#state) | yes |  |  |

### DocumentCustomOutputConfiguration

- Kind: structure
- Custom Configuration of Document

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `fallbackBlueprints` | list<[BlueprintItem](shapes-1.md#blueprintitem)> | no | length 0..1 |  |

### DocumentExtractionGranularity

- Kind: structure
- Granularity of Document Extraction

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `types` | list<[DocumentExtractionGranularityType](shapes-1.md#documentextractiongranularitytype)> | no |  |  |

### DocumentExtractionGranularityType

- Kind: enum

| Value | Description |
|---|---|
| `DOCUMENT` |  |
| `PAGE` |  |
| `ELEMENT` |  |
| `WORD` |  |
| `LINE` |  |

### DocumentOutputAdditionalFileFormat

- Kind: structure
- Additional File Format of Document Output

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `state` | [State](shapes-1.md#state) | yes |  |  |

### DocumentOutputFormat

- Kind: structure
- Output Format of Document

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `textFormat` | [DocumentOutputTextFormat](shapes-1.md#documentoutputtextformat) | yes |  |  |
| `additionalFileFormat` | [DocumentOutputAdditionalFileFormat](shapes-1.md#documentoutputadditionalfileformat) | yes |  |  |

### DocumentOutputTextFormat

- Kind: structure
- Text Format of Document Output

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `types` | list<[DocumentOutputTextFormatType](shapes-1.md#documentoutputtextformattype)> | no |  |  |

### DocumentOutputTextFormatType

- Kind: enum

| Value | Description |
|---|---|
| `PLAIN_TEXT` |  |
| `MARKDOWN` |  |
| `HTML` |  |
| `CSV` |  |

### DocumentOverrideConfiguration

- Kind: structure
- Override Configuration of Document

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `splitter` | [SplitterConfiguration](shapes-1.md#splitterconfiguration) | no |  |  |
| `modalityProcessing` | [ModalityProcessingConfiguration](shapes-1.md#modalityprocessingconfiguration) | no |  |  |
| `sensitiveDataConfiguration` | [SensitiveDataConfiguration](shapes-1.md#sensitivedataconfiguration) | no |  |  |

### DocumentStandardExtraction

- Kind: structure
- Standard Extraction Configuration of Document

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `granularity` | [DocumentExtractionGranularity](shapes-1.md#documentextractiongranularity) | yes |  |  |
| `boundingBox` | [DocumentBoundingBox](shapes-1.md#documentboundingbox) | yes |  |  |

### DocumentStandardGenerativeField

- Kind: structure
- Standard Generative Field Configuration of Document

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `state` | [State](shapes-1.md#state) | yes |  |  |

### DocumentStandardOutputConfiguration

- Kind: structure
- Standard Output Configuration of Document

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `extraction` | [DocumentStandardExtraction](shapes-1.md#documentstandardextraction) | no |  |  |
| `generativeField` | [DocumentStandardGenerativeField](shapes-1.md#documentstandardgenerativefield) | no |  |  |
| `outputFormat` | [DocumentOutputFormat](shapes-1.md#documentoutputformat) | no |  |  |

### EncryptionConfiguration

- Kind: structure
- KMS Encryption Configuration

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `kmsKeyId` | string | yes | length 1..2048; pattern `^[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]+$` |  |
| `kmsEncryptionContext` | map<string, string> | no | length 1.. |  |

### EntityDetails

- Kind: union
- Detailed information about an entity

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `vocabulary` | [VocabularyEntity](shapes-1.md#vocabularyentity) | no |  |  |

### EntityType

- Kind: enum
- Entity types supported in DataAutomationLibraries

| Value | Description |
|---|---|
| `VOCABULARY` |  |

### EntityTypeInfo

- Kind: structure
- Information about an entity type in the DataAutomationLibrary

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `entityType` | [EntityType](shapes-1.md#entitytype) | yes |  |  |
| `entityMetadata` | string | no |  |  |

### EventBridgeConfiguration

- Kind: structure
- Event bridge configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventBridgeEnabled` | boolean | yes |  | Event bridge flag. |

### ImageBoundingBox

- Kind: structure
- Bounding Box Configuration of Image Extraction

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `state` | [State](shapes-1.md#state) | yes |  |  |

### ImageExtractionCategory

- Kind: structure
- Category of Image Extraction

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `state` | [State](shapes-1.md#state) | yes |  |  |
| `types` | list<[ImageExtractionCategoryType](shapes-1.md#imageextractioncategorytype)> | no |  |  |

### ImageExtractionCategoryType

- Kind: enum

| Value | Description |
|---|---|
| `CONTENT_MODERATION` |  |
| `TEXT_DETECTION` |  |
| `LOGOS` |  |

### ImageOverrideConfiguration

- Kind: structure
- Override Configuration of Image

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modalityProcessing` | [ModalityProcessingConfiguration](shapes-1.md#modalityprocessingconfiguration) | no |  |  |
| `sensitiveDataConfiguration` | [SensitiveDataConfiguration](shapes-1.md#sensitivedataconfiguration) | no |  |  |

### ImageStandardExtraction

- Kind: structure
- Standard Extraction Configuration of Image

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `category` | [ImageExtractionCategory](shapes-1.md#imageextractioncategory) | yes |  |  |
| `boundingBox` | [ImageBoundingBox](shapes-1.md#imageboundingbox) | yes |  |  |

### ImageStandardGenerativeField

- Kind: structure
- Standard Generative Field Configuration of Image

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `state` | [State](shapes-1.md#state) | yes |  |  |
| `types` | list<[ImageStandardGenerativeFieldType](shapes-1.md#imagestandardgenerativefieldtype)> | no |  |  |

### ImageStandardGenerativeFieldType

- Kind: enum

| Value | Description |
|---|---|
| `IMAGE_SUMMARY` |  |
| `IAB` |  |

### ImageStandardOutputConfiguration

- Kind: structure
- Standard Output Configuration of Image

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `extraction` | [ImageStandardExtraction](shapes-1.md#imagestandardextraction) | no |  |  |
| `generativeField` | [ImageStandardGenerativeField](shapes-1.md#imagestandardgenerativefield) | no |  |  |

### InlinePayload

- Kind: union
- Input payload structure definition

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `upsertEntitiesInfo` | list<[UpsertEntityInfo](shapes-1.md#upsertentityinfo)> | no | length 1..10 |  |
| `deleteEntitiesInfo` | [DeleteEntitiesInfo](shapes-1.md#deleteentitiesinfo) | no |  |  |

### InputConfiguration

- Kind: structure
- Input configuration for DataAutomationLibraryIngestionJob

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3Object` | [S3Object](shapes-1.md#s3object) | no |  | S3 object |
| `inlinePayload` | [InlinePayload](shapes-1.md#inlinepayload) | no |  | Input Payload |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- This exception is thrown if there was an unexpected error during processing of request

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]+$` |  |

### Language

- Kind: enum
- Supported input languages

| Value | Description |
|---|---|
| `EN` |  |
| `DE` |  |
| `ES` |  |
| `FR` |  |
| `IT` |  |
| `PT` |  |
| `JA` |  |
| `KO` |  |
| `CN` |  |
| `TW` |  |
| `HK` |  |

### LibraryIngestionJobOperationType

- Kind: enum
- DataAutomationLibraryIngestionJob operation type

| Value | Description |
|---|---|
| `UPSERT` |  |
| `DELETE` |  |

### LibraryIngestionJobStatus

- Kind: enum
- Status of DataAutomationLibraryIngestionJob

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `COMPLETED` |  |
| `COMPLETED_WITH_ERRORS` |  |
| `FAILED` |  |

### ModalityProcessingConfiguration

- Kind: structure
- Configuration to enable/disable processing of modality

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `state` | [State](shapes-1.md#state) | no |  |  |

### ModalityRoutingConfiguration

- Kind: structure
- Configuration for routing file type to desired modality

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jpeg` | [DesiredModality](shapes-1.md#desiredmodality) | no |  |  |
| `png` | [DesiredModality](shapes-1.md#desiredmodality) | no |  |  |
| `mp4` | [DesiredModality](shapes-1.md#desiredmodality) | no |  |  |
| `mov` | [DesiredModality](shapes-1.md#desiredmodality) | no |  |  |

### NotificationConfiguration

- Kind: structure
- Notification configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventBridgeConfiguration` | [EventBridgeConfiguration](shapes-1.md#eventbridgeconfiguration) | yes |  | Event bridge configuration. |

### OutputConfiguration

- Kind: structure
- Output configuration for DataAutomationLibraryIngestionJob

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3Uri` | string | yes | length 1..1024; pattern `^s3://[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9](/.*)?$` | S3 Uri |

### OverrideConfiguration

- Kind: structure
- Override configuration

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `document` | [DocumentOverrideConfiguration](shapes-1.md#documentoverrideconfiguration) | no |  |  |
| `image` | [ImageOverrideConfiguration](shapes-1.md#imageoverrideconfiguration) | no |  |  |
| `video` | [VideoOverrideConfiguration](shapes-1.md#videooverrideconfiguration) | no |  |  |
| `audio` | [AudioOverrideConfiguration](shapes-1.md#audiooverrideconfiguration) | no |  |  |
| `modalityRouting` | [ModalityRoutingConfiguration](shapes-1.md#modalityroutingconfiguration) | no |  |  |

### PIIEntitiesConfiguration

- Kind: structure
- Configuration for PII entities detection and redaction

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `piiEntityTypes` | list<[PIIEntityType](shapes-1.md#piientitytype)> | no | length 1..32 | Types of PII entities to detect |
| `redactionMaskMode` | [PIIRedactionMaskMode](shapes-1.md#piiredactionmaskmode) | no |  | Mode for redacting detected PII |

### PIIEntityType

- Kind: enum
- Types of PII entities that can be detected, we will support every types that Guardrails can support

| Value | Description |
|---|---|
| `ALL` | All supported PII entity types |
| `ADDRESS` | A physical address, such as '100 Main Street, Anytown, USA' or 'Suite #12, Building 123' |
| `AGE` | An individual's age, including the quantity and unit of time |
| `NAME` | An individual's name. Does not include titles such as Dr., Mr., Mrs., or Miss |
| `EMAIL` | An email address, such as marymajor@email.com |
| `PHONE` | A phone number. Also includes fax and pager numbers |
| `USERNAME` | A user name that identifies an account, such as a login name, screen name, nick name, or handle |
| `PASSWORD` | An alphanumeric string that is used as a password |
| `DRIVER_ID` | The number assigned to a driver's license |
| `LICENSE_PLATE` | A license plate for a vehicle issued by the state or country where the vehicle is registered |
| `VEHICLE_IDENTIFICATION_NUMBER` | A Vehicle Identification Number (VIN) that uniquely identifies a vehicle |
| `CREDIT_DEBIT_CARD_CVV` | A three-digit card verification code (CVV) for VISA, MasterCard, and Discover cards, or four-digit for American Express |
| `CREDIT_DEBIT_CARD_EXPIRY` | The expiration date for a credit or debit card |
| `CREDIT_DEBIT_CARD_NUMBER` | The number for a credit or debit card |
| `PIN` | A four-digit personal identification number (PIN) |
| `INTERNATIONAL_BANK_ACCOUNT_NUMBER` | An International Bank Account Number with specific formats for each country |
| `SWIFT_CODE` | A SWIFT code - standard format of Bank Identifier Code (BIC) |
| `IP_ADDRESS` | An IPv4 address, such as 198.51.100.0 |
| `MAC_ADDRESS` | A media access control (MAC) address - unique identifier for network interface controller |
| `URL` | A web address, such as www.example.com |
| `AWS_ACCESS_KEY` | A unique identifier associated with AWS secret access key |
| `AWS_SECRET_KEY` | A unique identifier associated with AWS access key for signing programmatic requests |
| `US_BANK_ACCOUNT_NUMBER` | A US bank account number, typically 10 to 12 digits long |
| `US_BANK_ROUTING_NUMBER` | A US bank account routing number, typically nine digits long |
| `US_INDIVIDUAL_TAX_IDENTIFICATION_NUMBER` | A US Individual Taxpayer Identification Number (ITIN) |
| `US_PASSPORT_NUMBER` | A US passport number, ranging from six to nine alphanumeric characters |
| `US_SOCIAL_SECURITY_NUMBER` | A US Social Security Number (SSN) - nine-digit number for US citizens and residents |
| `CA_HEALTH_NUMBER` | A Canadian Health Service Number - 10-digit unique identifier for healthcare benefits |
| `CA_SOCIAL_INSURANCE_NUMBER` | A Canadian Social Insurance Number (SIN) - nine-digit unique identifier |
| `UK_NATIONAL_HEALTH_SERVICE_NUMBER` | A UK National Health Service Number - 10-17 digit number |
| `UK_NATIONAL_INSURANCE_NUMBER` | A UK National Insurance Number (NINO) for accessing National Insurance benefits |
| `UK_UNIQUE_TAXPAYER_REFERENCE_NUMBER` | A UK Unique Taxpayer Reference (UTR) - 10-digit number identifying taxpayer or business |

### PIIRedactionMaskMode

- Kind: enum
- Mode for redacting detected PII

| Value | Description |
|---|---|
| `PII` | Replace with generic PII marker [PII] |
| `ENTITY_TYPE` | Replace with specific entity type marker, e.g. [NAME]/[SSN] etc. |

### Phrase

- Kind: structure
- Phrase structure for vocabulary

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | yes | length 1..256; pattern `.+`; sensitive |  |
| `displayAsText` | string | no | length 1..256; pattern `.+`; sensitive |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- This exception is thrown when a resource referenced by the operation does not exist

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]+$` |  |

### ResourceOwner

- Kind: enum
- Resource Owner

| Value | Description |
|---|---|
| `SERVICE` |  |
| `ACCOUNT` |  |

### S3Object

- Kind: structure
- S3 object

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3Uri` | string | yes | length 1..1024; pattern `^s3://[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9](/.*)?$` | S3 uri. |
| `version` | string | no | length 1..1024 | S3 object version. |

### SensitiveDataConfiguration

- Kind: structure
- Configuration for sensitive data detection and redaction

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `detectionMode` | [SensitiveDataDetectionMode](shapes-1.md#sensitivedatadetectionmode) | yes |  | Mode for sensitive data detection |
| `detectionScope` | list<[SensitiveDataDetectionScopeType](shapes-1.md#sensitivedatadetectionscopetype)> | no | length 1..2 | Scope of detection - what types of sensitive data to detect |
| `piiEntitiesConfiguration` | [PIIEntitiesConfiguration](shapes-1.md#piientitiesconfiguration) | no |  | Configuration for PII entities detection and redaction |

### SensitiveDataDetectionMode

- Kind: enum
- Mode for sensitive data detection

| Value | Description |
|---|---|
| `DETECTION` | Only detect sensitive data without redaction |
| `DETECTION_AND_REDACTION` | Detect and redact sensitive data |

### SensitiveDataDetectionScopeType

- Kind: enum
- Types of sensitive data detection scope

| Value | Description |
|---|---|
| `STANDARD` | Standard PII detection |
| `CUSTOM` | Custom PII detection |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- This exception is thrown when a request is made beyond the service quota

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]+$` |  |

### SpeakerLabelingConfiguration

- Kind: structure
- Speaker labeling configuration

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `state` | [State](shapes-1.md#state) | yes |  |  |

### SplitterConfiguration

- Kind: structure
- Configuration of Splitter

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `state` | [State](shapes-1.md#state) | no |  |  |

### StandardOutputConfiguration

- Kind: structure
- Standard output configuration

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `document` | [DocumentStandardOutputConfiguration](shapes-1.md#documentstandardoutputconfiguration) | no |  |  |
| `image` | [ImageStandardOutputConfiguration](shapes-1.md#imagestandardoutputconfiguration) | no |  |  |
| `video` | [VideoStandardOutputConfiguration](shapes-1.md#videostandardoutputconfiguration) | no |  |  |
| `audio` | [AudioStandardOutputConfiguration](shapes-1.md#audiostandardoutputconfiguration) | no |  |  |

### State

- Kind: enum
- State

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### Tag

- Kind: structure
- Key value pair of a tag

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..128 |  |
| `value` | string | yes | length 0..256 |  |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- This exception is thrown when the number of requests exceeds the limit

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]+$` |  |

### TranscriptConfiguration

- Kind: structure
- Configuration for transcript related features

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `speakerLabeling` | [SpeakerLabelingConfiguration](shapes-1.md#speakerlabelingconfiguration) | no |  |  |
| `channelLabeling` | [ChannelLabelingConfiguration](shapes-1.md#channellabelingconfiguration) | no |  |  |

### Type

- Kind: enum
- Type

| Value | Description |
|---|---|
| `DOCUMENT` |  |
| `IMAGE` |  |
| `AUDIO` |  |
| `VIDEO` |  |

### UpsertEntityInfo

- Kind: union
- Input configuration for upserting data in a DataAutomationLibraryIngestionJob

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `vocabulary` | [VocabularyEntityInfo](shapes-1.md#vocabularyentityinfo) | no |  |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown when the request's input validation fails

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]+$` |  |
| `fieldList` | list<[ValidationExceptionField](shapes-1.md#validationexceptionfield)> | no |  |  |

### ValidationExceptionField

- Kind: structure
- Stores information about a field passed inside a request that resulted in an exception

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | pattern `^[\s\S]+$` |  |
| `message` | string | yes | pattern `^[\s\S]+$` |  |

### VideoBoundingBox

- Kind: structure
- Bounding Box Configuration of Video Extraction

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `state` | [State](shapes-1.md#state) | yes |  |  |

### VideoExtractionCategory

- Kind: structure
- Category of Video Extraction

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `state` | [State](shapes-1.md#state) | yes |  |  |
| `types` | list<[VideoExtractionCategoryType](shapes-1.md#videoextractioncategorytype)> | no |  |  |

### VideoExtractionCategoryType

- Kind: enum

| Value | Description |
|---|---|
| `CONTENT_MODERATION` |  |
| `TEXT_DETECTION` |  |
| `TRANSCRIPT` |  |
| `LOGOS` |  |

### VideoOverrideConfiguration

- Kind: structure
- Override Configuration of Video

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modalityProcessing` | [ModalityProcessingConfiguration](shapes-1.md#modalityprocessingconfiguration) | no |  |  |
| `sensitiveDataConfiguration` | [SensitiveDataConfiguration](shapes-1.md#sensitivedataconfiguration) | no |  |  |

### VideoStandardExtraction

- Kind: structure
- Standard Extraction Configuration of Video

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `category` | [VideoExtractionCategory](shapes-1.md#videoextractioncategory) | yes |  |  |
| `boundingBox` | [VideoBoundingBox](shapes-1.md#videoboundingbox) | yes |  |  |

### VideoStandardGenerativeField

- Kind: structure
- Standard Generative Field Configuration of Video

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `state` | [State](shapes-1.md#state) | yes |  |  |
| `types` | list<[VideoStandardGenerativeFieldType](shapes-1.md#videostandardgenerativefieldtype)> | no |  |  |

### VideoStandardGenerativeFieldType

- Kind: enum

| Value | Description |
|---|---|
| `VIDEO_SUMMARY` |  |
| `IAB` |  |
| `CHAPTER_SUMMARY` |  |

### VideoStandardOutputConfiguration

- Kind: structure
- Standard Output Configuration of Video

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `extraction` | [VideoStandardExtraction](shapes-1.md#videostandardextraction) | no |  |  |
| `generativeField` | [VideoStandardGenerativeField](shapes-1.md#videostandardgenerativefield) | no |  |  |

### VocabularyEntity

- Kind: structure
- Vocabulary entity with detailed information

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `entityId` | string | no | length 1..128; pattern `^[a-zA-Z0-9-_]+$` |  |
| `description` | string | no | length 0..300; pattern `` ^[a-zA-Z0-9\s!"\#\$%'&\(\)\*\+\,\-\./:;=\?@\[\\\]\^_`\{\\|\}~><À-ÖØ-Üßà-öø-üẞ¿¡Œ-œ°£¥₹€§©ª®™¹±-µ✓⑆-⑉฿₽₱₦₣₩₫₺]*$ ``; sensitive |  |
| `language` | [Language](shapes-1.md#language) | no |  |  |
| `phrases` | list<[Phrase](shapes-1.md#phrase)> | no | length 1.. |  |
| `lastModifiedTime` | timestamp | no |  |  |

### VocabularyEntityInfo

- Kind: structure
- Vocabulary entity info with detailed information

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `entityId` | string | no | length 1..128; pattern `^[a-zA-Z0-9-_]+$` |  |
| `description` | string | no | length 0..300; pattern `` ^[a-zA-Z0-9\s!"\#\$%'&\(\)\*\+\,\-\./:;=\?@\[\\\]\^_`\{\\|\}~><À-ÖØ-Üßà-öø-üẞ¿¡Œ-œ°£¥₹€§©ª®™¹±-µ✓⑆-⑉฿₽₱₦₣₩₫₺]*$ ``; sensitive |  |
| `language` | [Language](shapes-1.md#language) | yes |  |  |
| `phrases` | list<[Phrase](shapes-1.md#phrase)> | yes | length 1.. |  |

### VocabularyEntitySummary

- Kind: structure
- Summary of a Vocabulary entity

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `entityId` | string | no | length 1..128; pattern `^[a-zA-Z0-9-_]+$` |  |
| `description` | string | no | length 0..300; pattern `` ^[a-zA-Z0-9\s!"\#\$%'&\(\)\*\+\,\-\./:;=\?@\[\\\]\^_`\{\\|\}~><À-ÖØ-Üßà-öø-üẞ¿¡Œ-œ°£¥₹€§©ª®™¹±-µ✓⑆-⑉฿₽₱₦₣₩₫₺]*$ ``; sensitive |  |
| `language` | [Language](shapes-1.md#language) | no |  |  |
| `numOfPhrases` | integer | no | range 1.. | num of phrases in the entity |
| `lastModifiedTime` | timestamp | no |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/bedrock-data-automation/service/2023-07-26/bedrock-data-automation-2023-07-26.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
