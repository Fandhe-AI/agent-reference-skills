---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/securityhub/service/2018-10-26/securityhub-2018-10-26.json
---

# AWS SecurityHub data types (securityhub) (part 4/9)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `securityhub`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/securityhub/service/2018-10-26/securityhub-2018-10-26.json#L14379-L14392 (shape `AwsMskClusterClusterInfoClientAuthenticationSaslIamDetails`, lines 14379-14392 of the model file, verbatim):

```json
    "com.amazonaws.securityhub#AwsMskClusterClusterInfoClientAuthenticationSaslIamDetails": {
      "type": "structure",
      "members": {
        "Enabled": {
          "target": "com.amazonaws.securityhub#Boolean",
          "traits": {
            "smithy.api#documentation": "<p>\n            Indicates whether SASL/IAM authentication is enabled or not.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>\n            Details for SASL/IAM client authentication.</p>"
      }
    },
```

## Options / Props

### AwsEcsContainerDetails

- Kind: structure
- Provides information about an Amazon ECS container.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | pattern `\S` | The name of the container. |
| `Image` | string | no | pattern `\S` | The image used for the container. |
| `MountPoints` | list<[AwsMountPoint](shapes-4.md#awsmountpoint)> | no |  | The mount points for data volumes in your container. |
| `Privileged` | boolean | no |  | When this parameter is true, the container is given elevated privileges on the host container instance (similar to the root user). |

### AwsEcsTaskDetails

- Kind: structure
- Provides details about a task in a cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterArn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the cluster that hosts the task. |
| `TaskDefinitionArn` | string | no | pattern `\S` | The ARN of the task definition that creates the task. |
| `Version` | string | no | pattern `\S` | The version counter for the task. |
| `CreatedAt` | string | no | pattern `\S` | The Unix timestamp for the time when the task was created. More specifically, it's for the time when the task entered the `PENDING` state. |
| `StartedAt` | string | no | pattern `\S` | The Unix timestamp for the time when the task started. More specifically, it's for the time when the task transitioned from the `PENDING` state to the `RUNNING` state. |
| `StartedBy` | string | no | pattern `\S` | The tag specified when a task is started. If an Amazon ECS service started the task, the `startedBy` parameter contains the deployment ID of that service. |
| `Group` | string | no | pattern `\S` | The name of the task group that's associated with the task. |
| `Volumes` | list<[AwsEcsTaskVolumeDetails](shapes-3.md#awsecstaskvolumedetails)> | no |  | Details about the data volume that is used in a task definition. |
| `Containers` | list<[AwsEcsContainerDetails](shapes-4.md#awsecscontainerdetails)> | no |  | The containers that are associated with the task. |

### AwsLambdaLayerVersionDetails

- Kind: structure
- Details about a Lambda layer version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Version` | long | no |  | The version number. |
| `CompatibleRuntimes` | list<string> | no |  | The layer's compatible [function runtimes](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html).<br>The following list includes deprecated runtimes. For more information, see [Runtime deprecation policy](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html#runtime-support-policy) in the Lambda Developer Guide.<br>Array Members: Maximum number of 5 items.<br>Valid Values: `nodejs \| nodejs4.3 \| nodejs6.10 \| nodejs8.10 \| nodejs10.x \| nodejs12.x \| nodejs14.x \| nodejs16.x \| java8 \| java8.al2 \| java11 \| python2.7 \| python3.6 \| python3.7 \| python3.8 \| python3.9 \| dotnetcore1.0 \| dotnetcore2.0 \| dotnetcore2.1 \| dotnetcore3.1 \| dotnet6 \| nodejs4.3-edge \| go1.x \| ruby2.5 \| ruby2.7 \| provided \| provided.al2 \| nodejs18.x \| python3.10 \| java17 \| ruby3.2 \| python3.11 \| nodejs20.x \| provided.al2023 \| python3.12 \| java21` |
| `CreatedDate` | string | no | pattern `\S` | Indicates when the version was created.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |

### AwsMountPoint

- Kind: structure
- Details for a volume mount point that's used in a container definition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceVolume` | string | no | pattern `\S` | The name of the volume to mount. Must be a volume name referenced in the `name` parameter of task definition `volume`. |
| `ContainerPath` | string | no | pattern `\S` | The path on the container to mount the host volume at. |

### AwsMskClusterClusterInfoClientAuthenticationDetails

- Kind: structure
- Provides details about different modes of client authentication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Sasl` | [AwsMskClusterClusterInfoClientAuthenticationSaslDetails](shapes-4.md#awsmskclusterclusterinfoclientauthenticationsasldetails) | no |  | Provides details for client authentication using SASL. |
| `Unauthenticated` | [AwsMskClusterClusterInfoClientAuthenticationUnauthenticatedDetails](shapes-4.md#awsmskclusterclusterinfoclientauthenticationunauthenticateddetails) | no |  | Provides details for allowing no client authentication. |
| `Tls` | [AwsMskClusterClusterInfoClientAuthenticationTlsDetails](shapes-4.md#awsmskclusterclusterinfoclientauthenticationtlsdetails) | no |  | Provides details for client authentication using TLS. |

### AwsMskClusterClusterInfoClientAuthenticationSaslDetails

- Kind: structure
- Provides details for client authentication using SASL.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Iam` | [AwsMskClusterClusterInfoClientAuthenticationSaslIamDetails](shapes-4.md#awsmskclusterclusterinfoclientauthenticationsasliamdetails) | no |  | Provides details for SASL client authentication using IAM. |
| `Scram` | [AwsMskClusterClusterInfoClientAuthenticationSaslScramDetails](shapes-4.md#awsmskclusterclusterinfoclientauthenticationsaslscramdetails) | no |  | Details for SASL client authentication using SCRAM. |

### AwsMskClusterClusterInfoClientAuthenticationSaslIamDetails

- Kind: structure
- Details for SASL/IAM client authentication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | Indicates whether SASL/IAM authentication is enabled or not. |

### AwsMskClusterClusterInfoClientAuthenticationSaslScramDetails

- Kind: structure
- Details for SASL/SCRAM client authentication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | Indicates whether SASL/SCRAM authentication is enabled or not. |

### AwsMskClusterClusterInfoClientAuthenticationTlsDetails

- Kind: structure
- Provides details for client authentication using TLS.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateAuthorityArnList` | list<string> | no |  | List of Amazon Web Services Private CA Amazon Resource Names (ARNs). Amazon Web Services Private CA enables creation of private certificate authority (CA) hierarchies, including root and subordinate CAs, without the investment and maintenance costs of operating an on-premises CA. |
| `Enabled` | boolean | no |  | Indicates whether TLS authentication is enabled or not. |

### AwsMskClusterClusterInfoClientAuthenticationUnauthenticatedDetails

- Kind: structure
- Provides details for allowing no client authentication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | Indicates whether unauthenticated is allowed or not. |

### AwsMskClusterClusterInfoDetails

- Kind: structure
- Provide details about an Amazon Managed Streaming for Apache Kafka (Amazon MSK) cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EncryptionInfo` | [AwsMskClusterClusterInfoEncryptionInfoDetails](shapes-4.md#awsmskclusterclusterinfoencryptioninfodetails) | no |  | Includes encryption-related information, such as the KMS key used for encrypting data at rest and whether you want Amazon MSK to encrypt your data in transit. |
| `CurrentVersion` | string | no | pattern `\S` | The current version of the cluster. |
| `NumberOfBrokerNodes` | integer | no |  | The number of broker nodes in the cluster. |
| `ClusterName` | string | no | pattern `\S` | The name of the cluster. |
| `ClientAuthentication` | [AwsMskClusterClusterInfoClientAuthenticationDetails](shapes-4.md#awsmskclusterclusterinfoclientauthenticationdetails) | no |  | Provides information for different modes of client authentication. |
| `EnhancedMonitoring` | string | no | pattern `\S` | Specifies the level of monitoring for the cluster. |

### AwsMskClusterClusterInfoEncryptionInfoDetails

- Kind: structure
- Includes encryption-related information, such as the KMS key used for encrypting data at rest and whether you want MSK to encrypt your data in transit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EncryptionInTransit` | [AwsMskClusterClusterInfoEncryptionInfoEncryptionInTransitDetails](shapes-4.md#awsmskclusterclusterinfoencryptioninfoencryptionintransitdetails) | no |  | The settings for encrypting data in transit. |
| `EncryptionAtRest` | [AwsMskClusterClusterInfoEncryptionInfoEncryptionAtRestDetails](shapes-4.md#awsmskclusterclusterinfoencryptioninfoencryptionatrestdetails) | no |  | The data-volume encryption details. You can't update encryption at rest settings for existing clusters. |

### AwsMskClusterClusterInfoEncryptionInfoEncryptionAtRestDetails

- Kind: structure
- The data-volume encryption details. You can't update encryption at rest settings for existing clusters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataVolumeKMSKeyId` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the KMS key for encrypting data at rest. If you don't specify a KMS key, MSK creates one for you and uses it. |

### AwsMskClusterClusterInfoEncryptionInfoEncryptionInTransitDetails

- Kind: structure
- The settings for encrypting data in transit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InCluster` | boolean | no |  | When set to `true`, it indicates that data communication among the broker nodes of the cluster is encrypted. When set to `false`, the communication happens in plain text. The default value is `true`. |
| `ClientBroker` | string | no | pattern `\S` | Indicates the encryption setting for data in transit between clients and brokers. |

### AwsMskClusterDetails

- Kind: structure
- Provides details about an Amazon Managed Streaming for Apache Kafka (Amazon MSK) cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterInfo` | [AwsMskClusterClusterInfoDetails](shapes-4.md#awsmskclusterclusterinfodetails) | no |  | Provides information about a cluster. |

### AwsNetworkFirewallFirewallDetails

- Kind: structure
- Details about an Network Firewall firewall.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeleteProtection` | boolean | no |  | Whether the firewall is protected from deletion. If set to `true`, then the firewall cannot be deleted. |
| `Description` | string | no | pattern `\S` | A description of the firewall. |
| `FirewallArn` | string | no | pattern `\S` | The ARN of the firewall. |
| `FirewallId` | string | no | pattern `\S` | The identifier of the firewall. |
| `FirewallName` | string | no | pattern `\S` | A descriptive name of the firewall. |
| `FirewallPolicyArn` | string | no | pattern `\S` | The ARN of the firewall policy. |
| `FirewallPolicyChangeProtection` | boolean | no |  | Whether the firewall is protected from a change to the firewall policy. If set to `true`, you cannot associate a different policy with the firewall. |
| `SubnetChangeProtection` | boolean | no |  | Whether the firewall is protected from a change to the subnet associations. If set to `true`, you cannot map different subnets to the firewall. |
| `SubnetMappings` | list<[AwsNetworkFirewallFirewallSubnetMappingsDetails](shapes-4.md#awsnetworkfirewallfirewallsubnetmappingsdetails)> | no |  | The public subnets that Network Firewall uses for the firewall. Each subnet must belong to a different Availability Zone. |
| `VpcId` | string | no | pattern `\S` | The identifier of the VPC where the firewall is used. |

### AwsNetworkFirewallFirewallSubnetMappingsDetails

- Kind: structure
- A public subnet that Network Firewall uses for the firewall.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubnetId` | string | no | pattern `\S` | The identifier of the subnet |

### AwsOpenSearchServiceDomainAdvancedSecurityOptionsDetails

- Kind: structure
- Provides information about domain access control options.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | Enables fine-grained access control. |
| `InternalUserDatabaseEnabled` | boolean | no |  | Enables the internal user database. |
| `MasterUserOptions` | [AwsOpenSearchServiceDomainMasterUserOptionsDetails](shapes-4.md#awsopensearchservicedomainmasteruseroptionsdetails) | no |  | Specifies information about the master user of the domain. |

### AwsOpenSearchServiceDomainClusterConfigDetails

- Kind: structure
- Details about the configuration of an OpenSearch cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceCount` | integer | no |  | The number of data nodes to use in the OpenSearch domain. |
| `WarmEnabled` | boolean | no |  | Whether UltraWarm is enabled. |
| `WarmCount` | integer | no |  | The number of UltraWarm instances. |
| `DedicatedMasterEnabled` | boolean | no |  | Whether to use a dedicated master node for the OpenSearch domain. A dedicated master node performs cluster management tasks, but does not hold data or respond to data upload requests. |
| `ZoneAwarenessConfig` | [AwsOpenSearchServiceDomainClusterConfigZoneAwarenessConfigDetails](shapes-4.md#awsopensearchservicedomainclusterconfigzoneawarenessconfigdetails) | no |  | Configuration options for zone awareness. Provided if `ZoneAwarenessEnabled` is `true`. |
| `DedicatedMasterCount` | integer | no |  | The number of instances to use for the master node. If this attribute is specified, then `DedicatedMasterEnabled` must be `true`. |
| `InstanceType` | string | no | pattern `\S` | The instance type for your data nodes.<br>For a list of valid values, see [Supported instance types in Amazon OpenSearch Service](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/supported-instance-types.html) in the Amazon OpenSearch Service Developer Guide. |
| `WarmType` | string | no | pattern `\S` | The type of UltraWarm instance. |
| `ZoneAwarenessEnabled` | boolean | no |  | Whether to enable zone awareness for the OpenSearch domain. When zone awareness is enabled, OpenSearch Service allocates the cluster's nodes and replica index shards across Availability Zones (AZs) in the same Region. This prevents data loss and minimizes downtime if a node or data center fails. |
| `DedicatedMasterType` | string | no | pattern `\S` | The hardware configuration of the computer that hosts the dedicated master node.<br>If this attribute is specified, then `DedicatedMasterEnabled` must be `true`. |

### AwsOpenSearchServiceDomainClusterConfigZoneAwarenessConfigDetails

- Kind: structure
- Configuration options for zone awareness.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityZoneCount` | integer | no |  | The number of Availability Zones that the domain uses. Valid values are `2` or `3`. The default is `2`. |

### AwsOpenSearchServiceDomainDetails

- Kind: structure
- Information about an Amazon OpenSearch Service domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | pattern `\S` | The ARN of the OpenSearch Service domain. |
| `AccessPolicies` | string | no | pattern `\S` | IAM policy document that specifies the access policies for the OpenSearch Service domain. |
| `DomainName` | string | no | pattern `\S` | The name of the endpoint. |
| `Id` | string | no | pattern `\S` | The identifier of the domain. |
| `DomainEndpoint` | string | no | pattern `\S` | The domain endpoint. |
| `EngineVersion` | string | no | pattern `\S` | The version of the domain engine. |
| `EncryptionAtRestOptions` | [AwsOpenSearchServiceDomainEncryptionAtRestOptionsDetails](shapes-4.md#awsopensearchservicedomainencryptionatrestoptionsdetails) | no |  | Details about the configuration for encryption at rest. |
| `NodeToNodeEncryptionOptions` | [AwsOpenSearchServiceDomainNodeToNodeEncryptionOptionsDetails](shapes-4.md#awsopensearchservicedomainnodetonodeencryptionoptionsdetails) | no |  | Details about the configuration for node-to-node encryption. |
| `ServiceSoftwareOptions` | [AwsOpenSearchServiceDomainServiceSoftwareOptionsDetails](shapes-4.md#awsopensearchservicedomainservicesoftwareoptionsdetails) | no |  | Information about the status of a domain relative to the latest service software. |
| `ClusterConfig` | [AwsOpenSearchServiceDomainClusterConfigDetails](shapes-4.md#awsopensearchservicedomainclusterconfigdetails) | no |  | Details about the configuration of an OpenSearch cluster. |
| `DomainEndpointOptions` | [AwsOpenSearchServiceDomainDomainEndpointOptionsDetails](shapes-4.md#awsopensearchservicedomaindomainendpointoptionsdetails) | no |  | Additional options for the domain endpoint. |
| `VpcOptions` | [AwsOpenSearchServiceDomainVpcOptionsDetails](shapes-4.md#awsopensearchservicedomainvpcoptionsdetails) | no |  | Information that OpenSearch Service derives based on `VPCOptions` for the domain. |
| `LogPublishingOptions` | [AwsOpenSearchServiceDomainLogPublishingOptionsDetails](shapes-4.md#awsopensearchservicedomainlogpublishingoptionsdetails) | no |  | Configures the CloudWatch Logs to publish for the OpenSearch domain. |
| `DomainEndpoints` | map<string, string> | no |  | The domain endpoints. Used if the OpenSearch domain resides in a VPC.<br>This is a map of key-value pairs. The key is always `vpc`. The value is the endpoint. |
| `AdvancedSecurityOptions` | [AwsOpenSearchServiceDomainAdvancedSecurityOptionsDetails](shapes-4.md#awsopensearchservicedomainadvancedsecurityoptionsdetails) | no |  | Specifies options for fine-grained access control. |

### AwsOpenSearchServiceDomainDomainEndpointOptionsDetails

- Kind: structure
- Information about additional options for the domain endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CustomEndpointCertificateArn` | string | no | pattern `\S` | The ARN for the security certificate. The certificate is managed in ACM. |
| `CustomEndpointEnabled` | boolean | no |  | Whether to enable a custom endpoint for the domain. |
| `EnforceHTTPS` | boolean | no |  | Whether to require that all traffic to the domain arrive over HTTPS. |
| `CustomEndpoint` | string | no | pattern `\S` | The fully qualified URL for the custom endpoint. |
| `TLSSecurityPolicy` | string | no | pattern `\S` | The TLS security policy to apply to the HTTPS endpoint of the OpenSearch domain. |

### AwsOpenSearchServiceDomainEncryptionAtRestOptionsDetails

- Kind: structure
- Details about the configuration for encryption at rest for the OpenSearch domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | Whether encryption at rest is enabled. |
| `KmsKeyId` | string | no | pattern `\S` | The KMS key ID. |

### AwsOpenSearchServiceDomainLogPublishingOption

- Kind: structure
- Configuration details for a log publishing option.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CloudWatchLogsLogGroupArn` | string | no | pattern `\S` | The ARN of the CloudWatch Logs group to publish the logs to. |
| `Enabled` | boolean | no |  | Whether the log publishing is enabled. |

### AwsOpenSearchServiceDomainLogPublishingOptionsDetails

- Kind: structure
- Configures the CloudWatch Logs to publish for the OpenSearch domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexSlowLogs` | [AwsOpenSearchServiceDomainLogPublishingOption](shapes-4.md#awsopensearchservicedomainlogpublishingoption) | no |  | Configures the OpenSearch index logs publishing. |
| `SearchSlowLogs` | [AwsOpenSearchServiceDomainLogPublishingOption](shapes-4.md#awsopensearchservicedomainlogpublishingoption) | no |  | Configures the OpenSearch search slow log publishing. |
| `AuditLogs` | [AwsOpenSearchServiceDomainLogPublishingOption](shapes-4.md#awsopensearchservicedomainlogpublishingoption) | no |  | Configures the OpenSearch audit logs publishing. |

### AwsOpenSearchServiceDomainMasterUserOptionsDetails

- Kind: structure
- Specifies information about the master user of the domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MasterUserArn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) for the master user. |
| `MasterUserName` | string | no | pattern `\S` | The username for the master user. |
| `MasterUserPassword` | string | no | pattern `\S` | The password for the master user. |

### AwsOpenSearchServiceDomainNodeToNodeEncryptionOptionsDetails

- Kind: structure
- Provides details about the configuration for node-to-node encryption.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | Whether node-to-node encryption is enabled. |

### AwsOpenSearchServiceDomainServiceSoftwareOptionsDetails

- Kind: structure
- Provides information about the state of the domain relative to the latest service software.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutomatedUpdateDate` | string | no | pattern `\S` | The epoch time when the deployment window closes for required updates. After this time, OpenSearch Service schedules the software upgrade automatically. |
| `Cancellable` | boolean | no |  | Whether a request to update the domain can be canceled. |
| `CurrentVersion` | string | no | pattern `\S` | The version of the service software that is currently installed on the domain. |
| `Description` | string | no | pattern `\S` | A more detailed description of the service software status. |
| `NewVersion` | string | no | pattern `\S` | The most recent version of the service software. |
| `UpdateAvailable` | boolean | no |  | Whether a service software update is available for the domain. |
| `UpdateStatus` | string | no | pattern `\S` | The status of the service software update. Valid values are as follows:<br>- `COMPLETED`<br>- `ELIGIBLE`<br>- `IN_PROGRESS`<br>- `NOT_ELIGIBLE`<br>- `PENDING_UPDATE` |
| `OptionalDeployment` | boolean | no |  | Whether the service software update is optional. |

### AwsOpenSearchServiceDomainVpcOptionsDetails

- Kind: structure
- Contains information that OpenSearch Service derives based on the `VPCOptions` for the domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecurityGroupIds` | list<string> | no |  | The list of security group IDs that are associated with the VPC endpoints for the domain. |
| `SubnetIds` | list<string> | no |  | A list of subnet IDs that are associated with the VPC endpoints for the domain. |

### AwsOrganizationScope

- Kind: structure
- Specifies an Organizations scope. Data from the specified organization or organizational unit is included in the response.<br>To scope to a specific organizational unit, provide `OrganizationalUnitId`. You can optionally include `OrganizationId`. If you omit `OrganizationId`, Security Hub uses the caller's organization ID. To scope to the delegated administrator's entire organization, provide only `OrganizationId`.<br>The organization ID and organizational unit must belong to the delegated administrator's own organization. Each request must use one scoping approach: either scope to the entire organization by providing an `AwsOrganizationScope` entry with only `OrganizationId`, or scope to specific organizational units by providing `AwsOrganizationScope` entries with `OrganizationalUnitId`. You can't combine both approaches in the same request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OrganizationId` | string | no | pattern `\S` | The unique identifier (ID) of the organization (for example, `o-abcd1234567890`). The organization must be the delegated administrator's own organization. If you omit this value and provide `OrganizationalUnitId`, Security Hub uses the caller's organization ID. |
| `OrganizationalUnitId` | string | no | pattern `\S` | The unique identifier (ID) of the organizational unit (OU) (for example, `ou-ab12-cd345678`). The OU must exist within the delegated administrator's own organization. When specified, the results include only data from accounts in this OU. |

### AwsRdsDbClusterAssociatedRole

- Kind: structure
- An IAM role that is associated with the Amazon RDS DB cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleArn` | string | no | pattern `\S` | The ARN of the IAM role. |
| `Status` | string | no | pattern `\S` | The status of the association between the IAM role and the DB cluster. Valid values are as follows:<br>- `ACTIVE`<br>- `INVALID`<br>- `PENDING` |

### AwsRdsDbClusterDetails

- Kind: structure
- Information about an Amazon RDS DB cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AllocatedStorage` | integer | no |  | For all database engines except Aurora, specifies the allocated storage size in gibibytes (GiB). |
| `AvailabilityZones` | list<string> | no |  | A list of Availability Zones (AZs) where instances in the DB cluster can be created. |
| `BackupRetentionPeriod` | integer | no |  | The number of days for which automated backups are retained. |
| `DatabaseName` | string | no | pattern `\S` | The name of the database. |
| `Status` | string | no | pattern `\S` | The current status of this DB cluster. |
| `Endpoint` | string | no | pattern `\S` | The connection endpoint for the primary instance of the DB cluster. |
| `ReaderEndpoint` | string | no | pattern `\S` | The reader endpoint for the DB cluster. |
| `CustomEndpoints` | list<string> | no |  | A list of custom endpoints for the DB cluster. |
| `MultiAz` | boolean | no |  | Whether the DB cluster has instances in multiple Availability Zones. |
| `Engine` | string | no | pattern `\S` | The name of the database engine to use for this DB cluster. Valid values are as follows:<br>- `aurora`<br>- `aurora-mysql`<br>- `aurora-postgresql` |
| `EngineVersion` | string | no | pattern `\S` | The version number of the database engine to use. |
| `Port` | integer | no |  | The port number on which the DB instances in the DB cluster accept connections. |
| `MasterUsername` | string | no | pattern `\S` | The name of the master user for the DB cluster. |
| `PreferredBackupWindow` | string | no | pattern `\S` | The range of time each day when automated backups are created, if automated backups are enabled.<br>Uses the format `HH:MM-HH:MM`. For example, `04:52-05:22`. |
| `PreferredMaintenanceWindow` | string | no | pattern `\S` | The weekly time range during which system maintenance can occur, in Universal Coordinated Time (UTC).<br>Uses the format `<day>:HH:MM-<day>:HH:MM`.<br>For the day values, use `mon`\|`tue`\|`wed`\|`thu`\|`fri`\|`sat`\|`sun`.<br>For example, `sun:09:32-sun:10:02`. |
| `ReadReplicaIdentifiers` | list<string> | no |  | The identifiers of the read replicas that are associated with this DB cluster. |
| `VpcSecurityGroups` | list<[AwsRdsDbInstanceVpcSecurityGroup](shapes-4.md#awsrdsdbinstancevpcsecuritygroup)> | no |  | A list of VPC security groups that the DB cluster belongs to. |
| `HostedZoneId` | string | no | pattern `\S` | Specifies the identifier that Amazon Route 53 assigns when you create a hosted zone. |
| `StorageEncrypted` | boolean | no |  | Whether the DB cluster is encrypted. |
| `KmsKeyId` | string | no | pattern `\S` | The ARN of the KMS master key that is used to encrypt the database instances in the DB cluster. |
| `DbClusterResourceId` | string | no | pattern `\S` | The identifier of the DB cluster. The identifier must be unique within each Amazon Web Services Region and is immutable. |
| `AssociatedRoles` | list<[AwsRdsDbClusterAssociatedRole](shapes-4.md#awsrdsdbclusterassociatedrole)> | no |  | A list of the IAM roles that are associated with the DB cluster. |
| `ClusterCreateTime` | string | no | pattern `\S` | Indicates when the DB cluster was created, in Universal Coordinated Time (UTC).<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `EnabledCloudWatchLogsExports` | list<string> | no |  | A list of log types that this DB cluster is configured to export to CloudWatch Logs. |
| `EngineMode` | string | no | pattern `\S` | The database engine mode of the DB cluster.Valid values are as follows:<br>- `global`<br>- `multimaster`<br>- `parallelquery`<br>- `provisioned`<br>- `serverless` |
| `DeletionProtection` | boolean | no |  | Whether the DB cluster has deletion protection enabled. |
| `HttpEndpointEnabled` | boolean | no |  | Whether the HTTP endpoint for an Aurora Serverless DB cluster is enabled. |
| `ActivityStreamStatus` | string | no | pattern `\S` | The status of the database activity stream. Valid values are as follows:<br>- `started`<br>- `starting`<br>- `stopped`<br>- `stopping` |
| `CopyTagsToSnapshot` | boolean | no |  | Whether tags are copied from the DB cluster to snapshots of the DB cluster. |
| `CrossAccountClone` | boolean | no |  | Whether the DB cluster is a clone of a DB cluster owned by a different Amazon Web Services account. |
| `DomainMemberships` | list<[AwsRdsDbDomainMembership](shapes-4.md#awsrdsdbdomainmembership)> | no |  | The Active Directory domain membership records that are associated with the DB cluster. |
| `DbClusterParameterGroup` | string | no | pattern `\S` | The name of the DB cluster parameter group for the DB cluster. |
| `DbSubnetGroup` | string | no | pattern `\S` | The subnet group that is associated with the DB cluster, including the name, description, and subnets in the subnet group. |
| `DbClusterOptionGroupMemberships` | list<[AwsRdsDbClusterOptionGroupMembership](shapes-4.md#awsrdsdbclusteroptiongroupmembership)> | no |  | The list of option group memberships for this DB cluster. |
| `DbClusterIdentifier` | string | no | pattern `\S` | The DB cluster identifier that the user assigned to the cluster. This identifier is the unique key that identifies a DB cluster. |
| `DbClusterMembers` | list<[AwsRdsDbClusterMember](shapes-4.md#awsrdsdbclustermember)> | no |  | The list of instances that make up the DB cluster. |
| `IamDatabaseAuthenticationEnabled` | boolean | no |  | Whether the mapping of IAM accounts to database accounts is enabled. |
| `AutoMinorVersionUpgrade` | boolean | no |  | Indicates if minor version upgrades are automatically applied to the cluster. |

### AwsRdsDbClusterMember

- Kind: structure
- Information about an instance in the DB cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IsClusterWriter` | boolean | no |  | Whether the cluster member is the primary instance for the DB cluster. |
| `PromotionTier` | integer | no |  | Specifies the order in which an Aurora replica is promoted to the primary instance when the existing primary instance fails. |
| `DbInstanceIdentifier` | string | no | pattern `\S` | The instance identifier for this member of the DB cluster. |
| `DbClusterParameterGroupStatus` | string | no | pattern `\S` | The status of the DB cluster parameter group for this member of the DB cluster. |

### AwsRdsDbClusterOptionGroupMembership

- Kind: structure
- Information about an option group membership for a DB cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DbClusterOptionGroupName` | string | no | pattern `\S` | The name of the DB cluster option group. |
| `Status` | string | no | pattern `\S` | The status of the DB cluster option group. |

### AwsRdsDbClusterSnapshotDbClusterSnapshotAttribute

- Kind: structure
- Contains the name and values of a manual Amazon Relational Database Service (RDS) DB cluster snapshot attribute.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttributeName` | string | no | pattern `\S` | The name of the manual DB cluster snapshot attribute. The attribute named `restore` refers to the list of Amazon Web Services accounts that have permission to copy or restore the manual DB cluster snapshot. |
| `AttributeValues` | list<string> | no |  | The value(s) for the manual DB cluster snapshot attribute. If the `AttributeName` field is set to `restore`, then this element returns a list of IDs of the Amazon Web Services accounts that are authorized to copy or restore the manual DB cluster snapshot. If a value of `all` is in the list, then the manual DB cluster snapshot is public and available for any Amazon Web Services account to copy or restore. |

### AwsRdsDbClusterSnapshotDetails

- Kind: structure
- Information about an Amazon RDS DB cluster snapshot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityZones` | list<string> | no |  | A list of Availability Zones where instances in the DB cluster can be created. |
| `SnapshotCreateTime` | string | no | pattern `\S` | Indicates when the snapshot was taken.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `Engine` | string | no | pattern `\S` | The name of the database engine that you want to use for this DB instance. |
| `AllocatedStorage` | integer | no |  | Specifies the allocated storage size in gibibytes (GiB). |
| `Status` | string | no | pattern `\S` | The status of this DB cluster snapshot. |
| `Port` | integer | no |  | The port number on which the DB instances in the DB cluster accept connections. |
| `VpcId` | string | no | pattern `\S` | The VPC ID that is associated with the DB cluster snapshot. |
| `ClusterCreateTime` | string | no | pattern `\S` | Indicates when the DB cluster was created, in Universal Coordinated Time (UTC).<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `MasterUsername` | string | no | pattern `\S` | The name of the master user for the DB cluster. |
| `EngineVersion` | string | no | pattern `\S` | The version of the database engine to use. |
| `LicenseModel` | string | no | pattern `\S` | The license model information for this DB cluster snapshot. |
| `SnapshotType` | string | no | pattern `\S` | The type of DB cluster snapshot. |
| `PercentProgress` | integer | no |  | Specifies the percentage of the estimated data that has been transferred. |
| `StorageEncrypted` | boolean | no |  | Whether the DB cluster is encrypted. |
| `KmsKeyId` | string | no | pattern `\S` | The ARN of the KMS master key that is used to encrypt the database instances in the DB cluster. |
| `DbClusterIdentifier` | string | no | pattern `\S` | The DB cluster identifier. |
| `DbClusterSnapshotIdentifier` | string | no | pattern `\S` | The identifier of the DB cluster snapshot. |
| `IamDatabaseAuthenticationEnabled` | boolean | no |  | Whether mapping of IAM accounts to database accounts is enabled. |
| `DbClusterSnapshotAttributes` | list<[AwsRdsDbClusterSnapshotDbClusterSnapshotAttribute](shapes-4.md#awsrdsdbclustersnapshotdbclustersnapshotattribute)> | no |  | Contains the name and values of a manual DB cluster snapshot attribute. |

### AwsRdsDbDomainMembership

- Kind: structure
- Information about an Active Directory domain membership record associated with the DB instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Domain` | string | no | pattern `\S` | The identifier of the Active Directory domain. |
| `Status` | string | no | pattern `\S` | The status of the Active Directory Domain membership for the DB instance. |
| `Fqdn` | string | no | pattern `\S` | The fully qualified domain name of the Active Directory domain. |
| `IamRoleName` | string | no | pattern `\S` | The name of the IAM role to use when making API calls to the Directory Service. |

### AwsRdsDbInstanceAssociatedRole

- Kind: structure
- An IAM role associated with the DB instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleArn` | string | no | pattern `\S` | The ARN of the IAM role that is associated with the DB instance. |
| `FeatureName` | string | no | pattern `\S` | The name of the feature associated with the IAM role. |
| `Status` | string | no | pattern `\S` | Describes the state of the association between the IAM role and the DB instance. The `Status` property returns one of the following values:<br>- `ACTIVE` - The IAM role ARN is associated with the DB instance and can be used to access other Amazon Web Services services on your behalf.<br>- `PENDING` - The IAM role ARN is being associated with the DB instance.<br>- `INVALID` - The IAM role ARN is associated with the DB instance. But the DB instance is unable to assume the IAM role in order to access other Amazon Web Services services on your behalf. |

### AwsRdsDbInstanceDetails

- Kind: structure
- Contains the details of an Amazon RDS DB instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssociatedRoles` | list<[AwsRdsDbInstanceAssociatedRole](shapes-4.md#awsrdsdbinstanceassociatedrole)> | no |  | The IAM roles associated with the DB instance. |
| `CACertificateIdentifier` | string | no | pattern `\S` | The identifier of the CA certificate for this DB instance. |
| `DBClusterIdentifier` | string | no | pattern `\S` | If the DB instance is a member of a DB cluster, contains the name of the DB cluster that the DB instance is a member of. |
| `DBInstanceIdentifier` | string | no | pattern `\S` | Contains a user-supplied database identifier. This identifier is the unique key that identifies a DB instance. |
| `DBInstanceClass` | string | no | pattern `\S` | Contains the name of the compute and memory capacity class of the DB instance. |
| `DbInstancePort` | integer | no |  | Specifies the port that the DB instance listens on. If the DB instance is part of a DB cluster, this can be a different port than the DB cluster port. |
| `DbiResourceId` | string | no | pattern `\S` | The Amazon Web Services Region-unique, immutable identifier for the DB instance. This identifier is found in CloudTrail log entries whenever the KMS key for the DB instance is accessed. |
| `DBName` | string | no | pattern `\S` | The meaning of this parameter differs according to the database engine you use.<br>MySQL, MariaDB, SQL Server, PostgreSQL<br>Contains the name of the initial database of this instance that was provided at create time, if one was specified when the DB instance was created. This same name is returned for the life of the DB instance.<br>Oracle<br>Contains the Oracle System ID (SID) of the created DB instance. Not shown when the returned parameters don't apply to an Oracle DB instance. |
| `DeletionProtection` | boolean | no |  | Indicates whether the DB instance has deletion protection enabled.<br>When deletion protection is enabled, the database cannot be deleted. |
| `Endpoint` | [AwsRdsDbInstanceEndpoint](shapes-4.md#awsrdsdbinstanceendpoint) | no |  | Specifies the connection endpoint. |
| `Engine` | string | no | pattern `\S` | Provides the name of the database engine to use for this DB instance. |
| `EngineVersion` | string | no | pattern `\S` | Indicates the database engine version. |
| `IAMDatabaseAuthenticationEnabled` | boolean | no |  | True if mapping of IAM accounts to database accounts is enabled, and otherwise false.<br>IAM database authentication can be enabled for the following database engines.<br>- For MySQL 5.6, minor version 5.6.34 or higher<br>- For MySQL 5.7, minor version 5.7.16 or higher<br>- Aurora 5.6 or higher |
| `InstanceCreateTime` | string | no | pattern `\S` | Indicates when the DB instance was created.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `KmsKeyId` | string | no | pattern `\S` | If `StorageEncrypted` is true, the KMS key identifier for the encrypted DB instance. |
| `PubliclyAccessible` | boolean | no |  | Specifies the accessibility options for the DB instance.<br>A value of true specifies an Internet-facing instance with a publicly resolvable DNS name, which resolves to a public IP address.<br>A value of false specifies an internal instance with a DNS name that resolves to a private IP address. |
| `StorageEncrypted` | boolean | no |  | Specifies whether the DB instance is encrypted. |
| `TdeCredentialArn` | string | no | pattern `\S` | The ARN from the key store with which the instance is associated for TDE encryption. |
| `VpcSecurityGroups` | list<[AwsRdsDbInstanceVpcSecurityGroup](shapes-4.md#awsrdsdbinstancevpcsecuritygroup)> | no |  | A list of VPC security groups that the DB instance belongs to. |
| `MultiAz` | boolean | no |  | Whether the DB instance is a multiple Availability Zone deployment. |
| `EnhancedMonitoringResourceArn` | string | no | pattern `\S` | The ARN of the CloudWatch Logs log stream that receives the enhanced monitoring metrics data for the DB instance. |
| `DbInstanceStatus` | string | no | pattern `\S` | The current status of the DB instance. |
| `MasterUsername` | string | no | pattern `\S` | The master user name of the DB instance. |
| `AllocatedStorage` | integer | no |  | The amount of storage (in gigabytes) to initially allocate for the DB instance. |
| `PreferredBackupWindow` | string | no | pattern `\S` | The range of time each day when automated backups are created, if automated backups are enabled.<br>Uses the format `HH:MM-HH:MM`. For example, `04:52-05:22`. |
| `BackupRetentionPeriod` | integer | no |  | The number of days for which to retain automated backups. |
| `DbSecurityGroups` | list<string> | no |  | A list of the DB security groups to assign to the DB instance. |
| `DbParameterGroups` | list<[AwsRdsDbParameterGroup](shapes-4.md#awsrdsdbparametergroup)> | no |  | A list of the DB parameter groups to assign to the DB instance. |
| `AvailabilityZone` | string | no | pattern `\S` | The Availability Zone where the DB instance will be created. |
| `DbSubnetGroup` | [AwsRdsDbSubnetGroup](shapes-4.md#awsrdsdbsubnetgroup) | no |  | Information about the subnet group that is associated with the DB instance. |
| `PreferredMaintenanceWindow` | string | no | pattern `\S` | The weekly time range during which system maintenance can occur, in Universal Coordinated Time (UTC).<br>Uses the format `<day>:HH:MM-<day>:HH:MM`.<br>For the day values, use `mon`\|`tue`\|`wed`\|`thu`\|`fri`\|`sat`\|`sun`.<br>For example, `sun:09:32-sun:10:02`. |
| `PendingModifiedValues` | [AwsRdsDbPendingModifiedValues](shapes-4.md#awsrdsdbpendingmodifiedvalues) | no |  | Changes to the DB instance that are currently pending. |
| `LatestRestorableTime` | string | no | pattern `\S` | Specifies the latest time to which a database can be restored with point-in-time restore.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `AutoMinorVersionUpgrade` | boolean | no |  | Indicates whether minor version patches are applied automatically. |
| `ReadReplicaSourceDBInstanceIdentifier` | string | no | pattern `\S` | If this DB instance is a read replica, contains the identifier of the source DB instance. |
| `ReadReplicaDBInstanceIdentifiers` | list<string> | no |  | List of identifiers of the read replicas associated with this DB instance. |
| `ReadReplicaDBClusterIdentifiers` | list<string> | no |  | List of identifiers of Aurora DB clusters to which the RDS DB instance is replicated as a read replica. |
| `LicenseModel` | string | no | pattern `\S` | License model information for this DB instance. |
| `Iops` | integer | no |  | Specifies the provisioned IOPS (I/O operations per second) for this DB instance. |
| `OptionGroupMemberships` | list<[AwsRdsDbOptionGroupMembership](shapes-4.md#awsrdsdboptiongroupmembership)> | no |  | The list of option group memberships for this DB instance. |
| `CharacterSetName` | string | no | pattern `\S` | The name of the character set that this DB instance is associated with. |
| `SecondaryAvailabilityZone` | string | no | pattern `\S` | For a DB instance with multi-Availability Zone support, the name of the secondary Availability Zone. |
| `StatusInfos` | list<[AwsRdsDbStatusInfo](shapes-4.md#awsrdsdbstatusinfo)> | no |  | The status of a read replica. If the instance isn't a read replica, this is empty. |
| `StorageType` | string | no | pattern `\S` | The storage type for the DB instance. |
| `DomainMemberships` | list<[AwsRdsDbDomainMembership](shapes-4.md#awsrdsdbdomainmembership)> | no |  | The Active Directory domain membership records associated with the DB instance. |
| `CopyTagsToSnapshot` | boolean | no |  | Whether to copy resource tags to snapshots of the DB instance. |
| `MonitoringInterval` | integer | no |  | The interval, in seconds, between points when enhanced monitoring metrics are collected for the DB instance. |
| `MonitoringRoleArn` | string | no | pattern `\S` | The ARN for the IAM role that permits Amazon RDS to send enhanced monitoring metrics to CloudWatch Logs. |
| `PromotionTier` | integer | no |  | The order in which to promote an Aurora replica to the primary instance after a failure of the existing primary instance. |
| `Timezone` | string | no | pattern `\S` | The time zone of the DB instance. |
| `PerformanceInsightsEnabled` | boolean | no |  | Indicates whether Performance Insights is enabled for the DB instance. |
| `PerformanceInsightsKmsKeyId` | string | no | pattern `\S` | The identifier of the KMS key used to encrypt the Performance Insights data. |
| `PerformanceInsightsRetentionPeriod` | integer | no |  | The number of days to retain Performance Insights data. |
| `EnabledCloudWatchLogsExports` | list<string> | no |  | A list of log types that this DB instance is configured to export to CloudWatch Logs. |
| `ProcessorFeatures` | list<[AwsRdsDbProcessorFeature](shapes-4.md#awsrdsdbprocessorfeature)> | no |  | The number of CPU cores and the number of threads per core for the DB instance class of the DB instance. |
| `ListenerEndpoint` | [AwsRdsDbInstanceEndpoint](shapes-4.md#awsrdsdbinstanceendpoint) | no |  |  |
| `MaxAllocatedStorage` | integer | no |  | The upper limit to which Amazon RDS can automatically scale the storage of the DB instance. |

### AwsRdsDbInstanceEndpoint

- Kind: structure
- Specifies the connection endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Address` | string | no | pattern `\S` | Specifies the DNS address of the DB instance. |
| `Port` | integer | no |  | Specifies the port that the database engine is listening on. |
| `HostedZoneId` | string | no | pattern `\S` | Specifies the ID that Amazon Route 53 assigns when you create a hosted zone. |

### AwsRdsDbInstanceVpcSecurityGroup

- Kind: structure
- A VPC security groups that the DB instance belongs to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcSecurityGroupId` | string | no | pattern `\S` | The name of the VPC security group. |
| `Status` | string | no | pattern `\S` | The status of the VPC security group. |

### AwsRdsDbOptionGroupMembership

- Kind: structure
- An option group membership.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OptionGroupName` | string | no | pattern `\S` | The name of the option group. |
| `Status` | string | no | pattern `\S` | The status of the option group membership. |

### AwsRdsDbParameterGroup

- Kind: structure
- Provides information about a parameter group for a DB instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DbParameterGroupName` | string | no | pattern `\S` | The name of the parameter group. |
| `ParameterApplyStatus` | string | no | pattern `\S` | The status of parameter updates. |

### AwsRdsDbPendingModifiedValues

- Kind: structure
- Changes to a DB instance that are currently pending.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DbInstanceClass` | string | no | pattern `\S` | The new DB instance class for the DB instance. |
| `AllocatedStorage` | integer | no |  | The new value of the allocated storage for the DB instance. |
| `MasterUserPassword` | string | no | pattern `\S` | The new master user password for the DB instance. |
| `Port` | integer | no |  | The new port for the DB instance. |
| `BackupRetentionPeriod` | integer | no |  | The new backup retention period for the DB instance. |
| `MultiAZ` | boolean | no |  | Indicates that a single Availability Zone DB instance is changing to a multiple Availability Zone deployment. |
| `EngineVersion` | string | no | pattern `\S` | The new engine version for the DB instance. |
| `LicenseModel` | string | no | pattern `\S` | The new license model value for the DB instance. |
| `Iops` | integer | no |  | The new provisioned IOPS value for the DB instance. |
| `DbInstanceIdentifier` | string | no | pattern `\S` | The new DB instance identifier for the DB instance. |
| `StorageType` | string | no | pattern `\S` | The new storage type for the DB instance. |
| `CaCertificateIdentifier` | string | no | pattern `\S` | The new CA certificate identifier for the DB instance. |
| `DbSubnetGroupName` | string | no | pattern `\S` | The name of the new subnet group for the DB instance. |
| `PendingCloudWatchLogsExports` | [AwsRdsPendingCloudWatchLogsExports](shapes-4.md#awsrdspendingcloudwatchlogsexports) | no |  | A list of log types that are being enabled or disabled. |
| `ProcessorFeatures` | list<[AwsRdsDbProcessorFeature](shapes-4.md#awsrdsdbprocessorfeature)> | no |  | Processor features that are being updated. |

### AwsRdsDbProcessorFeature

- Kind: structure
- A processor feature.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | pattern `\S` | The name of the processor feature. Valid values are `coreCount` or `threadsPerCore`. |
| `Value` | string | no | pattern `\S` | The value of the processor feature. |

### AwsRdsDbSecurityGroupDetails

- Kind: structure
- Provides information about an Amazon RDS DB security group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DbSecurityGroupArn` | string | no | pattern `\S` | The ARN for the DB security group. |
| `DbSecurityGroupDescription` | string | no | pattern `\S` | Provides the description of the DB security group. |
| `DbSecurityGroupName` | string | no | pattern `\S` | Specifies the name of the DB security group. |
| `Ec2SecurityGroups` | list<[AwsRdsDbSecurityGroupEc2SecurityGroup](shapes-4.md#awsrdsdbsecuritygroupec2securitygroup)> | no |  | Contains a list of EC2 security groups. |
| `IpRanges` | list<[AwsRdsDbSecurityGroupIpRange](shapes-4.md#awsrdsdbsecuritygroupiprange)> | no |  | Contains a list of IP ranges. |
| `OwnerId` | string | no | pattern `\S` | Provides the Amazon Web Services ID of the owner of a specific DB security group. |
| `VpcId` | string | no | pattern `\S` | Provides VPC ID associated with the DB security group. |

### AwsRdsDbSecurityGroupEc2SecurityGroup

- Kind: structure
- EC2 security group information for an RDS DB security group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Ec2SecurityGroupId` | string | no | pattern `\S` | Specifies the ID for the EC2 security group. |
| `Ec2SecurityGroupName` | string | no | pattern `\S` | Specifies the name of the EC2 security group. |
| `Ec2SecurityGroupOwnerId` | string | no | pattern `\S` | Provides the Amazon Web Services ID of the owner of the EC2 security group. |
| `Status` | string | no | pattern `\S` | Provides the status of the EC2 security group. |

### AwsRdsDbSecurityGroupIpRange

- Kind: structure
- IP range information for an RDS DB security group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CidrIp` | string | no | pattern `\S` | Specifies the IP range. |
| `Status` | string | no | pattern `\S` | Specifies the status of the IP range. |

### AwsRdsDbSnapshotDetails

- Kind: structure
- Provides details about an Amazon RDS DB cluster snapshot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DbSnapshotIdentifier` | string | no | pattern `\S` | The name or ARN of the DB snapshot that is used to restore the DB instance. |
| `DbInstanceIdentifier` | string | no | pattern `\S` | A name for the DB instance. |
| `SnapshotCreateTime` | string | no | pattern `\S` | When the snapshot was taken in Coordinated Universal Time (UTC). |
| `Engine` | string | no | pattern `\S` | The name of the database engine to use for this DB instance. Valid values are as follows:<br>- `aurora`<br>- `aurora-mysql`<br>- `aurora-postgresql`<br>- `c`<br>- `mariadb`<br>- `mysql`<br>- `oracle-ee`<br>- `oracle-se`<br>- `oracle-se1`<br>- `oracle-se2`<br>- `sqlserver-ee`<br>- `sqlserver-ex`<br>- `sqlserver-se`<br>- `sqlserver-web` |
| `AllocatedStorage` | integer | no |  | The amount of storage (in gigabytes) to be initially allocated for the database instance. |
| `Status` | string | no | pattern `\S` | The status of this DB snapshot. |
| `Port` | integer | no |  | The port that the database engine was listening on at the time of the snapshot. |
| `AvailabilityZone` | string | no | pattern `\S` | Specifies the name of the Availability Zone in which the DB instance was located at the time of the DB snapshot. |
| `VpcId` | string | no | pattern `\S` | The VPC ID associated with the DB snapshot. |
| `InstanceCreateTime` | string | no | pattern `\S` | Specifies the time in Coordinated Universal Time (UTC) when the DB instance, from which the snapshot was taken, was created. |
| `MasterUsername` | string | no | pattern `\S` | The master user name for the DB snapshot. |
| `EngineVersion` | string | no | pattern `\S` | The version of the database engine. |
| `LicenseModel` | string | no | pattern `\S` | License model information for the restored DB instance. |
| `SnapshotType` | string | no | pattern `\S` | The type of the DB snapshot. |
| `Iops` | integer | no |  | The provisioned IOPS (I/O operations per second) value of the DB instance at the time of the snapshot. |
| `OptionGroupName` | string | no | pattern `\S` | The option group name for the DB snapshot. |
| `PercentProgress` | integer | no |  | The percentage of the estimated data that has been transferred. |
| `SourceRegion` | string | no | pattern `\S` | The Amazon Web Services Region that the DB snapshot was created in or copied from. |
| `SourceDbSnapshotIdentifier` | string | no | pattern `\S` | The DB snapshot ARN that the DB snapshot was copied from. |
| `StorageType` | string | no | pattern `\S` | The storage type associated with the DB snapshot. Valid values are as follows:<br>- `gp2`<br>- `io1`<br>- `standard` |
| `TdeCredentialArn` | string | no | pattern `\S` | The ARN from the key store with which to associate the instance for TDE encryption. |
| `Encrypted` | boolean | no |  | Whether the DB snapshot is encrypted. |
| `KmsKeyId` | string | no | pattern `\S` | If `Encrypted` is `true`, the KMS key identifier for the encrypted DB snapshot. |
| `Timezone` | string | no | pattern `\S` | The time zone of the DB snapshot. |
| `IamDatabaseAuthenticationEnabled` | boolean | no |  | Whether mapping of IAM accounts to database accounts is enabled. |
| `ProcessorFeatures` | list<[AwsRdsDbProcessorFeature](shapes-4.md#awsrdsdbprocessorfeature)> | no |  | The number of CPU cores and the number of threads per core for the DB instance class of the DB instance. |
| `DbiResourceId` | string | no | pattern `\S` | The identifier for the source DB instance. |

### AwsRdsDbStatusInfo

- Kind: structure
- Information about the status of a read replica.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StatusType` | string | no | pattern `\S` | The type of status. For a read replica, the status type is read replication. |
| `Normal` | boolean | no |  | Whether the read replica instance is operating normally. |
| `Status` | string | no | pattern `\S` | The status of the read replica instance. |
| `Message` | string | no | pattern `\S` | If the read replica is currently in an error state, provides the error details. |

### AwsRdsDbSubnetGroup

- Kind: structure
- Information about the subnet group for the database instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DbSubnetGroupName` | string | no | pattern `\S` | The name of the subnet group. |
| `DbSubnetGroupDescription` | string | no | pattern `\S` | The description of the subnet group. |
| `VpcId` | string | no | pattern `\S` | The VPC ID of the subnet group. |
| `SubnetGroupStatus` | string | no | pattern `\S` | The status of the subnet group. |
| `Subnets` | list<[AwsRdsDbSubnetGroupSubnet](shapes-4.md#awsrdsdbsubnetgroupsubnet)> | no |  | A list of subnets in the subnet group. |
| `DbSubnetGroupArn` | string | no | pattern `\S` | The ARN of the subnet group. |

### AwsRdsDbSubnetGroupSubnet

- Kind: structure
- Information about a subnet in a subnet group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubnetIdentifier` | string | no | pattern `\S` | The identifier of a subnet in the subnet group. |
| `SubnetAvailabilityZone` | [AwsRdsDbSubnetGroupSubnetAvailabilityZone](shapes-4.md#awsrdsdbsubnetgroupsubnetavailabilityzone) | no |  | Information about the Availability Zone for a subnet in the subnet group. |
| `SubnetStatus` | string | no | pattern `\S` | The status of a subnet in the subnet group. |

### AwsRdsDbSubnetGroupSubnetAvailabilityZone

- Kind: structure
- An Availability Zone for a subnet in a subnet group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | pattern `\S` | The name of the Availability Zone for a subnet in the subnet group. |

### AwsRdsEventSubscriptionDetails

- Kind: structure
- Details about an Amazon RDS event notification subscription. The subscription allows Amazon RDS to post events to an SNS topic.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CustSubscriptionId` | string | no | pattern `\S` | The identifier of the account that is associated with the event notification subscription. |
| `CustomerAwsId` | string | no | pattern `\S` | The identifier of the event notification subscription. |
| `Enabled` | boolean | no |  | Whether the event notification subscription is enabled. |
| `EventCategoriesList` | list<string> | no |  | The list of event categories for the event notification subscription. |
| `EventSubscriptionArn` | string | no | pattern `\S` | The ARN of the event notification subscription. |
| `SnsTopicArn` | string | no | pattern `\S` | The ARN of the SNS topic to post the event notifications to. |
| `SourceIdsList` | list<string> | no |  | A list of source identifiers for the event notification subscription. |
| `SourceType` | string | no | pattern `\S` | The source type for the event notification subscription. |
| `Status` | string | no | pattern `\S` | The status of the event notification subscription.<br>Valid values: `creating` \| `modifying` \| `deleting` \| `active` \| `no-permission` \| `topic-not-exist` |
| `SubscriptionCreationTime` | string | no | pattern `\S` | The datetime when the event notification subscription was created.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |

### AwsRdsPendingCloudWatchLogsExports

- Kind: structure
- Identifies the log types to enable and disable.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LogTypesToEnable` | list<string> | no |  | A list of log types that are being enabled. |
| `LogTypesToDisable` | list<string> | no |  | A list of log types that are being disabled. |

### AwsRedshiftClusterClusterNode

- Kind: structure
- A node in an Amazon Redshift cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NodeRole` | string | no | pattern `\S` | The role of the node. A node might be a leader node or a compute node. |
| `PrivateIpAddress` | string | no | pattern `\S` | The private IP address of the node. |
| `PublicIpAddress` | string | no | pattern `\S` | The public IP address of the node. |

### AwsRedshiftClusterClusterParameterGroup

- Kind: structure
- A cluster parameter group that is associated with an Amazon Redshift cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterParameterStatusList` | list<[AwsRedshiftClusterClusterParameterStatus](shapes-4.md#awsredshiftclusterclusterparameterstatus)> | no |  | The list of parameter statuses. |
| `ParameterApplyStatus` | string | no | pattern `\S` | The status of updates to the parameters. |
| `ParameterGroupName` | string | no | pattern `\S` | The name of the parameter group. |

### AwsRedshiftClusterClusterParameterStatus

- Kind: structure
- The status of a parameter in a cluster parameter group for an Amazon Redshift cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParameterName` | string | no | pattern `\S` | The name of the parameter. |
| `ParameterApplyStatus` | string | no | pattern `\S` | The status of the parameter. Indicates whether the parameter is in sync with the database, waiting for a cluster reboot, or encountered an error when it was applied.<br>Valid values: `in-sync` \| `pending-reboot` \| `applying` \| `invalid-parameter` \| `apply-deferred` \| `apply-error` \| `unknown-error` |
| `ParameterApplyErrorDescription` | string | no | pattern `\S` | The error that prevented the parameter from being applied to the database. |

### AwsRedshiftClusterClusterSecurityGroup

- Kind: structure
- A security group that is associated with the cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterSecurityGroupName` | string | no | pattern `\S` | The name of the cluster security group. |
| `Status` | string | no | pattern `\S` | The status of the cluster security group. |

### AwsRedshiftClusterClusterSnapshotCopyStatus

- Kind: structure
- You can configure Amazon Redshift to copy snapshots for a cluster to another Amazon Web Services Region. This parameter provides information about a cross-Region snapshot copy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DestinationRegion` | string | no | pattern `\S` | The destination Region that snapshots are automatically copied to when cross-Region snapshot copy is enabled. |
| `ManualSnapshotRetentionPeriod` | integer | no |  | The number of days that manual snapshots are retained in the destination Region after they are copied from a source Region.<br>If the value is `-1`, then the manual snapshot is retained indefinitely.<br>Valid values: Either `-1` or an integer between 1 and 3,653 |
| `RetentionPeriod` | integer | no |  | The number of days to retain automated snapshots in the destination Region after they are copied from a source Region. |
| `SnapshotCopyGrantName` | string | no | pattern `\S` | The name of the snapshot copy grant. |

### AwsRedshiftClusterDeferredMaintenanceWindow

- Kind: structure
- A time windows during which maintenance was deferred for an Amazon Redshift cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeferMaintenanceEndTime` | string | no | pattern `\S` | The end of the time window for which maintenance was deferred.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `DeferMaintenanceIdentifier` | string | no | pattern `\S` | The identifier of the maintenance window. |
| `DeferMaintenanceStartTime` | string | no | pattern `\S` | The start of the time window for which maintenance was deferred.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |

### AwsRedshiftClusterDetails

- Kind: structure
- Details about an Amazon Redshift cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AllowVersionUpgrade` | boolean | no |  | Indicates whether major version upgrades are applied automatically to the cluster during the maintenance window. |
| `AutomatedSnapshotRetentionPeriod` | integer | no |  | The number of days that automatic cluster snapshots are retained. |
| `AvailabilityZone` | string | no | pattern `\S` | The name of the Availability Zone in which the cluster is located. |
| `ClusterAvailabilityStatus` | string | no | pattern `\S` | The availability status of the cluster for queries. Possible values are the following:<br>- `Available` - The cluster is available for queries.<br>- `Unavailable` - The cluster is not available for queries.<br>- `Maintenance` - The cluster is intermittently available for queries due to maintenance activities.<br>- `Modifying` -The cluster is intermittently available for queries due to changes that modify the cluster.<br>- `Failed` - The cluster failed and is not available for queries. |
| `ClusterCreateTime` | string | no | pattern `\S` | Indicates when the cluster was created.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `ClusterIdentifier` | string | no | pattern `\S` | The unique identifier of the cluster. |
| `ClusterNodes` | list<[AwsRedshiftClusterClusterNode](shapes-4.md#awsredshiftclusterclusternode)> | no |  | The nodes in the cluster. |
| `ClusterParameterGroups` | list<[AwsRedshiftClusterClusterParameterGroup](shapes-4.md#awsredshiftclusterclusterparametergroup)> | no |  | The list of cluster parameter groups that are associated with this cluster. |
| `ClusterPublicKey` | string | no | pattern `\S` | The public key for the cluster. |
| `ClusterRevisionNumber` | string | no | pattern `\S` | The specific revision number of the database in the cluster. |
| `ClusterSecurityGroups` | list<[AwsRedshiftClusterClusterSecurityGroup](shapes-4.md#awsredshiftclusterclustersecuritygroup)> | no |  | A list of cluster security groups that are associated with the cluster. |
| `ClusterSnapshotCopyStatus` | [AwsRedshiftClusterClusterSnapshotCopyStatus](shapes-4.md#awsredshiftclusterclustersnapshotcopystatus) | no |  | Information about the destination Region and retention period for the cross-Region snapshot copy. |
| `ClusterStatus` | string | no | pattern `\S` | The current status of the cluster.<br>Valid values: `available` \| `available, prep-for-resize` \| `available, resize-cleanup` \|`cancelling-resize` \| `creating` \| `deleting` \| `final-snapshot` \| `hardware-failure` \| `incompatible-hsm` \|`incompatible-network` \| `incompatible-parameters` \| `incompatible-restore` \| `modifying` \| `paused` \| `rebooting` \| `renaming` \| `resizing` \| `rotating-keys` \| `storage-full` \| `updating-hsm` |
| `ClusterSubnetGroupName` | string | no | pattern `\S` | The name of the subnet group that is associated with the cluster. This parameter is valid only when the cluster is in a VPC. |
| `ClusterVersion` | string | no | pattern `\S` | The version ID of the Amazon Redshift engine that runs on the cluster. |
| `DBName` | string | no | pattern `\S` | The name of the initial database that was created when the cluster was created.<br>The same name is returned for the life of the cluster.<br>If an initial database is not specified, a database named `devdev` is created by default. |
| `DeferredMaintenanceWindows` | list<[AwsRedshiftClusterDeferredMaintenanceWindow](shapes-4.md#awsredshiftclusterdeferredmaintenancewindow)> | no |  | List of time windows during which maintenance was deferred. |
| `ElasticIpStatus` | [AwsRedshiftClusterElasticIpStatus](shapes-4.md#awsredshiftclusterelasticipstatus) | no |  | Information about the status of the Elastic IP (EIP) address. |
| `ElasticResizeNumberOfNodeOptions` | string | no | pattern `\S` | The number of nodes that you can use the elastic resize method to resize the cluster to. |
| `Encrypted` | boolean | no |  | Indicates whether the data in the cluster is encrypted at rest. |
| `Endpoint` | [AwsRedshiftClusterEndpoint](shapes-4.md#awsredshiftclusterendpoint) | no |  | The connection endpoint. |
| `EnhancedVpcRouting` | boolean | no |  | Indicates whether to create the cluster with enhanced VPC routing enabled. |
| `ExpectedNextSnapshotScheduleTime` | string | no | pattern `\S` | Indicates when the next snapshot is expected to be taken. The cluster must have a valid snapshot schedule and have backups enabled.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `ExpectedNextSnapshotScheduleTimeStatus` | string | no | pattern `\S` | The status of the next expected snapshot.<br>Valid values: `OnTrack` \| `Pending` |
| `HsmStatus` | [AwsRedshiftClusterHsmStatus](shapes-4.md#awsredshiftclusterhsmstatus) | no |  | Information about whether the Amazon Redshift cluster finished applying any changes to hardware security module (HSM) settings that were specified in a modify cluster command. |
| `IamRoles` | list<[AwsRedshiftClusterIamRole](shapes-4.md#awsredshiftclusteriamrole)> | no |  | A list of IAM roles that the cluster can use to access other Amazon Web Services services. |
| `KmsKeyId` | string | no | pattern `\S` | The identifier of the KMS encryption key that is used to encrypt data in the cluster. |
| `MaintenanceTrackName` | string | no | pattern `\S` | The name of the maintenance track for the cluster. |
| `ManualSnapshotRetentionPeriod` | integer | no |  | The default number of days to retain a manual snapshot.<br>If the value is `-1`, the snapshot is retained indefinitely.<br>This setting doesn't change the retention period of existing snapshots.<br>Valid values: Either `-1` or an integer between 1 and 3,653 |
| `MasterUsername` | string | no | pattern `\S` | The master user name for the cluster. This name is used to connect to the database that is specified in as the value of `DBName`. |
| `NextMaintenanceWindowStartTime` | string | no | pattern `\S` | Indicates the start of the next maintenance window.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `NodeType` | string | no | pattern `\S` | The node type for the nodes in the cluster. |
| `NumberOfNodes` | integer | no |  | The number of compute nodes in the cluster. |
| `PendingActions` | list<string> | no |  | A list of cluster operations that are waiting to start. |
| `PendingModifiedValues` | [AwsRedshiftClusterPendingModifiedValues](shapes-4.md#awsredshiftclusterpendingmodifiedvalues) | no |  | A list of changes to the cluster that are currently pending. |
| `PreferredMaintenanceWindow` | string | no | pattern `\S` | The weekly time range, in Universal Coordinated Time (UTC), during which system maintenance can occur.<br>Format: `<day>:HH:MM-<day>:HH:MM`<br>For the day values, use `mon` \| `tue` \| `wed` \| `thu` \| `fri` \| `sat` \| `sun`<br>For example, `sun:09:32-sun:10:02` |
| `PubliclyAccessible` | boolean | no |  | Whether the cluster can be accessed from a public network. |
| `ResizeInfo` | [AwsRedshiftClusterResizeInfo](shapes-4.md#awsredshiftclusterresizeinfo) | no |  | Information about the resize operation for the cluster. |
| `RestoreStatus` | [AwsRedshiftClusterRestoreStatus](shapes-4.md#awsredshiftclusterrestorestatus) | no |  | Information about the status of a cluster restore action. Only applies to a cluster that was created by restoring a snapshot. |
| `SnapshotScheduleIdentifier` | string | no | pattern `\S` | A unique identifier for the cluster snapshot schedule. |
| `SnapshotScheduleState` | string | no | pattern `\S` | The current state of the cluster snapshot schedule.<br>Valid values: `MODIFYING` \| `ACTIVE` \| `FAILED` |
| `VpcId` | string | no | pattern `\S` | The identifier of the VPC that the cluster is in, if the cluster is in a VPC. |
| `VpcSecurityGroups` | list<[AwsRedshiftClusterVpcSecurityGroup](shapes-4.md#awsredshiftclustervpcsecuritygroup)> | no |  | The list of VPC security groups that the cluster belongs to, if the cluster is in a VPC. |
| `LoggingStatus` | [AwsRedshiftClusterLoggingStatus](shapes-4.md#awsredshiftclusterloggingstatus) | no |  | Information about the logging status of the cluster. |

### AwsRedshiftClusterElasticIpStatus

- Kind: structure
- The status of the elastic IP (EIP) address for an Amazon Redshift cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ElasticIp` | string | no | pattern `\S` | The elastic IP address for the cluster. |
| `Status` | string | no | pattern `\S` | The status of the elastic IP address. |

### AwsRedshiftClusterEndpoint

- Kind: structure
- The connection endpoint for an Amazon Redshift cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Address` | string | no | pattern `\S` | The DNS address of the cluster. |
| `Port` | integer | no |  | The port that the database engine listens on. |

### AwsRedshiftClusterHsmStatus

- Kind: structure
- Information about whether an Amazon Redshift cluster finished applying any hardware changes to security module (HSM) settings that were specified in a modify cluster command.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HsmClientCertificateIdentifier` | string | no | pattern `\S` | The name of the HSM client certificate that the Amazon Redshift cluster uses to retrieve the data encryption keys that are stored in an HSM. |
| `HsmConfigurationIdentifier` | string | no | pattern `\S` | The name of the HSM configuration that contains the information that the Amazon Redshift cluster can use to retrieve and store keys in an HSM. |
| `Status` | string | no | pattern `\S` | Indicates whether the Amazon Redshift cluster has finished applying any HSM settings changes specified in a modify cluster command.<br>Type: String<br>Valid values: `active` \| `applying` |

### AwsRedshiftClusterIamRole

- Kind: structure
- An IAM role that the cluster can use to access other Amazon Web Services services.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplyStatus` | string | no | pattern `\S` | The status of the IAM role's association with the cluster.<br>Valid values: `in-sync` \| `adding` \| `removing` |
| `IamRoleArn` | string | no | pattern `\S` | The ARN of the IAM role. |

### AwsRedshiftClusterLoggingStatus

- Kind: structure
- Provides information about the logging status of the cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BucketName` | string | no | pattern `\S` | The name of the S3 bucket where the log files are stored. |
| `LastFailureMessage` | string | no | pattern `\S` | The message indicating that the logs failed to be delivered. |
| `LastFailureTime` | string | no | pattern `\S` | The last time when logs failed to be delivered.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `LastSuccessfulDeliveryTime` | string | no | pattern `\S` | The last time that logs were delivered successfully.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `LoggingEnabled` | boolean | no |  | Indicates whether logging is enabled. |
| `S3KeyPrefix` | string | no | pattern `\S` | Provides the prefix applied to the log file names. |

### AwsRedshiftClusterPendingModifiedValues

- Kind: structure
- Changes to the Amazon Redshift cluster that are currently pending.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutomatedSnapshotRetentionPeriod` | integer | no |  | The pending or in-progress change to the automated snapshot retention period. |
| `ClusterIdentifier` | string | no | pattern `\S` | The pending or in-progress change to the identifier for the cluster. |
| `ClusterType` | string | no | pattern `\S` | The pending or in-progress change to the cluster type. |
| `ClusterVersion` | string | no | pattern `\S` | The pending or in-progress change to the service version. |
| `EncryptionType` | string | no | pattern `\S` | The encryption type for a cluster. |
| `EnhancedVpcRouting` | boolean | no |  | Indicates whether to create the cluster with enhanced VPC routing enabled. |
| `MaintenanceTrackName` | string | no | pattern `\S` | The name of the maintenance track that the cluster changes to during the next maintenance window. |
| `MasterUserPassword` | string | no | pattern `\S` | The pending or in-progress change to the master user password for the cluster. |
| `NodeType` | string | no | pattern `\S` | The pending or in-progress change to the cluster's node type. |
| `NumberOfNodes` | integer | no |  | The pending or in-progress change to the number of nodes in the cluster. |
| `PubliclyAccessible` | boolean | no |  | The pending or in-progress change to whether the cluster can be connected to from the public network. |

### AwsRedshiftClusterResizeInfo

- Kind: structure
- Information about the resize operation for the cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AllowCancelResize` | boolean | no |  | Indicates whether the resize operation can be canceled. |
| `ResizeType` | string | no | pattern `\S` | The type of resize operation.<br>Valid values: `ClassicResize` |

### AwsRedshiftClusterRestoreStatus

- Kind: structure
- Information about the status of a cluster restore action. It only applies if the cluster was created by restoring a snapshot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CurrentRestoreRateInMegaBytesPerSecond` | double | no |  | The number of megabytes per second being transferred from the backup storage. Returns the average rate for a completed backup.<br>This field is only updated when you restore to DC2 and DS2 node types. |
| `ElapsedTimeInSeconds` | long | no |  | The amount of time an in-progress restore has been running, or the amount of time it took a completed restore to finish.<br>This field is only updated when you restore to DC2 and DS2 node types. |
| `EstimatedTimeToCompletionInSeconds` | long | no |  | The estimate of the time remaining before the restore is complete. Returns 0 for a completed restore.<br>This field is only updated when you restore to DC2 and DS2 node types. |
| `ProgressInMegaBytes` | long | no |  | The number of megabytes that were transferred from snapshot storage.<br>This field is only updated when you restore to DC2 and DS2 node types. |
| `SnapshotSizeInMegaBytes` | long | no |  | The size of the set of snapshot data that was used to restore the cluster.<br>This field is only updated when you restore to DC2 and DS2 node types. |
| `Status` | string | no | pattern `\S` | The status of the restore action.<br>Valid values: `starting` \| `restoring` \| `completed` \| `failed` |

### AwsRedshiftClusterVpcSecurityGroup

- Kind: structure
- A VPC security group that the cluster belongs to, if the cluster is in a VPC.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | string | no | pattern `\S` | The status of the VPC security group. |
| `VpcSecurityGroupId` | string | no | pattern `\S` | The identifier of the VPC security group. |

### AwsRoute53HostedZoneConfigDetails

- Kind: structure
- An object that contains an optional comment about your Amazon Route 53 hosted zone.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Comment` | string | no | pattern `\S` | Any comments that you include about the hosted zone. |

### AwsRoute53HostedZoneObjectDetails

- Kind: structure
- An object that contains information about an Amazon Route 53 hosted zone.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | pattern `\S` | The ID that Route 53 assigns to the hosted zone when you create it. |
| `Name` | string | no | pattern `\S` | The name of the domain. For public hosted zones, this is the name that you have registered with your DNS registrar. |
| `Config` | [AwsRoute53HostedZoneConfigDetails](shapes-4.md#awsroute53hostedzoneconfigdetails) | no |  | An object that includes the `Comment` element. |

### AwsRoute53HostedZoneVpcDetails

- Kind: structure
- For private hosted zones, this is a complex type that contains information about an Amazon VPC.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | pattern `\S` | The identifier of an Amazon VPC. |
| `Region` | string | no | pattern `\S` | The Amazon Web Services Region that an Amazon VPC was created in. |

### AwsS3AccessPointDetails

- Kind: structure
- Returns configuration information about the specified Amazon S3 access point. S3 access points are named network endpoints that are attached to buckets that you can use to perform S3 object operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccessPointArn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the access point. |
| `Alias` | string | no | pattern `\S` | The name or alias of the access point. |
| `Bucket` | string | no | pattern `\S` | The name of the S3 bucket associated with the specified access point. |
| `BucketAccountId` | string | no | pattern `\S` | The Amazon Web Services account ID associated with the S3 bucket associated with this access point. |
| `Name` | string | no | pattern `\S` | The name of the specified access point. |
| `NetworkOrigin` | string | no | pattern `\S` | Indicates whether this access point allows access from the public internet. |
| `PublicAccessBlockConfiguration` | [AwsS3AccountPublicAccessBlockDetails](shapes-4.md#awss3accountpublicaccessblockdetails) | no |  |  |
| `VpcConfiguration` | [AwsS3AccessPointVpcConfigurationDetails](shapes-4.md#awss3accesspointvpcconfigurationdetails) | no |  | Contains the virtual private cloud (VPC) configuration for the specified access point. |

### AwsS3AccessPointVpcConfigurationDetails

- Kind: structure
- The virtual private cloud (VPC) configuration for an Amazon S3 access point.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcId` | string | no | pattern `\S` | If this field is specified, this access point will only allow connections from the specified VPC ID. |

### AwsS3AccountPublicAccessBlockDetails

- Kind: structure
- provides information about the Amazon S3 Public Access Block configuration for accounts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BlockPublicAcls` | boolean | no |  | Indicates whether to reject calls to update an S3 bucket if the calls include a public access control list (ACL). |
| `BlockPublicPolicy` | boolean | no |  | Indicates whether to reject calls to update the access policy for an S3 bucket or access point if the policy allows public access. |
| `IgnorePublicAcls` | boolean | no |  | Indicates whether Amazon S3 ignores public ACLs that are associated with an S3 bucket. |
| `RestrictPublicBuckets` | boolean | no |  | Indicates whether to restrict access to an access point or S3 bucket that has a public policy to only Amazon Web Services service principals and authorized users within the S3 bucket owner's account. |

### AwsS3BucketBucketLifecycleConfigurationDetails

- Kind: structure
- The lifecycle configuration for the objects in the S3 bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Rules` | list<[AwsS3BucketBucketLifecycleConfigurationRulesDetails](shapes-4.md#awss3bucketbucketlifecycleconfigurationrulesdetails)> | no |  | The lifecycle rules. |

### AwsS3BucketBucketLifecycleConfigurationRulesAbortIncompleteMultipartUploadDetails

- Kind: structure
- Information about what Amazon S3 does when a multipart upload is incomplete.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DaysAfterInitiation` | integer | no |  | The number of days after which Amazon S3 cancels an incomplete multipart upload. |

### AwsS3BucketBucketLifecycleConfigurationRulesDetails

- Kind: structure
- Configuration for a lifecycle rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AbortIncompleteMultipartUpload` | [AwsS3BucketBucketLifecycleConfigurationRulesAbortIncompleteMultipartUploadDetails](shapes-4.md#awss3bucketbucketlifecycleconfigurationrulesabortincompletemultipartuploaddetails) | no |  | How Amazon S3 responds when a multipart upload is incomplete. Specifically, provides a number of days before Amazon S3 cancels the entire upload. |
| `ExpirationDate` | string | no | pattern `\S` | The date when objects are moved or deleted.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `ExpirationInDays` | integer | no |  | The length in days of the lifetime for objects that are subject to the rule. |
| `ExpiredObjectDeleteMarker` | boolean | no |  | Whether Amazon S3 removes a delete marker that has no noncurrent versions. If set to `true`, the delete marker is expired. If set to `false`, the policy takes no action.<br>If you provide `ExpiredObjectDeleteMarker`, you cannot provide `ExpirationInDays` or `ExpirationDate`. |
| `Filter` | [AwsS3BucketBucketLifecycleConfigurationRulesFilterDetails](shapes-4.md#awss3bucketbucketlifecycleconfigurationrulesfilterdetails) | no |  | Identifies the objects that a rule applies to. |
| `ID` | string | no | pattern `\S` | The unique identifier of the rule. |
| `NoncurrentVersionExpirationInDays` | integer | no |  | The number of days that an object is noncurrent before Amazon S3 can perform the associated action. |
| `NoncurrentVersionTransitions` | list<[AwsS3BucketBucketLifecycleConfigurationRulesNoncurrentVersionTransitionsDetails](shapes-4.md#awss3bucketbucketlifecycleconfigurationrulesnoncurrentversiontransitionsdetails)> | no |  | Transition rules that describe when noncurrent objects transition to a specified storage class. |
| `Prefix` | string | no | pattern `\S` | A prefix that identifies one or more objects that the rule applies to. |
| `Status` | string | no | pattern `\S` | The current status of the rule. Indicates whether the rule is currently being applied. |
| `Transitions` | list<[AwsS3BucketBucketLifecycleConfigurationRulesTransitionsDetails](shapes-4.md#awss3bucketbucketlifecycleconfigurationrulestransitionsdetails)> | no |  | Transition rules that indicate when objects transition to a specified storage class. |

### AwsS3BucketBucketLifecycleConfigurationRulesFilterDetails

- Kind: structure
- Identifies the objects that a rule applies to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Predicate` | [AwsS3BucketBucketLifecycleConfigurationRulesFilterPredicateDetails](shapes-4.md#awss3bucketbucketlifecycleconfigurationrulesfilterpredicatedetails) | no |  | The configuration for the filter. |

### AwsS3BucketBucketLifecycleConfigurationRulesFilterPredicateDetails

- Kind: structure
- The configuration for the filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Operands` | list<[AwsS3BucketBucketLifecycleConfigurationRulesFilterPredicateOperandsDetails](shapes-4.md#awss3bucketbucketlifecycleconfigurationrulesfilterpredicateoperandsdetails)> | no |  | The values to use for the filter. |
| `Prefix` | string | no | pattern `\S` | A prefix filter. |
| `Tag` | [AwsS3BucketBucketLifecycleConfigurationRulesFilterPredicateTagDetails](shapes-4.md#awss3bucketbucketlifecycleconfigurationrulesfilterpredicatetagdetails) | no |  | A tag filter. |
| `Type` | string | no | pattern `\S` | Whether to use `AND` or `OR` to join the operands. Valid values are `LifecycleAndOperator` or `LifecycleOrOperator`. |

### AwsS3BucketBucketLifecycleConfigurationRulesFilterPredicateOperandsDetails

- Kind: structure
- A value to use for the filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Prefix` | string | no | pattern `\S` | Prefix text for matching objects. |
| `Tag` | [AwsS3BucketBucketLifecycleConfigurationRulesFilterPredicateOperandsTagDetails](shapes-4.md#awss3bucketbucketlifecycleconfigurationrulesfilterpredicateoperandstagdetails) | no |  | A tag that is assigned to matching objects. |
| `Type` | string | no | pattern `\S` | The type of filter value. Valid values are `LifecyclePrefixPredicate` or `LifecycleTagPredicate`. |

### AwsS3BucketBucketLifecycleConfigurationRulesFilterPredicateOperandsTagDetails

- Kind: structure
- A tag that is assigned to matching objects.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no | pattern `\S` | The tag key. |
| `Value` | string | no | pattern `\S` | The tag value. |

### AwsS3BucketBucketLifecycleConfigurationRulesFilterPredicateTagDetails

- Kind: structure
- A tag filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no | pattern `\S` | The tag key. |
| `Value` | string | no | pattern `\S` | The tag value |

### AwsS3BucketBucketLifecycleConfigurationRulesNoncurrentVersionTransitionsDetails

- Kind: structure
- A transition rule that describes when noncurrent objects transition to a specified storage class.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Days` | integer | no |  | The number of days that an object is noncurrent before Amazon S3 can perform the associated action. |
| `StorageClass` | string | no | pattern `\S` | The class of storage to change the object to after the object is noncurrent for the specified number of days. |

### AwsS3BucketBucketLifecycleConfigurationRulesTransitionsDetails

- Kind: structure
- A rule for when objects transition to specific storage classes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Date` | string | no | pattern `\S` | A date on which to transition objects to the specified storage class. If you provide `Date`, you cannot provide `Days`.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `Days` | integer | no |  | The number of days after which to transition the object to the specified storage class. If you provide `Days`, you cannot provide `Date`. |
| `StorageClass` | string | no | pattern `\S` | The storage class to transition the object to. Valid values are as follows:<br>- `DEEP_ARCHIVE`<br>- `GLACIER`<br>- `INTELLIGENT_TIERING`<br>- `ONEZONE_IA`<br>- `STANDARD_IA` |

### AwsS3BucketBucketVersioningConfiguration

- Kind: structure
- Describes the versioning state of an S3 bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IsMfaDeleteEnabled` | boolean | no |  | Specifies whether MFA delete is currently enabled in the S3 bucket versioning configuration. If the S3 bucket was never configured with MFA delete, then this attribute is not included. |
| `Status` | string | no | pattern `\S` | The versioning status of the S3 bucket. Valid values are `Enabled` or `Suspended`. |

### AwsS3BucketDetails

- Kind: structure
- The details of an Amazon Simple Storage Service (Amazon S3) bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OwnerId` | string | no | pattern `\S` | The canonical user ID of the owner of the S3 bucket. |
| `OwnerName` | string | no | pattern `\S` | The display name of the owner of the S3 bucket. |
| `OwnerAccountId` | string | no | pattern `\S` | The Amazon Web Services account identifier of the account that owns the S3 bucket. |
| `CreatedAt` | string | no | pattern `\S` | Indicates when the S3 bucket was created.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `ServerSideEncryptionConfiguration` | [AwsS3BucketServerSideEncryptionConfiguration](shapes-4.md#awss3bucketserversideencryptionconfiguration) | no |  | The encryption rules that are applied to the S3 bucket. |
| `BucketLifecycleConfiguration` | [AwsS3BucketBucketLifecycleConfigurationDetails](shapes-4.md#awss3bucketbucketlifecycleconfigurationdetails) | no |  | The lifecycle configuration for objects in the specified bucket. |
| `PublicAccessBlockConfiguration` | [AwsS3AccountPublicAccessBlockDetails](shapes-4.md#awss3accountpublicaccessblockdetails) | no |  | Provides information about the Amazon S3 Public Access Block configuration for the S3 bucket. |
| `AccessControlList` | string | no | pattern `\S` | The access control list for the S3 bucket. |
| `BucketLoggingConfiguration` | [AwsS3BucketLoggingConfiguration](shapes-4.md#awss3bucketloggingconfiguration) | no |  | The logging configuration for the S3 bucket. |
| `BucketWebsiteConfiguration` | [AwsS3BucketWebsiteConfiguration](shapes-4.md#awss3bucketwebsiteconfiguration) | no |  | The website configuration parameters for the S3 bucket. |
| `BucketNotificationConfiguration` | [AwsS3BucketNotificationConfiguration](shapes-4.md#awss3bucketnotificationconfiguration) | no |  | The notification configuration for the S3 bucket. |
| `BucketVersioningConfiguration` | [AwsS3BucketBucketVersioningConfiguration](shapes-4.md#awss3bucketbucketversioningconfiguration) | no |  | The versioning state of an S3 bucket. |
| `ObjectLockConfiguration` | [AwsS3BucketObjectLockConfiguration](shapes-4.md#awss3bucketobjectlockconfiguration) | no |  | Specifies which rule Amazon S3 applies by default to every new object placed in the bucket. |
| `Name` | string | no | pattern `\S` | The name of the bucket. |

### AwsS3BucketLoggingConfiguration

- Kind: structure
- Information about logging for the S3 bucket

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DestinationBucketName` | string | no | pattern `\S` | The name of the S3 bucket where log files for the S3 bucket are stored. |
| `LogFilePrefix` | string | no | pattern `\S` | The prefix added to log files for the S3 bucket. |

### AwsS3BucketNotificationConfiguration

- Kind: structure
- The notification configuration for the S3 bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Configurations` | list<[AwsS3BucketNotificationConfigurationDetail](shapes-4.md#awss3bucketnotificationconfigurationdetail)> | no |  | Configurations for S3 bucket notifications. |

### AwsS3BucketNotificationConfigurationDetail

- Kind: structure
- Details for an S3 bucket notification configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Events` | list<string> | no |  | The list of events that trigger a notification. |
| `Filter` | [AwsS3BucketNotificationConfigurationFilter](shapes-4.md#awss3bucketnotificationconfigurationfilter) | no |  | The filters that determine which S3 buckets generate notifications. |
| `Destination` | string | no | pattern `\S` | The ARN of the Lambda function, Amazon SQS queue, or Amazon SNS topic that generates the notification. |
| `Type` | string | no | pattern `\S` | Indicates the type of notification. Notifications can be generated using Lambda functions, Amazon SQS queues, or Amazon SNS topics, with corresponding valid values as follows:<br>- `LambdaConfiguration`<br>- `QueueConfiguration`<br>- `TopicConfiguration` |

### AwsS3BucketNotificationConfigurationFilter

- Kind: structure
- Filtering information for the notifications. The filtering is based on Amazon S3 key names.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3KeyFilter` | [AwsS3BucketNotificationConfigurationS3KeyFilter](shapes-4.md#awss3bucketnotificationconfigurations3keyfilter) | no |  | Details for an Amazon S3 filter. |

### AwsS3BucketNotificationConfigurationS3KeyFilter

- Kind: structure
- Details for an Amazon S3 filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FilterRules` | list<[AwsS3BucketNotificationConfigurationS3KeyFilterRule](shapes-4.md#awss3bucketnotificationconfigurations3keyfilterrule)> | no |  | The filter rules for the filter. |

### AwsS3BucketNotificationConfigurationS3KeyFilterRule

- Kind: structure
- Details for a filter rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [AwsS3BucketNotificationConfigurationS3KeyFilterRuleName](shapes-4.md#awss3bucketnotificationconfigurations3keyfilterrulename) | no |  | Indicates whether the filter is based on the prefix or suffix of the Amazon S3 key. |
| `Value` | string | no | pattern `\S` | The filter value. |

### AwsS3BucketNotificationConfigurationS3KeyFilterRuleName

- Kind: enum

| Value | Description |
|---|---|
| `Prefix` |  |
| `Suffix` |  |

### AwsS3BucketObjectLockConfiguration

- Kind: structure
- The container element for S3 Object Lock configuration parameters. In Amazon S3, Object Lock can help prevent objects from being deleted or overwritten for a fixed amount of time or indefinitely.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ObjectLockEnabled` | string | no | pattern `\S` | Indicates whether the bucket has an Object Lock configuration enabled. |
| `Rule` | [AwsS3BucketObjectLockConfigurationRuleDetails](shapes-4.md#awss3bucketobjectlockconfigurationruledetails) | no |  | Specifies the Object Lock rule for the specified object. |

### AwsS3BucketObjectLockConfigurationRuleDefaultRetentionDetails

- Kind: structure
- The default S3 Object Lock retention mode and period that you want to apply to new objects placed in the specified Amazon S3 bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Days` | integer | no |  | The number of days that you want to specify for the default retention period. |
| `Mode` | string | no | pattern `\S` | The default Object Lock retention mode you want to apply to new objects placed in the specified bucket. |
| `Years` | integer | no |  | The number of years that you want to specify for the default retention period. |

### AwsS3BucketObjectLockConfigurationRuleDetails

- Kind: structure
- Specifies the S3 Object Lock rule for the specified object. In Amazon S3, Object Lock can help prevent objects from being deleted or overwritten for a fixed amount of time or indefinitely.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DefaultRetention` | [AwsS3BucketObjectLockConfigurationRuleDefaultRetentionDetails](shapes-4.md#awss3bucketobjectlockconfigurationruledefaultretentiondetails) | no |  | The default Object Lock retention mode and period that you want to apply to new objects placed in the specified bucket. |

### AwsS3BucketServerSideEncryptionByDefault

- Kind: structure
- Specifies the default server-side encryption to apply to new objects in the bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SSEAlgorithm` | string | no | pattern `\S` | Server-side encryption algorithm to use for the default encryption. Valid values are `aws: kms` or `AES256`. |
| `KMSMasterKeyID` | string | no | pattern `\S` | KMS key ID to use for the default encryption. |

### AwsS3BucketServerSideEncryptionConfiguration

- Kind: structure
- The encryption configuration for the S3 bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Rules` | list<[AwsS3BucketServerSideEncryptionRule](shapes-4.md#awss3bucketserversideencryptionrule)> | no |  | The encryption rules that are applied to the S3 bucket. |

### AwsS3BucketServerSideEncryptionRule

- Kind: structure
- An encryption rule to apply to the S3 bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplyServerSideEncryptionByDefault` | [AwsS3BucketServerSideEncryptionByDefault](shapes-4.md#awss3bucketserversideencryptionbydefault) | no |  | Specifies the default server-side encryption to apply to new objects in the bucket. If a `PUT` object request doesn't specify any server-side encryption, this default encryption is applied. |

### AwsS3BucketWebsiteConfiguration

- Kind: structure
- Website parameters for the S3 bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorDocument` | string | no | pattern `\S` | The name of the error document for the website. |
| `IndexDocumentSuffix` | string | no | pattern `\S` | The name of the index document for the website. |
| `RedirectAllRequestsTo` | [AwsS3BucketWebsiteConfigurationRedirectTo](shapes-4.md#awss3bucketwebsiteconfigurationredirectto) | no |  | The redirect behavior for requests to the website. |
| `RoutingRules` | list<[AwsS3BucketWebsiteConfigurationRoutingRule](shapes-4.md#awss3bucketwebsiteconfigurationroutingrule)> | no |  | The rules for applying redirects for requests to the website. |

### AwsS3BucketWebsiteConfigurationRedirectTo

- Kind: structure
- The redirect behavior for requests to the website.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Hostname` | string | no | pattern `\S` | The name of the host to redirect requests to. |
| `Protocol` | string | no | pattern `\S` | The protocol to use when redirecting requests. By default, this field uses the same protocol as the original request. Valid values are `http` or `https`. |

### AwsS3BucketWebsiteConfigurationRoutingRule

- Kind: structure
- A rule for redirecting requests to the website.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Condition` | [AwsS3BucketWebsiteConfigurationRoutingRuleCondition](shapes-4.md#awss3bucketwebsiteconfigurationroutingrulecondition) | no |  | Provides the condition that must be met in order to apply the routing rule. |
| `Redirect` | [AwsS3BucketWebsiteConfigurationRoutingRuleRedirect](shapes-4.md#awss3bucketwebsiteconfigurationroutingruleredirect) | no |  | Provides the rules to redirect the request if the condition in `Condition` is met. |

### AwsS3BucketWebsiteConfigurationRoutingRuleCondition

- Kind: structure
- The condition that must be met in order to apply the routing rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HttpErrorCodeReturnedEquals` | string | no | pattern `\S` | Indicates to redirect the request if the HTTP error code matches this value. |
| `KeyPrefixEquals` | string | no | pattern `\S` | Indicates to redirect the request if the key prefix matches this value. |

### AwsS3BucketWebsiteConfigurationRoutingRuleRedirect

- Kind: structure
- The rules to redirect the request if the condition in `Condition` is met.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Hostname` | string | no | pattern `\S` | The host name to use in the redirect request. |
| `HttpRedirectCode` | string | no | pattern `\S` | The HTTP redirect code to use in the response. |
| `Protocol` | string | no | pattern `\S` | The protocol to use to redirect the request. By default, uses the protocol from the original request. |
| `ReplaceKeyPrefixWith` | string | no | pattern `\S` | The object key prefix to use in the redirect request.<br>Cannot be provided if `ReplaceKeyWith` is present. |
| `ReplaceKeyWith` | string | no | pattern `\S` | The specific object key to use in the redirect request.<br>Cannot be provided if `ReplaceKeyPrefixWith` is present. |

### AwsS3ObjectDetails

- Kind: structure
- Details about an Amazon S3 object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LastModified` | string | no | pattern `\S` | Indicates when the object was last modified.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `ETag` | string | no | pattern `\S` | The opaque identifier assigned by a web server to a specific version of a resource found at a URL. |
| `VersionId` | string | no | pattern `\S` | The version of the object. |
| `ContentType` | string | no | pattern `\S` | A standard MIME type describing the format of the object data. |
| `ServerSideEncryption` | string | no | pattern `\S` | If the object is stored using server-side encryption, the value of the server-side encryption algorithm used when storing this object in Amazon S3. |
| `SSEKMSKeyId` | string | no | pattern `\S` | The identifier of the KMS symmetric customer managed key that was used for the object. |

### AwsSageMakerNotebookInstanceDetails

- Kind: structure
- Provides details about an Amazon SageMaker AI notebook instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceleratorTypes` | list<string> | no |  | A list of Amazon Elastic Inference instance types to associate with the notebook instance. Currently, only one instance type can be associated with a notebook instance. |
| `AdditionalCodeRepositories` | list<string> | no |  | An array of up to three Git repositories associated with the notebook instance. These can be either the names of Git repositories stored as resources in your account, or the URL of Git repositories in [CodeCommit](https://docs.aws.amazon.com/codecommit/latest/userguide/welcome.html) or in any other Git repository. These repositories are cloned at the same level as the default repository of your notebook instance. For more information, see [Associating Git repositories with SageMaker AI notebook instances](https://docs.aws.amazon.com/sagemaker/latest/dg/nbi-git-repo.html) in the Amazon SageMaker AI Developer Guide. |
| `DefaultCodeRepository` | string | no | pattern `\S` | The Git repository associated with the notebook instance as its default code repository. This can be either the name of a Git repository stored as a resource in your account, or the URL of a Git repository in [CodeCommit](https://docs.aws.amazon.com/codecommit/latest/userguide/welcome.html) or in any other Git repository. When you open a notebook instance, it opens in the directory that contains this repository. For more information, see [Associating Git repositories with SageMaker AI notebook instances](https://docs.aws.amazon.com/sagemaker/latest/dg/nbi-git-repo.html) in the Amazon SageMaker AI Developer Guide. |
| `DirectInternetAccess` | string | no | pattern `\S` | Sets whether SageMaker AI provides internet access to the notebook instance. If you set this to `Disabled`, this notebook instance is able to access resources only in your VPC, and is not be able to connect to SageMaker AI training and endpoint services unless you configure a Network Address Translation (NAT) Gateway in your VPC. |
| `FailureReason` | string | no | pattern `\S` | If status of the instance is `Failed`, the reason it failed. |
| `InstanceMetadataServiceConfiguration` | [AwsSageMakerNotebookInstanceMetadataServiceConfigurationDetails](shapes-4.md#awssagemakernotebookinstancemetadataserviceconfigurationdetails) | no |  | Information on the IMDS configuration of the notebook instance. |
| `InstanceType` | string | no | pattern `\S` | The type of machine learning (ML) compute instance to launch for the notebook instance. |
| `KmsKeyId` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of an Key Management Service (KMS) key that SageMaker AI uses to encrypt data on the storage volume attached to your notebook instance. The KMS key you provide must be enabled. For information, see [Enabling and disabling keys](https://docs.aws.amazon.com/kms/latest/developerguide/enabling-keys.html) in the Key Management Service Developer Guide. |
| `NetworkInterfaceId` | string | no | pattern `\S` | The network interface ID that SageMaker AI created when the instance was created. |
| `NotebookInstanceArn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the notebook instance. |
| `NotebookInstanceLifecycleConfigName` | string | no | pattern `\S` | The name of a notebook instance lifecycle configuration. |
| `NotebookInstanceName` | string | no | pattern `\S` | The name of the new notebook instance. |
| `NotebookInstanceStatus` | string | no | pattern `\S` | The status of the notebook instance. |
| `PlatformIdentifier` | string | no | pattern `\S` | The platform identifier of the notebook instance runtime environment. |
| `RoleArn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the IAM role associated with the instance. |
| `RootAccess` | string | no | pattern `\S` | Whether root access is enabled or disabled for users of the notebook instance. |
| `SecurityGroups` | list<string> | no |  | The VPC security group IDs. |
| `SubnetId` | string | no | pattern `\S` | The ID of the VPC subnet to which you have a connectivity from your ML compute instance. |
| `Url` | string | no | pattern `\S` | The URL that you use to connect to the Jupyter notebook that is running in your notebook instance. |
| `VolumeSizeInGB` | integer | no |  | The size, in GB, of the ML storage volume to attach to the notebook instance. |

### AwsSageMakerNotebookInstanceMetadataServiceConfigurationDetails

- Kind: structure
- Information on the instance metadata service (IMDS) configuration of the notebook instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MinimumInstanceMetadataServiceVersion` | string | no | pattern `\S` | Indicates the minimum IMDS version that the notebook instance supports. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/securityhub/service/2018-10-26/securityhub-2018-10-26.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).
- Mentions deprecation: members of the data type `AwsLambdaLayerVersionDetails`: the model description of `CompatibleRuntimes` says "The following list includes deprecated runtimes. For more information, see Runtime deprecation policy in the Lambda Developer Guide." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).

## Related

- [README](README.md)
