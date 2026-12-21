---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/elastic-beanstalk/service/2010-12-01/elastic-beanstalk-2010-12-01.json
---

# AWS Elastic Beanstalk data types (elastic-beanstalk)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `elastic-beanstalk`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/elastic-beanstalk/service/2010-12-01/elastic-beanstalk-2010-12-01.json#L2026-L2039 (shape `AutoScalingGroup`, lines 2026-2039 of the model file, verbatim):

```json
    "com.amazonaws.elasticbeanstalk#AutoScalingGroup": {
      "type": "structure",
      "members": {
        "Name": {
          "target": "com.amazonaws.elasticbeanstalk#ResourceId",
          "traits": {
            "smithy.api#documentation": "<p>The name of the <code>AutoScalingGroup</code> . </p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>Describes an Auto Scaling launch configuration.</p>"
      }
    },
```

## Options / Props

### ActionHistoryStatus

- Kind: enum

| Value | Description |
|---|---|
| `Completed` |  |
| `Failed` |  |
| `Unknown` |  |

### ActionStatus

- Kind: enum

| Value | Description |
|---|---|
| `Scheduled` |  |
| `Pending` |  |
| `Running` |  |
| `Unknown` |  |

### ActionType

- Kind: enum

| Value | Description |
|---|---|
| `InstanceRefresh` |  |
| `PlatformUpdate` |  |
| `Unknown` |  |

### AmiArchitecture

- Kind: enum

| Value | Description |
|---|---|
| `x86_64` |  |
| `arm64` |  |

### ApplicationDescription

