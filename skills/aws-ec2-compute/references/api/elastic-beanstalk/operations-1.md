---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/elastic-beanstalk/service/2010-12-01/elastic-beanstalk-2010-12-01.json
---

# AWS Elastic Beanstalk operations (elastic-beanstalk) (part 1/2)

## Signature / Usage

Operations of `elastic-beanstalk` (sdkId `Elastic Beanstalk`, protocol `awsQuery`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `AbortEnvironmentUpdate`

- Cancels in-progress environment configuration update or application version deployment.
- HTTP: `POST /` with `Action=AbortEnvironmentUpdate`
- CLI: `aws elasticbeanstalk abort-environment-update`
- boto3: `abort_environment_update` (client `elasticbeanstalk`)
- IAM actions: `elasticbeanstalk:AbortEnvironmentUpdate`

Request (`AbortEnvironmentUpdateMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnvironmentId` | string | no |  | This specifies the ID of the environment with the in-progress update that you want to cancel. |
| `EnvironmentName` | string | no | length 4..40 | This specifies the name of the environment with the in-progress update that you want to cancel. |

Response: none

Errors: [`InsufficientPrivilegesException`](shapes-1.md#insufficientprivilegesexception)

Example from the model (`smithy.api#examples` of `AbortEnvironmentUpdate`, lines 1389-1395 of the model file, verbatim): To abort a deployment

```json
          {
            "title": "To abort a deployment",
            "documentation": "The following code aborts a running application version deployment for an environment named my-env:",
            "input": {
              "EnvironmentName": "my-env"
            }
          }
```

### `ApplyEnvironmentManagedAction`

- Applies a scheduled managed action immediately. A managed action can be applied only if its status is `Scheduled`. Get the status and action ID of a managed action with DescribeEnvironmentManagedActions.
- HTTP: `POST /` with `Action=ApplyEnvironmentManagedAction`
- CLI: `aws elasticbeanstalk apply-environment-managed-action`
- boto3: `apply_environment_managed_action` (client `elasticbeanstalk`)
- IAM actions: `elasticbeanstalk:ApplyEnvironmentManagedAction`

Request (`ApplyEnvironmentManagedActionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnvironmentName` | string | no |  | The name of the target environment. |
| `EnvironmentId` | string | no |  | The environment ID of the target environment. |
| `ActionId` | string | yes |  | The action ID of the scheduled managed action to execute. |

Response (`ApplyEnvironmentManagedActionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ActionId` | string |  | The action ID of the managed action. |
| `ActionDescription` | string |  | A description of the managed action. |
| `ActionType` | [ActionType](shapes-1.md#actiontype) |  | The type of managed action. |
| `Status` | string |  | The status of the managed action. |

Errors: [`ElasticBeanstalkServiceException`](shapes-1.md#elasticbeanstalkserviceexception), [`ManagedActionInvalidStateException`](shapes-1.md#managedactioninvalidstateexception)

### `AssociateEnvironmentOperationsRole`

- Important:<br>The operations role feature of Elastic Beanstalk is in beta release and is subject to change.<br>Add or change the operations role used by an environment. After this call is made, Elastic Beanstalk uses the associated operations role for permissions to downstream services during subsequent calls acting on this environment.
- HTTP: `POST /` with `Action=AssociateEnvironmentOperationsRole`
- CLI: `aws elasticbeanstalk associate-environment-operations-role`
- boto3: `associate_environment_operations_role` (client `elasticbeanstalk`)
- IAM actions: `elasticbeanstalk:AssociateEnvironmentOperationsRole`

Request (`AssociateEnvironmentOperationsRoleMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnvironmentName` | string | yes | length 4..40 | The name of the environment to which to set the operations role. |
| `OperationsRole` | string | yes | length 1..256 | The Amazon Resource Name (ARN) of an existing IAM role to be used as the environment's operations role. |

Response: none

Errors: [`InsufficientPrivilegesException`](shapes-1.md#insufficientprivilegesexception)

### `CheckDNSAvailability`

- Checks if the specified CNAME is available.
- HTTP: `POST /` with `Action=CheckDNSAvailability`
- CLI: `aws elasticbeanstalk check-dns-availability`
- boto3: `check_dns_availability` (client `elasticbeanstalk`)
- IAM actions: `elasticbeanstalk:CheckDNSAvailability`

Request (`CheckDNSAvailabilityMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CNAMEPrefix` | string | yes | length 4..63 | The prefix used when this CNAME is reserved. |

Response (`CheckDNSAvailabilityResultMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Available` | boolean |  | Indicates if the specified CNAME is available:<br>- `true` : The CNAME is available.<br>- `false` : The CNAME is not available. |
| `FullyQualifiedCNAME` | string | length 1..255 | The fully qualified CNAME to reserve when CreateEnvironment is called with the provided prefix. |

Example from the model (`smithy.api#examples` of `CheckDNSAvailability`, lines 2209-2219 of the model file, verbatim): To check the availability of a CNAME

```json
          {
            "title": "To check the availability of a CNAME",
            "documentation": "The following operation checks the availability of the subdomain my-cname:",
            "input": {
              "CNAMEPrefix": "my-cname"
            },
            "output": {
              "Available": true,
              "FullyQualifiedCNAME": "my-cname.us-west-2.elasticbeanstalk.com"
            }
          }
```

### `ComposeEnvironments`

- Create or update a group of environments that each run a separate component of a single application. Takes a list of version labels that specify application source bundles for each of the environments to create or update. The name of each environment and other required information must be included in the source bundles in an environment manifest named `env.yaml`. See [Compose Environments](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/environment-mgmt-compose.html) for details.
- HTTP: `POST /` with `Action=ComposeEnvironments`
- CLI: `aws elasticbeanstalk compose-environments`
- boto3: `compose_environments` (client `elasticbeanstalk`)
- IAM actions: `elasticbeanstalk:ComposeEnvironments`

Request (`ComposeEnvironmentsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | no | length 1..100 | The name of the application to which the specified source bundles belong. |
| `GroupName` | string | no | length 1..19 | The name of the group to which the target environments belong. Specify a group name only if the environment name defined in each target environment's manifest ends with a + (plus) character. See [Environment Manifest (env.yaml)](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/environment-cfg-manifest.html) for details. |
| `VersionLabels` | list<string> | no |  | A list of version labels, specifying one or more application source bundles that belong to the target application. Each source bundle must include an environment manifest that specifies the name of the environment and the name of the solution stack to use, and optionally can specify environment links to create. |

Response (`EnvironmentDescriptionsMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Environments` | list<[EnvironmentDescription](shapes-1.md#environmentdescription)> |  | Returns an EnvironmentDescription list. |
| `NextToken` | string |  | In a paginated request, the token that you can pass in a subsequent request to get the next response page. |

Errors: [`InsufficientPrivilegesException`](shapes-1.md#insufficientprivilegesexception), [`TooManyEnvironmentsException`](shapes-1.md#toomanyenvironmentsexception)

### `CreateApplication`

- Creates an application that has one configuration template named `default` and no application versions.
- HTTP: `POST /` with `Action=CreateApplication`
- CLI: `aws elasticbeanstalk create-application`
- boto3: `create_application` (client `elasticbeanstalk`)
- IAM actions: `elasticbeanstalk:CreateApplication`

Request (`CreateApplicationMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | yes | length 1..100 | The name of the application. Must be unique within your account. |
| `Description` | string | no | length 0..200 | Your description of the application. |
| `ResourceLifecycleConfig` | [ApplicationResourceLifecycleConfig](shapes-1.md#applicationresourcelifecycleconfig) | no |  | Specifies an application resource lifecycle configuration to prevent your application from accumulating too many versions. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | Specifies the tags applied to the application.<br>Elastic Beanstalk applies these tags only to the application. Environments that you create in the application don't inherit the tags. |

Response (`ApplicationDescriptionMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Application` | [ApplicationDescription](shapes-1.md#applicationdescription) |  | The ApplicationDescription of the application. |

Errors: [`TooManyApplicationsException`](shapes-1.md#toomanyapplicationsexception)

Example from the model (`smithy.api#examples` of `CreateApplication`, lines 2705-2721 of the model file, verbatim): To create a new application

```json
          {
            "title": "To create a new application",
            "documentation": "The following operation creates a new application named my-app:",
            "input": {
              "ApplicationName": "my-app",
              "Description": "my application"
            },
            "output": {
              "Application": {
                "ApplicationName": "my-app",
                "ConfigurationTemplates": [],
                "DateUpdated": "2015-02-12T18:32:21.181Z",
                "Description": "my application",
                "DateCreated": "2015-02-12T18:32:21.181Z"
              }
            }
          }
```

### `CreateApplicationVersion`

- Creates an application version for the specified application. You can create an application version from a source bundle in Amazon S3, a commit in CodeCommit, or the output of an CodeBuild build as follows:<br>Specify a commit in an CodeCommit repository with `SourceBuildInformation`.<br>Specify a build in an CodeBuild with `SourceBuildInformation` and `BuildConfiguration`.<br>Specify a source bundle in Amazon S3 with `SourceBundle`<br>Omit both `SourceBuildInformation` and `SourceBundle` to use the default sample application.<br>Note:<br>After you create an application version with a specified Amazon S3 bucket and key location, you can't change that Amazon S3 location. If you change the Amazon S3 location, you receive an exception when you attempt to launch an environment from the application version.
- HTTP: `POST /` with `Action=CreateApplicationVersion`
- CLI: `aws elasticbeanstalk create-application-version`
- boto3: `create_application_version` (client `elasticbeanstalk`)
- IAM actions: `elasticbeanstalk:CreateApplicationVersion`

Request (`CreateApplicationVersionMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | yes | length 1..100 | The name of the application. If no application is found with this name, and `AutoCreateApplication` is `false`, returns an `InvalidParameterValue` error. |
| `VersionLabel` | string | yes | length 1..100 | A label identifying this version.<br>Constraint: Must be unique per application. If an application version already exists with this label for the specified application, Elastic Beanstalk returns an `InvalidParameterValue` error. |
| `Description` | string | no | length 0..200 | A description of this application version. |
| `SourceBuildInformation` | [SourceBuildInformation](shapes-1.md#sourcebuildinformation) | no |  | Specify a commit in an CodeCommit Git repository to use as the source code for the application version. |
| `SourceBundle` | [S3Location](shapes-1.md#s3location) | no |  | The Amazon S3 bucket and key that identify the location of the source bundle for this version.<br>Note:<br>The Amazon S3 bucket must be in the same region as the environment.<br>Unless you're specifying a source bundle in the bucket that Elastic Beanstalk manages in your account, you must assign a custom policy to your user, and grant `Allow` permission to the `s3:Get*` actions on your S3 object resource, for example, `arn:aws:s3:::your-bucket/your-source-bundle-object`.<br>Specify a source bundle in Amazon S3 or a commit in an CodeCommit repository (with `SourceBuildInformation`), but not both. If neither `SourceBundle` nor `SourceBuildInformation` are provided, Elastic Beanstalk uses a sample application. |
| `BuildConfiguration` | [BuildConfiguration](shapes-1.md#buildconfiguration) | no |  | Settings for an CodeBuild build.<br>Don't specify `BuildConfiguration` together with `ImageConfiguration`, which configures a container image build instead. |
| `AutoCreateApplication` | boolean | no |  | Set to `true` to create an application with the specified name if it doesn't already exist. |
| `Process` | boolean | no |  | Pre-processes and validates the environment manifest (`env.yaml`) and configuration files (`*.config` files in the `.ebextensions` folder) in the source bundle. Validating configuration files can identify issues prior to deploying the application version to an environment.<br>You must turn processing on for application versions that you create using CodeBuild or CodeCommit. For application versions built from a source bundle in Amazon S3, processing is optional.<br>For application versions with `ImageConfiguration.Build`, `Process` determines when Elastic Beanstalk builds the container image. Set it to `true` to build the image when you create the application version. If you don't, Elastic Beanstalk builds the image when you first deploy the application version to an environment.<br>Note:<br>The `Process` option validates Elastic Beanstalk configuration files. It doesn't validate your application's configuration files, like proxy server or Docker configuration. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | Specifies the tags applied to the application version.<br>Elastic Beanstalk applies these tags only to the application version. Environments that use the application version don't inherit the tags. |
| `ImageConfiguration` | [ImageConfiguration](shapes-1.md#imageconfiguration) | no |  | The source of the container image for this application version. You can specify an image that you built and pushed to a container registry yourself, or settings for Elastic Beanstalk to build one from your source bundle. Specify exactly one of the `Source` and `Build` members.<br>Don't specify `ImageConfiguration` together with `BuildConfiguration`, which configures an CodeBuild build instead. |

Response (`ApplicationVersionDescriptionMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ApplicationVersion` | [ApplicationVersionDescription](shapes-1.md#applicationversiondescription) |  | The ApplicationVersionDescription of the application version. |

Errors: [`CodeBuildNotInServiceRegionException`](shapes-1.md#codebuildnotinserviceregionexception), [`InsufficientPrivilegesException`](shapes-1.md#insufficientprivilegesexception), [`S3LocationNotInServiceRegionException`](shapes-1.md#s3locationnotinserviceregionexception), [`TooManyApplicationsException`](shapes-1.md#toomanyapplicationsexception), [`TooManyApplicationVersionsException`](shapes-1.md#toomanyapplicationversionsexception)

Example from the model (`smithy.api#examples` of `CreateApplicationVersion`, lines 2787-2814 of the model file, verbatim): To create a new application

```json
          {
            "title": "To create a new application",
            "documentation": "The following operation creates a new version (v1) of an application named my-app:",
            "input": {
              "ApplicationName": "my-app",
              "VersionLabel": "v1",
              "Description": "my-app-v1",
              "SourceBundle": {
                "S3Bucket": "my-bucket",
                "S3Key": "sample.war"
              },
              "AutoCreateApplication": true,
              "Process": true
            },
            "output": {
              "ApplicationVersion": {
                "ApplicationName": "my-app",
                "VersionLabel": "v1",
                "Description": "my-app-v1",
                "DateCreated": "2015-02-03T23:01:25.412Z",
                "DateUpdated": "2015-02-03T23:01:25.412Z",
                "SourceBundle": {
                  "S3Bucket": "my-bucket",
                  "S3Key": "sample.war"
                }
              }
            }
          }
```

### `CreateConfigurationTemplate`

- Creates an Elastic Beanstalk configuration template, associated with a specific Elastic Beanstalk application. You define application configuration settings in a configuration template. You can then use the configuration template to deploy different versions of the application with the same configuration settings.<br>Templates aren't associated with any environment. The `EnvironmentName` response element is always `null`.<br>Related Topics<br>- DescribeConfigurationOptions<br>- DescribeConfigurationSettings<br>- ListAvailableSolutionStacks
- HTTP: `POST /` with `Action=CreateConfigurationTemplate`
- CLI: `aws elasticbeanstalk create-configuration-template`
- boto3: `create_configuration_template` (client `elasticbeanstalk`)
- IAM actions: `elasticbeanstalk:CreateConfigurationTemplate`

Request (`CreateConfigurationTemplateMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | yes | length 1..100 | The name of the Elastic Beanstalk application to associate with this configuration template. |
| `TemplateName` | string | yes | length 1..100 | The name of the configuration template.<br>Constraint: This name must be unique per application. |
| `SolutionStackName` | string | no |  | The name of an Elastic Beanstalk solution stack (platform version) that this configuration uses. For example, `64bit Amazon Linux 2013.09 running Tomcat 7 Java 7`. A solution stack specifies the operating system, runtime, and application server for a configuration template. It also determines the set of configuration options as well as the possible and default values. For more information, see [Supported Platforms](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/concepts.platforms.html) in the Elastic Beanstalk Developer Guide.<br>You must specify `SolutionStackName` if you don't specify `PlatformArn`, `EnvironmentId`, or `SourceConfiguration`.<br>Use the [`ListAvailableSolutionStacks`](https://docs.aws.amazon.com/elasticbeanstalk/latest/api/API_ListAvailableSolutionStacks.html) API to obtain a list of available solution stacks. |
| `PlatformArn` | string | no |  | The Amazon Resource Name (ARN) of the custom platform. For more information, see [Custom Platforms](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/custom-platforms.html) in the Elastic Beanstalk Developer Guide.<br>Note:<br>If you specify `PlatformArn`, then don't specify `SolutionStackName`. |
| `SourceConfiguration` | [SourceConfiguration](shapes-1.md#sourceconfiguration) | no |  | An Elastic Beanstalk configuration template to base this one on. If specified, Elastic Beanstalk uses the configuration values from the specified configuration template to create a new configuration.<br>Values specified in `OptionSettings` override any values obtained from the `SourceConfiguration`.<br>You must specify `SourceConfiguration` if you don't specify `PlatformArn`, `EnvironmentId`, or `SolutionStackName`.<br>Constraint: If both solution stack name and source configuration are specified, the solution stack of the source configuration template must match the specified solution stack name. |
| `EnvironmentId` | string | no |  | The ID of an environment whose settings you want to use to create the configuration template. You must specify `EnvironmentId` if you don't specify `PlatformArn`, `SolutionStackName`, or `SourceConfiguration`. |
| `Description` | string | no | length 0..200 | An optional description for this configuration. |
| `OptionSettings` | list<[ConfigurationOptionSetting](shapes-1.md#configurationoptionsetting)> | no |  | Option values for the Elastic Beanstalk configuration, such as the instance type. If specified, these values override the values obtained from the solution stack or the source configuration template. For a complete list of Elastic Beanstalk configuration options, see [Option Values](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/command-options.html) in the Elastic Beanstalk Developer Guide. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | Specifies the tags applied to the configuration template. |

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

Errors: [`InsufficientPrivilegesException`](shapes-1.md#insufficientprivilegesexception), [`TooManyBucketsException`](shapes-1.md#toomanybucketsexception), [`TooManyConfigurationTemplatesException`](shapes-1.md#toomanyconfigurationtemplatesexception)

Example from the model (`smithy.api#examples` of `CreateConfigurationTemplate`, lines 2911-2926 of the model file, verbatim): To create a configuration template

```json
          {
            "title": "To create a configuration template",
            "documentation": "The following operation creates a configuration template named my-app-v1 from the settings applied to an environment with the id e-rpqsewtp2j:",
            "input": {
              "ApplicationName": "my-app",
              "TemplateName": "my-app-v1",
              "EnvironmentId": "e-rpqsewtp2j"
            },
            "output": {
              "ApplicationName": "my-app",
              "TemplateName": "my-app-v1",
              "DateCreated": "2015-08-12T18:40:39Z",
              "DateUpdated": "2015-08-12T18:40:39Z",
              "SolutionStackName": "64bit Amazon Linux 2015.03 v2.0.0 running Tomcat 8 Java 8"
            }
          }
```

### `CreateEnvironment`

- Launches an Elastic Beanstalk environment for the specified application using the specified configuration.
- HTTP: `POST /` with `Action=CreateEnvironment`
- CLI: `aws elasticbeanstalk create-environment`
- boto3: `create_environment` (client `elasticbeanstalk`)
- IAM actions: `elasticbeanstalk:CreateEnvironment`

Request (`CreateEnvironmentMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | yes | length 1..100 | The name of the application that is associated with this environment. |
| `EnvironmentName` | string | no | length 4..40 | A unique name for the environment.<br>Constraint: Must be from 4 to 40 characters in length. The name can contain only letters, numbers, and hyphens. It can't start or end with a hyphen. This name must be unique within a region in your account. If the specified name already exists in the region, Elastic Beanstalk returns an `InvalidParameterValue` error.<br>If you don't specify the `CNAMEPrefix` parameter, the environment name becomes part of the CNAME, and therefore part of the visible URL for your application. |
| `GroupName` | string | no | length 1..19 | The name of the group to which the target environment belongs. Specify a group name only if the environment's name is specified in an environment manifest and not with the environment name parameter. See [Environment Manifest (env.yaml)](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/environment-cfg-manifest.html) for details. |
| `Description` | string | no | length 0..200 | Your description for this environment. |
| `CNAMEPrefix` | string | no | length 4..63 | If specified, the environment attempts to use this value as the prefix for the CNAME in your Elastic Beanstalk environment URL. If not specified, the CNAME is generated automatically by appending a random alphanumeric string to the environment name. |
| `Tier` | [EnvironmentTier](shapes-1.md#environmenttier) | no |  | Specifies the tier to use in creating this environment. The environment tier that you choose determines whether Elastic Beanstalk provisions resources on Amazon EC2 instances or on an Amazon EKS cluster, and, for Amazon EC2, whether the environment serves HTTP(S) requests or processes background tasks from a queue. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | Specifies the tags applied to resources in the environment. |
| `VersionLabel` | string | no | length 1..100 | The name of the application version to deploy.<br>Default: If not specified, Elastic Beanstalk attempts to deploy the sample application. |
| `TemplateName` | string | no | length 1..100 | The name of the Elastic Beanstalk configuration template to use with the environment.<br>Note:<br>If you specify `TemplateName`, then don't specify `SolutionStackName`. |
| `SolutionStackName` | string | no |  | The name of an Elastic Beanstalk solution stack (platform version) to use with the environment. If specified, Elastic Beanstalk sets the configuration values to the default values associated with the specified solution stack. For a list of current solution stacks, see [Elastic Beanstalk Supported Platforms](https://docs.aws.amazon.com/elasticbeanstalk/latest/platforms/platforms-supported.html) in the Elastic Beanstalk Platforms guide.<br>Note:<br>If you specify `SolutionStackName`, don't specify `PlatformArn` or `TemplateName`. |
| `PlatformArn` | string | no |  | The Amazon Resource Name (ARN) of the custom platform to use with the environment. For more information, see [Custom Platforms](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/custom-platforms.html) in the Elastic Beanstalk Developer Guide.<br>Note:<br>If you specify `PlatformArn`, don't specify `SolutionStackName`. |
| `OptionSettings` | list<[ConfigurationOptionSetting](shapes-1.md#configurationoptionsetting)> | no |  | If specified, Elastic Beanstalk sets the specified configuration options to the requested value in the configuration set for the new environment. These override the values obtained from the solution stack or the configuration template. |
| `OptionsToRemove` | list<[OptionSpecification](shapes-1.md#optionspecification)> | no |  | A list of custom user-defined configuration options to remove from the configuration set for this new environment. |
| `OperationsRole` | string | no | length 1..256 | Important:<br>The operations role feature of Elastic Beanstalk is in beta release and is subject to change.<br>The Amazon Resource Name (ARN) of an existing IAM role to be used as the environment's operations role. If specified, Elastic Beanstalk uses the operations role for permissions to downstream services during this call and during subsequent calls acting on this environment. To specify an operations role, you must have the `iam:PassRole` permission for the role. |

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

Errors: [`InsufficientPrivilegesException`](shapes-1.md#insufficientprivilegesexception), [`TooManyEnvironmentsException`](shapes-1.md#toomanyenvironmentsexception)

Example from the model (`smithy.api#examples` of `CreateEnvironment`, lines 3014-3041 of the model file, verbatim): To create a new environment for an application

```json
          {
            "title": "To create a new environment for an application",
            "documentation": "The following operation creates a new environment for version v1 of a java application named my-app:",
            "input": {
              "ApplicationName": "my-app",
              "EnvironmentName": "my-env",
              "CNAMEPrefix": "my-app",
              "VersionLabel": "v1",
              "SolutionStackName": "64bit Amazon Linux 2015.03 v2.0.0 running Tomcat 8 Java 8"
            },
            "output": {
              "ApplicationName": "my-app",
              "EnvironmentName": "my-env",
              "VersionLabel": "v1",
              "Status": "Launching",
              "EnvironmentId": "e-izqpassy4h",
              "SolutionStackName": "64bit Amazon Linux 2015.03 v2.0.0 running Tomcat 8 Java 8",
              "CNAME": "my-app.elasticbeanstalk.com",
              "Health": "Grey",
              "Tier": {
                "Type": "Standard",
                "Name": "WebServer",
                "Version": " "
              },
              "DateUpdated": "2015-02-03T23:04:54.479Z",
              "DateCreated": "2015-02-03T23:04:54.479Z"
            }
          }
```

### `CreatePlatformVersion`

- Create a new version of your custom platform.
- HTTP: `POST /` with `Action=CreatePlatformVersion`
- CLI: `aws elasticbeanstalk create-platform-version`
- boto3: `create_platform_version` (client `elasticbeanstalk`)
- IAM actions: `elasticbeanstalk:CreatePlatformVersion`

Request (`CreatePlatformVersionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PlatformName` | string | yes |  | The name of your custom platform. |
| `PlatformVersion` | string | yes |  | The number, such as 1.0.2, for the new platform version. |
| `PlatformDefinitionBundle` | [S3Location](shapes-1.md#s3location) | yes |  | The location of the platform definition archive in Amazon S3. |
| `EnvironmentName` | string | no | length 4..40 | The name of the builder environment. |
| `OptionSettings` | list<[ConfigurationOptionSetting](shapes-1.md#configurationoptionsetting)> | no |  | The configuration option settings to apply to the builder environment. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | Specifies the tags applied to the new platform version.<br>Elastic Beanstalk applies these tags only to the platform version. Environments that you create using the platform version don't inherit the tags. |

Response (`CreatePlatformVersionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PlatformSummary` | [PlatformSummary](shapes-1.md#platformsummary) |  | Detailed information about the new version of the custom platform. |
| `Builder` | [Builder](shapes-1.md#builder) |  | The builder used to create the custom platform. |

Errors: [`ElasticBeanstalkServiceException`](shapes-1.md#elasticbeanstalkserviceexception), [`InsufficientPrivilegesException`](shapes-1.md#insufficientprivilegesexception), [`TooManyPlatformsException`](shapes-1.md#toomanyplatformsexception)

### `CreateStorageLocation`

- Creates a bucket in Amazon S3 to store application versions, logs, and other files used by Elastic Beanstalk environments. The Elastic Beanstalk console and EB CLI call this API the first time you create an environment in a region. If the storage location already exists, `CreateStorageLocation` still returns the bucket name but does not create a new bucket.
- HTTP: `POST /` with `Action=CreateStorageLocation`
- CLI: `aws elasticbeanstalk create-storage-location`
- boto3: `create_storage_location` (client `elasticbeanstalk`)
- IAM actions: `elasticbeanstalk:CreateStorageLocation`

Request: none

Response (`CreateStorageLocationResultMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `S3Bucket` | string | length 0..255 | The name of the Amazon S3 bucket created. |

Errors: [`InsufficientPrivilegesException`](shapes-1.md#insufficientprivilegesexception), [`S3SubscriptionRequiredException`](shapes-1.md#s3subscriptionrequiredexception), [`TooManyBucketsException`](shapes-1.md#toomanybucketsexception)

Example from the model (`smithy.api#examples` of `CreateStorageLocation`, lines 3252-3258 of the model file, verbatim): To create a new environment for an application

```json
          {
            "title": "To create a new environment for an application",
            "documentation": "The following operation creates a new environment for version v1 of a java application named my-app:",
            "output": {
              "S3Bucket": "elasticbeanstalk-us-west-2-0123456789012"
            }
          }
```

### `DeleteApplication`

- Deletes the specified application along with all associated versions and configurations. The application versions will not be deleted from your Amazon S3 bucket.<br>Note:<br>You cannot delete an application that has a running environment.
- HTTP: `POST /` with `Action=DeleteApplication`
- CLI: `aws elasticbeanstalk delete-application`
- boto3: `delete_application` (client `elasticbeanstalk`)
- IAM actions: `elasticbeanstalk:DeleteApplication`

Request (`DeleteApplicationMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | yes | length 1..100 | The name of the application to delete. |
| `TerminateEnvByForce` | boolean | no |  | When set to true, running environments will be terminated before deleting the application. |

Response: none

Errors: [`OperationInProgressException`](shapes-1.md#operationinprogressexception)

Example from the model (`smithy.api#examples` of `DeleteApplication`, lines 3366-3372 of the model file, verbatim): To delete an application

```json
          {
            "title": "To delete an application",
            "documentation": "The following operation deletes an application named my-app:",
            "input": {
              "ApplicationName": "my-app"
            }
          }
```

### `DeleteApplicationVersion`

- Deletes the specified version from the specified application.<br>Note:<br>You cannot delete an application version that is associated with a running environment.
- HTTP: `POST /` with `Action=DeleteApplicationVersion`
- CLI: `aws elasticbeanstalk delete-application-version`
- boto3: `delete_application_version` (client `elasticbeanstalk`)
- IAM actions: `elasticbeanstalk:DeleteApplicationVersion`

Request (`DeleteApplicationVersionMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | yes | length 1..100 | The name of the application to which the version belongs. |
| `VersionLabel` | string | yes | length 1..100 | The label of the version to delete. |
| `DeleteSourceBundle` | boolean | no |  | Set to `true` to delete the source bundle from your storage bucket. Otherwise, the application version is deleted only from Elastic Beanstalk and the source bundle remains in Amazon S3. |

Response: none

Errors: [`InsufficientPrivilegesException`](shapes-1.md#insufficientprivilegesexception), [`OperationInProgressException`](shapes-1.md#operationinprogressexception), [`S3LocationNotInServiceRegionException`](shapes-1.md#s3locationnotinserviceregionexception), [`SourceBundleDeletionException`](shapes-1.md#sourcebundledeletionexception)

Example from the model (`smithy.api#examples` of `DeleteApplicationVersion`, lines 3423-3431 of the model file, verbatim): To delete an application version

```json
          {
            "title": "To delete an application version",
            "documentation": "The following operation deletes an application version named 22a0-stage-150819_182129 for an application named my-app:",
            "input": {
              "ApplicationName": "my-app",
              "VersionLabel": "22a0-stage-150819_182129",
              "DeleteSourceBundle": true
            }
          }
```

### `DeleteConfigurationTemplate`

- Deletes the specified configuration template.<br>Note:<br>When you launch an environment using a configuration template, the environment gets a copy of the template. You can delete or modify the environment's copy of the template without affecting the running environment.
- HTTP: `POST /` with `Action=DeleteConfigurationTemplate`
- CLI: `aws elasticbeanstalk delete-configuration-template`
- boto3: `delete_configuration_template` (client `elasticbeanstalk`)
- IAM actions: `elasticbeanstalk:DeleteConfigurationTemplate`

Request (`DeleteConfigurationTemplateMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | yes | length 1..100 | The name of the application to delete the configuration template from. |
| `TemplateName` | string | yes | length 1..100 | The name of the configuration template to delete. |

Response: none

Errors: [`OperationInProgressException`](shapes-1.md#operationinprogressexception)

Example from the model (`smithy.api#examples` of `DeleteConfigurationTemplate`, lines 3480-3487 of the model file, verbatim): To delete a configuration template

```json
          {
            "title": "To delete a configuration template",
            "documentation": "The following operation deletes a configuration template named my-template for an application named my-app:",
            "input": {
              "ApplicationName": "my-app",
              "TemplateName": "my-template"
            }
          }
```

### `DeleteEnvironmentConfiguration`

- Deletes the draft configuration associated with the running environment.<br>Updating a running environment with any configuration changes creates a draft configuration set. You can get the draft configuration using DescribeConfigurationSettings while the update is in progress or if the update fails. The `DeploymentStatus` for the draft configuration indicates whether the deployment is in process or has failed. The draft configuration remains in existence until it is deleted with this action.
- HTTP: `POST /` with `Action=DeleteEnvironmentConfiguration`
- CLI: `aws elasticbeanstalk delete-environment-configuration`
- boto3: `delete_environment_configuration` (client `elasticbeanstalk`)
- IAM actions: `elasticbeanstalk:DeleteEnvironmentConfiguration`

Request (`DeleteEnvironmentConfigurationMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | yes | length 1..100 | The name of the application the environment is associated with. |
| `EnvironmentName` | string | yes | length 4..40 | The name of the environment to delete the draft configuration from. |

Response: none

Example from the model (`smithy.api#examples` of `DeleteEnvironmentConfiguration`, lines 3525-3532 of the model file, verbatim): To delete a draft configuration

```json
          {
            "title": "To delete a draft configuration",
            "documentation": "The following operation deletes a draft configuration for an environment named my-env:",
            "input": {
              "ApplicationName": "my-app",
              "EnvironmentName": "my-env"
            }
          }
```

### `DeletePlatformVersion`

- Deletes the specified version of a custom platform.
- HTTP: `POST /` with `Action=DeletePlatformVersion`
- CLI: `aws elasticbeanstalk delete-platform-version`
- boto3: `delete_platform_version` (client `elasticbeanstalk`)
- IAM actions: `elasticbeanstalk:DeletePlatformVersion`

Request (`DeletePlatformVersionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PlatformArn` | string | no |  | The ARN of the version of the custom platform. |

Response (`DeletePlatformVersionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PlatformSummary` | [PlatformSummary](shapes-1.md#platformsummary) |  | Detailed information about the version of the custom platform. |

Errors: [`ElasticBeanstalkServiceException`](shapes-1.md#elasticbeanstalkserviceexception), [`InsufficientPrivilegesException`](shapes-1.md#insufficientprivilegesexception), [`OperationInProgressException`](shapes-1.md#operationinprogressexception), [`PlatformVersionStillReferencedException`](shapes-1.md#platformversionstillreferencedexception)

### `DescribeAccountAttributes`

- Returns attributes related to Elastic Beanstalk that are associated with the calling Amazon Web Services account.<br>The result currently has one set of attributes—resource quotas.<br>This action only returns information about resources that the calling principle has IAM permissions to access. For example, consider a case where a user only has permission to access one of three resources. When the user calls the this action, the response will only include the one resource that the user has permission to access instead of all three resources. If the user doesn’t have access to any of the resources an empty result is returned.<br>Note:<br>The [AWSElasticBeanstalkReadOnly](https://docs.aws.amazon.com/aws-managed-policy/latest/reference/AWSElasticBeanstalkReadOnly.html) managed policy allows operators to view information about resources related to Elastic Beanstalk. For more information, see [Managing Elastic Beanstalk user policies](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/AWSHowTo.iam.managed-policies.html) in the Elastic Beanstalk Developer Guide. For detailed instructions to attach a policy to a user or group, see the section [Controlling access with managed policies](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/AWSHowTo.iam.managed-policies.html#iam-userpolicies-managed) in the same topic.
- HTTP: `POST /` with `Action=DescribeAccountAttributes`
- CLI: `aws elasticbeanstalk describe-account-attributes`
- boto3: `describe_account_attributes` (client `elasticbeanstalk`)
- IAM actions: `elasticbeanstalk:DescribeAccountAttributes`

Request: none

Response (`DescribeAccountAttributesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceQuotas` | [ResourceQuotas](shapes-1.md#resourcequotas) |  | The Elastic Beanstalk resource quotas associated with the calling Amazon Web Services account. |

Errors: [`InsufficientPrivilegesException`](shapes-1.md#insufficientprivilegesexception)

### `DescribeApplicationVersions`

- Retrieve a list of application versions.<br>This action only returns information about resources that the calling principle has IAM permissions to access. For example, consider a case where a user only has permission to access one of three resources. When the user calls the this action, the response will only include the one resource that the user has permission to access instead of all three resources. If the user doesn’t have access to any of the resources an empty result is returned.<br>Note:<br>The [AWSElasticBeanstalkReadOnly](https://docs.aws.amazon.com/aws-managed-policy/latest/reference/AWSElasticBeanstalkReadOnly.html) managed policy allows operators to view information about resources related to Elastic Beanstalk. For more information, see [Managing Elastic Beanstalk user policies](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/AWSHowTo.iam.managed-policies.html) in the Elastic Beanstalk Developer Guide. For detailed instructions to attach a policy to a user or group, see the section [Controlling access with managed policies](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/AWSHowTo.iam.managed-policies.html#iam-userpolicies-managed) in the same topic.
- HTTP: `POST /` with `Action=DescribeApplicationVersions`
- CLI: `aws elasticbeanstalk describe-application-versions`
- boto3: `describe_application_versions` (client `elasticbeanstalk`)
- IAM actions: `elasticbeanstalk:DescribeApplicationVersions`

Request (`DescribeApplicationVersionsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | no | length 1..100 | Specify an application name to show only application versions for that application. |
| `VersionLabels` | list<string> | no |  | Specify a version label to show a specific application version. |
| `MaxRecords` | integer | no | range 1..1000 | For a paginated request. Specify a maximum number of application versions to include in each response.<br>If no `MaxRecords` is specified, all available application versions are retrieved in a single response. |
| `NextToken` | string | no |  | For a paginated request. Specify a token from a previous response page to retrieve the next response page. All other parameter values must be identical to the ones specified in the initial request.<br>If no `NextToken` is specified, the first page is retrieved. |

Response (`ApplicationVersionDescriptionsMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ApplicationVersions` | list<[ApplicationVersionDescription](shapes-1.md#applicationversiondescription)> |  | List of `ApplicationVersionDescription` objects sorted in order of creation. |
| `NextToken` | string |  | In a paginated request, the token that you can pass in a subsequent request to get the next response page. |

Example from the model (`smithy.api#examples` of `DescribeApplicationVersions`, lines 3693-3728 of the model file, verbatim): To view information about an application version

```json
          {
            "title": "To view information about an application version",
            "documentation": "The following operation retrieves information about an application version labeled v2:",
            "input": {
              "ApplicationName": "my-app",
              "VersionLabels": [
                "v2"
              ]
            },
            "output": {
              "ApplicationVersions": [
                {
                  "ApplicationName": "my-app",
                  "VersionLabel": "v2",
                  "Description": "update cover page",
                  "DateCreated": "2015-07-23T01:32:26.079Z",
                  "DateUpdated": "2015-07-23T01:32:26.079Z",
                  "SourceBundle": {
                    "S3Bucket": "elasticbeanstalk-us-west-2-015321684451",
                    "S3Key": "my-app/5026-stage-150723_224258.war"
                  }
                },
                {
                  "ApplicationName": "my-app",
                  "VersionLabel": "v1",
                  "Description": "initial version",
                  "DateCreated": "2015-07-23T22:26:10.816Z",
                  "DateUpdated": "2015-07-23T22:26:10.816Z",
                  "SourceBundle": {
                    "S3Bucket": "elasticbeanstalk-us-west-2-015321684451",
                    "S3Key": "my-app/5026-stage-150723_222618.war"
                  }
                }
              ]
            }
          }
```

### `DescribeApplications`

- Returns the descriptions of existing applications.<br>This action only returns information about applications that the calling principle has IAM permissions to access. For example, consider a case where a user only has permission to access two of three applications. When the user calls the DescribeApplications action, the response will only include the two applications that the user has permission to access instead of all three applications. If the user doesn’t have access to any of the applications an empty result is returned.<br>Note:<br>The AWSElasticBeanstalkReadOnly managed policy allows operators to view information about resources related to Elastic Beanstalk environments. For more information, see [Managing Elastic Beanstalk user policies](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/AWSHowTo.iam.managed-policies.html) in the Elastic Beanstalk Developer Guide. For detailed instructions to attach a policy to a user or group, see the section [Controlling access with managed policies](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/AWSHowTo.iam.managed-policies.html#iam-userpolicies-managed) in the same topic.
- HTTP: `POST /` with `Action=DescribeApplications`
- CLI: `aws elasticbeanstalk describe-applications`
- boto3: `describe_applications` (client `elasticbeanstalk`)
- IAM actions: `elasticbeanstalk:DescribeApplications`

Request (`DescribeApplicationsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationNames` | list<string> | no |  | If specified, Elastic Beanstalk restricts the returned descriptions to only include those with the specified names. |

Response (`ApplicationDescriptionsMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Applications` | list<[ApplicationDescription](shapes-1.md#applicationdescription)> |  | This parameter contains a list of ApplicationDescription. |

Example from the model (`smithy.api#examples` of `DescribeApplications`, lines 3776-3812 of the model file, verbatim): To view a list of applications

```json
          {
            "title": "To view a list of applications",
            "documentation": "The following operation retrieves information about applications in the current region:",
            "output": {
              "Applications": [
                {
                  "ApplicationName": "ruby",
                  "ConfigurationTemplates": [],
                  "DateUpdated": "2015-08-13T21:05:44.376Z",
                  "Versions": [
                    "Sample Application"
                  ],
                  "DateCreated": "2015-08-13T21:05:44.376Z"
                },
                {
                  "ApplicationName": "pythonsample",
                  "Description": "Application created from the EB CLI using \"eb init\"",
                  "Versions": [
                    "Sample Application"
                  ],
                  "DateCreated": "2015-08-13T19:05:43.637Z",
                  "ConfigurationTemplates": [],
                  "DateUpdated": "2015-08-13T19:05:43.637Z"
                },
                {
                  "ApplicationName": "nodejs-example",
                  "ConfigurationTemplates": [],
                  "DateUpdated": "2015-08-06T17:50:02.486Z",
                  "Versions": [
                    "add elasticache",
                    "First Release"
                  ],
                  "DateCreated": "2015-08-06T17:50:02.486Z"
                }
              ]
            }
          }
```

### `DescribeConfigurationOptions`

- Describes the configuration options that are used in a particular configuration template or environment, or that a specified solution stack defines. The description includes the values the options, their default values, and an indication of the required action on a running environment if an option value is changed.<br>This action only returns information about resources that the calling principle has IAM permissions to access. For example, consider a case where a user only has permission to access one of three resources. When the user calls the this action, the response will only include the one resource that the user has permission to access instead of all three resources. If the user doesn’t have access to any of the resources an empty result is returned.<br>Note:<br>The [AWSElasticBeanstalkReadOnly](https://docs.aws.amazon.com/aws-managed-policy/latest/reference/AWSElasticBeanstalkReadOnly.html) managed policy allows operators to view information about resources related to Elastic Beanstalk. For more information, see [Managing Elastic Beanstalk user policies](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/AWSHowTo.iam.managed-policies.html) in the Elastic Beanstalk Developer Guide. For detailed instructions to attach a policy to a user or group, see the section [Controlling access with managed policies](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/AWSHowTo.iam.managed-policies.html#iam-userpolicies-managed) in the same topic.
- HTTP: `POST /` with `Action=DescribeConfigurationOptions`
- CLI: `aws elasticbeanstalk describe-configuration-options`
- boto3: `describe_configuration_options` (client `elasticbeanstalk`)
- IAM actions: `elasticbeanstalk:DescribeConfigurationOptions`

Request (`DescribeConfigurationOptionsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | no | length 1..100 | The name of the application associated with the configuration template or environment. Only needed if you want to describe the configuration options associated with either the configuration template or environment. |
| `TemplateName` | string | no | length 1..100 | The name of the configuration template whose configuration options you want to describe. |
| `EnvironmentName` | string | no | length 4..40 | The name of the environment whose configuration options you want to describe. |
| `SolutionStackName` | string | no |  | The name of the solution stack whose configuration options you want to describe. |
| `PlatformArn` | string | no |  | The ARN of the custom platform. |
| `Options` | list<[OptionSpecification](shapes-1.md#optionspecification)> | no |  | If specified, restricts the descriptions to only the specified options. |

Response (`ConfigurationOptionsDescription`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SolutionStackName` | string |  | The name of the solution stack these configuration options belong to. |
| `PlatformArn` | string |  | The ARN of the platform version. |
| `Options` | list<[ConfigurationOptionDescription](shapes-1.md#configurationoptiondescription)> |  | A list of ConfigurationOptionDescription. |

Errors: [`TooManyBucketsException`](shapes-1.md#toomanybucketsexception)

Example from the model (`smithy.api#examples` of `DescribeConfigurationOptions`, lines 3847-3877 of the model file, verbatim): To view configuration options for an environment

```json
          {
            "title": "To view configuration options for an environment",
            "documentation": "The following operation retrieves descriptions of all available configuration options for an environment named my-env:",
            "input": {
              "ApplicationName": "my-app",
              "EnvironmentName": "my-env"
            },
            "output": {
              "Options": [
                {
                  "Name": "Interval",
                  "UserDefined": false,
                  "DefaultValue": "30",
                  "ChangeSeverity": "NoInterruption",
                  "Namespace": "aws:elb:healthcheck",
                  "MaxValue": 300,
                  "MinValue": 5,
                  "ValueType": "Scalar"
                },
                {
                  "Name": "LowerThreshold",
                  "UserDefined": false,
                  "DefaultValue": "2000000",
                  "ChangeSeverity": "NoInterruption",
                  "Namespace": "aws:autoscaling:trigger",
                  "MinValue": 0,
                  "ValueType": "Scalar"
                }
              ]
            }
          }
```

### `DescribeConfigurationSettings`

- Returns a description of the settings for the specified configuration set, that is, either a configuration template or the configuration set associated with a running environment.<br>When describing the settings for the configuration set associated with a running environment, it is possible to receive two sets of setting descriptions. One is the deployed configuration set, and the other is a draft configuration of an environment that is either in the process of deployment or that failed to deploy.<br>This action only returns information about resources that the calling principle has IAM permissions to access. For example, consider a case where a user only has permission to access one of three resources. When the user calls the this action, the response will only include the one resource that the user has permission to access instead of all three resources. If the user doesn’t have access to any of the resources an empty result is returned.<br>Note:<br>The [AWSElasticBeanstalkReadOnly](https://docs.aws.amazon.com/aws-managed-policy/latest/reference/AWSElasticBeanstalkReadOnly.html) managed policy allows operators to view information about resources related to Elastic Beanstalk. For more information, see [Managing Elastic Beanstalk user policies](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/AWSHowTo.iam.managed-policies.html) in the Elastic Beanstalk Developer Guide. For detailed instructions to attach a policy to a user or group, see the section [Controlling access with managed policies](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/AWSHowTo.iam.managed-policies.html#iam-userpolicies-managed) in the same topic.<br>Related Topics<br>- DeleteEnvironmentConfiguration
- HTTP: `POST /` with `Action=DescribeConfigurationSettings`
- CLI: `aws elasticbeanstalk describe-configuration-settings`
- boto3: `describe_configuration_settings` (client `elasticbeanstalk`)
- IAM actions: `elasticbeanstalk:DescribeConfigurationSettings`

Request (`DescribeConfigurationSettingsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | yes | length 1..100 | The application for the environment or configuration template. |
| `TemplateName` | string | no | length 1..100 | The name of the configuration template to describe.<br>Conditional: You must specify either this parameter or an EnvironmentName, but not both. If you specify both, Elastic Beanstalk returns an `InvalidParameterCombination` error. If you do not specify either, Elastic Beanstalk returns a `MissingRequiredParameter` error. |
| `EnvironmentName` | string | no | length 4..40 | The name of the environment to describe.<br>Condition: You must specify either this or a TemplateName, but not both. If you specify both, Elastic Beanstalk returns an `InvalidParameterCombination` error. If you do not specify either, Elastic Beanstalk returns `MissingRequiredParameter` error. |

Response (`ConfigurationSettingsDescriptions`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ConfigurationSettings` | list<[ConfigurationSettingsDescription](shapes-1.md#configurationsettingsdescription)> |  | A list of ConfigurationSettingsDescription. |

Errors: [`TooManyBucketsException`](shapes-1.md#toomanybucketsexception)

Example from the model (`smithy.api#examples` of `DescribeConfigurationSettings`, lines 3942-3988 of the model file, verbatim): To view configurations settings for an environment

```json
          {
            "title": "To view configurations settings for an environment",
            "documentation": "The following operation retrieves configuration settings for an environment named my-env:",
            "input": {
              "ApplicationName": "my-app",
              "EnvironmentName": "my-env"
            },
            "output": {
              "ConfigurationSettings": [
                {
                  "ApplicationName": "my-app",
                  "EnvironmentName": "my-env",
                  "Description": "Environment created from the EB CLI using \"eb create\"",
                  "DeploymentStatus": "deployed",
                  "DateCreated": "2015-08-13T19:16:25Z",
                  "OptionSettings": [
                    {
                      "OptionName": "Availability Zones",
                      "ResourceName": "AWSEBAutoScalingGroup",
                      "Namespace": "aws:autoscaling:asg",
                      "Value": "Any"
                    },
                    {
                      "OptionName": "Cooldown",
                      "ResourceName": "AWSEBAutoScalingGroup",
                      "Namespace": "aws:autoscaling:asg",
                      "Value": "360"
                    },
                    {
                      "OptionName": "ConnectionDrainingTimeout",
                      "ResourceName": "AWSEBLoadBalancer",
                      "Namespace": "aws:elb:policies",
                      "Value": "20"
                    },
                    {
                      "OptionName": "ConnectionSettingIdleTimeout",
                      "ResourceName": "AWSEBLoadBalancer",
                      "Namespace": "aws:elb:policies",
                      "Value": "60"
                    }
                  ],
                  "DateUpdated": "2015-08-13T23:30:07Z",
                  "SolutionStackName": "64bit Amazon Linux 2015.03 v2.0.0 running Tomcat 8 Java 8"
                }
              ]
            }
          }
```

### `DescribeEnvironmentHealth`

- Returns information about the overall health of the specified environment. The DescribeEnvironmentHealth operation is only available with Elastic Beanstalk Enhanced Health.<br>This action only returns information about environments that the calling principle has IAM permissions to access. For example, consider a case where a user only has permission to access one of three environments. When the user calls this action, the response will only include the one environment that the user has permission to access instead of all three environments. If the user doesn’t have access to any of the environments an empty result is returned.<br>Note:<br>The [AWSElasticBeanstalkReadOnly](https://docs.aws.amazon.com/aws-managed-policy/latest/reference/AWSElasticBeanstalkReadOnly.html) managed policy allows operators to view information about resources related to Elastic Beanstalk environments. For more information, see [Managing Elastic Beanstalk user policies](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/AWSHowTo.iam.managed-policies.html) in the Elastic Beanstalk Developer Guide. For detailed instructions to attach a policy to a user or group, see the section [Controlling access with managed policies](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/AWSHowTo.iam.managed-policies.html#iam-userpolicies-managed) in the same topic.
- HTTP: `POST /` with `Action=DescribeEnvironmentHealth`
- CLI: `aws elasticbeanstalk describe-environment-health`
- boto3: `describe_environment_health` (client `elasticbeanstalk`)
- IAM actions: `elasticbeanstalk:DescribeEnvironmentHealth`

Request (`DescribeEnvironmentHealthRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnvironmentName` | string | no | length 4..40 | Specify the environment by name.<br>You must specify either this or an EnvironmentName, or both. |
| `EnvironmentId` | string | no |  | Specify the environment by ID.<br>You must specify either this or an EnvironmentName, or both. |
| `AttributeNames` | list<[EnvironmentHealthAttribute](shapes-1.md#environmenthealthattribute)> | no |  | Specify the response elements to return. To retrieve all attributes, set to `All`. If no attribute names are specified, returns the name of the environment. |

Response (`DescribeEnvironmentHealthResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EnvironmentName` | string | length 4..40 | The environment's name. |
| `HealthStatus` | string |  | The [health status](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/health-enhanced-status.html) of the environment. For example, `Ok`. |
| `Status` | [EnvironmentHealth](shapes-1.md#environmenthealth) |  | The environment's operational status. `Ready`, `Launching`, `Updating`, `Terminating`, or `Terminated`. |
| `Color` | string |  | The [health color](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/health-enhanced-status.html) of the environment. |
| `Causes` | list<string> |  | Descriptions of the data that contributed to the environment's current health status. |
| `ApplicationMetrics` | [ApplicationMetrics](shapes-1.md#applicationmetrics) |  | Application request metrics for the environment. |
| `InstancesHealth` | [InstanceHealthSummary](shapes-1.md#instancehealthsummary) |  | Summary health information for the instances in the environment. |
| `RefreshedAt` | timestamp |  | The date and time that the health information was retrieved. |

Errors: [`ElasticBeanstalkServiceException`](shapes-1.md#elasticbeanstalkserviceexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

Example from the model (`smithy.api#examples` of `DescribeEnvironmentHealth`, lines 4039-4085 of the model file, verbatim): To view environment health

```json
          {
            "title": "To view environment health",
            "documentation": "The following operation retrieves overall health information for an environment named my-env:",
            "input": {
              "EnvironmentName": "my-env",
              "AttributeNames": [
                "All"
              ]
            },
            "output": {
              "EnvironmentName": "my-env",
              "Color": "Green",
              "ApplicationMetrics": {
                "Duration": 10,
                "Latency": {
                  "P99": 0.004,
                  "P75": 0.002,
                  "P90": 0.003,
                  "P95": 0.004,
                  "P85": 0.003,
                  "P10": 0.001,
                  "P999": 0.004,
                  "P50": 0.001
                },
                "RequestCount": 45,
                "StatusCodes": {
                  "Status3xx": 0,
                  "Status2xx": 45,
                  "Status5xx": 0,
                  "Status4xx": 0
                }
              },
              "RefreshedAt": "2015-08-20T21:09:18Z",
              "HealthStatus": "Ok",
              "InstancesHealth": {
                "Info": 0,
                "Ok": 1,
                "Unknown": 0,
                "Severe": 0,
                "Warning": 0,
                "Degraded": 0,
                "NoData": 0,
                "Pending": 0
              },
              "Causes": []
            }
          }
```

### `DescribeEnvironmentManagedActionHistory`

- Lists an environment's completed and failed managed actions.
- HTTP: `POST /` with `Action=DescribeEnvironmentManagedActionHistory`
- CLI: `aws elasticbeanstalk describe-environment-managed-action-history`
- boto3: `describe_environment_managed_action_history` (client `elasticbeanstalk`)
- IAM actions: `elasticbeanstalk:DescribeEnvironmentManagedActionHistory`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ManagedActionHistoryItems`, pageSize `MaxItems`

Request (`DescribeEnvironmentManagedActionHistoryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnvironmentId` | string | no |  | The environment ID of the target environment. |
| `EnvironmentName` | string | no | length 4..40 | The name of the target environment. |
| `NextToken` | string | no |  | The pagination token returned by a previous request. |
| `MaxItems` | integer | no | range 1..100 | The maximum number of items to return for a single request. |

Response (`DescribeEnvironmentManagedActionHistoryResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ManagedActionHistoryItems` | list<[ManagedActionHistoryItem](shapes-1.md#managedactionhistoryitem)> | length 1..100 | A list of completed and failed managed actions. |
| `NextToken` | string |  | A pagination token that you pass to DescribeEnvironmentManagedActionHistory to get the next page of results. |

Errors: [`ElasticBeanstalkServiceException`](shapes-1.md#elasticbeanstalkserviceexception)

### `DescribeEnvironmentManagedActions`

- Lists an environment's upcoming and in-progress managed actions.<br>This action only returns information about environments that the calling principle has IAM permissions to access. For example, consider a case where a user only has permission to access one of three environments. When the user calls this action, the response will only include the one environment that the user has permission to access instead of all three environments. If the user doesn’t have access to any of the environments an empty result is returned.<br>Note:<br>The [AWSElasticBeanstalkReadOnly](https://docs.aws.amazon.com/aws-managed-policy/latest/reference/AWSElasticBeanstalkReadOnly.html) managed policy allows operators to view information about resources related to Elastic Beanstalk environments. For more information, see [Managing Elastic Beanstalk user policies](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/AWSHowTo.iam.managed-policies.html) in the Elastic Beanstalk Developer Guide. For detailed instructions to attach a policy to a user or group, see the section [Controlling access with managed policies](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/AWSHowTo.iam.managed-policies.html#iam-userpolicies-managed) in the same topic.
- HTTP: `POST /` with `Action=DescribeEnvironmentManagedActions`
- CLI: `aws elasticbeanstalk describe-environment-managed-actions`
- boto3: `describe_environment_managed_actions` (client `elasticbeanstalk`)
- IAM actions: `elasticbeanstalk:DescribeEnvironmentManagedActions`

Request (`DescribeEnvironmentManagedActionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnvironmentName` | string | no |  | The name of the target environment. |
| `EnvironmentId` | string | no |  | The environment ID of the target environment. |
| `Status` | [ActionStatus](shapes-1.md#actionstatus) | no |  | To show only actions with a particular status, specify a status. |

Response (`DescribeEnvironmentManagedActionsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ManagedActions` | list<[ManagedAction](shapes-1.md#managedaction)> | length 1..100 | A list of upcoming and in-progress managed actions. |

Errors: [`ElasticBeanstalkServiceException`](shapes-1.md#elasticbeanstalkserviceexception)

### `DescribeEnvironmentResources`

- Returns Amazon Web Services resources for this environment.
- HTTP: `POST /` with `Action=DescribeEnvironmentResources`
- CLI: `aws elasticbeanstalk describe-environment-resources`
- boto3: `describe_environment_resources` (client `elasticbeanstalk`)
- IAM actions: `elasticbeanstalk:DescribeEnvironmentResources`

Request (`DescribeEnvironmentResourcesMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnvironmentId` | string | no |  | The ID of the environment to retrieve Amazon Web Services resource usage data.<br>Condition: You must specify either this or an EnvironmentName, or both. If you do not specify either, Elastic Beanstalk returns `MissingRequiredParameter` error. |
| `EnvironmentName` | string | no | length 4..40 | The name of the environment to retrieve Amazon Web Services resource usage data.<br>Condition: You must specify either this or an EnvironmentId, or both. If you do not specify either, Elastic Beanstalk returns `MissingRequiredParameter` error. |

Response (`EnvironmentResourceDescriptionsMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EnvironmentResources` | [EnvironmentResourceDescription](shapes-1.md#environmentresourcedescription) |  | A list of EnvironmentResourceDescription. |

Errors: [`InsufficientPrivilegesException`](shapes-1.md#insufficientprivilegesexception)

Example from the model (`smithy.api#examples` of `DescribeEnvironmentResources`, lines 4325-4358 of the model file, verbatim): To view information about the AWS resources in your environment

```json
          {
            "title": "To view information about the AWS resources in your environment",
            "documentation": "The following operation retrieves information about resources in an environment named my-env:",
            "input": {
              "EnvironmentName": "my-env"
            },
            "output": {
              "EnvironmentResources": {
                "EnvironmentName": "my-env",
                "AutoScalingGroups": [
                  {
                    "Name": "awseb-e-qu3fyyjyjs-stack-AWSEBAutoScalingGroup-QSB2ZO88SXZT"
                  }
                ],
                "Triggers": [],
                "LoadBalancers": [
                  {
                    "Name": "awseb-e-q-AWSEBLoa-1EEPZ0K98BIF0"
                  }
                ],
                "Queues": [],
                "Instances": [
                  {
                    "Id": "i-0c91c786"
                  }
                ],
                "LaunchConfigurations": [
                  {
                    "Name": "awseb-e-qu3fyyjyjs-stack-AWSEBAutoScalingLaunchConfiguration-1UUVQIBC96TQ2"
                  }
                ]
              }
            }
          }
```

### `DescribeEnvironments`

- Returns descriptions for existing environments.<br>This action only returns information about environments that the calling principle has IAM permissions to access. For example, consider a case where a user only has permission to access one of three environments. When the user calls the DescribeEnvironments action, the response will only include the one environment that the user has permission to access instead of all three environments. If the user doesn’t have access to any of the environments an empty result is returned.<br>Note:<br>The [AWSElasticBeanstalkReadOnly](https://docs.aws.amazon.com/aws-managed-policy/latest/reference/AWSElasticBeanstalkReadOnly.html) managed policy allows operators to view information about resources related to Elastic Beanstalk environments. For more information, see [Managing Elastic Beanstalk user policies](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/AWSHowTo.iam.managed-policies.html) in the Elastic Beanstalk Developer Guide. For detailed instructions to attach a policy to a user or group, see the section [Controlling access with managed policies](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/AWSHowTo.iam.managed-policies.html#iam-userpolicies-managed) in the same topic.
- HTTP: `POST /` with `Action=DescribeEnvironments`
- CLI: `aws elasticbeanstalk describe-environments`
- boto3: `describe_environments` (client `elasticbeanstalk`)
- IAM actions: `elasticbeanstalk:DescribeEnvironments`

Request (`DescribeEnvironmentsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | no | length 1..100 | If specified, Elastic Beanstalk restricts the returned descriptions to include only those that are associated with this application. |
| `VersionLabel` | string | no | length 1..100 | If specified, Elastic Beanstalk restricts the returned descriptions to include only those that are associated with this application version. |
| `EnvironmentIds` | list<string> | no |  | If specified, Elastic Beanstalk restricts the returned descriptions to include only those that have the specified IDs. |
| `EnvironmentNames` | list<string> | no |  | If specified, Elastic Beanstalk restricts the returned descriptions to include only those that have the specified names. |
| `IncludeDeleted` | boolean | no |  | Indicates whether to include deleted environments:<br>`true`: Environments that have been deleted after `IncludedDeletedBackTo` are displayed.<br>`false`: Do not include deleted environments. |
| `IncludedDeletedBackTo` | timestamp | no |  | If specified when `IncludeDeleted` is set to `true`, then environments deleted after this date are displayed. |
| `MaxRecords` | integer | no | range 1..1000 | For a paginated request. Specify a maximum number of environments to include in each response.<br>If no `MaxRecords` is specified, all available environments are retrieved in a single response. |
| `NextToken` | string | no |  | For a paginated request. Specify a token from a previous response page to retrieve the next response page. All other parameter values must be identical to the ones specified in the initial request.<br>If no `NextToken` is specified, the first page is retrieved. |

Response (`EnvironmentDescriptionsMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Environments` | list<[EnvironmentDescription](shapes-1.md#environmentdescription)> |  | Returns an EnvironmentDescription list. |
| `NextToken` | string |  | In a paginated request, the token that you can pass in a subsequent request to get the next response page. |

Example from the model (`smithy.api#examples` of `DescribeEnvironments`, lines 4394-4425 of the model file, verbatim): To view information about an environment

```json
          {
            "title": "To view information about an environment",
            "documentation": "The following operation retrieves information about an environment named my-env:",
            "input": {
              "EnvironmentNames": [
                "my-env"
              ]
            },
            "output": {
              "Environments": [
                {
                  "ApplicationName": "my-app",
                  "EnvironmentName": "my-env",
                  "VersionLabel": "7f58-stage-150812_025409",
                  "Status": "Ready",
                  "EnvironmentId": "e-rpqsewtp2j",
                  "EndpointURL": "awseb-e-w-AWSEBLoa-1483140XB0Q4L-109QXY8121.us-west-2.elb.amazonaws.com",
                  "SolutionStackName": "64bit Amazon Linux 2015.03 v2.0.0 running Tomcat 8 Java 8",
                  "CNAME": "my-env.elasticbeanstalk.com",
                  "Health": "Green",
                  "AbortableOperationInProgress": false,
                  "Tier": {
                    "Version": " ",
                    "Type": "Standard",
                    "Name": "WebServer"
                  },
                  "DateUpdated": "2015-08-12T18:16:55.019Z",
                  "DateCreated": "2015-08-07T20:48:49.599Z"
                }
              ]
            }
          }
```

### `DescribeEvents`

- Returns list of event descriptions matching criteria up to the last 6 weeks.<br>This action returns the most recent 1,000 events from the specified `NextToken`.<br>This action only returns information about resources that the calling principle has IAM permissions to access. For example, consider a case where a user only has permission to access one of three resources. When the user calls the this action, the response will only include the one resource that the user has permission to access instead of all three resources. If the user doesn’t have access to any of the resources an empty result is returned.<br>Note:<br>The [AWSElasticBeanstalkReadOnly](https://docs.aws.amazon.com/aws-managed-policy/latest/reference/AWSElasticBeanstalkReadOnly.html) managed policy allows operators to view information about resources related to Elastic Beanstalk. For more information, see [Managing Elastic Beanstalk user policies](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/AWSHowTo.iam.managed-policies.html) in the Elastic Beanstalk Developer Guide. For detailed instructions to attach a policy to a user or group, see the section [Controlling access with managed policies](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/AWSHowTo.iam.managed-policies.html#iam-userpolicies-managed) in the same topic.
- HTTP: `POST /` with `Action=DescribeEvents`
- CLI: `aws elasticbeanstalk describe-events`
- boto3: `describe_events` (client `elasticbeanstalk`)
- IAM actions: `elasticbeanstalk:DescribeEvents`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Events`, pageSize `MaxRecords`

Request (`DescribeEventsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationName` | string | no | length 1..100 | If specified, Elastic Beanstalk restricts the returned descriptions to include only those associated with this application. |
| `VersionLabel` | string | no | length 1..100 | If specified, Elastic Beanstalk restricts the returned descriptions to those associated with this application version. |
| `TemplateName` | string | no | length 1..100 | If specified, Elastic Beanstalk restricts the returned descriptions to those that are associated with this environment configuration. |
| `EnvironmentId` | string | no |  | If specified, Elastic Beanstalk restricts the returned descriptions to those associated with this environment. |
| `EnvironmentName` | string | no | length 4..40 | If specified, Elastic Beanstalk restricts the returned descriptions to those associated with this environment. |
| `PlatformArn` | string | no |  | The ARN of a custom platform version. If specified, Elastic Beanstalk restricts the returned descriptions to those associated with this custom platform version. |
| `RequestId` | string | no |  | If specified, Elastic Beanstalk restricts the described events to include only those associated with this request ID. |
| `Severity` | [EventSeverity](shapes-1.md#eventseverity) | no |  | If specified, limits the events returned from this call to include only those with the specified severity or higher. |
| `StartTime` | timestamp | no |  | If specified, Elastic Beanstalk restricts the returned descriptions to those that occur on or after this time. |
| `EndTime` | timestamp | no |  | If specified, Elastic Beanstalk restricts the returned descriptions to those that occur up to, but not including, the `EndTime`. |
| `MaxRecords` | integer | no | range 1..1000 | Specifies the maximum number of events that can be returned, beginning with the most recent event. |
| `NextToken` | string | no |  | Pagination token. If specified, the events return the next batch of results. |

Response (`EventDescriptionsMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Events` | list<[EventDescription](shapes-1.md#eventdescription)> |  | A list of EventDescription. |
| `NextToken` | string |  | If returned, this indicates that there are more results to obtain. Use this token in the next DescribeEvents call to get the next batch of events. |

Example from the model (`smithy.api#examples` of `DescribeEvents`, lines 4574-4615 of the model file, verbatim): To view events for an environment

```json
          {
            "title": "To view events for an environment",
            "documentation": "The following operation retrieves events for an environment named my-env:",
            "input": {
              "EnvironmentName": "my-env"
            },
            "output": {
              "Events": [
                {
                  "ApplicationName": "my-app",
                  "EnvironmentName": "my-env",
                  "Message": "Environment health has transitioned from Info to Ok.",
                  "EventDate": "2015-08-20T07:06:53.535Z",
                  "Severity": "INFO"
                },
                {
                  "ApplicationName": "my-app",
                  "EnvironmentName": "my-env",
                  "Severity": "INFO",
                  "RequestId": "b7f3960b-4709-11e5-ba1e-07e16200da41",
                  "Message": "Environment update completed successfully.",
                  "EventDate": "2015-08-20T07:06:02.049Z"
                },
                {
                  "ApplicationName": "my-app",
                  "EnvironmentName": "my-env",
                  "Severity": "INFO",
                  "RequestId": "ca8dfbf6-41ef-11e5-988b-651aa638f46b",
                  "Message": "Using elasticbeanstalk-us-west-2-012445113685 as Amazon S3 storage bucket for environment data.",
                  "EventDate": "2015-08-13T19:16:27.561Z"
                },
                {
                  "ApplicationName": "my-app",
                  "EnvironmentName": "my-env",
                  "Severity": "INFO",
                  "RequestId": "cdfba8f6-41ef-11e5-988b-65638f41aa6b",
                  "Message": "createEnvironment is starting.",
                  "EventDate": "2015-08-13T19:16:26.581Z"
                }
              ]
            }
          }
```

### `DescribeInstancesHealth`

- Retrieves detailed information about the health of instances in your Elastic Beanstalk environments. This operation requires [enhanced health reporting](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/health-enhanced.html).<br>This action only returns information about environments that the calling principle has IAM permissions to access. For example, consider a case where a user only has permission to access one of three environments. When the user calls this action, the response will only include the one environment that the user has permission to access instead of all three environments. If the user doesn’t have access to any of the environments an empty result is returned.<br>Note:<br>The [AWSElasticBeanstalkReadOnly](https://docs.aws.amazon.com/aws-managed-policy/latest/reference/AWSElasticBeanstalkReadOnly.html) managed policy allows operators to view information about resources related to Elastic Beanstalk environments. For more information, see [Managing Elastic Beanstalk user policies](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/AWSHowTo.iam.managed-policies.html) in the Elastic Beanstalk Developer Guide. For detailed instructions to attach a policy to a user or group, see the section [Controlling access with managed policies](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/AWSHowTo.iam.managed-policies.html#iam-userpolicies-managed) in the same topic.
- HTTP: `POST /` with `Action=DescribeInstancesHealth`
- CLI: `aws elasticbeanstalk describe-instances-health`
- boto3: `describe_instances_health` (client `elasticbeanstalk`)
- IAM actions: `elasticbeanstalk:DescribeInstancesHealth`

Request (`DescribeInstancesHealthRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnvironmentName` | string | no | length 4..40 | Specify the Elastic Beanstalk environment by name. |
| `EnvironmentId` | string | no |  | Specify the Elastic Beanstalk environment by ID. |
| `AttributeNames` | list<[InstancesHealthAttribute](shapes-1.md#instanceshealthattribute)> | no |  | Specifies the response elements you wish to receive. To retrieve all attributes, set to `All`. If no attribute names are specified, returns a list of instances. |
| `NextToken` | string | no | length 1..100 | Specify the pagination token returned by a previous call. |

Response (`DescribeInstancesHealthResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InstanceHealthList` | list<[SingleInstanceHealth](shapes-1.md#singleinstancehealth)> |  | Detailed health information about each instance.<br>The output differs slightly between Linux and Windows environments. There is a difference in the members that are supported under the `<CPUUtilization>` type. |
| `RefreshedAt` | timestamp |  | The date and time that the health information was retrieved. |
| `NextToken` | string | length 1..100 | Pagination token for the next page of results, if available. |

Errors: [`ElasticBeanstalkServiceException`](shapes-1.md#elasticbeanstalkserviceexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

Example from the model (`smithy.api#examples` of `DescribeInstancesHealth`, lines 4725-4782 of the model file, verbatim): To view environment health

```json
          {
            "title": "To view environment health",
            "documentation": "The following operation retrieves health information for instances in an environment named my-env:",
            "input": {
              "EnvironmentName": "my-env",
              "AttributeNames": [
                "All"
              ]
            },
            "output": {
              "InstanceHealthList": [
                {
                  "InstanceId": "i-08691cc7",
                  "ApplicationMetrics": {
                    "Duration": 10,
                    "Latency": {
                      "P99": 0.006,
                      "P75": 0.002,
                      "P90": 0.004,
                      "P95": 0.005,
                      "P85": 0.003,
                      "P10": 0,
                      "P999": 0.006,
                      "P50": 0.001
                    },
                    "RequestCount": 48,
                    "StatusCodes": {
                      "Status3xx": 0,
                      "Status2xx": 47,
                      "Status5xx": 0,
                      "Status4xx": 1
                    }
                  },
                  "System": {
                    "LoadAverage": [
                      0,
                      0.02,
                      0.05
                    ],
                    "CPUUtilization": {
                      "SoftIRQ": 0.1,
                      "IOWait": 0.2,
                      "System": 0.3,
                      "Idle": 97.8,
                      "User": 1.5,
                      "IRQ": 0,
                      "Nice": 0.1
                    }
                  },
                  "Color": "Green",
                  "HealthStatus": "Ok",
                  "LaunchedAt": "2015-08-13T19:17:09Z",
                  "Causes": []
                }
              ],
              "RefreshedAt": "2015-08-20T21:09:08Z"
            }
          }
```

### `DescribePlatformVersion`

- Describes a platform version. Provides full details. Compare to ListPlatformVersions, which provides summary information about a list of platform versions.<br>For definitions of platform version and other platform-related terms, see [Elastic Beanstalk Platforms Glossary](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/platforms-glossary.html).<br>This action only returns information about resources that the calling principle has IAM permissions to access. For example, consider a case where a user only has permission to access one of three resources. When the user calls the this action, the response will only include the one resource that the user has permission to access instead of all three resources. If the user doesn’t have access to any of the resources an empty result is returned.<br>Note:<br>The [AWSElasticBeanstalkReadOnly](https://docs.aws.amazon.com/aws-managed-policy/latest/reference/AWSElasticBeanstalkReadOnly.html) managed policy allows operators to view information about resources related to Elastic Beanstalk. For more information, see [Managing Elastic Beanstalk user policies](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/AWSHowTo.iam.managed-policies.html) in the Elastic Beanstalk Developer Guide. For detailed instructions to attach a policy to a user or group, see the section [Controlling access with managed policies](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/AWSHowTo.iam.managed-policies.html#iam-userpolicies-managed) in the same topic.
- HTTP: `POST /` with `Action=DescribePlatformVersion`
- CLI: `aws elasticbeanstalk describe-platform-version`
- boto3: `describe_platform_version` (client `elasticbeanstalk`)
- IAM actions: `elasticbeanstalk:DescribePlatformVersion`

Request (`DescribePlatformVersionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PlatformArn` | string | no |  | The ARN of the platform version. |

Response (`DescribePlatformVersionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PlatformDescription` | [PlatformDescription](shapes-1.md#platformdescription) |  | Detailed information about the platform version. |

Errors: [`ElasticBeanstalkServiceException`](shapes-1.md#elasticbeanstalkserviceexception), [`InsufficientPrivilegesException`](shapes-1.md#insufficientprivilegesexception)

### `DisassociateEnvironmentOperationsRole`

- Important:<br>The operations role feature of Elastic Beanstalk is in beta release and is subject to change.<br>Disassociate the operations role from an environment. After this call is made, Elastic Beanstalk uses the caller's permissions for permissions to downstream services during subsequent calls acting on this environment.
- HTTP: `POST /` with `Action=DisassociateEnvironmentOperationsRole`
- CLI: `aws elasticbeanstalk disassociate-environment-operations-role`
- boto3: `disassociate_environment_operations_role` (client `elasticbeanstalk`)
- IAM actions: `elasticbeanstalk:DisassociateEnvironmentOperationsRole`

Request (`DisassociateEnvironmentOperationsRoleMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnvironmentName` | string | yes | length 4..40 | The name of the environment from which to disassociate the operations role. |

Response: none

Errors: [`InsufficientPrivilegesException`](shapes-1.md#insufficientprivilegesexception)

### `ListAvailableSolutionStacks`

- Returns a list of the available solution stack names, with the public version first and then in reverse chronological order.<br>This action only returns information about resources that the calling principle has IAM permissions to access. For example, consider a case where a user only has permission to access one of three resources. When the user calls the this action, the response will only include the one resource that the user has permission to access instead of all three resources. If the user doesn’t have access to any of the resources an empty result is returned.<br>Note:<br>The [AWSElasticBeanstalkReadOnly](https://docs.aws.amazon.com/aws-managed-policy/latest/reference/AWSElasticBeanstalkReadOnly.html) managed policy allows operators to view information about resources related to Elastic Beanstalk. For more information, see [Managing Elastic Beanstalk user policies](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/AWSHowTo.iam.managed-policies.html) in the Elastic Beanstalk Developer Guide. For detailed instructions to attach a policy to a user or group, see the section [Controlling access with managed policies](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/AWSHowTo.iam.managed-policies.html#iam-userpolicies-managed) in the same topic.
- HTTP: `POST /` with `Action=ListAvailableSolutionStacks`
- CLI: `aws elasticbeanstalk list-available-solution-stacks`
- boto3: `list_available_solution_stacks` (client `elasticbeanstalk`)
- IAM actions: `elasticbeanstalk:ListAvailableSolutionStacks`

Request: none

Response (`ListAvailableSolutionStacksResultMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SolutionStacks` | list<string> |  | A list of available solution stacks. |
| `SolutionStackDetails` | list<[SolutionStackDescription](shapes-1.md#solutionstackdescription)> |  | A list of available solution stacks and their SolutionStackDescription. |

Example from the model (`smithy.api#examples` of `ListAvailableSolutionStacks`, lines 6189-6232 of the model file, verbatim): To view solution stacks

```json
          {
            "title": "To view solution stacks",
            "documentation": "The following operation lists solution stacks for all currently available platform configurations and any that you have used in the past:",
            "output": {
              "SolutionStacks": [
                "64bit Amazon Linux 2015.03 v2.0.0 running Node.js",
                "64bit Amazon Linux 2015.03 v2.0.0 running PHP 5.6",
                "64bit Amazon Linux 2015.03 v2.0.0 running PHP 5.5",
                "64bit Amazon Linux 2015.03 v2.0.0 running PHP 5.4",
                "64bit Amazon Linux 2015.03 v2.0.0 running Python 3.4",
                "64bit Amazon Linux 2015.03 v2.0.0 running Python 2.7",
                "64bit Amazon Linux 2015.03 v2.0.0 running Python",
                "64bit Amazon Linux 2015.03 v2.0.0 running Ruby 2.2 (Puma)",
                "64bit Amazon Linux 2015.03 v2.0.0 running Ruby 2.2 (Passenger Standalone)",
                "64bit Amazon Linux 2015.03 v2.0.0 running Ruby 2.1 (Puma)",
                "64bit Amazon Linux 2015.03 v2.0.0 running Ruby 2.1 (Passenger Standalone)",
                "64bit Amazon Linux 2015.03 v2.0.0 running Ruby 2.0 (Puma)",
                "64bit Amazon Linux 2015.03 v2.0.0 running Ruby 2.0 (Passenger Standalone)",
                "64bit Amazon Linux 2015.03 v2.0.0 running Ruby 1.9.3",
                "64bit Amazon Linux 2015.03 v2.0.0 running Tomcat 8 Java 8",
                "64bit Amazon Linux 2015.03 v2.0.0 running Tomcat 7 Java 7",
                "64bit Amazon Linux 2015.03 v2.0.0 running Tomcat 7 Java 6",
                "64bit Windows Server Core 2012 R2 running IIS 8.5",
                "64bit Windows Server 2012 R2 running IIS 8.5",
                "64bit Windows Server 2012 running IIS 8",
                "64bit Windows Server 2008 R2 running IIS 7.5",
                "64bit Amazon Linux 2015.03 v2.0.0 running Docker 1.6.2",
                "64bit Amazon Linux 2015.03 v2.0.0 running Multi-container Docker 1.6.2 (Generic)",
                "64bit Debian jessie v2.0.0 running GlassFish 4.1 Java 8 (Preconfigured - Docker)",
                "64bit Debian jessie v2.0.0 running GlassFish 4.0 Java 7 (Preconfigured - Docker)",
                "64bit Debian jessie v2.0.0 running Go 1.4 (Preconfigured - Docker)",
                "64bit Debian jessie v2.0.0 running Go 1.3 (Preconfigured - Docker)",
                "64bit Debian jessie v2.0.0 running Python 3.4 (Preconfigured - Docker)"
              ],
              "SolutionStackDetails": [
                {
                  "PermittedFileTypes": [
                    "zip"
                  ],
                  "SolutionStackName": "64bit Amazon Linux 2015.03 v2.0.0 running Node.js"
                }
              ]
            }
          }
```

### `ListPlatformBranches`

- Lists the platform branches available for your account in an Amazon Web Services Region. Provides summary information about each platform branch.<br>For definitions of platform branch and other platform-related terms, see [Elastic Beanstalk Platforms Glossary](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/platforms-glossary.html).<br>This action only returns information about resources that the calling principle has IAM permissions to access. For example, consider a case where a user only has permission to access one of three resources. When the user calls the this action, the response will only include the one resource that the user has permission to access instead of all three resources. If the user doesn’t have access to any of the resources an empty result is returned.<br>Note:<br>The [AWSElasticBeanstalkReadOnly](https://docs.aws.amazon.com/aws-managed-policy/latest/reference/AWSElasticBeanstalkReadOnly.html) managed policy allows operators to view information about resources related to Elastic Beanstalk. For more information, see [Managing Elastic Beanstalk user policies](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/AWSHowTo.iam.managed-policies.html) in the Elastic Beanstalk Developer Guide. For detailed instructions to attach a policy to a user or group, see the section [Controlling access with managed policies](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/AWSHowTo.iam.managed-policies.html#iam-userpolicies-managed) in the same topic.
- HTTP: `POST /` with `Action=ListPlatformBranches`
- CLI: `aws elasticbeanstalk list-platform-branches`
- boto3: `list_platform_branches` (client `elasticbeanstalk`)
- IAM actions: `elasticbeanstalk:ListPlatformBranches`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxRecords`

Request (`ListPlatformBranchesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | list<[SearchFilter](shapes-1.md#searchfilter)> | no |  | Criteria for restricting the resulting list of platform branches. The filter is evaluated as a logical conjunction (AND) of the separate `SearchFilter` terms.<br>The following list shows valid attribute values for each of the `SearchFilter` terms. Most operators take a single value. The `in` and `not_in` operators can take multiple values.<br>- `Attribute = BranchName`:<br>- `Operator`: `=` \| `!=` \| `begins_with` \| `ends_with` \| `contains` \| `in` \| `not_in`<br>- `Attribute = LifecycleState`:<br>- `Operator`: `=` \| `!=` \| `in` \| `not_in`<br>- `Values`: `beta` \| `supported` \| `deprecated` \| `retired`<br>- `Attribute = PlatformName`:<br>- `Operator`: `=` \| `!=` \| `begins_with` \| `ends_with` \| `contains` \| `in` \| `not_in`<br>- `Attribute = TierType`:<br>- `Operator`: `=` \| `!=`<br>- `Values`: `WebServer/Standard` \| `Worker/SQS/HTTP`<br>Array size: limited to 10 `SearchFilter` objects.<br>Within each `SearchFilter` item, the `Values` array is limited to 10 items. |
| `MaxRecords` | integer | no | range 1.. | The maximum number of platform branch values returned in one call. |
| `NextToken` | string | no |  | For a paginated request. Specify a token from a previous response page to retrieve the next response page. All other parameter values must be identical to the ones specified in the initial request.<br>If no `NextToken` is specified, the first page is retrieved. |

Response (`ListPlatformBranchesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PlatformBranchSummaryList` | list<[PlatformBranchSummary](shapes-1.md#platformbranchsummary)> |  | Summary information about the platform branches. |
| `NextToken` | string |  | In a paginated request, if this value isn't `null`, it's the token that you can pass in a subsequent request to get the next response page. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/elastic-beanstalk/service/2010-12-01/elastic-beanstalk-2010-12-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Mentions deprecation: input members of the operation `ListPlatformBranches`: the model description of `Filters` says "Values: beta | supported | deprecated | retired" (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_elasticbeanstalk.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `AbortEnvironmentUpdate`: `elasticbeanstalk:AbortEnvironmentUpdate` (linked to https://docs.aws.amazon.com/elasticbeanstalk/latest/api/API_AbortEnvironmentUpdate.html) | `ApplyEnvironmentManagedAction`: `elasticbeanstalk:ApplyEnvironmentManagedAction` (linked to https://docs.aws.amazon.com/elasticbeanstalk/latest/api/API_ApplyEnvironmentManagedAction.html) | `AssociateEnvironmentOperationsRole`: `elasticbeanstalk:AssociateEnvironmentOperationsRole` (linked to https://docs.aws.amazon.com/elasticbeanstalk/latest/api/API_AssociateEnvironmentOperationsRole.html) | `CheckDNSAvailability`: `elasticbeanstalk:CheckDNSAvailability` (linked to https://docs.aws.amazon.com/elasticbeanstalk/latest/api/API_CheckDNSAvailability.html) | `ComposeEnvironments`: `elasticbeanstalk:ComposeEnvironments` (linked to https://docs.aws.amazon.com/elasticbeanstalk/latest/api/API_ComposeEnvironments.html) | `CreateApplication`: `elasticbeanstalk:CreateApplication` (linked to https://docs.aws.amazon.com/elasticbeanstalk/latest/api/API_CreateApplication.html) | `CreateApplicationVersion`: `elasticbeanstalk:CreateApplicationVersion` (linked to https://docs.aws.amazon.com/elasticbeanstalk/latest/api/API_CreateApplicationVersion.html) | `CreateConfigurationTemplate`: `elasticbeanstalk:CreateConfigurationTemplate` (linked to https://docs.aws.amazon.com/elasticbeanstalk/latest/api/API_CreateConfigurationTemplate.html) | `CreateEnvironment`: `elasticbeanstalk:CreateEnvironment` (linked to https://docs.aws.amazon.com/elasticbeanstalk/latest/api/API_CreateEnvironment.html) | `CreatePlatformVersion`: `elasticbeanstalk:CreatePlatformVersion` (linked to https://docs.aws.amazon.com/elasticbeanstalk/latest/api/API_CreatePlatformVersion.html) | `CreateStorageLocation`: `elasticbeanstalk:CreateStorageLocation` (linked to https://docs.aws.amazon.com/elasticbeanstalk/latest/api/API_CreateStorageLocation.html) | `DeleteApplication`: `elasticbeanstalk:DeleteApplication` (linked to https://docs.aws.amazon.com/elasticbeanstalk/latest/api/API_DeleteApplication.html) | `DeleteApplicationVersion`: `elasticbeanstalk:DeleteApplicationVersion` (linked to https://docs.aws.amazon.com/elasticbeanstalk/latest/api/API_DeleteApplicationVersion.html) | `DeleteConfigurationTemplate`: `elasticbeanstalk:DeleteConfigurationTemplate` (linked to https://docs.aws.amazon.com/elasticbeanstalk/latest/api/API_DeleteConfigurationTemplate.html) | `DeleteEnvironmentConfiguration`: `elasticbeanstalk:DeleteEnvironmentConfiguration` (linked to https://docs.aws.amazon.com/elasticbeanstalk/latest/api/API_DeleteEnvironmentConfiguration.html) | `DeletePlatformVersion`: `elasticbeanstalk:DeletePlatformVersion` (linked to https://docs.aws.amazon.com/elasticbeanstalk/latest/api/API_DeletePlatformVersion.html) | `DescribeAccountAttributes`: `elasticbeanstalk:DescribeAccountAttributes` (linked to https://docs.aws.amazon.com/elasticbeanstalk/latest/api/API_DescribeAccountAttributes.html) | `DescribeApplicationVersions`: `elasticbeanstalk:DescribeApplicationVersions` (linked to https://docs.aws.amazon.com/elasticbeanstalk/latest/api/API_DescribeApplicationVersions.html) | `DescribeApplications`: `elasticbeanstalk:DescribeApplications` (linked to https://docs.aws.amazon.com/elasticbeanstalk/latest/api/API_DescribeApplications.html) | `DescribeConfigurationOptions`: `elasticbeanstalk:DescribeConfigurationOptions` (linked to https://docs.aws.amazon.com/elasticbeanstalk/latest/api/API_DescribeConfigurationOptions.html) | `DescribeConfigurationSettings`: `elasticbeanstalk:DescribeConfigurationSettings` (linked to https://docs.aws.amazon.com/elasticbeanstalk/latest/api/API_DescribeConfigurationSettings.html) | `DescribeEnvironmentHealth`: `elasticbeanstalk:DescribeEnvironmentHealth` (linked to https://docs.aws.amazon.com/elasticbeanstalk/latest/api/API_DescribeEnvironmentHealth.html) | `DescribeEnvironmentManagedActionHistory`: `elasticbeanstalk:DescribeEnvironmentManagedActionHistory` (linked to https://docs.aws.amazon.com/elasticbeanstalk/latest/api/API_DescribeEnvironmentManagedActionHistory.html) | `DescribeEnvironmentManagedActions`: `elasticbeanstalk:DescribeEnvironmentManagedActions` (linked to https://docs.aws.amazon.com/elasticbeanstalk/latest/api/API_DescribeEnvironmentManagedActions.html) | `DescribeEnvironmentResources`: `elasticbeanstalk:DescribeEnvironmentResources` (linked to https://docs.aws.amazon.com/elasticbeanstalk/latest/api/API_DescribeEnvironmentResources.html) | `DescribeEvents`: `elasticbeanstalk:DescribeEvents` (linked to https://docs.aws.amazon.com/elasticbeanstalk/latest/api/API_DescribeEvents.html) | `DescribeInstancesHealth`: `elasticbeanstalk:DescribeInstancesHealth` (linked to https://docs.aws.amazon.com/elasticbeanstalk/latest/api/API_DescribeInstancesHealth.html) | `DescribePlatformVersion`: `elasticbeanstalk:DescribePlatformVersion` (linked to https://docs.aws.amazon.com/elasticbeanstalk/latest/api/API_DescribePlatformVersion.html) | `DisassociateEnvironmentOperationsRole`: `elasticbeanstalk:DisassociateEnvironmentOperationsRole` (linked to https://docs.aws.amazon.com/elasticbeanstalk/latest/api/API_DisassociateEnvironmentOperationsRole.html) | `ListAvailableSolutionStacks`: `elasticbeanstalk:ListAvailableSolutionStacks` (linked to https://docs.aws.amazon.com/elasticbeanstalk/latest/api/API_ListAvailableSolutionStacks.html) | `ListPlatformBranches`: `elasticbeanstalk:ListPlatformBranches` (linked to https://docs.aws.amazon.com/elasticbeanstalk/latest/api/API_ListPlatformBranches.html).
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/elasticbeanstalk/2010-12-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/elasticbeanstalk/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
