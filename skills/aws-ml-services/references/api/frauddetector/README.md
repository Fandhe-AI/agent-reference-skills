# Amazon Fraud Detector API (frauddetector)

| Name | Description | Path |
|---|---|---|
| `BatchCreateVariable` | Creates a batch of variables. | [operations-1.md](operations-1.md#batchcreatevariable) |
| `BatchGetVariable` | Gets a batch of variables. | [operations-1.md](operations-1.md#batchgetvariable) |
| `CancelBatchImportJob` | Cancels an in-progress batch import job. | [operations-1.md](operations-1.md#cancelbatchimportjob) |
| `CancelBatchPredictionJob` | Cancels the specified batch prediction job. | [operations-1.md](operations-1.md#cancelbatchpredictionjob) |
| `CreateBatchImportJob` | Creates a batch import job. | [operations-1.md](operations-1.md#createbatchimportjob) |
| `CreateBatchPredictionJob` | Creates a batch prediction job. | [operations-1.md](operations-1.md#createbatchpredictionjob) |
| `CreateDetectorVersion` | Creates a detector version. | [operations-1.md](operations-1.md#createdetectorversion) |
| `CreateList` | Creates a list. | [operations-1.md](operations-1.md#createlist) |
| `CreateModel` | Creates a model using the specified model type. | [operations-1.md](operations-1.md#createmodel) |
| `CreateModelVersion` | Creates a version of the model using the specified model type and model id. | [operations-1.md](operations-1.md#createmodelversion) |
| `CreateRule` | Creates a rule for use with the specified detector. | [operations-1.md](operations-1.md#createrule) |
| `CreateVariable` | Creates a variable. | [operations-1.md](operations-1.md#createvariable) |
| `DeleteBatchImportJob` | Deletes the specified batch import job ID record. | [operations-1.md](operations-1.md#deletebatchimportjob) |
| `DeleteBatchPredictionJob` | Deletes a batch prediction job. | [operations-1.md](operations-1.md#deletebatchpredictionjob) |
| `DeleteDetector` | Deletes the detector. | [operations-1.md](operations-1.md#deletedetector) |
| `DeleteDetectorVersion` | Deletes the detector version. | [operations-1.md](operations-1.md#deletedetectorversion) |
| `DeleteEntityType` | Deletes an entity type. | [operations-1.md](operations-1.md#deleteentitytype) |
| `DeleteEvent` | Deletes the specified event. | [operations-1.md](operations-1.md#deleteevent) |
| `DeleteEventType` | Deletes an event type. | [operations-1.md](operations-1.md#deleteeventtype) |
| `DeleteEventsByEventType` | Deletes all events of a particular event type. | [operations-1.md](operations-1.md#deleteeventsbyeventtype) |
| `DeleteExternalModel` | Removes a SageMaker model from Amazon Fraud Detector. | [operations-1.md](operations-1.md#deleteexternalmodel) |
| `DeleteLabel` | Deletes a label. | [operations-1.md](operations-1.md#deletelabel) |
| `DeleteList` | Deletes the list, provided it is not used in a rule. | [operations-1.md](operations-1.md#deletelist) |
| `DeleteModel` | Deletes a model. | [operations-1.md](operations-1.md#deletemodel) |
| `DeleteModelVersion` | Deletes a model version. | [operations-1.md](operations-1.md#deletemodelversion) |
| `DeleteOutcome` | Deletes an outcome. | [operations-1.md](operations-1.md#deleteoutcome) |
| `DeleteRule` | Deletes the rule. | [operations-1.md](operations-1.md#deleterule) |
| `DeleteVariable` | Deletes a variable. | [operations-1.md](operations-1.md#deletevariable) |
| `DescribeDetector` | Gets all versions for a specified detector. | [operations-1.md](operations-1.md#describedetector) |
| `DescribeModelVersions` | Gets all of the model versions for the specified model type or for the specified model type and model ID. | [operations-1.md](operations-1.md#describemodelversions) |
| `GetBatchImportJobs` | Gets all batch import jobs or a specific job of the specified ID. | [operations-1.md](operations-1.md#getbatchimportjobs) |
| `GetBatchPredictionJobs` | Gets all batch prediction jobs or a specific job if you specify a job ID. | [operations-1.md](operations-1.md#getbatchpredictionjobs) |
| `GetDeleteEventsByEventTypeStatus` | Retrieves the status of a `DeleteEventsByEventType` action. | [operations-1.md](operations-1.md#getdeleteeventsbyeventtypestatus) |
| `GetDetectorVersion` | Gets a particular detector version. | [operations-1.md](operations-1.md#getdetectorversion) |
| `GetDetectors` | Gets all detectors or a single detector if a `detectorId` is specified. | [operations-1.md](operations-1.md#getdetectors) |
| `GetEntityTypes` | Gets all entity types or a specific entity type if a name is specified. | [operations-1.md](operations-1.md#getentitytypes) |
| `GetEvent` | Retrieves details of events stored with Amazon Fraud Detector. | [operations-1.md](operations-1.md#getevent) |
| `GetEventPrediction` | Evaluates an event against a detector version. | [operations-1.md](operations-1.md#geteventprediction) |
| `GetEventPredictionMetadata` | Gets details of the past fraud predictions for the specified event ID, event type, detector ID, and detector version ID ... | [operations-1.md](operations-1.md#geteventpredictionmetadata) |
| `GetEventTypes` | Gets all event types or a specific event type if name is provided. | [operations-1.md](operations-1.md#geteventtypes) |
| `GetExternalModels` | Gets the details for one or more Amazon SageMaker models that have been imported into the service. | [operations-1.md](operations-1.md#getexternalmodels) |
| `GetKMSEncryptionKey` | Gets the encryption key if a KMS key has been specified to be used to encrypt content in Amazon Fraud Detector. | [operations-1.md](operations-1.md#getkmsencryptionkey) |
| `GetLabels` | Gets all labels or a specific label if name is provided. | [operations-1.md](operations-1.md#getlabels) |
| `GetListElements` | Gets all the elements in the specified list. | [operations-1.md](operations-1.md#getlistelements) |
| `GetListsMetadata` | Gets the metadata of either all the lists under the account or the specified list. | [operations-1.md](operations-1.md#getlistsmetadata) |
| `GetModelVersion` | Gets the details of the specified model version. | [operations-1.md](operations-1.md#getmodelversion) |
| `GetModels` | Gets one or more models. | [operations-1.md](operations-1.md#getmodels) |
| `GetOutcomes` | Gets one or more outcomes. | [operations-1.md](operations-1.md#getoutcomes) |
| `GetRules` | Get all rules for a detector (paginated) if `ruleId` and `ruleVersion` are not specified. | [operations-1.md](operations-1.md#getrules) |
| `GetVariables` | Gets all of the variables or the specific variable. | [operations-1.md](operations-1.md#getvariables) |
| `ListEventPredictions` | Gets a list of past predictions. | [operations-1.md](operations-1.md#listeventpredictions) |
| `ListTagsForResource` | Lists all tags associated with the resource. | [operations-1.md](operations-1.md#listtagsforresource) |
| `PutDetector` | Creates or updates a detector. | [operations-1.md](operations-1.md#putdetector) |
| `PutEntityType` | Creates or updates an entity type. | [operations-1.md](operations-1.md#putentitytype) |
| `PutEventType` | Creates or updates an event type. | [operations-1.md](operations-1.md#puteventtype) |
| `PutExternalModel` | Creates or updates an Amazon SageMaker model endpoint. | [operations-1.md](operations-1.md#putexternalmodel) |
| `PutKMSEncryptionKey` | Specifies the KMS key to be used to encrypt content in Amazon Fraud Detector. | [operations-1.md](operations-1.md#putkmsencryptionkey) |
| `PutLabel` | Creates or updates label. | [operations-1.md](operations-1.md#putlabel) |
| `PutOutcome` | Creates or updates an outcome. | [operations-1.md](operations-1.md#putoutcome) |
| `SendEvent` | Stores events in Amazon Fraud Detector without generating fraud predictions for those events. | [operations-2.md](operations-2.md#sendevent) |
| `TagResource` | Assigns tags to a resource. | [operations-2.md](operations-2.md#tagresource) |
| `UntagResource` | Removes tags from a resource. | [operations-2.md](operations-2.md#untagresource) |
| `UpdateDetectorVersion` | Updates a detector version. | [operations-2.md](operations-2.md#updatedetectorversion) |
| `UpdateDetectorVersionMetadata` | Updates the detector version's description. | [operations-2.md](operations-2.md#updatedetectorversionmetadata) |
| `UpdateDetectorVersionStatus` | Updates the detector version’s status. | [operations-2.md](operations-2.md#updatedetectorversionstatus) |
| `UpdateEventLabel` | Updates the specified event with a new label. | [operations-2.md](operations-2.md#updateeventlabel) |
| `UpdateList` | Updates a list. | [operations-2.md](operations-2.md#updatelist) |
| `UpdateModel` | Updates model description. | [operations-2.md](operations-2.md#updatemodel) |
| `UpdateModelVersion` | Updates a model version. | [operations-2.md](operations-2.md#updatemodelversion) |
| `UpdateModelVersionStatus` | Updates the status of a model version. | [operations-2.md](operations-2.md#updatemodelversionstatus) |
| `UpdateRuleMetadata` | Updates a rule's metadata. | [operations-2.md](operations-2.md#updaterulemetadata) |
| `UpdateRuleVersion` | Updates a rule version resulting in a new rule version. | [operations-2.md](operations-2.md#updateruleversion) |
| `UpdateVariable` | Updates a variable. | [operations-2.md](operations-2.md#updatevariable) |
| Data types | Structures, unions, enums and errors referenced by the operations of `frauddetector`. | [shapes-1.md](shapes-1.md) |
