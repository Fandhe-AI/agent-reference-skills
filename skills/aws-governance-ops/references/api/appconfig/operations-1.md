---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/appconfig/service/2019-10-09/appconfig-2019-10-09.json
---

# Amazon AppConfig operations (appconfig) (part 1/2)

## Signature / Usage

Operations of `appconfig` (sdkId `AppConfig`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `CreateApplication`

- Creates an application. In AppConfig, an application is simply an organizational construct like a folder. This organizational construct has a relationship with some unit of executable code. For example, you could create an application called MyMobileApp to organize and manage configuration data for a mobile application installed by your users.
- HTTP: `POST /applications` (success 201)
- CLI: `aws appconfig create-application`
- boto3: `create_application` (client `appconfig`)
- IAM actions: `appconfig:CreateApplication`, `appconfig:TagResource`

Request (`CreateApplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | body | yes | length 1..64 | A name for the application. |
| `Description` | string | body | no | length 0..1024 | A description of the application. |
| `Tags` | map<string, string> | body | no | length 0..50 | Metadata to assign to the application. Tags help organize and categorize your AppConfig resources. Each tag consists of a key and an optional value, both of which you define. |

Response (`Application`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | body | pattern `^[a-z0-9]{4,7}$` | The application ID. |
| `Name` | string | body | length 1..64 | The application name. |
| `Description` | string | body | length 0..1024 | The description of the application. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception)

Example from the model (`smithy.api#examples` of `CreateApplication`, lines 2006-2018 of the model file, verbatim): To create an application

```json
          {
            "title": "To create an application",
            "documentation": "The following create-application example creates an application in AWS AppConfig.",
            "input": {
              "Name": "example-application",
              "Description": "An application used for creating an example."
            },
            "output": {
              "Id": "339ohji",
              "Name": "example-application",
              "Description": "An application used for creating an example."
            }
          }
```

### `CreateConfigurationProfile`

- Creates a configuration profile, which is information that enables AppConfig to access the configuration source. Valid configuration sources include the following:<br>- Configuration data in YAML, JSON, and other formats stored in the AppConfig hosted configuration store<br>- Configuration data stored as objects in an Amazon Simple Storage Service (Amazon S3) bucket<br>- Pipelines stored in CodePipeline<br>- Secrets stored in Secrets Manager<br>- Standard and secure string parameters stored in Amazon Web Services Systems Manager Parameter Store<br>- Configuration data in SSM documents stored in the Systems Manager document store<br>A configuration profile includes the following information:<br>- The URI location of the configuration data.<br>- The Identity and Access Management (IAM) role that provides access to the configuration data.<br>- A validator for the configuration data. Available validators include either a JSON Schema or an Amazon Web Services Lambda function.<br>For more information, see [Create a Configuration and a Configuration Profile](http://docs.aws.amazon.com/appconfig/latest/userguide/appconfig-creating-configuration-and-profile.html) in the AppConfig User Guide.
- HTTP: `POST /applications/{ApplicationId}/configurationprofiles` (success 201)
- CLI: `aws appconfig create-configuration-profile`
- boto3: `create_configuration_profile` (client `appconfig`)
- IAM actions: `appconfig:CreateConfigurationProfile`, `appconfig:TagResource`, `iam:PassRole`

Request (`CreateConfigurationProfileRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApplicationId` | string | uri | yes | length 1..64 | The application ID. |
| `Name` | string | body | yes | length 1..128 | A name for the configuration profile. |
| `Description` | string | body | no | length 0..1024 | A description of the configuration profile. |
| `LocationUri` | string | body | yes | length 1..2048 | A URI to locate the configuration. You can specify the following:<br>- For the AppConfig hosted configuration store and for feature flags, specify `hosted`.<br>- For an Amazon Web Services Systems Manager Parameter Store parameter, specify either the parameter name in the format `ssm-parameter://<parameter name>` or the ARN.<br>- For an Amazon Web Services CodePipeline pipeline, specify the URI in the following format: `codepipeline`://\<pipeline name>.<br>- For an Secrets Manager secret, specify the URI in the following format: `secretsmanager`://\<secret name>.<br>- For an Amazon S3 object, specify the URI in the following format: `s3://<bucket>/<objectKey>`. Here is an example: `s3://amzn-s3-demo-bucket/my-app/us-east-1/my-config.json`<br>- For an SSM document, specify either the document name in the format `ssm-document://<document name>` or the Amazon Resource Name (ARN). |
| `RetrievalRoleArn` | string | body | no | length 20..2048; pattern `^((arn):(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov\|aws-eusc):(iam)::\d{12}:role[/].*)$` | The ARN of an IAM role with permission to access the configuration at the specified `LocationUri`.<br>Important:<br>A retrieval role ARN is not required for configurations stored in CodePipeline or the AppConfig hosted configuration store. It is required for all other sources that store your configuration. |
| `Validators` | list<[Validator](shapes-1.md#validator)> | body | no | length 0..2 | A list of methods for validating the configuration. |
| `Tags` | map<string, string> | body | no | length 0..50 | Metadata to assign to the configuration profile. Tags help organize and categorize your AppConfig resources. Each tag consists of a key and an optional value, both of which you define. |
| `Type` | string | body | no | pattern `^[a-zA-Z0-9\.\-]+$` | The type of configurations contained in the profile. AppConfig supports `feature flags` and `freeform` configurations. We recommend you create feature flag configurations to enable or disable new features and freeform configurations to distribute configurations to an application. When calling this API, enter one of the following values for `Type`:<br>`AWS.AppConfig.FeatureFlags`<br>`AWS.Freeform` |
| `KmsKeyIdentifier` | string | body | no | length 1..2048 | The identifier for an Key Management Service key to encrypt new configuration data versions in the AppConfig hosted configuration store. This attribute is only used for `hosted` configuration types. The identifier can be an KMS key ID, alias, or the Amazon Resource Name (ARN) of the key ID or alias. To encrypt data managed in other configuration stores, see the documentation for how to specify an KMS key for that particular service. |

Response (`ConfigurationProfile`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ApplicationId` | string | body | pattern `^[a-z0-9]{4,7}$` | The application ID. |
| `Id` | string | body | pattern `^[a-z0-9]{4,7}$` | The configuration profile ID. |
| `Name` | string | body | length 1..128 | The name of the configuration profile. |
| `Description` | string | body | length 0..1024 | The configuration profile description. |
| `LocationUri` | string | body | length 1..2048 | The URI location of the configuration. |
| `RetrievalRoleArn` | string | body | length 20..2048; pattern `^((arn):(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov\|aws-eusc):(iam)::\d{12}:role[/].*)$` | The ARN of an IAM role with permission to access the configuration at the specified `LocationUri`. |
| `Validators` | list<[Validator](shapes-1.md#validator)> | body | length 0..2 | A list of methods for validating the configuration. |
| `Type` | string | body | pattern `^[a-zA-Z0-9\.\-]+$` | The type of configurations contained in the profile. AppConfig supports `feature flags` and `freeform` configurations. We recommend you create feature flag configurations to enable or disable new features and freeform configurations to distribute configurations to an application. When calling this API, enter one of the following values for `Type`:<br>`AWS.AppConfig.FeatureFlags`<br>`AWS.Freeform` |
| `KmsKeyArn` | string | body | length 20..2048; pattern `^arn:(aws[a-zA-Z-]*)?:[a-z]+:((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1})?:(\d{12})?:[a-zA-Z0-9-_/:.]+$` | The Amazon Resource Name of the Key Management Service key to encrypt new configuration data versions in the AppConfig hosted configuration store. This attribute is only used for `hosted` configuration types. To encrypt data managed in other configuration stores, see the documentation for how to specify an KMS key for that particular service. |
| `KmsKeyIdentifier` | string | body | length 1..2048 | The Key Management Service key identifier (key ID, key alias, or key ARN) provided when the resource was created or updated. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception)

Example from the model (`smithy.api#examples` of `CreateConfigurationProfile`, lines 2079-2095 of the model file, verbatim): To create a configuration profile

```json
          {
            "title": "To create a configuration profile",
            "documentation": "The following create-configuration-profile example creates a configuration profile using a configuration stored in Parameter Store, a capability of Systems Manager.",
            "input": {
              "ApplicationId": "339ohji",
              "Name": "Example-Configuration-Profile",
              "LocationUri": "ssm-parameter://Example-Parameter",
              "RetrievalRoleArn": "arn:aws:iam::111122223333:role/Example-App-Config-Role"
            },
            "output": {
              "ApplicationId": "339ohji",
              "Id": "ur8hx2f",
              "Name": "Example-Configuration-Profile",
              "LocationUri": "ssm-parameter://Example-Parameter",
              "RetrievalRoleArn": "arn:aws:iam::111122223333:role/Example-App-Config-Role"
            }
          }
```

### `CreateDeploymentStrategy`

- Creates a deployment strategy that defines important criteria for rolling out your configuration to the designated targets. A deployment strategy includes the overall duration required, a percentage of targets to receive the deployment during each interval, an algorithm that defines how percentage grows, and bake time.
- HTTP: `POST /deploymentstrategies` (success 201)
- CLI: `aws appconfig create-deployment-strategy`
- boto3: `create_deployment_strategy` (client `appconfig`)
- IAM actions: `appconfig:CreateDeploymentStrategy`, `appconfig:TagResource`

Request (`CreateDeploymentStrategyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | body | yes | length 1..64 | A name for the deployment strategy. |
| `Description` | string | body | no | length 0..1024 | A description of the deployment strategy. |
| `DeploymentDurationInMinutes` | integer | body | yes | range 0..1440 | Total amount of time for a deployment to last.<br>Note:<br>AppConfig Agent supports deploying feature flag or free-form configuration data to specific segments or individual users during a gradual rollout. Entity-based gradual deployments ensure that once a user or segment receives a configuration version, they continue to receive that same version throughout the deployment period, regardless of which compute resource serves their requests. For more information, see [Using AppConfig Agent for user-based or entity-based gradual deployments](https://docs.aws.amazon.com/appconfig/latest/userguide/appconfig-agent-how-to-use.html#appconfig-entity-based-gradual-deployments) |
| `FinalBakeTimeInMinutes` | integer | body | no | range 0..1440; model default `0` | Specifies the amount of time AppConfig monitors for Amazon CloudWatch alarms after the configuration has been deployed to 100% of its targets, before considering the deployment to be complete. If an alarm is triggered during this time, AppConfig rolls back the deployment. You must configure permissions for AppConfig to roll back based on CloudWatch alarms. For more information, see [Configuring permissions for rollback based on Amazon CloudWatch alarms](https://docs.aws.amazon.com/appconfig/latest/userguide/getting-started-with-appconfig-cloudwatch-alarms-permissions.html) in the AppConfig User Guide. |
| `GrowthFactor` | float | body | yes | range 1.0..100.0 | The percentage of targets to receive a deployed configuration during each interval. |
| `GrowthType` | [GrowthType](shapes-1.md#growthtype) | body | no |  | The algorithm used to define how percentage grows over time. AppConfig supports the following growth types:<br>Linear: For this type, AppConfig processes the deployment by dividing the total number of targets by the value specified for `Step percentage`. For example, a linear deployment that uses a `Step percentage` of 10 deploys the configuration to 10 percent of the hosts. After those deployments are complete, the system deploys the configuration to the next 10 percent. This continues until 100% of the targets have successfully received the configuration.<br>Exponential: For this type, AppConfig processes the deployment exponentially using the following formula: `G*(2^N)`. In this formula, `G` is the growth factor specified by the user and `N` is the number of steps until the configuration is deployed to all targets. For example, if you specify a growth factor of 2, then the system rolls out the configuration as follows:<br>`2*(2^0)`<br>`2*(2^1)`<br>`2*(2^2)`<br>Expressed numerically, the deployment rolls out as follows: 2% of the targets, 4% of the targets, 8% of the targets, and continues until the configuration has been deployed to all targets. |
| `ReplicateTo` | [ReplicateTo](shapes-1.md#replicateto) | body | no |  | Save the deployment strategy to a Systems Manager (SSM) document. |
| `Tags` | map<string, string> | body | no | length 0..50 | Metadata to assign to the deployment strategy. Tags help organize and categorize your AppConfig resources. Each tag consists of a key and an optional value, both of which you define. |

Response (`DeploymentStrategy`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | body | pattern `^[a-z0-9]{4,7}$` | The deployment strategy ID. |
| `Name` | string | body | length 1..64 | The name of the deployment strategy. |
| `Description` | string | body | length 0..1024 | The description of the deployment strategy. |
| `DeploymentDurationInMinutes` | integer | body | range 0..1440; model default `0` | Total amount of time the deployment lasted. |
| `GrowthType` | [GrowthType](shapes-1.md#growthtype) | body |  | The algorithm used to define how percentage grew over time. |
| `GrowthFactor` | float | body | range 1.0..100.0 | The percentage of targets that received a deployed configuration during each interval. |
| `FinalBakeTimeInMinutes` | integer | body | range 0..1440; model default `0` | The amount of time that AppConfig monitored for alarms before considering the deployment to be complete and no longer eligible for automatic rollback. |
| `ReplicateTo` | [ReplicateTo](shapes-1.md#replicateto) | body |  | Save the deployment strategy to a Systems Manager (SSM) document. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception)

Example from the model (`smithy.api#examples` of `CreateDeploymentStrategy`, lines 2192-2210 of the model file, verbatim): To create a deployment strategy

```json
          {
            "title": "To create a deployment strategy",
            "documentation": "The following create-deployment-strategy example creates a deployment strategy called Example-Deployment that takes 15 minutes and deploys the configuration to 25% of the application at a time. The strategy is also copied to an SSM Document.",
            "input": {
              "Name": "Example-Deployment",
              "DeploymentDurationInMinutes": 15,
              "GrowthFactor": 25,
              "ReplicateTo": "SSM_DOCUMENT"
            },
            "output": {
              "Id": "1225qzk",
              "Name": "Example-Deployment",
              "DeploymentDurationInMinutes": 15,
              "GrowthType": "LINEAR",
              "GrowthFactor": 25,
              "FinalBakeTimeInMinutes": 0,
              "ReplicateTo": "SSM_DOCUMENT"
            }
          }
```

### `CreateEnvironment`

- Creates an environment. For each application, you define one or more environments. An environment is a deployment group of AppConfig targets, such as applications in a `Beta` or `Production` environment. You can also define environments for application subcomponents such as the `Web`, `Mobile` and `Back-end` components for your application. You can configure Amazon CloudWatch alarms for each environment. The system monitors alarms during a configuration deployment. If an alarm is triggered, the system rolls back the configuration.
- HTTP: `POST /applications/{ApplicationId}/environments` (success 201)
- CLI: `aws appconfig create-environment`
- boto3: `create_environment` (client `appconfig`)
- IAM actions: `appconfig:CreateEnvironment`, `appconfig:TagResource`, `iam:PassRole`

Request (`CreateEnvironmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApplicationId` | string | uri | yes | length 1..64 | The application ID. |
| `Name` | string | body | yes | length 1..64 | A name for the environment. |
| `Description` | string | body | no | length 0..1024 | A description of the environment. |
| `Monitors` | list<[Monitor](shapes-1.md#monitor)> | body | no | length 0..5 | Amazon CloudWatch alarms to monitor during the deployment process. |
| `Tags` | map<string, string> | body | no | length 0..50 | Metadata to assign to the environment. Tags help organize and categorize your AppConfig resources. Each tag consists of a key and an optional value, both of which you define. |

Response (`Environment`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ApplicationId` | string | body | pattern `^[a-z0-9]{4,7}$` | The application ID. |
| `Id` | string | body | pattern `^[a-z0-9]{4,7}$` | The environment ID. |
| `Name` | string | body | length 1..64 | The name of the environment. |
| `Description` | string | body | length 0..1024 | The description of the environment. |
| `State` | [EnvironmentState](shapes-1.md#environmentstate) | body |  | The state of the environment. An environment can be in one of the following states: `READY_FOR_DEPLOYMENT`, `DEPLOYING`, `ROLLING_BACK`, or `ROLLED_BACK` |
| `Monitors` | list<[Monitor](shapes-1.md#monitor)> | body | length 0..5 | Amazon CloudWatch alarms monitored during the deployment. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception)

Example from the model (`smithy.api#examples` of `CreateEnvironment`, lines 2305-2318 of the model file, verbatim): To create an environment

```json
          {
            "title": "To create an environment",
            "documentation": "The following create-environment example creates an AWS AppConfig environment named Example-Environment using the application you created using create-application",
            "input": {
              "ApplicationId": "339ohji",
              "Name": "Example-Environment"
            },
            "output": {
              "ApplicationId": "339ohji",
              "Id": "54j1r29",
              "Name": "Example-Environment",
              "State": "READY_FOR_DEPLOYMENT"
            }
          }
```

### `CreateExperimentDefinition`

- Creates an experiment definition in AppConfig. An experiment definition describes the purpose, scope, and operational configuration of an experiment, including the target audience, feature flag, and treatment configurations.
- HTTP: `POST /applications/{ApplicationIdentifier}/experimentdefinitions` (success 201)
- CLI: `aws appconfig create-experiment-definition`
- boto3: `create_experiment_definition` (client `appconfig`)
- IAM actions: `appconfig:CreateExperimentDefinition`, `appconfig:TagResource`

Request (`CreateExperimentDefinitionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApplicationIdentifier` | string | uri | yes | length 1..2048 | The application ID or name. |
| `Name` | string | body | yes | pattern `^(?!AWS\.).{1,64}$` | A name for the experiment definition. |
| `ConfigurationProfileIdentifier` | string | body | yes | length 1..2048 | The configuration profile ID or name that stores the feature flag. |
| `EnvironmentIdentifier` | string | body | yes | length 1..2048 | The environment ID or name where the experiment will run. |
| `FlagKey` | string | body | yes | pattern `^[a-z][a-zA-Z0-9_-]{1,64}$` | The key of the existing feature flag to use with the experiment. |
| `Treatments` | list<[TreatmentInput](shapes-1.md#treatmentinput)> | body | yes | length 1..5 | A list of treatments to evaluate during the experiment. Each treatment defines a distinct variation compared to the control. |
| `Control` | [TreatmentInput](shapes-1.md#treatmentinput) | body | yes |  | The control treatment that represents the baseline experience for comparison. |
| `AudienceRule` | string | body | yes | length 1..16384 | A rule that defines which users are eligible to be assigned to treatments during the experiment. |
| `Hypothesis` | string | body | no | length 0..1024 | A description of the goal or hypothesis the experiment is designed to validate. |
| `AudienceDescription` | string | body | no | length 0..1024 | A description of the intended audience for the experiment. |
| `LaunchCriteria` | string | body | no | length 0..1024 | Information about the conditions under which you would launch the winning treatment. |
| `Tags` | map<string, string> | body | no | length 0..50 | The tags to assign to the experiment definition. Tags help organize and categorize your AppConfig resources. |

Response (`ExperimentDefinition`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ApplicationId` | string | body | pattern `^[a-z0-9]{4,7}$` | The application ID. |
| `Id` | string | body | pattern `^[a-z0-9]{4,7}$` | The experiment definition ID. |
| `Name` | string | body | length 1..64 | The name of the experiment definition. |
| `Hypothesis` | string | body | length 0..1024 | The hypothesis that the experiment is designed to validate. |
| `Status` | [ExperimentDefinitionStatus](shapes-1.md#experimentdefinitionstatus) | body |  | The current status of the experiment definition. Valid values: `ACTIVE`, `IDLE`, `ARCHIVED`. |
| `ConfigurationProfileId` | string | body | pattern `^[a-z0-9]{4,7}$` | The configuration profile ID associated with the experiment. |
| `EnvironmentId` | string | body | pattern `^[a-z0-9]{4,7}$` | The environment ID where the experiment runs. |
| `FlagKey` | string | body | pattern `^[a-z][a-zA-Z0-9_-]{1,64}$` | The key of the feature flag used by the experiment. |
| `AudienceRule` | string | body | length 1..16384 | The rule that defines which users are eligible to be assigned to treatments. |
| `AudienceDescription` | string | body | length 0..1024 | A description of the intended audience for the experiment. |
| `LaunchCriteria` | string | body | length 0..1024 | The conditions under which the winning treatment should be launched. |
| `Treatments` | list<[Treatment](shapes-1.md#treatment)> | body | length 1..5 | The list of treatments defined for the experiment. |
| `Control` | [Treatment](shapes-1.md#treatment) | body |  | The control treatment used as the baseline for comparison. |
| `CreatedAt` | timestamp | body |  | The date and time the experiment definition was created, in ISO 8601 format. |
| `UpdatedAt` | timestamp | body |  | The date and time the experiment definition was last updated, in ISO 8601 format. |
| `KmsKeyIdentifier` | string | body | length 1..2048 | The Amazon Resource Name (ARN) of the KMS key used to encrypt experiment data. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception)

Example from the model (`smithy.api#examples` of `CreateExperimentDefinition`, lines 2396-2449 of the model file, verbatim): To create an experiment definition

```json
          {
            "title": "To create an experiment definition",
            "documentation": "The following CreateExperimentDefinition example creates an experiment definition that tests a feature flag with a 50/50 traffic split.",
            "input": {
              "ApplicationIdentifier": "339ohji",
              "ConfigurationProfileIdentifier": "ur8hx2f",
              "EnvironmentIdentifier": "54j1r29",
              "Name": "Example-Experiment-Definition",
              "FlagKey": "my-feature-flag",
              "Treatments": [
                {
                  "Weight": 50,
                  "FlagValue": {
                    "Enabled": true
                  }
                }
              ],
              "Control": {
                "Weight": 50,
                "FlagValue": {
                  "Enabled": false
                }
              },
              "AudienceRule": "(eq $country \"US\")"
            },
            "output": {
              "ApplicationId": "339ohji",
              "AudienceRule": "(eq $country \"US\")",
              "ConfigurationProfileId": "ur8hx2f",
              "Control": {
                "FlagValue": {
                  "Enabled": false
                },
                "Key": "c",
                "Weight": 50.0
              },
              "CreatedAt": "2026-06-16T17:54:55.847Z",
              "EnvironmentId": "54j1r29",
              "FlagKey": "my-feature-flag",
              "Id": "bsxyd7k",
              "Name": "Example-Experiment-Definition",
              "Status": "IDLE",
              "Treatments": [
                {
                  "FlagValue": {
                    "Enabled": true
                  },
                  "Key": "t1",
                  "Weight": 50.0
                }
              ],
              "UpdatedAt": "2026-06-16T17:54:55.847Z"
            }
          }
```

### `CreateExtension`

- Creates an AppConfig extension. An extension augments your ability to inject logic or behavior at different points during the AppConfig workflow of creating or deploying a configuration.<br>You can create your own extensions or use the Amazon Web Services authored extensions provided by AppConfig. For an AppConfig extension that uses Lambda, you must create a Lambda function to perform any computation and processing defined in the extension. If you plan to create custom versions of the Amazon Web Services authored notification extensions, you only need to specify an Amazon Resource Name (ARN) in the `Uri` field for the new extension version.<br>- For a custom EventBridge notification extension, enter the ARN of the EventBridge default events in the `Uri` field.<br>- For a custom Amazon SNS notification extension, enter the ARN of an Amazon SNS topic in the `Uri` field.<br>- For a custom Amazon SQS notification extension, enter the ARN of an Amazon SQS message queue in the `Uri` field.<br>For more information about extensions, see [Extending workflows](https://docs.aws.amazon.com/appconfig/latest/userguide/working-with-appconfig-extensions.html) in the AppConfig User Guide.
- HTTP: `POST /extensions` (success 201)
- CLI: `aws appconfig create-extension`
- boto3: `create_extension` (client `appconfig`)
- IAM actions: `appconfig:CreateExtension`, `appconfig:TagResource`, `iam:PassRole`

Request (`CreateExtensionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | body | yes | pattern `^[^\/#:\n]{1,64}$` | A name for the extension. Each extension name in your account must be unique. Extension versions use the same name. |
| `Description` | string | body | no | length 0..1024 | Information about the extension. |
| `Actions` | map<[ActionPoint](shapes-1.md#actionpoint), list<[Action](shapes-1.md#action)>> | body | yes | length 1..5 | The actions defined in the extension. |
| `Parameters` | map<string, [Parameter](shapes-1.md#parameter)> | body | no | length 1..10 | The parameters accepted by the extension. You specify parameter values when you associate the extension to an AppConfig resource by using the `CreateExtensionAssociation` API action. For Lambda extension actions, these parameters are included in the Lambda request object. |
| `Tags` | map<string, string> | body | no | length 0..50 | Adds one or more tags for the specified extension. Tags are metadata that help you categorize resources in different ways, for example, by purpose, owner, or environment. Each tag consists of a key and an optional value, both of which you define. |
| `LatestVersionNumber` | integer | header `Latest-Version-Number` | no |  | You can omit this field when you create an extension. When you create a new version, specify the most recent current version number. For example, you create version 3, enter 2 for this field. |

Response (`Extension`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | body | pattern `^[a-z0-9]{4,7}$` | The system-generated ID of the extension. |
| `Name` | string | body | length 1..64 | The extension name. |
| `VersionNumber` | integer | body | model default `0` | The extension version number. |
| `Arn` | string | body | length 20..2048; pattern `^arn:(aws[a-zA-Z-]*)?:[a-z]+:((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1})?:(\d{12})?:[a-zA-Z0-9-_/:.]+$` | The system-generated Amazon Resource Name (ARN) for the extension. |
| `Description` | string | body | length 0..1024 | Information about the extension. |
| `Actions` | map<[ActionPoint](shapes-1.md#actionpoint), list<[Action](shapes-1.md#action)>> | body | length 1..5 | The actions defined in the extension. |
| `Parameters` | map<string, [Parameter](shapes-1.md#parameter)> | body | length 1..10 | The parameters accepted by the extension. You specify parameter values when you associate the extension to an AppConfig resource by using the `CreateExtensionAssociation` API action. For Lambda extension actions, these parameters are included in the Lambda request object. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception)

### `CreateExtensionAssociation`

- When you create an extension or configure an Amazon Web Services authored extension, you associate the extension with an AppConfig application, environment, or configuration profile. For example, you can choose to run the `AppConfig deployment events to Amazon SNS` Amazon Web Services authored extension and receive notifications on an Amazon SNS topic anytime a configuration deployment is started for a specific application. Defining which extension to associate with an AppConfig resource is called an extension association. An extension association is a specified relationship between an extension and an AppConfig resource, such as an application or a configuration profile. For more information about extensions and associations, see [Extending workflows](https://docs.aws.amazon.com/appconfig/latest/userguide/working-with-appconfig-extensions.html) in the AppConfig User Guide.
- HTTP: `POST /extensionassociations` (success 201)
- CLI: `aws appconfig create-extension-association`
- boto3: `create_extension_association` (client `appconfig`)
- IAM actions: `appconfig:CreateExtensionAssociation`, `appconfig:TagResource`

Request (`CreateExtensionAssociationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ExtensionIdentifier` | string | body | yes | length 1..2048 | The name, the ID, or the Amazon Resource Name (ARN) of the extension. |
| `ExtensionVersionNumber` | integer | body | no |  | The version number of the extension. If not specified, AppConfig uses the maximum version of the extension. |
| `ResourceIdentifier` | string | body | yes | length 1..2048 | The ARN of an application, configuration profile, or environment. |
| `Parameters` | map<string, string> | body | no | length 0..10 | The parameter names and values defined in the extensions. Extension parameters marked `Required` must be entered for this field. |
| `Tags` | map<string, string> | body | no | length 0..50 | Adds one or more tags for the specified extension association. Tags are metadata that help you categorize resources in different ways, for example, by purpose, owner, or environment. Each tag consists of a key and an optional value, both of which you define. |

Response (`ExtensionAssociation`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | body | length 1..2048 | The system-generated ID for the association. |
| `ExtensionArn` | string | body | length 20..2048; pattern `^arn:(aws[a-zA-Z-]*)?:[a-z]+:((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1})?:(\d{12})?:[a-zA-Z0-9-_/:.]+$` | The ARN of the extension defined in the association. |
| `ResourceArn` | string | body | length 20..2048; pattern `^arn:(aws[a-zA-Z-]*)?:[a-z]+:((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1})?:(\d{12})?:[a-zA-Z0-9-_/:.]+$` | The ARNs of applications, configuration profiles, or environments defined in the association. |
| `Arn` | string | body | length 20..2048; pattern `^arn:(aws[a-zA-Z-]*)?:[a-z]+:((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1})?:(\d{12})?:[a-zA-Z0-9-_/:.]+$` | The system-generated Amazon Resource Name (ARN) for the extension. |
| `Parameters` | map<string, string> | body | length 0..10 | The parameter names and values defined in the association. |
| `ExtensionVersionNumber` | integer | body | model default `0` | The version number for the extension defined in the association. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception)

### `CreateHostedConfigurationVersion`

- Creates a new configuration in the AppConfig hosted configuration store. If you're creating a feature flag, we recommend you familiarize yourself with the JSON schema for feature flag data. For more information, see [Type reference for AWS.AppConfig.FeatureFlags](https://docs.aws.amazon.com/appconfig/latest/userguide/appconfig-type-reference-feature-flags.html) in the AppConfig User Guide.
- HTTP: `POST /applications/{ApplicationId}/configurationprofiles/{ConfigurationProfileId}/hostedconfigurationversions` (success 201)
- CLI: `aws appconfig create-hosted-configuration-version`
- boto3: `create_hosted_configuration_version` (client `appconfig`)
- IAM actions: `appconfig:CreateHostedConfigurationVersion`

Request (`CreateHostedConfigurationVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApplicationId` | string | uri | yes | length 1..64 | The application ID. |
| `ConfigurationProfileId` | string | uri | yes | length 1..128 | The configuration profile ID. |
| `Description` | string | header `Description` | no | length 0..1024 | A description of the configuration.<br>Note:<br>Due to HTTP limitations, this field only supports ASCII characters. |
| `Content` | blob | payload | yes | sensitive | The configuration data, as bytes.<br>Note:<br>AppConfig accepts any type of data, including text formats like JSON or TOML, or binary formats like protocol buffers or compressed data. |
| `ContentType` | string | header `Content-Type` | yes | length 1..255 | A standard MIME type describing the format of the configuration content. For more information, see [Content-Type](https://www.w3.org/Protocols/rfc2616/rfc2616-sec14.html#sec14.17). |
| `LatestVersionNumber` | integer | header `Latest-Version-Number` | no |  | An optional locking token used to prevent race conditions from overwriting configuration updates when creating a new version. To ensure your data is not overwritten when creating multiple hosted configuration versions in rapid succession, specify the version number of the latest hosted configuration version. |
| `VersionLabel` | string | header `VersionLabel` | no | length 1..64; pattern `[^0-9]` | An optional, user-defined label for the AppConfig hosted configuration version. This value must contain at least one non-numeric character. For example, "v2.2.0". |

Response (`HostedConfigurationVersion`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ApplicationId` | string | header `Application-Id` | pattern `^[a-z0-9]{4,7}$` | The application ID. |
| `ConfigurationProfileId` | string | header `Configuration-Profile-Id` | pattern `^[a-z0-9]{4,7}$` | The configuration profile ID. |
| `VersionNumber` | integer | header `Version-Number` | model default `0` | The configuration version. |
| `Description` | string | header `Description` | length 0..1024 | A description of the configuration. |
| `Content` | blob | payload | sensitive | The content of the configuration or the configuration data. |
| `ContentType` | string | header `Content-Type` | length 1..255 | A standard MIME type describing the format of the configuration content. For more information, see [Content-Type](https://www.w3.org/Protocols/rfc2616/rfc2616-sec14.html#sec14.17). |
| `VersionLabel` | string | header `VersionLabel` | length 1..64; pattern `[^0-9]` | A user-defined label for an AppConfig hosted configuration version. |
| `KmsKeyArn` | string | header `KmsKeyArn` | length 20..2048; pattern `^arn:(aws[a-zA-Z-]*)?:[a-z]+:((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1})?:(\d{12})?:[a-zA-Z0-9-_/:.]+$` | The Amazon Resource Name of the Key Management Service key that was used to encrypt this specific version of the configuration data in the AppConfig hosted configuration store. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`PayloadTooLargeException`](shapes-1.md#payloadtoolargeexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception)

Example from the model (`smithy.api#examples` of `CreateHostedConfigurationVersion`, lines 2729-2745 of the model file, verbatim): To create a hosted configuration version

```json
          {
            "title": "To create a hosted configuration version",
            "documentation": "The following create-hosted-configuration-version example creates a new configuration in the AWS AppConfig configuration store.",
            "input": {
              "ApplicationId": "339ohji",
              "ConfigurationProfileId": "ur8hx2f",
              "Content": "eyAiTmFtZSI6ICJFeGFtcGxlQXBwbGljYXRpb24iLCAiSWQiOiBFeGFtcGxlSUQsICJSYW5rIjogNyB9",
              "ContentType": "text",
              "LatestVersionNumber": 1
            },
            "output": {
              "ApplicationId": "339ohji",
              "ConfigurationProfileId": "ur8hx2f",
              "VersionNumber": 1,
              "ContentType": "text"
            }
          }
```

### `DeleteApplication`

- Deletes an application.
- HTTP: `DELETE /applications/{ApplicationId}` (success 204)
- CLI: `aws appconfig delete-application`
- boto3: `delete_application` (client `appconfig`)
- IAM actions: `appconfig:DeleteApplication`

Request (`DeleteApplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApplicationId` | string | uri | yes | length 1..64 | The ID of the application to delete. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `DeleteApplication`, lines 2838-2844 of the model file, verbatim): To delete an application

```json
          {
            "title": "To delete an application",
            "documentation": "The following delete-application example deletes the specified application. \n",
            "input": {
              "ApplicationId": "339ohji"
            }
          }
```

### `DeleteConfigurationProfile`

- Deletes a configuration profile.<br>To prevent users from unintentionally deleting actively-used configuration profiles, enable [deletion protection](https://docs.aws.amazon.com/appconfig/latest/userguide/deletion-protection.html).
- HTTP: `DELETE /applications/{ApplicationId}/configurationprofiles/{ConfigurationProfileId}` (success 204)
- CLI: `aws appconfig delete-configuration-profile`
- boto3: `delete_configuration_profile` (client `appconfig`)
- IAM actions: `appconfig:DeleteConfigurationProfile`

Request (`DeleteConfigurationProfileRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApplicationId` | string | uri | yes | length 1..64 | The application ID that includes the configuration profile you want to delete. |
| `ConfigurationProfileId` | string | uri | yes | length 1..128 | The ID of the configuration profile you want to delete. |
| `DeletionProtectionCheck` | [DeletionProtectionCheck](shapes-1.md#deletionprotectioncheck) | header `x-amzn-deletion-protection-check` | no |  | A parameter to configure deletion protection. Deletion protection prevents a user from deleting a configuration profile if your application has called either [GetLatestConfiguration](https://docs.aws.amazon.com/appconfig/2019-10-09/APIReference/API_appconfigdata_GetLatestConfiguration.html) or [GetConfiguration](https://docs.aws.amazon.com/appconfig/2019-10-09/APIReference/API_GetConfiguration.html) for the configuration profile during the specified interval.<br>This parameter supports the following values:<br>- `BYPASS`: Instructs AppConfig to bypass the deletion protection check and delete a configuration profile even if deletion protection would have otherwise prevented it.<br>- `APPLY`: Instructs the deletion protection check to run, even if deletion protection is disabled at the account level. `APPLY` also forces the deletion protection check to run against resources created in the past hour, which are normally excluded from deletion protection checks.<br>- `ACCOUNT_DEFAULT`: The default setting, which instructs AppConfig to implement the deletion protection value specified in the `UpdateAccountSettings` API. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `DeleteConfigurationProfile`, lines 2894-2901 of the model file, verbatim): To delete a configuration profile

```json
          {
            "title": "To delete a configuration profile",
            "documentation": "The following delete-configuration-profile example deletes the specified configuration profile.",
            "input": {
              "ApplicationId": "339ohji",
              "ConfigurationProfileId": "ur8hx2f"
            }
          }
```

### `DeleteDeploymentStrategy`

- Deletes a deployment strategy.
- HTTP: `DELETE /deployementstrategies/{DeploymentStrategyId}` (success 204)
- CLI: `aws appconfig delete-deployment-strategy`
- boto3: `delete_deployment_strategy` (client `appconfig`)
- IAM actions: `appconfig:DeleteDeploymentStrategy`

Request (`DeleteDeploymentStrategyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DeploymentStrategyId` | string | uri | yes | pattern `^(^[a-z0-9]{4,7}$\|^AppConfig\.[A-Za-z0-9]{9,40}$)$` | The ID of the deployment strategy you want to delete. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `DeleteDeploymentStrategy`, lines 2963-2969 of the model file, verbatim): To delete a deployment strategy

```json
          {
            "title": "To delete a deployment strategy",
            "documentation": "The following delete-deployment-strategy example deletes the specified deployment strategy.",
            "input": {
              "DeploymentStrategyId": "1225qzk"
            }
          }
```

### `DeleteEnvironment`

- Deletes an environment.<br>To prevent users from unintentionally deleting actively-used environments, enable [deletion protection](https://docs.aws.amazon.com/appconfig/latest/userguide/deletion-protection.html).
- HTTP: `DELETE /applications/{ApplicationId}/environments/{EnvironmentId}` (success 204)
- CLI: `aws appconfig delete-environment`
- boto3: `delete_environment` (client `appconfig`)
- IAM actions: `appconfig:DeleteEnvironment`

Request (`DeleteEnvironmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `EnvironmentId` | string | uri | yes | length 1..64 | The ID of the environment that you want to delete. |
| `ApplicationId` | string | uri | yes | length 1..64 | The application ID that includes the environment that you want to delete. |
| `DeletionProtectionCheck` | [DeletionProtectionCheck](shapes-1.md#deletionprotectioncheck) | header `x-amzn-deletion-protection-check` | no |  | A parameter to configure deletion protection. Deletion protection prevents a user from deleting an environment if your application called either [GetLatestConfiguration](https://docs.aws.amazon.com/appconfig/2019-10-09/APIReference/API_appconfigdata_GetLatestConfiguration.html) or [GetConfiguration](https://docs.aws.amazon.com/appconfig/2019-10-09/APIReference/API_GetConfiguration.html) in the environment during the specified interval.<br>This parameter supports the following values:<br>- `BYPASS`: Instructs AppConfig to bypass the deletion protection check and delete a configuration profile even if deletion protection would have otherwise prevented it.<br>- `APPLY`: Instructs the deletion protection check to run, even if deletion protection is disabled at the account level. `APPLY` also forces the deletion protection check to run against resources created in the past hour, which are normally excluded from deletion protection checks.<br>- `ACCOUNT_DEFAULT`: The default setting, which instructs AppConfig to implement the deletion protection value specified in the `UpdateAccountSettings` API. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `DeleteEnvironment`, lines 3019-3026 of the model file, verbatim): To delete an environment

```json
          {
            "title": "To delete an environment",
            "documentation": "The following delete-environment example deletes the specified application environment.",
            "input": {
              "ApplicationId": "339ohji",
              "EnvironmentId": "54j1r29"
            }
          }
```

### `DeleteExperimentDefinition`

- Deletes an experiment definition. You can archive the definition to hide it from the active list while preserving it for future reference, or permanently delete it along with all associated run history.
- HTTP: `DELETE /applications/{ApplicationIdentifier}/experimentdefinitions/{ExperimentDefinitionIdentifier}` (success 204)
- CLI: `aws appconfig delete-experiment-definition`
- boto3: `delete_experiment_definition` (client `appconfig`)
- IAM actions: `appconfig:DeleteExperimentDefinition`
- Idempotent

Request (`DeleteExperimentDefinitionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApplicationIdentifier` | string | uri | yes | length 1..2048 | The application ID or name. |
| `ExperimentDefinitionIdentifier` | string | uri | yes | length 1..2048 | The experiment definition ID or name. |
| `DeleteType` | [DeleteType](shapes-1.md#deletetype) | query `delete_type` | no |  | The type of deletion to perform. Valid values include archive (hide but preserve) and permanent (delete permanently). |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `DeleteExperimentDefinition`, lines 3091-3098 of the model file, verbatim): To delete an experiment definition

```json
          {
            "title": "To delete an experiment definition",
            "documentation": "The following DeleteExperimentDefinition example archives (soft-deletes) the specified experiment definition.",
            "input": {
              "ApplicationIdentifier": "339ohji",
              "ExperimentDefinitionIdentifier": "bsxyd7k"
            }
          }
```

### `DeleteExtension`

- Deletes an AppConfig extension. You must delete all associations to an extension before you delete the extension.
- HTTP: `DELETE /extensions/{ExtensionIdentifier}` (success 204)
- CLI: `aws appconfig delete-extension`
- boto3: `delete_extension` (client `appconfig`)
- IAM actions: `appconfig:DeleteExtension`

Request (`DeleteExtensionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ExtensionIdentifier` | string | uri | yes | length 1..2048 | The name, ID, or Amazon Resource Name (ARN) of the extension you want to delete. |
| `VersionNumber` | integer | query `version` | no |  | A specific version of an extension to delete. If omitted, the highest version is deleted. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteExtensionAssociation`

- Deletes an extension association. This action doesn't delete extensions defined in the association.
- HTTP: `DELETE /extensionassociations/{ExtensionAssociationId}` (success 204)
- CLI: `aws appconfig delete-extension-association`
- boto3: `delete_extension_association` (client `appconfig`)
- IAM actions: `appconfig:DeleteExtensionAssociation`

Request (`DeleteExtensionAssociationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ExtensionAssociationId` | string | uri | yes | pattern `^[a-z0-9]{4,7}$` | The ID of the extension association to delete. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteHostedConfigurationVersion`

- Deletes a version of a configuration from the AppConfig hosted configuration store.
- HTTP: `DELETE /applications/{ApplicationId}/configurationprofiles/{ConfigurationProfileId}/hostedconfigurationversions/{VersionNumber}` (success 204)
- CLI: `aws appconfig delete-hosted-configuration-version`
- boto3: `delete_hosted_configuration_version` (client `appconfig`)
- IAM actions: `appconfig:DeleteHostedConfigurationVersion`

Request (`DeleteHostedConfigurationVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApplicationId` | string | uri | yes | length 1..64 | The application ID. |
| `ConfigurationProfileId` | string | uri | yes | length 1..128 | The configuration profile ID. |
| `VersionNumber` | integer | uri | yes |  | The versions number to delete. |

Response: none

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `DeleteHostedConfigurationVersion`, lines 3257-3265 of the model file, verbatim): To delete a hosted configuration version

```json
          {
            "title": "To delete a hosted configuration version",
            "documentation": "The following delete-hosted-configuration-version example deletes a configuration version hosted in the AWS AppConfig configuration store.",
            "input": {
              "ApplicationId": "339ohji",
              "ConfigurationProfileId": "ur8hx2f",
              "VersionNumber": 1
            }
          }
```

### `GetAccountSettings`

- Returns information about the status of the `DeletionProtection` parameter.
- HTTP: `GET /settings` (success 200)
- CLI: `aws appconfig get-account-settings`
- boto3: `get_account_settings` (client `appconfig`)
- IAM actions: `appconfig:GetAccountSettings`

Request: none

Response (`AccountSettings`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DeletionProtection` | [DeletionProtectionSettings](shapes-1.md#deletionprotectionsettings) | body |  | A parameter to configure deletion protection. Deletion protection prevents a user from deleting a configuration profile or an environment if AppConfig has called either [GetLatestConfiguration](https://docs.aws.amazon.com/appconfig/2019-10-09/APIReference/API_appconfigdata_GetLatestConfiguration.html) or [GetConfiguration](https://docs.aws.amazon.com/appconfig/2019-10-09/APIReference/API_GetConfiguration.html) for the configuration profile or from the environment during the specified interval. The default interval for `ProtectionPeriodInMinutes` is 60. |
| `VendedMetrics` | [VendedMetricsSettings](shapes-1.md#vendedmetricssettings) | body |  | The configuration for vended metrics in the account. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerException`](shapes-1.md#internalserverexception)

### `GetApplication`

- Retrieves information about an application.
- HTTP: `GET /applications/{ApplicationId}` (success 200)
- CLI: `aws appconfig get-application`
- boto3: `get_application` (client `appconfig`)
- IAM actions: `appconfig:GetApplication`

Request (`GetApplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApplicationId` | string | uri | yes | length 1..64 | The ID of the application you want to get. |

Response (`Application`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | body | pattern `^[a-z0-9]{4,7}$` | The application ID. |
| `Name` | string | body | length 1..64 | The application name. |
| `Description` | string | body | length 0..1024 | The description of the application. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `GetApplication`, lines 4934-4944 of the model file, verbatim): To list details of an application

```json
          {
            "title": "To list details of an application",
            "documentation": "The following get-application example lists the details of the specified application.",
            "input": {
              "ApplicationId": "339ohji"
            },
            "output": {
              "Id": "339ohji",
              "Name": "example-application"
            }
          }
```

### `GetConfiguration`

- Deprecated: This API has been deprecated in favor of the GetLatestConfiguration API used in conjunction with StartConfigurationSession.
- (Deprecated) Retrieves the latest deployed configuration.<br>Important:<br>Note the following important information.<br>- This API action is deprecated. Calls to receive configuration data should use the [StartConfigurationSession](https://docs.aws.amazon.com/appconfig/2019-10-09/APIReference/API_appconfigdata_StartConfigurationSession.html) and [GetLatestConfiguration](https://docs.aws.amazon.com/appconfig/2019-10-09/APIReference/API_appconfigdata_GetLatestConfiguration.html) APIs instead.<br>- GetConfiguration is a priced call. For more information, see [Pricing](https://aws.amazon.com/systems-manager/pricing/).
- HTTP: `GET /applications/{Application}/environments/{Environment}/configurations/{Configuration}` (success 200)
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `get_configuration` (client `appconfig`)
- IAM actions: `appconfig:GetConfiguration`

Request (`GetConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Application` | string | uri | yes | length 1..64 | The application to get. Specify either the application name or the application ID. |
| `Environment` | string | uri | yes | length 1..64 | The environment to get. Specify either the environment name or the environment ID. |
| `Configuration` | string | uri | yes | length 1..64 | The configuration to get. Specify either the configuration name or the configuration ID. |
| `ClientId` | string | query `client_id` | yes | length 1..64 | The clientId parameter in the following command is a unique, user-specified ID to identify the client for the configuration. This ID enables AppConfig to deploy the configuration in intervals, as defined in the deployment strategy. |
| `ClientConfigurationVersion` | string | query `client_configuration_version` | no | length 1..1024 | The configuration version returned in the most recent GetConfiguration response.<br>Important:<br>AppConfig uses the value of the `ClientConfigurationVersion` parameter to identify the configuration version on your clients. If you don’t send `ClientConfigurationVersion` with each call to GetConfiguration, your clients receive the current configuration. You are charged each time your clients receive a configuration.<br>To avoid excess charges, we recommend you use the [StartConfigurationSession](https://docs.aws.amazon.com/appconfig/2019-10-09/APIReference/StartConfigurationSession.html) and [GetLatestConfiguration](https://docs.aws.amazon.com/appconfig/2019-10-09/APIReference/GetLatestConfiguration.html) APIs, which track the client configuration version on your behalf. If you choose to continue using GetConfiguration, we recommend that you include the `ClientConfigurationVersion` value with every call to GetConfiguration. The value to use for `ClientConfigurationVersion` comes from the `ConfigurationVersion` attribute returned by GetConfiguration when there is new or updated data, and should be saved for subsequent calls to GetConfiguration.<br>For more information about working with configurations, see [Retrieving feature flags and configuration data in AppConfig](http://docs.aws.amazon.com/appconfig/latest/userguide/retrieving-feature-flags.html) in the AppConfig User Guide. |

Response (`Configuration`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Content` | blob | payload | sensitive | The content of the configuration or the configuration data.<br>Important:<br>The `Content` attribute only contains data if the system finds new or updated configuration data. If there is no new or updated data and `ClientConfigurationVersion` matches the version of the current configuration, AppConfig returns a `204 No Content` HTTP response code and the `Content` value will be empty. |
| `ConfigurationVersion` | string | header `Configuration-Version` | length 1..1024 | The configuration version. |
| `ContentType` | string | header `Content-Type` |  | A standard MIME type describing the format of the configuration content. For more information, see [Content-Type](http://www.w3.org/Protocols/rfc2616/rfc2616-sec14.html#sec14.17). |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `GetConfiguration`, lines 4994-5007 of the model file, verbatim): To retrieve configuration details

```json
          {
            "title": "To retrieve configuration details",
            "documentation": "The following get-configuration example returns the configuration details of the example application. On subsequent calls to get-configuration, use the client-configuration-version parameter to only update the configuration of your application if the version has changed. Only updating the configuration when the version has changed avoids excess charges incurred by calling get-configuration.",
            "input": {
              "Application": "example-application",
              "Environment": "Example-Environment",
              "Configuration": "Example-Configuration-Profile",
              "ClientId": "example-id"
            },
            "output": {
              "ConfigurationVersion": "1",
              "ContentType": "application/octet-stream"
            }
          }
```

### `GetConfigurationProfile`

- Retrieves information about a configuration profile.
- HTTP: `GET /applications/{ApplicationId}/configurationprofiles/{ConfigurationProfileId}` (success 200)
- CLI: `aws appconfig get-configuration-profile`
- boto3: `get_configuration_profile` (client `appconfig`)
- IAM actions: `appconfig:GetConfigurationProfile`

Request (`GetConfigurationProfileRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApplicationId` | string | uri | yes | length 1..64 | The ID of the application that includes the configuration profile you want to get. |
| `ConfigurationProfileId` | string | uri | yes | length 1..128 | The ID of the configuration profile that you want to get. |

Response (`ConfigurationProfile`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ApplicationId` | string | body | pattern `^[a-z0-9]{4,7}$` | The application ID. |
| `Id` | string | body | pattern `^[a-z0-9]{4,7}$` | The configuration profile ID. |
| `Name` | string | body | length 1..128 | The name of the configuration profile. |
| `Description` | string | body | length 0..1024 | The configuration profile description. |
| `LocationUri` | string | body | length 1..2048 | The URI location of the configuration. |
| `RetrievalRoleArn` | string | body | length 20..2048; pattern `^((arn):(aws\|aws-cn\|aws-iso\|aws-iso-[a-z]{1}\|aws-us-gov\|aws-eusc):(iam)::\d{12}:role[/].*)$` | The ARN of an IAM role with permission to access the configuration at the specified `LocationUri`. |
| `Validators` | list<[Validator](shapes-1.md#validator)> | body | length 0..2 | A list of methods for validating the configuration. |
| `Type` | string | body | pattern `^[a-zA-Z0-9\.\-]+$` | The type of configurations contained in the profile. AppConfig supports `feature flags` and `freeform` configurations. We recommend you create feature flag configurations to enable or disable new features and freeform configurations to distribute configurations to an application. When calling this API, enter one of the following values for `Type`:<br>`AWS.AppConfig.FeatureFlags`<br>`AWS.Freeform` |
| `KmsKeyArn` | string | body | length 20..2048; pattern `^arn:(aws[a-zA-Z-]*)?:[a-z]+:((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1})?:(\d{12})?:[a-zA-Z0-9-_/:.]+$` | The Amazon Resource Name of the Key Management Service key to encrypt new configuration data versions in the AppConfig hosted configuration store. This attribute is only used for `hosted` configuration types. To encrypt data managed in other configuration stores, see the documentation for how to specify an KMS key for that particular service. |
| `KmsKeyIdentifier` | string | body | length 1..2048 | The Key Management Service key identifier (key ID, key alias, or key ARN) provided when the resource was created or updated. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `GetConfigurationProfile`, lines 5038-5052 of the model file, verbatim): To retrieve configuration profile details

```json
          {
            "title": "To retrieve configuration profile details",
            "documentation": "The following get-configuration-profile example returns the details of the specified configuration profile.",
            "input": {
              "ApplicationId": "339ohji",
              "ConfigurationProfileId": "ur8hx2f"
            },
            "output": {
              "ApplicationId": "339ohji",
              "Id": "ur8hx2f",
              "Name": "Example-Configuration-Profile",
              "LocationUri": "ssm-parameter://Example-Parameter",
              "RetrievalRoleArn": "arn:aws:iam::111122223333:role/Example-App-Config-Role"
            }
          }
```

### `GetDeployment`

- Retrieves information about a configuration deployment.
- HTTP: `GET /applications/{ApplicationId}/environments/{EnvironmentId}/deployments/{DeploymentNumber}` (success 200)
- CLI: `aws appconfig get-deployment`
- boto3: `get_deployment` (client `appconfig`)
- IAM actions: `appconfig:GetDeployment`

Request (`GetDeploymentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApplicationId` | string | uri | yes | length 1..64 | The ID of the application that includes the deployment you want to get. |
| `EnvironmentId` | string | uri | yes | length 1..64 | The ID of the environment that includes the deployment you want to get. |
| `DeploymentNumber` | integer | uri | yes |  | The sequence number of the deployment. |

Response (`Deployment`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ApplicationId` | string | body | pattern `^[a-z0-9]{4,7}$` | The ID of the application that was deployed. |
| `EnvironmentId` | string | body | pattern `^[a-z0-9]{4,7}$` | The ID of the environment that was deployed. |
| `DeploymentStrategyId` | string | body | pattern `^[a-z0-9]{4,7}$` | The ID of the deployment strategy that was deployed. |
| `ConfigurationProfileId` | string | body | pattern `^[a-z0-9]{4,7}$` | The ID of the configuration profile that was deployed. |
| `DeploymentNumber` | integer | body | model default `0` | The sequence number of the deployment. |
| `ConfigurationName` | string | body | length 1..64 | The name of the configuration. |
| `ConfigurationLocationUri` | string | body | length 1..2048 | Information about the source location of the configuration. |
| `ConfigurationVersion` | string | body | length 1..1024 | The configuration version that was deployed. |
| `Description` | string | body | length 0..1024 | The description of the deployment. |
| `DeploymentDurationInMinutes` | integer | body | range 0..1440; model default `0` | Total amount of time the deployment lasted. |
| `GrowthType` | [GrowthType](shapes-1.md#growthtype) | body |  | The algorithm used to define how percentage grew over time. |
| `GrowthFactor` | float | body | range 1.0..100.0 | The percentage of targets to receive a deployed configuration during each interval. |
| `FinalBakeTimeInMinutes` | integer | body | range 0..1440; model default `0` | The amount of time that AppConfig monitored for alarms before considering the deployment to be complete and no longer eligible for automatic rollback. |
| `State` | [DeploymentState](shapes-1.md#deploymentstate) | body |  | The state of the deployment. |
| `EventLog` | list<[DeploymentEvent](shapes-1.md#deploymentevent)> | body |  | A list containing all events related to a deployment. The most recent events are displayed first. |
| `PercentageComplete` | float | body | range 1.0..100.0 | The percentage of targets for which the deployment is available. |
| `StartedAt` | timestamp | body |  | The time the deployment started. |
| `CompletedAt` | timestamp | body |  | The time the deployment completed. |
| `AppliedExtensions` | list<[AppliedExtension](shapes-1.md#appliedextension)> | body |  | A list of extensions that were processed as part of the deployment. The extensions that were previously associated to the configuration profile, environment, or the application when `StartDeployment` was called. |
| `KmsKeyArn` | string | body | length 20..2048; pattern `^arn:(aws[a-zA-Z-]*)?:[a-z]+:((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1})?:(\d{12})?:[a-zA-Z0-9-_/:.]+$` | The Amazon Resource Name of the Key Management Service key used to encrypt configuration data. You can encrypt secrets stored in Secrets Manager, Amazon Simple Storage Service (Amazon S3) objects encrypted with SSE-KMS, or secure string parameters stored in Amazon Web Services Systems Manager Parameter Store. |
| `KmsKeyIdentifier` | string | body | length 1..2048 | The Key Management Service key identifier (key ID, key alias, or key ARN) provided when the resource was created or updated. |
| `VersionLabel` | string | body | length 1..64; pattern `[^0-9]` | A user-defined label for an AppConfig hosted configuration version. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetDeploymentStrategy`

- Retrieves information about a deployment strategy. A deployment strategy defines important criteria for rolling out your configuration to the designated targets. A deployment strategy includes the overall duration required, a percentage of targets to receive the deployment during each interval, an algorithm that defines how percentage grows, and bake time.
- HTTP: `GET /deploymentstrategies/{DeploymentStrategyId}` (success 200)
- CLI: `aws appconfig get-deployment-strategy`
- boto3: `get_deployment_strategy` (client `appconfig`)
- IAM actions: `appconfig:GetDeploymentStrategy`

Request (`GetDeploymentStrategyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DeploymentStrategyId` | string | uri | yes | pattern `^(^[a-z0-9]{4,7}$\|^AppConfig\.[A-Za-z0-9]{9,40}$)$` | The ID of the deployment strategy to get. |

Response (`DeploymentStrategy`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | body | pattern `^[a-z0-9]{4,7}$` | The deployment strategy ID. |
| `Name` | string | body | length 1..64 | The name of the deployment strategy. |
| `Description` | string | body | length 0..1024 | The description of the deployment strategy. |
| `DeploymentDurationInMinutes` | integer | body | range 0..1440; model default `0` | Total amount of time the deployment lasted. |
| `GrowthType` | [GrowthType](shapes-1.md#growthtype) | body |  | The algorithm used to define how percentage grew over time. |
| `GrowthFactor` | float | body | range 1.0..100.0 | The percentage of targets that received a deployed configuration during each interval. |
| `FinalBakeTimeInMinutes` | integer | body | range 0..1440; model default `0` | The amount of time that AppConfig monitored for alarms before considering the deployment to be complete and no longer eligible for automatic rollback. |
| `ReplicateTo` | [ReplicateTo](shapes-1.md#replicateto) | body |  | Save the deployment strategy to a Systems Manager (SSM) document. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `GetDeploymentStrategy`, lines 5252-5267 of the model file, verbatim): To retrieve details of a deployment strategy

```json
          {
            "title": "To retrieve details of a deployment strategy",
            "documentation": "The following get-deployment-strategy example lists the details of the specified deployment strategy.",
            "input": {
              "DeploymentStrategyId": "1225qzk"
            },
            "output": {
              "Id": "1225qzk",
              "Name": "Example-Deployment",
              "DeploymentDurationInMinutes": 15,
              "GrowthType": "LINEAR",
              "GrowthFactor": 25,
              "FinalBakeTimeInMinutes": 0,
              "ReplicateTo": "SSM_DOCUMENT"
            }
          }
```

### `GetEnvironment`

- Retrieves information about an environment. An environment is a deployment group of AppConfig applications, such as applications in a `Production` environment or in an `EU_Region` environment. Each configuration deployment targets an environment. You can enable one or more Amazon CloudWatch alarms for an environment. If an alarm is triggered during a deployment, AppConfig roles back the configuration.
- HTTP: `GET /applications/{ApplicationId}/environments/{EnvironmentId}` (success 200)
- CLI: `aws appconfig get-environment`
- boto3: `get_environment` (client `appconfig`)
- IAM actions: `appconfig:GetEnvironment`

Request (`GetEnvironmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApplicationId` | string | uri | yes | length 1..64 | The ID of the application that includes the environment you want to get. |
| `EnvironmentId` | string | uri | yes | length 1..64 | The ID of the environment that you want to get. |

Response (`Environment`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ApplicationId` | string | body | pattern `^[a-z0-9]{4,7}$` | The application ID. |
| `Id` | string | body | pattern `^[a-z0-9]{4,7}$` | The environment ID. |
| `Name` | string | body | length 1..64 | The name of the environment. |
| `Description` | string | body | length 0..1024 | The description of the environment. |
| `State` | [EnvironmentState](shapes-1.md#environmentstate) | body |  | The state of the environment. An environment can be in one of the following states: `READY_FOR_DEPLOYMENT`, `DEPLOYING`, `ROLLING_BACK`, or `ROLLED_BACK` |
| `Monitors` | list<[Monitor](shapes-1.md#monitor)> | body | length 0..5 | Amazon CloudWatch alarms monitored during the deployment. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `GetEnvironment`, lines 5314-5327 of the model file, verbatim): To retrieve environment details

```json
          {
            "title": "To retrieve environment details",
            "documentation": "The following get-environment example returns the details and state of the specified environment.",
            "input": {
              "ApplicationId": "339ohji",
              "EnvironmentId": "54j1r29"
            },
            "output": {
              "ApplicationId": "339ohji",
              "Id": "54j1r29",
              "Name": "Example-Environment",
              "State": "READY_FOR_DEPLOYMENT"
            }
          }
```

### `GetExperimentDefinition`

- Retrieves information about an experiment definition.
- HTTP: `GET /applications/{ApplicationIdentifier}/experimentdefinitions/{ExperimentDefinitionIdentifier}` (success 200)
- CLI: `aws appconfig get-experiment-definition`
- boto3: `get_experiment_definition` (client `appconfig`)
- IAM actions: `appconfig:GetExperimentDefinition`
- Read-only

Request (`GetExperimentDefinitionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApplicationIdentifier` | string | uri | yes | length 1..2048 | The application ID or name. |
| `ExperimentDefinitionIdentifier` | string | uri | yes | length 1..2048 | The experiment definition ID or name. |

Response (`ExperimentDefinition`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ApplicationId` | string | body | pattern `^[a-z0-9]{4,7}$` | The application ID. |
| `Id` | string | body | pattern `^[a-z0-9]{4,7}$` | The experiment definition ID. |
| `Name` | string | body | length 1..64 | The name of the experiment definition. |
| `Hypothesis` | string | body | length 0..1024 | The hypothesis that the experiment is designed to validate. |
| `Status` | [ExperimentDefinitionStatus](shapes-1.md#experimentdefinitionstatus) | body |  | The current status of the experiment definition. Valid values: `ACTIVE`, `IDLE`, `ARCHIVED`. |
| `ConfigurationProfileId` | string | body | pattern `^[a-z0-9]{4,7}$` | The configuration profile ID associated with the experiment. |
| `EnvironmentId` | string | body | pattern `^[a-z0-9]{4,7}$` | The environment ID where the experiment runs. |
| `FlagKey` | string | body | pattern `^[a-z][a-zA-Z0-9_-]{1,64}$` | The key of the feature flag used by the experiment. |
| `AudienceRule` | string | body | length 1..16384 | The rule that defines which users are eligible to be assigned to treatments. |
| `AudienceDescription` | string | body | length 0..1024 | A description of the intended audience for the experiment. |
| `LaunchCriteria` | string | body | length 0..1024 | The conditions under which the winning treatment should be launched. |
| `Treatments` | list<[Treatment](shapes-1.md#treatment)> | body | length 1..5 | The list of treatments defined for the experiment. |
| `Control` | [Treatment](shapes-1.md#treatment) | body |  | The control treatment used as the baseline for comparison. |
| `CreatedAt` | timestamp | body |  | The date and time the experiment definition was created, in ISO 8601 format. |
| `UpdatedAt` | timestamp | body |  | The date and time the experiment definition was last updated, in ISO 8601 format. |
| `KmsKeyIdentifier` | string | body | length 1..2048 | The Amazon Resource Name (ARN) of the KMS key used to encrypt experiment data. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `GetExperimentDefinition`, lines 5419-5454 of the model file, verbatim): To get an experiment definition

```json
          {
            "title": "To get an experiment definition",
            "documentation": "The following GetExperimentDefinition example retrieves the details of an experiment definition.",
            "input": {
              "ApplicationIdentifier": "339ohji",
              "ExperimentDefinitionIdentifier": "bsxyd7k"
            },
            "output": {
              "ApplicationId": "339ohji",
              "AudienceRule": "(eq $country \"US\")",
              "ConfigurationProfileId": "ur8hx2f",
              "Control": {
                "FlagValue": {
                  "Enabled": false
                },
                "Key": "c",
                "Weight": 50.0
              },
              "CreatedAt": "2026-06-16T17:54:55.847Z",
              "EnvironmentId": "54j1r29",
              "FlagKey": "my-feature-flag",
              "Id": "bsxyd7k",
              "Name": "Example-Experiment-Definition",
              "Status": "IDLE",
              "Treatments": [
                {
                  "FlagValue": {
                    "Enabled": true
                  },
                  "Key": "t1",
                  "Weight": 50.0
                }
              ],
              "UpdatedAt": "2026-06-16T17:57:36Z"
            }
          }
```

### `GetExperimentRun`

- Retrieves information about an experiment run, including its status, start time, and exposure settings.
- HTTP: `GET /applications/{ApplicationIdentifier}/experimentdefinitions/{ExperimentDefinitionIdentifier}/experimentruns/{Run}` (success 200)
- CLI: `aws appconfig get-experiment-run`
- boto3: `get_experiment_run` (client `appconfig`)
- IAM actions: `appconfig:GetExperimentRun`
- Read-only

Request (`GetExperimentRunRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApplicationIdentifier` | string | uri | yes | length 1..2048 | The application ID or name. |
| `ExperimentDefinitionIdentifier` | string | uri | yes | length 1..2048 | The experiment definition ID or name. |
| `Run` | integer | uri | yes | range 1.. | The run number to retrieve. |

Response (`ExperimentRun`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ApplicationId` | string | body | pattern `^[a-z0-9]{4,7}$` | The application ID. |
| `ExperimentDefinitionId` | string | body | pattern `^[a-z0-9]{4,7}$` | The experiment definition ID. |
| `Run` | integer | body | model default `0` | The experiment run number. |
| `Description` | string | body | length 0..1024 | A description of the experiment run. |
| `Status` | [ExperimentRunStatus](shapes-1.md#experimentrunstatus) | body |  | The current status of the experiment run. Valid values: `RUNNING`, `DONE`. |
| `ExposurePercentage` | float | body | range 0.0..100.0 | The percentage of the target audience exposed to treatments. |
| `TreatmentOverrides` | [TreatmentOverrides](shapes-1.md#treatmentoverrides) | body |  | Treatment assignment overrides that assign specific entity IDs to treatments. |
| `Result` | [ExperimentRunResult](shapes-1.md#experimentrunresult) | body |  | The result of the experiment run, including the executive summary and launch decision rationale. |
| `StartedAt` | timestamp | body |  | The date and time the experiment run started, in ISO 8601 format. |
| `UpdatedAt` | timestamp | body |  | The date and time the experiment run was last updated, in ISO 8601 format. |
| `EndedAt` | timestamp | body |  | The date and time the experiment run ended, in ISO 8601 format. |
| `ExperimentDefinitionSnapshot` | [ExperimentDefinitionSnapshot](shapes-1.md#experimentdefinitionsnapshot) | body |  | A snapshot of the experiment definition at the time the run was started. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `GetExperimentRun`, lines 5510-5552 of the model file, verbatim): To get an experiment run

```json
          {
            "title": "To get an experiment run",
            "documentation": "The following GetExperimentRun example retrieves the details of an experiment run.",
            "input": {
              "ApplicationIdentifier": "339ohji",
              "ExperimentDefinitionIdentifier": "bsxyd7k",
              "Run": 1
            },
            "output": {
              "ApplicationId": "339ohji",
              "ExperimentDefinitionId": "bsxyd7k",
              "ExperimentDefinitionSnapshot": {
                "ApplicationId": "339ohji",
                "AudienceRule": "(eq $country \"US\")",
                "ConfigurationProfileId": "ur8hx2f",
                "Control": {
                  "FlagValue": {
                    "Enabled": false
                  },
                  "Key": "c",
                  "Weight": 50.0
                },
                "EnvironmentId": "54j1r29",
                "FlagKey": "my-feature-flag",
                "Id": "bsxyd7k",
                "Name": "Example-Experiment-Definition",
                "Treatments": [
                  {
                    "FlagValue": {
                      "Enabled": true
                    },
                    "Key": "t1",
                    "Weight": 50.0
                  }
                ]
              },
              "ExposurePercentage": 50.0,
              "Run": 1,
              "StartedAt": "2026-06-16T17:57:10.046Z",
              "Status": "RUNNING",
              "UpdatedAt": "2026-06-16T17:57:10.567Z"
            }
          }
```

### `GetExtension`

- Returns information about an AppConfig extension.
- HTTP: `GET /extensions/{ExtensionIdentifier}` (success 200)
- CLI: `aws appconfig get-extension`
- boto3: `get_extension` (client `appconfig`)
- IAM actions: `appconfig:GetExtension`

Request (`GetExtensionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ExtensionIdentifier` | string | uri | yes | length 1..2048 | The name, the ID, or the Amazon Resource Name (ARN) of the extension. |
| `VersionNumber` | integer | query `version_number` | no |  | The extension version number. If no version number was defined, AppConfig uses the highest version. |

Response (`Extension`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | body | pattern `^[a-z0-9]{4,7}$` | The system-generated ID of the extension. |
| `Name` | string | body | length 1..64 | The extension name. |
| `VersionNumber` | integer | body | model default `0` | The extension version number. |
| `Arn` | string | body | length 20..2048; pattern `^arn:(aws[a-zA-Z-]*)?:[a-z]+:((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1})?:(\d{12})?:[a-zA-Z0-9-_/:.]+$` | The system-generated Amazon Resource Name (ARN) for the extension. |
| `Description` | string | body | length 0..1024 | Information about the extension. |
| `Actions` | map<[ActionPoint](shapes-1.md#actionpoint), list<[Action](shapes-1.md#action)>> | body | length 1..5 | The actions defined in the extension. |
| `Parameters` | map<string, [Parameter](shapes-1.md#parameter)> | body | length 1..10 | The parameters accepted by the extension. You specify parameter values when you associate the extension to an AppConfig resource by using the `CreateExtensionAssociation` API action. For Lambda extension actions, these parameters are included in the Lambda request object. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetExtensionAssociation`

- Returns information about an AppConfig extension association. For more information about extensions and associations, see [Extending workflows](https://docs.aws.amazon.com/appconfig/latest/userguide/working-with-appconfig-extensions.html) in the AppConfig User Guide.
- HTTP: `GET /extensionassociations/{ExtensionAssociationId}` (success 200)
- CLI: `aws appconfig get-extension-association`
- boto3: `get_extension_association` (client `appconfig`)
- IAM actions: `appconfig:GetExtensionAssociation`

Request (`GetExtensionAssociationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ExtensionAssociationId` | string | uri | yes | pattern `^[a-z0-9]{4,7}$` | The extension association ID to get. |

Response (`ExtensionAssociation`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | body | length 1..2048 | The system-generated ID for the association. |
| `ExtensionArn` | string | body | length 20..2048; pattern `^arn:(aws[a-zA-Z-]*)?:[a-z]+:((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1})?:(\d{12})?:[a-zA-Z0-9-_/:.]+$` | The ARN of the extension defined in the association. |
| `ResourceArn` | string | body | length 20..2048; pattern `^arn:(aws[a-zA-Z-]*)?:[a-z]+:((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1})?:(\d{12})?:[a-zA-Z0-9-_/:.]+$` | The ARNs of applications, configuration profiles, or environments defined in the association. |
| `Arn` | string | body | length 20..2048; pattern `^arn:(aws[a-zA-Z-]*)?:[a-z]+:((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1})?:(\d{12})?:[a-zA-Z0-9-_/:.]+$` | The system-generated Amazon Resource Name (ARN) for the extension. |
| `Parameters` | map<string, string> | body | length 0..10 | The parameter names and values defined in the association. |
| `ExtensionVersionNumber` | integer | body | model default `0` | The version number for the extension defined in the association. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetHostedConfigurationVersion`

- Retrieves information about a specific configuration version.
- HTTP: `GET /applications/{ApplicationId}/configurationprofiles/{ConfigurationProfileId}/hostedconfigurationversions/{VersionNumber}` (success 200)
- CLI: `aws appconfig get-hosted-configuration-version`
- boto3: `get_hosted_configuration_version` (client `appconfig`)
- IAM actions: `appconfig:GetHostedConfigurationVersion`

Request (`GetHostedConfigurationVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApplicationId` | string | uri | yes | length 1..64 | The application ID. |
| `ConfigurationProfileId` | string | uri | yes | length 1..128 | The configuration profile ID. |
| `VersionNumber` | integer | uri | yes |  | The version. |

Response (`HostedConfigurationVersion`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ApplicationId` | string | header `Application-Id` | pattern `^[a-z0-9]{4,7}$` | The application ID. |
| `ConfigurationProfileId` | string | header `Configuration-Profile-Id` | pattern `^[a-z0-9]{4,7}$` | The configuration profile ID. |
| `VersionNumber` | integer | header `Version-Number` | model default `0` | The configuration version. |
| `Description` | string | header `Description` | length 0..1024 | A description of the configuration. |
| `Content` | blob | payload | sensitive | The content of the configuration or the configuration data. |
| `ContentType` | string | header `Content-Type` | length 1..255 | A standard MIME type describing the format of the configuration content. For more information, see [Content-Type](https://www.w3.org/Protocols/rfc2616/rfc2616-sec14.html#sec14.17). |
| `VersionLabel` | string | header `VersionLabel` | length 1..64; pattern `[^0-9]` | A user-defined label for an AppConfig hosted configuration version. |
| `KmsKeyArn` | string | header `KmsKeyArn` | length 20..2048; pattern `^arn:(aws[a-zA-Z-]*)?:[a-z]+:((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1})?:(\d{12})?:[a-zA-Z0-9-_/:.]+$` | The Amazon Resource Name of the Key Management Service key that was used to encrypt this specific version of the configuration data in the AppConfig hosted configuration store. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `GetHostedConfigurationVersion`, lines 5712-5726 of the model file, verbatim): To retrieve hosted configuration details

```json
          {
            "title": "To retrieve hosted configuration details",
            "documentation": "The following get-hosted-configuration-version example retrieves the configuration details of the AWS AppConfig hosted configuration.",
            "input": {
              "ApplicationId": "339ohji",
              "ConfigurationProfileId": "ur8hx2f",
              "VersionNumber": 1
            },
            "output": {
              "ApplicationId": "339ohji",
              "ConfigurationProfileId": "ur8hx2f",
              "VersionNumber": 1,
              "ContentType": "application/json"
            }
          }
```

### `ListApplications`

- Lists all applications in your Amazon Web Services account.
- HTTP: `GET /applications` (success 200)
- CLI: `aws appconfig list-applications`
- boto3: `list_applications` (client `appconfig`)
- IAM actions: `appconfig:ListApplications`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Items`, pageSize `MaxResults`

Request (`ListApplicationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `max_results` | no | range 1..50 | The maximum number of items to return for this call. The call also returns a token that you can specify in a subsequent call to get the next set of results. |
| `NextToken` | string | query `next_token` | no | length 1..2048 | A token to start the list. Next token is a pagination token generated by AppConfig to describe what page the previous List call ended on. For the first List request, the nextToken should not be set. On subsequent calls, the nextToken parameter should be set to the previous responses nextToken value. Use this token to get the next set of results. |

Response (`Applications`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Items` | list<[Application](shapes-1.md#application)> | body |  | The elements from this collection. |
| `NextToken` | string | body | length 1..2048 | The token for the next set of items to return. Use this token to get the next set of results. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerException`](shapes-1.md#internalserverexception)

Example from the model (`smithy.api#examples` of `ListApplications`, lines 6051-6067 of the model file, verbatim): To list the available applications

```json
          {
            "title": "To list the available applications",
            "documentation": "The following list-applications example lists the available applications in your AWS account.",
            "output": {
              "Items": [
                {
                  "Id": "339ohji",
                  "Name": "test-application",
                  "Description": "An application used for creating an example."
                },
                {
                  "Id": "rwalwu7",
                  "Name": "Test-Application"
                }
              ]
            }
          }
```

### `ListConfigurationProfiles`

- Lists the configuration profiles for an application.
- HTTP: `GET /applications/{ApplicationId}/configurationprofiles` (success 200)
- CLI: `aws appconfig list-configuration-profiles`
- boto3: `list_configuration_profiles` (client `appconfig`)
- IAM actions: `appconfig:ListConfigurationProfiles`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Items`, pageSize `MaxResults`

Request (`ListConfigurationProfilesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApplicationId` | string | uri | yes | length 1..64 | The application ID. |
| `MaxResults` | integer | query `max_results` | no | range 1..50 | The maximum number of items to return for this call. The call also returns a token that you can specify in a subsequent call to get the next set of results. |
| `NextToken` | string | query `next_token` | no | length 1..2048 | A token to start the list. Use this token to get the next set of results. |
| `Type` | string | query `type` | no | pattern `^[a-zA-Z0-9\.\-]+$` | A filter based on the type of configurations that the configuration profile contains. A configuration can be a feature flag or a freeform configuration. |

Response (`ConfigurationProfiles`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Items` | list<[ConfigurationProfileSummary](shapes-1.md#configurationprofilesummary)> | body |  | The elements from this collection. |
| `NextToken` | string | body | length 1..2048 | The token for the next set of items to return. Use this token to get the next set of results. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `ListConfigurationProfiles`, lines 6126-6142 of the model file, verbatim): To list the available configuration profiles

```json
          {
            "title": "To list the available configuration profiles",
            "documentation": "The following list-configuration-profiles example lists the available configuration profiles for the specified application.",
            "input": {
              "ApplicationId": "339ohji"
            },
            "output": {
              "Items": [
                {
                  "ApplicationId": "339ohji",
                  "Id": "ur8hx2f",
                  "Name": "Example-Configuration-Profile",
                  "LocationUri": "ssm-parameter://Example-Parameter"
                }
              ]
            }
          }
```

### `ListDeploymentStrategies`

- Lists deployment strategies.
- HTTP: `GET /deploymentstrategies` (success 200)
- CLI: `aws appconfig list-deployment-strategies`
- boto3: `list_deployment_strategies` (client `appconfig`)
- IAM actions: `appconfig:ListDeploymentStrategies`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Items`, pageSize `MaxResults`

Request (`ListDeploymentStrategiesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `max_results` | no | range 1..50 | The maximum number of items to return for this call. The call also returns a token that you can specify in a subsequent call to get the next set of results. |
| `NextToken` | string | query `next_token` | no | length 1..2048 | A token to start the list. Use this token to get the next set of results. |

Response (`DeploymentStrategies`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Items` | list<[DeploymentStrategy](shapes-1.md#deploymentstrategy)> | body |  | The elements from this collection. |
| `NextToken` | string | body | length 1..2048 | The token for the next set of items to return. Use this token to get the next set of results. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerException`](shapes-1.md#internalserverexception)

Example from the model (`smithy.api#examples` of `ListDeploymentStrategies`, lines 6213-6229 of the model file, verbatim): To list the available deployment strategies

```json
          {
            "title": "To list the available deployment strategies",
            "documentation": "The following list-deployment-strategies example lists the available deployment strategies in your AWS account.",
            "output": {
              "Items": [
                {
                  "Id": "1225qzk",
                  "Name": "Example-Deployment",
                  "DeploymentDurationInMinutes": 15,
                  "GrowthType": "LINEAR",
                  "GrowthFactor": 25,
                  "FinalBakeTimeInMinutes": 0,
                  "ReplicateTo": "SSM_DOCUMENT"
                }
              ]
            }
          }
```

### `ListDeployments`

- Lists the deployments for an environment in descending deployment number order.
- HTTP: `GET /applications/{ApplicationId}/environments/{EnvironmentId}/deployments` (success 200)
- CLI: `aws appconfig list-deployments`
- boto3: `list_deployments` (client `appconfig`)
- IAM actions: `appconfig:ListDeployments`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Items`, pageSize `MaxResults`

Request (`ListDeploymentsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApplicationId` | string | uri | yes | length 1..64 | The application ID. |
| `EnvironmentId` | string | uri | yes | length 1..64 | The environment ID. |
| `MaxResults` | integer | query `max_results` | no | range 1..50 | The maximum number of items that may be returned for this call. If there are items that have not yet been returned, the response will include a non-null `NextToken` that you can provide in a subsequent call to get the next set of results. |
| `NextToken` | string | query `next_token` | no | length 1..2048 | The token returned by a prior call to this operation indicating the next set of results to be returned. If not specified, the operation will return the first set of results. |

Response (`Deployments`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Items` | list<[DeploymentSummary](shapes-1.md#deploymentsummary)> | body |  | The elements from this collection. |
| `NextToken` | string | body | length 1..2048 | The token for the next set of items to return. Use this token to get the next set of results. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/appconfig/service/2019-10-09/appconfig-2019-10-09.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: the operation `GetConfiguration` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This API has been deprecated in favor of the GetLatestConfiguration API used in conjunction with StartConfigurationSession.").
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_appconfig.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/appconfig/2019-10-09/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Corrected from the official docs: the model documentation of `DeleteConfigurationProfileRequest.DeletionProtectionCheck` says "... has called either GetLatestConfiguration or for the configuration profile ..."; the pinned model has no operation name at that place (only the two spaces around it remain), so the sentence names no API there; the API Reference page has the names, as links to the operation pages. The AWS AppConfig API Reference (DeleteConfigurationProfile) (https://docs.aws.amazon.com/appconfig/2019-10-09/APIReference/API_DeleteConfigurationProfile.html, retrieved 2026-12-17) states "Deletion protection prevents a user from deleting a configuration profile if your application has called either [GetLatestConfiguration](https://docs.aws.amazon.com/appconfig/2019-10-09/APIReference/API_appconfigdata_GetLatestConfiguration.html) or GetConfiguration for the configuration profile during the specified interval.". The table shows the corrected text "A parameter to configure deletion protection. Deletion protection prevents a user from deleting a configuration profile if your application has called either [GetLatestConfiguration](https://docs.aws.amazon.com/appconfig/2019-10-09/APIReference/API_appconfigdata_GetLatestConfiguration.html) or [GetConfiguration](https://docs.aws.amazon.com/appconfig/2019-10-09/APIReference/API_GetConfiguration.html) for the configuration profile during the specified interval.<br>This parameter supports the following values:<br>- `BYPASS`: Instructs AppConfig to bypass the deletion protection check and delete a configuration profile even if deletion protection would have otherwise prevented it.<br>- `APPLY`: Instructs the deletion protection check to run, even if deletion protection is disabled at the account level. `APPLY` also forces the deletion protection check to run against resources created in the past hour, which are normally excluded from deletion protection checks.<br>- `ACCOUNT_DEFAULT`: The default setting, which instructs AppConfig to implement the deletion protection value specified in the `UpdateAccountSettings` API." instead of the model text.
- Corrected from the official docs: the model documentation of `DeleteEnvironmentRequest.DeletionProtectionCheck` says "... called either GetLatestConfiguration or in the environment ..."; the pinned model has no operation name at that place (only the two spaces around it remain), so the sentence names no API there; the API Reference page has the names, as links to the operation pages. The AWS AppConfig API Reference (DeleteEnvironment) (https://docs.aws.amazon.com/appconfig/2019-10-09/APIReference/API_DeleteEnvironment.html, retrieved 2026-12-17) states "Deletion protection prevents a user from deleting an environment if your application called either [GetLatestConfiguration](https://docs.aws.amazon.com/appconfig/2019-10-09/APIReference/API_appconfigdata_GetLatestConfiguration.html) or GetConfiguration in the environment during the specified interval.". The table shows the corrected text "A parameter to configure deletion protection. Deletion protection prevents a user from deleting an environment if your application called either [GetLatestConfiguration](https://docs.aws.amazon.com/appconfig/2019-10-09/APIReference/API_appconfigdata_GetLatestConfiguration.html) or [GetConfiguration](https://docs.aws.amazon.com/appconfig/2019-10-09/APIReference/API_GetConfiguration.html) in the environment during the specified interval.<br>This parameter supports the following values:<br>- `BYPASS`: Instructs AppConfig to bypass the deletion protection check and delete a configuration profile even if deletion protection would have otherwise prevented it.<br>- `APPLY`: Instructs the deletion protection check to run, even if deletion protection is disabled at the account level. `APPLY` also forces the deletion protection check to run against resources created in the past hour, which are normally excluded from deletion protection checks.<br>- `ACCOUNT_DEFAULT`: The default setting, which instructs AppConfig to implement the deletion protection value specified in the `UpdateAccountSettings` API." instead of the model text.
- Corrected from the official docs: the model documentation of `AccountSettings.DeletionProtection` says "... has called either GetLatestConfiguration or for the configuration profile or from the environment ..."; the pinned model has no operation name at that place (only the two spaces around it remain), so the sentence names no API there; the API Reference page has the names, as links to the operation pages. The AWS AppConfig API Reference (GetAccountSettings) (https://docs.aws.amazon.com/appconfig/2019-10-09/APIReference/API_GetAccountSettings.html, retrieved 2026-12-17) states "Deletion protection prevents a user from deleting a configuration profile or an environment if AWS AppConfig has called either [GetLatestConfiguration](https://docs.aws.amazon.com/appconfig/2019-10-09/APIReference/API_appconfigdata_GetLatestConfiguration.html) or GetConfiguration for the configuration profile or from the environment during the specified interval.". The table shows the corrected text "A parameter to configure deletion protection. Deletion protection prevents a user from deleting a configuration profile or an environment if AppConfig has called either [GetLatestConfiguration](https://docs.aws.amazon.com/appconfig/2019-10-09/APIReference/API_appconfigdata_GetLatestConfiguration.html) or [GetConfiguration](https://docs.aws.amazon.com/appconfig/2019-10-09/APIReference/API_GetConfiguration.html) for the configuration profile or from the environment during the specified interval. The default interval for `ProtectionPeriodInMinutes` is 60." instead of the model text.
- Source: https://docs.aws.amazon.com/cli/latest/reference/appconfig/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
