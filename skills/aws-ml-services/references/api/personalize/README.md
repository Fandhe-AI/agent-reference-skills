# Amazon Personalize API (personalize)

| Name | Description | Path |
|---|---|---|
| `CreateBatchInferenceJob` | Generates batch recommendations based on a list of items or users stored in Amazon S3 and exports the recommendations ... | [operations-1.md](operations-1.md#createbatchinferencejob) |
| `CreateBatchSegmentJob` | Creates a batch segment job. | [operations-1.md](operations-1.md#createbatchsegmentjob) |
| `CreateCampaign` | Creates a campaign that deploys a solution version. | [operations-1.md](operations-1.md#createcampaign) |
| `CreateDataDeletionJob` | Creates a batch job that deletes all references to specific users from an Amazon Personalize dataset group in batches. | [operations-1.md](operations-1.md#createdatadeletionjob) |
| `CreateDataset` | Creates an empty dataset and adds it to the specified dataset group. | [operations-1.md](operations-1.md#createdataset) |
| `CreateDatasetExportJob` | Creates a job that exports data from your dataset to an Amazon S3 bucket. | [operations-1.md](operations-1.md#createdatasetexportjob) |
| `CreateDatasetGroup` | Creates an empty dataset group. | [operations-1.md](operations-1.md#createdatasetgroup) |
| `CreateDatasetImportJob` | Creates a job that imports training data from your data source (an Amazon S3 bucket) to an Amazon Personalize dataset. | [operations-1.md](operations-1.md#createdatasetimportjob) |
| `CreateEventTracker` | Creates an event tracker that you use when adding event data to a specified dataset group using the PutEvents API. | [operations-1.md](operations-1.md#createeventtracker) |
| `CreateFilter` | Creates a recommendation filter. | [operations-1.md](operations-1.md#createfilter) |
| `CreateMetricAttribution` | Creates a metric attribution. | [operations-1.md](operations-1.md#createmetricattribution) |
| `CreateRecommender` | Creates a recommender with the recipe (a Domain dataset group use case) you specify. | [operations-1.md](operations-1.md#createrecommender) |
| `CreateSchema` | Creates an Amazon Personalize schema from the specified schema string. | [operations-1.md](operations-1.md#createschema) |
| `CreateSolution` | Creates the configuration for training a model (creating a solution version). | [operations-1.md](operations-1.md#createsolution) |
| `CreateSolutionVersion` | Trains or retrains an active solution in a Custom dataset group. | [operations-1.md](operations-1.md#createsolutionversion) |
| `DeleteCampaign` | Removes a campaign by deleting the solution deployment. | [operations-1.md](operations-1.md#deletecampaign) |
| `DeleteDataset` | Deletes a dataset. | [operations-1.md](operations-1.md#deletedataset) |
| `DeleteDatasetGroup` | Deletes a dataset group. | [operations-1.md](operations-1.md#deletedatasetgroup) |
| `DeleteEventTracker` | Deletes the event tracker. | [operations-1.md](operations-1.md#deleteeventtracker) |
| `DeleteFilter` | Deletes a filter. | [operations-1.md](operations-1.md#deletefilter) |
| `DeleteMetricAttribution` | Deletes a metric attribution. | [operations-1.md](operations-1.md#deletemetricattribution) |
| `DeleteRecommender` | Deactivates and removes a recommender. | [operations-1.md](operations-1.md#deleterecommender) |
| `DeleteSchema` | Deletes a schema. | [operations-1.md](operations-1.md#deleteschema) |
| `DeleteSolution` | Deletes all versions of a solution and the `Solution` object itself. | [operations-1.md](operations-1.md#deletesolution) |
| `DescribeAlgorithm` | Describes the given algorithm. | [operations-1.md](operations-1.md#describealgorithm) |
| `DescribeBatchInferenceJob` | Gets the properties of a batch inference job including name, Amazon Resource Name (ARN), status, input and output ... | [operations-1.md](operations-1.md#describebatchinferencejob) |
| `DescribeBatchSegmentJob` | Gets the properties of a batch segment job including name, Amazon Resource Name (ARN), status, input and output ... | [operations-1.md](operations-1.md#describebatchsegmentjob) |
| `DescribeCampaign` | Describes the given campaign, including its status. | [operations-1.md](operations-1.md#describecampaign) |
| `DescribeDataDeletionJob` | Describes the data deletion job created by CreateDataDeletionJob, including the job status. | [operations-1.md](operations-1.md#describedatadeletionjob) |
| `DescribeDataset` | Describes the given dataset. | [operations-1.md](operations-1.md#describedataset) |
| `DescribeDatasetExportJob` | Describes the dataset export job created by CreateDatasetExportJob, including the export job status. | [operations-1.md](operations-1.md#describedatasetexportjob) |
| `DescribeDatasetGroup` | Describes the given dataset group. | [operations-1.md](operations-1.md#describedatasetgroup) |
| `DescribeDatasetImportJob` | Describes the dataset import job created by CreateDatasetImportJob, including the import job status. | [operations-1.md](operations-1.md#describedatasetimportjob) |
| `DescribeEventTracker` | Describes an event tracker. | [operations-1.md](operations-1.md#describeeventtracker) |
| `DescribeFeatureTransformation` | Describes the given feature transformation. | [operations-1.md](operations-1.md#describefeaturetransformation) |
| `DescribeFilter` | Describes a filter's properties. | [operations-1.md](operations-1.md#describefilter) |
| `DescribeMetricAttribution` | Describes a metric attribution. | [operations-1.md](operations-1.md#describemetricattribution) |
| `DescribeRecipe` | Describes a recipe. | [operations-1.md](operations-1.md#describerecipe) |
| `DescribeRecommender` | Describes the given recommender, including its status. | [operations-1.md](operations-1.md#describerecommender) |
| `DescribeSchema` | Describes a schema. | [operations-1.md](operations-1.md#describeschema) |
| `DescribeSolution` | Describes a solution. | [operations-1.md](operations-1.md#describesolution) |
| `DescribeSolutionVersion` | Describes a specific version of a solution. | [operations-1.md](operations-1.md#describesolutionversion) |
| `GetSolutionMetrics` | Gets the metrics for the specified solution version. | [operations-1.md](operations-1.md#getsolutionmetrics) |
| `ListBatchInferenceJobs` | Gets a list of the batch inference jobs that have been performed off of a solution version. | [operations-1.md](operations-1.md#listbatchinferencejobs) |
| `ListBatchSegmentJobs` | Gets a list of the batch segment jobs that have been performed off of a solution version that you specify. | [operations-1.md](operations-1.md#listbatchsegmentjobs) |
| `ListCampaigns` | Returns a list of campaigns that use the given solution. | [operations-1.md](operations-1.md#listcampaigns) |
| `ListDataDeletionJobs` | Returns a list of data deletion jobs for a dataset group ordered by creation time, with the most recent first. | [operations-1.md](operations-1.md#listdatadeletionjobs) |
| `ListDatasetExportJobs` | Returns a list of dataset export jobs that use the given dataset. | [operations-1.md](operations-1.md#listdatasetexportjobs) |
| `ListDatasetGroups` | Returns a list of dataset groups. | [operations-1.md](operations-1.md#listdatasetgroups) |
| `ListDatasetImportJobs` | Returns a list of dataset import jobs that use the given dataset. | [operations-1.md](operations-1.md#listdatasetimportjobs) |
| `ListDatasets` | Returns the list of datasets contained in the given dataset group. | [operations-1.md](operations-1.md#listdatasets) |
| `ListEventTrackers` | Returns the list of event trackers associated with the account. | [operations-1.md](operations-1.md#listeventtrackers) |
| `ListFilters` | Lists all filters that belong to a given dataset group. | [operations-1.md](operations-1.md#listfilters) |
| `ListMetricAttributionMetrics` | Lists the metrics for the metric attribution. | [operations-1.md](operations-1.md#listmetricattributionmetrics) |
| `ListMetricAttributions` | Lists metric attributions. | [operations-1.md](operations-1.md#listmetricattributions) |
| `ListRecipes` | Returns a list of available recipes. | [operations-1.md](operations-1.md#listrecipes) |
| `ListRecommenders` | Returns a list of recommenders in a given Domain dataset group. | [operations-1.md](operations-1.md#listrecommenders) |
| `ListSchemas` | Returns the list of schemas associated with the account. | [operations-1.md](operations-1.md#listschemas) |
| `ListSolutionVersions` | Returns a list of solution versions for the given solution. | [operations-1.md](operations-1.md#listsolutionversions) |
| `ListSolutions` | Returns a list of solutions in a given dataset group. | [operations-2.md](operations-2.md#listsolutions) |
| `ListTagsForResource` | Get a list of tags attached to a resource. | [operations-2.md](operations-2.md#listtagsforresource) |
| `StartRecommender` | Starts a recommender that is INACTIVE. | [operations-2.md](operations-2.md#startrecommender) |
| `StopRecommender` | Stops a recommender that is ACTIVE. | [operations-2.md](operations-2.md#stoprecommender) |
| `StopSolutionVersionCreation` | Stops creating a solution version that is in a state of CREATE_PENDING or CREATE IN_PROGRESS. | [operations-2.md](operations-2.md#stopsolutionversioncreation) |
| `TagResource` | Add a list of tags to a resource. | [operations-2.md](operations-2.md#tagresource) |
| `UntagResource` | Removes the specified tags that are attached to a resource. | [operations-2.md](operations-2.md#untagresource) |
| `UpdateCampaign` | Updates a campaign to deploy a retrained solution version with an existing campaign, change your campaign's ... | [operations-2.md](operations-2.md#updatecampaign) |
| `UpdateDataset` | Update a dataset to replace its schema with a new or existing one. | [operations-2.md](operations-2.md#updatedataset) |
| `UpdateMetricAttribution` | Updates a metric attribution. | [operations-2.md](operations-2.md#updatemetricattribution) |
| `UpdateRecommender` | Updates the recommender to modify the recommender configuration. | [operations-2.md](operations-2.md#updaterecommender) |
| `UpdateSolution` | Updates an Amazon Personalize solution to use a different automatic training configuration. | [operations-2.md](operations-2.md#updatesolution) |
| Data types | Structures, unions, enums and errors referenced by the operations of `personalize`. | [shapes-1.md](shapes-1.md) |
