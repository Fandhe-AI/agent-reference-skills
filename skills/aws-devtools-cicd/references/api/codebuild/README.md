# AWS CodeBuild API (codebuild)

| Name | Description | Path |
|---|---|---|
| `BatchDeleteBuilds` | Deletes one or more builds. | [operations-1.md](operations-1.md#batchdeletebuilds) |
| `BatchGetBuildBatches` | Retrieves information about one or more batch builds. | [operations-1.md](operations-1.md#batchgetbuildbatches) |
| `BatchGetBuilds` | Gets information about one or more builds. | [operations-1.md](operations-1.md#batchgetbuilds) |
| `BatchGetCommandExecutions` | Gets information about the command executions. | [operations-1.md](operations-1.md#batchgetcommandexecutions) |
| `BatchGetFleets` | Gets information about one or more compute fleets. | [operations-1.md](operations-1.md#batchgetfleets) |
| `BatchGetProjects` | Gets information about one or more build projects. | [operations-1.md](operations-1.md#batchgetprojects) |
| `BatchGetReportGroups` | Returns an array of report groups. | [operations-1.md](operations-1.md#batchgetreportgroups) |
| `BatchGetReports` | Returns an array of reports. | [operations-1.md](operations-1.md#batchgetreports) |
| `BatchGetSandboxes` | Gets information about the sandbox status. | [operations-1.md](operations-1.md#batchgetsandboxes) |
| `CreateFleet` | Creates a compute fleet. | [operations-1.md](operations-1.md#createfleet) |
| `CreateProject` | Creates a build project. | [operations-1.md](operations-1.md#createproject) |
| `CreateReportGroup` | Creates a report group. | [operations-1.md](operations-1.md#createreportgroup) |
| `CreateWebhook` | For an existing CodeBuild build project that has its source code stored in a GitHub or Bitbucket repository, enables ... | [operations-1.md](operations-1.md#createwebhook) |
| `DeleteBuildBatch` | Deletes a batch build. | [operations-1.md](operations-1.md#deletebuildbatch) |
| `DeleteFleet` | Deletes a compute fleet. | [operations-1.md](operations-1.md#deletefleet) |
| `DeleteProject` | Deletes a build project. | [operations-1.md](operations-1.md#deleteproject) |
| `DeleteReport` | Deletes a report. | [operations-1.md](operations-1.md#deletereport) |
| `DeleteReportGroup` | Deletes a report group. | [operations-1.md](operations-1.md#deletereportgroup) |
| `DeleteResourcePolicy` | Deletes a resource policy that is identified by its resource ARN. | [operations-1.md](operations-1.md#deleteresourcepolicy) |
| `DeleteSourceCredentials` | Deletes a set of GitHub, GitHub Enterprise, or Bitbucket source credentials. | [operations-1.md](operations-1.md#deletesourcecredentials) |
| `DeleteWebhook` | For an existing CodeBuild build project that has its source code stored in a GitHub or Bitbucket repository, stops ... | [operations-1.md](operations-1.md#deletewebhook) |
| `DescribeCodeCoverages` | Retrieves one or more code coverage reports. | [operations-1.md](operations-1.md#describecodecoverages) |
| `DescribeTestCases` | Returns a list of details about test cases for a report. | [operations-1.md](operations-1.md#describetestcases) |
| `GetReportGroupTrend` | Analyzes and accumulates test report values for the specified test reports. | [operations-1.md](operations-1.md#getreportgrouptrend) |
| `GetResourcePolicy` | Gets a resource policy that is identified by its resource ARN. | [operations-1.md](operations-1.md#getresourcepolicy) |
| `ImportSourceCredentials` | Imports the source repository credentials for an CodeBuild project that has its source code stored in a GitHub, GitHub ... | [operations-1.md](operations-1.md#importsourcecredentials) |
| `InvalidateProjectCache` | Resets the cache for a project. | [operations-1.md](operations-1.md#invalidateprojectcache) |
| `ListBuildBatches` | Retrieves the identifiers of your build batches in the current region. | [operations-1.md](operations-1.md#listbuildbatches) |
| `ListBuildBatchesForProject` | Retrieves the identifiers of the build batches for a specific project. | [operations-1.md](operations-1.md#listbuildbatchesforproject) |
| `ListBuilds` | Gets a list of build IDs, with each build ID representing a single build. | [operations-1.md](operations-1.md#listbuilds) |
| `ListBuildsForProject` | Gets a list of build identifiers for the specified build project, with each build identifier representing a single ... | [operations-1.md](operations-1.md#listbuildsforproject) |
| `ListCommandExecutionsForSandbox` | Gets a list of command executions for a sandbox. | [operations-1.md](operations-1.md#listcommandexecutionsforsandbox) |
| `ListCuratedEnvironmentImages` | Gets information about Docker images that are managed by CodeBuild. | [operations-1.md](operations-1.md#listcuratedenvironmentimages) |
| `ListFleets` | Gets a list of compute fleet names with each compute fleet name representing a single compute fleet. | [operations-1.md](operations-1.md#listfleets) |
| `ListProjects` | Gets a list of build project names, with each build project name representing a single build project. | [operations-1.md](operations-1.md#listprojects) |
| `ListReportGroups` | Gets a list ARNs for the report groups in the current Amazon Web Services account. | [operations-1.md](operations-1.md#listreportgroups) |
| `ListReports` | Returns a list of ARNs for the reports in the current Amazon Web Services account. | [operations-1.md](operations-1.md#listreports) |
| `ListReportsForReportGroup` | Returns a list of ARNs for the reports that belong to a `ReportGroup`. | [operations-1.md](operations-1.md#listreportsforreportgroup) |
| `ListSandboxes` | Gets a list of sandboxes. | [operations-1.md](operations-1.md#listsandboxes) |
| `ListSandboxesForProject` | Gets a list of sandboxes for a given project. | [operations-1.md](operations-1.md#listsandboxesforproject) |
| `ListSharedProjects` | Gets a list of projects that are shared with other Amazon Web Services accounts or users. | [operations-1.md](operations-1.md#listsharedprojects) |
| `ListSharedReportGroups` | Gets a list of report groups that are shared with other Amazon Web Services accounts or users. | [operations-1.md](operations-1.md#listsharedreportgroups) |
| `ListSourceCredentials` | Returns a list of `SourceCredentialsInfo` objects. | [operations-1.md](operations-1.md#listsourcecredentials) |
| `PutResourcePolicy` | Stores a resource policy for the ARN of a `Project` or `ReportGroup` object. | [operations-1.md](operations-1.md#putresourcepolicy) |
| `RetryBuild` | Restarts a build. | [operations-1.md](operations-1.md#retrybuild) |
| `RetryBuildBatch` | Restarts a failed batch build. | [operations-1.md](operations-1.md#retrybuildbatch) |
| `StartBuild` | Starts running a build with the settings defined in the project. | [operations-1.md](operations-1.md#startbuild) |
| `StartBuildBatch` | Starts a batch build for a project. | [operations-1.md](operations-1.md#startbuildbatch) |
| `StartCommandExecution` | Starts a command execution. | [operations-1.md](operations-1.md#startcommandexecution) |
| `StartSandbox` | Starts a sandbox. | [operations-1.md](operations-1.md#startsandbox) |
| `StartSandboxConnection` | Starts a sandbox connection. | [operations-1.md](operations-1.md#startsandboxconnection) |
| `StopBuild` | Attempts to stop running a build. | [operations-1.md](operations-1.md#stopbuild) |
| `StopBuildBatch` | Stops a running batch build. | [operations-1.md](operations-1.md#stopbuildbatch) |
| `StopSandbox` | Stops a sandbox. | [operations-1.md](operations-1.md#stopsandbox) |
| `UpdateFleet` | Updates a compute fleet. | [operations-1.md](operations-1.md#updatefleet) |
| `UpdateProject` | Changes the settings of a build project. | [operations-1.md](operations-1.md#updateproject) |
| `UpdateProjectVisibility` | Changes the public visibility for a project. | [operations-2.md](operations-2.md#updateprojectvisibility) |
| `UpdateReportGroup` | Updates a report group. | [operations-2.md](operations-2.md#updatereportgroup) |
| `UpdateWebhook` | Updates the webhook associated with an CodeBuild build project. | [operations-2.md](operations-2.md#updatewebhook) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `codebuild`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `codebuild`. | [shapes-2.md](shapes-2.md) |
