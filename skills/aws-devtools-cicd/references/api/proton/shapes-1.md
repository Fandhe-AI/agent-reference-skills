---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/proton/service/2020-07-20/proton-2020-07-20.json
---

# AWS Proton data types (proton)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `proton`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/proton/service/2020-07-20/proton-2020-07-20.json#L11608-L11621 (shape `TemplateVersionSourceInput`, lines 11608-11621 of the model file, verbatim):

```json
    "com.amazonaws.proton#TemplateVersionSourceInput": {
      "type": "union",
      "members": {
        "s3": {
          "target": "com.amazonaws.proton#S3ObjectSource",
          "traits": {
            "smithy.api#documentation": "<p>An S3 source object that includes the template bundle S3 path and name for a template minor version.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>Template version source data.</p>"
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- There isn't sufficient access for performing this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | sensitive |  |

### AccountSettings

- Kind: structure
- Proton settings that are used for multiple services in the Amazon Web Services account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pipelineServiceRoleArn` | string | no | length 0..2048; pattern `(^$)\|(^arn:(aws\|aws-cn\|aws-us-gov):iam::\d{12}:role/([\w+=,.@-]{1,512}[/:])*([\w+=,.@-]{1,64})$)` | The Amazon Resource Name (ARN) of the service role you want to use for provisioning pipelines. Assumed by Proton for Amazon Web Services-managed provisioning, and by customer-owned automation for self-managed provisioning. |
| `pipelineProvisioningRepository` | [RepositoryBranch](shapes-1.md#repositorybranch) | no |  | The linked repository for pipeline provisioning. Required if you have environments configured for self-managed provisioning with services that include pipelines. A linked repository is a repository that has been registered with Proton. For more information, see CreateRepository. |
| `pipelineCodebuildRoleArn` | string | no | length 0..2048; pattern `(^$)\|(^arn:(aws\|aws-cn\|aws-us-gov):iam::\d{12}:role/([\w+=,.@-]{1,512}[/:])*([\w+=,.@-]{1,64})$)` | The Amazon Resource Name (ARN) of the service role that Proton uses for provisioning pipelines. Proton assumes this role for CodeBuild-based provisioning. |

### CompatibleEnvironmentTemplate

- Kind: structure
- Compatible environment template data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `templateName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The compatible environment template name. |
| `majorVersion` | string | yes | length 1..20; pattern `^(0\|([1-9]{1}\d*))$` | The major version of the compatible environment template. |

### CompatibleEnvironmentTemplateInput

- Kind: structure
- Compatible environment template data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `templateName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The compatible environment template name. |
| `majorVersion` | string | yes | length 1..20; pattern `^(0\|([1-9]{1}\d*))$` | The major version of the compatible environment template. |

### Component

- Kind: structure
- Detailed data of an Proton component resource.<br>For more information about components, see [Proton components](https://docs.aws.amazon.com/proton/latest/userguide/ag-components.html) in the Proton User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the component. |
| `description` | string | no | length 0..500; sensitive | A description of the component. |
| `arn` | string | yes |  | The Amazon Resource Name (ARN) of the component. |
| `environmentName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the Proton environment that this component is associated with. |
| `serviceName` | string | no | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service that `serviceInstanceName` is associated with. Provided when a component is attached to a service instance. |
| `serviceInstanceName` | string | no | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service instance that this component is attached to. Provided when a component is attached to a service instance. |
| `createdAt` | timestamp | yes |  | The time when the component was created. |
| `lastModifiedAt` | timestamp | yes |  | The time when the component was last modified. |
| `lastDeploymentAttemptedAt` | timestamp | no |  | The time when a deployment of the component was last attempted. |
| `lastDeploymentSucceededAt` | timestamp | no |  | The time when the component was last deployed successfully. |
| `deploymentStatus` | string | yes |  | The component deployment status. |
| `deploymentStatusMessage` | string | no | sensitive | The message associated with the component deployment status. |
| `serviceSpec` | string | no | length 1..51200; sensitive | The service spec that the component uses to access service inputs. Provided when a component is attached to a service instance. |
| `lastClientRequestToken` | string | no |  | The last token the client requested. |
| `lastAttemptedDeploymentId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the last attempted deployment of this component. |
| `lastSucceededDeploymentId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the last successful deployment of this component. |

### ComponentState

- Kind: structure
- The detailed data about the current state of the component.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceName` | string | no | length 0..100; pattern `(^$)\|^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service that `serviceInstanceName` is associated with. Provided when a component is attached to a service instance. |
| `serviceInstanceName` | string | no | length 0..100; pattern `(^$)\|^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service instance that this component is attached to. Provided when a component is attached to a service instance. |
| `serviceSpec` | string | no | length 1..51200; sensitive | The service spec that the component uses to access service inputs. Provided when a component is attached to a service instance. |
| `templateFile` | string | no | length 1..51200; sensitive | The template file used. |

### ComponentSummary

- Kind: structure
- Summary data of an Proton component resource.<br>For more information about components, see [Proton components](https://docs.aws.amazon.com/proton/latest/userguide/ag-components.html) in the Proton User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the component. |
| `arn` | string | yes |  | The Amazon Resource Name (ARN) of the component. |
| `environmentName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the Proton environment that this component is associated with. |
| `serviceName` | string | no | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service that `serviceInstanceName` is associated with. Provided when a component is attached to a service instance. |
| `serviceInstanceName` | string | no | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service instance that this component is attached to. Provided when a component is attached to a service instance. |
| `createdAt` | timestamp | yes |  | The time when the component was created. |
| `lastModifiedAt` | timestamp | yes |  | The time when the component was last modified. |
| `lastDeploymentAttemptedAt` | timestamp | no |  | The time when a deployment of the component was last attempted. |
| `lastDeploymentSucceededAt` | timestamp | no |  | The time when the component was last deployed successfully. |
| `deploymentStatus` | string | yes |  | The component deployment status. |
| `deploymentStatusMessage` | string | no | sensitive | The message associated with the component deployment status. |
| `lastAttemptedDeploymentId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the last attempted deployment of this component. |
| `lastSucceededDeploymentId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the last successful deployment of this component. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The request couldn't be made due to a conflicting operation or resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | sensitive |  |

### CountsSummary

- Kind: structure
- Summary counts of each Proton resource type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `components` | [ResourceCountsSummary](shapes-1.md#resourcecountssummary) | no |  | The total number of components in the Amazon Web Services account.<br>The semantics of the `components` field are different from the semantics of results for other infrastructure-provisioning resources. That's because at this time components don't have associated templates, therefore they don't have the concept of staleness. The `components` object will only contain `total` and `failed` members. |
| `environments` | [ResourceCountsSummary](shapes-1.md#resourcecountssummary) | no |  | The staleness counts for Proton environments in the Amazon Web Services account. The `environments` object will only contain `total` members. |
| `environmentTemplates` | [ResourceCountsSummary](shapes-1.md#resourcecountssummary) | no |  | The total number of environment templates in the Amazon Web Services account. The `environmentTemplates` object will only contain `total` members. |
| `serviceInstances` | [ResourceCountsSummary](shapes-1.md#resourcecountssummary) | no |  | The staleness counts for Proton service instances in the Amazon Web Services account. |
| `services` | [ResourceCountsSummary](shapes-1.md#resourcecountssummary) | no |  | The staleness counts for Proton services in the Amazon Web Services account. |
| `serviceTemplates` | [ResourceCountsSummary](shapes-1.md#resourcecountssummary) | no |  | The total number of service templates in the Amazon Web Services account. The `serviceTemplates` object will only contain `total` members. |
| `pipelines` | [ResourceCountsSummary](shapes-1.md#resourcecountssummary) | no |  | The staleness counts for Proton pipelines in the Amazon Web Services account. |

### Deployment

- Kind: structure
- The detailed information about a deployment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the deployment. |
| `arn` | string | yes |  | The Amazon Resource Name (ARN) of the deployment. |
| `targetArn` | string | yes | length 1..200; pattern `^arn:(aws\|aws-cn\|aws-us-gov):[a-zA-Z0-9-]+:[a-zA-Z0-9-]*:\d{12}:([\w+=,.@-]+[/:])*[\w+=,.@-]+$` | The Amazon Resource Name (ARN) of the target of the deployment. |
| `targetResourceCreatedAt` | timestamp | yes |  | The date and time the depoyment target was created. |
| `targetResourceType` | string | yes |  | The resource type of the deployment target. It can be an environment, service, service instance, or component. |
| `environmentName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the environment associated with this deployment. |
| `serviceName` | string | no | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service in this deployment. |
| `serviceInstanceName` | string | no | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the deployment's service instance. |
| `componentName` | string | no | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the component associated with this deployment. |
| `deploymentStatus` | string | yes |  | The status of the deployment. |
| `deploymentStatusMessage` | string | no | sensitive | The deployment status message. |
| `createdAt` | timestamp | yes |  | The date and time the deployment was created. |
| `lastModifiedAt` | timestamp | yes |  | The date and time the deployment was last modified. |
| `completedAt` | timestamp | no |  | The date and time the deployment was completed. |
| `lastAttemptedDeploymentId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the last attempted deployment. |
| `lastSucceededDeploymentId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the last successful deployment. |
| `initialState` | [DeploymentState](shapes-1.md#deploymentstate) | no |  | The initial state of the target resource at the time of the deployment. |
| `targetState` | [DeploymentState](shapes-1.md#deploymentstate) | no |  | The target state of the target resource at the time of the deployment. |

### DeploymentState

- Kind: union
- The detailed data about the current state of the deployment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceInstance` | [ServiceInstanceState](shapes-1.md#serviceinstancestate) | no |  | The state of the service instance associated with the deployment. |
| `environment` | [EnvironmentState](shapes-1.md#environmentstate) | no |  | The state of the environment associated with the deployment. |
| `servicePipeline` | [ServicePipelineState](shapes-1.md#servicepipelinestate) | no |  | The state of the service pipeline associated with the deployment. |
| `component` | [ComponentState](shapes-1.md#componentstate) | no |  | The state of the component associated with the deployment. |

### DeploymentSummary

- Kind: structure
- Summary data of the deployment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the deployment. |
| `arn` | string | yes |  | The Amazon Resource Name (ARN) of the deployment. |
| `targetArn` | string | yes | length 1..200; pattern `^arn:(aws\|aws-cn\|aws-us-gov):[a-zA-Z0-9-]+:[a-zA-Z0-9-]*:\d{12}:([\w+=,.@-]+[/:])*[\w+=,.@-]+$` | The Amazon Resource Name (ARN) of the target of the deployment. |
| `targetResourceCreatedAt` | timestamp | yes |  | The date and time the target resource was created. |
| `targetResourceType` | string | yes |  | The resource type of the deployment target. It can be an environment, service, service instance, or component. |
| `createdAt` | timestamp | yes |  | The date and time the deployment was created. |
| `lastModifiedAt` | timestamp | yes |  | The date and time the deployment was last modified. |
| `completedAt` | timestamp | no |  | The date and time the deployment was completed. |
| `environmentName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the environment associated with the deployment. |
| `serviceName` | string | no | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service associated with the deployment. |
| `serviceInstanceName` | string | no | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service instance associated with the deployment. |
| `componentName` | string | no | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the component associated with the deployment. |
| `lastAttemptedDeploymentId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the last attempted deployment. |
| `lastSucceededDeploymentId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the last successful deployment. |
| `deploymentStatus` | string | yes |  | The current status of the deployment. |

### Environment

- Kind: structure
- Detailed data of an Proton environment resource. An Proton environment is a set of resources shared across Proton services.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the environment. |
| `description` | string | no | length 0..500; sensitive | The description of the environment. |
| `createdAt` | timestamp | yes |  | The time when the environment was created. |
| `lastDeploymentAttemptedAt` | timestamp | yes |  | The time when a deployment of the environment was last attempted. |
| `lastDeploymentSucceededAt` | timestamp | yes |  | The time when the environment was last deployed successfully. |
| `arn` | string | yes |  | The Amazon Resource Name (ARN) of the environment. |
| `templateName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The Amazon Resource Name (ARN) of the environment template. |
| `templateMajorVersion` | string | yes | length 1..20; pattern `^(0\|([1-9]{1}\d*))$` | The major version of the environment template. |
| `templateMinorVersion` | string | yes | length 1..20; pattern `^(0\|([1-9]{1}\d*))$` | The minor version of the environment template. |
| `deploymentStatus` | string | yes |  | The environment deployment status. |
| `deploymentStatusMessage` | string | no | sensitive | An environment deployment status message. |
| `protonServiceRoleArn` | string | no | length 1..200; pattern `^arn:(aws\|aws-cn\|aws-us-gov):[a-zA-Z0-9-]+:[a-zA-Z0-9-]*:\d{12}:([\w+=,.@-]+[/:])*[\w+=,.@-]+$` | The Amazon Resource Name (ARN) of the Proton service role that allows Proton to make calls to other services on your behalf. |
| `environmentAccountConnectionId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the environment account connection that's used to provision infrastructure resources in an environment account. |
| `environmentAccountId` | string | no | pattern `^\d{12}$` | The ID of the environment account that the environment infrastructure resources are provisioned in. |
| `spec` | string | no | length 1..51200; sensitive | The environment spec. |
| `provisioning` | string | no |  | When included, indicates that the environment template is for customer provisioned and managed infrastructure. |
| `provisioningRepository` | [RepositoryBranch](shapes-1.md#repositorybranch) | no |  | The linked repository that you use to host your rendered infrastructure templates for self-managed provisioning. A linked repository is a repository that has been registered with Proton. For more information, see [CreateRepository](https://docs.aws.amazon.com/proton/latest/APIReference/API_CreateRepository.html). |
| `componentRoleArn` | string | no | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):iam::\d{12}:role/([\w+=,.@-]{1,512}[/:])*([\w+=,.@-]{1,64})$` | The Amazon Resource Name (ARN) of the IAM service role that Proton uses when provisioning directly defined components in this environment. It determines the scope of infrastructure that a component can provision.<br>The environment must have a `componentRoleArn` to allow directly defined components to be associated with the environment.<br>For more information about components, see [Proton components](https://docs.aws.amazon.com/proton/latest/userguide/ag-components.html) in the Proton User Guide. |
| `codebuildRoleArn` | string | no | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):iam::\d{12}:role/([\w+=,.@-]{1,512}[/:])*([\w+=,.@-]{1,64})$` | The Amazon Resource Name (ARN) of the IAM service role that allows Proton to provision infrastructure using CodeBuild-based provisioning on your behalf. |
| `lastAttemptedDeploymentId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the last attempted deployment of this environment. |
| `lastSucceededDeploymentId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the last successful deployment of this environment. |

### EnvironmentAccountConnection

- Kind: structure
- Detailed data of an Proton environment account connection resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the environment account connection. |
| `arn` | string | yes |  | The Amazon Resource Name (ARN) of the environment account connection. |
| `managementAccountId` | string | yes | pattern `^\d{12}$` | The ID of the management account that's connected to the environment account connection. |
| `environmentAccountId` | string | yes | pattern `^\d{12}$` | The environment account that's connected to the environment account connection. |
| `roleArn` | string | yes | length 1..200; pattern `^arn:(aws\|aws-cn\|aws-us-gov):[a-zA-Z0-9-]+:[a-zA-Z0-9-]*:\d{12}:([\w+=,.@-]+[/:])*[\w+=,.@-]+$` | The IAM service role that's associated with the environment account connection. |
| `environmentName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the environment that's associated with the environment account connection. |
| `requestedAt` | timestamp | yes |  | The time when the environment account connection request was made. |
| `lastModifiedAt` | timestamp | yes |  | The time when the environment account connection was last modified. |
| `status` | string | yes |  | The status of the environment account connection. |
| `componentRoleArn` | string | no | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):iam::\d{12}:role/([\w+=,.@-]{1,512}[/:])*([\w+=,.@-]{1,64})$` | The Amazon Resource Name (ARN) of the IAM service role that Proton uses when provisioning directly defined components in the associated environment account. It determines the scope of infrastructure that a component can provision in the account.<br>The environment account connection must have a `componentRoleArn` to allow directly defined components to be associated with any environments running in the account.<br>For more information about components, see [Proton components](https://docs.aws.amazon.com/proton/latest/userguide/ag-components.html) in the Proton User Guide. |
| `codebuildRoleArn` | string | no | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):iam::\d{12}:role/([\w+=,.@-]{1,512}[/:])*([\w+=,.@-]{1,64})$` | The Amazon Resource Name (ARN) of an IAM service role in the environment account. Proton uses this role to provision infrastructure resources using CodeBuild-based provisioning in the associated environment account. |

### EnvironmentAccountConnectionSummary

- Kind: structure
- Summary data of an Proton environment account connection resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the environment account connection. |
| `arn` | string | yes |  | The Amazon Resource Name (ARN) of the environment account connection. |
| `managementAccountId` | string | yes | pattern `^\d{12}$` | The ID of the management account that's connected to the environment account connection. |
| `environmentAccountId` | string | yes | pattern `^\d{12}$` | The ID of the environment account that's connected to the environment account connection. |
| `roleArn` | string | yes | length 1..200; pattern `^arn:(aws\|aws-cn\|aws-us-gov):[a-zA-Z0-9-]+:[a-zA-Z0-9-]*:\d{12}:([\w+=,.@-]+[/:])*[\w+=,.@-]+$` | The IAM service role that's associated with the environment account connection. |
| `environmentName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the environment that's associated with the environment account connection. |
| `requestedAt` | timestamp | yes |  | The time when the environment account connection request was made. |
| `lastModifiedAt` | timestamp | yes |  | The time when the environment account connection was last modified. |
| `status` | string | yes |  | The status of the environment account connection. |
| `componentRoleArn` | string | no | length 1..200; pattern `^arn:(aws\|aws-cn\|aws-us-gov):[a-zA-Z0-9-]+:[a-zA-Z0-9-]*:\d{12}:([\w+=,.@-]+[/:])*[\w+=,.@-]+$` | The Amazon Resource Name (ARN) of the IAM service role that Proton uses when provisioning directly defined components in the associated environment account. It determines the scope of infrastructure that a component can provision in the account.<br>The environment account connection must have a `componentRoleArn` to allow directly defined components to be associated with any environments running in the account.<br>For more information about components, see [Proton components](https://docs.aws.amazon.com/proton/latest/userguide/ag-components.html) in the Proton User Guide. |

### EnvironmentState

- Kind: structure
- The detailed data about the current state of the environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `spec` | string | no | length 1..51200; sensitive | The environment spec that was used to create the environment. |
| `templateName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the environment template that was used to create the environment. |
| `templateMajorVersion` | string | yes | length 1..20; pattern `^(0\|([1-9]{1}\d*))$` | The major version of the environment template that was used to create the environment. |
| `templateMinorVersion` | string | yes | length 1..20; pattern `^(0\|([1-9]{1}\d*))$` | The minor version of the environment template that was used to create the environment. |

### EnvironmentSummary

- Kind: structure
- Summary data of an Proton environment resource. An Proton environment is a set of resources shared across Proton services.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the environment. |
| `description` | string | no | length 0..500; sensitive | The description of the environment. |
| `createdAt` | timestamp | yes |  | The time when the environment was created. |
| `lastDeploymentAttemptedAt` | timestamp | yes |  | The time when a deployment of the environment was last attempted. |
| `lastDeploymentSucceededAt` | timestamp | yes |  | The time when the environment was last deployed successfully. |
| `arn` | string | yes |  | The Amazon Resource Name (ARN) of the environment. |
| `templateName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the environment template. |
| `templateMajorVersion` | string | yes | length 1..20; pattern `^(0\|([1-9]{1}\d*))$` | The major version of the environment template. |
| `templateMinorVersion` | string | yes | length 1..20; pattern `^(0\|([1-9]{1}\d*))$` | The minor version of the environment template. |
| `deploymentStatus` | string | yes |  | The environment deployment status. |
| `deploymentStatusMessage` | string | no | sensitive | An environment deployment status message. |
| `protonServiceRoleArn` | string | no | length 1..200; pattern `^arn:(aws\|aws-cn\|aws-us-gov):[a-zA-Z0-9-]+:[a-zA-Z0-9-]*:\d{12}:([\w+=,.@-]+[/:])*[\w+=,.@-]+$` | The Amazon Resource Name (ARN) of the Proton service role that allows Proton to make calls to other services on your behalf. |
| `environmentAccountConnectionId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the environment account connection that the environment is associated with. |
| `environmentAccountId` | string | no | pattern `^\d{12}$` | The ID of the environment account that the environment infrastructure resources are provisioned in. |
| `provisioning` | string | no |  | When included, indicates that the environment template is for customer provisioned and managed infrastructure. |
| `componentRoleArn` | string | no | length 1..200; pattern `^arn:(aws\|aws-cn\|aws-us-gov):[a-zA-Z0-9-]+:[a-zA-Z0-9-]*:\d{12}:([\w+=,.@-]+[/:])*[\w+=,.@-]+$` | The Amazon Resource Name (ARN) of the IAM service role that Proton uses when provisioning directly defined components in this environment. It determines the scope of infrastructure that a component can provision.<br>The environment must have a `componentRoleArn` to allow directly defined components to be associated with the environment.<br>For more information about components, see [Proton components](https://docs.aws.amazon.com/proton/latest/userguide/ag-components.html) in the Proton User Guide. |
| `lastAttemptedDeploymentId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the last attempted deployment of this environment. |
| `lastSucceededDeploymentId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the last successful deployment of this environment. |

### EnvironmentTemplate

- Kind: structure
- The environment template data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the environment template. |
| `arn` | string | yes |  | The Amazon Resource Name (ARN) of the environment template. |
| `createdAt` | timestamp | yes |  | The time when the environment template was created. |
| `lastModifiedAt` | timestamp | yes |  | The time when the environment template was last modified. |
| `displayName` | string | no | length 1..100; sensitive | The name of the environment template as displayed in the developer interface. |
| `description` | string | no | length 0..500; sensitive | A description of the environment template. |
| `recommendedVersion` | string | no | length 1..10; pattern `^(0\|([1-9]{1}\d*)).(0\|([1-9]{1}\d*))$` | The ID of the recommended version of the environment template. |
| `encryptionKey` | string | no | length 1..200; pattern `^arn:(aws\|aws-cn\|aws-us-gov):[a-zA-Z0-9-]+:[a-zA-Z0-9-]*:\d{12}:([\w+=,.@-]+[/:])*[\w+=,.@-]+$` | The customer provided encryption key for the environment template. |
| `provisioning` | string | no |  | When included, indicates that the environment template is for customer provisioned and managed infrastructure. |

### EnvironmentTemplateFilter

- Kind: structure
- A search filter for environment templates.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `templateName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | Include `templateName` to filter search for a template name. |
| `majorVersion` | string | yes | length 1..20; pattern `^(0\|([1-9]{1}\d*))$` | Include `majorVersion` to filter search for a major version. |

### EnvironmentTemplateSummary

- Kind: structure
- The environment template data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the environment template. |
| `arn` | string | yes |  | The Amazon Resource Name (ARN) of the environment template. |
| `createdAt` | timestamp | yes |  | The time when the environment template was created. |
| `lastModifiedAt` | timestamp | yes |  | The time when the environment template was last modified. |
| `displayName` | string | no | length 1..100; sensitive | The name of the environment template as displayed in the developer interface. |
| `description` | string | no | length 0..500; sensitive | A description of the environment template. |
| `recommendedVersion` | string | no | length 1..10; pattern `^(0\|([1-9]{1}\d*)).(0\|([1-9]{1}\d*))$` | The recommended version of the environment template. |
| `provisioning` | string | no |  | When included, indicates that the environment template is for customer provisioned and managed infrastructure. |

### EnvironmentTemplateVersion

- Kind: structure
- The environment template version data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `templateName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the version of an environment template. |
| `majorVersion` | string | yes | length 1..20; pattern `^(0\|([1-9]{1}\d*))$` | The latest major version that's associated with the version of an environment template. |
| `minorVersion` | string | yes | length 1..20; pattern `^(0\|([1-9]{1}\d*))$` | The minor version of an environment template. |
| `recommendedMinorVersion` | string | no | length 1..20; pattern `^(0\|([1-9]{1}\d*))$` | The recommended minor version of the environment template. |
| `status` | string | yes |  | The status of the version of an environment template. |
| `statusMessage` | string | no | sensitive | The status message of the version of an environment template. |
| `description` | string | no | length 0..500; sensitive | A description of the minor version of an environment template. |
| `arn` | string | yes |  | The Amazon Resource Name (ARN) of the version of an environment template. |
| `createdAt` | timestamp | yes |  | The time when the version of an environment template was created. |
| `lastModifiedAt` | timestamp | yes |  | The time when the version of an environment template was last modified. |
| `schema` | string | no | length 1..51200; sensitive | The schema of the version of an environment template. |

### EnvironmentTemplateVersionSummary

- Kind: structure
- A summary of the version of an environment template detail data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `templateName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the environment template. |
| `majorVersion` | string | yes | length 1..20; pattern `^(0\|([1-9]{1}\d*))$` | The latest major version that's associated with the version of an environment template. |
| `minorVersion` | string | yes | length 1..20; pattern `^(0\|([1-9]{1}\d*))$` | The version of an environment template. |
| `recommendedMinorVersion` | string | no | length 1..20; pattern `^(0\|([1-9]{1}\d*))$` | The recommended minor version of the environment template. |
| `status` | string | yes |  | The status of the version of an environment template. |
| `statusMessage` | string | no | sensitive | The status message of the version of an environment template. |
| `description` | string | no | length 0..500; sensitive | A description of the version of an environment template. |
| `arn` | string | yes |  | The Amazon Resource Name (ARN) of the version of an environment template. |
| `createdAt` | timestamp | yes |  | The time when the version of an environment template was created. |
| `lastModifiedAt` | timestamp | yes |  | The time when the version of an environment template was last modified. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- The request failed to register with the service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | sensitive |  |

### ListServiceInstancesFilter

- Kind: structure
- A filtering criterion to scope down the result list of the ListServiceInstances action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | no |  | The name of a filtering criterion. |
| `value` | string | no |  | A value to filter by.<br>With the date/time keys (`*At{Before,After}`), the value is a valid [RFC 3339](https://datatracker.ietf.org/doc/html/rfc3339.html) string with no UTC offset and with an optional fractional precision (for example, `1985-04-12T23:20:50.52Z`). |

### Output

- Kind: structure
- An infrastructure as code defined resource output.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | no | length 1..1024 | The output key. |
| `valueString` | string | no | length 1..1024 | The output value. |

### ProvisionedResource

- Kind: structure
- Detail data for a provisioned resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..200 | The provisioned resource name. |
| `identifier` | string | no | length 1..200 | The provisioned resource identifier. |
| `provisioningEngine` | string | no |  | The resource provisioning engine. At this time, `CLOUDFORMATION` can be used for Amazon Web Services-managed provisioning, and `TERRAFORM` can be used for self-managed provisioning.<br>For more information, see [Self-managed provisioning](https://docs.aws.amazon.com/proton/latest/userguide/ag-works-prov-methods.html#ag-works-prov-methods-self) in the Proton User Guide. |

### Repository

- Kind: structure
- Detailed data of a linked repository—a repository that has been registered with Proton.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes |  | The Amazon Resource Name (ARN) of the linked repository. |
| `provider` | string | yes |  | The repository provider. |
| `name` | string | yes | length 1..100; pattern `[A-Za-z0-9_.-].*/[A-Za-z0-9_.-].*` | The repository name. |
| `connectionArn` | string | yes | length 1..200; pattern `^arn:(aws\|aws-cn\|aws-us-gov):[a-zA-Z0-9-]+:[a-zA-Z0-9-]*:\d{12}:([\w+=,.@-]+[/:])*[\w+=,.@-]+$` | The Amazon Resource Name (ARN) of your AWS CodeStar connection that connects Proton to your repository provider account. |
| `encryptionKey` | string | no | length 1..200; pattern `^arn:(aws\|aws-cn\|aws-us-gov):[a-zA-Z0-9-]+:[a-zA-Z0-9-]*:\d{12}:([\w+=,.@-]+[/:])*[\w+=,.@-]+$` | Your customer Amazon Web Services KMS encryption key. |

### RepositoryBranch

- Kind: structure
- Detail data for a linked repository branch.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes |  | The Amazon Resource Name (ARN) of the linked repository. |
| `provider` | string | yes |  | The repository provider. |
| `name` | string | yes | length 1..100; pattern `[A-Za-z0-9_.-].*/[A-Za-z0-9_.-].*` | The repository name. |
| `branch` | string | yes | length 1..200 | The repository branch. |

### RepositoryBranchInput

- Kind: structure
- Detail input data for a linked repository branch.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `provider` | string | yes |  | The repository provider. |
| `name` | string | yes | length 1..100; pattern `[A-Za-z0-9_.-].*/[A-Za-z0-9_.-].*` | The repository name. |
| `branch` | string | yes | length 1..200 | The repository branch. |

### RepositorySummary

- Kind: structure
- Summary data of a linked repository—a repository that has been registered with Proton.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes |  | The Amazon Resource Name (ARN) of the linked repository. |
| `provider` | string | yes |  | The repository provider. |
| `name` | string | yes | length 1..100; pattern `[A-Za-z0-9_.-].*/[A-Za-z0-9_.-].*` | The repository name. |
| `connectionArn` | string | yes | length 1..200; pattern `^arn:(aws\|aws-cn\|aws-us-gov):[a-zA-Z0-9-]+:[a-zA-Z0-9-]*:\d{12}:([\w+=,.@-]+[/:])*[\w+=,.@-]+$` | The Amazon Resource Name (ARN) of the of your connection that connects Proton to your repository. |

### RepositorySyncAttempt

- Kind: structure
- Detail data for a repository sync attempt activated by a push to a repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `startedAt` | timestamp | yes |  | The time when the sync attempt started. |
| `status` | string | yes |  | The sync attempt status. |
| `events` | list<[RepositorySyncEvent](shapes-1.md#repositorysyncevent)> | yes |  | Detail data for sync attempt events. |

### RepositorySyncDefinition

- Kind: structure
- A repository sync definition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `target` | string | yes |  | The resource that is synced to. |
| `parent` | string | yes |  | The resource that is synced from. |
| `branch` | string | yes | length 1..200 | The repository branch. |
| `directory` | string | yes |  | The directory in the repository. |

### RepositorySyncEvent

- Kind: structure
- Repository sync event detail data for a sync attempt.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | yes |  | The type of event. |
| `externalId` | string | no |  | The external ID of the sync event. |
| `time` | timestamp | yes |  | The time that the sync event occurred. |
| `event` | string | yes |  | Event detail for a repository sync attempt. |

### ResourceCountsSummary

- Kind: structure
- Summary counts of each Proton resource types.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `total` | integer | yes |  | The total number of resources of this type in the Amazon Web Services account. |
| `failed` | integer | no |  | The number of resources of this type in the Amazon Web Services account that failed to deploy. |
| `upToDate` | integer | no |  | The number of resources of this type in the Amazon Web Services account that are up-to-date with their template. |
| `behindMajor` | integer | no |  | The number of resources of this type in the Amazon Web Services account that need a major template version update. |
| `behindMinor` | integer | no |  | The number of resources of this type in the Amazon Web Services account that need a minor template version update. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The requested resource wasn't found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | sensitive |  |

### ResourceSyncAttempt

- Kind: structure
- Detail data for a resource sync attempt activated by a push to a repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `initialRevision` | [Revision](shapes-1.md#revision) | yes |  | Detail data for the initial repository commit, path and push. |
| `targetRevision` | [Revision](shapes-1.md#revision) | yes |  | Detail data for the target revision. |
| `target` | string | yes |  | The resource that is synced to. |
| `startedAt` | timestamp | yes |  | The time when the sync attempt started. |
| `status` | string | yes |  | The status of the sync attempt. |
| `events` | list<[ResourceSyncEvent](shapes-1.md#resourcesyncevent)> | yes |  | An array of events with detail data. |

### ResourceSyncEvent

- Kind: structure
- Detail data for a resource sync event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | yes |  | The type of event. |
| `externalId` | string | no |  | The external ID for the event. |
| `time` | timestamp | yes |  | The time when the event occurred. |
| `event` | string | yes |  | A resource sync event. |

### Revision

- Kind: structure
- Revision detail data for a commit and push that activates a sync attempt

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | yes | length 1..100; pattern `[A-Za-z0-9_.-].*/[A-Za-z0-9_.-].*` | The repository name. |
| `repositoryProvider` | string | yes |  | The repository provider. |
| `sha` | string | yes | length 1..255 | The secure hash algorithm (SHA) hash for the revision. |
| `directory` | string | yes |  | The repository directory changed by a commit and push that activated the sync attempt. |
| `branch` | string | yes | length 1..200 | The repository branch. |

### S3ObjectSource

- Kind: structure
- Template bundle S3 bucket data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucket` | string | yes | length 3..63; pattern `^[a-z0-9]+[a-z0-9-\.]+[a-z0-9]+$` | The name of the S3 bucket that contains a template bundle. |
| `key` | string | yes | length 1..1024 | The path to the S3 bucket that contains a template bundle. |

### Service

- Kind: structure
- Detailed data of an Proton service resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service. |
| `description` | string | no | length 0..500; sensitive | A description of the service. |
| `arn` | string | yes |  | The Amazon Resource Name (ARN) of the service. |
| `templateName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service template. |
| `createdAt` | timestamp | yes |  | The time when the service was created. |
| `lastModifiedAt` | timestamp | yes |  | The time when the service was last modified. |
| `status` | string | yes |  | The status of the service. |
| `statusMessage` | string | no | sensitive | A service status message. |
| `spec` | string | yes | length 1..51200; sensitive | The formatted specification that defines the service. |
| `pipeline` | [ServicePipeline](shapes-1.md#servicepipeline) | no |  | The service pipeline detail data. |
| `repositoryConnectionArn` | string | no | length 1..200; pattern `^arn:(aws\|aws-cn\|aws-us-gov):[a-zA-Z0-9-]+:[a-zA-Z0-9-]*:\d{12}:([\w+=,.@-]+[/:])*[\w+=,.@-]+$` | The Amazon Resource Name (ARN) of the repository connection. For more information, see [Setting up an AWS CodeStar connection](https://docs.aws.amazon.com/proton/latest/userguide/setting-up-for-service.html#setting-up-vcontrol) in the Proton User Guide. |
| `repositoryId` | string | no | length 1..200 | The ID of the source code repository. |
| `branchName` | string | no | length 1..200 | The name of the code repository branch that holds the code that's deployed in Proton. |

### ServiceInstance

- Kind: structure
- Detailed data of an Proton service instance resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service instance. |
| `arn` | string | yes |  | The Amazon Resource Name (ARN) of the service instance. |
| `createdAt` | timestamp | yes |  | The time when the service instance was created. |
| `lastDeploymentAttemptedAt` | timestamp | yes |  | The time when a deployment of the service instance was last attempted. |
| `lastDeploymentSucceededAt` | timestamp | yes |  | The time when the service instance was last deployed successfully. |
| `serviceName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service that the service instance belongs to. |
| `environmentName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the environment that the service instance was deployed into. |
| `templateName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service template that was used to create the service instance. |
| `templateMajorVersion` | string | yes | length 1..20; pattern `^(0\|([1-9]{1}\d*))$` | The major version of the service template that was used to create the service instance. |
| `templateMinorVersion` | string | yes | length 1..20; pattern `^(0\|([1-9]{1}\d*))$` | The minor version of the service template that was used to create the service instance. |
| `deploymentStatus` | string | yes |  | The service instance deployment status. |
| `deploymentStatusMessage` | string | no | sensitive | The message associated with the service instance deployment status. |
| `spec` | string | no | length 1..51200; sensitive | The service spec that was used to create the service instance. |
| `lastClientRequestToken` | string | no |  | The last client request token received. |
| `lastAttemptedDeploymentId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the last attempted deployment of this service instance. |
| `lastSucceededDeploymentId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the last successful deployment of this service instance. |

### ServiceInstanceState

- Kind: structure
- The detailed data about the current state of this service instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `spec` | string | yes | length 1..51200; sensitive | The service spec that was used to create the service instance. |
| `templateName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service template that was used to create the service instance. |
| `templateMajorVersion` | string | yes | length 1..20; pattern `^(0\|([1-9]{1}\d*))$` | The major version of the service template that was used to create the service pipeline. |
| `templateMinorVersion` | string | yes | length 1..20; pattern `^(0\|([1-9]{1}\d*))$` | The minor version of the service template that was used to create the service pipeline. |
| `lastSuccessfulComponentDeploymentIds` | list<string> | no | length 0..1 | The IDs for the last successful components deployed for this service instance. |
| `lastSuccessfulEnvironmentDeploymentId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID for the last successful environment deployed for this service instance. |
| `lastSuccessfulServicePipelineDeploymentId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID for the last successful service pipeline deployed for this service instance. |

### ServiceInstanceSummary

- Kind: structure
- Summary data of an Proton service instance resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service instance. |
| `arn` | string | yes |  | The Amazon Resource Name (ARN) of the service instance. |
| `createdAt` | timestamp | yes |  | The time when the service instance was created. |
| `lastDeploymentAttemptedAt` | timestamp | yes |  | The time when a deployment of the service was last attempted. |
| `lastDeploymentSucceededAt` | timestamp | yes |  | The time when the service was last deployed successfully. |
| `serviceName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service that the service instance belongs to. |
| `environmentName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the environment that the service instance was deployed into. |
| `templateName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service template. |
| `templateMajorVersion` | string | yes | length 1..20; pattern `^(0\|([1-9]{1}\d*))$` | The service instance template major version. |
| `templateMinorVersion` | string | yes | length 1..20; pattern `^(0\|([1-9]{1}\d*))$` | The service instance template minor version. |
| `deploymentStatus` | string | yes |  | The service instance deployment status. |
| `deploymentStatusMessage` | string | no | sensitive | A service instance deployment status message. |
| `lastAttemptedDeploymentId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the last attempted deployment of this service instance. |
| `lastSucceededDeploymentId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the last successful deployment of this service instance. |

### ServicePipeline

- Kind: structure
- Detailed data of an Proton service instance pipeline resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 1..200; pattern `^arn:(aws\|aws-cn\|aws-us-gov):[a-zA-Z0-9-]+:[a-zA-Z0-9-]*:\d{12}:([\w+=,.@-]+[/:])*[\w+=,.@-]+$` | The Amazon Resource Name (ARN) of the service pipeline. |
| `createdAt` | timestamp | yes |  | The time when the service pipeline was created. |
| `lastDeploymentAttemptedAt` | timestamp | yes |  | The time when a deployment of the service pipeline was last attempted. |
| `lastDeploymentSucceededAt` | timestamp | yes |  | The time when the service pipeline was last deployed successfully. |
| `templateName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service template that was used to create the service pipeline. |
| `templateMajorVersion` | string | yes | length 1..20; pattern `^(0\|([1-9]{1}\d*))$` | The major version of the service template that was used to create the service pipeline. |
| `templateMinorVersion` | string | yes | length 1..20; pattern `^(0\|([1-9]{1}\d*))$` | The minor version of the service template that was used to create the service pipeline. |
| `deploymentStatus` | string | yes |  | The deployment status of the service pipeline. |
| `deploymentStatusMessage` | string | no | sensitive | A service pipeline deployment status message. |
| `spec` | string | no | length 1..51200; sensitive | The service spec that was used to create the service pipeline. |
| `lastAttemptedDeploymentId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the last attempted deployment of this service pipeline. |
| `lastSucceededDeploymentId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the last successful deployment of this service pipeline. |

### ServicePipelineState

- Kind: structure
- The detailed data about the current state of the service pipeline.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `spec` | string | no | length 1..51200; sensitive | The service spec that was used to create the service pipeline. |
| `templateName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service template that was used to create the service pipeline. |
| `templateMajorVersion` | string | yes | length 1..20; pattern `^(0\|([1-9]{1}\d*))$` | The major version of the service template that was used to create the service pipeline. |
| `templateMinorVersion` | string | yes | length 1..20; pattern `^(0\|([1-9]{1}\d*))$` | The minor version of the service template that was used to create the service pipeline. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- A quota was exceeded. For more information, see [Proton Quotas](https://docs.aws.amazon.com/proton/latest/userguide/ag-limits.html) in the Proton User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | sensitive |  |

### ServiceSummary

- Kind: structure
- Summary data of an Proton service resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service. |
| `description` | string | no | length 0..500; sensitive | A description of the service. |
| `arn` | string | yes |  | The Amazon Resource Name (ARN) of the service. |
| `templateName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service template. |
| `createdAt` | timestamp | yes |  | The time when the service was created. |
| `lastModifiedAt` | timestamp | yes |  | The time when the service was last modified. |
| `status` | string | yes |  | The status of the service. |
| `statusMessage` | string | no | sensitive | A service status message. |

### ServiceSyncBlockerSummary

- Kind: structure
- If a service instance is manually updated, Proton wants to prevent accidentally overriding a manual change.<br>A blocker is created because of the manual update or deletion of a service instance. The summary describes the blocker as being active or resolved.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceName` | string | yes |  | The name of the service that you want to get the sync blocker summary for. If given a service instance name and a service name, it will return the blockers only applying to the instance that is blocked.<br>If given only a service name, it will return the blockers that apply to all of the instances. In order to get the blockers for a single instance, you will need to make two distinct calls, one to get the sync blocker summary for the service and the other to get the sync blocker for the service instance. |
| `serviceInstanceName` | string | no |  | The name of the service instance that you want sync your service configuration with. |
| `latestBlockers` | list<[SyncBlocker](shapes-1.md#syncblocker)> | no |  | The latest active blockers for the synced service. |

### ServiceSyncConfig

- Kind: structure
- Detailed data of the service sync configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service that the service instance is added to. |
| `repositoryProvider` | string | yes |  | The name of the repository provider that holds the repository Proton will sync with. |
| `repositoryName` | string | yes | length 1..100; pattern `[A-Za-z0-9_.-].*/[A-Za-z0-9_.-].*` | The name of the code repository that holds the service code Proton will sync with. |
| `branch` | string | yes | length 1..200 | The name of the code repository branch that holds the service code Proton will sync with. |
| `filePath` | string | yes | length 1..4096 | The file path to the service sync configuration file. |

### ServiceTemplate

- Kind: structure
- Detailed data of an Proton service template resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service template. |
| `arn` | string | yes |  | The Amazon Resource Name (ARN) of the service template. |
| `createdAt` | timestamp | yes |  | The time when the service template was created. |
| `lastModifiedAt` | timestamp | yes |  | The time when the service template was last modified. |
| `displayName` | string | no | length 1..100; sensitive | The service template name as displayed in the developer interface. |
| `description` | string | no | length 0..500; sensitive | A description of the service template. |
| `recommendedVersion` | string | no | length 1..10; pattern `^(0\|([1-9]{1}\d*)).(0\|([1-9]{1}\d*))$` | The recommended version of the service template. |
| `encryptionKey` | string | no | length 1..200; pattern `^arn:(aws\|aws-cn\|aws-us-gov):[a-zA-Z0-9-]+:[a-zA-Z0-9-]*:\d{12}:([\w+=,.@-]+[/:])*[\w+=,.@-]+$` | The customer provided service template encryption key that's used to encrypt data. |
| `pipelineProvisioning` | string | no |  | If `pipelineProvisioning` is `true`, a service pipeline is included in the service template. Otherwise, a service pipeline isn't included in the service template. |

### ServiceTemplateSummary

- Kind: structure
- Summary data of an Proton service template resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service template. |
| `arn` | string | yes |  | The Amazon Resource Name (ARN) of the service template. |
| `createdAt` | timestamp | yes |  | The time when the service template was created. |
| `lastModifiedAt` | timestamp | yes |  | The time when the service template was last modified. |
| `displayName` | string | no | length 1..100; sensitive | The service template name as displayed in the developer interface. |
| `description` | string | no | length 0..500; sensitive | A description of the service template. |
| `recommendedVersion` | string | no | length 1..10; pattern `^(0\|([1-9]{1}\d*)).(0\|([1-9]{1}\d*))$` | The recommended version of the service template. |
| `pipelineProvisioning` | string | no |  | If `pipelineProvisioning` is `true`, a service pipeline is included in the service template, otherwise a service pipeline isn't included in the service template. |

### ServiceTemplateVersion

- Kind: structure
- Detailed data of an Proton service template version resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `templateName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the version of a service template. |
| `majorVersion` | string | yes | length 1..20; pattern `^(0\|([1-9]{1}\d*))$` | The latest major version that's associated with the version of a service template. |
| `minorVersion` | string | yes | length 1..20; pattern `^(0\|([1-9]{1}\d*))$` | The minor version of a service template. |
| `recommendedMinorVersion` | string | no | length 1..20; pattern `^(0\|([1-9]{1}\d*))$` | The recommended minor version of the service template. |
| `status` | string | yes |  | The service template version status. |
| `statusMessage` | string | no | sensitive | A service template version status message. |
| `description` | string | no | length 0..500; sensitive | A description of the version of a service template. |
| `arn` | string | yes |  | The Amazon Resource Name (ARN) of the version of a service template. |
| `createdAt` | timestamp | yes |  | The time when the version of a service template was created. |
| `lastModifiedAt` | timestamp | yes |  | The time when the version of a service template was last modified. |
| `compatibleEnvironmentTemplates` | list<[CompatibleEnvironmentTemplate](shapes-1.md#compatibleenvironmenttemplate)> | yes |  | An array of compatible environment template names for the major version of a service template. |
| `schema` | string | no | length 1..51200; sensitive | The schema of the version of a service template. |
| `supportedComponentSources` | list<string> | no |  | An array of supported component sources. Components with supported sources can be attached to service instances based on this service template version.<br>For more information about components, see [Proton components](https://docs.aws.amazon.com/proton/latest/userguide/ag-components.html) in the Proton User Guide. |

### ServiceTemplateVersionSummary

- Kind: structure
- Summary data of an Proton service template version resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `templateName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service template. |
| `majorVersion` | string | yes | length 1..20; pattern `^(0\|([1-9]{1}\d*))$` | The latest major version that's associated with the version of a service template. |
| `minorVersion` | string | yes | length 1..20; pattern `^(0\|([1-9]{1}\d*))$` | The minor version of a service template. |
| `recommendedMinorVersion` | string | no | length 1..20; pattern `^(0\|([1-9]{1}\d*))$` | The recommended minor version of the service template. |
| `status` | string | yes |  | The service template minor version status. |
| `statusMessage` | string | no | sensitive | A service template minor version status message. |
| `description` | string | no | length 0..500; sensitive | A description of the version of a service template. |
| `arn` | string | yes |  | The Amazon Resource Name (ARN) of the version of a service template. |
| `createdAt` | timestamp | yes |  | The time when the version of a service template was created. |
| `lastModifiedAt` | timestamp | yes |  | The time when the version of a service template was last modified. |

### SyncBlocker

- Kind: structure
- Detailed data of the sync blocker.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The ID of the sync blocker. |
| `type` | string | yes |  | The type of the sync blocker. |
| `status` | string | yes |  | The status of the sync blocker. |
| `createdReason` | string | yes |  | The reason why the sync blocker was created. |
| `createdAt` | timestamp | yes |  | The time when the sync blocker was created. |
| `contexts` | list<[SyncBlockerContext](shapes-1.md#syncblockercontext)> | no |  | The contexts for the sync blocker. |
| `resolvedReason` | string | no |  | The reason the sync blocker was resolved. |
| `resolvedAt` | timestamp | no |  | The time the sync blocker was resolved. |

### SyncBlockerContext

- Kind: structure
- Detailed data of the context of the sync blocker.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes |  | The key for the sync blocker context. |
| `value` | string | yes |  | The value of the sync blocker context. |

### Tag

- Kind: structure
- A description of a resource tag.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..128 | The key of the resource tag. |
| `value` | string | yes | length 0..256 | The value of the resource tag. |

### TemplateSyncConfig

- Kind: structure
- The detail data for a template sync configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `templateName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The template name. |
| `templateType` | string | yes |  | The template type. |
| `repositoryProvider` | string | yes |  | The repository provider. |
| `repositoryName` | string | yes | length 1..100; pattern `[A-Za-z0-9_.-].*/[A-Za-z0-9_.-].*` | The repository name (for example, `myrepos/myrepo`). |
| `branch` | string | yes | length 1..200 | The repository branch. |
| `subdirectory` | string | no | length 1..4096 | A subdirectory path to your template bundle version. |

### TemplateVersionSourceInput

- Kind: union
- Template version source data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3` | [S3ObjectSource](shapes-1.md#s3objectsource) | no |  | An S3 source object that includes the template bundle S3 path and name for a template minor version. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | sensitive |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The input is invalid or an out-of-range value was supplied for the input parameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | sensitive |  |

## Notes

- Removed upstream: `aws/api-models-aws` deleted the model of this service on 2026-12-23 (commit `f15c238ed6eb401c94110604ea97db8587cd4489`, https://github.com/aws/api-models-aws/commit/f15c238ed6eb401c94110604ea97db8587cd4489). This page is kept as generated from commit `b62fee37db08daa9e8155b8217b59c755bf40ea0` and is not regenerated from later commits.
- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/proton/service/2020-07-20/proton-2020-07-20.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
