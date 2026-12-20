---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_comprehend.html
---

# Amazon Comprehend IAM actions, resources and condition keys (`comprehend`)

## Signature / Usage

Use `comprehend:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `comprehend` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/comprehend/latest/dg/security_iam_id-based-policy-examples.html (lines 392-406 of its Markdown twin https://docs.aws.amazon.com/comprehend/latest/dg/security_iam_id-based-policy-examples.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "AllowTopicModelingActions",
            "Effect": "Allow",
            "Action": [
                "comprehend:DescribeTopicsDetectionJob",
                "comprehend:ListTopicsDetectionJobs",
                "comprehend:StartTopicsDetectionJob"
            ],
            "Resource": "*"
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `comprehend:BatchDetectDominantLanguage` | Grants permission to detect the language or languages present in the list of text documents | Read | not listed | not listed |
| `comprehend:BatchDetectEntities` | Grants permission to detect the named entities ("People", "Places", "Locations", etc) within the given list of text documents | Read | not listed | not listed |
| `comprehend:BatchDetectKeyPhrases` | Grants permission to detect the phrases in the list of text documents that are most indicative of the content | Read | not listed | not listed |
| `comprehend:BatchDetectSentiment` | Grants permission to detect the sentiment of a text in the list of documents (Positive, Negative, Neutral, or Mixed) | Read | not listed | not listed |
| `comprehend:BatchDetectSyntax` | Grants permission to detect syntactic information (like Part of Speech, Tokens) in a list of text documents | Read | not listed | not listed |
| `comprehend:BatchDetectTargetedSentiment` | Grants permission to detect the sentiments associated with specific entities (such as brands or products) within the given list of text documents | Read | not listed | not listed |
| `comprehend:ClassifyDocument` | Grants permission to create a new document classification request to analyze a single document in real-time, using a previously created and trained custom model and an endpoint | Read | document-classifier-endpoint\* | `aws:ResourceTag/${TagKey}` |
| `comprehend:ContainsPiiEntities` | Grants permission to classify the personally identifiable information within given documents in real-time | Read | not listed | not listed |
| `comprehend:CreateDataset` | Grants permission to create a new dataset within a flywheel | Write | flywheel\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `comprehend:CreateDocumentClassifier` | Grants permission to create a new document classifier that you can use to categorize documents | Write | document-classifier\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `comprehend:ModelKmsKey`, `comprehend:OutputKmsKey`, `comprehend:VolumeKmsKey`, `comprehend:VpcSecurityGroupIds`, `comprehend:VpcSubnets` |
| `comprehend:CreateEndpoint` | Grants permission to create a model-specific endpoint for synchronous inference for a previously trained custom model | Write | document-classifier\*, document-classifier-endpoint\*, entity-recognizer\*, entity-recognizer-endpoint\*, flywheel | `aws:ResourceTag/${TagKey}`, `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `comprehend:CreateEntityRecognizer` | Grants permission to create an entity recognizer using submitted files | Write | entity-recognizer\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `comprehend:ModelKmsKey`, `comprehend:VolumeKmsKey`, `comprehend:VpcSecurityGroupIds`, `comprehend:VpcSubnets` |
| `comprehend:CreateFlywheel` | Grants permission to create a new flywheel that you can use to train model versions | Write | document-classifier, entity-recognizer, flywheel\* | `aws:ResourceTag/${TagKey}`, `aws:RequestTag/${TagKey}`, `aws:TagKeys`, `comprehend:DataLakeKmsKey`, `comprehend:ModelKmsKey`, `comprehend:VolumeKmsKey`, `comprehend:VpcSecurityGroupIds`, `comprehend:VpcSubnets` |
| `comprehend:DeleteDocumentClassifier` | Grants permission to delete a previously created document classifier | Write | document-classifier\* | `aws:ResourceTag/${TagKey}` |
| `comprehend:DeleteEndpoint` | Grants permission to delete a model-specific endpoint for a previously-trained custom model. All endpoints must be deleted in order for the model to be deleted | Write | document-classifier-endpoint\*, entity-recognizer-endpoint\* | `aws:ResourceTag/${TagKey}` |
| `comprehend:DeleteEntityRecognizer` | Grants permission to delete a submitted entity recognizer | Write | entity-recognizer\* | `aws:ResourceTag/${TagKey}` |
| `comprehend:DeleteFlywheel` | Grants permission to Delete a flywheel | Write | flywheel\* | `aws:ResourceTag/${TagKey}` |
| `comprehend:DeleteResourcePolicy` | Grants permission to remove policy on resource | Write | document-classifier\*, entity-recognizer\* | `aws:ResourceTag/${TagKey}` |
| `comprehend:DescribeDataset` | Grants permission to get the properties associated with a dataset | Read | flywheel-dataset\* | `aws:ResourceTag/${TagKey}` |
| `comprehend:DescribeDocumentClassificationJob` | Grants permission to get the properties associated with a document classification job | Read | document-classification-job\* | `aws:ResourceTag/${TagKey}` |
| `comprehend:DescribeDocumentClassifier` | Grants permission to get the properties associated with a document classifier | Read | document-classifier\* | `aws:ResourceTag/${TagKey}` |
| `comprehend:DescribeDominantLanguageDetectionJob` | Grants permission to get the properties associated with a dominant language detection job | Read | dominant-language-detection-job\* | `aws:ResourceTag/${TagKey}` |
| `comprehend:DescribeEndpoint` | Grants permission to get the properties associated with a specific endpoint. Use this operation to get the status of an endpoint | Read | document-classifier-endpoint\*, entity-recognizer-endpoint\* | `aws:ResourceTag/${TagKey}` |
| `comprehend:DescribeEntitiesDetectionJob` | Grants permission to get the properties associated with an entities detection job | Read | entities-detection-job\* | `aws:ResourceTag/${TagKey}` |
| `comprehend:DescribeEntityRecognizer` | Grants permission to provide details about an entity recognizer including status, S3 buckets containing training data, recognizer metadata, metrics, and so on | Read | entity-recognizer\* | `aws:ResourceTag/${TagKey}` |
| `comprehend:DescribeEventsDetectionJob` | Grants permission to get the properties associated with an Events detection job | Read | events-detection-job\* | `aws:ResourceTag/${TagKey}` |
| `comprehend:DescribeFlywheel` | Grants permission to get the properties associated with a flywheel | Read | flywheel\* | `aws:ResourceTag/${TagKey}` |
| `comprehend:DescribeFlywheelIteration` | Grants permission to get the properties associated with a flywheel iteration for a flywheel | Read | flywheel\* | `aws:ResourceTag/${TagKey}`, `comprehend:FlywheelIterationId` |
| `comprehend:DescribeKeyPhrasesDetectionJob` | Grants permission to get the properties associated with a key phrases detection job | Read | key-phrases-detection-job\* | `aws:ResourceTag/${TagKey}` |
| `comprehend:DescribePiiEntitiesDetectionJob` | Grants permission to get the properties associated with a PII entities detection job | Read | pii-entities-detection-job\* | `aws:ResourceTag/${TagKey}` |
| `comprehend:DescribeResourcePolicy` | Grants permission to read attached policy on resource | Read | document-classifier\*, entity-recognizer\* | `aws:ResourceTag/${TagKey}` |
| `comprehend:DescribeSentimentDetectionJob` | Grants permission to get the properties associated with a sentiment detection job | Read | sentiment-detection-job\* | `aws:ResourceTag/${TagKey}` |
| `comprehend:DescribeTargetedSentimentDetectionJob` | Grants permission to get the properties associated with a targeted sentiment detection job | Read | targeted-sentiment-detection-job\* | `aws:ResourceTag/${TagKey}` |
| `comprehend:DescribeTopicsDetectionJob` | Grants permission to get the properties associated with a topic detection job | Read | topics-detection-job\* | `aws:ResourceTag/${TagKey}` |
| `comprehend:DetectDominantLanguage` | Grants permission to detect the language or languages present in the text | Read | not listed | not listed |
| `comprehend:DetectEntities` | Grants permission to detect the named entities ("People", "Places", "Locations", etc) within the given text document | Read | entity-recognizer-endpoint | `aws:ResourceTag/${TagKey}` |
| `comprehend:DetectKeyPhrases` | Grants permission to detect the phrases in the text that are most indicative of the content | Read | not listed | not listed |
| `comprehend:DetectPiiEntities` | Grants permission to detect the personally identifiable information entities ("Name", "SSN", "PIN", etc) within the given text document | Read | not listed | not listed |
| `comprehend:DetectSentiment` | Grants permission to detect the sentiment of a text in a document (Positive, Negative, Neutral, or Mixed) | Read | not listed | not listed |
| `comprehend:DetectSyntax` | Grants permission to detect syntactic information (like Part of Speech, Tokens) in a text document | Read | not listed | not listed |
| `comprehend:DetectTargetedSentiment` | Grants permission to detect the sentiments associated with specific entities (such as brands or products) in a document | Read | not listed | not listed |
| `comprehend:DetectToxicContent` | Grants permission to detect toxic content within the given list of text segments | Read | not listed | not listed |
| `comprehend:ImportModel` | Grants permission to import a trained Comprehend model | Write | document-classifier\*, entity-recognizer\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `comprehend:ModelKmsKey` |
| `comprehend:ListDatasets` | Grants permission to get a list of the Datasets associated with a flywheel | Read | flywheel\* | `aws:ResourceTag/${TagKey}` |
| `comprehend:ListDocumentClassificationJobs` | Grants permission to get a list of the document classification jobs that you have submitted | Read | not listed | not listed |
| `comprehend:ListDocumentClassifierSummaries` | Grants permission to get a list of summaries of the document classifiers that you have created | Read | not listed | not listed |
| `comprehend:ListDocumentClassifiers` | Grants permission to get a list of the document classifiers that you have created | Read | not listed | not listed |
| `comprehend:ListDominantLanguageDetectionJobs` | Grants permission to get a list of the dominant language detection jobs that you have submitted | Read | not listed | not listed |
| `comprehend:ListEndpoints` | Grants permission to get a list of all existing endpoints that you've created | Read | not listed | not listed |
| `comprehend:ListEntitiesDetectionJobs` | Grants permission to get a list of the entity detection jobs that you have submitted | Read | not listed | not listed |
| `comprehend:ListEntityRecognizerSummaries` | Grants permission to get a list of summaries for the entity recognizers that you have created | Read | not listed | not listed |
| `comprehend:ListEntityRecognizers` | Grants permission to get a list of the properties of all entity recognizers that you created, including recognizers currently in training | Read | not listed | not listed |
| `comprehend:ListEventsDetectionJobs` | Grants permission to get a list of Events detection jobs that you have submitted | Read | not listed | not listed |
| `comprehend:ListFlywheelIterationHistory` | Grants permission to get a list of iterations associated for a flywheel | Read | flywheel\* | `aws:ResourceTag/${TagKey}` |
| `comprehend:ListFlywheels` | Grants permission to get a list of the flywheels that you have created | Read | not listed | not listed |
| `comprehend:ListKeyPhrasesDetectionJobs` | Grants permission to get a list of key phrase detection jobs that you have submitted | Read | not listed | not listed |
| `comprehend:ListPiiEntitiesDetectionJobs` | Grants permission to get a list of PII entities detection jobs that you have submitted | Read | not listed | not listed |
| `comprehend:ListSentimentDetectionJobs` | Grants permission to get a list of sentiment detection jobs that you have submitted | Read | not listed | not listed |
| `comprehend:ListTagsForResource` | Grants permission to list tags for a resource | Read | document-classification-job, document-classifier, document-classifier-endpoint, dominant-language-detection-job, entities-detection-job, entity-recognizer, entity-recognizer-endpoint, events-detection-job, flywheel, flywheel-dataset, key-phrases-detection-job, pii-entities-detection-job, sentiment-detection-job, targeted-sentiment-detection-job, topics-detection-job | `aws:ResourceTag/${TagKey}` |
| `comprehend:ListTargetedSentimentDetectionJobs` | Grants permission to get a list of targeted sentiment detection jobs that you have submitted | Read | not listed | not listed |
| `comprehend:ListTopicsDetectionJobs` | Grants permission to get a list of the topic detection jobs that you have submitted | Read | not listed | not listed |
| `comprehend:PutResourcePolicy` | Grants permission to attach policy to resource | Write | document-classifier\*, entity-recognizer\* | `aws:ResourceTag/${TagKey}` |
| `comprehend:StartDocumentClassificationJob` | Grants permission to start an asynchronous document classification job | Write | document-classification-job\*, document-classifier, flywheel | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `comprehend:OutputKmsKey`, `comprehend:VolumeKmsKey`, `comprehend:VpcSecurityGroupIds`, `comprehend:VpcSubnets` |
| `comprehend:StartDominantLanguageDetectionJob` | Grants permission to start an asynchronous dominant language detection job for a collection of documents | Write | dominant-language-detection-job\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `comprehend:OutputKmsKey`, `comprehend:VolumeKmsKey`, `comprehend:VpcSecurityGroupIds`, `comprehend:VpcSubnets` |
| `comprehend:StartEntitiesDetectionJob` | Grants permission to start an asynchronous entity detection job for a collection of documents | Write | entities-detection-job\*, entity-recognizer, flywheel | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `comprehend:OutputKmsKey`, `comprehend:VolumeKmsKey`, `comprehend:VpcSecurityGroupIds`, `comprehend:VpcSubnets` |
| `comprehend:StartEventsDetectionJob` | Grants permission to start an asynchronous Events detection job for a collection of documents | Write | events-detection-job\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `comprehend:OutputKmsKey` |
| `comprehend:StartFlywheelIteration` | Grants permission to start a flywheel iteration for a flywheel | Write | flywheel\* | `aws:ResourceTag/${TagKey}` |
| `comprehend:StartKeyPhrasesDetectionJob` | Grants permission to start an asynchronous key phrase detection job for a collection of documents | Write | key-phrases-detection-job\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `comprehend:OutputKmsKey`, `comprehend:VolumeKmsKey`, `comprehend:VpcSecurityGroupIds`, `comprehend:VpcSubnets` |
| `comprehend:StartPiiEntitiesDetectionJob` | Grants permission to start an asynchronous PII entities detection job for a collection of documents | Write | pii-entities-detection-job\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `comprehend:OutputKmsKey` |
| `comprehend:StartSentimentDetectionJob` | Grants permission to start an asynchronous sentiment detection job for a collection of documents | Write | sentiment-detection-job\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `comprehend:OutputKmsKey`, `comprehend:VolumeKmsKey`, `comprehend:VpcSecurityGroupIds`, `comprehend:VpcSubnets` |
| `comprehend:StartTargetedSentimentDetectionJob` | Grants permission to start an asynchronous targeted sentiment detection job for a collection of documents | Write | targeted-sentiment-detection-job\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `comprehend:OutputKmsKey`, `comprehend:VolumeKmsKey`, `comprehend:VpcSecurityGroupIds`, `comprehend:VpcSubnets` |
| `comprehend:StartTopicsDetectionJob` | Grants permission to start an asynchronous job to detect the most common topics in the collection of documents and the phrases associated with each topic | Write | topics-detection-job\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `comprehend:OutputKmsKey`, `comprehend:VolumeKmsKey`, `comprehend:VpcSecurityGroupIds`, `comprehend:VpcSubnets` |
| `comprehend:StopDominantLanguageDetectionJob` | Grants permission to stop a dominant language detection job | Write | dominant-language-detection-job\* | `aws:ResourceTag/${TagKey}` |
| `comprehend:StopEntitiesDetectionJob` | Grants permission to stop an entity detection job | Write | entities-detection-job\* | `aws:ResourceTag/${TagKey}` |
| `comprehend:StopEventsDetectionJob` | Grants permission to stop an Events detection job | Write | events-detection-job\* | `aws:ResourceTag/${TagKey}` |
| `comprehend:StopKeyPhrasesDetectionJob` | Grants permission to stop a key phrase detection job | Write | key-phrases-detection-job\* | `aws:ResourceTag/${TagKey}` |
| `comprehend:StopPiiEntitiesDetectionJob` | Grants permission to stop a PII entities detection job | Write | pii-entities-detection-job\* | `aws:ResourceTag/${TagKey}` |
| `comprehend:StopSentimentDetectionJob` | Grants permission to stop a sentiment detection job | Write | sentiment-detection-job\* | `aws:ResourceTag/${TagKey}` |
| `comprehend:StopTargetedSentimentDetectionJob` | Grants permission to stop a targeted sentiment detection job | Write | targeted-sentiment-detection-job\* | `aws:ResourceTag/${TagKey}` |
| `comprehend:StopTrainingDocumentClassifier` | Grants permission to stop a previously created document classifier training job | Write | document-classifier\* | `aws:ResourceTag/${TagKey}` |
| `comprehend:StopTrainingEntityRecognizer` | Grants permission to stop a previously created entity recognizer training job | Write | entity-recognizer\* | `aws:ResourceTag/${TagKey}` |
| `comprehend:TagResource` | Grants permission to tag a resource with given key value pairs | Tagging, Write | document-classification-job, document-classifier, document-classifier-endpoint, dominant-language-detection-job, entities-detection-job, entity-recognizer, entity-recognizer-endpoint, events-detection-job, flywheel, flywheel-dataset, key-phrases-detection-job, pii-entities-detection-job, sentiment-detection-job, targeted-sentiment-detection-job, topics-detection-job | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `comprehend:UntagResource` | Grants permission to untag a resource with given key | Tagging, Write | document-classification-job, document-classifier, document-classifier-endpoint, dominant-language-detection-job, entities-detection-job, entity-recognizer, entity-recognizer-endpoint, events-detection-job, flywheel, flywheel-dataset, key-phrases-detection-job, pii-entities-detection-job, sentiment-detection-job, targeted-sentiment-detection-job, topics-detection-job | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `comprehend:UpdateEndpoint` | Grants permission to update information about the specified endpoint | Write | document-classifier-endpoint\*, entity-recognizer-endpoint\*, flywheel | `aws:ResourceTag/${TagKey}` |
| `comprehend:UpdateFlywheel` | Grants permission to Update a flywheel's configuration | Write | document-classifier, entity-recognizer, flywheel\* | `aws:ResourceTag/${TagKey}`, `comprehend:ModelKmsKey`, `comprehend:VolumeKmsKey`, `comprehend:VpcSecurityGroupIds`, `comprehend:VpcSubnets` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `document-classification-job` | `arn:${Partition}:comprehend:${Region}:${Account}:document-classification-job/${JobId}` | `aws:ResourceTag/${TagKey}` |
| `document-classifier` | `arn:${Partition}:comprehend:${Region}:${Account}:document-classifier/${DocumentClassifierName}` | `aws:ResourceTag/${TagKey}` |
| `document-classifier-endpoint` | `arn:${Partition}:comprehend:${Region}:${Account}:document-classifier-endpoint/${DocumentClassifierEndpointName}` | `aws:ResourceTag/${TagKey}` |
| `dominant-language-detection-job` | `arn:${Partition}:comprehend:${Region}:${Account}:dominant-language-detection-job/${JobId}` | `aws:ResourceTag/${TagKey}` |
| `entities-detection-job` | `arn:${Partition}:comprehend:${Region}:${Account}:entities-detection-job/${JobId}` | `aws:ResourceTag/${TagKey}` |
| `entity-recognizer` | `arn:${Partition}:comprehend:${Region}:${Account}:entity-recognizer/${EntityRecognizerName}` | `aws:ResourceTag/${TagKey}` |
| `entity-recognizer-endpoint` | `arn:${Partition}:comprehend:${Region}:${Account}:entity-recognizer-endpoint/${EntityRecognizerEndpointName}` | `aws:ResourceTag/${TagKey}` |
| `events-detection-job` | `arn:${Partition}:comprehend:${Region}:${Account}:events-detection-job/${JobId}` | `aws:ResourceTag/${TagKey}` |
| `flywheel` | `arn:${Partition}:comprehend:${Region}:${Account}:flywheel/${FlywheelName}` | `aws:ResourceTag/${TagKey}` |
| `flywheel-dataset` | `arn:${Partition}:comprehend:${Region}:${Account}:flywheel/${FlywheelName}/dataset/${DatasetName}` | `aws:ResourceTag/${TagKey}` |
| `key-phrases-detection-job` | `arn:${Partition}:comprehend:${Region}:${Account}:key-phrases-detection-job/${JobId}` | `aws:ResourceTag/${TagKey}` |
| `pii-entities-detection-job` | `arn:${Partition}:comprehend:${Region}:${Account}:pii-entities-detection-job/${JobId}` | `aws:ResourceTag/${TagKey}` |
| `sentiment-detection-job` | `arn:${Partition}:comprehend:${Region}:${Account}:sentiment-detection-job/${JobId}` | `aws:ResourceTag/${TagKey}` |
| `targeted-sentiment-detection-job` | `arn:${Partition}:comprehend:${Region}:${Account}:targeted-sentiment-detection-job/${JobId}` | `aws:ResourceTag/${TagKey}` |
| `topics-detection-job` | `arn:${Partition}:comprehend:${Region}:${Account}:topics-detection-job/${JobId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by requiring tag values present in a resource creation request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by requiring tag value associated with the resource | String |
| `aws:TagKeys` | Filters access by requiring the presence of mandatory tags in the request | ArrayOfString |
| `comprehend:DataLakeKmsKey` | Filters access by the DataLake Kms Key associated with the flywheel resource in the request | ARN |
| `comprehend:FlywheelIterationId` | Filters access by particular Iteration Id for a flywheel | String |
| `comprehend:ModelKmsKey` | Filters access by the model KMS key associated with the resource in the request | ARN |
| `comprehend:OutputKmsKey` | Filters access by the output KMS key associated with the resource in the request | ARN |
| `comprehend:VolumeKmsKey` | Filters access by the volume KMS key associated with the resource in the request | ARN |
| `comprehend:VpcSecurityGroupIds` | Filters access by the list of all VPC security group ids associated with the resource in the request | ArrayOfString |
| `comprehend:VpcSubnets` | Filters access by the list of all VPC subnets associated with the resource in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `BatchDetectDominantLanguage` | not listed | `comprehend:BatchDetectDominantLanguage` |
| `BatchDetectEntities` | not listed | `comprehend:BatchDetectEntities` |
| `BatchDetectKeyPhrases` | not listed | `comprehend:BatchDetectKeyPhrases` |
| `BatchDetectSentiment` | not listed | `comprehend:BatchDetectSentiment` |
| `BatchDetectSyntax` | not listed | `comprehend:BatchDetectSyntax` |
| `BatchDetectTargetedSentiment` | not listed | `comprehend:BatchDetectTargetedSentiment` |
| `ClassifyDocument` | not listed | `comprehend:ClassifyDocument` |
| `ContainsPiiEntities` | not listed | `comprehend:ContainsPiiEntities` |
| `CreateDataset` | not listed | `comprehend:CreateDataset`, `comprehend:TagResource` |
| `CreateDocumentClassifier` | not listed | `comprehend:CreateDocumentClassifier`, `comprehend:TagResource`, `iam:PassRole` |
| `CreateEndpoint` | not listed | `comprehend:CreateEndpoint`, `comprehend:TagResource`, `iam:PassRole` |
| `CreateEntityRecognizer` | not listed | `comprehend:CreateEntityRecognizer`, `comprehend:TagResource`, `iam:PassRole` |
| `CreateFlywheel` | not listed | `comprehend:CreateFlywheel`, `comprehend:TagResource`, `iam:PassRole` |
| `DeleteDocumentClassifier` | not listed | `comprehend:DeleteDocumentClassifier` |
| `DeleteEndpoint` | not listed | `comprehend:DeleteEndpoint` |
| `DeleteEntityRecognizer` | not listed | `comprehend:DeleteEntityRecognizer` |
| `DeleteFlywheel` | not listed | `comprehend:DeleteFlywheel` |
| `DeleteResourcePolicy` | not listed | `comprehend:DeleteResourcePolicy` |
| `DescribeDataset` | not listed | `comprehend:DescribeDataset` |
| `DescribeDocumentClassificationJob` | not listed | `comprehend:DescribeDocumentClassificationJob` |
| `DescribeDocumentClassifier` | not listed | `comprehend:DescribeDocumentClassifier` |
| `DescribeDominantLanguageDetectionJob` | not listed | `comprehend:DescribeDominantLanguageDetectionJob` |
| `DescribeEndpoint` | not listed | `comprehend:DescribeEndpoint` |
| `DescribeEntitiesDetectionJob` | not listed | `comprehend:DescribeEntitiesDetectionJob` |
| `DescribeEntityRecognizer` | not listed | `comprehend:DescribeEntityRecognizer` |
| `DescribeEventsDetectionJob` | not listed | `comprehend:DescribeEventsDetectionJob` |
| `DescribeFlywheel` | not listed | `comprehend:DescribeFlywheel` |
| `DescribeFlywheelIteration` | not listed | `comprehend:DescribeFlywheelIteration` |
| `DescribeKeyPhrasesDetectionJob` | not listed | `comprehend:DescribeKeyPhrasesDetectionJob` |
| `DescribePiiEntitiesDetectionJob` | not listed | `comprehend:DescribePiiEntitiesDetectionJob` |
| `DescribeResourcePolicy` | not listed | `comprehend:DescribeResourcePolicy` |
| `DescribeSentimentDetectionJob` | not listed | `comprehend:DescribeSentimentDetectionJob` |
| `DescribeTargetedSentimentDetectionJob` | not listed | `comprehend:DescribeTargetedSentimentDetectionJob` |
| `DescribeTopicsDetectionJob` | not listed | `comprehend:DescribeTopicsDetectionJob` |
| `DetectDominantLanguage` | not listed | `comprehend:DetectDominantLanguage` |
| `DetectEntities` | not listed | `comprehend:DetectEntities` |
| `DetectKeyPhrases` | not listed | `comprehend:DetectKeyPhrases` |
| `DetectPiiEntities` | not listed | `comprehend:DetectPiiEntities` |
| `DetectSentiment` | not listed | `comprehend:DetectSentiment` |
| `DetectSyntax` | not listed | `comprehend:DetectSyntax` |
| `DetectTargetedSentiment` | not listed | `comprehend:DetectTargetedSentiment` |
| `DetectToxicContent` | not listed | `comprehend:DetectToxicContent` |
| `ImportModel` | not listed | `comprehend:ImportModel`, `comprehend:TagResource`, `iam:PassRole` |
| `ListDatasets` | not listed | `comprehend:ListDatasets` |
| `ListDocumentClassificationJobs` | not listed | `comprehend:ListDocumentClassificationJobs` |
| `ListDocumentClassifierSummaries` | not listed | `comprehend:ListDocumentClassifierSummaries` |
| `ListDocumentClassifiers` | not listed | `comprehend:ListDocumentClassifiers` |
| `ListDominantLanguageDetectionJobs` | not listed | `comprehend:ListDominantLanguageDetectionJobs` |
| `ListEndpoints` | not listed | `comprehend:ListEndpoints` |
| `ListEntitiesDetectionJobs` | not listed | `comprehend:ListEntitiesDetectionJobs` |
| `ListEntityRecognizerSummaries` | not listed | `comprehend:ListEntityRecognizerSummaries` |
| `ListEntityRecognizers` | not listed | `comprehend:ListEntityRecognizers` |
| `ListEventsDetectionJobs` | not listed | `comprehend:ListEventsDetectionJobs` |
| `ListFlywheelIterationHistory` | not listed | `comprehend:ListFlywheelIterationHistory` |
| `ListFlywheels` | not listed | `comprehend:ListFlywheels` |
| `ListKeyPhrasesDetectionJobs` | not listed | `comprehend:ListKeyPhrasesDetectionJobs` |
| `ListPiiEntitiesDetectionJobs` | not listed | `comprehend:ListPiiEntitiesDetectionJobs` |
| `ListSentimentDetectionJobs` | not listed | `comprehend:ListSentimentDetectionJobs` |
| `ListTagsForResource` | not listed | `comprehend:ListTagsForResource` |
| `ListTargetedSentimentDetectionJobs` | not listed | `comprehend:ListTargetedSentimentDetectionJobs` |
| `ListTopicsDetectionJobs` | not listed | `comprehend:ListTopicsDetectionJobs` |
| `PutResourcePolicy` | not listed | `comprehend:PutResourcePolicy` |
| `StartDocumentClassificationJob` | not listed | `comprehend:StartDocumentClassificationJob`, `comprehend:TagResource`, `iam:PassRole` |
| `StartDominantLanguageDetectionJob` | not listed | `comprehend:StartDominantLanguageDetectionJob`, `comprehend:TagResource`, `iam:PassRole` |
| `StartEntitiesDetectionJob` | not listed | `comprehend:StartEntitiesDetectionJob`, `comprehend:TagResource`, `iam:PassRole` |
| `StartEventsDetectionJob` | not listed | `comprehend:StartEventsDetectionJob`, `comprehend:TagResource`, `iam:PassRole` |
| `StartFlywheelIteration` | not listed | `comprehend:StartFlywheelIteration` |
| `StartKeyPhrasesDetectionJob` | not listed | `comprehend:StartKeyPhrasesDetectionJob`, `comprehend:TagResource`, `iam:PassRole` |
| `StartPiiEntitiesDetectionJob` | not listed | `comprehend:StartPiiEntitiesDetectionJob`, `comprehend:TagResource`, `iam:PassRole` |
| `StartSentimentDetectionJob` | not listed | `comprehend:StartSentimentDetectionJob`, `comprehend:TagResource`, `iam:PassRole` |
| `StartTargetedSentimentDetectionJob` | not listed | `comprehend:StartTargetedSentimentDetectionJob`, `comprehend:TagResource`, `iam:PassRole` |
| `StartTopicsDetectionJob` | not listed | `comprehend:StartTopicsDetectionJob`, `comprehend:TagResource`, `iam:PassRole` |
| `StopDominantLanguageDetectionJob` | not listed | `comprehend:StopDominantLanguageDetectionJob` |
| `StopEntitiesDetectionJob` | not listed | `comprehend:StopEntitiesDetectionJob` |
| `StopEventsDetectionJob` | not listed | `comprehend:StopEventsDetectionJob` |
| `StopKeyPhrasesDetectionJob` | not listed | `comprehend:StopKeyPhrasesDetectionJob` |
| `StopPiiEntitiesDetectionJob` | not listed | `comprehend:StopPiiEntitiesDetectionJob` |
| `StopSentimentDetectionJob` | not listed | `comprehend:StopSentimentDetectionJob` |
| `StopTargetedSentimentDetectionJob` | not listed | `comprehend:StopTargetedSentimentDetectionJob` |
| `StopTrainingDocumentClassifier` | not listed | `comprehend:StopTrainingDocumentClassifier` |
| `StopTrainingEntityRecognizer` | not listed | `comprehend:StopTrainingEntityRecognizer` |
| `TagResource` | not listed | `comprehend:TagResource` |
| `UntagResource` | not listed | `comprehend:UntagResource` |
| `UpdateEndpoint` | not listed | `comprehend:UpdateEndpoint`, `iam:PassRole` |
| `UpdateFlywheel` | not listed | `comprehend:UpdateFlywheel`, `iam:PassRole` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_comprehend.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/comprehend/latest/dg/security_iam_id-based-policy-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/comprehend/latest/dg/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
