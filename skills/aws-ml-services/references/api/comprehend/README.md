# Amazon Comprehend API (comprehend)

| Name | Description | Path |
|---|---|---|
| `BatchDetectDominantLanguage` | Determines the dominant language of the input text for a batch of documents. | [operations-1.md](operations-1.md#batchdetectdominantlanguage) |
| `BatchDetectEntities` | Inspects the text of a batch of documents for named entities and returns information about them. | [operations-1.md](operations-1.md#batchdetectentities) |
| `BatchDetectKeyPhrases` | Detects the key noun phrases found in a batch of documents. | [operations-1.md](operations-1.md#batchdetectkeyphrases) |
| `BatchDetectSentiment` | Inspects a batch of documents and returns an inference of the prevailing sentiment, `POSITIVE`, `NEUTRAL`, `MIXED`, or ... | [operations-1.md](operations-1.md#batchdetectsentiment) |
| `BatchDetectSyntax` | Inspects the text of a batch of documents for the syntax and part of speech of the words in the document and returns ... | [operations-1.md](operations-1.md#batchdetectsyntax) |
| `BatchDetectTargetedSentiment` | Inspects a batch of documents and returns a sentiment analysis for each entity identified in the documents. | [operations-1.md](operations-1.md#batchdetecttargetedsentiment) |
| `ClassifyDocument` | Creates a classification request to analyze a single document in real-time. | [operations-1.md](operations-1.md#classifydocument) |
| `ContainsPiiEntities` | Analyzes input text for the presence of personally identifiable information (PII) and returns the labels of identified ... | [operations-1.md](operations-1.md#containspiientities) |
| `CreateDataset` | Creates a dataset to upload training or test data for a model associated with a flywheel. | [operations-1.md](operations-1.md#createdataset) |
| `CreateDocumentClassifier` | Creates a new document classifier that you can use to categorize documents. | [operations-1.md](operations-1.md#createdocumentclassifier) |
| `CreateEndpoint` | Creates a model-specific endpoint for synchronous inference for a previously trained custom model For information about ... | [operations-1.md](operations-1.md#createendpoint) |
| `CreateEntityRecognizer` | Creates an entity recognizer using submitted files. | [operations-1.md](operations-1.md#createentityrecognizer) |
| `CreateFlywheel` | A flywheel is an Amazon Web Services resource that orchestrates the ongoing training of a model for custom ... | [operations-1.md](operations-1.md#createflywheel) |
| `DeleteDocumentClassifier` | Deletes a previously created document classifier | [operations-1.md](operations-1.md#deletedocumentclassifier) |
| `DeleteEndpoint` | Deletes a model-specific endpoint for a previously-trained custom model. | [operations-1.md](operations-1.md#deleteendpoint) |
| `DeleteEntityRecognizer` | Deletes an entity recognizer. | [operations-1.md](operations-1.md#deleteentityrecognizer) |
| `DeleteFlywheel` | Deletes a flywheel. | [operations-1.md](operations-1.md#deleteflywheel) |
| `DeleteResourcePolicy` | Deletes a resource-based policy that is attached to a custom model. | [operations-1.md](operations-1.md#deleteresourcepolicy) |
| `DescribeDataset` | Returns information about the dataset that you specify. | [operations-1.md](operations-1.md#describedataset) |
| `DescribeDocumentClassificationJob` | Gets the properties associated with a document classification job. | [operations-1.md](operations-1.md#describedocumentclassificationjob) |
| `DescribeDocumentClassifier` | Gets the properties associated with a document classifier. | [operations-1.md](operations-1.md#describedocumentclassifier) |
| `DescribeDominantLanguageDetectionJob` | Gets the properties associated with a dominant language detection job. | [operations-1.md](operations-1.md#describedominantlanguagedetectionjob) |
| `DescribeEndpoint` | Gets the properties associated with a specific endpoint. | [operations-1.md](operations-1.md#describeendpoint) |
| `DescribeEntitiesDetectionJob` | Gets the properties associated with an entities detection job. | [operations-1.md](operations-1.md#describeentitiesdetectionjob) |
| `DescribeEntityRecognizer` | Provides details about an entity recognizer including status, S3 buckets containing training data, recognizer metadata, ... | [operations-1.md](operations-1.md#describeentityrecognizer) |
| `DescribeEventsDetectionJob` | Gets the status and details of an events detection job. | [operations-1.md](operations-1.md#describeeventsdetectionjob) |
| `DescribeFlywheel` | Provides configuration information about the flywheel. | [operations-1.md](operations-1.md#describeflywheel) |
| `DescribeFlywheelIteration` | Retrieve the configuration properties of a flywheel iteration. | [operations-1.md](operations-1.md#describeflywheeliteration) |
| `DescribeKeyPhrasesDetectionJob` | Gets the properties associated with a key phrases detection job. | [operations-1.md](operations-1.md#describekeyphrasesdetectionjob) |
| `DescribePiiEntitiesDetectionJob` | Gets the properties associated with a PII entities detection job. | [operations-1.md](operations-1.md#describepiientitiesdetectionjob) |
| `DescribeResourcePolicy` | Gets the details of a resource-based policy that is attached to a custom model, including the JSON body of the policy. | [operations-1.md](operations-1.md#describeresourcepolicy) |
| `DescribeSentimentDetectionJob` | Gets the properties associated with a sentiment detection job. | [operations-1.md](operations-1.md#describesentimentdetectionjob) |
| `DescribeTargetedSentimentDetectionJob` | Gets the properties associated with a targeted sentiment detection job. | [operations-1.md](operations-1.md#describetargetedsentimentdetectionjob) |
| `DescribeTopicsDetectionJob` | Gets the properties associated with a topic detection job. | [operations-1.md](operations-1.md#describetopicsdetectionjob) |
| `DetectDominantLanguage` | Determines the dominant language of the input text. | [operations-1.md](operations-1.md#detectdominantlanguage) |
| `DetectEntities` | Detects named entities in input text when you use the pre-trained model. | [operations-1.md](operations-1.md#detectentities) |
| `DetectKeyPhrases` | Detects the key noun phrases found in the text. | [operations-1.md](operations-1.md#detectkeyphrases) |
| `DetectPiiEntities` | Inspects the input text for entities that contain personally identifiable information (PII) and returns information ... | [operations-1.md](operations-1.md#detectpiientities) |
| `DetectSentiment` | Inspects text and returns an inference of the prevailing sentiment (`POSITIVE`, `NEUTRAL`, `MIXED`, or `NEGATIVE`). | [operations-1.md](operations-1.md#detectsentiment) |
| `DetectSyntax` | Inspects text for syntax and the part of speech of words in the document. | [operations-1.md](operations-1.md#detectsyntax) |
| `DetectTargetedSentiment` | Inspects the input text and returns a sentiment analysis for each entity identified in the text. | [operations-1.md](operations-1.md#detecttargetedsentiment) |
| `DetectToxicContent` | Performs toxicity analysis on the list of text strings that you provide as input. | [operations-1.md](operations-1.md#detecttoxiccontent) |
| `ImportModel` | Creates a new custom model that replicates a source custom model that you import. | [operations-1.md](operations-1.md#importmodel) |
| `ListDatasets` | List the datasets that you have configured in this Region. | [operations-1.md](operations-1.md#listdatasets) |
| `ListDocumentClassificationJobs` | Gets a list of the documentation classification jobs that you have submitted. | [operations-1.md](operations-1.md#listdocumentclassificationjobs) |
| `ListDocumentClassifierSummaries` | Gets a list of summaries of the document classifiers that you have created | [operations-1.md](operations-1.md#listdocumentclassifiersummaries) |
| `ListDocumentClassifiers` | Gets a list of the document classifiers that you have created. | [operations-1.md](operations-1.md#listdocumentclassifiers) |
| `ListDominantLanguageDetectionJobs` | Gets a list of the dominant language detection jobs that you have submitted. | [operations-1.md](operations-1.md#listdominantlanguagedetectionjobs) |
| `ListEndpoints` | Gets a list of all existing endpoints that you've created. | [operations-1.md](operations-1.md#listendpoints) |
| `ListEntitiesDetectionJobs` | Gets a list of the entity detection jobs that you have submitted. | [operations-1.md](operations-1.md#listentitiesdetectionjobs) |
| `ListEntityRecognizerSummaries` | Gets a list of summaries for the entity recognizers that you have created. | [operations-1.md](operations-1.md#listentityrecognizersummaries) |
| `ListEntityRecognizers` | Gets a list of the properties of all entity recognizers that you created, including recognizers currently in training. | [operations-1.md](operations-1.md#listentityrecognizers) |
| `ListEventsDetectionJobs` | Gets a list of the events detection jobs that you have submitted. | [operations-1.md](operations-1.md#listeventsdetectionjobs) |
| `ListFlywheelIterationHistory` | Information about the history of a flywheel iteration. | [operations-1.md](operations-1.md#listflywheeliterationhistory) |
| `ListFlywheels` | Gets a list of the flywheels that you have created. | [operations-1.md](operations-1.md#listflywheels) |
| `ListKeyPhrasesDetectionJobs` | Get a list of key phrase detection jobs that you have submitted. | [operations-1.md](operations-1.md#listkeyphrasesdetectionjobs) |
| `ListPiiEntitiesDetectionJobs` | Gets a list of the PII entity detection jobs that you have submitted. | [operations-1.md](operations-1.md#listpiientitiesdetectionjobs) |
| `ListSentimentDetectionJobs` | Gets a list of sentiment detection jobs that you have submitted. | [operations-1.md](operations-1.md#listsentimentdetectionjobs) |
| `ListTagsForResource` | Lists all tags associated with a given Amazon Comprehend resource. | [operations-1.md](operations-1.md#listtagsforresource) |
| `ListTargetedSentimentDetectionJobs` | Gets a list of targeted sentiment detection jobs that you have submitted. | [operations-2.md](operations-2.md#listtargetedsentimentdetectionjobs) |
| `ListTopicsDetectionJobs` | Gets a list of the topic detection jobs that you have submitted. | [operations-2.md](operations-2.md#listtopicsdetectionjobs) |
| `PutResourcePolicy` | Attaches a resource-based policy to a custom model. | [operations-2.md](operations-2.md#putresourcepolicy) |
| `StartDocumentClassificationJob` | Starts an asynchronous document classification job using a custom classification model. | [operations-2.md](operations-2.md#startdocumentclassificationjob) |
| `StartDominantLanguageDetectionJob` | Starts an asynchronous dominant language detection job for a collection of documents. | [operations-2.md](operations-2.md#startdominantlanguagedetectionjob) |
| `StartEntitiesDetectionJob` | Starts an asynchronous entity detection job for a collection of documents. | [operations-2.md](operations-2.md#startentitiesdetectionjob) |
| `StartEventsDetectionJob` | Starts an asynchronous event detection job for a collection of documents. | [operations-2.md](operations-2.md#starteventsdetectionjob) |
| `StartFlywheelIteration` | Start the flywheel iteration.This operation uses any new datasets to train a new model version. | [operations-2.md](operations-2.md#startflywheeliteration) |
| `StartKeyPhrasesDetectionJob` | Starts an asynchronous key phrase detection job for a collection of documents. | [operations-2.md](operations-2.md#startkeyphrasesdetectionjob) |
| `StartPiiEntitiesDetectionJob` | Starts an asynchronous PII entity detection job for a collection of documents. | [operations-2.md](operations-2.md#startpiientitiesdetectionjob) |
| `StartSentimentDetectionJob` | Starts an asynchronous sentiment detection job for a collection of documents. | [operations-2.md](operations-2.md#startsentimentdetectionjob) |
| `StartTargetedSentimentDetectionJob` | Starts an asynchronous targeted sentiment detection job for a collection of documents. | [operations-2.md](operations-2.md#starttargetedsentimentdetectionjob) |
| `StartTopicsDetectionJob` | Starts an asynchronous topic detection job. | [operations-2.md](operations-2.md#starttopicsdetectionjob) |
| `StopDominantLanguageDetectionJob` | Stops a dominant language detection job in progress. | [operations-2.md](operations-2.md#stopdominantlanguagedetectionjob) |
| `StopEntitiesDetectionJob` | Stops an entities detection job in progress. | [operations-2.md](operations-2.md#stopentitiesdetectionjob) |
| `StopEventsDetectionJob` | Stops an events detection job in progress. | [operations-2.md](operations-2.md#stopeventsdetectionjob) |
| `StopKeyPhrasesDetectionJob` | Stops a key phrases detection job in progress. | [operations-2.md](operations-2.md#stopkeyphrasesdetectionjob) |
| `StopPiiEntitiesDetectionJob` | Stops a PII entities detection job in progress. | [operations-2.md](operations-2.md#stoppiientitiesdetectionjob) |
| `StopSentimentDetectionJob` | Stops a sentiment detection job in progress. | [operations-2.md](operations-2.md#stopsentimentdetectionjob) |
| `StopTargetedSentimentDetectionJob` | Stops a targeted sentiment detection job in progress. | [operations-2.md](operations-2.md#stoptargetedsentimentdetectionjob) |
| `StopTrainingDocumentClassifier` | Stops a document classifier training job while in progress. | [operations-2.md](operations-2.md#stoptrainingdocumentclassifier) |
| `StopTrainingEntityRecognizer` | Stops an entity recognizer training job while in progress. | [operations-2.md](operations-2.md#stoptrainingentityrecognizer) |
| `TagResource` | Associates a specific tag with an Amazon Comprehend resource. | [operations-2.md](operations-2.md#tagresource) |
| `UntagResource` | Removes a specific tag associated with an Amazon Comprehend resource. | [operations-2.md](operations-2.md#untagresource) |
| `UpdateEndpoint` | Updates information about the specified endpoint. | [operations-2.md](operations-2.md#updateendpoint) |
| `UpdateFlywheel` | Update the configuration information for an existing flywheel. | [operations-2.md](operations-2.md#updateflywheel) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `comprehend`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `comprehend`. | [shapes-2.md](shapes-2.md) |
