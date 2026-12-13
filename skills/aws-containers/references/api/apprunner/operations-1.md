---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/apprunner/service/2020-05-15/apprunner-2020-05-15.json
---

# AWS App Runner operations (apprunner)

## Signature / Usage

Operations of `apprunner` (sdkId `AppRunner`, protocol `awsJson1_0`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AssociateCustomDomain`, built from the `awsJson1_0` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: AppRunner.AssociateCustomDomain
```

## Options / Props

### `AssociateCustomDomain`

- Associate your own domain name with the App Runner subdomain URL of your App Runner service.<br>After you call `AssociateCustomDomain` and receive a successful response, use the information in the CustomDomain record that's returned to add CNAME records to your Domain Name System (DNS). For each mapped domain name, add a mapping to the target App Runner subdomain and one or more certificate validation records. App Runner then performs DNS validation to verify that you own or control the domain name that you associated. App Runner tracks domain validity in a certificate stored in [AWS Certificate Manager (ACM)](https://docs.aws.amazon.com/acm/latest/userguide).
- HTTP: `POST /` with `X-Amz-Target: AppRunner.AssociateCustomDomain`
- CLI: `aws apprunner associate-custom-domain`
- boto3: `associate_custom_domain` (client `apprunner`)
- IAM actions: `apprunner:AssociateCustomDomain`

Request (`AssociateCustomDomainRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceArn` | string | yes | length 1..1011; pattern `^arn:aws(-[\w]+)*:[a-z0-9-\\.]{0,63}:[a-z0-9-\\.]{0,63}:[0-9]{12}:(\w\|\/\|-){1,1011}$` | The Amazon Resource Name (ARN) of the App Runner service that you want to associate a custom domain name with. |
| `DomainName` | string | yes | length 1..255; pattern `^[A-Za-z0-9*.-]{1,255}$` | A custom domain endpoint to associate. Specify a root domain (for example, `example.com`), a subdomain (for example, `login.example.com` or `admin.login.example.com`), or a wildcard (for example, `*.example.com`). |
| `EnableWWWSubdomain` | boolean | no |  | Set to `true` to associate the subdomain `www.DomainName` with the App Runner service in addition to the base domain.<br>Default: `true` |

Response (`AssociateCustomDomainResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DNSTarget` | string | length 0..51200; pattern `.*` | The App Runner subdomain of the App Runner service. The custom domain name is mapped to this target name. |
| `ServiceArn` | string | length 1..1011; pattern `^arn:aws(-[\w]+)*:[a-z0-9-\\.]{0,63}:[a-z0-9-\\.]{0,63}:[0-9]{12}:(\w\|\/\|-){1,1011}$` | The Amazon Resource Name (ARN) of the App Runner service with which a custom domain name is associated. |
| `CustomDomain` | [CustomDomain](shapes-1.md#customdomain) |  | A description of the domain name that's being associated. |
| `VpcDNSTargets` | list<[VpcDNSTarget](shapes-1.md#vpcdnstarget)> |  | DNS Target records for the custom domains of this Amazon VPC. |

Errors: [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`InvalidStateException`](shapes-1.md#invalidstateexception)

### `CreateAutoScalingConfiguration`

- Create an App Runner automatic scaling configuration resource. App Runner requires this resource when you create or update App Runner services and you require non-default auto scaling settings. You can share an auto scaling configuration across multiple services.<br>Create multiple revisions of a configuration by calling this action multiple times using the same `AutoScalingConfigurationName`. The call returns incremental `AutoScalingConfigurationRevision` values. When you create a service and configure an auto scaling configuration resource, the service uses the latest active revision of the auto scaling configuration by default. You can optionally configure the service to use a specific revision.<br>Configure a higher `MinSize` to increase the spread of your App Runner service over more Availability Zones in the Amazon Web Services Region. The tradeoff is a higher minimal cost.<br>Configure a lower `MaxSize` to control your cost. The tradeoff is lower responsiveness during peak demand.
- HTTP: `POST /` with `X-Amz-Target: AppRunner.CreateAutoScalingConfiguration`
- CLI: `aws apprunner create-auto-scaling-configuration`
- boto3: `create_auto_scaling_configuration` (client `apprunner`)
- IAM actions: `apprunner:CreateAutoScalingConfiguration`, `apprunner:TagResource`

Request (`CreateAutoScalingConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoScalingConfigurationName` | string | yes | length 4..32; pattern `^[A-Za-z0-9][A-Za-z0-9\-_]{3,31}$` | A name for the auto scaling configuration. When you use it for the first time in an Amazon Web Services Region, App Runner creates revision number `1` of this name. When you use the same name in subsequent calls, App Runner creates incremental revisions of the configuration.<br>Note:<br>Prior to the release of [Auto scale configuration enhancements](https://docs.aws.amazon.com/apprunner/latest/relnotes/release-2023-09-22-auto-scale-config.html), the name `DefaultConfiguration` was reserved.<br>This restriction is no longer in place. You can now manage `DefaultConfiguration` the same way you manage your custom auto scaling configurations. This means you can do the following with the `DefaultConfiguration` that App Runner provides:<br>- Create new revisions of the `DefaultConfiguration`.<br>- Delete the revisions of the `DefaultConfiguration`.<br>- Delete the auto scaling configuration for which the App Runner `DefaultConfiguration` was created.<br>- If you delete the auto scaling configuration you can create another custom auto scaling configuration with the same `DefaultConfiguration` name. The original `DefaultConfiguration` resource provided by App Runner remains in your account unless you make changes to it. |
| `MaxConcurrency` | integer | no | range 1..200 | The maximum number of concurrent requests that you want an instance to process. If the number of concurrent requests exceeds this limit, App Runner scales up your service.<br>Default: `100` |
| `MinSize` | integer | no | range 1..25 | The minimum number of instances that App Runner provisions for your service. The service always has at least `MinSize` provisioned instances. Some of them actively serve traffic. The rest of them (provisioned and inactive instances) are a cost-effective compute capacity reserve and are ready to be quickly activated. You pay for memory usage of all the provisioned instances. You pay for CPU usage of only the active subset.<br>App Runner temporarily doubles the number of provisioned instances during deployments, to maintain the same capacity for both old and new code.<br>Default: `1` |
| `MaxSize` | integer | no | range 1.. | The maximum number of instances that your service scales up to. At most `MaxSize` instances actively serve traffic for your service.<br>Default: `25` |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | A list of metadata items that you can associate with your auto scaling configuration resource. A tag is a key-value pair. |

Response (`CreateAutoScalingConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AutoScalingConfiguration` | [AutoScalingConfiguration](shapes-1.md#autoscalingconfiguration) |  | A description of the App Runner auto scaling configuration that's created by this request. |

Errors: [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception)

### `CreateConnection`

- Create an App Runner connection resource. App Runner requires a connection resource when you create App Runner services that access private repositories from certain third-party providers. You can share a connection across multiple services.<br>A connection resource is needed to access GitHub and Bitbucket repositories. Both require a user interface approval process through the App Runner console before you can use the connection.
- HTTP: `POST /` with `X-Amz-Target: AppRunner.CreateConnection`
- CLI: `aws apprunner create-connection`
- boto3: `create_connection` (client `apprunner`)
- IAM actions: `apprunner:CreateConnection`, `apprunner:TagResource`

Request (`CreateConnectionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConnectionName` | string | yes | length 4..32; pattern `^[A-Za-z0-9][A-Za-z0-9\-_]{3,31}$` | A name for the new connection. It must be unique across all App Runner connections for the Amazon Web Services account in the Amazon Web Services Region. |
| `ProviderType` | [ProviderType](shapes-1.md#providertype) | yes |  | The source repository provider. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | A list of metadata items that you can associate with your connection resource. A tag is a key-value pair. |

Response (`CreateConnectionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Connection` | [Connection](shapes-1.md#connection) |  | A description of the App Runner connection that's created by this request. |

Errors: [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception)

### `CreateObservabilityConfiguration`

- Create an App Runner observability configuration resource. App Runner requires this resource when you create or update App Runner services and you want to enable non-default observability features. You can share an observability configuration across multiple services.<br>Create multiple revisions of a configuration by calling this action multiple times using the same `ObservabilityConfigurationName`. The call returns incremental `ObservabilityConfigurationRevision` values. When you create a service and configure an observability configuration resource, the service uses the latest active revision of the observability configuration by default. You can optionally configure the service to use a specific revision.<br>The observability configuration resource is designed to configure multiple features (currently one feature, tracing). This action takes optional parameters that describe the configuration of these features (currently one parameter, `TraceConfiguration`). If you don't specify a feature parameter, App Runner doesn't enable the feature.
- HTTP: `POST /` with `X-Amz-Target: AppRunner.CreateObservabilityConfiguration`
- CLI: `aws apprunner create-observability-configuration`
- boto3: `create_observability_configuration` (client `apprunner`)
- IAM actions: `apprunner:CreateObservabilityConfiguration`, `apprunner:TagResource`

Request (`CreateObservabilityConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ObservabilityConfigurationName` | string | yes | length 4..32; pattern `^[A-Za-z0-9][A-Za-z0-9\-_]{3,31}$` | A name for the observability configuration. When you use it for the first time in an Amazon Web Services Region, App Runner creates revision number `1` of this name. When you use the same name in subsequent calls, App Runner creates incremental revisions of the configuration.<br>Note:<br>The name `DefaultConfiguration` is reserved. You can't use it to create a new observability configuration, and you can't create a revision of it.<br>When you want to use your own observability configuration for your App Runner service, create a configuration with a different name, and then provide it when you create or update your service. |
| `TraceConfiguration` | [TraceConfiguration](shapes-1.md#traceconfiguration) | no |  | The configuration of the tracing feature within this observability configuration. If you don't specify it, App Runner doesn't enable tracing. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | A list of metadata items that you can associate with your observability configuration resource. A tag is a key-value pair. |

Response (`CreateObservabilityConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ObservabilityConfiguration` | [ObservabilityConfiguration](shapes-1.md#observabilityconfiguration) |  | A description of the App Runner observability configuration that's created by this request. |

Errors: [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception)

### `CreateService`

- Create an App Runner service. After the service is created, the action also automatically starts a deployment.<br>This is an asynchronous operation. On a successful call, you can use the returned `OperationId` and the [ListOperations](https://docs.aws.amazon.com/apprunner/latest/api/API_ListOperations.html) call to track the operation's progress.
- HTTP: `POST /` with `X-Amz-Target: AppRunner.CreateService`
- CLI: `aws apprunner create-service`
- boto3: `create_service` (client `apprunner`)
- IAM actions: `apprunner:CreateService`, `apprunner:TagResource`, `iam:PassRole`

Request (`CreateServiceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceName` | string | yes | length 4..40; pattern `^[A-Za-z0-9][A-Za-z0-9-_]{3,39}$` | A name for the App Runner service. It must be unique across all the running App Runner services in your Amazon Web Services account in the Amazon Web Services Region. |
| `SourceConfiguration` | [SourceConfiguration](shapes-1.md#sourceconfiguration) | yes |  | The source to deploy to the App Runner service. It can be a code or an image repository. |
| `InstanceConfiguration` | [InstanceConfiguration](shapes-1.md#instanceconfiguration) | no |  | The runtime configuration of instances (scaling units) of your service. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | An optional list of metadata items that you can associate with the App Runner service resource. A tag is a key-value pair. |
| `EncryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | no |  | An optional custom encryption key that App Runner uses to encrypt the copy of your source repository that it maintains and your service logs. By default, App Runner uses an Amazon Web Services managed key. |
| `HealthCheckConfiguration` | [HealthCheckConfiguration](shapes-1.md#healthcheckconfiguration) | no |  | The settings for the health check that App Runner performs to monitor the health of the App Runner service. |
| `AutoScalingConfigurationArn` | string | no | length 1..1011; pattern `^arn:aws(-[\w]+)*:[a-z0-9-\\.]{0,63}:[a-z0-9-\\.]{0,63}:[0-9]{12}:(\w\|\/\|-){1,1011}$` | The Amazon Resource Name (ARN) of an App Runner automatic scaling configuration resource that you want to associate with your service. If not provided, App Runner associates the latest revision of a default auto scaling configuration.<br>Specify an ARN with a name and a revision number to associate that revision. For example: `arn:aws:apprunner:us-east-1:123456789012:autoscalingconfiguration/high-availability/3`<br>Specify just the name to associate the latest revision. For example: `arn:aws:apprunner:us-east-1:123456789012:autoscalingconfiguration/high-availability` |
| `NetworkConfiguration` | [NetworkConfiguration](shapes-1.md#networkconfiguration) | no |  | Configuration settings related to network traffic of the web application that the App Runner service runs. |
| `ObservabilityConfiguration` | [ServiceObservabilityConfiguration](shapes-1.md#serviceobservabilityconfiguration) | no |  | The observability configuration of your service. |

Response (`CreateServiceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Service` | [Service](shapes-1.md#service) |  | A description of the App Runner service that's created by this request. |
| `OperationId` | string | length 36..36; pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[1-5][0-9a-fA-F]{3}-[89abAB][0-9a-fA-F]{3}-[0-9a-fA-F]{12}$` | The unique ID of the asynchronous operation that this request started. You can use it combined with the [ListOperations](https://docs.aws.amazon.com/apprunner/latest/api/API_ListOperations.html) call to track the operation's progress. |

Errors: [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception)

### `CreateVpcConnector`

- Create an App Runner VPC connector resource. App Runner requires this resource when you want to associate your App Runner service to a custom Amazon Virtual Private Cloud (Amazon VPC).
- HTTP: `POST /` with `X-Amz-Target: AppRunner.CreateVpcConnector`
- CLI: `aws apprunner create-vpc-connector`
- boto3: `create_vpc_connector` (client `apprunner`)
- IAM actions: `apprunner:CreateVpcConnector`, `apprunner:TagResource`

Request (`CreateVpcConnectorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcConnectorName` | string | yes | length 4..40; pattern `^[A-Za-z0-9][A-Za-z0-9\-_]{3,39}$` | A name for the VPC connector. |
| `Subnets` | list<string> | yes |  | A list of IDs of subnets that App Runner should use when it associates your service with a custom Amazon VPC. Specify IDs of subnets of a single Amazon VPC. App Runner determines the Amazon VPC from the subnets you specify.<br>Note:<br>App Runner only supports subnets of IP address type IPv4 and dual stack (IPv4 and IPv6). |
| `SecurityGroups` | list<string> | no |  | A list of IDs of security groups that App Runner should use for access to Amazon Web Services resources under the specified subnets. If not specified, App Runner uses the default security group of the Amazon VPC. The default security group allows all outbound traffic. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | A list of metadata items that you can associate with your VPC connector resource. A tag is a key-value pair. |

Response (`CreateVpcConnectorResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VpcConnector` | [VpcConnector](shapes-1.md#vpcconnector) |  | A description of the App Runner VPC connector that's created by this request. |

Errors: [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception)

### `CreateVpcIngressConnection`

- Create an App Runner VPC Ingress Connection resource. App Runner requires this resource when you want to associate your App Runner service with an Amazon VPC endpoint.
- HTTP: `POST /` with `X-Amz-Target: AppRunner.CreateVpcIngressConnection`
- CLI: `aws apprunner create-vpc-ingress-connection`
- boto3: `create_vpc_ingress_connection` (client `apprunner`)
- IAM actions: `apprunner:CreateVpcIngressConnection`, `apprunner:TagResource`

Request (`CreateVpcIngressConnectionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceArn` | string | yes | length 1..1011; pattern `^arn:aws(-[\w]+)*:[a-z0-9-\\.]{0,63}:[a-z0-9-\\.]{0,63}:[0-9]{12}:(\w\|\/\|-){1,1011}$` | The Amazon Resource Name (ARN) for this App Runner service that is used to create the VPC Ingress Connection resource. |
| `VpcIngressConnectionName` | string | yes | length 4..40; pattern `^[A-Za-z0-9][A-Za-z0-9\-_]{3,39}$` | A name for the VPC Ingress Connection resource. It must be unique across all the active VPC Ingress Connections in your Amazon Web Services account in the Amazon Web Services Region. |
| `IngressVpcConfiguration` | [IngressVpcConfiguration](shapes-1.md#ingressvpcconfiguration) | yes |  | Specifications for the customer’s Amazon VPC and the related Amazon Web Services PrivateLink VPC endpoint that are used to create the VPC Ingress Connection resource. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | An optional list of metadata items that you can associate with the VPC Ingress Connection resource. A tag is a key-value pair. |

Response (`CreateVpcIngressConnectionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VpcIngressConnection` | [VpcIngressConnection](shapes-1.md#vpcingressconnection) |  | A description of the App Runner VPC Ingress Connection resource that's created by this request. |

Errors: [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception)

### `DeleteAutoScalingConfiguration`

- Delete an App Runner automatic scaling configuration resource. You can delete a top level auto scaling configuration, a specific revision of one, or all revisions associated with the top level configuration. You can't delete the default auto scaling configuration or a configuration that's used by one or more App Runner services.
- HTTP: `POST /` with `X-Amz-Target: AppRunner.DeleteAutoScalingConfiguration`
- CLI: `aws apprunner delete-auto-scaling-configuration`
- boto3: `delete_auto_scaling_configuration` (client `apprunner`)
- IAM actions: `apprunner:DeleteAutoScalingConfiguration`

Request (`DeleteAutoScalingConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoScalingConfigurationArn` | string | yes | length 1..1011; pattern `^arn:aws(-[\w]+)*:[a-z0-9-\\.]{0,63}:[a-z0-9-\\.]{0,63}:[0-9]{12}:(\w\|\/\|-){1,1011}$` | The Amazon Resource Name (ARN) of the App Runner auto scaling configuration that you want to delete.<br>The ARN can be a full auto scaling configuration ARN, or a partial ARN ending with either `.../name` or `.../name/revision`. If a revision isn't specified, the latest active revision is deleted. |
| `DeleteAllRevisions` | boolean | no | model default `false` | Set to `true` to delete all of the revisions associated with the `AutoScalingConfigurationArn` parameter value.<br>When `DeleteAllRevisions` is set to `true`, the only valid value for the Amazon Resource Name (ARN) is a partial ARN ending with: `.../name`. |

Response (`DeleteAutoScalingConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AutoScalingConfiguration` | [AutoScalingConfiguration](shapes-1.md#autoscalingconfiguration) |  | A description of the App Runner auto scaling configuration that this request just deleted. |

Errors: [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteConnection`

- Delete an App Runner connection. You must first ensure that there are no running App Runner services that use this connection. If there are any, the `DeleteConnection` action fails.
- HTTP: `POST /` with `X-Amz-Target: AppRunner.DeleteConnection`
- CLI: `aws apprunner delete-connection`
- boto3: `delete_connection` (client `apprunner`)
- IAM actions: `apprunner:DeleteConnection`

Request (`DeleteConnectionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConnectionArn` | string | yes | length 1..1011; pattern `^arn:aws(-[\w]+)*:[a-z0-9-\\.]{0,63}:[a-z0-9-\\.]{0,63}:[0-9]{12}:(\w\|\/\|-){1,1011}$` | The Amazon Resource Name (ARN) of the App Runner connection that you want to delete. |

Response (`DeleteConnectionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Connection` | [Connection](shapes-1.md#connection) |  | A description of the App Runner connection that this request just deleted. |

Errors: [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteObservabilityConfiguration`

- Delete an App Runner observability configuration resource. You can delete a specific revision or the latest active revision. You can't delete a configuration that's used by one or more App Runner services.
- HTTP: `POST /` with `X-Amz-Target: AppRunner.DeleteObservabilityConfiguration`
- CLI: `aws apprunner delete-observability-configuration`
- boto3: `delete_observability_configuration` (client `apprunner`)
- IAM actions: `apprunner:DeleteObservabilityConfiguration`

Request (`DeleteObservabilityConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ObservabilityConfigurationArn` | string | yes | length 1..1011; pattern `^arn:aws(-[\w]+)*:[a-z0-9-\\.]{0,63}:[a-z0-9-\\.]{0,63}:[0-9]{12}:(\w\|\/\|-){1,1011}$` | The Amazon Resource Name (ARN) of the App Runner observability configuration that you want to delete.<br>The ARN can be a full observability configuration ARN, or a partial ARN ending with either `.../name` or `.../name/revision`. If a revision isn't specified, the latest active revision is deleted. |

Response (`DeleteObservabilityConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ObservabilityConfiguration` | [ObservabilityConfiguration](shapes-1.md#observabilityconfiguration) |  | A description of the App Runner observability configuration that this request just deleted. |

Errors: [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteService`

- Delete an App Runner service.<br>This is an asynchronous operation. On a successful call, you can use the returned `OperationId` and the ListOperations call to track the operation's progress.<br>Note:<br>Make sure that you don't have any active VPCIngressConnections associated with the service you want to delete.
- HTTP: `POST /` with `X-Amz-Target: AppRunner.DeleteService`
- CLI: `aws apprunner delete-service`
- boto3: `delete_service` (client `apprunner`)
- IAM actions: `apprunner:DeleteService`, `apprunner:DisassociateCustomDomain`

Request (`DeleteServiceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceArn` | string | yes | length 1..1011; pattern `^arn:aws(-[\w]+)*:[a-z0-9-\\.]{0,63}:[a-z0-9-\\.]{0,63}:[0-9]{12}:(\w\|\/\|-){1,1011}$` | The Amazon Resource Name (ARN) of the App Runner service that you want to delete. |

Response (`DeleteServiceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Service` | [Service](shapes-1.md#service) |  | A description of the App Runner service that this request just deleted. |
| `OperationId` | string | length 36..36; pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[1-5][0-9a-fA-F]{3}-[89abAB][0-9a-fA-F]{3}-[0-9a-fA-F]{12}$` | The unique ID of the asynchronous operation that this request started. You can use it combined with the ListOperations call to track the operation's progress. |

Errors: [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteVpcConnector`

- Delete an App Runner VPC connector resource. You can't delete a connector that's used by one or more App Runner services.
- HTTP: `POST /` with `X-Amz-Target: AppRunner.DeleteVpcConnector`
- CLI: `aws apprunner delete-vpc-connector`
- boto3: `delete_vpc_connector` (client `apprunner`)
- IAM actions: `apprunner:DeleteVpcConnector`

Request (`DeleteVpcConnectorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcConnectorArn` | string | yes | length 1..1011; pattern `^arn:aws(-[\w]+)*:[a-z0-9-\\.]{0,63}:[a-z0-9-\\.]{0,63}:[0-9]{12}:(\w\|\/\|-){1,1011}$` | The Amazon Resource Name (ARN) of the App Runner VPC connector that you want to delete.<br>The ARN must be a full VPC connector ARN. |

Response (`DeleteVpcConnectorResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VpcConnector` | [VpcConnector](shapes-1.md#vpcconnector) |  | A description of the App Runner VPC connector that this request just deleted. |

Errors: [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteVpcIngressConnection`

- Delete an App Runner VPC Ingress Connection resource that's associated with an App Runner service. The VPC Ingress Connection must be in one of the following states to be deleted:<br>- `AVAILABLE`<br>- `FAILED_CREATION`<br>- `FAILED_UPDATE`<br>- `FAILED_DELETION`
- HTTP: `POST /` with `X-Amz-Target: AppRunner.DeleteVpcIngressConnection`
- CLI: `aws apprunner delete-vpc-ingress-connection`
- boto3: `delete_vpc_ingress_connection` (client `apprunner`)
- IAM actions: `apprunner:DeleteVpcIngressConnection`

Request (`DeleteVpcIngressConnectionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcIngressConnectionArn` | string | yes | length 1..1011; pattern `^arn:aws(-[\w]+)*:[a-z0-9-\\.]{0,63}:[a-z0-9-\\.]{0,63}:[0-9]{12}:(\w\|\/\|-){1,1011}$` | The Amazon Resource Name (ARN) of the App Runner VPC Ingress Connection that you want to delete. |

Response (`DeleteVpcIngressConnectionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VpcIngressConnection` | [VpcIngressConnection](shapes-1.md#vpcingressconnection) |  | A description of the App Runner VPC Ingress Connection that this request just deleted. |

Errors: [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeAutoScalingConfiguration`

- Return a full description of an App Runner automatic scaling configuration resource.
- HTTP: `POST /` with `X-Amz-Target: AppRunner.DescribeAutoScalingConfiguration`
- CLI: `aws apprunner describe-auto-scaling-configuration`
- boto3: `describe_auto_scaling_configuration` (client `apprunner`)
- IAM actions: `apprunner:DescribeAutoScalingConfiguration`

Request (`DescribeAutoScalingConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoScalingConfigurationArn` | string | yes | length 1..1011; pattern `^arn:aws(-[\w]+)*:[a-z0-9-\\.]{0,63}:[a-z0-9-\\.]{0,63}:[0-9]{12}:(\w\|\/\|-){1,1011}$` | The Amazon Resource Name (ARN) of the App Runner auto scaling configuration that you want a description for.<br>The ARN can be a full auto scaling configuration ARN, or a partial ARN ending with either `.../name` or `.../name/revision`. If a revision isn't specified, the latest active revision is described. |

Response (`DescribeAutoScalingConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AutoScalingConfiguration` | [AutoScalingConfiguration](shapes-1.md#autoscalingconfiguration) |  | A full description of the App Runner auto scaling configuration that you specified in this request. |

Errors: [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeCustomDomains`

- Return a description of custom domain names that are associated with an App Runner service.
- HTTP: `POST /` with `X-Amz-Target: AppRunner.DescribeCustomDomains`
- CLI: `aws apprunner describe-custom-domains`
- boto3: `describe_custom_domains` (client `apprunner`)
- IAM actions: `apprunner:DescribeCustomDomains`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`DescribeCustomDomainsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceArn` | string | yes | length 1..1011; pattern `^arn:aws(-[\w]+)*:[a-z0-9-\\.]{0,63}:[a-z0-9-\\.]{0,63}:[0-9]{12}:(\w\|\/\|-){1,1011}$` | The Amazon Resource Name (ARN) of the App Runner service that you want associated custom domain names to be described for. |
| `NextToken` | string | no | length 0..51200; pattern `.*` | A token from a previous result page. It's used for a paginated request. The request retrieves the next result page. All other parameter values must be identical to the ones that are specified in the initial request.<br>If you don't specify `NextToken`, the request retrieves the first result page. |
| `MaxResults` | integer | no | range 1..5 | The maximum number of results that each response (result page) can include. It's used for a paginated request.<br>If you don't specify `MaxResults`, the request retrieves all available results in a single response. |

Response (`DescribeCustomDomainsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DNSTarget` | string | length 0..51200; pattern `.*` | The App Runner subdomain of the App Runner service. The associated custom domain names are mapped to this target name. |
| `ServiceArn` | string | length 1..1011; pattern `^arn:aws(-[\w]+)*:[a-z0-9-\\.]{0,63}:[a-z0-9-\\.]{0,63}:[0-9]{12}:(\w\|\/\|-){1,1011}$` | The Amazon Resource Name (ARN) of the App Runner service whose associated custom domain names you want to describe. |
| `CustomDomains` | list<[CustomDomain](shapes-1.md#customdomain)> |  | A list of descriptions of custom domain names that are associated with the service. In a paginated request, the request returns up to `MaxResults` records per call. |
| `VpcDNSTargets` | list<[VpcDNSTarget](shapes-1.md#vpcdnstarget)> |  | DNS Target records for the custom domains of this Amazon VPC. |
| `NextToken` | string | length 0..51200; pattern `.*` | The token that you can pass in a subsequent request to get the next result page. It's returned in a paginated request. |

Errors: [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeObservabilityConfiguration`

- Return a full description of an App Runner observability configuration resource.
- HTTP: `POST /` with `X-Amz-Target: AppRunner.DescribeObservabilityConfiguration`
- CLI: `aws apprunner describe-observability-configuration`
- boto3: `describe_observability_configuration` (client `apprunner`)
- IAM actions: `apprunner:DescribeObservabilityConfiguration`

Request (`DescribeObservabilityConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ObservabilityConfigurationArn` | string | yes | length 1..1011; pattern `^arn:aws(-[\w]+)*:[a-z0-9-\\.]{0,63}:[a-z0-9-\\.]{0,63}:[0-9]{12}:(\w\|\/\|-){1,1011}$` | The Amazon Resource Name (ARN) of the App Runner observability configuration that you want a description for.<br>The ARN can be a full observability configuration ARN, or a partial ARN ending with either `.../name` or `.../name/revision`. If a revision isn't specified, the latest active revision is described. |

Response (`DescribeObservabilityConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ObservabilityConfiguration` | [ObservabilityConfiguration](shapes-1.md#observabilityconfiguration) |  | A full description of the App Runner observability configuration that you specified in this request. |

Errors: [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeService`

- Return a full description of an App Runner service.
- HTTP: `POST /` with `X-Amz-Target: AppRunner.DescribeService`
- CLI: `aws apprunner describe-service`
- boto3: `describe_service` (client `apprunner`)
- IAM actions: `apprunner:DescribeService`

Request (`DescribeServiceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceArn` | string | yes | length 1..1011; pattern `^arn:aws(-[\w]+)*:[a-z0-9-\\.]{0,63}:[a-z0-9-\\.]{0,63}:[0-9]{12}:(\w\|\/\|-){1,1011}$` | The Amazon Resource Name (ARN) of the App Runner service that you want a description for. |

Response (`DescribeServiceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Service` | [Service](shapes-1.md#service) |  | A full description of the App Runner service that you specified in this request. |

Errors: [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeVpcConnector`

- Return a description of an App Runner VPC connector resource.
- HTTP: `POST /` with `X-Amz-Target: AppRunner.DescribeVpcConnector`
- CLI: `aws apprunner describe-vpc-connector`
- boto3: `describe_vpc_connector` (client `apprunner`)
- IAM actions: `apprunner:DescribeVpcConnector`

Request (`DescribeVpcConnectorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcConnectorArn` | string | yes | length 1..1011; pattern `^arn:aws(-[\w]+)*:[a-z0-9-\\.]{0,63}:[a-z0-9-\\.]{0,63}:[0-9]{12}:(\w\|\/\|-){1,1011}$` | The Amazon Resource Name (ARN) of the App Runner VPC connector that you want a description for.<br>The ARN must be a full VPC connector ARN. |

Response (`DescribeVpcConnectorResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VpcConnector` | [VpcConnector](shapes-1.md#vpcconnector) |  | A description of the App Runner VPC connector that you specified in this request. |

Errors: [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeVpcIngressConnection`

- Return a full description of an App Runner VPC Ingress Connection resource.
- HTTP: `POST /` with `X-Amz-Target: AppRunner.DescribeVpcIngressConnection`
- CLI: `aws apprunner describe-vpc-ingress-connection`
- boto3: `describe_vpc_ingress_connection` (client `apprunner`)
- IAM actions: `apprunner:DescribeVpcIngressConnection`

Request (`DescribeVpcIngressConnectionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcIngressConnectionArn` | string | yes | length 1..1011; pattern `^arn:aws(-[\w]+)*:[a-z0-9-\\.]{0,63}:[a-z0-9-\\.]{0,63}:[0-9]{12}:(\w\|\/\|-){1,1011}$` | The Amazon Resource Name (ARN) of the App Runner VPC Ingress Connection that you want a description for. |

Response (`DescribeVpcIngressConnectionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VpcIngressConnection` | [VpcIngressConnection](shapes-1.md#vpcingressconnection) |  | A description of the App Runner VPC Ingress Connection that you specified in this request. |

Errors: [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DisassociateCustomDomain`

- Disassociate a custom domain name from an App Runner service.<br>Certificates tracking domain validity are associated with a custom domain and are stored in [AWS Certificate Manager (ACM)](https://docs.aws.amazon.com/acm/latest/userguide). These certificates aren't deleted as part of this action. App Runner delays certificate deletion for 30 days after a domain is disassociated from your service.
- HTTP: `POST /` with `X-Amz-Target: AppRunner.DisassociateCustomDomain`
- CLI: `aws apprunner disassociate-custom-domain`
- boto3: `disassociate_custom_domain` (client `apprunner`)
- IAM actions: `apprunner:DisassociateCustomDomain`

Request (`DisassociateCustomDomainRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceArn` | string | yes | length 1..1011; pattern `^arn:aws(-[\w]+)*:[a-z0-9-\\.]{0,63}:[a-z0-9-\\.]{0,63}:[0-9]{12}:(\w\|\/\|-){1,1011}$` | The Amazon Resource Name (ARN) of the App Runner service that you want to disassociate a custom domain name from. |
| `DomainName` | string | yes | length 1..255; pattern `^[A-Za-z0-9*.-]{1,255}$` | The domain name that you want to disassociate from the App Runner service. |

Response (`DisassociateCustomDomainResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DNSTarget` | string | length 0..51200; pattern `.*` | The App Runner subdomain of the App Runner service. The disassociated custom domain name was mapped to this target name. |
| `ServiceArn` | string | length 1..1011; pattern `^arn:aws(-[\w]+)*:[a-z0-9-\\.]{0,63}:[a-z0-9-\\.]{0,63}:[0-9]{12}:(\w\|\/\|-){1,1011}$` | The Amazon Resource Name (ARN) of the App Runner service that a custom domain name is disassociated from. |
| `CustomDomain` | [CustomDomain](shapes-1.md#customdomain) |  | A description of the domain name that's being disassociated. |
| `VpcDNSTargets` | list<[VpcDNSTarget](shapes-1.md#vpcdnstarget)> |  | DNS Target records for the custom domains of this Amazon VPC. |

Errors: [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListAutoScalingConfigurations`

- Returns a list of active App Runner automatic scaling configurations in your Amazon Web Services account. You can query the revisions for a specific configuration name or the revisions for all active configurations in your account. You can optionally query only the latest revision of each requested name.<br>To retrieve a full description of a particular configuration revision, call and provide one of the ARNs returned by `ListAutoScalingConfigurations`.
- HTTP: `POST /` with `X-Amz-Target: AppRunner.ListAutoScalingConfigurations`
- CLI: `aws apprunner list-auto-scaling-configurations`
- boto3: `list_auto_scaling_configurations` (client `apprunner`)
- IAM actions: `apprunner:ListAutoScalingConfigurations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListAutoScalingConfigurationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoScalingConfigurationName` | string | no | length 4..32; pattern `^[A-Za-z0-9][A-Za-z0-9\-_]{3,31}$` | The name of the App Runner auto scaling configuration that you want to list. If specified, App Runner lists revisions that share this name. If not specified, App Runner returns revisions of all active configurations. |
| `LatestOnly` | boolean | no | model default `false` | Set to `true` to list only the latest revision for each requested configuration name.<br>Set to `false` to list all revisions for each requested configuration name.<br>Default: `true` |
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to include in each response (result page). It's used for a paginated request.<br>If you don't specify `MaxResults`, the request retrieves all available results in a single response. |
| `NextToken` | string | no | length 1..1024; pattern `.*` | A token from a previous result page. It's used for a paginated request. The request retrieves the next result page. All other parameter values must be identical to the ones that are specified in the initial request.<br>If you don't specify `NextToken`, the request retrieves the first result page. |

Response (`ListAutoScalingConfigurationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AutoScalingConfigurationSummaryList` | list<[AutoScalingConfigurationSummary](shapes-1.md#autoscalingconfigurationsummary)> |  | A list of summary information records for auto scaling configurations. In a paginated request, the request returns up to `MaxResults` records for each call. |
| `NextToken` | string | length 1..1024; pattern `.*` | The token that you can pass in a subsequent request to get the next result page. It's returned in a paginated request. |

Errors: [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `ListConnections`

- Returns a list of App Runner connections that are associated with your Amazon Web Services account.
- HTTP: `POST /` with `X-Amz-Target: AppRunner.ListConnections`
- CLI: `aws apprunner list-connections`
- boto3: `list_connections` (client `apprunner`)
- IAM actions: `apprunner:ListConnections`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListConnectionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConnectionName` | string | no | length 4..32; pattern `^[A-Za-z0-9][A-Za-z0-9\-_]{3,31}$` | If specified, only this connection is returned. If not specified, the result isn't filtered by name. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to include in each response (result page). Used for a paginated request.<br>If you don't specify `MaxResults`, the request retrieves all available results in a single response. |
| `NextToken` | string | no | length 1..1024; pattern `.*` | A token from a previous result page. Used for a paginated request. The request retrieves the next result page. All other parameter values must be identical to the ones specified in the initial request.<br>If you don't specify `NextToken`, the request retrieves the first result page. |

Response (`ListConnectionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ConnectionSummaryList` | list<[ConnectionSummary](shapes-1.md#connectionsummary)> |  | A list of summary information records for connections. In a paginated request, the request returns up to `MaxResults` records for each call. |
| `NextToken` | string | length 1..1024; pattern `.*` | The token that you can pass in a subsequent request to get the next result page. Returned in a paginated request. |

Errors: [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `ListObservabilityConfigurations`

- Returns a list of active App Runner observability configurations in your Amazon Web Services account. You can query the revisions for a specific configuration name or the revisions for all active configurations in your account. You can optionally query only the latest revision of each requested name.<br>To retrieve a full description of a particular configuration revision, call and provide one of the ARNs returned by `ListObservabilityConfigurations`.
- HTTP: `POST /` with `X-Amz-Target: AppRunner.ListObservabilityConfigurations`
- CLI: `aws apprunner list-observability-configurations`
- boto3: `list_observability_configurations` (client `apprunner`)
- IAM actions: `apprunner:ListObservabilityConfigurations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListObservabilityConfigurationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ObservabilityConfigurationName` | string | no | length 4..32; pattern `^[A-Za-z0-9][A-Za-z0-9\-_]{3,31}$` | The name of the App Runner observability configuration that you want to list. If specified, App Runner lists revisions that share this name. If not specified, App Runner returns revisions of all active configurations. |
| `LatestOnly` | boolean | no | model default `false` | Set to `true` to list only the latest revision for each requested configuration name.<br>Set to `false` to list all revisions for each requested configuration name.<br>Default: `true` |
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to include in each response (result page). It's used for a paginated request.<br>If you don't specify `MaxResults`, the request retrieves all available results in a single response. |
| `NextToken` | string | no | length 1..1024; pattern `.*` | A token from a previous result page. It's used for a paginated request. The request retrieves the next result page. All other parameter values must be identical to the ones that are specified in the initial request.<br>If you don't specify `NextToken`, the request retrieves the first result page. |

Response (`ListObservabilityConfigurationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ObservabilityConfigurationSummaryList` | list<[ObservabilityConfigurationSummary](shapes-1.md#observabilityconfigurationsummary)> |  | A list of summary information records for observability configurations. In a paginated request, the request returns up to `MaxResults` records for each call. |
| `NextToken` | string | length 1..1024; pattern `.*` | The token that you can pass in a subsequent request to get the next result page. It's returned in a paginated request. |

Errors: [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `ListOperations`

- Return a list of operations that occurred on an App Runner service.<br>The resulting list of OperationSummary objects is sorted in reverse chronological order. The first object on the list represents the last started operation.
- HTTP: `POST /` with `X-Amz-Target: AppRunner.ListOperations`
- CLI: `aws apprunner list-operations`
- boto3: `list_operations` (client `apprunner`)
- IAM actions: `apprunner:ListOperations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListOperationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceArn` | string | yes | length 1..1011; pattern `^arn:aws(-[\w]+)*:[a-z0-9-\\.]{0,63}:[a-z0-9-\\.]{0,63}:[0-9]{12}:(\w\|\/\|-){1,1011}$` | The Amazon Resource Name (ARN) of the App Runner service that you want a list of operations for. |
| `NextToken` | string | no | length 0..51200; pattern `.*` | A token from a previous result page. It's used for a paginated request. The request retrieves the next result page. All other parameter values must be identical to the ones specified in the initial request.<br>If you don't specify `NextToken`, the request retrieves the first result page. |
| `MaxResults` | integer | no | range 1..20 | The maximum number of results to include in each response (result page). It's used for a paginated request.<br>If you don't specify `MaxResults`, the request retrieves all available results in a single response. |

Response (`ListOperationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OperationSummaryList` | list<[OperationSummary](shapes-1.md#operationsummary)> |  | A list of operation summary information records. In a paginated request, the request returns up to `MaxResults` records for each call. |
| `NextToken` | string | length 0..51200; pattern `.*` | The token that you can pass in a subsequent request to get the next result page. It's returned in a paginated request. |

Errors: [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListServices`

- Returns a list of running App Runner services in your Amazon Web Services account.
- HTTP: `POST /` with `X-Amz-Target: AppRunner.ListServices`
- CLI: `aws apprunner list-services`
- boto3: `list_services` (client `apprunner`)
- IAM actions: `apprunner:ListServices`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListServicesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 0..51200; pattern `.*` | A token from a previous result page. Used for a paginated request. The request retrieves the next result page. All other parameter values must be identical to the ones specified in the initial request.<br>If you don't specify `NextToken`, the request retrieves the first result page. |
| `MaxResults` | integer | no | range 1..20 | The maximum number of results to include in each response (result page). It's used for a paginated request.<br>If you don't specify `MaxResults`, the request retrieves all available results in a single response. |

Response (`ListServicesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ServiceSummaryList` | list<[ServiceSummary](shapes-1.md#servicesummary)> |  | A list of service summary information records. In a paginated request, the request returns up to `MaxResults` records for each call. |
| `NextToken` | string | length 0..51200; pattern `.*` | The token that you can pass in a subsequent request to get the next result page. It's returned in a paginated request. |

Errors: [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `ListServicesForAutoScalingConfiguration`

- Returns a list of the associated App Runner services using an auto scaling configuration.
- HTTP: `POST /` with `X-Amz-Target: AppRunner.ListServicesForAutoScalingConfiguration`
- CLI: `aws apprunner list-services-for-auto-scaling-configuration`
- boto3: `list_services_for_auto_scaling_configuration` (client `apprunner`)
- IAM actions: `apprunner:ListServicesForAutoScalingConfiguration`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListServicesForAutoScalingConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoScalingConfigurationArn` | string | yes | length 1..1011; pattern `^arn:aws(-[\w]+)*:[a-z0-9-\\.]{0,63}:[a-z0-9-\\.]{0,63}:[0-9]{12}:(\w\|\/\|-){1,1011}$` | The Amazon Resource Name (ARN) of the App Runner auto scaling configuration that you want to list the services for.<br>The ARN can be a full auto scaling configuration ARN, or a partial ARN ending with either `.../name` or `.../name/revision`. If a revision isn't specified, the latest active revision is used. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to include in each response (result page). It's used for a paginated request.<br>If you don't specify `MaxResults`, the request retrieves all available results in a single response. |
| `NextToken` | string | no | length 1..1024; pattern `.*` | A token from a previous result page. It's used for a paginated request. The request retrieves the next result page. All other parameter values must be identical to the ones specified in the initial request.<br>If you don't specify `NextToken`, the request retrieves the first result page. |

Response (`ListServicesForAutoScalingConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ServiceArnList` | list<string> |  | A list of service ARN records. In a paginated request, the request returns up to `MaxResults` records for each call. |
| `NextToken` | string | length 1..1024; pattern `.*` | The token that you can pass in a subsequent request to get the next result page. It's returned in a paginated request. |

Errors: [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListTagsForResource`

- List tags that are associated with for an App Runner resource. The response contains a list of tag key-value pairs.
- HTTP: `POST /` with `X-Amz-Target: AppRunner.ListTagsForResource`
- CLI: `aws apprunner list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `apprunner`)
- IAM actions: `apprunner:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..1011; pattern `^arn:aws(-[\w]+)*:[a-z0-9-\\.]{0,63}:[a-z0-9-\\.]{0,63}:[0-9]{12}:(\w\|\/\|-){1,1011}$` | The Amazon Resource Name (ARN) of the resource that a tag list is requested for.<br>It must be the ARN of an App Runner resource. |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | list<[Tag](shapes-1.md#tag)> |  | A list of the tag key-value pairs that are associated with the resource. |

Errors: [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListVpcConnectors`

- Returns a list of App Runner VPC connectors in your Amazon Web Services account.
- HTTP: `POST /` with `X-Amz-Target: AppRunner.ListVpcConnectors`
- CLI: `aws apprunner list-vpc-connectors`
- boto3: `list_vpc_connectors` (client `apprunner`)
- IAM actions: `apprunner:ListVpcConnectors`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListVpcConnectorsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to include in each response (result page). It's used for a paginated request.<br>If you don't specify `MaxResults`, the request retrieves all available results in a single response. |
| `NextToken` | string | no | length 1..1024; pattern `.*` | A token from a previous result page. It's used for a paginated request. The request retrieves the next result page. All other parameter values must be identical to the ones that are specified in the initial request.<br>If you don't specify `NextToken`, the request retrieves the first result page. |

Response (`ListVpcConnectorsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VpcConnectors` | list<[VpcConnector](shapes-1.md#vpcconnector)> |  | A list of information records for VPC connectors. In a paginated request, the request returns up to `MaxResults` records for each call. |
| `NextToken` | string | length 1..1024; pattern `.*` | The token that you can pass in a subsequent request to get the next result page. It's returned in a paginated request. |

Errors: [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `ListVpcIngressConnections`

- Return a list of App Runner VPC Ingress Connections in your Amazon Web Services account.
- HTTP: `POST /` with `X-Amz-Target: AppRunner.ListVpcIngressConnections`
- CLI: `aws apprunner list-vpc-ingress-connections`
- boto3: `list_vpc_ingress_connections` (client `apprunner`)
- IAM actions: `apprunner:ListVpcIngressConnections`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListVpcIngressConnectionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filter` | [ListVpcIngressConnectionsFilter](shapes-1.md#listvpcingressconnectionsfilter) | no |  | The VPC Ingress Connections to be listed based on either the Service Arn or Vpc Endpoint Id, or both. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to include in each response (result page). It's used for a paginated request.<br>If you don't specify `MaxResults`, the request retrieves all available results in a single response. |
| `NextToken` | string | no | length 1..1024; pattern `.*` | A token from a previous result page. It's used for a paginated request. The request retrieves the next result page. All other parameter values must be identical to the ones that are specified in the initial request.<br>If you don't specify `NextToken`, the request retrieves the first result page. |

Response (`ListVpcIngressConnectionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VpcIngressConnectionSummaryList` | list<[VpcIngressConnectionSummary](shapes-1.md#vpcingressconnectionsummary)> |  | A list of summary information records for VPC Ingress Connections. In a paginated request, the request returns up to `MaxResults` records for each call. |
| `NextToken` | string | length 1..1024; pattern `.*` | The token that you can pass in a subsequent request to get the next result page. It's returned in a paginated request. |

Errors: [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `PauseService`

- Pause an active App Runner service. App Runner reduces compute capacity for the service to zero and loses state (for example, ephemeral storage is removed).<br>This is an asynchronous operation. On a successful call, you can use the returned `OperationId` and the ListOperations call to track the operation's progress.
- HTTP: `POST /` with `X-Amz-Target: AppRunner.PauseService`
- CLI: `aws apprunner pause-service`
- boto3: `pause_service` (client `apprunner`)
- IAM actions: `apprunner:PauseService`

Request (`PauseServiceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceArn` | string | yes | length 1..1011; pattern `^arn:aws(-[\w]+)*:[a-z0-9-\\.]{0,63}:[a-z0-9-\\.]{0,63}:[0-9]{12}:(\w\|\/\|-){1,1011}$` | The Amazon Resource Name (ARN) of the App Runner service that you want to pause. |

Response (`PauseServiceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Service` | [Service](shapes-1.md#service) |  | A description of the App Runner service that this request just paused. |
| `OperationId` | string | length 36..36; pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[1-5][0-9a-fA-F]{3}-[89abAB][0-9a-fA-F]{3}-[0-9a-fA-F]{12}$` | The unique ID of the asynchronous operation that this request started. You can use it combined with the ListOperations call to track the operation's progress. |

Errors: [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ResumeService`

- Resume an active App Runner service. App Runner provisions compute capacity for the service.<br>This is an asynchronous operation. On a successful call, you can use the returned `OperationId` and the ListOperations call to track the operation's progress.
- HTTP: `POST /` with `X-Amz-Target: AppRunner.ResumeService`
- CLI: `aws apprunner resume-service`
- boto3: `resume_service` (client `apprunner`)
- IAM actions: `apprunner:ResumeService`

Request (`ResumeServiceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceArn` | string | yes | length 1..1011; pattern `^arn:aws(-[\w]+)*:[a-z0-9-\\.]{0,63}:[a-z0-9-\\.]{0,63}:[0-9]{12}:(\w\|\/\|-){1,1011}$` | The Amazon Resource Name (ARN) of the App Runner service that you want to resume. |

Response (`ResumeServiceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Service` | [Service](shapes-1.md#service) |  | A description of the App Runner service that this request just resumed. |
| `OperationId` | string | length 36..36; pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[1-5][0-9a-fA-F]{3}-[89abAB][0-9a-fA-F]{3}-[0-9a-fA-F]{12}$` | The unique ID of the asynchronous operation that this request started. You can use it combined with the ListOperations call to track the operation's progress. |

Errors: [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `StartDeployment`

- Initiate a manual deployment of the latest commit in a source code repository or the latest image in a source image repository to an App Runner service.<br>For a source code repository, App Runner retrieves the commit and builds a Docker image. For a source image repository, App Runner retrieves the latest Docker image. In both cases, App Runner then deploys the new image to your service and starts a new container instance.<br>This is an asynchronous operation. On a successful call, you can use the returned `OperationId` and the ListOperations call to track the operation's progress.
- HTTP: `POST /` with `X-Amz-Target: AppRunner.StartDeployment`
- CLI: `aws apprunner start-deployment`
- boto3: `start_deployment` (client `apprunner`)
- IAM actions: `apprunner:StartDeployment`

Request (`StartDeploymentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceArn` | string | yes | length 1..1011; pattern `^arn:aws(-[\w]+)*:[a-z0-9-\\.]{0,63}:[a-z0-9-\\.]{0,63}:[0-9]{12}:(\w\|\/\|-){1,1011}$` | The Amazon Resource Name (ARN) of the App Runner service that you want to manually deploy to. |

Response (`StartDeploymentResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OperationId` | string | length 36..36; pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[1-5][0-9a-fA-F]{3}-[89abAB][0-9a-fA-F]{3}-[0-9a-fA-F]{12}$` | The unique ID of the asynchronous operation that this request started. You can use it combined with the ListOperations call to track the operation's progress. |

Errors: [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `TagResource`

- Add tags to, or update the tag values of, an App Runner resource. A tag is a key-value pair.
- HTTP: `POST /` with `X-Amz-Target: AppRunner.TagResource`
- CLI: `aws apprunner tag-resource`
- boto3: `tag_resource` (client `apprunner`)
- IAM actions: `apprunner:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..1011; pattern `^arn:aws(-[\w]+)*:[a-z0-9-\\.]{0,63}:[a-z0-9-\\.]{0,63}:[0-9]{12}:(\w\|\/\|-){1,1011}$` | The Amazon Resource Name (ARN) of the resource that you want to update tags for.<br>It must be the ARN of an App Runner resource. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | yes |  | A list of tag key-value pairs to add or update. If a key is new to the resource, the tag is added with the provided value. If a key is already associated with the resource, the value of the tag is updated. |

Response (`TagResourceResponse`):

(no members)

Errors: [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UntagResource`

- Remove tags from an App Runner resource.
- HTTP: `POST /` with `X-Amz-Target: AppRunner.UntagResource`
- CLI: `aws apprunner untag-resource`
- boto3: `untag_resource` (client `apprunner`)
- IAM actions: `apprunner:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..1011; pattern `^arn:aws(-[\w]+)*:[a-z0-9-\\.]{0,63}:[a-z0-9-\\.]{0,63}:[0-9]{12}:(\w\|\/\|-){1,1011}$` | The Amazon Resource Name (ARN) of the resource that you want to remove tags from.<br>It must be the ARN of an App Runner resource. |
| `TagKeys` | list<string> | yes |  | A list of tag keys that you want to remove. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UpdateDefaultAutoScalingConfiguration`

- Update an auto scaling configuration to be the default. The existing default auto scaling configuration will be set to non-default automatically.
- HTTP: `POST /` with `X-Amz-Target: AppRunner.UpdateDefaultAutoScalingConfiguration`
- CLI: `aws apprunner update-default-auto-scaling-configuration`
- boto3: `update_default_auto_scaling_configuration` (client `apprunner`)
- IAM actions: `apprunner:UpdateDefaultAutoScalingConfiguration`

Request (`UpdateDefaultAutoScalingConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoScalingConfigurationArn` | string | yes | length 1..1011; pattern `^arn:aws(-[\w]+)*:[a-z0-9-\\.]{0,63}:[a-z0-9-\\.]{0,63}:[0-9]{12}:(\w\|\/\|-){1,1011}$` | The Amazon Resource Name (ARN) of the App Runner auto scaling configuration that you want to set as the default.<br>The ARN can be a full auto scaling configuration ARN, or a partial ARN ending with either `.../name` or `.../name/revision`. If a revision isn't specified, the latest active revision is set as the default. |

Response (`UpdateDefaultAutoScalingConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AutoScalingConfiguration` | [AutoScalingConfiguration](shapes-1.md#autoscalingconfiguration) |  | A description of the App Runner auto scaling configuration that was set as default. |

Errors: [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UpdateService`

- Update an App Runner service. You can update the source configuration and instance configuration of the service. You can also update the ARN of the auto scaling configuration resource that's associated with the service. However, you can't change the name or the encryption configuration of the service. These can be set only when you create the service.<br>To update the tags applied to your service, use the separate actions TagResource and UntagResource.<br>This is an asynchronous operation. On a successful call, you can use the returned `OperationId` and the ListOperations call to track the operation's progress.
- HTTP: `POST /` with `X-Amz-Target: AppRunner.UpdateService`
- CLI: `aws apprunner update-service`
- boto3: `update_service` (client `apprunner`)
- IAM actions: `apprunner:UpdateService`, `iam:PassRole`

Request (`UpdateServiceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceArn` | string | yes | length 1..1011; pattern `^arn:aws(-[\w]+)*:[a-z0-9-\\.]{0,63}:[a-z0-9-\\.]{0,63}:[0-9]{12}:(\w\|\/\|-){1,1011}$` | The Amazon Resource Name (ARN) of the App Runner service that you want to update. |
| `SourceConfiguration` | [SourceConfiguration](shapes-1.md#sourceconfiguration) | no |  | The source configuration to apply to the App Runner service.<br>You can change the configuration of the code or image repository that the service uses. However, you can't switch from code to image or the other way around. This means that you must provide the same structure member of `SourceConfiguration` that you originally included when you created the service. Specifically, you can include either `CodeRepository` or `ImageRepository`. To update the source configuration, set the values to members of the structure that you include. |
| `InstanceConfiguration` | [InstanceConfiguration](shapes-1.md#instanceconfiguration) | no |  | The runtime configuration to apply to instances (scaling units) of your service. |
| `AutoScalingConfigurationArn` | string | no | length 1..1011; pattern `^arn:aws(-[\w]+)*:[a-z0-9-\\.]{0,63}:[a-z0-9-\\.]{0,63}:[0-9]{12}:(\w\|\/\|-){1,1011}$` | The Amazon Resource Name (ARN) of an App Runner automatic scaling configuration resource that you want to associate with the App Runner service. |
| `HealthCheckConfiguration` | [HealthCheckConfiguration](shapes-1.md#healthcheckconfiguration) | no |  | The settings for the health check that App Runner performs to monitor the health of the App Runner service. |
| `NetworkConfiguration` | [NetworkConfiguration](shapes-1.md#networkconfiguration) | no |  | Configuration settings related to network traffic of the web application that the App Runner service runs. |
| `ObservabilityConfiguration` | [ServiceObservabilityConfiguration](shapes-1.md#serviceobservabilityconfiguration) | no |  | The observability configuration of your service. |

Response (`UpdateServiceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Service` | [Service](shapes-1.md#service) |  | A description of the App Runner service updated by this request. All configuration values in the returned `Service` structure reflect configuration changes that are being applied by this request. |
| `OperationId` | string | length 36..36; pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[1-5][0-9a-fA-F]{3}-[89abAB][0-9a-fA-F]{3}-[0-9a-fA-F]{12}$` | The unique ID of the asynchronous operation that this request started. You can use it combined with the ListOperations call to track the operation's progress. |

Errors: [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UpdateVpcIngressConnection`

- Update an existing App Runner VPC Ingress Connection resource. The VPC Ingress Connection must be in one of the following states to be updated:<br>- AVAILABLE<br>- FAILED_CREATION<br>- FAILED_UPDATE
- HTTP: `POST /` with `X-Amz-Target: AppRunner.UpdateVpcIngressConnection`
- CLI: `aws apprunner update-vpc-ingress-connection`
- boto3: `update_vpc_ingress_connection` (client `apprunner`)
- IAM actions: `apprunner:UpdateVpcIngressConnection`

Request (`UpdateVpcIngressConnectionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcIngressConnectionArn` | string | yes | length 1..1011; pattern `^arn:aws(-[\w]+)*:[a-z0-9-\\.]{0,63}:[a-z0-9-\\.]{0,63}:[0-9]{12}:(\w\|\/\|-){1,1011}$` | The Amazon Resource Name (Arn) for the App Runner VPC Ingress Connection resource that you want to update. |
| `IngressVpcConfiguration` | [IngressVpcConfiguration](shapes-1.md#ingressvpcconfiguration) | yes |  | Specifications for the customer’s Amazon VPC and the related Amazon Web Services PrivateLink VPC endpoint that are used to update the VPC Ingress Connection resource. |

Response (`UpdateVpcIngressConnectionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VpcIngressConnection` | [VpcIngressConnection](shapes-1.md#vpcingressconnection) |  | A description of the App Runner VPC Ingress Connection resource that's updated by this request. |

Errors: [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/apprunner/service/2020-05-15/apprunner-2020-05-15.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_apprunner.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/apprunner/2020-05-15/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/apprunner/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
