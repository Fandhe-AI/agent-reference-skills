---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/codebuild/service/2016-10-06/codebuild-2016-10-06.json
---

# AWS CodeBuild data types (codebuild) (part 1/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `codebuild`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/codebuild/service/2016-10-06/codebuild-2016-10-06.json#L3211-L3221 (shape `CommandType`, lines 3211-3221 of the model file, verbatim):

```json
    "com.amazonaws.codebuild#CommandType": {
      "type": "enum",
      "members": {
        "SHELL": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "SHELL"
          }
        }
      }
    },
```

## Options / Props

### AccountLimitExceededException

- Kind: structure (error, client)
- An Amazon Web Services service limit was exceeded for the calling Amazon Web Services account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### AccountSuspendedException

- Kind: structure (error, client)
- The CodeBuild access has been suspended for the calling Amazon Web Services account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ArtifactNamespace

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |
| `BUILD_ID` |  |

### ArtifactPackaging

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |
| `ZIP` |  |

### ArtifactsType

- Kind: enum

| Value | Description |
|---|---|
| `CODEPIPELINE` |  |
| `S3` |  |
| `NO_ARTIFACTS` |  |

### AuthType

- Kind: enum

| Value | Description |
|---|---|
| `OAUTH` |  |
| `BASIC_AUTH` |  |
| `PERSONAL_ACCESS_TOKEN` |  |
| `CODECONNECTIONS` |  |
| `SECRETS_MANAGER` |  |

### AutoRetryConfig

- Kind: structure
- Information about the auto-retry configuration for the build.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `autoRetryLimit` | integer | no |  | The maximum number of additional automatic retries after a failed build. For example, if the auto-retry limit is set to 2, CodeBuild will call the `RetryBuild` API to automatically retry your build for up to 2 additional times. |
| `autoRetryNumber` | integer | no |  | The number of times that the build has been retried. The initial build will have an auto-retry number of 0. |
| `nextAutoRetry` | string | no |  | The build ARN of the auto-retried build triggered by the current build. The next auto-retry will be `null` for builds that don't trigger an auto-retry. |
| `previousAutoRetry` | string | no |  | The build ARN of the build that triggered the current auto-retry build. The previous auto-retry will be `null` for the initial build. |

### BatchReportModeType

- Kind: enum

| Value | Description |
|---|---|
| `REPORT_INDIVIDUAL_BUILDS` |  |
| `REPORT_AGGREGATED_BATCH` |  |

### BatchRestrictions

