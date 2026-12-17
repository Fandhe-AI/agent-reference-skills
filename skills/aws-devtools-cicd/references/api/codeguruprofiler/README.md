# Amazon CodeGuru Profiler API (codeguruprofiler)

| Name | Description | Path |
|---|---|---|
| `AddNotificationChannels` | Add up to 2 anomaly notifications channels for a profiling group. | [operations-1.md](operations-1.md#addnotificationchannels) |
| `BatchGetFrameMetricData` | Returns the time series of values for a requested list of frame metrics from a time period. | [operations-1.md](operations-1.md#batchgetframemetricdata) |
| `ConfigureAgent` | Used by profiler agents to report their current state and to receive remote configuration updates. | [operations-1.md](operations-1.md#configureagent) |
| `CreateProfilingGroup` | Creates a profiling group. | [operations-1.md](operations-1.md#createprofilinggroup) |
| `DeleteProfilingGroup` | Deletes a profiling group. | [operations-1.md](operations-1.md#deleteprofilinggroup) |
| `DescribeProfilingGroup` | Returns a `ProfilingGroupDescription` object that contains information about the requested profiling group. | [operations-1.md](operations-1.md#describeprofilinggroup) |
| `GetFindingsReportAccountSummary` | Returns a list of `FindingsReportSummary` objects that contain analysis results for all profiling groups in your AWS ... | [operations-1.md](operations-1.md#getfindingsreportaccountsummary) |
| `GetNotificationConfiguration` | Get the current configuration for anomaly notifications for a profiling group. | [operations-1.md](operations-1.md#getnotificationconfiguration) |
| `GetPolicy` | Returns the JSON-formatted resource-based policy on a profiling group. | [operations-1.md](operations-1.md#getpolicy) |
| `GetProfile` | Gets the aggregated profile of a profiling group for a specified time range. | [operations-1.md](operations-1.md#getprofile) |
| `GetRecommendations` | Returns a list of `Recommendation` objects that contain recommendations for a profiling group for a given time period. | [operations-1.md](operations-1.md#getrecommendations) |
| `ListFindingsReports` | List the available reports for a given profiling group and time range. | [operations-1.md](operations-1.md#listfindingsreports) |
| `ListProfileTimes` | Lists the start times of the available aggregated profiles of a profiling group for an aggregation period within the ... | [operations-1.md](operations-1.md#listprofiletimes) |
| `ListProfilingGroups` | Returns a list of profiling groups. | [operations-1.md](operations-1.md#listprofilinggroups) |
| `ListTagsForResource` | Returns a list of the tags that are assigned to a specified resource. | [operations-1.md](operations-1.md#listtagsforresource) |
| `PostAgentProfile` | Submits profiling data to an aggregated profile of a profiling group. | [operations-1.md](operations-1.md#postagentprofile) |
| `PutPermission` | Adds permissions to a profiling group's resource-based policy that are provided using an action group. | [operations-1.md](operations-1.md#putpermission) |
| `RemoveNotificationChannel` | Remove one anomaly notifications channel for a profiling group. | [operations-1.md](operations-1.md#removenotificationchannel) |
| `RemovePermission` | Removes permissions from a profiling group's resource-based policy that are provided using an action group. | [operations-1.md](operations-1.md#removepermission) |
| `SubmitFeedback` | Sends feedback to CodeGuru Profiler about whether the anomaly detected by the analysis is useful or not. | [operations-1.md](operations-1.md#submitfeedback) |
| `TagResource` | Use to assign one or more tags to a resource. | [operations-1.md](operations-1.md#tagresource) |
| `UntagResource` | Use to remove one or more tags from a resource. | [operations-1.md](operations-1.md#untagresource) |
| `UpdateProfilingGroup` | Updates a profiling group. | [operations-1.md](operations-1.md#updateprofilinggroup) |
| Data types | Structures, unions, enums and errors referenced by the operations of `codeguruprofiler`. | [shapes-1.md](shapes-1.md) |
