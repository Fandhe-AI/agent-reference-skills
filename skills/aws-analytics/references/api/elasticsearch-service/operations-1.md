---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/elasticsearch-service/service/2015-01-01/elasticsearch-service-2015-01-01.json
---

# Amazon Elasticsearch Service operations (elasticsearch-service)

## Signature / Usage

Operations of `elasticsearch-service` (sdkId `Elasticsearch Service`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AcceptInboundCrossClusterSearchConnection`, built from the `smithy.api#http` trait; no values or body.

```http
PUT /2015-01-01/es/ccs/inboundConnection/{CrossClusterSearchConnectionId}/accept HTTP/1.1
```

## Options / Props

### `AcceptInboundCrossClusterSearchConnection`

- Allows the destination domain owner to accept an inbound cross-cluster search connection request.
- HTTP: `PUT /2015-01-01/es/ccs/inboundConnection/{CrossClusterSearchConnectionId}/accept` (success 200)
- CLI: `aws es accept-inbound-cross-cluster-search-connection`
- boto3: `accept_inbound_cross_cluster_search_connection` (client `es`)
- IAM actions: `es:AcceptInboundConnection`, `es:AcceptInboundCrossClusterSearchConnection`

Request (`AcceptInboundCrossClusterSearchConnectionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CrossClusterSearchConnectionId` | string | uri | yes |  | The id of the inbound connection that you want to accept. |

Response (`AcceptInboundCrossClusterSearchConnectionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CrossClusterSearchConnection` | [InboundCrossClusterSearchConnection](shapes-1.md#inboundcrossclustersearchconnection) | body |  | Specifies the `InboundCrossClusterSearchConnection` of accepted inbound connection. |

Errors: [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `AddTags`

- Attaches tags to an existing Elasticsearch domain. Tags are a set of case-sensitive key value pairs. An Elasticsearch domain may have up to 10 tags. See [Tagging Amazon Elasticsearch Service Domains for more information.](http://docs.aws.amazon.com/elasticsearch-service/latest/developerguide/es-managedomains.html#es-managedomains-awsresorcetagging)
- HTTP: `POST /2015-01-01/tags` (success 200)
- CLI: `aws es add-tags`
- boto3: `add_tags` (client `es`)
- IAM actions: `es:AddTags`

Request (`AddTagsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ARN` | string | body | yes |  | Specify the `ARN` for which you want to add the tags. |
| `TagList` | list<[Tag](shapes-1.md#tag)> | body | yes |  | List of `Tag` that need to be added for the Elasticsearch domain. |

Response: none

Errors: [`BaseException`](shapes-1.md#baseexception), [`InternalException`](shapes-1.md#internalexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ValidationException`](shapes-2.md#validationexception)

### `AssociatePackage`

- Associates a package with an Amazon ES domain.
- HTTP: `POST /2015-01-01/packages/associate/{PackageID}/{DomainName}` (success 200)
- CLI: `aws es associate-package`
- boto3: `associate_package` (client `es`)
- IAM actions: `es:AssociatePackage`, `iam:PassRole`

Request (`AssociatePackageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PackageID` | string | uri | yes |  | Internal ID of the package that you want to associate with a domain. Use `DescribePackages` to find this value. |
| `DomainName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | Name of the domain that you want to associate the package with. |

Response (`AssociatePackageResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DomainPackageDetails` | [DomainPackageDetails](shapes-1.md#domainpackagedetails) | body |  | `DomainPackageDetails` |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BaseException`](shapes-1.md#baseexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `AuthorizeVpcEndpointAccess`

- Provides access to an Amazon OpenSearch Service domain through the use of an interface VPC endpoint.
- HTTP: `POST /2015-01-01/es/domain/{DomainName}/authorizeVpcEndpointAccess` (success 200)
- CLI: `aws es authorize-vpc-endpoint-access`
- boto3: `authorize_vpc_endpoint_access` (client `es`)
- IAM actions: `es:AuthorizeVpcEndpointAccess`

Request (`AuthorizeVpcEndpointAccessRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the OpenSearch Service domain to provide access to. |
| `Account` | string | body | yes | pattern `^[0-9]+$` | The account ID to grant access to. |

Response (`AuthorizeVpcEndpointAccessResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AuthorizedPrincipal` | [AuthorizedPrincipal](shapes-1.md#authorizedprincipal) | body |  | Information about the account or service that was provided access to the domain. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `CancelDomainConfigChange`

- Cancels a pending configuration change on an Amazon OpenSearch Service domain.
- HTTP: `POST /2015-01-01/es/domain/{DomainName}/config/cancel` (success 200)
- CLI: `aws es cancel-domain-config-change`
- boto3: `cancel_domain_config_change` (client `es`)
- IAM actions: `es:CancelDomainConfigChange`

Request (`CancelDomainConfigChangeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | Name of the OpenSearch Service domain configuration request to cancel. |
| `DryRun` | boolean | body | no |  | When set to True, returns the list of change IDs and properties that will be cancelled without actually cancelling the change. |

Response (`CancelDomainConfigChangeResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DryRun` | boolean | body |  | Whether or not the request was a dry run. If True, the changes were not actually cancelled. |
| `CancelledChangeIds` | list<string> | body |  | The unique identifiers of the changes that were cancelled. |
| `CancelledChangeProperties` | list<[CancelledChangeProperty](shapes-1.md#cancelledchangeproperty)> | body |  | The domain change properties that were cancelled. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `CancelElasticsearchServiceSoftwareUpdate`

- Cancels a scheduled service software update for an Amazon ES domain. You can only perform this operation before the `AutomatedUpdateDate` and when the `UpdateStatus` is in the `PENDING_UPDATE` state.
- HTTP: `POST /2015-01-01/es/serviceSoftwareUpdate/cancel` (success 200)
- CLI: `aws es cancel-elasticsearch-service-software-update`
- boto3: `cancel_elasticsearch_service_software_update` (client `es`)
- IAM actions: `es:CancelElasticsearchServiceSoftwareUpdate`, `es:CancelServiceSoftwareUpdate`

Request (`CancelElasticsearchServiceSoftwareUpdateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | body | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the domain that you want to stop the latest service software update on. |

Response (`CancelElasticsearchServiceSoftwareUpdateResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ServiceSoftwareOptions` | [ServiceSoftwareOptions](shapes-1.md#servicesoftwareoptions) | body |  | The current status of the Elasticsearch service software update. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateElasticsearchDomain`

- Creates a new Elasticsearch domain. For more information, see [Creating Elasticsearch Domains](http://docs.aws.amazon.com/elasticsearch-service/latest/developerguide/es-createupdatedomains.html#es-createdomains) in the Amazon Elasticsearch Service Developer Guide.
- HTTP: `POST /2015-01-01/es/domain` (success 200)
- CLI: `aws es create-elasticsearch-domain`
- boto3: `create_elasticsearch_domain` (client `es`)
- IAM actions: `es:AddTags`, `es:CreateDomain`, `es:CreateElasticsearchDomain`, `iam:PassRole`

Request (`CreateElasticsearchDomainRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | body | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the Elasticsearch domain that you are creating. Domain names are unique across the domains owned by an account within an AWS region. Domain names must start with a lowercase letter and can contain the following characters: a-z (lowercase), 0-9, and - (hyphen). |
| `ElasticsearchVersion` | string | body | no | pattern `^[0-9]{1}\.[0-9]{1,2}$\|^OpenSearch_[0-9]{1,2}\.[0-9]{1,2}$\|^OS_[0-9]{1,2}\.[0-9]{1,2}$` | String of format X.Y to specify version for the Elasticsearch domain eg. "1.5" or "2.3". For more information, see [Creating Elasticsearch Domains](http://docs.aws.amazon.com/elasticsearch-service/latest/developerguide/es-createupdatedomains.html#es-createdomains) in the Amazon Elasticsearch Service Developer Guide. |
| `ElasticsearchClusterConfig` | [ElasticsearchClusterConfig](shapes-2.md#elasticsearchclusterconfig) | body | no |  | Configuration options for an Elasticsearch domain. Specifies the instance type and number of instances in the domain cluster. |
| `EBSOptions` | [EBSOptions](shapes-2.md#ebsoptions) | body | no |  | Options to enable, disable and specify the type and size of EBS storage volumes. |
| `AccessPolicies` | string | body | no |  | IAM access policy as a JSON-formatted string. |
| `SnapshotOptions` | [SnapshotOptions](shapes-1.md#snapshotoptions) | body | no |  | Option to set time, in UTC format, of the daily automated snapshot. Default value is 0 hours. |
| `VPCOptions` | [VPCOptions](shapes-2.md#vpcoptions) | body | no |  | Options to specify the subnets and security groups for VPC endpoint. For more information, see [Creating a VPC](http://docs.aws.amazon.com/elasticsearch-service/latest/developerguide/es-vpc.html#es-creating-vpc) in VPC Endpoints for Amazon Elasticsearch Service Domains |
| `CognitoOptions` | [CognitoOptions](shapes-1.md#cognitooptions) | body | no |  | Options to specify the Cognito user and identity pools for Kibana authentication. For more information, see [Amazon Cognito Authentication for Kibana](http://docs.aws.amazon.com/elasticsearch-service/latest/developerguide/es-cognito-auth.html). |
| `EncryptionAtRestOptions` | [EncryptionAtRestOptions](shapes-1.md#encryptionatrestoptions) | body | no |  | Specifies the Encryption At Rest Options. |
| `NodeToNodeEncryptionOptions` | [NodeToNodeEncryptionOptions](shapes-1.md#nodetonodeencryptionoptions) | body | no |  | Specifies the NodeToNodeEncryptionOptions. |
| `AdvancedOptions` | map<string, string> | body | no |  | Option to allow references to indices in an HTTP request body. Must be `false` when configuring access to individual sub-resources. By default, the value is `true`. See [Configuration Advanced Options](http://docs.aws.amazon.com/elasticsearch-service/latest/developerguide/es-createupdatedomains.html#es-createdomain-configure-advanced-options) for more information. |
| `LogPublishingOptions` | map<[LogType](shapes-1.md#logtype), [LogPublishingOption](shapes-1.md#logpublishingoption)> | body | no |  | Map of `LogType` and `LogPublishingOption`, each containing options to publish a given type of Elasticsearch log. |
| `CatalogOptions` | [CatalogOptions](shapes-1.md#catalogoptions) | body | no |  | Options for publishing the domain's data to a data catalog, such as a service-managed Amazon S3 Tables catalog. |
| `DomainEndpointOptions` | [DomainEndpointOptions](shapes-1.md#domainendpointoptions) | body | no |  | Options to specify configuration that will be applied to the domain endpoint. |
| `AdvancedSecurityOptions` | [AdvancedSecurityOptionsInput](shapes-1.md#advancedsecurityoptionsinput) | body | no |  | Specifies advanced security options. |
| `AutoTuneOptions` | [AutoTuneOptionsInput](shapes-1.md#autotuneoptionsinput) | body | no |  | Specifies Auto-Tune options. |
| `TagList` | list<[Tag](shapes-1.md#tag)> | body | no |  | A list of `Tag` added during domain creation. |
| `DeploymentStrategyOptions` | [DeploymentStrategyOptions](shapes-1.md#deploymentstrategyoptions) | body | no |  | Specifies the deployment strategy options. |
| `AutomatedSnapshotPauseOptions` | [AutomatedSnapshotPauseRequestOptions](shapes-1.md#automatedsnapshotpauserequestoptions) | body | no |  | Specifies the automated snapshot pause options for the domain.<br>Important:<br>Suspending snapshots reduces data protection. You cannot restore your domain to points in time when snapshots are suspended. Use this feature only for short-term operational needs such as migrations or maintenance windows.<br>Maximum suspension duration: 3 days. |
| `UseCase` | [DomainUseCase](shapes-1.md#domainusecase) | body | no |  | The primary use case for the domain. For valid values, see `DomainUseCase`. |
| `EngineMode` | [DomainEngineMode](shapes-1.md#domainenginemode) | body | no |  | The engine mode for the domain. For valid values and requirements, see `DomainEngineMode`. |

Response (`CreateElasticsearchDomainResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DomainStatus` | [ElasticsearchDomainStatus](shapes-2.md#elasticsearchdomainstatus) | body |  | The status of the newly created Elasticsearch domain. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`InvalidTypeException`](shapes-1.md#invalidtypeexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateOutboundCrossClusterSearchConnection`

- Creates a new cross-cluster search connection from a source domain to a destination domain.
- HTTP: `POST /2015-01-01/es/ccs/outboundConnection` (success 200)
- CLI: `aws es create-outbound-cross-cluster-search-connection`
- boto3: `create_outbound_cross_cluster_search_connection` (client `es`)
- IAM actions: `es:CreateOutboundConnection`, `es:CreateOutboundCrossClusterSearchConnection`

Request (`CreateOutboundCrossClusterSearchConnectionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SourceDomainInfo` | [DomainInformation](shapes-1.md#domaininformation) | body | yes |  | Specifies the `DomainInformation` for the source Elasticsearch domain. |
| `DestinationDomainInfo` | [DomainInformation](shapes-1.md#domaininformation) | body | yes |  | Specifies the `DomainInformation` for the destination Elasticsearch domain. |
| `ConnectionAlias` | string | body | yes | length 0..20 | Specifies the connection alias that will be used by the customer for this connection. |

Response (`CreateOutboundCrossClusterSearchConnectionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SourceDomainInfo` | [DomainInformation](shapes-1.md#domaininformation) | body |  | Specifies the `DomainInformation` for the source Elasticsearch domain. |
| `DestinationDomainInfo` | [DomainInformation](shapes-1.md#domaininformation) | body |  | Specifies the `DomainInformation` for the destination Elasticsearch domain. |
| `ConnectionAlias` | string | body | length 0..20 | Specifies the connection alias provided during the create connection request. |
| `ConnectionStatus` | [OutboundCrossClusterSearchConnectionStatus](shapes-1.md#outboundcrossclustersearchconnectionstatus) | body |  | Specifies the `OutboundCrossClusterSearchConnectionStatus` for the newly created connection. |
| `CrossClusterSearchConnectionId` | string | body |  | Unique id for the created outbound connection, which is used for subsequent operations on connection. |

Errors: [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception)

### `CreatePackage`

- Create a package for use with Amazon ES domains.
- HTTP: `POST /2015-01-01/packages` (success 200)
- CLI: `aws es create-package`
- boto3: `create_package` (client `es`)
- IAM actions: `es:CreatePackage`

Request (`CreatePackageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PackageName` | string | body | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | Unique identifier for the package. |
| `PackageType` | [PackageType](shapes-1.md#packagetype) | body | yes |  | Type of package. Currently supports only TXT-DICTIONARY. |
| `PackageDescription` | string | body | no | length 0..1024 | Description of the package. |
| `PackageSource` | [PackageSource](shapes-1.md#packagesource) | body | yes |  | The customer S3 location `PackageSource` for importing the package. |

Response (`CreatePackageResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `PackageDetails` | [PackageDetails](shapes-1.md#packagedetails) | body |  | Information about the package `PackageDetails`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BaseException`](shapes-1.md#baseexception), [`InternalException`](shapes-1.md#internalexception), [`InvalidTypeException`](shapes-1.md#invalidtypeexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateVpcEndpoint`

- Creates an Amazon OpenSearch Service-managed VPC endpoint.
- HTTP: `POST /2015-01-01/es/vpcEndpoints` (success 200)
- CLI: `aws es create-vpc-endpoint`
- boto3: `create_vpc_endpoint` (client `es`)
- IAM actions: `es:CreateVpcEndpoint`

Request (`CreateVpcEndpointRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainArn` | string | body | yes | length 1..512; pattern `^arn:aws[a-z\-]*:[a-z]+:[a-z0-9\-]+:[0-9]+:domain\/[a-z0-9\-]+$` | The Amazon Resource Name (ARN) of the domain to grant access to. |
| `VpcOptions` | [VPCOptions](shapes-2.md#vpcoptions) | body | yes |  | Options to specify the subnets and security groups for the endpoint. |
| `ClientToken` | string | body | no | length 1..64 | Unique, case-sensitive identifier to ensure idempotency of the request. |

Response (`CreateVpcEndpointResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `VpcEndpoint` | [VpcEndpoint](shapes-2.md#vpcendpoint) | body |  | Information about the newly created VPC endpoint. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`ConflictException`](shapes-1.md#conflictexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteElasticsearchDomain`

- Permanently deletes the specified Elasticsearch domain and all of its data. Once a domain is deleted, it cannot be recovered.
- HTTP: `DELETE /2015-01-01/es/domain/{DomainName}` (success 200)
- CLI: `aws es delete-elasticsearch-domain`
- boto3: `delete_elasticsearch_domain` (client `es`)
- IAM actions: `es:DeleteDomain`, `es:DeleteElasticsearchDomain`

Request (`DeleteElasticsearchDomainRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the Elasticsearch domain that you want to permanently delete. |

Response (`DeleteElasticsearchDomainResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DomainStatus` | [ElasticsearchDomainStatus](shapes-2.md#elasticsearchdomainstatus) | body |  | The status of the Elasticsearch domain being deleted. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteElasticsearchServiceRole`

- Deletes the service-linked role that Elasticsearch Service uses to manage and maintain VPC domains. Role deletion will fail if any existing VPC domains use the role. You must delete any such Elasticsearch domains before deleting the role. See [Deleting Elasticsearch Service Role](http://docs.aws.amazon.com/elasticsearch-service/latest/developerguide/es-vpc.html#es-enabling-slr) in VPC Endpoints for Amazon Elasticsearch Service Domains.
- HTTP: `DELETE /2015-01-01/es/role` (success 200)
- CLI: `aws es delete-elasticsearch-service-role`
- boto3: `delete_elasticsearch_service_role` (client `es`)
- IAM actions: `es:DeleteElasticsearchServiceRole`

Request: none

Response: none

Errors: [`BaseException`](shapes-1.md#baseexception), [`InternalException`](shapes-1.md#internalexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteInboundCrossClusterSearchConnection`

- Allows the destination domain owner to delete an existing inbound cross-cluster search connection.
- HTTP: `DELETE /2015-01-01/es/ccs/inboundConnection/{CrossClusterSearchConnectionId}` (success 200)
- CLI: `aws es delete-inbound-cross-cluster-search-connection`
- boto3: `delete_inbound_cross_cluster_search_connection` (client `es`)
- IAM actions: `es:DeleteInboundCrossClusterSearchConnection`

Request (`DeleteInboundCrossClusterSearchConnectionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CrossClusterSearchConnectionId` | string | uri | yes |  | The id of the inbound connection that you want to permanently delete. |

Response (`DeleteInboundCrossClusterSearchConnectionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CrossClusterSearchConnection` | [InboundCrossClusterSearchConnection](shapes-1.md#inboundcrossclustersearchconnection) | body |  | Specifies the `InboundCrossClusterSearchConnection` of deleted inbound connection. |

Errors: [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteOutboundCrossClusterSearchConnection`

- Allows the source domain owner to delete an existing outbound cross-cluster search connection.
- HTTP: `DELETE /2015-01-01/es/ccs/outboundConnection/{CrossClusterSearchConnectionId}` (success 200)
- CLI: `aws es delete-outbound-cross-cluster-search-connection`
- boto3: `delete_outbound_cross_cluster_search_connection` (client `es`)
- IAM actions: `es:DeleteOutboundConnection`, `es:DeleteOutboundCrossClusterSearchConnection`

Request (`DeleteOutboundCrossClusterSearchConnectionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CrossClusterSearchConnectionId` | string | uri | yes |  | The id of the outbound connection that you want to permanently delete. |

Response (`DeleteOutboundCrossClusterSearchConnectionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CrossClusterSearchConnection` | [OutboundCrossClusterSearchConnection](shapes-1.md#outboundcrossclustersearchconnection) | body |  | Specifies the `OutboundCrossClusterSearchConnection` of deleted outbound connection. |

Errors: [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeletePackage`

- Delete the package.
- HTTP: `DELETE /2015-01-01/packages/{PackageID}` (success 200)
- CLI: `aws es delete-package`
- boto3: `delete_package` (client `es`)
- IAM actions: `es:DeletePackage`

Request (`DeletePackageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PackageID` | string | uri | yes |  | Internal ID of the package that you want to delete. Use `DescribePackages` to find this value. |

Response (`DeletePackageResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `PackageDetails` | [PackageDetails](shapes-1.md#packagedetails) | body |  | `PackageDetails` |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BaseException`](shapes-1.md#baseexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteVpcEndpoint`

- Deletes an Amazon OpenSearch Service-managed interface VPC endpoint.
- HTTP: `DELETE /2015-01-01/es/vpcEndpoints/{VpcEndpointId}` (success 200)
- CLI: `aws es delete-vpc-endpoint`
- boto3: `delete_vpc_endpoint` (client `es`)
- IAM actions: `es:DeleteVpcEndpoint`

Request (`DeleteVpcEndpointRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `VpcEndpointId` | string | uri | yes | length 5..256; pattern `^aos-[a-zA-Z0-9]*$` | The unique identifier of the endpoint to be deleted. |

Response (`DeleteVpcEndpointResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `VpcEndpointSummary` | [VpcEndpointSummary](shapes-2.md#vpcendpointsummary) | body |  | Information about the deleted endpoint, including its current status (`DELETING` or `DELETE_FAILED`). |

Errors: [`BaseException`](shapes-1.md#baseexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeDomainAutoTunes`

- Provides scheduled Auto-Tune action details for the Elasticsearch domain, such as Auto-Tune action type, description, severity, and scheduled date.
- HTTP: `GET /2015-01-01/es/domain/{DomainName}/autoTunes` (success 200)
- CLI: `aws es describe-domain-auto-tunes`
- boto3: `describe_domain_auto_tunes` (client `es`)
- IAM actions: `es:DescribeDomainAutoTunes`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`DescribeDomainAutoTunesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | Specifies the domain name for which you want Auto-Tune action details. |
| `MaxResults` | integer | query `maxResults` | no | range ..100; model default `0` | Set this value to limit the number of results returned. If not specified, defaults to 100. |
| `NextToken` | string | query `nextToken` | no |  | NextToken is sent in case the earlier API call results contain the NextToken. It is used for pagination. |

Response (`DescribeDomainAutoTunesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AutoTunes` | list<[AutoTune](shapes-1.md#autotune)> | body |  | Specifies the list of setting adjustments that Auto-Tune has made to the domain. See the [Developer Guide](https://docs.aws.amazon.com/elasticsearch-service/latest/developerguide/auto-tune.html) for more information. |
| `NextToken` | string | body |  | Specifies an identifier to allow retrieval of paginated results. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `DescribeDomainChangeProgress`

- Returns information about the current blue/green deployment happening on a domain, including a change ID, status, and progress stages.
- HTTP: `GET /2015-01-01/es/domain/{DomainName}/progress` (success 200)
- CLI: `aws es describe-domain-change-progress`
- boto3: `describe_domain_change_progress` (client `es`)
- IAM actions: `es:DescribeDomainChangeProgress`

Request (`DescribeDomainChangeProgressRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The domain you want to get the progress information about. |
| `ChangeId` | string | query `changeid` | no | pattern `^\p{XDigit}{8}-\p{XDigit}{4}-\p{XDigit}{4}-\p{XDigit}{4}-\p{XDigit}{12}$` | The specific change ID for which you want to get progress information. This is an optional parameter. If omitted, the service returns information about the most recent configuration change. |

Response (`DescribeDomainChangeProgressResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ChangeProgressStatus` | [ChangeProgressStatusDetails](shapes-2.md#changeprogressstatusdetails) | body |  | Progress information for the configuration change that is requested in the `DescribeDomainChangeProgress` request. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `DescribeElasticsearchDomain`

- Returns domain configuration information about the specified Elasticsearch domain, including the domain ID, domain endpoint, and domain ARN.
- HTTP: `GET /2015-01-01/es/domain/{DomainName}` (success 200)
- CLI: `aws es describe-elasticsearch-domain`
- boto3: `describe_elasticsearch_domain` (client `es`)
- IAM actions: `es:DescribeDomain`, `es:DescribeElasticsearchDomain`

Request (`DescribeElasticsearchDomainRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the Elasticsearch domain for which you want information. |

Response (`DescribeElasticsearchDomainResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DomainStatus` | [ElasticsearchDomainStatus](shapes-2.md#elasticsearchdomainstatus) | body |  | The current status of the Elasticsearch domain. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `DescribeElasticsearchDomainConfig`

- Provides cluster configuration information about the specified Elasticsearch domain, such as the state, creation date, update version, and update date for cluster options.
- HTTP: `GET /2015-01-01/es/domain/{DomainName}/config` (success 200)
- CLI: `aws es describe-elasticsearch-domain-config`
- boto3: `describe_elasticsearch_domain_config` (client `es`)
- IAM actions: `es:DescribeDomainConfig`, `es:DescribeElasticsearchDomainConfig`

Request (`DescribeElasticsearchDomainConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The Elasticsearch domain that you want to get information about. |

Response (`DescribeElasticsearchDomainConfigResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DomainConfig` | [ElasticsearchDomainConfig](shapes-2.md#elasticsearchdomainconfig) | body |  | The configuration information of the domain requested in the `DescribeElasticsearchDomainConfig` request. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `DescribeElasticsearchDomains`

- Returns domain configuration information about the specified Elasticsearch domains, including the domain ID, domain endpoint, and domain ARN.
- HTTP: `POST /2015-01-01/es/domain-info` (success 200)
- CLI: `aws es describe-elasticsearch-domains`
- boto3: `describe_elasticsearch_domains` (client `es`)
- IAM actions: `es:DescribeDomains`, `es:DescribeElasticsearchDomains`

Request (`DescribeElasticsearchDomainsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainNames` | list<string> | body | yes |  | The Elasticsearch domains for which you want information. |

Response (`DescribeElasticsearchDomainsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DomainStatusList` | list<[ElasticsearchDomainStatus](shapes-2.md#elasticsearchdomainstatus)> | body |  | The status of the domains requested in the `DescribeElasticsearchDomains` request. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`InternalException`](shapes-1.md#internalexception), [`ValidationException`](shapes-2.md#validationexception)

### `DescribeElasticsearchInstanceTypeLimits`

- Describe Elasticsearch Limits for a given InstanceType and ElasticsearchVersion. When modifying existing Domain, specify the `DomainName` to know what Limits are supported for modifying.
- HTTP: `GET /2015-01-01/es/instanceTypeLimits/{ElasticsearchVersion}/{InstanceType}` (success 200)
- CLI: `aws es describe-elasticsearch-instance-type-limits`
- boto3: `describe_elasticsearch_instance_type_limits` (client `es`)
- IAM actions: `es:DescribeElasticsearchInstanceTypeLimits`, `es:DescribeInstanceTypeLimits`

Request (`DescribeElasticsearchInstanceTypeLimitsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | query `domainName` | no | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | DomainName represents the name of the Domain that we are trying to modify. This should be present only if we are querying for Elasticsearch `Limits` for existing domain. |
| `InstanceType` | [ESPartitionInstanceType](shapes-1.md#espartitioninstancetype) | uri | yes |  | The instance type for an Elasticsearch cluster for which Elasticsearch `Limits` are needed. |
| `ElasticsearchVersion` | string | uri | yes | pattern `^[0-9]{1}\.[0-9]{1,2}$\|^OpenSearch_[0-9]{1,2}\.[0-9]{1,2}$\|^OS_[0-9]{1,2}\.[0-9]{1,2}$` | Version of Elasticsearch for which `Limits` are needed. |

Response (`DescribeElasticsearchInstanceTypeLimitsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `LimitsByRole` | map<string, [Limits](shapes-1.md#limits)> | body |  |  |

Errors: [`BaseException`](shapes-1.md#baseexception), [`InternalException`](shapes-1.md#internalexception), [`InvalidTypeException`](shapes-1.md#invalidtypeexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `DescribeInboundCrossClusterSearchConnections`

- Lists all the inbound cross-cluster search connections for a destination domain.
- HTTP: `POST /2015-01-01/es/ccs/inboundConnection/search` (success 200)
- CLI: `aws es describe-inbound-cross-cluster-search-connections`
- boto3: `describe_inbound_cross_cluster_search_connections` (client `es`)
- IAM actions: `es:DescribeInboundConnections`, `es:DescribeInboundCrossClusterSearchConnections`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`DescribeInboundCrossClusterSearchConnectionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Filters` | list<[Filter](shapes-1.md#filter)> | body | no |  | A list of filters used to match properties for inbound cross-cluster search connection. Available `Filter` names for this operation are:<br>- cross-cluster-search-connection-id<br>- source-domain-info.domain-name<br>- source-domain-info.owner-id<br>- source-domain-info.region<br>- destination-domain-info.domain-name |
| `MaxResults` | integer | body | no | range ..100; model default `0` | Set this value to limit the number of results returned. If not specified, defaults to 100. |
| `NextToken` | string | body | no |  | NextToken is sent in case the earlier API call results contain the NextToken. It is used for pagination. |

Response (`DescribeInboundCrossClusterSearchConnectionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CrossClusterSearchConnections` | list<[InboundCrossClusterSearchConnection](shapes-1.md#inboundcrossclustersearchconnection)> | body |  | Consists of list of `InboundCrossClusterSearchConnection` matching the specified filter criteria. |
| `NextToken` | string | body |  | If more results are available and NextToken is present, make the next request to the same API with the received NextToken to paginate the remaining results. |

Errors: [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InvalidPaginationTokenException`](shapes-1.md#invalidpaginationtokenexception)

### `DescribeOutboundCrossClusterSearchConnections`

- Lists all the outbound cross-cluster search connections for a source domain.
- HTTP: `POST /2015-01-01/es/ccs/outboundConnection/search` (success 200)
- CLI: `aws es describe-outbound-cross-cluster-search-connections`
- boto3: `describe_outbound_cross_cluster_search_connections` (client `es`)
- IAM actions: `es:DescribeOutboundConnections`, `es:DescribeOutboundCrossClusterSearchConnections`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`DescribeOutboundCrossClusterSearchConnectionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Filters` | list<[Filter](shapes-1.md#filter)> | body | no |  | A list of filters used to match properties for outbound cross-cluster search connection. Available `Filter` names for this operation are:<br>- cross-cluster-search-connection-id<br>- destination-domain-info.domain-name<br>- destination-domain-info.owner-id<br>- destination-domain-info.region<br>- source-domain-info.domain-name |
| `MaxResults` | integer | body | no | range ..100; model default `0` | Set this value to limit the number of results returned. If not specified, defaults to 100. |
| `NextToken` | string | body | no |  | NextToken is sent in case the earlier API call results contain the NextToken. It is used for pagination. |

Response (`DescribeOutboundCrossClusterSearchConnectionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CrossClusterSearchConnections` | list<[OutboundCrossClusterSearchConnection](shapes-1.md#outboundcrossclustersearchconnection)> | body |  | Consists of list of `OutboundCrossClusterSearchConnection` matching the specified filter criteria. |
| `NextToken` | string | body |  | If more results are available and NextToken is present, make the next request to the same API with the received NextToken to paginate the remaining results. |

Errors: [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InvalidPaginationTokenException`](shapes-1.md#invalidpaginationtokenexception)

### `DescribePackages`

- Describes all packages available to Amazon ES. Includes options for filtering, limiting the number of results, and pagination.
- HTTP: `POST /2015-01-01/packages/describe` (success 200)
- CLI: `aws es describe-packages`
- boto3: `describe_packages` (client `es`)
- IAM actions: `es:DescribePackages`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`DescribePackagesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Filters` | list<[DescribePackagesFilter](shapes-1.md#describepackagesfilter)> | body | no |  | Only returns packages that match the `DescribePackagesFilterList` values. |
| `MaxResults` | integer | body | no | range ..100; model default `0` | Limits results to a maximum number of packages. |
| `NextToken` | string | body | no |  | Used for pagination. Only necessary if a previous API call includes a non-null NextToken value. If provided, returns results for the next page. |

Response (`DescribePackagesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `PackageDetailsList` | list<[PackageDetails](shapes-1.md#packagedetails)> | body |  | List of `PackageDetails` objects. |
| `NextToken` | string | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BaseException`](shapes-1.md#baseexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `DescribeReservedElasticsearchInstanceOfferings`

- Lists available reserved Elasticsearch instance offerings.
- HTTP: `GET /2015-01-01/es/reservedInstanceOfferings` (success 200)
- CLI: `aws es describe-reserved-elasticsearch-instance-offerings`
- boto3: `describe_reserved_elasticsearch_instance_offerings` (client `es`)
- IAM actions: `es:DescribeReservedElasticsearchInstanceOfferings`, `es:DescribeReservedInstanceOfferings`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`DescribeReservedElasticsearchInstanceOfferingsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ReservedElasticsearchInstanceOfferingId` | string | query `offeringId` | no | pattern `^\p{XDigit}{8}-\p{XDigit}{4}-\p{XDigit}{4}-\p{XDigit}{4}-\p{XDigit}{12}$` | The offering identifier filter value. Use this parameter to show only the available offering that matches the specified reservation identifier. |
| `MaxResults` | integer | query `maxResults` | no | range ..100; model default `0` | Set this value to limit the number of results returned. If not specified, defaults to 100. |
| `NextToken` | string | query `nextToken` | no |  | NextToken should be sent in case if earlier API call produced result containing NextToken. It is used for pagination. |

Response (`DescribeReservedElasticsearchInstanceOfferingsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body |  | Provides an identifier to allow retrieval of paginated results. |
| `ReservedElasticsearchInstanceOfferings` | list<[ReservedElasticsearchInstanceOffering](shapes-1.md#reservedelasticsearchinstanceoffering)> | body |  | List of reserved Elasticsearch instance offerings |

Errors: [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `DescribeReservedElasticsearchInstances`

- Returns information about reserved Elasticsearch instances for this account.
- HTTP: `GET /2015-01-01/es/reservedInstances` (success 200)
- CLI: `aws es describe-reserved-elasticsearch-instances`
- boto3: `describe_reserved_elasticsearch_instances` (client `es`)
- IAM actions: `es:DescribeReservedElasticsearchInstances`, `es:DescribeReservedInstances`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`DescribeReservedElasticsearchInstancesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ReservedElasticsearchInstanceId` | string | query `reservationId` | no | pattern `^\p{XDigit}{8}-\p{XDigit}{4}-\p{XDigit}{4}-\p{XDigit}{4}-\p{XDigit}{12}$` | The reserved instance identifier filter value. Use this parameter to show only the reservation that matches the specified reserved Elasticsearch instance ID. |
| `MaxResults` | integer | query `maxResults` | no | range ..100; model default `0` | Set this value to limit the number of results returned. If not specified, defaults to 100. |
| `NextToken` | string | query `nextToken` | no |  | NextToken should be sent in case if earlier API call produced result containing NextToken. It is used for pagination. |

Response (`DescribeReservedElasticsearchInstancesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body |  | Provides an identifier to allow retrieval of paginated results. |
| `ReservedElasticsearchInstances` | list<[ReservedElasticsearchInstance](shapes-1.md#reservedelasticsearchinstance)> | body |  | List of reserved Elasticsearch instances. |

Errors: [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `DescribeVpcEndpoints`

- Describes one or more Amazon OpenSearch Service-managed VPC endpoints.
- HTTP: `POST /2015-01-01/es/vpcEndpoints/describe` (success 200)
- CLI: `aws es describe-vpc-endpoints`
- boto3: `describe_vpc_endpoints` (client `es`)
- IAM actions: `es:DescribeVpcEndpoints`

Request (`DescribeVpcEndpointsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `VpcEndpointIds` | list<string> | body | yes |  | The unique identifiers of the endpoints to get information about. |

Response (`DescribeVpcEndpointsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `VpcEndpoints` | list<[VpcEndpoint](shapes-2.md#vpcendpoint)> | body |  | Information about each requested VPC endpoint. |
| `VpcEndpointErrors` | list<[VpcEndpointError](shapes-2.md#vpcendpointerror)> | body |  | Any errors associated with the request. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ValidationException`](shapes-2.md#validationexception)

### `DissociatePackage`

- Dissociates a package from the Amazon ES domain.
- HTTP: `POST /2015-01-01/packages/dissociate/{PackageID}/{DomainName}` (success 200)
- CLI: `aws es dissociate-package`
- boto3: `dissociate_package` (client `es`)
- IAM actions: `es:DissociatePackage`

Request (`DissociatePackageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PackageID` | string | uri | yes |  | Internal ID of the package that you want to associate with a domain. Use `DescribePackages` to find this value. |
| `DomainName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | Name of the domain that you want to associate the package with. |

Response (`DissociatePackageResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DomainPackageDetails` | [DomainPackageDetails](shapes-1.md#domainpackagedetails) | body |  | `DomainPackageDetails` |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BaseException`](shapes-1.md#baseexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetCompatibleElasticsearchVersions`

- Returns a list of upgrade compatible Elastisearch versions. You can optionally pass a `DomainName` to get all upgrade compatible Elasticsearch versions for that specific domain.
- HTTP: `GET /2015-01-01/es/compatibleVersions` (success 200)
- CLI: `aws es get-compatible-elasticsearch-versions`
- boto3: `get_compatible_elasticsearch_versions` (client `es`)
- IAM actions: `es:GetCompatibleElasticsearchVersions`, `es:GetCompatibleVersions`

Request (`GetCompatibleElasticsearchVersionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | query `domainName` | no | length 3..28; pattern `^[a-z][a-z0-9\-]+$` |  |

Response (`GetCompatibleElasticsearchVersionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CompatibleElasticsearchVersions` | list<[CompatibleVersionsMap](shapes-1.md#compatibleversionsmap)> | body |  | A map of compatible Elasticsearch versions returned as part of the `GetCompatibleElasticsearchVersions` operation. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetPackageVersionHistory`

- Returns a list of versions of the package, along with their creation time and commit message.
- HTTP: `GET /2015-01-01/packages/{PackageID}/history` (success 200)
- CLI: `aws es get-package-version-history`
- boto3: `get_package_version_history` (client `es`)
- IAM actions: `es:GetPackageVersionHistory`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`GetPackageVersionHistoryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PackageID` | string | uri | yes |  | Returns an audit history of versions of the package. |
| `MaxResults` | integer | query `maxResults` | no | range ..100; model default `0` | Limits results to a maximum number of versions. |
| `NextToken` | string | query `nextToken` | no |  | Used for pagination. Only necessary if a previous API call includes a non-null NextToken value. If provided, returns results for the next page. |

Response (`GetPackageVersionHistoryResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `PackageID` | string | body |  |  |
| `PackageVersionHistoryList` | list<[PackageVersionHistory](shapes-1.md#packageversionhistory)> | body |  | List of `PackageVersionHistory` objects. |
| `NextToken` | string | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BaseException`](shapes-1.md#baseexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetUpgradeHistory`

- Retrieves the complete history of the last 10 upgrades that were performed on the domain.
- HTTP: `GET /2015-01-01/es/upgradeDomain/{DomainName}/history` (success 200)
- CLI: `aws es get-upgrade-history`
- boto3: `get_upgrade_history` (client `es`)
- IAM actions: `es:GetUpgradeHistory`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`GetUpgradeHistoryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` |  |
| `MaxResults` | integer | query `maxResults` | no | range ..100; model default `0` |  |
| `NextToken` | string | query `nextToken` | no |  |  |

Response (`GetUpgradeHistoryResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `UpgradeHistories` | list<[UpgradeHistory](shapes-2.md#upgradehistory)> | body |  | A list of `UpgradeHistory` objects corresponding to each Upgrade or Upgrade Eligibility Check performed on a domain returned as part of `GetUpgradeHistoryResponse` object. |
| `NextToken` | string | body |  | Pagination token that needs to be supplied to the next call to get the next page of results |

Errors: [`BaseException`](shapes-1.md#baseexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetUpgradeStatus`

- Retrieves the latest status of the last upgrade or upgrade eligibility check that was performed on the domain.
- HTTP: `GET /2015-01-01/es/upgradeDomain/{DomainName}/status` (success 200)
- CLI: `aws es get-upgrade-status`
- boto3: `get_upgrade_status` (client `es`)
- IAM actions: `es:GetUpgradeStatus`

Request (`GetUpgradeStatusRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` |  |

Response (`GetUpgradeStatusResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `UpgradeStep` | [UpgradeStep](shapes-2.md#upgradestep) | body |  | Represents one of 3 steps that an Upgrade or Upgrade Eligibility Check does through:<br>- PreUpgradeCheck<br>- Snapshot<br>- Upgrade |
| `StepStatus` | [UpgradeStatus](shapes-2.md#upgradestatus) | body |  | One of 4 statuses that a step can go through returned as part of the `GetUpgradeStatusResponse` object. The status can take one of the following values:<br>- In Progress<br>- Succeeded<br>- Succeeded with Issues<br>- Failed |
| `UpgradeName` | string | body |  | A string that describes the update briefly |

Errors: [`BaseException`](shapes-1.md#baseexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListDomainNames`

- Returns the name of all Elasticsearch domains owned by the current user's account.
- HTTP: `GET /2015-01-01/domain` (success 200)
- CLI: `aws es list-domain-names`
- boto3: `list_domain_names` (client `es`)
- IAM actions: `es:ListDomainNames`

Request (`ListDomainNamesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `EngineType` | [EngineType](shapes-1.md#enginetype) | query `engineType` | no |  | Optional parameter to filter the output by domain engine type. Acceptable values are 'Elasticsearch' and 'OpenSearch'. |

Response (`ListDomainNamesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DomainNames` | list<[DomainInfo](shapes-1.md#domaininfo)> | body |  | List of domain names and respective engine types. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListDomainsForPackage`

- Lists all Amazon ES domains associated with the package.
- HTTP: `GET /2015-01-01/packages/{PackageID}/domains` (success 200)
- CLI: `aws es list-domains-for-package`
- boto3: `list_domains_for_package` (client `es`)
- IAM actions: `es:ListDomainsForPackage`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListDomainsForPackageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PackageID` | string | uri | yes |  | The package for which to list domains. |
| `MaxResults` | integer | query `maxResults` | no | range ..100; model default `0` | Limits results to a maximum number of domains. |
| `NextToken` | string | query `nextToken` | no |  | Used for pagination. Only necessary if a previous API call includes a non-null NextToken value. If provided, returns results for the next page. |

Response (`ListDomainsForPackageResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DomainPackageDetailsList` | list<[DomainPackageDetails](shapes-1.md#domainpackagedetails)> | body |  | List of `DomainPackageDetails` objects. |
| `NextToken` | string | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BaseException`](shapes-1.md#baseexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListElasticsearchInstanceTypes`

- List all Elasticsearch instance types that are supported for given ElasticsearchVersion
- HTTP: `GET /2015-01-01/es/instanceTypes/{ElasticsearchVersion}` (success 200)
- CLI: `aws es list-elasticsearch-instance-types`
- boto3: `list_elasticsearch_instance_types` (client `es`)
- IAM actions: `es:ListElasticsearchInstanceTypes`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListElasticsearchInstanceTypesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ElasticsearchVersion` | string | uri | yes | pattern `^[0-9]{1}\.[0-9]{1,2}$\|^OpenSearch_[0-9]{1,2}\.[0-9]{1,2}$\|^OS_[0-9]{1,2}\.[0-9]{1,2}$` | Version of Elasticsearch for which list of supported elasticsearch instance types are needed. |
| `DomainName` | string | query `domainName` | no | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | DomainName represents the name of the Domain that we are trying to modify. This should be present only if we are querying for list of available Elasticsearch instance types when modifying existing domain. |
| `MaxResults` | integer | query `maxResults` | no | range ..100; model default `0` | Set this value to limit the number of results returned. Value provided must be greater than 30 else it wont be honored. |
| `NextToken` | string | query `nextToken` | no |  | NextToken should be sent in case if earlier API call produced result containing NextToken. It is used for pagination. |

Response (`ListElasticsearchInstanceTypesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ElasticsearchInstanceTypes` | list<[ESPartitionInstanceType](shapes-1.md#espartitioninstancetype)> | body |  | List of instance types supported by Amazon Elasticsearch service for given `ElasticsearchVersion` |
| `NextToken` | string | body |  | In case if there are more results available NextToken would be present, make further request to the same API with received NextToken to paginate remaining results. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListElasticsearchVersions`

- List all supported Elasticsearch versions
- HTTP: `GET /2015-01-01/es/versions` (success 200)
- CLI: `aws es list-elasticsearch-versions`
- boto3: `list_elasticsearch_versions` (client `es`)
- IAM actions: `es:ListElasticsearchVersions`, `es:ListVersions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListElasticsearchVersionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `maxResults` | no | range ..100; model default `0` | Set this value to limit the number of results returned. Value provided must be greater than 10 else it wont be honored. |
| `NextToken` | string | query `nextToken` | no |  |  |

Response (`ListElasticsearchVersionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ElasticsearchVersions` | list<string> | body |  |  |
| `NextToken` | string | body |  |  |

Errors: [`BaseException`](shapes-1.md#baseexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListPackagesForDomain`

- Lists all packages associated with the Amazon ES domain.
- HTTP: `GET /2015-01-01/domain/{DomainName}/packages` (success 200)
- CLI: `aws es list-packages-for-domain`
- boto3: `list_packages_for_domain` (client `es`)
- IAM actions: `es:ListPackagesForDomain`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListPackagesForDomainRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the domain for which you want to list associated packages. |
| `MaxResults` | integer | query `maxResults` | no | range ..100; model default `0` | Limits results to a maximum number of packages. |
| `NextToken` | string | query `nextToken` | no |  | Used for pagination. Only necessary if a previous API call includes a non-null NextToken value. If provided, returns results for the next page. |

Response (`ListPackagesForDomainResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DomainPackageDetailsList` | list<[DomainPackageDetails](shapes-1.md#domainpackagedetails)> | body |  | List of `DomainPackageDetails` objects. |
| `NextToken` | string | body |  | Pagination token that needs to be supplied to the next call to get the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BaseException`](shapes-1.md#baseexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListTags`

- Returns all tags for the given Elasticsearch domain.
- HTTP: `GET /2015-01-01/tags` (success 200)
- CLI: `aws es list-tags`
- boto3: `list_tags` (client `es`)
- IAM actions: `es:ListTags`

Request (`ListTagsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ARN` | string | query `arn` | yes |  | Specify the `ARN` for the Elasticsearch domain to which the tags are attached that you want to view. |

Response (`ListTagsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TagList` | list<[Tag](shapes-1.md#tag)> | body |  | List of `Tag` for the requested Elasticsearch domain. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListVpcEndpointAccess`

- Retrieves information about each principal that is allowed to access a given Amazon OpenSearch Service domain through the use of an interface VPC endpoint.
- HTTP: `GET /2015-01-01/es/domain/{DomainName}/listVpcEndpointAccess` (success 200)
- CLI: `aws es list-vpc-endpoint-access`
- boto3: `list_vpc_endpoint_access` (client `es`)
- IAM actions: `es:ListVpcEndpointAccess`

Request (`ListVpcEndpointAccessRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the OpenSearch Service domain to retrieve access information for. |
| `NextToken` | string | query `nextToken` | no |  | Provides an identifier to allow retrieval of paginated results. |

Response (`ListVpcEndpointAccessResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AuthorizedPrincipalList` | list<[AuthorizedPrincipal](shapes-1.md#authorizedprincipal)> | body |  | List of `AuthorizedPrincipal` describing the details of the permissions to manage VPC endpoints against the specified domain. |
| `NextToken` | string | body |  | Provides an identifier to allow retrieval of paginated results. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListVpcEndpoints`

- Retrieves all Amazon OpenSearch Service-managed VPC endpoints in the current account and Region.
- HTTP: `GET /2015-01-01/es/vpcEndpoints` (success 200)
- CLI: `aws es list-vpc-endpoints`
- boto3: `list_vpc_endpoints` (client `es`)
- IAM actions: `es:ListVpcEndpoints`

Request (`ListVpcEndpointsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | query `nextToken` | no |  | Identifier to allow retrieval of paginated results. |

Response (`ListVpcEndpointsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `VpcEndpointSummaryList` | list<[VpcEndpointSummary](shapes-2.md#vpcendpointsummary)> | body |  | Information about each endpoint. |
| `NextToken` | string | body |  | Provides an identifier to allow retrieval of paginated results. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception)

### `ListVpcEndpointsForDomain`

- Retrieves all Amazon OpenSearch Service-managed VPC endpoints associated with a particular domain.
- HTTP: `GET /2015-01-01/es/domain/{DomainName}/vpcEndpoints` (success 200)
- CLI: `aws es list-vpc-endpoints-for-domain`
- boto3: `list_vpc_endpoints_for_domain` (client `es`)
- IAM actions: `es:ListVpcEndpointsForDomain`

Request (`ListVpcEndpointsForDomainRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | Name of the ElasticSearch domain whose VPC endpoints are to be listed. |
| `NextToken` | string | query `nextToken` | no |  | Provides an identifier to allow retrieval of paginated results. |

Response (`ListVpcEndpointsForDomainResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `VpcEndpointSummaryList` | list<[VpcEndpointSummary](shapes-2.md#vpcendpointsummary)> | body |  | Provides list of `VpcEndpointSummary` summarizing details of the VPC endpoints. |
| `NextToken` | string | body |  | Information about each endpoint associated with the domain. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `PurchaseReservedElasticsearchInstanceOffering`

- Allows you to purchase reserved Elasticsearch instances.
- HTTP: `POST /2015-01-01/es/purchaseReservedInstanceOffering` (success 200)
- CLI: `aws es purchase-reserved-elasticsearch-instance-offering`
- boto3: `purchase_reserved_elasticsearch_instance_offering` (client `es`)
- IAM actions: `es:PurchaseReservedElasticsearchInstanceOffering`, `es:PurchaseReservedInstanceOffering`

Request (`PurchaseReservedElasticsearchInstanceOfferingRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ReservedElasticsearchInstanceOfferingId` | string | body | yes | pattern `^\p{XDigit}{8}-\p{XDigit}{4}-\p{XDigit}{4}-\p{XDigit}{4}-\p{XDigit}{12}$` | The ID of the reserved Elasticsearch instance offering to purchase. |
| `ReservationName` | string | body | yes | length 5..64 | A customer-specified identifier to track this reservation. |
| `InstanceCount` | integer | body | no | range 1.. | The number of Elasticsearch instances to reserve. |

Response (`PurchaseReservedElasticsearchInstanceOfferingResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ReservedElasticsearchInstanceId` | string | body | pattern `^\p{XDigit}{8}-\p{XDigit}{4}-\p{XDigit}{4}-\p{XDigit}{4}-\p{XDigit}{12}$` | Details of the reserved Elasticsearch instance which was purchased. |
| `ReservationName` | string | body | length 5..64 | The customer-specified identifier used to track this reservation. |

Errors: [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `RejectInboundCrossClusterSearchConnection`

- Allows the destination domain owner to reject an inbound cross-cluster search connection request.
- HTTP: `PUT /2015-01-01/es/ccs/inboundConnection/{CrossClusterSearchConnectionId}/reject` (success 200)
- CLI: `aws es reject-inbound-cross-cluster-search-connection`
- boto3: `reject_inbound_cross_cluster_search_connection` (client `es`)
- IAM actions: `es:RejectInboundConnection`, `es:RejectInboundCrossClusterSearchConnection`

Request (`RejectInboundCrossClusterSearchConnectionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CrossClusterSearchConnectionId` | string | uri | yes |  | The id of the inbound connection that you want to reject. |

Response (`RejectInboundCrossClusterSearchConnectionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CrossClusterSearchConnection` | [InboundCrossClusterSearchConnection](shapes-1.md#inboundcrossclustersearchconnection) | body |  | Specifies the `InboundCrossClusterSearchConnection` of rejected inbound connection. |

Errors: [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `RemoveTags`

- Removes the specified set of tags from the specified Elasticsearch domain.
- HTTP: `POST /2015-01-01/tags-removal` (success 200)
- CLI: `aws es remove-tags`
- boto3: `remove_tags` (client `es`)
- IAM actions: `es:RemoveTags`

Request (`RemoveTagsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ARN` | string | body | yes |  | Specifies the `ARN` for the Elasticsearch domain from which you want to delete the specified tags. |
| `TagKeys` | list<string> | body | yes |  | Specifies the `TagKey` list which you want to remove from the Elasticsearch domain. |

Response: none

Errors: [`BaseException`](shapes-1.md#baseexception), [`InternalException`](shapes-1.md#internalexception), [`ValidationException`](shapes-2.md#validationexception)

### `RevokeVpcEndpointAccess`

- Revokes access to an Amazon OpenSearch Service domain that was provided through an interface VPC endpoint.
- HTTP: `POST /2015-01-01/es/domain/{DomainName}/revokeVpcEndpointAccess` (success 200)
- CLI: `aws es revoke-vpc-endpoint-access`
- boto3: `revoke_vpc_endpoint_access` (client `es`)
- IAM actions: `es:RevokeVpcEndpointAccess`

Request (`RevokeVpcEndpointAccessRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the OpenSearch Service domain. |
| `Account` | string | body | yes | pattern `^[0-9]+$` | The account ID to revoke access from. |

Response (`RevokeVpcEndpointAccessResponse`):

(no members)

Errors: [`BaseException`](shapes-1.md#baseexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `StartElasticsearchServiceSoftwareUpdate`

- Schedules a service software update for an Amazon ES domain.
- HTTP: `POST /2015-01-01/es/serviceSoftwareUpdate/start` (success 200)
- CLI: `aws es start-elasticsearch-service-software-update`
- boto3: `start_elasticsearch_service_software_update` (client `es`)
- IAM actions: `es:StartElasticsearchServiceSoftwareUpdate`, `es:StartServiceSoftwareUpdate`

Request (`StartElasticsearchServiceSoftwareUpdateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | body | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the domain that you want to update to the latest service software. |

Response (`StartElasticsearchServiceSoftwareUpdateResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ServiceSoftwareOptions` | [ServiceSoftwareOptions](shapes-1.md#servicesoftwareoptions) | body |  | The current status of the Elasticsearch service software update. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateClone`

- Manages a cloned blue/green upgrade that is in progress on a domain. Use it to shift a percentage of search traffic to the cloned cluster, to cut over to the cloned cluster or back to the primary cluster, or to change the retention period. Specify exactly one of `TrafficSplitOptions`, `CutoverOptions`, or `RetentionOptions` in each request.
- HTTP: `POST /2015-01-01/es/domain/{DomainName}/clone` (success 200)
- CLI: `aws es update-clone`
- boto3: `update_clone` (client `es`)
- IAM actions: `es:UpdateClone`

Request (`UpdateCloneRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the domain that has a cloned blue/green upgrade in progress. |
| `TrafficSplitOptions` | [TrafficSplitRequestOptions](shapes-2.md#trafficsplitrequestoptions) | body | no |  | Shifts a percentage of search traffic from the primary cluster to the cloned cluster. |
| `CutoverOptions` | [CutoverRequestOptions](shapes-1.md#cutoverrequestoptions) | body | no |  | Cuts the domain over to the cloned cluster or back to the primary cluster. |
| `RetentionOptions` | [RetentionOptions](shapes-1.md#retentionoptions) | body | no |  | Changes the retention period, or ends it after cutover completes. |

Response (`UpdateCloneResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | body | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the domain. |
| `ChangeId` | string | body | pattern `^\p{XDigit}{8}-\p{XDigit}{4}-\p{XDigit}{4}-\p{XDigit}{4}-\p{XDigit}{12}$` | The unique identifier of the configuration change. Use it with `DescribeDomainChangeProgress` to track the change. |
| `CutoverOptions` | [CutoverOptions](shapes-1.md#cutoveroptions) | body |  | The requested cutover target and the status of the cutover. |
| `TrafficSplitOptions` | [TrafficSplitOptions](shapes-2.md#trafficsplitoptions) | body |  | The current and requested traffic split, and the status of the traffic shift. |
| `RetentionOptions` | [RetentionOptions](shapes-1.md#retentionoptions) | body |  | The retention settings for the upgrade. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateElasticsearchDomainConfig`

- Modifies the cluster configuration of the specified Elasticsearch domain, setting as setting the instance type and the number of instances.
- HTTP: `POST /2015-01-01/es/domain/{DomainName}/config` (success 200)
- CLI: `aws es update-elasticsearch-domain-config`
- boto3: `update_elasticsearch_domain_config` (client `es`)
- IAM actions: `es:UpdateDomainConfig`, `es:UpdateElasticsearchDomainConfig`, `iam:PassRole`

Request (`UpdateElasticsearchDomainConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the Elasticsearch domain that you are updating. |
| `ElasticsearchClusterConfig` | [ElasticsearchClusterConfig](shapes-2.md#elasticsearchclusterconfig) | body | no |  | The type and number of instances to instantiate for the domain cluster. |
| `EBSOptions` | [EBSOptions](shapes-2.md#ebsoptions) | body | no |  | Specify the type and size of the EBS volume that you want to use. |
| `SnapshotOptions` | [SnapshotOptions](shapes-1.md#snapshotoptions) | body | no |  | Option to set the time, in UTC format, for the daily automated snapshot. Default value is `0` hours. |
| `VPCOptions` | [VPCOptions](shapes-2.md#vpcoptions) | body | no |  | Options to specify the subnets and security groups for VPC endpoint. For more information, see [Creating a VPC](http://docs.aws.amazon.com/elasticsearch-service/latest/developerguide/es-vpc.html#es-creating-vpc) in VPC Endpoints for Amazon Elasticsearch Service Domains |
| `CognitoOptions` | [CognitoOptions](shapes-1.md#cognitooptions) | body | no |  | Options to specify the Cognito user and identity pools for Kibana authentication. For more information, see [Amazon Cognito Authentication for Kibana](http://docs.aws.amazon.com/elasticsearch-service/latest/developerguide/es-cognito-auth.html). |
| `AdvancedOptions` | map<string, string> | body | no |  | Modifies the advanced option to allow references to indices in an HTTP request body. Must be `false` when configuring access to individual sub-resources. By default, the value is `true`. See [Configuration Advanced Options](http://docs.aws.amazon.com/elasticsearch-service/latest/developerguide/es-createupdatedomains.html#es-createdomain-configure-advanced-options) for more information. |
| `AccessPolicies` | string | body | no |  | IAM access policy as a JSON-formatted string. |
| `LogPublishingOptions` | map<[LogType](shapes-1.md#logtype), [LogPublishingOption](shapes-1.md#logpublishingoption)> | body | no |  | Map of `LogType` and `LogPublishingOption`, each containing options to publish a given type of Elasticsearch log. |
| `CatalogOptions` | [CatalogOptions](shapes-1.md#catalogoptions) | body | no |  | Options for publishing the domain's data to a data catalog, such as a service-managed Amazon S3 Tables catalog. |
| `DomainEndpointOptions` | [DomainEndpointOptions](shapes-1.md#domainendpointoptions) | body | no |  | Options to specify configuration that will be applied to the domain endpoint. |
| `AdvancedSecurityOptions` | [AdvancedSecurityOptionsInput](shapes-1.md#advancedsecurityoptionsinput) | body | no |  | Specifies advanced security options. |
| `NodeToNodeEncryptionOptions` | [NodeToNodeEncryptionOptions](shapes-1.md#nodetonodeencryptionoptions) | body | no |  | Specifies the NodeToNodeEncryptionOptions. |
| `EncryptionAtRestOptions` | [EncryptionAtRestOptions](shapes-1.md#encryptionatrestoptions) | body | no |  | Specifies the Encryption At Rest Options. |
| `AutoTuneOptions` | [AutoTuneOptions](shapes-1.md#autotuneoptions) | body | no |  | Specifies Auto-Tune options. |
| `DryRun` | boolean | body | no |  | This flag, when set to True, specifies whether the `UpdateElasticsearchDomain` request should return the results of validation checks without actually applying the change. This flag, when set to True, specifies the deployment mechanism through which the update shall be applied on the domain. This will not actually perform the Update. |
| `DeploymentStrategyOptions` | [DeploymentStrategyOptions](shapes-1.md#deploymentstrategyoptions) | body | no |  | Specifies the deployment strategy options. |
| `AutomatedSnapshotPauseOptions` | [AutomatedSnapshotPauseRequestOptions](shapes-1.md#automatedsnapshotpauserequestoptions) | body | no |  | Specifies the automated snapshot pause options for the domain.<br>Important:<br>Suspending snapshots reduces data protection. You cannot restore your domain to points in time when snapshots are suspended. Use this feature only for short-term operational needs such as migrations or maintenance windows.<br>Maximum suspension duration: 3 days. |
| `UseCase` | [DomainUseCase](shapes-1.md#domainusecase) | body | no |  | The primary use case for the domain. For valid values, see `DomainUseCase`. |
| `EngineMode` | [DomainEngineMode](shapes-1.md#domainenginemode) | body | no |  | The engine mode for the domain. For valid values and requirements, see `DomainEngineMode`. |

Response (`UpdateElasticsearchDomainConfigResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DomainConfig` | [ElasticsearchDomainConfig](shapes-2.md#elasticsearchdomainconfig) | body |  | The status of the updated Elasticsearch domain. |
| `DryRunResults` | [DryRunResults](shapes-1.md#dryrunresults) | body |  | Contains result of DryRun. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`InternalException`](shapes-1.md#internalexception), [`InvalidTypeException`](shapes-1.md#invalidtypeexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdatePackage`

- Updates a package for use with Amazon ES domains.
- HTTP: `POST /2015-01-01/packages/update` (success 200)
- CLI: `aws es update-package`
- boto3: `update_package` (client `es`)
- IAM actions: `es:UpdatePackage`

Request (`UpdatePackageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PackageID` | string | body | yes |  | Unique identifier for the package. |
| `PackageSource` | [PackageSource](shapes-1.md#packagesource) | body | yes |  |  |
| `PackageDescription` | string | body | no | length 0..1024 | New description of the package. |
| `CommitMessage` | string | body | no | length 0..160 | An info message for the new version which will be shown as part of `GetPackageVersionHistoryResponse`. |

Response (`UpdatePackageResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `PackageDetails` | [PackageDetails](shapes-1.md#packagedetails) | body |  | Information about the package `PackageDetails`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BaseException`](shapes-1.md#baseexception), [`InternalException`](shapes-1.md#internalexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateVpcEndpoint`

- Modifies an Amazon OpenSearch Service-managed interface VPC endpoint.
- HTTP: `POST /2015-01-01/es/vpcEndpoints/update` (success 200)
- CLI: `aws es update-vpc-endpoint`
- boto3: `update_vpc_endpoint` (client `es`)
- IAM actions: `es:UpdateVpcEndpoint`

Request (`UpdateVpcEndpointRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `VpcEndpointId` | string | body | yes | length 5..256; pattern `^aos-[a-zA-Z0-9]*$` | Unique identifier of the VPC endpoint to be updated. |
| `VpcOptions` | [VPCOptions](shapes-2.md#vpcoptions) | body | yes |  | The security groups and/or subnets to add, remove, or modify. |

Response (`UpdateVpcEndpointResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `VpcEndpoint` | [VpcEndpoint](shapes-2.md#vpcendpoint) | body |  | The endpoint to be updated. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`ConflictException`](shapes-1.md#conflictexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpgradeElasticsearchDomain`

- Allows you to either upgrade your domain or perform an Upgrade eligibility check to a compatible Elasticsearch version.
- HTTP: `POST /2015-01-01/es/upgradeDomain` (success 200)
- CLI: `aws es upgrade-elasticsearch-domain`
- boto3: `upgrade_elasticsearch_domain` (client `es`)
- IAM actions: `es:UpgradeDomain`, `es:UpgradeElasticsearchDomain`

Request (`UpgradeElasticsearchDomainRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | body | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` |  |
| `TargetVersion` | string | body | yes | pattern `^[0-9]{1}\.[0-9]{1,2}$\|^OpenSearch_[0-9]{1,2}\.[0-9]{1,2}$\|^OS_[0-9]{1,2}\.[0-9]{1,2}$` | The version of Elasticsearch that you intend to upgrade the domain to. |
| `PerformCheckOnly` | boolean | body | no |  | This flag, when set to True, indicates that an Upgrade Eligibility Check needs to be performed. This will not actually perform the Upgrade. |
| `DeploymentStrategyOptions` | [DeploymentStrategyOverrideOptions](shapes-1.md#deploymentstrategyoverrideoptions) | body | no |  | Overrides the deployment strategy for this upgrade. To run a cloned blue/green upgrade, set `DeploymentStrategy` to `ClonedBlueGreen`. |

Response (`UpgradeElasticsearchDomainResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | body | length 3..28; pattern `^[a-z][a-z0-9\-]+$` |  |
| `TargetVersion` | string | body | pattern `^[0-9]{1}\.[0-9]{1,2}$\|^OpenSearch_[0-9]{1,2}\.[0-9]{1,2}$\|^OS_[0-9]{1,2}\.[0-9]{1,2}$` | The version of Elasticsearch that you intend to upgrade the domain to. |
| `PerformCheckOnly` | boolean | body |  | This flag, when set to True, indicates that an Upgrade Eligibility Check needs to be performed. This will not actually perform the Upgrade. |
| `DeploymentStrategyOptions` | [DeploymentStrategyOverrideOptions](shapes-1.md#deploymentstrategyoverrideoptions) | body |  | The deployment strategy override used for the upgrade. |
| `ChangeProgressDetails` | [ChangeProgressDetails](shapes-1.md#changeprogressdetails) | body |  |  |

Errors: [`BaseException`](shapes-1.md#baseexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/elasticsearch-service/service/2015-01-01/elasticsearch-service-2015-01-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_es.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/es/2015-01-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/es/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