- Kind: structure
- Specifies restrictions for the batch build.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maximumBuildsAllowed` | integer | no |  | Specifies the maximum number of builds allowed. |
| `computeTypesAllowed` | list<string> | no |  | An array of strings that specify the compute types that are allowed for the batch build. See [Build environment compute types](https://docs.aws.amazon.com/codebuild/latest/userguide/build-env-ref-compute-types.html) in the CodeBuild User Guide for these values. |
| `fleetsAllowed` | list<string> | no |  | An array of strings that specify the fleets that are allowed for the batch build. See [Run builds on reserved capacity fleets](https://docs.aws.amazon.com/codebuild/latest/userguide/fleets.html) in the CodeBuild User Guide for more information. |

### BucketOwnerAccess

- Kind: enum
- Specifies the bucket owner's access for objects that another account uploads to their Amazon S3 bucket. By default, only the account that uploads the objects to the bucket has access to these objects. This property allows you to give the bucket owner access to these objects.<br>Note:<br>To use this property, your CodeBuild service role must have the `s3:PutBucketAcl` permission. This permission allows CodeBuild to modify the access control list for the bucket.<br>This property can be one of the following values:<br>NONE<br>The bucket owner does not have access to the objects. This is the default.<br>READ_ONLY<br>The bucket owner has read-only access to the objects. The uploading account retains ownership of the objects.<br>FULL<br>The bucket owner has full access to the objects. Object ownership is determined by the following criteria:<br>- If the bucket is configured with the Bucket owner preferred setting, the bucket owner owns the objects. The uploading account will have object access as specified by the bucket's policy.<br>- Otherwise, the uploading account retains ownership of the objects.<br>For more information about Amazon S3 object ownership, see [Controlling ownership of uploaded objects using S3 Object Ownership](https://docs.aws.amazon.com/AmazonS3/latest/userguide/about-object-ownership.html) in the Amazon Simple Storage Service User Guide.

| Value | Description |
|---|---|
| `NONE` |  |
| `READ_ONLY` |  |
| `FULL` |  |

### Build

- Kind: structure
- Information about a build.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 1.. | The unique ID for the build. |
| `arn` | string | no | length 1.. | The Amazon Resource Name (ARN) of the build. |
| `buildNumber` | long | no |  | The number of the build. For each project, the `buildNumber` of its first build is `1`. The `buildNumber` of each subsequent build is incremented by `1`. If a build is deleted, the `buildNumber` of other builds does not change. |
| `startTime` | timestamp | no |  | When the build process started, expressed in Unix time format. |
| `endTime` | timestamp | no |  | When the build process ended, expressed in Unix time format. |
| `currentPhase` | string | no |  | The current build phase. |
| `buildStatus` | [StatusType](shapes-1.md#statustype) | no |  | The current status of the build. Valid values include:<br>- `FAILED`: The build failed.<br>- `FAULT`: The build faulted.<br>- `IN_PROGRESS`: The build is still in progress.<br>- `STOPPED`: The build stopped.<br>- `SUCCEEDED`: The build succeeded.<br>- `TIMED_OUT`: The build timed out. |
| `sourceVersion` | string | no | length 1.. | Any version identifier for the version of the source code to be built. If `sourceVersion` is specified at the project level, then this `sourceVersion` (at the build level) takes precedence.<br>For more information, see [Source Version Sample with CodeBuild](https://docs.aws.amazon.com/codebuild/latest/userguide/sample-source-version.html) in the CodeBuild User Guide. |
| `resolvedSourceVersion` | string | no | length 1.. | An identifier for the version of this build's source code.<br>- For CodeCommit, GitHub, GitHub Enterprise, and BitBucket, the commit ID.<br>- For CodePipeline, the source revision provided by CodePipeline.<br>- For Amazon S3, this does not apply. |
| `projectName` | string | no | length 1.. | The name of the CodeBuild project. |
| `phases` | list<[BuildPhase](shapes-1.md#buildphase)> | no |  | Information about all previous build phases that are complete and information about any current build phase that is not yet complete. |
| `source` | [ProjectSource](shapes-1.md#projectsource) | no |  | Information about the source code to be built. |
| `secondarySources` | list<[ProjectSource](shapes-1.md#projectsource)> | no | length 0..12 | An array of `ProjectSource` objects. |
| `secondarySourceVersions` | list<[ProjectSourceVersion](shapes-1.md#projectsourceversion)> | no | length 0..12 | An array of `ProjectSourceVersion` objects. Each `ProjectSourceVersion` must be one of:<br>- For CodeCommit: the commit ID, branch, or Git tag to use.<br>- For GitHub: the commit ID, pull request ID, branch name, or tag name that corresponds to the version of the source code you want to build. If a pull request ID is specified, it must use the format `pr/pull-request-ID` (for example, `pr/25`). If a branch name is specified, the branch's HEAD commit ID is used. If not specified, the default branch's HEAD commit ID is used.<br>- For Bitbucket: the commit ID, branch name, or tag name that corresponds to the version of the source code you want to build. If a branch name is specified, the branch's HEAD commit ID is used. If not specified, the default branch's HEAD commit ID is used.<br>- For Amazon S3: the version ID of the object that represents the build input ZIP file to use. |
| `artifacts` | [BuildArtifacts](shapes-1.md#buildartifacts) | no |  | Information about the output artifacts for the build. |
| `secondaryArtifacts` | list<[BuildArtifacts](shapes-1.md#buildartifacts)> | no | length 0..12 | An array of `ProjectArtifacts` objects. |
| `cache` | [ProjectCache](shapes-1.md#projectcache) | no |  | Information about the cache for the build. |
| `environment` | [ProjectEnvironment](shapes-1.md#projectenvironment) | no |  | Information about the build environment for this build. |
| `serviceRole` | string | no | length 1.. | The name of a service role used for this build. |
| `logs` | [LogsLocation](shapes-1.md#logslocation) | no |  | Information about the build's logs in CloudWatch Logs. |
| `timeoutInMinutes` | integer | no |  | How long, in minutes, from 5 to 2160 (36 hours), for CodeBuild to wait before timing out this build if it does not get marked as completed. |
| `queuedTimeoutInMinutes` | integer | no |  | The number of minutes a build is allowed to be queued before it times out. |
| `buildComplete` | boolean | no | model default `false` | Whether the build is complete. True if complete; otherwise, false. |
| `initiator` | string | no |  | The entity that started the build. Valid values include:<br>- If CodePipeline started the build, the pipeline's name (for example, `codepipeline/my-demo-pipeline`).<br>- If a user started the build, the user's name (for example, `MyUserName`).<br>- If the Jenkins plugin for CodeBuild started the build, the string `CodeBuild-Jenkins-Plugin`. |
| `vpcConfig` | [VpcConfig](shapes-1.md#vpcconfig) | no |  | If your CodeBuild project accesses resources in an Amazon VPC, you provide this parameter that identifies the VPC ID and the list of security group IDs and subnet IDs. The security groups and subnets must belong to the same VPC. You must provide at least one security group and one subnet ID. |
| `networkInterface` | [NetworkInterface](shapes-1.md#networkinterface) | no |  | Describes a network interface. |
| `encryptionKey` | string | no | length 1.. | The Key Management Service customer master key (CMK) to be used for encrypting the build output artifacts.<br>Note:<br>You can use a cross-account KMS key to encrypt the build output artifacts if your service role has permission to that key.<br>You can specify either the Amazon Resource Name (ARN) of the CMK or, if available, the CMK's alias (using the format `alias/<alias-name>`). |
| `exportedEnvironmentVariables` | list<[ExportedEnvironmentVariable](shapes-1.md#exportedenvironmentvariable)> | no |  | A list of exported environment variables for this build.<br>Exported environment variables are used in conjunction with CodePipeline to export environment variables from the current build stage to subsequent stages in the pipeline. For more information, see [Working with variables](https://docs.aws.amazon.com/codepipeline/latest/userguide/actions-variables.html) in the CodePipeline User Guide. |
| `reportArns` | list<string> | no |  | An array of the ARNs associated with this build's reports. |
| `fileSystemLocations` | list<[ProjectFileSystemLocation](shapes-1.md#projectfilesystemlocation)> | no |  | An array of `ProjectFileSystemLocation` objects for a CodeBuild build project. A `ProjectFileSystemLocation` object specifies the `identifier`, `location`, `mountOptions`, `mountPoint`, and `type` of a file system created using Amazon Elastic File System. |
| `debugSession` | [DebugSession](shapes-1.md#debugsession) | no |  | Contains information about the debug session for this build. |
| `buildBatchArn` | string | no |  | The ARN of the batch build that this build is a member of, if applicable. |
| `autoRetryConfig` | [AutoRetryConfig](shapes-1.md#autoretryconfig) | no |  | Information about the auto-retry configuration for the build. |

### BuildArtifacts

- Kind: structure
- Information about build output artifacts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `location` | string | no |  | Information about the location of the build artifacts. |
| `sha256sum` | string | no |  | The SHA-256 hash of the build artifact.<br>You can use this hash along with a checksum tool to confirm file integrity and authenticity.<br>Note:<br>This value is available only if the build project's `packaging` value is set to `ZIP`. |
| `md5sum` | string | no |  | The MD5 hash of the build artifact.<br>You can use this hash along with a checksum tool to confirm file integrity and authenticity.<br>Note:<br>This value is available only if the build project's `packaging` value is set to `ZIP`. |
| `overrideArtifactName` | boolean | no |  | If this flag is set, a name specified in the buildspec file overrides the artifact name. The name specified in a buildspec file is calculated at build time and uses the Shell Command Language. For example, you can append a date and time to your artifact name so that it is always unique. |
| `encryptionDisabled` | boolean | no |  | Information that tells you if encryption for build artifacts is disabled. |
| `artifactIdentifier` | string | no |  | An identifier for this artifact definition. |
| `bucketOwnerAccess` | [BucketOwnerAccess](shapes-1.md#bucketowneraccess) | no |  |  |

### BuildBatchFilter

- Kind: structure
- Specifies filters when retrieving batch builds.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [StatusType](shapes-1.md#statustype) | no |  | The status of the batch builds to retrieve. Only batch builds that have this status will be retrieved. |

### BuildBatchPhase

- Kind: structure
- Contains information about a stage for a batch build.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `phaseType` | [BuildBatchPhaseType](shapes-1.md#buildbatchphasetype) | no |  | The name of the batch build phase. Valid values include:<br>COMBINE_ARTIFACTS<br>Build output artifacts are being combined and uploaded to the output location.<br>DOWNLOAD_BATCHSPEC<br>The batch build specification is being downloaded.<br>FAILED<br>One or more of the builds failed.<br>IN_PROGRESS<br>The batch build is in progress.<br>STOPPED<br>The batch build was stopped.<br>SUBMITTED<br>The btach build has been submitted.<br>SUCCEEDED<br>The batch build succeeded. |
| `phaseStatus` | [StatusType](shapes-1.md#statustype) | no |  | The current status of the batch build phase. Valid values include:<br>FAILED<br>The build phase failed.<br>FAULT<br>The build phase faulted.<br>IN_PROGRESS<br>The build phase is still in progress.<br>STOPPED<br>The build phase stopped.<br>SUCCEEDED<br>The build phase succeeded.<br>TIMED_OUT<br>The build phase timed out. |
| `startTime` | timestamp | no |  | When the batch build phase started, expressed in Unix time format. |
| `endTime` | timestamp | no |  | When the batch build phase ended, expressed in Unix time format. |
| `durationInSeconds` | long | no |  | How long, in seconds, between the starting and ending times of the batch build's phase. |
| `contexts` | list<[PhaseContext](shapes-1.md#phasecontext)> | no |  | Additional information about the batch build phase. Especially to help troubleshoot a failed batch build. |

### BuildBatchPhaseType

- Kind: enum

| Value | Description |
|---|---|
| `SUBMITTED` |  |
| `DOWNLOAD_BATCHSPEC` |  |
| `IN_PROGRESS` |  |
| `COMBINE_ARTIFACTS` |  |
| `SUCCEEDED` |  |
| `FAILED` |  |
| `STOPPED` |  |

### BuildGroup

- Kind: structure
- Contains information about a batch build build group. Build groups are used to combine builds that can run in parallel, while still being able to set dependencies on other build groups.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identifier` | string | no |  | Contains the identifier of the build group. |
| `dependsOn` | list<string> | no |  | An array of strings that contain the identifiers of the build groups that this build group depends on. |
| `ignoreFailure` | boolean | no | model default `false` | Specifies if failures in this build group can be ignored. |
| `currentBuildSummary` | [BuildSummary](shapes-1.md#buildsummary) | no |  | A `BuildSummary` object that contains a summary of the current build group. |
| `priorBuildSummaryList` | list<[BuildSummary](shapes-1.md#buildsummary)> | no |  | An array of `BuildSummary` objects that contain summaries of previous build groups. |

### BuildNotDeleted

- Kind: structure
- Information about a build that could not be successfully deleted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 1.. | The ID of the build that could not be successfully deleted. |
| `statusCode` | string | no |  | Additional information about the build that could not be successfully deleted. |

### BuildPhase

- Kind: structure
- Information about a stage for a build.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `phaseType` | [BuildPhaseType](shapes-1.md#buildphasetype) | no |  | The name of the build phase. Valid values include:<br>BUILD<br>Core build activities typically occur in this build phase.<br>COMPLETED<br>The build has been completed.<br>DOWNLOAD_SOURCE<br>Source code is being downloaded in this build phase.<br>FINALIZING<br>The build process is completing in this build phase.<br>INSTALL<br>Installation activities typically occur in this build phase.<br>POST_BUILD<br>Post-build activities typically occur in this build phase.<br>PRE_BUILD<br>Pre-build activities typically occur in this build phase.<br>PROVISIONING<br>The build environment is being set up.<br>QUEUED<br>The build has been submitted and is queued behind other submitted builds.<br>SUBMITTED<br>The build has been submitted.<br>UPLOAD_ARTIFACTS<br>Build output artifacts are being uploaded to the output location. |
| `phaseStatus` | [StatusType](shapes-1.md#statustype) | no |  | The current status of the build phase. Valid values include:<br>FAILED<br>The build phase failed.<br>FAULT<br>The build phase faulted.<br>IN_PROGRESS<br>The build phase is still in progress.<br>STOPPED<br>The build phase stopped.<br>SUCCEEDED<br>The build phase succeeded.<br>TIMED_OUT<br>The build phase timed out. |
| `startTime` | timestamp | no |  | When the build phase started, expressed in Unix time format. |
| `endTime` | timestamp | no |  | When the build phase ended, expressed in Unix time format. |
| `durationInSeconds` | long | no |  | How long, in seconds, between the starting and ending times of the build's phase. |
| `contexts` | list<[PhaseContext](shapes-1.md#phasecontext)> | no |  | Additional information about a build phase, especially to help troubleshoot a failed build. |

### BuildPhaseType

- Kind: enum

| Value | Description |
|---|---|
| `SUBMITTED` |  |
| `QUEUED` |  |
| `PROVISIONING` |  |
| `DOWNLOAD_SOURCE` |  |
| `INSTALL` |  |
| `PRE_BUILD` |  |
| `BUILD` |  |
| `POST_BUILD` |  |
| `UPLOAD_ARTIFACTS` |  |
| `FINALIZING` |  |
| `COMPLETED` |  |

### BuildStatusConfig

- Kind: structure
- Contains information that defines how the CodeBuild build project reports the build status to the source provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `context` | string | no |  | Specifies the context of the build status CodeBuild sends to the source provider. The usage of this parameter depends on the source provider.<br>Bitbucket<br>This parameter is used for the `name` parameter in the Bitbucket commit status. For more information, see [build](https://developer.atlassian.com/bitbucket/api/2/reference/resource/repositories/%7Bworkspace%7D/%7Brepo_slug%7D/commit/%7Bnode%7D/statuses/build) in the Bitbucket API documentation.<br>GitHub/GitHub Enterprise Server<br>This parameter is used for the `context` parameter in the GitHub commit status. For more information, see [Create a commit status](https://developer.github.com/v3/repos/statuses/#create-a-commit-status) in the GitHub developer guide. |
| `targetUrl` | string | no |  | Specifies the target url of the build status CodeBuild sends to the source provider. The usage of this parameter depends on the source provider.<br>Bitbucket<br>This parameter is used for the `url` parameter in the Bitbucket commit status. For more information, see [build](https://developer.atlassian.com/bitbucket/api/2/reference/resource/repositories/%7Bworkspace%7D/%7Brepo_slug%7D/commit/%7Bnode%7D/statuses/build) in the Bitbucket API documentation.<br>GitHub/GitHub Enterprise Server<br>This parameter is used for the `target_url` parameter in the GitHub commit status. For more information, see [Create a commit status](https://developer.github.com/v3/repos/statuses/#create-a-commit-status) in the GitHub developer guide. |

### BuildSummary

- Kind: structure
- Contains summary information about a batch build group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no |  | The batch build ARN. |
| `requestedOn` | timestamp | no |  | When the build was started, expressed in Unix time format. |
| `buildStatus` | [StatusType](shapes-1.md#statustype) | no |  | The status of the build group.<br>FAILED<br>The build group failed.<br>FAULT<br>The build group faulted.<br>IN_PROGRESS<br>The build group is still in progress.<br>STOPPED<br>The build group stopped.<br>SUCCEEDED<br>The build group succeeded.<br>TIMED_OUT<br>The build group timed out. |
| `primaryArtifact` | [ResolvedArtifact](shapes-1.md#resolvedartifact) | no |  | A `ResolvedArtifact` object that represents the primary build artifacts for the build group. |
| `secondaryArtifacts` | list<[ResolvedArtifact](shapes-1.md#resolvedartifact)> | no |  | An array of `ResolvedArtifact` objects that represents the secondary build artifacts for the build group. |

### CacheMode

- Kind: enum

| Value | Description |
|---|---|
| `LOCAL_DOCKER_LAYER_CACHE` |  |
| `LOCAL_SOURCE_CACHE` |  |
| `LOCAL_CUSTOM_CACHE` |  |

### CacheType

- Kind: enum

| Value | Description |
|---|---|
| `NO_CACHE` |  |
| `S3` |  |
| `LOCAL` |  |

### CloudWatchLogsConfig

- Kind: structure
- Information about CloudWatch Logs for a build project.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [LogsConfigStatusType](shapes-1.md#logsconfigstatustype) | yes |  | The current status of the logs in CloudWatch Logs for a build project. Valid values are:<br>- `ENABLED`: CloudWatch Logs are enabled for this build project.<br>- `DISABLED`: CloudWatch Logs are not enabled for this build project. |
| `groupName` | string | no |  | The group name of the logs in CloudWatch Logs. For more information, see [Working with Log Groups and Log Streams](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/Working-with-log-groups-and-streams.html). |
| `streamName` | string | no |  | The prefix of the stream name of the CloudWatch Logs. For more information, see [Working with Log Groups and Log Streams](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/Working-with-log-groups-and-streams.html). |

### CodeCoverage

- Kind: structure
- Contains code coverage report information.<br>Line coverage measures how many statements your tests cover. A statement is a single instruction, not including comments, conditionals, etc.<br>Branch coverage determines if your tests cover every possible branch of a control structure, such as an `if` or `case` statement.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 1.. | The identifier of the code coverage report. |
| `reportARN` | string | no | length 1.. | The ARN of the report. |
| `filePath` | string | no | length 1.. | The path of the test report file. |
| `lineCoveragePercentage` | double | no | range 0..100 | The percentage of lines that are covered by your tests. |
| `linesCovered` | integer | no | range 0.. | The number of lines that are covered by your tests. |
| `linesMissed` | integer | no | range 0.. | The number of lines that are not covered by your tests. |
| `branchCoveragePercentage` | double | no | range 0..100 | The percentage of branches that are covered by your tests. |
| `branchesCovered` | integer | no | range 0.. | The number of conditional branches that are covered by your tests. |
| `branchesMissed` | integer | no | range 0.. | The number of conditional branches that are not covered by your tests. |
| `expired` | timestamp | no |  | The date and time that the tests were run. |

### CodeCoverageReportSummary

- Kind: structure
- Contains a summary of a code coverage report.<br>Line coverage measures how many statements your tests cover. A statement is a single instruction, not including comments, conditionals, etc.<br>Branch coverage determines if your tests cover every possible branch of a control structure, such as an `if` or `case` statement.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lineCoveragePercentage` | double | no | range 0..100 | The percentage of lines that are covered by your tests. |
| `linesCovered` | integer | no | range 0.. | The number of lines that are covered by your tests. |
| `linesMissed` | integer | no | range 0.. | The number of lines that are not covered by your tests. |
| `branchCoveragePercentage` | double | no | range 0..100 | The percentage of branches that are covered by your tests. |
| `branchesCovered` | integer | no | range 0.. | The number of conditional branches that are covered by your tests. |
| `branchesMissed` | integer | no | range 0.. | The number of conditional branches that are not covered by your tests. |

### CommandExecution

- Kind: structure
- Contains command execution information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 1.. | The ID of the command execution. |
| `sandboxId` | string | no | length 1.. | A `sandboxId`. |
| `submitTime` | timestamp | no |  | When the command execution process was initially submitted, expressed in Unix time format. |
| `startTime` | timestamp | no |  | When the command execution process started, expressed in Unix time format. |
| `endTime` | timestamp | no |  | When the command execution process ended, expressed in Unix time format. |
| `status` | string | no | length 1.. | The status of the command execution. |
| `command` | string | no | length 1..; sensitive | The command that needs to be executed. |
| `type` | [CommandType](shapes-1.md#commandtype) | no |  | The command type. |
| `exitCode` | string | no | length 1.. | The exit code to return upon completion. |
| `standardOutputContent` | string | no | length 1..; sensitive | The text written by the command to stdout. |
| `standardErrContent` | string | no | length 1..; sensitive | The text written by the command to stderr. |
| `logs` | [LogsLocation](shapes-1.md#logslocation) | no |  |  |
| `sandboxArn` | string | no | length 1.. | A `sandboxArn`. |

### CommandType

- Kind: enum

| Value | Description |
|---|---|
| `SHELL` |  |

### ComputeConfiguration

- Kind: structure
- Contains compute attributes. These attributes only need be specified when your project's or fleet's `computeType` is set to `ATTRIBUTE_BASED_COMPUTE` or `CUSTOM_INSTANCE_TYPE`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `vCpu` | long | no |  | The number of vCPUs of the instance type included in your fleet. |
| `memory` | long | no |  | The amount of memory of the instance type included in your fleet. |
| `disk` | long | no |  | The amount of disk space of the instance type included in your fleet. |
| `machineType` | [MachineType](shapes-1.md#machinetype) | no |  | The machine type of the instance type included in your fleet. |
| `instanceType` | string | no | length 1.. | The EC2 instance type to be launched in your fleet. |

### ComputeType

- Kind: enum

| Value | Description |
|---|---|
| `BUILD_GENERAL1_SMALL` |  |
| `BUILD_GENERAL1_MEDIUM` |  |
| `BUILD_GENERAL1_LARGE` |  |
| `BUILD_GENERAL1_XLARGE` |  |
| `BUILD_GENERAL1_2XLARGE` |  |
| `BUILD_LAMBDA_1GB` |  |
| `BUILD_LAMBDA_2GB` |  |
| `BUILD_LAMBDA_4GB` |  |
| `BUILD_LAMBDA_8GB` |  |
| `BUILD_LAMBDA_10GB` |  |
| `ATTRIBUTE_BASED_COMPUTE` |  |
| `CUSTOM_INSTANCE_TYPE` |  |
| `BUILD_MICROVM_BASE_512MB` |  |
| `BUILD_MICROVM_BASE_1GB` |  |
| `BUILD_MICROVM_BASE_2GB` |  |
| `BUILD_MICROVM_BASE_4GB` |  |
| `BUILD_MICROVM_BASE_8GB` |  |

### CredentialProviderType

- Kind: enum

| Value | Description |
|---|---|
| `SECRETS_MANAGER` |  |

### DebugSession

- Kind: structure
- Contains information about the debug session for a build. For more information, see [Viewing a running build in Session Manager](https://docs.aws.amazon.com/codebuild/latest/userguide/session-manager.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sessionEnabled` | boolean | no |  | Specifies if session debugging is enabled for this build. |
| `sessionTarget` | string | no | length 1.. | Contains the identifier of the Session Manager session used for the build. To work with the paused build, you open this session to examine, control, and resume the build. |

### DockerServer

- Kind: structure
- Contains docker server information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `computeType` | [ComputeType](shapes-1.md#computetype) | yes |  | Information about the compute resources the docker server uses. Available values include:<br>- `BUILD_GENERAL1_SMALL`: Use up to 4 GiB memory and 2 vCPUs for your docker server.<br>- `BUILD_GENERAL1_MEDIUM`: Use up to 8 GiB memory and 4 vCPUs for your docker server.<br>- `BUILD_GENERAL1_LARGE`: Use up to 16 GiB memory and 8 vCPUs for your docker server.<br>- `BUILD_GENERAL1_XLARGE`: Use up to 64 GiB memory and 32 vCPUs for your docker server.<br>- `BUILD_GENERAL1_2XLARGE`: Use up to 128 GiB memory and 64 vCPUs for your docker server. |
| `securityGroupIds` | list<string> | no | length 0..5 | A list of one or more security groups IDs.<br>Note:<br>Security groups configured for Docker servers should allow ingress network traffic from the VPC configured in the project. They should allow ingress on port 9876. |
| `status` | [DockerServerStatus](shapes-1.md#dockerserverstatus) | no |  | A DockerServerStatus object to use for this docker server.<br>Note:<br>Note that `status` is only an output and cannot be passed in as an input. |

### DockerServerStatus

- Kind: structure
- Contains information about the status of the docker server.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | string | no |  | The status of the docker server. |
| `message` | string | no |  | A message associated with the status of a docker server. |

### EnvironmentImage

- Kind: structure
- Information about a Docker image that is managed by CodeBuild.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The name of the Docker image. |
| `description` | string | no |  | The description of the Docker image. |
| `versions` | list<string> | no |  | A list of environment image versions. |

### EnvironmentLanguage

- Kind: structure
- A set of Docker images that are related by programming language and are managed by CodeBuild.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `language` | [LanguageType](shapes-1.md#languagetype) | no |  | The programming language for the Docker images. |
| `images` | list<[EnvironmentImage](shapes-1.md#environmentimage)> | no |  | The list of Docker images that are related by the specified programming language. |

### EnvironmentPlatform

- Kind: structure
- A set of Docker images that are related by platform and are managed by CodeBuild.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `platform` | [PlatformType](shapes-1.md#platformtype) | no |  | The platform's name. |
| `languages` | list<[EnvironmentLanguage](shapes-1.md#environmentlanguage)> | no |  | The list of programming languages that are available for the specified platform. |

### EnvironmentType

- Kind: enum

| Value | Description |
|---|---|
| `WINDOWS_CONTAINER` |  |
| `LINUX_CONTAINER` |  |
| `LINUX_GPU_CONTAINER` |  |
| `ARM_CONTAINER` |  |
| `WINDOWS_SERVER_2019_CONTAINER` |  |
| `WINDOWS_SERVER_2022_CONTAINER` |  |
| `LINUX_LAMBDA_CONTAINER` |  |
| `ARM_LAMBDA_CONTAINER` |  |
| `LINUX_EC2` |  |
| `ARM_EC2` |  |
| `WINDOWS_EC2` |  |
| `MAC_ARM` |  |
| `ARM_LAMBDA_MICROVM` |  |

### EnvironmentVariable

- Kind: structure
- Information about an environment variable for a build project or a build.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1.. | The name or key of the environment variable. |
| `value` | string | yes |  | The value of the environment variable.<br>Important:<br>We strongly discourage the use of `PLAINTEXT` environment variables to store sensitive values, especially Amazon Web Services secret key IDs. `PLAINTEXT` environment variables can be displayed in plain text using the CodeBuild console and the CLI. For sensitive values, we recommend you use an environment variable of type `PARAMETER_STORE` or `SECRETS_MANAGER`. |
| `type` | [EnvironmentVariableType](shapes-1.md#environmentvariabletype) | no |  | The type of environment variable. Valid values include:<br>- `PARAMETER_STORE`: An environment variable stored in Systems Manager Parameter Store. For environment variables of this type, specify the name of the parameter as the `value` of the EnvironmentVariable. The parameter value will be substituted for the name at runtime. You can also define Parameter Store environment variables in the buildspec. To learn how to do so, see [env/parameter-store](https://docs.aws.amazon.com/codebuild/latest/userguide/build-spec-ref.html#build-spec.env.parameter-store) in the CodeBuild User Guide.<br>- `PLAINTEXT`: An environment variable in plain text format. This is the default value.<br>- `SECRETS_MANAGER`: An environment variable stored in Secrets Manager. For environment variables of this type, specify the name of the secret as the `value` of the EnvironmentVariable. The secret value will be substituted for the name at runtime. You can also define Secrets Manager environment variables in the buildspec. To learn how to do so, see [env/secrets-manager](https://docs.aws.amazon.com/codebuild/latest/userguide/build-spec-ref.html#build-spec.env.secrets-manager) in the CodeBuild User Guide. |

### EnvironmentVariableType

- Kind: enum

| Value | Description |
|---|---|
| `PLAINTEXT` |  |
| `PARAMETER_STORE` |  |
| `SECRETS_MANAGER` |  |

### ExportedEnvironmentVariable

- Kind: structure
- Contains information about an exported environment variable.<br>Exported environment variables are used in conjunction with CodePipeline to export environment variables from the current build stage to subsequent stages in the pipeline. For more information, see [Working with variables](https://docs.aws.amazon.com/codepipeline/latest/userguide/actions-variables.html) in the CodePipeline User Guide.<br>Note:<br>During a build, the value of a variable is available starting with the `install` phase. It can be updated between the start of the `install` phase and the end of the `post_build` phase. After the `post_build` phase ends, the value of exported variables cannot change.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1.. | The name of the exported environment variable. |
| `value` | string | no |  | The value assigned to the exported environment variable. |

### FileSystemType

- Kind: enum

| Value | Description |
|---|---|
| `EFS` |  |

### FleetContextCode

- Kind: enum

| Value | Description |
|---|---|
| `CREATE_FAILED` |  |
| `UPDATE_FAILED` |  |
| `ACTION_REQUIRED` |  |
| `PENDING_DELETION` |  |
| `INSUFFICIENT_CAPACITY` |  |

### FleetOverflowBehavior

- Kind: enum

| Value | Description |
|---|---|
| `QUEUE` |  |
| `ON_DEMAND` |  |

### FleetProxyRule

- Kind: structure
- Information about the proxy rule for your reserved capacity instances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [FleetProxyRuleType](shapes-1.md#fleetproxyruletype) | yes |  | The type of proxy rule. |
| `effect` | [FleetProxyRuleEffectType](shapes-1.md#fleetproxyruleeffecttype) | yes |  | The behavior of the proxy rule. |
| `entities` | list<string> | yes | length 1..100 | The destination of the proxy rule. |

### FleetProxyRuleBehavior

- Kind: enum

| Value | Description |
|---|---|
| `ALLOW_ALL` |  |
| `DENY_ALL` |  |

### FleetProxyRuleEffectType

- Kind: enum

| Value | Description |
|---|---|
| `ALLOW` |  |
| `DENY` |  |

### FleetProxyRuleType

- Kind: enum

| Value | Description |
|---|---|
| `DOMAIN` |  |
| `IP` |  |

### FleetScalingMetricType

- Kind: enum

| Value | Description |
|---|---|
| `FLEET_UTILIZATION_RATE` |  |

### FleetScalingType

- Kind: enum

| Value | Description |
|---|---|
| `TARGET_TRACKING_SCALING` |  |

### FleetSortByType

- Kind: enum

| Value | Description |
|---|---|
| `NAME` |  |
| `CREATED_TIME` |  |
| `LAST_MODIFIED_TIME` |  |

### FleetStatus

- Kind: structure
- The status of the compute fleet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `statusCode` | [FleetStatusCode](shapes-1.md#fleetstatuscode) | no |  | The status code of the compute fleet. Valid values include:<br>- `CREATING`: The compute fleet is being created.<br>- `UPDATING`: The compute fleet is being updated.<br>- `ROTATING`: The compute fleet is being rotated.<br>- `PENDING_DELETION`: The compute fleet is pending deletion.<br>- `DELETING`: The compute fleet is being deleted.<br>- `CREATE_FAILED`: The compute fleet has failed to create.<br>- `UPDATE_ROLLBACK_FAILED`: The compute fleet has failed to update and could not rollback to previous state.<br>- `ACTIVE`: The compute fleet has succeeded and is active. |
| `context` | [FleetContextCode](shapes-1.md#fleetcontextcode) | no |  | Additional information about a compute fleet. Valid values include:<br>- `CREATE_FAILED`: The compute fleet has failed to create.<br>- `UPDATE_FAILED`: The compute fleet has failed to update. |
| `message` | string | no |  | A message associated with the status of a compute fleet. |

### FleetStatusCode

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `UPDATING` |  |
| `ROTATING` |  |
| `PENDING_DELETION` |  |
| `DELETING` |  |
| `CREATE_FAILED` |  |
| `UPDATE_ROLLBACK_FAILED` |  |
| `ACTIVE` |  |

### GitSubmodulesConfig

- Kind: structure
- Information about the Git submodules configuration for an CodeBuild build project.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `fetchSubmodules` | boolean | yes |  | Set to true to fetch Git submodules for your CodeBuild build project. |

### HostKernel

- Kind: enum

| Value | Description |
|---|---|
| `LINUX_KERNEL_4` |  |
| `LINUX_KERNEL_6` |  |
| `LINUX_KERNEL_LATEST` |  |

### ImagePullCredentialsType

- Kind: enum

| Value | Description |
|---|---|
| `CODEBUILD` |  |
| `SERVICE_ROLE` |  |

### InvalidInputException

- Kind: structure (error, client)
- The input value that was provided is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### LanguageType

- Kind: enum

| Value | Description |
|---|---|
| `JAVA` |  |
| `PYTHON` |  |
| `NODE_JS` |  |
| `RUBY` |  |
| `GOLANG` |  |
| `DOCKER` |  |
| `ANDROID` |  |
| `DOTNET` |  |
| `BASE` |  |
| `PHP` |  |

### LogsConfig

- Kind: structure
- Information about logs for a build project. These can be logs in CloudWatch Logs, built in a specified S3 bucket, or both.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cloudWatchLogs` | [CloudWatchLogsConfig](shapes-1.md#cloudwatchlogsconfig) | no |  | Information about CloudWatch Logs for a build project. CloudWatch Logs are enabled by default. |
| `s3Logs` | [S3LogsConfig](shapes-1.md#s3logsconfig) | no |  | Information about logs built to an S3 bucket for a build project. S3 logs are not enabled by default. |

### LogsConfigStatusType

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### LogsLocation

- Kind: structure
- Information about build logs in CloudWatch Logs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `groupName` | string | no |  | The name of the CloudWatch Logs group for the build logs. |
| `streamName` | string | no |  | The name of the CloudWatch Logs stream for the build logs. |
| `deepLink` | string | no |  | The URL to an individual build log in CloudWatch Logs. The log stream is created during the PROVISIONING phase of a build and the `deeplink` will not be valid until it is created. |
| `s3DeepLink` | string | no |  | The URL to a build log in an S3 bucket. |
| `cloudWatchLogsArn` | string | no |  | The ARN of the CloudWatch Logs stream for a build execution. Its format is `arn:${Partition}:logs:${Region}:${Account}:log-group:${LogGroupName}:log-stream:${LogStreamName}`. The CloudWatch Logs stream is created during the PROVISIONING phase of a build and the ARN will not be valid until it is created. For more information, see [Resources Defined by CloudWatch Logs](https://docs.aws.amazon.com/IAM/latest/UserGuide/list_amazoncloudwatchlogs.html#amazoncloudwatchlogs-resources-for-iam-policies). |
| `s3LogsArn` | string | no |  | The ARN of S3 logs for a build project. Its format is `arn:${Partition}:s3:::${BucketName}/${ObjectName}`. For more information, see [Resources Defined by Amazon S3](https://docs.aws.amazon.com/IAM/latest/UserGuide/list_amazons3.html#amazons3-resources-for-iam-policies). |
| `cloudWatchLogs` | [CloudWatchLogsConfig](shapes-1.md#cloudwatchlogsconfig) | no |  | Information about CloudWatch Logs for a build project. |
| `s3Logs` | [S3LogsConfig](shapes-1.md#s3logsconfig) | no |  | Information about S3 logs for a build project. |

### MachineType

- Kind: enum

| Value | Description |
|---|---|
| `GENERAL` |  |
| `NVME` |  |

### NetworkInterface

- Kind: structure
- Describes a network interface.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `subnetId` | string | no | length 1.. | The ID of the subnet. |
| `networkInterfaceId` | string | no | length 1.. | The ID of the network interface. |

### OAuthProviderException

- Kind: structure (error, client)
- There was a problem with the underlying OAuth provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### PhaseContext

- Kind: structure
- Additional information about a build phase that has an error. You can use this information for troubleshooting.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `statusCode` | string | no |  | The status code for the context of the build phase. |
| `message` | string | no |  | An explanation of the build phase's context. This might include a command ID and an exit code. |

### PlatformType

- Kind: enum

| Value | Description |
|---|---|
| `DEBIAN` |  |
| `AMAZON_LINUX` |  |
| `UBUNTU` |  |
| `WINDOWS_SERVER` |  |
| `ARM_LAMBDA_MICROVM` |  |

### ProjectArtifacts

- Kind: structure
- Information about the build output artifacts for the build project.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [ArtifactsType](shapes-1.md#artifactstype) | yes |  | The type of build output artifact. Valid values include:<br>- `CODEPIPELINE`: The build project has build output generated through CodePipeline.<br>Note:<br>The `CODEPIPELINE` type is not supported for `secondaryArtifacts`.<br>- `NO_ARTIFACTS`: The build project does not produce any build output.<br>- `S3`: The build project stores build output in Amazon S3. |
| `location` | string | no |  | Information about the build output artifact location:<br>- If `type` is set to `CODEPIPELINE`, CodePipeline ignores this value if specified. This is because CodePipeline manages its build output locations instead of CodeBuild.<br>- If `type` is set to `NO_ARTIFACTS`, this value is ignored if specified, because no build output is produced.<br>- If `type` is set to `S3`, this is the name of the output bucket. |
| `path` | string | no |  | Along with `namespaceType` and `name`, the pattern that CodeBuild uses to name and store the output artifact:<br>- If `type` is set to `CODEPIPELINE`, CodePipeline ignores this value if specified. This is because CodePipeline manages its build output names instead of CodeBuild.<br>- If `type` is set to `NO_ARTIFACTS`, this value is ignored if specified, because no build output is produced.<br>- If `type` is set to `S3`, this is the path to the output artifact. If `path` is not specified, `path` is not used.<br>For example, if `path` is set to `MyArtifacts`, `namespaceType` is set to `NONE`, and `name` is set to `MyArtifact.zip`, the output artifact is stored in the output bucket at `MyArtifacts/MyArtifact.zip`. |
| `namespaceType` | [ArtifactNamespace](shapes-1.md#artifactnamespace) | no |  | Along with `path` and `name`, the pattern that CodeBuild uses to determine the name and location to store the output artifact:<br>- If `type` is set to `CODEPIPELINE`, CodePipeline ignores this value if specified. This is because CodePipeline manages its build output names instead of CodeBuild.<br>- If `type` is set to `NO_ARTIFACTS`, this value is ignored if specified, because no build output is produced.<br>- If `type` is set to `S3`, valid values include:<br>- `BUILD_ID`: Include the build ID in the location of the build output artifact.<br>- `NONE`: Do not include the build ID. This is the default if `namespaceType` is not specified.<br>For example, if `path` is set to `MyArtifacts`, `namespaceType` is set to `BUILD_ID`, and `name` is set to `MyArtifact.zip`, the output artifact is stored in `MyArtifacts/<build-ID>/MyArtifact.zip`. |
| `name` | string | no |  | Along with `path` and `namespaceType`, the pattern that CodeBuild uses to name and store the output artifact:<br>- If `type` is set to `CODEPIPELINE`, CodePipeline ignores this value if specified. This is because CodePipeline manages its build output names instead of CodeBuild.<br>- If `type` is set to `NO_ARTIFACTS`, this value is ignored if specified, because no build output is produced.<br>- If `type` is set to `S3`, this is the name of the output artifact object. If you set the name to be a forward slash ("/"), the artifact is stored in the root of the output bucket.<br>For example:<br>- If `path` is set to `MyArtifacts`, `namespaceType` is set to `BUILD_ID`, and `name` is set to `MyArtifact.zip`, then the output artifact is stored in `MyArtifacts/<build-ID>/MyArtifact.zip`.<br>- If `path` is empty, `namespaceType` is set to `NONE`, and `name` is set to "`/`", the output artifact is stored in the root of the output bucket.<br>- If `path` is set to `MyArtifacts`, `namespaceType` is set to `BUILD_ID`, and `name` is set to "`/`", the output artifact is stored in `MyArtifacts/<build-ID>`. |
| `packaging` | [ArtifactPackaging](shapes-1.md#artifactpackaging) | no |  | The type of build output artifact to create:<br>- If `type` is set to `CODEPIPELINE`, CodePipeline ignores this value if specified. This is because CodePipeline manages its build output artifacts instead of CodeBuild.<br>- If `type` is set to `NO_ARTIFACTS`, this value is ignored if specified, because no build output is produced.<br>- If `type` is set to `S3`, valid values include:<br>- `NONE`: CodeBuild creates in the output bucket a folder that contains the build output. This is the default if `packaging` is not specified.<br>- `ZIP`: CodeBuild creates in the output bucket a ZIP file that contains the build output. |
| `overrideArtifactName` | boolean | no |  | If this flag is set, a name specified in the buildspec file overrides the artifact name. The name specified in a buildspec file is calculated at build time and uses the Shell Command Language. For example, you can append a date and time to your artifact name so that it is always unique. |
| `encryptionDisabled` | boolean | no |  | Set to true if you do not want your output artifacts encrypted. This option is valid only if your artifacts type is Amazon S3. If this is set with another artifacts type, an invalidInputException is thrown. |
| `artifactIdentifier` | string | no |  | An identifier for this artifact definition. |
| `bucketOwnerAccess` | [BucketOwnerAccess](shapes-1.md#bucketowneraccess) | no |  |  |

### ProjectBadge

- Kind: structure
- Information about the build badge for the build project.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `badgeEnabled` | boolean | no | model default `false` | Set this to true to generate a publicly accessible URL for your project's build badge. |
| `badgeRequestUrl` | string | no |  | The publicly-accessible URL through which you can access the build badge for your project. |

### ProjectBuildBatchConfig

- Kind: structure
- Contains configuration information about a batch build project.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceRole` | string | no | length 1.. | Specifies the service role ARN for the batch build project. |
| `combineArtifacts` | boolean | no |  | Specifies if the build artifacts for the batch build should be combined into a single artifact location. |
| `restrictions` | [BatchRestrictions](shapes-1.md#batchrestrictions) | no |  | A `BatchRestrictions` object that specifies the restrictions for the batch build. |
| `timeoutInMins` | integer | no |  | Specifies the maximum amount of time, in minutes, that the batch build must be completed in. |
| `batchReportMode` | [BatchReportModeType](shapes-1.md#batchreportmodetype) | no |  | Specifies how build status reports are sent to the source provider for the batch build. This property is only used when the source provider for your project is Bitbucket, GitHub, or GitHub Enterprise, and your project is configured to report build statuses to the source provider.<br>REPORT_AGGREGATED_BATCH<br>(Default) Aggregate all of the build statuses into a single status report.<br>REPORT_INDIVIDUAL_BUILDS<br>Send a separate status report for each individual build. |

### ProjectCache

- Kind: structure
- Information about the cache for the build project.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [CacheType](shapes-1.md#cachetype) | yes |  | The type of cache used by the build project. Valid values include:<br>- `NO_CACHE`: The build project does not use any cache.<br>- `S3`: The build project reads and writes from and to S3.<br>- `LOCAL`: The build project stores a cache locally on a build host that is only available to that build host. |
| `location` | string | no |  | Information about the cache location:<br>- `NO_CACHE` or `LOCAL`: This value is ignored.<br>- `S3`: This is the S3 bucket name/prefix. |
| `modes` | list<[CacheMode](shapes-1.md#cachemode)> | no |  | An array of strings that specify the local cache modes. You can use one or more local cache modes at the same time. This is only used for `LOCAL` cache types.<br>Possible values are:<br>LOCAL_SOURCE_CACHE<br>Caches Git metadata for primary and secondary sources. After the cache is created, subsequent builds pull only the change between commits. This mode is a good choice for projects with a clean working directory and a source that is a large Git repository. If you choose this option and your project does not use a Git repository (GitHub, GitHub Enterprise, or Bitbucket), the option is ignored.<br>LOCAL_DOCKER_LAYER_CACHE<br>Caches existing Docker layers. This mode is a good choice for projects that build or pull large Docker images. It can prevent the performance issues caused by pulling large Docker images down from the network.<br>Note:<br>- You can use a Docker layer cache in the Linux environment only.<br>- The `privileged` flag must be set so that your project has the required Docker permissions.<br>- You should consider the security implications before you use a Docker layer cache.<br>LOCAL_CUSTOM_CACHE<br>Caches directories you specify in the buildspec file. This mode is a good choice if your build scenario is not suited to one of the other three local cache modes. If you use a custom cache:<br>- Only directories can be specified for caching. You cannot specify individual files.<br>- Symlinks are used to reference cached directories.<br>- Cached directories are linked to your build before it downloads its project sources. Cached items are overridden if a source item has the same name. Directories are specified using cache paths in the buildspec file. |
| `cacheNamespace` | string | no |  | Defines the scope of the cache. You can use this namespace to share a cache across multiple projects. For more information, see [Cache sharing between projects](https://docs.aws.amazon.com/codebuild/latest/userguide/caching-s3.html#caching-s3-sharing) in the CodeBuild User Guide. |

### ProjectEnvironment

- Kind: structure
- Information about the build environment of the build project.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [EnvironmentType](shapes-1.md#environmenttype) | yes |  | The type of build environment to use for related builds.<br>Note:<br>If you're using compute fleets during project creation, `type` will be ignored.<br>For more information, see [Build environment compute types](https://docs.aws.amazon.com/codebuild/latest/userguide/build-env-ref-compute-types.html) in the CodeBuild user guide. |
| `image` | string | yes | length 1.. | The image tag or image digest that identifies the Docker image to use for this build project. Use the following formats:<br>- For an image tag: `<registry>/<repository>:<tag>`. For example, in the Docker repository that CodeBuild uses to manage its Docker images, this would be `aws/codebuild/standard:4.0`.<br>- For an image digest: `<registry>/<repository>@<digest>`. For example, to specify an image with the digest "sha256:cbbf2f9a99b47fc460d422812b6a5adff7dfee951d8fa2e4a98caa0382cfbdbf," use `<registry>/<repository>@sha256:cbbf2f9a99b47fc460d422812b6a5adff7dfee951d8fa2e4a98caa0382cfbdbf`.<br>For more information, see [Docker images provided by CodeBuild](https://docs.aws.amazon.com/codebuild/latest/userguide/build-env-ref-available.html) in the CodeBuild user guide. |
| `computeType` | [ComputeType](shapes-1.md#computetype) | yes |  | Information about the compute resources the build project uses. Available values include:<br>- `ATTRIBUTE_BASED_COMPUTE`: Specify the amount of vCPUs, memory, disk space, and the type of machine.<br>Note:<br>If you use `ATTRIBUTE_BASED_COMPUTE`, you must define your attributes by using `computeConfiguration`. CodeBuild will select the cheapest instance that satisfies your specified attributes. For more information, see [Reserved capacity environment types](https://docs.aws.amazon.com/codebuild/latest/userguide/build-env-ref-compute-types.html#environment-reserved-capacity.types) in the CodeBuild User Guide.<br>- `BUILD_GENERAL1_SMALL`: Use up to 4 GiB memory and 2 vCPUs for builds.<br>- `BUILD_GENERAL1_MEDIUM`: Use up to 8 GiB memory and 4 vCPUs for builds.<br>- `BUILD_GENERAL1_LARGE`: Use up to 16 GiB memory and 8 vCPUs for builds, depending on your environment type.<br>- `BUILD_GENERAL1_XLARGE`: Use up to 72 GiB memory and 36 vCPUs for builds, depending on your environment type.<br>- `BUILD_GENERAL1_2XLARGE`: Use up to 144 GiB memory, 72 vCPUs, and 824 GB of SSD storage for builds. This compute type supports Docker images up to 100 GB uncompressed.<br>- `BUILD_LAMBDA_1GB`: Use up to 1 GiB memory for builds. Only available for environment type `LINUX_LAMBDA_CONTAINER` and `ARM_LAMBDA_CONTAINER`.<br>- `BUILD_LAMBDA_2GB`: Use up to 2 GiB memory for builds. Only available for environment type `LINUX_LAMBDA_CONTAINER` and `ARM_LAMBDA_CONTAINER`.<br>- `BUILD_LAMBDA_4GB`: Use up to 4 GiB memory for builds. Only available for environment type `LINUX_LAMBDA_CONTAINER` and `ARM_LAMBDA_CONTAINER`.<br>- `BUILD_LAMBDA_8GB`: Use up to 8 GiB memory for builds. Only available for environment type `LINUX_LAMBDA_CONTAINER` and `ARM_LAMBDA_CONTAINER`.<br>- `BUILD_LAMBDA_10GB`: Use up to 10 GiB memory for builds. Only available for environment type `LINUX_LAMBDA_CONTAINER` and `ARM_LAMBDA_CONTAINER`.<br>- `BUILD_MICROVM_BASE_512MB`: Use a baseline of 512 MiB memory for builds. Only available for environment type `ARM_LAMBDA_MICROVM`.<br>- `BUILD_MICROVM_BASE_1GB`: Use a baseline of 1 GiB memory for builds. Only available for environment type `ARM_LAMBDA_MICROVM`.<br>- `BUILD_MICROVM_BASE_2GB`: Use a baseline of 2 GiB memory for builds. Only available for environment type `ARM_LAMBDA_MICROVM`.<br>- `BUILD_MICROVM_BASE_4GB`: Use a baseline of 4 GiB memory for builds. Only available for environment type `ARM_LAMBDA_MICROVM`.<br>- `BUILD_MICROVM_BASE_8GB`: Use a baseline of 8 GiB memory for builds. Only available for environment type `ARM_LAMBDA_MICROVM`.<br>If you use `BUILD_GENERAL1_SMALL`:<br>- For environment type `LINUX_CONTAINER`, you can use up to 4 GiB memory and 2 vCPUs for builds.<br>- For environment type `LINUX_GPU_CONTAINER`, you can use up to 16 GiB memory, 4 vCPUs, and 1 NVIDIA A10G Tensor Core GPU for builds.<br>- For environment type `ARM_CONTAINER`, you can use up to 4 GiB memory and 2 vCPUs on ARM-based processors for builds.<br>If you use `BUILD_GENERAL1_LARGE`:<br>- For environment type `LINUX_CONTAINER`, you can use up to 16 GiB memory and 8 vCPUs for builds.<br>- For environment type `LINUX_GPU_CONTAINER`, you can use up to 255 GiB memory, 32 vCPUs, and 4 NVIDIA Tesla V100 GPUs for builds.<br>- For environment type `ARM_CONTAINER`, you can use up to 16 GiB memory and 8 vCPUs on ARM-based processors for builds.<br>For more information, see [On-demand environment types](https://docs.aws.amazon.com/codebuild/latest/userguide/build-env-ref-compute-types.html#environment.types) in the CodeBuild User Guide. |
| `computeConfiguration` | [ComputeConfiguration](shapes-1.md#computeconfiguration) | no |  | The compute configuration of the build project. This is only required if `computeType` is set to `ATTRIBUTE_BASED_COMPUTE`. |
| `fleet` | [ProjectFleet](shapes-1.md#projectfleet) | no |  | A ProjectFleet object to use for this build project. |
| `environmentVariables` | list<[EnvironmentVariable](shapes-1.md#environmentvariable)> | no |  | A set of environment variables to make available to builds for this build project. |
| `privilegedMode` | boolean | no |  | Enables running the Docker daemon inside a Docker container. Set to true only if the build project is used to build Docker images. Otherwise, a build that attempts to interact with the Docker daemon fails. The default setting is `false`.<br>You can initialize the Docker daemon during the install phase of your build by adding one of the following sets of commands to the install phase of your buildspec file:<br>If the operating system's base image is Ubuntu Linux:<br>`- nohup /usr/local/bin/dockerd --host=unix:///var/run/docker.sock --host=tcp://0.0.0.0:2375 --storage-driver=overlay&`<br>`- timeout 15 sh -c "until docker info; do echo .; sleep 1; done"`<br>If the operating system's base image is Alpine Linux and the previous command does not work, add the `-t` argument to `timeout`:<br>`- nohup /usr/local/bin/dockerd --host=unix:///var/run/docker.sock --host=tcp://0.0.0.0:2375 --storage-driver=overlay&`<br>`- timeout -t 15 sh -c "until docker info; do echo .; sleep 1; done"` |
| `certificate` | string | no |  | The ARN of the Amazon S3 bucket, path prefix, and object key that contains the PEM-encoded certificate for the build project. For more information, see [certificate](https://docs.aws.amazon.com/codebuild/latest/userguide/create-project-cli.html#cli.environment.certificate) in the CodeBuild User Guide. |
| `registryCredential` | [RegistryCredential](shapes-1.md#registrycredential) | no |  | The credentials for access to a private registry. |
| `imagePullCredentialsType` | [ImagePullCredentialsType](shapes-1.md#imagepullcredentialstype) | no |  | The type of credentials CodeBuild uses to pull images in your build. There are two valid values:<br>- `CODEBUILD` specifies that CodeBuild uses its own credentials. This requires that you modify your ECR repository policy to trust CodeBuild service principal.<br>- `SERVICE_ROLE` specifies that CodeBuild uses your build project's service role.<br>When you use a cross-account or private registry image, you must use SERVICE_ROLE credentials. When you use an CodeBuild curated image, you must use CODEBUILD credentials. |
| `dockerServer` | [DockerServer](shapes-1.md#dockerserver) | no |  | A DockerServer object to use for this build project. |
| `hostKernel` | [HostKernel](shapes-1.md#hostkernel) | no |  | The host operating system kernel used for on-demand builds in the build project. The host kernel does not affect the build environment operating system, which is determined by the image you specify. Valid values are:<br>- `LINUX_KERNEL_4`: Runs on an Amazon Linux 2 host (kernel 4.x).<br>- `LINUX_KERNEL_6`: Runs on an Amazon Linux 2023 host (kernel 6.x).<br>- `LINUX_KERNEL_LATEST`: Runs on the latest supported host kernel.<br>This setting applies to the `LINUX_CONTAINER`, `ARM_CONTAINER`, `LINUX_EC2`, and `ARM_EC2` environment types. It is not applicable to Windows, Lambda, or Mac environment types. |

### ProjectFileSystemLocation

- Kind: structure
- Information about a file system created by Amazon Elastic File System (EFS). For more information, see [What Is Amazon Elastic File System?](https://docs.aws.amazon.com/efs/latest/ug/whatisefs.html)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [FileSystemType](shapes-1.md#filesystemtype) | no |  | The type of the file system. The one supported type is `EFS`. |
| `location` | string | no |  | A string that specifies the location of the file system created by Amazon EFS. Its format is `efs-dns-name:/directory-path`. You can find the DNS name of file system when you view it in the Amazon EFS console. The directory path is a path to a directory in the file system that CodeBuild mounts. For example, if the DNS name of a file system is `fs-abcd1234.efs.us-west-2.amazonaws.com`, and its mount directory is `my-efs-mount-directory`, then the `location` is `fs-abcd1234.efs.us-west-2.amazonaws.com:/my-efs-mount-directory`.<br>The directory path in the format `efs-dns-name:/directory-path` is optional. If you do not specify a directory path, the location is only the DNS name and CodeBuild mounts the entire file system. |
| `mountPoint` | string | no |  | The location in the container where you mount the file system. |
| `identifier` | string | no |  | The name used to access a file system created by Amazon EFS. CodeBuild creates an environment variable by appending the `identifier` in all capital letters to `CODEBUILD_`. For example, if you specify `my_efs` for `identifier`, a new environment variable is create named `CODEBUILD_MY_EFS`.<br>The `identifier` is used to mount your file system. |
| `mountOptions` | string | no |  | The mount options for a file system created by Amazon EFS. The default mount options used by CodeBuild are `nfsvers=4.1,rsize=1048576,wsize=1048576,hard,timeo=600,retrans=2`. For more information, see [Recommended NFS Mount Options](https://docs.aws.amazon.com/efs/latest/ug/mounting-fs-nfs-mount-settings.html). |

### ProjectFleet

- Kind: structure
- Information about the compute fleet of the build project. For more information, see [Working with reserved capacity in CodeBuild](https://docs.aws.amazon.com/codebuild/latest/userguide/fleets.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `fleetArn` | string | no |  | Specifies the compute fleet ARN for the build project. |

### ProjectSortByType

- Kind: enum

| Value | Description |
|---|---|
| `NAME` |  |
| `CREATED_TIME` |  |
| `LAST_MODIFIED_TIME` |  |

### ProjectSource

- Kind: structure
- Information about the build input source code for the build project.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [SourceType](shapes-1.md#sourcetype) | yes |  | The type of repository that contains the source code to be built. Valid values include:<br>- `BITBUCKET`: The source code is in a Bitbucket repository.<br>- `CODECOMMIT`: The source code is in an CodeCommit repository.<br>- `CODEPIPELINE`: The source code settings are specified in the source action of a pipeline in CodePipeline.<br>- `GITHUB`: The source code is in a GitHub repository.<br>- `GITHUB_ENTERPRISE`: The source code is in a GitHub Enterprise Server repository.<br>- `GITLAB`: The source code is in a GitLab repository.<br>- `GITLAB_SELF_MANAGED`: The source code is in a self-managed GitLab repository.<br>- `NO_SOURCE`: The project does not have input source code.<br>- `S3`: The source code is in an Amazon S3 bucket. |
| `location` | string | no |  | Information about the location of the source code to be built. Valid values include:<br>- For source code settings that are specified in the source action of a pipeline in CodePipeline, `location` should not be specified. If it is specified, CodePipeline ignores it. This is because CodePipeline uses the settings in a pipeline's source action instead of this value.<br>- For source code in an CodeCommit repository, the HTTPS clone URL to the repository that contains the source code and the buildspec file (for example, `https://git-codecommit.<region-ID>.amazonaws.com/v1/repos/<repo-name>`).<br>- For source code in an Amazon S3 input bucket, one of the following.<br>- The path to the ZIP file that contains the source code (for example, `<bucket-name>/<path>/<object-name>.zip`).<br>- The path to the folder that contains the source code (for example, `<bucket-name>/<path-to-source-code>/<folder>/`).<br>- For source code in a GitHub repository, the HTTPS clone URL to the repository that contains the source and the buildspec file. You must connect your Amazon Web Services account to your GitHub account. Use the CodeBuild console to start creating a build project. When you use the console to connect (or reconnect) with GitHub, on the GitHub Authorize application page, for Organization access, choose Request access next to each repository you want to allow CodeBuild to have access to, and then choose Authorize application. (After you have connected to your GitHub account, you do not need to finish creating the build project. You can leave the CodeBuild console.) To instruct CodeBuild to use this connection, in the `source` object, set the `auth` object's `type` value to `OAUTH`.<br>- For source code in an GitLab or self-managed GitLab repository, the HTTPS clone URL to the repository that contains the source and the buildspec file. You must connect your Amazon Web Services account to your GitLab account. Use the CodeBuild console to start creating a build project. When you use the console to connect (or reconnect) with GitLab, on the Connections Authorize application page, choose Authorize. Then on the CodeConnections Create GitLab connection page, choose Connect to GitLab. (After you have connected to your GitLab account, you do not need to finish creating the build project. You can leave the CodeBuild console.) To instruct CodeBuild to override the default connection and use this connection instead, set the `auth` object's `type` value to `CODECONNECTIONS` in the `source` object.<br>- For source code in a Bitbucket repository, the HTTPS clone URL to the repository that contains the source and the buildspec file. You must connect your Amazon Web Services account to your Bitbucket account. Use the CodeBuild console to start creating a build project. When you use the console to connect (or reconnect) with Bitbucket, on the Bitbucket Confirm access to your account page, choose Grant access. (After you have connected to your Bitbucket account, you do not need to finish creating the build project. You can leave the CodeBuild console.) To instruct CodeBuild to use this connection, in the `source` object, set the `auth` object's `type` value to `OAUTH`.<br>If you specify `CODEPIPELINE` for the `Type` property, don't specify this property. For all of the other types, you must specify `Location`. |
| `gitCloneDepth` | integer | no | range 0.. | Information about the Git clone depth for the build project. |
| `gitSubmodulesConfig` | [GitSubmodulesConfig](shapes-1.md#gitsubmodulesconfig) | no |  | Information about the Git submodules configuration for the build project. |
| `buildspec` | string | no |  | The buildspec file declaration to use for the builds in this build project.<br>If this value is set, it can be either an inline buildspec definition, the path to an alternate buildspec file relative to the value of the built-in `CODEBUILD_SRC_DIR` environment variable, or the path to an S3 bucket. The bucket must be in the same Amazon Web Services Region as the build project. Specify the buildspec file using its ARN (for example, `arn:aws:s3:::my-codebuild-sample2/buildspec.yml`). If this value is not provided or is set to an empty string, the source code must contain a buildspec file in its root directory. For more information, see [Buildspec File Name and Storage Location](https://docs.aws.amazon.com/codebuild/latest/userguide/build-spec-ref.html#build-spec-ref-name-storage). |
| `auth` | [SourceAuth](shapes-1.md#sourceauth) | no |  | Information about the authorization settings for CodeBuild to access the source code to be built. |
| `reportBuildStatus` | boolean | no |  | Set to true to report the status of a build's start and finish to your source provider. This option is valid only when your source provider is GitHub, GitHub Enterprise, GitLab, GitLab Self Managed, GitLab, GitLab Self Managed, or Bitbucket. If this is set and you use a different source provider, an `invalidInputException` is thrown.<br>To be able to report the build status to the source provider, the user associated with the source provider must have write access to the repo. If the user does not have write access, the build status cannot be updated. For more information, see [Source provider access](https://docs.aws.amazon.com/codebuild/latest/userguide/access-tokens.html) in the CodeBuild User Guide.<br>The status of a build triggered by a webhook is always reported to your source provider.<br>If your project's builds are triggered by a webhook, you must push a new commit to the repo for a change to this property to take effect. |
| `buildStatusConfig` | [BuildStatusConfig](shapes-1.md#buildstatusconfig) | no |  | Contains information that defines how the build project reports the build status to the source provider. This option is only used when the source provider is `GITHUB`, `GITHUB_ENTERPRISE`, or `BITBUCKET`. |
| `insecureSsl` | boolean | no |  | Enable this flag to ignore SSL warnings while connecting to the project source code. |
| `sourceIdentifier` | string | no |  | An identifier for this project source. The identifier can only contain alphanumeric characters and underscores, and must be less than 128 characters in length. |

### ProjectSourceVersion

- Kind: structure
- A source identifier and its corresponding version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourceIdentifier` | string | yes |  | An identifier for a source in the build project. The identifier can only contain alphanumeric characters and underscores, and must be less than 128 characters in length. |
| `sourceVersion` | string | yes |  | The source version for the corresponding source identifier. If specified, must be one of:<br>- For CodeCommit: the commit ID, branch, or Git tag to use.<br>- For GitHub: the commit ID, pull request ID, branch name, or tag name that corresponds to the version of the source code you want to build. If a pull request ID is specified, it must use the format `pr/pull-request-ID` (for example, `pr/25`). If a branch name is specified, the branch's HEAD commit ID is used. If not specified, the default branch's HEAD commit ID is used.<br>- For GitLab: the commit ID, branch, or Git tag to use.<br>- For Bitbucket: the commit ID, branch name, or tag name that corresponds to the version of the source code you want to build. If a branch name is specified, the branch's HEAD commit ID is used. If not specified, the default branch's HEAD commit ID is used.<br>- For Amazon S3: the version ID of the object that represents the build input ZIP file to use.<br>For more information, see [Source Version Sample with CodeBuild](https://docs.aws.amazon.com/codebuild/latest/userguide/sample-source-version.html) in the CodeBuild User Guide. |

### ProjectVisibilityType

- Kind: enum
- Specifies the visibility of the project's builds. Possible values are:<br>PUBLIC_READ<br>The project builds are visible to the public.<br>PRIVATE<br>The project builds are not visible to the public.

| Value | Description |
|---|---|
| `PUBLIC_READ` |  |
| `PRIVATE` |  |

### ProxyConfiguration

- Kind: structure
- Information about the proxy configurations that apply network access control to your reserved capacity instances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `defaultBehavior` | [FleetProxyRuleBehavior](shapes-1.md#fleetproxyrulebehavior) | no |  | The default behavior of outgoing traffic. |
| `orderedProxyRules` | list<[FleetProxyRule](shapes-1.md#fleetproxyrule)> | no | length 0..100 | An array of `FleetProxyRule` objects that represent the specified destination domains or IPs to allow or deny network access control to. |

### PullRequestBuildApproverRole

- Kind: enum

| Value | Description |
|---|---|
| `GITHUB_READ` |  |
| `GITHUB_TRIAGE` |  |
| `GITHUB_WRITE` |  |
| `GITHUB_MAINTAIN` |  |
| `GITHUB_ADMIN` |  |
| `GITLAB_GUEST` |  |
| `GITLAB_PLANNER` |  |
| `GITLAB_REPORTER` |  |
| `GITLAB_DEVELOPER` |  |
| `GITLAB_MAINTAINER` |  |
| `GITLAB_OWNER` |  |
| `BITBUCKET_READ` |  |
| `BITBUCKET_WRITE` |  |
| `BITBUCKET_ADMIN` |  |

### PullRequestBuildCommentApproval

- Kind: enum

| Value | Description |
|---|---|
| `DISABLED` |  |
| `ALL_PULL_REQUESTS` |  |
| `FORK_PULL_REQUESTS` |  |

### PullRequestBuildPolicy

- Kind: structure
- A PullRequestBuildPolicy object that defines comment-based approval requirements for triggering builds on pull requests. This policy helps control when automated builds are executed based on contributor permissions and approval workflows.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `requiresCommentApproval` | [PullRequestBuildCommentApproval](shapes-1.md#pullrequestbuildcommentapproval) | yes |  | Specifies when comment-based approval is required before triggering a build on pull requests. This setting determines whether builds run automatically or require explicit approval through comments.<br>- DISABLED: Builds trigger automatically without requiring comment approval<br>- ALL_PULL_REQUESTS: All pull requests require comment approval before builds execute (unless contributor is one of the approver roles)<br>- FORK_PULL_REQUESTS: Only pull requests from forked repositories require comment approval (unless contributor is one of the approver roles) |
| `approverRoles` | list<[PullRequestBuildApproverRole](shapes-1.md#pullrequestbuildapproverrole)> | no |  | List of repository roles that have approval privileges for pull request builds when comment approval is required. Only users with these roles can provide valid comment approvals. If a pull request contributor is one of these roles, their pull request builds will trigger automatically. This field is only applicable when `requiresCommentApproval` is not DISABLED. |

### RegistryCredential

- Kind: structure
- Information about credentials that provide access to a private Docker registry. When this is set:<br>- `imagePullCredentialsType` must be set to `SERVICE_ROLE`.<br>- images cannot be curated or an Amazon ECR image.<br>For more information, see [Private Registry with Secrets Manager Sample for CodeBuild](https://docs.aws.amazon.com/codebuild/latest/userguide/sample-private-registry.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `credential` | string | yes | length 1.. | The Amazon Resource Name (ARN) or name of credentials created using Secrets Manager.<br>Note:<br>The `credential` can use the name of the credentials only if they exist in your current Amazon Web Services Region. |
| `credentialProvider` | [CredentialProviderType](shapes-1.md#credentialprovidertype) | yes |  | The service that created the credentials to access a private Docker registry. The valid value, SECRETS_MANAGER, is for Secrets Manager. |

### Report

- Kind: structure
- Information about the results from running a series of test cases during the run of a build project. The test cases are specified in the buildspec for the build project using one or more paths to the test case files. You can specify any type of tests you want, such as unit tests, integration tests, and functional tests.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | length 1.. | The ARN of the report run. |
| `type` | [ReportType](shapes-1.md#reporttype) | no |  | The type of the report that was run.<br>CODE_COVERAGE<br>A code coverage report.<br>TEST<br>A test report. |
| `name` | string | no |  | The name of the report that was run. |
| `reportGroupArn` | string | no | length 1.. | The ARN of the report group associated with this report. |
| `executionId` | string | no |  | The ARN of the build run that generated this report. |
| `status` | [ReportStatusType](shapes-1.md#reportstatustype) | no |  | The status of this report. |
| `created` | timestamp | no |  | The date and time this report run occurred. |
| `expired` | timestamp | no |  | The date and time a report expires. A report expires 30 days after it is created. An expired report is not available to view in CodeBuild. |
| `exportConfig` | [ReportExportConfig](shapes-1.md#reportexportconfig) | no |  | Information about where the raw data used to generate this report was exported. |
| `truncated` | boolean | no |  | A boolean that specifies if this report run is truncated. The list of test cases is truncated after the maximum number of test cases is reached. |
| `testSummary` | [TestReportSummary](shapes-1.md#testreportsummary) | no |  | A `TestReportSummary` object that contains information about this test report. |
| `codeCoverageSummary` | [CodeCoverageReportSummary](shapes-1.md#codecoveragereportsummary) | no |  | A `CodeCoverageReportSummary` object that contains a code coverage summary for this report. |

### ReportCodeCoverageSortByType

- Kind: enum

| Value | Description |
|---|---|
| `LINE_COVERAGE_PERCENTAGE` |  |
| `FILE_PATH` |  |

### ReportExportConfig

- Kind: structure
- Information about the location where the run of a report is exported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `exportConfigType` | [ReportExportConfigType](shapes-1.md#reportexportconfigtype) | no |  | The export configuration type. Valid values are:<br>- `S3`: The report results are exported to an S3 bucket.<br>- `NO_EXPORT`: The report results are not exported. |
| `s3Destination` | [S3ReportExportConfig](shapes-1.md#s3reportexportconfig) | no |  | A `S3ReportExportConfig` object that contains information about the S3 bucket where the run of a report is exported. |

### ReportExportConfigType

- Kind: enum

| Value | Description |
|---|---|
| `S3` |  |
| `NO_EXPORT` |  |

### ReportFilter

- Kind: structure
- A filter used to return reports with the status specified by the input `status` parameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [ReportStatusType](shapes-1.md#reportstatustype) | no |  | The status used to filter reports. You can filter using one status only. |

### ReportGroup

- Kind: structure
- A series of reports. Each report contains information about the results from running a series of test cases. You specify the test cases for a report group in the buildspec for a build project using one or more paths to the test case files.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | length 1.. | The ARN of the `ReportGroup`. |
| `name` | string | no | length 2..128 | The name of the `ReportGroup`. |
| `type` | [ReportType](shapes-1.md#reporttype) | no |  | The type of the `ReportGroup`. This can be one of the following values:<br>CODE_COVERAGE<br>The report group contains code coverage reports.<br>TEST<br>The report group contains test reports. |
| `exportConfig` | [ReportExportConfig](shapes-1.md#reportexportconfig) | no |  | Information about the destination where the raw data of this `ReportGroup` is exported. |
| `created` | timestamp | no |  | The date and time this `ReportGroup` was created. |
| `lastModified` | timestamp | no |  | The date and time this `ReportGroup` was last modified. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..50 | A list of tag key and value pairs associated with this report group.<br>These tags are available for use by Amazon Web Services services that support CodeBuild report group tags. |
| `status` | [ReportGroupStatusType](shapes-1.md#reportgroupstatustype) | no |  | The status of the report group. This property is read-only.<br>This can be one of the following values:<br>ACTIVE<br>The report group is active.<br>DELETING<br>The report group is in the process of being deleted. |

### ReportGroupSortByType

- Kind: enum

| Value | Description |
|---|---|
| `NAME` |  |
| `CREATED_TIME` |  |
| `LAST_MODIFIED_TIME` |  |

### ReportGroupStatusType

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `DELETING` |  |

### ReportGroupTrendFieldType

- Kind: enum

| Value | Description |
|---|---|
| `PASS_RATE` |  |
| `DURATION` |  |
| `TOTAL` |  |
| `LINE_COVERAGE` |  |
| `LINES_COVERED` |  |
| `LINES_MISSED` |  |
| `BRANCH_COVERAGE` |  |
| `BRANCHES_COVERED` |  |
| `BRANCHES_MISSED` |  |

### ReportGroupTrendStats

- Kind: structure
- Contains trend statistics for a set of reports. The actual values depend on the type of trend being collected. For more information, see .

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `average` | string | no |  | Contains the average of all values analyzed. |
| `max` | string | no |  | Contains the maximum value analyzed. |
| `min` | string | no |  | Contains the minimum value analyzed. |

### ReportPackagingType

- Kind: enum

| Value | Description |
|---|---|
| `ZIP` |  |
| `NONE` |  |

### ReportStatusType

- Kind: enum

| Value | Description |
|---|---|
| `GENERATING` |  |
| `SUCCEEDED` |  |
| `FAILED` |  |
| `INCOMPLETE` |  |
| `DELETING` |  |

### ReportType

- Kind: enum

| Value | Description |
|---|---|
| `TEST` |  |
| `CODE_COVERAGE` |  |

### ReportWithRawData

- Kind: structure
- Contains the unmodified data for the report. For more information, see .

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `reportArn` | string | no | length 1.. | The ARN of the report. |
| `data` | string | no |  | The value of the requested data field from the report. |

### ResolvedArtifact

- Kind: structure
- Represents a resolved build artifact. A resolved artifact is an artifact that is built and deployed to the destination, such as Amazon S3.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [ArtifactsType](shapes-1.md#artifactstype) | no |  | Specifies the type of artifact. |
| `location` | string | no |  | The location of the artifact. |
| `identifier` | string | no |  | The identifier of the artifact. |

### ResourceAlreadyExistsException

- Kind: structure (error, client)
- The specified Amazon Web Services resource cannot be created, because an Amazon Web Services resource with the same settings already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ResourceNotFoundException

- Kind: structure (error, client)
- The specified Amazon Web Services resource cannot be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### RetryBuildBatchType

- Kind: enum

| Value | Description |
|---|---|
| `RETRY_ALL_BUILDS` |  |
| `RETRY_FAILED_BUILDS` |  |

### S3LogsConfig

- Kind: structure
- Information about S3 logs for a build project.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [LogsConfigStatusType](shapes-1.md#logsconfigstatustype) | yes |  | The current status of the S3 build logs. Valid values are:<br>- `ENABLED`: S3 build logs are enabled for this build project.<br>- `DISABLED`: S3 build logs are not enabled for this build project. |
| `location` | string | no |  | The ARN of an S3 bucket and the path prefix for S3 logs. If your Amazon S3 bucket name is `my-bucket`, and your path prefix is `build-log`, then acceptable formats are `my-bucket/build-log` or `arn:aws:s3:::my-bucket/build-log`. |
| `encryptionDisabled` | boolean | no |  | Set to true if you do not want your S3 build log output encrypted. By default S3 build logs are encrypted. |
| `bucketOwnerAccess` | [BucketOwnerAccess](shapes-1.md#bucketowneraccess) | no |  |  |

### S3ReportExportConfig

- Kind: structure
- Information about the S3 bucket where the raw data of a report are exported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucket` | string | no | length 1.. | The name of the S3 bucket where the raw data of a report are exported. |
| `bucketOwner` | string | no |  | The Amazon Web Services account identifier of the owner of the Amazon S3 bucket. This allows report data to be exported to an Amazon S3 bucket that is owned by an account other than the account running the build. |
| `path` | string | no |  | The path to the exported report's raw data results. |
| `packaging` | [ReportPackagingType](shapes-1.md#reportpackagingtype) | no |  | The type of build output artifact to create. Valid values include:<br>- `NONE`: CodeBuild creates the raw data in the output bucket. This is the default if packaging is not specified.<br>- `ZIP`: CodeBuild creates a ZIP file with the raw data in the output bucket. |
| `encryptionKey` | string | no | length 1.. | The encryption key for the report's encrypted raw data. |
| `encryptionDisabled` | boolean | no |  | A boolean value that specifies if the results of a report are encrypted. |

### SSMSession

- Kind: structure
- Contains information about the Session Manager session.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sessionId` | string | no |  | The ID of the session. |
| `tokenValue` | string | no |  | An encrypted token value containing session and caller information. |
| `streamUrl` | string | no |  | A URL back to SSM Agent on the managed node that the Session Manager client uses to send commands and receive output from the node. |

### SandboxSession

- Kind: structure
- Contains information about the sandbox session.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 1.. | The ID of the sandbox session. |
| `status` | string | no |  | The status of the sandbox session. |
| `startTime` | timestamp | no |  | When the sandbox session started, expressed in Unix time format. |
| `endTime` | timestamp | no |  | When the sandbox session ended, expressed in Unix time format. |
| `currentPhase` | string | no |  | The current phase for the sandbox. |
| `phases` | list<[SandboxSessionPhase](shapes-1.md#sandboxsessionphase)> | no |  | An array of `SandboxSessionPhase` objects. |
| `resolvedSourceVersion` | string | no | length 1.. | An identifier for the version of this sandbox's source code. |
| `logs` | [LogsLocation](shapes-1.md#logslocation) | no |  |  |
| `networkInterface` | [NetworkInterface](shapes-1.md#networkinterface) | no |  |  |

### SandboxSessionPhase

- Kind: structure
- Contains information about the sandbox phase.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `phaseType` | string | no |  | The name of the sandbox phase. |
| `phaseStatus` | [StatusType](shapes-1.md#statustype) | no |  | The current status of the sandbox phase. Valid values include:<br>FAILED<br>The sandbox phase failed.<br>FAULT<br>The sandbox phase faulted.<br>IN_PROGRESS<br>The sandbox phase is still in progress.<br>STOPPED<br>The sandbox phase stopped.<br>SUCCEEDED<br>The sandbox phase succeeded.<br>TIMED_OUT<br>The sandbox phase timed out. |
| `startTime` | timestamp | no |  | When the sandbox phase started, expressed in Unix time format. |
| `endTime` | timestamp | no |  | When the sandbox phase ended, expressed in Unix time format. |
| `durationInSeconds` | long | no |  | How long, in seconds, between the starting and ending times of the sandbox's phase. |
| `contexts` | list<[PhaseContext](shapes-1.md#phasecontext)> | no |  | An array of `PhaseContext` objects. |

### ScalingConfigurationInput

- Kind: structure
- The scaling configuration input of a compute fleet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scalingType` | [FleetScalingType](shapes-1.md#fleetscalingtype) | no |  | The scaling type for a compute fleet. |
| `targetTrackingScalingConfigs` | list<[TargetTrackingScalingConfiguration](shapes-1.md#targettrackingscalingconfiguration)> | no |  | A list of `TargetTrackingScalingConfiguration` objects. |
| `maxCapacity` | integer | no |  | The maximum number of instances in the ﬂeet when auto-scaling. |

### ScalingConfigurationOutput

- Kind: structure
- The scaling configuration output of a compute fleet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scalingType` | [FleetScalingType](shapes-1.md#fleetscalingtype) | no |  | The scaling type for a compute fleet. |
| `targetTrackingScalingConfigs` | list<[TargetTrackingScalingConfiguration](shapes-1.md#targettrackingscalingconfiguration)> | no |  | A list of `TargetTrackingScalingConfiguration` objects. |
| `maxCapacity` | integer | no |  | The maximum number of instances in the ﬂeet when auto-scaling. |
| `desiredCapacity` | integer | no |  | The desired number of instances in the ﬂeet when auto-scaling. |

### ServerType

- Kind: enum

| Value | Description |
|---|---|
| `GITHUB` |  |
| `BITBUCKET` |  |
| `GITHUB_ENTERPRISE` |  |
| `GITLAB` |  |
| `GITLAB_SELF_MANAGED` |  |

### SharedResourceSortByType

- Kind: enum

| Value | Description |
|---|---|
| `ARN` |  |
| `MODIFIED_TIME` |  |

### SortOrderType

- Kind: enum

| Value | Description |
|---|---|
| `ASCENDING` |  |
| `DESCENDING` |  |

### SourceAuth

- Kind: structure
- Information about the authorization settings for CodeBuild to access the source code to be built.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [SourceAuthType](shapes-1.md#sourceauthtype) | yes |  | The authorization type to use. Valid options are OAUTH, CODECONNECTIONS, or SECRETS_MANAGER. |
| `resource` | string | no |  | The resource value that applies to the specified authorization type. |

### SourceAuthType

- Kind: enum

| Value | Description |
|---|---|
| `OAUTH` |  |
| `CODECONNECTIONS` |  |
| `SECRETS_MANAGER` |  |

### SourceCredentialsInfo

- Kind: structure
- Information about the credentials for a GitHub, GitHub Enterprise, GitLab, GitLab Self Managed, or Bitbucket repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | length 1.. | The Amazon Resource Name (ARN) of the token. |
| `serverType` | [ServerType](shapes-1.md#servertype) | no |  | The type of source provider. The valid options are GITHUB, GITHUB_ENTERPRISE, GITLAB, GITLAB_SELF_MANAGED, or BITBUCKET. |
| `authType` | [AuthType](shapes-1.md#authtype) | no |  | The type of authentication used by the credentials. Valid options are OAUTH, BASIC_AUTH, PERSONAL_ACCESS_TOKEN, CODECONNECTIONS, or SECRETS_MANAGER. |
| `resource` | string | no |  | The connection ARN if your authType is CODECONNECTIONS or SECRETS_MANAGER. |

### SourceType

- Kind: enum

| Value | Description |
|---|---|
| `CODECOMMIT` |  |
| `CODEPIPELINE` |  |
| `GITHUB` |  |
| `GITLAB` |  |
| `GITLAB_SELF_MANAGED` |  |
| `S3` |  |
| `BITBUCKET` |  |
| `GITHUB_ENTERPRISE` |  |
| `NO_SOURCE` |  |

### StatusType

- Kind: enum

| Value | Description |
|---|---|
| `SUCCEEDED` |  |
| `FAILED` |  |
| `FAULT` |  |
| `TIMED_OUT` |  |
| `IN_PROGRESS` |  |
| `STOPPED` |  |

### Tag

- Kind: structure
- A tag, consisting of a key and a value.<br>This tag is available for use by Amazon Web Services services that support tags in CodeBuild.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | no | length 1..127; pattern `^([\p{L}\p{Z}\p{N}_.:/=@+\-]*)$` | The tag's key. |
| `value` | string | no | length 0..255; pattern `^([\p{L}\p{Z}\p{N}_.:/=@+\-]*)$` | The tag's value. |

### TargetTrackingScalingConfiguration

- Kind: structure
- Defines when a new instance is auto-scaled into the compute fleet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `metricType` | [FleetScalingMetricType](shapes-1.md#fleetscalingmetrictype) | no |  | The metric type to determine auto-scaling. |
| `targetValue` | double | no |  | The value of `metricType` when to start scaling. |

### TestCase

- Kind: structure
- Information about a test case created using a framework such as NUnit or Cucumber. A test case might be a unit test or a configuration test.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `reportArn` | string | no | length 1.. | The ARN of the report to which the test case belongs. |
| `testRawDataPath` | string | no |  | The path to the raw data file that contains the test result. |
| `prefix` | string | no |  | A string that is applied to a series of related test cases. CodeBuild generates the prefix. The prefix depends on the framework used to generate the tests. |
| `name` | string | no |  | The name of the test case. |
| `status` | string | no |  | The status returned by the test case after it was run. Valid statuses are `SUCCEEDED`, `FAILED`, `ERROR`, `SKIPPED`, and `UNKNOWN`. |
| `durationInNanoSeconds` | long | no |  | The number of nanoseconds it took to run this test case. |
| `message` | string | no |  | A message associated with a test case. For example, an error message or stack trace. |
| `expired` | timestamp | no |  | The date and time a test case expires. A test case expires 30 days after it is created. An expired test case is not available to view in CodeBuild. |
| `testSuiteName` | string | no |  | The name of the test suite that the test case is a part of. |

### TestCaseFilter

- Kind: structure
- A filter used to return specific types of test cases. In order to pass the filter, the report must meet all of the filter properties.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | string | no |  | The status used to filter test cases. A `TestCaseFilter` can have one status. Valid values are:<br>- `SUCCEEDED`<br>- `FAILED`<br>- `ERROR`<br>- `SKIPPED`<br>- `UNKNOWN` |
| `keyword` | string | no |  | A keyword that is used to filter on the `name` or the `prefix` of the test cases. Only test cases where the keyword is a substring of the `name` or the `prefix` will be returned. |

### TestReportSummary

- Kind: structure
- Information about a test report.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `total` | integer | yes |  | The number of test cases in this `TestReportSummary`. The total includes truncated test cases. |
| `statusCounts` | map<string, integer> | yes |  | A map that contains the number of each type of status returned by the test results in this `TestReportSummary`. |
| `durationInNanoSeconds` | long | yes |  | The number of nanoseconds it took to run all of the test cases in this report. |

### VpcConfig

- Kind: structure
- Information about the VPC configuration that CodeBuild accesses.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `vpcId` | string | no | length 1.. | The ID of the Amazon VPC. |
| `subnets` | list<string> | no | length 0..16 | A list of one or more subnet IDs in your Amazon VPC. |
| `securityGroupIds` | list<string> | no | length 0..5 | A list of one or more security groups IDs in your Amazon VPC. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/codebuild/service/2016-10-06/codebuild-2016-10-06.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
