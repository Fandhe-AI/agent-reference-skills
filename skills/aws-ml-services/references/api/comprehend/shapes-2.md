---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/comprehend/service/2017-11-27/comprehend-2017-11-27.json
---

# Amazon Comprehend data types (comprehend) (part 2/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `comprehend`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/comprehend/service/2017-11-27/comprehend-2017-11-27.json#L13311-L13323 (shape `TextSizeLimitExceededException`, lines 13311-13323 of the model file, verbatim):

```json
    "com.amazonaws.comprehend#TextSizeLimitExceededException": {
      "type": "structure",
      "members": {
        "Message": {
          "target": "com.amazonaws.comprehend#String"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>The size of the input text exceeds the limit. Use a smaller document.</p>",
        "smithy.api#error": "client",
        "smithy.api#httpError": 400
      }
    },
```

## Options / Props

### BatchDetectSyntaxItemResult

- Kind: structure
- The result of calling the [BatchDetectSyntax](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_BatchDetectSyntax.html) operation. The operation returns one object that is successfully processed by the operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Index` | integer | no |  | The zero-based index of the document in the input list. |
| `SyntaxTokens` | list<[SyntaxToken](shapes-2.md#syntaxtoken)> | no |  | The syntax tokens for the words in the document, one token for each word. |

### BatchDetectTargetedSentimentItemResult

- Kind: structure
- Analysis results for one of the documents in the batch.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Index` | integer | no |  | The zero-based index of this result in the input list. |
| `Entities` | list<[TargetedSentimentEntity](shapes-2.md#targetedsentimententity)> | no |  | An array of targeted sentiment entities. |

### DataSecurityConfig

- Kind: structure
- Data security configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelKmsKeyId` | string | no | length 0..2048; pattern `^\p{ASCII}+$` | ID for the KMS key that Amazon Comprehend uses to encrypt trained custom models. The ModelKmsKeyId can be either of the following formats:<br>- KMS Key ID: `"1234abcd-12ab-34cd-56ef-1234567890ab"`<br>- Amazon Resource Name (ARN) of a KMS Key: `"arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab"` |
| `VolumeKmsKeyId` | string | no | length 0..2048; pattern `^\p{ASCII}+$` | ID for the KMS key that Amazon Comprehend uses to encrypt the volume. |
| `DataLakeKmsKeyId` | string | no | length 0..2048; pattern `^\p{ASCII}+$` | ID for the KMS key that Amazon Comprehend uses to encrypt the data in the data lake. |
| `VpcConfig` | [VpcConfig](shapes-2.md#vpcconfig) | no |  |  |

### DocumentClassificationJobProperties

- Kind: structure
- Provides information about a document classification job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | no | length 1..32; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The identifier assigned to the document classification job. |
| `JobArn` | string | no | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:[a-zA-Z0-9-]{1,64}/[a-zA-Z0-9](-*[a-zA-Z0-9])*((/dataset/[a-zA-Z0-9](-*[a-zA-Z0-9])*)\|(/version/[a-zA-Z0-9](-*[a-zA-Z0-9])*))?$` | The Amazon Resource Name (ARN) of the document classification job. It is a unique, fully qualified identifier for the job. It includes the Amazon Web Services account, Amazon Web Services Region, and the job ID. The format of the ARN is as follows:<br>`arn:<partition>:comprehend:<region>:<account-id>:document-classification-job/<job-id>`<br>The following is an example job ARN:<br>`arn:aws:comprehend:us-west-2:111122223333:document-classification-job/1234abcd12ab34cd56ef1234567890ab` |
| `JobName` | string | no | length 1..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The name that you assigned to the document classification job. |
| `JobStatus` | [JobStatus](shapes-1.md#jobstatus) | no |  | The current status of the document classification job. If the status is `FAILED`, the `Message` field shows the reason for the failure. |
| `Message` | string | no |  | A description of the status of the job. |
| `SubmitTime` | timestamp | no |  | The time that the document classification job was submitted for processing. |
| `EndTime` | timestamp | no |  | The time that the document classification job completed. |
| `DocumentClassifierArn` | string | no | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:document-classifier/[a-zA-Z0-9](-*[a-zA-Z0-9])*(/version/[a-zA-Z0-9](-*[a-zA-Z0-9])*)?$` | The Amazon Resource Name (ARN) that identifies the document classifier. |
| `InputDataConfig` | [InputDataConfig](shapes-1.md#inputdataconfig) | no |  | The input data configuration that you supplied when you created the document classification job. |
| `OutputDataConfig` | [OutputDataConfig](shapes-1.md#outputdataconfig) | no |  | The output data configuration that you supplied when you created the document classification job. |
| `DataAccessRoleArn` | string | no | length 20..2048; pattern `^arn:aws(-[^:]+)?:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the IAM role that grants Amazon Comprehend read access to your input data. |
| `VolumeKmsKeyId` | string | no | length 0..2048; pattern `^\p{ASCII}+$` | ID for the Amazon Web Services Key Management Service (KMS) key that Amazon Comprehend uses to encrypt data on the storage volume attached to the ML compute instance(s) that process the analysis job. The VolumeKmsKeyId can be either of the following formats:<br>- KMS Key ID: `"1234abcd-12ab-34cd-56ef-1234567890ab"`<br>- Amazon Resource Name (ARN) of a KMS Key: `"arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab"` |
| `VpcConfig` | [VpcConfig](shapes-2.md#vpcconfig) | no |  | Configuration parameters for a private Virtual Private Cloud (VPC) containing the resources you are using for your document classification job. For more information, see [Amazon VPC](https://docs.aws.amazon.com/vpc/latest/userguide/what-is-amazon-vpc.html). |
| `FlywheelArn` | string | no | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:flywheel/[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The Amazon Resource Number (ARN) of the flywheel |

### DocumentClassifierProperties

- Kind: structure
- Provides information about a document classifier.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DocumentClassifierArn` | string | no | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:document-classifier/[a-zA-Z0-9](-*[a-zA-Z0-9])*(/version/[a-zA-Z0-9](-*[a-zA-Z0-9])*)?$` | The Amazon Resource Name (ARN) that identifies the document classifier. |
| `LanguageCode` | [LanguageCode](shapes-1.md#languagecode) | no |  | The language code for the language of the documents that the classifier was trained on. |
| `Status` | [ModelStatus](shapes-1.md#modelstatus) | no |  | The status of the document classifier. If the status is `TRAINED` the classifier is ready to use. If the status is `TRAINED_WITH_WARNINGS` the classifier training succeeded, but you should review the warnings returned in the `CreateDocumentClassifier` response.<br>If the status is `FAILED` you can see additional information about why the classifier wasn't trained in the `Message` field. |
| `Message` | string | no |  | Additional information about the status of the classifier. |
| `SubmitTime` | timestamp | no |  | The time that the document classifier was submitted for training. |
| `EndTime` | timestamp | no |  | The time that training the document classifier completed. |
| `TrainingStartTime` | timestamp | no |  | Indicates the time when the training starts on documentation classifiers. You are billed for the time interval between this time and the value of TrainingEndTime. |
| `TrainingEndTime` | timestamp | no |  | The time that training of the document classifier was completed. Indicates the time when the training completes on documentation classifiers. You are billed for the time interval between this time and the value of TrainingStartTime. |
| `InputDataConfig` | [DocumentClassifierInputDataConfig](shapes-1.md#documentclassifierinputdataconfig) | no |  | The input data configuration that you supplied when you created the document classifier for training. |
| `OutputDataConfig` | [DocumentClassifierOutputDataConfig](shapes-1.md#documentclassifieroutputdataconfig) | no |  | Provides output results configuration parameters for custom classifier jobs. |
| `ClassifierMetadata` | [ClassifierMetadata](shapes-1.md#classifiermetadata) | no | sensitive | Information about the document classifier, including the number of documents used for training the classifier, the number of documents used for test the classifier, and an accuracy rating. |
| `DataAccessRoleArn` | string | no | length 20..2048; pattern `^arn:aws(-[^:]+)?:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the IAM role that grants Amazon Comprehend read access to your input data. |
| `VolumeKmsKeyId` | string | no | length 0..2048; pattern `^\p{ASCII}+$` | ID for the Amazon Web Services Key Management Service (KMS) key that Amazon Comprehend uses to encrypt data on the storage volume attached to the ML compute instance(s) that process the analysis job. The VolumeKmsKeyId can be either of the following formats:<br>- KMS Key ID: `"1234abcd-12ab-34cd-56ef-1234567890ab"`<br>- Amazon Resource Name (ARN) of a KMS Key: `"arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab"` |
| `VpcConfig` | [VpcConfig](shapes-2.md#vpcconfig) | no |  | Configuration parameters for a private Virtual Private Cloud (VPC) containing the resources you are using for your custom classifier. For more information, see [Amazon VPC](https://docs.aws.amazon.com/vpc/latest/userguide/what-is-amazon-vpc.html). |
| `Mode` | [DocumentClassifierMode](shapes-1.md#documentclassifiermode) | no |  | Indicates the mode in which the specific classifier was trained. This also indicates the format of input documents and the format of the confusion matrix. Each classifier can only be trained in one mode and this cannot be changed once the classifier is trained. |
| `ModelKmsKeyId` | string | no | length 0..2048; pattern `^\p{ASCII}+$` | ID for the KMS key that Amazon Comprehend uses to encrypt trained custom models. The ModelKmsKeyId can be either of the following formats:<br>- KMS Key ID: `"1234abcd-12ab-34cd-56ef-1234567890ab"`<br>- Amazon Resource Name (ARN) of a KMS Key: `"arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab"` |
| `VersionName` | string | no | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The version name that you assigned to the document classifier. |
| `SourceModelArn` | string | no | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:document-classifier/[a-zA-Z0-9](-*[a-zA-Z0-9])*(/version/[a-zA-Z0-9](-*[a-zA-Z0-9])*)?$` | The Amazon Resource Name (ARN) of the source model. This model was imported from a different Amazon Web Services account to create the document classifier model in your Amazon Web Services account. |
| `FlywheelArn` | string | no | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:flywheel/[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The Amazon Resource Number (ARN) of the flywheel |

### DominantLanguageDetectionJobProperties

- Kind: structure
- Provides information about a dominant language detection job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | no | length 1..32; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The identifier assigned to the dominant language detection job. |
| `JobArn` | string | no | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:[a-zA-Z0-9-]{1,64}/[a-zA-Z0-9](-*[a-zA-Z0-9])*((/dataset/[a-zA-Z0-9](-*[a-zA-Z0-9])*)\|(/version/[a-zA-Z0-9](-*[a-zA-Z0-9])*))?$` | The Amazon Resource Name (ARN) of the dominant language detection job. It is a unique, fully qualified identifier for the job. It includes the Amazon Web Services account, Amazon Web Services Region, and the job ID. The format of the ARN is as follows:<br>`arn:<partition>:comprehend:<region>:<account-id>:dominant-language-detection-job/<job-id>`<br>The following is an example job ARN:<br>`arn:aws:comprehend:us-west-2:111122223333:dominant-language-detection-job/1234abcd12ab34cd56ef1234567890ab` |
| `JobName` | string | no | length 1..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The name that you assigned to the dominant language detection job. |
| `JobStatus` | [JobStatus](shapes-1.md#jobstatus) | no |  | The current status of the dominant language detection job. If the status is `FAILED`, the `Message` field shows the reason for the failure. |
| `Message` | string | no |  | A description for the status of a job. |
| `SubmitTime` | timestamp | no |  | The time that the dominant language detection job was submitted for processing. |
| `EndTime` | timestamp | no |  | The time that the dominant language detection job completed. |
| `InputDataConfig` | [InputDataConfig](shapes-1.md#inputdataconfig) | no |  | The input data configuration that you supplied when you created the dominant language detection job. |
| `OutputDataConfig` | [OutputDataConfig](shapes-1.md#outputdataconfig) | no |  | The output data configuration that you supplied when you created the dominant language detection job. |
| `DataAccessRoleArn` | string | no | length 20..2048; pattern `^arn:aws(-[^:]+)?:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the IAM role that grants Amazon Comprehend read access to your input data. |
| `VolumeKmsKeyId` | string | no | length 0..2048; pattern `^\p{ASCII}+$` | ID for the Amazon Web Services Key Management Service (KMS) key that Amazon Comprehend uses to encrypt data on the storage volume attached to the ML compute instance(s) that process the analysis job. The VolumeKmsKeyId can be either of the following formats:<br>- KMS Key ID: `"1234abcd-12ab-34cd-56ef-1234567890ab"`<br>- Amazon Resource Name (ARN) of a KMS Key: `"arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab"` |
| `VpcConfig` | [VpcConfig](shapes-2.md#vpcconfig) | no |  | Configuration parameters for a private Virtual Private Cloud (VPC) containing the resources you are using for your dominant language detection job. For more information, see [Amazon VPC](https://docs.aws.amazon.com/vpc/latest/userguide/what-is-amazon-vpc.html). |

### EntitiesDetectionJobProperties

- Kind: structure
- Provides information about an entities detection job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | no | length 1..32; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The identifier assigned to the entities detection job. |
| `JobArn` | string | no | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:[a-zA-Z0-9-]{1,64}/[a-zA-Z0-9](-*[a-zA-Z0-9])*((/dataset/[a-zA-Z0-9](-*[a-zA-Z0-9])*)\|(/version/[a-zA-Z0-9](-*[a-zA-Z0-9])*))?$` | The Amazon Resource Name (ARN) of the entities detection job. It is a unique, fully qualified identifier for the job. It includes the Amazon Web Services account, Amazon Web Services Region, and the job ID. The format of the ARN is as follows:<br>`arn:<partition>:comprehend:<region>:<account-id>:entities-detection-job/<job-id>`<br>The following is an example job ARN:<br>`arn:aws:comprehend:us-west-2:111122223333:entities-detection-job/1234abcd12ab34cd56ef1234567890ab` |
| `JobName` | string | no | length 1..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The name that you assigned the entities detection job. |
| `JobStatus` | [JobStatus](shapes-1.md#jobstatus) | no |  | The current status of the entities detection job. If the status is `FAILED`, the `Message` field shows the reason for the failure. |
| `Message` | string | no |  | A description of the status of a job. |
| `SubmitTime` | timestamp | no |  | The time that the entities detection job was submitted for processing. |
| `EndTime` | timestamp | no |  | The time that the entities detection job completed |
| `EntityRecognizerArn` | string | no | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:entity-recognizer/[a-zA-Z0-9](-*[a-zA-Z0-9])*(/version/[a-zA-Z0-9](-*[a-zA-Z0-9])*)?$` | The Amazon Resource Name (ARN) that identifies the entity recognizer. |
| `InputDataConfig` | [InputDataConfig](shapes-1.md#inputdataconfig) | no |  | The input data configuration that you supplied when you created the entities detection job. |
| `OutputDataConfig` | [OutputDataConfig](shapes-1.md#outputdataconfig) | no |  | The output data configuration that you supplied when you created the entities detection job. |
| `LanguageCode` | [LanguageCode](shapes-1.md#languagecode) | no |  | The language code of the input documents. |
| `DataAccessRoleArn` | string | no | length 20..2048; pattern `^arn:aws(-[^:]+)?:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the IAM role that grants Amazon Comprehend read access to your input data. |
| `VolumeKmsKeyId` | string | no | length 0..2048; pattern `^\p{ASCII}+$` | ID for the Amazon Web Services Key Management Service (KMS) key that Amazon Comprehend uses to encrypt data on the storage volume attached to the ML compute instance(s) that process the analysis job. The VolumeKmsKeyId can be either of the following formats:<br>- KMS Key ID: `"1234abcd-12ab-34cd-56ef-1234567890ab"`<br>- Amazon Resource Name (ARN) of a KMS Key: `"arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab"` |
| `VpcConfig` | [VpcConfig](shapes-2.md#vpcconfig) | no |  | Configuration parameters for a private Virtual Private Cloud (VPC) containing the resources you are using for your entity detection job. For more information, see [Amazon VPC](https://docs.aws.amazon.com/vpc/latest/userguide/what-is-amazon-vpc.html). |
| `FlywheelArn` | string | no | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:flywheel/[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The Amazon Resource Name (ARN) of the flywheel associated with this job. |

### EntityRecognizerProperties

- Kind: structure
- Describes information about an entity recognizer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EntityRecognizerArn` | string | no | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:entity-recognizer/[a-zA-Z0-9](-*[a-zA-Z0-9])*(/version/[a-zA-Z0-9](-*[a-zA-Z0-9])*)?$` | The Amazon Resource Name (ARN) that identifies the entity recognizer. |
| `LanguageCode` | [LanguageCode](shapes-1.md#languagecode) | no |  | The language of the input documents. All documents must be in the same language. Only English ("en") is currently supported. |
| `Status` | [ModelStatus](shapes-1.md#modelstatus) | no |  | Provides the status of the entity recognizer. |
| `Message` | string | no |  | A description of the status of the recognizer. |
| `SubmitTime` | timestamp | no |  | The time that the recognizer was submitted for processing. |
| `EndTime` | timestamp | no |  | The time that the recognizer creation completed. |
| `TrainingStartTime` | timestamp | no |  | The time that training of the entity recognizer started. |
| `TrainingEndTime` | timestamp | no |  | The time that training of the entity recognizer was completed. |
| `InputDataConfig` | [EntityRecognizerInputDataConfig](shapes-1.md#entityrecognizerinputdataconfig) | no |  | The input data properties of an entity recognizer. |
| `RecognizerMetadata` | [EntityRecognizerMetadata](shapes-1.md#entityrecognizermetadata) | no | sensitive | Provides information about an entity recognizer. |
| `DataAccessRoleArn` | string | no | length 20..2048; pattern `^arn:aws(-[^:]+)?:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the IAM role that grants Amazon Comprehend read access to your input data. |
| `VolumeKmsKeyId` | string | no | length 0..2048; pattern `^\p{ASCII}+$` | ID for the Amazon Web Services Key Management Service (KMS) key that Amazon Comprehend uses to encrypt data on the storage volume attached to the ML compute instance(s) that process the analysis job. The VolumeKmsKeyId can be either of the following formats:<br>- KMS Key ID: `"1234abcd-12ab-34cd-56ef-1234567890ab"`<br>- Amazon Resource Name (ARN) of a KMS Key: `"arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab"` |
| `VpcConfig` | [VpcConfig](shapes-2.md#vpcconfig) | no |  | Configuration parameters for a private Virtual Private Cloud (VPC) containing the resources you are using for your custom entity recognizer. For more information, see [Amazon VPC](https://docs.aws.amazon.com/vpc/latest/userguide/what-is-amazon-vpc.html). |
| `ModelKmsKeyId` | string | no | length 0..2048; pattern `^\p{ASCII}+$` | ID for the KMS key that Amazon Comprehend uses to encrypt trained custom models. The ModelKmsKeyId can be either of the following formats:<br>- KMS Key ID: `"1234abcd-12ab-34cd-56ef-1234567890ab"`<br>- Amazon Resource Name (ARN) of a KMS Key: `"arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab"` |
| `VersionName` | string | no | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The version name you assigned to the entity recognizer. |
| `SourceModelArn` | string | no | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:entity-recognizer/[a-zA-Z0-9](-*[a-zA-Z0-9])*(/version/[a-zA-Z0-9](-*[a-zA-Z0-9])*)?$` | The Amazon Resource Name (ARN) of the source model. This model was imported from a different Amazon Web Services account to create the entity recognizer model in your Amazon Web Services account. |
| `FlywheelArn` | string | no | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:flywheel/[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The Amazon Resource Number (ARN) of the flywheel |
| `OutputDataConfig` | [EntityRecognizerOutputDataConfig](shapes-1.md#entityrecognizeroutputdataconfig) | no |  | Output data configuration. |

### FlywheelProperties

- Kind: structure
- The flywheel properties.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FlywheelArn` | string | no | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:flywheel/[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The Amazon Resource Number (ARN) of the flywheel. |
| `ActiveModelArn` | string | no | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:(document-classifier\|entity-recognizer)/[a-zA-Z0-9](-*[a-zA-Z0-9])*(/version/[a-zA-Z0-9](-*[a-zA-Z0-9])*)?$` | The Amazon Resource Number (ARN) of the active model version. |
| `DataAccessRoleArn` | string | no | length 20..2048; pattern `^arn:aws(-[^:]+)?:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the IAM role that grants Amazon Comprehend permission to access the flywheel data. |
| `TaskConfig` | [TaskConfig](shapes-2.md#taskconfig) | no |  | Configuration about the model associated with a flywheel. |
| `DataLakeS3Uri` | string | no | length 0..1024; pattern `^s3://[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9](/.*)?$` | Amazon S3 URI of the data lake location. |
| `DataSecurityConfig` | [DataSecurityConfig](shapes-2.md#datasecurityconfig) | no |  | Data security configuration. |
| `Status` | [FlywheelStatus](shapes-1.md#flywheelstatus) | no |  | The status of the flywheel. |
| `ModelType` | [ModelType](shapes-1.md#modeltype) | no |  | Model type of the flywheel's model. |
| `Message` | string | no |  | A description of the status of the flywheel. |
| `CreationTime` | timestamp | no |  | Creation time of the flywheel. |
| `LastModifiedTime` | timestamp | no |  | Last modified time for the flywheel. |
| `LatestFlywheelIteration` | string | no | length 0..63; pattern `^[0-9]{8}T[0-9]{6}Z$` | The most recent flywheel iteration. |

### KeyPhrasesDetectionJobProperties

- Kind: structure
- Provides information about a key phrases detection job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | no | length 1..32; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The identifier assigned to the key phrases detection job. |
| `JobArn` | string | no | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:[a-zA-Z0-9-]{1,64}/[a-zA-Z0-9](-*[a-zA-Z0-9])*((/dataset/[a-zA-Z0-9](-*[a-zA-Z0-9])*)\|(/version/[a-zA-Z0-9](-*[a-zA-Z0-9])*))?$` | The Amazon Resource Name (ARN) of the key phrases detection job. It is a unique, fully qualified identifier for the job. It includes the Amazon Web Services account, Amazon Web Services Region, and the job ID. The format of the ARN is as follows:<br>`arn:<partition>:comprehend:<region>:<account-id>:key-phrases-detection-job/<job-id>`<br>The following is an example job ARN:<br>`arn:aws:comprehend:us-west-2:111122223333:key-phrases-detection-job/1234abcd12ab34cd56ef1234567890ab` |
| `JobName` | string | no | length 1..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The name that you assigned the key phrases detection job. |
| `JobStatus` | [JobStatus](shapes-1.md#jobstatus) | no |  | The current status of the key phrases detection job. If the status is `FAILED`, the `Message` field shows the reason for the failure. |
| `Message` | string | no |  | A description of the status of a job. |
| `SubmitTime` | timestamp | no |  | The time that the key phrases detection job was submitted for processing. |
| `EndTime` | timestamp | no |  | The time that the key phrases detection job completed. |
| `InputDataConfig` | [InputDataConfig](shapes-1.md#inputdataconfig) | no |  | The input data configuration that you supplied when you created the key phrases detection job. |
| `OutputDataConfig` | [OutputDataConfig](shapes-1.md#outputdataconfig) | no |  | The output data configuration that you supplied when you created the key phrases detection job. |
| `LanguageCode` | [LanguageCode](shapes-1.md#languagecode) | no |  | The language code of the input documents. |
| `DataAccessRoleArn` | string | no | length 20..2048; pattern `^arn:aws(-[^:]+)?:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the IAM role that grants Amazon Comprehend read access to your input data. |
| `VolumeKmsKeyId` | string | no | length 0..2048; pattern `^\p{ASCII}+$` | ID for the KMS key that Amazon Comprehend uses to encrypt data on the storage volume attached to the ML compute instance(s) that process the analysis job. The VolumeKmsKeyId can be either of the following formats:<br>- KMS Key ID: `"1234abcd-12ab-34cd-56ef-1234567890ab"`<br>- Amazon Resource Name (ARN) of a KMS Key: `"arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab"` |
| `VpcConfig` | [VpcConfig](shapes-2.md#vpcconfig) | no |  | Configuration parameters for a private Virtual Private Cloud (VPC) containing the resources you are using for your key phrases detection job. For more information, see [Amazon VPC](https://docs.aws.amazon.com/vpc/latest/userguide/what-is-amazon-vpc.html). |

### SentimentDetectionJobProperties

- Kind: structure
- Provides information about a sentiment detection job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | no | length 1..32; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The identifier assigned to the sentiment detection job. |
| `JobArn` | string | no | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:[a-zA-Z0-9-]{1,64}/[a-zA-Z0-9](-*[a-zA-Z0-9])*((/dataset/[a-zA-Z0-9](-*[a-zA-Z0-9])*)\|(/version/[a-zA-Z0-9](-*[a-zA-Z0-9])*))?$` | The Amazon Resource Name (ARN) of the sentiment detection job. It is a unique, fully qualified identifier for the job. It includes the Amazon Web Services account, Amazon Web Services Region, and the job ID. The format of the ARN is as follows:<br>`arn:<partition>:comprehend:<region>:<account-id>:sentiment-detection-job/<job-id>`<br>The following is an example job ARN:<br>`arn:aws:comprehend:us-west-2:111122223333:sentiment-detection-job/1234abcd12ab34cd56ef1234567890ab` |
| `JobName` | string | no | length 1..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The name that you assigned to the sentiment detection job |
| `JobStatus` | [JobStatus](shapes-1.md#jobstatus) | no |  | The current status of the sentiment detection job. If the status is `FAILED`, the `Messages` field shows the reason for the failure. |
| `Message` | string | no |  | A description of the status of a job. |
| `SubmitTime` | timestamp | no |  | The time that the sentiment detection job was submitted for processing. |
| `EndTime` | timestamp | no |  | The time that the sentiment detection job ended. |
| `InputDataConfig` | [InputDataConfig](shapes-1.md#inputdataconfig) | no |  | The input data configuration that you supplied when you created the sentiment detection job. |
| `OutputDataConfig` | [OutputDataConfig](shapes-1.md#outputdataconfig) | no |  | The output data configuration that you supplied when you created the sentiment detection job. |
| `LanguageCode` | [LanguageCode](shapes-1.md#languagecode) | no |  | The language code of the input documents. |
| `DataAccessRoleArn` | string | no | length 20..2048; pattern `^arn:aws(-[^:]+)?:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the IAM role that grants Amazon Comprehend read access to your input data. |
| `VolumeKmsKeyId` | string | no | length 0..2048; pattern `^\p{ASCII}+$` | ID for the Amazon Web Services Key Management Service (KMS) key that Amazon Comprehend uses to encrypt data on the storage volume attached to the ML compute instance(s) that process the analysis job. The VolumeKmsKeyId can be either of the following formats:<br>- KMS Key ID: `"1234abcd-12ab-34cd-56ef-1234567890ab"`<br>- Amazon Resource Name (ARN) of a KMS Key: `"arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab"` |
| `VpcConfig` | [VpcConfig](shapes-2.md#vpcconfig) | no |  | Configuration parameters for a private Virtual Private Cloud (VPC) containing the resources you are using for your sentiment detection job. For more information, see [Amazon VPC](https://docs.aws.amazon.com/vpc/latest/userguide/what-is-amazon-vpc.html). |

### SyntaxLanguageCode

- Kind: enum

| Value | Description |
|---|---|
| `en` |  |
| `es` |  |
| `fr` |  |
| `de` |  |
| `it` |  |
| `pt` |  |

### SyntaxToken

- Kind: structure
- Represents a work in the input text that was recognized and assigned a part of speech. There is one syntax token record for each word in the source text.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TokenId` | integer | no |  | A unique identifier for a token. |
| `Text` | string | no | length 1.. | The word that was recognized in the source text. |
| `BeginOffset` | integer | no |  | The zero-based offset from the beginning of the source text to the first character in the word. |
| `EndOffset` | integer | no |  | The zero-based offset from the beginning of the source text to the last character in the word. |
| `PartOfSpeech` | [PartOfSpeechTag](shapes-1.md#partofspeechtag) | no |  | Provides the part of speech label and the confidence level that Amazon Comprehend has that the part of speech was correctly identified. For more information, see [Syntax](https://docs.aws.amazon.com/comprehend/latest/dg/how-syntax.html) in the Comprehend Developer Guide. |

### Tag

- Kind: structure
- A key-value pair that adds as a metadata to a resource used by Amazon Comprehend. For example, a tag with the key-value pair ‘Department’:’Sales’ might be added to a resource to indicate its use by a particular department.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128 | The initial part of a key-value pair that forms a tag associated with a given resource. For instance, if you want to show which resources are used by which departments, you might use “Department” as the key portion of the pair, with multiple possible values such as “sales,” “legal,” and “administration.” |
| `Value` | string | no | length 0..256 | The second part of a key-value pair that forms a tag associated with a given resource. For instance, if you want to show which resources are used by which departments, you might use “Department” as the initial (key) portion of the pair, with a value of “sales” to indicate the sales department. |

### TargetedSentimentDetectionJobFilter

- Kind: structure
- Provides information for filtering a list of targeted sentiment detection jobs. For more information, see the `ListTargetedSentimentDetectionJobs` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobName` | string | no | length 1..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | Filters on the name of the job. |
| `JobStatus` | [JobStatus](shapes-1.md#jobstatus) | no |  | Filters the list of jobs based on job status. Returns only jobs with the specified status. |
| `SubmitTimeBefore` | timestamp | no |  | Filters the list of jobs based on the time that the job was submitted for processing. Returns only jobs submitted before the specified time. Jobs are returned in ascending order, oldest to newest. |
| `SubmitTimeAfter` | timestamp | no |  | Filters the list of jobs based on the time that the job was submitted for processing. Returns only jobs submitted after the specified time. Jobs are returned in descending order, newest to oldest. |

### TargetedSentimentDetectionJobProperties

- Kind: structure
- Provides information about a targeted sentiment detection job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | no | length 1..32; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The identifier assigned to the targeted sentiment detection job. |
| `JobArn` | string | no | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:[a-zA-Z0-9-]{1,64}/[a-zA-Z0-9](-*[a-zA-Z0-9])*((/dataset/[a-zA-Z0-9](-*[a-zA-Z0-9])*)\|(/version/[a-zA-Z0-9](-*[a-zA-Z0-9])*))?$` | The Amazon Resource Name (ARN) of the targeted sentiment detection job. It is a unique, fully qualified identifier for the job. It includes the Amazon Web Services account, Amazon Web Services Region, and the job ID. The format of the ARN is as follows:<br>`arn:<partition>:comprehend:<region>:<account-id>:targeted-sentiment-detection-job/<job-id>`<br>The following is an example job ARN:<br>`arn:aws:comprehend:us-west-2:111122223333:targeted-sentiment-detection-job/1234abcd12ab34cd56ef1234567890ab` |
| `JobName` | string | no | length 1..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The name that you assigned to the targeted sentiment detection job. |
| `JobStatus` | [JobStatus](shapes-1.md#jobstatus) | no |  | The current status of the targeted sentiment detection job. If the status is `FAILED`, the `Messages` field shows the reason for the failure. |
| `Message` | string | no |  | A description of the status of a job. |
| `SubmitTime` | timestamp | no |  | The time that the targeted sentiment detection job was submitted for processing. |
| `EndTime` | timestamp | no |  | The time that the targeted sentiment detection job ended. |
| `InputDataConfig` | [InputDataConfig](shapes-1.md#inputdataconfig) | no |  |  |
| `OutputDataConfig` | [OutputDataConfig](shapes-1.md#outputdataconfig) | no |  |  |
| `LanguageCode` | [LanguageCode](shapes-1.md#languagecode) | no |  | The language code of the input documents. |
| `DataAccessRoleArn` | string | no | length 20..2048; pattern `^arn:aws(-[^:]+)?:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the IAM role that grants Amazon Comprehend read access to your input data. |
| `VolumeKmsKeyId` | string | no | length 0..2048; pattern `^\p{ASCII}+$` | ID for the KMS key that Amazon Comprehend uses to encrypt the data on the storage volume attached to the ML compute instance(s) that process the targeted sentiment detection job. The VolumeKmsKeyId can be either of the following formats:<br>- KMS Key ID: `"1234abcd-12ab-34cd-56ef-1234567890ab"`<br>- Amazon Resource Name (ARN) of a KMS Key: `"arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab"` |
| `VpcConfig` | [VpcConfig](shapes-2.md#vpcconfig) | no |  |  |

### TargetedSentimentEntity

- Kind: structure
- Information about one of the entities found by targeted sentiment analysis.<br>For more information about targeted sentiment, see [Targeted sentiment](https://docs.aws.amazon.com/comprehend/latest/dg/how-targeted-sentiment.html) in the Amazon Comprehend Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DescriptiveMentionIndex` | list<integer> | no |  | One or more index into the Mentions array that provides the best name for the entity group. |
| `Mentions` | list<[TargetedSentimentMention](shapes-2.md#targetedsentimentmention)> | no |  | An array of mentions of the entity in the document. The array represents a co-reference group. See [Co-reference group](https://docs.aws.amazon.com/comprehend/latest/dg/how-targeted-sentiment.html#how-targeted-sentiment-values) for an example. |

### TargetedSentimentEntityType

- Kind: enum

| Value | Description |
|---|---|
| `PERSON` |  |
| `LOCATION` |  |
| `ORGANIZATION` |  |
| `FACILITY` |  |
| `BRAND` |  |
| `COMMERCIAL_ITEM` |  |
| `MOVIE` |  |
| `MUSIC` |  |
| `BOOK` |  |
| `SOFTWARE` |  |
| `GAME` |  |
| `PERSONAL_TITLE` |  |
| `EVENT` |  |
| `DATE` |  |
| `QUANTITY` |  |
| `ATTRIBUTE` |  |
| `OTHER` |  |

### TargetedSentimentMention

- Kind: structure
- Information about one mention of an entity. The mention information includes the location of the mention in the text and the sentiment of the mention.<br>For more information about targeted sentiment, see [Targeted sentiment](https://docs.aws.amazon.com/comprehend/latest/dg/how-targeted-sentiment.html) in the Amazon Comprehend Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Score` | float | no |  | Model confidence that the entity is relevant. Value range is zero to one, where one is highest confidence. |
| `GroupScore` | float | no |  | The confidence that all the entities mentioned in the group relate to the same entity. |
| `Text` | string | no | length 1.. | The text in the document that identifies the entity. |
| `Type` | [TargetedSentimentEntityType](shapes-2.md#targetedsentimententitytype) | no |  | The type of the entity. Amazon Comprehend supports a variety of [entity types](https://docs.aws.amazon.com/comprehend/latest/dg/how-targeted-sentiment.html#how-targeted-sentiment-entities). |
| `MentionSentiment` | [MentionSentiment](shapes-1.md#mentionsentiment) | no |  | Contains the sentiment and sentiment score for the mention. |
| `BeginOffset` | integer | no |  | The offset into the document text where the mention begins. |
| `EndOffset` | integer | no |  | The offset into the document text where the mention ends. |

### TaskConfig

- Kind: structure
- Configuration about the model associated with a flywheel.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LanguageCode` | [LanguageCode](shapes-1.md#languagecode) | yes |  | Language code for the language that the model supports. |
| `DocumentClassificationConfig` | [DocumentClassificationConfig](shapes-1.md#documentclassificationconfig) | no |  | Configuration required for a document classification model. |
| `EntityRecognitionConfig` | [EntityRecognitionConfig](shapes-1.md#entityrecognitionconfig) | no |  | Configuration required for an entity recognition model. |

### TextSegment

- Kind: structure
- One of the of text strings. Each string has a size limit of 1KB.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Text` | string | yes | length 1..; sensitive | The text content. |

### TextSizeLimitExceededException

- Kind: structure (error, client, HTTP 400)
- The size of the input text exceeds the limit. Use a smaller document.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1.. |  |

### TooManyRequestsException

- Kind: structure (error, client, HTTP 429)
- The number of requests exceeds the limit. Resubmit your request later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1.. |  |

### TooManyTagKeysException

- Kind: structure (error, client, HTTP 400)
- The request contains more tag keys than can be associated with a resource (50 tag keys per resource).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1.. |  |

### TooManyTagsException

- Kind: structure (error, client, HTTP 400)
- The request contains more tags than can be associated with a resource (50 tags per resource). The maximum number of tags includes both existing tags and those included in your current request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1.. |  |

### TopicsDetectionJobFilter

- Kind: structure
- Provides information for filtering topic detection jobs. For more information, see .

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobName` | string | no | length 1..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` |  |
| `JobStatus` | [JobStatus](shapes-1.md#jobstatus) | no |  | Filters the list of topic detection jobs based on job status. Returns only jobs with the specified status. |
| `SubmitTimeBefore` | timestamp | no |  | Filters the list of jobs based on the time that the job was submitted for processing. Only returns jobs submitted before the specified time. Jobs are returned in descending order, newest to oldest. |
| `SubmitTimeAfter` | timestamp | no |  | Filters the list of jobs based on the time that the job was submitted for processing. Only returns jobs submitted after the specified time. Jobs are returned in ascending order, oldest to newest. |

### TopicsDetectionJobProperties

- Kind: structure
- Provides information about a topic detection job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | no | length 1..32; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The identifier assigned to the topic detection job. |
| `JobArn` | string | no | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:[a-zA-Z0-9-]{1,64}/[a-zA-Z0-9](-*[a-zA-Z0-9])*((/dataset/[a-zA-Z0-9](-*[a-zA-Z0-9])*)\|(/version/[a-zA-Z0-9](-*[a-zA-Z0-9])*))?$` | The Amazon Resource Name (ARN) of the topics detection job. It is a unique, fully qualified identifier for the job. It includes the Amazon Web Services account, Amazon Web Services Region, and the job ID. The format of the ARN is as follows:<br>`arn:<partition>:comprehend:<region>:<account-id>:topics-detection-job/<job-id>`<br>The following is an example job ARN:<br>`arn:aws:comprehend:us-west-2:111122223333:topics-detection-job/1234abcd12ab34cd56ef1234567890ab` |
| `JobName` | string | no | length 1..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The name of the topic detection job. |
| `JobStatus` | [JobStatus](shapes-1.md#jobstatus) | no |  | The current status of the topic detection job. If the status is `Failed`, the reason for the failure is shown in the `Message` field. |
| `Message` | string | no |  | A description for the status of a job. |
| `SubmitTime` | timestamp | no |  | The time that the topic detection job was submitted for processing. |
| `EndTime` | timestamp | no |  | The time that the topic detection job was completed. |
| `InputDataConfig` | [InputDataConfig](shapes-1.md#inputdataconfig) | no |  | The input data configuration supplied when you created the topic detection job. |
| `OutputDataConfig` | [OutputDataConfig](shapes-1.md#outputdataconfig) | no |  | The output data configuration supplied when you created the topic detection job. |
| `NumberOfTopics` | integer | no |  | The number of topics to detect supplied when you created the topic detection job. The default is 10. |
| `DataAccessRoleArn` | string | no | length 20..2048; pattern `^arn:aws(-[^:]+)?:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the IAM role that grants Amazon Comprehend read access to your job data. |
| `VolumeKmsKeyId` | string | no | length 0..2048; pattern `^\p{ASCII}+$` | ID for the Amazon Web Services Key Management Service (KMS) key that Amazon Comprehend uses to encrypt data on the storage volume attached to the ML compute instance(s) that process the analysis job. The VolumeKmsKeyId can be either of the following formats:<br>- KMS Key ID: `"1234abcd-12ab-34cd-56ef-1234567890ab"`<br>- Amazon Resource Name (ARN) of a KMS Key: `"arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab"` |
| `VpcConfig` | [VpcConfig](shapes-2.md#vpcconfig) | no |  | Configuration parameters for a private Virtual Private Cloud (VPC) containing the resources you are using for your topic detection job. For more information, see [Amazon VPC](https://docs.aws.amazon.com/vpc/latest/userguide/what-is-amazon-vpc.html). |

### ToxicContent

- Kind: structure
- Toxic content analysis result for one string. For more information about toxicity detection, see [Toxicity detection](https://docs.aws.amazon.com/comprehend/latest/dg/toxicity-detection.html) in the Amazon Comprehend Developer Guide

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [ToxicContentType](shapes-2.md#toxiccontenttype) | no |  | The name of the toxic content type. |
| `Score` | float | no |  | Model confidence in the detected content type. Value range is zero to one, where one is highest confidence. |

### ToxicContentType

- Kind: enum

| Value | Description |
|---|---|
| `GRAPHIC` |  |
| `HARASSMENT_OR_ABUSE` |  |
| `HATE_SPEECH` |  |
| `INSULT` |  |
| `PROFANITY` |  |
| `SEXUAL` |  |
| `VIOLENCE_OR_THREAT` |  |

### ToxicLabels

- Kind: structure
- Toxicity analysis result for one string. For more information about toxicity detection, see [Toxicity detection](https://docs.aws.amazon.com/comprehend/latest/dg/toxicity-detection.html) in the Amazon Comprehend Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Labels` | list<[ToxicContent](shapes-2.md#toxiccontent)> | no |  | Array of toxic content types identified in the string. |
| `Toxicity` | float | no |  | Overall toxicity score for the string. Value range is zero to one, where one is the highest confidence. |

### UnsupportedLanguageException

- Kind: structure (error, client, HTTP 400)
- Amazon Comprehend can't process the language of the input text. For a list of supported languages, [Supported languages](https://docs.aws.amazon.com/comprehend/latest/dg/supported-languages.html) in the Comprehend Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1.. |  |

### UpdateDataSecurityConfig

- Kind: structure
- Data security configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelKmsKeyId` | string | no | length 0..2048; pattern `^\p{ASCII}+$` | ID for the KMS key that Amazon Comprehend uses to encrypt trained custom models. The ModelKmsKeyId can be either of the following formats:<br>- KMS Key ID: `"1234abcd-12ab-34cd-56ef-1234567890ab"`<br>- Amazon Resource Name (ARN) of a KMS Key: `"arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab"` |
| `VolumeKmsKeyId` | string | no | length 0..2048; pattern `^\p{ASCII}+$` | ID for the KMS key that Amazon Comprehend uses to encrypt the volume. |
| `VpcConfig` | [VpcConfig](shapes-2.md#vpcconfig) | no |  |  |

### VpcConfig

- Kind: structure
- Configuration parameters for an optional private Virtual Private Cloud (VPC) containing the resources you are using for the job. For more information, see [Amazon VPC](https://docs.aws.amazon.com/vpc/latest/userguide/what-is-amazon-vpc.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecurityGroupIds` | list<string> | yes | length 1..5 | The ID number for a security group on an instance of your private VPC. Security groups on your VPC function serve as a virtual firewall to control inbound and outbound traffic and provides security for the resources that you’ll be accessing on the VPC. This ID number is preceded by "sg-", for instance: "sg-03b388029b0a285ea". For more information, see [Security Groups for your VPC](https://docs.aws.amazon.com/vpc/latest/userguide/VPC_SecurityGroups.html). |
| `Subnets` | list<string> | yes | length 1..16 | The ID for each subnet being used in your private VPC. This subnet is a subset of the a range of IPv4 addresses used by the VPC and is specific to a given availability zone in the VPC’s Region. This ID number is preceded by "subnet-", for instance: "subnet-04ccf456919e69055". For more information, see [VPCs and Subnets](https://docs.aws.amazon.com/vpc/latest/userguide/VPC_Subnets.html). |

### WarningsListItem

- Kind: structure
- The system identified one of the following warnings while processing the input document:<br>- The document to classify is plain text, but the classifier is a native document model.<br>- The document to classify is semi-structured, but the classifier is a plain-text model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Page` | integer | no |  | Page number in the input document. |
| `WarnCode` | [PageBasedWarningCode](shapes-1.md#pagebasedwarningcode) | no |  | The type of warning. |
| `WarnMessage` | string | no | length 1.. | Text message associated with the warning. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/comprehend/service/2017-11-27/comprehend-2017-11-27.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Corrected from the official docs: the model documentation of `BatchDetectSyntaxItemResult` says "The result of calling the operation."; the pinned model has no operation name at that place (only the two spaces around it remain), so the sentence names no API there; the API Reference page has the name, as a link to the operation page. The Amazon Comprehend API Reference (BatchDetectSyntaxItemResult) (https://docs.aws.amazon.com/comprehend/latest/APIReference/API_BatchDetectSyntaxItemResult.html, retrieved 2026-12-17) states "The result of calling the BatchDetectSyntax operation.". The page shows the corrected text "The result of calling the [BatchDetectSyntax](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_BatchDetectSyntax.html) operation. The operation returns one object that is successfully processed by the operation." instead of the model text.
- Corrected from the official docs: the model documentation of `TargetedSentimentDetectionJobFilter` says "Provides information for filtering a list of dominant language detection jobs."; this filter is for targeted sentiment detection jobs, as the operation the same sentence names says (`ListTargetedSentimentDetectionJobs`); the API Reference page of the data type repeats the model text. The Amazon Comprehend API Reference (ListTargetedSentimentDetectionJobs) (https://docs.aws.amazon.com/comprehend/latest/APIReference/API_ListTargetedSentimentDetectionJobs.html, retrieved 2026-12-17) states "Gets a list of targeted sentiment detection jobs that you have submitted.". The page shows the corrected text "Provides information for filtering a list of targeted sentiment detection jobs. For more information, see the `ListTargetedSentimentDetectionJobs` operation." instead of the model text.

## Related

- [README](README.md)
