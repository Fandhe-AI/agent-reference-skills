---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/codebuild/service/2016-10-06/codebuild-2016-10-06.json
---

# AWS CodeBuild data types (codebuild) (part 2/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `codebuild`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/codebuild/service/2016-10-06/codebuild-2016-10-06.json#L10842-L10864 (shape `WebhookBuildType`, lines 10842-10864 of the model file, verbatim):

```json
    "com.amazonaws.codebuild#WebhookBuildType": {
      "type": "enum",
      "members": {
        "BUILD": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "BUILD"
          }
        },
        "BUILD_BATCH": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "BUILD_BATCH"
          }
        },
        "RUNNER_BUILDKITE_BUILD": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "RUNNER_BUILDKITE_BUILD"
          }
        }
      }
    },
```

## Options / Props

### BuildBatch

- Kind: structure
- Contains information about a batch build.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 1.. | The identifier of the batch build. |
| `arn` | string | no | length 1.. | The ARN of the batch build. |
| `startTime` | timestamp | no |  | The date and time that the batch build started. |
| `endTime` | timestamp | no |  | The date and time that the batch build ended. |
| `currentPhase` | string | no |  | The current phase of the batch build. |
| `buildBatchStatus` | [StatusType](shapes-1.md#statustype) | no |  | The status of the batch build. |
| `sourceVersion` | string | no | length 1.. | The identifier of the version of the source code to be built. |
| `resolvedSourceVersion` | string | no | length 1.. | The identifier of the resolved version of this batch build's source code.<br>- For CodeCommit, GitHub, GitHub Enterprise, and BitBucket, the commit ID.<br>- For CodePipeline, the source revision provided by CodePipeline.<br>- For Amazon S3, this does not apply. |
| `projectName` | string | no | length 1.. | The name of the batch build project. |
| `phases` | list<[BuildBatchPhase](shapes-1.md#buildbatchphase)> | no |  | An array of `BuildBatchPhase` objects the specify the phases of the batch build. |
| `source` | [ProjectSource](shapes-1.md#projectsource) | no |  |  |
| `secondarySources` | list<[ProjectSource](shapes-1.md#projectsource)> | no | length 0..12 | An array of `ProjectSource` objects that define the sources for the batch build. |
| `secondarySourceVersions` | list<[ProjectSourceVersion](shapes-1.md#projectsourceversion)> | no | length 0..12 | An array of `ProjectSourceVersion` objects. Each `ProjectSourceVersion` must be one of:<br>- For CodeCommit: the commit ID, branch, or Git tag to use.<br>- For GitHub: the commit ID, pull request ID, branch name, or tag name that corresponds to the version of the source code you want to build. If a pull request ID is specified, it must use the format `pr/pull-request-ID` (for example, `pr/25`). If a branch name is specified, the branch's HEAD commit ID is used. If not specified, the default branch's HEAD commit ID is used.<br>- For Bitbucket: the commit ID, branch name, or tag name that corresponds to the version of the source code you want to build. If a branch name is specified, the branch's HEAD commit ID is used. If not specified, the default branch's HEAD commit ID is used.<br>- For Amazon S3: the version ID of the object that represents the build input ZIP file to use. |
| `artifacts` | [BuildArtifacts](shapes-1.md#buildartifacts) | no |  | A `BuildArtifacts` object the defines the build artifacts for this batch build. |
| `secondaryArtifacts` | list<[BuildArtifacts](shapes-1.md#buildartifacts)> | no | length 0..12 | An array of `BuildArtifacts` objects the define the build artifacts for this batch build. |
| `cache` | [ProjectCache](shapes-1.md#projectcache) | no |  |  |
| `environment` | [ProjectEnvironment](shapes-1.md#projectenvironment) | no |  |  |
| `serviceRole` | string | no | length 1.. | The name of a service role used for builds in the batch. |
| `logConfig` | [LogsConfig](shapes-1.md#logsconfig) | no |  |  |
| `buildTimeoutInMinutes` | integer | no |  | Specifies the maximum amount of time, in minutes, that the build in a batch must be completed in. |
| `queuedTimeoutInMinutes` | integer | no |  | Specifies the amount of time, in minutes, that the batch build is allowed to be queued before it times out. |
| `complete` | boolean | no | model default `false` | Indicates if the batch build is complete. |
| `initiator` | string | no |  | The entity that started the batch build. Valid values include:<br>- If CodePipeline started the build, the pipeline's name (for example, `codepipeline/my-demo-pipeline`).<br>- If a user started the build, the user's name.<br>- If the Jenkins plugin for CodeBuild started the build, the string `CodeBuild-Jenkins-Plugin`. |
| `vpcConfig` | [VpcConfig](shapes-1.md#vpcconfig) | no |  |  |
| `encryptionKey` | string | no | length 1.. | The Key Management Service customer master key (CMK) to be used for encrypting the batch build output artifacts.<br>Note:<br>You can use a cross-account KMS key to encrypt the build output artifacts if your service role has permission to that key.<br>You can specify either the Amazon Resource Name (ARN) of the CMK or, if available, the CMK's alias (using the format `alias/<alias-name>`). |
| `buildBatchNumber` | long | no |  | The number of the batch build. For each project, the `buildBatchNumber` of its first batch build is `1`. The `buildBatchNumber` of each subsequent batch build is incremented by `1`. If a batch build is deleted, the `buildBatchNumber` of other batch builds does not change. |
| `fileSystemLocations` | list<[ProjectFileSystemLocation](shapes-1.md#projectfilesystemlocation)> | no |  | An array of `ProjectFileSystemLocation` objects for the batch build project. A `ProjectFileSystemLocation` object specifies the `identifier`, `location`, `mountOptions`, `mountPoint`, and `type` of a file system created using Amazon Elastic File System. |
| `buildBatchConfig` | [ProjectBuildBatchConfig](shapes-1.md#projectbuildbatchconfig) | no |  |  |
| `buildGroups` | list<[BuildGroup](shapes-1.md#buildgroup)> | no |  | An array of `BuildGroup` objects that define the build groups for the batch build. |
| `debugSessionEnabled` | boolean | no |  | Specifies if session debugging is enabled for this batch build. For more information, see [Viewing a running build in Session Manager](https://docs.aws.amazon.com/codebuild/latest/userguide/session-manager.html). Batch session debugging is not supported for matrix batch builds. |
| `reportArns` | list<string> | no |  | An array that contains the ARNs of reports created by merging reports from builds associated with this batch build. |

### Fleet

- Kind: structure
- A set of dedicated instances for your build environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | length 1.. | The ARN of the compute fleet. |
| `name` | string | no | length 2..128; pattern `^[A-Za-z0-9][A-Za-z0-9\-_]{1,127}$` | The name of the compute fleet. |
| `id` | string | no | length 1.. | The ID of the compute fleet. |
| `created` | timestamp | no |  | The time at which the compute fleet was created. |
| `lastModified` | timestamp | no |  | The time at which the compute fleet was last modified. |
| `status` | [FleetStatus](shapes-1.md#fleetstatus) | no |  | The status of the compute fleet. |
| `baseCapacity` | integer | no |  | The initial number of machines allocated to the compute ﬂeet, which deﬁnes the number of builds that can run in parallel. |
| `environmentType` | [EnvironmentType](shapes-1.md#environmenttype) | no |  | The environment type of the compute fleet.<br>- The environment type `ARM_CONTAINER` is available only in regions US East (N. Virginia), US East (Ohio), US West (Oregon), EU (Ireland), Asia Pacific (Mumbai), Asia Pacific (Tokyo), Asia Pacific (Singapore), Asia Pacific (Sydney), EU (Frankfurt), and South America (São Paulo).<br>- The environment type `ARM_EC2` is available only in regions US East (N. Virginia), US East (Ohio), US West (Oregon), EU (Ireland), EU (Frankfurt), Asia Pacific (Tokyo), Asia Pacific (Singapore), Asia Pacific (Sydney), South America (São Paulo), and Asia Pacific (Mumbai).<br>- The environment type `LINUX_CONTAINER` is available only in regions US East (N. Virginia), US East (Ohio), US West (Oregon), EU (Ireland), EU (Frankfurt), Asia Pacific (Tokyo), Asia Pacific (Singapore), Asia Pacific (Sydney), South America (São Paulo), and Asia Pacific (Mumbai).<br>- The environment type `LINUX_EC2` is available only in regions US East (N. Virginia), US East (Ohio), US West (Oregon), EU (Ireland), EU (Frankfurt), Asia Pacific (Tokyo), Asia Pacific (Singapore), Asia Pacific (Sydney), South America (São Paulo), and Asia Pacific (Mumbai).<br>- The environment type `LINUX_GPU_CONTAINER` is available only in regions US East (N. Virginia), US East (Ohio), US West (Oregon), EU (Ireland), EU (Frankfurt), Asia Pacific (Tokyo), and Asia Pacific (Sydney).<br>- The environment type `MAC_ARM` is available for Medium fleets only in regions US East (N. Virginia), US East (Ohio), US West (Oregon), Asia Pacific (Sydney), and EU (Frankfurt)<br>- The environment type `MAC_ARM` is available for Large fleets only in regions US East (N. Virginia), US East (Ohio), US West (Oregon), and Asia Pacific (Sydney).<br>- The environment type `WINDOWS_EC2` is available only in regions US East (N. Virginia), US East (Ohio), US West (Oregon), EU (Ireland), EU (Frankfurt), Asia Pacific (Tokyo), Asia Pacific (Singapore), Asia Pacific (Sydney), South America (São Paulo), and Asia Pacific (Mumbai).<br>- The environment type `WINDOWS_SERVER_2019_CONTAINER` is available only in regions US East (N. Virginia), US East (Ohio), US West (Oregon), Asia Pacific (Sydney), Asia Pacific (Tokyo), Asia Pacific (Mumbai) and EU (Ireland).<br>- The environment type `WINDOWS_SERVER_2022_CONTAINER` is available only in regions US East (N. Virginia), US East (Ohio), US West (Oregon), EU (Ireland), EU (Frankfurt), Asia Pacific (Sydney), Asia Pacific (Singapore), Asia Pacific (Tokyo), South America (São Paulo) and Asia Pacific (Mumbai).<br>For more information, see [Build environment compute types](https://docs.aws.amazon.com/codebuild/latest/userguide/build-env-ref-compute-types.html) in the CodeBuild user guide. |
| `computeType` | [ComputeType](shapes-1.md#computetype) | no |  | Information about the compute resources the compute fleet uses. Available values include:<br>- `ATTRIBUTE_BASED_COMPUTE`: Specify the amount of vCPUs, memory, disk space, and the type of machine.<br>Note:<br>If you use `ATTRIBUTE_BASED_COMPUTE`, you must define your attributes by using `computeConfiguration`. CodeBuild will select the cheapest instance that satisfies your specified attributes. For more information, see [Reserved capacity environment types](https://docs.aws.amazon.com/codebuild/latest/userguide/build-env-ref-compute-types.html#environment-reserved-capacity.types) in the CodeBuild User Guide.<br>- `CUSTOM_INSTANCE_TYPE`: Specify the instance type for your compute fleet. For a list of supported instance types, see [Supported instance families](https://docs.aws.amazon.com/codebuild/latest/userguide/build-env-ref-compute-types.html#environment-reserved-capacity.instance-types) in the CodeBuild User Guide.<br>- `BUILD_GENERAL1_SMALL`: Use up to 4 GiB memory and 2 vCPUs for builds.<br>- `BUILD_GENERAL1_MEDIUM`: Use up to 8 GiB memory and 4 vCPUs for builds.<br>- `BUILD_GENERAL1_LARGE`: Use up to 16 GiB memory and 8 vCPUs for builds, depending on your environment type.<br>- `BUILD_GENERAL1_XLARGE`: Use up to 72 GiB memory and 36 vCPUs for builds, depending on your environment type.<br>- `BUILD_GENERAL1_2XLARGE`: Use up to 144 GiB memory, 72 vCPUs, and 824 GB of SSD storage for builds. This compute type supports Docker images up to 100 GB uncompressed.<br>- `BUILD_LAMBDA_1GB`: Use up to 1 GiB memory for builds. Only available for environment type `LINUX_LAMBDA_CONTAINER` and `ARM_LAMBDA_CONTAINER`.<br>- `BUILD_LAMBDA_2GB`: Use up to 2 GiB memory for builds. Only available for environment type `LINUX_LAMBDA_CONTAINER` and `ARM_LAMBDA_CONTAINER`.<br>- `BUILD_LAMBDA_4GB`: Use up to 4 GiB memory for builds. Only available for environment type `LINUX_LAMBDA_CONTAINER` and `ARM_LAMBDA_CONTAINER`.<br>- `BUILD_LAMBDA_8GB`: Use up to 8 GiB memory for builds. Only available for environment type `LINUX_LAMBDA_CONTAINER` and `ARM_LAMBDA_CONTAINER`.<br>- `BUILD_LAMBDA_10GB`: Use up to 10 GiB memory for builds. Only available for environment type `LINUX_LAMBDA_CONTAINER` and `ARM_LAMBDA_CONTAINER`.<br>If you use `BUILD_GENERAL1_SMALL`:<br>- For environment type `LINUX_CONTAINER`, you can use up to 4 GiB memory and 2 vCPUs for builds.<br>- For environment type `LINUX_GPU_CONTAINER`, you can use up to 16 GiB memory, 4 vCPUs, and 1 NVIDIA A10G Tensor Core GPU for builds.<br>- For environment type `ARM_CONTAINER`, you can use up to 4 GiB memory and 2 vCPUs on ARM-based processors for builds.<br>If you use `BUILD_GENERAL1_LARGE`:<br>- For environment type `LINUX_CONTAINER`, you can use up to 16 GiB memory and 8 vCPUs for builds.<br>- For environment type `LINUX_GPU_CONTAINER`, you can use up to 255 GiB memory, 32 vCPUs, and 4 NVIDIA Tesla V100 GPUs for builds.<br>- For environment type `ARM_CONTAINER`, you can use up to 16 GiB memory and 8 vCPUs on ARM-based processors for builds.<br>For more information, see [On-demand environment types](https://docs.aws.amazon.com/codebuild/latest/userguide/build-env-ref-compute-types.html#environment.types) in the CodeBuild User Guide. |
| `computeConfiguration` | [ComputeConfiguration](shapes-1.md#computeconfiguration) | no |  | The compute configuration of the compute fleet. This is only required if `computeType` is set to `ATTRIBUTE_BASED_COMPUTE` or `CUSTOM_INSTANCE_TYPE`. |
| `scalingConfiguration` | [ScalingConfigurationOutput](shapes-1.md#scalingconfigurationoutput) | no |  | The scaling configuration of the compute fleet. |
| `overflowBehavior` | [FleetOverflowBehavior](shapes-1.md#fleetoverflowbehavior) | no |  | The compute fleet overflow behavior.<br>- For overflow behavior `QUEUE`, your overflow builds need to wait on the existing fleet instance to become available.<br>- For overflow behavior `ON_DEMAND`, your overflow builds run on CodeBuild on-demand.<br>Note:<br>If you choose to set your overflow behavior to on-demand while creating a VPC-connected fleet, make sure that you add the required VPC permissions to your project service role. For more information, see [Example policy statement to allow CodeBuild access to Amazon Web Services services required to create a VPC network interface](https://docs.aws.amazon.com/codebuild/latest/userguide/auth-and-access-control-iam-identity-based-access-control.html#customer-managed-policies-example-create-vpc-network-interface). |
| `vpcConfig` | [VpcConfig](shapes-1.md#vpcconfig) | no |  |  |
| `proxyConfiguration` | [ProxyConfiguration](shapes-1.md#proxyconfiguration) | no |  | The proxy configuration of the compute fleet. |
| `imageId` | string | no | length 1.. | The Amazon Machine Image (AMI) of the compute fleet. |
| `fleetServiceRole` | string | no | length 1.. | The service role associated with the compute fleet. For more information, see [Allow a user to add a permission policy for a fleet service role](https://docs.aws.amazon.com/codebuild/latest/userguide/auth-and-access-control-iam-identity-based-access-control.html#customer-managed-policies-example-permission-policy-fleet-service-role.html) in the CodeBuild User Guide. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..50 | A list of tag key and value pairs associated with this compute fleet.<br>These tags are available for use by Amazon Web Services services that support CodeBuild build project tags. |

### Project

- Kind: structure
- Information about a build project.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 2..150; pattern `^[A-Za-z0-9][A-Za-z0-9\-_]{1,149}$` | The name of the build project. |
| `arn` | string | no |  | The Amazon Resource Name (ARN) of the build project. |
| `description` | string | no | length 0..255 | A description that makes the build project easy to identify. |
| `source` | [ProjectSource](shapes-1.md#projectsource) | no |  | Information about the build input source code for this build project. |
| `secondarySources` | list<[ProjectSource](shapes-1.md#projectsource)> | no | length 0..12 | An array of `ProjectSource` objects. |
| `sourceVersion` | string | no |  | A version of the build input to be built for this project. If not specified, the latest version is used. If specified, it must be one of:<br>- For CodeCommit: the commit ID, branch, or Git tag to use.<br>- For GitHub: the commit ID, pull request ID, branch name, or tag name that corresponds to the version of the source code you want to build. If a pull request ID is specified, it must use the format `pr/pull-request-ID` (for example `pr/25`). If a branch name is specified, the branch's HEAD commit ID is used. If not specified, the default branch's HEAD commit ID is used.<br>- For GitLab: the commit ID, branch, or Git tag to use.<br>- For Bitbucket: the commit ID, branch name, or tag name that corresponds to the version of the source code you want to build. If a branch name is specified, the branch's HEAD commit ID is used. If not specified, the default branch's HEAD commit ID is used.<br>- For Amazon S3: the version ID of the object that represents the build input ZIP file to use.<br>If `sourceVersion` is specified at the build level, then that version takes precedence over this `sourceVersion` (at the project level).<br>For more information, see [Source Version Sample with CodeBuild](https://docs.aws.amazon.com/codebuild/latest/userguide/sample-source-version.html) in the CodeBuild User Guide. |
| `secondarySourceVersions` | list<[ProjectSourceVersion](shapes-1.md#projectsourceversion)> | no | length 0..12 | An array of `ProjectSourceVersion` objects. If `secondarySourceVersions` is specified at the build level, then they take over these `secondarySourceVersions` (at the project level). |
| `artifacts` | [ProjectArtifacts](shapes-1.md#projectartifacts) | no |  | Information about the build output artifacts for the build project. |
| `secondaryArtifacts` | list<[ProjectArtifacts](shapes-1.md#projectartifacts)> | no | length 0..12 | An array of `ProjectArtifacts` objects. |
| `cache` | [ProjectCache](shapes-1.md#projectcache) | no |  | Information about the cache for the build project. |
| `environment` | [ProjectEnvironment](shapes-1.md#projectenvironment) | no |  | Information about the build environment for this build project. |
| `serviceRole` | string | no | length 1.. | The ARN of the IAM role that enables CodeBuild to interact with dependent Amazon Web Services services on behalf of the Amazon Web Services account. |
| `timeoutInMinutes` | integer | no | range 5..2160 | How long, in minutes, from 5 to 2160 (36 hours), for CodeBuild to wait before timing out any related build that did not get marked as completed. The default is 60 minutes. |
| `queuedTimeoutInMinutes` | integer | no | range 5..480 | The number of minutes a build is allowed to be queued before it times out. |
| `encryptionKey` | string | no | length 1.. | The Key Management Service customer master key (CMK) to be used for encrypting the build output artifacts.<br>Note:<br>You can use a cross-account KMS key to encrypt the build output artifacts if your service role has permission to that key.<br>You can specify either the Amazon Resource Name (ARN) of the CMK or, if available, the CMK's alias (using the format `alias/<alias-name>`). If you don't specify a value, CodeBuild uses the managed CMK for Amazon Simple Storage Service (Amazon S3). |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..50 | A list of tag key and value pairs associated with this build project.<br>These tags are available for use by Amazon Web Services services that support CodeBuild build project tags. |
| `created` | timestamp | no |  | When the build project was created, expressed in Unix time format. |
| `lastModified` | timestamp | no |  | When the build project's settings were last modified, expressed in Unix time format. |
| `webhook` | [Webhook](shapes-2.md#webhook) | no |  | Information about a webhook that connects repository events to a build project in CodeBuild. |
| `vpcConfig` | [VpcConfig](shapes-1.md#vpcconfig) | no |  | Information about the VPC configuration that CodeBuild accesses. |
| `badge` | [ProjectBadge](shapes-1.md#projectbadge) | no |  | Information about the build badge for the build project. |
| `logsConfig` | [LogsConfig](shapes-1.md#logsconfig) | no |  | Information about logs for the build project. A project can create logs in CloudWatch Logs, an S3 bucket, or both. |
| `fileSystemLocations` | list<[ProjectFileSystemLocation](shapes-1.md#projectfilesystemlocation)> | no |  | An array of `ProjectFileSystemLocation` objects for a CodeBuild build project. A `ProjectFileSystemLocation` object specifies the `identifier`, `location`, `mountOptions`, `mountPoint`, and `type` of a file system created using Amazon Elastic File System. |
| `buildBatchConfig` | [ProjectBuildBatchConfig](shapes-1.md#projectbuildbatchconfig) | no |  | A ProjectBuildBatchConfig object that defines the batch build options for the project. |
| `concurrentBuildLimit` | integer | no |  | The maximum number of concurrent builds that are allowed for this project.<br>New builds are only started if the current number of builds is less than or equal to this limit. If the current build count meets this limit, new builds are throttled and are not run. |
| `projectVisibility` | [ProjectVisibilityType](shapes-1.md#projectvisibilitytype) | no |  |  |
| `publicProjectAlias` | string | no | length 1.. | Contains the project identifier used with the public build APIs. |
| `resourceAccessRole` | string | no | length 1.. | The ARN of the IAM role that enables CodeBuild to access the CloudWatch Logs and Amazon S3 artifacts for the project's builds. |
| `autoRetryLimit` | integer | no |  | The maximum number of additional automatic retries after a failed build. For example, if the auto-retry limit is set to 2, CodeBuild will call the `RetryBuild` API to automatically retry your build for up to 2 additional times. |

### Sandbox

- Kind: structure
- Contains sandbox information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 1.. | The ID of the sandbox. |
| `arn` | string | no | length 1.. | The ARN of the sandbox. |
| `projectName` | string | no | length 1.. | The CodeBuild project name. |
| `requestTime` | timestamp | no |  | When the sandbox process was initially requested, expressed in Unix time format. |
| `startTime` | timestamp | no |  | When the sandbox process started, expressed in Unix time format. |
| `endTime` | timestamp | no |  | When the sandbox process ended, expressed in Unix time format. |
| `status` | string | no |  | The status of the sandbox. |
| `source` | [ProjectSource](shapes-1.md#projectsource) | no |  |  |
| `sourceVersion` | string | no | length 1.. | Any version identifier for the version of the sandbox to be built. |
| `secondarySources` | list<[ProjectSource](shapes-1.md#projectsource)> | no | length 0..12 | An array of `ProjectSource` objects. |
| `secondarySourceVersions` | list<[ProjectSourceVersion](shapes-1.md#projectsourceversion)> | no | length 0..12 | An array of `ProjectSourceVersion` objects. |
| `environment` | [ProjectEnvironment](shapes-1.md#projectenvironment) | no |  |  |
| `fileSystemLocations` | list<[ProjectFileSystemLocation](shapes-1.md#projectfilesystemlocation)> | no |  | An array of `ProjectFileSystemLocation` objects for a CodeBuild build project. A `ProjectFileSystemLocation` object specifies the `identifier`, `location`, `mountOptions`, `mountPoint`, and `type` of a file system created using Amazon Elastic File System. |
| `timeoutInMinutes` | integer | no |  | How long, in minutes, from 5 to 2160 (36 hours), for CodeBuild to wait before timing out this sandbox if it does not get marked as completed. |
| `queuedTimeoutInMinutes` | integer | no |  | The number of minutes a sandbox is allowed to be queued before it times out. |
| `vpcConfig` | [VpcConfig](shapes-1.md#vpcconfig) | no |  |  |
| `logConfig` | [LogsConfig](shapes-1.md#logsconfig) | no |  |  |
| `encryptionKey` | string | no | length 1.. | The Key Management Service customer master key (CMK) to be used for encrypting the sandbox output artifacts. |
| `serviceRole` | string | no | length 1.. | The name of a service role used for this sandbox. |
| `currentSession` | [SandboxSession](shapes-1.md#sandboxsession) | no |  | The current session for the sandbox. |

### ScopeConfiguration

- Kind: structure
- Contains configuration information about the scope for a webhook.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name of either the group, enterprise, or organization that will send webhook events to CodeBuild, depending on the type of webhook. |
| `domain` | string | no |  | The domain of the GitHub Enterprise organization or the GitLab Self Managed group. Note that this parameter is only required if your project's source type is GITHUB_ENTERPRISE or GITLAB_SELF_MANAGED. |
| `scope` | [WebhookScopeType](shapes-2.md#webhookscopetype) | yes |  | The type of scope for a GitHub or GitLab webhook. The scope default is GITHUB_ORGANIZATION. |

### Webhook

- Kind: structure
- Information about a webhook that connects repository events to a build project in CodeBuild.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `url` | string | no | length 1.. | The URL to the webhook. |
| `payloadUrl` | string | no | length 1.. | The CodeBuild endpoint where webhook events are sent. |
| `secret` | string | no | length 1.. | The secret token of the associated repository.<br>Note:<br>A Bitbucket webhook does not support `secret`. |
| `branchFilter` | string | no |  | A regular expression used to determine which repository branches are built when a webhook is triggered. If the name of a branch matches the regular expression, then it is built. If `branchFilter` is empty, then all branches are built.<br>Note:<br>It is recommended that you use `filterGroups` instead of `branchFilter`. |
| `filterGroups` | list<list<[WebhookFilter](shapes-2.md#webhookfilter)>> | no |  | An array of arrays of `WebhookFilter` objects used to determine which webhooks are triggered. At least one `WebhookFilter` in the array must specify `EVENT` as its `type`.<br>For a build to be triggered, at least one filter group in the `filterGroups` array must pass. For a filter group to pass, each of its filters must pass. |
| `buildType` | [WebhookBuildType](shapes-2.md#webhookbuildtype) | no |  | Specifies the type of build this webhook will trigger.<br>Note:<br>`RUNNER_BUILDKITE_BUILD` is only available for `NO_SOURCE` source type projects configured for Buildkite runner builds. For more information about CodeBuild-hosted Buildkite runner builds, see [Tutorial: Configure a CodeBuild-hosted Buildkite runner](https://docs.aws.amazon.com/codebuild/latest/userguide/sample-runner-buildkite.html) in the CodeBuild user guide. |
| `manualCreation` | boolean | no |  | If manualCreation is true, CodeBuild doesn't create a webhook in GitHub and instead returns `payloadUrl` and `secret` values for the webhook. The `payloadUrl` and `secret` values in the output can be used to manually create a webhook within GitHub.<br>Note:<br>manualCreation is only available for GitHub webhooks. |
| `lastModifiedSecret` | timestamp | no |  | A timestamp that indicates the last time a repository's secret token was modified. |
| `scopeConfiguration` | [ScopeConfiguration](shapes-2.md#scopeconfiguration) | no |  | The scope configuration for global or organization webhooks.<br>Note:<br>Global or organization webhooks are only available for GitHub and Github Enterprise webhooks. |
| `status` | [WebhookStatus](shapes-2.md#webhookstatus) | no |  | The status of the webhook. Valid values include:<br>- `CREATING`: The webhook is being created.<br>- `CREATE_FAILED`: The webhook has failed to create.<br>- `ACTIVE`: The webhook has succeeded and is active.<br>- `DELETING`: The webhook is being deleted. |
| `statusMessage` | string | no |  | A message associated with the status of a webhook. |
| `pullRequestBuildPolicy` | [PullRequestBuildPolicy](shapes-1.md#pullrequestbuildpolicy) | no |  |  |

### WebhookBuildType

- Kind: enum

| Value | Description |
|---|---|
| `BUILD` |  |
| `BUILD_BATCH` |  |
| `RUNNER_BUILDKITE_BUILD` |  |

### WebhookFilter

- Kind: structure
- A filter used to determine which webhooks trigger a build.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [WebhookFilterType](shapes-2.md#webhookfiltertype) | yes |  | The type of webhook filter. There are 11 webhook filter types: `EVENT`, `ACTOR_ACCOUNT_ID`, `HEAD_REF`, `BASE_REF`, `FILE_PATH`, `COMMIT_MESSAGE`, `TAG_NAME`, `RELEASE_NAME`, `REPOSITORY_NAME`, `ORGANIZATION_NAME`, and `WORKFLOW_NAME`.<br>- EVENT<br>- A webhook event triggers a build when the provided `pattern` matches one of nine event types: `PUSH`, `PULL_REQUEST_CREATED`, `PULL_REQUEST_UPDATED`, `PULL_REQUEST_CLOSED`, `PULL_REQUEST_REOPENED`, `PULL_REQUEST_MERGED`, `RELEASED`, `PRERELEASED`, and `WORKFLOW_JOB_QUEUED`. The `EVENT` patterns are specified as a comma-separated string. For example, `PUSH, PULL_REQUEST_CREATED, PULL_REQUEST_UPDATED` filters all push, pull request created, and pull request updated events.<br>Note:<br>Types `PULL_REQUEST_REOPENED` and `WORKFLOW_JOB_QUEUED` work with GitHub and GitHub Enterprise only. Types `RELEASED` and `PRERELEASED` work with GitHub only.<br>- ACTOR_ACCOUNT_ID<br>- A webhook event triggers a build when a GitHub, GitHub Enterprise, or Bitbucket account ID matches the regular expression `pattern`.<br>- HEAD_REF<br>- A webhook event triggers a build when the head reference matches the regular expression `pattern`. For example, `refs/heads/branch-name` and `refs/tags/tag-name`.<br>Note:<br>Works with GitHub and GitHub Enterprise push, GitHub and GitHub Enterprise pull request, Bitbucket push, and Bitbucket pull request events.<br>- BASE_REF<br>- A webhook event triggers a build when the base reference matches the regular expression `pattern`. For example, `refs/heads/branch-name`.<br>Note:<br>Works with pull request events only.<br>- FILE_PATH<br>- A webhook triggers a build when the path of a changed file matches the regular expression `pattern`.<br>Note:<br>Works with push and pull request events only.<br>- COMMIT_MESSAGE<br>- A webhook triggers a build when the head commit message matches the regular expression `pattern`.<br>Note:<br>Works with push and pull request events only.<br>- TAG_NAME<br>- A webhook triggers a build when the tag name of the release matches the regular expression `pattern`.<br>Note:<br>Works with `RELEASED` and `PRERELEASED` events only.<br>- RELEASE_NAME<br>- A webhook triggers a build when the release name matches the regular expression `pattern`.<br>Note:<br>Works with `RELEASED` and `PRERELEASED` events only.<br>- REPOSITORY_NAME<br>- A webhook triggers a build when the repository name matches the regular expression `pattern`.<br>Note:<br>Works with GitHub global or organization webhooks only.<br>- ORGANIZATION_NAME<br>- A webhook triggers a build when the organization name matches the regular expression `pattern`.<br>Note:<br>Works with GitHub global webhooks only.<br>- WORKFLOW_NAME<br>- A webhook triggers a build when the workflow name matches the regular expression `pattern`.<br>Note:<br>Works with `WORKFLOW_JOB_QUEUED` events only.<br>Note:<br>For CodeBuild-hosted Buildkite runner builds, WORKFLOW_NAME filters will filter by pipeline name. |
| `pattern` | string | yes |  | For a `WebHookFilter` that uses `EVENT` type, a comma-separated string that specifies one or more events. For example, the webhook filter `PUSH, PULL_REQUEST_CREATED, PULL_REQUEST_UPDATED` allows all push, pull request created, and pull request updated events to trigger a build.<br>For a `WebHookFilter` that uses any of the other filter types, a regular expression pattern. For example, a `WebHookFilter` that uses `HEAD_REF` for its `type` and the pattern `^refs/heads/` triggers a build when the head reference is a branch with a reference name `refs/heads/branch-name`.<br>CodeBuild evaluates filter patterns using [RE2 regular expression syntax](https://github.com/google/re2/wiki/Syntax). RE2 does not support lookahead assertions (`(?=`, `(?!`), lookbehind assertions (`(?<=`, `(?<!`), or backreferences (`\1`). `CreateWebhook` and `UpdateWebhook` requests that include an unsupported pattern fail with an `InvalidInputException`. To trigger builds only on events that do not match a pattern, use a matching pattern with `excludeMatchedPattern` set to `true` instead of negative lookahead. |
| `excludeMatchedPattern` | boolean | no |  | Used to indicate that the `pattern` determines which webhook events do not trigger a build. If true, then a webhook event that does not match the `pattern` triggers a build. If false, then a webhook event that matches the `pattern` triggers a build. |

### WebhookFilterType

- Kind: enum

| Value | Description |
|---|---|
| `EVENT` |  |
| `BASE_REF` |  |
| `HEAD_REF` |  |
| `ACTOR_ACCOUNT_ID` |  |
| `FILE_PATH` |  |
| `COMMIT_MESSAGE` |  |
| `WORKFLOW_NAME` |  |
| `TAG_NAME` |  |
| `RELEASE_NAME` |  |
| `REPOSITORY_NAME` |  |
| `ORGANIZATION_NAME` |  |

### WebhookScopeType

- Kind: enum

| Value | Description |
|---|---|
| `GITHUB_ORGANIZATION` |  |
| `GITHUB_GLOBAL` |  |
| `GITLAB_GROUP` |  |

### WebhookStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `CREATE_FAILED` |  |
| `ACTIVE` |  |
| `DELETING` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/codebuild/service/2016-10-06/codebuild-2016-10-06.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
