---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/apprunner/service/2020-05-15/apprunner-2020-05-15.json
---

# AWS App Runner data types (apprunner)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `apprunner`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/apprunner/service/2020-05-15/apprunner-2020-05-15.json#L5031-L5041 (shape `SourceCodeVersionType`, lines 5031-5041 of the model file, verbatim):

```json
    "com.amazonaws.apprunner#SourceCodeVersionType": {
      "type": "enum",
      "members": {
        "BRANCH": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "BRANCH"
          }
        }
      }
    },
```

## Options / Props

### AuthenticationConfiguration

- Kind: structure
- Describes resources needed to authenticate access to some source repositories. The specific resource depends on the repository provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConnectionArn` | string | no | length 1..1011; pattern `^arn:aws(-[\w]+)*:[a-z0-9-\\.]{0,63}:[a-z0-9-\\.]{0,63}:[0-9]{12}:(\w\|\/\|-){1,1011}$` | The Amazon Resource Name (ARN) of the App Runner connection that enables the App Runner service to connect to a source repository. It's required for GitHub code repositories. |
| `AccessRoleArn` | string | no | length 29..1024; pattern `^arn:(aws\|aws-us-gov\|aws-cn\|aws-iso\|aws-iso-b):iam::[0-9]{12}:(role\|role\/service-role)\/[\w+=,.@\-/]{1,1000}$` | The Amazon Resource Name (ARN) of the IAM role that grants the App Runner service access to a source repository. It's required for ECR image repositories (but not for ECR Public repositories). |

### AutoScalingConfiguration

- Kind: structure
- Describes an App Runner automatic scaling configuration resource.<br>A higher `MinSize` increases the spread of your App Runner service over more Availability Zones in the Amazon Web Services Region. The tradeoff is a higher minimal cost.<br>A lower `MaxSize` controls your cost. The tradeoff is lower responsiveness during peak demand.<br>Multiple revisions of a configuration might have the same `AutoScalingConfigurationName` and different `AutoScalingConfigurationRevision` values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoScalingConfigurationArn` | string | no | length 1..1011; pattern `^arn:aws(-[\w]+)*:[a-z0-9-\\.]{0,63}:[a-z0-9-\\.]{0,63}:[0-9]{12}:(\w\|\/\|-){1,1011}$` | The Amazon Resource Name (ARN) of this auto scaling configuration. |
| `AutoScalingConfigurationName` | string | no | length 4..32; pattern `^[A-Za-z0-9][A-Za-z0-9\-_]{3,31}$` | The customer-provided auto scaling configuration name. It can be used in multiple revisions of a configuration. |
| `AutoScalingConfigurationRevision` | integer | no |  | The revision of this auto scaling configuration. It's unique among all the active configurations (`"Status": "ACTIVE"`) that share the same `AutoScalingConfigurationName`. |
| `Latest` | boolean | no |  | It's set to `true` for the configuration with the highest `Revision` among all configurations that share the same `AutoScalingConfigurationName`. It's set to `false` otherwise. |
| `Status` | [AutoScalingConfigurationStatus](shapes-1.md#autoscalingconfigurationstatus) | no |  | The current state of the auto scaling configuration. If the status of a configuration revision is `INACTIVE`, it was deleted and can't be used. Inactive configuration revisions are permanently removed some time after they are deleted. |
| `MaxConcurrency` | integer | no |  | The maximum number of concurrent requests that an instance processes. If the number of concurrent requests exceeds this limit, App Runner scales the service up. |
| `MinSize` | integer | no |  | The minimum number of instances that App Runner provisions for a service. The service always has at least `MinSize` provisioned instances. Some of them actively serve traffic. The rest of them (provisioned and inactive instances) are a cost-effective compute capacity reserve and are ready to be quickly activated. You pay for memory usage of all the provisioned instances. You pay for CPU usage of only the active subset.<br>App Runner temporarily doubles the number of provisioned instances during deployments, to maintain the same capacity for both old and new code. |
| `MaxSize` | integer | no |  | The maximum number of instances that a service scales up to. At most `MaxSize` instances actively serve traffic for your service. |
| `CreatedAt` | timestamp | no |  | The time when the auto scaling configuration was created. It's in Unix time stamp format. |
| `DeletedAt` | timestamp | no |  | The time when the auto scaling configuration was deleted. It's in Unix time stamp format. |
| `HasAssociatedService` | boolean | no |  | Indicates if this auto scaling configuration has an App Runner service associated with it. A value of `true` indicates one or more services are associated. A value of `false` indicates no services are associated. |
| `IsDefault` | boolean | no |  | Indicates if this auto scaling configuration should be used as the default for a new App Runner service that does not have an auto scaling configuration ARN specified during creation. Each account can have only one default `AutoScalingConfiguration` per region. The default `AutoScalingConfiguration` can be any revision under the same `AutoScalingConfigurationName`. |

### AutoScalingConfigurationStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `INACTIVE` |  |

### AutoScalingConfigurationSummary

- Kind: structure
- Provides summary information about an App Runner automatic scaling configuration resource.<br>This type contains limited information about an auto scaling configuration. It includes only identification information, without configuration details. It's returned by the ListAutoScalingConfigurations action. Complete configuration information is returned by the CreateAutoScalingConfiguration, DescribeAutoScalingConfiguration, and DeleteAutoScalingConfiguration actions using the AutoScalingConfiguration type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoScalingConfigurationArn` | string | no | length 1..1011; pattern `^arn:aws(-[\w]+)*:[a-z0-9-\\.]{0,63}:[a-z0-9-\\.]{0,63}:[0-9]{12}:(\w\|\/\|-){1,1011}$` | The Amazon Resource Name (ARN) of this auto scaling configuration. |
| `AutoScalingConfigurationName` | string | no | length 4..32; pattern `^[A-Za-z0-9][A-Za-z0-9\-_]{3,31}$` | The customer-provided auto scaling configuration name. It can be used in multiple revisions of a configuration. |
| `AutoScalingConfigurationRevision` | integer | no | model default `0` | The revision of this auto scaling configuration. It's unique among all the active configurations (`"Status": "ACTIVE"`) with the same `AutoScalingConfigurationName`. |
| `Status` | [AutoScalingConfigurationStatus](shapes-1.md#autoscalingconfigurationstatus) | no |  | The current state of the auto scaling configuration. If the status of a configuration revision is `INACTIVE`, it was deleted and can't be used. Inactive configuration revisions are permanently removed some time after they are deleted. |
| `CreatedAt` | timestamp | no |  | The time when the auto scaling configuration was created. It's in Unix time stamp format. |
| `HasAssociatedService` | boolean | no |  | Indicates if this auto scaling configuration has an App Runner service associated with it. A value of `true` indicates one or more services are associated. A value of `false` indicates no services are associated. |
| `IsDefault` | boolean | no |  | Indicates if this auto scaling configuration should be used as the default for a new App Runner service that does not have an auto scaling configuration ARN specified during creation. Each account can have only one default `AutoScalingConfiguration` per region. The default `AutoScalingConfiguration` can be any revision under the same `AutoScalingConfigurationName`. |

### CertificateValidationRecord

- Kind: structure
- Describes a certificate CNAME record to add to your DNS. For more information, see [AssociateCustomDomain](https://docs.aws.amazon.com/apprunner/latest/api/API_AssociateCustomDomain.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 0..51200; pattern `.*` | The certificate CNAME record name. |
| `Type` | string | no | length 0..51200; pattern `.*` | The record type, always `CNAME`. |
| `Value` | string | no | length 0..51200; pattern `.*` | The certificate CNAME record value. |
| `Status` | [CertificateValidationRecordStatus](shapes-1.md#certificatevalidationrecordstatus) | no |  | The current state of the certificate CNAME record validation. It should change to `SUCCESS` after App Runner completes validation with your DNS. |

### CertificateValidationRecordStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING_VALIDATION` |  |
| `SUCCESS` |  |
| `FAILED` |  |

### CodeConfiguration

- Kind: structure
- Describes the configuration that App Runner uses to build and run an App Runner service from a source code repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationSource` | [ConfigurationSource](shapes-1.md#configurationsource) | yes |  | The source of the App Runner configuration. Values are interpreted as follows:<br>- `REPOSITORY` – App Runner reads configuration values from the `apprunner.yaml` file in the source code repository and ignores `CodeConfigurationValues`.<br>- `API` – App Runner uses configuration values provided in `CodeConfigurationValues` and ignores the `apprunner.yaml` file in the source code repository. |
| `CodeConfigurationValues` | [CodeConfigurationValues](shapes-1.md#codeconfigurationvalues) | no |  | The basic configuration for building and running the App Runner service. Use it to quickly launch an App Runner service without providing a `apprunner.yaml` file in the source code repository (or ignoring the file if it exists). |

### CodeConfigurationValues

- Kind: structure
- Describes the basic configuration needed for building and running an App Runner service. This type doesn't support the full set of possible configuration options. Fur full configuration capabilities, use a `apprunner.yaml` file in the source code repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Runtime` | [Runtime](shapes-1.md#runtime) | yes |  | A runtime environment type for building and running an App Runner service. It represents a programming language runtime. |
| `BuildCommand` | string | no | pattern `^[^\x0a\x0d]+$`; sensitive | The command App Runner runs to build your application. |
| `StartCommand` | string | no | pattern `^[^\x0a\x0d]+$`; sensitive | The command App Runner runs to start your application. |
| `Port` | string | no | length 0..51200; pattern `.*` | The port that your application listens to in the container.<br>Default: `8080` |
| `RuntimeEnvironmentVariables` | map<string, string> | no |  | The environment variables that are available to your running App Runner service. An array of key-value pairs. |
| `RuntimeEnvironmentSecrets` | map<string, string> | no |  | An array of key-value pairs representing the secrets and parameters that get referenced to your service as an environment variable. The supported values are either the full Amazon Resource Name (ARN) of the Secrets Manager secret or the full ARN of the parameter in the Amazon Web Services Systems Manager Parameter Store.<br>Note:<br>- If the Amazon Web Services Systems Manager Parameter Store parameter exists in the same Amazon Web Services Region as the service that you're launching, you can use either the full ARN or name of the secret. If the parameter exists in a different Region, then the full ARN must be specified.<br>- Currently, cross account referencing of Amazon Web Services Systems Manager Parameter Store parameter is not supported. |

### CodeRepository

- Kind: structure
- Describes a source code repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RepositoryUrl` | string | yes | length 0..51200; pattern `.*` | The location of the repository that contains the source code. |
| `SourceCodeVersion` | [SourceCodeVersion](shapes-1.md#sourcecodeversion) | yes |  | The version that should be used within the source code repository. |
| `CodeConfiguration` | [CodeConfiguration](shapes-1.md#codeconfiguration) | no |  | Configuration for building and running the service from a source code repository.<br>Note:<br>`CodeConfiguration` is required only for `CreateService` request. |
| `SourceDirectory` | string | no | length 1..4096; pattern `^[^\x00]+$` | The path of the directory that stores source code and configuration files. The build and start commands also execute from here. The path is absolute from root and, if not specified, defaults to the repository root. |

### ConfigurationSource

- Kind: enum

| Value | Description |
|---|---|
| `REPOSITORY` |  |
| `API` |  |

### Connection

- Kind: structure
- Describes an App Runner connection resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConnectionName` | string | no | length 4..32; pattern `^[A-Za-z0-9][A-Za-z0-9\-_]{3,31}$` | The customer-provided connection name. |
| `ConnectionArn` | string | no | length 1..1011; pattern `^arn:aws(-[\w]+)*:[a-z0-9-\\.]{0,63}:[a-z0-9-\\.]{0,63}:[0-9]{12}:(\w\|\/\|-){1,1011}$` | The Amazon Resource Name (ARN) of this connection. |
| `ProviderType` | [ProviderType](shapes-1.md#providertype) | no |  | The source repository provider. |
| `Status` | [ConnectionStatus](shapes-1.md#connectionstatus) | no |  | The current state of the App Runner connection. When the state is `AVAILABLE`, you can use the connection to create an App Runner service. |
| `CreatedAt` | timestamp | no |  | The App Runner connection creation time, expressed as a Unix time stamp. |

### ConnectionStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING_HANDSHAKE` |  |
| `AVAILABLE` |  |
| `ERROR` |  |
| `DELETED` |  |

### ConnectionSummary

- Kind: structure
- Provides summary information about an App Runner connection resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConnectionName` | string | no | length 4..32; pattern `^[A-Za-z0-9][A-Za-z0-9\-_]{3,31}$` | The customer-provided connection name. |
| `ConnectionArn` | string | no | length 1..1011; pattern `^arn:aws(-[\w]+)*:[a-z0-9-\\.]{0,63}:[a-z0-9-\\.]{0,63}:[0-9]{12}:(\w\|\/\|-){1,1011}$` | The Amazon Resource Name (ARN) of this connection. |
| `ProviderType` | [ProviderType](shapes-1.md#providertype) | no |  | The source repository provider. |
| `Status` | [ConnectionStatus](shapes-1.md#connectionstatus) | no |  | The current state of the App Runner connection. When the state is `AVAILABLE`, you can use the connection to create an App Runner service. |
| `CreatedAt` | timestamp | no |  | The App Runner connection creation time, expressed as a Unix time stamp. |

### CustomDomain

- Kind: structure
- Describes a custom domain that's associated with an App Runner service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | yes | length 1..255; pattern `^[A-Za-z0-9*.-]{1,255}$` | An associated custom domain endpoint. It can be a root domain (for example, `example.com`), a subdomain (for example, `login.example.com` or `admin.login.example.com`), or a wildcard (for example, `*.example.com`). |
| `EnableWWWSubdomain` | boolean | yes |  | When `true`, the subdomain `www.DomainName` is associated with the App Runner service in addition to the base domain. |
| `CertificateValidationRecords` | list<[CertificateValidationRecord](shapes-1.md#certificatevalidationrecord)> | no |  | A list of certificate CNAME records that's used for this domain name. |
| `Status` | [CustomDomainAssociationStatus](shapes-1.md#customdomainassociationstatus) | yes |  | The current state of the domain name association. |

### CustomDomainAssociationStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `CREATE_FAILED` |  |
| `ACTIVE` |  |
| `DELETING` |  |
| `DELETE_FAILED` |  |
| `PENDING_CERTIFICATE_DNS_VALIDATION` |  |
| `BINDING_CERTIFICATE` |  |

### EgressConfiguration

- Kind: structure
- Describes configuration settings related to outbound network traffic of an App Runner service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EgressType` | [EgressType](shapes-1.md#egresstype) | no |  | The type of egress configuration.<br>Set to `DEFAULT` for access to resources hosted on public networks.<br>Set to `VPC` to associate your service to a custom VPC specified by `VpcConnectorArn`. |
| `VpcConnectorArn` | string | no | length 1..1011; pattern `^arn:aws(-[\w]+)*:[a-z0-9-\\.]{0,63}:[a-z0-9-\\.]{0,63}:[0-9]{12}:(\w\|\/\|-){1,1011}$` | The Amazon Resource Name (ARN) of the App Runner VPC connector that you want to associate with your App Runner service. Only valid when `EgressType = VPC`. |

### EgressType

- Kind: enum

| Value | Description |
|---|---|
| `DEFAULT` |  |
| `VPC` |  |

### EncryptionConfiguration

- Kind: structure
- Describes a custom encryption key that App Runner uses to encrypt copies of the source repository and service logs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KmsKey` | string | yes | length 0..256; pattern `^arn:aws(-[\w]+)*:kms:[a-z\-]+-[0-9]{1}:[0-9]{12}:key\/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ARN of the KMS key that's used for encryption. |

### HealthCheckConfiguration

- Kind: structure
- Describes the settings for the health check that App Runner performs to monitor the health of a service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Protocol` | [HealthCheckProtocol](shapes-1.md#healthcheckprotocol) | no |  | The IP protocol that App Runner uses to perform health checks for your service.<br>If you set `Protocol` to `HTTP`, App Runner sends health check requests to the HTTP path specified by `Path`.<br>Default: `TCP` |
| `Path` | string | no | length 1.. | The URL that health check requests are sent to.<br>`Path` is only applicable when you set `Protocol` to `HTTP`.<br>Default: `"/"` |
| `Interval` | integer | no | range 1..20 | The time interval, in seconds, between health checks.<br>Default: `5` |
| `Timeout` | integer | no | range 1..20 | The time, in seconds, to wait for a health check response before deciding it failed.<br>Default: `2` |
| `HealthyThreshold` | integer | no | range 1..20 | The number of consecutive checks that must succeed before App Runner decides that the service is healthy.<br>Default: `1` |
| `UnhealthyThreshold` | integer | no | range 1..20 | The number of consecutive checks that must fail before App Runner decides that the service is unhealthy.<br>Default: `5` |

### HealthCheckProtocol

- Kind: enum

| Value | Description |
|---|---|
| `TCP` |  |
| `HTTP` |  |

### ImageConfiguration

- Kind: structure
- Describes the configuration that App Runner uses to run an App Runner service using an image pulled from a source image repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuntimeEnvironmentVariables` | map<string, string> | no |  | Environment variables that are available to your running App Runner service. An array of key-value pairs. |
| `StartCommand` | string | no | pattern `^[^\x0a\x0d]+$`; sensitive | An optional command that App Runner runs to start the application in the source image. If specified, this command overrides the Docker image’s default start command. |
| `Port` | string | no | length 0..51200; pattern `.*` | The port that your application listens to in the container.<br>Default: `8080` |
| `RuntimeEnvironmentSecrets` | map<string, string> | no |  | An array of key-value pairs representing the secrets and parameters that get referenced to your service as an environment variable. The supported values are either the full Amazon Resource Name (ARN) of the Secrets Manager secret or the full ARN of the parameter in the Amazon Web Services Systems Manager Parameter Store.<br>Note:<br>- If the Amazon Web Services Systems Manager Parameter Store parameter exists in the same Amazon Web Services Region as the service that you're launching, you can use either the full ARN or name of the secret. If the parameter exists in a different Region, then the full ARN must be specified.<br>- Currently, cross account referencing of Amazon Web Services Systems Manager Parameter Store parameter is not supported. |

### ImageRepository

- Kind: structure
- Describes a source image repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImageIdentifier` | string | yes | length 1..1024; pattern `^([0-9]{12}.dkr.ecr.[a-z\-]+-[0-9]{1}.amazonaws.com\/((?:[a-z0-9]+(?:[._-][a-z0-9]+)*\/)*[a-z0-9]+(?:[._-][a-z0-9]+)*)(:([\w\d+\-=._:\/@])+\|@([\w\d\:]+))?)\|(^public\.ecr\.aws\/.+\/((?:[a-z0-9]+(?:[._-][a-z0-9]+)*\/)*[a-z0-9]+(?:[._-][a-z0-9]+)*)(:([\w\d+\-=._:\/@])+\|@([\w\d\:]+))?)$` | The identifier of an image.<br>For an image in Amazon Elastic Container Registry (Amazon ECR), this is an image name. For the image name format, see [Pulling an image](https://docs.aws.amazon.com/AmazonECR/latest/userguide/docker-pull-ecr-image.html) in the Amazon ECR User Guide. |
| `ImageConfiguration` | [ImageConfiguration](shapes-1.md#imageconfiguration) | no |  | Configuration for running the identified image. |
| `ImageRepositoryType` | [ImageRepositoryType](shapes-1.md#imagerepositorytype) | yes |  | The type of the image repository. This reflects the repository provider and whether the repository is private or public. |

### ImageRepositoryType

- Kind: enum

| Value | Description |
|---|---|
| `ECR` |  |
| `ECR_PUBLIC` |  |

### IngressConfiguration

- Kind: structure
- Network configuration settings for inbound network traffic.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IsPubliclyAccessible` | boolean | no | model default `false` | Specifies whether your App Runner service is publicly accessible. To make the service publicly accessible set it to `True`. To make the service privately accessible, from only within an Amazon VPC set it to `False`. |

### IngressVpcConfiguration

- Kind: structure
- The configuration of your VPC and the associated VPC endpoint. The VPC endpoint is an Amazon Web Services PrivateLink resource that allows access to your App Runner services from within an Amazon VPC.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcId` | string | no | length 0..51200; pattern `.*` | The ID of the VPC that is used for the VPC endpoint. |
| `VpcEndpointId` | string | no | length 0..51200; pattern `.*` | The ID of the VPC endpoint that your App Runner service connects to. |

### InstanceConfiguration

- Kind: structure
- Describes the runtime configuration of an App Runner service instance (scaling unit).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Cpu` | string | no | length 3..9; pattern `^256\|512\|1024\|2048\|4096\|(0.25\|0.5\|1\|2\|4) vCPU$` | The number of CPU units reserved for each instance of your App Runner service.<br>Default: `1 vCPU` |
| `Memory` | string | no | length 3..6; pattern `^512\|1024\|2048\|3072\|4096\|6144\|8192\|10240\|12288\|(0.5\|1\|2\|3\|4\|6\|8\|10\|12) GB$` | The amount of memory, in MB or GB, reserved for each instance of your App Runner service.<br>Default: `2 GB` |
| `InstanceRoleArn` | string | no | length 29..1024; pattern `^arn:(aws\|aws-us-gov\|aws-cn\|aws-iso\|aws-iso-b):iam::[0-9]{12}:(role\|role\/service-role)\/[\w+=,.@\-/]{1,1000}$` | The Amazon Resource Name (ARN) of an IAM role that provides permissions to your App Runner service. These are permissions that your code needs when it calls any Amazon Web Services APIs. |

### InternalServiceErrorException

- Kind: structure (error, server, HTTP 500)
- An unexpected service exception occurred.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..600 |  |

### InvalidRequestException

- Kind: structure (error, client, HTTP 400)
- One or more input parameters aren't valid. Refer to the API action's document page, correct the input parameters, and try the action again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..600 |  |

### InvalidStateException

- Kind: structure (error, client, HTTP 400)
- You can't perform this action when the resource is in its current state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..600 |  |

### IpAddressType

- Kind: enum

| Value | Description |
|---|---|
| `IPV4` |  |
| `DUAL_STACK` |  |

### ListVpcIngressConnectionsFilter

- Kind: structure
- Returns a list of VPC Ingress Connections based on the filter provided. It can return either `ServiceArn` or `VpcEndpointId`, or both.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceArn` | string | no | length 1..1011; pattern `^arn:aws(-[\w]+)*:[a-z0-9-\\.]{0,63}:[a-z0-9-\\.]{0,63}:[0-9]{12}:(\w\|\/\|-){1,1011}$` | The Amazon Resource Name (ARN) of a service to filter by. |
| `VpcEndpointId` | string | no | length 0..51200; pattern `.*` | The ID of a VPC Endpoint to filter by. |

### NetworkConfiguration

- Kind: structure
- Describes configuration settings related to network traffic of an App Runner service. Consists of embedded objects for each configurable network feature.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EgressConfiguration` | [EgressConfiguration](shapes-1.md#egressconfiguration) | no |  | Network configuration settings for outbound message traffic. |
| `IngressConfiguration` | [IngressConfiguration](shapes-1.md#ingressconfiguration) | no |  | Network configuration settings for inbound message traffic. |
| `IpAddressType` | [IpAddressType](shapes-1.md#ipaddresstype) | no |  | App Runner provides you with the option to choose between IPv4 and dual stack (IPv4 and IPv6). This is an optional parameter. If you do not specify an `IpAddressType`, it defaults to select IPv4. |

### ObservabilityConfiguration

- Kind: structure
- Describes an App Runner observability configuration resource. Multiple revisions of a configuration have the same `ObservabilityConfigurationName` and different `ObservabilityConfigurationRevision` values.<br>The resource is designed to configure multiple features (currently one feature, tracing). This type contains optional members that describe the configuration of these features (currently one member, `TraceConfiguration`). If a feature member isn't specified, the feature isn't enabled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ObservabilityConfigurationArn` | string | no | length 1..1011; pattern `^arn:aws(-[\w]+)*:[a-z0-9-\\.]{0,63}:[a-z0-9-\\.]{0,63}:[0-9]{12}:(\w\|\/\|-){1,1011}$` | The Amazon Resource Name (ARN) of this observability configuration. |
| `ObservabilityConfigurationName` | string | no | length 4..32; pattern `^[A-Za-z0-9][A-Za-z0-9\-_]{3,31}$` | The customer-provided observability configuration name. It can be used in multiple revisions of a configuration. |
| `TraceConfiguration` | [TraceConfiguration](shapes-1.md#traceconfiguration) | no |  | The configuration of the tracing feature within this observability configuration. If not specified, tracing isn't enabled. |
| `ObservabilityConfigurationRevision` | integer | no | model default `0` | The revision of this observability configuration. It's unique among all the active configurations (`"Status": "ACTIVE"`) that share the same `ObservabilityConfigurationName`. |
| `Latest` | boolean | no | model default `false` | It's set to `true` for the configuration with the highest `Revision` among all configurations that share the same `ObservabilityConfigurationName`. It's set to `false` otherwise. |
| `Status` | [ObservabilityConfigurationStatus](shapes-1.md#observabilityconfigurationstatus) | no |  | The current state of the observability configuration. If the status of a configuration revision is `INACTIVE`, it was deleted and can't be used. Inactive configuration revisions are permanently removed some time after they are deleted. |
| `CreatedAt` | timestamp | no |  | The time when the observability configuration was created. It's in Unix time stamp format. |
| `DeletedAt` | timestamp | no |  | The time when the observability configuration was deleted. It's in Unix time stamp format. |

### ObservabilityConfigurationStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `INACTIVE` |  |

### ObservabilityConfigurationSummary

- Kind: structure
- Provides summary information about an App Runner observability configuration resource.<br>This type contains limited information about an observability configuration. It includes only identification information, without configuration details. It's returned by the ListObservabilityConfigurations action. Complete configuration information is returned by the CreateObservabilityConfiguration, DescribeObservabilityConfiguration, and DeleteObservabilityConfiguration actions using the ObservabilityConfiguration type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ObservabilityConfigurationArn` | string | no | length 1..1011; pattern `^arn:aws(-[\w]+)*:[a-z0-9-\\.]{0,63}:[a-z0-9-\\.]{0,63}:[0-9]{12}:(\w\|\/\|-){1,1011}$` | The Amazon Resource Name (ARN) of this observability configuration. |
| `ObservabilityConfigurationName` | string | no | length 4..32; pattern `^[A-Za-z0-9][A-Za-z0-9\-_]{3,31}$` | The customer-provided observability configuration name. It can be used in multiple revisions of a configuration. |
| `ObservabilityConfigurationRevision` | integer | no | model default `0` | The revision of this observability configuration. It's unique among all the active configurations (`"Status": "ACTIVE"`) that share the same `ObservabilityConfigurationName`. |

### OperationStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `IN_PROGRESS` |  |
| `FAILED` |  |
| `SUCCEEDED` |  |
| `ROLLBACK_IN_PROGRESS` |  |
| `ROLLBACK_FAILED` |  |
| `ROLLBACK_SUCCEEDED` |  |

### OperationSummary

- Kind: structure
- Provides summary information for an operation that occurred on an App Runner service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 36..36; pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[1-5][0-9a-fA-F]{3}-[89abAB][0-9a-fA-F]{3}-[0-9a-fA-F]{12}$` | A unique ID of this operation. It's unique in the scope of the App Runner service. |
| `Type` | [OperationType](shapes-1.md#operationtype) | no |  | The type of operation. It indicates a specific action that occured. |
| `Status` | [OperationStatus](shapes-1.md#operationstatus) | no |  | The current state of the operation. |
| `TargetArn` | string | no | length 1..1011; pattern `^arn:aws(-[\w]+)*:[a-z0-9-\\.]{0,63}:[a-z0-9-\\.]{0,63}:[0-9]{12}:(\w\|\/\|-){1,1011}$` | The Amazon Resource Name (ARN) of the resource that the operation acted on (for example, an App Runner service). |
| `StartedAt` | timestamp | no |  | The time when the operation started. It's in the Unix time stamp format. |
| `EndedAt` | timestamp | no |  | The time when the operation ended. It's in the Unix time stamp format. |
| `UpdatedAt` | timestamp | no |  | The time when the operation was last updated. It's in the Unix time stamp format. |

### OperationType

- Kind: enum

| Value | Description |
|---|---|
| `START_DEPLOYMENT` |  |
| `CREATE_SERVICE` |  |
| `PAUSE_SERVICE` |  |
| `RESUME_SERVICE` |  |
| `DELETE_SERVICE` |  |
| `UPDATE_SERVICE` |  |

### ProviderType

- Kind: enum

| Value | Description |
|---|---|
| `GITHUB` |  |
| `BITBUCKET` |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 400)
- A resource doesn't exist for the specified Amazon Resource Name (ARN) in your Amazon Web Services account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..600 |  |

### Runtime

- Kind: enum

| Value | Description |
|---|---|
| `PYTHON_3` |  |
| `NODEJS_12` |  |
| `NODEJS_14` |  |
| `CORRETTO_8` |  |
| `CORRETTO_11` |  |
| `NODEJS_16` |  |
| `GO_1` |  |
| `DOTNET_6` |  |
| `PHP_81` |  |
| `RUBY_31` |  |
| `PYTHON_311` |  |
| `NODEJS_18` |  |
| `NODEJS_22` |  |

### Service

- Kind: structure
- Describes an App Runner service. It can describe a service in any state, including deleted services.<br>This type contains the full information about a service, including configuration details. It's returned by the [CreateService](https://docs.aws.amazon.com/apprunner/latest/api/API_CreateService.html), [DescribeService](https://docs.aws.amazon.com/apprunner/latest/api/API_DescribeService.html), and [DeleteService](https://docs.aws.amazon.com/apprunner/latest/api/API_DeleteService.html) actions. A subset of this information is returned by the [ListServices](https://docs.aws.amazon.com/apprunner/latest/api/API_ListServices.html) action using the [ServiceSummary](https://docs.aws.amazon.com/apprunner/latest/api/API_ServiceSummary.html) type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceName` | string | yes | length 4..40; pattern `^[A-Za-z0-9][A-Za-z0-9-_]{3,39}$` | The customer-provided service name. |
| `ServiceId` | string | yes | length 32..32; pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[1-5][0-9a-fA-F]{3}-[89abAB][0-9a-fA-F]{3}-[0-9a-fA-F]{12}$` | An ID that App Runner generated for this service. It's unique within the Amazon Web Services Region. |
| `ServiceArn` | string | yes | length 1..1011; pattern `^arn:aws(-[\w]+)*:[a-z0-9-\\.]{0,63}:[a-z0-9-\\.]{0,63}:[0-9]{12}:(\w\|\/\|-){1,1011}$` | The Amazon Resource Name (ARN) of this service. |
| `ServiceUrl` | string | no | length 0..51200; pattern `.*` | A subdomain URL that App Runner generated for this service. You can use this URL to access your service web application. |
| `CreatedAt` | timestamp | yes |  | The time when the App Runner service was created. It's in the Unix time stamp format. |
| `UpdatedAt` | timestamp | yes |  | The time when the App Runner service was last updated at. It's in the Unix time stamp format. |
| `DeletedAt` | timestamp | no |  | The time when the App Runner service was deleted. It's in the Unix time stamp format. |
| `Status` | [ServiceStatus](shapes-1.md#servicestatus) | yes |  | The current state of the App Runner service. These particular values mean the following.<br>- `CREATE_FAILED` – The service failed to create. The failed service isn't usable, and still counts towards your service quota. To troubleshoot this failure, read the failure events and logs, change any parameters that need to be fixed, and rebuild your service using `UpdateService`.<br>- `DELETE_FAILED` – The service failed to delete and can't be successfully recovered. Retry the service deletion call to ensure that all related resources are removed. |
| `SourceConfiguration` | [SourceConfiguration](shapes-1.md#sourceconfiguration) | yes |  | The source deployed to the App Runner service. It can be a code or an image repository. |
| `InstanceConfiguration` | [InstanceConfiguration](shapes-1.md#instanceconfiguration) | yes |  | The runtime configuration of instances (scaling units) of this service. |
| `EncryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | no |  | The encryption key that App Runner uses to encrypt the service logs and the copy of the source repository that App Runner maintains for the service. It can be either a customer-provided encryption key or an Amazon Web Services managed key. |
| `HealthCheckConfiguration` | [HealthCheckConfiguration](shapes-1.md#healthcheckconfiguration) | no |  | The settings for the health check that App Runner performs to monitor the health of this service. |
| `AutoScalingConfigurationSummary` | [AutoScalingConfigurationSummary](shapes-1.md#autoscalingconfigurationsummary) | yes |  | Summary information for the App Runner automatic scaling configuration resource that's associated with this service. |
| `NetworkConfiguration` | [NetworkConfiguration](shapes-1.md#networkconfiguration) | yes |  | Configuration settings related to network traffic of the web application that this service runs. |
| `ObservabilityConfiguration` | [ServiceObservabilityConfiguration](shapes-1.md#serviceobservabilityconfiguration) | no |  | The observability configuration of this service. |

### ServiceObservabilityConfiguration

- Kind: structure
- Describes the observability configuration of an App Runner service. These are additional observability features, like tracing, that you choose to enable. They're configured in a separate resource that you associate with your service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ObservabilityEnabled` | boolean | yes | model default `false` | When `true`, an observability configuration resource is associated with the service, and an `ObservabilityConfigurationArn` is specified. |
| `ObservabilityConfigurationArn` | string | no | length 1..1011; pattern `^arn:aws(-[\w]+)*:[a-z0-9-\\.]{0,63}:[a-z0-9-\\.]{0,63}:[0-9]{12}:(\w\|\/\|-){1,1011}$` | The Amazon Resource Name (ARN) of the observability configuration that is associated with the service. Specified only when `ObservabilityEnabled` is `true`.<br>Specify an ARN with a name and a revision number to associate that revision. For example: `arn:aws:apprunner:us-east-1:123456789012:observabilityconfiguration/xray-tracing/3`<br>Specify just the name to associate the latest revision. For example: `arn:aws:apprunner:us-east-1:123456789012:observabilityconfiguration/xray-tracing` |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- App Runner can't create this resource. You've reached your account quota for this resource type.<br>For App Runner per-resource quotas, see [App Runner endpoints and quotas](https://docs.aws.amazon.com/general/latest/gr/apprunner.html) in the Amazon Web Services General Reference.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..600 |  |

### ServiceStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATE_FAILED` |  |
| `RUNNING` |  |
| `DELETED` |  |
| `DELETE_FAILED` |  |
| `PAUSED` |  |
| `OPERATION_IN_PROGRESS` |  |

### ServiceSummary

- Kind: structure
- Provides summary information for an App Runner service.<br>This type contains limited information about a service. It doesn't include configuration details. It's returned by the [ListServices](https://docs.aws.amazon.com/apprunner/latest/api/API_ListServices.html) action. Complete service information is returned by the [CreateService](https://docs.aws.amazon.com/apprunner/latest/api/API_CreateService.html), [DescribeService](https://docs.aws.amazon.com/apprunner/latest/api/API_DescribeService.html), and [DeleteService](https://docs.aws.amazon.com/apprunner/latest/api/API_DeleteService.html) actions using the [Service](https://docs.aws.amazon.com/apprunner/latest/api/API_Service.html) type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceName` | string | no | length 4..40; pattern `^[A-Za-z0-9][A-Za-z0-9-_]{3,39}$` | The customer-provided service name. |
| `ServiceId` | string | no | length 32..32; pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[1-5][0-9a-fA-F]{3}-[89abAB][0-9a-fA-F]{3}-[0-9a-fA-F]{12}$` | An ID that App Runner generated for this service. It's unique within the Amazon Web Services Region. |
| `ServiceArn` | string | no | length 1..1011; pattern `^arn:aws(-[\w]+)*:[a-z0-9-\\.]{0,63}:[a-z0-9-\\.]{0,63}:[0-9]{12}:(\w\|\/\|-){1,1011}$` | The Amazon Resource Name (ARN) of this service. |
| `ServiceUrl` | string | no | length 0..51200; pattern `.*` | A subdomain URL that App Runner generated for this service. You can use this URL to access your service web application. |
| `CreatedAt` | timestamp | no |  | The time when the App Runner service was created. It's in the Unix time stamp format. |
| `UpdatedAt` | timestamp | no |  | The time when the App Runner service was last updated. It's in theUnix time stamp format. |
| `Status` | [ServiceStatus](shapes-1.md#servicestatus) | no |  | The current state of the App Runner service. These particular values mean the following.<br>- `CREATE_FAILED` – The service failed to create. The failed service isn't usable, and still counts towards your service quota. To troubleshoot this failure, read the failure events and logs, change any parameters that need to be fixed, and rebuild your service using `UpdateService`.<br>- `DELETE_FAILED` – The service failed to delete and can't be successfully recovered. Retry the service deletion call to ensure that all related resources are removed. |

### SourceCodeVersion

- Kind: structure
- Identifies a version of code that App Runner refers to within a source code repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [SourceCodeVersionType](shapes-1.md#sourcecodeversiontype) | yes |  | The type of version identifier.<br>For a git-based repository, branches represent versions. |
| `Value` | string | yes | length 0..51200; pattern `.*` | A source code version.<br>For a git-based repository, a branch name maps to a specific version. App Runner uses the most recent commit to the branch. |

### SourceCodeVersionType

- Kind: enum

| Value | Description |
|---|---|
| `BRANCH` |  |

### SourceConfiguration

- Kind: structure
- Describes the source deployed to an App Runner service. It can be a code or an image repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CodeRepository` | [CodeRepository](shapes-1.md#coderepository) | no |  | The description of a source code repository.<br>You must provide either this member or `ImageRepository` (but not both). |
| `ImageRepository` | [ImageRepository](shapes-1.md#imagerepository) | no |  | The description of a source image repository.<br>You must provide either this member or `CodeRepository` (but not both). |
| `AutoDeploymentsEnabled` | boolean | no |  | If `true`, continuous integration from the source repository is enabled for the App Runner service. Each repository change (including any source code commit or new image version) starts a deployment.<br>Default: App Runner sets to `false` for a source image that uses an ECR Public repository or an ECR repository that's in an Amazon Web Services account other than the one that the service is in. App Runner sets to `true` in all other cases (which currently include a source code repository or a source image using a same-account ECR repository). |
| `AuthenticationConfiguration` | [AuthenticationConfiguration](shapes-1.md#authenticationconfiguration) | no |  | Describes the resources that are needed to authenticate access to some source repositories. |

### Tag

- Kind: structure
- Describes a tag that is applied to an App Runner resource. A tag is a metadata item consisting of a key-value pair.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no | length 1..128; pattern `^(?!aws:).+$` | The key of the tag. |
| `Value` | string | no | length 0..256; pattern `.*` | The value of the tag. |

### TraceConfiguration

- Kind: structure
- Describes the configuration of the tracing feature within an App Runner observability configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Vendor` | [TracingVendor](shapes-1.md#tracingvendor) | yes |  | The implementation provider chosen for tracing App Runner services. |

### TracingVendor

- Kind: enum

| Value | Description |
|---|---|
| `AWSXRAY` |  |

### VpcConnector

- Kind: structure
- Describes an App Runner VPC connector resource. A VPC connector describes the Amazon Virtual Private Cloud (Amazon VPC) that an App Runner service is associated with, and the subnets and security group that are used.<br>Multiple revisions of a connector might have the same `Name` and different `Revision` values.<br>Note:<br>At this time, App Runner supports only one revision per name.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcConnectorName` | string | no | length 4..40; pattern `^[A-Za-z0-9][A-Za-z0-9\-_]{3,39}$` | The customer-provided VPC connector name. |
| `VpcConnectorArn` | string | no | length 1..1011; pattern `^arn:aws(-[\w]+)*:[a-z0-9-\\.]{0,63}:[a-z0-9-\\.]{0,63}:[0-9]{12}:(\w\|\/\|-){1,1011}$` | The Amazon Resource Name (ARN) of this VPC connector. |
| `VpcConnectorRevision` | integer | no | model default `0` | The revision of this VPC connector. It's unique among all the active connectors (`"Status": "ACTIVE"`) that share the same `Name`.<br>Note:<br>At this time, App Runner supports only one revision per name. |
| `Subnets` | list<string> | no |  | A list of IDs of subnets that App Runner uses for your service. All IDs are of subnets of a single Amazon VPC. |
| `SecurityGroups` | list<string> | no |  | A list of IDs of security groups that App Runner uses for access to Amazon Web Services resources under the specified subnets. If not specified, App Runner uses the default security group of the Amazon VPC. The default security group allows all outbound traffic. |
| `Status` | [VpcConnectorStatus](shapes-1.md#vpcconnectorstatus) | no |  | The current state of the VPC connector. If the status of a connector revision is `INACTIVE`, it was deleted and can't be used. Inactive connector revisions are permanently removed some time after they are deleted. |
| `CreatedAt` | timestamp | no |  | The time when the VPC connector was created. It's in Unix time stamp format. |
| `DeletedAt` | timestamp | no |  | The time when the VPC connector was deleted. It's in Unix time stamp format. |

### VpcConnectorStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `INACTIVE` |  |

### VpcDNSTarget

- Kind: structure
- DNS Target record for a custom domain of this Amazon VPC.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcIngressConnectionArn` | string | no | length 1..1011; pattern `^arn:aws(-[\w]+)*:[a-z0-9-\\.]{0,63}:[a-z0-9-\\.]{0,63}:[0-9]{12}:(\w\|\/\|-){1,1011}$` | The Amazon Resource Name (ARN) of the VPC Ingress Connection that is associated with your service. |
| `VpcId` | string | no | length 0..51200; pattern `.*` | The ID of the Amazon VPC that is associated with the custom domain name of the target DNS. |
| `DomainName` | string | no | length 1..255; pattern `^[A-Za-z0-9*.-]{1,255}$` | The domain name of your target DNS that is associated with the Amazon VPC. |

### VpcIngressConnection

- Kind: structure
- The App Runner resource that specifies an App Runner endpoint for incoming traffic. It establishes a connection between a VPC interface endpoint and a App Runner service, to make your App Runner service accessible from only within an Amazon VPC.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcIngressConnectionArn` | string | no | length 1..1011; pattern `^arn:aws(-[\w]+)*:[a-z0-9-\\.]{0,63}:[a-z0-9-\\.]{0,63}:[0-9]{12}:(\w\|\/\|-){1,1011}$` | The Amazon Resource Name (ARN) of the VPC Ingress Connection. |
| `VpcIngressConnectionName` | string | no | length 4..40; pattern `^[A-Za-z0-9][A-Za-z0-9\-_]{3,39}$` | The customer-provided VPC Ingress Connection name. |
| `ServiceArn` | string | no | length 1..1011; pattern `^arn:aws(-[\w]+)*:[a-z0-9-\\.]{0,63}:[a-z0-9-\\.]{0,63}:[0-9]{12}:(\w\|\/\|-){1,1011}$` | The Amazon Resource Name (ARN) of the service associated with the VPC Ingress Connection. |
| `Status` | [VpcIngressConnectionStatus](shapes-1.md#vpcingressconnectionstatus) | no |  | The current status of the VPC Ingress Connection. The VPC Ingress Connection displays one of the following statuses: `AVAILABLE`, `PENDING_CREATION`, `PENDING_UPDATE`, `PENDING_DELETION`,`FAILED_CREATION`, `FAILED_UPDATE`, `FAILED_DELETION`, and `DELETED`.. |
| `AccountId` | string | no | length 12..12; pattern `^[0-9]{12}$` | The Account Id you use to create the VPC Ingress Connection resource. |
| `DomainName` | string | no | length 1..255; pattern `^[A-Za-z0-9*.-]{1,255}$` | The domain name associated with the VPC Ingress Connection resource. |
| `IngressVpcConfiguration` | [IngressVpcConfiguration](shapes-1.md#ingressvpcconfiguration) | no |  | Specifications for the customer’s VPC and related PrivateLink VPC endpoint that are used to associate with the VPC Ingress Connection resource. |
| `CreatedAt` | timestamp | no |  | The time when the VPC Ingress Connection was created. It's in the Unix time stamp format.<br>- Type: Timestamp<br>- Required: Yes |
| `DeletedAt` | timestamp | no |  | The time when the App Runner service was deleted. It's in the Unix time stamp format.<br>- Type: Timestamp<br>- Required: No |

### VpcIngressConnectionStatus

- Kind: enum

| Value | Description |
|---|---|
| `AVAILABLE` |  |
| `PENDING_CREATION` |  |
| `PENDING_UPDATE` |  |
| `PENDING_DELETION` |  |
| `FAILED_CREATION` |  |
| `FAILED_UPDATE` |  |
| `FAILED_DELETION` |  |
| `DELETED` |  |

### VpcIngressConnectionSummary

- Kind: structure
- Provides summary information about an VPC Ingress Connection, which includes its VPC Ingress Connection ARN and its associated Service ARN.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcIngressConnectionArn` | string | no | length 1..1011; pattern `^arn:aws(-[\w]+)*:[a-z0-9-\\.]{0,63}:[a-z0-9-\\.]{0,63}:[0-9]{12}:(\w\|\/\|-){1,1011}$` | The Amazon Resource Name (ARN) of the VPC Ingress Connection. |
| `ServiceArn` | string | no | length 1..1011; pattern `^arn:aws(-[\w]+)*:[a-z0-9-\\.]{0,63}:[a-z0-9-\\.]{0,63}:[0-9]{12}:(\w\|\/\|-){1,1011}$` | The Amazon Resource Name (ARN) of the service associated with the VPC Ingress Connection. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/apprunner/service/2020-05-15/apprunner-2020-05-15.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
