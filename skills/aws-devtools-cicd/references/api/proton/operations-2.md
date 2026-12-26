---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/proton/service/2020-07-20/proton-2020-07-20.json
---

# AWS Proton operations (proton) (part 2/2)

## Signature / Usage

Operations of `proton` (sdkId `Proton`, protocol `awsJson1_0`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `ListEnvironmentTemplateVersions`, built from the `awsJson1_0` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: AwsProton20200720.ListEnvironmentTemplateVersions
```

## Options / Props

### `ListEnvironmentTemplateVersions`

- Deprecated: AWS Proton is not accepting new customers.
- List major or minor versions of an environment template with detail data.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.ListEnvironmentTemplateVersions`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `list_environment_template_versions` (client `proton`)
- IAM actions: `proton:ListEnvironmentTemplateVersions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `templateVersions`
- Read-only

Request (`ListEnvironmentTemplateVersionsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no | pattern `^[A-Za-z0-9+=/]+$` | A token that indicates the location of the next major or minor version in the array of major or minor versions of an environment template, after the list of major or minor versions that was previously requested. |
| `maxResults` | integer | no | range 1..100 | The maximum number of major or minor versions of an environment template to list. |
| `templateName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the environment template. |
| `majorVersion` | string | no | length 1..20; pattern `^(0\|([1-9]{1}\d*))$` | To view a list of minor of versions under a major version of an environment template, include `major Version`.<br>To view a list of major versions of an environment template, exclude `major Version`. |

Response (`ListEnvironmentTemplateVersionsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string | pattern `^[A-Za-z0-9+=/]+$` | A token that indicates the location of the next major or minor version in the array of major or minor versions of an environment template, after the list of major or minor versions that was previously requested. |
| `templateVersions` | list<[EnvironmentTemplateVersionSummary](shapes-1.md#environmenttemplateversionsummary)> |  | An array of major or minor versions of an environment template detail data. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListEnvironmentTemplates`

- Deprecated: AWS Proton is not accepting new customers.
- List environment templates.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.ListEnvironmentTemplates`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `list_environment_templates` (client `proton`)
- IAM actions: `proton:ListEnvironmentTemplates`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `templates`
- Read-only

Request (`ListEnvironmentTemplatesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no | pattern `^[A-Za-z0-9+=/]+$` | A token that indicates the location of the next environment template in the array of environment templates, after the list of environment templates that was previously requested. |
| `maxResults` | integer | no | range 1..100 | The maximum number of environment templates to list. |

Response (`ListEnvironmentTemplatesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string | pattern `^[A-Za-z0-9+=/]+$` | A token that indicates the location of the next environment template in the array of environment templates, after the current requested list of environment templates. |
| `templates` | list<[EnvironmentTemplateSummary](shapes-1.md#environmenttemplatesummary)> |  | An array of environment templates with detail data. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListEnvironments`

- Deprecated: AWS Proton is not accepting new customers.
- List environments with detail data summaries.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.ListEnvironments`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `list_environments` (client `proton`)
- IAM actions: `proton:ListEnvironments`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `environments`
- Read-only

Request (`ListEnvironmentsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no | pattern `^[A-Za-z0-9+=/]+$` | A token that indicates the location of the next environment in the array of environments, after the list of environments that was previously requested. |
| `maxResults` | integer | no | range 1..100 | The maximum number of environments to list. |
| `environmentTemplates` | list<[EnvironmentTemplateFilter](shapes-1.md#environmenttemplatefilter)> | no |  | An array of the versions of the environment template. |

Response (`ListEnvironmentsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string | pattern `^[A-Za-z0-9+=/]+$` | A token that indicates the location of the next environment in the array of environments, after the current requested list of environments. |
| `environments` | list<[EnvironmentSummary](shapes-1.md#environmentsummary)> |  | An array of environment detail data summaries. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListRepositories`

- Deprecated: AWS Proton is not accepting new customers.
- List linked repositories with detail data.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.ListRepositories`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `list_repositories` (client `proton`)
- IAM actions: `proton:ListRepositories`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `repositories`
- Read-only

Request (`ListRepositoriesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no | pattern `^[A-Za-z0-9+=/]+$` | A token that indicates the location of the next repository in the array of repositories, after the list of repositories previously requested. |
| `maxResults` | integer | no | range 1..100 | The maximum number of repositories to list. |

Response (`ListRepositoriesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string | pattern `^[A-Za-z0-9+=/]+$` | A token that indicates the location of the next repository in the array of repositories, after the current requested list of repositories. |
| `repositories` | list<[RepositorySummary](shapes-1.md#repositorysummary)> |  | An array of repository links. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListRepositorySyncDefinitions`

- Deprecated: AWS Proton is not accepting new customers.
- List repository sync definitions with detail data.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.ListRepositorySyncDefinitions`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `list_repository_sync_definitions` (client `proton`)
- IAM actions: `proton:ListRepositorySyncDefinitions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `syncDefinitions`
- Read-only

Request (`ListRepositorySyncDefinitionsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | yes | length 1..100; pattern `[A-Za-z0-9_.-].*/[A-Za-z0-9_.-].*` | The repository name. |
| `repositoryProvider` | string | yes |  | The repository provider. |
| `syncType` | string | yes |  | The sync type. The only supported value is `TEMPLATE_SYNC`. |
| `nextToken` | string | no | length 0..0 | A token that indicates the location of the next repository sync definition in the array of repository sync definitions, after the list of repository sync definitions previously requested. |

Response (`ListRepositorySyncDefinitionsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string | length 0..0 | A token that indicates the location of the next repository sync definition in the array of repository sync definitions, after the current requested list of repository sync definitions. |
| `syncDefinitions` | list<[RepositorySyncDefinition](shapes-1.md#repositorysyncdefinition)> |  | An array of repository sync definitions. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListServiceInstanceOutputs`

- Deprecated: AWS Proton is not accepting new customers.
- Get a list service of instance Infrastructure as Code (IaC) outputs.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.ListServiceInstanceOutputs`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `list_service_instance_outputs` (client `proton`)
- IAM actions: `proton:ListServiceInstanceOutputs`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `outputs`
- Read-only

Request (`ListServiceInstanceOutputsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceInstanceName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service instance whose outputs you want. |
| `serviceName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service that `serviceInstanceName` is associated to. |
| `nextToken` | string | no | length 0..0 | A token that indicates the location of the next output in the array of outputs, after the list of outputs that was previously requested. |
| `deploymentId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the deployment whose outputs you want. |

Response (`ListServiceInstanceOutputsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string | length 0..0 | A token that indicates the location of the next output in the array of outputs, after the current requested list of outputs. |
| `outputs` | list<[Output](shapes-1.md#output)> |  | An array of service instance Infrastructure as Code (IaC) outputs. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListServiceInstanceProvisionedResources`

- Deprecated: AWS Proton is not accepting new customers.
- List provisioned resources for a service instance with details.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.ListServiceInstanceProvisionedResources`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `list_service_instance_provisioned_resources` (client `proton`)
- IAM actions: `proton:ListServiceInstanceProvisionedResources`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `provisionedResources`
- Read-only

Request (`ListServiceInstanceProvisionedResourcesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service that `serviceInstanceName` is associated to. |
| `serviceInstanceName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service instance whose provisioned resources you want. |
| `nextToken` | string | no | length 0..0 | A token that indicates the location of the next provisioned resource in the array of provisioned resources, after the list of provisioned resources that was previously requested. |

Response (`ListServiceInstanceProvisionedResourcesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string | length 0..0 | A token that indicates the location of the next provisioned resource in the array of provisioned resources, after the current requested list of provisioned resources. |
| `provisionedResources` | list<[ProvisionedResource](shapes-1.md#provisionedresource)> |  | An array of provisioned resources for a service instance. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListServiceInstances`

- Deprecated: AWS Proton is not accepting new customers.
- List service instances with summary data. This action lists service instances of all services in the Amazon Web Services account.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.ListServiceInstances`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `list_service_instances` (client `proton`)
- IAM actions: `proton:ListServiceInstances`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `serviceInstances`
- Read-only

Request (`ListServiceInstancesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceName` | string | no | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service that the service instance belongs to. |
| `nextToken` | string | no | pattern `^[A-Za-z0-9+=/]+$` | A token that indicates the location of the next service in the array of service instances, after the list of service instances that was previously requested. |
| `maxResults` | integer | no | range 1..100 | The maximum number of service instances to list. |
| `filters` | list<[ListServiceInstancesFilter](shapes-1.md#listserviceinstancesfilter)> | no |  | An array of filtering criteria that scope down the result list. By default, all service instances in the Amazon Web Services account are returned. |
| `sortBy` | string | no |  | The field that the result list is sorted by.<br>When you choose to sort by `serviceName`, service instances within each service are sorted by service instance name.<br>Default: `serviceName` |
| `sortOrder` | string | no |  | Result list sort order.<br>Default: `ASCENDING` |

Response (`ListServiceInstancesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string | pattern `^[A-Za-z0-9+=/]+$` | A token that indicates the location of the next service instance in the array of service instances, after the current requested list of service instances. |
| `serviceInstances` | list<[ServiceInstanceSummary](shapes-1.md#serviceinstancesummary)> |  | An array of service instances with summary data. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListServicePipelineOutputs`

- Deprecated: AWS Proton is not accepting new customers.
- Get a list of service pipeline Infrastructure as Code (IaC) outputs.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.ListServicePipelineOutputs`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `list_service_pipeline_outputs` (client `proton`)
- IAM actions: `proton:ListServicePipelineOutputs`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `outputs`
- Read-only

Request (`ListServicePipelineOutputsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service whose pipeline's outputs you want. |
| `nextToken` | string | no | length 0..0 | A token that indicates the location of the next output in the array of outputs, after the list of outputs that was previously requested. |
| `deploymentId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the deployment you want the outputs for. |

Response (`ListServicePipelineOutputsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string | length 0..0 | A token that indicates the location of the next output in the array of outputs, after the current requested list of outputs. |
| `outputs` | list<[Output](shapes-1.md#output)> |  | An array of service pipeline Infrastructure as Code (IaC) outputs. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListServicePipelineProvisionedResources`

- Deprecated: AWS Proton is not accepting new customers.
- List provisioned resources for a service and pipeline with details.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.ListServicePipelineProvisionedResources`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `list_service_pipeline_provisioned_resources` (client `proton`)
- IAM actions: `proton:ListServicePipelineProvisionedResources`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `provisionedResources`
- Read-only

Request (`ListServicePipelineProvisionedResourcesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service whose pipeline's provisioned resources you want. |
| `nextToken` | string | no | length 0..0 | A token that indicates the location of the next provisioned resource in the array of provisioned resources, after the list of provisioned resources that was previously requested. |

Response (`ListServicePipelineProvisionedResourcesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string | length 0..0 | A token that indicates the location of the next provisioned resource in the array of provisioned resources, after the current requested list of provisioned resources. |
| `provisionedResources` | list<[ProvisionedResource](shapes-1.md#provisionedresource)> |  | An array of provisioned resources for a service and pipeline. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListServiceTemplateVersions`

- Deprecated: AWS Proton is not accepting new customers.
- List major or minor versions of a service template with detail data.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.ListServiceTemplateVersions`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `list_service_template_versions` (client `proton`)
- IAM actions: `proton:ListServiceTemplateVersions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `templateVersions`
- Read-only

Request (`ListServiceTemplateVersionsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no | pattern `^[A-Za-z0-9+=/]+$` | A token that indicates the location of the next major or minor version in the array of major or minor versions of a service template, after the list of major or minor versions that was previously requested. |
| `maxResults` | integer | no | range 1..100 | The maximum number of major or minor versions of a service template to list. |
| `templateName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service template. |
| `majorVersion` | string | no | length 1..20; pattern `^(0\|([1-9]{1}\d*))$` | To view a list of minor of versions under a major version of a service template, include `major Version`.<br>To view a list of major versions of a service template, exclude `major Version`. |

Response (`ListServiceTemplateVersionsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string | pattern `^[A-Za-z0-9+=/]+$` | A token that indicates the location of the next major or minor version in the array of major or minor versions of a service template, after the current requested list of service major or minor versions. |
| `templateVersions` | list<[ServiceTemplateVersionSummary](shapes-1.md#servicetemplateversionsummary)> |  | An array of major or minor versions of a service template with detail data. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListServiceTemplates`

- Deprecated: AWS Proton is not accepting new customers.
- List service templates with detail data.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.ListServiceTemplates`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `list_service_templates` (client `proton`)
- IAM actions: `proton:ListServiceTemplates`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `templates`
- Read-only

Request (`ListServiceTemplatesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no | pattern `^[A-Za-z0-9+=/]+$` | A token that indicates the location of the next service template in the array of service templates, after the list of service templates previously requested. |
| `maxResults` | integer | no | range 1..100 | The maximum number of service templates to list. |

Response (`ListServiceTemplatesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string | pattern `^[A-Za-z0-9+=/]+$` | A token that indicates the location of the next service template in the array of service templates, after the current requested list of service templates. |
| `templates` | list<[ServiceTemplateSummary](shapes-1.md#servicetemplatesummary)> |  | An array of service templates with detail data. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListServices`

- Deprecated: AWS Proton is not accepting new customers.
- List services with summaries of detail data.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.ListServices`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `list_services` (client `proton`)
- IAM actions: `proton:ListServices`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `services`
- Read-only

Request (`ListServicesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no | pattern `^[A-Za-z0-9+=/]+$` | A token that indicates the location of the next service in the array of services, after the list of services that was previously requested. |
| `maxResults` | integer | no | range 1..100 | The maximum number of services to list. |

Response (`ListServicesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string | pattern `^[A-Za-z0-9+=/]+$` | A token that indicates the location of the next service in the array of services, after the current requested list of services. |
| `services` | list<[ServiceSummary](shapes-1.md#servicesummary)> |  | An array of services with summaries of detail data. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Deprecated: AWS Proton is not accepting new customers.
- List tags for a resource. For more information, see [Proton resources and tagging](https://docs.aws.amazon.com/proton/latest/userguide/resources.html) in the Proton User Guide.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.ListTagsForResource`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `list_tags_for_resource` (client `proton`)
- IAM actions: `proton:ListTagsForResource`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `tags`
- Read-only

Request (`ListTagsForResourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | length 1..200; pattern `^arn:(aws\|aws-cn\|aws-us-gov):[a-zA-Z0-9-]+:[a-zA-Z0-9-]*:\d{12}:([\w+=,.@-]+[/:])*[\w+=,.@-]+$` | The Amazon Resource Name (ARN) of the resource for the listed tags. |
| `nextToken` | string | no |  | A token that indicates the location of the next resource tag in the array of resource tags, after the list of resource tags that was previously requested. |
| `maxResults` | integer | no | range 1..100 | The maximum number of tags to list. |

Response (`ListTagsForResourceOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `tags` | list<[Tag](shapes-1.md#tag)> | length 0..50 | A list of resource tags with detail data. |
| `nextToken` | string |  | A token that indicates the location of the next resource tag in the array of resource tags, after the current requested list of resource tags. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `NotifyResourceDeploymentStatusChange`

- Deprecated: AWS Proton is not accepting new customers.
- Notify Proton of status changes to a provisioned resource when you use self-managed provisioning.<br>For more information, see [Self-managed provisioning](https://docs.aws.amazon.com/proton/latest/userguide/ag-works-prov-methods.html#ag-works-prov-methods-self) in the Proton User Guide.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.NotifyResourceDeploymentStatusChange`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `notify_resource_deployment_status_change` (client `proton`)
- IAM actions: `proton:NotifyResourceDeploymentStatusChange`

Request (`NotifyResourceDeploymentStatusChangeInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | length 1..200; pattern `^arn:(aws\|aws-cn\|aws-us-gov):[a-zA-Z0-9-]+:[a-zA-Z0-9-]*:\d{12}:([\w+=,.@-]+[/:])*[\w+=,.@-]+$` | The provisioned resource Amazon Resource Name (ARN). |
| `status` | string | no |  | The status of your provisioned resource. |
| `outputs` | list<[Output](shapes-1.md#output)> | no | length 0..50 | The provisioned resource state change detail data that's returned by Proton. |
| `deploymentId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The deployment ID for your provisioned resource. |
| `statusMessage` | string | no | length 0..5000; sensitive | The deployment status message for your provisioned resource. |

Response (`NotifyResourceDeploymentStatusChangeOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `RejectEnvironmentAccountConnection`

- Deprecated: AWS Proton is not accepting new customers.
- In a management account, reject an environment account connection from another environment account.<br>After you reject an environment account connection request, you can't accept or use the rejected environment account connection.<br>You can’t reject an environment account connection that's connected to an environment.<br>For more information, see [Environment account connections](https://docs.aws.amazon.com/proton/latest/userguide/ag-env-account-connections.html) in the Proton User guide.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.RejectEnvironmentAccountConnection`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `reject_environment_account_connection` (client `proton`)
- IAM actions: `proton:RejectEnvironmentAccountConnection`
- Idempotent

Request (`RejectEnvironmentAccountConnectionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the environment account connection to reject. |

Response (`RejectEnvironmentAccountConnectionOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `environmentAccountConnection` | [EnvironmentAccountConnection](shapes-1.md#environmentaccountconnection) |  | The environment connection account detail data that's returned by Proton. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Deprecated: AWS Proton is not accepting new customers.
- Tag a resource. A tag is a key-value pair of metadata that you associate with an Proton resource.<br>For more information, see [Proton resources and tagging](https://docs.aws.amazon.com/proton/latest/userguide/resources.html) in the Proton User Guide.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.TagResource`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `tag_resource` (client `proton`)
- IAM actions: `proton:TagResource`
- Idempotent

Request (`TagResourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | length 1..200; pattern `^arn:(aws\|aws-cn\|aws-us-gov):[a-zA-Z0-9-]+:[a-zA-Z0-9-]*:\d{12}:([\w+=,.@-]+[/:])*[\w+=,.@-]+$` | The Amazon Resource Name (ARN) of the Proton resource to apply customer tags to. |
| `tags` | list<[Tag](shapes-1.md#tag)> | yes | length 0..50 | A list of customer tags to apply to the Proton resource. |

Response (`TagResourceOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Deprecated: AWS Proton is not accepting new customers.
- Remove a customer tag from a resource. A tag is a key-value pair of metadata associated with an Proton resource.<br>For more information, see [Proton resources and tagging](https://docs.aws.amazon.com/proton/latest/userguide/resources.html) in the Proton User Guide.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.UntagResource`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `untag_resource` (client `proton`)
- IAM actions: `proton:UntagResource`
- Idempotent

Request (`UntagResourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | length 1..200; pattern `^arn:(aws\|aws-cn\|aws-us-gov):[a-zA-Z0-9-]+:[a-zA-Z0-9-]*:\d{12}:([\w+=,.@-]+[/:])*[\w+=,.@-]+$` | The Amazon Resource Name (ARN) of the resource to remove customer tags from. |
| `tagKeys` | list<string> | yes | length 0..50 | A list of customer tag keys that indicate the customer tags to be removed from the resource. |

Response (`UntagResourceOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateAccountSettings`

- Deprecated: AWS Proton is not accepting new customers.
- Update Proton settings that are used for multiple services in the Amazon Web Services account.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.UpdateAccountSettings`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `update_account_settings` (client `proton`)
- IAM actions: `proton:UpdateAccountSettings`, `iam:PassRole`

Request (`UpdateAccountSettingsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pipelineServiceRoleArn` | string | no | length 0..2048; pattern `(^$)\|(^arn:(aws\|aws-cn\|aws-us-gov):iam::\d{12}:role/([\w+=,.@-]{1,512}[/:])*([\w+=,.@-]{1,64})$)` | The Amazon Resource Name (ARN) of the service role you want to use for provisioning pipelines. Assumed by Proton for Amazon Web Services-managed provisioning, and by customer-owned automation for self-managed provisioning.<br>To remove a previously configured ARN, specify an empty string. |
| `pipelineProvisioningRepository` | [RepositoryBranchInput](shapes-1.md#repositorybranchinput) | no |  | A linked repository for pipeline provisioning. Specify it if you have environments configured for self-managed provisioning with services that include pipelines. A linked repository is a repository that has been registered with Proton. For more information, see CreateRepository.<br>To remove a previously configured repository, set `deletePipelineProvisioningRepository` to `true`, and don't set `pipelineProvisioningRepository`. |
| `deletePipelineProvisioningRepository` | boolean | no |  | Set to `true` to remove a configured pipeline repository from the account settings. Don't set this field if you are updating the configured pipeline repository. |
| `pipelineCodebuildRoleArn` | string | no | length 0..2048; pattern `(^$)\|(^arn:(aws\|aws-cn\|aws-us-gov):iam::\d{12}:role/([\w+=,.@-]{1,512}[/:])*([\w+=,.@-]{1,64})$)` | The Amazon Resource Name (ARN) of the service role you want to use for provisioning pipelines. Proton assumes this role for CodeBuild-based provisioning. |

Response (`UpdateAccountSettingsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `accountSettings` | [AccountSettings](shapes-1.md#accountsettings) |  | The Proton pipeline service role and repository data shared across the Amazon Web Services account. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateComponent`

- Deprecated: AWS Proton is not accepting new customers.
- Update a component.<br>There are a few modes for updating a component. The `deploymentType` field defines the mode.<br>Note:<br>You can't update a component while its deployment status, or the deployment status of a service instance attached to it, is `IN_PROGRESS`.<br>For more information about components, see [Proton components](https://docs.aws.amazon.com/proton/latest/userguide/ag-components.html) in the Proton User Guide.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.UpdateComponent`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `update_component` (client `proton`)
- IAM actions: `proton:UpdateComponent`

Request (`UpdateComponentInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the component to update. |
| `deploymentType` | string | yes |  | The deployment type. It defines the mode for updating a component, as follows:<br>`NONE`<br>In this mode, a deployment doesn't occur. Only the requested metadata parameters are updated. You can only specify `description` in this mode.<br>`CURRENT_VERSION`<br>In this mode, the component is deployed and updated with the new `serviceSpec`, `templateSource`, and/or `type` that you provide. Only requested parameters are updated. |
| `description` | string | no | length 0..500; sensitive | An optional customer-provided description of the component. |
| `serviceName` | string | no | length 0..100; pattern `(^$)\|^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service that `serviceInstanceName` is associated with. Don't specify to keep the component's current service instance attachment. Specify an empty string to detach the component from the service instance it's attached to. Specify non-empty values for both `serviceInstanceName` and `serviceName` or for neither of them. |
| `serviceInstanceName` | string | no | length 0..100; pattern `(^$)\|^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service instance that you want to attach this component to. Don't specify to keep the component's current service instance attachment. Specify an empty string to detach the component from the service instance it's attached to. Specify non-empty values for both `serviceInstanceName` and `serviceName` or for neither of them. |
| `serviceSpec` | string | no | length 1..51200; sensitive | The service spec that you want the component to use to access service inputs. Set this only when the component is attached to a service instance. |
| `templateFile` | string | no | length 1..51200; sensitive | A path to the Infrastructure as Code (IaC) file describing infrastructure that a custom component provisions.<br>Note:<br>Components support a single IaC file, even if you use Terraform as your template language. |
| `clientToken` | string | no | length ..64; pattern `^[!-~]*$` | The client token for the updated component. |

Response (`UpdateComponentOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `component` | [Component](shapes-1.md#component) |  | The detailed data of the updated component. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateEnvironment`

- Deprecated: AWS Proton is not accepting new customers.
- Update an environment.<br>If the environment is associated with an environment account connection, don't update or include the `protonServiceRoleArn` and `provisioningRepository` parameter to update or connect to an environment account connection.<br>You can only update to a new environment account connection if that connection was created in the same environment account that the current environment account connection was created in. The account connection must also be associated with the current environment.<br>If the environment isn't associated with an environment account connection, don't update or include the `environmentAccountConnectionId` parameter. You can't update or connect the environment to an environment account connection if it isn't already associated with an environment connection.<br>You can update either the `environmentAccountConnectionId` or `protonServiceRoleArn` parameter and value. You can’t update both.<br>If the environment was configured for Amazon Web Services-managed provisioning, omit the `provisioningRepository` parameter.<br>If the environment was configured for self-managed provisioning, specify the `provisioningRepository` parameter and omit the `protonServiceRoleArn` and `environmentAccountConnectionId` parameters.<br>For more information, see [Environments](https://docs.aws.amazon.com/proton/latest/userguide/ag-environments.html) and [Provisioning methods](https://docs.aws.amazon.com/proton/latest/userguide/ag-works-prov-methods.html) in the Proton User Guide.<br>There are four modes for updating an environment. The `deploymentType` field defines the mode.<br>`NONE`<br>In this mode, a deployment doesn't occur. Only the requested metadata parameters are updated.<br>`CURRENT_VERSION`<br>In this mode, the environment is deployed and updated with the new spec that you provide. Only requested parameters are updated. Don’t include minor or major version parameters when you use this `deployment-type`.<br>`MINOR_VERSION`<br>In this mode, the environment is deployed and updated with the published, recommended (latest) minor version of the current major version in use, by default. You can also specify a different minor version of the current major version in use.<br>`MAJOR_VERSION`<br>In this mode, the environment is deployed and updated with the published, recommended (latest) major and minor version of the current template, by default. You can also specify a different major version that's higher than the major version in use and a minor version.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.UpdateEnvironment`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `update_environment` (client `proton`)
- IAM actions: `proton:UpdateEnvironment`, `iam:PassRole`

Request (`UpdateEnvironmentInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the environment to update. |
| `description` | string | no | length 0..500; sensitive | A description of the environment update. |
| `spec` | string | no | length 1..51200; sensitive | The formatted specification that defines the update. |
| `templateMajorVersion` | string | no | length 1..20; pattern `^(0\|([1-9]{1}\d*))$` | The major version of the environment to update. |
| `templateMinorVersion` | string | no | length 1..20; pattern `^(0\|([1-9]{1}\d*))$` | The minor version of the environment to update. |
| `protonServiceRoleArn` | string | no | length 1..200; pattern `^arn:(aws\|aws-cn\|aws-us-gov):[a-zA-Z0-9-]+:[a-zA-Z0-9-]*:\d{12}:([\w+=,.@-]+[/:])*[\w+=,.@-]+$` | The Amazon Resource Name (ARN) of the Proton service role that allows Proton to make API calls to other services your behalf. |
| `deploymentType` | string | yes |  | There are four modes for updating an environment. The `deploymentType` field defines the mode.<br>`NONE`<br>In this mode, a deployment doesn't occur. Only the requested metadata parameters are updated.<br>`CURRENT_VERSION`<br>In this mode, the environment is deployed and updated with the new spec that you provide. Only requested parameters are updated. Don’t include major or minor version parameters when you use this `deployment-type`.<br>`MINOR_VERSION`<br>In this mode, the environment is deployed and updated with the published, recommended (latest) minor version of the current major version in use, by default. You can also specify a different minor version of the current major version in use.<br>`MAJOR_VERSION`<br>In this mode, the environment is deployed and updated with the published, recommended (latest) major and minor version of the current template, by default. You can also specify a different major version that is higher than the major version in use and a minor version (optional). |
| `environmentAccountConnectionId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the environment account connection.<br>You can only update to a new environment account connection if it was created in the same environment account that the current environment account connection was created in and is associated with the current environment. |
| `provisioningRepository` | [RepositoryBranchInput](shapes-1.md#repositorybranchinput) | no |  | The linked repository that you use to host your rendered infrastructure templates for self-managed provisioning. A linked repository is a repository that has been registered with Proton. For more information, see CreateRepository. |
| `componentRoleArn` | string | no | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):iam::\d{12}:role/([\w+=,.@-]{1,512}[/:])*([\w+=,.@-]{1,64})$` | The Amazon Resource Name (ARN) of the IAM service role that Proton uses when provisioning directly defined components in this environment. It determines the scope of infrastructure that a component can provision.<br>The environment must have a `componentRoleArn` to allow directly defined components to be associated with the environment.<br>For more information about components, see [Proton components](https://docs.aws.amazon.com/proton/latest/userguide/ag-components.html) in the Proton User Guide. |
| `codebuildRoleArn` | string | no | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):iam::\d{12}:role/([\w+=,.@-]{1,512}[/:])*([\w+=,.@-]{1,64})$` | The Amazon Resource Name (ARN) of the IAM service role that allows Proton to provision infrastructure using CodeBuild-based provisioning on your behalf. |

Response (`UpdateEnvironmentOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `environment` | [Environment](shapes-1.md#environment) |  | The environment detail data that's returned by Proton. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateEnvironmentAccountConnection`

- Deprecated: AWS Proton is not accepting new customers.
- In an environment account, update an environment account connection to use a new IAM role.<br>For more information, see [Environment account connections](https://docs.aws.amazon.com/proton/latest/userguide/ag-env-account-connections.html) in the Proton User guide.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.UpdateEnvironmentAccountConnection`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `update_environment_account_connection` (client `proton`)
- IAM actions: `proton:UpdateEnvironmentAccountConnection`, `iam:PassRole`
- Idempotent

Request (`UpdateEnvironmentAccountConnectionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the environment account connection to update. |
| `roleArn` | string | no | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):iam::\d{12}:role/([\w+=,.@-]{1,512}[/:])*([\w+=,.@-]{1,64})$` | The Amazon Resource Name (ARN) of the IAM service role that's associated with the environment account connection to update. |
| `componentRoleArn` | string | no | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):iam::\d{12}:role/([\w+=,.@-]{1,512}[/:])*([\w+=,.@-]{1,64})$` | The Amazon Resource Name (ARN) of the IAM service role that Proton uses when provisioning directly defined components in the associated environment account. It determines the scope of infrastructure that a component can provision in the account.<br>The environment account connection must have a `componentRoleArn` to allow directly defined components to be associated with any environments running in the account.<br>For more information about components, see [Proton components](https://docs.aws.amazon.com/proton/latest/userguide/ag-components.html) in the Proton User Guide. |
| `codebuildRoleArn` | string | no | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):iam::\d{12}:role/([\w+=,.@-]{1,512}[/:])*([\w+=,.@-]{1,64})$` | The Amazon Resource Name (ARN) of an IAM service role in the environment account. Proton uses this role to provision infrastructure resources using CodeBuild-based provisioning in the associated environment account. |

Response (`UpdateEnvironmentAccountConnectionOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `environmentAccountConnection` | [EnvironmentAccountConnection](shapes-1.md#environmentaccountconnection) |  | The environment account connection detail data that's returned by Proton. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateEnvironmentTemplate`

- Deprecated: AWS Proton is not accepting new customers.
- Update an environment template.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.UpdateEnvironmentTemplate`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `update_environment_template` (client `proton`)
- IAM actions: `proton:UpdateEnvironmentTemplate`

Request (`UpdateEnvironmentTemplateInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the environment template to update. |
| `displayName` | string | no | length 1..100; sensitive | The name of the environment template to update as displayed in the developer interface. |
| `description` | string | no | length 0..500; sensitive | A description of the environment template update. |

Response (`UpdateEnvironmentTemplateOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `environmentTemplate` | [EnvironmentTemplate](shapes-1.md#environmenttemplate) |  | The environment template detail data that's returned by Proton. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateEnvironmentTemplateVersion`

- Deprecated: AWS Proton is not accepting new customers.
- Update a major or minor version of an environment template.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.UpdateEnvironmentTemplateVersion`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `update_environment_template_version` (client `proton`)
- IAM actions: `proton:UpdateEnvironmentTemplateVersion`

Request (`UpdateEnvironmentTemplateVersionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `templateName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the environment template. |
| `majorVersion` | string | yes | length 1..20; pattern `^(0\|([1-9]{1}\d*))$` | To update a major version of an environment template, include `major Version`. |
| `minorVersion` | string | yes | length 1..20; pattern `^(0\|([1-9]{1}\d*))$` | To update a minor version of an environment template, include `minorVersion`. |
| `description` | string | no | length 0..500; sensitive | A description of environment template version to update. |
| `status` | string | no |  | The status of the environment template minor version to update. |

Response (`UpdateEnvironmentTemplateVersionOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `environmentTemplateVersion` | [EnvironmentTemplateVersion](shapes-1.md#environmenttemplateversion) |  | The environment template version detail data that's returned by Proton. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateService`

- Deprecated: AWS Proton is not accepting new customers.
- Edit a service description or use a spec to add and delete service instances.<br>Note:<br>Existing service instances and the service pipeline can't be edited using this API. They can only be deleted.<br>Use the `description` parameter to modify the description.<br>Edit the `spec` parameter to add or delete instances.<br>Note:<br>You can't delete a service instance (remove it from the spec) if it has an attached component.<br>For more information about components, see [Proton components](https://docs.aws.amazon.com/proton/latest/userguide/ag-components.html) in the Proton User Guide.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.UpdateService`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `update_service` (client `proton`)
- IAM actions: `proton:UpdateService`

Request (`UpdateServiceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service to edit. |
| `description` | string | no | length 0..500; sensitive | The edited service description. |
| `spec` | string | no | length 1..51200; sensitive | Lists the service instances to add and the existing service instances to remain. Omit the existing service instances to delete from the list. Don't include edits to the existing service instances or pipeline. For more information, see [Edit a service](https://docs.aws.amazon.com/proton/latest/userguide/ag-svc-update.html) in the Proton User Guide. |

Response (`UpdateServiceOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `service` | [Service](shapes-1.md#service) |  | The service detail data that's returned by Proton. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateServiceInstance`

- Deprecated: AWS Proton is not accepting new customers.
- Update a service instance.<br>There are a few modes for updating a service instance. The `deploymentType` field defines the mode.<br>Note:<br>You can't update a service instance while its deployment status, or the deployment status of a component attached to it, is `IN_PROGRESS`.<br>For more information about components, see [Proton components](https://docs.aws.amazon.com/proton/latest/userguide/ag-components.html) in the Proton User Guide.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.UpdateServiceInstance`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `update_service_instance` (client `proton`)
- IAM actions: `proton:UpdateServiceInstance`

Request (`UpdateServiceInstanceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service instance to update. |
| `serviceName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service that the service instance belongs to. |
| `deploymentType` | string | yes |  | The deployment type. It defines the mode for updating a service instance, as follows:<br>`NONE`<br>In this mode, a deployment doesn't occur. Only the requested metadata parameters are updated.<br>`CURRENT_VERSION`<br>In this mode, the service instance is deployed and updated with the new spec that you provide. Only requested parameters are updated. Don’t include major or minor version parameters when you use this deployment type.<br>`MINOR_VERSION`<br>In this mode, the service instance is deployed and updated with the published, recommended (latest) minor version of the current major version in use, by default. You can also specify a different minor version of the current major version in use.<br>`MAJOR_VERSION`<br>In this mode, the service instance is deployed and updated with the published, recommended (latest) major and minor version of the current template, by default. You can specify a different major version that's higher than the major version in use and a minor version. |
| `spec` | string | no | length 1..51200; sensitive | The formatted specification that defines the service instance update. |
| `templateMajorVersion` | string | no | length 1..20; pattern `^(0\|([1-9]{1}\d*))$` | The major version of the service template to update. |
| `templateMinorVersion` | string | no | length 1..20; pattern `^(0\|([1-9]{1}\d*))$` | The minor version of the service template to update. |
| `clientToken` | string | no | length ..64; pattern `^[!-~]*$` | The client token of the service instance to update. |

Response (`UpdateServiceInstanceOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `serviceInstance` | [ServiceInstance](shapes-1.md#serviceinstance) |  | The service instance summary data that's returned by Proton. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateServicePipeline`

- Deprecated: AWS Proton is not accepting new customers.
- Update the service pipeline.<br>There are four modes for updating a service pipeline. The `deploymentType` field defines the mode.<br>`NONE`<br>In this mode, a deployment doesn't occur. Only the requested metadata parameters are updated.<br>`CURRENT_VERSION`<br>In this mode, the service pipeline is deployed and updated with the new spec that you provide. Only requested parameters are updated. Don’t include major or minor version parameters when you use this `deployment-type`.<br>`MINOR_VERSION`<br>In this mode, the service pipeline is deployed and updated with the published, recommended (latest) minor version of the current major version in use, by default. You can specify a different minor version of the current major version in use.<br>`MAJOR_VERSION`<br>In this mode, the service pipeline is deployed and updated with the published, recommended (latest) major and minor version of the current template by default. You can specify a different major version that's higher than the major version in use and a minor version.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.UpdateServicePipeline`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `update_service_pipeline` (client `proton`)
- IAM actions: `proton:UpdateServicePipeline`

Request (`UpdateServicePipelineInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service to that the pipeline is associated with. |
| `spec` | string | yes | length 1..51200; sensitive | The spec for the service pipeline to update. |
| `deploymentType` | string | yes |  | The deployment type.<br>There are four modes for updating a service pipeline. The `deploymentType` field defines the mode.<br>`NONE`<br>In this mode, a deployment doesn't occur. Only the requested metadata parameters are updated.<br>`CURRENT_VERSION`<br>In this mode, the service pipeline is deployed and updated with the new spec that you provide. Only requested parameters are updated. Don’t include major or minor version parameters when you use this `deployment-type`.<br>`MINOR_VERSION`<br>In this mode, the service pipeline is deployed and updated with the published, recommended (latest) minor version of the current major version in use, by default. You can specify a different minor version of the current major version in use.<br>`MAJOR_VERSION`<br>In this mode, the service pipeline is deployed and updated with the published, recommended (latest) major and minor version of the current template, by default. You can specify a different major version that's higher than the major version in use and a minor version. |
| `templateMajorVersion` | string | no | length 1..20; pattern `^(0\|([1-9]{1}\d*))$` | The major version of the service template that was used to create the service that the pipeline is associated with. |
| `templateMinorVersion` | string | no | length 1..20; pattern `^(0\|([1-9]{1}\d*))$` | The minor version of the service template that was used to create the service that the pipeline is associated with. |

Response (`UpdateServicePipelineOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `pipeline` | [ServicePipeline](shapes-1.md#servicepipeline) |  | The pipeline details that are returned by Proton. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateServiceSyncBlocker`

- Deprecated: AWS Proton is not accepting new customers.
- Update the service sync blocker by resolving it.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.UpdateServiceSyncBlocker`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `update_service_sync_blocker` (client `proton`)
- IAM actions: `proton:UpdateServiceSyncBlocker`

Request (`UpdateServiceSyncBlockerInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The ID of the service sync blocker. |
| `resolvedReason` | string | yes |  | The reason the service sync blocker was resolved. |

Response (`UpdateServiceSyncBlockerOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `serviceName` | string | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service that you want to update the service sync blocker for. |
| `serviceInstanceName` | string | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service instance that you want to update the service sync blocker for. |
| `serviceSyncBlocker` | [SyncBlocker](shapes-1.md#syncblocker) |  | The detailed data on the service sync blocker that was updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateServiceSyncConfig`

- Deprecated: AWS Proton is not accepting new customers.
- Update the Proton Ops config file.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.UpdateServiceSyncConfig`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `update_service_sync_config` (client `proton`)
- IAM actions: `proton:UpdateServiceSyncConfig`

Request (`UpdateServiceSyncConfigInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service the Proton Ops file is for. |
| `repositoryProvider` | string | yes |  | The name of the repository provider where the Proton Ops file is found. |
| `repositoryName` | string | yes | length 1..100; pattern `[A-Za-z0-9_.-].*/[A-Za-z0-9_.-].*` | The name of the repository where the Proton Ops file is found. |
| `branch` | string | yes | length 1..200 | The name of the code repository branch where the Proton Ops file is found. |
| `filePath` | string | yes | length 1..4096 | The path to the Proton Ops file. |

Response (`UpdateServiceSyncConfigOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `serviceSyncConfig` | [ServiceSyncConfig](shapes-1.md#servicesyncconfig) |  | The detailed data of the Proton Ops file. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateServiceTemplate`

- Deprecated: AWS Proton is not accepting new customers.
- Update a service template.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.UpdateServiceTemplate`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `update_service_template` (client `proton`)
- IAM actions: `proton:UpdateServiceTemplate`

Request (`UpdateServiceTemplateInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service template to update. |
| `displayName` | string | no | length 1..100; sensitive | The name of the service template to update that's displayed in the developer interface. |
| `description` | string | no | length 0..500; sensitive | A description of the service template update. |

Response (`UpdateServiceTemplateOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `serviceTemplate` | [ServiceTemplate](shapes-1.md#servicetemplate) |  | The service template detail data that's returned by Proton. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateServiceTemplateVersion`

- Deprecated: AWS Proton is not accepting new customers.
- Update a major or minor version of a service template.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.UpdateServiceTemplateVersion`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `update_service_template_version` (client `proton`)
- IAM actions: `proton:UpdateServiceTemplateVersion`

Request (`UpdateServiceTemplateVersionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `templateName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The name of the service template. |
| `majorVersion` | string | yes | length 1..20; pattern `^(0\|([1-9]{1}\d*))$` | To update a major version of a service template, include `major Version`. |
| `minorVersion` | string | yes | length 1..20; pattern `^(0\|([1-9]{1}\d*))$` | To update a minor version of a service template, include `minorVersion`. |
| `description` | string | no | length 0..500; sensitive | A description of a service template version to update. |
| `status` | string | no |  | The status of the service template minor version to update. |
| `compatibleEnvironmentTemplates` | list<[CompatibleEnvironmentTemplateInput](shapes-1.md#compatibleenvironmenttemplateinput)> | no | length 1..10 | An array of environment template objects that are compatible with this service template version. A service instance based on this service template version can run in environments based on compatible templates. |
| `supportedComponentSources` | list<string> | no |  | An array of supported component sources. Components with supported sources can be attached to service instances based on this service template version.<br>Note:<br>A change to `supportedComponentSources` doesn't impact existing component attachments to instances based on this template version. A change only affects later associations.<br>For more information about components, see [Proton components](https://docs.aws.amazon.com/proton/latest/userguide/ag-components.html) in the Proton User Guide. |

Response (`UpdateServiceTemplateVersionOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `serviceTemplateVersion` | [ServiceTemplateVersion](shapes-1.md#servicetemplateversion) |  | The service template version detail data that's returned by Proton. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateTemplateSyncConfig`

- Deprecated: AWS Proton is not accepting new customers.
- Update template sync configuration parameters, except for the `templateName` and `templateType`. Repository details (branch, name, and provider) should be of a linked repository. A linked repository is a repository that has been registered with Proton. For more information, see CreateRepository.
- HTTP: `POST /` with `X-Amz-Target: AwsProton20200720.UpdateTemplateSyncConfig`
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `update_template_sync_config` (client `proton`)
- IAM actions: `proton:UpdateTemplateSyncConfig`

Request (`UpdateTemplateSyncConfigInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `templateName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\-]*$` | The synced template name. |
| `templateType` | string | yes |  | The synced template type. |
| `repositoryProvider` | string | yes |  | The repository provider. |
| `repositoryName` | string | yes | length 1..100; pattern `[A-Za-z0-9_.-].*/[A-Za-z0-9_.-].*` | The repository name (for example, `myrepos/myrepo`). |
| `branch` | string | yes | length 1..200 | The repository branch for your template. |
| `subdirectory` | string | no | length 1..4096 | A subdirectory path to your template bundle version. When included, limits the template bundle search to this repository directory. |

Response (`UpdateTemplateSyncConfigOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `templateSyncConfig` | [TemplateSyncConfig](shapes-1.md#templatesyncconfig) |  | The template sync configuration detail data that's returned by Proton. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Removed upstream: `aws/api-models-aws` deleted the model of this service on 2026-12-23 (commit `f15c238ed6eb401c94110604ea97db8587cd4489`, https://github.com/aws/api-models-aws/commit/f15c238ed6eb401c94110604ea97db8587cd4489). This page is kept as generated from commit `b62fee37db08daa9e8155b8217b59c755bf40ea0` and is not regenerated from later commits.
- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/proton/service/2020-07-20/proton-2020-07-20.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: the operation `ListEnvironmentTemplateVersions` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `ListEnvironmentTemplates` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `ListEnvironments` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `ListRepositories` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `ListRepositorySyncDefinitions` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `ListServiceInstanceOutputs` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `ListServiceInstanceProvisionedResources` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `ListServiceInstances` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `ListServicePipelineOutputs` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `ListServicePipelineProvisionedResources` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `ListServiceTemplateVersions` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `ListServiceTemplates` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `ListServices` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `ListTagsForResource` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `NotifyResourceDeploymentStatusChange` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `RejectEnvironmentAccountConnection` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `TagResource` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `UntagResource` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `UpdateAccountSettings` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `UpdateComponent` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `UpdateEnvironment` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `UpdateEnvironmentAccountConnection` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `UpdateEnvironmentTemplate` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `UpdateEnvironmentTemplateVersion` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `UpdateService` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `UpdateServiceInstance` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `UpdateServicePipeline` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `UpdateServiceSyncBlocker` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `UpdateServiceSyncConfig` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `UpdateServiceTemplate` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `UpdateServiceTemplateVersion` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Deprecated: the operation `UpdateTemplateSyncConfig` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "AWS Proton is not accepting new customers.", since "10/07/2025").
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_proton.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `UpdateServiceSyncConfig`: `proton:UpdateServiceSyncConfig` (linked to https://docs.aws.amazon.com/proton/latest/APIReference/API_UpdateServiceSyncConfig.html) | `UpdateTemplateSyncConfig`: `proton:UpdateTemplateSyncConfig` (linked to https://docs.aws.amazon.com/proton/latest/APIReference/API_UpdateTemplateSyncConfig.html).
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/proton/2020-07-20/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/proton/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
