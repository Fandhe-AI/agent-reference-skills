---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/emr-containers/service/2020-10-01/emr-containers-2020-10-01.json
---

# Amazon EMR Containers operations (emr-containers)

## Signature / Usage

Operations of `emr-containers` (sdkId `EMR containers`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CancelJobRun`, built from the `smithy.api#http` trait; no values or body.

```http
DELETE /virtualclusters/{virtualClusterId}/jobruns/{id} HTTP/1.1
```

## Options / Props

### `CancelJobRun`

- Cancels a job run. A job run is a unit of work, such as a Spark jar, PySpark script, or SparkSQL query, that you submit to Amazon EMR on EKS.
- HTTP: `DELETE /virtualclusters/{virtualClusterId}/jobruns/{id}` (success 200)
- CLI: `aws emr-containers cancel-job-run`
- boto3: `cancel_job_run` (client `emr-containers`)
- IAM actions: `emr-containers:CancelJobRun`

Request (`CancelJobRunRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | uri | yes | length 1..64; pattern `^[0-9a-z]+$` | The ID of the job run to cancel. |
| `virtualClusterId` | string | uri | yes | length 1..64; pattern `^[0-9a-z]+$` | The ID of the virtual cluster for which the job run will be canceled. |

Response (`CancelJobRunResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 1..64; pattern `^[0-9a-z]+$` | The output contains the ID of the cancelled job run. |
| `virtualClusterId` | string | body | length 1..64; pattern `^[0-9a-z]+$` | The output contains the virtual cluster ID for which the job run is cancelled. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateJobTemplate`

- Creates a job template. Job template stores values of StartJobRun API request in a template and can be used to start a job run. Job template allows two use cases: avoid repeating recurring StartJobRun API request values, enforcing certain values in StartJobRun API request.
- HTTP: `POST /jobtemplates` (success 200)
- CLI: `aws emr-containers create-job-template`
- boto3: `create_job_template` (client `emr-containers`)
- IAM actions: `emr-containers:CreateJobTemplate`, `emr-containers:TagResource`

Request (`CreateJobTemplateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 1..64; pattern `^[\.\-_/#A-Za-z0-9]+$` | The specified name of the job template. |
| `clientToken` | string | body | yes | length 1..64; pattern `\S` | The client token of the job template. |
| `jobTemplateData` | [JobTemplateData](shapes-1.md#jobtemplatedata) | body | yes |  | The job template data which holds values of StartJobRun API request. |
| `tags` | map<string, string> | body | no | length 0..50 | The tags that are associated with the job template. |
| `kmsKeyArn` | string | body | no | length 3..2048; pattern `^(arn:(aws[a-zA-Z0-9-]*):kms:.+:(\d{12})?:key\/[(0-9a-zA-Z)-?]+\|\$\{[a-zA-Z]\w*\})$` | The KMS key ARN used to encrypt the job template. |

Response (`CreateJobTemplateResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 1..64; pattern `^[0-9a-z]+$` | This output display the created job template ID. |
| `name` | string | body | length 1..64; pattern `^[\.\-_/#A-Za-z0-9]+$` | This output displays the name of the created job template. |
| `arn` | string | body | length 60..1024; pattern `^arn:(aws[a-zA-Z0-9-]*):emr-containers:.+:(\d{12}):\/jobtemplates\/[0-9a-zA-Z]+$` | This output display the ARN of the created job template. |
| `createdAt` | timestamp | body |  | This output displays the date and time when the job template was created. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateManagedEndpoint`

- Creates a managed endpoint. A managed endpoint is a gateway that connects Amazon EMR Studio to Amazon EMR on EKS so that Amazon EMR Studio can communicate with your virtual cluster.
- HTTP: `POST /virtualclusters/{virtualClusterId}/endpoints` (success 200)
- CLI: `aws emr-containers create-managed-endpoint`
- boto3: `create_managed_endpoint` (client `emr-containers`)
- IAM actions: `emr-containers:CreateManagedEndpoint`, `emr-containers:TagResource`, `ec2:AuthorizeSecurityGroupEgress`, `ec2:AuthorizeSecurityGroupIngress`, `ec2:CreateSecurityGroup`, `ec2:DeleteSecurityGroup`, `ec2:RevokeSecurityGroupEgress`, `ec2:RevokeSecurityGroupIngress`, `iam:PassRole`

Request (`CreateManagedEndpointRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 1..64; pattern `^[\.\-_/#A-Za-z0-9]+$` | The name of the managed endpoint. |
| `virtualClusterId` | string | uri | yes | length 1..64; pattern `^[0-9a-z]+$` | The ID of the virtual cluster for which a managed endpoint is created. |
| `type` | string | body | yes | length 1..64; pattern `\S` | The type of the managed endpoint. |
| `releaseLabel` | string | body | yes | length 1..64; pattern `^[\.\-_/A-Za-z0-9]+$` | The Amazon EMR release version. |
| `executionRoleArn` | string | body | yes | length 20..2048; pattern `^arn:(aws[a-zA-Z0-9-]*):iam::(\d{12})?:(role((\u002F)\|(\u002F[\u0021-\u007F]+\u002F))[\w+=,.@-]+)$` | The ARN of the execution role. |
| `certificateArn` | string | body | no | length 44..2048; pattern `^arn:(aws[a-zA-Z0-9-]*):acm:.+:(\d{12}):certificate/.+$`; deprecated: Customer provided certificate-arn is deprecated and would be removed in future. | The certificate ARN provided by users for the managed endpoint. This field is under deprecation and will be removed in future releases. |
| `configurationOverrides` | [ConfigurationOverrides](shapes-1.md#configurationoverrides) | body | no |  | The configuration settings that will be used to override existing configurations. |
| `clientToken` | string | body | yes | length 1..64; pattern `\S` | The client idempotency token for this create call. |
| `tags` | map<string, string> | body | no | length 0..50 | The tags of the managed endpoint. |
| `sessionIdleTimeoutInMinutes` | integer | body | no | model default `0` | The number of idle minutes before the managed endpoint session times out. |

Response (`CreateManagedEndpointResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 1..64; pattern `^[0-9a-z]+$` | The output contains the ID of the managed endpoint. |
| `name` | string | body | length 1..64; pattern `^[\.\-_/#A-Za-z0-9]+$` | The output contains the name of the managed endpoint. |
| `arn` | string | body | length 60..1024; pattern `^arn:(aws[a-zA-Z0-9-]*):emr-containers:.+:(\d{12}):\/virtualclusters\/[0-9a-zA-Z]+\/endpoints\/[0-9a-zA-Z]+$` | The output contains the ARN of the managed endpoint. |
| `virtualClusterId` | string | body | length 1..64; pattern `^[0-9a-z]+$` | The output contains the ID of the virtual cluster. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateSecurityConfiguration`

- Creates a security configuration. Security configurations in Amazon EMR on EKS are templates for different security setups. You can use security configurations to configure the Lake Formation integration setup. You can also create a security configuration to re-use a security setup each time you create a virtual cluster.
- HTTP: `POST /securityconfigurations` (success 200)
- CLI: `aws emr-containers create-security-configuration`
- boto3: `create_security_configuration` (client `emr-containers`)
- IAM actions: `emr-containers:CreateSecurityConfiguration`, `emr-containers:TagResource`

Request (`CreateSecurityConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientToken` | string | body | yes | length 1..64; pattern `\S` | The client idempotency token to use when creating the security configuration. |
| `name` | string | body | yes | length 1..64; pattern `^[\.\-_/#A-Za-z0-9]+$` | The name of the security configuration. |
| `containerProvider` | [ContainerProvider](shapes-1.md#containerprovider) | body | no |  | The container provider associated with the security configuration. |
| `securityConfigurationData` | [SecurityConfigurationData](shapes-1.md#securityconfigurationdata) | body | yes |  | Security configuration input for the request. |
| `tags` | map<string, string> | body | no | length 0..50 | The tags to add to the security configuration. |

Response (`CreateSecurityConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 1..64; pattern `^[0-9a-z]+$` | The ID of the security configuration. |
| `name` | string | body | length 1..64; pattern `^[\.\-_/#A-Za-z0-9]+$` | The name of the security configuration. |
| `arn` | string | body | length 60..1024; pattern `^arn:(aws[a-zA-Z0-9-]*):emr-containers:.+:(\d{12}):\/securityconfigurations\/[0-9a-zA-Z]+$` | The ARN (Amazon Resource Name) of the security configuration. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateVirtualCluster`

- Creates a virtual cluster. Virtual cluster is a managed entity on Amazon EMR on EKS. You can create, update, describe, list and delete virtual clusters. They do not consume any additional resource in your system. A single virtual cluster maps to a single Kubernetes namespace. Given this relationship, you can model virtual clusters the same way you model Kubernetes namespaces to meet your requirements.
- HTTP: `POST /virtualclusters` (success 200)
- CLI: `aws emr-containers create-virtual-cluster`
- boto3: `create_virtual_cluster` (client `emr-containers`)
- IAM actions: `emr-containers:CreateVirtualCluster`, `emr-containers:TagResource`

Request (`CreateVirtualClusterRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 1..64; pattern `^[\.\-_/#A-Za-z0-9]+$` | The specified name of the virtual cluster. |
| `containerProvider` | [ContainerProvider](shapes-1.md#containerprovider) | body | yes |  | The container provider of the virtual cluster. |
| `clientToken` | string | body | yes | length 1..64; pattern `\S` | The client token of the virtual cluster. |
| `tags` | map<string, string> | body | no | length 0..50 | The tags assigned to the virtual cluster. |
| `securityConfigurationId` | string | body | no | length 1..64; pattern `^[0-9a-z]+$` | The ID of the security configuration. |
| `sessionEnabled` | boolean | body | no |  | Indicates whether the virtual cluster has session support enabled. |
| `schedulerConfiguration` | [SchedulerConfiguration](shapes-1.md#schedulerconfiguration) | body | no |  | The scheduler configuration (concurrency and queue limits) to apply to the virtual cluster at creation time. If you omit this field, the service applies a default limit of 1,000 concurrent job runs and does not limit queue depth. |

Response (`CreateVirtualClusterResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 1..64; pattern `^[0-9a-z]+$` | This output contains the virtual cluster ID. |
| `name` | string | body | length 1..64; pattern `^[\.\-_/#A-Za-z0-9]+$` | This output contains the name of the virtual cluster. |
| `arn` | string | body | length 60..1024; pattern `^arn:(aws[a-zA-Z0-9-]*):emr-containers:.+:(\d{12}):\/virtualclusters\/[0-9a-zA-Z]+$` | This output contains the ARN of virtual cluster. |

Errors: [`EKSRequestThrottledException`](shapes-1.md#eksrequestthrottledexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteJobTemplate`

- Deletes a job template. Job template stores values of StartJobRun API request in a template and can be used to start a job run. Job template allows two use cases: avoid repeating recurring StartJobRun API request values, enforcing certain values in StartJobRun API request.
- HTTP: `DELETE /jobtemplates/{id}` (success 200)
- CLI: `aws emr-containers delete-job-template`
- boto3: `delete_job_template` (client `emr-containers`)
- IAM actions: `emr-containers:DeleteJobTemplate`

Request (`DeleteJobTemplateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | uri | yes | length 1..64; pattern `^[0-9a-z]+$` | The ID of the job template that will be deleted. |

Response (`DeleteJobTemplateResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 1..64; pattern `^[0-9a-z]+$` | This output contains the ID of the job template that was deleted. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteManagedEndpoint`

- Deletes a managed endpoint. A managed endpoint is a gateway that connects Amazon EMR Studio to Amazon EMR on EKS so that Amazon EMR Studio can communicate with your virtual cluster.
- HTTP: `DELETE /virtualclusters/{virtualClusterId}/endpoints/{id}` (success 200)
- CLI: `aws emr-containers delete-managed-endpoint`
- boto3: `delete_managed_endpoint` (client `emr-containers`)
- IAM actions: `emr-containers:DeleteManagedEndpoint`, `ec2:DeleteSecurityGroup`, `ec2:RevokeSecurityGroupEgress`, `ec2:RevokeSecurityGroupIngress`

Request (`DeleteManagedEndpointRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | uri | yes | length 1..64; pattern `^[0-9a-z]+$` | The ID of the managed endpoint. |
| `virtualClusterId` | string | uri | yes | length 1..64; pattern `^[0-9a-z]+$` | The ID of the endpoint's virtual cluster. |

Response (`DeleteManagedEndpointResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 1..64; pattern `^[0-9a-z]+$` | The output displays the ID of the managed endpoint. |
| `virtualClusterId` | string | body | length 1..64; pattern `^[0-9a-z]+$` | The output displays the ID of the endpoint's virtual cluster. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteSecurityConfiguration`

- Deletes a security configuration.
- HTTP: `DELETE /securityconfigurations/{id}` (success 200)
- CLI: `aws emr-containers delete-security-configuration`
- boto3: `delete_security_configuration` (client `emr-containers`)
- IAM actions: `emr-containers:DeleteSecurityConfiguration`

Request (`DeleteSecurityConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | uri | yes | length 1..64; pattern `^[0-9a-z]+$` | The ID of the security configuration to delete. |

Response (`DeleteSecurityConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 1..64; pattern `^[0-9a-z]+$` | The ID of the deleted security configuration. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteVirtualCluster`

- Deletes a virtual cluster. Virtual cluster is a managed entity on Amazon EMR on EKS. You can create, update, describe, list and delete virtual clusters. They do not consume any additional resource in your system. A single virtual cluster maps to a single Kubernetes namespace. Given this relationship, you can model virtual clusters the same way you model Kubernetes namespaces to meet your requirements.
- HTTP: `DELETE /virtualclusters/{id}` (success 200)
- CLI: `aws emr-containers delete-virtual-cluster`
- boto3: `delete_virtual_cluster` (client `emr-containers`)
- IAM actions: `emr-containers:DeleteVirtualCluster`, `eks:AssociateAccessPolicy`, `eks:DeleteAccessEntry`, `eks:DescribeAccessEntry`, `eks:DisassociateAccessPolicy`, `eks:ListAssociatedAccessPolicies`

Request (`DeleteVirtualClusterRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | uri | yes | length 1..64; pattern `^[0-9a-z]+$` | The ID of the virtual cluster that will be deleted. |

Response (`DeleteVirtualClusterResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 1..64; pattern `^[0-9a-z]+$` | This output contains the ID of the virtual cluster that will be deleted. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeJobRun`

- Displays detailed information about a job run. A job run is a unit of work, such as a Spark jar, PySpark script, or SparkSQL query, that you submit to Amazon EMR on EKS.
- HTTP: `GET /virtualclusters/{virtualClusterId}/jobruns/{id}` (success 200)
- CLI: `aws emr-containers describe-job-run`
- boto3: `describe_job_run` (client `emr-containers`)
- IAM actions: `emr-containers:DescribeJobRun`

Request (`DescribeJobRunRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | uri | yes | length 1..64; pattern `^[0-9a-z]+$` | The ID of the job run request. |
| `virtualClusterId` | string | uri | yes | length 1..64; pattern `^[0-9a-z]+$` | The ID of the virtual cluster for which the job run is submitted. |

Response (`DescribeJobRunResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `jobRun` | [JobRun](shapes-1.md#jobrun) | body |  | The output displays information about a job run. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeJobTemplate`

- Displays detailed information about a specified job template. Job template stores values of StartJobRun API request in a template and can be used to start a job run. Job template allows two use cases: avoid repeating recurring StartJobRun API request values, enforcing certain values in StartJobRun API request.
- HTTP: `GET /jobtemplates/{id}` (success 200)
- CLI: `aws emr-containers describe-job-template`
- boto3: `describe_job_template` (client `emr-containers`)
- IAM actions: `emr-containers:DescribeJobTemplate`

Request (`DescribeJobTemplateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | uri | yes | length 1..64; pattern `^[0-9a-z]+$` | The ID of the job template that will be described. |

Response (`DescribeJobTemplateResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `jobTemplate` | [JobTemplate](shapes-1.md#jobtemplate) | body |  | This output displays information about the specified job template. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeManagedEndpoint`

- Displays detailed information about a managed endpoint. A managed endpoint is a gateway that connects Amazon EMR Studio to Amazon EMR on EKS so that Amazon EMR Studio can communicate with your virtual cluster.
- HTTP: `GET /virtualclusters/{virtualClusterId}/endpoints/{id}` (success 200)
- CLI: `aws emr-containers describe-managed-endpoint`
- boto3: `describe_managed_endpoint` (client `emr-containers`)
- IAM actions: `emr-containers:DescribeManagedEndpoint`

Request (`DescribeManagedEndpointRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | uri | yes | length 1..64; pattern `^[0-9a-z]+$` | This output displays ID of the managed endpoint. |
| `virtualClusterId` | string | uri | yes | length 1..64; pattern `^[0-9a-z]+$` | The ID of the endpoint's virtual cluster. |

Response (`DescribeManagedEndpointResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `endpoint` | [Endpoint](shapes-1.md#endpoint) | body |  | This output displays information about a managed endpoint. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeSecurityConfiguration`

- Displays detailed information about a specified security configuration. Security configurations in Amazon EMR on EKS are templates for different security setups. You can use security configurations to configure the Lake Formation integration setup. You can also create a security configuration to re-use a security setup each time you create a virtual cluster.
- HTTP: `GET /securityconfigurations/{id}` (success 200)
- CLI: `aws emr-containers describe-security-configuration`
- boto3: `describe_security_configuration` (client `emr-containers`)
- IAM actions: `emr-containers:DescribeSecurityConfiguration`

Request (`DescribeSecurityConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | uri | yes | length 1..64; pattern `^[0-9a-z]+$` | The ID of the security configuration. |

Response (`DescribeSecurityConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `securityConfiguration` | [SecurityConfiguration](shapes-1.md#securityconfiguration) | body |  | Details of the security configuration. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeVirtualCluster`

- Displays detailed information about a specified virtual cluster. Virtual cluster is a managed entity on Amazon EMR on EKS. You can create, update, describe, list and delete virtual clusters. They do not consume any additional resource in your system. A single virtual cluster maps to a single Kubernetes namespace. Given this relationship, you can model virtual clusters the same way you model Kubernetes namespaces to meet your requirements.
- HTTP: `GET /virtualclusters/{id}` (success 200)
- CLI: `aws emr-containers describe-virtual-cluster`
- boto3: `describe_virtual_cluster` (client `emr-containers`)
- IAM actions: `emr-containers:DescribeVirtualCluster`

Request (`DescribeVirtualClusterRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | uri | yes | length 1..64; pattern `^[0-9a-z]+$` | The ID of the virtual cluster that will be described. |

Response (`DescribeVirtualClusterResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `virtualCluster` | [VirtualCluster](shapes-1.md#virtualcluster) | body |  | This output displays information about the specified virtual cluster. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetManagedEndpointSessionCredentials`

- Generate a session token to connect to a managed endpoint.
- HTTP: `POST /virtualclusters/{virtualClusterIdentifier}/endpoints/{endpointIdentifier}/credentials` (success 200)
- CLI: `aws emr-containers get-managed-endpoint-session-credentials`
- boto3: `get_managed_endpoint_session_credentials` (client `emr-containers`)
- IAM actions: `emr-containers:GetManagedEndpointSessionCredentials`

Request (`GetManagedEndpointSessionCredentialsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `endpointIdentifier` | string | uri | yes | length 1..2048; pattern `\S` | The ARN of the managed endpoint for which the request is submitted. |
| `virtualClusterIdentifier` | string | uri | yes | length 1..2048; pattern `\S` | The ARN of the Virtual Cluster which the Managed Endpoint belongs to. |
| `executionRoleArn` | string | body | yes | length 20..2048; pattern `^arn:(aws[a-zA-Z0-9-]*):iam::(\d{12})?:(role((\u002F)\|(\u002F[\u0021-\u007F]+\u002F))[\w+=,.@-]+)$` | The IAM Execution Role ARN that will be used by the job run. |
| `credentialType` | string | body | yes | length 1..64; pattern `^.*\S.*$` | Type of the token requested. Currently supported and default value of this field is “TOKEN.” |
| `durationInSeconds` | integer | body | no |  | Duration in seconds for which the session token is valid. The default duration is 15 minutes and the maximum is 12 hours. |
| `logContext` | string | body | no | length 3..63; pattern `^((?!.*-s3alias)(?!xn--.*)[a-z0-9][-a-z0-9.]*)?[a-z0-9]$` | String identifier used to separate sections of the execution logs uploaded to S3. |
| `clientToken` | string | body | no | length 1..64; pattern `\S` | The client idempotency token of the job run request. |

Response (`GetManagedEndpointSessionCredentialsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 1..64; pattern `^[0-9a-z]+$` | The identifier of the session token returned. |
| `credentials` | [Credentials](shapes-1.md#credentials) | body |  | The structure containing the session credentials. |
| `endpointCredentials` | [Credentials](shapes-1.md#credentials) | body |  | The session credentials that the operation returns. |
| `expiresAt` | timestamp | body |  | The date and time when the session token will expire. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`RequestThrottledException`](shapes-1.md#requestthrottledexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListJobRuns`

- Lists job runs based on a set of parameters. A job run is a unit of work, such as a Spark jar, PySpark script, or SparkSQL query, that you submit to Amazon EMR on EKS.
- HTTP: `GET /virtualclusters/{virtualClusterId}/jobruns` (success 200)
- CLI: `aws emr-containers list-job-runs`
- boto3: `list_job_runs` (client `emr-containers`)
- IAM actions: `emr-containers:ListJobRuns`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `jobRuns`, pageSize `maxResults`

Request (`ListJobRunsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `virtualClusterId` | string | uri | yes | length 1..64; pattern `^[0-9a-z]+$` | The ID of the virtual cluster for which to list the job run. |
| `createdBefore` | timestamp | query `createdBefore` | no |  | The date and time before which the job runs were submitted. |
| `createdAfter` | timestamp | query `createdAfter` | no |  | The date and time after which the job runs were submitted. |
| `name` | string | query `name` | no | length 1..64; pattern `^[\.\-_/#A-Za-z0-9]+$` | The name of the job run. |
| `states` | list<[JobRunState](shapes-1.md#jobrunstate)> | query `states` | no | length 0..10 | The states of the job run. |
| `maxResults` | integer | query `maxResults` | no |  | The maximum number of job runs that can be listed. |
| `nextToken` | string | query `nextToken` | no | length 1..1024; pattern `\S` | The token for the next set of job runs to return. |

Response (`ListJobRunsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `jobRuns` | list<[JobRun](shapes-1.md#jobrun)> | body |  | This output lists information about the specified job runs. |
| `nextToken` | string | body | length 1..1024; pattern `\S` | This output displays the token for the next set of job runs. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListJobTemplates`

- Lists job templates based on a set of parameters. Job template stores values of StartJobRun API request in a template and can be used to start a job run. Job template allows two use cases: avoid repeating recurring StartJobRun API request values, enforcing certain values in StartJobRun API request.
- HTTP: `GET /jobtemplates` (success 200)
- CLI: `aws emr-containers list-job-templates`
- boto3: `list_job_templates` (client `emr-containers`)
- IAM actions: `emr-containers:ListJobTemplates`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `templates`, pageSize `maxResults`

Request (`ListJobTemplatesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `createdAfter` | timestamp | query `createdAfter` | no |  | The date and time after which the job templates were created. |
| `createdBefore` | timestamp | query `createdBefore` | no |  | The date and time before which the job templates were created. |
| `maxResults` | integer | query `maxResults` | no |  | The maximum number of job templates that can be listed. |
| `nextToken` | string | query `nextToken` | no | length 1..1024; pattern `\S` | The token for the next set of job templates to return. |

Response (`ListJobTemplatesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `templates` | list<[JobTemplate](shapes-1.md#jobtemplate)> | body |  | This output lists information about the specified job templates. |
| `nextToken` | string | body | length 1..1024; pattern `\S` | This output displays the token for the next set of job templates. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListManagedEndpoints`

- Lists managed endpoints based on a set of parameters. A managed endpoint is a gateway that connects Amazon EMR Studio to Amazon EMR on EKS so that Amazon EMR Studio can communicate with your virtual cluster.
- HTTP: `GET /virtualclusters/{virtualClusterId}/endpoints` (success 200)
- CLI: `aws emr-containers list-managed-endpoints`
- boto3: `list_managed_endpoints` (client `emr-containers`)
- IAM actions: `emr-containers:ListManagedEndpoints`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `endpoints`, pageSize `maxResults`

Request (`ListManagedEndpointsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `virtualClusterId` | string | uri | yes | length 1..64; pattern `^[0-9a-z]+$` | The ID of the virtual cluster. |
| `createdBefore` | timestamp | query `createdBefore` | no |  | The date and time before which the endpoints are created. |
| `createdAfter` | timestamp | query `createdAfter` | no |  | The date and time after which the endpoints are created. |
| `types` | list<string> | query `types` | no | length 0..10 | The types of the managed endpoints. |
| `states` | list<[EndpointState](shapes-1.md#endpointstate)> | query `states` | no | length 0..10 | The states of the managed endpoints. |
| `maxResults` | integer | query `maxResults` | no |  | The maximum number of managed endpoints that can be listed. |
| `nextToken` | string | query `nextToken` | no | length 1..1024; pattern `\S` | The token for the next set of managed endpoints to return. |

Response (`ListManagedEndpointsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `endpoints` | list<[Endpoint](shapes-1.md#endpoint)> | body |  | The managed endpoints to be listed. |
| `nextToken` | string | body | length 1..1024; pattern `\S` | The token for the next set of endpoints to return. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListSecurityConfigurations`

- Lists security configurations based on a set of parameters. Security configurations in Amazon EMR on EKS are templates for different security setups. You can use security configurations to configure the Lake Formation integration setup. You can also create a security configuration to re-use a security setup each time you create a virtual cluster.
- HTTP: `GET /securityconfigurations` (success 200)
- CLI: `aws emr-containers list-security-configurations`
- boto3: `list_security_configurations` (client `emr-containers`)
- IAM actions: `emr-containers:ListSecurityConfigurations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `securityConfigurations`, pageSize `maxResults`

Request (`ListSecurityConfigurationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `createdAfter` | timestamp | query `createdAfter` | no |  | The date and time after which the security configuration was created. |
| `createdBefore` | timestamp | query `createdBefore` | no |  | The date and time before which the security configuration was created. |
| `maxResults` | integer | query `maxResults` | no |  | The maximum number of security configurations the operation can list. |
| `nextToken` | string | query `nextToken` | no | length 1..1024; pattern `\S` | The token for the next set of security configurations to return. |

Response (`ListSecurityConfigurationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `securityConfigurations` | list<[SecurityConfiguration](shapes-1.md#securityconfiguration)> | body |  | The list of returned security configurations. |
| `nextToken` | string | body | length 1..1024; pattern `\S` | The token for the next set of security configurations to return. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Lists the tags assigned to the resources.
- HTTP: `GET /tags/{resourceArn}` (success 200)
- CLI: `aws emr-containers list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `emr-containers`)
- IAM actions: `emr-containers:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 60..500; pattern `^arn:(aws[a-zA-Z0-9-]*):emr-containers:.+:(\d{12}):/virtualclusters/.+$` | The ARN of tagged resources. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | body | length 0..50 | The tags assigned to resources. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListVirtualClusters`

- Lists information about the specified virtual cluster. Virtual cluster is a managed entity on Amazon EMR on EKS. You can create, update, describe, list and delete virtual clusters. They do not consume any additional resource in your system. A single virtual cluster maps to a single Kubernetes namespace. Given this relationship, you can model virtual clusters the same way you model Kubernetes namespaces to meet your requirements.
- HTTP: `GET /virtualclusters` (success 200)
- CLI: `aws emr-containers list-virtual-clusters`
- boto3: `list_virtual_clusters` (client `emr-containers`)
- IAM actions: `emr-containers:ListVirtualClusters`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `virtualClusters`, pageSize `maxResults`

Request (`ListVirtualClustersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `containerProviderId` | string | query `containerProviderId` | no | length 1..1024; pattern `\S` | The container provider ID of the virtual cluster. |
| `containerProviderType` | [ContainerProviderType](shapes-1.md#containerprovidertype) | query `containerProviderType` | no |  | The container provider type of the virtual cluster. Amazon EKS is the only supported type as of now. |
| `createdAfter` | timestamp | query `createdAfter` | no |  | The date and time after which the virtual clusters are created. |
| `createdBefore` | timestamp | query `createdBefore` | no |  | The date and time before which the virtual clusters are created. |
| `states` | list<[VirtualClusterState](shapes-1.md#virtualclusterstate)> | query `states` | no | length 0..10 | The states of the requested virtual clusters. |
| `maxResults` | integer | query `maxResults` | no |  | The maximum number of virtual clusters that can be listed. |
| `nextToken` | string | query `nextToken` | no | length 1..1024; pattern `\S` | The token for the next set of virtual clusters to return. |
| `eksAccessEntryIntegrated` | boolean | query `eksAccessEntryIntegrated` | no |  | Optional Boolean that specifies whether the operation should return the virtual clusters that have the access entry integration enabled or disabled. If not specified, the operation returns all applicable virtual clusters. |

Response (`ListVirtualClustersResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `virtualClusters` | list<[VirtualCluster](shapes-1.md#virtualcluster)> | body |  | This output lists the specified virtual clusters. |
| `nextToken` | string | body | length 1..1024; pattern `\S` | This output displays the token for the next set of virtual clusters. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartJobRun`

- Starts a job run. A job run is a unit of work, such as a Spark jar, PySpark script, or SparkSQL query, that you submit to Amazon EMR on EKS.
- HTTP: `POST /virtualclusters/{virtualClusterId}/jobruns` (success 200)
- CLI: `aws emr-containers start-job-run`
- boto3: `start_job_run` (client `emr-containers`)
- IAM actions: `emr-containers:DescribeJobTemplate`, `emr-containers:StartJobRun`, `emr-containers:TagResource`, `iam:PassRole`

Request (`StartJobRunRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | no | length 1..64; pattern `^[\.\-_/#A-Za-z0-9]+$` | The name of the job run. |
| `virtualClusterId` | string | uri | yes | length 1..64; pattern `^[0-9a-z]+$` | The virtual cluster ID for which the job run request is submitted. |
| `clientToken` | string | body | yes | length 1..64; pattern `\S` | The client idempotency token of the job run request. |
| `executionRoleArn` | string | body | no | length 20..2048; pattern `^arn:(aws[a-zA-Z0-9-]*):iam::(\d{12})?:(role((\u002F)\|(\u002F[\u0021-\u007F]+\u002F))[\w+=,.@-]+)$` | The execution role ARN for the job run. |
| `releaseLabel` | string | body | no | length 1..64; pattern `^[\.\-_/A-Za-z0-9]+$` | The Amazon EMR release version to use for the job run. |
| `jobDriver` | [JobDriver](shapes-1.md#jobdriver) | body | no |  | The job driver for the job run. |
| `configurationOverrides` | [ConfigurationOverrides](shapes-1.md#configurationoverrides) | body | no |  | The configuration overrides for the job run. |
| `tags` | map<string, string> | body | no | length 0..50 | The tags assigned to job runs. |
| `jobTemplateId` | string | body | no | length 1..64; pattern `^[0-9a-z]+$` | The job template ID to be used to start the job run. |
| `jobTemplateParameters` | map<string, string> | body | no | length 0..100 | The values of job template parameters to start a job run. |
| `retryPolicyConfiguration` | [RetryPolicyConfiguration](shapes-1.md#retrypolicyconfiguration) | body | no |  | The retry policy configuration for the job run. |

Response (`StartJobRunResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 1..64; pattern `^[0-9a-z]+$` | This output displays the started job run ID. |
| `name` | string | body | length 1..64; pattern `^[\.\-_/#A-Za-z0-9]+$` | This output displays the name of the started job run. |
| `arn` | string | body | length 60..1024; pattern `^arn:(aws[a-zA-Z0-9-]*):emr-containers:.+:(\d{12}):\/virtualclusters\/[0-9a-zA-Z]+\/jobruns\/[0-9a-zA-Z]+$` | This output lists the ARN of job run. |
| `virtualClusterId` | string | body | length 1..64; pattern `^[0-9a-z]+$` | This output displays the virtual cluster ID for which the job run was submitted. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Assigns tags to resources. A tag is a label that you assign to an Amazon Web Services resource. Each tag consists of a key and an optional value, both of which you define. Tags enable you to categorize your Amazon Web Services resources by attributes such as purpose, owner, or environment. When you have many resources of the same type, you can quickly identify a specific resource based on the tags you've assigned to it. For example, you can define a set of tags for your Amazon EMR on EKS clusters to help you track each cluster's owner and stack level. We recommend that you devise a consistent set of tag keys for each resource type. You can then search and filter the resources based on the tags that you add.
- HTTP: `POST /tags/{resourceArn}` (success 200)
- CLI: `aws emr-containers tag-resource`
- boto3: `tag_resource` (client `emr-containers`)
- IAM actions: `emr-containers:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 60..500; pattern `^arn:(aws[a-zA-Z0-9-]*):emr-containers:.+:(\d{12}):/virtualclusters/.+$` | The ARN of resources. |
| `tags` | map<string, string> | body | yes | length 0..50 | The tags assigned to resources. |

Response (`TagResourceResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Removes tags from resources.
- HTTP: `DELETE /tags/{resourceArn}` (success 200)
- CLI: `aws emr-containers untag-resource`
- boto3: `untag_resource` (client `emr-containers`)
- IAM actions: `emr-containers:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 60..500; pattern `^arn:(aws[a-zA-Z0-9-]*):emr-containers:.+:(\d{12}):/virtualclusters/.+$` | The ARN of resources. |
| `tagKeys` | list<string> | query `tagKeys` | yes | length 0..50 | The tag keys of the resources. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateVirtualCluster`

- Updates a virtual cluster. Virtual cluster is a managed entity on Amazon EMR on EKS. You can create, update, describe, list and delete virtual clusters. They do not consume any additional resource in your system. A single virtual cluster maps to a single Kubernetes namespace. Given this relationship, you can model virtual clusters the same way you model Kubernetes namespaces to meet your requirements.
- HTTP: `PATCH /virtualclusters/{id}` (success 200)
- CLI: `aws emr-containers update-virtual-cluster`
- boto3: `update_virtual_cluster` (client `emr-containers`)
- IAM actions: not listed in the Service Authorization Reference
- Idempotent

Request (`UpdateVirtualClusterRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | uri | yes | length 1..64; pattern `^[0-9a-z]+$` | The ID of the virtual cluster to update. |
| `schedulerConfiguration` | [SchedulerConfiguration](shapes-1.md#schedulerconfiguration) | body | no |  | The scheduler configuration to apply to the virtual cluster. The new configuration fully replaces the existing one. If you omit `maxInQueueJobRuns`, the service removes the queue-depth limit. If you omit `maxConcurrentJobRuns`, the service applies the default limit of 1,000 concurrent job runs. |
| `clientToken` | string | body | yes | length 1..64; pattern `\S` | A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If this token matches a previous request, the service ignores the request, but does not return an error. |

Response (`UpdateVirtualClusterResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `virtualCluster` | [VirtualCluster](shapes-1.md#virtualcluster) | body |  | The updated virtual cluster. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/emr-containers/service/2020-10-01/emr-containers-2020-10-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: input members of the operation `CreateManagedEndpoint`: `certificateArn` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Customer provided certificate-arn is deprecated and would be removed in future.").
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_emr-containers.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/emr-containers/2020-10-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/emr-containers/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
