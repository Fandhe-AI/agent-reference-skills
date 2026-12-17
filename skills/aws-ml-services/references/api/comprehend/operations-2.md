---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/comprehend/service/2017-11-27/comprehend-2017-11-27.json
---

# Amazon Comprehend operations (comprehend) (part 2/2)

## Signature / Usage

Operations of `comprehend` (sdkId `Comprehend`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `ListTargetedSentimentDetectionJobs`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: Comprehend_20171127.ListTargetedSentimentDetectionJobs
```

## Options / Props

### `ListTargetedSentimentDetectionJobs`

- Gets a list of targeted sentiment detection jobs that you have submitted.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.ListTargetedSentimentDetectionJobs`
- CLI: `aws comprehend list-targeted-sentiment-detection-jobs`
- boto3: `list_targeted_sentiment_detection_jobs` (client `comprehend`)
- IAM actions: `comprehend:ListTargetedSentimentDetectionJobs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListTargetedSentimentDetectionJobsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filter` | [TargetedSentimentDetectionJobFilter](shapes-2.md#targetedsentimentdetectionjobfilter) | no |  | Filters the jobs that are returned. You can filter jobs on their name, status, or the date and time that they were submitted. You can only set one filter at a time. |
| `NextToken` | string | no | length 1.. | Identifies the next page of results to return. |
| `MaxResults` | integer | no | range 1..500 | The maximum number of results to return in each page. The default is 100. |

Response (`ListTargetedSentimentDetectionJobsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TargetedSentimentDetectionJobPropertiesList` | list<[TargetedSentimentDetectionJobProperties](shapes-2.md#targetedsentimentdetectionjobproperties)> |  | A list containing the properties of each job that is returned. |
| `NextToken` | string | length 1.. | Identifies the next page of results to return. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidFilterException`](shapes-1.md#invalidfilterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `ListTopicsDetectionJobs`

- Gets a list of the topic detection jobs that you have submitted.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.ListTopicsDetectionJobs`
- CLI: `aws comprehend list-topics-detection-jobs`
- boto3: `list_topics_detection_jobs` (client `comprehend`)
- IAM actions: `comprehend:ListTopicsDetectionJobs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListTopicsDetectionJobsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filter` | [TopicsDetectionJobFilter](shapes-2.md#topicsdetectionjobfilter) | no |  | Filters the jobs that are returned. Jobs can be filtered on their name, status, or the date and time that they were submitted. You can set only one filter at a time. |
| `NextToken` | string | no | length 1.. | Identifies the next page of results to return. |
| `MaxResults` | integer | no | range 1..500 | The maximum number of results to return in each page. The default is 100. |

Response (`ListTopicsDetectionJobsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TopicsDetectionJobPropertiesList` | list<[TopicsDetectionJobProperties](shapes-2.md#topicsdetectionjobproperties)> |  | A list containing the properties of each job that is returned. |
| `NextToken` | string | length 1.. | Identifies the next page of results to return. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidFilterException`](shapes-1.md#invalidfilterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `PutResourcePolicy`

- Attaches a resource-based policy to a custom model. You can use this policy to authorize an entity in another Amazon Web Services account to import the custom model, which replicates it in Amazon Comprehend in their account.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.PutResourcePolicy`
- CLI: `aws comprehend put-resource-policy`
- boto3: `put_resource_policy` (client `comprehend`)
- IAM actions: `comprehend:PutResourcePolicy`

Request (`PutResourcePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:(document-classifier\|entity-recognizer)/[a-zA-Z0-9](-*[a-zA-Z0-9])*(/version/[a-zA-Z0-9](-*[a-zA-Z0-9])*)?$` | The Amazon Resource Name (ARN) of the custom model to attach the policy to. |
| `ResourcePolicy` | string | yes | length 1..20000; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | The JSON resource-based policy to attach to your custom model. Provide your JSON as a UTF-8 encoded string without line breaks. To provide valid JSON for your policy, enclose the attribute names and values in double quotes. If the JSON body is also enclosed in double quotes, then you must escape the double quotes that are inside the policy:<br>`"{\"attribute\": \"value\", \"attribute\": [\"value\"]}"`<br>To avoid escaping quotes, you can use single quotes to enclose the policy and double quotes to enclose the JSON names and values:<br>`'{"attribute": "value", "attribute": ["value"]}'` |
| `PolicyRevisionId` | string | no | length 0..64; pattern `^[0-9A-Fa-f]+$` | The revision ID that Amazon Comprehend assigned to the policy that you are updating. If you are creating a new policy that has no prior version, don't use this parameter. Amazon Comprehend creates the revision ID for you. |

Response (`PutResourcePolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PolicyRevisionId` | string | length 0..64; pattern `^[0-9A-Fa-f]+$` | The revision ID of the policy. Each time you modify a policy, Amazon Comprehend assigns a new revision ID, and it deletes the prior version of the policy. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `StartDocumentClassificationJob`

- Starts an asynchronous document classification job using a custom classification model. Use the `DescribeDocumentClassificationJob` operation to track the progress of the job.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.StartDocumentClassificationJob`
- CLI: `aws comprehend start-document-classification-job`
- boto3: `start_document_classification_job` (client `comprehend`)
- IAM actions: `comprehend:StartDocumentClassificationJob`, `comprehend:TagResource`, `iam:PassRole`

Request (`StartDocumentClassificationJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobName` | string | no | length 1..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The identifier of the job. |
| `DocumentClassifierArn` | string | no | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:document-classifier/[a-zA-Z0-9](-*[a-zA-Z0-9])*(/version/[a-zA-Z0-9](-*[a-zA-Z0-9])*)?$` | The Amazon Resource Name (ARN) of the document classifier to use to process the job. |
| `InputDataConfig` | [InputDataConfig](shapes-1.md#inputdataconfig) | yes |  | Specifies the format and location of the input data for the job. |
| `OutputDataConfig` | [OutputDataConfig](shapes-1.md#outputdataconfig) | yes |  | Specifies where to send the output files. |
| `DataAccessRoleArn` | string | yes | length 20..2048; pattern `^arn:aws(-[^:]+)?:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the IAM role that grants Amazon Comprehend read access to your input data. |
| `ClientRequestToken` | string | no | length 1..64; pattern `^[a-zA-Z0-9-]+$` | A unique identifier for the request. If you do not set the client request token, Amazon Comprehend generates one. |
| `VolumeKmsKeyId` | string | no | length 0..2048; pattern `^\p{ASCII}+$` | ID for the Amazon Web Services Key Management Service (KMS) key that Amazon Comprehend uses to encrypt data on the storage volume attached to the ML compute instance(s) that process the analysis job. The VolumeKmsKeyId can be either of the following formats:<br>- KMS Key ID: `"1234abcd-12ab-34cd-56ef-1234567890ab"`<br>- Amazon Resource Name (ARN) of a KMS Key: `"arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab"` |
| `VpcConfig` | [VpcConfig](shapes-2.md#vpcconfig) | no |  | Configuration parameters for an optional private Virtual Private Cloud (VPC) containing the resources you are using for your document classification job. For more information, see [Amazon VPC](https://docs.aws.amazon.com/vpc/latest/userguide/what-is-amazon-vpc.html). |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | Tags to associate with the document classification job. A tag is a key-value pair that adds metadata to a resource used by Amazon Comprehend. For example, a tag with "Sales" as the key might be added to a resource to indicate its use by the sales department. |
| `FlywheelArn` | string | no | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:flywheel/[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The Amazon Resource Number (ARN) of the flywheel associated with the model to use. |

Response (`StartDocumentClassificationJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobId` | string | length 1..32; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The identifier generated for the job. To get the status of the job, use this identifier with the `DescribeDocumentClassificationJob` operation. |
| `JobArn` | string | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:[a-zA-Z0-9-]{1,64}/[a-zA-Z0-9](-*[a-zA-Z0-9])*((/dataset/[a-zA-Z0-9](-*[a-zA-Z0-9])*)\|(/version/[a-zA-Z0-9](-*[a-zA-Z0-9])*))?$` | The Amazon Resource Name (ARN) of the document classification job. It is a unique, fully qualified identifier for the job. It includes the Amazon Web Services account, Amazon Web Services Region, and the job ID. The format of the ARN is as follows:<br>`arn:<partition>:comprehend:<region>:<account-id>:document-classification-job/<job-id>`<br>The following is an example job ARN:<br>`arn:aws:comprehend:us-west-2:111122223333:document-classification-job/1234abcd12ab34cd56ef1234567890ab` |
| `JobStatus` | [JobStatus](shapes-1.md#jobstatus) |  | The status of the job:<br>- SUBMITTED - The job has been received and queued for processing.<br>- IN_PROGRESS - Amazon Comprehend is processing the job.<br>- COMPLETED - The job was successfully completed and the output is available.<br>- FAILED - The job did not complete. For details, use the `DescribeDocumentClassificationJob` operation.<br>- STOP_REQUESTED - Amazon Comprehend has received a stop request for the job and is processing the request.<br>- STOPPED - The job was successfully stopped without completing. |
| `DocumentClassifierArn` | string | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:document-classifier/[a-zA-Z0-9](-*[a-zA-Z0-9])*(/version/[a-zA-Z0-9](-*[a-zA-Z0-9])*)?$` | The ARN of the custom classification model. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`KmsKeyValidationException`](shapes-1.md#kmskeyvalidationexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-1.md#resourceunavailableexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`TooManyTagsException`](shapes-2.md#toomanytagsexception)

### `StartDominantLanguageDetectionJob`

- Starts an asynchronous dominant language detection job for a collection of documents. Use the [DescribeDominantLanguageDetectionJob](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_DescribeDominantLanguageDetectionJob.html) operation to track the status of a job.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.StartDominantLanguageDetectionJob`
- CLI: `aws comprehend start-dominant-language-detection-job`
- boto3: `start_dominant_language_detection_job` (client `comprehend`)
- IAM actions: `comprehend:StartDominantLanguageDetectionJob`, `comprehend:TagResource`, `iam:PassRole`

Request (`StartDominantLanguageDetectionJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InputDataConfig` | [InputDataConfig](shapes-1.md#inputdataconfig) | yes |  | Specifies the format and location of the input data for the job. |
| `OutputDataConfig` | [OutputDataConfig](shapes-1.md#outputdataconfig) | yes |  | Specifies where to send the output files. |
| `DataAccessRoleArn` | string | yes | length 20..2048; pattern `^arn:aws(-[^:]+)?:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the IAM role that grants Amazon Comprehend read access to your input data. For more information, see [Role-based permissions](https://docs.aws.amazon.com/comprehend/latest/dg/security_iam_id-based-policy-examples.html#auth-role-permissions). |
| `JobName` | string | no | length 1..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | An identifier for the job. |
| `ClientRequestToken` | string | no | length 1..64; pattern `^[a-zA-Z0-9-]+$` | A unique identifier for the request. If you do not set the client request token, Amazon Comprehend generates one. |
| `VolumeKmsKeyId` | string | no | length 0..2048; pattern `^\p{ASCII}+$` | ID for the Amazon Web Services Key Management Service (KMS) key that Amazon Comprehend uses to encrypt data on the storage volume attached to the ML compute instance(s) that process the analysis job. The VolumeKmsKeyId can be either of the following formats:<br>- KMS Key ID: `"1234abcd-12ab-34cd-56ef-1234567890ab"`<br>- Amazon Resource Name (ARN) of a KMS Key: `"arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab"` |
| `VpcConfig` | [VpcConfig](shapes-2.md#vpcconfig) | no |  | Configuration parameters for an optional private Virtual Private Cloud (VPC) containing the resources you are using for your dominant language detection job. For more information, see [Amazon VPC](https://docs.aws.amazon.com/vpc/latest/userguide/what-is-amazon-vpc.html). |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | Tags to associate with the dominant language detection job. A tag is a key-value pair that adds metadata to a resource used by Amazon Comprehend. For example, a tag with "Sales" as the key might be added to a resource to indicate its use by the sales department. |

Response (`StartDominantLanguageDetectionJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobId` | string | length 1..32; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The identifier generated for the job. To get the status of a job, use this identifier with the [DescribeDominantLanguageDetectionJob](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_DescribeDominantLanguageDetectionJob.html) operation. |
| `JobArn` | string | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:[a-zA-Z0-9-]{1,64}/[a-zA-Z0-9](-*[a-zA-Z0-9])*((/dataset/[a-zA-Z0-9](-*[a-zA-Z0-9])*)\|(/version/[a-zA-Z0-9](-*[a-zA-Z0-9])*))?$` | The Amazon Resource Name (ARN) of the dominant language detection job. It is a unique, fully qualified identifier for the job. It includes the Amazon Web Services account, Amazon Web Services Region, and the job ID. The format of the ARN is as follows:<br>`arn:<partition>:comprehend:<region>:<account-id>:dominant-language-detection-job/<job-id>`<br>The following is an example job ARN:<br>`arn:aws:comprehend:us-west-2:111122223333:dominant-language-detection-job/1234abcd12ab34cd56ef1234567890ab` |
| `JobStatus` | [JobStatus](shapes-1.md#jobstatus) |  | The status of the job.<br>- SUBMITTED - The job has been received and is queued for processing.<br>- IN_PROGRESS - Amazon Comprehend is processing the job.<br>- COMPLETED - The job was successfully completed and the output is available.<br>- FAILED - The job did not complete. To get details, use the [DescribeDominantLanguageDetectionJob](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_DescribeDominantLanguageDetectionJob.html) operation. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`KmsKeyValidationException`](shapes-1.md#kmskeyvalidationexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`TooManyTagsException`](shapes-2.md#toomanytagsexception)

### `StartEntitiesDetectionJob`

- Starts an asynchronous entity detection job for a collection of documents. Use the [DescribeEntitiesDetectionJob](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_DescribeEntitiesDetectionJob.html) operation to track the status of a job.<br>This API can be used for either standard entity detection or custom entity recognition. In order to be used for custom entity recognition, the optional `EntityRecognizerArn` must be used in order to provide access to the recognizer being used to detect the custom entity.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.StartEntitiesDetectionJob`
- CLI: `aws comprehend start-entities-detection-job`
- boto3: `start_entities_detection_job` (client `comprehend`)
- IAM actions: `comprehend:StartEntitiesDetectionJob`, `comprehend:TagResource`, `iam:PassRole`

Request (`StartEntitiesDetectionJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InputDataConfig` | [InputDataConfig](shapes-1.md#inputdataconfig) | yes |  | Specifies the format and location of the input data for the job. |
| `OutputDataConfig` | [OutputDataConfig](shapes-1.md#outputdataconfig) | yes |  | Specifies where to send the output files. |
| `DataAccessRoleArn` | string | yes | length 20..2048; pattern `^arn:aws(-[^:]+)?:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the IAM role that grants Amazon Comprehend read access to your input data. For more information, see [Role-based permissions](https://docs.aws.amazon.com/comprehend/latest/dg/security_iam_id-based-policy-examples.html#auth-role-permissions). |
| `JobName` | string | no | length 1..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The identifier of the job. |
| `EntityRecognizerArn` | string | no | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:entity-recognizer/[a-zA-Z0-9](-*[a-zA-Z0-9])*(/version/[a-zA-Z0-9](-*[a-zA-Z0-9])*)?$` | The Amazon Resource Name (ARN) that identifies the specific entity recognizer to be used by the `StartEntitiesDetectionJob`. This ARN is optional and is only used for a custom entity recognition job. |
| `LanguageCode` | [LanguageCode](shapes-1.md#languagecode) | yes |  | The language of the input documents. All documents must be in the same language. You can specify any of the languages supported by Amazon Comprehend. If custom entities recognition is used, this parameter is ignored and the language used for training the model is used instead. |
| `ClientRequestToken` | string | no | length 1..64; pattern `^[a-zA-Z0-9-]+$` | A unique identifier for the request. If you don't set the client request token, Amazon Comprehend generates one. |
| `VolumeKmsKeyId` | string | no | length 0..2048; pattern `^\p{ASCII}+$` | ID for the Amazon Web Services Key Management Service (KMS) key that Amazon Comprehend uses to encrypt data on the storage volume attached to the ML compute instance(s) that process the analysis job. The VolumeKmsKeyId can be either of the following formats:<br>- KMS Key ID: `"1234abcd-12ab-34cd-56ef-1234567890ab"`<br>- Amazon Resource Name (ARN) of a KMS Key: `"arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab"` |
| `VpcConfig` | [VpcConfig](shapes-2.md#vpcconfig) | no |  | Configuration parameters for an optional private Virtual Private Cloud (VPC) containing the resources you are using for your entity detection job. For more information, see [Amazon VPC](https://docs.aws.amazon.com/vpc/latest/userguide/what-is-amazon-vpc.html). |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | Tags to associate with the entities detection job. A tag is a key-value pair that adds metadata to a resource used by Amazon Comprehend. For example, a tag with "Sales" as the key might be added to a resource to indicate its use by the sales department. |
| `FlywheelArn` | string | no | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:flywheel/[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The Amazon Resource Number (ARN) of the flywheel associated with the model to use. |

Response (`StartEntitiesDetectionJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobId` | string | length 1..32; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The identifier generated for the job. To get the status of job, use this identifier with the [DescribeEntitiesDetectionJob](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_DescribeEntitiesDetectionJob.html) operation. |
| `JobArn` | string | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:[a-zA-Z0-9-]{1,64}/[a-zA-Z0-9](-*[a-zA-Z0-9])*((/dataset/[a-zA-Z0-9](-*[a-zA-Z0-9])*)\|(/version/[a-zA-Z0-9](-*[a-zA-Z0-9])*))?$` | The Amazon Resource Name (ARN) of the entities detection job. It is a unique, fully qualified identifier for the job. It includes the Amazon Web Services account, Amazon Web Services Region, and the job ID. The format of the ARN is as follows:<br>`arn:<partition>:comprehend:<region>:<account-id>:entities-detection-job/<job-id>`<br>The following is an example job ARN:<br>`arn:aws:comprehend:us-west-2:111122223333:entities-detection-job/1234abcd12ab34cd56ef1234567890ab` |
| `JobStatus` | [JobStatus](shapes-1.md#jobstatus) |  | The status of the job.<br>- SUBMITTED - The job has been received and is queued for processing.<br>- IN_PROGRESS - Amazon Comprehend is processing the job.<br>- COMPLETED - The job was successfully completed and the output is available.<br>- FAILED - The job did not complete. To get details, use the [DescribeEntitiesDetectionJob](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_DescribeEntitiesDetectionJob.html) operation.<br>- STOP_REQUESTED - Amazon Comprehend has received a stop request for the job and is processing the request.<br>- STOPPED - The job was successfully stopped without completing. |
| `EntityRecognizerArn` | string | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:entity-recognizer/[a-zA-Z0-9](-*[a-zA-Z0-9])*(/version/[a-zA-Z0-9](-*[a-zA-Z0-9])*)?$` | The ARN of the custom entity recognition model. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`KmsKeyValidationException`](shapes-1.md#kmskeyvalidationexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-1.md#resourceunavailableexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`TooManyTagsException`](shapes-2.md#toomanytagsexception)

### `StartEventsDetectionJob`

- Starts an asynchronous event detection job for a collection of documents.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.StartEventsDetectionJob`
- CLI: `aws comprehend start-events-detection-job`
- boto3: `start_events_detection_job` (client `comprehend`)
- IAM actions: `comprehend:StartEventsDetectionJob`, `comprehend:TagResource`, `iam:PassRole`

Request (`StartEventsDetectionJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InputDataConfig` | [InputDataConfig](shapes-1.md#inputdataconfig) | yes |  | Specifies the format and location of the input data for the job. |
| `OutputDataConfig` | [OutputDataConfig](shapes-1.md#outputdataconfig) | yes |  | Specifies where to send the output files. |
| `DataAccessRoleArn` | string | yes | length 20..2048; pattern `^arn:aws(-[^:]+)?:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the IAM role that grants Amazon Comprehend read access to your input data. |
| `JobName` | string | no | length 1..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The identifier of the events detection job. |
| `LanguageCode` | [LanguageCode](shapes-1.md#languagecode) | yes |  | The language code of the input documents. |
| `ClientRequestToken` | string | no | length 1..64; pattern `^[a-zA-Z0-9-]+$` | An unique identifier for the request. If you don't set the client request token, Amazon Comprehend generates one. |
| `TargetEventTypes` | list<string> | yes | length 1.. | The types of events to detect in the input documents. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | Tags to associate with the events detection job. A tag is a key-value pair that adds metadata to a resource used by Amazon Comprehend. For example, a tag with "Sales" as the key might be added to a resource to indicate its use by the sales department. |

Response (`StartEventsDetectionJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobId` | string | length 1..32; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The identifier assigned to the events detection job. |
| `JobArn` | string | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:[a-zA-Z0-9-]{1,64}/[a-zA-Z0-9](-*[a-zA-Z0-9])*((/dataset/[a-zA-Z0-9](-*[a-zA-Z0-9])*)\|(/version/[a-zA-Z0-9](-*[a-zA-Z0-9])*))?$` | The Amazon Resource Name (ARN) of the events detection job. It is a unique, fully qualified identifier for the job. It includes the Amazon Web Services account, Amazon Web Services Region, and the job ID. The format of the ARN is as follows:<br>`arn:<partition>:comprehend:<region>:<account-id>:events-detection-job/<job-id>`<br>The following is an example job ARN:<br>`arn:aws:comprehend:us-west-2:111122223333:events-detection-job/1234abcd12ab34cd56ef1234567890ab` |
| `JobStatus` | [JobStatus](shapes-1.md#jobstatus) |  | The status of the events detection job. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`KmsKeyValidationException`](shapes-1.md#kmskeyvalidationexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`TooManyTagsException`](shapes-2.md#toomanytagsexception)

### `StartFlywheelIteration`

- Start the flywheel iteration.This operation uses any new datasets to train a new model version. For more information about flywheels, see [Flywheel overview](https://docs.aws.amazon.com/comprehend/latest/dg/flywheels-about.html) in the Amazon Comprehend Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.StartFlywheelIteration`
- CLI: `aws comprehend start-flywheel-iteration`
- boto3: `start_flywheel_iteration` (client `comprehend`)
- IAM actions: `comprehend:StartFlywheelIteration`

Request (`StartFlywheelIterationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FlywheelArn` | string | yes | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:flywheel/[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The ARN of the flywheel. |
| `ClientRequestToken` | string | no | length 1..64; pattern `^[a-zA-Z0-9-]+$` | A unique identifier for the request. If you don't set the client request token, Amazon Comprehend generates one. |

Response (`StartFlywheelIterationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FlywheelArn` | string | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:flywheel/[a-zA-Z0-9](-*[a-zA-Z0-9])*$` |  |
| `FlywheelIterationId` | string | length 0..63; pattern `^[0-9]{8}T[0-9]{6}Z$` |  |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `StartKeyPhrasesDetectionJob`

- Starts an asynchronous key phrase detection job for a collection of documents. Use the [DescribeKeyPhrasesDetectionJob](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_DescribeKeyPhrasesDetectionJob.html) operation to track the status of a job.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.StartKeyPhrasesDetectionJob`
- CLI: `aws comprehend start-key-phrases-detection-job`
- boto3: `start_key_phrases_detection_job` (client `comprehend`)
- IAM actions: `comprehend:StartKeyPhrasesDetectionJob`, `comprehend:TagResource`, `iam:PassRole`

Request (`StartKeyPhrasesDetectionJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InputDataConfig` | [InputDataConfig](shapes-1.md#inputdataconfig) | yes |  | Specifies the format and location of the input data for the job. |
| `OutputDataConfig` | [OutputDataConfig](shapes-1.md#outputdataconfig) | yes |  | Specifies where to send the output files. |
| `DataAccessRoleArn` | string | yes | length 20..2048; pattern `^arn:aws(-[^:]+)?:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the IAM role that grants Amazon Comprehend read access to your input data. For more information, see [Role-based permissions](https://docs.aws.amazon.com/comprehend/latest/dg/security_iam_id-based-policy-examples.html#auth-role-permissions). |
| `JobName` | string | no | length 1..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The identifier of the job. |
| `LanguageCode` | [LanguageCode](shapes-1.md#languagecode) | yes |  | The language of the input documents. You can specify any of the primary languages supported by Amazon Comprehend. All documents must be in the same language. |
| `ClientRequestToken` | string | no | length 1..64; pattern `^[a-zA-Z0-9-]+$` | A unique identifier for the request. If you don't set the client request token, Amazon Comprehend generates one. |
| `VolumeKmsKeyId` | string | no | length 0..2048; pattern `^\p{ASCII}+$` | ID for the Amazon Web Services Key Management Service (KMS) key that Amazon Comprehend uses to encrypt data on the storage volume attached to the ML compute instance(s) that process the analysis job. The VolumeKmsKeyId can be either of the following formats:<br>- KMS Key ID: `"1234abcd-12ab-34cd-56ef-1234567890ab"`<br>- Amazon Resource Name (ARN) of a KMS Key: `"arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab"` |
| `VpcConfig` | [VpcConfig](shapes-2.md#vpcconfig) | no |  | Configuration parameters for an optional private Virtual Private Cloud (VPC) containing the resources you are using for your key phrases detection job. For more information, see [Amazon VPC](https://docs.aws.amazon.com/vpc/latest/userguide/what-is-amazon-vpc.html). |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | Tags to associate with the key phrases detection job. A tag is a key-value pair that adds metadata to a resource used by Amazon Comprehend. For example, a tag with "Sales" as the key might be added to a resource to indicate its use by the sales department. |

Response (`StartKeyPhrasesDetectionJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobId` | string | length 1..32; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The identifier generated for the job. To get the status of a job, use this identifier with the [DescribeKeyPhrasesDetectionJob](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_DescribeKeyPhrasesDetectionJob.html) operation. |
| `JobArn` | string | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:[a-zA-Z0-9-]{1,64}/[a-zA-Z0-9](-*[a-zA-Z0-9])*((/dataset/[a-zA-Z0-9](-*[a-zA-Z0-9])*)\|(/version/[a-zA-Z0-9](-*[a-zA-Z0-9])*))?$` | The Amazon Resource Name (ARN) of the key phrase detection job. It is a unique, fully qualified identifier for the job. It includes the Amazon Web Services account, Amazon Web Services Region, and the job ID. The format of the ARN is as follows:<br>`arn:<partition>:comprehend:<region>:<account-id>:key-phrases-detection-job/<job-id>`<br>The following is an example job ARN:<br>`arn:aws:comprehend:us-west-2:111122223333:key-phrases-detection-job/1234abcd12ab34cd56ef1234567890ab` |
| `JobStatus` | [JobStatus](shapes-1.md#jobstatus) |  | The status of the job.<br>- SUBMITTED - The job has been received and is queued for processing.<br>- IN_PROGRESS - Amazon Comprehend is processing the job.<br>- COMPLETED - The job was successfully completed and the output is available.<br>- FAILED - The job did not complete. To get details, use the [DescribeKeyPhrasesDetectionJob](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_DescribeKeyPhrasesDetectionJob.html) operation. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`KmsKeyValidationException`](shapes-1.md#kmskeyvalidationexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`TooManyTagsException`](shapes-2.md#toomanytagsexception)

### `StartPiiEntitiesDetectionJob`

- Starts an asynchronous PII entity detection job for a collection of documents.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.StartPiiEntitiesDetectionJob`
- CLI: `aws comprehend start-pii-entities-detection-job`
- boto3: `start_pii_entities_detection_job` (client `comprehend`)
- IAM actions: `comprehend:StartPiiEntitiesDetectionJob`, `comprehend:TagResource`, `iam:PassRole`

Request (`StartPiiEntitiesDetectionJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InputDataConfig` | [InputDataConfig](shapes-1.md#inputdataconfig) | yes |  | The input properties for a PII entities detection job. |
| `OutputDataConfig` | [OutputDataConfig](shapes-1.md#outputdataconfig) | yes |  | Provides conﬁguration parameters for the output of PII entity detection jobs. |
| `Mode` | [PiiEntitiesDetectionMode](shapes-1.md#piientitiesdetectionmode) | yes |  | Specifies whether the output provides the locations (offsets) of PII entities or a file in which PII entities are redacted. |
| `RedactionConfig` | [RedactionConfig](shapes-1.md#redactionconfig) | no |  | Provides configuration parameters for PII entity redaction.<br>This parameter is required if you set the `Mode` parameter to `ONLY_REDACTION`. In that case, you must provide a `RedactionConfig` definition that includes the `PiiEntityTypes` parameter. |
| `DataAccessRoleArn` | string | yes | length 20..2048; pattern `^arn:aws(-[^:]+)?:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the IAM role that grants Amazon Comprehend read access to your input data. |
| `JobName` | string | no | length 1..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The identifier of the job. |
| `LanguageCode` | [LanguageCode](shapes-1.md#languagecode) | yes |  | The language of the input documents. Enter the language code for English (en) or Spanish (es). |
| `ClientRequestToken` | string | no | length 1..64; pattern `^[a-zA-Z0-9-]+$` | A unique identifier for the request. If you don't set the client request token, Amazon Comprehend generates one. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | Tags to associate with the PII entities detection job. A tag is a key-value pair that adds metadata to a resource used by Amazon Comprehend. For example, a tag with "Sales" as the key might be added to a resource to indicate its use by the sales department. |

Response (`StartPiiEntitiesDetectionJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobId` | string | length 1..32; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The identifier generated for the job. |
| `JobArn` | string | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:[a-zA-Z0-9-]{1,64}/[a-zA-Z0-9](-*[a-zA-Z0-9])*((/dataset/[a-zA-Z0-9](-*[a-zA-Z0-9])*)\|(/version/[a-zA-Z0-9](-*[a-zA-Z0-9])*))?$` | The Amazon Resource Name (ARN) of the PII entity detection job. It is a unique, fully qualified identifier for the job. It includes the Amazon Web Services account, Amazon Web Services Region, and the job ID. The format of the ARN is as follows:<br>`arn:<partition>:comprehend:<region>:<account-id>:pii-entities-detection-job/<job-id>`<br>The following is an example job ARN:<br>`arn:aws:comprehend:us-west-2:111122223333:pii-entities-detection-job/1234abcd12ab34cd56ef1234567890ab` |
| `JobStatus` | [JobStatus](shapes-1.md#jobstatus) |  | The status of the job. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`KmsKeyValidationException`](shapes-1.md#kmskeyvalidationexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`TooManyTagsException`](shapes-2.md#toomanytagsexception)

### `StartSentimentDetectionJob`

- Starts an asynchronous sentiment detection job for a collection of documents. Use the [DescribeSentimentDetectionJob](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_DescribeSentimentDetectionJob.html) operation to track the status of a job.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.StartSentimentDetectionJob`
- CLI: `aws comprehend start-sentiment-detection-job`
- boto3: `start_sentiment_detection_job` (client `comprehend`)
- IAM actions: `comprehend:StartSentimentDetectionJob`, `comprehend:TagResource`, `iam:PassRole`

Request (`StartSentimentDetectionJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InputDataConfig` | [InputDataConfig](shapes-1.md#inputdataconfig) | yes |  | Specifies the format and location of the input data for the job. |
| `OutputDataConfig` | [OutputDataConfig](shapes-1.md#outputdataconfig) | yes |  | Specifies where to send the output files. |
| `DataAccessRoleArn` | string | yes | length 20..2048; pattern `^arn:aws(-[^:]+)?:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the IAM role that grants Amazon Comprehend read access to your input data. For more information, see [Role-based permissions](https://docs.aws.amazon.com/comprehend/latest/dg/security_iam_id-based-policy-examples.html#auth-role-permissions). |
| `JobName` | string | no | length 1..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The identifier of the job. |
| `LanguageCode` | [LanguageCode](shapes-1.md#languagecode) | yes |  | The language of the input documents. You can specify any of the primary languages supported by Amazon Comprehend. All documents must be in the same language. |
| `ClientRequestToken` | string | no | length 1..64; pattern `^[a-zA-Z0-9-]+$` | A unique identifier for the request. If you don't set the client request token, Amazon Comprehend generates one. |
| `VolumeKmsKeyId` | string | no | length 0..2048; pattern `^\p{ASCII}+$` | ID for the Amazon Web Services Key Management Service (KMS) key that Amazon Comprehend uses to encrypt data on the storage volume attached to the ML compute instance(s) that process the analysis job. The VolumeKmsKeyId can be either of the following formats:<br>- KMS Key ID: `"1234abcd-12ab-34cd-56ef-1234567890ab"`<br>- Amazon Resource Name (ARN) of a KMS Key: `"arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab"` |
| `VpcConfig` | [VpcConfig](shapes-2.md#vpcconfig) | no |  | Configuration parameters for an optional private Virtual Private Cloud (VPC) containing the resources you are using for your sentiment detection job. For more information, see [Amazon VPC](https://docs.aws.amazon.com/vpc/latest/userguide/what-is-amazon-vpc.html). |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | Tags to associate with the sentiment detection job. A tag is a key-value pair that adds metadata to a resource used by Amazon Comprehend. For example, a tag with "Sales" as the key might be added to a resource to indicate its use by the sales department. |

Response (`StartSentimentDetectionJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobId` | string | length 1..32; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The identifier generated for the job. To get the status of a job, use this identifier with the [DescribeSentimentDetectionJob](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_DescribeSentimentDetectionJob.html) operation. |
| `JobArn` | string | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:[a-zA-Z0-9-]{1,64}/[a-zA-Z0-9](-*[a-zA-Z0-9])*((/dataset/[a-zA-Z0-9](-*[a-zA-Z0-9])*)\|(/version/[a-zA-Z0-9](-*[a-zA-Z0-9])*))?$` | The Amazon Resource Name (ARN) of the sentiment detection job. It is a unique, fully qualified identifier for the job. It includes the Amazon Web Services account, Amazon Web Services Region, and the job ID. The format of the ARN is as follows:<br>`arn:<partition>:comprehend:<region>:<account-id>:sentiment-detection-job/<job-id>`<br>The following is an example job ARN:<br>`arn:aws:comprehend:us-west-2:111122223333:sentiment-detection-job/1234abcd12ab34cd56ef1234567890ab` |
| `JobStatus` | [JobStatus](shapes-1.md#jobstatus) |  | The status of the job.<br>- SUBMITTED - The job has been received and is queued for processing.<br>- IN_PROGRESS - Amazon Comprehend is processing the job.<br>- COMPLETED - The job was successfully completed and the output is available.<br>- FAILED - The job did not complete. To get details, use the [DescribeSentimentDetectionJob](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_DescribeSentimentDetectionJob.html) operation. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`KmsKeyValidationException`](shapes-1.md#kmskeyvalidationexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`TooManyTagsException`](shapes-2.md#toomanytagsexception)

### `StartTargetedSentimentDetectionJob`

- Starts an asynchronous targeted sentiment detection job for a collection of documents. Use the `DescribeTargetedSentimentDetectionJob` operation to track the status of a job.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.StartTargetedSentimentDetectionJob`
- CLI: `aws comprehend start-targeted-sentiment-detection-job`
- boto3: `start_targeted_sentiment_detection_job` (client `comprehend`)
- IAM actions: `comprehend:StartTargetedSentimentDetectionJob`, `comprehend:TagResource`, `iam:PassRole`

Request (`StartTargetedSentimentDetectionJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InputDataConfig` | [InputDataConfig](shapes-1.md#inputdataconfig) | yes |  |  |
| `OutputDataConfig` | [OutputDataConfig](shapes-1.md#outputdataconfig) | yes |  | Specifies where to send the output files. |
| `DataAccessRoleArn` | string | yes | length 20..2048; pattern `^arn:aws(-[^:]+)?:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the IAM role that grants Amazon Comprehend read access to your input data. For more information, see [Role-based permissions](https://docs.aws.amazon.com/comprehend/latest/dg/security_iam_id-based-policy-examples.html#auth-role-permissions). |
| `JobName` | string | no | length 1..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The identifier of the job. |
| `LanguageCode` | [LanguageCode](shapes-1.md#languagecode) | yes |  | The language of the input documents. Currently, English is the only supported language. |
| `ClientRequestToken` | string | no | length 1..64; pattern `^[a-zA-Z0-9-]+$` | A unique identifier for the request. If you don't set the client request token, Amazon Comprehend generates one. |
| `VolumeKmsKeyId` | string | no | length 0..2048; pattern `^\p{ASCII}+$` | ID for the KMS key that Amazon Comprehend uses to encrypt data on the storage volume attached to the ML compute instance(s) that process the analysis job. The VolumeKmsKeyId can be either of the following formats:<br>- KMS Key ID: `"1234abcd-12ab-34cd-56ef-1234567890ab"`<br>- Amazon Resource Name (ARN) of a KMS Key: `"arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab"` |
| `VpcConfig` | [VpcConfig](shapes-2.md#vpcconfig) | no |  |  |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | Tags to associate with the targeted sentiment detection job. A tag is a key-value pair that adds metadata to a resource used by Amazon Comprehend. For example, a tag with "Sales" as the key might be added to a resource to indicate its use by the sales department. |

Response (`StartTargetedSentimentDetectionJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobId` | string | length 1..32; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The identifier generated for the job. To get the status of a job, use this identifier with the `DescribeTargetedSentimentDetectionJob` operation. |
| `JobArn` | string | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:[a-zA-Z0-9-]{1,64}/[a-zA-Z0-9](-*[a-zA-Z0-9])*((/dataset/[a-zA-Z0-9](-*[a-zA-Z0-9])*)\|(/version/[a-zA-Z0-9](-*[a-zA-Z0-9])*))?$` | The Amazon Resource Name (ARN) of the targeted sentiment detection job. It is a unique, fully qualified identifier for the job. It includes the Amazon Web Services account, Amazon Web Services Region, and the job ID. The format of the ARN is as follows:<br>`arn:<partition>:comprehend:<region>:<account-id>:targeted-sentiment-detection-job/<job-id>`<br>The following is an example job ARN:<br>`arn:aws:comprehend:us-west-2:111122223333:targeted-sentiment-detection-job/1234abcd12ab34cd56ef1234567890ab` |
| `JobStatus` | [JobStatus](shapes-1.md#jobstatus) |  | The status of the job.<br>- SUBMITTED - The job has been received and is queued for processing.<br>- IN_PROGRESS - Amazon Comprehend is processing the job.<br>- COMPLETED - The job was successfully completed and the output is available.<br>- FAILED - The job did not complete. To get details, use the `DescribeTargetedSentimentDetectionJob` operation. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`KmsKeyValidationException`](shapes-1.md#kmskeyvalidationexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`TooManyTagsException`](shapes-2.md#toomanytagsexception)

### `StartTopicsDetectionJob`

- Starts an asynchronous topic detection job. Use the `DescribeTopicsDetectionJob` operation to track the status of a job.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.StartTopicsDetectionJob`
- CLI: `aws comprehend start-topics-detection-job`
- boto3: `start_topics_detection_job` (client `comprehend`)
- IAM actions: `comprehend:StartTopicsDetectionJob`, `comprehend:TagResource`, `iam:PassRole`

Request (`StartTopicsDetectionJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InputDataConfig` | [InputDataConfig](shapes-1.md#inputdataconfig) | yes |  | Specifies the format and location of the input data for the job. |
| `OutputDataConfig` | [OutputDataConfig](shapes-1.md#outputdataconfig) | yes |  | Specifies where to send the output files. The output is a compressed archive with two files, `topic-terms.csv` that lists the terms associated with each topic, and `doc-topics.csv` that lists the documents associated with each topic |
| `DataAccessRoleArn` | string | yes | length 20..2048; pattern `^arn:aws(-[^:]+)?:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the IAM role that grants Amazon Comprehend read access to your input data. For more information, see [Role-based permissions](https://docs.aws.amazon.com/comprehend/latest/dg/security_iam_id-based-policy-examples.html#auth-role-permissions). |
| `JobName` | string | no | length 1..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The identifier of the job. |
| `NumberOfTopics` | integer | no | range 1..100 | The number of topics to detect. |
| `ClientRequestToken` | string | no | length 1..64; pattern `^[a-zA-Z0-9-]+$` | A unique identifier for the request. If you do not set the client request token, Amazon Comprehend generates one. |
| `VolumeKmsKeyId` | string | no | length 0..2048; pattern `^\p{ASCII}+$` | ID for the Amazon Web Services Key Management Service (KMS) key that Amazon Comprehend uses to encrypt data on the storage volume attached to the ML compute instance(s) that process the analysis job. The VolumeKmsKeyId can be either of the following formats:<br>- KMS Key ID: `"1234abcd-12ab-34cd-56ef-1234567890ab"`<br>- Amazon Resource Name (ARN) of a KMS Key: `"arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab"` |
| `VpcConfig` | [VpcConfig](shapes-2.md#vpcconfig) | no |  | Configuration parameters for an optional private Virtual Private Cloud (VPC) containing the resources you are using for your topic detection job. For more information, see [Amazon VPC](https://docs.aws.amazon.com/vpc/latest/userguide/what-is-amazon-vpc.html). |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no |  | Tags to associate with the topics detection job. A tag is a key-value pair that adds metadata to a resource used by Amazon Comprehend. For example, a tag with "Sales" as the key might be added to a resource to indicate its use by the sales department. |

Response (`StartTopicsDetectionJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobId` | string | length 1..32; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The identifier generated for the job. To get the status of the job, use this identifier with the `DescribeTopicsDetectionJob` operation. |
| `JobArn` | string | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:[a-zA-Z0-9-]{1,64}/[a-zA-Z0-9](-*[a-zA-Z0-9])*((/dataset/[a-zA-Z0-9](-*[a-zA-Z0-9])*)\|(/version/[a-zA-Z0-9](-*[a-zA-Z0-9])*))?$` | The Amazon Resource Name (ARN) of the topics detection job. It is a unique, fully qualified identifier for the job. It includes the Amazon Web Services account, Amazon Web Services Region, and the job ID. The format of the ARN is as follows:<br>`arn:<partition>:comprehend:<region>:<account-id>:topics-detection-job/<job-id>`<br>The following is an example job ARN:<br>`arn:aws:comprehend:us-west-2:111122223333:topics-detection-job/1234abcd12ab34cd56ef1234567890ab` |
| `JobStatus` | [JobStatus](shapes-1.md#jobstatus) |  | The status of the job:<br>- SUBMITTED - The job has been received and is queued for processing.<br>- IN_PROGRESS - Amazon Comprehend is processing the job.<br>- COMPLETED - The job was successfully completed and the output is available.<br>- FAILED - The job did not complete. To get details, use the `DescribeTopicsDetectionJob` operation. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`KmsKeyValidationException`](shapes-1.md#kmskeyvalidationexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception), [`TooManyTagsException`](shapes-2.md#toomanytagsexception)

### `StopDominantLanguageDetectionJob`

- Stops a dominant language detection job in progress.<br>If the job state is `IN_PROGRESS` the job is marked for termination and put into the `STOP_REQUESTED` state. If the job completes before it can be stopped, it is put into the `COMPLETED` state; otherwise the job is stopped and put into the `STOPPED` state.<br>If the job is in the `COMPLETED` or `FAILED` state when you call the `StopDominantLanguageDetectionJob` operation, the operation returns a 400 Internal Request Exception.<br>When a job is stopped, any documents already processed are written to the output location.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.StopDominantLanguageDetectionJob`
- CLI: `aws comprehend stop-dominant-language-detection-job`
- boto3: `stop_dominant_language_detection_job` (client `comprehend`)
- IAM actions: `comprehend:StopDominantLanguageDetectionJob`

Request (`StopDominantLanguageDetectionJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | yes | length 1..32; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The identifier of the dominant language detection job to stop. |

Response (`StopDominantLanguageDetectionJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobId` | string | length 1..32; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The identifier of the dominant language detection job to stop. |
| `JobStatus` | [JobStatus](shapes-1.md#jobstatus) |  | Either `STOP_REQUESTED` if the job is currently running, or `STOPPED` if the job was previously stopped with the `StopDominantLanguageDetectionJob` operation. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`JobNotFoundException`](shapes-1.md#jobnotfoundexception)

### `StopEntitiesDetectionJob`

- Stops an entities detection job in progress.<br>If the job state is `IN_PROGRESS` the job is marked for termination and put into the `STOP_REQUESTED` state. If the job completes before it can be stopped, it is put into the `COMPLETED` state; otherwise the job is stopped and put into the `STOPPED` state.<br>If the job is in the `COMPLETED` or `FAILED` state when you call the `StopEntitiesDetectionJob` operation, the operation returns a 400 Internal Request Exception.<br>When a job is stopped, any documents already processed are written to the output location.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.StopEntitiesDetectionJob`
- CLI: `aws comprehend stop-entities-detection-job`
- boto3: `stop_entities_detection_job` (client `comprehend`)
- IAM actions: `comprehend:StopEntitiesDetectionJob`

Request (`StopEntitiesDetectionJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | yes | length 1..32; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The identifier of the entities detection job to stop. |

Response (`StopEntitiesDetectionJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobId` | string | length 1..32; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The identifier of the entities detection job to stop. |
| `JobStatus` | [JobStatus](shapes-1.md#jobstatus) |  | Either `STOP_REQUESTED` if the job is currently running, or `STOPPED` if the job was previously stopped with the `StopEntitiesDetectionJob` operation. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`JobNotFoundException`](shapes-1.md#jobnotfoundexception)

### `StopEventsDetectionJob`

- Stops an events detection job in progress.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.StopEventsDetectionJob`
- CLI: `aws comprehend stop-events-detection-job`
- boto3: `stop_events_detection_job` (client `comprehend`)
- IAM actions: `comprehend:StopEventsDetectionJob`

Request (`StopEventsDetectionJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | yes | length 1..32; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The identifier of the events detection job to stop. |

Response (`StopEventsDetectionJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobId` | string | length 1..32; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The identifier of the events detection job to stop. |
| `JobStatus` | [JobStatus](shapes-1.md#jobstatus) |  | The status of the events detection job. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`JobNotFoundException`](shapes-1.md#jobnotfoundexception)

### `StopKeyPhrasesDetectionJob`

- Stops a key phrases detection job in progress.<br>If the job state is `IN_PROGRESS` the job is marked for termination and put into the `STOP_REQUESTED` state. If the job completes before it can be stopped, it is put into the `COMPLETED` state; otherwise the job is stopped and put into the `STOPPED` state.<br>If the job is in the `COMPLETED` or `FAILED` state when you call the `StopKeyPhrasesDetectionJob` operation, the operation returns a 400 Internal Request Exception.<br>When a job is stopped, any documents already processed are written to the output location.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.StopKeyPhrasesDetectionJob`
- CLI: `aws comprehend stop-key-phrases-detection-job`
- boto3: `stop_key_phrases_detection_job` (client `comprehend`)
- IAM actions: `comprehend:StopKeyPhrasesDetectionJob`

Request (`StopKeyPhrasesDetectionJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | yes | length 1..32; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The identifier of the key phrases detection job to stop. |

Response (`StopKeyPhrasesDetectionJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobId` | string | length 1..32; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The identifier of the key phrases detection job to stop. |
| `JobStatus` | [JobStatus](shapes-1.md#jobstatus) |  | Either `STOP_REQUESTED` if the job is currently running, or `STOPPED` if the job was previously stopped with the `StopKeyPhrasesDetectionJob` operation. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`JobNotFoundException`](shapes-1.md#jobnotfoundexception)

### `StopPiiEntitiesDetectionJob`

- Stops a PII entities detection job in progress.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.StopPiiEntitiesDetectionJob`
- CLI: `aws comprehend stop-pii-entities-detection-job`
- boto3: `stop_pii_entities_detection_job` (client `comprehend`)
- IAM actions: `comprehend:StopPiiEntitiesDetectionJob`

Request (`StopPiiEntitiesDetectionJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | yes | length 1..32; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The identifier of the PII entities detection job to stop. |

Response (`StopPiiEntitiesDetectionJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobId` | string | length 1..32; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The identifier of the PII entities detection job to stop. |
| `JobStatus` | [JobStatus](shapes-1.md#jobstatus) |  | The status of the PII entities detection job. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`JobNotFoundException`](shapes-1.md#jobnotfoundexception)

### `StopSentimentDetectionJob`

- Stops a sentiment detection job in progress.<br>If the job state is `IN_PROGRESS`, the job is marked for termination and put into the `STOP_REQUESTED` state. If the job completes before it can be stopped, it is put into the `COMPLETED` state; otherwise the job is be stopped and put into the `STOPPED` state.<br>If the job is in the `COMPLETED` or `FAILED` state when you call the `StopSentimentDetectionJob` operation, the operation returns a 400 Internal Request Exception.<br>When a job is stopped, any documents already processed are written to the output location.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.StopSentimentDetectionJob`
- CLI: `aws comprehend stop-sentiment-detection-job`
- boto3: `stop_sentiment_detection_job` (client `comprehend`)
- IAM actions: `comprehend:StopSentimentDetectionJob`

Request (`StopSentimentDetectionJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | yes | length 1..32; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The identifier of the sentiment detection job to stop. |

Response (`StopSentimentDetectionJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobId` | string | length 1..32; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The identifier of the sentiment detection job to stop. |
| `JobStatus` | [JobStatus](shapes-1.md#jobstatus) |  | Either `STOP_REQUESTED` if the job is currently running, or `STOPPED` if the job was previously stopped with the `StopSentimentDetectionJob` operation. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`JobNotFoundException`](shapes-1.md#jobnotfoundexception)

### `StopTargetedSentimentDetectionJob`

- Stops a targeted sentiment detection job in progress.<br>If the job state is `IN_PROGRESS`, the job is marked for termination and put into the `STOP_REQUESTED` state. If the job completes before it can be stopped, it is put into the `COMPLETED` state; otherwise the job is be stopped and put into the `STOPPED` state.<br>If the job is in the `COMPLETED` or `FAILED` state when you call the `StopTargetedSentimentDetectionJob` operation, the operation returns a 400 Internal Request Exception.<br>When a job is stopped, any documents already processed are written to the output location.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.StopTargetedSentimentDetectionJob`
- CLI: `aws comprehend stop-targeted-sentiment-detection-job`
- boto3: `stop_targeted_sentiment_detection_job` (client `comprehend`)
- IAM actions: `comprehend:StopTargetedSentimentDetectionJob`

Request (`StopTargetedSentimentDetectionJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | yes | length 1..32; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The identifier of the targeted sentiment detection job to stop. |

Response (`StopTargetedSentimentDetectionJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobId` | string | length 1..32; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-%@]*)$` | The identifier of the targeted sentiment detection job to stop. |
| `JobStatus` | [JobStatus](shapes-1.md#jobstatus) |  | Either `STOP_REQUESTED` if the job is currently running, or `STOPPED` if the job was previously stopped with the `StopTargetedSentimentDetectionJob` operation. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`JobNotFoundException`](shapes-1.md#jobnotfoundexception)

### `StopTrainingDocumentClassifier`

- Stops a document classifier training job while in progress.<br>If the training job state is `TRAINING`, the job is marked for termination and put into the `STOP_REQUESTED` state. If the training job completes before it can be stopped, it is put into the `TRAINED`; otherwise the training job is stopped and put into the `STOPPED` state and the service sends back an HTTP 200 response with an empty HTTP body.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.StopTrainingDocumentClassifier`
- CLI: `aws comprehend stop-training-document-classifier`
- boto3: `stop_training_document_classifier` (client `comprehend`)
- IAM actions: `comprehend:StopTrainingDocumentClassifier`

Request (`StopTrainingDocumentClassifierRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DocumentClassifierArn` | string | yes | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:document-classifier/[a-zA-Z0-9](-*[a-zA-Z0-9])*(/version/[a-zA-Z0-9](-*[a-zA-Z0-9])*)?$` | The Amazon Resource Name (ARN) that identifies the document classifier currently being trained. |

Response (`StopTrainingDocumentClassifierResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `StopTrainingEntityRecognizer`

- Stops an entity recognizer training job while in progress.<br>If the training job state is `TRAINING`, the job is marked for termination and put into the `STOP_REQUESTED` state. If the training job completes before it can be stopped, it is put into the `TRAINED`; otherwise the training job is stopped and putted into the `STOPPED` state and the service sends back an HTTP 200 response with an empty HTTP body.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.StopTrainingEntityRecognizer`
- CLI: `aws comprehend stop-training-entity-recognizer`
- boto3: `stop_training_entity_recognizer` (client `comprehend`)
- IAM actions: `comprehend:StopTrainingEntityRecognizer`

Request (`StopTrainingEntityRecognizerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EntityRecognizerArn` | string | yes | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:entity-recognizer/[a-zA-Z0-9](-*[a-zA-Z0-9])*(/version/[a-zA-Z0-9](-*[a-zA-Z0-9])*)?$` | The Amazon Resource Name (ARN) that identifies the entity recognizer currently being trained. |

Response (`StopTrainingEntityRecognizerResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `TagResource`

- Associates a specific tag with an Amazon Comprehend resource. A tag is a key-value pair that adds as a metadata to a resource used by Amazon Comprehend. For example, a tag with "Sales" as the key might be added to a resource to indicate its use by the sales department.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.TagResource`
- CLI: `aws comprehend tag-resource`
- boto3: `tag_resource` (client `comprehend`)
- IAM actions: `comprehend:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:[a-zA-Z0-9-]{1,64}/[a-zA-Z0-9](-*[a-zA-Z0-9])*((/dataset/[a-zA-Z0-9](-*[a-zA-Z0-9])*)\|(/version/[a-zA-Z0-9](-*[a-zA-Z0-9])*))?$` | The Amazon Resource Name (ARN) of the given Amazon Comprehend resource to which you want to associate the tags. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | yes |  | Tags being associated with a specific Amazon Comprehend resource. There can be a maximum of 50 tags (both existing and pending) associated with a specific resource. |

Response (`TagResourceResponse`):

(no members)

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyTagsException`](shapes-2.md#toomanytagsexception)

### `UntagResource`

- Removes a specific tag associated with an Amazon Comprehend resource.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.UntagResource`
- CLI: `aws comprehend untag-resource`
- boto3: `untag_resource` (client `comprehend`)
- IAM actions: `comprehend:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:[a-zA-Z0-9-]{1,64}/[a-zA-Z0-9](-*[a-zA-Z0-9])*((/dataset/[a-zA-Z0-9](-*[a-zA-Z0-9])*)\|(/version/[a-zA-Z0-9](-*[a-zA-Z0-9])*))?$` | The Amazon Resource Name (ARN) of the given Amazon Comprehend resource from which you want to remove the tags. |
| `TagKeys` | list<string> | yes |  | The initial part of a key-value pair that forms a tag being removed from a given resource. For example, a tag with "Sales" as the key might be added to a resource to indicate its use by the sales department. Keys must be unique and cannot be duplicated for a particular resource. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyTagKeysException`](shapes-2.md#toomanytagkeysexception)

### `UpdateEndpoint`

- Updates information about the specified endpoint. For information about endpoints, see [Managing endpoints](https://docs.aws.amazon.com/comprehend/latest/dg/manage-endpoints.html).
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.UpdateEndpoint`
- CLI: `aws comprehend update-endpoint`
- boto3: `update_endpoint` (client `comprehend`)
- IAM actions: `comprehend:UpdateEndpoint`, `iam:PassRole`

Request (`UpdateEndpointRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointArn` | string | yes | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:(document-classifier-endpoint\|entity-recognizer-endpoint)/[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The Amazon Resource Number (ARN) of the endpoint being updated. |
| `DesiredModelArn` | string | no | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:(document-classifier\|entity-recognizer)/[a-zA-Z0-9](-*[a-zA-Z0-9])*(/version/[a-zA-Z0-9](-*[a-zA-Z0-9])*)?$` | The ARN of the new model to use when updating an existing endpoint. |
| `DesiredInferenceUnits` | integer | no | range 1.. | The desired number of inference units to be used by the model using this endpoint. Each inference unit represents of a throughput of 100 characters per second. |
| `DesiredDataAccessRoleArn` | string | no | length 20..2048; pattern `^arn:aws(-[^:]+)?:iam::[0-9]{12}:role/.+$` | Data access role ARN to use in case the new model is encrypted with a customer CMK. |
| `FlywheelArn` | string | no | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:flywheel/[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The Amazon Resource Number (ARN) of the flywheel |

Response (`UpdateEndpointResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DesiredModelArn` | string | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:(document-classifier\|entity-recognizer)/[a-zA-Z0-9](-*[a-zA-Z0-9])*(/version/[a-zA-Z0-9](-*[a-zA-Z0-9])*)?$` | The Amazon Resource Number (ARN) of the new model. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceLimitExceededException`](shapes-1.md#resourcelimitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-1.md#resourceunavailableexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `UpdateFlywheel`

- Update the configuration information for an existing flywheel.
- HTTP: `POST /` with `X-Amz-Target: Comprehend_20171127.UpdateFlywheel`
- CLI: `aws comprehend update-flywheel`
- boto3: `update_flywheel` (client `comprehend`)
- IAM actions: `comprehend:UpdateFlywheel`, `iam:PassRole`

Request (`UpdateFlywheelRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FlywheelArn` | string | yes | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:flywheel/[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The Amazon Resource Number (ARN) of the flywheel to update. |
| `ActiveModelArn` | string | no | length 0..256; pattern `^arn:aws(-[^:]+)?:comprehend:[a-zA-Z0-9-]*:[0-9]{12}:(document-classifier\|entity-recognizer)/[a-zA-Z0-9](-*[a-zA-Z0-9])*(/version/[a-zA-Z0-9](-*[a-zA-Z0-9])*)?$` | The Amazon Resource Number (ARN) of the active model version. |
| `DataAccessRoleArn` | string | no | length 20..2048; pattern `^arn:aws(-[^:]+)?:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the IAM role that grants Amazon Comprehend permission to access the flywheel data. |
| `DataSecurityConfig` | [UpdateDataSecurityConfig](shapes-2.md#updatedatasecurityconfig) | no |  | Flywheel data security configuration. |

Response (`UpdateFlywheelResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FlywheelProperties` | [FlywheelProperties](shapes-2.md#flywheelproperties) |  | The flywheel properties. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`KmsKeyValidationException`](shapes-1.md#kmskeyvalidationexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/comprehend/service/2017-11-27/comprehend-2017-11-27.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_comprehend.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/comprehend/2017-11-27/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Corrected from the official docs: the model documentation of `StartDominantLanguageDetectionJob` says "Use the operation to track the status of a job."; the pinned model has no operation name at that place (only the two spaces around it remain), so the sentence names no API there; the API Reference page has the name, as a link to the operation page. The Amazon Comprehend API Reference (StartDominantLanguageDetectionJob) (https://docs.aws.amazon.com/comprehend/latest/APIReference/API_StartDominantLanguageDetectionJob.html, retrieved 2026-12-17) states "Use the DescribeDominantLanguageDetectionJob operation to track the status of a job.". The page shows the corrected text "Starts an asynchronous dominant language detection job for a collection of documents. Use the [DescribeDominantLanguageDetectionJob](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_DescribeDominantLanguageDetectionJob.html) operation to track the status of a job." instead of the model text.
- Corrected from the official docs: the model documentation of `StartEntitiesDetectionJob` says "Use the operation to track the status of a job."; the pinned model has no operation name at that place (only the two spaces around it remain), so the sentence names no API there; the API Reference page has the name, as a link to the operation page. The Amazon Comprehend API Reference (StartEntitiesDetectionJob) (https://docs.aws.amazon.com/comprehend/latest/APIReference/API_StartEntitiesDetectionJob.html, retrieved 2026-12-17) states "Use the DescribeEntitiesDetectionJob operation to track the status of a job.". The page shows the corrected text "Starts an asynchronous entity detection job for a collection of documents. Use the [DescribeEntitiesDetectionJob](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_DescribeEntitiesDetectionJob.html) operation to track the status of a job.<br>This API can be used for either standard entity detection or custom entity recognition. In order to be used for custom entity recognition, the optional `EntityRecognizerArn` must be used in order to provide access to the recognizer being used to detect the custom entity." instead of the model text.
- Corrected from the official docs: the model documentation of `StartKeyPhrasesDetectionJob` says "Use the operation to track the status of a job."; the pinned model has no operation name at that place (only the two spaces around it remain), so the sentence names no API there; the API Reference page has the name, as a link to the operation page. The Amazon Comprehend API Reference (StartKeyPhrasesDetectionJob) (https://docs.aws.amazon.com/comprehend/latest/APIReference/API_StartKeyPhrasesDetectionJob.html, retrieved 2026-12-17) states "Use the DescribeKeyPhrasesDetectionJob operation to track the status of a job.". The page shows the corrected text "Starts an asynchronous key phrase detection job for a collection of documents. Use the [DescribeKeyPhrasesDetectionJob](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_DescribeKeyPhrasesDetectionJob.html) operation to track the status of a job." instead of the model text.
- Corrected from the official docs: the model documentation of `StartSentimentDetectionJob` says "Use the operation to track the status of a job."; the pinned model has no operation name at that place (only the two spaces around it remain), so the sentence names no API there; the API Reference page has the name, as a link to the operation page. The Amazon Comprehend API Reference (StartSentimentDetectionJob) (https://docs.aws.amazon.com/comprehend/latest/APIReference/API_StartSentimentDetectionJob.html, retrieved 2026-12-17) states "Use the DescribeSentimentDetectionJob operation to track the status of a job.". The page shows the corrected text "Starts an asynchronous sentiment detection job for a collection of documents. Use the [DescribeSentimentDetectionJob](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_DescribeSentimentDetectionJob.html) operation to track the status of a job." instead of the model text.
- Corrected from the official docs: the model documentation of `StartTopicsDetectionJob` says "Use the DescribeTopicDetectionJob operation to track the status of a job."; the operation is `DescribeTopicsDetectionJob`; the model has no operation `DescribeTopicDetectionJob`, https://docs.aws.amazon.com/comprehend/latest/APIReference/API_DescribeTopicDetectionJob.md returns HTTP 404 (checked 2026-12-17), and the API Reference page of `StartTopicsDetectionJob` repeats the model text. The Amazon Comprehend API Reference (DescribeTopicsDetectionJob) (https://docs.aws.amazon.com/comprehend/latest/APIReference/API_DescribeTopicsDetectionJob.html, retrieved 2026-12-17) states "Gets the properties associated with a topic detection job. Use this operation to get the status of a detection job.". The page shows the corrected text "Starts an asynchronous topic detection job. Use the `DescribeTopicsDetectionJob` operation to track the status of a job." instead of the model text.
- Corrected from the official docs: the model documentation of `StopEntitiesDetectionJob` says "when you call the StopDominantLanguageDetectionJob operation"; the sentence names `StopDominantLanguageDetectionJob`, the operation that stops dominant language detection jobs; this operation is `StopEntitiesDetectionJob`, which the `JobStatus` member of its own response names. The API Reference page repeats the model text. The Amazon Comprehend API Reference (StopEntitiesDetectionJob, `JobStatus`) (https://docs.aws.amazon.com/comprehend/latest/APIReference/API_StopEntitiesDetectionJob.html, retrieved 2026-12-17) states "Either `STOP_REQUESTED` if the job is currently running, or `STOPPED` if the job was previously stopped with the `StopEntitiesDetectionJob` operation.". The page shows the corrected text "Stops an entities detection job in progress.<br>If the job state is `IN_PROGRESS` the job is marked for termination and put into the `STOP_REQUESTED` state. If the job completes before it can be stopped, it is put into the `COMPLETED` state; otherwise the job is stopped and put into the `STOPPED` state.<br>If the job is in the `COMPLETED` or `FAILED` state when you call the `StopEntitiesDetectionJob` operation, the operation returns a 400 Internal Request Exception.<br>When a job is stopped, any documents already processed are written to the output location." instead of the model text.
- Corrected from the official docs: the model documentation of `StopKeyPhrasesDetectionJob` says "when you call the StopDominantLanguageDetectionJob operation"; the sentence names `StopDominantLanguageDetectionJob`, the operation that stops dominant language detection jobs; this operation is `StopKeyPhrasesDetectionJob`, which the `JobStatus` member of its own response names. The API Reference page repeats the model text. The Amazon Comprehend API Reference (StopKeyPhrasesDetectionJob, `JobStatus`) (https://docs.aws.amazon.com/comprehend/latest/APIReference/API_StopKeyPhrasesDetectionJob.html, retrieved 2026-12-17) states "Either `STOP_REQUESTED` if the job is currently running, or `STOPPED` if the job was previously stopped with the `StopKeyPhrasesDetectionJob` operation.". The page shows the corrected text "Stops a key phrases detection job in progress.<br>If the job state is `IN_PROGRESS` the job is marked for termination and put into the `STOP_REQUESTED` state. If the job completes before it can be stopped, it is put into the `COMPLETED` state; otherwise the job is stopped and put into the `STOPPED` state.<br>If the job is in the `COMPLETED` or `FAILED` state when you call the `StopKeyPhrasesDetectionJob` operation, the operation returns a 400 Internal Request Exception.<br>When a job is stopped, any documents already processed are written to the output location." instead of the model text.
- Corrected from the official docs: the model documentation of `StopSentimentDetectionJob` says "when you call the StopDominantLanguageDetectionJob operation"; the sentence names `StopDominantLanguageDetectionJob`, the operation that stops dominant language detection jobs; this operation is `StopSentimentDetectionJob`, which the `JobStatus` member of its own response names. The API Reference page repeats the model text. The Amazon Comprehend API Reference (StopSentimentDetectionJob, `JobStatus`) (https://docs.aws.amazon.com/comprehend/latest/APIReference/API_StopSentimentDetectionJob.html, retrieved 2026-12-17) states "Either `STOP_REQUESTED` if the job is currently running, or `STOPPED` if the job was previously stopped with the `StopSentimentDetectionJob` operation.". The page shows the corrected text "Stops a sentiment detection job in progress.<br>If the job state is `IN_PROGRESS`, the job is marked for termination and put into the `STOP_REQUESTED` state. If the job completes before it can be stopped, it is put into the `COMPLETED` state; otherwise the job is be stopped and put into the `STOPPED` state.<br>If the job is in the `COMPLETED` or `FAILED` state when you call the `StopSentimentDetectionJob` operation, the operation returns a 400 Internal Request Exception.<br>When a job is stopped, any documents already processed are written to the output location." instead of the model text.
- Corrected from the official docs: the model documentation of `StopTargetedSentimentDetectionJob` says "when you call the StopDominantLanguageDetectionJob operation"; the sentence names `StopDominantLanguageDetectionJob`, the operation that stops dominant language detection jobs; this operation is `StopTargetedSentimentDetectionJob`. The API Reference page repeats the model text here and in the response member `JobStatus`, so the correction rests on the page's own operation name and first sentence. The Amazon Comprehend API Reference (StopTargetedSentimentDetectionJob) (https://docs.aws.amazon.com/comprehend/latest/APIReference/API_StopTargetedSentimentDetectionJob.html, retrieved 2026-12-17) states "Stops a targeted sentiment detection job in progress.". The page shows the corrected text "Stops a targeted sentiment detection job in progress.<br>If the job state is `IN_PROGRESS`, the job is marked for termination and put into the `STOP_REQUESTED` state. If the job completes before it can be stopped, it is put into the `COMPLETED` state; otherwise the job is be stopped and put into the `STOPPED` state.<br>If the job is in the `COMPLETED` or `FAILED` state when you call the `StopTargetedSentimentDetectionJob` operation, the operation returns a 400 Internal Request Exception.<br>When a job is stopped, any documents already processed are written to the output location." instead of the model text.
- Corrected from the official docs: the model documentation of `StartDominantLanguageDetectionJobResponse.JobId` says "use this identifier with the operation."; the pinned model has no operation name at that place (only the two spaces around it remain), so the sentence names no API there; the API Reference page has the name, as a link to the operation page. The Amazon Comprehend API Reference (StartDominantLanguageDetectionJob, `JobId`) (https://docs.aws.amazon.com/comprehend/latest/APIReference/API_StartDominantLanguageDetectionJob.html, retrieved 2026-12-17) states "use this identifier with the DescribeDominantLanguageDetectionJob operation.". The table shows the corrected text "The identifier generated for the job. To get the status of a job, use this identifier with the [DescribeDominantLanguageDetectionJob](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_DescribeDominantLanguageDetectionJob.html) operation." instead of the model text.
- Corrected from the official docs: the model documentation of `StartDominantLanguageDetectionJobResponse.JobStatus` says "To get details, use the operation."; the pinned model has no operation name at that place (only the two spaces around it remain), so the sentence names no API there; the API Reference page has the name, as a link to the operation page. The Amazon Comprehend API Reference (StartDominantLanguageDetectionJob, `JobStatus`) (https://docs.aws.amazon.com/comprehend/latest/APIReference/API_StartDominantLanguageDetectionJob.html, retrieved 2026-12-17) states "To get details, use the DescribeDominantLanguageDetectionJob operation.". The table shows the corrected text "The status of the job.<br>- SUBMITTED - The job has been received and is queued for processing.<br>- IN_PROGRESS - Amazon Comprehend is processing the job.<br>- COMPLETED - The job was successfully completed and the output is available.<br>- FAILED - The job did not complete. To get details, use the [DescribeDominantLanguageDetectionJob](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_DescribeDominantLanguageDetectionJob.html) operation." instead of the model text.
- Corrected from the official docs: the model documentation of `StartEntitiesDetectionJobResponse.JobId` says "use this identifier with the operation."; the pinned model has no operation name at that place (only the two spaces around it remain), so the sentence names no API there; the API Reference page has the name, as a link to the operation page. The Amazon Comprehend API Reference (StartEntitiesDetectionJob, `JobId`) (https://docs.aws.amazon.com/comprehend/latest/APIReference/API_StartEntitiesDetectionJob.html, retrieved 2026-12-17) states "use this identifier with the DescribeEntitiesDetectionJob operation.". The table shows the corrected text "The identifier generated for the job. To get the status of job, use this identifier with the [DescribeEntitiesDetectionJob](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_DescribeEntitiesDetectionJob.html) operation." instead of the model text.
- Corrected from the official docs: the model documentation of `StartEntitiesDetectionJobResponse.JobStatus` says "To get details, use the operation."; the pinned model has no operation name at that place (only the two spaces around it remain), so the sentence names no API there; the API Reference page has the name, as a link to the operation page. The Amazon Comprehend API Reference (StartEntitiesDetectionJob, `JobStatus`) (https://docs.aws.amazon.com/comprehend/latest/APIReference/API_StartEntitiesDetectionJob.html, retrieved 2026-12-17) states "To get details, use the DescribeEntitiesDetectionJob operation.". The table shows the corrected text "The status of the job.<br>- SUBMITTED - The job has been received and is queued for processing.<br>- IN_PROGRESS - Amazon Comprehend is processing the job.<br>- COMPLETED - The job was successfully completed and the output is available.<br>- FAILED - The job did not complete. To get details, use the [DescribeEntitiesDetectionJob](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_DescribeEntitiesDetectionJob.html) operation.<br>- STOP_REQUESTED - Amazon Comprehend has received a stop request for the job and is processing the request.<br>- STOPPED - The job was successfully stopped without completing." instead of the model text.
- Corrected from the official docs: the model documentation of `StartEventsDetectionJobResponse.JobId` says "An unique identifier for the request. If you don't set the client request token"; that is the description of the request member `ClientRequestToken` (the same sentence is on `StartEventsDetectionJobRequest`), while this member is the identifier of the job that the operation started; the API Reference page of `StartEventsDetectionJob` repeats the model text, and the data type `EventsDetectionJobProperties` describes the same identifier as below. The Amazon Comprehend API Reference (EventsDetectionJobProperties, `JobId`) (https://docs.aws.amazon.com/comprehend/latest/APIReference/API_EventsDetectionJobProperties.html, retrieved 2026-12-17) states "The identifier assigned to the events detection job.". The table shows the corrected text "The identifier assigned to the events detection job." instead of the model text.
- Corrected from the official docs: the model documentation of `StartKeyPhrasesDetectionJobResponse.JobId` says "use this identifier with the operation."; the pinned model has no operation name at that place (only the two spaces around it remain), so the sentence names no API there; the API Reference page has the name, as a link to the operation page. The Amazon Comprehend API Reference (StartKeyPhrasesDetectionJob, `JobId`) (https://docs.aws.amazon.com/comprehend/latest/APIReference/API_StartKeyPhrasesDetectionJob.html, retrieved 2026-12-17) states "use this identifier with the DescribeKeyPhrasesDetectionJob operation.". The table shows the corrected text "The identifier generated for the job. To get the status of a job, use this identifier with the [DescribeKeyPhrasesDetectionJob](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_DescribeKeyPhrasesDetectionJob.html) operation." instead of the model text.
- Corrected from the official docs: the model documentation of `StartKeyPhrasesDetectionJobResponse.JobStatus` says "To get details, use the operation."; the pinned model has no operation name at that place (only the two spaces around it remain), so the sentence names no API there; the API Reference page has the name, as a link to the operation page. The Amazon Comprehend API Reference (StartKeyPhrasesDetectionJob, `JobStatus`) (https://docs.aws.amazon.com/comprehend/latest/APIReference/API_StartKeyPhrasesDetectionJob.html, retrieved 2026-12-17) states "To get details, use the DescribeKeyPhrasesDetectionJob operation.". The table shows the corrected text "The status of the job.<br>- SUBMITTED - The job has been received and is queued for processing.<br>- IN_PROGRESS - Amazon Comprehend is processing the job.<br>- COMPLETED - The job was successfully completed and the output is available.<br>- FAILED - The job did not complete. To get details, use the [DescribeKeyPhrasesDetectionJob](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_DescribeKeyPhrasesDetectionJob.html) operation." instead of the model text.
- Corrected from the official docs: the model documentation of `StartSentimentDetectionJobResponse.JobId` says "use this identifier with the operation."; the pinned model has no operation name at that place (only the two spaces around it remain), so the sentence names no API there; the API Reference page has the name, as a link to the operation page. The Amazon Comprehend API Reference (StartSentimentDetectionJob, `JobId`) (https://docs.aws.amazon.com/comprehend/latest/APIReference/API_StartSentimentDetectionJob.html, retrieved 2026-12-17) states "use this identifier with the DescribeSentimentDetectionJob operation.". The table shows the corrected text "The identifier generated for the job. To get the status of a job, use this identifier with the [DescribeSentimentDetectionJob](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_DescribeSentimentDetectionJob.html) operation." instead of the model text.
- Corrected from the official docs: the model documentation of `StartSentimentDetectionJobResponse.JobStatus` says "To get details, use the operation."; the pinned model has no operation name at that place (only the two spaces around it remain), so the sentence names no API there; the API Reference page has the name, as a link to the operation page. The Amazon Comprehend API Reference (StartSentimentDetectionJob, `JobStatus`) (https://docs.aws.amazon.com/comprehend/latest/APIReference/API_StartSentimentDetectionJob.html, retrieved 2026-12-17) states "To get details, use the DescribeSentimentDetectionJob operation.". The table shows the corrected text "The status of the job.<br>- SUBMITTED - The job has been received and is queued for processing.<br>- IN_PROGRESS - Amazon Comprehend is processing the job.<br>- COMPLETED - The job was successfully completed and the output is available.<br>- FAILED - The job did not complete. To get details, use the [DescribeSentimentDetectionJob](https://docs.aws.amazon.com/comprehend/latest/APIReference/API_DescribeSentimentDetectionJob.html) operation." instead of the model text.
- Corrected from the official docs: the model documentation of `StartTopicsDetectionJobResponse.JobId` says "use this identifier with the DescribeTopicDetectionJob operation"; the operation is `DescribeTopicsDetectionJob`; the model has no operation `DescribeTopicDetectionJob`, https://docs.aws.amazon.com/comprehend/latest/APIReference/API_DescribeTopicDetectionJob.md returns HTTP 404 (checked 2026-12-17), and the API Reference page of `StartTopicsDetectionJob` repeats the model text. The Amazon Comprehend API Reference (DescribeTopicsDetectionJob) (https://docs.aws.amazon.com/comprehend/latest/APIReference/API_DescribeTopicsDetectionJob.html, retrieved 2026-12-17) states "Gets the properties associated with a topic detection job. Use this operation to get the status of a detection job.". The table shows the corrected text "The identifier generated for the job. To get the status of the job, use this identifier with the `DescribeTopicsDetectionJob` operation." instead of the model text.
- Corrected from the official docs: the model documentation of `StartTopicsDetectionJobResponse.JobArn` says `arn:aws:comprehend:us-west-2:111122223333:document-classification-job/1234abcd12ab34cd56ef1234567890ab`; that is the ARN of a document classification job; the format given in the same description (`arn:<partition>:comprehend:<region>:<account-id>:topics-detection-job/<job-id>`) and the example of `TopicsDetectionJobProperties.JobArn` in the same model have the resource type `topics-detection-job`. The API Reference page of `StartTopicsDetectionJob` repeats the model example. The Amazon Comprehend API Reference (TopicsDetectionJobProperties, `JobArn`) (https://docs.aws.amazon.com/comprehend/latest/APIReference/API_TopicsDetectionJobProperties.html, retrieved 2026-12-17) states "`arn:aws:comprehend:us-west-2:111122223333:topics-detection-job/1234abcd12ab34cd56ef1234567890ab`". The table shows the corrected text "The Amazon Resource Name (ARN) of the topics detection job. It is a unique, fully qualified identifier for the job. It includes the Amazon Web Services account, Amazon Web Services Region, and the job ID. The format of the ARN is as follows:<br>`arn:<partition>:comprehend:<region>:<account-id>:topics-detection-job/<job-id>`<br>The following is an example job ARN:<br>`arn:aws:comprehend:us-west-2:111122223333:topics-detection-job/1234abcd12ab34cd56ef1234567890ab`" instead of the model text.
- Corrected from the official docs: the model documentation of `StartTopicsDetectionJobResponse.JobStatus` says "To get details, use the DescribeTopicDetectionJob operation."; the operation is `DescribeTopicsDetectionJob`; the model has no operation `DescribeTopicDetectionJob`, https://docs.aws.amazon.com/comprehend/latest/APIReference/API_DescribeTopicDetectionJob.md returns HTTP 404 (checked 2026-12-17), and the API Reference page of `StartTopicsDetectionJob` repeats the model text. The Amazon Comprehend API Reference (DescribeTopicsDetectionJob) (https://docs.aws.amazon.com/comprehend/latest/APIReference/API_DescribeTopicsDetectionJob.html, retrieved 2026-12-17) states "Gets the properties associated with a topic detection job. Use this operation to get the status of a detection job.". The table shows the corrected text "The status of the job:<br>- SUBMITTED - The job has been received and is queued for processing.<br>- IN_PROGRESS - Amazon Comprehend is processing the job.<br>- COMPLETED - The job was successfully completed and the output is available.<br>- FAILED - The job did not complete. To get details, use the `DescribeTopicsDetectionJob` operation." instead of the model text.
- Corrected from the official docs: the model documentation of `StopTargetedSentimentDetectionJobResponse.JobStatus` says "previously stopped with the StopSentimentDetectionJob operation"; the sentence names `StopSentimentDetectionJob`, which stops sentiment detection jobs ("Stops a sentiment detection job in progress.", https://docs.aws.amazon.com/comprehend/latest/APIReference/API_StopSentimentDetectionJob.html); a targeted sentiment detection job is stopped with `StopTargetedSentimentDetectionJob`, the operation of this response. The API Reference page repeats the model text, so the correction rests on the page's own operation name and first sentence. The Amazon Comprehend API Reference (StopTargetedSentimentDetectionJob) (https://docs.aws.amazon.com/comprehend/latest/APIReference/API_StopTargetedSentimentDetectionJob.html, retrieved 2026-12-17) states "Stops a targeted sentiment detection job in progress.". The table shows the corrected text "Either `STOP_REQUESTED` if the job is currently running, or `STOPPED` if the job was previously stopped with the `StopTargetedSentimentDetectionJob` operation." instead of the model text.
- Source: https://docs.aws.amazon.com/cli/latest/reference/comprehend/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
