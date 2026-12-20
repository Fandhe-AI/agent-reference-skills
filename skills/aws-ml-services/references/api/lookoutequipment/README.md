# Amazon Lookout for Equipment API (lookoutequipment)

| Name | Description | Path |
|---|---|---|
| `CreateDataset` | Creates a container for a collection of data being ingested for analysis. | [operations-1.md](operations-1.md#createdataset) |
| `CreateInferenceScheduler` | Creates a scheduled inference. | [operations-1.md](operations-1.md#createinferencescheduler) |
| `CreateLabel` | Creates a label for an event. | [operations-1.md](operations-1.md#createlabel) |
| `CreateLabelGroup` | Creates a group of labels. | [operations-1.md](operations-1.md#createlabelgroup) |
| `CreateModel` | Creates a machine learning model for data inference. | [operations-1.md](operations-1.md#createmodel) |
| `CreateRetrainingScheduler` | Creates a retraining scheduler on the specified model. | [operations-1.md](operations-1.md#createretrainingscheduler) |
| `DeleteDataset` | Deletes a dataset and associated artifacts. | [operations-1.md](operations-1.md#deletedataset) |
| `DeleteInferenceScheduler` | Deletes an inference scheduler that has been set up. | [operations-1.md](operations-1.md#deleteinferencescheduler) |
| `DeleteLabel` | Deletes a label. | [operations-1.md](operations-1.md#deletelabel) |
| `DeleteLabelGroup` | Deletes a group of labels. | [operations-1.md](operations-1.md#deletelabelgroup) |
| `DeleteModel` | Deletes a machine learning model currently available for Amazon Lookout for Equipment. | [operations-1.md](operations-1.md#deletemodel) |
| `DeleteResourcePolicy` | Deletes the resource policy attached to the resource. | [operations-1.md](operations-1.md#deleteresourcepolicy) |
| `DeleteRetrainingScheduler` | Deletes a retraining scheduler from a model. | [operations-1.md](operations-1.md#deleteretrainingscheduler) |
| `DescribeDataIngestionJob` | Provides information on a specific data ingestion job such as creation time, dataset ARN, and status. | [operations-1.md](operations-1.md#describedataingestionjob) |
| `DescribeDataset` | Provides a JSON description of the data in each time series dataset, including names, column names, and data types. | [operations-1.md](operations-1.md#describedataset) |
| `DescribeInferenceScheduler` | Specifies information about the inference scheduler being used, including name, model, status, and associated metadata | [operations-1.md](operations-1.md#describeinferencescheduler) |
| `DescribeLabel` | Returns the name of the label. | [operations-1.md](operations-1.md#describelabel) |
| `DescribeLabelGroup` | Returns information about the label group. | [operations-1.md](operations-1.md#describelabelgroup) |
| `DescribeModel` | Provides a JSON containing the overall information about a specific machine learning model, including model name and ... | [operations-1.md](operations-1.md#describemodel) |
| `DescribeModelVersion` | Retrieves information about a specific machine learning model version. | [operations-1.md](operations-1.md#describemodelversion) |
| `DescribeResourcePolicy` | Provides the details of a resource policy attached to a resource. | [operations-1.md](operations-1.md#describeresourcepolicy) |
| `DescribeRetrainingScheduler` | Provides a description of the retraining scheduler, including information such as the model name and retraining ... | [operations-1.md](operations-1.md#describeretrainingscheduler) |
| `ImportDataset` | Imports a dataset. | [operations-1.md](operations-1.md#importdataset) |
| `ImportModelVersion` | Imports a model that has been trained successfully. | [operations-1.md](operations-1.md#importmodelversion) |
| `ListDataIngestionJobs` | Provides a list of all data ingestion jobs, including dataset name and ARN, S3 location of the input data, status, and ... | [operations-1.md](operations-1.md#listdataingestionjobs) |
| `ListDatasets` | Lists all datasets currently available in your account, filtering on the dataset name. | [operations-1.md](operations-1.md#listdatasets) |
| `ListInferenceEvents` | Lists all inference events that have been found for the specified inference scheduler. | [operations-1.md](operations-1.md#listinferenceevents) |
| `ListInferenceExecutions` | Lists all inference executions that have been performed by the specified inference scheduler. | [operations-1.md](operations-1.md#listinferenceexecutions) |
| `ListInferenceSchedulers` | Retrieves a list of all inference schedulers currently available for your account. | [operations-1.md](operations-1.md#listinferenceschedulers) |
| `ListLabelGroups` | Returns a list of the label groups. | [operations-1.md](operations-1.md#listlabelgroups) |
| `ListLabels` | Provides a list of labels. | [operations-1.md](operations-1.md#listlabels) |
| `ListModelVersions` | Generates a list of all model versions for a given model, including the model version, model version ARN, and status. | [operations-1.md](operations-1.md#listmodelversions) |
| `ListModels` | Generates a list of all models in the account, including model name and ARN, dataset, and status. | [operations-1.md](operations-1.md#listmodels) |
| `ListRetrainingSchedulers` | Lists all retraining schedulers in your account, filtering by model name prefix and status. | [operations-1.md](operations-1.md#listretrainingschedulers) |
| `ListSensorStatistics` | Lists statistics about the data collected for each of the sensors that have been successfully ingested in the ... | [operations-1.md](operations-1.md#listsensorstatistics) |
| `ListTagsForResource` | Lists all the tags for a specified resource, including key and value. | [operations-1.md](operations-1.md#listtagsforresource) |
| `PutResourcePolicy` | Creates a resource control policy for a given resource. | [operations-1.md](operations-1.md#putresourcepolicy) |
| `StartDataIngestionJob` | Starts a data ingestion job. | [operations-1.md](operations-1.md#startdataingestionjob) |
| `StartInferenceScheduler` | Starts an inference scheduler. | [operations-1.md](operations-1.md#startinferencescheduler) |
| `StartRetrainingScheduler` | Starts a retraining scheduler. | [operations-1.md](operations-1.md#startretrainingscheduler) |
| `StopInferenceScheduler` | Stops an inference scheduler. | [operations-1.md](operations-1.md#stopinferencescheduler) |
| `StopRetrainingScheduler` | Stops a retraining scheduler. | [operations-1.md](operations-1.md#stopretrainingscheduler) |
| `TagResource` | Associates a given tag to a resource in your account. | [operations-1.md](operations-1.md#tagresource) |
| `UntagResource` | Removes a specific tag from a given resource. | [operations-1.md](operations-1.md#untagresource) |
| `UpdateActiveModelVersion` | Sets the active model version for a given machine learning model. | [operations-1.md](operations-1.md#updateactivemodelversion) |
| `UpdateInferenceScheduler` | Updates an inference scheduler. | [operations-1.md](operations-1.md#updateinferencescheduler) |
| `UpdateLabelGroup` | Updates the label group. | [operations-2.md](operations-2.md#updatelabelgroup) |
| `UpdateModel` | Updates a model in the account. | [operations-2.md](operations-2.md#updatemodel) |
| `UpdateRetrainingScheduler` | Updates a retraining scheduler. | [operations-2.md](operations-2.md#updateretrainingscheduler) |
| Data types | Structures, unions, enums and errors referenced by the operations of `lookoutequipment`. | [shapes-1.md](shapes-1.md) |
