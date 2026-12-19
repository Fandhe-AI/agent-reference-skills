---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/opensearch/service/2021-01-01/opensearch-2021-01-01.json
---

# Amazon OpenSearch Service operations (opensearch) (part 1/2)

## Signature / Usage

Operations of `opensearch` (sdkId `OpenSearch`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AcceptInboundConnection`, built from the `smithy.api#http` trait; no values or body.

```http
PUT /2021-01-01/opensearch/cc/inboundConnection/{ConnectionId}/accept HTTP/1.1
```

## Options / Props

### `AcceptInboundConnection`

- Allows the destination Amazon OpenSearch Service domain owner to accept an inbound cross-cluster search connection request. For more information, see [Cross-cluster search for Amazon OpenSearch Service](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/cross-cluster-search.html).
- HTTP: `PUT /2021-01-01/opensearch/cc/inboundConnection/{ConnectionId}/accept` (success 200)
- CLI: `aws opensearch accept-inbound-connection`
- boto3: `accept_inbound_connection` (client `opensearch`)
- IAM actions: `es:AcceptInboundConnection`, `es:AcceptInboundCrossClusterSearchConnection`

Request (`AcceptInboundConnectionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConnectionId` | string | uri | yes | length 10..256; pattern `^[a-z][a-z0-9\-]+$` | The ID of the inbound connection to accept. |

Response (`AcceptInboundConnectionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Connection` | [InboundConnection](shapes-1.md#inboundconnection) | body |  | Information about the accepted inbound connection. |

Errors: [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception)

### `AddDataSource`

- Creates a new direct-query data source to the specified domain. For more information, see [Creating Amazon OpenSearch Service data source integrations with Amazon S3](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/direct-query-s3-creating.html).
- HTTP: `POST /2021-01-01/opensearch/domain/{DomainName}/dataSource` (success 200)
- CLI: `aws opensearch add-data-source`
- boto3: `add_data_source` (client `opensearch`)
- IAM actions: `es:AddDataSource`, `iam:PassRole`

Request (`AddDataSourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the domain to add the data source to. |
| `Name` | string | body | yes | length 3..80; pattern `^[a-z][a-z0-9_]+$` | A name for the data source. |
| `DataSourceType` | [DataSourceType](shapes-2.md#datasourcetype) | body | yes |  | The type of data source. |
| `Description` | string | body | no | length 0..1000; pattern `^([a-zA-Z0-9_])*[\\a-zA-Z0-9_@#%*+=:?./!\s-]*$` | A description of the data source. |

Response (`AddDataSourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | body |  | A message associated with creation of the data source. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`DependencyFailureException`](shapes-1.md#dependencyfailureexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `AddDirectQueryDataSource`

- Adds a new data source in Amazon OpenSearch Service so that you can perform direct queries on external data.
- HTTP: `POST /2021-01-01/opensearch/directQueryDataSource` (success 200)
- CLI: `aws opensearch add-direct-query-data-source`
- boto3: `add_direct_query_data_source` (client `opensearch`)
- IAM actions: `es:AddDirectQueryDataSource`, `es:AddTags`, `iam:PassRole`

Request (`AddDirectQueryDataSourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DataSourceName` | string | body | yes | length 3..80; pattern `^[a-z][a-z0-9_]+$` | A unique, user-defined label to identify the data source within your OpenSearch Service environment. |
| `DataSourceType` | [DirectQueryDataSourceType](shapes-2.md#directquerydatasourcetype) | body | yes |  | The supported Amazon Web Services service that you want to use as the source for direct queries in OpenSearch Service. |
| `Description` | string | body | no | length 0..1000; pattern `^([a-zA-Z0-9_])*[\\a-zA-Z0-9_@#%*+=:?./!\s-]*$` | An optional text field for providing additional context and details about the data source. |
| `OpenSearchArns` | list<string> | body | no |  | An optional list of Amazon Resource Names (ARNs) for the OpenSearch collections that are associated with the direct query data source. This field is required for CloudWatchLogs and SecurityLake datasource types. |
| `DataSourceAccessPolicy` | string | body | no | length 0..102400; pattern `.*` | An optional IAM access policy document that defines the permissions for accessing the data source. The policy document must be in valid JSON format and follow IAM policy syntax. |
| `TagList` | list<[Tag](shapes-2.md#tag)> | body | no |  |  |

Response (`AddDirectQueryDataSourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DataSourceArn` | string | body |  | The unique, system-generated identifier that represents the data source. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `AddReplicationPeer`

- Starts replicating a domain to a peer domain in another AWS Region. A domain can have one peer. The domain you call becomes the primary and the peer becomes the secondary, which receives a copy of the primary's indexes and serves read requests.<br>Replication is established asynchronously. Use the `DescribeDomainReplication` operation to check whether the relationship has reached the `ACTIVE` state.
- HTTP: `POST /2021-01-01/opensearch/domain/{DomainName}/replication/addPeer` (success 200)
- CLI: `aws opensearch add-replication-peer`
- boto3: `add_replication_peer` (client `opensearch`)
- IAM actions: `es:AddReplicationPeer`

Request (`AddReplicationPeerRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` |  |
| `PeerDomainArn` | string | body | yes | length 1..512; pattern `^arn:aws[a-z\-]*:[a-z]+:[a-z0-9\-]+:[0-9]+:domain\/[a-z0-9\-]+$` | The Amazon Resource Name (ARN) of the domain to replicate to. The peer must be in a different Region from the domain you are calling, and in the same AWS account. |
| `DryRun` | boolean | body | no |  | When `true`, validates the request and reports whether replication could be established, without changing either domain. |

Response (`AddReplicationPeerResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DomainArn` | string | body | length 1..512; pattern `^arn:aws[a-z\-]*:[a-z]+:[a-z0-9\-]+:[0-9]+:domain\/[a-z0-9\-]+$` | The Amazon Resource Name (ARN) of the domain that is now replicating to the peer. |
| `Status` | [ReplicationStatus](shapes-2.md#replicationstatus) | body |  | The state of the replication relationship. This is `PENDING_SETUP` immediately after the request is accepted. |

Errors: [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceAlreadyExistsException`](shapes-2.md#resourcealreadyexistsexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `AddTags`

- Attaches tags to an existing Amazon OpenSearch Service domain, data source, or application.<br>Tags are a set of case-sensitive key-value pairs. A domain, data source, or application can have up to 10 tags. For more information, see [Tagging Amazon OpenSearch Service resources](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/managedomains-awsresourcetagging.html).
- HTTP: `POST /2021-01-01/tags` (success 200)
- CLI: `aws opensearch add-tags`
- boto3: `add_tags` (client `opensearch`)
- IAM actions: `es:AddTags`

Request (`AddTagsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ARN` | string | body | yes | length 20..2048; pattern `.*` | Amazon Resource Name (ARN) for the OpenSearch Service domain, data source, or application to which you want to attach resource tags. |
| `TagList` | list<[Tag](shapes-2.md#tag)> | body | yes |  | List of resource tags. |

Response: none

Errors: [`BaseException`](shapes-1.md#baseexception), [`InternalException`](shapes-1.md#internalexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ValidationException`](shapes-3.md#validationexception)

### `AssociatePackage`

- Associates a package with an Amazon OpenSearch Service domain. For more information, see [Custom packages for Amazon OpenSearch Service](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/custom-packages.html).
- HTTP: `POST /2021-01-01/packages/associate/{PackageID}/{DomainName}` (success 200)
- CLI: `aws opensearch associate-package`
- boto3: `associate_package` (client `opensearch`)
- IAM actions: `es:AssociatePackage`, `iam:PassRole`

Request (`AssociatePackageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PackageID` | string | uri | yes | pattern `^([FG][0-9]+)$\|^(pkg-[a-f0-9]+)$` | Internal ID of the package to associate with a domain. Use `DescribePackages` to find this value. |
| `DomainName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | Name of the domain to associate the package with. |
| `PrerequisitePackageIDList` | list<string> | body | no |  | A list of package IDs that must be associated with the domain before the package specified in the request can be associated. |
| `AssociationConfiguration` | [PackageAssociationConfiguration](shapes-2.md#packageassociationconfiguration) | body | no |  | The configuration for associating a package with an Amazon OpenSearch Service domain. |

Response (`AssociatePackageResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DomainPackageDetails` | [DomainPackageDetails](shapes-2.md#domainpackagedetails) | body |  | Information about a package that is associated with a domain. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BaseException`](shapes-1.md#baseexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `AssociatePackages`

- Operation in the Amazon OpenSearch Service API for associating multiple packages with a domain simultaneously.
- HTTP: `POST /2021-01-01/packages/associateMultiple` (success 200)
- CLI: `aws opensearch associate-packages`
- boto3: `associate_packages` (client `opensearch`)
- IAM actions: `es:AssociatePackages`

Request (`AssociatePackagesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PackageList` | list<[PackageDetailsForAssociation](shapes-2.md#packagedetailsforassociation)> | body | yes |  | A list of packages and their prerequisites to be associated with a domain. |
| `DomainName` | string | body | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` |  |

Response (`AssociatePackagesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DomainPackageDetailsList` | list<[DomainPackageDetails](shapes-2.md#domainpackagedetails)> | body |  | List of information about packages that are associated with a domain. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`ConflictException`](shapes-1.md#conflictexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `AttachDataSource`

- Attaches a data source to an OpenSearch application. The data source must be an Amazon OpenSearch Service domain. If both the application and the data source are active, the attachment completes immediately with a status of `ATTACHED`. Otherwise, the operation returns `PENDING` and completes the attachment automatically once both become active. If the attachment cannot be completed, its status becomes `FAILED`. This operation is idempotent: If the data source is already attached or pending, the operation returns the existing attachment.
- HTTP: `POST /2021-01-01/opensearch/application/{id}/attachDataSource` (success 200)
- CLI: `aws opensearch attach-data-source`
- boto3: `attach_data_source` (client `opensearch`)
- IAM actions: `es:AttachDataSource`

Request (`AttachDataSourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | uri | yes | pattern `^[a-z0-9]{3,30}$` | The unique identifier or name of the OpenSearch application to attach the data source to. This is the same identifier used with `UpdateApplication`, `GetApplication`, and `DeleteApplication`. |
| `dataSourceArn` | string | body | yes | length 20..2048; pattern `.*` |  |
| `workspaceId` | string | body | no |  | The identifier of an existing workspace to update with the new data source. Mutually exclusive with `workspaceConfiguration`. |
| `workspaceConfiguration` | [WorkspaceConfigurationInput](shapes-3.md#workspaceconfigurationinput) | body | no |  | Configuration for creating a new workspace during the attachment. If specified, a workspace is created and linked to the data source after the attachment completes. Mutually exclusive with `workspaceId`. |
| `clientToken` | string | body | no | length 1..64 | A unique, case-sensitive identifier to ensure idempotency of the request. If you retry a request with the same client token and the same parameters, the retry succeeds without performing any further actions. |

Response (`AttachDataSourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `attachmentId` | string | body |  | The unique identifier assigned to the data source attachment. |
| `id` | string | body | pattern `^[a-z0-9]{3,30}$` | The unique identifier of the OpenSearch application. |
| `arn` | string | body | length 20..2048; pattern `.*` |  |
| `dataSourceArn` | string | body | length 20..2048; pattern `.*` |  |
| `status` | [DataSourceAttachmentStatus](shapes-1.md#datasourceattachmentstatus) | body |  | The status of the data source attachment. Valid values are `PENDING` (waiting for resources to become active), `ATTACHED` (successfully attached), and `FAILED` (attachment timed out or encountered a non-retryable error). |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `AuthorizeVpcEndpointAccess`

- Provides access to an Amazon OpenSearch Service domain through the use of an interface VPC endpoint.
- HTTP: `POST /2021-01-01/opensearch/domain/{DomainName}/authorizeVpcEndpointAccess` (success 200)
- CLI: `aws opensearch authorize-vpc-endpoint-access`
- boto3: `authorize_vpc_endpoint_access` (client `opensearch`)
- IAM actions: `es:AuthorizeVpcEndpointAccess`

Request (`AuthorizeVpcEndpointAccessRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the OpenSearch Service domain to provide access to. |
| `Account` | string | body | no | pattern `^[0-9]+$` | The Amazon Web Services account ID to grant access to. |
| `Service` | [AWSServicePrincipal](shapes-1.md#awsserviceprincipal) | body | no |  | The Amazon Web Services service SP to grant access to. |
| `ServiceOptions` | [ServiceOptions](shapes-2.md#serviceoptions) | body | no |  | The options for the service, including the supported Regions for the endpoint access. |

Response (`AuthorizeVpcEndpointAccessResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AuthorizedPrincipal` | [AuthorizedPrincipal](shapes-2.md#authorizedprincipal) | body |  | Information about the Amazon Web Services account or service that was provided access to the domain. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `CancelDomainConfigChange`

- Cancels a pending configuration change on an Amazon OpenSearch Service domain.
- HTTP: `POST /2021-01-01/opensearch/domain/{DomainName}/config/cancel` (success 200)
- CLI: `aws opensearch cancel-domain-config-change`
- boto3: `cancel_domain_config_change` (client `opensearch`)
- IAM actions: `es:CancelDomainConfigChange`

Request (`CancelDomainConfigChangeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` |  |
| `DryRun` | boolean | body | no |  | When set to `True`, returns the list of change IDs and properties that will be cancelled without actually cancelling the change. |

Response (`CancelDomainConfigChangeResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CancelledChangeIds` | list<string> | body |  | The unique identifiers of the changes that were cancelled. |
| `CancelledChangeProperties` | list<[CancelledChangeProperty](shapes-1.md#cancelledchangeproperty)> | body |  | The domain change properties that were cancelled. |
| `DryRun` | boolean | body |  | Whether or not the request was a dry run. If `True`, the changes were not actually cancelled. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `CancelServiceSoftwareUpdate`

- Cancels a scheduled service software update for an Amazon OpenSearch Service domain. You can only perform this operation before the `AutomatedUpdateDate` and when the domain's `UpdateStatus` is `PENDING_UPDATE`. For more information, see [Service software updates in Amazon OpenSearch Service](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/service-software.html).
- HTTP: `POST /2021-01-01/opensearch/serviceSoftwareUpdate/cancel` (success 200)
- CLI: `aws opensearch cancel-service-software-update`
- boto3: `cancel_service_software_update` (client `opensearch`)
- IAM actions: `es:CancelElasticsearchServiceSoftwareUpdate`, `es:CancelServiceSoftwareUpdate`

Request (`CancelServiceSoftwareUpdateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | body | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | Name of the OpenSearch Service domain that you want to cancel the service software update on. |

Response (`CancelServiceSoftwareUpdateResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ServiceSoftwareOptions` | [ServiceSoftwareOptions](shapes-2.md#servicesoftwareoptions) | body |  | Container for the state of your domain relative to the latest service software. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `CompareDomainConfiguration`

- Compares the metadata of two domains and reports where they differ. Use this operation to check that a secondary domain is configured consistently with its primary before you rely on it, because replication copies index data but does not copy domain metadata such as index templates, ingest pipelines, or security roles.<br>You choose which categories to compare. The response reports, for each category, how many items match, how many exist on only one domain, and which fields diverge.
- HTTP: `POST /2021-01-01/opensearch/compareDomainConfiguration` (success 200)
- CLI: `aws opensearch compare-domain-configuration`
- boto3: `compare_domain_configuration` (client `opensearch`)
- IAM actions: `es:CompareDomainConfiguration`
- Read-only

Request (`CompareDomainConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SourceDomainArn` | string | body | yes | length 1..512; pattern `^arn:aws[a-z\-]*:[a-z]+:[a-z0-9\-]+:[0-9]+:domain\/[a-z0-9\-]+$` | The Amazon Resource Name (ARN) of the domain to compare from. |
| `TargetDomainArn` | string | body | yes | length 1..512; pattern `^arn:aws[a-z\-]*:[a-z]+:[a-z0-9\-]+:[0-9]+:domain\/[a-z0-9\-]+$` | The Amazon Resource Name (ARN) of the domain to compare against. |
| `Categories` | list<string> | body | yes | length 1..20 | The metadata categories to compare. At least one is required, and only the categories you name are read and returned.<br>- `aliases`<br>- `alerting_monitors`<br>- `cluster_settings`<br>- `component_templates`<br>- `ingest_pipelines`<br>- `ism_policies` — index state management policies<br>- `security_action_groups`<br>- `security_internal_users`<br>- `security_role_mappings`<br>- `security_roles`<br>- `templates` — index templates<br>The set of categories grows over time, so this list is not fixed. A category the service does not recognise is rejected with the supported categories named in the error message. |

Response (`CompareDomainConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SourceDomainArn` | string | body | length 1..512; pattern `^arn:aws[a-z\-]*:[a-z]+:[a-z0-9\-]+:[0-9]+:domain\/[a-z0-9\-]+$` | The Amazon Resource Name (ARN) of the domain that was compared from. |
| `TargetDomainArn` | string | body | length 1..512; pattern `^arn:aws[a-z\-]*:[a-z]+:[a-z0-9\-]+:[0-9]+:domain\/[a-z0-9\-]+$` | The Amazon Resource Name (ARN) of the domain that was compared against. |
| `Categories` | map<string, [CategoryDiffResult](shapes-1.md#categorydiffresult)> | body | length 0..20 | The comparison result for each category you requested, keyed by category name. |

Errors: [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateApplication`

- Creates an OpenSearch UI application. For more information, see [Using the OpenSearch user interface in Amazon OpenSearch Service](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/application.html).
- HTTP: `POST /2021-01-01/opensearch/application` (success 200)
- CLI: `aws opensearch create-application`
- boto3: `create_application` (client `opensearch`)
- IAM actions: `es:AddTags`, `es:CreateApplication`, `iam:PassRole`

Request (`CreateApplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientToken` | string | body | no | length 1..64 | Unique, case-sensitive identifier to ensure idempotency of the request. |
| `name` | string | body | yes | length 3..30; pattern `^[a-z][a-z0-9\-]+$` | The unique name of the OpenSearch application. Names must be unique within an Amazon Web Services Region for each account. |
| `dataSources` | list<[DataSource](shapes-1.md#datasource)> | body | no |  | The data sources to link to the OpenSearch application. |
| `iamIdentityCenterOptions` | [IamIdentityCenterOptionsInput](shapes-1.md#iamidentitycenteroptionsinput) | body | no |  | Configuration settings for integrating Amazon Web Services IAM Identity Center with the OpenSearch application. |
| `appConfigs` | list<[AppConfig](shapes-1.md#appconfig)> | body | no | length 0..200 | Configuration settings for the OpenSearch application, including administrative options. |
| `tagList` | list<[Tag](shapes-2.md#tag)> | body | no |  |  |
| `kmsKeyArn` | string | body | no | length 20..2048; pattern `^arn:aws[a-zA-Z-]*:kms:[a-z0-9-]+:[0-9]{12}:key/[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The Amazon Resource Name (ARN) of the KMS key used to encrypt the application's data at rest. If provided, the application uses your customer-managed key for encryption. If omitted, the application uses an AWS-managed key. The KMS key must be in the same region as the application. |

Response (`CreateApplicationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^[a-z0-9]{3,30}$` | The unique identifier assigned to the OpenSearch application. |
| `name` | string | body | length 3..30; pattern `^[a-z][a-z0-9\-]+$` | The name of the OpenSearch application. |
| `arn` | string | body | length 20..2048; pattern `.*` |  |
| `dataSources` | list<[DataSource](shapes-1.md#datasource)> | body |  | The data sources linked to the OpenSearch application. |
| `iamIdentityCenterOptions` | [IamIdentityCenterOptions](shapes-1.md#iamidentitycenteroptions) | body |  | The IAM Identity Center settings configured for the OpenSearch application. |
| `appConfigs` | list<[AppConfig](shapes-1.md#appconfig)> | body | length 0..200 | Configuration settings for the OpenSearch application, including administrative options. |
| `tagList` | list<[Tag](shapes-2.md#tag)> | body |  |  |
| `createdAt` | timestamp | body |  | The timestamp indicating when the OpenSearch application was created. |
| `kmsKeyArn` | string | body | length 20..2048; pattern `^arn:aws[a-zA-Z-]*:kms:[a-z0-9-]+:[0-9]{12}:key/[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The Amazon Resource Name (ARN) of the KMS key used to encrypt the application's data at rest. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BaseException`](shapes-1.md#baseexception), [`ConflictException`](shapes-1.md#conflictexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateDomain`

- Creates an Amazon OpenSearch Service domain. For more information, see [Creating and managing Amazon OpenSearch Service domains](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/createupdatedomains.html).
- HTTP: `POST /2021-01-01/opensearch/domain` (success 200)
- CLI: `aws opensearch create-domain`
- boto3: `create_domain` (client `opensearch`)
- IAM actions: `es:AddTags`, `es:CreateDomain`, `es:CreateElasticsearchDomain`, `iam:PassRole`

Request (`CreateDomainRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | body | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | Name of the OpenSearch Service domain to create. Domain names are unique across the domains owned by an account within an Amazon Web Services Region. |
| `EngineVersion` | string | body | no | length 14..18; pattern `^Elasticsearch_[0-9]{1}\.[0-9]{1,2}$\|^OpenSearch_[0-9]{1,2}\.[0-9]{1,2}$` | String of format Elasticsearch_X.Y or OpenSearch_X.Y to specify the engine version for the OpenSearch Service domain. For example, `OpenSearch_1.0` or `Elasticsearch_7.9`. For more information, see [Creating and managing Amazon OpenSearch Service domains](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/createupdatedomains.html#createdomains). |
| `ClusterConfig` | [ClusterConfig](shapes-3.md#clusterconfig) | body | no |  | Container for the cluster configuration of a domain. |
| `EBSOptions` | [EBSOptions](shapes-3.md#ebsoptions) | body | no |  | Container for the parameters required to enable EBS-based storage for an OpenSearch Service domain. |
| `AccessPolicies` | string | body | no | length 0..102400; pattern `.*` | Identity and Access Management (IAM) policy document specifying the access policies for the new domain. |
| `IPAddressType` | [IPAddressType](shapes-1.md#ipaddresstype) | body | no |  | Specify either dual stack or IPv4 as your IP address type. Dual stack allows you to share domain resources across IPv4 and IPv6 address types, and is the recommended option. If you set your IP address type to dual stack, you can't change your address type later. |
| `SnapshotOptions` | [SnapshotOptions](shapes-2.md#snapshotoptions) | body | no |  | DEPRECATED. Container for the parameters required to configure automated snapshots of domain indexes. |
| `VPCOptions` | [VPCOptions](shapes-3.md#vpcoptions) | body | no |  | Container for the values required to configure VPC access domains. If you don't specify these values, OpenSearch Service creates the domain with a public endpoint. For more information, see [Launching your Amazon OpenSearch Service domains using a VPC](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/vpc.html). |
| `CognitoOptions` | [CognitoOptions](shapes-1.md#cognitooptions) | body | no |  | Key-value pairs to configure Amazon Cognito authentication. For more information, see [Configuring Amazon Cognito authentication for OpenSearch Dashboards](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/cognito-auth.html). |
| `EncryptionAtRestOptions` | [EncryptionAtRestOptions](shapes-1.md#encryptionatrestoptions) | body | no |  | Key-value pairs to enable encryption at rest. |
| `NodeToNodeEncryptionOptions` | [NodeToNodeEncryptionOptions](shapes-1.md#nodetonodeencryptionoptions) | body | no |  | Enables node-to-node encryption. |
| `AdvancedOptions` | map<string, string> | body | no |  | Key-value pairs to specify advanced configuration options. The following key-value pairs are supported:<br>- `"rest.action.multi.allow_explicit_index": "true" \| "false"` - Note the use of a string rather than a boolean. Specifies whether explicit references to indexes are allowed inside the body of HTTP requests. If you want to configure access policies for domain sub-resources, such as specific indexes and domain APIs, you must disable this property. Default is true.<br>- `"indices.fielddata.cache.size": "80"` - Note the use of a string rather than a boolean. Specifies the percentage of heap space allocated to field data. Default is unbounded.<br>- `"indices.query.bool.max_clause_count": "1024"` - Note the use of a string rather than a boolean. Specifies the maximum number of clauses allowed in a Lucene boolean query. Default is 1,024. Queries with more than the permitted number of clauses result in a `TooManyClauses` error.<br>- `"override_main_response_version": "true" \| "false"` - Note the use of a string rather than a boolean. Specifies whether the domain reports its version as 7.10 to allow Elasticsearch OSS clients and plugins to continue working with it. Default is false when creating a domain and true when upgrading a domain.<br>For more information, see [Advanced cluster parameters](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/createupdatedomains.html#createdomain-configure-advanced-options). |
| `LogPublishingOptions` | map<[LogType](shapes-1.md#logtype), [LogPublishingOption](shapes-1.md#logpublishingoption)> | body | no |  | Key-value pairs to configure log publishing. |
| `CatalogOptions` | [CatalogOptions](shapes-2.md#catalogoptions) | body | no |  | Options for publishing the domain's data to a data catalog, such as a service-managed Amazon S3 Tables catalog. |
| `DomainEndpointOptions` | [DomainEndpointOptions](shapes-2.md#domainendpointoptions) | body | no |  | Additional options for the domain endpoint, such as whether to require HTTPS for all traffic. |
| `AdvancedSecurityOptions` | [AdvancedSecurityOptionsInput](shapes-2.md#advancedsecurityoptionsinput) | body | no |  | Options for fine-grained access control. |
| `IdentityCenterOptions` | [IdentityCenterOptionsInput](shapes-2.md#identitycenteroptionsinput) | body | no |  | Configuration options for enabling and managing IAM Identity Center integration within a domain. |
| `TagList` | list<[Tag](shapes-2.md#tag)> | body | no |  | List of tags to add to the domain upon creation. |
| `AutoTuneOptions` | [AutoTuneOptionsInput](shapes-2.md#autotuneoptionsinput) | body | no |  | Options for Auto-Tune. |
| `OffPeakWindowOptions` | [OffPeakWindowOptions](shapes-3.md#offpeakwindowoptions) | body | no |  | Specifies a daily 10-hour time block during which OpenSearch Service can perform configuration changes on the domain, including service software updates and Auto-Tune enhancements that require a blue/green deployment. If no options are specified, the default start time of 10:00 P.M. local time (for the Region that the domain is created in) is used. |
| `SoftwareUpdateOptions` | [SoftwareUpdateOptions](shapes-2.md#softwareupdateoptions) | body | no |  | Software update options for the domain. |
| `AIMLOptions` | [AIMLOptionsInput](shapes-2.md#aimloptionsinput) | body | no |  | Options for all machine learning features for the specified domain. |
| `DeploymentStrategyOptions` | [DeploymentStrategyOptions](shapes-1.md#deploymentstrategyoptions) | body | no |  | Specifies the deployment strategy options for the domain. |
| `AutomatedSnapshotPauseOptions` | [AutomatedSnapshotPauseRequestOptions](shapes-1.md#automatedsnapshotpauserequestoptions) | body | no |  | Specifies the automated snapshot pause options for the domain.<br>Important:<br>Suspending snapshots reduces data protection. You cannot restore your domain to points in time when snapshots are suspended. Use this feature only for short-term operational needs such as migrations or maintenance windows.<br>Maximum suspension duration: 3 days. |
| `UseCase` | [DomainUseCase](shapes-1.md#domainusecase) | body | no |  | The primary use case for the domain. For valid values, see `DomainUseCase`. |
| `EngineMode` | [EngineMode](shapes-1.md#enginemode) | body | no |  | The engine mode for the domain. For valid values and requirements, see `EngineMode`. |

Response (`CreateDomainResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DomainStatus` | [DomainStatus](shapes-3.md#domainstatus) | body |  | The status of the newly created domain. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`InvalidTypeException`](shapes-1.md#invalidtypeexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceAlreadyExistsException`](shapes-2.md#resourcealreadyexistsexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateIndex`

- Creates an OpenSearch index with optional automatic semantic enrichment for specified text fields. Automatic semantic enrichment enables semantic search capabilities without requiring machine learning expertise, improving search relevance by up to 20% by understanding search intent and contextual meaning beyond keyword matching. The semantic enrichment process has zero impact on search latency as sparse encodings are stored directly within the index during indexing. For more information, see [Automatic semantic enrichment](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/opensearch-semantic-enrichment.html).
- HTTP: `POST /2021-01-01/opensearch/domain/{DomainName}/index` (success 200)
- CLI: `aws opensearch create-index`
- boto3: `create_index` (client `opensearch`)
- IAM actions: `es:CreateIndex`

Request (`CreateIndexRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` |  |
| `IndexName` | string | body | yes | length 1..255; pattern `^(?!\.\.?$)[^_ ,:"+/*\\\|?#><A-Z-][^ ,:"+/*\\\|?#><A-Z]*$` | The name of the index to create. Must be between 1 and 255 characters and follow OpenSearch naming conventions. |
| `IndexSchema` | document | body | yes |  | The JSON schema defining index mappings, settings, and semantic enrichment configuration. The schema specifies which text fields should be automatically enriched for semantic search capabilities and includes OpenSearch index configuration parameters. |

Response (`CreateIndexResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | [IndexStatus](shapes-1.md#indexstatus) | body |  | The status of the index creation operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DependencyFailureException`](shapes-1.md#dependencyfailureexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceAlreadyExistsException`](shapes-2.md#resourcealreadyexistsexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateOutboundConnection`

- Creates a new cross-cluster search connection from a source Amazon OpenSearch Service domain to a destination domain. For more information, see [Cross-cluster search for Amazon OpenSearch Service](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/cross-cluster-search.html).
- HTTP: `POST /2021-01-01/opensearch/cc/outboundConnection` (success 200)
- CLI: `aws opensearch create-outbound-connection`
- boto3: `create_outbound_connection` (client `opensearch`)
- IAM actions: `es:CreateOutboundConnection`, `es:CreateOutboundCrossClusterSearchConnection`

Request (`CreateOutboundConnectionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `LocalDomainInfo` | [DomainInformationContainer](shapes-1.md#domaininformationcontainer) | body | yes |  | Name and Region of the source (local) domain. |
| `RemoteDomainInfo` | [DomainInformationContainer](shapes-1.md#domaininformationcontainer) | body | yes |  | Name and Region of the destination (remote) domain. |
| `ConnectionAlias` | string | body | yes | length 2..100; pattern `^[a-zA-Z][a-zA-Z0-9\-\_]+$` | Name of the connection. |
| `ConnectionMode` | [ConnectionMode](shapes-1.md#connectionmode) | body | no |  | The connection mode. |
| `ConnectionProperties` | [ConnectionProperties](shapes-2.md#connectionproperties) | body | no |  | The `ConnectionProperties` for the outbound connection. |

Response (`CreateOutboundConnectionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `LocalDomainInfo` | [DomainInformationContainer](shapes-1.md#domaininformationcontainer) | body |  | Information about the source (local) domain. |
| `RemoteDomainInfo` | [DomainInformationContainer](shapes-1.md#domaininformationcontainer) | body |  | Information about the destination (remote) domain. |
| `ConnectionAlias` | string | body | length 2..100; pattern `^[a-zA-Z][a-zA-Z0-9\-\_]+$` | Name of the connection. |
| `ConnectionStatus` | [OutboundConnectionStatus](shapes-2.md#outboundconnectionstatus) | body |  | The status of the connection. |
| `ConnectionId` | string | body | length 10..256; pattern `^[a-z][a-z0-9\-]+$` | The unique identifier for the created outbound connection, which is used for subsequent operations on the connection. |
| `ConnectionMode` | [ConnectionMode](shapes-1.md#connectionmode) | body |  | The connection mode. |
| `ConnectionProperties` | [ConnectionProperties](shapes-2.md#connectionproperties) | body |  | The `ConnectionProperties` for the newly created connection. |

Errors: [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceAlreadyExistsException`](shapes-2.md#resourcealreadyexistsexception)

### `CreatePackage`

- Creates a package for use with Amazon OpenSearch Service domains. For more information, see [Custom packages for Amazon OpenSearch Service](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/custom-packages.html).
- HTTP: `POST /2021-01-01/packages` (success 200)
- CLI: `aws opensearch create-package`
- boto3: `create_package` (client `opensearch`)
- IAM actions: `es:CreatePackage`

Request (`CreatePackageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PackageName` | string | body | yes | length 3..256; pattern `^[a-z][a-z0-9\-]+$` | Unique name for the package. |
| `PackageType` | [PackageType](shapes-2.md#packagetype) | body | yes |  | The type of package. |
| `PackageDescription` | string | body | no | length 0..1024 | Description of the package. |
| `PackageSource` | [PackageSource](shapes-2.md#packagesource) | body | yes |  | The Amazon S3 location from which to import the package. |
| `PackageConfiguration` | [PackageConfiguration](shapes-2.md#packageconfiguration) | body | no |  | The configuration parameters for the package being created. |
| `EngineVersion` | string | body | no | pattern `^Elasticsearch_[0-9]{1}\.[0-9]{1,2}$\|^OpenSearch_[0-9]{1,2}\.[0-9]{1,2}$` | The version of the Amazon OpenSearch Service engine for which is compatible with the package. This can only be specified for package type `ZIP-PLUGIN` |
| `PackageVendingOptions` | [PackageVendingOptions](shapes-2.md#packagevendingoptions) | body | no |  | The vending options for the package being created. They determine if the package can be vended to other users. |
| `PackageEncryptionOptions` | [PackageEncryptionOptions](shapes-2.md#packageencryptionoptions) | body | no |  | The encryption parameters for the package being created. |

Response (`CreatePackageResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `PackageDetails` | [PackageDetails](shapes-2.md#packagedetails) | body |  | Basic information about an OpenSearch Service package. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BaseException`](shapes-1.md#baseexception), [`InternalException`](shapes-1.md#internalexception), [`InvalidTypeException`](shapes-1.md#invalidtypeexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceAlreadyExistsException`](shapes-2.md#resourcealreadyexistsexception), [`ValidationException`](shapes-3.md#validationexception)

### `CreateVpcEndpoint`

- Creates an Amazon OpenSearch Service-managed VPC endpoint.
- HTTP: `POST /2021-01-01/opensearch/vpcEndpoints` (success 200)
- CLI: `aws opensearch create-vpc-endpoint`
- boto3: `create_vpc_endpoint` (client `opensearch`)
- IAM actions: `es:CreateVpcEndpoint`

Request (`CreateVpcEndpointRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainArn` | string | body | yes | length 1..512; pattern `^arn:aws[a-z\-]*:[a-z]+:[a-z0-9\-]+:[0-9]+:domain\/[a-z0-9\-]+$` | The Amazon Resource Name (ARN) of the domain to create the endpoint for. |
| `VpcOptions` | [VPCOptions](shapes-3.md#vpcoptions) | body | yes |  | Options to specify the subnets and security groups for the endpoint. |
| `ClientToken` | string | body | no | length 1..64 | Unique, case-sensitive identifier to ensure idempotency of the request. |

Response (`CreateVpcEndpointResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `VpcEndpoint` | [VpcEndpoint](shapes-3.md#vpcendpoint) | body |  | Information about the newly created VPC endpoint. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`ConflictException`](shapes-1.md#conflictexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteApplication`

- Deletes a specified OpenSearch application.
- HTTP: `DELETE /2021-01-01/opensearch/application/{id}` (success 200)
- CLI: `aws opensearch delete-application`
- boto3: `delete_application` (client `opensearch`)
- IAM actions: `es:DeleteApplication`

Request (`DeleteApplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | uri | yes | pattern `^[a-z0-9]{3,30}$` | The unique identifier of the OpenSearch application to delete. |

Response (`DeleteApplicationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BaseException`](shapes-1.md#baseexception), [`ConflictException`](shapes-1.md#conflictexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteDataSource`

- Deletes a direct-query data source. For more information, see [Deleting an Amazon OpenSearch Service data source with Amazon S3](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/direct-query-s3-delete.html).
- HTTP: `DELETE /2021-01-01/opensearch/domain/{DomainName}/dataSource/{Name}` (success 200)
- CLI: `aws opensearch delete-data-source`
- boto3: `delete_data_source` (client `opensearch`)
- IAM actions: `es:DeleteDataSource`

Request (`DeleteDataSourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the domain. |
| `Name` | string | uri | yes | length 3..80; pattern `^[a-z][a-z0-9_]+$` | The name of the data source to delete. |

Response (`DeleteDataSourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | body |  | A message associated with deletion of the data source. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`DependencyFailureException`](shapes-1.md#dependencyfailureexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteDirectQueryDataSource`

- Deletes a previously configured direct query data source from Amazon OpenSearch Service.
- HTTP: `DELETE /2021-01-01/opensearch/directQueryDataSource/{DataSourceName}` (success 200)
- CLI: `aws opensearch delete-direct-query-data-source`
- boto3: `delete_direct_query_data_source` (client `opensearch`)
- IAM actions: `es:DeleteDirectQueryDataSource`

Request (`DeleteDirectQueryDataSourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DataSourceName` | string | uri | yes | length 3..80; pattern `^[a-z][a-z0-9_]+$` | A unique, user-defined label to identify the data source within your OpenSearch Service environment. |

Response: none

Errors: [`BaseException`](shapes-1.md#baseexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteDomain`

- Deletes an Amazon OpenSearch Service domain and all of its data. You can't recover a domain after you delete it.
- HTTP: `DELETE /2021-01-01/opensearch/domain/{DomainName}` (success 200)
- CLI: `aws opensearch delete-domain`
- boto3: `delete_domain` (client `opensearch`)
- IAM actions: `es:DeleteDomain`, `es:DeleteElasticsearchDomain`

Request (`DeleteDomainRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the domain you want to permanently delete. |

Response (`DeleteDomainResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DomainStatus` | [DomainStatus](shapes-3.md#domainstatus) | body |  | The status of the domain being deleted. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteInboundConnection`

- Allows the destination Amazon OpenSearch Service domain owner to delete an existing inbound cross-cluster search connection. For more information, see [Cross-cluster search for Amazon OpenSearch Service](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/cross-cluster-search.html).
- HTTP: `DELETE /2021-01-01/opensearch/cc/inboundConnection/{ConnectionId}` (success 200)
- CLI: `aws opensearch delete-inbound-connection`
- boto3: `delete_inbound_connection` (client `opensearch`)
- IAM actions: `es:DeleteInboundConnection`

Request (`DeleteInboundConnectionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConnectionId` | string | uri | yes | length 10..256; pattern `^[a-z][a-z0-9\-]+$` | The ID of the inbound connection to permanently delete. |

Response (`DeleteInboundConnectionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Connection` | [InboundConnection](shapes-1.md#inboundconnection) | body |  | The deleted inbound connection. |

Errors: [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception)

### `DeleteIndex`

- Deletes an OpenSearch index. This operation permanently removes the index and cannot be undone.
- HTTP: `DELETE /2021-01-01/opensearch/domain/{DomainName}/index/{IndexName}` (success 200)
- CLI: `aws opensearch delete-index`
- boto3: `delete_index` (client `opensearch`)
- IAM actions: `es:DeleteIndex`

Request (`DeleteIndexRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` |  |
| `IndexName` | string | uri | yes | length 1..255; pattern `^(?!\.\.?$)[^_ ,:"+/*\\\|?#><A-Z-][^ ,:"+/*\\\|?#><A-Z]*$` | The name of the index to delete. |

Response (`DeleteIndexResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | [IndexStatus](shapes-1.md#indexstatus) | body |  | The status of the index deletion operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DependencyFailureException`](shapes-1.md#dependencyfailureexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteOutboundConnection`

- Allows the source Amazon OpenSearch Service domain owner to delete an existing outbound cross-cluster search connection. For more information, see [Cross-cluster search for Amazon OpenSearch Service](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/cross-cluster-search.html).
- HTTP: `DELETE /2021-01-01/opensearch/cc/outboundConnection/{ConnectionId}` (success 200)
- CLI: `aws opensearch delete-outbound-connection`
- boto3: `delete_outbound_connection` (client `opensearch`)
- IAM actions: `es:DeleteOutboundConnection`, `es:DeleteOutboundCrossClusterSearchConnection`

Request (`DeleteOutboundConnectionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConnectionId` | string | uri | yes | length 10..256; pattern `^[a-z][a-z0-9\-]+$` | The ID of the outbound connection you want to permanently delete. |

Response (`DeleteOutboundConnectionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Connection` | [OutboundConnection](shapes-2.md#outboundconnection) | body |  | The deleted inbound connection. |

Errors: [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception)

### `DeletePackage`

- Deletes an Amazon OpenSearch Service package. For more information, see [Custom packages for Amazon OpenSearch Service](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/custom-packages.html).
- HTTP: `DELETE /2021-01-01/packages/{PackageID}` (success 200)
- CLI: `aws opensearch delete-package`
- boto3: `delete_package` (client `opensearch`)
- IAM actions: `es:DeletePackage`

Request (`DeletePackageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PackageID` | string | uri | yes | pattern `^([FG][0-9]+)$\|^(pkg-[a-f0-9]+)$` | The internal ID of the package you want to delete. Use `DescribePackages` to find this value. |

Response (`DeletePackageResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `PackageDetails` | [PackageDetails](shapes-2.md#packagedetails) | body |  | Information about the deleted package. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BaseException`](shapes-1.md#baseexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `DeleteVpcEndpoint`

- Deletes an Amazon OpenSearch Service-managed interface VPC endpoint.
- HTTP: `DELETE /2021-01-01/opensearch/vpcEndpoints/{VpcEndpointId}` (success 200)
- CLI: `aws opensearch delete-vpc-endpoint`
- boto3: `delete_vpc_endpoint` (client `opensearch`)
- IAM actions: `es:DeleteVpcEndpoint`

Request (`DeleteVpcEndpointRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `VpcEndpointId` | string | uri | yes | length 5..256; pattern `^aos-[a-zA-Z0-9]*$` | The unique identifier of the endpoint. |

Response (`DeleteVpcEndpointResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `VpcEndpointSummary` | [VpcEndpointSummary](shapes-3.md#vpcendpointsummary) | body |  | Information about the deleted endpoint, including its current status (`DELETING` or `DELETE_FAILED`). |

Errors: [`BaseException`](shapes-1.md#baseexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception)

### `DeregisterCapability`

- Deregisters a capability from an OpenSearch UI application. This operation removes the capability and its associated configuration.
- HTTP: `DELETE /2021-01-01/opensearch/application/{applicationId}/capability/deregister/{capabilityName}` (success 200)
- CLI: `aws opensearch deregister-capability`
- boto3: `deregister_capability` (client `opensearch`)
- IAM actions: `es:DeregisterCapability`

Request (`DeregisterCapabilityRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | pattern `^[a-z0-9]{3,30}$` | The unique identifier of the OpenSearch UI application to deregister the capability from. |
| `capabilityName` | string | uri | yes | length 3..30; pattern `^[a-zA-Z0-9-]+$` | The name of the capability to deregister. |

Response (`DeregisterCapabilityResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | [CapabilityStatus](shapes-1.md#capabilitystatus) | body |  | The status of the deregistration operation. Returns `deleting` when the capability is being removed. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `DescribeDataSourceAttachment`

- Returns the current status and details of a specific data source attachment for an OpenSearch application. Throws a `ResourceNotFoundException` if no attachment record exists for the specified application and data source combination.
- HTTP: `POST /2021-01-01/opensearch/application/{id}/describeDataSourceAttachment` (success 200)
- CLI: `aws opensearch describe-data-source-attachment`
- boto3: `describe_data_source_attachment` (client `opensearch`)
- IAM actions: `es:DescribeDataSourceAttachment`

Request (`DescribeDataSourceAttachmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | uri | yes | pattern `^[a-z0-9]{3,30}$` | The unique identifier or name of the OpenSearch application. |
| `dataSourceArn` | string | body | yes | length 20..2048; pattern `.*` |  |

Response (`DescribeDataSourceAttachmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `attachmentId` | string | body |  | The unique identifier assigned to the data source attachment. |
| `id` | string | body | pattern `^[a-z0-9]{3,30}$` | The unique identifier of the OpenSearch application. |
| `arn` | string | body | length 20..2048; pattern `.*` |  |
| `dataSourceArn` | string | body | length 20..2048; pattern `.*` |  |
| `status` | [DataSourceAttachmentStatus](shapes-1.md#datasourceattachmentstatus) | body |  | The status of the data source attachment. Valid values are `PENDING`, `ATTACHED`, and `FAILED`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `DescribeDomain`

- Describes the domain configuration for the specified Amazon OpenSearch Service domain, including the domain ID, domain service endpoint, and domain ARN.
- HTTP: `GET /2021-01-01/opensearch/domain/{DomainName}` (success 200)
- CLI: `aws opensearch describe-domain`
- boto3: `describe_domain` (client `opensearch`)
- IAM actions: `es:DescribeDomain`, `es:DescribeElasticsearchDomain`

Request (`DescribeDomainRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the domain that you want information about. |

Response (`DescribeDomainResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DomainStatus` | [DomainStatus](shapes-3.md#domainstatus) | body |  | List that contains the status of each specified OpenSearch Service domain. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `DescribeDomainAutoTunes`

- Returns the list of optimizations that Auto-Tune has made to an Amazon OpenSearch Service domain. For more information, see [Auto-Tune for Amazon OpenSearch Service](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/auto-tune.html).
- HTTP: `GET /2021-01-01/opensearch/domain/{DomainName}/autoTunes` (success 200)
- CLI: `aws opensearch describe-domain-auto-tunes`
- boto3: `describe_domain_auto_tunes` (client `opensearch`)
- IAM actions: `es:DescribeDomainAutoTunes`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`DescribeDomainAutoTunesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | Name of the domain that you want Auto-Tune details about. |
| `MaxResults` | integer | query `maxResults` | no | range ..100; model default `0` | An optional parameter that specifies the maximum number of results to return. You can use `nextToken` to get the next page of results. |
| `NextToken` | string | query `nextToken` | no |  | If your initial `DescribeDomainAutoTunes` operation returns a `nextToken`, you can include the returned `nextToken` in subsequent `DescribeDomainAutoTunes` operations, which returns results in the next page. |

Response (`DescribeDomainAutoTunesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AutoTunes` | list<[AutoTune](shapes-2.md#autotune)> | body |  | The list of setting adjustments that Auto-Tune has made to the domain. |
| `NextToken` | string | body |  | When `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Send the request again using the returned token to retrieve the next page. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `DescribeDomainChangeProgress`

- Returns information about the current blue/green deployment happening on an Amazon OpenSearch Service domain. For more information, see [Making configuration changes in Amazon OpenSearch Service](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/managedomains-configuration-changes.html).
- HTTP: `GET /2021-01-01/opensearch/domain/{DomainName}/progress` (success 200)
- CLI: `aws opensearch describe-domain-change-progress`
- boto3: `describe_domain_change_progress` (client `opensearch`)
- IAM actions: `es:DescribeDomainChangeProgress`

Request (`DescribeDomainChangeProgressRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the domain to get progress information for. |
| `ChangeId` | string | query `changeid` | no | length 36..36; pattern `^\p{XDigit}{8}-\p{XDigit}{4}-\p{XDigit}{4}-\p{XDigit}{4}-\p{XDigit}{12}$` | The specific change ID for which you want to get progress information. If omitted, the request returns information about the most recent configuration change. |

Response (`DescribeDomainChangeProgressResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ChangeProgressStatus` | [ChangeProgressStatusDetails](shapes-3.md#changeprogressstatusdetails) | body |  | Container for information about the stages of a configuration change happening on a domain. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `DescribeDomainConfig`

- Returns the configuration of an Amazon OpenSearch Service domain.
- HTTP: `GET /2021-01-01/opensearch/domain/{DomainName}/config` (success 200)
- CLI: `aws opensearch describe-domain-config`
- boto3: `describe_domain_config` (client `opensearch`)
- IAM actions: `es:DescribeDomainConfig`, `es:DescribeElasticsearchDomainConfig`

Request (`DescribeDomainConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | Name of the OpenSearch Service domain configuration that you want to describe. |

Response (`DescribeDomainConfigResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DomainConfig` | [DomainConfig](shapes-3.md#domainconfig) | body |  | Container for the configuration of the OpenSearch Service domain. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `DescribeDomainHealth`

- Returns information about domain and node health, the standby Availability Zone, number of nodes per Availability Zone, and shard count per node.
- HTTP: `GET /2021-01-01/opensearch/domain/{DomainName}/health` (success 200)
- CLI: `aws opensearch describe-domain-health`
- boto3: `describe_domain_health` (client `opensearch`)
- IAM actions: `es:DescribeDomainHealth`

Request (`DescribeDomainHealthRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the domain. |

Response (`DescribeDomainHealthResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DomainState` | [DomainState](shapes-1.md#domainstate) | body |  | The current state of the domain.<br>- `Processing` - The domain has updates in progress.<br>- `Active` - Requested changes have been processed and deployed to the domain. |
| `AvailabilityZoneCount` | string | body | pattern `^((\d+)\|(NotAvailable))$` | The number of Availability Zones configured for the domain. If the service is unable to fetch this information, it will return `NotAvailable`. |
| `ActiveAvailabilityZoneCount` | string | body | pattern `^((\d+)\|(NotAvailable))$` | The number of active Availability Zones configured for the domain. If the service is unable to fetch this information, it will return `NotAvailable`. |
| `StandByAvailabilityZoneCount` | string | body | pattern `^((\d+)\|(NotAvailable))$` | The number of standby Availability Zones configured for the domain. If the service is unable to fetch this information, it will return `NotAvailable`. |
| `DataNodeCount` | string | body | pattern `^((\d+)\|(NotAvailable))$` | The number of data nodes configured for the domain. If the service is unable to fetch this information, it will return `NotAvailable`. |
| `DedicatedMaster` | boolean | body |  | A boolean that indicates if dedicated master nodes are activated for the domain. |
| `MasterEligibleNodeCount` | string | body | pattern `^((\d+)\|(NotAvailable))$` | The number of nodes that can be elected as a master node. If dedicated master nodes is turned on, this value is the number of dedicated master nodes configured for the domain. If the service is unable to fetch this information, it will return `NotAvailable`. |
| `WarmNodeCount` | string | body | pattern `^((\d+)\|(NotAvailable))$` | The number of warm nodes configured for the domain. |
| `MasterNode` | [MasterNodeStatus](shapes-1.md#masternodestatus) | body |  | Indicates whether the domain has an elected master node.<br>- Available - The domain has an elected master node.<br>- UnAvailable - The master node hasn't yet been elected, and a quorum to elect a new master node hasn't been reached. |
| `ClusterHealth` | [DomainHealth](shapes-1.md#domainhealth) | body |  | The current health status of your cluster.<br>- `Red` - At least one primary shard is not allocated to any node.<br>- `Yellow` - All primary shards are allocated to nodes, but some replicas aren’t.<br>- `Green` - All primary shards and their replicas are allocated to nodes.<br>- `NotAvailable` - Unable to retrieve cluster health. |
| `TotalShards` | string | body | pattern `^((\d+)\|(NotAvailable))$` | The total number of primary and replica shards for the domain. |
| `TotalUnAssignedShards` | string | body | pattern `^((\d+)\|(NotAvailable))$` | The total number of primary and replica shards not allocated to any of the nodes for the cluster. |
| `EnvironmentInformation` | list<[EnvironmentInfo](shapes-3.md#environmentinfo)> | body |  | A list of `EnvironmentInfo` for the domain. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `DescribeDomainNodes`

- Returns information about domain and nodes, including data nodes, master nodes, ultrawarm nodes, Availability Zone(s), standby nodes, node configurations, and node states.
- HTTP: `GET /2021-01-01/opensearch/domain/{DomainName}/nodes` (success 200)
- CLI: `aws opensearch describe-domain-nodes`
- boto3: `describe_domain_nodes` (client `opensearch`)
- IAM actions: `es:DescribeDomainNodes`

Request (`DescribeDomainNodesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the domain. |

Response (`DescribeDomainNodesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DomainNodesStatusList` | list<[DomainNodesStatus](shapes-3.md#domainnodesstatus)> | body |  | Contains nodes information list `DomainNodesStatusList` with details about the all nodes on the requested domain. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`DependencyFailureException`](shapes-1.md#dependencyfailureexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `DescribeDomainReplication`

- Describes the replication arrangement that a domain participates in, including the domain's role and the state of its relationship with each peer.<br>A domain that is not replicating is returned with an empty `Peers` list and no `Role`. Returns `ResourceNotFoundException` if the domain does not exist.
- HTTP: `GET /2021-01-01/opensearch/domain/{DomainName}/replication` (success 200)
- CLI: `aws opensearch describe-domain-replication`
- boto3: `describe_domain_replication` (client `opensearch`)
- IAM actions: `es:DescribeDomainReplication`
- Read-only

Request (`DescribeDomainReplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` |  |

Response (`DescribeDomainReplicationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DomainArn` | string | body | length 1..512; pattern `^arn:aws[a-z\-]*:[a-z]+:[a-z0-9\-]+:[0-9]+:domain\/[a-z0-9\-]+$` | The Amazon Resource Name (ARN) of the domain described. |
| `Role` | [ReplicationRole](shapes-2.md#replicationrole) | body |  | The domain's role in the arrangement, either `PRIMARY` or `SECONDARY`. Absent when the domain is not replicating. |
| `Peers` | list<[ReplicationPeer](shapes-2.md#replicationpeer)> | body |  | The domains that this domain replicates with. Each entry carries the state of that one relationship. Empty when the domain is not replicating. |

Errors: [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `DescribeDomains`

- Returns domain configuration information about the specified Amazon OpenSearch Service domains.
- HTTP: `POST /2021-01-01/opensearch/domain-info` (success 200)
- CLI: `aws opensearch describe-domains`
- boto3: `describe_domains` (client `opensearch`)
- IAM actions: `es:DescribeDomains`, `es:DescribeElasticsearchDomains`

Request (`DescribeDomainsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainNames` | list<string> | body | yes |  | Array of OpenSearch Service domain names that you want information about. You must specify at least one domain name. |

Response (`DescribeDomainsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DomainStatusList` | list<[DomainStatus](shapes-3.md#domainstatus)> | body |  | The status of the requested domains. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`InternalException`](shapes-1.md#internalexception), [`ValidationException`](shapes-3.md#validationexception)

### `DescribeDryRunProgress`

- Describes the progress of a pre-update dry run analysis on an Amazon OpenSearch Service domain. For more information, see [Determining whether a change will cause a blue/green deployment](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/managedomains-configuration-changes#dryrun).
- HTTP: `GET /2021-01-01/opensearch/domain/{DomainName}/dryRun` (success 200)
- CLI: `aws opensearch describe-dry-run-progress`
- boto3: `describe_dry_run_progress` (client `opensearch`)
- IAM actions: `es:DescribeDryRunProgress`

Request (`DescribeDryRunProgressRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the domain. |
| `DryRunId` | string | query `dryRunId` | no | length 36..36; pattern `^\p{XDigit}{8}-\p{XDigit}{4}-\p{XDigit}{4}-\p{XDigit}{4}-\p{XDigit}{12}$` | The unique identifier of the dry run. |
| `LoadDryRunConfig` | boolean | query `loadDryRunConfig` | no |  | Whether to include the configuration of the dry run in the response. The configuration specifies the updates that you're planning to make on the domain. |

Response (`DescribeDryRunProgressResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DryRunProgressStatus` | [DryRunProgressStatus](shapes-3.md#dryrunprogressstatus) | body |  | The current status of the dry run, including any validation errors. |
| `DryRunConfig` | [DomainStatus](shapes-3.md#domainstatus) | body |  | Details about the changes you're planning to make on the domain. |
| `DryRunResults` | [DryRunResults](shapes-1.md#dryrunresults) | body |  | The results of the dry run. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `DescribeInboundConnections`

- Lists all the inbound cross-cluster search connections for a destination (remote) Amazon OpenSearch Service domain. For more information, see [Cross-cluster search for Amazon OpenSearch Service](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/cross-cluster-search.html).
- HTTP: `POST /2021-01-01/opensearch/cc/inboundConnection/search` (success 200)
- CLI: `aws opensearch describe-inbound-connections`
- boto3: `describe_inbound_connections` (client `opensearch`)
- IAM actions: `es:DescribeInboundConnections`, `es:DescribeInboundCrossClusterSearchConnections`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`DescribeInboundConnectionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Filters` | list<[Filter](shapes-1.md#filter)> | body | no |  | A list of filters used to match properties for inbound cross-cluster connections. |
| `MaxResults` | integer | body | no | range ..100; model default `0` | An optional parameter that specifies the maximum number of results to return. You can use `nextToken` to get the next page of results. |
| `NextToken` | string | body | no |  | If your initial `DescribeInboundConnections` operation returns a `nextToken`, you can include the returned `nextToken` in subsequent `DescribeInboundConnections` operations, which returns results in the next page. |

Response (`DescribeInboundConnectionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Connections` | list<[InboundConnection](shapes-1.md#inboundconnection)> | body |  | List of inbound connections. |
| `NextToken` | string | body |  | When `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Send the request again using the returned token to retrieve the next page. |

Errors: [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InvalidPaginationTokenException`](shapes-1.md#invalidpaginationtokenexception)

### `DescribeInsightDetails`

- Describes the details of an existing insight for an Amazon OpenSearch Service domain. Returns detailed fields associated with the specified insight, such as text descriptions and metric data.
- HTTP: `POST /2021-01-01/opensearch/insight-details` (success 200)
- CLI: `aws opensearch describe-insight-details`
- boto3: `describe_insight_details` (client `opensearch`)
- IAM actions: `es:DescribeInsightDetails`

Request (`DescribeInsightDetailsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Entity` | [InsightEntity](shapes-1.md#insightentity) | body | yes |  | The entity for which to retrieve insight details. Specifies the type and value of the entity, such as a domain name or Amazon Web Services account ID. |
| `InsightId` | string | body | yes | length 36..36; pattern `^\p{XDigit}{8}-\p{XDigit}{4}-\p{XDigit}{4}-\p{XDigit}{4}-\p{XDigit}{12}$` | The unique identifier of the insight to describe. |
| `ShowHtmlContent` | boolean | body | no |  | Specifies whether to show response with HTML content in response or not. |

Response (`DescribeInsightDetailsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Fields` | list<[InsightField](shapes-1.md#insightfield)> | body |  | The list of fields that contain detailed information about the insight. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `DescribeInstanceTypeLimits`

- Describes the instance count, storage, and master node limits for a given OpenSearch or Elasticsearch version and instance type.
- HTTP: `GET /2021-01-01/opensearch/instanceTypeLimits/{EngineVersion}/{InstanceType}` (success 200)
- CLI: `aws opensearch describe-instance-type-limits`
- boto3: `describe_instance_type_limits` (client `opensearch`)
- IAM actions: `es:DescribeElasticsearchInstanceTypeLimits`, `es:DescribeInstanceTypeLimits`

Request (`DescribeInstanceTypeLimitsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | query `domainName` | no | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the domain. Only specify if you need the limits for an existing domain. |
| `InstanceType` | [OpenSearchPartitionInstanceType](shapes-2.md#opensearchpartitioninstancetype) | uri | yes |  | The OpenSearch Service instance type for which you need limit information. |
| `EngineVersion` | string | uri | yes | length 14..18; pattern `^Elasticsearch_[0-9]{1}\.[0-9]{1,2}$\|^OpenSearch_[0-9]{1,2}\.[0-9]{1,2}$` | Version of OpenSearch or Elasticsearch, in the format Elasticsearch_X.Y or OpenSearch_X.Y. Defaults to the latest version of OpenSearch. |

Response (`DescribeInstanceTypeLimitsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `LimitsByRole` | map<string, [Limits](shapes-2.md#limits)> | body |  | Map that contains all applicable instance type limits.`data` refers to data nodes.`master` refers to dedicated master nodes. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`InternalException`](shapes-1.md#internalexception), [`InvalidTypeException`](shapes-1.md#invalidtypeexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `DescribeOutboundConnections`

- Lists all the outbound cross-cluster connections for a local (source) Amazon OpenSearch Service domain. For more information, see [Cross-cluster search for Amazon OpenSearch Service](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/cross-cluster-search.html).
- HTTP: `POST /2021-01-01/opensearch/cc/outboundConnection/search` (success 200)
- CLI: `aws opensearch describe-outbound-connections`
- boto3: `describe_outbound_connections` (client `opensearch`)
- IAM actions: `es:DescribeOutboundConnections`, `es:DescribeOutboundCrossClusterSearchConnections`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`DescribeOutboundConnectionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Filters` | list<[Filter](shapes-1.md#filter)> | body | no |  | List of filter names and values that you can use for requests. |
| `MaxResults` | integer | body | no | range ..100; model default `0` | An optional parameter that specifies the maximum number of results to return. You can use `nextToken` to get the next page of results. |
| `NextToken` | string | body | no |  | If your initial `DescribeOutboundConnections` operation returns a `nextToken`, you can include the returned `nextToken` in subsequent `DescribeOutboundConnections` operations, which returns results in the next page. |

Response (`DescribeOutboundConnectionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Connections` | list<[OutboundConnection](shapes-2.md#outboundconnection)> | body |  | List of outbound connections that match the filter criteria. |
| `NextToken` | string | body |  | When `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Send the request again using the returned token to retrieve the next page. |

Errors: [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InvalidPaginationTokenException`](shapes-1.md#invalidpaginationtokenexception)

### `DescribePackages`

- Describes all packages available to OpenSearch Service. For more information, see [Custom packages for Amazon OpenSearch Service](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/custom-packages.html).
- HTTP: `POST /2021-01-01/packages/describe` (success 200)
- CLI: `aws opensearch describe-packages`
- boto3: `describe_packages` (client `opensearch`)
- IAM actions: `es:DescribePackages`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`DescribePackagesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Filters` | list<[DescribePackagesFilter](shapes-1.md#describepackagesfilter)> | body | no |  | Only returns packages that match the `DescribePackagesFilterList` values. |
| `MaxResults` | integer | body | no | range ..100; model default `0` | An optional parameter that specifies the maximum number of results to return. You can use `nextToken` to get the next page of results. |
| `NextToken` | string | body | no |  | If your initial `DescribePackageFilters` operation returns a `nextToken`, you can include the returned `nextToken` in subsequent `DescribePackageFilters` operations, which returns results in the next page. |

Response (`DescribePackagesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `PackageDetailsList` | list<[PackageDetails](shapes-2.md#packagedetails)> | body |  | Basic information about a package. |
| `NextToken` | string | body |  | When `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Send the request again using the returned token to retrieve the next page. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BaseException`](shapes-1.md#baseexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `DescribeReservedInstanceOfferings`

- Describes the available Amazon OpenSearch Service Reserved Instance offerings for a given Region. For more information, see [Reserved Instances in Amazon OpenSearch Service](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/ri.html).
- HTTP: `GET /2021-01-01/opensearch/reservedInstanceOfferings` (success 200)
- CLI: `aws opensearch describe-reserved-instance-offerings`
- boto3: `describe_reserved_instance_offerings` (client `opensearch`)
- IAM actions: `es:DescribeReservedElasticsearchInstanceOfferings`, `es:DescribeReservedInstanceOfferings`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`DescribeReservedInstanceOfferingsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ReservedInstanceOfferingId` | string | query `offeringId` | no | length 36..36; pattern `^\p{XDigit}{8}-\p{XDigit}{4}-\p{XDigit}{4}-\p{XDigit}{4}-\p{XDigit}{12}$` | The Reserved Instance identifier filter value. Use this parameter to show only the available instance types that match the specified reservation identifier. |
| `MaxResults` | integer | query `maxResults` | no | range ..100; model default `0` | An optional parameter that specifies the maximum number of results to return. You can use `nextToken` to get the next page of results. |
| `NextToken` | string | query `nextToken` | no |  | If your initial `DescribeReservedInstanceOfferings` operation returns a `nextToken`, you can include the returned `nextToken` in subsequent `DescribeReservedInstanceOfferings` operations, which returns results in the next page. |

Response (`DescribeReservedInstanceOfferingsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body |  | When `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Send the request again using the returned token to retrieve the next page. |
| `ReservedInstanceOfferings` | list<[ReservedInstanceOffering](shapes-2.md#reservedinstanceoffering)> | body |  | List of Reserved Instance offerings. |

Errors: [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `DescribeReservedInstances`

- Describes the Amazon OpenSearch Service instances that you have reserved in a given Region. For more information, see [Reserved Instances in Amazon OpenSearch Service](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/ri.html).
- HTTP: `GET /2021-01-01/opensearch/reservedInstances` (success 200)
- CLI: `aws opensearch describe-reserved-instances`
- boto3: `describe_reserved_instances` (client `opensearch`)
- IAM actions: `es:DescribeReservedElasticsearchInstances`, `es:DescribeReservedInstances`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`DescribeReservedInstancesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ReservedInstanceId` | string | query `reservationId` | no | length 36..36; pattern `^\p{XDigit}{8}-\p{XDigit}{4}-\p{XDigit}{4}-\p{XDigit}{4}-\p{XDigit}{12}$` | The reserved instance identifier filter value. Use this parameter to show only the reservation that matches the specified reserved OpenSearch instance ID. |
| `MaxResults` | integer | query `maxResults` | no | range ..100; model default `0` | An optional parameter that specifies the maximum number of results to return. You can use `nextToken` to get the next page of results. |
| `NextToken` | string | query `nextToken` | no |  | If your initial `DescribeReservedInstances` operation returns a `nextToken`, you can include the returned `nextToken` in subsequent `DescribeReservedInstances` operations, which returns results in the next page. |

Response (`DescribeReservedInstancesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body |  | When `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Send the request again using the returned token to retrieve the next page. |
| `ReservedInstances` | list<[ReservedInstance](shapes-2.md#reservedinstance)> | body |  | List of Reserved Instances in the current Region. |

Errors: [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `DescribeVpcEndpoints`

- Describes one or more Amazon OpenSearch Service-managed VPC endpoints.
- HTTP: `POST /2021-01-01/opensearch/vpcEndpoints/describe` (success 200)
- CLI: `aws opensearch describe-vpc-endpoints`
- boto3: `describe_vpc_endpoints` (client `opensearch`)
- IAM actions: `es:DescribeVpcEndpoints`

Request (`DescribeVpcEndpointsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `VpcEndpointIds` | list<string> | body | yes |  | The unique identifiers of the endpoints to get information about. |

Response (`DescribeVpcEndpointsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `VpcEndpoints` | list<[VpcEndpoint](shapes-3.md#vpcendpoint)> | body |  | Information about each requested VPC endpoint. |
| `VpcEndpointErrors` | list<[VpcEndpointError](shapes-3.md#vpcendpointerror)> | body |  | Any errors associated with the request. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ValidationException`](shapes-3.md#validationexception)

### `DetachDataSource`

- Removes a data source from an OpenSearch application. The application must be in the `ACTIVE` state. This operation removes the data source saved object from the application and deletes the attachment record. Throws a `ConflictException` if the specified data source has a `PENDING` attachment, and a `ResourceNotFoundException` if the data source is not currently attached to the application.
- HTTP: `POST /2021-01-01/opensearch/application/{id}/detachDataSource` (success 200)
- CLI: `aws opensearch detach-data-source`
- boto3: `detach_data_source` (client `opensearch`)
- IAM actions: `es:DetachDataSource`

Request (`DetachDataSourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | uri | yes | pattern `^[a-z0-9]{3,30}$` | The unique identifier or name of the OpenSearch application to detach the data source from. |
| `dataSourceArn` | string | body | yes | length 20..2048; pattern `.*` |  |

Response (`DetachDataSourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^[a-z0-9]{3,30}$` | The unique identifier of the OpenSearch application. |
| `arn` | string | body | length 20..2048; pattern `.*` |  |
| `dataSourceArn` | string | body | length 20..2048; pattern `.*` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `DissociatePackage`

- Removes a package from the specified Amazon OpenSearch Service domain. The package can't be in use with any OpenSearch index for the dissociation to succeed. The package is still available in OpenSearch Service for association later. For more information, see [Custom packages for Amazon OpenSearch Service](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/custom-packages.html).
- HTTP: `POST /2021-01-01/packages/dissociate/{PackageID}/{DomainName}` (success 200)
- CLI: `aws opensearch dissociate-package`
- boto3: `dissociate_package` (client `opensearch`)
- IAM actions: `es:DissociatePackage`

Request (`DissociatePackageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PackageID` | string | uri | yes | pattern `^([FG][0-9]+)$\|^(pkg-[a-f0-9]+)$` | Internal ID of the package to dissociate from the domain. Use `ListPackagesForDomain` to find this value. |
| `DomainName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | Name of the domain to dissociate the package from. |

Response (`DissociatePackageResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DomainPackageDetails` | [DomainPackageDetails](shapes-2.md#domainpackagedetails) | body |  | Information about a package that has been dissociated from the domain. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BaseException`](shapes-1.md#baseexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `DissociatePackages`

- Dissociates multiple packages from a domain simultaneously.
- HTTP: `POST /2021-01-01/packages/dissociateMultiple` (success 200)
- CLI: `aws opensearch dissociate-packages`
- boto3: `dissociate_packages` (client `opensearch`)
- IAM actions: `es:DissociatePackages`

Request (`DissociatePackagesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PackageList` | list<string> | body | yes |  | A list of package IDs to be dissociated from a domain. |
| `DomainName` | string | body | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` |  |

Response (`DissociatePackagesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DomainPackageDetailsList` | list<[DomainPackageDetails](shapes-2.md#domainpackagedetails)> | body |  | A list of package details for the packages that were dissociated from the domain. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`ConflictException`](shapes-1.md#conflictexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `FailoverReplication`

- Promotes a secondary domain to primary without coordinating with the current primary. Use this operation when the primary is unreachable and you cannot wait for it to recover.<br>Writes that had not yet replicated when the primary became unreachable are lost. You must set `AllowDataLoss` to acknowledge this. To promote a domain without losing writes, use the `SwitchoverReplication` operation instead.<br>Call this operation in the Region of the domain you want to promote.
- HTTP: `POST /2021-01-01/opensearch/domain/{DomainName}/replication/failover` (success 200)
- CLI: `aws opensearch failover-replication`
- boto3: `failover_replication` (client `opensearch`)
- IAM actions: `es:FailoverReplication`

Request (`FailoverReplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` |  |
| `PeerDomainArn` | string | body | yes | length 1..512; pattern `^arn:aws[a-z\-]*:[a-z]+:[a-z0-9\-]+:[0-9]+:domain\/[a-z0-9\-]+$` | The Amazon Resource Name (ARN) of the relationship's current primary. The request is rejected if this domain is no longer the peer of the domain you are calling. |
| `AllowDataLoss` | boolean | body | yes |  | Acknowledges that writes which had not yet replicated are lost. You must set this to `true`; the request is rejected otherwise. |

Response (`FailoverReplicationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DomainArn` | string | body | length 1..512; pattern `^arn:aws[a-z\-]*:[a-z]+:[a-z0-9\-]+:[0-9]+:domain\/[a-z0-9\-]+$` | The Amazon Resource Name (ARN) of the domain being promoted. |
| `Status` | [ReplicationStatus](shapes-2.md#replicationstatus) | body |  | The state of the replication relationship. This is `FAILING_OVER` while the promotion is in progress. |

Errors: [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetApplication`

- Retrieves the configuration and status of an existing OpenSearch application.
- HTTP: `GET /2021-01-01/opensearch/application/{id}` (success 200)
- CLI: `aws opensearch get-application`
- boto3: `get_application` (client `opensearch`)
- IAM actions: `es:GetApplication`

Request (`GetApplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | uri | yes | pattern `^[a-z0-9]{3,30}$` | The unique identifier of the OpenSearch application to retrieve. |

Response (`GetApplicationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^[a-z0-9]{3,30}$` | The unique identifier of the OpenSearch application. |
| `arn` | string | body | length 20..2048; pattern `.*` |  |
| `name` | string | body | length 3..30; pattern `^[a-z][a-z0-9\-]+$` | The name of the OpenSearch application. |
| `endpoint` | string | body |  | The endpoint URL of the OpenSearch application. |
| `status` | [ApplicationStatus](shapes-1.md#applicationstatus) | body |  | The current status of the OpenSearch application. Possible values: `CREATING`, `UPDATING`, `DELETING`, `FAILED`, `ACTIVE`, and `DELETED`. |
| `iamIdentityCenterOptions` | [IamIdentityCenterOptions](shapes-1.md#iamidentitycenteroptions) | body |  | The IAM Identity Center settings configured for the OpenSearch application. |
| `dataSources` | list<[DataSource](shapes-1.md#datasource)> | body |  | The data sources associated with the OpenSearch application. |
| `appConfigs` | list<[AppConfig](shapes-1.md#appconfig)> | body | length 0..200 | The configuration settings of the OpenSearch application. |
| `createdAt` | timestamp | body |  | The timestamp when the OpenSearch application was created. |
| `lastUpdatedAt` | timestamp | body |  | The timestamp of the last update to the OpenSearch application. |
| `kmsKeyArn` | string | body | length 20..2048; pattern `^arn:aws[a-zA-Z-]*:kms:[a-z0-9-]+:[0-9]{12}:key/[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The Amazon Resource Name (ARN) of the KMS key used to encrypt the application's data at rest. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BaseException`](shapes-1.md#baseexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetCapability`

- Retrieves information about a registered capability for an OpenSearch UI application, including its configuration and current status.
- HTTP: `GET /2021-01-01/opensearch/application/{applicationId}/capability/{capabilityName}` (success 200)
- CLI: `aws opensearch get-capability`
- boto3: `get_capability` (client `opensearch`)
- IAM actions: `es:GetCapability`

Request (`GetCapabilityRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | pattern `^[a-z0-9]{3,30}$` | The unique identifier of the OpenSearch UI application. |
| `capabilityName` | string | uri | yes | length 3..30; pattern `^[a-zA-Z0-9-]+$` | The name of the capability to retrieve information about. |

Response (`GetCapabilityResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `capabilityName` | string | body | length 3..30; pattern `^[a-zA-Z0-9-]+$` | The name of the capability. |
| `applicationId` | string | body | pattern `^[a-z0-9]{3,30}$` | The unique identifier of the OpenSearch UI application. |
| `status` | [CapabilityStatus](shapes-1.md#capabilitystatus) | body |  | The current status of the capability. Possible values: `creating`, `create_failed`, `active`, `updating`, `update_failed`, `deleting`, `delete_failed`. |
| `capabilityConfig` | [CapabilityExtendedResponseConfig](shapes-1.md#capabilityextendedresponseconfig) | body |  | The configuration settings for the capability, including capability-specific settings such as AI configuration. |
| `failures` | list<[CapabilityFailure](shapes-1.md#capabilityfailure)> | body |  | A list of failures associated with the capability, if any. Each failure includes a reason and details about what went wrong. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetCompatibleVersions`

- Returns a map of OpenSearch or Elasticsearch versions and the versions you can upgrade them to.
- HTTP: `GET /2021-01-01/opensearch/compatibleVersions` (success 200)
- CLI: `aws opensearch get-compatible-versions`
- boto3: `get_compatible_versions` (client `opensearch`)
- IAM actions: `es:GetCompatibleElasticsearchVersions`, `es:GetCompatibleVersions`

Request (`GetCompatibleVersionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | query `domainName` | no | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of an existing domain. Provide this parameter to limit the results to a single domain. |

Response (`GetCompatibleVersionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CompatibleVersions` | list<[CompatibleVersionsMap](shapes-1.md#compatibleversionsmap)> | body |  | A map of OpenSearch or Elasticsearch versions and the versions you can upgrade them to. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetDataSource`

- Retrieves information about a direct query data source.
- HTTP: `GET /2021-01-01/opensearch/domain/{DomainName}/dataSource/{Name}` (success 200)
- CLI: `aws opensearch get-data-source`
- boto3: `get_data_source` (client `opensearch`)
- IAM actions: `es:GetDataSource`

Request (`GetDataSourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the domain. |
| `Name` | string | uri | yes | length 3..80; pattern `^[a-z][a-z0-9_]+$` | The name of the data source to get information about. |

Response (`GetDataSourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DataSourceType` | [DataSourceType](shapes-2.md#datasourcetype) | body |  | The type of data source. |
| `Name` | string | body | length 3..80; pattern `^[a-z][a-z0-9_]+$` | The name of the data source. |
| `Description` | string | body | length 0..1000; pattern `^([a-zA-Z0-9_])*[\\a-zA-Z0-9_@#%*+=:?./!\s-]*$` | A description of the data source. |
| `Status` | [DataSourceStatus](shapes-1.md#datasourcestatus) | body |  | The status of the data source. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`DependencyFailureException`](shapes-1.md#dependencyfailureexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetDefaultApplicationSetting`

- Gets the ARN of the current default application.<br>If the default application isn't set, the operation returns a resource not found error.
- HTTP: `GET /2021-01-01/opensearch/defaultApplicationSetting` (success 200)
- CLI: `aws opensearch get-default-application-setting`
- boto3: `get_default_application_setting` (client `opensearch`)
- IAM actions: `es:GetDefaultApplicationSetting`

Request (`GetDefaultApplicationSettingRequest`):

(no members)

Response (`GetDefaultApplicationSettingResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `applicationArn` | string | body | length 20..2048; pattern `.*` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetDirectQueryDataSource`

- Returns detailed configuration information for a specific direct query data source in Amazon OpenSearch Service.
- HTTP: `GET /2021-01-01/opensearch/directQueryDataSource/{DataSourceName}` (success 200)
- CLI: `aws opensearch get-direct-query-data-source`
- boto3: `get_direct_query_data_source` (client `opensearch`)
- IAM actions: `es:GetDirectQueryDataSource`

Request (`GetDirectQueryDataSourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DataSourceName` | string | uri | yes | length 3..80; pattern `^[a-z][a-z0-9_]+$` | A unique, user-defined label that identifies the data source within your OpenSearch Service environment. |

Response (`GetDirectQueryDataSourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DataSourceName` | string | body | length 3..80; pattern `^[a-z][a-z0-9_]+$` | A unique, user-defined label to identify the data source within your OpenSearch Service environment. |
| `DataSourceType` | [DirectQueryDataSourceType](shapes-2.md#directquerydatasourcetype) | body |  | The supported Amazon Web Services service that is used as the source for direct queries in OpenSearch Service. |
| `Description` | string | body | length 0..1000; pattern `^([a-zA-Z0-9_])*[\\a-zA-Z0-9_@#%*+=:?./!\s-]*$` | A description that provides additional context and details about the data source. |
| `OpenSearchArns` | list<string> | body |  | A list of Amazon Resource Names (ARNs) for the OpenSearch collections that are associated with the direct query data source. |
| `DataSourceAccessPolicy` | string | body | length 0..102400; pattern `.*` | The IAM access policy document that defines the permissions for accessing the direct query data source. Returns the current policy configuration in JSON format, or null if no custom policy is configured. |
| `DataSourceArn` | string | body |  | The unique, system-generated identifier that represents the data source. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetDomainMaintenanceStatus`

- The status of the maintenance action.
- HTTP: `GET /2021-01-01/opensearch/domain/{DomainName}/domainMaintenance` (success 200)
- CLI: `aws opensearch get-domain-maintenance-status`
- boto3: `get_domain_maintenance_status` (client `opensearch`)
- IAM actions: `es:GetDomainMaintenanceStatus`

Request (`GetDomainMaintenanceStatusRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the domain. |
| `MaintenanceId` | string | query `maintenanceId` | yes | length 1..100; pattern `^([\s\S]*)$` | The request ID of the maintenance action. |

Response (`GetDomainMaintenanceStatusResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | [MaintenanceStatus](shapes-1.md#maintenancestatus) | body |  | The status of the maintenance action. |
| `StatusMessage` | string | body | length 0..1000; pattern `^([\s\S]*)$` | The status message of the maintenance action. |
| `NodeId` | string | body | length 10..40 | The node ID of the maintenance action. |
| `Action` | [MaintenanceType](shapes-1.md#maintenancetype) | body |  | The action name. |
| `CreatedAt` | timestamp | body |  | The time at which the action was created. |
| `UpdatedAt` | timestamp | body |  | The time at which the action was updated. |

Errors: [`BaseException`](shapes-1.md#baseexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetIndex`

- Retrieves information about an OpenSearch index including its schema and semantic enrichment configuration. Use this operation to view the current index structure and semantic search settings.
- HTTP: `GET /2021-01-01/opensearch/domain/{DomainName}/index/{IndexName}` (success 200)
- CLI: `aws opensearch get-index`
- boto3: `get_index` (client `opensearch`)
- IAM actions: `es:GetIndex`

Request (`GetIndexRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DomainName` | string | uri | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` |  |
| `IndexName` | string | uri | yes | length 1..255; pattern `^(?!\.\.?$)[^_ ,:"+/*\\\|?#><A-Z-][^ ,:"+/*\\\|?#><A-Z]*$` | The name of the index to retrieve information about. |

Response (`GetIndexResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `IndexSchema` | document | body |  | The JSON schema of the index including mappings, settings, and semantic enrichment configuration. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DependencyFailureException`](shapes-1.md#dependencyfailureexception), [`DisabledOperationException`](shapes-1.md#disabledoperationexception), [`InternalException`](shapes-1.md#internalexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/opensearch/service/2021-01-01/opensearch-2021-01-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: input members of the operation `CreateDomain`: the model description of `SnapshotOptions` says "DEPRECATED. Container for the parameters required to configure automated snapshots of domain indexes.".
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_es.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_opensearch.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/opensearch/2021-01-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published (counts for the whole service): the Service Authorization Reference JSON maps 1 operation(s) to a different set of actions (the documentation's set is shown). The JSON states no license, so it is used only for a local cross-check and nothing from it is shown.
- Source: https://docs.aws.amazon.com/cli/latest/reference/opensearch/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
