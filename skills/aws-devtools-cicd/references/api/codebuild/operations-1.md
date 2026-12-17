---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/codebuild/service/2016-10-06/codebuild-2016-10-06.json
---

# AWS CodeBuild operations (codebuild) (part 1/2)

## Signature / Usage

Operations of `codebuild` (sdkId `CodeBuild`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `BatchDeleteBuilds`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: CodeBuild_20161006.BatchDeleteBuilds
```

## Options / Props

### `BatchDeleteBuilds`

- Deletes one or more builds.
- HTTP: `POST /` with `X-Amz-Target: CodeBuild_20161006.BatchDeleteBuilds`
- CLI: `aws codebuild batch-delete-builds`
- boto3: `batch_delete_builds` (client `codebuild`)
- IAM actions: `codebuild:BatchDeleteBuilds`

Request (`BatchDeleteBuildsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ids` | list<string> | yes | length 1..100 | The IDs of the builds to delete. |

Response (`BatchDeleteBuildsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `buildsDeleted` | list<string> | length 1..100 | The IDs of the builds that were successfully deleted. |
| `buildsNotDeleted` | list<[BuildNotDeleted](shapes-1.md#buildnotdeleted)> |  | Information about any builds that could not be successfully deleted. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception)

### `BatchGetBuildBatches`

- Retrieves information about one or more batch builds.
- HTTP: `POST /` with `X-Amz-Target: CodeBuild_20161006.BatchGetBuildBatches`
- CLI: `aws codebuild batch-get-build-batches`
- boto3: `batch_get_build_batches` (client `codebuild`)
- IAM actions: `codebuild:BatchGetBuildBatches`

Request (`BatchGetBuildBatchesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ids` | list<string> | yes | length 0..100 | An array that contains the batch build identifiers to retrieve. |

Response (`BatchGetBuildBatchesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `buildBatches` | list<[BuildBatch](shapes-2.md#buildbatch)> | length 0..100 | An array of `BuildBatch` objects that represent the retrieved batch builds. |
| `buildBatchesNotFound` | list<string> | length 0..100 | An array that contains the identifiers of any batch builds that are not found. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception)

### `BatchGetBuilds`

- Gets information about one or more builds.
- HTTP: `POST /` with `X-Amz-Target: CodeBuild_20161006.BatchGetBuilds`
- CLI: `aws codebuild batch-get-builds`
- boto3: `batch_get_builds` (client `codebuild`)
- IAM actions: `codebuild:BatchGetBuilds`

Request (`BatchGetBuildsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ids` | list<string> | yes | length 1..100 | The IDs of the builds. |

Response (`BatchGetBuildsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `builds` | list<[Build](shapes-1.md#build)> |  | Information about the requested builds. |
| `buildsNotFound` | list<string> | length 1..100 | The IDs of builds for which information could not be found. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception)

### `BatchGetCommandExecutions`

- Gets information about the command executions.
- HTTP: `POST /` with `X-Amz-Target: CodeBuild_20161006.BatchGetCommandExecutions`
- CLI: `aws codebuild batch-get-command-executions`
- boto3: `batch_get_command_executions` (client `codebuild`)
- IAM actions: `codebuild:BatchGetCommandExecutions`

Request (`BatchGetCommandExecutionsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sandboxId` | string | yes | length 1.. | A `sandboxId` or `sandboxArn`. |
| `commandExecutionIds` | list<string> | yes | length 1..100 | A comma separated list of `commandExecutionIds`. |

Response (`BatchGetCommandExecutionsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `commandExecutions` | list<[CommandExecution](shapes-1.md#commandexecution)> |  | Information about the requested command executions. |
| `commandExecutionsNotFound` | list<string> | length 1..100 | The IDs of command executions for which information could not be found. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception)

### `BatchGetFleets`

- Gets information about one or more compute fleets.
- HTTP: `POST /` with `X-Amz-Target: CodeBuild_20161006.BatchGetFleets`
- CLI: `aws codebuild batch-get-fleets`
- boto3: `batch_get_fleets` (client `codebuild`)
- IAM actions: `codebuild:BatchGetFleets`

Request (`BatchGetFleetsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `names` | list<string> | yes | length 1..100 | The names or ARNs of the compute fleets. |

Response (`BatchGetFleetsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `fleets` | list<[Fleet](shapes-2.md#fleet)> | length 1..100 | Information about the requested compute fleets. |
| `fleetsNotFound` | list<string> | length 1..100 | The names of compute fleets for which information could not be found. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception)

### `BatchGetProjects`

- Gets information about one or more build projects.
- HTTP: `POST /` with `X-Amz-Target: CodeBuild_20161006.BatchGetProjects`
- CLI: `aws codebuild batch-get-projects`
- boto3: `batch_get_projects` (client `codebuild`)
- IAM actions: `codebuild:BatchGetProjects`

Request (`BatchGetProjectsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `names` | list<string> | yes | length 1..100 | The names or ARNs of the build projects. To get information about a project shared with your Amazon Web Services account, its ARN must be specified. You cannot specify a shared project using its name. |

Response (`BatchGetProjectsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `projects` | list<[Project](shapes-2.md#project)> |  | Information about the requested build projects. |
| `projectsNotFound` | list<string> | length 1..100 | The names of build projects for which information could not be found. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception)

### `BatchGetReportGroups`

- Returns an array of report groups.
- HTTP: `POST /` with `X-Amz-Target: CodeBuild_20161006.BatchGetReportGroups`
- CLI: `aws codebuild batch-get-report-groups`
- boto3: `batch_get_report_groups` (client `codebuild`)
- IAM actions: `codebuild:BatchGetReportGroups`

Request (`BatchGetReportGroupsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `reportGroupArns` | list<string> | yes | length 1..100 | An array of report group ARNs that identify the report groups to return. |

Response (`BatchGetReportGroupsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `reportGroups` | list<[ReportGroup](shapes-1.md#reportgroup)> | length 1..100 | The array of report groups returned by `BatchGetReportGroups`. |
| `reportGroupsNotFound` | list<string> | length 1..100 | An array of ARNs passed to `BatchGetReportGroups` that are not associated with a `ReportGroup`. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception)

### `BatchGetReports`

- Returns an array of reports.
- HTTP: `POST /` with `X-Amz-Target: CodeBuild_20161006.BatchGetReports`
- CLI: `aws codebuild batch-get-reports`
- boto3: `batch_get_reports` (client `codebuild`)
- IAM actions: `codebuild:BatchGetReports`

Request (`BatchGetReportsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `reportArns` | list<string> | yes | length 1..100 | An array of ARNs that identify the `Report` objects to return. |

Response (`BatchGetReportsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `reports` | list<[Report](shapes-1.md#report)> | length 1..100 | The array of `Report` objects returned by `BatchGetReports`. |
| `reportsNotFound` | list<string> | length 1..100 | An array of ARNs passed to `BatchGetReportGroups` that are not associated with a `Report`. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception)

### `BatchGetSandboxes`

- Gets information about the sandbox status.
- HTTP: `POST /` with `X-Amz-Target: CodeBuild_20161006.BatchGetSandboxes`
- CLI: `aws codebuild batch-get-sandboxes`
- boto3: `batch_get_sandboxes` (client `codebuild`)
- IAM actions: `codebuild:BatchGetSandboxes`

Request (`BatchGetSandboxesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ids` | list<string> | yes |  | A comma separated list of `sandboxIds` or `sandboxArns`. |

Response (`BatchGetSandboxesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `sandboxes` | list<[Sandbox](shapes-2.md#sandbox)> |  | Information about the requested sandboxes. |
| `sandboxesNotFound` | list<string> |  | The IDs of sandboxes for which information could not be found. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception)

### `CreateFleet`

- Creates a compute fleet.
- HTTP: `POST /` with `X-Amz-Target: CodeBuild_20161006.CreateFleet`
- CLI: `aws codebuild create-fleet`
- boto3: `create_fleet` (client `codebuild`)
- IAM actions: `codebuild:CreateFleet`, `iam:PassRole`

Request (`CreateFleetInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 2..128; pattern `^[A-Za-z0-9][A-Za-z0-9\-_]{1,127}$` | The name of the compute fleet. |
| `baseCapacity` | integer | yes |  | The initial number of machines allocated to the ﬂeet, which deﬁnes the number of builds that can run in parallel. |
| `environmentType` | [EnvironmentType](shapes-1.md#environmenttype) | yes |  | The environment type of the compute fleet.<br>- The environment type `ARM_CONTAINER` is available only in regions US East (N. Virginia), US East (Ohio), US West (Oregon), EU (Ireland), Asia Pacific (Mumbai), Asia Pacific (Tokyo), Asia Pacific (Singapore), Asia Pacific (Sydney), EU (Frankfurt), and South America (São Paulo).<br>- The environment type `ARM_EC2` is available only in regions US East (N. Virginia), US East (Ohio), US West (Oregon), EU (Ireland), EU (Frankfurt), Asia Pacific (Tokyo), Asia Pacific (Singapore), Asia Pacific (Sydney), South America (São Paulo), and Asia Pacific (Mumbai).<br>- The environment type `LINUX_CONTAINER` is available only in regions US East (N. Virginia), US East (Ohio), US West (Oregon), EU (Ireland), EU (Frankfurt), Asia Pacific (Tokyo), Asia Pacific (Singapore), Asia Pacific (Sydney), South America (São Paulo), and Asia Pacific (Mumbai).<br>- The environment type `LINUX_EC2` is available only in regions US East (N. Virginia), US East (Ohio), US West (Oregon), EU (Ireland), EU (Frankfurt), Asia Pacific (Tokyo), Asia Pacific (Singapore), Asia Pacific (Sydney), South America (São Paulo), and Asia Pacific (Mumbai).<br>- The environment type `LINUX_GPU_CONTAINER` is available only in regions US East (N. Virginia), US East (Ohio), US West (Oregon), EU (Ireland), EU (Frankfurt), Asia Pacific (Tokyo), and Asia Pacific (Sydney).<br>- The environment type `MAC_ARM` is available for Medium fleets only in regions US East (N. Virginia), US East (Ohio), US West (Oregon), Asia Pacific (Sydney), and EU (Frankfurt)<br>- The environment type `MAC_ARM` is available for Large fleets only in regions US East (N. Virginia), US East (Ohio), US West (Oregon), and Asia Pacific (Sydney).<br>- The environment type `WINDOWS_EC2` is available only in regions US East (N. Virginia), US East (Ohio), US West (Oregon), EU (Ireland), EU (Frankfurt), Asia Pacific (Tokyo), Asia Pacific (Singapore), Asia Pacific (Sydney), South America (São Paulo), and Asia Pacific (Mumbai).<br>- The environment type `WINDOWS_SERVER_2019_CONTAINER` is available only in regions US East (N. Virginia), US East (Ohio), US West (Oregon), Asia Pacific (Sydney), Asia Pacific (Tokyo), Asia Pacific (Mumbai) and EU (Ireland).<br>- The environment type `WINDOWS_SERVER_2022_CONTAINER` is available only in regions US East (N. Virginia), US East (Ohio), US West (Oregon), EU (Ireland), EU (Frankfurt), Asia Pacific (Sydney), Asia Pacific (Singapore), Asia Pacific (Tokyo), South America (São Paulo) and Asia Pacific (Mumbai).<br>For more information, see [Build environment compute types](https://docs.aws.amazon.com/codebuild/latest/userguide/build-env-ref-compute-types.html) in the CodeBuild user guide. |
| `computeType` | [ComputeType](shapes-1.md#computetype) | yes |  | Information about the compute resources the compute fleet uses. Available values include:<br>- `ATTRIBUTE_BASED_COMPUTE`: Specify the amount of vCPUs, memory, disk space, and the type of machine.<br>Note:<br>If you use `ATTRIBUTE_BASED_COMPUTE`, you must define your attributes by using `computeConfiguration`. CodeBuild will select the cheapest instance that satisfies your specified attributes. For more information, see [Reserved capacity environment types](https://docs.aws.amazon.com/codebuild/latest/userguide/build-env-ref-compute-types.html#environment-reserved-capacity.types) in the CodeBuild User Guide.<br>- `CUSTOM_INSTANCE_TYPE`: Specify the instance type for your compute fleet. For a list of supported instance types, see [Supported instance families](https://docs.aws.amazon.com/codebuild/latest/userguide/build-env-ref-compute-types.html#environment-reserved-capacity.instance-types) in the CodeBuild User Guide.<br>- `BUILD_GENERAL1_SMALL`: Use up to 4 GiB memory and 2 vCPUs for builds.<br>- `BUILD_GENERAL1_MEDIUM`: Use up to 8 GiB memory and 4 vCPUs for builds.<br>- `BUILD_GENERAL1_LARGE`: Use up to 16 GiB memory and 8 vCPUs for builds, depending on your environment type.<br>- `BUILD_GENERAL1_XLARGE`: Use up to 72 GiB memory and 36 vCPUs for builds, depending on your environment type.<br>- `BUILD_GENERAL1_2XLARGE`: Use up to 144 GiB memory, 72 vCPUs, and 824 GB of SSD storage for builds. This compute type supports Docker images up to 100 GB uncompressed.<br>- `BUILD_LAMBDA_1GB`: Use up to 1 GiB memory for builds. Only available for environment type `LINUX_LAMBDA_CONTAINER` and `ARM_LAMBDA_CONTAINER`.<br>- `BUILD_LAMBDA_2GB`: Use up to 2 GiB memory for builds. Only available for environment type `LINUX_LAMBDA_CONTAINER` and `ARM_LAMBDA_CONTAINER`.<br>- `BUILD_LAMBDA_4GB`: Use up to 4 GiB memory for builds. Only available for environment type `LINUX_LAMBDA_CONTAINER` and `ARM_LAMBDA_CONTAINER`.<br>- `BUILD_LAMBDA_8GB`: Use up to 8 GiB memory for builds. Only available for environment type `LINUX_LAMBDA_CONTAINER` and `ARM_LAMBDA_CONTAINER`.<br>- `BUILD_LAMBDA_10GB`: Use up to 10 GiB memory for builds. Only available for environment type `LINUX_LAMBDA_CONTAINER` and `ARM_LAMBDA_CONTAINER`.<br>If you use `BUILD_GENERAL1_SMALL`:<br>- For environment type `LINUX_CONTAINER`, you can use up to 4 GiB memory and 2 vCPUs for builds.<br>- For environment type `LINUX_GPU_CONTAINER`, you can use up to 16 GiB memory, 4 vCPUs, and 1 NVIDIA A10G Tensor Core GPU for builds.<br>- For environment type `ARM_CONTAINER`, you can use up to 4 GiB memory and 2 vCPUs on ARM-based processors for builds.<br>If you use `BUILD_GENERAL1_LARGE`:<br>- For environment type `LINUX_CONTAINER`, you can use up to 16 GiB memory and 8 vCPUs for builds.<br>- For environment type `LINUX_GPU_CONTAINER`, you can use up to 255 GiB memory, 32 vCPUs, and 4 NVIDIA Tesla V100 GPUs for builds.<br>- For environment type `ARM_CONTAINER`, you can use up to 16 GiB memory and 8 vCPUs on ARM-based processors for builds.<br>For more information, see [On-demand environment types](https://docs.aws.amazon.com/codebuild/latest/userguide/build-env-ref-compute-types.html#environment.types) in the CodeBuild User Guide. |
| `computeConfiguration` | [ComputeConfiguration](shapes-1.md#computeconfiguration) | no |  | The compute configuration of the compute fleet. This is only required if `computeType` is set to `ATTRIBUTE_BASED_COMPUTE` or `CUSTOM_INSTANCE_TYPE`. |
| `scalingConfiguration` | [ScalingConfigurationInput](shapes-1.md#scalingconfigurationinput) | no |  | The scaling configuration of the compute fleet. |
| `overflowBehavior` | [FleetOverflowBehavior](shapes-1.md#fleetoverflowbehavior) | no |  | The compute fleet overflow behavior.<br>- For overflow behavior `QUEUE`, your overflow builds need to wait on the existing fleet instance to become available.<br>- For overflow behavior `ON_DEMAND`, your overflow builds run on CodeBuild on-demand.<br>Note:<br>If you choose to set your overflow behavior to on-demand while creating a VPC-connected fleet, make sure that you add the required VPC permissions to your project service role. For more information, see [Example policy statement to allow CodeBuild access to Amazon Web Services services required to create a VPC network interface](https://docs.aws.amazon.com/codebuild/latest/userguide/auth-and-access-control-iam-identity-based-access-control.html#customer-managed-policies-example-create-vpc-network-interface). |
| `vpcConfig` | [VpcConfig](shapes-1.md#vpcconfig) | no |  |  |
| `proxyConfiguration` | [ProxyConfiguration](shapes-1.md#proxyconfiguration) | no |  | The proxy configuration of the compute fleet. |
| `imageId` | string | no | length 1.. | The Amazon Machine Image (AMI) of the compute fleet. |
| `fleetServiceRole` | string | no | length 1.. | The service role associated with the compute fleet. For more information, see [Allow a user to add a permission policy for a fleet service role](https://docs.aws.amazon.com/codebuild/latest/userguide/auth-and-access-control-iam-identity-based-access-control.html#customer-managed-policies-example-permission-policy-fleet-service-role.html) in the CodeBuild User Guide. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..50 | A list of tag key and value pairs associated with this compute fleet.<br>These tags are available for use by Amazon Web Services services that support CodeBuild build project tags. |

Response (`CreateFleetOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `fleet` | [Fleet](shapes-2.md#fleet) |  | Information about the compute fleet |

Errors: [`AccountLimitExceededException`](shapes-1.md#accountlimitexceededexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception)

### `CreateProject`

- Creates a build project.
- HTTP: `POST /` with `X-Amz-Target: CodeBuild_20161006.CreateProject`
- CLI: `aws codebuild create-project`
- boto3: `create_project` (client `codebuild`)
- IAM actions: `codebuild:CreateProject`, `iam:PassRole`, `secretsmanager:DescribeSecret`

Request (`CreateProjectInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 2..150; pattern `^[A-Za-z0-9][A-Za-z0-9\-_]{1,149}$` | The name of the build project. |
| `description` | string | no | length 0..255 | A description that makes the build project easy to identify. |
| `source` | [ProjectSource](shapes-1.md#projectsource) | yes |  | Information about the build input source code for the build project. |
| `secondarySources` | list<[ProjectSource](shapes-1.md#projectsource)> | no | length 0..12 | An array of `ProjectSource` objects. |
| `sourceVersion` | string | no |  | A version of the build input to be built for this project. If not specified, the latest version is used. If specified, it must be one of:<br>- For CodeCommit: the commit ID, branch, or Git tag to use.<br>- For GitHub: the commit ID, pull request ID, branch name, or tag name that corresponds to the version of the source code you want to build. If a pull request ID is specified, it must use the format `pr/pull-request-ID` (for example `pr/25`). If a branch name is specified, the branch's HEAD commit ID is used. If not specified, the default branch's HEAD commit ID is used.<br>- For GitLab: the commit ID, branch, or Git tag to use.<br>- For Bitbucket: the commit ID, branch name, or tag name that corresponds to the version of the source code you want to build. If a branch name is specified, the branch's HEAD commit ID is used. If not specified, the default branch's HEAD commit ID is used.<br>- For Amazon S3: the version ID of the object that represents the build input ZIP file to use.<br>If `sourceVersion` is specified at the build level, then that version takes precedence over this `sourceVersion` (at the project level).<br>For more information, see [Source Version Sample with CodeBuild](https://docs.aws.amazon.com/codebuild/latest/userguide/sample-source-version.html) in the CodeBuild User Guide. |
| `secondarySourceVersions` | list<[ProjectSourceVersion](shapes-1.md#projectsourceversion)> | no | length 0..12 | An array of `ProjectSourceVersion` objects. If `secondarySourceVersions` is specified at the build level, then they take precedence over these `secondarySourceVersions` (at the project level). |
| `artifacts` | [ProjectArtifacts](shapes-1.md#projectartifacts) | yes |  | Information about the build output artifacts for the build project. |
| `secondaryArtifacts` | list<[ProjectArtifacts](shapes-1.md#projectartifacts)> | no | length 0..12 | An array of `ProjectArtifacts` objects. |
| `cache` | [ProjectCache](shapes-1.md#projectcache) | no |  | Stores recently used information so that it can be quickly accessed at a later time. |
| `environment` | [ProjectEnvironment](shapes-1.md#projectenvironment) | yes |  | Information about the build environment for the build project. |
| `serviceRole` | string | yes | length 1.. | The ARN of the IAM role that enables CodeBuild to interact with dependent Amazon Web Services services on behalf of the Amazon Web Services account. |
| `timeoutInMinutes` | integer | no | range 5..2160 | How long, in minutes, from 5 to 2160 (36 hours), for CodeBuild to wait before it times out any build that has not been marked as completed. The default is 60 minutes. |
| `queuedTimeoutInMinutes` | integer | no | range 5..480 | The number of minutes a build is allowed to be queued before it times out. |
| `encryptionKey` | string | no | length 1.. | The Key Management Service customer master key (CMK) to be used for encrypting the build output artifacts.<br>Note:<br>You can use a cross-account KMS key to encrypt the build output artifacts if your service role has permission to that key.<br>You can specify either the Amazon Resource Name (ARN) of the CMK or, if available, the CMK's alias (using the format `alias/<alias-name>`). |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..50 | A list of tag key and value pairs associated with this build project.<br>These tags are available for use by Amazon Web Services services that support CodeBuild build project tags. |
| `vpcConfig` | [VpcConfig](shapes-1.md#vpcconfig) | no |  | VpcConfig enables CodeBuild to access resources in an Amazon VPC.<br>Note:<br>If you're using compute fleets during project creation, do not provide vpcConfig. |
| `badgeEnabled` | boolean | no |  | Set this to true to generate a publicly accessible URL for your project's build badge. |
| `logsConfig` | [LogsConfig](shapes-1.md#logsconfig) | no |  | Information about logs for the build project. These can be logs in CloudWatch Logs, logs uploaded to a specified S3 bucket, or both. |
| `fileSystemLocations` | list<[ProjectFileSystemLocation](shapes-1.md#projectfilesystemlocation)> | no |  | An array of `ProjectFileSystemLocation` objects for a CodeBuild build project. A `ProjectFileSystemLocation` object specifies the `identifier`, `location`, `mountOptions`, `mountPoint`, and `type` of a file system created using Amazon Elastic File System. |
| `buildBatchConfig` | [ProjectBuildBatchConfig](shapes-1.md#projectbuildbatchconfig) | no |  | A ProjectBuildBatchConfig object that defines the batch build options for the project. |
| `concurrentBuildLimit` | integer | no |  | The maximum number of concurrent builds that are allowed for this project.<br>New builds are only started if the current number of builds is less than or equal to this limit. If the current build count meets this limit, new builds are throttled and are not run. |
| `autoRetryLimit` | integer | no |  | The maximum number of additional automatic retries after a failed build. For example, if the auto-retry limit is set to 2, CodeBuild will call the `RetryBuild` API to automatically retry your build for up to 2 additional times. |

Response (`CreateProjectOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `project` | [Project](shapes-2.md#project) |  | Information about the build project that was created. |

Errors: [`AccountLimitExceededException`](shapes-1.md#accountlimitexceededexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception)

### `CreateReportGroup`

- Creates a report group. A report group contains a collection of reports.
- HTTP: `POST /` with `X-Amz-Target: CodeBuild_20161006.CreateReportGroup`
- CLI: `aws codebuild create-report-group`
- boto3: `create_report_group` (client `codebuild`)
- IAM actions: `codebuild:CreateReportGroup`

Request (`CreateReportGroupInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 2..128 | The name of the report group. |
| `type` | [ReportType](shapes-1.md#reporttype) | yes |  | The type of report group. |
| `exportConfig` | [ReportExportConfig](shapes-1.md#reportexportconfig) | yes |  | A `ReportExportConfig` object that contains information about where the report group test results are exported. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..50 | A list of tag key and value pairs associated with this report group.<br>These tags are available for use by Amazon Web Services services that support CodeBuild report group tags. |

Response (`CreateReportGroupOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `reportGroup` | [ReportGroup](shapes-1.md#reportgroup) |  | Information about the report group that was created. |

Errors: [`AccountLimitExceededException`](shapes-1.md#accountlimitexceededexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception)

### `CreateWebhook`

- For an existing CodeBuild build project that has its source code stored in a GitHub or Bitbucket repository, enables CodeBuild to start rebuilding the source code every time a code change is pushed to the repository.<br>Important:<br>If you enable webhooks for an CodeBuild project, and the project is used as a build step in CodePipeline, then two identical builds are created for each commit. One build is triggered through webhooks, and one through CodePipeline. Because billing is on a per-build basis, you are billed for both builds. Therefore, if you are using CodePipeline, we recommend that you disable webhooks in CodeBuild. In the CodeBuild console, clear the Webhook box. For more information, see step 5 in [Change a Build Project's Settings](https://docs.aws.amazon.com/codebuild/latest/userguide/change-project.html#change-project-console).
- HTTP: `POST /` with `X-Amz-Target: CodeBuild_20161006.CreateWebhook`
- CLI: `aws codebuild create-webhook`
- boto3: `create_webhook` (client `codebuild`)
- IAM actions: `codebuild:CreateWebhook`

Request (`CreateWebhookInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `projectName` | string | yes | length 2..150; pattern `^[A-Za-z0-9][A-Za-z0-9\-_]{1,149}$` | The name of the CodeBuild project. |
| `branchFilter` | string | no |  | A regular expression used to determine which repository branches are built when a webhook is triggered. If the name of a branch matches the regular expression, then it is built. If `branchFilter` is empty, then all branches are built.<br>Note:<br>It is recommended that you use `filterGroups` instead of `branchFilter`. |
| `filterGroups` | list<list<[WebhookFilter](shapes-2.md#webhookfilter)>> | no |  | An array of arrays of `WebhookFilter` objects used to determine which webhooks are triggered. At least one `WebhookFilter` in the array must specify `EVENT` as its `type`.<br>For a build to be triggered, at least one filter group in the `filterGroups` array must pass. For a filter group to pass, each of its filters must pass. |
| `buildType` | [WebhookBuildType](shapes-2.md#webhookbuildtype) | no |  | Specifies the type of build this webhook will trigger.<br>Note:<br>`RUNNER_BUILDKITE_BUILD` is only available for `NO_SOURCE` source type projects configured for Buildkite runner builds. For more information about CodeBuild-hosted Buildkite runner builds, see [Tutorial: Configure a CodeBuild-hosted Buildkite runner](https://docs.aws.amazon.com/codebuild/latest/userguide/sample-runner-buildkite.html) in the CodeBuild user guide. |
| `manualCreation` | boolean | no |  | If manualCreation is true, CodeBuild doesn't create a webhook in GitHub and instead returns `payloadUrl` and `secret` values for the webhook. The `payloadUrl` and `secret` values in the output can be used to manually create a webhook within GitHub.<br>Note:<br>`manualCreation` is only available for GitHub webhooks. |
| `scopeConfiguration` | [ScopeConfiguration](shapes-2.md#scopeconfiguration) | no |  | The scope configuration for global or organization webhooks.<br>Note:<br>Global or organization webhooks are only available for GitHub and Github Enterprise webhooks. |
| `pullRequestBuildPolicy` | [PullRequestBuildPolicy](shapes-1.md#pullrequestbuildpolicy) | no |  | A PullRequestBuildPolicy object that defines comment-based approval requirements for triggering builds on pull requests. This policy helps control when automated builds are executed based on contributor permissions and approval workflows. |

Response (`CreateWebhookOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `webhook` | [Webhook](shapes-2.md#webhook) |  | Information about a webhook that connects repository events to a build project in CodeBuild. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OAuthProviderException`](shapes-1.md#oauthproviderexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteBuildBatch`

- Deletes a batch build.
- HTTP: `POST /` with `X-Amz-Target: CodeBuild_20161006.DeleteBuildBatch`
- CLI: `aws codebuild delete-build-batch`
- boto3: `delete_build_batch` (client `codebuild`)
- IAM actions: `codebuild:DeleteBuildBatch`

Request (`DeleteBuildBatchInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 1.. | The identifier of the batch build to delete. |

Response (`DeleteBuildBatchOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `statusCode` | string |  | The status code. |
| `buildsDeleted` | list<string> | length 1..100 | An array of strings that contain the identifiers of the builds that were deleted. |
| `buildsNotDeleted` | list<[BuildNotDeleted](shapes-1.md#buildnotdeleted)> |  | An array of `BuildNotDeleted` objects that specify the builds that could not be deleted. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception)

### `DeleteFleet`

- Deletes a compute fleet. When you delete a compute fleet, its builds are not deleted.
- HTTP: `POST /` with `X-Amz-Target: CodeBuild_20161006.DeleteFleet`
- CLI: `aws codebuild delete-fleet`
- boto3: `delete_fleet` (client `codebuild`)
- IAM actions: `codebuild:DeleteFleet`

Request (`DeleteFleetInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 1.. | The ARN of the compute fleet. |

Response (`DeleteFleetOutput`):

(no members)

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception)

### `DeleteProject`

- Deletes a build project. When you delete a project, its builds are not deleted.
- HTTP: `POST /` with `X-Amz-Target: CodeBuild_20161006.DeleteProject`
- CLI: `aws codebuild delete-project`
- boto3: `delete_project` (client `codebuild`)
- IAM actions: `codebuild:DeleteProject`

Request (`DeleteProjectInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1.. | The name of the build project. |

Response (`DeleteProjectOutput`):

(no members)

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception)

### `DeleteReport`

- Deletes a report.
- HTTP: `POST /` with `X-Amz-Target: CodeBuild_20161006.DeleteReport`
- CLI: `aws codebuild delete-report`
- boto3: `delete_report` (client `codebuild`)
- IAM actions: `codebuild:DeleteReport`

Request (`DeleteReportInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 1.. | The ARN of the report to delete. |

Response (`DeleteReportOutput`):

(no members)

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception)

### `DeleteReportGroup`

- Deletes a report group. Before you delete a report group, you must delete its reports.
- HTTP: `POST /` with `X-Amz-Target: CodeBuild_20161006.DeleteReportGroup`
- CLI: `aws codebuild delete-report-group`
- boto3: `delete_report_group` (client `codebuild`)
- IAM actions: `codebuild:DeleteReportGroup`

Request (`DeleteReportGroupInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 1.. | The ARN of the report group to delete. |
| `deleteReports` | boolean | no | model default `false` | If `true`, deletes any reports that belong to a report group before deleting the report group.<br>If `false`, you must delete any reports in the report group. Use [ListReportsForReportGroup](https://docs.aws.amazon.com/codebuild/latest/APIReference/API_ListReportsForReportGroup.html) to get the reports in a report group. Use [DeleteReport](https://docs.aws.amazon.com/codebuild/latest/APIReference/API_DeleteReport.html) to delete the reports. If you call `DeleteReportGroup` for a report group that contains one or more reports, an exception is thrown. |

Response (`DeleteReportGroupOutput`):

(no members)

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception)

### `DeleteResourcePolicy`

- Deletes a resource policy that is identified by its resource ARN.
- HTTP: `POST /` with `X-Amz-Target: CodeBuild_20161006.DeleteResourcePolicy`
- CLI: `aws codebuild delete-resource-policy`
- boto3: `delete_resource_policy` (client `codebuild`)
- IAM actions: `codebuild:DeleteResourcePolicy`

Request (`DeleteResourcePolicyInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | length 1.. | The ARN of the resource that is associated with the resource policy. |

Response (`DeleteResourcePolicyOutput`):

(no members)

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception)

### `DeleteSourceCredentials`

- Deletes a set of GitHub, GitHub Enterprise, or Bitbucket source credentials.
- HTTP: `POST /` with `X-Amz-Target: CodeBuild_20161006.DeleteSourceCredentials`
- CLI: `aws codebuild delete-source-credentials`
- boto3: `delete_source_credentials` (client `codebuild`)
- IAM actions: `codebuild:DeleteSourceCredentials`

Request (`DeleteSourceCredentialsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 1.. | The Amazon Resource Name (ARN) of the token. |

Response (`DeleteSourceCredentialsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `arn` | string | length 1.. | The Amazon Resource Name (ARN) of the token. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteWebhook`

- For an existing CodeBuild build project that has its source code stored in a GitHub or Bitbucket repository, stops CodeBuild from rebuilding the source code every time a code change is pushed to the repository.
- HTTP: `POST /` with `X-Amz-Target: CodeBuild_20161006.DeleteWebhook`
- CLI: `aws codebuild delete-webhook`
- boto3: `delete_webhook` (client `codebuild`)
- IAM actions: `codebuild:DeleteWebhook`

Request (`DeleteWebhookInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `projectName` | string | yes | length 2..150; pattern `^[A-Za-z0-9][A-Za-z0-9\-_]{1,149}$` | The name of the CodeBuild project. |

Response (`DeleteWebhookOutput`):

(no members)

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OAuthProviderException`](shapes-1.md#oauthproviderexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeCodeCoverages`

- Retrieves one or more code coverage reports.
- HTTP: `POST /` with `X-Amz-Target: CodeBuild_20161006.DescribeCodeCoverages`
- CLI: `aws codebuild describe-code-coverages`
- boto3: `describe_code_coverages` (client `codebuild`)
- IAM actions: `codebuild:DescribeCodeCoverages`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `codeCoverages`, pageSize `maxResults`

Request (`DescribeCodeCoveragesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `reportArn` | string | yes | length 1.. | The ARN of the report for which test cases are returned. |
| `nextToken` | string | no |  | The `nextToken` value returned from a previous call to `DescribeCodeCoverages`. This specifies the next item to return. To return the beginning of the list, exclude this parameter. |
| `maxResults` | integer | no | range 1..100 | The maximum number of results to return. |
| `sortOrder` | [SortOrderType](shapes-1.md#sortordertype) | no |  | Specifies if the results are sorted in ascending or descending order. |
| `sortBy` | [ReportCodeCoverageSortByType](shapes-1.md#reportcodecoveragesortbytype) | no |  | Specifies how the results are sorted. Possible values are:<br>FILE_PATH<br>The results are sorted by file path.<br>LINE_COVERAGE_PERCENTAGE<br>The results are sorted by the percentage of lines that are covered. |
| `minLineCoveragePercentage` | double | no | range 0..100 | The minimum line coverage percentage to report. |
| `maxLineCoveragePercentage` | double | no | range 0..100 | The maximum line coverage percentage to report. |

Response (`DescribeCodeCoveragesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string |  | If there are more items to return, this contains a token that is passed to a subsequent call to `DescribeCodeCoverages` to retrieve the next set of items. |
| `codeCoverages` | list<[CodeCoverage](shapes-1.md#codecoverage)> |  | An array of `CodeCoverage` objects that contain the results. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception)

### `DescribeTestCases`

- Returns a list of details about test cases for a report.
- HTTP: `POST /` with `X-Amz-Target: CodeBuild_20161006.DescribeTestCases`
- CLI: `aws codebuild describe-test-cases`
- boto3: `describe_test_cases` (client `codebuild`)
- IAM actions: `codebuild:DescribeTestCases`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `testCases`, pageSize `maxResults`

Request (`DescribeTestCasesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `reportArn` | string | yes |  | The ARN of the report for which test cases are returned. |
| `nextToken` | string | no |  | During a previous call, the maximum number of items that can be returned is the value specified in `maxResults`. If there more items in the list, then a unique string called a nextToken is returned. To get the next batch of items in the list, call this operation again, adding the next token to the call. To get all of the items in the list, keep calling this operation with each subsequent next token that is returned, until no more next tokens are returned. |
| `maxResults` | integer | no | range 1..100 | The maximum number of paginated test cases returned per response. Use `nextToken` to iterate pages in the list of returned `TestCase` objects. The default value is 100. |
| `filter` | [TestCaseFilter](shapes-1.md#testcasefilter) | no |  | A `TestCaseFilter` object used to filter the returned reports. |

Response (`DescribeTestCasesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string |  | During a previous call, the maximum number of items that can be returned is the value specified in `maxResults`. If there more items in the list, then a unique string called a nextToken is returned. To get the next batch of items in the list, call this operation again, adding the next token to the call. To get all of the items in the list, keep calling this operation with each subsequent next token that is returned, until no more next tokens are returned. |
| `testCases` | list<[TestCase](shapes-1.md#testcase)> |  | The returned list of test cases. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetReportGroupTrend`

- Analyzes and accumulates test report values for the specified test reports.
- HTTP: `POST /` with `X-Amz-Target: CodeBuild_20161006.GetReportGroupTrend`
- CLI: `aws codebuild get-report-group-trend`
- boto3: `get_report_group_trend` (client `codebuild`)
- IAM actions: `codebuild:GetReportGroupTrend`

Request (`GetReportGroupTrendInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `reportGroupArn` | string | yes | length 1.. | The ARN of the report group that contains the reports to analyze. |
| `numOfReports` | integer | no | range 1..100 | The number of reports to analyze. This operation always retrieves the most recent reports.<br>If this parameter is omitted, the most recent 100 reports are analyzed. |
| `trendField` | [ReportGroupTrendFieldType](shapes-1.md#reportgrouptrendfieldtype) | yes |  | The test report value to accumulate. This must be one of the following values:<br>Test reports:<br>DURATION<br>Accumulate the test run times for the specified reports.<br>PASS_RATE<br>Accumulate the percentage of tests that passed for the specified test reports.<br>TOTAL<br>Accumulate the total number of tests for the specified test reports.<br>Code coverage reports:<br>BRANCH_COVERAGE<br>Accumulate the branch coverage percentages for the specified test reports.<br>BRANCHES_COVERED<br>Accumulate the branches covered values for the specified test reports.<br>BRANCHES_MISSED<br>Accumulate the branches missed values for the specified test reports.<br>LINE_COVERAGE<br>Accumulate the line coverage percentages for the specified test reports.<br>LINES_COVERED<br>Accumulate the lines covered values for the specified test reports.<br>LINES_MISSED<br>Accumulate the lines not covered values for the specified test reports. |

Response (`GetReportGroupTrendOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `stats` | [ReportGroupTrendStats](shapes-1.md#reportgrouptrendstats) |  | Contains the accumulated trend data. |
| `rawData` | list<[ReportWithRawData](shapes-1.md#reportwithrawdata)> |  | An array that contains the raw data for each report. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetResourcePolicy`

- Gets a resource policy that is identified by its resource ARN.
- HTTP: `POST /` with `X-Amz-Target: CodeBuild_20161006.GetResourcePolicy`
- CLI: `aws codebuild get-resource-policy`
- boto3: `get_resource_policy` (client `codebuild`)
- IAM actions: `codebuild:GetResourcePolicy`

Request (`GetResourcePolicyInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | length 1.. | The ARN of the resource that is associated with the resource policy. |

Response (`GetResourcePolicyOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `policy` | string | length 1.. | The resource policy for the resource identified by the input ARN parameter. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ImportSourceCredentials`

- Imports the source repository credentials for an CodeBuild project that has its source code stored in a GitHub, GitHub Enterprise, GitLab, GitLab Self Managed, or Bitbucket repository.
- HTTP: `POST /` with `X-Amz-Target: CodeBuild_20161006.ImportSourceCredentials`
- CLI: `aws codebuild import-source-credentials`
- boto3: `import_source_credentials` (client `codebuild`)
- IAM actions: `codebuild:ImportSourceCredentials`

Request (`ImportSourceCredentialsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `username` | string | no | length 1.. | The Bitbucket username when the `authType` is BASIC_AUTH. This parameter is not valid for other types of source providers or connections. |
| `token` | string | yes | length 1..; sensitive | For GitHub or GitHub Enterprise, this is the personal access token. For Bitbucket, this is either the access token or the app password. For the `authType` CODECONNECTIONS, this is the `connectionArn`. For the `authType` SECRETS_MANAGER, this is the `secretArn`. |
| `serverType` | [ServerType](shapes-1.md#servertype) | yes |  | The source provider used for this project. |
| `authType` | [AuthType](shapes-1.md#authtype) | yes |  | The type of authentication used to connect to a GitHub, GitHub Enterprise, GitLab, GitLab Self Managed, or Bitbucket repository. An OAUTH connection is not supported by the API and must be created using the CodeBuild console. |
| `shouldOverwrite` | boolean | no |  | Set to `false` to prevent overwriting the repository source credentials. Set to `true` to overwrite the repository source credentials. The default value is `true`. |

Response (`ImportSourceCredentialsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `arn` | string | length 1.. | The Amazon Resource Name (ARN) of the token. |

Errors: [`AccountLimitExceededException`](shapes-1.md#accountlimitexceededexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception)

### `InvalidateProjectCache`

- Resets the cache for a project.
- HTTP: `POST /` with `X-Amz-Target: CodeBuild_20161006.InvalidateProjectCache`
- CLI: `aws codebuild invalidate-project-cache`
- boto3: `invalidate_project_cache` (client `codebuild`)
- IAM actions: `codebuild:InvalidateProjectCache`

Request (`InvalidateProjectCacheInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `projectName` | string | yes | length 1.. | The name of the CodeBuild build project that the cache is reset for. |

Response (`InvalidateProjectCacheOutput`):

(no members)

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListBuildBatches`

- Retrieves the identifiers of your build batches in the current region.
- HTTP: `POST /` with `X-Amz-Target: CodeBuild_20161006.ListBuildBatches`
- CLI: `aws codebuild list-build-batches`
- boto3: `list_build_batches` (client `codebuild`)
- IAM actions: `codebuild:ListBuildBatches`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `ids`, pageSize `maxResults`

Request (`ListBuildBatchesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `filter` | [BuildBatchFilter](shapes-1.md#buildbatchfilter) | no |  | A `BuildBatchFilter` object that specifies the filters for the search. |
| `maxResults` | integer | no | range 1..100 | The maximum number of results to return. |
| `sortOrder` | [SortOrderType](shapes-1.md#sortordertype) | no |  | Specifies the sort order of the returned items. Valid values include:<br>- `ASCENDING`: List the batch build identifiers in ascending order by identifier.<br>- `DESCENDING`: List the batch build identifiers in descending order by identifier. |
| `nextToken` | string | no |  | The `nextToken` value returned from a previous call to `ListBuildBatches`. This specifies the next item to return. To return the beginning of the list, exclude this parameter. |

Response (`ListBuildBatchesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ids` | list<string> | length 0..100 | An array of strings that contains the batch build identifiers. |
| `nextToken` | string |  | If there are more items to return, this contains a token that is passed to a subsequent call to `ListBuildBatches` to retrieve the next set of items. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception)

### `ListBuildBatchesForProject`

- Retrieves the identifiers of the build batches for a specific project.
- HTTP: `POST /` with `X-Amz-Target: CodeBuild_20161006.ListBuildBatchesForProject`
- CLI: `aws codebuild list-build-batches-for-project`
- boto3: `list_build_batches_for_project` (client `codebuild`)
- IAM actions: `codebuild:ListBuildBatchesForProject`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `ids`, pageSize `maxResults`

Request (`ListBuildBatchesForProjectInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `projectName` | string | no | length 1.. | The name of the project. |
| `filter` | [BuildBatchFilter](shapes-1.md#buildbatchfilter) | no |  | A `BuildBatchFilter` object that specifies the filters for the search. |
| `maxResults` | integer | no | range 1..100 | The maximum number of results to return. |
| `sortOrder` | [SortOrderType](shapes-1.md#sortordertype) | no |  | Specifies the sort order of the returned items. Valid values include:<br>- `ASCENDING`: List the batch build identifiers in ascending order by identifier.<br>- `DESCENDING`: List the batch build identifiers in descending order by identifier. |
| `nextToken` | string | no |  | The `nextToken` value returned from a previous call to `ListBuildBatchesForProject`. This specifies the next item to return. To return the beginning of the list, exclude this parameter. |

Response (`ListBuildBatchesForProjectOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ids` | list<string> | length 0..100 | An array of strings that contains the batch build identifiers. |
| `nextToken` | string |  | If there are more items to return, this contains a token that is passed to a subsequent call to `ListBuildBatchesForProject` to retrieve the next set of items. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListBuilds`

- Gets a list of build IDs, with each build ID representing a single build.
- HTTP: `POST /` with `X-Amz-Target: CodeBuild_20161006.ListBuilds`
- CLI: `aws codebuild list-builds`
- boto3: `list_builds` (client `codebuild`)
- IAM actions: `codebuild:ListBuilds`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `ids`

Request (`ListBuildsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sortOrder` | [SortOrderType](shapes-1.md#sortordertype) | no |  | The order to list build IDs. Valid values include:<br>- `ASCENDING`: List the build IDs in ascending order by build ID.<br>- `DESCENDING`: List the build IDs in descending order by build ID. |
| `nextToken` | string | no |  | During a previous call, if there are more than 100 items in the list, only the first 100 items are returned, along with a unique string called a nextToken. To get the next batch of items in the list, call this operation again, adding the next token to the call. To get all of the items in the list, keep calling this operation with each subsequent next token that is returned, until no more next tokens are returned. |

Response (`ListBuildsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ids` | list<string> | length 1..100 | A list of build IDs, with each build ID representing a single build. |
| `nextToken` | string |  | If there are more than 100 items in the list, only the first 100 items are returned, along with a unique string called a nextToken. To get the next batch of items in the list, call this operation again, adding the next token to the call. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception)

### `ListBuildsForProject`

- Gets a list of build identifiers for the specified build project, with each build identifier representing a single build.
- HTTP: `POST /` with `X-Amz-Target: CodeBuild_20161006.ListBuildsForProject`
- CLI: `aws codebuild list-builds-for-project`
- boto3: `list_builds_for_project` (client `codebuild`)
- IAM actions: `codebuild:ListBuildsForProject`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `ids`

Request (`ListBuildsForProjectInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `projectName` | string | yes | length 1.. | The name of the CodeBuild project. |
| `sortOrder` | [SortOrderType](shapes-1.md#sortordertype) | no |  | The order to sort the results in. The results are sorted by build number, not the build identifier. If this is not specified, the results are sorted in descending order.<br>Valid values include:<br>- `ASCENDING`: List the build identifiers in ascending order, by build number.<br>- `DESCENDING`: List the build identifiers in descending order, by build number.<br>If the project has more than 100 builds, setting the sort order will result in an error. |
| `nextToken` | string | no |  | During a previous call, if there are more than 100 items in the list, only the first 100 items are returned, along with a unique string called a nextToken. To get the next batch of items in the list, call this operation again, adding the next token to the call. To get all of the items in the list, keep calling this operation with each subsequent next token that is returned, until no more next tokens are returned. |

Response (`ListBuildsForProjectOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ids` | list<string> | length 1..100 | A list of build identifiers for the specified build project, with each build ID representing a single build. |
| `nextToken` | string |  | If there are more than 100 items in the list, only the first 100 items are returned, along with a unique string called a nextToken. To get the next batch of items in the list, call this operation again, adding the next token to the call. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListCommandExecutionsForSandbox`

- Gets a list of command executions for a sandbox.
- HTTP: `POST /` with `X-Amz-Target: CodeBuild_20161006.ListCommandExecutionsForSandbox`
- CLI: `aws codebuild list-command-executions-for-sandbox`
- boto3: `list_command_executions_for_sandbox` (client `codebuild`)
- IAM actions: `codebuild:ListCommandExecutionsForSandbox`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `commandExecutions`, pageSize `maxResults`

Request (`ListCommandExecutionsForSandboxInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sandboxId` | string | yes | length 1.. | A `sandboxId` or `sandboxArn`. |
| `maxResults` | integer | no | range 1..100 | The maximum number of sandbox records to be retrieved. |
| `sortOrder` | [SortOrderType](shapes-1.md#sortordertype) | no |  | The order in which sandbox records should be retrieved. |
| `nextToken` | string | no | sensitive | The next token, if any, to get paginated results. You will get this value from previous execution of list sandboxes. |

Response (`ListCommandExecutionsForSandboxOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `commandExecutions` | list<[CommandExecution](shapes-1.md#commandexecution)> |  | Information about the requested command executions. |
| `nextToken` | string |  | Information about the next token to get paginated results. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListCuratedEnvironmentImages`

- Gets information about Docker images that are managed by CodeBuild.
- HTTP: `POST /` with `X-Amz-Target: CodeBuild_20161006.ListCuratedEnvironmentImages`
- CLI: `aws codebuild list-curated-environment-images`
- boto3: `list_curated_environment_images` (client `codebuild`)
- IAM actions: `codebuild:ListCuratedEnvironmentImages`

Request (`ListCuratedEnvironmentImagesInput`):

(no members)

Response (`ListCuratedEnvironmentImagesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `platforms` | list<[EnvironmentPlatform](shapes-1.md#environmentplatform)> |  | Information about supported platforms for Docker images that are managed by CodeBuild. |

### `ListFleets`

- Gets a list of compute fleet names with each compute fleet name representing a single compute fleet.
- HTTP: `POST /` with `X-Amz-Target: CodeBuild_20161006.ListFleets`
- CLI: `aws codebuild list-fleets`
- boto3: `list_fleets` (client `codebuild`)
- IAM actions: `codebuild:ListFleets`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListFleetsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no | sensitive | During a previous call, if there are more than 100 items in the list, only the first 100 items are returned, along with a unique string called a nextToken. To get the next batch of items in the list, call this operation again, adding the next token to the call. To get all of the items in the list, keep calling this operation with each subsequent next token that is returned, until no more next tokens are returned. |
| `maxResults` | integer | no | range 1..100 | The maximum number of paginated compute fleets returned per response. Use `nextToken` to iterate pages in the list of returned compute fleets. |
| `sortOrder` | [SortOrderType](shapes-1.md#sortordertype) | no |  | The order in which to list compute fleets. Valid values include:<br>- `ASCENDING`: List in ascending order.<br>- `DESCENDING`: List in descending order.<br>Use `sortBy` to specify the criterion to be used to list compute fleet names. |
| `sortBy` | [FleetSortByType](shapes-1.md#fleetsortbytype) | no |  | The criterion to be used to list compute fleet names. Valid values include:<br>- `CREATED_TIME`: List based on when each compute fleet was created.<br>- `LAST_MODIFIED_TIME`: List based on when information about each compute fleet was last changed.<br>- `NAME`: List based on each compute fleet's name.<br>Use `sortOrder` to specify in what order to list the compute fleet names based on the preceding criteria. |

Response (`ListFleetsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string |  | If there are more than 100 items in the list, only the first 100 items are returned, along with a unique string called a nextToken. To get the next batch of items in the list, call this operation again, adding the next token to the call. |
| `fleets` | list<string> | length 1..100 | The list of compute fleet names. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception)

### `ListProjects`

- Gets a list of build project names, with each build project name representing a single build project.
- HTTP: `POST /` with `X-Amz-Target: CodeBuild_20161006.ListProjects`
- CLI: `aws codebuild list-projects`
- boto3: `list_projects` (client `codebuild`)
- IAM actions: `codebuild:ListProjects`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `projects`

Request (`ListProjectsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sortBy` | [ProjectSortByType](shapes-1.md#projectsortbytype) | no |  | The criterion to be used to list build project names. Valid values include:<br>- `CREATED_TIME`: List based on when each build project was created.<br>- `LAST_MODIFIED_TIME`: List based on when information about each build project was last changed.<br>- `NAME`: List based on each build project's name.<br>Use `sortOrder` to specify in what order to list the build project names based on the preceding criteria. |
| `sortOrder` | [SortOrderType](shapes-1.md#sortordertype) | no |  | The order in which to list build projects. Valid values include:<br>- `ASCENDING`: List in ascending order.<br>- `DESCENDING`: List in descending order.<br>Use `sortBy` to specify the criterion to be used to list build project names. |
| `nextToken` | string | no | length 1.. | During a previous call, if there are more than 100 items in the list, only the first 100 items are returned, along with a unique string called a nextToken. To get the next batch of items in the list, call this operation again, adding the next token to the call. To get all of the items in the list, keep calling this operation with each subsequent next token that is returned, until no more next tokens are returned. |

Response (`ListProjectsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string |  | If there are more than 100 items in the list, only the first 100 items are returned, along with a unique string called a nextToken. To get the next batch of items in the list, call this operation again, adding the next token to the call. |
| `projects` | list<string> | length 1..100 | The list of build project names, with each build project name representing a single build project. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception)

### `ListReportGroups`

- Gets a list ARNs for the report groups in the current Amazon Web Services account.
- HTTP: `POST /` with `X-Amz-Target: CodeBuild_20161006.ListReportGroups`
- CLI: `aws codebuild list-report-groups`
- boto3: `list_report_groups` (client `codebuild`)
- IAM actions: `codebuild:ListReportGroups`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `reportGroups`, pageSize `maxResults`

Request (`ListReportGroupsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sortOrder` | [SortOrderType](shapes-1.md#sortordertype) | no |  | Used to specify the order to sort the list of returned report groups. Valid values are `ASCENDING` and `DESCENDING`. |
| `sortBy` | [ReportGroupSortByType](shapes-1.md#reportgroupsortbytype) | no |  | The criterion to be used to list build report groups. Valid values include:<br>- `CREATED_TIME`: List based on when each report group was created.<br>- `LAST_MODIFIED_TIME`: List based on when each report group was last changed.<br>- `NAME`: List based on each report group's name. |
| `nextToken` | string | no |  | During a previous call, the maximum number of items that can be returned is the value specified in `maxResults`. If there more items in the list, then a unique string called a nextToken is returned. To get the next batch of items in the list, call this operation again, adding the next token to the call. To get all of the items in the list, keep calling this operation with each subsequent next token that is returned, until no more next tokens are returned. |
| `maxResults` | integer | no | range 1..100 | The maximum number of paginated report groups returned per response. Use `nextToken` to iterate pages in the list of returned `ReportGroup` objects. The default value is 100. |

Response (`ListReportGroupsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string |  | During a previous call, the maximum number of items that can be returned is the value specified in `maxResults`. If there more items in the list, then a unique string called a nextToken is returned. To get the next batch of items in the list, call this operation again, adding the next token to the call. To get all of the items in the list, keep calling this operation with each subsequent next token that is returned, until no more next tokens are returned. |
| `reportGroups` | list<string> | length 1..100 | The list of ARNs for the report groups in the current Amazon Web Services account. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception)

### `ListReports`

- Returns a list of ARNs for the reports in the current Amazon Web Services account.
- HTTP: `POST /` with `X-Amz-Target: CodeBuild_20161006.ListReports`
- CLI: `aws codebuild list-reports`
- boto3: `list_reports` (client `codebuild`)
- IAM actions: `codebuild:ListReports`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `reports`, pageSize `maxResults`

Request (`ListReportsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sortOrder` | [SortOrderType](shapes-1.md#sortordertype) | no |  | Specifies the sort order for the list of returned reports. Valid values are:<br>- `ASCENDING`: return reports in chronological order based on their creation date.<br>- `DESCENDING`: return reports in the reverse chronological order based on their creation date. |
| `nextToken` | string | no |  | During a previous call, the maximum number of items that can be returned is the value specified in `maxResults`. If there more items in the list, then a unique string called a nextToken is returned. To get the next batch of items in the list, call this operation again, adding the next token to the call. To get all of the items in the list, keep calling this operation with each subsequent next token that is returned, until no more next tokens are returned. |
| `maxResults` | integer | no | range 1..100 | The maximum number of paginated reports returned per response. Use `nextToken` to iterate pages in the list of returned `Report` objects. The default value is 100. |
| `filter` | [ReportFilter](shapes-1.md#reportfilter) | no |  | A `ReportFilter` object used to filter the returned reports. |

Response (`ListReportsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string |  | During a previous call, the maximum number of items that can be returned is the value specified in `maxResults`. If there more items in the list, then a unique string called a nextToken is returned. To get the next batch of items in the list, call this operation again, adding the next token to the call. To get all of the items in the list, keep calling this operation with each subsequent next token that is returned, until no more next tokens are returned. |
| `reports` | list<string> | length 1..100 | The list of returned ARNs for the reports in the current Amazon Web Services account. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception)

### `ListReportsForReportGroup`

- Returns a list of ARNs for the reports that belong to a `ReportGroup`.
- HTTP: `POST /` with `X-Amz-Target: CodeBuild_20161006.ListReportsForReportGroup`
- CLI: `aws codebuild list-reports-for-report-group`
- boto3: `list_reports_for_report_group` (client `codebuild`)
- IAM actions: `codebuild:ListReportsForReportGroup`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `reports`, pageSize `maxResults`

Request (`ListReportsForReportGroupInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `reportGroupArn` | string | yes |  | The ARN of the report group for which you want to return report ARNs. |
| `nextToken` | string | no |  | During a previous call, the maximum number of items that can be returned is the value specified in `maxResults`. If there more items in the list, then a unique string called a nextToken is returned. To get the next batch of items in the list, call this operation again, adding the next token to the call. To get all of the items in the list, keep calling this operation with each subsequent next token that is returned, until no more next tokens are returned. |
| `sortOrder` | [SortOrderType](shapes-1.md#sortordertype) | no |  | Use to specify whether the results are returned in ascending or descending order. |
| `maxResults` | integer | no | range 1..100 | The maximum number of paginated reports in this report group returned per response. Use `nextToken` to iterate pages in the list of returned `Report` objects. The default value is 100. |
| `filter` | [ReportFilter](shapes-1.md#reportfilter) | no |  | A `ReportFilter` object used to filter the returned reports. |

Response (`ListReportsForReportGroupOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string |  | During a previous call, the maximum number of items that can be returned is the value specified in `maxResults`. If there more items in the list, then a unique string called a nextToken is returned. To get the next batch of items in the list, call this operation again, adding the next token to the call. To get all of the items in the list, keep calling this operation with each subsequent next token that is returned, until no more next tokens are returned. |
| `reports` | list<string> | length 1..100 | The list of report ARNs. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListSandboxes`

- Gets a list of sandboxes.
- HTTP: `POST /` with `X-Amz-Target: CodeBuild_20161006.ListSandboxes`
- CLI: `aws codebuild list-sandboxes`
- boto3: `list_sandboxes` (client `codebuild`)
- IAM actions: `codebuild:ListSandboxes`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `ids`, pageSize `maxResults`

Request (`ListSandboxesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxResults` | integer | no | range 1..100 | The maximum number of sandbox records to be retrieved. |
| `sortOrder` | [SortOrderType](shapes-1.md#sortordertype) | no |  | The order in which sandbox records should be retrieved. |
| `nextToken` | string | no |  | The next token, if any, to get paginated results. You will get this value from previous execution of list sandboxes. |

Response (`ListSandboxesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ids` | list<string> |  | Information about the requested sandbox IDs. |
| `nextToken` | string |  | Information about the next token to get paginated results. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception)

### `ListSandboxesForProject`

- Gets a list of sandboxes for a given project.
- HTTP: `POST /` with `X-Amz-Target: CodeBuild_20161006.ListSandboxesForProject`
- CLI: `aws codebuild list-sandboxes-for-project`
- boto3: `list_sandboxes_for_project` (client `codebuild`)
- IAM actions: `codebuild:ListSandboxesForProject`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `ids`, pageSize `maxResults`

Request (`ListSandboxesForProjectInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `projectName` | string | yes | length 1.. | The CodeBuild project name. |
| `maxResults` | integer | no | range 1..100 | The maximum number of sandbox records to be retrieved. |
| `sortOrder` | [SortOrderType](shapes-1.md#sortordertype) | no |  | The order in which sandbox records should be retrieved. |
| `nextToken` | string | no | sensitive | The next token, if any, to get paginated results. You will get this value from previous execution of list sandboxes. |

Response (`ListSandboxesForProjectOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ids` | list<string> |  | Information about the requested sandbox IDs. |
| `nextToken` | string |  | Information about the next token to get paginated results. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListSharedProjects`

- Gets a list of projects that are shared with other Amazon Web Services accounts or users.
- HTTP: `POST /` with `X-Amz-Target: CodeBuild_20161006.ListSharedProjects`
- CLI: `aws codebuild list-shared-projects`
- boto3: `list_shared_projects` (client `codebuild`)
- IAM actions: `codebuild:ListSharedProjects`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `projects`, pageSize `maxResults`

Request (`ListSharedProjectsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sortBy` | [SharedResourceSortByType](shapes-1.md#sharedresourcesortbytype) | no |  | The criterion to be used to list build projects shared with the current Amazon Web Services account or user. Valid values include:<br>- `ARN`: List based on the ARN.<br>- `MODIFIED_TIME`: List based on when information about the shared project was last changed. |
| `sortOrder` | [SortOrderType](shapes-1.md#sortordertype) | no |  | The order in which to list shared build projects. Valid values include:<br>- `ASCENDING`: List in ascending order.<br>- `DESCENDING`: List in descending order. |
| `maxResults` | integer | no | range 1..100 | The maximum number of paginated shared build projects returned per response. Use `nextToken` to iterate pages in the list of returned `Project` objects. The default value is 100. |
| `nextToken` | string | no | length 1.. | During a previous call, the maximum number of items that can be returned is the value specified in `maxResults`. If there more items in the list, then a unique string called a nextToken is returned. To get the next batch of items in the list, call this operation again, adding the next token to the call. To get all of the items in the list, keep calling this operation with each subsequent next token that is returned, until no more next tokens are returned. |

Response (`ListSharedProjectsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string |  | During a previous call, the maximum number of items that can be returned is the value specified in `maxResults`. If there more items in the list, then a unique string called a nextToken is returned. To get the next batch of items in the list, call this operation again, adding the next token to the call. To get all of the items in the list, keep calling this operation with each subsequent next token that is returned, until no more next tokens are returned. |
| `projects` | list<string> | length 1..100 | The list of ARNs for the build projects shared with the current Amazon Web Services account or user. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception)

### `ListSharedReportGroups`

- Gets a list of report groups that are shared with other Amazon Web Services accounts or users.
- HTTP: `POST /` with `X-Amz-Target: CodeBuild_20161006.ListSharedReportGroups`
- CLI: `aws codebuild list-shared-report-groups`
- boto3: `list_shared_report_groups` (client `codebuild`)
- IAM actions: `codebuild:ListSharedReportGroups`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `reportGroups`, pageSize `maxResults`

Request (`ListSharedReportGroupsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sortOrder` | [SortOrderType](shapes-1.md#sortordertype) | no |  | The order in which to list shared report groups. Valid values include:<br>- `ASCENDING`: List in ascending order.<br>- `DESCENDING`: List in descending order. |
| `sortBy` | [SharedResourceSortByType](shapes-1.md#sharedresourcesortbytype) | no |  | The criterion to be used to list report groups shared with the current Amazon Web Services account or user. Valid values include:<br>- `ARN`: List based on the ARN.<br>- `MODIFIED_TIME`: List based on when information about the shared report group was last changed. |
| `nextToken` | string | no |  | During a previous call, the maximum number of items that can be returned is the value specified in `maxResults`. If there more items in the list, then a unique string called a nextToken is returned. To get the next batch of items in the list, call this operation again, adding the next token to the call. To get all of the items in the list, keep calling this operation with each subsequent next token that is returned, until no more next tokens are returned. |
| `maxResults` | integer | no | range 1..100 | The maximum number of paginated shared report groups per response. Use `nextToken` to iterate pages in the list of returned `ReportGroup` objects. The default value is 100. |

Response (`ListSharedReportGroupsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string |  | During a previous call, the maximum number of items that can be returned is the value specified in `maxResults`. If there more items in the list, then a unique string called a nextToken is returned. To get the next batch of items in the list, call this operation again, adding the next token to the call. To get all of the items in the list, keep calling this operation with each subsequent next token that is returned, until no more next tokens are returned. |
| `reportGroups` | list<string> | length 1..100 | The list of ARNs for the report groups shared with the current Amazon Web Services account or user. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception)

### `ListSourceCredentials`

- Returns a list of `SourceCredentialsInfo` objects.
- HTTP: `POST /` with `X-Amz-Target: CodeBuild_20161006.ListSourceCredentials`
- CLI: `aws codebuild list-source-credentials`
- boto3: `list_source_credentials` (client `codebuild`)
- IAM actions: `codebuild:ListSourceCredentials`

Request (`ListSourceCredentialsInput`):

(no members)

Response (`ListSourceCredentialsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `sourceCredentialsInfos` | list<[SourceCredentialsInfo](shapes-1.md#sourcecredentialsinfo)> |  | A list of `SourceCredentialsInfo` objects. Each `SourceCredentialsInfo` object includes the authentication type, token ARN, and type of source provider for one set of credentials. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception)

### `PutResourcePolicy`

- Stores a resource policy for the ARN of a `Project` or `ReportGroup` object.
- HTTP: `POST /` with `X-Amz-Target: CodeBuild_20161006.PutResourcePolicy`
- CLI: `aws codebuild put-resource-policy`
- boto3: `put_resource_policy` (client `codebuild`)
- IAM actions: `codebuild:PutResourcePolicy`

Request (`PutResourcePolicyInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policy` | string | yes | length 1.. | A JSON-formatted resource policy. For more information, see [Sharing a Project](https://docs.aws.amazon.com/codebuild/latest/userguide/project-sharing.html#project-sharing-share) and [Sharing a Report Group](https://docs.aws.amazon.com/codebuild/latest/userguide/report-groups-sharing.html#report-groups-sharing-share) in the CodeBuild User Guide. |
| `resourceArn` | string | yes | length 1.. | The ARN of the `Project` or `ReportGroup` resource you want to associate with a resource policy. |

Response (`PutResourcePolicyOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `resourceArn` | string | length 1.. | The ARN of the `Project` or `ReportGroup` resource that is associated with a resource policy. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `RetryBuild`

- Restarts a build.
- HTTP: `POST /` with `X-Amz-Target: CodeBuild_20161006.RetryBuild`
- CLI: `aws codebuild retry-build`
- boto3: `retry_build` (client `codebuild`)
- IAM actions: `codebuild:RetryBuild`

Request (`RetryBuildInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 1.. | Specifies the identifier of the build to restart. |
| `idempotencyToken` | string | no |  | A unique, case sensitive identifier you provide to ensure the idempotency of the `RetryBuild` request. The token is included in the `RetryBuild` request and is valid for five minutes. If you repeat the `RetryBuild` request with the same token, but change a parameter, CodeBuild returns a parameter mismatch error. |

Response (`RetryBuildOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `build` | [Build](shapes-1.md#build) |  |  |

Errors: [`AccountLimitExceededException`](shapes-1.md#accountlimitexceededexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `RetryBuildBatch`

- Restarts a failed batch build. Only batch builds that have failed can be retried.
- HTTP: `POST /` with `X-Amz-Target: CodeBuild_20161006.RetryBuildBatch`
- CLI: `aws codebuild retry-build-batch`
- boto3: `retry_build_batch` (client `codebuild`)
- IAM actions: `codebuild:RetryBuildBatch`

Request (`RetryBuildBatchInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 1.. | Specifies the identifier of the batch build to restart. |
| `idempotencyToken` | string | no |  | A unique, case sensitive identifier you provide to ensure the idempotency of the `RetryBuildBatch` request. The token is included in the `RetryBuildBatch` request and is valid for five minutes. If you repeat the `RetryBuildBatch` request with the same token, but change a parameter, CodeBuild returns a parameter mismatch error. |
| `retryType` | [RetryBuildBatchType](shapes-1.md#retrybuildbatchtype) | no |  | Specifies the type of retry to perform. |

Response (`RetryBuildBatchOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `buildBatch` | [BuildBatch](shapes-2.md#buildbatch) |  |  |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `StartBuild`

- Starts running a build with the settings defined in the project. These setting include: how to run a build, where to get the source code, which build environment to use, which build commands to run, and where to store the build output.<br>You can also start a build run by overriding some of the build settings in the project. The overrides only apply for that specific start build request. The settings in the project are unaltered.
- HTTP: `POST /` with `X-Amz-Target: CodeBuild_20161006.StartBuild`
- CLI: `aws codebuild start-build`
- boto3: `start_build` (client `codebuild`)
- IAM actions: `codebuild:StartBuild`, `iam:PassRole`

Request (`StartBuildInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `projectName` | string | yes | length 1.. | The name of the CodeBuild build project to start running a build. |
| `secondarySourcesOverride` | list<[ProjectSource](shapes-1.md#projectsource)> | no | length 0..12 | An array of `ProjectSource` objects. |
| `secondarySourcesVersionOverride` | list<[ProjectSourceVersion](shapes-1.md#projectsourceversion)> | no | length 0..12 | An array of `ProjectSourceVersion` objects that specify one or more versions of the project's secondary sources to be used for this build only. |
| `sourceVersion` | string | no |  | The version of the build input to be built, for this build only. If not specified, the latest version is used. If specified, the contents depends on the source provider:<br>CodeCommit<br>The commit ID, branch, or Git tag to use.<br>GitHub<br>The commit ID, pull request ID, branch name, or tag name that corresponds to the version of the source code you want to build. If a pull request ID is specified, it must use the format `pr/pull-request-ID` (for example `pr/25`). If a branch name is specified, the branch's HEAD commit ID is used. If not specified, the default branch's HEAD commit ID is used.<br>GitLab<br>The commit ID, branch, or Git tag to use.<br>Bitbucket<br>The commit ID, branch name, or tag name that corresponds to the version of the source code you want to build. If a branch name is specified, the branch's HEAD commit ID is used. If not specified, the default branch's HEAD commit ID is used.<br>Amazon S3<br>The version ID of the object that represents the build input ZIP file to use.<br>If `sourceVersion` is specified at the project level, then this `sourceVersion` (at the build level) takes precedence.<br>For more information, see [Source Version Sample with CodeBuild](https://docs.aws.amazon.com/codebuild/latest/userguide/sample-source-version.html) in the CodeBuild User Guide. |
| `artifactsOverride` | [ProjectArtifacts](shapes-1.md#projectartifacts) | no |  | Build output artifact settings that override, for this build only, the latest ones already defined in the build project. |
| `secondaryArtifactsOverride` | list<[ProjectArtifacts](shapes-1.md#projectartifacts)> | no | length 0..12 | An array of `ProjectArtifacts` objects. |
| `environmentVariablesOverride` | list<[EnvironmentVariable](shapes-1.md#environmentvariable)> | no |  | A set of environment variables that overrides, for this build only, the latest ones already defined in the build project. |
| `sourceTypeOverride` | [SourceType](shapes-1.md#sourcetype) | no |  | A source input type, for this build, that overrides the source input defined in the build project. |
| `sourceLocationOverride` | string | no |  | A location that overrides, for this build, the source location for the one defined in the build project. |
| `sourceAuthOverride` | [SourceAuth](shapes-1.md#sourceauth) | no |  | An authorization type for this build that overrides the one defined in the build project. This override applies only if the build project's source is BitBucket, GitHub, GitLab, or GitLab Self Managed. |
| `gitCloneDepthOverride` | integer | no | range 0.. | The user-defined depth of history, with a minimum value of 0, that overrides, for this build only, any previous depth of history defined in the build project. |
| `gitSubmodulesConfigOverride` | [GitSubmodulesConfig](shapes-1.md#gitsubmodulesconfig) | no |  | Information about the Git submodules configuration for this build of an CodeBuild build project. |
| `buildspecOverride` | string | no |  | A buildspec file declaration that overrides the latest one defined in the build project, for this build only. The buildspec defined on the project is not changed.<br>If this value is set, it can be either an inline buildspec definition, the path to an alternate buildspec file relative to the value of the built-in `CODEBUILD_SRC_DIR` environment variable, or the path to an S3 bucket. The bucket must be in the same Amazon Web Services Region as the build project. Specify the buildspec file using its ARN (for example, `arn:aws:s3:::my-codebuild-sample2/buildspec.yml`). If this value is not provided or is set to an empty string, the source code must contain a buildspec file in its root directory. For more information, see [Buildspec File Name and Storage Location](https://docs.aws.amazon.com/codebuild/latest/userguide/build-spec-ref.html#build-spec-ref-name-storage).<br>Note:<br>Since this property allows you to change the build commands that will run in the container, you should note that an IAM principal with the ability to call this API and set this parameter can override the default settings. Moreover, we encourage that you use a trustworthy buildspec location like a file in your source repository or a Amazon S3 bucket. Alternatively, you can restrict overrides to the buildspec by using a condition key: [Prevent unauthorized modifications to project buildspec](https://docs.aws.amazon.com/codebuild/latest/userguide/action-context-keys.html#action-context-keys-example-overridebuildspec.html). |
| `insecureSslOverride` | boolean | no |  | Enable this flag to override the insecure SSL setting that is specified in the build project. The insecure SSL setting determines whether to ignore SSL warnings while connecting to the project source code. This override applies only if the build's source is GitHub Enterprise. |
| `reportBuildStatusOverride` | boolean | no |  | Set to true to report to your source provider the status of a build's start and completion. If you use this option with a source provider other than GitHub, GitHub Enterprise, GitLab, GitLab Self Managed, or Bitbucket, an `invalidInputException` is thrown.<br>To be able to report the build status to the source provider, the user associated with the source provider must have write access to the repo. If the user does not have write access, the build status cannot be updated. For more information, see [Source provider access](https://docs.aws.amazon.com/codebuild/latest/userguide/access-tokens.html) in the CodeBuild User Guide.<br>Note:<br>The status of a build triggered by a webhook is always reported to your source provider. |
| `buildStatusConfigOverride` | [BuildStatusConfig](shapes-1.md#buildstatusconfig) | no |  | Contains information that defines how the build project reports the build status to the source provider. This option is only used when the source provider is `GITHUB`, `GITHUB_ENTERPRISE`, or `BITBUCKET`. |
| `environmentTypeOverride` | [EnvironmentType](shapes-1.md#environmenttype) | no |  | A container type for this build that overrides the one specified in the build project. |
| `imageOverride` | string | no | length 1.. | The name of an image for this build that overrides the one specified in the build project. |
| `computeTypeOverride` | [ComputeType](shapes-1.md#computetype) | no |  | The name of a compute type for this build that overrides the one specified in the build project. |
| `certificateOverride` | string | no |  | The name of a certificate for this build that overrides the one specified in the build project. |
| `cacheOverride` | [ProjectCache](shapes-1.md#projectcache) | no |  | A ProjectCache object specified for this build that overrides the one defined in the build project. |
| `serviceRoleOverride` | string | no | length 1.. | The name of a service role for this build that overrides the one specified in the build project. |
| `privilegedModeOverride` | boolean | no |  | Enable this flag to override privileged mode in the build project. |
| `timeoutInMinutesOverride` | integer | no | range 5..2160 | The number of build timeout minutes, from 5 to 2160 (36 hours), that overrides, for this build only, the latest setting already defined in the build project. |
| `queuedTimeoutInMinutesOverride` | integer | no | range 5..480 | The number of minutes a build is allowed to be queued before it times out. |
| `encryptionKeyOverride` | string | no | length 1.. | The Key Management Service customer master key (CMK) that overrides the one specified in the build project. The CMK key encrypts the build output artifacts.<br>Note:<br>You can use a cross-account KMS key to encrypt the build output artifacts if your service role has permission to that key.<br>You can specify either the Amazon Resource Name (ARN) of the CMK or, if available, the CMK's alias (using the format `alias/<alias-name>`). |
| `idempotencyToken` | string | no |  | A unique, case sensitive identifier you provide to ensure the idempotency of the StartBuild request. The token is included in the StartBuild request and is valid for 5 minutes. If you repeat the StartBuild request with the same token, but change a parameter, CodeBuild returns a parameter mismatch error. |
| `logsConfigOverride` | [LogsConfig](shapes-1.md#logsconfig) | no |  | Log settings for this build that override the log settings defined in the build project. |
| `registryCredentialOverride` | [RegistryCredential](shapes-1.md#registrycredential) | no |  | The credentials for access to a private registry. |
| `imagePullCredentialsTypeOverride` | [ImagePullCredentialsType](shapes-1.md#imagepullcredentialstype) | no |  | The type of credentials CodeBuild uses to pull images in your build. There are two valid values:<br>CODEBUILD<br>Specifies that CodeBuild uses its own credentials. This requires that you modify your ECR repository policy to trust CodeBuild's service principal.<br>SERVICE_ROLE<br>Specifies that CodeBuild uses your build project's service role.<br>When using a cross-account or private registry image, you must use `SERVICE_ROLE` credentials. When using an CodeBuild curated image, you must use `CODEBUILD` credentials. |
| `debugSessionEnabled` | boolean | no |  | Specifies if session debugging is enabled for this build. For more information, see [Viewing a running build in Session Manager](https://docs.aws.amazon.com/codebuild/latest/userguide/session-manager.html). |
| `fleetOverride` | [ProjectFleet](shapes-1.md#projectfleet) | no |  | A ProjectFleet object specified for this build that overrides the one defined in the build project. |
| `autoRetryLimitOverride` | integer | no |  | The maximum number of additional automatic retries after a failed build. For example, if the auto-retry limit is set to 2, CodeBuild will call the `RetryBuild` API to automatically retry your build for up to 2 additional times. |
| `hostKernelOverride` | [HostKernel](shapes-1.md#hostkernel) | no |  | The host operating system kernel for this build that overrides the one specified in the build project. |

Response (`StartBuildOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `build` | [Build](shapes-1.md#build) |  | Information about the build to be run. |

Errors: [`AccountLimitExceededException`](shapes-1.md#accountlimitexceededexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `StartBuildBatch`

- Starts a batch build for a project.
- HTTP: `POST /` with `X-Amz-Target: CodeBuild_20161006.StartBuildBatch`
- CLI: `aws codebuild start-build-batch`
- boto3: `start_build_batch` (client `codebuild`)
- IAM actions: `codebuild:StartBuildBatch`, `iam:PassRole`

Request (`StartBuildBatchInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `projectName` | string | yes | length 1.. | The name of the project. |
| `secondarySourcesOverride` | list<[ProjectSource](shapes-1.md#projectsource)> | no | length 0..12 | An array of `ProjectSource` objects that override the secondary sources defined in the batch build project. |
| `secondarySourcesVersionOverride` | list<[ProjectSourceVersion](shapes-1.md#projectsourceversion)> | no | length 0..12 | An array of `ProjectSourceVersion` objects that override the secondary source versions in the batch build project. |
| `sourceVersion` | string | no |  | The version of the batch build input to be built, for this build only. If not specified, the latest version is used. If specified, the contents depends on the source provider:<br>CodeCommit<br>The commit ID, branch, or Git tag to use.<br>GitHub<br>The commit ID, pull request ID, branch name, or tag name that corresponds to the version of the source code you want to build. If a pull request ID is specified, it must use the format `pr/pull-request-ID` (for example `pr/25`). If a branch name is specified, the branch's HEAD commit ID is used. If not specified, the default branch's HEAD commit ID is used.<br>Bitbucket<br>The commit ID, branch name, or tag name that corresponds to the version of the source code you want to build. If a branch name is specified, the branch's HEAD commit ID is used. If not specified, the default branch's HEAD commit ID is used.<br>Amazon S3<br>The version ID of the object that represents the build input ZIP file to use.<br>If `sourceVersion` is specified at the project level, then this `sourceVersion` (at the build level) takes precedence.<br>For more information, see [Source Version Sample with CodeBuild](https://docs.aws.amazon.com/codebuild/latest/userguide/sample-source-version.html) in the CodeBuild User Guide. |
| `artifactsOverride` | [ProjectArtifacts](shapes-1.md#projectartifacts) | no |  | An array of `ProjectArtifacts` objects that contains information about the build output artifact overrides for the build project. |
| `secondaryArtifactsOverride` | list<[ProjectArtifacts](shapes-1.md#projectartifacts)> | no | length 0..12 | An array of `ProjectArtifacts` objects that override the secondary artifacts defined in the batch build project. |
| `environmentVariablesOverride` | list<[EnvironmentVariable](shapes-1.md#environmentvariable)> | no |  | An array of `EnvironmentVariable` objects that override, or add to, the environment variables defined in the batch build project. |
| `sourceTypeOverride` | [SourceType](shapes-1.md#sourcetype) | no |  | The source input type that overrides the source input defined in the batch build project. |
| `sourceLocationOverride` | string | no |  | A location that overrides, for this batch build, the source location defined in the batch build project. |
| `sourceAuthOverride` | [SourceAuth](shapes-1.md#sourceauth) | no |  | A `SourceAuth` object that overrides the one defined in the batch build project. This override applies only if the build project's source is BitBucket or GitHub. |
| `gitCloneDepthOverride` | integer | no | range 0.. | The user-defined depth of history, with a minimum value of 0, that overrides, for this batch build only, any previous depth of history defined in the batch build project. |
| `gitSubmodulesConfigOverride` | [GitSubmodulesConfig](shapes-1.md#gitsubmodulesconfig) | no |  | A `GitSubmodulesConfig` object that overrides the Git submodules configuration for this batch build. |
| `buildspecOverride` | string | no |  | A buildspec file declaration that overrides, for this build only, the latest one already defined in the build project.<br>If this value is set, it can be either an inline buildspec definition, the path to an alternate buildspec file relative to the value of the built-in `CODEBUILD_SRC_DIR` environment variable, or the path to an S3 bucket. The bucket must be in the same Amazon Web Services Region as the build project. Specify the buildspec file using its ARN (for example, `arn:aws:s3:::my-codebuild-sample2/buildspec.yml`). If this value is not provided or is set to an empty string, the source code must contain a buildspec file in its root directory. For more information, see [Buildspec File Name and Storage Location](https://docs.aws.amazon.com/codebuild/latest/userguide/build-spec-ref.html#build-spec-ref-name-storage). |
| `insecureSslOverride` | boolean | no |  | Enable this flag to override the insecure SSL setting that is specified in the batch build project. The insecure SSL setting determines whether to ignore SSL warnings while connecting to the project source code. This override applies only if the build's source is GitHub Enterprise. |
| `reportBuildBatchStatusOverride` | boolean | no |  | Set to `true` to report to your source provider the status of a batch build's start and completion. If you use this option with a source provider other than GitHub, GitHub Enterprise, or Bitbucket, an `invalidInputException` is thrown.<br>Note:<br>The status of a build triggered by a webhook is always reported to your source provider. |
| `environmentTypeOverride` | [EnvironmentType](shapes-1.md#environmenttype) | no |  | A container type for this batch build that overrides the one specified in the batch build project. |
| `imageOverride` | string | no | length 1.. | The name of an image for this batch build that overrides the one specified in the batch build project. |
| `computeTypeOverride` | [ComputeType](shapes-1.md#computetype) | no |  | The name of a compute type for this batch build that overrides the one specified in the batch build project. |
| `certificateOverride` | string | no |  | The name of a certificate for this batch build that overrides the one specified in the batch build project. |
| `cacheOverride` | [ProjectCache](shapes-1.md#projectcache) | no |  | A `ProjectCache` object that specifies cache overrides. |
| `serviceRoleOverride` | string | no | length 1.. | The name of a service role for this batch build that overrides the one specified in the batch build project. |
| `privilegedModeOverride` | boolean | no |  | Enable this flag to override privileged mode in the batch build project. |
| `buildTimeoutInMinutesOverride` | integer | no | range 5..2160 | Overrides the build timeout specified in the batch build project. |
| `queuedTimeoutInMinutesOverride` | integer | no | range 5..480 | The number of minutes a batch build is allowed to be queued before it times out. |
| `encryptionKeyOverride` | string | no | length 1.. | The Key Management Service customer master key (CMK) that overrides the one specified in the batch build project. The CMK key encrypts the build output artifacts.<br>Note:<br>You can use a cross-account KMS key to encrypt the build output artifacts if your service role has permission to that key.<br>You can specify either the Amazon Resource Name (ARN) of the CMK or, if available, the CMK's alias (using the format `alias/<alias-name>`). |
| `idempotencyToken` | string | no |  | A unique, case sensitive identifier you provide to ensure the idempotency of the `StartBuildBatch` request. The token is included in the `StartBuildBatch` request and is valid for five minutes. If you repeat the `StartBuildBatch` request with the same token, but change a parameter, CodeBuild returns a parameter mismatch error. |
| `logsConfigOverride` | [LogsConfig](shapes-1.md#logsconfig) | no |  | A `LogsConfig` object that override the log settings defined in the batch build project. |
| `registryCredentialOverride` | [RegistryCredential](shapes-1.md#registrycredential) | no |  | A `RegistryCredential` object that overrides credentials for access to a private registry. |
| `imagePullCredentialsTypeOverride` | [ImagePullCredentialsType](shapes-1.md#imagepullcredentialstype) | no |  | The type of credentials CodeBuild uses to pull images in your batch build. There are two valid values:<br>CODEBUILD<br>Specifies that CodeBuild uses its own credentials. This requires that you modify your ECR repository policy to trust CodeBuild's service principal.<br>SERVICE_ROLE<br>Specifies that CodeBuild uses your build project's service role.<br>When using a cross-account or private registry image, you must use `SERVICE_ROLE` credentials. When using an CodeBuild curated image, you must use `CODEBUILD` credentials. |
| `buildBatchConfigOverride` | [ProjectBuildBatchConfig](shapes-1.md#projectbuildbatchconfig) | no |  | A `BuildBatchConfigOverride` object that contains batch build configuration overrides. |
| `debugSessionEnabled` | boolean | no |  | Specifies if session debugging is enabled for this batch build. For more information, see [Viewing a running build in Session Manager](https://docs.aws.amazon.com/codebuild/latest/userguide/session-manager.html). Batch session debugging is not supported for matrix batch builds. |

Response (`StartBuildBatchOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `buildBatch` | [BuildBatch](shapes-2.md#buildbatch) |  | A `BuildBatch` object that contains information about the batch build. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `StartCommandExecution`

- Starts a command execution.
- HTTP: `POST /` with `X-Amz-Target: CodeBuild_20161006.StartCommandExecution`
- CLI: `aws codebuild start-command-execution`
- boto3: `start_command_execution` (client `codebuild`)
- IAM actions: `codebuild:StartCommandExecution`

Request (`StartCommandExecutionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sandboxId` | string | yes | length 1.. | A `sandboxId` or `sandboxArn`. |
| `command` | string | yes | length 1..; sensitive | The command that needs to be executed. |
| `type` | [CommandType](shapes-1.md#commandtype) | no |  | The command type. |

Response (`StartCommandExecutionOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `commandExecution` | [CommandExecution](shapes-1.md#commandexecution) |  | Information about the requested command executions. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `StartSandbox`

- Starts a sandbox.
- HTTP: `POST /` with `X-Amz-Target: CodeBuild_20161006.StartSandbox`
- CLI: `aws codebuild start-sandbox`
- boto3: `start_sandbox` (client `codebuild`)
- IAM actions: `codebuild:StartSandbox`

Request (`StartSandboxInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `projectName` | string | no | length 1.. | The CodeBuild project name. |
| `idempotencyToken` | string | no | sensitive | A unique client token. |

Response (`StartSandboxOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `sandbox` | [Sandbox](shapes-2.md#sandbox) |  | Information about the requested sandbox. |

Errors: [`AccountSuspendedException`](shapes-1.md#accountsuspendedexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `StartSandboxConnection`

- Starts a sandbox connection.
- HTTP: `POST /` with `X-Amz-Target: CodeBuild_20161006.StartSandboxConnection`
- CLI: `aws codebuild start-sandbox-connection`
- boto3: `start_sandbox_connection` (client `codebuild`)
- IAM actions: `codebuild:StartSandboxConnection`

Request (`StartSandboxConnectionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sandboxId` | string | yes | length 1.. | A `sandboxId` or `sandboxArn`. |

Response (`StartSandboxConnectionOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ssmSession` | [SSMSession](shapes-1.md#ssmsession) |  | Information about the Session Manager session. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `StopBuild`

- Attempts to stop running a build.
- HTTP: `POST /` with `X-Amz-Target: CodeBuild_20161006.StopBuild`
- CLI: `aws codebuild stop-build`
- boto3: `stop_build` (client `codebuild`)
- IAM actions: `codebuild:StopBuild`

Request (`StopBuildInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 1.. | The ID of the build. |

Response (`StopBuildOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `build` | [Build](shapes-1.md#build) |  | Information about the build. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `StopBuildBatch`

- Stops a running batch build.
- HTTP: `POST /` with `X-Amz-Target: CodeBuild_20161006.StopBuildBatch`
- CLI: `aws codebuild stop-build-batch`
- boto3: `stop_build_batch` (client `codebuild`)
- IAM actions: `codebuild:StopBuildBatch`

Request (`StopBuildBatchInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 1.. | The identifier of the batch build to stop. |

Response (`StopBuildBatchOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `buildBatch` | [BuildBatch](shapes-2.md#buildbatch) |  |  |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `StopSandbox`

- Stops a sandbox.
- HTTP: `POST /` with `X-Amz-Target: CodeBuild_20161006.StopSandbox`
- CLI: `aws codebuild stop-sandbox`
- boto3: `stop_sandbox` (client `codebuild`)
- IAM actions: `codebuild:StopSandbox`

Request (`StopSandboxInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 1.. | Information about the requested sandbox ID. |

Response (`StopSandboxOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `sandbox` | [Sandbox](shapes-2.md#sandbox) |  | Information about the requested sandbox. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UpdateFleet`

- Updates a compute fleet.
- HTTP: `POST /` with `X-Amz-Target: CodeBuild_20161006.UpdateFleet`
- CLI: `aws codebuild update-fleet`
- boto3: `update_fleet` (client `codebuild`)
- IAM actions: `codebuild:UpdateFleet`, `iam:PassRole`

Request (`UpdateFleetInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 1.. | The ARN of the compute fleet. |
| `baseCapacity` | integer | no |  | The initial number of machines allocated to the compute ﬂeet, which deﬁnes the number of builds that can run in parallel. |
| `environmentType` | [EnvironmentType](shapes-1.md#environmenttype) | no |  | The environment type of the compute fleet.<br>- The environment type `ARM_CONTAINER` is available only in regions US East (N. Virginia), US East (Ohio), US West (Oregon), EU (Ireland), Asia Pacific (Mumbai), Asia Pacific (Tokyo), Asia Pacific (Singapore), Asia Pacific (Sydney), EU (Frankfurt), and South America (São Paulo).<br>- The environment type `ARM_EC2` is available only in regions US East (N. Virginia), US East (Ohio), US West (Oregon), EU (Ireland), EU (Frankfurt), Asia Pacific (Tokyo), Asia Pacific (Singapore), Asia Pacific (Sydney), South America (São Paulo), and Asia Pacific (Mumbai).<br>- The environment type `LINUX_CONTAINER` is available only in regions US East (N. Virginia), US East (Ohio), US West (Oregon), EU (Ireland), EU (Frankfurt), Asia Pacific (Tokyo), Asia Pacific (Singapore), Asia Pacific (Sydney), South America (São Paulo), and Asia Pacific (Mumbai).<br>- The environment type `LINUX_EC2` is available only in regions US East (N. Virginia), US East (Ohio), US West (Oregon), EU (Ireland), EU (Frankfurt), Asia Pacific (Tokyo), Asia Pacific (Singapore), Asia Pacific (Sydney), South America (São Paulo), and Asia Pacific (Mumbai).<br>- The environment type `LINUX_GPU_CONTAINER` is available only in regions US East (N. Virginia), US East (Ohio), US West (Oregon), EU (Ireland), EU (Frankfurt), Asia Pacific (Tokyo), and Asia Pacific (Sydney).<br>- The environment type `MAC_ARM` is available for Medium fleets only in regions US East (N. Virginia), US East (Ohio), US West (Oregon), Asia Pacific (Sydney), and EU (Frankfurt)<br>- The environment type `MAC_ARM` is available for Large fleets only in regions US East (N. Virginia), US East (Ohio), US West (Oregon), and Asia Pacific (Sydney).<br>- The environment type `WINDOWS_EC2` is available only in regions US East (N. Virginia), US East (Ohio), US West (Oregon), EU (Ireland), EU (Frankfurt), Asia Pacific (Tokyo), Asia Pacific (Singapore), Asia Pacific (Sydney), South America (São Paulo), and Asia Pacific (Mumbai).<br>- The environment type `WINDOWS_SERVER_2019_CONTAINER` is available only in regions US East (N. Virginia), US East (Ohio), US West (Oregon), Asia Pacific (Sydney), Asia Pacific (Tokyo), Asia Pacific (Mumbai) and EU (Ireland).<br>- The environment type `WINDOWS_SERVER_2022_CONTAINER` is available only in regions US East (N. Virginia), US East (Ohio), US West (Oregon), EU (Ireland), EU (Frankfurt), Asia Pacific (Sydney), Asia Pacific (Singapore), Asia Pacific (Tokyo), South America (São Paulo) and Asia Pacific (Mumbai).<br>For more information, see [Build environment compute types](https://docs.aws.amazon.com/codebuild/latest/userguide/build-env-ref-compute-types.html) in the CodeBuild user guide. |
| `computeType` | [ComputeType](shapes-1.md#computetype) | no |  | Information about the compute resources the compute fleet uses. Available values include:<br>- `ATTRIBUTE_BASED_COMPUTE`: Specify the amount of vCPUs, memory, disk space, and the type of machine.<br>Note:<br>If you use `ATTRIBUTE_BASED_COMPUTE`, you must define your attributes by using `computeConfiguration`. CodeBuild will select the cheapest instance that satisfies your specified attributes. For more information, see [Reserved capacity environment types](https://docs.aws.amazon.com/codebuild/latest/userguide/build-env-ref-compute-types.html#environment-reserved-capacity.types) in the CodeBuild User Guide.<br>- `CUSTOM_INSTANCE_TYPE`: Specify the instance type for your compute fleet. For a list of supported instance types, see [Supported instance families](https://docs.aws.amazon.com/codebuild/latest/userguide/build-env-ref-compute-types.html#environment-reserved-capacity.instance-types) in the CodeBuild User Guide.<br>- `BUILD_GENERAL1_SMALL`: Use up to 4 GiB memory and 2 vCPUs for builds.<br>- `BUILD_GENERAL1_MEDIUM`: Use up to 8 GiB memory and 4 vCPUs for builds.<br>- `BUILD_GENERAL1_LARGE`: Use up to 16 GiB memory and 8 vCPUs for builds, depending on your environment type.<br>- `BUILD_GENERAL1_XLARGE`: Use up to 72 GiB memory and 36 vCPUs for builds, depending on your environment type.<br>- `BUILD_GENERAL1_2XLARGE`: Use up to 144 GiB memory, 72 vCPUs, and 824 GB of SSD storage for builds. This compute type supports Docker images up to 100 GB uncompressed.<br>- `BUILD_LAMBDA_1GB`: Use up to 1 GiB memory for builds. Only available for environment type `LINUX_LAMBDA_CONTAINER` and `ARM_LAMBDA_CONTAINER`.<br>- `BUILD_LAMBDA_2GB`: Use up to 2 GiB memory for builds. Only available for environment type `LINUX_LAMBDA_CONTAINER` and `ARM_LAMBDA_CONTAINER`.<br>- `BUILD_LAMBDA_4GB`: Use up to 4 GiB memory for builds. Only available for environment type `LINUX_LAMBDA_CONTAINER` and `ARM_LAMBDA_CONTAINER`.<br>- `BUILD_LAMBDA_8GB`: Use up to 8 GiB memory for builds. Only available for environment type `LINUX_LAMBDA_CONTAINER` and `ARM_LAMBDA_CONTAINER`.<br>- `BUILD_LAMBDA_10GB`: Use up to 10 GiB memory for builds. Only available for environment type `LINUX_LAMBDA_CONTAINER` and `ARM_LAMBDA_CONTAINER`.<br>If you use `BUILD_GENERAL1_SMALL`:<br>- For environment type `LINUX_CONTAINER`, you can use up to 4 GiB memory and 2 vCPUs for builds.<br>- For environment type `LINUX_GPU_CONTAINER`, you can use up to 16 GiB memory, 4 vCPUs, and 1 NVIDIA A10G Tensor Core GPU for builds.<br>- For environment type `ARM_CONTAINER`, you can use up to 4 GiB memory and 2 vCPUs on ARM-based processors for builds.<br>If you use `BUILD_GENERAL1_LARGE`:<br>- For environment type `LINUX_CONTAINER`, you can use up to 16 GiB memory and 8 vCPUs for builds.<br>- For environment type `LINUX_GPU_CONTAINER`, you can use up to 255 GiB memory, 32 vCPUs, and 4 NVIDIA Tesla V100 GPUs for builds.<br>- For environment type `ARM_CONTAINER`, you can use up to 16 GiB memory and 8 vCPUs on ARM-based processors for builds.<br>For more information, see [On-demand environment types](https://docs.aws.amazon.com/codebuild/latest/userguide/build-env-ref-compute-types.html#environment.types) in the CodeBuild User Guide. |
| `computeConfiguration` | [ComputeConfiguration](shapes-1.md#computeconfiguration) | no |  | The compute configuration of the compute fleet. This is only required if `computeType` is set to `ATTRIBUTE_BASED_COMPUTE` or `CUSTOM_INSTANCE_TYPE`. |
| `scalingConfiguration` | [ScalingConfigurationInput](shapes-1.md#scalingconfigurationinput) | no |  | The scaling configuration of the compute fleet. |
| `overflowBehavior` | [FleetOverflowBehavior](shapes-1.md#fleetoverflowbehavior) | no |  | The compute fleet overflow behavior.<br>- For overflow behavior `QUEUE`, your overflow builds need to wait on the existing fleet instance to become available.<br>- For overflow behavior `ON_DEMAND`, your overflow builds run on CodeBuild on-demand.<br>Note:<br>If you choose to set your overflow behavior to on-demand while creating a VPC-connected fleet, make sure that you add the required VPC permissions to your project service role. For more information, see [Example policy statement to allow CodeBuild access to Amazon Web Services services required to create a VPC network interface](https://docs.aws.amazon.com/codebuild/latest/userguide/auth-and-access-control-iam-identity-based-access-control.html#customer-managed-policies-example-create-vpc-network-interface). |
| `vpcConfig` | [VpcConfig](shapes-1.md#vpcconfig) | no |  |  |
| `proxyConfiguration` | [ProxyConfiguration](shapes-1.md#proxyconfiguration) | no |  | The proxy configuration of the compute fleet. |
| `imageId` | string | no | length 1.. | The Amazon Machine Image (AMI) of the compute fleet. |
| `fleetServiceRole` | string | no | length 1.. | The service role associated with the compute fleet. For more information, see [Allow a user to add a permission policy for a fleet service role](https://docs.aws.amazon.com/codebuild/latest/userguide/auth-and-access-control-iam-identity-based-access-control.html#customer-managed-policies-example-permission-policy-fleet-service-role.html) in the CodeBuild User Guide. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..50 | A list of tag key and value pairs associated with this compute fleet.<br>These tags are available for use by Amazon Web Services services that support CodeBuild build project tags. |

Response (`UpdateFleetOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `fleet` | [Fleet](shapes-2.md#fleet) |  | A `Fleet` object. |

Errors: [`AccountLimitExceededException`](shapes-1.md#accountlimitexceededexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UpdateProject`

- Changes the settings of a build project.
- HTTP: `POST /` with `X-Amz-Target: CodeBuild_20161006.UpdateProject`
- CLI: `aws codebuild update-project`
- boto3: `update_project` (client `codebuild`)
- IAM actions: `codebuild:UpdateProject`, `iam:PassRole`, `secretsmanager:DescribeSecret`

Request (`UpdateProjectInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1.. | The name of the build project.<br>Note:<br>You cannot change a build project's name. |
| `description` | string | no | length 0..255 | A new or replacement description of the build project. |
| `source` | [ProjectSource](shapes-1.md#projectsource) | no |  | Information to be changed about the build input source code for the build project. |
| `secondarySources` | list<[ProjectSource](shapes-1.md#projectsource)> | no | length 0..12 | An array of `ProjectSource` objects. |
| `sourceVersion` | string | no |  | A version of the build input to be built for this project. If not specified, the latest version is used. If specified, it must be one of:<br>- For CodeCommit: the commit ID, branch, or Git tag to use.<br>- For GitHub: the commit ID, pull request ID, branch name, or tag name that corresponds to the version of the source code you want to build. If a pull request ID is specified, it must use the format `pr/pull-request-ID` (for example `pr/25`). If a branch name is specified, the branch's HEAD commit ID is used. If not specified, the default branch's HEAD commit ID is used.<br>- For GitLab: the commit ID, branch, or Git tag to use.<br>- For Bitbucket: the commit ID, branch name, or tag name that corresponds to the version of the source code you want to build. If a branch name is specified, the branch's HEAD commit ID is used. If not specified, the default branch's HEAD commit ID is used.<br>- For Amazon S3: the version ID of the object that represents the build input ZIP file to use.<br>If `sourceVersion` is specified at the build level, then that version takes precedence over this `sourceVersion` (at the project level).<br>For more information, see [Source Version Sample with CodeBuild](https://docs.aws.amazon.com/codebuild/latest/userguide/sample-source-version.html) in the CodeBuild User Guide. |
| `secondarySourceVersions` | list<[ProjectSourceVersion](shapes-1.md#projectsourceversion)> | no | length 0..12 | An array of `ProjectSourceVersion` objects. If `secondarySourceVersions` is specified at the build level, then they take over these `secondarySourceVersions` (at the project level). |
| `artifacts` | [ProjectArtifacts](shapes-1.md#projectartifacts) | no |  | Information to be changed about the build output artifacts for the build project. |
| `secondaryArtifacts` | list<[ProjectArtifacts](shapes-1.md#projectartifacts)> | no | length 0..12 | An array of `ProjectArtifact` objects. |
| `cache` | [ProjectCache](shapes-1.md#projectcache) | no |  | Stores recently used information so that it can be quickly accessed at a later time. |
| `environment` | [ProjectEnvironment](shapes-1.md#projectenvironment) | no |  | Information to be changed about the build environment for the build project. |
| `serviceRole` | string | no | length 1.. | The replacement ARN of the IAM role that enables CodeBuild to interact with dependent Amazon Web Services services on behalf of the Amazon Web Services account. |
| `timeoutInMinutes` | integer | no | range 5..2160 | The replacement value in minutes, from 5 to 2160 (36 hours), for CodeBuild to wait before timing out any related build that did not get marked as completed. |
| `queuedTimeoutInMinutes` | integer | no | range 5..480 | The number of minutes a build is allowed to be queued before it times out. |
| `encryptionKey` | string | no | length 1.. | The Key Management Service customer master key (CMK) to be used for encrypting the build output artifacts.<br>Note:<br>You can use a cross-account KMS key to encrypt the build output artifacts if your service role has permission to that key.<br>You can specify either the Amazon Resource Name (ARN) of the CMK or, if available, the CMK's alias (using the format `alias/<alias-name>`). |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..50 | An updated list of tag key and value pairs associated with this build project.<br>These tags are available for use by Amazon Web Services services that support CodeBuild build project tags. |
| `vpcConfig` | [VpcConfig](shapes-1.md#vpcconfig) | no |  | VpcConfig enables CodeBuild to access resources in an Amazon VPC. |
| `badgeEnabled` | boolean | no |  | Set this to true to generate a publicly accessible URL for your project's build badge. |
| `logsConfig` | [LogsConfig](shapes-1.md#logsconfig) | no |  | Information about logs for the build project. A project can create logs in CloudWatch Logs, logs in an S3 bucket, or both. |
| `fileSystemLocations` | list<[ProjectFileSystemLocation](shapes-1.md#projectfilesystemlocation)> | no |  | An array of `ProjectFileSystemLocation` objects for a CodeBuild build project. A `ProjectFileSystemLocation` object specifies the `identifier`, `location`, `mountOptions`, `mountPoint`, and `type` of a file system created using Amazon Elastic File System. |
| `buildBatchConfig` | [ProjectBuildBatchConfig](shapes-1.md#projectbuildbatchconfig) | no |  |  |
| `concurrentBuildLimit` | integer | no |  | The maximum number of concurrent builds that are allowed for this project.<br>New builds are only started if the current number of builds is less than or equal to this limit. If the current build count meets this limit, new builds are throttled and are not run.<br>To remove this limit, set this value to -1. |
| `autoRetryLimit` | integer | no |  | The maximum number of additional automatic retries after a failed build. For example, if the auto-retry limit is set to 2, CodeBuild will call the `RetryBuild` API to automatically retry your build for up to 2 additional times. |

Response (`UpdateProjectOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `project` | [Project](shapes-2.md#project) |  | Information about the build project that was changed. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/codebuild/service/2016-10-06/codebuild-2016-10-06.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_codebuild.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/codebuild/2016-10-06/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/codebuild/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