- Kind: structure
- Describes the properties of an application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationArn` | string | no |  | The Amazon Resource Name (ARN) of the application. |
| `ApplicationName` | string | no | length 1..100 | The name of the application. |
| `Description` | string | no | length 0..200 | User-defined description of the application. |
| `DateCreated` | timestamp | no |  | The date when the application was created. |
| `DateUpdated` | timestamp | no |  | The date when the application was last modified. |
| `Versions` | list<string> | no |  | The names of the versions for this application. |
| `ConfigurationTemplates` | list<string> | no |  | The names of the configuration templates associated with this application. |
| `ResourceLifecycleConfig` | [ApplicationResourceLifecycleConfig](shapes-1.md#applicationresourcelifecycleconfig) | no |  | The lifecycle settings for the application. |

### ApplicationMetrics

- Kind: structure
- Application request metrics for an Elastic Beanstalk environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Duration` | integer | no |  | The amount of time that the metrics cover (usually 10 seconds). For example, you might have 5 requests (`request_count`) within the most recent time slice of 10 seconds (`duration`). |
| `RequestCount` | integer | no | model default `0` | Average number of requests handled by the web server per second over the last 10 seconds. |
| `StatusCodes` | [StatusCodes](shapes-1.md#statuscodes) | no |  | Represents the percentage of requests over the last 10 seconds that resulted in each type of status code response. |
| `Latency` | [Latency](shapes-1.md#latency) | no |  | Represents the average latency for the slowest X percent of requests over the last 10 seconds. Latencies are in seconds with one millisecond resolution. |

### ApplicationResourceLifecycleConfig

- Kind: structure
- The resource lifecycle configuration for an application. Defines lifecycle settings for resources that belong to the application, and the service role that Elastic Beanstalk assumes in order to apply lifecycle settings. The version lifecycle configuration defines lifecycle settings for application versions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceRole` | string | no |  | The ARN of an IAM service role that Elastic Beanstalk has permission to assume.<br>The `ServiceRole` property is required the first time that you provide a `VersionLifecycleConfig` for the application in one of the supporting calls (`CreateApplication` or `UpdateApplicationResourceLifecycle`). After you provide it once, in either one of the calls, Elastic Beanstalk persists the Service Role with the application, and you don't need to specify it again in subsequent `UpdateApplicationResourceLifecycle` calls. You can, however, specify it in subsequent calls to change the Service Role to another value. |
| `VersionLifecycleConfig` | [ApplicationVersionLifecycleConfig](shapes-1.md#applicationversionlifecycleconfig) | no |  | Defines lifecycle settings for application versions. |

### ApplicationVersionDescription

- Kind: structure
- Describes the properties of an application version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationVersionArn` | string | no |  | The Amazon Resource Name (ARN) of the application version. |
| `ApplicationName` | string | no | length 1..100 | The name of the application to which the application version belongs. |
| `Description` | string | no | length 0..200 | The description of the application version. |
| `VersionLabel` | string | no | length 1..100 | A unique identifier for the application version. |
| `SourceBuildInformation` | [SourceBuildInformation](shapes-1.md#sourcebuildinformation) | no |  | If the version's source code was retrieved from CodeCommit, the location of the source code for the application version. |
| `BuildArn` | string | no |  | Reference to the artifact from the CodeBuild build. |
| `SourceBundle` | [S3Location](shapes-1.md#s3location) | no |  | The storage location of the application version's source bundle in Amazon S3. |
| `ImageSource` | [ImageSource](shapes-1.md#imagesource) | no |  | The location of the container image for the application version.<br>For an application version created from an image you provide, this is that image. For one that Elastic Beanstalk builds from your source bundle, Elastic Beanstalk fills this in with the image it pushed after the build succeeds. |
| `ImageBuildConfiguration` | [ImageBuildConfiguration](shapes-1.md#imagebuildconfiguration) | no |  | The settings that Elastic Beanstalk uses to build a container image from the source bundle of the application version. Not present for an application version created from an image you provide. |
| `Process` | boolean | no |  | Indicates whether Elastic Beanstalk pre-processed and validated the environment manifest (`env.yaml`) and configuration files (`*.config` files in the `.ebextensions` folder) in the source bundle of the application version. |
| `DateCreated` | timestamp | no |  | The creation date of the application version. |
| `DateUpdated` | timestamp | no |  | The last modified date of the application version. |
| `Status` | [ApplicationVersionStatus](shapes-1.md#applicationversionstatus) | no |  | The processing status of the application version. Reflects the state of the application version during its creation. Many of the values are only applicable if you specified `True` for the `Process` parameter of the `CreateApplicationVersion` action. The following list describes the possible values.<br>- `Unprocessed` – Application version wasn't pre-processed or validated. Elastic Beanstalk will validate configuration files during deployment of the application version to an environment.<br>- `Processing` – Elastic Beanstalk is currently processing the application version.<br>- `Building` – Application version is currently undergoing an CodeBuild build.<br>- `Processed` – Elastic Beanstalk was successfully pre-processed and validated.<br>- `Failed` – Either the CodeBuild build failed or configuration files didn't pass validation. This application version isn't usable. |

### ApplicationVersionLifecycleConfig

- Kind: structure
- The application version lifecycle settings for an application. Defines the rules that Elastic Beanstalk applies to an application's versions in order to avoid hitting the per-region limit for application versions.<br>When Elastic Beanstalk deletes an application version from its database, you can no longer deploy that version to an environment. The source bundle remains in S3 unless you configure the rule to delete it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxCountRule` | [MaxCountRule](shapes-1.md#maxcountrule) | no |  | Specify a max count rule to restrict the number of application versions that are retained for an application. |
| `MaxAgeRule` | [MaxAgeRule](shapes-1.md#maxagerule) | no |  | Specify a max age rule to restrict the length of time that application versions are retained for an application. |

### ApplicationVersionStatus

- Kind: enum

| Value | Description |
|---|---|
| `Processed` |  |
| `Unprocessed` |  |
| `Failed` |  |
| `Processing` |  |
| `Building` |  |

### ArchitectureType

- Kind: enum

| Value | Description |
|---|---|
| `amd64` |  |
| `arm64` |  |

### AutoScalingGroup

- Kind: structure
- Describes an Auto Scaling launch configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the `AutoScalingGroup` . |

### BuildConfiguration

- Kind: structure
- Settings for an CodeBuild build.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ArtifactName` | string | no |  | The name of the artifact of the CodeBuild build. If provided, Elastic Beanstalk stores the build artifact in the S3 location S3-bucket/resources/application-name/codebuild/codebuild-version-label-artifact-name.zip. If not provided, Elastic Beanstalk stores the build artifact in the S3 location S3-bucket/resources/application-name/codebuild/codebuild-version-label.zip. |
| `CodeBuildServiceRole` | string | yes | pattern `\S` | The Amazon Resource Name (ARN) of the Identity and Access Management (IAM) role that enables CodeBuild to interact with dependent Amazon Web Services service on behalf of the Amazon Web Services account. |
| `ComputeType` | [ComputeType](shapes-1.md#computetype) | no |  | Information about the compute resources the build project will use.<br>- `BUILD_GENERAL1_SMALL: Use up to 3 GB memory and 2 vCPUs for builds`<br>- `BUILD_GENERAL1_MEDIUM: Use up to 7 GB memory and 4 vCPUs for builds`<br>- `BUILD_GENERAL1_LARGE: Use up to 15 GB memory and 8 vCPUs for builds` |
| `Image` | string | yes | pattern `\S` | The ID of the Docker image to use for this build project. |
| `TimeoutInMinutes` | integer | no |  | How long in minutes, from 5 to 480 (8 hours), for CodeBuild to wait until timing out any related build that does not get marked as completed. The default is 60 minutes. |

### Builder

- Kind: structure
- The builder used to build the custom platform.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ARN` | string | no |  | The ARN of the builder. |

### CPUUtilization

- Kind: structure
- CPU utilization metrics for an instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `User` | double | no |  | Percentage of time that the CPU has spent in the `User` state over the last 10 seconds. |
| `Nice` | double | no |  | Available on Linux environments only.<br>Percentage of time that the CPU has spent in the `Nice` state over the last 10 seconds. |
| `System` | double | no |  | Available on Linux environments only.<br>Percentage of time that the CPU has spent in the `System` state over the last 10 seconds. |
| `Idle` | double | no |  | Percentage of time that the CPU has spent in the `Idle` state over the last 10 seconds. |
| `IOWait` | double | no |  | Available on Linux environments only.<br>Percentage of time that the CPU has spent in the `I/O Wait` state over the last 10 seconds. |
| `IRQ` | double | no |  | Available on Linux environments only.<br>Percentage of time that the CPU has spent in the `IRQ` state over the last 10 seconds. |
| `SoftIRQ` | double | no |  | Available on Linux environments only.<br>Percentage of time that the CPU has spent in the `SoftIRQ` state over the last 10 seconds. |
| `Privileged` | double | no |  | Available on Windows environments only.<br>Percentage of time that the CPU has spent in the `Privileged` state over the last 10 seconds. |

### Cluster

- Kind: structure
- Describes the Amazon EKS cluster that an environment runs on.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterArn` | string | no |  | The Amazon Resource Name (ARN) of the Amazon EKS cluster. |

### CodeBuildNotInServiceRegionException

- Kind: structure (error, client, HTTP 400)
- CodeBuild is not available in the specified region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The exception error message. |

### ComputeType

- Kind: enum

| Value | Description |
|---|---|
| `BUILD_GENERAL1_SMALL` |  |
| `BUILD_GENERAL1_MEDIUM` |  |
| `BUILD_GENERAL1_LARGE` |  |

### ConfigurationDeploymentStatus

- Kind: enum

| Value | Description |
|---|---|
| `deployed` |  |
| `pending` |  |
| `failed` |  |

### ConfigurationOptionDescription

- Kind: structure
- Describes the possible values for a configuration option.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Namespace` | string | no |  | A unique namespace identifying the option's associated Amazon Web Services resource. |
| `Name` | string | no |  | The name of the configuration option. |
| `DefaultValue` | string | no |  | The default value for this configuration option. |
| `ChangeSeverity` | string | no |  | An indication of which action is required if the value for this configuration option changes:<br>- `NoInterruption` : There is no interruption to the environment or application availability.<br>- `RestartEnvironment` : The environment is entirely restarted, all A resources are deleted and recreated, and the environment is unavailable during the process.<br>- `RestartApplicationServer` : The environment is available the entire time. However, a short application outage occurs when the application servers on the running Amazon EC2 instances are restarted. |
| `UserDefined` | boolean | no |  | An indication of whether the user defined this configuration option:<br>- `true` : This configuration option was defined by the user. It is a valid choice for specifying if this as an `Option to Remove` when updating configuration settings.<br>- `false` : This configuration was not defined by the user.<br>Constraint: You can remove only `UserDefined` options from a configuration.<br>Valid Values: `true` \| `false` |
| `ValueType` | [ConfigurationOptionValueType](shapes-1.md#configurationoptionvaluetype) | no |  | An indication of which type of values this option has and whether it is allowable to select one or more than one of the possible values:<br>- `Scalar` : Values for this option are a single selection from the possible values, or an unformatted string, or numeric value governed by the `MIN/MAX/Regex` constraints.<br>- `List` : Values for this option are multiple selections from the possible values.<br>- `Boolean` : Values for this option are either `true` or `false` .<br>- `Json` : Values for this option are a JSON representation of a `ConfigDocument`. |
| `ValueOptions` | list<string> | no |  | If specified, values for the configuration option are selected from this list. |
| `MinValue` | integer | no |  | If specified, the configuration option must be a numeric value greater than this value. |
| `MaxValue` | integer | no |  | If specified, the configuration option must be a numeric value less than this value. |
| `MaxLength` | integer | no |  | If specified, the configuration option must be a string value no longer than this value. |
| `Regex` | [OptionRestrictionRegex](shapes-1.md#optionrestrictionregex) | no |  | If specified, the configuration option must be a string value that satisfies this regular expression. |

### ConfigurationOptionSetting

- Kind: structure
- A specification identifying an individual configuration option along with its current value. For a list of possible namespaces and option values, see [Option Values](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/command-options.html) in the Elastic Beanstalk Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceName` | string | no | length 1..256 | A unique resource name for the option setting. Use it for a time–based scaling configuration option. |
| `Namespace` | string | no |  | A unique namespace that identifies the option's associated Amazon Web Services resource. |
| `OptionName` | string | no |  | The name of the configuration option. |
| `Value` | string | no |  | The current value for the configuration option. |

### ConfigurationOptionValueType

- Kind: enum

| Value | Description |
|---|---|
| `Scalar` |  |
| `List` |  |

### ConfigurationSettingsDescription

- Kind: structure
- Describes the settings for a configuration set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SolutionStackName` | string | no |  | The name of the solution stack this configuration set uses. |
| `PlatformArn` | string | no |  | The ARN of the platform version. |
| `ApplicationName` | string | no | length 1..100 | The name of the application associated with this configuration set. |
| `TemplateName` | string | no | length 1..100 | If not `null`, the name of the configuration template for this configuration set. |
| `Description` | string | no | length 0..200 | Describes this configuration set. |
| `EnvironmentName` | string | no | length 4..40 | If not `null`, the name of the environment for this configuration set. |
| `DeploymentStatus` | [ConfigurationDeploymentStatus](shapes-1.md#configurationdeploymentstatus) | no |  | If this configuration set is associated with an environment, the `DeploymentStatus` parameter indicates the deployment status of this configuration set:<br>- `null`: This configuration is not associated with a running environment.<br>- `pending`: This is a draft configuration that is not deployed to the associated environment but is in the process of deploying.<br>- `deployed`: This is the configuration that is currently deployed to the associated running environment.<br>- `failed`: This is a draft configuration that failed to successfully deploy. |
| `DateCreated` | timestamp | no |  | The date (in UTC time) when this configuration set was created. |
| `DateUpdated` | timestamp | no |  | The date (in UTC time) when this configuration set was last modified. |
| `OptionSettings` | list<[ConfigurationOptionSetting](shapes-1.md#configurationoptionsetting)> | no |  | A list of the configuration options and their values in this configuration set. |

### CustomAmi

- Kind: structure
- A custom AMI available to platforms.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VirtualizationType` | string | no |  | The type of virtualization used to create the custom AMI. |
| `ImageId` | string | no |  | THe ID of the image used to create the custom AMI. |

### DefaultAmi

- Kind: structure
- An AMI that Elastic Beanstalk uses by default for a platform version and processor architecture.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Architecture` | [AmiArchitecture](shapes-1.md#amiarchitecture) | no |  | The processor architecture of the AMI. |
| `ImageId` | string | no |  | The ID of the AMI. |

### Deployment

- Kind: structure
- Information about an application version deployment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VersionLabel` | string | no |  | The version label of the application version in the deployment. |
| `DeploymentId` | long | no |  | The ID of the deployment. This number increases by one each time that you deploy source code or change instance configuration settings. |
| `Status` | string | no |  | The status of the deployment:<br>- `In Progress` : The deployment is in progress.<br>- `Deployed` : The deployment succeeded.<br>- `Failed` : The deployment failed. |
| `DeploymentTime` | timestamp | no |  | For in-progress deployments, the time that the deployment started.<br>For completed deployments, the time that the deployment ended. |

### ElasticBeanstalkServiceException

- Kind: structure (error, client)
- A generic service exception has occurred.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The exception error message. |

### EnvironmentDescription

- Kind: structure
- Describes the properties of an environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnvironmentName` | string | no | length 4..40 | The name of this environment. |
| `EnvironmentId` | string | no |  | The ID of this environment. |
| `ApplicationName` | string | no | length 1..100 | The name of the application associated with this environment. |
| `VersionLabel` | string | no | length 1..100 | The application version deployed in this environment. |
| `SolutionStackName` | string | no |  | The name of the `SolutionStack` deployed with this environment. |
| `PlatformArn` | string | no |  | The ARN of the platform version. |
| `TemplateName` | string | no | length 1..100 | The name of the configuration template used to originally launch this environment. |
| `Description` | string | no | length 0..200 | Describes this environment. |
| `EndpointURL` | string | no |  | For load-balanced, autoscaling environments, the URL to the LoadBalancer. For single-instance environments, the IP address of the instance. |
| `CNAME` | string | no | length 1..255 | The URL to the CNAME for this environment. |
| `DateCreated` | timestamp | no |  | The creation date for this environment. |
| `DateUpdated` | timestamp | no |  | The last modified date for this environment. |
| `Status` | [EnvironmentStatus](shapes-1.md#environmentstatus) | no |  | The current operational status of the environment:<br>- `Aborting`: Environment is in the process of aborting a deployment.<br>- `Launching`: Environment is in the process of initial deployment.<br>- `LinkingFrom`: Environment is in the process of being linked to by another environment. See [Environment links](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/environment-cfg-links.html) for details.<br>- `LinkingTo`: Environment is in the process of linking to another environment. See [Environment links](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/environment-cfg-links.html) for details.<br>- `Updating`: Environment is in the process of updating its configuration settings or application version.<br>- `Ready`: Environment is available to have an action performed on it, such as update or terminate.<br>- `Terminating`: Environment is in the shut-down process.<br>- `Terminated`: Environment is not running. |
| `AbortableOperationInProgress` | boolean | no |  | Indicates if there is an in-progress environment configuration update or application version deployment that you can cancel.<br>`true:` There is an update in progress.<br>`false:` There are no updates currently in progress. |
| `Health` | [EnvironmentHealth](shapes-1.md#environmenthealth) | no |  | Describes the health status of the environment. Elastic Beanstalk indicates the failure levels for a running environment:<br>- `Red`: Indicates the environment is not responsive. Occurs when three or more consecutive failures occur for an environment.<br>- `Yellow`: Indicates that something is wrong. Occurs when two consecutive failures occur for an environment.<br>- `Green`: Indicates the environment is healthy and fully functional.<br>- `Grey`: Default health for a new environment. The environment is not fully launched and health checks have not started or health checks are suspended during an `UpdateEnvironment` or `RestartEnvironment` request.<br>Default: `Grey` |
| `HealthStatus` | [EnvironmentHealthStatus](shapes-1.md#environmenthealthstatus) | no |  | Returns the health status of the application running in your environment. For more information, see [Health Colors and Statuses](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/health-enhanced-status.html). |
| `Resources` | [EnvironmentResourcesDescription](shapes-1.md#environmentresourcesdescription) | no |  | The description of the Amazon Web Services resources used by this environment. |
| `Tier` | [EnvironmentTier](shapes-1.md#environmenttier) | no |  | Describes the current tier of this environment. |
| `EnvironmentLinks` | list<[EnvironmentLink](shapes-1.md#environmentlink)> | no |  | A list of links to other environments in the same group. |
| `EnvironmentArn` | string | no |  | The environment's Amazon Resource Name (ARN), which can be used in other API requests that require an ARN. |
| `OperationsRole` | string | no | length 1..256 | Important:<br>The operations role feature of Elastic Beanstalk is in beta release and is subject to change.<br>The Amazon Resource Name (ARN) of the environment's operations role. |

### EnvironmentHealth

- Kind: enum

| Value | Description |
|---|---|
| `Green` |  |
| `Yellow` |  |
| `Red` |  |
| `Grey` |  |

### EnvironmentHealthAttribute

- Kind: enum

| Value | Description |
|---|---|
| `Status` |  |
| `Color` |  |
| `Causes` |  |
| `ApplicationMetrics` |  |
| `InstancesHealth` |  |
| `All` |  |
| `HealthStatus` |  |
| `RefreshedAt` |  |

### EnvironmentHealthStatus

- Kind: enum

| Value | Description |
|---|---|
| `NoData` |  |
| `Unknown` |  |
| `Pending` |  |
| `Ok` |  |
| `Info` |  |
| `Warning` |  |
| `Degraded` |  |
| `Severe` |  |
| `Suspended` |  |

### EnvironmentInfoDescription

- Kind: structure
- The information retrieved from the Amazon EC2 instances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InfoType` | [EnvironmentInfoType](shapes-1.md#environmentinfotype) | no |  | The type of information retrieved. |
| `Ec2InstanceId` | string | no |  | The Amazon EC2 Instance ID for this information. |
| `SampleTimestamp` | timestamp | no |  | The time stamp when this information was retrieved. |
| `Message` | string | no |  | The retrieved information. Currently contains a presigned Amazon S3 URL. The files are deleted after 15 minutes.<br>Anyone in possession of this URL can access the files before they are deleted. Make the URL available only to trusted parties. |

### EnvironmentInfoType

- Kind: enum

| Value | Description |
|---|---|
| `tail` |  |
| `bundle` |  |
| `analyze` |  |

### EnvironmentLink

- Kind: structure
- A link to another environment, defined in the environment's manifest. Links provide connection information in system properties that can be used to connect to another environment in the same group. See [Environment Manifest (env.yaml)](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/environment-cfg-manifest.html) for details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LinkName` | string | no |  | The name of the link. |
| `EnvironmentName` | string | no |  | The name of the linked environment (the dependency). |

### EnvironmentResourceDescription

- Kind: structure
- Describes the Amazon Web Services resources in use by this environment. This data is live.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnvironmentName` | string | no | length 4..40 | The name of the environment. |
| `AutoScalingGroups` | list<[AutoScalingGroup](shapes-1.md#autoscalinggroup)> | no |  | The `AutoScalingGroups` used by this environment. |
| `Cluster` | [Cluster](shapes-1.md#cluster) | no |  | The Amazon EKS cluster that this environment runs on. This member is present only for environments in the Cluster tier. |
| `Instances` | list<[Instance](shapes-1.md#instance)> | no |  | The Amazon EC2 instances used by this environment. |
| `LaunchConfigurations` | list<[LaunchConfiguration](shapes-1.md#launchconfiguration)> | no |  | The Auto Scaling launch configurations in use by this environment. |
| `LaunchTemplates` | list<[LaunchTemplate](shapes-1.md#launchtemplate)> | no |  | The Amazon EC2 launch templates in use by this environment. |
| `LoadBalancers` | list<[LoadBalancer](shapes-1.md#loadbalancer)> | no |  | The LoadBalancers in use by this environment. |
| `Triggers` | list<[Trigger](shapes-1.md#trigger)> | no |  | The `AutoScaling` triggers in use by this environment. |
| `Queues` | list<[Queue](shapes-1.md#queue)> | no |  | The queues used by this environment. |

### EnvironmentResourcesDescription

- Kind: structure
- Describes the Amazon Web Services resources in use by this environment. This data is not live data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LoadBalancer` | [LoadBalancerDescription](shapes-1.md#loadbalancerdescription) | no |  | Describes the LoadBalancer. |

### EnvironmentStatus

- Kind: enum

| Value | Description |
|---|---|
| `Aborting` |  |
| `Launching` |  |
| `Updating` |  |
| `LinkingFrom` |  |
| `LinkingTo` |  |
| `Ready` |  |
| `Terminating` |  |
| `Terminated` |  |

### EnvironmentTier

- Kind: structure
- Describes the properties of an environment tier

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of this environment tier.<br>Valid values:<br>- For Standard-mode EC2-based web server – `WebServer`<br>- For Standard-mode EC2-based backend application with Amazon SQS – `Worker`<br>- For Cluster-mode Amazon EKS-based applications – `Cluster` |
| `Type` | string | no |  | The type of this environment tier.<br>Valid values:<br>- For Web server tier – `Standard`<br>- For Worker tier – `SQS/HTTP`<br>- For Cluster tier – `EKS` |
| `Version` | string | no |  | The version of this environment tier. When you don't set a value to it, Elastic Beanstalk uses the latest compatible worker tier version.<br>Note:<br>This member is deprecated. Any specific version that you set may become out of date. We recommend leaving it unspecified. |

### EventDescription

- Kind: structure
- Describes an event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventDate` | timestamp | no |  | The date when the event occurred. |
| `Message` | string | no |  | The event message. |
| `ApplicationName` | string | no | length 1..100 | The application associated with the event. |
| `VersionLabel` | string | no | length 1..100 | The release label for the application version associated with this event. |
| `TemplateName` | string | no | length 1..100 | The name of the configuration associated with this event. |
| `EnvironmentName` | string | no | length 4..40 | The name of the environment associated with this event. |
| `PlatformArn` | string | no |  | The ARN of the platform version. |
| `RequestId` | string | no |  | The web service request ID for the activity of this event. |
| `Severity` | [EventSeverity](shapes-1.md#eventseverity) | no |  | The severity level of this event. |

### EventSeverity

- Kind: enum

| Value | Description |
|---|---|
| `TRACE` |  |
| `DEBUG` |  |
| `INFO` |  |
| `WARN` |  |
| `ERROR` |  |
| `FATAL` |  |

### FailureType

- Kind: enum

| Value | Description |
|---|---|
| `UpdateCancelled` |  |
| `CancellationFailed` |  |
| `RollbackFailed` |  |
| `RollbackSuccessful` |  |
| `InternalFailure` |  |
| `InvalidEnvironmentState` |  |
| `PermissionsError` |  |

### ImageBuildConfiguration

- Kind: structure
- Settings that Elastic Beanstalk uses to build a container image from the source bundle of an application version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [ImageBuildType](shapes-1.md#imagebuildtype) | no |  | How Elastic Beanstalk builds the container image. Elastic Beanstalk rejects a `Build` that doesn't specify it.<br>Valid values:<br>- `docker` – Elastic Beanstalk builds the image from a Dockerfile in your source bundle. Specify the Dockerfile with `DockerfileLocation`.<br>- `buildpack` – Elastic Beanstalk builds the image with a Cloud Native Buildpacks builder. Specify the builder with `Buildpack`. |
| `DockerfileLocation` | string | no |  | The path to the Dockerfile within the source bundle, relative to the root of the source bundle. For example, `backend/Dockerfile`.<br>Elastic Beanstalk uses this member only when `Type` is `docker`. If you don't specify it, Elastic Beanstalk uses the Dockerfile at the root of the source bundle. |
| `Buildpack` | string | no |  | The Cloud Native Buildpacks builder image that Elastic Beanstalk uses to build the container image. For example, `paketobuildpacks/builder-jammy-base`.<br>This member is required when `Type` is `buildpack`. Elastic Beanstalk doesn't provide a default builder. |
| `Architecture` | [ArchitectureType](shapes-1.md#architecturetype) | no |  | The processor architecture that Elastic Beanstalk builds the container image for. The architecture must match the architecture of the instances in the environment that you deploy the application version to.<br>Valid values:<br>- `amd64` – x86-64 instances. This is the default.<br>- `arm64` – Amazon Web Services Graviton instances. |
| `CodeBuildServiceRole` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the Identity and Access Management (IAM) role that CodeBuild assumes to run the build in your Amazon Web Services account. Elastic Beanstalk rejects a `Build` that doesn't specify this role. |
| `ComputeType` | [ComputeType](shapes-1.md#computetype) | no |  | The size of the compute resources that run the build. If you don't specify it, Elastic Beanstalk uses `BUILD_GENERAL1_MEDIUM`.<br>Valid values:<br>- `BUILD_GENERAL1_SMALL` – Use up to 3 GB memory and 2 vCPUs for builds.<br>- `BUILD_GENERAL1_MEDIUM` – Use up to 7 GB memory and 4 vCPUs for builds.<br>- `BUILD_GENERAL1_LARGE` – Use up to 15 GB memory and 8 vCPUs for builds. |
| `TimeoutInMinutes` | integer | no |  | How long, in minutes from 5 to 480 (8 hours), Elastic Beanstalk waits before stopping a build that hasn't completed. The default is 60 minutes. |

### ImageBuildType

- Kind: enum

| Value | Description |
|---|---|
| `docker` |  |
| `buildpack` |  |

### ImageConfiguration

- Kind: structure
- The source of the container image for an application version: an image that you built and pushed to a container registry yourself, or settings for Elastic Beanstalk to build one from your source bundle.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Source` | [ImageSource](shapes-1.md#imagesource) | no |  | The location of a container image that you built and pushed to a container registry yourself. Elastic Beanstalk deploys the image without a build step.<br>If you specify `Source`, don't specify `Build` or the request's `SourceBundle` parameter. |
| `Build` | [ImageBuildConfiguration](shapes-1.md#imagebuildconfiguration) | no |  | Settings that Elastic Beanstalk uses to build a container image from the source bundle of the application version.<br>If you specify `Build`, also specify the request's `SourceBundle` parameter, and don't specify `Source`.<br>To build the image when you create the application version instead of on first deployment, also set `Process` to `true`. |

### ImageSource

- Kind: structure
- The location of a container image.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Uri` | string | no |  | The URI of the container image, including the registry, the repository, and the image tag or digest. For example, `111122223333.dkr.ecr.us-east-1.amazonaws.com/my-repository:latest`. |

### Instance

- Kind: structure
- The description of an Amazon EC2 instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no |  | The ID of the Amazon EC2 instance. |

### InstanceHealthSummary

- Kind: structure
- Represents summary information about the health of an instance. For more information, see [Health Colors and Statuses](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/health-enhanced-status.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NoData` | integer | no |  | Grey. Elastic Beanstalk and the health agent are reporting no data on an instance. |
| `Unknown` | integer | no |  | Grey. Elastic Beanstalk and the health agent are reporting an insufficient amount of data on an instance. |
| `Pending` | integer | no |  | Grey. An operation is in progress on an instance within the command timeout. |
| `Ok` | integer | no |  | Green. An instance is passing health checks and the health agent is not reporting any problems. |
| `Info` | integer | no |  | Green. An operation is in progress on an instance. |
| `Warning` | integer | no |  | Yellow. The health agent is reporting a moderate number of request failures or other issues for an instance or environment. |
| `Degraded` | integer | no |  | Red. The health agent is reporting a high number of request failures or other issues for an instance or environment. |
| `Severe` | integer | no |  | Red. The health agent is reporting a very high number of request failures or other issues for an instance or environment. |

### InstancesHealthAttribute

- Kind: enum

| Value | Description |
|---|---|
| `HealthStatus` |  |
| `Color` |  |
| `Causes` |  |
| `ApplicationMetrics` |  |
| `RefreshedAt` |  |
| `LaunchedAt` |  |
| `System` |  |
| `Deployment` |  |
| `AvailabilityZone` |  |
| `InstanceType` |  |
| `All` |  |

### InsufficientPrivilegesException

- Kind: structure (error, client, HTTP 403)
- The specified account does not have sufficient privileges for one or more Amazon Web Services services.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The exception error message. |

### InvalidRequestException

- Kind: structure (error, client, HTTP 400)
- One or more input parameters is not valid. Please correct the input parameters and try the operation again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The exception error message. |

### Latency

- Kind: structure
- Represents the average latency for the slowest X percent of requests over the last 10 seconds.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `P999` | double | no |  | The average latency for the slowest 0.1 percent of requests over the last 10 seconds. |
| `P99` | double | no |  | The average latency for the slowest 1 percent of requests over the last 10 seconds. |
| `P95` | double | no |  | The average latency for the slowest 5 percent of requests over the last 10 seconds. |
| `P90` | double | no |  | The average latency for the slowest 10 percent of requests over the last 10 seconds. |
| `P85` | double | no |  | The average latency for the slowest 15 percent of requests over the last 10 seconds. |
| `P75` | double | no |  | The average latency for the slowest 25 percent of requests over the last 10 seconds. |
| `P50` | double | no |  | The average latency for the slowest 50 percent of requests over the last 10 seconds. |
| `P10` | double | no |  | The average latency for the slowest 90 percent of requests over the last 10 seconds. |

### LaunchConfiguration

- Kind: structure
- Describes an Auto Scaling launch configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the launch configuration. |

### LaunchTemplate

- Kind: structure
- Describes an Amazon EC2 launch template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no |  | The ID of the launch template. |

### Listener

- Kind: structure
- Describes the properties of a Listener for the LoadBalancer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Protocol` | string | no |  | The protocol that is used by the Listener. |
| `Port` | integer | no | model default `0` | The port that is used by the Listener. |

### LoadBalancer

- Kind: structure
- Describes a LoadBalancer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the LoadBalancer. |

### LoadBalancerDescription

- Kind: structure
- Describes the details of a LoadBalancer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LoadBalancerName` | string | no |  | The name of the LoadBalancer. |
| `Domain` | string | no |  | The domain name of the LoadBalancer. |
| `Listeners` | list<[Listener](shapes-1.md#listener)> | no |  | A list of Listeners used by the LoadBalancer. |

### ManagedAction

- Kind: structure
- The record of an upcoming or in-progress managed action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ActionId` | string | no |  | A unique identifier for the managed action. |
| `ActionDescription` | string | no |  | A description of the managed action. |
| `ActionType` | [ActionType](shapes-1.md#actiontype) | no |  | The type of managed action. |
| `Status` | [ActionStatus](shapes-1.md#actionstatus) | no |  | The status of the managed action. If the action is `Scheduled`, you can apply it immediately with ApplyEnvironmentManagedAction. |
| `WindowStartTime` | timestamp | no |  | The start time of the maintenance window in which the managed action will execute. |

### ManagedActionHistoryItem

- Kind: structure
- The record of a completed or failed managed action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ActionId` | string | no |  | A unique identifier for the managed action. |
| `ActionType` | [ActionType](shapes-1.md#actiontype) | no |  | The type of the managed action. |
| `ActionDescription` | string | no |  | A description of the managed action. |
| `FailureType` | [FailureType](shapes-1.md#failuretype) | no |  | If the action failed, the type of failure. |
| `Status` | [ActionHistoryStatus](shapes-1.md#actionhistorystatus) | no |  | The status of the action. |
| `FailureDescription` | string | no |  | If the action failed, a description of the failure. |
| `ExecutedTime` | timestamp | no |  | The date and time that the action started executing. |
| `FinishedTime` | timestamp | no |  | The date and time that the action finished executing. |

### ManagedActionInvalidStateException

- Kind: structure (error, client, HTTP 400)
- Cannot modify the managed action in its current state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The exception error message. |

### MaxAgeRule

- Kind: structure
- A lifecycle rule that deletes application versions after the specified number of days.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | yes |  | Specify `true` to apply the rule, or `false` to disable it. |
| `MaxAgeInDays` | integer | no |  | Specify the number of days to retain an application versions. |
| `DeleteSourceFromS3` | boolean | no |  | Set to `true` to delete a version's source bundle from Amazon S3 when Elastic Beanstalk deletes the application version. |

### MaxCountRule

- Kind: structure
- A lifecycle rule that deletes the oldest application version when the maximum count is exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | yes |  | Specify `true` to apply the rule, or `false` to disable it. |
| `MaxCount` | integer | no |  | Specify the maximum number of application versions to retain. |
| `DeleteSourceFromS3` | boolean | no |  | Set to `true` to delete a version's source bundle from Amazon S3 when Elastic Beanstalk deletes the application version. |

### OperationInProgressException

- Kind: structure (error, client, HTTP 400)
- Unable to perform the specified operation because another operation that effects an element in this activity is already in progress.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The exception error message. |

### OptionRestrictionRegex

- Kind: structure
- A regular expression representing a restriction on a string configuration option value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Pattern` | string | no |  | The regular expression pattern that a string configuration option value with this restriction must match. |
| `Label` | string | no |  | A unique name representing this regular expression. |

### OptionSpecification

- Kind: structure
- A specification identifying an individual configuration option.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceName` | string | no | length 1..256 | A unique resource name for a time-based scaling configuration option. |
| `Namespace` | string | no |  | A unique namespace identifying the option's associated Amazon Web Services resource. |
| `OptionName` | string | no |  | The name of the configuration option. |

### PlatformBranchSummary

- Kind: structure
- Summary information about a platform branch.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PlatformName` | string | no |  | The name of the platform to which this platform branch belongs. |
| `BranchName` | string | no |  | The name of the platform branch. |
| `LifecycleState` | string | no |  | The support life cycle state of the platform branch.<br>Possible values: `beta` \| `supported` \| `deprecated` \| `retired` |
| `BranchOrder` | integer | no | model default `0` | An ordinal number that designates the order in which platform branches have been added to a platform. This can be helpful, for example, if your code calls the `ListPlatformBranches` action and then displays a list of platform branches.<br>A larger `BranchOrder` value designates a newer platform branch within the platform. |
| `SupportedTierList` | list<string> | no |  | The environment tiers that platform versions in this branch support.<br>Possible values: `WebServer/Standard` \| `Worker/SQS/HTTP` |

### PlatformDescription

- Kind: structure
- Detailed information about a platform version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PlatformArn` | string | no |  | The ARN of the platform version. |
| `PlatformOwner` | string | no |  | The Amazon Web Services account ID of the person who created the platform version. |
| `PlatformName` | string | no |  | The name of the platform version. |
| `PlatformVersion` | string | no |  | The version of the platform version. |
| `SolutionStackName` | string | no |  | The name of the solution stack used by the platform version. |
| `PlatformStatus` | [PlatformStatus](shapes-1.md#platformstatus) | no |  | The status of the platform version. |
| `DateCreated` | timestamp | no |  | The date when the platform version was created. |
| `DateUpdated` | timestamp | no |  | The date when the platform version was last updated. |
| `PlatformCategory` | string | no |  | The category of the platform version. |
| `Description` | string | no | length 0..200 | The description of the platform version. |
| `Maintainer` | string | no |  | Information about the maintainer of the platform version. |
| `OperatingSystemName` | string | no |  | The operating system used by the platform version. |
| `OperatingSystemVersion` | string | no |  | The version of the operating system used by the platform version. |
| `ProgrammingLanguages` | list<[PlatformProgrammingLanguage](shapes-1.md#platformprogramminglanguage)> | no |  | The programming languages supported by the platform version. |
| `Frameworks` | list<[PlatformFramework](shapes-1.md#platformframework)> | no |  | The frameworks supported by the platform version. |
| `CustomAmiList` | list<[CustomAmi](shapes-1.md#customami)> | no |  | The AMIs of the platform version, by virtualization type. For Elastic Beanstalk managed platforms, these are the default `x86_64` AMIs; for custom platforms, the `hvm` entry is the AMI built for the platform version. To find a managed platform's default AMIs for every supported processor architecture, including `arm64`, use `DefaultAmiList`. |
| `DefaultAmiList` | list<[DefaultAmi](shapes-1.md#defaultami)> | no |  | The AMIs that Elastic Beanstalk uses by default for the platform version, one for each supported processor architecture. When an environment doesn't specify a custom AMI, Elastic Beanstalk chooses the default AMI that matches the environment's architecture.<br>This list isn't returned for custom platforms. |
| `SupportedTierList` | list<string> | no |  | The tiers supported by the platform version. |
| `SupportedAddonList` | list<string> | no |  | The additions supported by the platform version. |
| `PlatformLifecycleState` | string | no |  | The state of the platform version in its lifecycle.<br>Possible values: `Recommended` \| `null`<br>If a null value is returned, the platform version isn't the recommended one for its branch. Each platform branch has a single recommended platform version, typically the most recent one. |
| `PlatformBranchName` | string | no |  | The platform branch to which the platform version belongs. |
| `PlatformBranchLifecycleState` | string | no |  | The state of the platform version's branch in its lifecycle.<br>Possible values: `Beta` \| `Supported` \| `Deprecated` \| `Retired` |

### PlatformFilter

- Kind: structure
- Describes criteria to restrict the results when listing platform versions.<br>The filter is evaluated as follows: `Type Operator Values[1]`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  | The platform version attribute to which the filter values are applied.<br>Valid values: `PlatformName` \| `PlatformVersion` \| `PlatformStatus` \| `PlatformBranchName` \| `PlatformLifecycleState` \| `PlatformOwner` \| `SupportedTier` \| `SupportedAddon` \| `ProgrammingLanguageName` \| `OperatingSystemName` |
| `Operator` | string | no |  | The operator to apply to the `Type` with each of the `Values`.<br>Valid values: `=` \| `!=` \| `<` \| `<=` \| `>` \| `>=` \| `contains` \| `begins_with` \| `ends_with` |
| `Values` | list<string> | no |  | The list of values applied to the filtering platform version attribute. Only one value is supported for all current operators.<br>The following list shows valid filter values for some filter attributes.<br>- `PlatformStatus`: `Creating` \| `Failed` \| `Ready` \| `Deleting` \| `Deleted`<br>- `PlatformLifecycleState`: `recommended`<br>- `SupportedTier`: `WebServer/Standard` \| `Worker/SQS/HTTP`<br>- `SupportedAddon`: `Log/S3` \| `Monitoring/Healthd` \| `WorkerDaemon/SQSD` |

### PlatformFramework

- Kind: structure
- A framework supported by the platform.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the framework. |
| `Version` | string | no |  | The version of the framework. |

### PlatformProgrammingLanguage

- Kind: structure
- A programming language supported by the platform.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the programming language. |
| `Version` | string | no |  | The version of the programming language. |

### PlatformStatus

- Kind: enum

| Value | Description |
|---|---|
| `Creating` |  |
| `Failed` |  |
| `Ready` |  |
| `Deleting` |  |
| `Deleted` |  |

### PlatformSummary

- Kind: structure
- Summary information about a platform version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PlatformArn` | string | no |  | The ARN of the platform version. |
| `PlatformOwner` | string | no |  | The Amazon Web Services account ID of the person who created the platform version. |
| `PlatformStatus` | [PlatformStatus](shapes-1.md#platformstatus) | no |  | The status of the platform version. You can create an environment from the platform version once it is ready. |
| `PlatformCategory` | string | no |  | The category of platform version. |
| `OperatingSystemName` | string | no |  | The operating system used by the platform version. |
| `OperatingSystemVersion` | string | no |  | The version of the operating system used by the platform version. |
| `SupportedTierList` | list<string> | no |  | The tiers in which the platform version runs. |
| `SupportedAddonList` | list<string> | no |  | The additions associated with the platform version. |
| `PlatformLifecycleState` | string | no |  | The state of the platform version in its lifecycle.<br>Possible values: `recommended` \| empty<br>If an empty value is returned, the platform version is supported but isn't the recommended one for its branch. |
| `PlatformVersion` | string | no |  | The version string of the platform version. |
| `PlatformBranchName` | string | no |  | The platform branch to which the platform version belongs. |
| `PlatformBranchLifecycleState` | string | no |  | The state of the platform version's branch in its lifecycle.<br>Possible values: `beta` \| `supported` \| `deprecated` \| `retired` |

### PlatformVersionStillReferencedException

- Kind: structure (error, client, HTTP 400)
- You cannot delete the platform version because there are still environments running on it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The exception error message. |

### Queue

- Kind: structure
- Describes a queue.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the queue. |
| `URL` | string | no |  | The URL of the queue. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 400)
- A resource doesn't exist for the specified Amazon Resource Name (ARN).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The exception error message. |

### ResourceQuota

- Kind: structure
- The Elastic Beanstalk quota information for a single resource type in an Amazon Web Services account. It reflects the resource's limits for this account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Maximum` | integer | no |  | The maximum number of instances of this Elastic Beanstalk resource type that an Amazon Web Services account can use. |

### ResourceQuotas

- Kind: structure
- A set of per-resource Elastic Beanstalk quotas associated with an Amazon Web Services account. They reflect Elastic Beanstalk resource limits for this account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationQuota` | [ResourceQuota](shapes-1.md#resourcequota) | no |  | The quota for applications in the Amazon Web Services account. |
| `ApplicationVersionQuota` | [ResourceQuota](shapes-1.md#resourcequota) | no |  | The quota for application versions in the Amazon Web Services account. |
| `EnvironmentQuota` | [ResourceQuota](shapes-1.md#resourcequota) | no |  | The quota for environments in the Amazon Web Services account. |
| `ConfigurationTemplateQuota` | [ResourceQuota](shapes-1.md#resourcequota) | no |  | The quota for configuration templates in the Amazon Web Services account. |
| `CustomPlatformQuota` | [ResourceQuota](shapes-1.md#resourcequota) | no |  | The quota for custom platforms in the Amazon Web Services account. |

### ResourceTypeNotSupportedException

- Kind: structure (error, client, HTTP 400)
- The type of the specified Amazon Resource Name (ARN) isn't supported for this operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The exception error message. |

### S3Location

- Kind: structure
- The bucket and key of an item stored in Amazon S3.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Bucket` | string | no | length 0..255 | The Amazon S3 bucket where the data is located. |
| `S3Key` | string | no | length 0..1024 | The Amazon S3 key where the data is located. |

### S3LocationNotInServiceRegionException

- Kind: structure (error, client, HTTP 400)
- The specified S3 bucket does not belong to the S3 region in which the service is running. The following regions are supported:<br>- IAD/us-east-1<br>- PDX/us-west-2<br>- DUB/eu-west-1

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The exception error message. |

### S3SubscriptionRequiredException

- Kind: structure (error, client, HTTP 400)
- The specified account does not have a subscription to Amazon S3.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The exception error message. |

### SearchFilter

- Kind: structure
- Describes criteria to restrict a list of results.<br>For operators that apply a single value to the attribute, the filter is evaluated as follows: `Attribute Operator Values[1]`<br>Some operators, e.g. `in`, can apply multiple values. In this case, the filter is evaluated as a logical union (OR) of applications of the operator to the attribute with each one of the values: `(Attribute Operator Values[1]) OR (Attribute Operator Values[2]) OR ...`<br>The valid values for attributes of `SearchFilter` depend on the API action. For valid values, see the reference page for the API action you're calling that takes a `SearchFilter` parameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Attribute` | string | no |  | The result attribute to which the filter values are applied. Valid values vary by API action. |
| `Operator` | string | no |  | The operator to apply to the `Attribute` with each of the `Values`. Valid values vary by `Attribute`. |
| `Values` | list<string> | no |  | The list of values applied to the `Attribute` and `Operator` attributes. Number of values and valid values vary by `Attribute`. |

### SingleInstanceHealth

- Kind: structure
- Detailed health information about an Amazon EC2 instance in your Elastic Beanstalk environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceId` | string | no | length 1..255 | The ID of the Amazon EC2 instance. |
| `HealthStatus` | string | no |  | Returns the health status of the specified instance. For more information, see [Health Colors and Statuses](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/health-enhanced-status.html). |
| `Color` | string | no |  | Represents the color indicator that gives you information about the health of the EC2 instance. For more information, see [Health Colors and Statuses](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/health-enhanced-status.html). |
| `Causes` | list<string> | no |  | Represents the causes, which provide more information about the current health status. |
| `LaunchedAt` | timestamp | no |  | The time at which the EC2 instance was launched. |
| `ApplicationMetrics` | [ApplicationMetrics](shapes-1.md#applicationmetrics) | no |  | Request metrics from your application. |
| `System` | [SystemStatus](shapes-1.md#systemstatus) | no |  | Operating system metrics from the instance. |
| `Deployment` | [Deployment](shapes-1.md#deployment) | no |  | Information about the most recent deployment to an instance. |
| `AvailabilityZone` | string | no |  | The availability zone in which the instance runs. |
| `InstanceType` | string | no |  | The instance's type. |

### SolutionStackDescription

- Kind: structure
- Describes the solution stack.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SolutionStackName` | string | no |  | The name of the solution stack. |
| `PermittedFileTypes` | list<string> | no |  | The permitted file types allowed for a solution stack. |

### SourceBuildInformation

- Kind: structure
- Location of the source code for an application version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceType` | [SourceType](shapes-1.md#sourcetype) | yes |  | The type of repository.<br>- `Git`<br>- `Zip` |
| `SourceRepository` | [SourceRepository](shapes-1.md#sourcerepository) | yes |  | Location where the repository is stored.<br>- `CodeCommit`<br>- `S3` |
| `SourceLocation` | string | yes | length 3..255; pattern `^.+/.+$` | The location of the source code, as a formatted string, depending on the value of `SourceRepository`<br>- For `CodeCommit`, the format is the repository name and commit ID, separated by a forward slash. For example, `my-git-repo/265cfa0cf6af46153527f55d6503ec030551f57a`.<br>- For `S3`, the format is the S3 bucket name and object key, separated by a forward slash. For example, `my-s3-bucket/Folders/my-source-file`. |

### SourceBundleDeletionException

- Kind: structure (error, client, HTTP 400)
- Unable to delete the Amazon S3 source bundle associated with the application version. The application version was deleted successfully.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The exception error message. |

### SourceConfiguration

- Kind: structure
- A specification for an environment configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | no | length 1..100 | The name of the application associated with the configuration. |
| `TemplateName` | string | no | length 1..100 | The name of the configuration template. |

### SourceRepository

- Kind: enum

| Value | Description |
|---|---|
| `CodeCommit` |  |
| `S3` |  |

### SourceType

- Kind: enum

| Value | Description |
|---|---|
| `Git` |  |
| `Zip` |  |

### StatusCodes

- Kind: structure
- Represents the percentage of requests over the last 10 seconds that resulted in each type of status code response. For more information, see [Status Code Definitions](http://www.w3.org/Protocols/rfc2616/rfc2616-sec10.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status2xx` | integer | no |  | The percentage of requests over the last 10 seconds that resulted in a 2xx (200, 201, etc.) status code. |
| `Status3xx` | integer | no |  | The percentage of requests over the last 10 seconds that resulted in a 3xx (300, 301, etc.) status code. |
| `Status4xx` | integer | no |  | The percentage of requests over the last 10 seconds that resulted in a 4xx (400, 401, etc.) status code. |
| `Status5xx` | integer | no |  | The percentage of requests over the last 10 seconds that resulted in a 5xx (500, 501, etc.) status code. |

### SystemStatus

- Kind: structure
- CPU utilization and load average metrics for an Amazon EC2 instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CPUUtilization` | [CPUUtilization](shapes-1.md#cpuutilization) | no |  | CPU utilization metrics for the instance. |
| `LoadAverage` | list<double> | no |  | Load average in the last 1-minute, 5-minute, and 15-minute periods. For more information, see [Operating System Metrics](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/health-enhanced-metrics.html#health-enhanced-metrics-os). |

### Tag

- Kind: structure
- Describes a tag applied to a resource in an environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no | length 1..128 | The key of the tag. |
| `Value` | string | no | length 1..256 | The value of the tag. |

### TooManyApplicationVersionsException

- Kind: structure (error, client)
- The specified account has reached its limit of application versions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The exception error message. |

### TooManyApplicationsException

- Kind: structure (error, client, HTTP 400)
- The specified account has reached its limit of applications.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The exception error message. |

### TooManyBucketsException

- Kind: structure (error, client, HTTP 400)
- The specified account has reached its limit of Amazon S3 buckets.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The exception error message. |

### TooManyConfigurationTemplatesException

- Kind: structure (error, client, HTTP 400)
- The specified account has reached its limit of configuration templates.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The exception error message. |

### TooManyEnvironmentsException

- Kind: structure (error, client, HTTP 400)
- The specified account has reached its limit of environments.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The exception error message. |

### TooManyPlatformsException

- Kind: structure (error, client, HTTP 400)
- You have exceeded the maximum number of allowed platforms associated with the account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The exception error message. |

### TooManyTagsException

- Kind: structure (error, client, HTTP 400)
- The number of tags in the resource would exceed the number of tags that each resource can have.<br>To calculate this, the operation considers both the number of tags the resource already has and the tags this operation would add if it succeeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The exception error message. |

### Trigger

- Kind: structure
- Describes a trigger.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the trigger. |

### ValidationMessage

- Kind: structure
- An error or warning for a desired configuration option value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message describing the error or warning. |
| `Severity` | [ValidationSeverity](shapes-1.md#validationseverity) | no |  | An indication of the severity of this message:<br>- `error`: This message indicates that this is not a valid setting for an option.<br>- `warning`: This message is providing information you should take into account. |
| `Namespace` | string | no |  | The namespace to which the option belongs. |
| `OptionName` | string | no |  | The name of the option. |

### ValidationSeverity

- Kind: enum

| Value | Description |
|---|---|
| `error` |  |
| `warning` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/elastic-beanstalk/service/2010-12-01/elastic-beanstalk-2010-12-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Deprecated: members of the data type `EnvironmentTier`: the model description of `Version` says "This member is deprecated. Any specific version that you set may become out of date. We recommend leaving it unspecified.".
- Mentions deprecation: members of the data type `PlatformBranchSummary`: the model description of `LifecycleState` says "Possible values: beta | supported | deprecated | retired" (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: members of the data type `PlatformDescription`: the model description of `PlatformBranchLifecycleState` says "Possible values: Beta | Supported | Deprecated | Retired" (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: members of the data type `PlatformSummary`: the model description of `PlatformBranchLifecycleState` says "Possible values: beta | supported | deprecated | retired" (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).

## Related

- [README](README.md)
