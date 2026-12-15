---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/elastic-beanstalk/service/2010-12-01/elastic-beanstalk-2010-12-01.json
---

# AWS Elastic Beanstalk operations (elastic-beanstalk) (part 2/2)

## Signature / Usage

Operations of `elastic-beanstalk` (sdkId `Elastic Beanstalk`, protocol `awsQuery`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `ListPlatformVersions`

- Lists the platform versions available for your account in an Amazon Web Services Region. Provides summary information about each platform version. Compare to DescribePlatformVersion, which provides full details about a single platform version.<br>This action only returns information about platform versions that the calling principle has IAM permissions to access. For example, consider a case where a user only has permission to access one of ten platform versions. When the user calls the ListPlatformVersions action, the response will only include the one platform version that the user has permission to access instead of all ten platform versions. If the user doesn’t have access to any of the platform versions an empty result is returned.<br>Note:<br>The AWSElasticBeanstalkReadOnly managed policy allows operators to view information about resources related to Elastic Beanstalk environments. For more information, see [Managing Elastic Beanstalk user policies](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/AWSHowTo.iam.managed-policies.html) in the Elastic Beanstalk Developer Guide. For detailed instructions to attach a policy to a user or group, see the section [Controlling access with managed policies](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/AWSHowTo.iam.managed-policies.html#iam-userpolicies-managed) in the same topic.<br>For definitions of platform version and other platform-related terms, see [Elastic Beanstalk Platforms Glossary](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/platforms-glossary.html).
- HTTP: `POST /` with `Action=ListPlatformVersions`
- CLI: `aws elasticbeanstalk list-platform-versions`
- boto3: `list_platform_versions` (client `elasticbeanstalk`)
- IAM actions: `elasticbeanstalk:ListPlatformVersions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `PlatformSummaryList`, pageSize `MaxRecords`

Request (`ListPlatformVersionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | list<[PlatformFilter](shapes-1.md#platformfilter)> | no |  | Criteria for restricting the resulting list of platform versions. The filter is interpreted as a logical conjunction (AND) of the separate `PlatformFilter` terms. |
| `MaxRecords` | integer | no | range 1.. | The maximum number of platform version values returned in one call. |
| `NextToken` | string | no |  | For a paginated request. Specify a token from a previous response page to retrieve the next response page. All other parameter values must be identical to the ones specified in the initial request.<br>If no `NextToken` is specified, the first page is retrieved. |

Response (`ListPlatformVersionsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PlatformSummaryList` | list<[PlatformSummary](shapes-1.md#platformsummary)> |  | Summary information about the platform versions. |
| `NextToken` | string |  | In a paginated request, if this value isn't `null`, it's the token that you can pass in a subsequent request to get the next response page. |

Errors: [`ElasticBeanstalkServiceException`](shapes-1.md#elasticbeanstalkserviceexception), [`InsufficientPrivilegesException`](shapes-1.md#insufficientprivilegesexception)

### `ListTagsForResource`

- Return the tags applied to an Elastic Beanstalk resource. The response contains a list of tag key-value pairs.<br>Elastic Beanstalk supports tagging of all of its resources. For details about resource tagging, see [Tagging Application Resources](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/applications-tagging-resources.html).<br>This action only returns information about resources that the calling principle has IAM permissions to access. For example, consider a case where a user only has permission to access one of three resources. When the user calls the this action, the response will only include the one resource that the user has permission to access instead of all three resources. If the user doesn’t have access to any of the resources an empty result is returned.<br>Note:<br>The [AWSElasticBeanstalkReadOnly](https://docs.aws.amazon.com/aws-managed-policy/latest/reference/AWSElasticBeanstalkReadOnly.html) managed policy allows operators to view information about resources related to Elastic Beanstalk. For more information, see [Managing Elastic Beanstalk user policies](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/AWSHowTo.iam.managed-policies.html) in the Elastic Beanstalk Developer Guide. For detailed instructions to attach a policy to a user or group, see the section [Controlling access with managed policies](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/AWSHowTo.iam.managed-policies.html#iam-userpolicies-managed) in the same topic.
- HTTP: `POST /` with `Action=ListTagsForResource`
- CLI: `aws elasticbeanstalk list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `elasticbeanstalk`)
- IAM actions: `elasticbeanstalk:ListTagsForResource`

Request (`ListTagsForResourceMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes |  | The Amazon Resource Name (ARN) of the resouce for which a tag list is requested.<br>Must be the ARN of an Elastic Beanstalk resource. |

Response (`ResourceTagsDescriptionMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceArn` | string |  | The Amazon Resource Name (ARN) of the resource for which a tag list was requested. |
| `ResourceTags` | list<[Tag](shapes-1.md#tag)> |  | A list of tag key-value pairs. |

Errors: [`InsufficientPrivilegesException`](shapes-1.md#insufficientprivilegesexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ResourceTypeNotSupportedException`](shapes-1.md#resourcetypenotsupportedexception)

### `RebuildEnvironment`

- Deletes and recreates all of the Amazon Web Services resources (for example: the Auto Scaling group, load balancer, etc.) for a specified environment and forces a restart.
- HTTP: `POST /` with `Action=RebuildEnvironment`
- CLI: `aws elasticbeanstalk rebuild-environment`
- boto3: `rebuild_environment` (client `elasticbeanstalk`)
- IAM actions: `elasticbeanstalk:RebuildEnvironment`

Request (`RebuildEnvironmentMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnvironmentId` | string | no |  | The ID of the environment to rebuild.<br>Condition: You must specify either this or an EnvironmentName, or both. If you do not specify either, Elastic Beanstalk returns `MissingRequiredParameter` error. |
| `EnvironmentName` | string | no | length 4..40 | The name of the environment to rebuild.<br>Condition: You must specify either this or an EnvironmentId, or both. If you do not specify either, Elastic Beanstalk returns `MissingRequiredParameter` error. |

Response: none

Errors: [`InsufficientPrivilegesException`](shapes-1.md#insufficientprivilegesexception)

Example from the model (`smithy.api#examples` of `RebuildEnvironment`, lines 7371-7377 of the model file, verbatim): To rebuild an environment

```json
          {
            "title": "To rebuild an environment",
            "documentation": "The following operation terminates and recreates the resources in an environment named my-env:",
            "input": {
              "EnvironmentName": "my-env"
            }
          }
```

### `RequestEnvironmentInfo`

- Initiates a request to compile the specified type of information of the deployed environment.<br>Setting the `InfoType` to `tail` compiles the last lines from the application server log files of every Amazon EC2 instance in your environment.<br>Setting the `InfoType` to `bundle` compresses the application server log files for every Amazon EC2 instance into a `.zip` file. Legacy and .NET containers do not support bundle logs.<br>Setting the `InfoType` to `analyze` collects recent events, instance health, and logs from your environment and sends them to Amazon Bedrock in your account to generate diagnostic insights and recommended next steps.<br>Use RetrieveEnvironmentInfo to obtain the set of logs.<br>Related Topics<br>- RetrieveEnvironmentInfo
- HTTP: `POST /` with `Action=RequestEnvironmentInfo`
- CLI: `aws elasticbeanstalk request-environment-info`
- boto3: `request_environment_info` (client `elasticbeanstalk`)
- IAM actions: `elasticbeanstalk:RequestEnvironmentInfo`

Request (`RequestEnvironmentInfoMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnvironmentId` | string | no |  | The ID of the environment of the requested data.<br>If no such environment is found, `RequestEnvironmentInfo` returns an `InvalidParameterValue` error.<br>Condition: You must specify either this or an EnvironmentName, or both. If you do not specify either, Elastic Beanstalk returns `MissingRequiredParameter` error. |
| `EnvironmentName` | string | no | length 4..40 | The name of the environment of the requested data.<br>If no such environment is found, `RequestEnvironmentInfo` returns an `InvalidParameterValue` error.<br>Condition: You must specify either this or an EnvironmentId, or both. If you do not specify either, Elastic Beanstalk returns `MissingRequiredParameter` error. |
| `InfoType` | [EnvironmentInfoType](shapes-1.md#environmentinfotype) | yes |  | The type of information to request. |

Response: none

Example from the model (`smithy.api#examples` of `RequestEnvironmentInfo`, lines 7428-7435 of the model file, verbatim): To request tailed logs

```json
          {
            "title": "To request tailed logs",
            "documentation": "The following operation requests logs from an environment named my-env:",
            "input": {
              "EnvironmentName": "my-env",
              "InfoType": "tail"
            }
          }
```

### `RestartAppServer`

- Causes the environment to restart the application container server running on each Amazon EC2 instance.
- HTTP: `POST /` with `Action=RestartAppServer`
- CLI: `aws elasticbeanstalk restart-app-server`
- boto3: `restart_app_server` (client `elasticbeanstalk`)
- IAM actions: `elasticbeanstalk:RestartAppServer`

Request (`RestartAppServerMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnvironmentId` | string | no |  | The ID of the environment to restart the server for.<br>Condition: You must specify either this or an EnvironmentName, or both. If you do not specify either, Elastic Beanstalk returns `MissingRequiredParameter` error. |
| `EnvironmentName` | string | no | length 4..40 | The name of the environment to restart the server for.<br>Condition: You must specify either this or an EnvironmentId, or both. If you do not specify either, Elastic Beanstalk returns `MissingRequiredParameter` error. |

Response: none

Example from the model (`smithy.api#examples` of `RestartAppServer`, lines 7608-7614 of the model file, verbatim): To restart application servers

```json
          {
            "title": "To restart application servers",
            "documentation": "The following operation restarts application servers on all instances in an environment named my-env:",
            "input": {
              "EnvironmentName": "my-env"
            }
          }
```

### `RetrieveEnvironmentInfo`

- Retrieves the compiled information from a RequestEnvironmentInfo request.<br>Related Topics<br>- RequestEnvironmentInfo
- HTTP: `POST /` with `Action=RetrieveEnvironmentInfo`
- CLI: `aws elasticbeanstalk retrieve-environment-info`
- boto3: `retrieve_environment_info` (client `elasticbeanstalk`)
- IAM actions: `elasticbeanstalk:RetrieveEnvironmentInfo`

Request (`RetrieveEnvironmentInfoMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnvironmentId` | string | no |  | The ID of the data's environment.<br>If no such environment is found, returns an `InvalidParameterValue` error.<br>Condition: You must specify either this or an EnvironmentName, or both. If you do not specify either, Elastic Beanstalk returns `MissingRequiredParameter` error. |
| `EnvironmentName` | string | no | length 4..40 | The name of the data's environment.<br>If no such environment is found, returns an `InvalidParameterValue` error.<br>Condition: You must specify either this or an EnvironmentId, or both. If you do not specify either, Elastic Beanstalk returns `MissingRequiredParameter` error. |
| `InfoType` | [EnvironmentInfoType](shapes-1.md#environmentinfotype) | yes |  | The type of information to retrieve. |

Response (`RetrieveEnvironmentInfoResultMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EnvironmentInfo` | list<[EnvironmentInfoDescription](shapes-1.md#environmentinfodescription)> |  | The EnvironmentInfoDescription of the environment. |

### `SwapEnvironmentCNAMEs`

- Swaps the CNAMEs of two environments.
- HTTP: `POST /` with `Action=SwapEnvironmentCNAMEs`
- CLI: `aws elasticbeanstalk swap-environment-cnames`
- boto3: `swap_environment_cnames` (client `elasticbeanstalk`)
- IAM actions: `elasticbeanstalk:SwapEnvironmentCNAMEs`

Request (`SwapEnvironmentCNAMEsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceEnvironmentId` | string | no |  | The ID of the source environment.<br>Condition: You must specify at least the `SourceEnvironmentID` or the `SourceEnvironmentName`. You may also specify both. If you specify the `SourceEnvironmentId`, you must specify the `DestinationEnvironmentId`. |
| `SourceEnvironmentName` | string | no | length 4..40 | The name of the source environment.<br>Condition: You must specify at least the `SourceEnvironmentID` or the `SourceEnvironmentName`. You may also specify both. If you specify the `SourceEnvironmentName`, you must specify the `DestinationEnvironmentName`. |
| `DestinationEnvironmentId` | string | no |  | The ID of the destination environment.<br>Condition: You must specify at least the `DestinationEnvironmentID` or the `DestinationEnvironmentName`. You may also specify both. You must specify the `SourceEnvironmentId` with the `DestinationEnvironmentId`. |
| `DestinationEnvironmentName` | string | no | length 4..40 | The name of the destination environment.<br>Condition: You must specify at least the `DestinationEnvironmentID` or the `DestinationEnvironmentName`. You may also specify both. You must specify the `SourceEnvironmentName` with the `DestinationEnvironmentName`. |

Response: none

Example from the model (`smithy.api#examples` of `SwapEnvironmentCNAMEs`, lines 8116-8123 of the model file, verbatim): To swap environment CNAMES

```json
          {
            "title": "To swap environment CNAMES",
            "documentation": "The following operation swaps the assigned subdomains of two environments:",
            "input": {
              "SourceEnvironmentName": "my-env-blue",
              "DestinationEnvironmentName": "my-env-green"
            }
          }
```

### `TerminateEnvironment`

- Terminates the specified environment.
- HTTP: `POST /` with `Action=TerminateEnvironment`
- CLI: `aws elasticbeanstalk terminate-environment`
- boto3: `terminate_environment` (client `elasticbeanstalk`)
- IAM actions: `elasticbeanstalk:TerminateEnvironment`

Request (`TerminateEnvironmentMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnvironmentId` | string | no |  | The ID of the environment to terminate.<br>Condition: You must specify either this or an EnvironmentName, or both. If you do not specify either, Elastic Beanstalk returns `MissingRequiredParameter` error. |
| `EnvironmentName` | string | no | length 4..40 | The name of the environment to terminate.<br>Condition: You must specify either this or an EnvironmentId, or both. If you do not specify either, Elastic Beanstalk returns `MissingRequiredParameter` error. |
| `TerminateResources` | boolean | no |  | Indicates whether the associated Amazon Web Services resources should shut down when the environment is terminated:<br>- `true`: The specified environment as well as the associated Amazon Web Services resources, such as Auto Scaling group and LoadBalancer, are terminated.<br>- `false`: Elastic Beanstalk resource management is removed from the environment, but the Amazon Web Services resources continue to operate.<br>For more information, see the [Elastic Beanstalk User Guide.](https://docs.aws.amazon.com/elasticbeanstalk/latest/ug/)<br>Default: `true`<br>Valid Values: `true` \| `false` |
| `ForceTerminate` | boolean | no |  | Terminates the target environment even if another environment in the same group is dependent on it. |

Response (`EnvironmentDescription`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EnvironmentName` | string | length 4..40 | The name of this environment. |
| `EnvironmentId` | string |  | The ID of this environment. |
| `ApplicationName` | string | length 1..100 | The name of the application associated with this environment. |
| `VersionLabel` | string | length 1..100 | The application version deployed in this environment. |
| `SolutionStackName` | string |  | The name of the `SolutionStack` deployed with this environment. |
| `PlatformArn` | string |  | The ARN of the platform version. |
| `TemplateName` | string | length 1..100 | The name of the configuration template used to originally launch this environment. |
| `Description` | string | length 0..200 | Describes this environment. |
| `EndpointURL` | string |  | For load-balanced, autoscaling environments, the URL to the LoadBalancer. For single-instance environments, the IP address of the instance. |
| `CNAME` | string | length 1..255 | The URL to the CNAME for this environment. |
| `DateCreated` | timestamp |  | The creation date for this environment. |
| `DateUpdated` | timestamp |  | The last modified date for this environment. |
| `Status` | [EnvironmentStatus](shapes-1.md#environmentstatus) |  | The current operational status of the environment:<br>- `Aborting`: Environment is in the process of aborting a deployment.<br>- `Launching`: Environment is in the process of initial deployment.<br>- `LinkingFrom`: Environment is in the process of being linked to by another environment. See [Environment links](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/environment-cfg-links.html) for details.<br>- `LinkingTo`: Environment is in the process of linking to another environment. See [Environment links](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/environment-cfg-links.html) for details.<br>- `Updating`: Environment is in the process of updating its configuration settings or application version.<br>- `Ready`: Environment is available to have an action performed on it, such as update or terminate.<br>- `Terminating`: Environment is in the shut-down process.<br>- `Terminated`: Environment is not running. |
| `AbortableOperationInProgress` | boolean |  | Indicates if there is an in-progress environment configuration update or application version deployment that you can cancel.<br>`true:` There is an update in progress.<br>`false:` There are no updates currently in progress. |
| `Health` | [EnvironmentHealth](shapes-1.md#environmenthealth) |  | Describes the health status of the environment. Elastic Beanstalk indicates the failure levels for a running environment:<br>- `Red`: Indicates the environment is not responsive. Occurs when three or more consecutive failures occur for an environment.<br>- `Yellow`: Indicates that something is wrong. Occurs when two consecutive failures occur for an environment.<br>- `Green`: Indicates the environment is healthy and fully functional.<br>- `Grey`: Default health for a new environment. The environment is not fully launched and health checks have not started or health checks are suspended during an `UpdateEnvironment` or `RestartEnvironment` request.<br>Default: `Grey` |
| `HealthStatus` | [EnvironmentHealthStatus](shapes-1.md#environmenthealthstatus) |  | Returns the health status of the application running in your environment. For more information, see [Health Colors and Statuses](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/health-enhanced-status.html). |
| `Resources` | [EnvironmentResourcesDescription](shapes-1.md#environmentresourcesdescription) |  | The description of the Amazon Web Services resources used by this environment. |
| `Tier` | [EnvironmentTier](shapes-1.md#environmenttier) |  | Describes the current tier of this environment. |
| `EnvironmentLinks` | list<[EnvironmentLink](shapes-1.md#environmentlink)> |  | A list of links to other environments in the same group. |
| `EnvironmentArn` | string |  | The environment's Amazon Resource Name (ARN), which can be used in other API requests that require an ARN. |
| `OperationsRole` | string | length 1..256 | Important:<br>The operations role feature of Elastic Beanstalk is in beta release and is subject to change.<br>The Amazon Resource Name (ARN) of the environment's operations role. |

Errors: [`InsufficientPrivilegesException`](shapes-1.md#insufficientprivilegesexception)

Example from the model (`smithy.api#examples` of `TerminateEnvironment`, lines 8255-8279 of the model file, verbatim): To terminate an environment

```json
          {
            "title": "To terminate an environment",
            "documentation": "The following operation terminates an Elastic Beanstalk environment named my-env:",
            "input": {
              "EnvironmentName": "my-env"
            },
            "output": {
              "ApplicationName": "my-app",
              "EnvironmentName": "my-env",
              "Status": "Terminating",
              "EnvironmentId": "e-fh2eravpns",
              "EndpointURL": "awseb-e-f-AWSEBLoa-1I9XUMP4-8492WNUP202574.us-west-2.elb.amazonaws.com",
              "SolutionStackName": "64bit Amazon Linux 2015.03 v2.0.0 running Tomcat 8 Java 8",
              "CNAME": "my-env.elasticbeanstalk.com",
              "Health": "Grey",
              "AbortableOperationInProgress": false,
              "Tier": {
                "Version": " ",
                "Type": "Standard",
                "Name": "WebServer"
              },
              "DateUpdated": "2015-08-12T19:05:54.744Z",
              "DateCreated": "2015-08-12T18:52:53.622Z"
            }
          }
```

### `UpdateApplication`

- Updates the specified application to have the specified properties.<br>Note:<br>If a property (for example, `description`) is not provided, the value remains unchanged. To clear these properties, specify an empty string.
- HTTP: `POST /` with `Action=UpdateApplication`
- CLI: `aws elasticbeanstalk update-application`
- boto3: `update_application` (client `elasticbeanstalk`)
- IAM actions: `elasticbeanstalk:UpdateApplication`

Request (`UpdateApplicationMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | yes | length 1..100 | The name of the application to update. If no such application is found, `UpdateApplication` returns an `InvalidParameterValue` error. |
| `Description` | string | no | length 0..200 | A new description for the application.<br>Default: If not specified, Elastic Beanstalk does not update the description. |

Response (`ApplicationDescriptionMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Application` | [ApplicationDescription](shapes-1.md#applicationdescription) |  | The ApplicationDescription of the application. |

Example from the model (`smithy.api#examples` of `UpdateApplication`, lines 8497-8520 of the model file, verbatim): To change an application's description

```json
          {
            "title": "To change an application's description",
            "documentation": "The following operation updates the description of an application named my-app:",
            "input": {
              "ApplicationName": "my-app",
              "Description": "my Elastic Beanstalk application"
            },
            "output": {
              "Application": {
                "ApplicationName": "my-app",
                "Description": "my Elastic Beanstalk application",
                "Versions": [
                  "2fba-stage-150819_234450",
                  "bf07-stage-150820_214945",
                  "93f8",
                  "fd7c-stage-150820_000431",
                  "22a0-stage-150819_185942"
                ],
                "DateCreated": "2015-08-13T19:15:50.449Z",
                "ConfigurationTemplates": [],
                "DateUpdated": "2015-08-20T22:34:56.195Z"
              }
            }
          }
```

### `UpdateApplicationResourceLifecycle`

- Modifies lifecycle settings for an application.
- HTTP: `POST /` with `Action=UpdateApplicationResourceLifecycle`
- CLI: `aws elasticbeanstalk update-application-resource-lifecycle`
- boto3: `update_application_resource_lifecycle` (client `elasticbeanstalk`)
- IAM actions: `elasticbeanstalk:UpdateApplicationResourceLifecycle`

Request (`UpdateApplicationResourceLifecycleMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | yes | length 1..100 | The name of the application. |
| `ResourceLifecycleConfig` | [ApplicationResourceLifecycleConfig](shapes-1.md#applicationresourcelifecycleconfig) | yes |  | The lifecycle configuration. |

Response (`ApplicationResourceLifecycleDescriptionMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ApplicationName` | string | length 1..100 | The name of the application. |
| `ResourceLifecycleConfig` | [ApplicationResourceLifecycleConfig](shapes-1.md#applicationresourcelifecycleconfig) |  | The lifecycle configuration. |

Errors: [`InsufficientPrivilegesException`](shapes-1.md#insufficientprivilegesexception)

### `UpdateApplicationVersion`

- Updates the specified application version to have the specified properties.<br>Note:<br>If a property (for example, `description`) is not provided, the value remains unchanged. To clear properties, specify an empty string.
- HTTP: `POST /` with `Action=UpdateApplicationVersion`
- CLI: `aws elasticbeanstalk update-application-version`
- boto3: `update_application_version` (client `elasticbeanstalk`)
- IAM actions: `elasticbeanstalk:UpdateApplicationVersion`

Request (`UpdateApplicationVersionMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | yes | length 1..100 | The name of the application associated with this version.<br>If no application is found with this name, `UpdateApplication` returns an `InvalidParameterValue` error. |
| `VersionLabel` | string | yes | length 1..100 | The name of the version to update.<br>If no application version is found with this label, `UpdateApplication` returns an `InvalidParameterValue` error. |
| `Description` | string | no | length 0..200 | A new description for this version. |

Response (`ApplicationVersionDescriptionMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ApplicationVersion` | [ApplicationVersionDescription](shapes-1.md#applicationversiondescription) |  | The ApplicationVersionDescription of the application version. |

Example from the model (`smithy.api#examples` of `UpdateApplicationVersion`, lines 8596-8617 of the model file, verbatim): To change an application version's description

```json
          {
            "title": "To change an application version's description",
            "documentation": "The following operation updates the description of an application version named 22a0-stage-150819_185942:",
            "input": {
              "ApplicationName": "my-app",
              "VersionLabel": "22a0-stage-150819_185942",
              "Description": "new description"
            },
            "output": {
              "ApplicationVersion": {
                "ApplicationName": "my-app",
                "VersionLabel": "22a0-stage-150819_185942",
                "Description": "new description",
                "DateCreated": "2015-08-19T18:59:17.646Z",
                "DateUpdated": "2015-08-20T22:53:28.871Z",
                "SourceBundle": {
                  "S3Bucket": "elasticbeanstalk-us-west-2-0123456789012",
                  "S3Key": "my-app/22a0-stage-150819_185942.war"
                }
              }
            }
          }
```

### `UpdateConfigurationTemplate`

- Updates the specified configuration template to have the specified properties or configuration option values.<br>Note:<br>If a property (for example, `ApplicationName`) is not provided, its value remains unchanged. To clear such properties, specify an empty string.<br>Related Topics<br>- DescribeConfigurationOptions
- HTTP: `POST /` with `Action=UpdateConfigurationTemplate`
- CLI: `aws elasticbeanstalk update-configuration-template`
- boto3: `update_configuration_template` (client `elasticbeanstalk`)
- IAM actions: `elasticbeanstalk:UpdateConfigurationTemplate`

Request (`UpdateConfigurationTemplateMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | yes | length 1..100 | The name of the application associated with the configuration template to update.<br>If no application is found with this name, `UpdateConfigurationTemplate` returns an `InvalidParameterValue` error. |
| `TemplateName` | string | yes | length 1..100 | The name of the configuration template to update.<br>If no configuration template is found with this name, `UpdateConfigurationTemplate` returns an `InvalidParameterValue` error. |
| `Description` | string | no | length 0..200 | A new description for the configuration. |
| `OptionSettings` | list<[ConfigurationOptionSetting](shapes-1.md#configurationoptionsetting)> | no |  | A list of configuration option settings to update with the new specified option value. |
| `OptionsToRemove` | list<[OptionSpecification](shapes-1.md#optionspecification)> | no |  | A list of configuration options to remove from the configuration set.<br>Constraint: You can remove only `UserDefined` configuration options. |

Response (`ConfigurationSettingsDescription`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SolutionStackName` | string |  | The name of the solution stack this configuration set uses. |
| `PlatformArn` | string |  | The ARN of the platform version. |
| `ApplicationName` | string | length 1..100 | The name of the application associated with this configuration set. |
| `TemplateName` | string | length 1..100 | If not `null`, the name of the configuration template for this configuration set. |
| `Description` | string | length 0..200 | Describes this configuration set. |
| `EnvironmentName` | string | length 4..40 | If not `null`, the name of the environment for this configuration set. |
| `DeploymentStatus` | [ConfigurationDeploymentStatus](shapes-1.md#configurationdeploymentstatus) |  | If this configuration set is associated with an environment, the `DeploymentStatus` parameter indicates the deployment status of this configuration set:<br>- `null`: This configuration is not associated with a running environment.<br>- `pending`: This is a draft configuration that is not deployed to the associated environment but is in the process of deploying.<br>- `deployed`: This is the configuration that is currently deployed to the associated running environment.<br>- `failed`: This is a draft configuration that failed to successfully deploy. |
| `DateCreated` | timestamp |  | The date (in UTC time) when this configuration set was created. |
| `DateUpdated` | timestamp |  | The date (in UTC time) when this configuration set was last modified. |
| `OptionSettings` | list<[ConfigurationOptionSetting](shapes-1.md#configurationoptionsetting)> |  | A list of the configuration options and their values in this configuration set. |

Errors: [`InsufficientPrivilegesException`](shapes-1.md#insufficientprivilegesexception), [`TooManyBucketsException`](shapes-1.md#toomanybucketsexception)

Example from the model (`smithy.api#examples` of `UpdateConfigurationTemplate`, lines 8669-8689 of the model file, verbatim): To update a configuration template

```json
          {
            "title": "To update a configuration template",
            "documentation": "The following operation removes the configured CloudWatch custom health metrics configuration ConfigDocument from a saved configuration template named my-template:",
            "input": {
              "ApplicationName": "my-app",
              "TemplateName": "my-template",
              "OptionsToRemove": [
                {
                  "Namespace": "aws:elasticbeanstalk:healthreporting:system",
                  "OptionName": "ConfigDocument"
                }
              ]
            },
            "output": {
              "ApplicationName": "my-app",
              "TemplateName": "my-template",
              "DateCreated": "2015-08-20T22:39:31Z",
              "DateUpdated": "2015-08-20T22:43:11Z",
              "SolutionStackName": "64bit Amazon Linux 2015.03 v2.0.0 running Tomcat 8 Java 8"
            }
          }
```

### `UpdateEnvironment`

- Updates the environment description, deploys a new application version, updates the configuration settings to an entirely new configuration template, or updates select configuration option values in the running environment.<br>Attempting to update both the release and configuration is not allowed and Elastic Beanstalk returns an `InvalidParameterCombination` error.<br>When updating the configuration settings to a new template or individual settings, a draft configuration is created and DescribeConfigurationSettings for this environment returns two setting descriptions with different `DeploymentStatus` values.
- HTTP: `POST /` with `Action=UpdateEnvironment`
- CLI: `aws elasticbeanstalk update-environment`
- boto3: `update_environment` (client `elasticbeanstalk`)
- IAM actions: `elasticbeanstalk:UpdateEnvironment`

Request (`UpdateEnvironmentMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | no | length 1..100 | The name of the application with which the environment is associated. |
| `EnvironmentId` | string | no |  | The ID of the environment to update.<br>If no environment with this ID exists, Elastic Beanstalk returns an `InvalidParameterValue` error.<br>Condition: You must specify either this or an EnvironmentName, or both. If you do not specify either, Elastic Beanstalk returns `MissingRequiredParameter` error. |
| `EnvironmentName` | string | no | length 4..40 | The name of the environment to update. If no environment with this name exists, Elastic Beanstalk returns an `InvalidParameterValue` error.<br>Condition: You must specify either this or an EnvironmentId, or both. If you do not specify either, Elastic Beanstalk returns `MissingRequiredParameter` error. |
| `GroupName` | string | no | length 1..19 | The name of the group to which the target environment belongs. Specify a group name only if the environment's name is specified in an environment manifest and not with the environment name or environment ID parameters. See [Environment Manifest (env.yaml)](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/environment-cfg-manifest.html) for details. |
| `Description` | string | no | length 0..200 | If this parameter is specified, Elastic Beanstalk updates the description of this environment. |
| `Tier` | [EnvironmentTier](shapes-1.md#environmenttier) | no |  | This specifies the tier to use to update the environment.<br>Condition: At this time, if you change the tier version, name, or type, Elastic Beanstalk returns `InvalidParameterValue` error. |
| `VersionLabel` | string | no | length 1..100 | If this parameter is specified, Elastic Beanstalk deploys the named application version to the environment. If no such application version is found, returns an `InvalidParameterValue` error. |
| `TemplateName` | string | no | length 1..100 | If this parameter is specified, Elastic Beanstalk deploys this configuration template to the environment. If no such configuration template is found, Elastic Beanstalk returns an `InvalidParameterValue` error. |
| `SolutionStackName` | string | no |  | This specifies the platform version that the environment will run after the environment is updated. |
| `PlatformArn` | string | no |  | The ARN of the platform, if used. |
| `OptionSettings` | list<[ConfigurationOptionSetting](shapes-1.md#configurationoptionsetting)> | no |  | If specified, Elastic Beanstalk updates the configuration set associated with the running environment and sets the specified configuration options to the requested value. |
| `OptionsToRemove` | list<[OptionSpecification](shapes-1.md#optionspecification)> | no |  | A list of custom user-defined configuration options to remove from the configuration set for this environment. |

Response (`EnvironmentDescription`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EnvironmentName` | string | length 4..40 | The name of this environment. |
| `EnvironmentId` | string |  | The ID of this environment. |
| `ApplicationName` | string | length 1..100 | The name of the application associated with this environment. |
| `VersionLabel` | string | length 1..100 | The application version deployed in this environment. |
| `SolutionStackName` | string |  | The name of the `SolutionStack` deployed with this environment. |
| `PlatformArn` | string |  | The ARN of the platform version. |
| `TemplateName` | string | length 1..100 | The name of the configuration template used to originally launch this environment. |
| `Description` | string | length 0..200 | Describes this environment. |
| `EndpointURL` | string |  | For load-balanced, autoscaling environments, the URL to the LoadBalancer. For single-instance environments, the IP address of the instance. |
| `CNAME` | string | length 1..255 | The URL to the CNAME for this environment. |
| `DateCreated` | timestamp |  | The creation date for this environment. |
| `DateUpdated` | timestamp |  | The last modified date for this environment. |
| `Status` | [EnvironmentStatus](shapes-1.md#environmentstatus) |  | The current operational status of the environment:<br>- `Aborting`: Environment is in the process of aborting a deployment.<br>- `Launching`: Environment is in the process of initial deployment.<br>- `LinkingFrom`: Environment is in the process of being linked to by another environment. See [Environment links](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/environment-cfg-links.html) for details.<br>- `LinkingTo`: Environment is in the process of linking to another environment. See [Environment links](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/environment-cfg-links.html) for details.<br>- `Updating`: Environment is in the process of updating its configuration settings or application version.<br>- `Ready`: Environment is available to have an action performed on it, such as update or terminate.<br>- `Terminating`: Environment is in the shut-down process.<br>- `Terminated`: Environment is not running. |
| `AbortableOperationInProgress` | boolean |  | Indicates if there is an in-progress environment configuration update or application version deployment that you can cancel.<br>`true:` There is an update in progress.<br>`false:` There are no updates currently in progress. |
| `Health` | [EnvironmentHealth](shapes-1.md#environmenthealth) |  | Describes the health status of the environment. Elastic Beanstalk indicates the failure levels for a running environment:<br>- `Red`: Indicates the environment is not responsive. Occurs when three or more consecutive failures occur for an environment.<br>- `Yellow`: Indicates that something is wrong. Occurs when two consecutive failures occur for an environment.<br>- `Green`: Indicates the environment is healthy and fully functional.<br>- `Grey`: Default health for a new environment. The environment is not fully launched and health checks have not started or health checks are suspended during an `UpdateEnvironment` or `RestartEnvironment` request.<br>Default: `Grey` |
| `HealthStatus` | [EnvironmentHealthStatus](shapes-1.md#environmenthealthstatus) |  | Returns the health status of the application running in your environment. For more information, see [Health Colors and Statuses](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/health-enhanced-status.html). |
| `Resources` | [EnvironmentResourcesDescription](shapes-1.md#environmentresourcesdescription) |  | The description of the Amazon Web Services resources used by this environment. |
| `Tier` | [EnvironmentTier](shapes-1.md#environmenttier) |  | Describes the current tier of this environment. |
| `EnvironmentLinks` | list<[EnvironmentLink](shapes-1.md#environmentlink)> |  | A list of links to other environments in the same group. |
| `EnvironmentArn` | string |  | The environment's Amazon Resource Name (ARN), which can be used in other API requests that require an ARN. |
| `OperationsRole` | string | length 1..256 | Important:<br>The operations role feature of Elastic Beanstalk is in beta release and is subject to change.<br>The Amazon Resource Name (ARN) of the environment's operations role. |

Errors: [`InsufficientPrivilegesException`](shapes-1.md#insufficientprivilegesexception), [`TooManyBucketsException`](shapes-1.md#toomanybucketsexception)

Example from the model (`smithy.api#examples` of `UpdateEnvironment`, lines 8756-8803 of the model file, verbatim): To configure option settings

```json
          {
            "title": "To configure option settings",
            "documentation": "The following operation configures several options in the aws:elb:loadbalancer namespace:",
            "input": {
              "EnvironmentName": "my-env",
              "OptionSettings": [
                {
                  "Namespace": "aws:elb:healthcheck",
                  "OptionName": "Interval",
                  "Value": "15"
                },
                {
                  "Namespace": "aws:elb:healthcheck",
                  "OptionName": "Timeout",
                  "Value": "8"
                },
                {
                  "Namespace": "aws:elb:healthcheck",
                  "OptionName": "HealthyThreshold",
                  "Value": "2"
                },
                {
                  "Namespace": "aws:elb:healthcheck",
                  "OptionName": "UnhealthyThreshold",
                  "Value": "3"
                }
              ]
            },
            "output": {
              "ApplicationName": "my-app",
              "EnvironmentName": "my-env",
              "VersionLabel": "7f58-stage-150812_025409",
              "Status": "Updating",
              "EnvironmentId": "e-wtp2rpqsej",
              "EndpointURL": "awseb-e-w-AWSEBLoa-14XB83101Q4L-104QXY80921.sa-east-1.elb.amazonaws.com",
              "SolutionStackName": "64bit Amazon Linux 2015.03 v2.0.0 running Tomcat 8 Java 8",
              "CNAME": "my-env.elasticbeanstalk.com",
              "Health": "Grey",
              "AbortableOperationInProgress": true,
              "Tier": {
                "Version": " ",
                "Type": "Standard",
                "Name": "WebServer"
              },
              "DateUpdated": "2015-08-12T18:15:23.804Z",
              "DateCreated": "2015-08-07T20:48:49.599Z"
            }
          },
```

Example from the model (`smithy.api#examples` of `UpdateEnvironment`, lines 8804-8829 of the model file, verbatim): To update an environment to a new version

```json
          {
            "title": "To update an environment to a new version",
            "documentation": "The following operation updates an environment named \"my-env\" to version \"v2\" of the application to which it belongs:",
            "input": {
              "EnvironmentName": "my-env",
              "VersionLabel": "v2"
            },
            "output": {
              "ApplicationName": "my-app",
              "EnvironmentName": "my-env",
              "VersionLabel": "v2",
              "Status": "Updating",
              "EnvironmentId": "e-szqipays4h",
              "EndpointURL": "awseb-e-i-AWSEBLoa-1RDLX6TC9VUAO-0123456789.us-west-2.elb.amazonaws.com",
              "SolutionStackName": "64bit Amazon Linux running Tomcat 7",
              "CNAME": "my-env.elasticbeanstalk.com",
              "Health": "Grey",
              "Tier": {
                "Version": " ",
                "Type": "Standard",
                "Name": "WebServer"
              },
              "DateUpdated": "2015-02-03T23:12:29.119Z",
              "DateCreated": "2015-02-03T23:04:54.453Z"
            }
          }
```

### `UpdateTagsForResource`

- Update the list of tags applied to an Elastic Beanstalk resource. Two lists can be passed: `TagsToAdd` for tags to add or update, and `TagsToRemove`.<br>Elastic Beanstalk supports tagging of all of its resources. For details about resource tagging, see [Tagging Application Resources](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/applications-tagging-resources.html).<br>If you create a custom policy to control permission to this operation, specify one of the following two virtual actions (or both) instead of the API operation name:<br>elasticbeanstalk:AddTags<br>Controls permission to call `UpdateTagsForResource` and pass a list of tags to add in the `TagsToAdd` parameter.<br>elasticbeanstalk:RemoveTags<br>Controls permission to call `UpdateTagsForResource` and pass a list of tag keys to remove in the `TagsToRemove` parameter.<br>For details about creating a custom user policy, see [Creating a Custom User Policy](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/AWSHowTo.iam.managed-policies.html#AWSHowTo.iam.policies).
- HTTP: `POST /` with `Action=UpdateTagsForResource`
- CLI: `aws elasticbeanstalk update-tags-for-resource`
- boto3: `update_tags_for_resource` (client `elasticbeanstalk`)
- IAM actions: `elasticbeanstalk:UpdateTagsForResource`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `elasticbeanstalk:AddTags`, `elasticbeanstalk:RemoveTags`

Request (`UpdateTagsForResourceMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes |  | The Amazon Resource Name (ARN) of the resouce to be updated.<br>Must be the ARN of an Elastic Beanstalk resource. |
| `TagsToAdd` | list<[Tag](shapes-1.md#tag)> | no |  | A list of tags to add or update. If a key of an existing tag is added, the tag's value is updated.<br>Specify at least one of these parameters: `TagsToAdd`, `TagsToRemove`. |
| `TagsToRemove` | list<string> | no |  | A list of tag keys to remove. If a tag key doesn't exist, it is silently ignored.<br>Specify at least one of these parameters: `TagsToAdd`, `TagsToRemove`. |

Response: none

Errors: [`InsufficientPrivilegesException`](shapes-1.md#insufficientprivilegesexception), [`OperationInProgressException`](shapes-1.md#operationinprogressexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ResourceTypeNotSupportedException`](shapes-1.md#resourcetypenotsupportedexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception)

### `ValidateConfigurationSettings`

- Takes a set of configuration settings and either a configuration template or environment, and determines whether those values are valid.<br>This action returns a list of messages indicating any errors or warnings associated with the selection of option values.
- HTTP: `POST /` with `Action=ValidateConfigurationSettings`
- CLI: `aws elasticbeanstalk validate-configuration-settings`
- boto3: `validate_configuration_settings` (client `elasticbeanstalk`)
- IAM actions: `elasticbeanstalk:ValidateConfigurationSettings`

Request (`ValidateConfigurationSettingsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | yes | length 1..100 | The name of the application that the configuration template or environment belongs to. |
| `TemplateName` | string | no | length 1..100 | The name of the configuration template to validate the settings against.<br>Condition: You cannot specify both this and an environment name. |
| `EnvironmentName` | string | no | length 4..40 | The name of the environment to validate the settings against.<br>Condition: You cannot specify both this and a configuration template name. |
| `OptionSettings` | list<[ConfigurationOptionSetting](shapes-1.md#configurationoptionsetting)> | yes |  | A list of the options and desired values to evaluate. |

Response (`ConfigurationSettingsValidationMessages`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Messages` | list<[ValidationMessage](shapes-1.md#validationmessage)> |  | A list of ValidationMessage. |

Errors: [`InsufficientPrivilegesException`](shapes-1.md#insufficientprivilegesexception), [`TooManyBucketsException`](shapes-1.md#toomanybucketsexception)

Example from the model (`smithy.api#examples` of `ValidateConfigurationSettings`, lines 8992-9009 of the model file, verbatim): To validate configuration settings

```json
          {
            "title": "To validate configuration settings",
            "documentation": "The following operation validates a CloudWatch custom metrics config document:",
            "input": {
              "ApplicationName": "my-app",
              "EnvironmentName": "my-env",
              "OptionSettings": [
                {
                  "Namespace": "aws:elasticbeanstalk:healthreporting:system",
                  "OptionName": "ConfigDocument",
                  "Value": "{\"CloudWatchMetrics\": {\"Environment\": {\"ApplicationLatencyP99.9\": null,\"InstancesSevere\": 60,\"ApplicationLatencyP90\": 60,\"ApplicationLatencyP99\": null,\"ApplicationLatencyP95\": 60,\"InstancesUnknown\": 60,\"ApplicationLatencyP85\": 60,\"InstancesInfo\": null,\"ApplicationRequests2xx\": null,\"InstancesDegraded\": null,\"InstancesWarning\": 60,\"ApplicationLatencyP50\": 60,\"ApplicationRequestsTotal\": null,\"InstancesNoData\": null,\"InstancesPending\": 60,\"ApplicationLatencyP10\": null,\"ApplicationRequests5xx\": null,\"ApplicationLatencyP75\": null,\"InstancesOk\": 60,\"ApplicationRequests3xx\": null,\"ApplicationRequests4xx\": null},\"Instance\": {\"ApplicationLatencyP99.9\": null,\"ApplicationLatencyP90\": 60,\"ApplicationLatencyP99\": null,\"ApplicationLatencyP95\": null,\"ApplicationLatencyP85\": null,\"CPUUser\": 60,\"ApplicationRequests2xx\": null,\"CPUIdle\": null,\"ApplicationLatencyP50\": null,\"ApplicationRequestsTotal\": 60,\"RootFilesystemUtil\": null,\"LoadAverage1min\": null,\"CPUIrq\": null,\"CPUNice\": 60,\"CPUIowait\": 60,\"ApplicationLatencyP10\": null,\"LoadAverage5min\": null,\"ApplicationRequests5xx\": null,\"ApplicationLatencyP75\": 60,\"CPUSystem\": 60,\"ApplicationRequests3xx\": 60,\"ApplicationRequests4xx\": null,\"InstanceHealth\": null,\"CPUSoftirq\": 60}},\"Version\": 1}"
                }
              ]
            },
            "output": {
              "Messages": []
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/elastic-beanstalk/service/2010-12-01/elastic-beanstalk-2010-12-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_elasticbeanstalk.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `ListPlatformVersions`: `elasticbeanstalk:ListPlatformVersions` (linked to https://docs.aws.amazon.com/elasticbeanstalk/latest/api/API_ListPlatformVersions.html) | `ListTagsForResource`: `elasticbeanstalk:ListTagsForResource` (linked to https://docs.aws.amazon.com/elasticbeanstalk/latest/api/API_ListTagsForResource.html) | `RebuildEnvironment`: `elasticbeanstalk:RebuildEnvironment` (linked to https://docs.aws.amazon.com/elasticbeanstalk/latest/api/API_RebuildEnvironment.html) | `RequestEnvironmentInfo`: `elasticbeanstalk:RequestEnvironmentInfo` (linked to https://docs.aws.amazon.com/elasticbeanstalk/latest/api/API_RequestEnvironmentInfo.html) | `RestartAppServer`: `elasticbeanstalk:RestartAppServer` (linked to https://docs.aws.amazon.com/elasticbeanstalk/latest/api/API_RestartAppServer.html) | `RetrieveEnvironmentInfo`: `elasticbeanstalk:RetrieveEnvironmentInfo` (linked to https://docs.aws.amazon.com/elasticbeanstalk/latest/api/API_RetrieveEnvironmentInfo.html) | `SwapEnvironmentCNAMEs`: `elasticbeanstalk:SwapEnvironmentCNAMEs` (linked to https://docs.aws.amazon.com/elasticbeanstalk/latest/api/API_SwapEnvironmentCNAMEs.html) | `TerminateEnvironment`: `elasticbeanstalk:TerminateEnvironment` (linked to https://docs.aws.amazon.com/elasticbeanstalk/latest/api/API_TerminateEnvironment.html) | `UpdateApplication`: `elasticbeanstalk:UpdateApplication` (linked to https://docs.aws.amazon.com/elasticbeanstalk/latest/api/API_UpdateApplication.html) | `UpdateApplicationResourceLifecycle`: `elasticbeanstalk:UpdateApplicationResourceLifecycle` (linked to https://docs.aws.amazon.com/elasticbeanstalk/latest/api/API_UpdateApplicationResourceLifecycle.html) | `UpdateApplicationVersion`: `elasticbeanstalk:UpdateApplicationVersion` (linked to https://docs.aws.amazon.com/elasticbeanstalk/latest/api/API_UpdateApplicationVersion.html) | `UpdateConfigurationTemplate`: `elasticbeanstalk:UpdateConfigurationTemplate` (linked to https://docs.aws.amazon.com/elasticbeanstalk/latest/api/API_UpdateConfigurationTemplate.html) | `UpdateEnvironment`: `elasticbeanstalk:UpdateEnvironment` (linked to https://docs.aws.amazon.com/elasticbeanstalk/latest/api/API_UpdateEnvironment.html) | `UpdateTagsForResource`: `elasticbeanstalk:UpdateTagsForResource` (linked to https://docs.aws.amazon.com/elasticbeanstalk/latest/api/API_UpdateTagsForResource.html) | `ValidateConfigurationSettings`: `elasticbeanstalk:ValidateConfigurationSettings` (linked to https://docs.aws.amazon.com/elasticbeanstalk/latest/api/API_ValidateConfigurationSettings.html).
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/elasticbeanstalk/2010-12-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- 1 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/elasticbeanstalk/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
