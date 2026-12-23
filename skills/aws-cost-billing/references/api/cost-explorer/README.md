# AWS Cost Explorer Service API (cost-explorer)

| Name | Description | Path |
|---|---|---|
| `CreateAnomalyMonitor` | Creates a new cost anomaly detection monitor with the requested type and monitor specification. | [operations-1.md](operations-1.md#createanomalymonitor) |
| `CreateAnomalySubscription` | Adds an alert subscription to a cost anomaly detection monitor. | [operations-1.md](operations-1.md#createanomalysubscription) |
| `CreateCostCategoryDefinition` | Creates a new cost category with the requested name and rules. | [operations-1.md](operations-1.md#createcostcategorydefinition) |
| `DeleteAnomalyMonitor` | Deletes a cost anomaly monitor. | [operations-1.md](operations-1.md#deleteanomalymonitor) |
| `DeleteAnomalySubscription` | Deletes a cost anomaly subscription. | [operations-1.md](operations-1.md#deleteanomalysubscription) |
| `DeleteCostCategoryDefinition` | Deletes a cost category. | [operations-1.md](operations-1.md#deletecostcategorydefinition) |
| `DescribeCostCategoryDefinition` | Returns the name, Amazon Resource Name (ARN), rules, definition, and effective dates of a cost category that's defined ... | [operations-1.md](operations-1.md#describecostcategorydefinition) |
| `GetAnomalies` | Retrieves all of the cost anomalies detected on your account during the time period that's specified by the ... | [operations-1.md](operations-1.md#getanomalies) |
| `GetAnomalyMonitors` | Retrieves the cost anomaly monitor definitions for your account. | [operations-1.md](operations-1.md#getanomalymonitors) |
| `GetAnomalySubscriptions` | Retrieves the cost anomaly subscription objects for your account. | [operations-1.md](operations-1.md#getanomalysubscriptions) |
| `GetApproximateUsageRecords` | Retrieves estimated usage records for hourly granularity or resource-level data at daily granularity. | [operations-1.md](operations-1.md#getapproximateusagerecords) |
| `GetCommitmentPurchaseAnalysis` | Retrieves a commitment purchase analysis result based on the `AnalysisId`. | [operations-1.md](operations-1.md#getcommitmentpurchaseanalysis) |
| `GetCostAndUsage` | Retrieves cost and usage metrics for your account. | [operations-1.md](operations-1.md#getcostandusage) |
| `GetCostAndUsageComparisons` | Retrieves cost and usage comparisons for your account between two periods within the last 13 months. | [operations-1.md](operations-1.md#getcostandusagecomparisons) |
| `GetCostAndUsageWithResources` | Retrieves cost and usage metrics with resources for your account. | [operations-1.md](operations-1.md#getcostandusagewithresources) |
| `GetCostCategories` | Retrieves an array of cost category names and values incurred cost. | [operations-1.md](operations-1.md#getcostcategories) |
| `GetCostComparisonDrivers` | Retrieves key factors driving cost changes between two time periods within the last 13 months, such as usage changes, ... | [operations-1.md](operations-1.md#getcostcomparisondrivers) |
| `GetCostForecast` | Retrieves a forecast for how much Amazon Web Services predicts that you will spend over the forecast time period that ... | [operations-1.md](operations-1.md#getcostforecast) |
| `GetDimensionValues` | Retrieves all available filter values for a specified filter over a period of time. | [operations-1.md](operations-1.md#getdimensionvalues) |
| `GetReservationCoverage` | Retrieves the reservation coverage for your account, which you can use to see how much of your Amazon Elastic Compute ... | [operations-1.md](operations-1.md#getreservationcoverage) |
| `GetReservationPurchaseRecommendation` | Gets recommendations for reservation purchases. | [operations-1.md](operations-1.md#getreservationpurchaserecommendation) |
| `GetReservationUtilization` | Retrieves the reservation utilization for your account. | [operations-1.md](operations-1.md#getreservationutilization) |
| `GetRightsizingRecommendation` | Creates recommendations that help you save cost by identifying idle and underutilized Amazon EC2 instances. | [operations-1.md](operations-1.md#getrightsizingrecommendation) |
| `GetSavingsPlanPurchaseRecommendationDetails` | Retrieves the details for a Savings Plan recommendation. | [operations-1.md](operations-1.md#getsavingsplanpurchaserecommendationdetails) |
| `GetSavingsPlansCoverage` | Retrieves the Savings Plans covered for your account. | [operations-1.md](operations-1.md#getsavingsplanscoverage) |
| `GetSavingsPlansPurchaseRecommendation` | Retrieves the Savings Plans recommendations for your account. | [operations-1.md](operations-1.md#getsavingsplanspurchaserecommendation) |
| `GetSavingsPlansUtilization` | Retrieves the Savings Plans utilization for your account across date ranges with daily or monthly granularity. | [operations-1.md](operations-1.md#getsavingsplansutilization) |
| `GetSavingsPlansUtilizationDetails` | Retrieves attribute data along with aggregate utilization and savings data for a given time period. | [operations-1.md](operations-1.md#getsavingsplansutilizationdetails) |
| `GetTags` | Queries for available tag keys and tag values for a specified period. | [operations-1.md](operations-1.md#gettags) |
| `GetUsageForecast` | Retrieves a forecast for how much Amazon Web Services predicts that you will use over the forecast time period that you ... | [operations-1.md](operations-1.md#getusageforecast) |
| `ListCommitmentPurchaseAnalyses` | Lists the commitment purchase analyses for your account. | [operations-1.md](operations-1.md#listcommitmentpurchaseanalyses) |
| `ListCostAllocationTagBackfillHistory` | Retrieves a list of your historical cost allocation tag backfill requests, starting with the most recent request. | [operations-1.md](operations-1.md#listcostallocationtagbackfillhistory) |
| `ListCostAllocationTags` | Lists cost allocation tags. | [operations-1.md](operations-1.md#listcostallocationtags) |
| `ListCostCategoryDefinitions` | Returns the name, Amazon Resource Name (ARN), `NumberOfRules` and effective dates of all cost categories defined in the ... | [operations-1.md](operations-1.md#listcostcategorydefinitions) |
| `ListCostCategoryResourceAssociations` | Returns resource associations of all cost categories defined in the account. | [operations-1.md](operations-1.md#listcostcategoryresourceassociations) |
| `ListSavingsPlansPurchaseRecommendationGeneration` | Retrieves a list of your historical recommendation generations within the past 30 days. | [operations-1.md](operations-1.md#listsavingsplanspurchaserecommendationgeneration) |
| `ListTagsForResource` | Returns a list of resource tags associated with the resource specified by the Amazon Resource Name (ARN). | [operations-1.md](operations-1.md#listtagsforresource) |
| `ProvideAnomalyFeedback` | Modifies the feedback property of a given cost anomaly. | [operations-1.md](operations-1.md#provideanomalyfeedback) |
| `StartCommitmentPurchaseAnalysis` | Specifies the parameters of a planned commitment purchase and starts the generation of the analysis. | [operations-1.md](operations-1.md#startcommitmentpurchaseanalysis) |
| `StartCostAllocationTagBackfill` | Backfills the activation status (either `active` or `inactive`) of all tag keys from `BackfillFrom` up to the time that ... | [operations-1.md](operations-1.md#startcostallocationtagbackfill) |
| `StartSavingsPlansPurchaseRecommendationGeneration` | Requests a Savings Plans recommendation generation. | [operations-1.md](operations-1.md#startsavingsplanspurchaserecommendationgeneration) |
| `TagResource` | An API operation for adding one or more tags (key-value pairs) to a resource. | [operations-1.md](operations-1.md#tagresource) |
| `UntagResource` | Removes one or more tags from a resource. | [operations-1.md](operations-1.md#untagresource) |
| `UpdateAnomalyMonitor` | Updates an existing cost anomaly monitor. | [operations-1.md](operations-1.md#updateanomalymonitor) |
| `UpdateAnomalySubscription` | Updates an existing cost anomaly subscription. | [operations-1.md](operations-1.md#updateanomalysubscription) |
| `UpdateCostAllocationTagsStatus` | Updates status for cost allocation tags in bulk, with maximum batch size of 20. | [operations-1.md](operations-1.md#updatecostallocationtagsstatus) |
| `UpdateCostCategoryDefinition` | Updates an existing cost category. | [operations-1.md](operations-1.md#updatecostcategorydefinition) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `cost-explorer`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `cost-explorer`. | [shapes-2.md](shapes-2.md) |
