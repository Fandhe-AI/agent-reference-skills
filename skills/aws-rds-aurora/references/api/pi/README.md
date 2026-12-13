# AWS Performance Insights API (pi)

| Name | Description | Path |
|---|---|---|
| `CreatePerformanceAnalysisReport` | Creates a new performance analysis report for a specific time period for the DB instance. | [operations-1.md](operations-1.md#createperformanceanalysisreport) |
| `DeletePerformanceAnalysisReport` | Deletes a performance analysis report. | [operations-1.md](operations-1.md#deleteperformanceanalysisreport) |
| `DescribeDimensionKeys` | For a specific time period, retrieve the top `N` dimension keys for a metric. | [operations-1.md](operations-1.md#describedimensionkeys) |
| `GetDimensionKeyDetails` | Get the attributes of the specified dimension group for a DB instance or data source. | [operations-1.md](operations-1.md#getdimensionkeydetails) |
| `GetPerformanceAnalysisReport` | Retrieves the report including the report ID, status, time details, and the insights with recommendations. | [operations-1.md](operations-1.md#getperformanceanalysisreport) |
| `GetResourceMetadata` | Retrieve the metadata for different features. | [operations-1.md](operations-1.md#getresourcemetadata) |
| `GetResourceMetrics` | Retrieve Performance Insights metrics for a set of data sources over a time period. | [operations-1.md](operations-1.md#getresourcemetrics) |
| `ListAvailableResourceDimensions` | Retrieve the dimensions that can be queried for each specified metric type on a specified DB instance. | [operations-1.md](operations-1.md#listavailableresourcedimensions) |
| `ListAvailableResourceMetrics` | Retrieve metrics of the specified types that can be queried for a specified DB instance. | [operations-1.md](operations-1.md#listavailableresourcemetrics) |
| `ListPerformanceAnalysisReportRecommendations` | Retrieves recommendations for a performance analysis report. | [operations-1.md](operations-1.md#listperformanceanalysisreportrecommendations) |
| `ListPerformanceAnalysisReports` | Lists all the analysis reports created for the DB instance. | [operations-1.md](operations-1.md#listperformanceanalysisreports) |
| `ListTagsForResource` | Retrieves all the metadata tags associated with Amazon RDS Performance Insights resource. | [operations-1.md](operations-1.md#listtagsforresource) |
| `TagResource` | Adds metadata tags to the Amazon RDS Performance Insights resource. | [operations-1.md](operations-1.md#tagresource) |
| `UntagResource` | Deletes the metadata tags from the Amazon RDS Performance Insights resource. | [operations-1.md](operations-1.md#untagresource) |
| Data types | Structures, unions, enums and errors referenced by the operations of `pi`. | [shapes-1.md](shapes-1.md) |
