---
source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/codepipeline/service/2015-07-09/codepipeline-2015-07-09.json
---

# AWS CodePipeline data types (codepipeline) (part 1/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `codepipeline`.

Snippet taken from https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/codepipeline/service/2015-07-09/codepipeline-2015-07-09.json#L1601-L1611 (shape `ArtifactLocationType`, lines 1601-1611 of the model file, verbatim):

```json
    "com.amazonaws.codepipeline#ArtifactLocationType": {
      "type": "enum",
      "members": {
        "S3": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "S3"
          }
        }
      }
    },
```

## Options / Props

### AWSSessionCredentials

- Kind: structure
- Represents an Amazon Web Services session credentials object. These credentials are temporary credentials that are issued by Amazon Web Services Secure Token Service (STS). They can be used to access input and output artifacts in the S3 bucket used to store artifact for the pipeline in CodePipeline.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accessKeyId` | string | yes | sensitive | The access key for the session. |
| `secretAccessKey` | string | yes | sensitive | The secret access key for the session. |
| `sessionToken` | string | yes | sensitive | The token for the session. |

### ActionCategory

- Kind: enum

| Value | Description |
|---|---|
| `Source` |  |
| `Build` |  |
| `Deploy` |  |
| `Test` |  |
| `Invoke` |  |
| `Approval` |  |
| `Compute` |  |

### ActionConfiguration

- Kind: structure
- Represents information about an action configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `configuration` | map<string, string> | no |  | The configuration data for the action. |

### ActionConfigurationProperty

- Kind: structure
- Represents information about an action configuration property.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..50 | The name of the action configuration property. |
| `required` | boolean | yes | model default `false` | Whether the configuration property is a required value. |
| `key` | boolean | yes | model default `false` | Whether the configuration property is a key. |
| `secret` | boolean | yes | model default `false` | Whether the configuration property is secret. Secrets are hidden from all calls except for `GetJobDetails`, `GetThirdPartyJobDetails`, `PollForJobs`, and `PollForThirdPartyJobs`.<br>When updating a pipeline, passing \* \* \* \* \* without changing any other values of the action preserves the previous value of the secret. |
| `queryable` | boolean | no | model default `false` | Indicates that the property is used with `PollForJobs`. When creating a custom action, an action can have up to one queryable property. If it has one, that property must be both required and not secret.<br>If you create a pipeline with a custom action type, and that custom action contains a queryable property, the value for that configuration property is subject to other restrictions. The value must be less than or equal to twenty (20) characters. The value can contain only alphanumeric characters, underscores, and hyphens. |
| `description` | string | no | length 1..160 | The description of the action configuration property that is displayed to users. |
| `type` | [ActionConfigurationPropertyType](shapes-1.md#actionconfigurationpropertytype) | no |  | The type of the configuration property. |

### ActionConfigurationPropertyType

- Kind: enum

| Value | Description |
|---|---|
| `String` |  |
| `Number` |  |
| `Boolean` |  |

### ActionContext

- Kind: structure
- Represents the context of an action in the stage of a pipeline to a job worker.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..100; pattern `^[A-Za-z0-9.@\-_]+$` | The name of the action in the context of a job. |
| `actionExecutionId` | string | no |  | The system-generated unique ID that corresponds to an action's execution. |

### ActionDeclaration

- Kind: structure
- Represents information about an action declaration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^[A-Za-z0-9.@\-_]+$` | The action declaration's name. |
| `actionTypeId` | [ActionTypeId](shapes-1.md#actiontypeid) | yes |  | Specifies the action type and the provider of the action. |
| `runOrder` | integer | no | range 1..999 | The order in which actions are run. |
| `configuration` | map<string, string> | no |  | The action's configuration. These are key-value pairs that specify input values for an action. For more information, see [Action Structure Requirements in CodePipeline](https://docs.aws.amazon.com/codepipeline/latest/userguide/reference-pipeline-structure.html#action-requirements). For the list of configuration properties for the CloudFormation action type in CodePipeline, see [Configuration Properties Reference](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/continuous-delivery-codepipeline-action-reference.html) in the CloudFormation User Guide. For template snippets with examples, see [Using Parameter Override Functions with CodePipeline Pipelines](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/continuous-delivery-codepipeline-parameter-override-functions.html) in the CloudFormation User Guide.<br>The values can be represented in either JSON or YAML format. For example, the JSON configuration item format is as follows:<br>JSON:<br>`"Configuration" : { Key : Value },` |
| `commands` | list<string> | no | length 1..50 | The shell commands to run with your compute action in CodePipeline. All commands are supported except multi-line formats. While CodeBuild logs and permissions are used, you do not need to create any resources in CodeBuild.<br>Note:<br>Using compute time for this action will incur separate charges in CodeBuild. |
| `outputArtifacts` | list<[OutputArtifact](shapes-1.md#outputartifact)> | no |  | The name or ID of the result of the action declaration, such as a test or build artifact. |
| `inputArtifacts` | list<[InputArtifact](shapes-1.md#inputartifact)> | no |  | The name or ID of the artifact consumed by the action, such as a test or build artifact. |
| `outputVariables` | list<string> | no | length 1..15 | The list of variables that are to be exported from the compute action. This is specifically CodeBuild environment variables as used for that action. |
| `roleArn` | string | no | length 0..1024; pattern `^arn:aws(-[\w]+)*:iam::[0-9]{12}:role/` | The ARN of the IAM service role that performs the declared action. This is assumed through the roleArn for the pipeline. |
| `region` | string | no | length 4..30 | The action declaration's Amazon Web Services Region, such as us-east-1. |
| `namespace` | string | no | length 1..100; pattern `^[A-Za-z0-9@\-_]+$` | The variable namespace associated with the action. All variables produced as output by this action fall under this namespace. |
| `timeoutInMinutes` | integer | no | range 5..86400 | A timeout duration in minutes that can be applied against the ActionType’s default timeout value specified in [Quotas for CodePipeline](https://docs.aws.amazon.com/codepipeline/latest/userguide/limits.html). This attribute is available only to the manual approval ActionType. |
| `environmentVariables` | list<[EnvironmentVariable](shapes-1.md#environmentvariable)> | no | length 1..10 | The environment variables for the action. |

### ActionExecution

- Kind: structure
- Represents information about the run of an action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `actionExecutionId` | string | no |  | ID of the workflow action execution in the current stage. Use the GetPipelineState action to retrieve the current action execution details of the current stage.<br>Note:<br>For older executions, this field might be empty. The action execution ID is available for executions run on or after March 2020. |
| `status` | [ActionExecutionStatus](shapes-1.md#actionexecutionstatus) | no |  | The status of the action, or for a completed action, the last status of the action. |
| `summary` | string | no | length 1..2048 | A summary of the run of the action. |
| `lastStatusChange` | timestamp | no |  | The last status change of the action. |
| `token` | string | no |  | The system-generated token used to identify a unique approval request. The token for each open approval request can be obtained using the `GetPipelineState` command. It is used to validate that the approval request corresponding to this token is still valid. |
| `lastUpdatedBy` | string | no |  | The ARN of the user who last changed the pipeline. |
| `externalExecutionId` | string | no | length 1..1500 | The external ID of the run of the action. |
| `externalExecutionUrl` | string | no | length 1..2048 | The URL of a resource external to Amazon Web Services that is used when running the action (for example, an external repository URL). |
| `percentComplete` | integer | no | range 0..100 | A percentage of completeness of the action as it runs. |
| `errorDetails` | [ErrorDetails](shapes-1.md#errordetails) | no |  | The details of an error returned by a URL external to Amazon Web Services. |
| `logStreamARN` | string | no | length 1..250 | The Amazon Resource Name (ARN) of the log stream for the action compute. |

### ActionExecutionInput

- Kind: structure
- Input information used for an action execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `actionTypeId` | [ActionTypeId](shapes-1.md#actiontypeid) | no |  |  |
| `configuration` | map<string, string> | no |  | Configuration data for an action execution. |
| `resolvedConfiguration` | map<string, string> | no |  | Configuration data for an action execution with all variable references replaced with their real values for the execution. |
| `roleArn` | string | no | length 0..1024; pattern `^arn:aws(-[\w]+)*:iam::[0-9]{12}:role/` | The ARN of the IAM service role that performs the declared action. This is assumed through the roleArn for the pipeline. |
| `region` | string | no | length 4..30 | The Amazon Web Services Region for the action, such as us-east-1. |
| `inputArtifacts` | list<[ArtifactDetail](shapes-1.md#artifactdetail)> | no |  | Details of input artifacts of the action that correspond to the action execution. |
| `namespace` | string | no | length 1..100; pattern `^[A-Za-z0-9@\-_]+$` | The variable namespace associated with the action. All variables produced as output by this action fall under this namespace. |

### ActionExecutionNotFoundException

- Kind: structure (error, client)
- The action execution was not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..5000 |  |

### ActionExecutionOutput

- Kind: structure
- Output details listed for an action execution, such as the action execution result.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `outputArtifacts` | list<[ArtifactDetail](shapes-1.md#artifactdetail)> | no |  | Details of output artifacts of the action that correspond to the action execution. |
| `executionResult` | [ActionExecutionResult](shapes-1.md#actionexecutionresult) | no |  | Execution result information listed in the output details for an action execution. |
| `outputVariables` | map<string, string> | no |  | The outputVariables field shows the key-value pairs that were output as part of that execution. |

### ActionExecutionResult

- Kind: structure
- Execution result information, such as the external execution ID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `externalExecutionId` | string | no |  | The action provider's external ID for the action execution. |
| `externalExecutionSummary` | string | no |  | The action provider's summary for the action execution. |
| `externalExecutionUrl` | string | no | length 1..2048 | The deepest external link to the external resource (for example, a repository URL or deployment endpoint) that is used when running the action. |
| `errorDetails` | [ErrorDetails](shapes-1.md#errordetails) | no |  |  |
| `logStreamARN` | string | no | length 1..250 | The Amazon Resource Name (ARN) of the log stream for the action compute. |

### ActionExecutionStatus

- Kind: enum

| Value | Description |
|---|---|
| `InProgress` |  |
| `Abandoned` |  |
| `Succeeded` |  |
| `Failed` |  |

### ActionNotFoundException

- Kind: structure (error, client)
- The specified action cannot be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..5000 | The message provided to the user in the event of an exception. |

### ActionOwner

- Kind: enum

| Value | Description |
|---|---|
| `AWS` |  |
| `ThirdParty` |  |
| `Custom` |  |

### ActionRevision

- Kind: structure
- Represents information about the version (or revision) of an action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `revisionId` | string | yes | length 1..1500 | The system-generated unique ID that identifies the revision number of the action. |
| `revisionChangeId` | string | yes | length 1..100 | The unique identifier of the change that set the state to this revision (for example, a deployment ID or timestamp). |
| `created` | timestamp | yes |  | The date and time when the most recent version of the action was created, in timestamp format. |

### ActionState

- Kind: structure
- Represents information about the state of an action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `actionName` | string | no | length 1..100; pattern `^[A-Za-z0-9.@\-_]+$` | The name of the action. |
| `currentRevision` | [ActionRevision](shapes-1.md#actionrevision) | no |  | Represents information about the version (or revision) of an action. |
| `latestExecution` | [ActionExecution](shapes-1.md#actionexecution) | no |  | Represents information about the run of an action. |
| `entityUrl` | string | no | length 1..2048 | A URL link for more information about the state of the action, such as a deployment group details page. |
| `revisionUrl` | string | no | length 1..2048 | A URL link for more information about the revision, such as a commit details page. |

### ActionType

- Kind: structure
- Returns information about the details of an action type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | [ActionTypeId](shapes-1.md#actiontypeid) | yes |  | Represents information about an action type. |
| `settings` | [ActionTypeSettings](shapes-1.md#actiontypesettings) | no |  | The settings for the action type. |
| `actionConfigurationProperties` | list<[ActionConfigurationProperty](shapes-1.md#actionconfigurationproperty)> | no | length 0..10 | The configuration properties for the action type. |
| `inputArtifactDetails` | [ArtifactDetails](shapes-1.md#artifactdetails) | yes |  | The details of the input artifact for the action, such as its commit ID. |
| `outputArtifactDetails` | [ArtifactDetails](shapes-1.md#artifactdetails) | yes |  | The details of the output artifact of the action, such as its commit ID. |

### ActionTypeArtifactDetails

- Kind: structure
- Information about parameters for artifacts associated with the action type, such as the minimum and maximum artifacts allowed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `minimumCount` | integer | yes | range 0..10; model default `0` | The minimum number of artifacts that can be used with the action type. For example, you should specify a minimum and maximum of zero input artifacts for an action type with a category of `source`. |
| `maximumCount` | integer | yes | range 0..10; model default `0` | The maximum number of artifacts that can be used with the actiontype. For example, you should specify a minimum and maximum of zero input artifacts for an action type with a category of `source`. |

### ActionTypeDeclaration

- Kind: structure
- The parameters for the action type definition that are provided when the action type is created or updated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `description` | string | no | length 1..1024 | The description for the action type to be updated. |
| `executor` | [ActionTypeExecutor](shapes-1.md#actiontypeexecutor) | yes |  | Information about the executor for an action type that was created with any supported integration model. |
| `id` | [ActionTypeIdentifier](shapes-1.md#actiontypeidentifier) | yes |  | The action category, owner, provider, and version of the action type to be updated. |
| `inputArtifactDetails` | [ActionTypeArtifactDetails](shapes-1.md#actiontypeartifactdetails) | yes |  | Details for the artifacts, such as application files, to be worked on by the action. For example, the minimum and maximum number of input artifacts allowed. |
| `outputArtifactDetails` | [ActionTypeArtifactDetails](shapes-1.md#actiontypeartifactdetails) | yes |  | Details for the output artifacts, such as a built application, that are the result of the action. For example, the minimum and maximum number of output artifacts allowed. |
| `permissions` | [ActionTypePermissions](shapes-1.md#actiontypepermissions) | no |  | Details identifying the accounts with permissions to use the action type. |
| `properties` | list<[ActionTypeProperty](shapes-1.md#actiontypeproperty)> | no | length 0..10 | The properties of the action type to be updated. |
| `urls` | [ActionTypeUrls](shapes-1.md#actiontypeurls) | no |  | The links associated with the action type to be updated. |

### ActionTypeExecutor

- Kind: structure
- The action engine, or executor, for an action type created for a provider, where the action is to be used by customers of the provider. The action engine is associated with the model used to create and update the action, such as the Lambda integration model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `configuration` | [ExecutorConfiguration](shapes-1.md#executorconfiguration) | yes |  | The action configuration properties for the action type. These properties are specified in the action definition when the action type is created. |
| `type` | [ExecutorType](shapes-1.md#executortype) | yes |  | The integration model used to create and update the action type, `Lambda` or `JobWorker`. |
| `policyStatementsTemplate` | string | no | length 1..2048 | The policy statement that specifies the permissions in the CodePipeline customer account that are needed to successfully run an action.<br>To grant permission to another account, specify the account ID as the Principal, a domain-style identifier defined by the service, for example `codepipeline.amazonaws.com`.<br>Note:<br>The size of the passed JSON policy document cannot exceed 2048 characters. |
| `jobTimeout` | integer | no | range 60..43200 | The timeout in seconds for the job. An action execution can have multiple jobs. This is the timeout for a single job, not the entire action execution. |

### ActionTypeId

- Kind: structure
- Represents information about an action type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `category` | [ActionCategory](shapes-1.md#actioncategory) | yes |  | A category defines what kind of action can be taken in the stage, and constrains the provider type for the action. Valid categories are limited to one of the following values.<br>- Source<br>- Build<br>- Test<br>- Deploy<br>- Invoke<br>- Approval<br>- Compute |
| `owner` | [ActionOwner](shapes-1.md#actionowner) | yes |  | The creator of the action being called. There are three valid values for the `Owner` field in the action category section within your pipeline structure: `AWS`, `ThirdParty`, and `Custom`. For more information, see [Valid Action Types and Providers in CodePipeline](https://docs.aws.amazon.com/codepipeline/latest/userguide/reference-pipeline-structure.html#actions-valid-providers). |
| `provider` | string | yes | length 1..35; pattern `^[0-9A-Za-z_-]+$` | The provider of the service being called by the action. Valid providers are determined by the action category. For example, an action in the Deploy category type might have a provider of CodeDeploy, which would be specified as `CodeDeploy`. For more information, see [Valid Action Types and Providers in CodePipeline](https://docs.aws.amazon.com/codepipeline/latest/userguide/reference-pipeline-structure.html#actions-valid-providers). |
| `version` | string | yes | length 1..9; pattern `^[0-9A-Za-z_-]+$` | A string that describes the action version. |

### ActionTypeIdentifier

- Kind: structure
- Specifies the category, owner, provider, and version of the action type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `category` | [ActionCategory](shapes-1.md#actioncategory) | yes |  | Defines what kind of action can be taken in the stage, one of the following:<br>- `Source`<br>- `Build`<br>- `Test`<br>- `Deploy`<br>- `Approval`<br>- `Invoke` |
| `owner` | string | yes | pattern `^AWS\|ThirdParty$` | The creator of the action type being called: `AWS` or `ThirdParty`. |
| `provider` | string | yes | length 1..35; pattern `^[0-9A-Za-z_-]+$` | The provider of the action type being called. The provider name is supplied when the action type is created. |
| `version` | string | yes | length 1..9; pattern `^[0-9A-Za-z_-]+$` | A string that describes the action type version. |

### ActionTypeNotFoundException

- Kind: structure (error, client)
- The specified action type cannot be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..5000 | The message provided to the user in the event of an exception. |

### ActionTypePermissions

- Kind: structure
- Details identifying the users with permissions to use the action type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `allowedAccounts` | list<string> | yes | length 1..1000 | A list of Amazon Web Services account IDs with access to use the action type in their pipelines. |

### ActionTypeProperty

- Kind: structure
- Represents information about each property specified in the action configuration, such as the description and key name that display for the customer using the action type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..50 | The property name that is displayed to users. |
| `optional` | boolean | yes | model default `false` | Whether the configuration property is an optional value. |
| `key` | boolean | yes | model default `false` | Whether the configuration property is a key. |
| `noEcho` | boolean | yes | model default `false` | Whether to omit the field value entered by the customer in the log. If `true`, the value is not saved in CloudTrail logs for the action execution. |
| `queryable` | boolean | no | model default `false` | Indicates that the property is used with polling. An action type can have up to one queryable property. If it has one, that property must be both required and not secret. |
| `description` | string | no | length 1..250 | The description of the property that is displayed to users. |

### ActionTypeSettings

- Kind: structure
- Returns information about the settings for an action type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `thirdPartyConfigurationUrl` | string | no | length 1..2048 | The URL of a sign-up page where users can sign up for an external service and perform initial configuration of the action provided by that service. |
| `entityUrlTemplate` | string | no | length 1..2048 | The URL returned to the CodePipeline console that provides a deep link to the resources of the external system, such as the configuration page for a CodeDeploy deployment group. This link is provided as part of the action display in the pipeline. |
| `executionUrlTemplate` | string | no | length 1..2048 | The URL returned to the CodePipeline console that contains a link to the top-level landing page for the external system, such as the console page for CodeDeploy. This link is shown on the pipeline view page in the CodePipeline console and provides a link to the execution entity of the external action. |
| `revisionUrlTemplate` | string | no | length 1..2048 | The URL returned to the CodePipeline console that contains a link to the page where customers can update or change the configuration of the external action. |

### ActionTypeUrls

- Kind: structure
- Returns information about URLs for web pages that display to customers as links on the pipeline view, such as an external configuration page for the action type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `configurationUrl` | string | no | length 1..2048 | The URL returned to the CodePipeline console that contains a link to the page where customers can configure the external action. |
| `entityUrlTemplate` | string | no | length 1..2048 | The URL returned to the CodePipeline console that provides a deep link to the resources of the external system, such as a status page. This link is provided as part of the action display in the pipeline. |
| `executionUrlTemplate` | string | no | length 1..2048 | The link to an execution page for the action type in progress. For example, for a CodeDeploy action, this link is shown on the pipeline view page in the CodePipeline console, and it links to a CodeDeploy status page. |
| `revisionUrlTemplate` | string | no | length 1..2048 | The URL returned to the CodePipeline console that contains a link to the page where customers can update or change the configuration of the external action. |

### ApprovalAlreadyCompletedException

- Kind: structure (error, client)
- The approval action has already been approved or rejected.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..5000 | The message provided to the user in the event of an exception. |

### ApprovalResult

- Kind: structure
- Represents information about the result of an approval request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `summary` | string | yes | length 0..512 | The summary of the current status of the approval request. |
| `status` | [ApprovalStatus](shapes-1.md#approvalstatus) | yes |  | The response submitted by a reviewer assigned to an approval action request. |

### ApprovalStatus

- Kind: enum

| Value | Description |
|---|---|
| `Approved` |  |
| `Rejected` |  |

### Artifact

- Kind: structure
- Artifacts are the files that are worked on by actions in the pipeline. See the action configuration for each action for details about artifact parameters. For example, the S3 source action artifact is a file name (or file path), and the files are generally provided as a ZIP file. Example artifact name: SampleApp_Windows.zip

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]+$` | The artifact's name. |
| `revision` | string | no | length 1..1500 | The artifact's revision ID. Depending on the type of object, this could be a commit ID (GitHub) or a revision ID (Amazon S3). |
| `location` | [ArtifactLocation](shapes-1.md#artifactlocation) | no |  | The location of an artifact. |

### ArtifactDetail

- Kind: structure
- Artifact details for the action execution, such as the artifact location.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]+$` | The artifact object name for the action execution. |
| `s3location` | [S3Location](shapes-1.md#s3location) | no |  | The Amazon S3 artifact location for the action execution. |

### ArtifactDetails

- Kind: structure
- Returns information about the details of an artifact.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `minimumCount` | integer | yes | range 0..5; model default `0` | The minimum number of artifacts allowed for the action type. |
| `maximumCount` | integer | yes | range 0..5; model default `0` | The maximum number of artifacts allowed for the action type. |

### ArtifactLocation

- Kind: structure
- Represents information about the location of an artifact.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [ArtifactLocationType](shapes-1.md#artifactlocationtype) | no |  | The type of artifact in the location. |
| `s3Location` | [S3ArtifactLocation](shapes-1.md#s3artifactlocation) | no |  | The S3 bucket that contains the artifact. |

### ArtifactLocationType

- Kind: enum

| Value | Description |
|---|---|
| `S3` |  |

### ArtifactRevision

- Kind: structure
- Represents revision details of an artifact.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..100; pattern `^[a-zA-Z0-9_\-]+$` | The name of an artifact. This name might be system-generated, such as "MyApp", or defined by the user when an action is created. |
| `revisionId` | string | no | length 1..1500 | The revision ID of the artifact. |
| `revisionChangeIdentifier` | string | no | length 1..100 | An additional identifier for a revision, such as a commit date or, for artifacts stored in Amazon S3 buckets, the ETag value. |
| `revisionSummary` | string | no | length 1..2048 | Summary information about the most recent revision of the artifact. For GitHub and CodeCommit repositories, the commit message. For Amazon S3 buckets or actions, the user-provided content of a `codepipeline-artifact-revision-summary` key specified in the object metadata. |
| `created` | timestamp | no |  | The date and time when the most recent revision of the artifact was created, in timestamp format. |
| `revisionUrl` | string | no | length 1..2048 | The commit ID for the artifact revision. For artifacts stored in GitHub or CodeCommit repositories, the commit ID is linked to a commit details page. |

### ArtifactStore

- Kind: structure
- The S3 bucket where artifacts for the pipeline are stored.<br>Note:<br>You must include either `artifactStore` or `artifactStores` in your pipeline, but you cannot use both. If you create a cross-region action in your pipeline, you must use `artifactStores`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [ArtifactStoreType](shapes-1.md#artifactstoretype) | yes |  | The type of the artifact store, such as S3. |
| `location` | string | yes | length 3..63; pattern `^[a-zA-Z0-9\-\.]+$` | The S3 bucket used for storing the artifacts for a pipeline. You can specify the name of an S3 bucket but not a folder in the bucket. A folder to contain the pipeline artifacts is created for you based on the name of the pipeline. You can use any S3 bucket in the same Amazon Web Services Region as the pipeline to store your pipeline artifacts. |
| `encryptionKey` | [EncryptionKey](shapes-1.md#encryptionkey) | no |  | The encryption key used to encrypt the data in the artifact store, such as an Amazon Web Services Key Management Service key. If this is undefined, the default key for Amazon S3 is used. |

### ArtifactStoreType

- Kind: enum

| Value | Description |
|---|---|
| `S3` |  |

### BeforeEntryConditions

- Kind: structure
- The conditions for making checks for entry to a stage. For more information about conditions, see [Stage conditions](https://docs.aws.amazon.com/codepipeline/latest/userguide/stage-conditions.html) and [How do stage conditions work?](https://docs.aws.amazon.com/codepipeline/latest/userguide/concepts-how-it-works-conditions.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `conditions` | list<[Condition](shapes-1.md#condition)> | yes | length 1..1 | The conditions that are configured as entry conditions. |

### BlockerDeclaration

- Kind: structure
- Reserved for future use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100 | Reserved for future use. |
| `type` | [BlockerType](shapes-1.md#blockertype) | yes |  | Reserved for future use. |

### BlockerType

- Kind: enum

| Value | Description |
|---|---|
| `Schedule` |  |

### ConcurrentModificationException

- Kind: structure (error, client)
- Unable to modify the tag due to a simultaneous update request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..5000 |  |

### ConcurrentPipelineExecutionsLimitExceededException

- Kind: structure (error, client)
- The pipeline has reached the limit for concurrent pipeline executions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..5000 |  |

### Condition

- Kind: structure
- The condition for the stage. A condition is made up of the rules and the result for the condition. For more information about conditions, see [Stage conditions](https://docs.aws.amazon.com/codepipeline/latest/userguide/stage-conditions.html) and [How do stage conditions work?](https://docs.aws.amazon.com/codepipeline/latest/userguide/concepts-how-it-works-conditions.html).. For more information about rules, see the [CodePipeline rule reference](https://docs.aws.amazon.com/codepipeline/latest/userguide/rule-reference.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `result` | [Result](shapes-1.md#result) | no |  | The action to be done when the condition is met. For example, rolling back an execution for a failure condition. |
| `rules` | list<[RuleDeclaration](shapes-1.md#ruledeclaration)> | no | length 1..5 | The rules that make up the condition. |

### ConditionExecution

- Kind: structure
- The run of a condition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [ConditionExecutionStatus](shapes-1.md#conditionexecutionstatus) | no |  | The status of the run for a condition. |
| `summary` | string | no | length 1..2048 | The summary of information about a run for a condition. |
| `lastStatusChange` | timestamp | no |  | The last status change of the condition. |

### ConditionExecutionStatus

- Kind: enum

| Value | Description |
|---|---|
| `InProgress` |  |
| `Failed` |  |
| `Errored` |  |
| `Succeeded` |  |
| `Cancelled` |  |
| `Abandoned` |  |
| `Overridden` |  |

### ConditionNotOverridableException

- Kind: structure (error, client)
- Unable to override because the condition does not allow overrides.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ConditionState

- Kind: structure
- Information about the state of the condition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `latestExecution` | [ConditionExecution](shapes-1.md#conditionexecution) | no |  | The state of the latest run of the rule. |
| `ruleStates` | list<[RuleState](shapes-1.md#rulestate)> | no |  | The state of the rules for the condition. |

### ConditionType

- Kind: enum

| Value | Description |
|---|---|
| `BEFORE_ENTRY` |  |
| `ON_SUCCESS` |  |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- Your request cannot be handled because the pipeline is busy handling ongoing activities. Try again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..5000 |  |

### CurrentRevision

- Kind: structure
- Represents information about a current revision.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `revision` | string | yes | length 1..1500 | The revision ID of the current version of an artifact. |
| `changeIdentifier` | string | yes | length 1..100 | The change identifier for the current revision. |
| `created` | timestamp | no |  | The date and time when the most recent revision of the artifact was created, in timestamp format. |
| `revisionSummary` | string | no | length 1..2048 | The summary of the most recent revision of the artifact. |

### DeployActionExecutionTarget

- Kind: structure
- The target for the deploy action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `targetId` | string | no |  | The ID of the target for the deploy action. |
| `targetType` | string | no |  | The type of target for the deploy action. |
| `status` | string | no |  | The status of the deploy action. |
| `startTime` | timestamp | no |  | The start time for the deploy action. |
| `endTime` | timestamp | no |  | The end time for the deploy action. |
| `events` | list<[DeployTargetEvent](shapes-1.md#deploytargetevent)> | no |  | The lifecycle events for the deploy action. |

### DeployTargetEvent

- Kind: structure
- A lifecycle event for the deploy action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The name of the event for the deploy action. |
| `status` | string | no |  | The status of the event for the deploy action. |
| `startTime` | timestamp | no |  | The start time for the event for the deploy action. |
| `endTime` | timestamp | no |  | The end time for the event for the deploy action. |
| `context` | [DeployTargetEventContext](shapes-1.md#deploytargeteventcontext) | no |  | The context for the event for the deploy action. |

### DeployTargetEventContext

- Kind: structure
- The context for the event for the deploy action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ssmCommandId` | string | no |  | The command ID for the event for the deploy action. |
| `message` | string | no |  | The context message for the event for the deploy action. |

### DuplicatedStopRequestException

- Kind: structure (error, client)
- The pipeline execution is already in a `Stopping` state. If you already chose to stop and wait, you cannot make that request again. You can choose to stop and abandon now, but be aware that this option can lead to failed tasks or out of sequence tasks. If you already chose to stop and abandon, you cannot make that request again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..5000 |  |

### EncryptionKey

- Kind: structure
- Represents information about the key used to encrypt data in the artifact store, such as an Amazon Web Services Key Management Service (Key Management Service) key.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 1..400 | The ID used to identify the key. For an Amazon Web Services KMS key, you can use the key ID, the key ARN, or the alias ARN.<br>Note:<br>Aliases are recognized only in the account that created the KMS key. For cross-account actions, you can only use the key ID or key ARN to identify the key. Cross-account actions involve using the role from the other account (AccountB), so specifying the key ID will use the key from the other account (AccountB). |
| `type` | [EncryptionKeyType](shapes-1.md#encryptionkeytype) | yes |  | The type of encryption key, such as an Amazon Web Services KMS key. When creating or updating a pipeline, the value must be set to 'KMS'. |

### EncryptionKeyType

- Kind: enum

| Value | Description |
|---|---|
| `KMS` |  |

### EnvironmentVariable

- Kind: structure
- The environment variables for the action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..128; pattern `^[A-Za-z0-9_]+$` | The environment variable name in the key-value pair. |
| `value` | string | yes | length 1..2000; pattern `.*` | The environment variable value in the key-value pair. |
| `type` | [EnvironmentVariableType](shapes-1.md#environmentvariabletype) | no |  | Specifies the type of use for the environment variable value. The value can be either `PLAINTEXT` or `SECRETS_MANAGER`. If the value is `SECRETS_MANAGER`, provide the Secrets reference in the EnvironmentVariable value. |

### EnvironmentVariableType

- Kind: enum

| Value | Description |
|---|---|
| `PLAINTEXT` |  |
| `SECRETS_MANAGER` |  |

### ErrorDetails

- Kind: structure
- Represents information about an error in CodePipeline.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | string | no |  | The system ID or number code of the error. |
| `message` | string | no | length 1..5000 | The text of the error message. |

### ExecutionDetails

- Kind: structure
- The details of the actions taken and results produced on an artifact as it passes through stages in the pipeline.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `summary` | string | no | length 1..2048 | The summary of the current status of the actions. |
| `externalExecutionId` | string | no | length 1..1500 | The system-generated unique ID of this action used to identify this job worker in any external systems, such as CodeDeploy. |
| `percentComplete` | integer | no | range 0..100 | The percentage of work completed on the action, represented on a scale of 0 to 100 percent. |

### ExecutionMode

- Kind: enum

| Value | Description |
|---|---|
| `QUEUED` |  |
| `SUPERSEDED` |  |
| `PARALLEL` |  |

### ExecutionType

- Kind: enum

| Value | Description |
|---|---|
| `STANDARD` |  |
| `ROLLBACK` |  |

### ExecutorConfiguration

- Kind: structure
- The action engine, or executor, related to the supported integration model used to create and update the action type. The available executor types are `Lambda` and `JobWorker`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lambdaExecutorConfiguration` | [LambdaExecutorConfiguration](shapes-1.md#lambdaexecutorconfiguration) | no |  | Details about the `Lambda` executor of the action type. |
| `jobWorkerExecutorConfiguration` | [JobWorkerExecutorConfiguration](shapes-1.md#jobworkerexecutorconfiguration) | no |  | Details about the `JobWorker` executor of the action type. |

### ExecutorType

- Kind: enum

| Value | Description |
|---|---|
| `JobWorker` |  |
| `Lambda` |  |

### FailureDetails

- Kind: structure
- Represents information about failure details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [FailureType](shapes-1.md#failuretype) | yes |  | The type of the failure. |
| `message` | string | yes | length 1..5000 | The message about the failure. |
| `externalExecutionId` | string | no | length 1..1500 | The external ID of the run of the action that failed. |

### FailureType

- Kind: enum

| Value | Description |
|---|---|
| `JobFailed` |  |
| `ConfigurationError` |  |
| `PermissionError` |  |
| `RevisionOutOfSync` |  |
| `RevisionUnavailable` |  |
| `SystemUnavailable` |  |

### GitBranchFilterCriteria

- Kind: structure
- The Git repository branches specified as filter criteria to start the pipeline.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `includes` | list<string> | no | length 1..8 | The list of patterns of Git branches that, when a commit is pushed, are to be included as criteria that starts the pipeline. |
| `excludes` | list<string> | no | length 1..8 | The list of patterns of Git branches that, when a commit is pushed, are to be excluded from starting the pipeline. |

### GitConfiguration

- Kind: structure
- A type of trigger configuration for Git-based source actions.<br>Note:<br>You can specify the Git configuration trigger type for all third-party Git-based source actions that are supported by the `CodeStarSourceConnection` action type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourceActionName` | string | yes | length 1..100; pattern `^[A-Za-z0-9.@\-_]+$` | The name of the pipeline source action where the trigger configuration, such as Git tags, is specified. The trigger configuration will start the pipeline upon the specified change only.<br>Note:<br>You can only specify one trigger configuration per source action. |
| `push` | list<[GitPushFilter](shapes-1.md#gitpushfilter)> | no | length 1..3 | The field where the repository event that will start the pipeline, such as pushing Git tags, is specified with details. |
| `pullRequest` | list<[GitPullRequestFilter](shapes-1.md#gitpullrequestfilter)> | no | length 1..3 | The field where the repository event that will start the pipeline is specified as pull requests. |

### GitFilePathFilterCriteria

- Kind: structure
- The Git repository file paths specified as filter criteria to start the pipeline.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `includes` | list<string> | no | length 1..8 | The list of patterns of Git repository file paths that, when a commit is pushed, are to be included as criteria that starts the pipeline. |
| `excludes` | list<string> | no | length 1..8 | The list of patterns of Git repository file paths that, when a commit is pushed, are to be excluded from starting the pipeline. |

### GitPullRequestEventType

- Kind: enum

| Value | Description |
|---|---|
| `OPEN` |  |
| `UPDATED` |  |
| `CLOSED` |  |

### GitPullRequestFilter

- Kind: structure
- The event criteria for the pull request trigger configuration, such as the lists of branches or file paths to include and exclude.<br>The following are valid values for the events for this filter:<br>- CLOSED<br>- OPEN<br>- UPDATED

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `events` | list<[GitPullRequestEventType](shapes-1.md#gitpullrequesteventtype)> | no | length 1..3 | The field that specifies which pull request events to filter on (OPEN, UPDATED, CLOSED) for the trigger configuration. |
| `branches` | [GitBranchFilterCriteria](shapes-1.md#gitbranchfiltercriteria) | no |  | The field that specifies to filter on branches for the pull request trigger configuration. |
| `filePaths` | [GitFilePathFilterCriteria](shapes-1.md#gitfilepathfiltercriteria) | no |  | The field that specifies to filter on file paths for the pull request trigger configuration. |

### GitPushFilter

- Kind: structure
- The event criteria that specify when a specified repository event will start the pipeline for the specified trigger configuration, such as the lists of Git tags to include and exclude.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tags` | [GitTagFilterCriteria](shapes-1.md#gittagfiltercriteria) | no |  | The field that contains the details for the Git tags trigger configuration. |
| `branches` | [GitBranchFilterCriteria](shapes-1.md#gitbranchfiltercriteria) | no |  | The field that specifies to filter on branches for the push trigger configuration. |
| `filePaths` | [GitFilePathFilterCriteria](shapes-1.md#gitfilepathfiltercriteria) | no |  | The field that specifies to filter on file paths for the push trigger configuration. |

### GitTagFilterCriteria

- Kind: structure
- The Git tags specified as filter criteria for whether a Git tag repository event will start the pipeline.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `includes` | list<string> | no | length 1..8 | The list of patterns of Git tags that, when pushed, are to be included as criteria that starts the pipeline. |
| `excludes` | list<string> | no | length 1..8 | The list of patterns of Git tags that, when pushed, are to be excluded from starting the pipeline. |

### InputArtifact

- Kind: structure
- Represents information about an artifact to be worked on, such as a test or build artifact.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]+$` | The name of the artifact to be worked on (for example, "My App").<br>Artifacts are the files that are worked on by actions in the pipeline. See the action configuration for each action for details about artifact parameters. For example, the S3 source action input artifact is a file name (or file path), and the files are generally provided as a ZIP file. Example artifact name: SampleApp_Windows.zip<br>The input artifact of an action must exactly match the output artifact declared in a preceding action, but the input artifact does not have to be the next action in strict sequence from the action that provided the output artifact. Actions in parallel can declare different output artifacts, which are in turn consumed by different following actions. |

### InvalidActionDeclarationException

- Kind: structure (error, client)
- The action declaration was specified in an invalid format.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..5000 | The message provided to the user in the event of an exception. |

### InvalidApprovalTokenException

- Kind: structure (error, client)
- The approval request already received a response or has expired.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..5000 | The message provided to the user in the event of an exception. |

### InvalidArnException

- Kind: structure (error, client)
- The specified resource ARN is invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..5000 |  |

### InvalidBlockerDeclarationException

- Kind: structure (error, client)
- Reserved for future use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..5000 | The message provided to the user in the event of an exception. |

### InvalidClientTokenException

- Kind: structure (error, client)
- The client token was specified in an invalid format

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..5000 | The message provided to the user in the event of an exception. |

### InvalidJobException

- Kind: structure (error, client)
- The job was specified in an invalid format or cannot be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..5000 | The message provided to the user in the event of an exception. |

### InvalidJobStateException

- Kind: structure (error, client)
- The job state was specified in an invalid format.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..5000 | The message provided to the user in the event of an exception. |

### InvalidNextTokenException

- Kind: structure (error, client)
- The next token was specified in an invalid format. Make sure that the next token you provide is the token returned by a previous call.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..5000 | The message provided to the user in the event of an exception. |

### InvalidNonceException

- Kind: structure (error, client)
- The nonce was specified in an invalid format.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..5000 | The message provided to the user in the event of an exception. |

### InvalidStageDeclarationException

- Kind: structure (error, client)
- The stage declaration was specified in an invalid format.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..5000 | The message provided to the user in the event of an exception. |

### InvalidStructureException

- Kind: structure (error, client)
- The structure was specified in an invalid format.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..5000 | The message provided to the user in the event of an exception. |

### InvalidTagsException

- Kind: structure (error, client)
- The specified resource tags are invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..5000 |  |

### InvalidWebhookAuthenticationParametersException

- Kind: structure (error, client)
- The specified authentication type is in an invalid format.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..5000 | The message provided to the user in the event of an exception. |

### InvalidWebhookFilterPatternException

- Kind: structure (error, client)
- The specified event filter rule is in an invalid format.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..5000 | The message provided to the user in the event of an exception. |

### JobNotFoundException

- Kind: structure (error, client)
- The job was specified in an invalid format or cannot be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..5000 | The message provided to the user in the event of an exception. |

### JobStatus

- Kind: enum

| Value | Description |
|---|---|
| `Created` |  |
| `Queued` |  |
| `Dispatched` |  |
| `InProgress` |  |
| `TimedOut` |  |
| `Succeeded` |  |
| `Failed` |  |

### JobWorkerExecutorConfiguration

- Kind: structure
- Details about the polling configuration for the `JobWorker` action engine, or executor.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pollingAccounts` | list<string> | no | length 1..1000 | The accounts in which the job worker is configured and might poll for jobs as part of the action execution. |
| `pollingServicePrincipals` | list<string> | no | length 1..10 | The service Principals in which the job worker is configured and might poll for jobs as part of the action execution. |

### LambdaExecutorConfiguration

- Kind: structure
- Details about the configuration for the `Lambda` action engine, or executor.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lambdaFunctionArn` | string | yes | length 1..140; pattern `^arn:aws(-[\w]+)*:lambda:.+:[0-9]{12}:function:.+$` | The ARN of the Lambda function used by the action engine. |

### LimitExceededException

- Kind: structure (error, client)
- The number of pipelines associated with the Amazon Web Services account has exceeded the limit allowed for the account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..5000 | The message provided to the user in the event of an exception. |

### NotLatestPipelineExecutionException

- Kind: structure (error, client)
- The stage has failed in a later run of the pipeline and the `pipelineExecutionId` associated with the request is out of date.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..5000 | The message provided to the user in the event of an exception. |

### OutputArtifact

- Kind: structure
- Represents information about the output of an action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^[a-zA-Z0-9_\-]+$` | The name of the output of an artifact, such as "My App".<br>The input artifact of an action must exactly match the output artifact declared in a preceding action, but the input artifact does not have to be the next action in strict sequence from the action that provided the output artifact. Actions in parallel can declare different output artifacts, which are in turn consumed by different following actions.<br>Output artifact names must be unique within a pipeline. |
| `files` | list<string> | no | length 1..10 | The files that you want to associate with the output artifact that will be exported from the compute action. |

### OutputVariablesSizeExceededException

- Kind: structure (error, client)
- Exceeded the total size limit for all variables in the pipeline.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..5000 |  |

### PipelineExecutionNotFoundException

- Kind: structure (error, client)
- The pipeline execution was specified in an invalid format or cannot be found, or an execution ID does not belong to the specified pipeline.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..5000 | The message provided to the user in the event of an exception. |

### PipelineExecutionNotStoppableException

- Kind: structure (error, client)
- Unable to stop the pipeline execution. The execution might already be in a `Stopped` state, or it might no longer be in progress.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..5000 |  |

### PipelineExecutionOutdatedException

- Kind: structure (error, client)
- The specified pipeline execution is outdated and cannot be used as a target pipeline execution for rollback.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..5000 |  |

### PipelineExecutionStatus

- Kind: enum

| Value | Description |
|---|---|
| `Cancelled` |  |
| `InProgress` |  |
| `Stopped` |  |
| `Stopping` |  |
| `Succeeded` |  |
| `Superseded` |  |
| `Failed` |  |

### PipelineMetadata

- Kind: structure
- Information about a pipeline.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pipelineArn` | string | no | pattern `^arn:aws(-[\w]+)*:codepipeline:.+:[0-9]{12}:.+$` | The Amazon Resource Name (ARN) of the pipeline. |
| `created` | timestamp | no |  | The date and time the pipeline was created, in timestamp format. |
| `updated` | timestamp | no |  | The date and time the pipeline was last updated, in timestamp format. |
| `pollingDisabledAt` | timestamp | no |  | The date and time that polling for source changes (periodic checks) was stopped for the pipeline, in timestamp format.<br>Important:<br>Pipelines that are inactive for longer than 30 days will have polling disabled for the pipeline. For more information, see [pollingDisabledAt](https://docs.aws.amazon.com/codepipeline/latest/userguide/reference-pipeline-structure.html#metadata.pollingDisabledAt) in the pipeline structure reference. For the steps to migrate your pipeline from polling to event-based change detection, see [Migrate polling pipelines to use event-based change detection](https://docs.aws.amazon.com/codepipeline/latest/userguide/update-change-detection.html).<br>You can migrate (update) a polling pipeline to use event-based change detection. For example, for a pipeline with a CodeCommit source, we recommend you migrate (update) your pipeline to use CloudWatch Events. To learn more, see [Migrate polling pipelines to use event-based change detection](https://docs.aws.amazon.com/codepipeline/latest/userguide/update-change-detection.html) in the CodePipeline User Guide. |

### PipelineNameInUseException

- Kind: structure (error, client)
- The specified pipeline name is already in use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..5000 | The message provided to the user in the event of an exception. |

### PipelineNotFoundException

- Kind: structure (error, client)
- The pipeline was specified in an invalid format or cannot be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..5000 | The message provided to the user in the event of an exception. |

### PipelineRollbackMetadata

- Kind: structure
- The metadata for the stage execution to be rolled back.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `rollbackTargetPipelineExecutionId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The pipeline execution ID to which the stage will be rolled back. |

### PipelineSummary

- Kind: structure
- Returns a summary of a pipeline.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..100; pattern `^[A-Za-z0-9.@\-_]+$` | The name of the pipeline. |
| `version` | integer | no | range 1.. | The version number of the pipeline. |
| `pipelineType` | [PipelineType](shapes-1.md#pipelinetype) | no |  | CodePipeline provides the following pipeline types, which differ in characteristics and price, so that you can tailor your pipeline features and cost to the needs of your applications.<br>- V1 type pipelines have a JSON structure that contains standard pipeline, stage, and action-level parameters.<br>- V2 type pipelines have the same structure as a V1 type, along with additional parameters for release safety and trigger configuration.<br>Important:<br>Including V2 parameters, such as triggers on Git tags, in the pipeline JSON when creating or updating a pipeline will result in the pipeline having the V2 type of pipeline and the associated costs.<br>For information about pricing for CodePipeline, see [Pricing](http://aws.amazon.com/codepipeline/pricing/).<br>For information about which type of pipeline to choose, see [What type of pipeline is right for me?](https://docs.aws.amazon.com/codepipeline/latest/userguide/pipeline-types-planning.html). |
| `executionMode` | [ExecutionMode](shapes-1.md#executionmode) | no |  | The method that the pipeline will use to handle multiple executions. The default mode is SUPERSEDED. |
| `created` | timestamp | no |  | The date and time the pipeline was created, in timestamp format. |
| `updated` | timestamp | no |  | The date and time of the last update to the pipeline, in timestamp format. |

### PipelineTriggerDeclaration

- Kind: structure
- Represents information about the specified trigger configuration, such as the filter criteria and the source stage for the action that contains the trigger.<br>Note:<br>This is only supported for the `CodeStarSourceConnection` action type.<br>Note:<br>When a trigger configuration is specified, default change detection for repository and branch commits is disabled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `providerType` | [PipelineTriggerProviderType](shapes-1.md#pipelinetriggerprovidertype) | yes |  | The source provider for the event, such as connections configured for a repository with Git tags, for the specified trigger configuration. |
| `gitConfiguration` | [GitConfiguration](shapes-1.md#gitconfiguration) | yes |  | Provides the filter criteria and the source stage for the repository event that starts the pipeline, such as Git tags. |

### PipelineTriggerProviderType

- Kind: enum

| Value | Description |
|---|---|
| `CodeStarSourceConnection` |  |

### PipelineType

- Kind: enum

| Value | Description |
|---|---|
| `V1` |  |
| `V2` |  |

### PipelineVariable

- Kind: structure
- A pipeline-level variable used for a pipeline execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..128; pattern `^[A-Za-z0-9@\-_]+$` | The name of a pipeline-level variable. |
| `value` | string | yes | length 1..1000; pattern `.*` | The value of a pipeline-level variable. |

### PipelineVariableDeclaration

- Kind: structure
- A variable declared at the pipeline level.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..128; pattern `^[A-Za-z0-9@\-_]+$` | The name of a pipeline-level variable. |
| `defaultValue` | string | no | length 1..1000; pattern `.*` | The value of a pipeline-level variable. |
| `description` | string | no | length 0..200; pattern `.*` | The description of a pipeline-level variable. It's used to add additional context about the variable, and not being used at time when pipeline executes. |

### PipelineVersionNotFoundException

- Kind: structure (error, client)
- The pipeline version was specified in an invalid format or cannot be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..5000 | The message provided to the user in the event of an exception. |

### RequestFailedException

- Kind: structure (error, client)
- The request failed because of an unknown error, exception, or failure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..5000 |  |

### ResolvedPipelineVariable

- Kind: structure
- A pipeline-level variable used for a pipeline execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The name of a pipeline-level variable. |
| `resolvedValue` | string | no |  | The resolved value of a pipeline-level variable. |

### ResourceNotFoundException

- Kind: structure (error, client)
- The resource was specified in an invalid format.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..5000 | The message provided to the user in the event of an exception. |

### Result

- Kind: enum

| Value | Description |
|---|---|
| `ROLLBACK` |  |
| `FAIL` |  |
| `RETRY` |  |
| `SKIP` |  |

### RetryStageMetadata

- Kind: structure
- The details of a specific automatic retry on stage failure, including the attempt number and trigger.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `autoStageRetryAttempt` | integer | no | range 1.. | The number of attempts for a specific stage with automatic retry on stage failure. One attempt is allowed for automatic stage retry on failure. |
| `manualStageRetryAttempt` | integer | no | range 1.. | The number of attempts for a specific stage where manual retries have been made upon stage failure. |
| `latestRetryTrigger` | [RetryTrigger](shapes-1.md#retrytrigger) | no |  | The latest trigger for a specific stage where manual or automatic retries have been made upon stage failure. |

### RetryTrigger

- Kind: enum

| Value | Description |
|---|---|
| `AutomatedStageRetry` |  |
| `ManualStageRetry` |  |

### RuleCategory

- Kind: enum

| Value | Description |
|---|---|
| `Rule` |  |

### RuleConfigurationProperty

- Kind: structure
- Represents information about a rule configuration property.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..50 | The name of the rule configuration property. |
| `required` | boolean | yes | model default `false` | Whether the configuration property is a required value. |
| `key` | boolean | yes | model default `false` | Whether the configuration property is a key. |
| `secret` | boolean | yes | model default `false` | Whether the configuration property is secret.<br>When updating a pipeline, passing \* \* \* \* \* without changing any other values of the action preserves the previous value of the secret. |
| `queryable` | boolean | no | model default `false` | Indicates whether the property can be queried.<br>If you create a pipeline with a condition and rule, and that rule contains a queryable property, the value for that configuration property is subject to other restrictions. The value must be less than or equal to twenty (20) characters. The value can contain only alphanumeric characters, underscores, and hyphens. |
| `description` | string | no | length 1..160 | The description of the action configuration property that is displayed to users. |
| `type` | [RuleConfigurationPropertyType](shapes-1.md#ruleconfigurationpropertytype) | no |  | The type of the configuration property. |

### RuleConfigurationPropertyType

- Kind: enum

| Value | Description |
|---|---|
| `String` |  |
| `Number` |  |
| `Boolean` |  |

### RuleDeclaration

- Kind: structure
- Represents information about the rule to be created for an associated condition. An example would be creating a new rule for an entry condition, such as a rule that checks for a test result before allowing the run to enter the deployment stage. For more information about conditions, see [Stage conditions](https://docs.aws.amazon.com/codepipeline/latest/userguide/stage-conditions.html) and [How do stage conditions work?](https://docs.aws.amazon.com/codepipeline/latest/userguide/concepts-how-it-works-conditions.html). For more information about rules, see the [CodePipeline rule reference](https://docs.aws.amazon.com/codepipeline/latest/userguide/rule-reference.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^[A-Za-z0-9.@\-_]+$` | The name of the rule that is created for the condition, such as `VariableCheck`. |
| `ruleTypeId` | [RuleTypeId](shapes-1.md#ruletypeid) | yes |  | The ID for the rule type, which is made up of the combined values for category, owner, provider, and version. |
| `configuration` | map<string, string> | no | length 0..200 | The action configuration fields for the rule. |
| `commands` | list<string> | no | length 1..50 | The shell commands to run with your commands rule in CodePipeline. All commands are supported except multi-line formats. While CodeBuild logs and permissions are used, you do not need to create any resources in CodeBuild.<br>Note:<br>Using compute time for this action will incur separate charges in CodeBuild. |
| `inputArtifacts` | list<[InputArtifact](shapes-1.md#inputartifact)> | no |  | The input artifacts fields for the rule, such as specifying an input file for the rule. |
| `roleArn` | string | no | length 0..1024; pattern `^arn:aws(-[\w]+)*:iam::[0-9]{12}:role/` | The pipeline role ARN associated with the rule. |
| `region` | string | no | length 4..30 | The Region for the condition associated with the rule. |
| `timeoutInMinutes` | integer | no | range 5..86400 | The action timeout for the rule. |

### RuleExecution

- Kind: structure
- Represents information about each time a rule is run as part of the pipeline execution for a pipeline configured with conditions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ruleExecutionId` | string | no | length 1..200 | The execution ID for the run of the rule. |
| `status` | [RuleExecutionStatus](shapes-1.md#ruleexecutionstatus) | no |  | The status of the run of the rule, such as FAILED. |
| `summary` | string | no | length 1..2048 | A summary of the run of the rule. |
| `lastStatusChange` | timestamp | no |  | The last status change of the rule. |
| `token` | string | no | length 1..200; pattern `^[a-zA-Z0-9\-\.]+$` | The system-generated token used to identify a unique request. |
| `lastUpdatedBy` | string | no |  | The ARN of the user who last changed the rule. |
| `externalExecutionId` | string | no | length 1..1500 | The external ID of the run of the rule. |
| `externalExecutionUrl` | string | no | length 1..2048 | The URL of a resource external to Amazon Web Services that is used when running the rule (for example, an external repository URL). |
| `errorDetails` | [ErrorDetails](shapes-1.md#errordetails) | no |  |  |

### RuleExecutionOutput

- Kind: structure
- Output details listed for a rule execution, such as the rule execution result.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `executionResult` | [RuleExecutionResult](shapes-1.md#ruleexecutionresult) | no |  | Execution result information listed in the output details for a rule execution. |

### RuleExecutionResult

- Kind: structure
- Execution result information, such as the external execution ID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `externalExecutionId` | string | no |  | The external ID for the rule execution. |
| `externalExecutionSummary` | string | no |  | The external provider summary for the rule execution. |
| `externalExecutionUrl` | string | no | length 1..2048 | The deepest external link to the external resource (for example, a repository URL or deployment endpoint) that is used when running the rule. |
| `errorDetails` | [ErrorDetails](shapes-1.md#errordetails) | no |  |  |

### RuleExecutionStatus

- Kind: enum

| Value | Description |
|---|---|
| `InProgress` |  |
| `Abandoned` |  |
| `Succeeded` |  |
| `Failed` |  |

### RuleOwner

- Kind: enum

| Value | Description |
|---|---|
| `AWS` |  |

### RuleRevision

- Kind: structure
- The change to a rule that creates a revision of the rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `revisionId` | string | yes | length 1..1500 | The system-generated unique ID that identifies the revision number of the rule. |
| `revisionChangeId` | string | yes | length 1..100 | The unique identifier of the change that set the state to this revision (for example, a deployment ID or timestamp). |
| `created` | timestamp | yes |  | The date and time when the most recent version of the rule was created, in timestamp format. |

### RuleState

- Kind: structure
- Returns information about the state of a rule.<br>Note:<br>Values returned in the `revisionId` field indicate the rule revision information, such as the commit ID, for the current state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ruleName` | string | no | length 1..100; pattern `^[A-Za-z0-9.@\-_]+$` | The name of the rule. |
| `currentRevision` | [RuleRevision](shapes-1.md#rulerevision) | no |  | The ID of the current revision of the artifact successfully worked on by the job. |
| `latestExecution` | [RuleExecution](shapes-1.md#ruleexecution) | no |  | Represents information about the latest run of an rule. |
| `entityUrl` | string | no | length 1..2048 | A URL link for more information about the state of the action, such as a details page. |
| `revisionUrl` | string | no | length 1..2048 | A URL link for more information about the revision, such as a commit details page. |

### RuleType

- Kind: structure
- The rule type, which is made up of the combined values for category, owner, provider, and version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | [RuleTypeId](shapes-1.md#ruletypeid) | yes |  | Represents information about a rule type. |
| `settings` | [RuleTypeSettings](shapes-1.md#ruletypesettings) | no |  | Returns information about the settings for a rule type. |
| `ruleConfigurationProperties` | list<[RuleConfigurationProperty](shapes-1.md#ruleconfigurationproperty)> | no | length 0..10 | The configuration properties for the rule type. |
| `inputArtifactDetails` | [ArtifactDetails](shapes-1.md#artifactdetails) | yes |  |  |

### RuleTypeId

- Kind: structure
- The ID for the rule type, which is made up of the combined values for category, owner, provider, and version. For more information about conditions, see [Stage conditions](https://docs.aws.amazon.com/codepipeline/latest/userguide/stage-conditions.html). For more information about rules, see the [CodePipeline rule reference](https://docs.aws.amazon.com/codepipeline/latest/userguide/rule-reference.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `category` | [RuleCategory](shapes-1.md#rulecategory) | yes |  | A category defines what kind of rule can be run in the stage, and constrains the provider type for the rule. The valid category is `Rule`. |
| `owner` | [RuleOwner](shapes-1.md#ruleowner) | no |  | The creator of the rule being called. The valid value for the `Owner` field in the rule category is `AWS`. |
| `provider` | string | yes | length 1..35; pattern `^[0-9A-Za-z_-]+$` | The rule provider, such as the `DeploymentWindow` rule. For a list of rule provider names, see the rules listed in the [CodePipeline rule reference](https://docs.aws.amazon.com/codepipeline/latest/userguide/rule-reference.html). |
| `version` | string | no | length 1..9; pattern `^[0-9A-Za-z_-]+$` | A string that describes the rule version. |

### RuleTypeSettings

- Kind: structure
- Returns information about the settings for a rule type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `thirdPartyConfigurationUrl` | string | no | length 1..2048 | The URL of a sign-up page where users can sign up for an external service and perform initial configuration of the action provided by that service. |
| `entityUrlTemplate` | string | no | length 1..2048 | The URL returned to the CodePipeline console that provides a deep link to the resources of the external system, such as the configuration page for a CodeDeploy deployment group. This link is provided as part of the action display in the pipeline. |
| `executionUrlTemplate` | string | no | length 1..2048 | The URL returned to the CodePipeline console that contains a link to the top-level landing page for the external system, such as the console page for CodeDeploy. This link is shown on the pipeline view page in the CodePipeline console and provides a link to the execution entity of the external action. |
| `revisionUrlTemplate` | string | no | length 1..2048 | The URL returned to the CodePipeline console that contains a link to the page where customers can update or change the configuration of the external action. |

### S3ArtifactLocation

- Kind: structure
- The location of the S3 bucket that contains a revision.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucketName` | string | yes |  | The name of the S3 bucket. |
| `objectKey` | string | yes |  | The key of the object in the S3 bucket, which uniquely identifies the object in the bucket. |

### S3Location

- Kind: structure
- The Amazon S3 artifact location for an action's artifacts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucket` | string | no | length 3..63 | The Amazon S3 artifact bucket for an action's artifacts. |
| `key` | string | no | length 1..100 | The artifact name. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/codepipeline/service/2015-07-09/codepipeline-2015-07-09.json (api-models-aws commit `2db75858fb106a3570a7f936172e785c7b2f12c1`, 2026-12-23).

## Related

- [README](README.md)
