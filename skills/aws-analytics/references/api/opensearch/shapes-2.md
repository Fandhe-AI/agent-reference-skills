---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/opensearch/service/2021-01-01/opensearch-2021-01-01.json
---

# Amazon OpenSearch Service data types (opensearch) (part 2/3)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `opensearch`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/opensearch/service/2021-01-01/opensearch-2021-01-01.json#L3103-L3116 (shape `AutoTuneDetails`, lines 3103-3116 of the model file, verbatim):

```json
    "com.amazonaws.opensearch#AutoTuneDetails": {
      "type": "structure",
      "members": {
        "ScheduledAutoTuneDetails": {
          "target": "com.amazonaws.opensearch#ScheduledAutoTuneDetails",
          "traits": {
            "smithy.api#documentation": "<p>Container for details about a scheduled Auto-Tune action.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>Specifies details about a scheduled Auto-Tune action. For more information, see <a href=\"https://docs.aws.amazon.com/opensearch-service/latest/developerguide/auto-tune.html\">Auto-Tune for Amazon OpenSearch Service</a>.</p>"
      }
    },
```

## Options / Props

### AIMLOptionsInput

- Kind: structure
- Container for parameters required to enable all machine learning features.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NaturalLanguageQueryGenerationOptions` | [NaturalLanguageQueryGenerationOptionsInput](shapes-1.md#naturallanguagequerygenerationoptionsinput) | no |  | Container for parameters required for natural language query generation on the specified domain. |
| `S3VectorsEngine` | [S3VectorsEngine](shapes-2.md#s3vectorsengine) | no |  | Container for parameters required to enable S3 vectors engine features on the specified domain. |
| `ServerlessVectorAcceleration` | [ServerlessVectorAcceleration](shapes-2.md#serverlessvectoracceleration) | no |  | Specifies whether to enable serverless vector acceleration for the domain. When enabled, provides [GPU-accelerated](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/gpu-acceleration-vector-index.html) vector search capabilities for improved performance on vector workloads. |

### AIMLOptionsOutput

- Kind: structure
- Container for parameters representing the state of machine learning features on the specified domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NaturalLanguageQueryGenerationOptions` | [NaturalLanguageQueryGenerationOptionsOutput](shapes-1.md#naturallanguagequerygenerationoptionsoutput) | no |  | Container for parameters required for natural language query generation on the specified domain. |
| `S3VectorsEngine` | [S3VectorsEngine](shapes-2.md#s3vectorsengine) | no |  | Container for parameters representing the state of S3 vectors engine features on the specified domain. |
| `ServerlessVectorAcceleration` | [ServerlessVectorAcceleration](shapes-2.md#serverlessvectoracceleration) | no |  | The current serverless vector acceleration configuration for the domain. |

### AIMLOptionsStatus

- Kind: structure
- The status of machine learning options on the specified domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Options` | [AIMLOptionsOutput](shapes-2.md#aimloptionsoutput) | no |  | Machine learning options on the specified domain. |
| `Status` | [OptionStatus](shapes-2.md#optionstatus) | no |  |  |

### AccessPoliciesStatus

- Kind: structure
- The configured access rules for the domain's search endpoint, and the current status of those rules.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Options` | string | yes | length 0..102400; pattern `.*` | The access policy configured for the domain. Access policies can be resource-based, IP-based, or IAM-based. For more information, see [Configuring access policies](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/createupdatedomains.html#createdomain-configure-access-policies). |
| `Status` | [OptionStatus](shapes-2.md#optionstatus) | yes |  | The status of the access policy for the domain. |

### AdvancedOptionsStatus

- Kind: structure
- Status of the advanced options for the specified domain. The following options are available:<br>- `"rest.action.multi.allow_explicit_index": "true" | "false"` - Note the use of a string rather than a boolean. Specifies whether explicit references to indexes are allowed inside the body of HTTP requests. If you want to configure access policies for domain sub-resources, such as specific indexes and domain APIs, you must disable this property. Default is true.<br>- `"indices.fielddata.cache.size": "80"` - Note the use of a string rather than a boolean. Specifies the percentage of heap space allocated to field data. Default is unbounded.<br>- `"indices.query.bool.max_clause_count": "1024"` - Note the use of a string rather than a boolean. Specifies the maximum number of clauses allowed in a Lucene boolean query. Default is 1,024. Queries with more than the permitted number of clauses result in a `TooManyClauses` error.<br>- `"override_main_response_version": "true" | "false"` - Note the use of a string rather than a boolean. Specifies whether the domain reports its version as 7.10 to allow Elasticsearch OSS clients and plugins to continue working with it. Default is false when creating a domain and true when upgrading a domain.<br>For more information, see [Advanced cluster parameters](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/createupdatedomains.html#createdomain-configure-advanced-options).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Options` | map<string, string> | yes |  | The status of advanced options for the specified domain. |
| `Status` | [OptionStatus](shapes-2.md#optionstatus) | yes |  | The status of advanced options for the specified domain. |

### AdvancedSecurityOptions

- Kind: structure
- Container for fine-grained access control settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | True if fine-grained access control is enabled. |
| `InternalUserDatabaseEnabled` | boolean | no |  | True if the internal user database is enabled. |
| `SAMLOptions` | [SAMLOptionsOutput](shapes-2.md#samloptionsoutput) | no |  | Container for information about the SAML configuration for OpenSearch Dashboards. |
| `JWTOptions` | [JWTOptionsOutput](shapes-1.md#jwtoptionsoutput) | no |  | Container for information about the JWT configuration of the Amazon OpenSearch Service. |
| `IAMFederationOptions` | [IAMFederationOptionsOutput](shapes-1.md#iamfederationoptionsoutput) | no |  | Configuration options for IAM identity federation in advanced security settings. |
| `AnonymousAuthDisableDate` | timestamp | no |  | Date and time when the migration period will be disabled. Only necessary when [enabling fine-grained access control on an existing domain](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/fgac.html#fgac-enabling-existing). |
| `AnonymousAuthEnabled` | boolean | no |  | True if a 30-day migration period is enabled, during which administrators can create role mappings. Only necessary when [enabling fine-grained access control on an existing domain](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/fgac.html#fgac-enabling-existing). |

### AdvancedSecurityOptionsInput

- Kind: structure
- Options for enabling and configuring fine-grained access control. For more information, see [Fine-grained access control in Amazon OpenSearch Service](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/fgac.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | True to enable fine-grained access control. |
| `InternalUserDatabaseEnabled` | boolean | no |  | True to enable the internal user database. |
| `MasterUserOptions` | [MasterUserOptions](shapes-1.md#masteruseroptions) | no |  | Container for information about the master user. |
| `SAMLOptions` | [SAMLOptionsInput](shapes-2.md#samloptionsinput) | no |  | Container for information about the SAML configuration for OpenSearch Dashboards. |
| `JWTOptions` | [JWTOptionsInput](shapes-1.md#jwtoptionsinput) | no |  | Container for information about the JWT configuration of the Amazon OpenSearch Service. |
| `IAMFederationOptions` | [IAMFederationOptionsInput](shapes-1.md#iamfederationoptionsinput) | no |  | Input configuration for IAM identity federation within advanced security options. |
| `AnonymousAuthEnabled` | boolean | no |  | True to enable a 30-day migration period during which administrators can create role mappings. Only necessary when [enabling fine-grained access control on an existing domain](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/fgac.html#fgac-enabling-existing). |

### AdvancedSecurityOptionsStatus

- Kind: structure
- The status of fine-grained access control settings for a domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Options` | [AdvancedSecurityOptions](shapes-2.md#advancedsecurityoptions) | yes |  | Container for fine-grained access control settings. |
| `Status` | [OptionStatus](shapes-2.md#optionstatus) | yes |  | Status of the fine-grained access control settings for a domain. |

### AuthorizedPrincipal

- Kind: structure
- Information about an Amazon Web Services account or service that has access to an Amazon OpenSearch Service domain through the use of an interface VPC endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PrincipalType` | [PrincipalType](shapes-2.md#principaltype) | no |  | The type of principal. |
| `Principal` | string | no |  | The [IAM principal](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_principal.html) that is allowed access to the domain. |
| `ServiceOptions` | [ServiceOptions](shapes-2.md#serviceoptions) | no |  | The options for the service, including the supported Regions for the endpoint access. |

### AutoTune

- Kind: structure
- Information about an Auto-Tune action. For more information, see [Auto-Tune for Amazon OpenSearch Service](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/auto-tune.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoTuneType` | [AutoTuneType](shapes-1.md#autotunetype) | no |  | The type of Auto-Tune action. |
| `AutoTuneDetails` | [AutoTuneDetails](shapes-2.md#autotunedetails) | no |  | Details about an Auto-Tune action. |

### AutoTuneDetails

- Kind: structure
- Specifies details about a scheduled Auto-Tune action. For more information, see [Auto-Tune for Amazon OpenSearch Service](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/auto-tune.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScheduledAutoTuneDetails` | [ScheduledAutoTuneDetails](shapes-2.md#scheduledautotunedetails) | no |  | Container for details about a scheduled Auto-Tune action. |

### AutoTuneMaintenanceSchedule

- Kind: structure
- Note:<br>This object is deprecated. Use the domain's [off-peak window](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/off-peak.html) to schedule Auto-Tune optimizations. For migration instructions, see [Migrating from Auto-Tune maintenance windows](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/off-peak.html#off-peak-migrate).<br>The Auto-Tune maintenance schedule. For more information, see [Auto-Tune for Amazon OpenSearch Service](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/auto-tune.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StartAt` | timestamp | no |  | The Epoch timestamp at which the Auto-Tune maintenance schedule starts. |
| `Duration` | [Duration](shapes-2.md#duration) | no |  | The duration of the maintenance schedule. For example, `"Duration": {"Value": 2, "Unit": "HOURS"}`. |
| `CronExpressionForRecurrence` | string | no |  | A cron expression for a recurring maintenance schedule during which Auto-Tune can deploy changes. |

### AutoTuneOptions

- Kind: structure
- Auto-Tune settings when updating a domain. For more information, see [Auto-Tune for Amazon OpenSearch Service](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/auto-tune.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DesiredState` | [AutoTuneDesiredState](shapes-1.md#autotunedesiredstate) | no |  | Whether Auto-Tune is enabled or disabled. |
| `RollbackOnDisable` | [RollbackOnDisable](shapes-2.md#rollbackondisable) | no |  | When disabling Auto-Tune, specify `NO_ROLLBACK` to retain all prior Auto-Tune settings or `DEFAULT_ROLLBACK` to revert to the OpenSearch Service defaults. If you specify `DEFAULT_ROLLBACK`, you must include a `MaintenanceSchedule` in the request. Otherwise, OpenSearch Service is unable to perform the rollback. |
| `MaintenanceSchedules` | list<[AutoTuneMaintenanceSchedule](shapes-2.md#autotunemaintenanceschedule)> | no | length 0..100 | DEPRECATED. Use [off-peak window](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/off-peak.html) instead.<br>A list of maintenance schedules during which Auto-Tune can deploy changes. |
| `UseOffPeakWindow` | boolean | no |  | Whether to use the domain's [off-peak window](https://docs.aws.amazon.com/opensearch-service/latest/APIReference/API_OffPeakWindow.html) to deploy configuration changes on the domain rather than a maintenance schedule. |

### AutoTuneOptionsInput

- Kind: structure
- Options for configuring Auto-Tune. For more information, see [Auto-Tune for Amazon OpenSearch Service](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/auto-tune.html)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DesiredState` | [AutoTuneDesiredState](shapes-1.md#autotunedesiredstate) | no |  | Whether Auto-Tune is enabled or disabled. |
| `MaintenanceSchedules` | list<[AutoTuneMaintenanceSchedule](shapes-2.md#autotunemaintenanceschedule)> | no | length 0..100 | A list of maintenance schedules during which Auto-Tune can deploy changes. Maintenance windows are deprecated and have been replaced with [off-peak windows](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/off-peak.html). |
| `UseOffPeakWindow` | boolean | no |  | Whether to schedule Auto-Tune optimizations that require blue/green deployments during the domain's configured daily off-peak window. |

### AutoTuneOptionsStatus

- Kind: structure
- The Auto-Tune status for the domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Options` | [AutoTuneOptions](shapes-2.md#autotuneoptions) | no |  | Auto-Tune settings for updating a domain. |
| `Status` | [AutoTuneStatus](shapes-1.md#autotunestatus) | no |  | The current status of Auto-Tune for a domain. |

### AutomatedSnapshotPauseOptions

- Kind: structure
- Specifies the automated snapshot pause options for the domain. These options allow you to temporarily pause automated snapshots for a specified time period.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | yes |  | Whether automated snapshot pause is enabled for the domain. |
| `StartTime` | timestamp | no |  | The timestamp at which the automated snapshot pause begins. |
| `EndTime` | timestamp | no |  | The timestamp at which the automated snapshot pause ends. |
| `State` | [PauseState](shapes-2.md#pausestate) | no |  | The current state of the automated snapshot pause. Valid values are `Active`, `Completed`, `Scheduled`, and `Disabled`. |

### AutomatedSnapshotPauseOptionsStatus

- Kind: structure
- The status of automated snapshot pause options for the domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Options` | [AutomatedSnapshotPauseOptions](shapes-2.md#automatedsnapshotpauseoptions) | yes |  | Automated snapshot pause options for the domain. |
| `Status` | [OptionStatus](shapes-2.md#optionstatus) | yes |  | The current status of the automated snapshot pause options for the domain. |

### CatalogConfiguration

- Kind: union
- The catalog that a domain publishes to. Specify exactly one catalog type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceManagedS3Tables` | [ServiceManagedS3TablesCatalog](shapes-2.md#servicemanageds3tablescatalog) | no |  | An Amazon S3 Tables catalog that OpenSearch Service creates and manages for the domain. |

### CatalogOptions

- Kind: structure
- Container for the parameters that configure the domain's integration with a data catalog, so that the domain can publish its data as tables. The only supported catalog is an Amazon S3 Tables catalog that OpenSearch Service creates and manages for the domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | yes |  | Whether the domain publishes data to the catalog. |
| `Catalog` | [CatalogConfiguration](shapes-2.md#catalogconfiguration) | no |  | The catalog that the domain publishes to. |

### CatalogOptionsStatus

- Kind: structure
- The configured catalog options for the domain and their current status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Options` | [CatalogOptions](shapes-2.md#catalogoptions) | no |  | The catalog options configured for the domain. |
| `Status` | [OptionStatus](shapes-2.md#optionstatus) | no |  | The status of the catalog options for the domain. |

### ClonedBlueGreenOptions

- Kind: structure
- Options for a cloned blue/green upgrade.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RetentionOptions` | [RetentionOptions](shapes-2.md#retentionoptions) | no |  | How long to keep the cluster that you cut over from after cutover completes. When you start the upgrade, only `RetentionInHours` is accepted. |

### CognitoOptionsStatus

- Kind: structure
- The status of the Cognito options for the specified domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Options` | [CognitoOptions](shapes-1.md#cognitooptions) | yes |  | Cognito options for the specified domain. |
| `Status` | [OptionStatus](shapes-2.md#optionstatus) | yes |  | The status of the Cognito options for the specified domain. |

### ConnectionProperties

- Kind: structure
- The connection properties of an outbound connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Endpoint` | string | no | pattern `^[A-Za-z0-9\-\.]+$` | Important:<br>The Endpoint attribute cannot be modified.<br>The endpoint of the remote domain. Applicable for VPC_ENDPOINT connection mode. |
| `CrossClusterSearch` | [CrossClusterSearchConnectionProperties](shapes-2.md#crossclustersearchconnectionproperties) | no |  | The connection properties for cross cluster search. |

### CrossClusterSearchConnectionProperties

- Kind: structure
- Cross-cluster search specific connection properties.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SkipUnavailable` | [SkipUnavailableStatus](shapes-2.md#skipunavailablestatus) | no |  | The status of the `SkipUnavailable` setting for the outbound connection. This feature allows you to specify some clusters as optional and ensure that your cross-cluster queries return partial results despite failures on one or more remote clusters. |

### DataSourceDetails

- Kind: structure
- Details about a direct-query data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataSourceType` | [DataSourceType](shapes-2.md#datasourcetype) | no |  | The type of data source. |
| `Name` | string | no | length 3..80; pattern `^[a-z][a-z0-9_]+$` | The name of the data source. |
| `Description` | string | no | length 0..1000; pattern `^([a-zA-Z0-9_])*[\\a-zA-Z0-9_@#%*+=:?./!\s-]*$` | A description of the data source. |
| `Status` | [DataSourceStatus](shapes-1.md#datasourcestatus) | no |  | The status of the data source. |

### DataSourceType

- Kind: union
- The type of data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3GlueDataCatalog` | [S3GlueDataCatalog](shapes-2.md#s3gluedatacatalog) | no |  | An Amazon S3 data source. |

### DeploymentStrategyOptionsStatus

- Kind: structure
- The status of deployment strategy options for the domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Options` | [DeploymentStrategyOptions](shapes-1.md#deploymentstrategyoptions) | yes |  | Deployment strategy options for the domain. |
| `Status` | [OptionStatus](shapes-2.md#optionstatus) | yes |  | The current status of the deployment strategy options for the domain. |

### DeploymentStrategyOverrideOptions

- Kind: structure
- Overrides the deployment strategy for a single operation, such as a version upgrade.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeploymentStrategy` | [DeploymentStrategyOverride](shapes-1.md#deploymentstrategyoverride) | yes |  | The deployment strategy to use for this operation. The only valid value is `ClonedBlueGreen`, which creates a cloned cluster on the target version next to the primary cluster so that you can validate it and shift traffic to it before you cut over. |
| `ClonedBlueGreenOptions` | [ClonedBlueGreenOptions](shapes-2.md#clonedbluegreenoptions) | no |  | Options that apply when `DeploymentStrategy` is `ClonedBlueGreen`. |

### DirectQueryDataSource

- Kind: structure
- The configuration details for a data source that can be directly queried.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataSourceName` | string | no | length 3..80; pattern `^[a-z][a-z0-9_]+$` | A unique, user-defined label to identify the data source within your OpenSearch Service environment. |
| `DataSourceType` | [DirectQueryDataSourceType](shapes-2.md#directquerydatasourcetype) | no |  | The supported Amazon Web Services service that is used as the source for direct queries in OpenSearch Service. |
| `Description` | string | no | length 0..1000; pattern `^([a-zA-Z0-9_])*[\\a-zA-Z0-9_@#%*+=:?./!\s-]*$` | A description that provides additional context and details about the data source. |
| `OpenSearchArns` | list<string> | no |  | A list of Amazon Resource Names (ARNs) for the OpenSearch collections that are associated with the direct query data source. |
| `DataSourceArn` | string | no |  | The unique, system-generated identifier that represents the data source. |
| `TagList` | list<[Tag](shapes-2.md#tag)> | no |  | A list of tags attached to a direct query data source. |

### DirectQueryDataSourceType

- Kind: union
- The type of data source that is used for direct queries. This is a supported Amazon Web Services service, such as CloudWatch Logs or Security Lake.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CloudWatchLog` | [CloudWatchDirectQueryDataSource](shapes-1.md#cloudwatchdirectquerydatasource) | no |  | Specifies CloudWatch Logs as a type of data source for direct queries. |
| `SecurityLake` | [SecurityLakeDirectQueryDataSource](shapes-2.md#securitylakedirectquerydatasource) | no |  | Specifies Security Lake as a type of data source for direct queries. |
| `Prometheus` | [PrometheusDirectQueryDataSource](shapes-2.md#prometheusdirectquerydatasource) | no |  | Specifies Prometheus as a type of data source for direct queries. |

### DomainEndpointOptions

- Kind: structure
- Options to configure a custom endpoint for an OpenSearch Service domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnforceHTTPS` | boolean | no |  | True to require that all traffic to the domain arrive over HTTPS. |
| `TLSSecurityPolicy` | [TLSSecurityPolicy](shapes-2.md#tlssecuritypolicy) | no |  | Specify the TLS security policy to apply to the HTTPS endpoint of the domain. The policy can be one of the following values:<br>- Policy-Min-TLS-1-0-2019-07: TLS security policy that supports TLS version 1.0 to TLS version 1.2<br>- Policy-Min-TLS-1-2-2019-07: TLS security policy that supports only TLS version 1.2<br>- Policy-Min-TLS-1-2-PFS-2023-10: TLS security policy that supports TLS version 1.2 to TLS version 1.3 with perfect forward secrecy cipher suites<br>- Policy-Min-TLS-1-2-RFC9151-FIPS-2024-08: TLS security policy that supports TLS version 1.3 with FIPS<br>- Policy-Min-TLS-1-2-FIPS-PQ-2026-10: TLS security policy that supports TLS version 1.2 to TLS version 1.3 with FIPS and post-quantum cipher suites |
| `CustomEndpointEnabled` | boolean | no |  | Whether to enable a custom endpoint for the domain. |
| `CustomEndpoint` | string | no | length 1..255; pattern `^(((?!-)[A-Za-z0-9-]{0,62}[A-Za-z0-9])\.)+((?!-)[A-Za-z0-9-]{1,62}[A-Za-z0-9])$` | The fully qualified URL for the custom endpoint. |
| `CustomEndpointCertificateArn` | string | no | length 20..2048; pattern `.*` | The ARN for your security certificate, managed in Amazon Web Services Certificate Manager (ACM). |

### DomainEndpointOptionsStatus

- Kind: structure
- The configured endpoint options for a domain and their current status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Options` | [DomainEndpointOptions](shapes-2.md#domainendpointoptions) | yes |  | Options to configure the endpoint for a domain. |
| `Status` | [OptionStatus](shapes-2.md#optionstatus) | yes |  | The status of the endpoint options for a domain. |

### DomainPackageDetails

- Kind: structure
- Information about a package that is associated with a domain. For more information, see [Custom packages for Amazon OpenSearch Service](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/custom-packages.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PackageID` | string | no | pattern `^([FG][0-9]+)$\|^(pkg-[a-f0-9]+)$` | Internal ID of the package. |
| `PackageName` | string | no | length 3..256; pattern `^[a-z][a-z0-9\-]+$` | User-specified name of the package. |
| `PackageType` | [PackageType](shapes-2.md#packagetype) | no |  | The type of package. |
| `LastUpdated` | timestamp | no |  | Timestamp of the most recent update to the package association status. |
| `DomainName` | string | no | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | Name of the domain that the package is associated with. |
| `DomainPackageStatus` | [DomainPackageStatus](shapes-1.md#domainpackagestatus) | no |  | State of the association. |
| `PackageVersion` | string | no |  | The current version of the package. |
| `PrerequisitePackageIDList` | list<string> | no |  | A list of package IDs that must be associated with the domain before or with the package can be associated. |
| `ReferencePath` | string | no |  | The relative path of the package on the OpenSearch Service cluster nodes. This is `synonym_path` when the package is for synonym files. |
| `ErrorDetails` | [ErrorDetails](shapes-1.md#errordetails) | no |  | Additional information if the package is in an error state. Null otherwise. |
| `AssociationConfiguration` | [PackageAssociationConfiguration](shapes-2.md#packageassociationconfiguration) | no |  | The configuration for associating a package with an Amazon OpenSearch Service domain. |

### Duration

- Kind: structure
- The duration of a maintenance schedule. For more information, see [Auto-Tune for Amazon OpenSearch Service](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/auto-tune.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | long | no | range 1..24 | Integer to specify the value of a maintenance schedule duration. |
| `Unit` | [TimeUnit](shapes-2.md#timeunit) | no |  | The unit of measurement for the duration of a maintenance schedule. |

### EncryptionAtRestOptionsStatus

- Kind: structure
- Status of the encryption at rest options for the specified OpenSearch Service domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Options` | [EncryptionAtRestOptions](shapes-1.md#encryptionatrestoptions) | yes |  | Encryption at rest options for the specified domain. |
| `Status` | [OptionStatus](shapes-2.md#optionstatus) | yes |  | The status of the encryption at rest options for the specified domain. |

### EngineModeStatus

- Kind: structure
- The status of the engine mode for the domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Options` | [EngineMode](shapes-1.md#enginemode) | yes |  | The engine mode configured for the domain. |
| `Status` | [OptionStatus](shapes-2.md#optionstatus) | yes |  | The current status of the engine mode for the domain. |

### ExportOptions

- Kind: structure
- Options to filter the scope of saved objects to export during a migration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `types` | list<string> | no |  | A list of saved object types to include in the migration. Valid values include `dashboard`, `visualization`, `index-pattern`, `search`, and `query`. |
| `objects` | list<[SavedObjectIdentifier](shapes-2.md#savedobjectidentifier)> | no |  | A list of specific saved objects to include in the migration, identified by type and ID. |
| `includeReferencesDeep` | boolean | no |  | Specifies whether to include all objects referenced by the exported objects, recursively. |

### IPAddressTypeStatus

- Kind: structure
- The IP address type status for the domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Options` | [IPAddressType](shapes-1.md#ipaddresstype) | yes |  | The IP address options for the domain. |
| `Status` | [OptionStatus](shapes-2.md#optionstatus) | yes |  |  |

### IdentityCenterOptions

- Kind: structure
- Settings container for integrating IAM Identity Center with OpenSearch UI applications, which enables enabling secure user authentication and access control across multiple data sources. This setup supports single sign-on (SSO) through IAM Identity Center, allowing centralized user management.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnabledAPIAccess` | boolean | no |  | Indicates whether IAM Identity Center is enabled for the application. |
| `IdentityCenterInstanceARN` | string | no | length 20..2048; pattern `^arn:aws[a-z\\-]*:[a-z]+:[a-z0-9\\-]*:[0-9]*:[a-z0-9\\-]+\/[a-z0-9\\-]+$` | The Amazon Resource Name (ARN) of the IAM Identity Center instance. |
| `IdentityCenterInstanceRegion` | string | no | length 5..30; pattern `^[a-z][a-z0-9\-]+$` | The Region of the IAM Identity Center instance. |
| `SubjectKey` | [SubjectKeyIdCOption](shapes-2.md#subjectkeyidcoption) | no |  | Specifies the attribute that contains the subject identifier (such as username, user ID, or email) in IAM Identity Center. |
| `RolesKey` | [RolesKeyIdCOption](shapes-2.md#roleskeyidcoption) | no |  | Specifies the attribute that contains the backend role identifier (such as group name or group ID) in IAM Identity Center. |
| `IdentityCenterApplicationARN` | string | no | length 20..2048; pattern `^arn:aws[a-z\\-]*:[a-z]+:[a-z0-9\\-]*:[0-9]*:[a-z0-9\\-]+\/[a-z0-9\\-]+\/[a-z0-9\\-]+$` | The ARN of the IAM Identity Center application that integrates with Amazon OpenSearch Service. |
| `IdentityStoreId` | string | no | length 1..64; pattern `^d-[0-9a-f]{10}$\|^[0-9a-f]{8}\\b-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-\\b[0-9a-f]{12}$` | The identifier of the IAM Identity Store. |

### IdentityCenterOptionsInput

- Kind: structure
- Configuration settings for enabling and managing IAM Identity Center.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnabledAPIAccess` | boolean | no |  | Indicates whether IAM Identity Center is enabled for API access in Amazon OpenSearch Service. |
| `IdentityCenterInstanceARN` | string | no | length 20..2048; pattern `^arn:aws[a-z\\-]*:[a-z]+:[a-z0-9\\-]*:[0-9]*:[a-z0-9\\-]+\/[a-z0-9\\-]+$` | The ARN of the IAM Identity Center instance used to create an OpenSearch UI application that uses IAM Identity Center for authentication. |
| `IdentityCenterInstanceRegion` | string | no | length 5..30; pattern `^[a-z][a-z0-9\-]+$` | The Region of the IAM Identity Center instance. |
| `SubjectKey` | [SubjectKeyIdCOption](shapes-2.md#subjectkeyidcoption) | no |  | Specifies the attribute that contains the subject identifier (such as username, user ID, or email) in IAM Identity Center. |
| `RolesKey` | [RolesKeyIdCOption](shapes-2.md#roleskeyidcoption) | no |  | Specifies the attribute that contains the backend role identifier (such as group name or group ID) in IAM Identity Center. |

### IdentityCenterOptionsStatus

- Kind: structure
- The status of IAM Identity Center configuration settings for a domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Options` | [IdentityCenterOptions](shapes-2.md#identitycenteroptions) | yes |  | Configuration settings for IAM Identity Center integration. |
| `Status` | [OptionStatus](shapes-2.md#optionstatus) | yes |  | The status of IAM Identity Center configuration settings for a domain. |

### InstanceTypeDetails

- Kind: structure
- Lists all instance types and available features for a given OpenSearch or Elasticsearch version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceType` | [OpenSearchPartitionInstanceType](shapes-2.md#opensearchpartitioninstancetype) | no |  | The instance type. |
| `EncryptionEnabled` | boolean | no |  | Whether encryption at rest and node-to-node encryption are supported for the instance type. |
| `CognitoEnabled` | boolean | no |  | Whether Amazon Cognito access is supported for the instance type. |
| `AppLogsEnabled` | boolean | no |  | Whether logging is supported for the instance type. |
| `AdvancedSecurityEnabled` | boolean | no |  | Whether fine-grained access control is supported for the instance type. |
| `WarmEnabled` | boolean | no |  | Whether UltraWarm is supported for the instance type. |
| `InstanceRole` | list<string> | no |  | Whether the instance acts as a data node, a dedicated master node, or an UltraWarm node. |
| `AvailabilityZones` | list<string> | no |  | The supported Availability Zones for the instance type. |

### Limits

- Kind: structure
- Limits for a given instance type and for each of its roles.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StorageTypes` | list<[StorageType](shapes-2.md#storagetype)> | no |  | Storage-related attributes that are available for a given instance type. |
| `InstanceLimits` | [InstanceLimits](shapes-1.md#instancelimits) | no |  | The limits for a given instance type. |
| `AdditionalLimits` | list<[AdditionalLimit](shapes-1.md#additionallimit)> | no |  | List of additional limits that are specific to a given instance type for each of its instance roles. |

### LogPublishingOptionsStatus

- Kind: structure
- The configured log publishing options for the domain and their current status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Options` | map<[LogType](shapes-1.md#logtype), [LogPublishingOption](shapes-1.md#logpublishingoption)> | no |  | The log publishing options configured for the domain. |
| `Status` | [OptionStatus](shapes-2.md#optionstatus) | no |  | The status of the log publishing options for the domain. |

### MigrationOptions

- Kind: structure
- The configuration options for a saved objects migration job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `source` | [MigrationSource](shapes-1.md#migrationsource) | yes |  | The data source from which to export saved objects. |
| `workspace` | [MigrationWorkspace](shapes-1.md#migrationworkspace) | yes |  | The target workspace configuration for importing saved objects. You can specify an existing workspace or request creation of a new workspace. |
| `exportOptions` | [ExportOptions](shapes-2.md#exportoptions) | no |  | Options to filter the scope of saved objects to export from the source. |
| `conflictResolution` | string | no |  | The strategy for resolving conflicts when saved objects already exist in the target workspace. Valid values are `CREATE_NEW_COPIES`, which creates new objects with unique IDs, and `overwrite`, which replaces existing objects. |

### ModifyingProperties

- Kind: structure
- Information about the domain properties that are currently being modified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the property that is currently being modified. |
| `ActiveValue` | string | no |  | The current value of the domain property that is being modified. |
| `PendingValue` | string | no |  | The value that the property that is currently being modified will eventually have. |
| `ValueType` | [PropertyValueType](shapes-2.md#propertyvaluetype) | no |  | The type of value that is currently being modified. Properties can have two types:<br>- `PLAIN_TEXT`: Contain direct values such as "1", "True", or "c5.large.search".<br>- `STRINGIFIED_JSON`: Contain content in JSON format, such as {"Enabled":"True"}". |

### NodeConfig

- Kind: structure
- Configuration options for defining the setup of any node type within the cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | A boolean value indicating whether a specific node type is active or inactive. |
| `Type` | [OpenSearchPartitionInstanceType](shapes-2.md#opensearchpartitioninstancetype) | no |  | The instance type of a particular node within the cluster. |
| `Count` | integer | no |  | The number of nodes of a specific type within the cluster. |

### NodeOption

- Kind: structure
- Configuration settings for defining the node type within a cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NodeType` | [NodeOptionsNodeType](shapes-1.md#nodeoptionsnodetype) | no |  | Defines the type of node, such as coordinating nodes. |
| `NodeConfig` | [NodeConfig](shapes-2.md#nodeconfig) | no |  | Configuration options for defining the setup of any node type. |

### NodeToNodeEncryptionOptionsStatus

- Kind: structure
- Status of the node-to-node encryption options for the specified domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Options` | [NodeToNodeEncryptionOptions](shapes-1.md#nodetonodeencryptionoptions) | yes |  | The node-to-node encryption options for the specified domain. |
| `Status` | [OptionStatus](shapes-2.md#optionstatus) | yes |  | The status of the node-to-node encryption options for the specified domain. |

### OpenSearchPartitionInstanceType

- Kind: enum

| Value | Description |
|---|---|
| `m3.medium.search` |  |
| `m3.large.search` |  |
| `m3.xlarge.search` |  |
| `m3.2xlarge.search` |  |
| `m4.large.search` |  |
| `m4.xlarge.search` |  |
| `m4.2xlarge.search` |  |
| `m4.4xlarge.search` |  |
| `m4.10xlarge.search` |  |
| `m5.large.search` |  |
| `m5.xlarge.search` |  |
| `m5.2xlarge.search` |  |
| `m5.4xlarge.search` |  |
| `m5.12xlarge.search` |  |
| `m5.24xlarge.search` |  |
| `r5.large.search` |  |
| `r5.xlarge.search` |  |
| `r5.2xlarge.search` |  |
| `r5.4xlarge.search` |  |
| `r5.12xlarge.search` |  |
| `r5.24xlarge.search` |  |
| `c5.large.search` |  |
| `c5.xlarge.search` |  |
| `c5.2xlarge.search` |  |
| `c5.4xlarge.search` |  |
| `c5.9xlarge.search` |  |
| `c5.18xlarge.search` |  |
| `t3.nano.search` |  |
| `t3.micro.search` |  |
| `t3.small.search` |  |
| `t3.medium.search` |  |
| `t3.large.search` |  |
| `t3.xlarge.search` |  |
| `t3.2xlarge.search` |  |
| `or1.medium.search` |  |
| `or1.large.search` |  |
| `or1.xlarge.search` |  |
| `or1.2xlarge.search` |  |
| `or1.4xlarge.search` |  |
| `or1.8xlarge.search` |  |
| `or1.12xlarge.search` |  |
| `or1.16xlarge.search` |  |
| `ultrawarm1.medium.search` |  |
| `ultrawarm1.large.search` |  |
| `ultrawarm1.xlarge.search` |  |
| `t2.micro.search` |  |
| `t2.small.search` |  |
| `t2.medium.search` |  |
| `r3.large.search` |  |
| `r3.xlarge.search` |  |
| `r3.2xlarge.search` |  |
| `r3.4xlarge.search` |  |
| `r3.8xlarge.search` |  |
| `i2.xlarge.search` |  |
| `i2.2xlarge.search` |  |
| `d2.xlarge.search` |  |
| `d2.2xlarge.search` |  |
| `d2.4xlarge.search` |  |
| `d2.8xlarge.search` |  |
| `c4.large.search` |  |
| `c4.xlarge.search` |  |
| `c4.2xlarge.search` |  |
| `c4.4xlarge.search` |  |
| `c4.8xlarge.search` |  |
| `r4.large.search` |  |
| `r4.xlarge.search` |  |
| `r4.2xlarge.search` |  |
| `r4.4xlarge.search` |  |
| `r4.8xlarge.search` |  |
| `r4.16xlarge.search` |  |
| `i3.large.search` |  |
| `i3.xlarge.search` |  |
| `i3.2xlarge.search` |  |
| `i3.4xlarge.search` |  |
| `i3.8xlarge.search` |  |
| `i3.16xlarge.search` |  |
| `r6g.large.search` |  |
| `r6g.xlarge.search` |  |
| `r6g.2xlarge.search` |  |
| `r6g.4xlarge.search` |  |
| `r6g.8xlarge.search` |  |
| `r6g.12xlarge.search` |  |
| `m6g.large.search` |  |
| `m6g.xlarge.search` |  |
| `m6g.2xlarge.search` |  |
| `m6g.4xlarge.search` |  |
| `m6g.8xlarge.search` |  |
| `m6g.12xlarge.search` |  |
| `c6g.large.search` |  |
| `c6g.xlarge.search` |  |
| `c6g.2xlarge.search` |  |
| `c6g.4xlarge.search` |  |
| `c6g.8xlarge.search` |  |
| `c6g.12xlarge.search` |  |
| `r6gd.large.search` |  |
| `r6gd.xlarge.search` |  |
| `r6gd.2xlarge.search` |  |
| `r6gd.4xlarge.search` |  |
| `r6gd.8xlarge.search` |  |
| `r6gd.12xlarge.search` |  |
| `r6gd.16xlarge.search` |  |
| `t4g.small.search` |  |
| `t4g.medium.search` |  |

### OpenSearchWarmPartitionInstanceType

- Kind: enum

| Value | Description |
|---|---|
| `ultrawarm1.medium.search` |  |
| `ultrawarm1.large.search` |  |
| `ultrawarm1.xlarge.search` |  |

### OptionState

- Kind: enum
- The state of a requested domain configuration change. Can be one of the following:<br>- Processing - The requested change is still in progress.<br>- Active - The requested change is processed and deployed to the domain.

| Value | Description |
|---|---|
| `RequiresIndexDocuments` |  |
| `Processing` |  |
| `Active` |  |

### OptionStatus

- Kind: structure
- Provides the current status of an entity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreationDate` | timestamp | yes |  | The timestamp when the entity was created. |
| `UpdateDate` | timestamp | yes |  | The timestamp of the last time the entity was updated. |
| `UpdateVersion` | integer | no | range 0..; model default `0` | The latest version of the entity. |
| `State` | [OptionState](shapes-2.md#optionstate) | yes |  | The state of the entity. |
| `PendingDeletion` | boolean | no |  | Indicates whether the entity is being deleted. |

### OutboundConnection

- Kind: structure
- Specifies details about an outbound cross-cluster connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LocalDomainInfo` | [DomainInformationContainer](shapes-1.md#domaininformationcontainer) | no |  | Information about the source (local) domain. |
| `RemoteDomainInfo` | [DomainInformationContainer](shapes-1.md#domaininformationcontainer) | no |  | Information about the destination (remote) domain. |
| `ConnectionId` | string | no | length 10..256; pattern `^[a-z][a-z0-9\-]+$` | Unique identifier of the connection. |
| `ConnectionAlias` | string | no | length 2..100; pattern `^[a-zA-Z][a-zA-Z0-9\-\_]+$` | Name of the connection. |
| `ConnectionStatus` | [OutboundConnectionStatus](shapes-2.md#outboundconnectionstatus) | no |  | Status of the connection. |
| `ConnectionMode` | [ConnectionMode](shapes-1.md#connectionmode) | no |  | The connection mode. |
| `ConnectionProperties` | [ConnectionProperties](shapes-2.md#connectionproperties) | no |  | Properties for the outbound connection. |

### OutboundConnectionStatus

- Kind: structure
- The status of an outbound cross-cluster connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StatusCode` | [OutboundConnectionStatusCode](shapes-2.md#outboundconnectionstatuscode) | no |  | The status code for the outbound connection. Can be one of the following:<br>- VALIDATING - The outbound connection request is being validated.<br>- VALIDATION_FAILED - Validation failed for the connection request.<br>- PENDING_ACCEPTANCE: Outbound connection request is validated and is not yet accepted by the remote domain owner.<br>- APPROVED - Outbound connection has been approved by the remote domain owner for getting provisioned.<br>- PROVISIONING - Outbound connection request is in process.<br>- ACTIVE - Outbound connection is active and ready to use.<br>- REJECTING - Outbound connection rejection by remote domain owner is in progress.<br>- REJECTED - Outbound connection request is rejected by remote domain owner.<br>- DELETING - Outbound connection deletion is in progress.<br>- DELETED - Outbound connection is deleted and can no longer be used. |
| `Message` | string | no |  | Verbose information for the outbound connection. |

### OutboundConnectionStatusCode

- Kind: enum

| Value | Description |
|---|---|
| `VALIDATING` |  |
| `VALIDATION_FAILED` |  |
| `PENDING_ACCEPTANCE` |  |
| `APPROVED` |  |
| `PROVISIONING` |  |
| `ACTIVE` |  |
| `REJECTING` |  |
| `REJECTED` |  |
| `DELETING` |  |
| `DELETED` |  |

### OverallChangeStatus

- Kind: enum
- The overall status value of the domain configuration change.

| Value | Description |
|---|---|
| `PENDING` |  |
| `PROCESSING` |  |
| `COMPLETED` |  |
| `FAILED` |  |

### PackageAssociationConfiguration

- Kind: structure
- The configuration for associating a package with a domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyStoreAccessOption` | [KeyStoreAccessOption](shapes-1.md#keystoreaccessoption) | no |  | The configuration parameters to enable accessing the key store required by the package. |

### PackageConfiguration

- Kind: structure
- The configuration parameters for a package.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LicenseRequirement` | [RequirementLevel](shapes-2.md#requirementlevel) | yes |  | The license requirements for the package. |
| `LicenseFilepath` | string | no | length 0..256; pattern `^(?!.*\/\.{2,})(?!.*\.\.)[a-zA-Z0-9_.-]+(?:\/[a-zA-Z0-9_.-]+)*$` | The relative file path for the license associated with the package. |
| `ConfigurationRequirement` | [RequirementLevel](shapes-2.md#requirementlevel) | yes |  | The configuration requirements for the package. |
| `RequiresRestartForConfigurationUpdate` | boolean | no |  | This indicates whether a B/G deployment is required for updating the configuration that the plugin is prerequisite for. |

### PackageDetails

- Kind: structure
- Basic information about a package.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PackageID` | string | no | pattern `^([FG][0-9]+)$\|^(pkg-[a-f0-9]+)$` | The unique identifier of the package. |
| `PackageName` | string | no | length 3..256; pattern `^[a-z][a-z0-9\-]+$` | The user-specified name of the package. |
| `PackageType` | [PackageType](shapes-2.md#packagetype) | no |  | The type of package. |
| `PackageDescription` | string | no | length 0..1024 | User-specified description of the package. |
| `PackageStatus` | [PackageStatus](shapes-2.md#packagestatus) | no |  | The current status of the package. The available options are `AVAILABLE`, `COPYING`, `COPY_FAILED`, `VALIDATNG`, `VALIDATION_FAILED`, `DELETING`, and `DELETE_FAILED`. |
| `CreatedAt` | timestamp | no |  | The timestamp when the package was created. |
| `LastUpdatedAt` | timestamp | no |  | Date and time when the package was last updated. |
| `AvailablePackageVersion` | string | no |  | The package version. |
| `ErrorDetails` | [ErrorDetails](shapes-1.md#errordetails) | no |  | Additional information if the package is in an error state. Null otherwise. |
| `EngineVersion` | string | no | pattern `^Elasticsearch_[0-9]{1}\.[0-9]{1,2}$\|^OpenSearch_[0-9]{1,2}\.[0-9]{1,2}$` | Version of OpenSearch or Elasticsearch, in the format Elasticsearch_X.Y or OpenSearch_X.Y. Defaults to the latest version of OpenSearch. |
| `AvailablePluginProperties` | [PluginProperties](shapes-2.md#pluginproperties) | no |  | If the package is a `ZIP-PLUGIN` package, additional information about plugin properties. |
| `AvailablePackageConfiguration` | [PackageConfiguration](shapes-2.md#packageconfiguration) | no |  | This represents the available configuration parameters for the package. |
| `AllowListedUserList` | list<string> | no |  | A list of users who are allowed to view and associate the package. This field is only visible to the owner of a package. |
| `PackageOwner` | string | no | length 0..1024 | The owner of the package who is allowed to create and update a package and add users to the package scope. |
| `PackageVendingOptions` | [PackageVendingOptions](shapes-2.md#packagevendingoptions) | no |  | Package Vending Options for a package. |
| `PackageEncryptionOptions` | [PackageEncryptionOptions](shapes-2.md#packageencryptionoptions) | no |  | Encryption options for a package. |

### PackageDetailsForAssociation

- Kind: structure
- Details of a package that is associated with a domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PackageID` | string | yes | pattern `^([FG][0-9]+)$\|^(pkg-[a-f0-9]+)$` | Internal ID of the package that you want to associate with a domain. |
| `PrerequisitePackageIDList` | list<string> | no |  | List of package IDs that must be linked to the domain before or simultaneously with the package association. |
| `AssociationConfiguration` | [PackageAssociationConfiguration](shapes-2.md#packageassociationconfiguration) | no |  | The configuration parameters for associating the package with a domain. |

### PackageEncryptionOptions

- Kind: structure
- Encryption options for a package.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KmsKeyIdentifier` | string | no | length 1..500; pattern `.*` | KMS key ID for encrypting the package. |
| `EncryptionEnabled` | boolean | yes |  | Whether encryption is enabled for the package. |

### PackageScopeOperationEnum

- Kind: enum

| Value | Description |
|---|---|
| `ADD` |  |
| `OVERRIDE` |  |
| `REMOVE` |  |

### PackageSource

- Kind: structure
- The Amazon S3 location to import the package from.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3BucketName` | string | no | length 3..63 | The name of the Amazon S3 bucket containing the package. |
| `S3Key` | string | no | length 1..1024 | Key (file name) of the package. |

### PackageStatus

- Kind: enum

| Value | Description |
|---|---|
| `COPYING` |  |
| `COPY_FAILED` |  |
| `VALIDATING` |  |
| `VALIDATION_FAILED` |  |
| `AVAILABLE` |  |
| `DELETING` |  |
| `DELETED` |  |
| `DELETE_FAILED` |  |

### PackageType

- Kind: enum

| Value | Description |
|---|---|
| `TXT-DICTIONARY` |  |
| `ZIP-PLUGIN` |  |
| `PACKAGE-LICENSE` |  |
| `PACKAGE-CONFIG` |  |

### PackageVendingOptions

- Kind: structure
- Configuration options for determining whether a package can be made available for use by other users.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VendingEnabled` | boolean | yes |  | Indicates whether the package vending feature is enabled, allowing the package to be used by other users. |

### PackageVersionHistory

- Kind: structure
- Details about a package version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PackageVersion` | string | no |  | The package version. |
| `CommitMessage` | string | no | length 0..160 | A message associated with the package version when it was uploaded. |
| `CreatedAt` | timestamp | no |  | The date and time when the package was created. |
| `PluginProperties` | [PluginProperties](shapes-2.md#pluginproperties) | no |  | Additional information about plugin properties if the package is a `ZIP-PLUGIN` package. |
| `PackageConfiguration` | [PackageConfiguration](shapes-2.md#packageconfiguration) | no |  | The configuration details for a specific version of a package. |

### PauseState

- Kind: enum
- The state of the automated snapshot pause. Valid values are `Active`, `Completed`, `Scheduled`, and `Disabled`.

| Value | Description |
|---|---|
| `Active` |  |
| `Completed` |  |
| `Scheduled` |  |
| `Disabled` |  |

### PluginProperties

- Kind: structure
- Basic information about the plugin.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 0..1024 | The name of the plugin. |
| `Description` | string | no | length 0..1024 | The description of the plugin. |
| `Version` | string | no | length 0..1024 | The version of the plugin. |
| `ClassName` | string | no | length 0..1024 | The name of the class to load. |
| `UncompressedSizeInBytes` | long | no |  | The uncompressed size of the plugin. |

### PrincipalType

- Kind: enum

| Value | Description |
|---|---|
| `AWS_ACCOUNT` |  |
| `AWS_SERVICE` |  |

### PrometheusDirectQueryDataSource

- Kind: structure
- Configuration details for a Prometheus data source that can be used for direct queries.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleArn` | string | yes | length 32..200; pattern `^arn:aws[a-zA-Z-]*:iam::\d{12}:role(\/service-role)?\/[A-Za-z0-9+=,.@\-_]{1,64}$` | The unique identifier of the IAM role that grants OpenSearch Service permission to access the specified data source. |
| `WorkspaceArn` | string | yes | pattern `^arn:aws[a-zA-Z-]*:aps:[a-z0-9-]+:[0-9]{12}:workspace\/ws-[a-z0-9-]*$` | The unique identifier of the Amazon Managed Prometheus Workspace that is associated with the specified data source. |

### PropertyValueType

- Kind: enum

| Value | Description |
|---|---|
| `PLAIN_TEXT` |  |
| `STRINGIFIED_JSON` |  |

### RecurringCharge

- Kind: structure
- Contains the specific price and frequency of a recurring charges for an OpenSearch Reserved Instance, or for a Reserved Instance offering.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RecurringChargeAmount` | double | no |  | The monetary amount of the recurring charge. |
| `RecurringChargeFrequency` | string | no |  | The frequency of the recurring charge. |

### ReplicationPeer

- Kind: structure
- A domain that another domain replicates with, and the state of that relationship.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PeerDomainArn` | string | no | length 1..512; pattern `^arn:aws[a-z\-]*:[a-z]+:[a-z0-9\-]+:[0-9]+:domain\/[a-z0-9\-]+$` | The Amazon Resource Name (ARN) of the peer domain. |
| `PeerRole` | [ReplicationRole](shapes-2.md#replicationrole) | no |  | The peer's role in the relationship, either `PRIMARY` or `SECONDARY`. |
| `Status` | [ReplicationStatus](shapes-2.md#replicationstatus) | no |  | The state of the relationship:<br>- `PENDING_SETUP` - replication is being established.<br>- `ACTIVE` - replication is running.<br>- `SWITCHING_OVER` - a planned promotion is in progress.<br>- `FAILING_OVER` - an unplanned promotion is in progress.<br>- `PENDING_REMOVAL` - replication is being stopped.<br>- `DETACHED` - the relationship has ended.<br>- `EJECTED` - a failover promoted the other domain. The former primary keeps the data it had when it was ejected and stays read-only until you remove the peer, or discard that data and pair again.<br>- `FAILED` - setup or teardown could not complete. You can still remove the relationship.<br>A relationship that is removed successfully no longer appears in `Peers`. |
| `StatusMessage` | string | no | length 0..2048 | An explanation of why the relationship is in its current state, when more detail is available. |

### ReplicationRole

- Kind: enum

| Value | Description |
|---|---|
| `PRIMARY` |  |
| `SECONDARY` |  |

### ReplicationStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING_SETUP` |  |
| `ACTIVE` |  |
| `SWITCHING_OVER` |  |
| `FAILING_OVER` |  |
| `PENDING_REMOVAL` |  |
| `DETACHED` |  |
| `EJECTED` |  |
| `FAILED` |  |

### RequirementLevel

- Kind: enum

| Value | Description |
|---|---|
| `REQUIRED` |  |
| `OPTIONAL` |  |
| `NONE` |  |

### ReservedInstance

- Kind: structure
- Details of an OpenSearch Reserved Instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReservationName` | string | no | length 5..64; pattern `.*` | The customer-specified identifier to track this reservation. |
| `ReservedInstanceId` | string | no | length 36..36; pattern `^\p{XDigit}{8}-\p{XDigit}{4}-\p{XDigit}{4}-\p{XDigit}{4}-\p{XDigit}{12}$` | The unique identifier for the reservation. |
| `BillingSubscriptionId` | long | no |  | The unique identifier of the billing subscription. |
| `ReservedInstanceOfferingId` | string | no |  | The unique identifier of the Reserved Instance offering. |
| `InstanceType` | [OpenSearchPartitionInstanceType](shapes-2.md#opensearchpartitioninstancetype) | no |  | The OpenSearch instance type offered by theReserved Instance offering. |
| `StartTime` | timestamp | no |  | The date and time when the reservation was purchased. |
| `Duration` | integer | no | model default `0` | The duration, in seconds, for which the OpenSearch instance is reserved. |
| `FixedPrice` | double | no |  | The upfront fixed charge you will paid to purchase the specific Reserved Instance offering. |
| `UsagePrice` | double | no |  | The hourly rate at which you're charged for the domain using this Reserved Instance. |
| `CurrencyCode` | string | no |  | The currency code for the offering. |
| `InstanceCount` | integer | no | model default `0` | The number of OpenSearch instances that have been reserved. |
| `State` | string | no |  | The state of the Reserved Instance. |
| `PaymentOption` | [ReservedInstancePaymentOption](shapes-2.md#reservedinstancepaymentoption) | no |  | The payment option as defined in the Reserved Instance offering. |
| `RecurringCharges` | list<[RecurringCharge](shapes-2.md#recurringcharge)> | no |  | The recurring charge to your account, regardless of whether you create any domains using the Reserved Instance offering. |

### ReservedInstanceOffering

- Kind: structure
- Details of an OpenSearch Reserved Instance offering.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReservedInstanceOfferingId` | string | no | length 36..36; pattern `^\p{XDigit}{8}-\p{XDigit}{4}-\p{XDigit}{4}-\p{XDigit}{4}-\p{XDigit}{12}$` | The unique identifier of the Reserved Instance offering. |
| `InstanceType` | [OpenSearchPartitionInstanceType](shapes-2.md#opensearchpartitioninstancetype) | no |  | The OpenSearch instance type offered by the Reserved Instance offering. |
| `Duration` | integer | no | model default `0` | The duration, in seconds, for which the offering will reserve the OpenSearch instance. |
| `FixedPrice` | double | no |  | The upfront fixed charge you will pay to purchase the specific Reserved Instance offering. |
| `UsagePrice` | double | no |  | The hourly rate at which you're charged for the domain using this Reserved Instance. |
| `CurrencyCode` | string | no |  | The currency code for the Reserved Instance offering. |
| `PaymentOption` | [ReservedInstancePaymentOption](shapes-2.md#reservedinstancepaymentoption) | no |  | Payment option for the Reserved Instance offering |
| `RecurringCharges` | list<[RecurringCharge](shapes-2.md#recurringcharge)> | no |  | The recurring charge to your account, regardless of whether you creates any domains using the offering. |

### ReservedInstancePaymentOption

- Kind: enum

| Value | Description |
|---|---|
| `ALL_UPFRONT` |  |
| `PARTIAL_UPFRONT` |  |
| `NO_UPFRONT` |  |

### ResourceAlreadyExistsException

- Kind: structure (error, client, HTTP 409)
- An exception for creating a resource that already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A description of the error. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 409)
- An exception for accessing or deleting a resource that doesn't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A description of the error. |

### RetentionAction

- Kind: enum
- The action that ends the retention period. `RollbackToPrimaryCluster` moves the domain back to the primary cluster. `DeletePrimaryCluster` deletes the primary cluster.

| Value | Description |
|---|---|
| `RollbackToPrimaryCluster` |  |
| `DeletePrimaryCluster` |  |

### RetentionOptions

- Kind: union
- Controls how long the cluster that you cut over from is kept after cutover completes. Specify exactly one of `RetentionInHours` or `RetentionAction`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RetentionInHours` | integer | no |  | The number of hours to keep the cluster that you cut over from. The retention period starts when cutover completes. The minimum is 1 hour. In an `UpdateClone` response after cutover completes, this value is the number of hours remaining in the retention period, rounded up. |
| `RetentionAction` | [RetentionAction](shapes-2.md#retentionaction) | no |  | Ends the retention period now. Valid only after cutover completes. |

### RolesKeyIdCOption

- Kind: enum

| Value | Description |
|---|---|
| `GroupName` |  |
| `GroupId` |  |

### RollbackOnDisable

- Kind: enum
- The rollback state while disabling Auto-Tune for the domain.

| Value | Description |
|---|---|
| `NO_ROLLBACK` |  |
| `DEFAULT_ROLLBACK` |  |

### RollbackServiceSoftwareOptions

- Kind: structure
- Details about the rollback options for a service software update.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CurrentVersion` | string | no |  | The current service software version on the domain. |
| `NewVersion` | string | no |  | The service software version that the domain will roll back to. |
| `RollbackAvailable` | boolean | no |  | Whether a service software rollback is available for the domain. |
| `Description` | string | no |  | A description of the rollback status. |

### S3GlueDataCatalog

- Kind: structure
- Information about the Amazon S3 Glue Data Catalog.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleArn` | string | no | length 20..2048; pattern `^arn:(aws\|aws\-cn\|aws\-us\-gov\|aws\-iso\|aws\-iso\-b):iam::[0-9]+:role\/` | >The Amazon Resource Name (ARN) for the S3 Glue Data Catalog. |

### S3TablesEncryptionConfiguration

- Kind: structure
- Encryption settings for the tables in a service-managed Amazon S3 Tables catalog.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | Whether to encrypt the tables with the AWS KMS key specified in `KmsKeyArn`. |
| `KmsKeyArn` | string | no | length 20..2048; pattern `^arn:aws[a-zA-Z-]*:kms:[a-z0-9-]+:[0-9]{12}:key/[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The ARN of the AWS KMS key to encrypt the tables with. Takes the form `arn:aws:kms:region:account-id:key/key-id`. |

### S3VectorsEngine

- Kind: structure
- Options for enabling S3 vectors engine features on the specified domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | Enables S3 vectors engine features. |

### SAMLIdp

- Kind: structure
- The SAML identity povider information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetadataContent` | string | yes | length 1..1048576 | The metadata of the SAML application, in XML format. |
| `EntityId` | string | yes | length 8..512 | The unique entity ID of the application in the SAML identity provider. |

### SAMLOptionsInput

- Kind: structure
- The SAML authentication configuration for an Amazon OpenSearch Service domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | True to enable SAML authentication for a domain. |
| `Idp` | [SAMLIdp](shapes-2.md#samlidp) | no |  | The SAML Identity Provider's information. |
| `MasterUserName` | string | no | length 1..64; pattern `.*`; sensitive | The SAML master user name, which is stored in the domain's internal user database. |
| `MasterBackendRole` | string | no | length 1..256 | The backend role that the SAML master user is mapped to. |
| `SubjectKey` | string | no |  | Element of the SAML assertion to use for the user name. Default is `NameID`. |
| `RolesKey` | string | no |  | Element of the SAML assertion to use for backend roles. Default is `roles`. |
| `SessionTimeoutMinutes` | integer | no |  | The duration, in minutes, after which a user session becomes inactive. Acceptable values are between 1 and 1440, and the default value is 60. |

### SAMLOptionsOutput

- Kind: structure
- Describes the SAML application configured for the domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | True if SAML is enabled. |
| `Idp` | [SAMLIdp](shapes-2.md#samlidp) | no |  | Describes the SAML identity provider's information. |
| `SubjectKey` | string | no |  | The key used for matching the SAML subject attribute. |
| `RolesKey` | string | no |  | The key used for matching the SAML roles attribute. |
| `SessionTimeoutMinutes` | integer | no |  | The duration, in minutes, after which a user session becomes inactive. |

### SavedObjectIdentifier

- Kind: structure
- Identifies a specific saved object by its type and unique identifier.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | yes |  | The type of the saved object, such as `dashboard`, `visualization`, `index-pattern`, `search`, or `query`. |
| `id` | string | yes |  | The unique identifier of the saved object. |

### ScheduleAt

- Kind: enum

| Value | Description |
|---|---|
| `NOW` |  |
| `TIMESTAMP` |  |
| `OFF_PEAK_WINDOW` |  |

### ScheduledAction

- Kind: structure
- Information about a scheduled configuration change for an OpenSearch Service domain. This actions can be a [service software update](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/service-software.html) or a [blue/green Auto-Tune enhancement](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/auto-tune.html#auto-tune-types).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes |  | The unique identifier of the scheduled action. |
| `Type` | [ActionType](shapes-1.md#actiontype) | yes |  | The type of action that will be taken on the domain. |
| `Severity` | [ActionSeverity](shapes-1.md#actionseverity) | yes |  | The severity of the action. |
| `ScheduledTime` | long | yes |  | The time when the change is scheduled to happen. |
| `Description` | string | no |  | A description of the action to be taken. |
| `ScheduledBy` | [ScheduledBy](shapes-2.md#scheduledby) | no |  | Whether the action was scheduled manually (`CUSTOMER`, or by OpenSearch Service automatically (`SYSTEM`). |
| `Status` | [ActionStatus](shapes-1.md#actionstatus) | no |  | The current status of the scheduled action. |
| `Mandatory` | boolean | no |  | Whether the action is required or optional. |
| `Cancellable` | boolean | no |  | Whether or not the scheduled action is cancellable. |

### ScheduledAutoTuneActionType

- Kind: enum
- The Auto-Tune action type.

| Value | Description |
|---|---|
| `JVM_HEAP_SIZE_TUNING` |  |
| `JVM_YOUNG_GEN_TUNING` |  |

### ScheduledAutoTuneDetails

- Kind: structure
- Specifies details about a scheduled Auto-Tune action. For more information, see [Auto-Tune for Amazon OpenSearch Service](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/auto-tune.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Date` | timestamp | no |  | The date and time when the Auto-Tune action is scheduled for the domain. |
| `ActionType` | [ScheduledAutoTuneActionType](shapes-2.md#scheduledautotuneactiontype) | no |  | The type of Auto-Tune action. |
| `Action` | string | no |  | A description of the Auto-Tune action. |
| `Severity` | [ScheduledAutoTuneSeverityType](shapes-2.md#scheduledautotuneseveritytype) | no |  | The severity of the Auto-Tune action. Valid values are `LOW`, `MEDIUM`, and `HIGH`. |

### ScheduledAutoTuneSeverityType

- Kind: enum
- The Auto-Tune action severity.

| Value | Description |
|---|---|
| `LOW` |  |
| `MEDIUM` |  |
| `HIGH` |  |

### ScheduledBy

- Kind: enum

| Value | Description |
|---|---|
| `CUSTOMER` |  |
| `SYSTEM` |  |

### SecurityLakeDirectQueryDataSource

- Kind: structure
- Configuration details for a Security Lake data source that can be used for direct queries.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleArn` | string | yes | length 32..200; pattern `^arn:aws[a-zA-Z-]*:iam::\d{12}:role(\/service-role)?\/[A-Za-z0-9+=,.@\-_]{1,64}$` | The unique identifier of the IAM role that grants OpenSearch Service permission to access the specified data source. |

### ServerlessVectorAcceleration

- Kind: structure
- Configuration for serverless vector acceleration, which provides [GPU-accelerated](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/gpu-acceleration-vector-index.html) vector search capabilities for improved performance on vector workloads.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | Specifies whether serverless vector acceleration is enabled for the domain. |

### ServiceManagedS3TablesCatalog

- Kind: structure
- Configuration for an Amazon S3 Tables catalog that OpenSearch Service creates and manages for the domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EncryptionConfiguration` | [S3TablesEncryptionConfiguration](shapes-2.md#s3tablesencryptionconfiguration) | no |  | Encryption settings for the tables in the catalog. |

### ServiceOptions

- Kind: structure
- Options for the service, such as the supported Regions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SupportedRegions` | list<string> | no |  | The list of supported Regions for the service. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- An exception for when a request would cause a service quota to be exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A description of the error. |

### ServiceSoftwareOptions

- Kind: structure
- The current status of the service software for an Amazon OpenSearch Service domain. For more information, see [Service software updates in Amazon OpenSearch Service](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/service-software.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CurrentVersion` | string | no |  | The current service software version present on the domain. |
| `NewVersion` | string | no |  | The new service software version, if one is available. |
| `UpdateAvailable` | boolean | no |  | True if you're able to update your service software version. False if you can't update your service software version. |
| `Cancellable` | boolean | no |  | True if you're able to cancel your service software version update. False if you can't cancel your service software update. |
| `UpdateStatus` | [DeploymentStatus](shapes-1.md#deploymentstatus) | no |  | The status of your service software update. |
| `Description` | string | no |  | A description of the service software update status. |
| `AutomatedUpdateDate` | timestamp | no |  | The timestamp, in Epoch time, until which you can manually request a service software update. After this date, we automatically update your service software. |
| `OptionalDeployment` | boolean | no |  | True if a service software is never automatically updated. False if a service software is automatically updated after the automated update date. |

### SkipUnavailableStatus

- Kind: enum
- The status of `SkipUnavailable` setting for the outbound connection.<br>- ENABLED - The `SkipUnavailable` setting is enabled for the connection.<br>- DISABLED - The `SkipUnavailable` setting is disabled for the connection.

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### SlotNotAvailableException

- Kind: structure (error, client, HTTP 409)
- An exception for attempting to schedule a domain action during an unavailable time slot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SlotSuggestions` | list<long> | no |  | Alternate time slots during which OpenSearch Service has available capacity to schedule a domain action. |
| `message` | string | no |  | A description of the error. |

### SnapshotOptions

- Kind: structure
- The time, in UTC format, when OpenSearch Service takes a daily automated snapshot of the specified domain. Default is `0` hours.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutomatedSnapshotStartHour` | integer | no |  | The time, in UTC format, when OpenSearch Service takes a daily automated snapshot of the specified domain. Default is `0` hours. |

### SnapshotOptionsStatus

- Kind: structure
- Container for information about a daily automated snapshot for an OpenSearch Service domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Options` | [SnapshotOptions](shapes-2.md#snapshotoptions) | yes |  | The daily snapshot options specified for the domain. |
| `Status` | [OptionStatus](shapes-2.md#optionstatus) | yes |  | The status of a daily automated snapshot. |

### SoftwareUpdateOptions

- Kind: structure
- Options for configuring service software updates for a domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoSoftwareUpdateEnabled` | boolean | no |  | Whether automatic service software updates are enabled for the domain. |
| `UseLatestServiceSoftwareForBlueGreen` | boolean | no |  | Whether the domain should use the latest service software version during a blue/green deployment. If enabled, the domain will automatically use the latest available service software when a blue/green deployment is triggered. |

### SoftwareUpdateOptionsStatus

- Kind: structure
- The status of the service software options for a domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Options` | [SoftwareUpdateOptions](shapes-2.md#softwareupdateoptions) | no |  | The service software update options for a domain. |
| `Status` | [OptionStatus](shapes-2.md#optionstatus) | no |  | The status of service software update options, including creation date and last updated date. |

### StorageType

- Kind: structure
- A list of storage types for an Amazon OpenSearch Service domain that are available for a given intance type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StorageTypeName` | string | no |  | The name of the storage type. |
| `StorageSubTypeName` | string | no |  | The storage sub-type, such as `gp3` or `io1`. |
| `StorageTypeLimits` | list<[StorageTypeLimit](shapes-2.md#storagetypelimit)> | no |  | Limits that are applicable for the given storage type. |

### StorageTypeLimit

- Kind: structure
- Limits that are applicable for the given Amazon OpenSearch Service storage type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LimitName` | string | no |  | Name of storage limits that are applicable for the given storage type. If `StorageType` is `ebs`, the following options are available:<br>- MinimumVolumeSize - Minimum volume size that is available for the given storage type. Can be empty if not applicable.<br>- MaximumVolumeSize - Maximum volume size that is available for the given storage type. Can be empty if not applicable.<br>- MaximumIops - Maximum amount of IOPS that is available for the given the storage type. Can be empty if not applicable.<br>- MinimumIops - Minimum amount of IOPS that is available for the given the storage type. Can be empty if not applicable.<br>- MaximumThroughput - Maximum amount of throughput that is available for the given the storage type. Can be empty if not applicable.<br>- MinimumThroughput - Minimum amount of throughput that is available for the given the storage type. Can be empty if not applicable. |
| `LimitValues` | list<string> | no |  | The limit values. |

### SubjectKeyIdCOption

- Kind: enum

| Value | Description |
|---|---|
| `UserName` |  |
| `UserId` |  |
| `Email` |  |

### TLSSecurityPolicy

- Kind: enum

| Value | Description |
|---|---|
| `Policy-Min-TLS-1-0-2019-07` |  |
| `Policy-Min-TLS-1-2-2019-07` |  |
| `Policy-Min-TLS-1-2-PFS-2023-10` |  |
| `Policy-Min-TLS-1-2-RFC9151-FIPS-2024-08` |  |
| `Policy-Min-TLS-1-2-FIPS-PQ-2026-10` |  |

### Tag

- Kind: structure
- A tag (key-value pair) for an Amazon OpenSearch Service resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128; pattern `.*` | The tag key. Tag keys must be unique for the domain to which they are attached. |
| `Value` | string | yes | length 0..256; pattern `.*` | The value assigned to the corresponding tag key. Tag values can be null and don't have to be unique in a tag set. For example, you can have a key value pair in a tag set of `project : Trinity` and `cost-center : Trinity` |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling. Reduce the frequency of your requests and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A description of the error. |

### TimeUnit

- Kind: enum
- The unit of a maintenance schedule duration. Valid value is `HOUR`.

| Value | Description |
|---|---|
| `HOURS` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/opensearch/service/2021-01-01/opensearch-2021-01-01.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).
- Deprecated: the model description of the data type `AutoTuneMaintenanceSchedule` says "This object is deprecated. Use the domain's off-peak window to schedule Auto-Tune optimizations. For migration instructions, see Migrating from Auto-Tune maintenance windows.".
- Deprecated: members of the data type `AutoTuneOptions`: the model description of `MaintenanceSchedules` says "DEPRECATED. Use off-peak window instead.".
- Mentions deprecation: members of the data type `AutoTuneOptionsInput`: the model description of `MaintenanceSchedules` says "A list of maintenance schedules during which Auto-Tune can deploy changes. Maintenance windows are deprecated and have been replaced with off-peak windows." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).

## Related

- [README](README.md)
