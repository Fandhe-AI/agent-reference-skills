---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/proton/service/2020-07-20/proton-2020-07-20.json
---

# AWS Proton operations (proton) (part 1/2)

## Signature / Usage

Operations of `proton` (sdkId `Proton`, protocol `awsJson1_0`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AcceptEnvironmentAccountConnection`, built from the `awsJson1_0` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: AwsProton20200720.AcceptEnvironmentAccountConnection
```

## Options / Props

### `AcceptEnvironmentAccountConnection`

- Deprecated: AWS Proton is not accepting new customers.
- In a management account, an environment account connection request is accepted. When the environment account connection request is accepted, Proton can use the associated IAM role to provision environment infrastructure resources in the associated environment account.<br>For more information, see [Environment account connections](https://docs.aws.amazon.com/proton/latest/userguide/ag-env-account-connections.html) in the Proton User guide.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.AcceptEnvironmentAccountConnection`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `accept_environment_account_connection` (client `proton`)
- IAM actions: `proton:AcceptEnvironmentAccountConnection`
- Idempotent

Request (`AcceptEnvironmentAccountConnectionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the environment account connection. |

Response (`AcceptEnvironmentAccountConnectionOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `environmentAccountConnection` | [EnvironmentAccountConnection](shapes-1.md#environmentaccountconnection) |  | The environment account connection data that's returned by Proton. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CancelComponentDeployment`

- Deprecated: AWS Proton is not accepting new customers.
- Attempts to cancel a component deployment (for a component that is in the `IN_PROGRESS` deployment status).<br>For more information about components, see [Proton components](https://docs.aws.amazon.com/proton/latest/userguide/ag-components.html) in the Proton User Guide.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.CancelComponentDeployment`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `cancel_component_deployment` (client `proton`)
- IAM actions: `proton:CancelComponentDeployment`

Request (`CancelComponentDeploymentInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `componentName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the component with the deployment to cancel. |

Response (`CancelComponentDeploymentOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `component` | [Component](shapes-1.md#component) |  | The detailed data of the component with the deployment that is being canceled. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CancelEnvironmentDeployment`

- Deprecated: AWS Proton is not accepting new customers.
- Attempts to cancel an environment deployment on an UpdateEnvironment action, if the deployment is `IN_PROGRESS`. For more information, see [Update an environment](https://docs.aws.amazon.com/proton/latest/userguide/ag-env-update.html) in the Proton User guide.<br>The following list includes potential cancellation scenarios.<br>- If the cancellation attempt succeeds, the resulting deployment state is `CANCELLED`.<br>- If the cancellation attempt fails, the resulting deployment state is `FAILED`.<br>- If the current UpdateEnvironment action succeeds before the cancellation attempt starts, the resulting deployment state is `SUCCEEDED` and the cancellation attempt has no effect.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.CancelEnvironmentDeployment`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `cancel_environment_deployment` (client `proton`)
- IAM actions: `proton:CancelEnvironmentDeployment`

Request (`CancelEnvironmentDeploymentInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `environmentName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the environment with the deployment to cancel. |

Response (`CancelEnvironmentDeploymentOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `environment` | [Environment](shapes-1.md#environment) |  | The environment summary data that's returned by Proton. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CancelServiceInstanceDeployment`

- Deprecated: AWS Proton is not accepting new customers.
- Attempts to cancel a service instance deployment on an UpdateServiceInstance action, if the deployment is `IN_PROGRESS`. For more information, see [Update a service instance](https://docs.aws.amazon.com/proton/latest/userguide/ag-svc-instance-update.html) in the Proton User guide.<br>The following list includes potential cancellation scenarios.<br>- If the cancellation attempt succeeds, the resulting deployment state is `CANCELLED`.<br>- If the cancellation attempt fails, the resulting deployment state is `FAILED`.<br>- If the current UpdateServiceInstance action succeeds before the cancellation attempt starts, the resulting deployment state is `SUCCEEDED` and the cancellation attempt has no effect.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.CancelServiceInstanceDeployment`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `cancel_service_instance_deployment` (client `proton`)
- IAM actions: `proton:CancelServiceInstanceDeployment`

Request (`CancelServiceInstanceDeploymentInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceInstanceName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service instance with the deployment to cancel. |
| `serviceName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service with the service instance deployment to cancel. |

Response (`CancelServiceInstanceDeploymentOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `serviceInstance` | [ServiceInstance](shapes-1.md#serviceinstance) |  | The service instance summary data that's returned by Proton. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CancelServicePipelineDeployment`

- Deprecated: AWS Proton is not accepting new customers.
- Attempts to cancel a service pipeline deployment on an UpdateServicePipeline action, if the deployment is `IN_PROGRESS`. For more information, see [Update a service pipeline](https://docs.aws.amazon.com/proton/latest/userguide/ag-svc-pipeline-update.html) in the Proton User guide.<br>The following list includes potential cancellation scenarios.<br>- If the cancellation attempt succeeds, the resulting deployment state is `CANCELLED`.<br>- If the cancellation attempt fails, the resulting deployment state is `FAILED`.<br>- If the current UpdateServicePipeline action succeeds before the cancellation attempt starts, the resulting deployment state is `SUCCEEDED` and the cancellation attempt has no effect.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.CancelServicePipelineDeployment`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `cancel_service_pipeline_deployment` (client `proton`)
- IAM actions: `proton:CancelServicePipelineDeployment`

Request (`CancelServicePipelineDeploymentInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service with the service pipeline deployment to cancel. |

Response (`CancelServicePipelineDeploymentOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `pipeline` | [ServicePipeline](shapes-1.md#servicepipeline) |  | The service pipeline detail data that's returned by Proton. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateComponent`

- Deprecated: AWS Proton is not accepting new customers.
- Create an Proton component. A component is an infrastructure extension for a service instance.<br>For more information about components, see [Proton components](https://docs.aws.amazon.com/proton/latest/userguide/ag-components.html) in the Proton User Guide.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.CreateComponent`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `create_component` (client `proton`)
- IAM actions: `proton:CreateComponent`, `proton:TagResource`
- Idempotent

Request (`CreateComponentInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The customer-provided name of the component. |
| `description` | string | no | length 0..500; sensitive | An optional customer-provided description of the component. |
| `serviceName` | string | no | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service that `serviceInstanceName` is associated with. If you don't specify this, the component isn't attached to any service instance. Specify both `serviceInstanceName` and `serviceName` or neither of them. |
| `serviceInstanceName` | string | no | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service instance that you want to attach this component to. If you don't specify this, the component isn't attached to any service instance. Specify both `serviceInstanceName` and `serviceName` or neither of them. |
| `environmentName` | string | no | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the Proton environment that you want to associate this component with. You must specify this when you don't specify `serviceInstanceName` and `serviceName`. |
| `templateFile` | string | yes | length 1..51200; sensitive | A path to the Infrastructure as Code (IaC) file describing infrastructure that a custom component provisions.<br>Note:<br>Components support a single IaC file, even if you use Terraform as your template language. |
| `manifest` | string | yes | length 1..1024; sensitive | A path to a manifest file that lists the Infrastructure as Code (IaC) file, template language, and rendering engine for infrastructure that a custom component provisions. |
| `serviceSpec` | string | no | length 1..51200; sensitive | The service spec that you want the component to use to access service inputs. Set this only when you attach the component to a service instance. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..50 | An optional list of metadata items that you can associate with the Proton component. A tag is a key-value pair.<br>For more information, see [Proton resources and tagging](https://docs.aws.amazon.com/proton/latest/userguide/resources.html) in the Proton User Guide. |
| `clientToken` | string | no | length ..64; pattern `^[!-~]*$` | The client token for the created component. |

Response (`CreateComponentOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `component` | [Component](shapes-1.md#component) |  | The detailed data of the created component. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateEnvironment`

- Deprecated: AWS Proton is not accepting new customers.
- Deploy a new environment. An Proton environment is created from an environment template that defines infrastructure and resources that can be shared across services.<br>You can provision environments using the following methods:<br>- Amazon Web Services-managed provisioning: Proton makes direct calls to provision your resources.<br>- Self-managed provisioning: Proton makes pull requests on your repository to provide compiled infrastructure as code (IaC) files that your IaC engine uses to provision resources.<br>For more information, see [Environments](https://docs.aws.amazon.com/proton/latest/userguide/ag-environments.html) and [Provisioning methods](https://docs.aws.amazon.com/proton/latest/userguide/ag-works-prov-methods.html) in the Proton User Guide.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.CreateEnvironment`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `create_environment` (client `proton`)
- IAM actions: `proton:CreateEnvironment`, `proton:TagResource`, `iam:PassRole`
- Idempotent

Request (`CreateEnvironmentInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the environment. |
| `templateName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the environment template. For more information, see [Environment Templates](https://docs.aws.amazon.com/proton/latest/userguide/ag-templates.html) in the Proton User Guide. |
| `templateMajorVersion` | string | yes | length 1..20; pattern `^(0\|([1-9]{1}\d*))$` | The major version of the environment template. |
| `templateMinorVersion` | string | no | length 1..20; pattern `^(0\|([1-9]{1}\d*))$` | The minor version of the environment template. |
| `description` | string | no | length 0..500; sensitive | A description of the environment that's being created and deployed. |
| `spec` | string | yes | length 1..51200; sensitive | A YAML formatted string that provides inputs as defined in the environment template bundle schema file. For more information, see [Environments](https://docs.aws.amazon.com/proton/latest/userguide/ag-environments.html) in the Proton User Guide. |
| `protonServiceRoleArn` | string | no | length 1..200; pattern `^arn:(aws\|aws-cn\|aws-us-gov):[a-zA-Z0-9-]+:[a-zA-Z0-9-]*:\d{12}:([\w+=,.@-]+[/:])*[\w+=,.@-]+$` | The Amazon Resource Name (ARN) of the Proton service role that allows Proton to make calls to other services on your behalf.<br>To use Amazon Web Services-managed provisioning for the environment, specify either the `environmentAccountConnectionId` or `protonServiceRoleArn` parameter and omit the `provisioningRepository` parameter. |
| `environmentAccountConnectionId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the environment account connection that you provide if you're provisioning your environment infrastructure resources to an environment account. For more information, see [Environment account connections](https://docs.aws.amazon.com/proton/latest/userguide/ag-env-account-connections.html) in the Proton User guide.<br>To use Amazon Web Services-managed provisioning for the environment, specify either the `environmentAccountConnectionId` or `protonServiceRoleArn` parameter and omit the `provisioningRepository` parameter. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..50 | An optional list of metadata items that you can associate with the Proton environment. A tag is a key-value pair.<br>For more information, see [Proton resources and tagging](https://docs.aws.amazon.com/proton/latest/userguide/resources.html) in the Proton User Guide. |
| `provisioningRepository` | [RepositoryBranchInput](shapes-1.md#repositorybranchinput) | no |  | The linked repository that you use to host your rendered infrastructure templates for self-managed provisioning. A linked repository is a repository that has been registered with Proton. For more information, see CreateRepository.<br>To use self-managed provisioning for the environment, specify this parameter and omit the `environmentAccountConnectionId` and `protonServiceRoleArn` parameters. |
| `componentRoleArn` | string | no | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):iam::\d{12}:role/([\w+=,.@-]{1,512}[/:])*([\w+=,.@-]{1,64})$` | The Amazon Resource Name (ARN) of the IAM service role that Proton uses when provisioning directly defined components in this environment. It determines the scope of infrastructure that a component can provision.<br>You must specify `componentRoleArn` to allow directly defined components to be associated with this environment.<br>For more information about components, see [Proton components](https://docs.aws.amazon.com/proton/latest/userguide/ag-components.html) in the Proton User Guide. |
| `codebuildRoleArn` | string | no | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):iam::\d{12}:role/([\w+=,.@-]{1,512}[/:])*([\w+=,.@-]{1,64})$` | The Amazon Resource Name (ARN) of the IAM service role that allows Proton to provision infrastructure using CodeBuild-based provisioning on your behalf.<br>To use CodeBuild-based provisioning for the environment or for any service instance running in the environment, specify either the `environmentAccountConnectionId` or `codebuildRoleArn` parameter. |

Response (`CreateEnvironmentOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `environment` | [Environment](shapes-1.md#environment) |  | The environment detail data that's returned by Proton. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateEnvironmentAccountConnection`

- Deprecated: AWS Proton is not accepting new customers.
- Create an environment account connection in an environment account so that environment infrastructure resources can be provisioned in the environment account from a management account.<br>An environment account connection is a secure bi-directional connection between a management account and an environment account that maintains authorization and permissions. For more information, see [Environment account connections](https://docs.aws.amazon.com/proton/latest/userguide/ag-env-account-connections.html) in the Proton User guide.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.CreateEnvironmentAccountConnection`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `create_environment_account_connection` (client `proton`)
- IAM actions: `proton:CreateEnvironmentAccountConnection`, `proton:TagResource`, `iam:PassRole`
- Idempotent

Request (`CreateEnvironmentAccountConnectionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientToken` | string | no | length ..64; pattern `^[!-~]*$` | When included, if two identical requests are made with the same client token, Proton returns the environment account connection that the first request created. |
| `managementAccountId` | string | yes | pattern `^\d{12}$` | The ID of the management account that accepts or rejects the environment account connection. You create and manage the Proton environment in this account. If the management account accepts the environment account connection, Proton can use the associated IAM role to provision environment infrastructure resources in the associated environment account. |
| `roleArn` | string | no | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):iam::\d{12}:role/([\w+=,.@-]{1,512}[/:])*([\w+=,.@-]{1,64})$` | The Amazon Resource Name (ARN) of the IAM service role that's created in the environment account. Proton uses this role to provision infrastructure resources in the associated environment account. |
| `environmentName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the Proton environment that's created in the associated management account. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..50 | An optional list of metadata items that you can associate with the Proton environment account connection. A tag is a key-value pair.<br>For more information, see [Proton resources and tagging](https://docs.aws.amazon.com/proton/latest/userguide/resources.html) in the Proton User Guide. |
| `componentRoleArn` | string | no | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):iam::\d{12}:role/([\w+=,.@-]{1,512}[/:])*([\w+=,.@-]{1,64})$` | The Amazon Resource Name (ARN) of the IAM service role that Proton uses when provisioning directly defined components in the associated environment account. It determines the scope of infrastructure that a component can provision in the account.<br>You must specify `componentRoleArn` to allow directly defined components to be associated with any environments running in this account.<br>For more information about components, see [Proton components](https://docs.aws.amazon.com/proton/latest/userguide/ag-components.html) in the Proton User Guide. |
| `codebuildRoleArn` | string | no | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):iam::\d{12}:role/([\w+=,.@-]{1,512}[/:])*([\w+=,.@-]{1,64})$` | The Amazon Resource Name (ARN) of an IAM service role in the environment account. Proton uses this role to provision infrastructure resources using CodeBuild-based provisioning in the associated environment account. |

Response (`CreateEnvironmentAccountConnectionOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `environmentAccountConnection` | [EnvironmentAccountConnection](shapes-1.md#environmentaccountconnection) |  | The environment account connection detail data that's returned by Proton. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateEnvironmentTemplate`

- Deprecated: AWS Proton is not accepting new customers.
- Create an environment template for Proton. For more information, see [Environment Templates](https://docs.aws.amazon.com/proton/latest/userguide/ag-templates.html) in the Proton User Guide.<br>You can create an environment template in one of the two following ways:<br>- Register and publish a standard environment template that instructs Proton to deploy and manage environment infrastructure.<br>- Register and publish a customer managed environment template that connects Proton to your existing provisioned infrastructure that you manage. Proton doesn't manage your existing provisioned infrastructure. To create an environment template for customer provisioned and managed infrastructure, include the `provisioning` parameter and set the value to `CUSTOMER_MANAGED`. For more information, see [Register and publish an environment template](https://docs.aws.amazon.com/proton/latest/userguide/template-create.html) in the Proton User Guide.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.CreateEnvironmentTemplate`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `create_environment_template` (client `proton`)
- IAM actions: `proton:CreateEnvironmentTemplate`, `proton:TagResource`
- Idempotent

Request (`CreateEnvironmentTemplateInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the environment template. |
| `displayName` | string | no | length 1..100; sensitive | The environment template name as displayed in the developer interface. |
| `description` | string | no | length 0..500; sensitive | A description of the environment template. |
| `encryptionKey` | string | no | length 1..200; pattern `^arn:(aws\|aws-cn\|aws-us-gov):[a-zA-Z0-9-]+:[a-zA-Z0-9-]*:\d{12}:([\w+=,.@-]+[/:])*[\w+=,.@-]+$` | A customer provided encryption key that Proton uses to encrypt data. |
| `provisioning` | string | no |  | When included, indicates that the environment template is for customer provisioned and managed infrastructure. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..50 | An optional list of metadata items that you can associate with the Proton environment template. A tag is a key-value pair.<br>For more information, see [Proton resources and tagging](https://docs.aws.amazon.com/proton/latest/userguide/resources.html) in the Proton User Guide. |

Response (`CreateEnvironmentTemplateOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `environmentTemplate` | [EnvironmentTemplate](shapes-1.md#environmenttemplate) |  | The environment template detail data that's returned by Proton. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateEnvironmentTemplateVersion`

- Deprecated: AWS Proton is not accepting new customers.
- Create a new major or minor version of an environment template. A major version of an environment template is a version that isn't backwards compatible. A minor version of an environment template is a version that's backwards compatible within its major version.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.CreateEnvironmentTemplateVersion`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `create_environment_template_version` (client `proton`)
- IAM actions: `proton:CreateEnvironmentTemplateVersion`, `proton:TagResource`
- Idempotent

Request (`CreateEnvironmentTemplateVersionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientToken` | string | no | length ..64; pattern `^[!-~]*$` | When included, if two identical requests are made with the same client token, Proton returns the environment template version that the first request created. |
| `templateName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the environment template. |
| `description` | string | no | length 0..500; sensitive | A description of the new version of an environment template. |
| `majorVersion` | string | no | length 1..20; pattern `^(0\|([1-9]{1}\d*))$` | To create a new minor version of the environment template, include `major Version`.<br>To create a new major and minor version of the environment template, exclude `major Version`. |
| `source` | [TemplateVersionSourceInput](shapes-1.md#templateversionsourceinput) | yes |  | An object that includes the template bundle S3 bucket path and name for the new version of an template. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..50 | An optional list of metadata items that you can associate with the Proton environment template version. A tag is a key-value pair.<br>For more information, see [Proton resources and tagging](https://docs.aws.amazon.com/proton/latest/userguide/resources.html) in the Proton User Guide. |

Response (`CreateEnvironmentTemplateVersionOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `environmentTemplateVersion` | [EnvironmentTemplateVersion](shapes-1.md#environmenttemplateversion) |  | The environment template detail data that's returned by Proton. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateRepository`

- Deprecated: AWS Proton is not accepting new customers.
- Create and register a link to a repository. Proton uses the link to repeatedly access the repository, to either push to it (self-managed provisioning) or pull from it (template sync). You can share a linked repository across multiple resources (like environments using self-managed provisioning, or synced templates). When you create a repository link, Proton creates a [service-linked role](https://docs.aws.amazon.com/proton/latest/userguide/using-service-linked-roles.html) for you.<br>For more information, see [Self-managed provisioning](https://docs.aws.amazon.com/proton/latest/userguide/ag-works-prov-methods.html#ag-works-prov-methods-self), [Template bundles](https://docs.aws.amazon.com/proton/latest/userguide/ag-template-authoring.html#ag-template-bundles), and [Template sync configurations](https://docs.aws.amazon.com/proton/latest/userguide/ag-template-sync-configs.html) in the Proton User Guide.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.CreateRepository`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `create_repository` (client `proton`)
- IAM actions: `proton:CreateRepository`, `codestar-connections:PassConnection`
- Idempotent

Request (`CreateRepositoryInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `provider` | string | yes |  | The repository provider. |
| `name` | string | yes | length 1..100; pattern `[A-Za-z0-9_.-].*/[A-Za-z0-9_.-].*` | The repository name (for example, `myrepos/myrepo`). |
| `connectionArn` | string | yes | length 1..200; pattern `^arn:(aws\|aws-cn\|aws-us-gov):[a-zA-Z0-9-]+:[a-zA-Z0-9-]*:\d{12}:([\w+=,.@-]+[/:])*[\w+=,.@-]+$` | The Amazon Resource Name (ARN) of your AWS CodeStar connection that connects Proton to your repository provider account. For more information, see [Setting up for Proton](https://docs.aws.amazon.com/proton/latest/userguide/setting-up-for-service.html) in the Proton User Guide. |
| `encryptionKey` | string | no | length 1..200; pattern `^arn:(aws\|aws-cn\|aws-us-gov):[a-zA-Z0-9-]+:[a-zA-Z0-9-]*:\d{12}:([\w+=,.@-]+[/:])*[\w+=,.@-]+$` | The ARN of your customer Amazon Web Services Key Management Service (Amazon Web Services KMS) key. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..50 | An optional list of metadata items that you can associate with the Proton repository. A tag is a key-value pair.<br>For more information, see [Proton resources and tagging](https://docs.aws.amazon.com/proton/latest/userguide/resources.html) in the Proton User Guide. |

Response (`CreateRepositoryOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `repository` | [Repository](shapes-1.md#repository) |  | The repository link's detail data that's returned by Proton. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateService`

- Deprecated: AWS Proton is not accepting new customers.
- Create an Proton service. An Proton service is an instantiation of a service template and often includes several service instances and pipeline. For more information, see [Services](https://docs.aws.amazon.com/proton/latest/userguide/ag-services.html) in the Proton User Guide.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.CreateService`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `create_service` (client `proton`)
- IAM actions: `proton:CreateService`, `proton:TagResource`, `codestar-connections:PassConnection`
- Idempotent

Request (`CreateServiceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The service name. |
| `description` | string | no | length 0..500; sensitive | A description of the Proton service. |
| `templateName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service template that's used to create the service. |
| `templateMajorVersion` | string | yes | length 1..20; pattern `^(0\|([1-9]{1}\d*))$` | The major version of the service template that was used to create the service. |
| `templateMinorVersion` | string | no | length 1..20; pattern `^(0\|([1-9]{1}\d*))$` | The minor version of the service template that was used to create the service. |
| `spec` | string | yes | length 1..51200; sensitive | A link to a spec file that provides inputs as defined in the service template bundle schema file. The spec file is in YAML format. Don’t include pipeline inputs in the spec if your service template doesn’t include a service pipeline. For more information, see [Create a service](https://docs.aws.amazon.com/proton/latest/userguide/ag-create-svc.html) in the Proton User Guide. |
| `repositoryConnectionArn` | string | no | length 1..200; pattern `^arn:(aws\|aws-cn\|aws-us-gov):[a-zA-Z0-9-]+:[a-zA-Z0-9-]*:\d{12}:([\w+=,.@-]+[/:])*[\w+=,.@-]+$` | The Amazon Resource Name (ARN) of the repository connection. For more information, see [Setting up an AWS CodeStar connection](https://docs.aws.amazon.com/proton/latest/userguide/setting-up-for-service.html#setting-up-vcontrol) in the Proton User Guide. Don't include this parameter if your service template doesn't include a service pipeline. |
| `repositoryId` | string | no | length 1..200 | The ID of the code repository. Don't include this parameter if your service template doesn't include a service pipeline. |
| `branchName` | string | no | length 1..200 | The name of the code repository branch that holds the code that's deployed in Proton. Don't include this parameter if your service template doesn't include a service pipeline. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..50 | An optional list of metadata items that you can associate with the Proton service. A tag is a key-value pair.<br>For more information, see [Proton resources and tagging](https://docs.aws.amazon.com/proton/latest/userguide/resources.html) in the Proton User Guide. |

Response (`CreateServiceOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `service` | [Service](shapes-1.md#service) |  | The service detail data that's returned by Proton. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateServiceInstance`

- Deprecated: AWS Proton is not accepting new customers.
- Create a service instance.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.CreateServiceInstance`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `create_service_instance` (client `proton`)
- IAM actions: `proton:CreateServiceInstance`, `proton:TagResource`
- Idempotent

Request (`CreateServiceInstanceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service instance to create. |
| `serviceName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service the service instance is added to. |
| `spec` | string | yes | length 1..51200; sensitive | The spec for the service instance you want to create. |
| `templateMajorVersion` | string | no | length 1..20; pattern `^(0\|([1-9]{1}\d*))$` | To create a new major and minor version of the service template, exclude `major Version`. |
| `templateMinorVersion` | string | no | length 1..20; pattern `^(0\|([1-9]{1}\d*))$` | To create a new minor version of the service template, include a `major Version`. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..50 | An optional list of metadata items that you can associate with the Proton service instance. A tag is a key-value pair.<br>For more information, see [Proton resources and tagging](https://docs.aws.amazon.com/proton/latest/userguide/resources.html) in the Proton User Guide. |
| `clientToken` | string | no | length ..64; pattern `^[!-~]*$` | The client token of the service instance to create. |

Response (`CreateServiceInstanceOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `serviceInstance` | [ServiceInstance](shapes-1.md#serviceinstance) |  | The detailed data of the service instance being created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateServiceSyncConfig`

- Deprecated: AWS Proton is not accepting new customers.
- Create the Proton Ops configuration file.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.CreateServiceSyncConfig`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `create_service_sync_config` (client `proton`)
- IAM actions: `proton:CreateServiceSyncConfig`
- Idempotent

Request (`CreateServiceSyncConfigInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service the Proton Ops file is for. |
| `repositoryProvider` | string | yes |  | The provider type for your repository. |
| `repositoryName` | string | yes | length 1..100; pattern `[A-Za-z0-9_.-].*/[A-Za-z0-9_.-].*` | The repository name. |
| `branch` | string | yes | length 1..200 | The repository branch for your Proton Ops file. |
| `filePath` | string | yes | length 1..4096 | The path to the Proton Ops file. |

Response (`CreateServiceSyncConfigOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `serviceSyncConfig` | [ServiceSyncConfig](shapes-1.md#servicesyncconfig) |  | The detailed data of the Proton Ops file. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateServiceTemplate`

- Deprecated: AWS Proton is not accepting new customers.
- Create a service template. The administrator creates a service template to define standardized infrastructure and an optional CI/CD service pipeline. Developers, in turn, select the service template from Proton. If the selected service template includes a service pipeline definition, they provide a link to their source code repository. Proton then deploys and manages the infrastructure defined by the selected service template. For more information, see [Proton templates](https://docs.aws.amazon.com/proton/latest/userguide/ag-templates.html) in the Proton User Guide.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.CreateServiceTemplate`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `create_service_template` (client `proton`)
- IAM actions: `proton:CreateServiceTemplate`, `proton:TagResource`
- Idempotent

Request (`CreateServiceTemplateInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service template. |
| `displayName` | string | no | length 1..100; sensitive | The name of the service template as displayed in the developer interface. |
| `description` | string | no | length 0..500; sensitive | A description of the service template. |
| `encryptionKey` | string | no | length 1..200; pattern `^arn:(aws\|aws-cn\|aws-us-gov):[a-zA-Z0-9-]+:[a-zA-Z0-9-]*:\d{12}:([\w+=,.@-]+[/:])*[\w+=,.@-]+$` | A customer provided encryption key that's used to encrypt data. |
| `pipelineProvisioning` | string | no |  | By default, Proton provides a service pipeline for your service. When this parameter is included, it indicates that an Proton service pipeline isn't provided for your service. After it's included, it can't be changed. For more information, see [Template bundles](https://docs.aws.amazon.com/proton/latest/userguide/ag-template-authoring.html#ag-template-bundles) in the Proton User Guide. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..50 | An optional list of metadata items that you can associate with the Proton service template. A tag is a key-value pair.<br>For more information, see [Proton resources and tagging](https://docs.aws.amazon.com/proton/latest/userguide/resources.html) in the Proton User Guide. |

Response (`CreateServiceTemplateOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `serviceTemplate` | [ServiceTemplate](shapes-1.md#servicetemplate) |  | The service template detail data that's returned by Proton. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateServiceTemplateVersion`

- Deprecated: AWS Proton is not accepting new customers.
- Create a new major or minor version of a service template. A major version of a service template is a version that isn't backward compatible. A minor version of a service template is a version that's backward compatible within its major version.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.CreateServiceTemplateVersion`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `create_service_template_version` (client `proton`)
- IAM actions: `proton:CreateServiceTemplateVersion`, `proton:TagResource`
- Idempotent

Request (`CreateServiceTemplateVersionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientToken` | string | no | length ..64; pattern `^[!-~]*$` | When included, if two identical requests are made with the same client token, Proton returns the service template version that the first request created. |
| `templateName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service template. |
| `description` | string | no | length 0..500; sensitive | A description of the new version of a service template. |
| `majorVersion` | string | no | length 1..20; pattern `^(0\|([1-9]{1}\d*))$` | To create a new minor version of the service template, include a `major Version`.<br>To create a new major and minor version of the service template, exclude `major Version`. |
| `source` | [TemplateVersionSourceInput](shapes-1.md#templateversionsourceinput) | yes |  | An object that includes the template bundle S3 bucket path and name for the new version of a service template. |
| `compatibleEnvironmentTemplates` | list<[CompatibleEnvironmentTemplateInput](shapes-1.md#compatibleenvironmenttemplateinput)> | yes | length 1..10 | An array of environment template objects that are compatible with the new service template version. A service instance based on this service template version can run in environments based on compatible templates. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..50 | An optional list of metadata items that you can associate with the Proton service template version. A tag is a key-value pair.<br>For more information, see [Proton resources and tagging](https://docs.aws.amazon.com/proton/latest/userguide/resources.html) in the Proton User Guide. |
| `supportedComponentSources` | list<string> | no |  | An array of supported component sources. Components with supported sources can be attached to service instances based on this service template version.<br>For more information about components, see [Proton components](https://docs.aws.amazon.com/proton/latest/userguide/ag-components.html) in the Proton User Guide. |

Response (`CreateServiceTemplateVersionOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `serviceTemplateVersion` | [ServiceTemplateVersion](shapes-1.md#servicetemplateversion) |  | The service template version summary of detail data that's returned by Proton. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateTemplateSyncConfig`

- Deprecated: AWS Proton is not accepting new customers.
- Set up a template to create new template versions automatically by tracking a linked repository. A linked repository is a repository that has been registered with Proton. For more information, see CreateRepository.<br>When a commit is pushed to your linked repository, Proton checks for changes to your repository template bundles. If it detects a template bundle change, a new major or minor version of its template is created, if the version doesn’t already exist. For more information, see [Template sync configurations](https://docs.aws.amazon.com/proton/latest/userguide/ag-template-sync-configs.html) in the Proton User Guide.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.CreateTemplateSyncConfig`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `create_template_sync_config` (client `proton`)
- IAM actions: `proton:CreateTemplateSyncConfig`
- Idempotent

Request (`CreateTemplateSyncConfigInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `templateName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of your registered template. |
| `templateType` | string | yes |  | The type of the registered template. |
| `repositoryProvider` | string | yes |  | The provider type for your repository. |
| `repositoryName` | string | yes | length 1..100; pattern `[A-Za-z0-9_.-].*/[A-Za-z0-9_.-].*` | The repository name (for example, `myrepos/myrepo`). |
| `branch` | string | yes | length 1..200 | The repository branch for your template. |
| `subdirectory` | string | no | length 1..4096 | A repository subdirectory path to your template bundle directory. When included, Proton limits the template bundle search to this repository directory. |

Response (`CreateTemplateSyncConfigOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `templateSyncConfig` | [TemplateSyncConfig](shapes-1.md#templatesyncconfig) |  | The template sync configuration detail data that's returned by Proton. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteComponent`

- Deprecated: AWS Proton is not accepting new customers.
- Delete an Proton component resource.<br>For more information about components, see [Proton components](https://docs.aws.amazon.com/proton/latest/userguide/ag-components.html) in the Proton User Guide.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.DeleteComponent`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `delete_component` (client `proton`)
- IAM actions: `proton:DeleteComponent`
- Idempotent

Request (`DeleteComponentInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the component to delete. |

Response (`DeleteComponentOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `component` | [Component](shapes-1.md#component) |  | The detailed data of the component being deleted. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteDeployment`

- Deprecated: AWS Proton is not accepting new customers.
- Delete the deployment.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.DeleteDeployment`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `delete_deployment` (client `proton`)
- IAM actions: `proton:DeleteDeployment`
- Idempotent

Request (`DeleteDeploymentInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the deployment to delete. |

Response (`DeleteDeploymentOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `deployment` | [Deployment](shapes-1.md#deployment) |  | The detailed data of the deployment being deleted. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteEnvironment`

- Deprecated: AWS Proton is not accepting new customers.
- Delete an environment.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.DeleteEnvironment`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `delete_environment` (client `proton`)
- IAM actions: `proton:DeleteEnvironment`
- Idempotent

Request (`DeleteEnvironmentInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the environment to delete. |

Response (`DeleteEnvironmentOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `environment` | [Environment](shapes-1.md#environment) |  | The detailed data of the environment being deleted. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteEnvironmentAccountConnection`

- Deprecated: AWS Proton is not accepting new customers.
- In an environment account, delete an environment account connection.<br>After you delete an environment account connection that’s in use by an Proton environment, Proton can’t manage the environment infrastructure resources until a new environment account connection is accepted for the environment account and associated environment. You're responsible for cleaning up provisioned resources that remain without an environment connection.<br>For more information, see [Environment account connections](https://docs.aws.amazon.com/proton/latest/userguide/ag-env-account-connections.html) in the Proton User guide.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.DeleteEnvironmentAccountConnection`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `delete_environment_account_connection` (client `proton`)
- IAM actions: `proton:DeleteEnvironmentAccountConnection`
- Idempotent

Request (`DeleteEnvironmentAccountConnectionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the environment account connection to delete. |

Response (`DeleteEnvironmentAccountConnectionOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `environmentAccountConnection` | [EnvironmentAccountConnection](shapes-1.md#environmentaccountconnection) |  | The detailed data of the environment account connection being deleted. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteEnvironmentTemplate`

- Deprecated: AWS Proton is not accepting new customers.
- If no other major or minor versions of an environment template exist, delete the environment template.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.DeleteEnvironmentTemplate`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `delete_environment_template` (client `proton`)
- IAM actions: `proton:DeleteEnvironmentTemplate`
- Idempotent

Request (`DeleteEnvironmentTemplateInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the environment template to delete. |

Response (`DeleteEnvironmentTemplateOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `environmentTemplate` | [EnvironmentTemplate](shapes-1.md#environmenttemplate) |  | The detailed data of the environment template being deleted. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteEnvironmentTemplateVersion`

- Deprecated: AWS Proton is not accepting new customers.
- If no other minor versions of an environment template exist, delete a major version of the environment template if it's not the `Recommended` version. Delete the `Recommended` version of the environment template if no other major versions or minor versions of the environment template exist. A major version of an environment template is a version that's not backward compatible.<br>Delete a minor version of an environment template if it isn't the `Recommended` version. Delete a `Recommended` minor version of the environment template if no other minor versions of the environment template exist. A minor version of an environment template is a version that's backward compatible.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.DeleteEnvironmentTemplateVersion`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `delete_environment_template_version` (client `proton`)
- IAM actions: `proton:DeleteEnvironmentTemplateVersion`
- Idempotent

Request (`DeleteEnvironmentTemplateVersionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `templateName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the environment template. |
| `majorVersion` | string | yes | length 1..20; pattern `^(0\|([1-9]{1}\d*))$` | The environment template major version to delete. |
| `minorVersion` | string | yes | length 1..20; pattern `^(0\|([1-9]{1}\d*))$` | The environment template minor version to delete. |

Response (`DeleteEnvironmentTemplateVersionOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `environmentTemplateVersion` | [EnvironmentTemplateVersion](shapes-1.md#environmenttemplateversion) |  | The detailed data of the environment template version being deleted. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteRepository`

- Deprecated: AWS Proton is not accepting new customers.
- De-register and unlink your repository.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.DeleteRepository`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `delete_repository` (client `proton`)
- IAM actions: `proton:DeleteRepository`
- Idempotent

Request (`DeleteRepositoryInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `provider` | string | yes |  | The repository provider. |
| `name` | string | yes | length 1..100; pattern `[A-Za-z0-9_.-].*/[A-Za-z0-9_.-].*` | The repository name. |

Response (`DeleteRepositoryOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `repository` | [Repository](shapes-1.md#repository) |  | The deleted repository link's detail data that's returned by Proton. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteService`

- Deprecated: AWS Proton is not accepting new customers.
- Delete a service, with its instances and pipeline.<br>Note:<br>You can't delete a service if it has any service instances that have components attached to them.<br>For more information about components, see [Proton components](https://docs.aws.amazon.com/proton/latest/userguide/ag-components.html) in the Proton User Guide.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.DeleteService`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `delete_service` (client `proton`)
- IAM actions: `proton:DeleteService`
- Idempotent

Request (`DeleteServiceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service to delete. |

Response (`DeleteServiceOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `service` | [Service](shapes-1.md#service) |  | The detailed data of the service being deleted. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteServiceSyncConfig`

- Deprecated: AWS Proton is not accepting new customers.
- Delete the Proton Ops file.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.DeleteServiceSyncConfig`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `delete_service_sync_config` (client `proton`)
- IAM actions: `proton:DeleteServiceSyncConfig`
- Idempotent

Request (`DeleteServiceSyncConfigInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service that you want to delete the service sync configuration for. |

Response (`DeleteServiceSyncConfigOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `serviceSyncConfig` | [ServiceSyncConfig](shapes-1.md#servicesyncconfig) |  | The detailed data for the service sync config. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteServiceTemplate`

- Deprecated: AWS Proton is not accepting new customers.
- If no other major or minor versions of the service template exist, delete the service template.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.DeleteServiceTemplate`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `delete_service_template` (client `proton`)
- IAM actions: `proton:DeleteServiceTemplate`
- Idempotent

Request (`DeleteServiceTemplateInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service template to delete. |

Response (`DeleteServiceTemplateOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `serviceTemplate` | [ServiceTemplate](shapes-1.md#servicetemplate) |  | The detailed data of the service template being deleted. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteServiceTemplateVersion`

- Deprecated: AWS Proton is not accepting new customers.
- If no other minor versions of a service template exist, delete a major version of the service template if it's not the `Recommended` version. Delete the `Recommended` version of the service template if no other major versions or minor versions of the service template exist. A major version of a service template is a version that isn't backwards compatible.<br>Delete a minor version of a service template if it's not the `Recommended` version. Delete a `Recommended` minor version of the service template if no other minor versions of the service template exist. A minor version of a service template is a version that's backwards compatible.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.DeleteServiceTemplateVersion`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `delete_service_template_version` (client `proton`)
- IAM actions: `proton:DeleteServiceTemplateVersion`
- Idempotent

Request (`DeleteServiceTemplateVersionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `templateName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service template. |
| `majorVersion` | string | yes | length 1..20; pattern `^(0\|([1-9]{1}\d*))$` | The service template major version to delete. |
| `minorVersion` | string | yes | length 1..20; pattern `^(0\|([1-9]{1}\d*))$` | The service template minor version to delete. |

Response (`DeleteServiceTemplateVersionOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `serviceTemplateVersion` | [ServiceTemplateVersion](shapes-1.md#servicetemplateversion) |  | The detailed data of the service template version being deleted. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteTemplateSyncConfig`

- Deprecated: AWS Proton is not accepting new customers.
- Delete a template sync configuration.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.DeleteTemplateSyncConfig`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `delete_template_sync_config` (client `proton`)
- IAM actions: `proton:DeleteTemplateSyncConfig`
- Idempotent

Request (`DeleteTemplateSyncConfigInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `templateName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The template name. |
| `templateType` | string | yes |  | The template type. |

Response (`DeleteTemplateSyncConfigOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `templateSyncConfig` | [TemplateSyncConfig](shapes-1.md#templatesyncconfig) |  | The template sync configuration detail data that's returned by Proton. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetAccountSettings`

- Deprecated: AWS Proton is not accepting new customers.
- Get detail data for Proton account-wide settings.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.GetAccountSettings`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `get_account_settings` (client `proton`)
- IAM actions: `proton:GetAccountSettings`
- Read-only

Request (`GetAccountSettingsInput`):

(no members)

Response (`GetAccountSettingsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `accountSettings` | [AccountSettings](shapes-1.md#accountsettings) |  | The Proton pipeline service role detail data that's returned by Proton. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetComponent`

- Deprecated: AWS Proton is not accepting new customers.
- Get detailed data for a component.<br>For more information about components, see [Proton components](https://docs.aws.amazon.com/proton/latest/userguide/ag-components.html) in the Proton User Guide.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.GetComponent`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `get_component` (client `proton`)
- IAM actions: `proton:GetComponent`
- Read-only

Request (`GetComponentInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the component that you want to get the detailed data for. |

Response (`GetComponentOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `component` | [Component](shapes-1.md#component) |  | The detailed data of the requested component. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetDeployment`

- Deprecated: AWS Proton is not accepting new customers.
- Get detailed data for a deployment.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.GetDeployment`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `get_deployment` (client `proton`)
- IAM actions: `proton:GetComponent`, `proton:GetDeployment`, `proton:GetEnvironment`, `proton:GetService`, `proton:GetServiceInstance`
- Read-only

Request (`GetDeploymentInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the deployment that you want to get the detailed data for. |
| `environmentName` | string | no | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of a environment that you want to get the detailed data for. |
| `serviceName` | string | no | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service associated with the given deployment ID. |
| `serviceInstanceName` | string | no | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service instance associated with the given deployment ID. `serviceName` must be specified to identify the service instance. |
| `componentName` | string | no | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of a component that you want to get the detailed data for. |

Response (`GetDeploymentOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `deployment` | [Deployment](shapes-1.md#deployment) |  | The detailed data of the requested deployment. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetEnvironment`

- Deprecated: AWS Proton is not accepting new customers.
- Get detailed data for an environment.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.GetEnvironment`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `get_environment` (client `proton`)
- IAM actions: `proton:GetEnvironment`
- Read-only

Request (`GetEnvironmentInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the environment that you want to get the detailed data for. |

Response (`GetEnvironmentOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `environment` | [Environment](shapes-1.md#environment) |  | The detailed data of the requested environment. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetEnvironmentAccountConnection`

- Deprecated: AWS Proton is not accepting new customers.
- In an environment account, get the detailed data for an environment account connection.<br>For more information, see [Environment account connections](https://docs.aws.amazon.com/proton/latest/userguide/ag-env-account-connections.html) in the Proton User guide.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.GetEnvironmentAccountConnection`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `get_environment_account_connection` (client `proton`)
- IAM actions: `proton:GetEnvironmentAccountConnection`
- Read-only

Request (`GetEnvironmentAccountConnectionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the environment account connection that you want to get the detailed data for. |

Response (`GetEnvironmentAccountConnectionOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `environmentAccountConnection` | [EnvironmentAccountConnection](shapes-1.md#environmentaccountconnection) |  | The detailed data of the requested environment account connection. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetEnvironmentTemplate`

- Deprecated: AWS Proton is not accepting new customers.
- Get detailed data for an environment template.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.GetEnvironmentTemplate`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `get_environment_template` (client `proton`)
- IAM actions: `proton:GetEnvironmentTemplate`
- Read-only

Request (`GetEnvironmentTemplateInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the environment template that you want to get the detailed data for. |

Response (`GetEnvironmentTemplateOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `environmentTemplate` | [EnvironmentTemplate](shapes-1.md#environmenttemplate) |  | The detailed data of the requested environment template. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetEnvironmentTemplateVersion`

- Deprecated: AWS Proton is not accepting new customers.
- Get detailed data for a major or minor version of an environment template.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.GetEnvironmentTemplateVersion`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `get_environment_template_version` (client `proton`)
- IAM actions: `proton:GetEnvironmentTemplateVersion`
- Read-only

Request (`GetEnvironmentTemplateVersionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `templateName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the environment template a version of which you want to get detailed data for. |
| `majorVersion` | string | yes | length 1..20; pattern `^(0\|([1-9]{1}\d*))$` | To get environment template major version detail data, include `major Version`. |
| `minorVersion` | string | yes | length 1..20; pattern `^(0\|([1-9]{1}\d*))$` | To get environment template minor version detail data, include `minorVersion`. |

Response (`GetEnvironmentTemplateVersionOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `environmentTemplateVersion` | [EnvironmentTemplateVersion](shapes-1.md#environmenttemplateversion) |  | The detailed data of the requested environment template version. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetRepository`

- Deprecated: AWS Proton is not accepting new customers.
- Get detail data for a linked repository.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.GetRepository`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `get_repository` (client `proton`)
- IAM actions: `proton:GetRepository`
- Read-only

Request (`GetRepositoryInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `provider` | string | yes |  | The repository provider. |
| `name` | string | yes | length 1..100; pattern `[A-Za-z0-9_.-].*/[A-Za-z0-9_.-].*` | The repository name, for example `myrepos/myrepo`. |

Response (`GetRepositoryOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `repository` | [Repository](shapes-1.md#repository) |  | The repository link's detail data that's returned by Proton. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetRepositorySyncStatus`

- Deprecated: AWS Proton is not accepting new customers.
- Get the sync status of a repository used for Proton template sync. For more information about template sync, see .<br>Note:<br>A repository sync status isn't tied to the Proton Repository resource (or any other Proton resource). Therefore, tags on an Proton Repository resource have no effect on this action. Specifically, you can't use these tags to control access to this action using Attribute-based access control (ABAC).<br>For more information about ABAC, see [ABAC](https://docs.aws.amazon.com/proton/latest/userguide/security_iam_service-with-iam.html#security_iam_service-with-iam-tags) in the Proton User Guide.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.GetRepositorySyncStatus`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `get_repository_sync_status` (client `proton`)
- IAM actions: `proton:GetRepositorySyncStatus`

Request (`GetRepositorySyncStatusInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | yes | length 1..100; pattern `[A-Za-z0-9_.-].*/[A-Za-z0-9_.-].*` | The repository name. |
| `repositoryProvider` | string | yes |  | The repository provider. |
| `branch` | string | yes | length 1..200 | The repository branch. |
| `syncType` | string | yes |  | The repository sync type. |

Response (`GetRepositorySyncStatusOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `latestSync` | [RepositorySyncAttempt](shapes-1.md#repositorysyncattempt) |  | The repository sync status detail data that's returned by Proton. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetResourcesSummary`

- Deprecated: AWS Proton is not accepting new customers.
- Get counts of Proton resources.<br>For infrastructure-provisioning resources (environments, services, service instances, pipelines), the action returns staleness counts. A resource is stale when it's behind the recommended version of the Proton template that it uses and it needs an update to become current.<br>The action returns staleness counts (counts of resources that are up-to-date, behind a template major version, or behind a template minor version), the total number of resources, and the number of resources that are in a failed state, grouped by resource type. Components, environments, and service templates return less information - see the `components`, `environments`, and `serviceTemplates` field descriptions.<br>For context, the action also returns the total number of each type of Proton template in the Amazon Web Services account.<br>For more information, see [Proton dashboard](https://docs.aws.amazon.com/proton/latest/userguide/monitoring-dashboard.html) in the Proton User Guide.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.GetResourcesSummary`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `get_resources_summary` (client `proton`)
- IAM actions: `proton:GetResourcesSummary`
- Read-only

Request (`GetResourcesSummaryInput`):

(no members)

Response (`GetResourcesSummaryOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `counts` | [CountsSummary](shapes-1.md#countssummary) |  | Summary counts of each Proton resource type. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetService`

- Deprecated: AWS Proton is not accepting new customers.
- Get detailed data for a service.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.GetService`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `get_service` (client `proton`)
- IAM actions: `proton:GetService`
- Read-only

Request (`GetServiceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service that you want to get the detailed data for. |

Response (`GetServiceOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `service` | [Service](shapes-1.md#service) |  | The detailed data of the requested service. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetServiceInstance`

- Deprecated: AWS Proton is not accepting new customers.
- Get detailed data for a service instance. A service instance is an instantiation of service template and it runs in a specific environment.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.GetServiceInstance`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `get_service_instance` (client `proton`)
- IAM actions: `proton:GetServiceInstance`
- Read-only

Request (`GetServiceInstanceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of a service instance that you want to get the detailed data for. |
| `serviceName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service that you want the service instance input for. |

Response (`GetServiceInstanceOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `serviceInstance` | [ServiceInstance](shapes-1.md#serviceinstance) |  | The detailed data of the requested service instance. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetServiceInstanceSyncStatus`

- Deprecated: AWS Proton is not accepting new customers.
- Get the status of the synced service instance.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.GetServiceInstanceSyncStatus`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `get_service_instance_sync_status` (client `proton`)
- IAM actions: `proton:GetServiceInstanceSyncStatus`

Request (`GetServiceInstanceSyncStatusInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service that the service instance belongs to. |
| `serviceInstanceName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service instance that you want the sync status input for. |

Response (`GetServiceInstanceSyncStatusOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `latestSync` | [ResourceSyncAttempt](shapes-1.md#resourcesyncattempt) |  | The detailed data of the latest sync with the service instance. |
| `latestSuccessfulSync` | [ResourceSyncAttempt](shapes-1.md#resourcesyncattempt) |  | The detailed data of the latest successful sync with the service instance. |
| `desiredState` | [Revision](shapes-1.md#revision) |  | The service instance sync desired state that's returned by Proton |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetServiceSyncBlockerSummary`

- Deprecated: AWS Proton is not accepting new customers.
- Get detailed data for the service sync blocker summary.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.GetServiceSyncBlockerSummary`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `get_service_sync_blocker_summary` (client `proton`)
- IAM actions: `proton:GetServiceSyncBlockerSummary`
- Read-only

Request (`GetServiceSyncBlockerSummaryInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service that you want to get the service sync blocker summary for. If given only the service name, all instances are blocked. |
| `serviceInstanceName` | string | no | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service instance that you want to get the service sync blocker summary for. If given bothe the instance name and the service name, only the instance is blocked. |

Response (`GetServiceSyncBlockerSummaryOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `serviceSyncBlockerSummary` | [ServiceSyncBlockerSummary](shapes-1.md#servicesyncblockersummary) |  | The detailed data of the requested service sync blocker summary. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetServiceSyncConfig`

- Deprecated: AWS Proton is not accepting new customers.
- Get detailed information for the service sync configuration.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.GetServiceSyncConfig`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `get_service_sync_config` (client `proton`)
- IAM actions: `proton:GetServiceSyncConfig`
- Read-only

Request (`GetServiceSyncConfigInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service that you want to get the service sync configuration for. |

Response (`GetServiceSyncConfigOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `serviceSyncConfig` | [ServiceSyncConfig](shapes-1.md#servicesyncconfig) |  | The detailed data of the requested service sync configuration. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetServiceTemplate`

- Deprecated: AWS Proton is not accepting new customers.
- Get detailed data for a service template.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.GetServiceTemplate`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `get_service_template` (client `proton`)
- IAM actions: `proton:GetServiceTemplate`
- Read-only

Request (`GetServiceTemplateInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service template that you want to get detailed data for. |

Response (`GetServiceTemplateOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `serviceTemplate` | [ServiceTemplate](shapes-1.md#servicetemplate) |  | The detailed data of the requested service template. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetServiceTemplateVersion`

- Deprecated: AWS Proton is not accepting new customers.
- Get detailed data for a major or minor version of a service template.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.GetServiceTemplateVersion`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `get_service_template_version` (client `proton`)
- IAM actions: `proton:GetServiceTemplateVersion`
- Read-only

Request (`GetServiceTemplateVersionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `templateName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service template a version of which you want to get detailed data for. |
| `majorVersion` | string | yes | length 1..20; pattern `^(0\|([1-9]{1}\d*))$` | To get service template major version detail data, include `major Version`. |
| `minorVersion` | string | yes | length 1..20; pattern `^(0\|([1-9]{1}\d*))$` | To get service template minor version detail data, include `minorVersion`. |

Response (`GetServiceTemplateVersionOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `serviceTemplateVersion` | [ServiceTemplateVersion](shapes-1.md#servicetemplateversion) |  | The detailed data of the requested service template version. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetTemplateSyncConfig`

- Deprecated: AWS Proton is not accepting new customers.
- Get detail data for a template sync configuration.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.GetTemplateSyncConfig`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `get_template_sync_config` (client `proton`)
- IAM actions: `proton:GetTemplateSyncConfig`
- Read-only

Request (`GetTemplateSyncConfigInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `templateName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The template name. |
| `templateType` | string | yes |  | The template type. |

Response (`GetTemplateSyncConfigOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `templateSyncConfig` | [TemplateSyncConfig](shapes-1.md#templatesyncconfig) |  | The template sync configuration detail data that's returned by Proton. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetTemplateSyncStatus`

- Deprecated: AWS Proton is not accepting new customers.
- Get the status of a template sync.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.GetTemplateSyncStatus`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `get_template_sync_status` (client `proton`)
- IAM actions: `proton:GetTemplateSyncStatus`

Request (`GetTemplateSyncStatusInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `templateName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The template name. |
| `templateType` | string | yes |  | The template type. |
| `templateVersion` | string | yes | length 1..20; pattern `^(0\|([1-9]{1}\d*))$` | The template major version. |

Response (`GetTemplateSyncStatusOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `latestSync` | [ResourceSyncAttempt](shapes-1.md#resourcesyncattempt) |  | The details of the last sync that's returned by Proton. |
| `latestSuccessfulSync` | [ResourceSyncAttempt](shapes-1.md#resourcesyncattempt) |  | The details of the last successful sync that's returned by Proton. |
| `desiredState` | [Revision](shapes-1.md#revision) |  | The template sync desired state that's returned by Proton. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListComponentOutputs`

- Deprecated: AWS Proton is not accepting new customers.
- Get a list of component Infrastructure as Code (IaC) outputs.<br>For more information about components, see [Proton components](https://docs.aws.amazon.com/proton/latest/userguide/ag-components.html) in the Proton User Guide.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.ListComponentOutputs`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `list_component_outputs` (client `proton`)
- IAM actions: `proton:ListComponentOutputs`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `outputs`
- Read-only

Request (`ListComponentOutputsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `componentName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the component whose outputs you want. |
| `nextToken` | string | no | length 0..0 | A token that indicates the location of the next output in the array of outputs, after the list of outputs that was previously requested. |
| `deploymentId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the deployment whose outputs you want. |

Response (`ListComponentOutputsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string | length 0..0 | A token that indicates the location of the next output in the array of outputs, after the list of outputs that was previously requested. |
| `outputs` | list<[Output](shapes-1.md#output)> |  | An array of component Infrastructure as Code (IaC) outputs. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListComponentProvisionedResources`

- Deprecated: AWS Proton is not accepting new customers.
- List provisioned resources for a component with details.<br>For more information about components, see [Proton components](https://docs.aws.amazon.com/proton/latest/userguide/ag-components.html) in the Proton User Guide.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.ListComponentProvisionedResources`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `list_component_provisioned_resources` (client `proton`)
- IAM actions: `proton:ListComponentProvisionedResources`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `provisionedResources`
- Read-only

Request (`ListComponentProvisionedResourcesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `componentName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the component whose provisioned resources you want. |
| `nextToken` | string | no | length 0..0 | A token that indicates the location of the next provisioned resource in the array of provisioned resources, after the list of provisioned resources that was previously requested. |

Response (`ListComponentProvisionedResourcesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string | length 0..0 | A token that indicates the location of the next provisioned resource in the array of provisioned resources, after the current requested list of provisioned resources. |
| `provisionedResources` | list<[ProvisionedResource](shapes-1.md#provisionedresource)> |  | An array of provisioned resources for a component. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListComponents`

- Deprecated: AWS Proton is not accepting new customers.
- List components with summary data. You can filter the result list by environment, service, or a single service instance.<br>For more information about components, see [Proton components](https://docs.aws.amazon.com/proton/latest/userguide/ag-components.html) in the Proton User Guide.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.ListComponents`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `list_components` (client `proton`)
- IAM actions: `proton:ListComponents`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `components`
- Read-only

Request (`ListComponentsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no | pattern `^[A-Za-z0-9+=/]+$` | A token that indicates the location of the next component in the array of components, after the list of components that was previously requested. |
| `environmentName` | string | no | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of an environment for result list filtering. Proton returns components associated with the environment or attached to service instances running in it. |
| `serviceName` | string | no | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of a service for result list filtering. Proton returns components attached to service instances of the service. |
| `serviceInstanceName` | string | no | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of a service instance for result list filtering. Proton returns the component attached to the service instance, if any. |
| `maxResults` | integer | no | range 1..100 | The maximum number of components to list. |

Response (`ListComponentsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string | pattern `^[A-Za-z0-9+=/]+$` | A token that indicates the location of the next component in the array of components, after the current requested list of components. |
| `components` | list<[ComponentSummary](shapes-1.md#componentsummary)> |  | An array of components with summary data. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListDeployments`

- Deprecated: AWS Proton is not accepting new customers.
- List deployments. You can filter the result list by environment, service, or a single service instance.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.ListDeployments`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `list_deployments` (client `proton`)
- IAM actions: `proton:ListDeployments`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `deployments`
- Read-only

Request (`ListDeploymentsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no | pattern `^[A-Za-z0-9+=/]+$` | A token that indicates the location of the next deployment in the array of deployment, after the list of deployment that was previously requested. |
| `environmentName` | string | no | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of an environment for result list filtering. Proton returns deployments associated with the environment. |
| `serviceName` | string | no | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of a service for result list filtering. Proton returns deployments associated with service instances of the service. |
| `serviceInstanceName` | string | no | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of a service instance for result list filtering. Proton returns the deployments associated with the service instance. |
| `componentName` | string | no | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of a component for result list filtering. Proton returns deployments associated with that component. |
| `maxResults` | integer | no | range 1..100 | The maximum number of deployments to list. |

Response (`ListDeploymentsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string | pattern `^[A-Za-z0-9+=/]+$` | A token that indicates the location of the next deployment in the array of deployment, after the current requested list of deployment. |
| `deployments` | list<[DeploymentSummary](shapes-1.md#deploymentsummary)> |  | An array of deployment with summary data. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListEnvironmentAccountConnections`

- Deprecated: AWS Proton is not accepting new customers.
- View a list of environment account connections.<br>For more information, see [Environment account connections](https://docs.aws.amazon.com/proton/latest/userguide/ag-env-account-connections.html) in the Proton User guide.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.ListEnvironmentAccountConnections`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `list_environment_account_connections` (client `proton`)
- IAM actions: `proton:ListEnvironmentAccountConnections`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `environmentAccountConnections`
- Read-only

Request (`ListEnvironmentAccountConnectionsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `requestedBy` | string | yes |  | The type of account making the `ListEnvironmentAccountConnections` request. |
| `environmentName` | string | no | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The environment name that's associated with each listed environment account connection. |
| `statuses` | list<string> | no |  | The status details for each listed environment account connection. |
| `nextToken` | string | no | pattern `^[A-Za-z0-9+=/]+$` | A token that indicates the location of the next environment account connection in the array of environment account connections, after the list of environment account connections that was previously requested. |
| `maxResults` | integer | no | range 1..100 | The maximum number of environment account connections to list. |

Response (`ListEnvironmentAccountConnectionsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `environmentAccountConnections` | list<[EnvironmentAccountConnectionSummary](shapes-1.md#environmentaccountconnectionsummary)> |  | An array of environment account connections with details that's returned by Proton. |
| `nextToken` | string | pattern `^[A-Za-z0-9+=/]+$` | A token that indicates the location of the next environment account connection in the array of environment account connections, after the current requested list of environment account connections. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListEnvironmentOutputs`

- Deprecated: AWS Proton is not accepting new customers.
- List the infrastructure as code outputs for your environment.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.ListEnvironmentOutputs`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `list_environment_outputs` (client `proton`)
- IAM actions: `proton:ListEnvironmentOutputs`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `outputs`
- Read-only

Request (`ListEnvironmentOutputsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `environmentName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The environment name. |
| `nextToken` | string | no | length 0..0 | A token that indicates the location of the next environment output in the array of environment outputs, after the list of environment outputs that was previously requested. |
| `deploymentId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the deployment whose outputs you want. |

Response (`ListEnvironmentOutputsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string | length 0..0 | A token that indicates the location of the next environment output in the array of environment outputs, after the current requested list of environment outputs. |
| `outputs` | list<[Output](shapes-1.md#output)> |  | An array of environment outputs with detail data. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListEnvironmentProvisionedResources`

- Deprecated: AWS Proton is not accepting new customers.
- List the provisioned resources for your environment.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.ListEnvironmentProvisionedResources`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `list_environment_provisioned_resources` (client `proton`)
- IAM actions: `proton:ListEnvironmentProvisionedResources`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `provisionedResources`
- Read-only

Request (`ListEnvironmentProvisionedResourcesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `environmentName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The environment name. |
| `nextToken` | string | no | length 0..0 | A token that indicates the location of the next environment provisioned resource in the array of environment provisioned resources, after the list of environment provisioned resources that was previously requested. |

Response (`ListEnvironmentProvisionedResourcesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string | length 0..0 | A token that indicates the location of the next environment provisioned resource in the array of provisioned resources, after the current requested list of environment provisioned resources. |
| `provisionedResources` | list<[ProvisionedResource](shapes-1.md#provisionedresource)> |  | An array of environment provisioned resources. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Removed upstream: `aws/api-models-aws` deleted the model of this service on 2026-12-23 (commit `f15c238ed6eb401c94110604ea97db8587cd4489`, https://github.com/aws/api-models-aws/commit/f15c238ed6eb401c94110604ea97db8587cd4489). This page is kept as generated from commit `b62fee37db08daa9e8155b8217b59c755bf40ea0` and is not regenerated from later commits.
- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/proton/service/2020-07-20/proton-2020-07-20.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: the operation `AcceptEnvironmentAccountConnection` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `CancelComponentDeployment` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `CancelEnvironmentDeployment` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `CancelServiceInstanceDeployment` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `CancelServicePipelineDeployment` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `CreateComponent` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `CreateEnvironment` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `CreateEnvironmentAccountConnection` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `CreateEnvironmentTemplate` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `CreateEnvironmentTemplateVersion` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `CreateRepository` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `CreateService` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `CreateServiceInstance` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `CreateServiceSyncConfig` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `CreateServiceTemplate` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `CreateServiceTemplateVersion` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `CreateTemplateSyncConfig` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `DeleteComponent` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `DeleteDeployment` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `DeleteEnvironment` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `DeleteEnvironmentAccountConnection` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `DeleteEnvironmentTemplate` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `DeleteEnvironmentTemplateVersion` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `DeleteRepository` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `DeleteService` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `DeleteServiceSyncConfig` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `DeleteServiceTemplate` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `DeleteServiceTemplateVersion` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `DeleteTemplateSyncConfig` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `GetAccountSettings` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `GetComponent` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `GetDeployment` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `GetEnvironment` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `GetEnvironmentAccountConnection` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `GetEnvironmentTemplate` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `GetEnvironmentTemplateVersion` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `GetRepository` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `GetRepositorySyncStatus` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `GetResourcesSummary` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `GetService` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `GetServiceInstance` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `GetServiceInstanceSyncStatus` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `GetServiceSyncBlockerSummary` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `GetServiceSyncConfig` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `GetServiceTemplate` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `GetServiceTemplateVersion` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `GetTemplateSyncConfig` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `GetTemplateSyncStatus` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `ListComponentOutputs` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `ListComponentProvisionedResources` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `ListComponents` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `ListDeployments` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `ListEnvironmentAccountConnections` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `ListEnvironmentOutputs` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `ListEnvironmentProvisionedResources` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_proton.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `CreateServiceSyncConfig`: `proton:CreateServiceSyncConfig` (linked to https://docs.aws.amazon.com/proton/latest/APIReference/API_CreateServiceSyncConfig.html).
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/proton/2020-07-20/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/proton/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
