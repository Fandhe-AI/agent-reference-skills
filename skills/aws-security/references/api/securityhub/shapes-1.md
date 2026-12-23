---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/securityhub/service/2018-10-26/securityhub-2018-10-26.json
---

# AWS SecurityHub data types (securityhub) (part 1/9)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `securityhub`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/securityhub/service/2018-10-26/securityhub-2018-10-26.json#L1081-L1091 (shape `AutomationRulesActionType`, lines 1081-1091 of the model file, verbatim):

```json
    "com.amazonaws.securityhub#AutomationRulesActionType": {
      "type": "enum",
      "members": {
        "FINDING_FIELDS_UPDATE": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "FINDING_FIELDS_UPDATE"
          }
        }
      }
    },
```

## Options / Props

### AIDetails

- Kind: structure
- Contains information about self-hosted AI resources and their host resources. The fields that are present depend on the role of the resource.<br>On a self-hosted AI resource (a resource with a `SelfHosted::AI::` resource type, such as `SelfHosted::AI::Model` or `SelfHosted::AI::Agent`), the `HostResourceGuid` and `HostResourceType` fields link the resource to its host. The `CanonicalId` field identifies what the resource is, enabling aggregation of identical resources across multiple hosts.<br>On a host resource (such as an Amazon EC2 instance), the `SelfHostedAI*ResourceCount` fields contain the count for each `ResourceSubCategory` and the total count of self-hosted AI resources detected on the host.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HostResourceGuid` | string | no | pattern `\S` | The identifier of the host resource that hosts the self-hosted AI resource. Present only on self-hosted AI resources. |
| `HostResourceType` | string | no | pattern `\S` | The `ResourceType` of the host resource that hosts the self-hosted AI resource, such as `AWS::EC2::Instance`. Present only on self-hosted AI resources. |
| `CanonicalId` | string | no | pattern `\S` | The canonical identifier for the AI resource, independent of where it is deployed. Multiple occurrences of the same resource on different hosts share the same `CanonicalId`. For model resources, the value follows the format `model/<purl>`, such as `model/pkg:huggingface/meta-llama/llama-3-8b`. Present only on self-hosted AI resources. |
| `SelfHostedAIModelResourceCount` | integer | no |  | The number of self-hosted AI resources of `ResourceSubCategory` `Model` detected on the host resource. Present only on host resources. |
| `SelfHostedAIAgentResourceCount` | integer | no |  | The number of self-hosted AI resources of `ResourceSubCategory` `Agent` detected on the host resource. Present only on host resources. |
| `SelfHostedAIModelServingResourceCount` | integer | no |  | The number of self-hosted AI resources of `ResourceSubCategory` `ModelServing` detected on the host resource. Present only on host resources. |
| `SelfHostedAIExternalEndpointResourceCount` | integer | no |  | The number of self-hosted AI resources of `ResourceSubCategory` `ExternalEndpoint` detected on the host resource. Present only on host resources. |
| `SelfHostedAIDevelopmentResourceCount` | integer | no |  | The number of self-hosted AI resources of `ResourceSubCategory` `Development` detected on the host resource. Present only on host resources. |
| `SelfHostedAIAgentFrameworkResourceCount` | integer | no |  | The number of self-hosted AI resources of `ResourceSubCategory` `AgentFramework` detected on the host resource. Present only on host resources. |
| `SelfHostedAIAgentToolsAndIdentityResourceCount` | integer | no |  | The number of self-hosted AI resources of `ResourceSubCategory` `AgentToolsAndIdentity` detected on the host resource. Present only on host resources. |
| `SelfHostedTotalAIResourceCount` | integer | no |  | The total number of all self-hosted AI resources detected on the host resource. Present only on host resources. |

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You don't have permission to perform the action specified in the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | pattern `\S` |  |
| `Code` | string | no | pattern `\S` |  |

### AccountDetails

- Kind: structure
- The details of an Amazon Web Services account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | yes |  | The ID of an Amazon Web Services account. |
| `Email` | string | no | pattern `\S` | The email of an Amazon Web Services account. |

### ActionLocalIpDetails

- Kind: structure
- Provides information about the IP address where the scanned port is located.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IpAddressV4` | string | no | pattern `\S` | The IP address. |

### ActionLocalPortDetails

- Kind: structure
- For `NetworkConnectionAction` and `PortProbeDetails`, `LocalPortDetails` provides information about the local port that was involved in the action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Port` | integer | no |  | The number of the port. |
| `PortName` | string | no | pattern `\S` | The port name of the local connection.<br>Length Constraints: 128. |

### ActionRemotePortDetails

- Kind: structure
- Provides information about the remote port that was involved in an attempted network connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Port` | integer | no |  | The number of the port. |
| `PortName` | string | no | pattern `\S` | The port name of the remote connection.<br>Length Constraints: 128. |

### ActionTarget

- Kind: structure
- An `ActionTarget` object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ActionTargetArn` | string | yes | pattern `\S` | The ARN for the target action. |
| `Name` | string | yes | pattern `\S` | The name of the action target. |
| `Description` | string | yes | pattern `\S` | The description of the target action. |

### ActorSession

- Kind: structure
- Contains information about the authenticated session used by the threat actor identified in an Amazon GuardDuty Extended Threat Detection attack sequence. GuardDuty generates an attack sequence finding when multiple events align to a potentially suspicious activity. To receive GuardDuty attack sequence findings in Security Hub CSPM, you must have GuardDuty enabled. For more information, see [GuardDuty Extended Threat Detection](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty-extended-threat-detection.html) in the Amazon GuardDuty User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Uid` | string | no | pattern `\S` | Unique identifier of the session. |
| `MfaStatus` | [ActorSessionMfaStatus](shapes-1.md#actorsessionmfastatus) | no |  | Indicates whether multi-factor authentication (MFA) was used for authentication during the session.<br>In CloudTrail, you can find this value as `userIdentity.sessionContext.attributes.mfaAuthenticated`. |
| `CreatedTime` | long | no |  | The timestamp for when the session was created.<br>In CloudTrail, you can find this value as `userIdentity.sessionContext.attributes.creationDate`. |
| `Issuer` | string | no | pattern `\S` | The issuer of the session.<br>In CloudTrail, you can find this value as `userIdentity.sessionContext.sessionIssuer.arn`. |

### ActorSessionMfaStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### Adjustment

- Kind: structure
- An adjustment to the CVSS metric.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Metric` | string | no | pattern `\S` | The metric to adjust. |
| `Reason` | string | no | pattern `\S` | The reason for the adjustment. |

### AdminAccount

- Kind: structure
- Represents a Security Hub CSPM administrator account designated by an organization management account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | no | pattern `\S` | The Amazon Web Services account identifier of the Security Hub CSPM administrator account. |
| `Status` | [AdminStatus](shapes-1.md#adminstatus) | no |  | The current status of the Security Hub CSPM administrator account. Indicates whether the account is currently enabled as a Security Hub CSPM administrator. |

### AdminStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLE_IN_PROGRESS` |  |

### AggregatorV2

- Kind: structure
- Specifies a cross-Region data aggregation configuration, including the aggregation Region and any linked Regions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AggregatorV2Arn` | string | no | pattern `\S` | The ARN of the aggregatorV2. |

### AllowedOperators

- Kind: enum

| Value | Description |
|---|---|
| `AND` |  |
| `OR` |  |

### AssociatedStandard

- Kind: structure
- Information about an enabled security standard in which a security control is enabled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StandardsId` | string | no | pattern `\S` | The unique identifier of a standard in which a control is enabled. This field consists of the resource portion of the Amazon Resource Name (ARN) returned for a standard in the [DescribeStandards](https://docs.aws.amazon.com/securityhub/1.0/APIReference/API_DescribeStandards.html) API response. |

### AssociationSetDetails

- Kind: structure
- The associations between a route table and one or more subnets or a gateway.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssociationState` | [AssociationStateDetails](shapes-1.md#associationstatedetails) | no |  | The state of the association between a route table and a subnet or gateway. |
| `GatewayId` | string | no | pattern `\S` | The ID of the internet gateway or virtual private gateway. |
| `Main` | boolean | no |  | Indicates whether this is the main route table. |
| `RouteTableAssociationId` | string | no | pattern `\S` | The ID of the association. |
| `RouteTableId` | string | no | pattern `\S` | The ID of the route table. |
| `SubnetId` | string | no | pattern `\S` | The ID of the subnet. A subnet ID is not returned for an implicit association. |

### AssociationStateDetails

- Kind: structure
- Describes the state of an association between a route table and a subnet or gateway.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `State` | string | no | pattern `\S` | The state of the association. |
| `StatusMessage` | string | no | pattern `\S` | The status message, if applicable. |

### AssociationStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### AssociationType

- Kind: enum

| Value | Description |
|---|---|
| `INHERITED` |  |
| `APPLIED` |  |

### AutoEnableStandards

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |
| `DEFAULT` |  |

### AutomationRulesActionType

- Kind: enum

| Value | Description |
|---|---|
| `FINDING_FIELDS_UPDATE` |  |

### AutomationRulesActionTypeObjectV2

- Kind: structure
- Allows you to customize security response workflows.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [AutomationRulesActionTypeV2](shapes-1.md#automationrulesactiontypev2) | no |  | The category of action to be executed by the automation rule. |

### AutomationRulesActionTypeV2

- Kind: enum

| Value | Description |
|---|---|
| `FINDING_FIELDS_UPDATE` |  |
| `EXTERNAL_INTEGRATION` |  |
| `RESOURCE_FIELDS_UPDATE` |  |

### AutomationRulesFindingFieldsUpdateV2

- Kind: structure
- Allows you to define the structure for modifying specific fields in security findings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SeverityId` | integer | no |  | The severity level to be assigned to findings that match the automation rule criteria. |
| `Comment` | string | no | pattern `\S` | Notes or contextual information for findings that are modified by the automation rule. |
| `StatusId` | integer | no |  | The status to be applied to findings that match automation rule criteria. |

### AvailabilityZone

- Kind: structure
- Information about an Availability Zone.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ZoneName` | string | no | pattern `\S` | The name of the Availability Zone. |
| `SubnetId` | string | no | pattern `\S` | The ID of the subnet. You can specify one subnet per Availability Zone. |

### AwsAmazonMqBrokerDetails

- Kind: structure
- Provides details about an Amazon MQ message broker. A message broker allows software applications and components to communicate using various programming languages, operating systems, and formal messaging protocols.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AuthenticationStrategy` | string | no | pattern `\S` | The authentication strategy used to secure the broker. The default is `SIMPLE`. |
| `AutoMinorVersionUpgrade` | boolean | no |  | Whether automatically upgrade new minor versions for brokers, as new versions are released and supported by Amazon MQ. Automatic upgrades occur during the scheduled maintenance window of the broker or after a manual broker reboot. |
| `BrokerArn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the broker. |
| `BrokerName` | string | no | pattern `\S` | The broker's name. |
| `DeploymentMode` | string | no | pattern `\S` | The broker's deployment mode. |
| `EncryptionOptions` | [AwsAmazonMqBrokerEncryptionOptionsDetails](shapes-1.md#awsamazonmqbrokerencryptionoptionsdetails) | no |  | Encryption options for the broker. Doesn’t apply to RabbitMQ brokers. |
| `EngineType` | string | no | pattern `\S` | The type of broker engine. |
| `EngineVersion` | string | no | pattern `\S` | The version of the broker engine. |
| `HostInstanceType` | string | no | pattern `\S` | The broker's instance type. |
| `BrokerId` | string | no | pattern `\S` | The unique ID that Amazon MQ generates for the broker. |
| `LdapServerMetadata` | [AwsAmazonMqBrokerLdapServerMetadataDetails](shapes-1.md#awsamazonmqbrokerldapservermetadatadetails) | no |  | The metadata of the Lightweight Directory Access Protocol (LDAP) server used to authenticate and authorize connections to the broker. This is an optional failover server. |
| `Logs` | [AwsAmazonMqBrokerLogsDetails](shapes-1.md#awsamazonmqbrokerlogsdetails) | no |  | Turns on Amazon CloudWatch logging for brokers. |
| `MaintenanceWindowStartTime` | [AwsAmazonMqBrokerMaintenanceWindowStartTimeDetails](shapes-1.md#awsamazonmqbrokermaintenancewindowstarttimedetails) | no |  | The scheduled time period (UTC) during which Amazon MQ begins to apply pending updates or patches to the broker. |
| `PubliclyAccessible` | boolean | no |  | Permits connections from applications outside of the VPC that hosts the broker's subnets. |
| `SecurityGroups` | list<string> | no |  | The list of rules (one minimum, 125 maximum) that authorize connections to brokers. |
| `StorageType` | string | no | pattern `\S` | The broker's storage type. |
| `SubnetIds` | list<string> | no |  | The list of groups that define which subnets and IP ranges the broker can use from different Availability Zones. |
| `Users` | list<[AwsAmazonMqBrokerUsersDetails](shapes-1.md#awsamazonmqbrokerusersdetails)> | no |  | The list of all broker usernames for the specified broker. Doesn't apply to RabbitMQ brokers. |

### AwsAmazonMqBrokerEncryptionOptionsDetails

- Kind: structure
- Provides details about broker encryption options.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KmsKeyId` | string | no | pattern `\S` | The KMS key that’s used to encrypt your data at rest. If not provided, Amazon MQ will use a default KMS key to encrypt your data. |
| `UseAwsOwnedKey` | boolean | no |  | Specifies that an KMS key should be used for at-rest encryption. Set to `true` by default if no value is provided (for example, for RabbitMQ brokers). |

### AwsAmazonMqBrokerLdapServerMetadataDetails

- Kind: structure
- The metadata of the Lightweight Directory Access Protocol (LDAP) server used to authenticate and authorize connections to the broker. This is an optional failover server.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Hosts` | list<string> | no |  | Specifies the location of the LDAP server, such as Amazon Web Services Directory Service for Microsoft Active Directory. |
| `RoleBase` | string | no | pattern `\S` | The distinguished name of the node in the directory information tree (DIT) to search for roles or groups. |
| `RoleName` | string | no | pattern `\S` | The group name attribute in a role entry whose value is the name of that role. |
| `RoleSearchMatching` | string | no | pattern `\S` | The LDAP search filter used to find roles within the `roleBase`. |
| `RoleSearchSubtree` | boolean | no |  | The directory search scope for the role. If set to `true`, the scope is to search the entire subtree. |
| `ServiceAccountUsername` | string | no | pattern `\S` | A username for the service account, which is an account in your LDAP server that has access to initiate a connection. |
| `UserBase` | string | no | pattern `\S` | Selects a particular subtree of the directory information tree (DIT) to search for user entries. |
| `UserRoleName` | string | no | pattern `\S` | The name of the LDAP attribute in the user's directory entry for the user's group membership. |
| `UserSearchMatching` | string | no | pattern `\S` | The LDAP search filter used to find users within the `userBase`. |
| `UserSearchSubtree` | boolean | no |  | The directory search scope for the user. If set to true, the scope is to search the entire subtree. |

### AwsAmazonMqBrokerLogsDetails

- Kind: structure
- Provides information about logs to be activated for the specified broker.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Audit` | boolean | no |  | Activates audit logging. Every user management action made using JMX or the ActiveMQ Web Console is logged. Doesn't apply to RabbitMQ brokers. |
| `General` | boolean | no |  | Activates general logging. |
| `AuditLogGroup` | string | no | pattern `\S` | The location of the CloudWatch Logs log group where audit logs are sent. |
| `GeneralLogGroup` | string | no | pattern `\S` | The location of the CloudWatch Logs log group where general logs are sent. |
| `Pending` | [AwsAmazonMqBrokerLogsPendingDetails](shapes-1.md#awsamazonmqbrokerlogspendingdetails) | no |  | The list of information about logs that are to be turned on for the specified broker. |

### AwsAmazonMqBrokerLogsPendingDetails

- Kind: structure
- Provides information about logs to be activated for the specified broker.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Audit` | boolean | no |  | Activates audit logging. Every user management action made using JMX or the ActiveMQ Web Console is logged. Doesn't apply to RabbitMQ brokers. |
| `General` | boolean | no |  | Activates general logging. |

### AwsAmazonMqBrokerMaintenanceWindowStartTimeDetails

- Kind: structure
- The scheduled time period (UTC) during which Amazon MQ begins to apply pending updates or patches to the broker.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DayOfWeek` | string | no | pattern `\S` | The day of the week on which the maintenance window falls. |
| `TimeOfDay` | string | no | pattern `\S` | The time, in 24-hour format, on which the maintenance window falls. |
| `TimeZone` | string | no | pattern `\S` | The time zone in either the Country/City format or the UTC offset format. UTC is the default format. |

### AwsAmazonMqBrokerUsersDetails

- Kind: structure
- Provides details about the broker usernames for the specified broker. Doesn't apply to RabbitMQ brokers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PendingChange` | string | no | pattern `\S` | The type of change pending for the broker user. |
| `Username` | string | no | pattern `\S` | The username of the broker user. |

### AwsApiCallActionDomainDetails

- Kind: structure
- Provided if `CallerType` is `domain`. It provides information about the DNS domain that issued the API call.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Domain` | string | no | pattern `\S` | The name of the DNS domain that issued the API call.<br>Length Constraints: 128. |

### AwsApiGatewayAccessLogSettings

- Kind: structure
- Contains information about settings for logging access for the stage.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Format` | string | no | pattern `\S` | A single-line format of the access logs of data, as specified by selected `$context` variables. The format must include at least `$context.requestId`. |
| `DestinationArn` | string | no | pattern `\S` | The ARN of the CloudWatch Logs log group that receives the access logs. |

### AwsApiGatewayCanarySettings

- Kind: structure
- Contains information about settings for canary deployment in the stage.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PercentTraffic` | double | no |  | The percentage of traffic that is diverted to a canary deployment. |
| `DeploymentId` | string | no | pattern `\S` | The deployment identifier for the canary deployment. |
| `StageVariableOverrides` | map<string, string> | no |  | Stage variables that are overridden in the canary release deployment. The variables include new stage variables that are introduced in the canary.<br>Each variable is represented as a string-to-string map between the stage variable name and the variable value. |
| `UseStageCache` | boolean | no |  | Indicates whether the canary deployment uses the stage cache. |

### AwsApiGatewayEndpointConfiguration

- Kind: structure
- Contains information about the endpoints for the API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Types` | list<string> | no |  | A list of endpoint types for the REST API.<br>For an edge-optimized API, the endpoint type is `EDGE`. For a Regional API, the endpoint type is `REGIONAL`. For a private API, the endpoint type is `PRIVATE`. |

### AwsApiGatewayMethodSettings

- Kind: structure
- Defines settings for a method for the stage.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetricsEnabled` | boolean | no |  | Indicates whether CloudWatch metrics are enabled for the method. |
| `LoggingLevel` | string | no | pattern `\S` | The logging level for this method. The logging level affects the log entries that are pushed to CloudWatch Logs.<br>If the logging level is `ERROR`, then the logs only include error-level entries.<br>If the logging level is `INFO`, then the logs include both `ERROR` events and extra informational events.<br>Valid values: `OFF` \| `ERROR` \| `INFO` |
| `DataTraceEnabled` | boolean | no |  | Indicates whether data trace logging is enabled for the method. Data trace logging affects the log entries that are pushed to CloudWatch Logs. |
| `ThrottlingBurstLimit` | integer | no |  | The throttling burst limit for the method. |
| `ThrottlingRateLimit` | double | no |  | The throttling rate limit for the method. |
| `CachingEnabled` | boolean | no |  | Indicates whether responses are cached and returned for requests. For responses to be cached, a cache cluster must be enabled on the stage. |
| `CacheTtlInSeconds` | integer | no |  | Specifies the time to live (TTL), in seconds, for cached responses. The higher the TTL, the longer the response is cached. |
| `CacheDataEncrypted` | boolean | no |  | Indicates whether the cached responses are encrypted. |
| `RequireAuthorizationForCacheControl` | boolean | no |  | Indicates whether authorization is required for a cache invalidation request. |
| `UnauthorizedCacheControlHeaderStrategy` | string | no | pattern `\S` | Indicates how to handle unauthorized requests for cache invalidation.<br>Valid values: `FAIL_WITH_403` \| `SUCCEED_WITH_RESPONSE_HEADER` \| `SUCCEED_WITHOUT_RESPONSE_HEADER` |
| `HttpMethod` | string | no | pattern `\S` | The HTTP method. You can use an asterisk (\*) as a wildcard to apply method settings to multiple methods. |
| `ResourcePath` | string | no | pattern `\S` | The resource path for this method. Forward slashes (/) are encoded as ~1 . The initial slash must include a forward slash.<br>For example, the path value `/resource/subresource` must be encoded as `/~1resource~1subresource`.<br>To specify the root path, use only a slash (/). You can use an asterisk (\*) as a wildcard to apply method settings to multiple methods. |

### AwsApiGatewayRestApiDetails

- Kind: structure
- Contains information about a REST API in version 1 of Amazon API Gateway.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | pattern `\S` | The identifier of the REST API. |
| `Name` | string | no | pattern `\S` | The name of the REST API. |
| `Description` | string | no | pattern `\S` | A description of the REST API. |
| `CreatedDate` | string | no | pattern `\S` | Indicates when the API was created.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `Version` | string | no | pattern `\S` | The version identifier for the REST API. |
| `BinaryMediaTypes` | list<string> | no |  | The list of binary media types supported by the REST API. |
| `MinimumCompressionSize` | integer | no |  | The minimum size in bytes of a payload before compression is enabled.<br>If `null`, then compression is disabled.<br>If 0, then all payloads are compressed. |
| `ApiKeySource` | string | no | pattern `\S` | The source of the API key for metering requests according to a usage plan.<br>`HEADER` indicates whether to read the API key from the X-API-Key header of a request.<br>`AUTHORIZER` indicates whether to read the API key from the `UsageIdentifierKey` from a custom authorizer. |
| `EndpointConfiguration` | [AwsApiGatewayEndpointConfiguration](shapes-1.md#awsapigatewayendpointconfiguration) | no |  | The endpoint configuration of the REST API. |

### AwsApiGatewayStageDetails

- Kind: structure
- Provides information about a version 1 Amazon API Gateway stage.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeploymentId` | string | no | pattern `\S` | The identifier of the deployment that the stage points to. |
| `ClientCertificateId` | string | no | pattern `\S` | The identifier of the client certificate for the stage. |
| `StageName` | string | no | pattern `\S` | The name of the stage. |
| `Description` | string | no | pattern `\S` | A description of the stage. |
| `CacheClusterEnabled` | boolean | no |  | Indicates whether a cache cluster is enabled for the stage. |
| `CacheClusterSize` | string | no | pattern `\S` | If a cache cluster is enabled, the size of the cache cluster. |
| `CacheClusterStatus` | string | no | pattern `\S` | If a cache cluster is enabled, the status of the cache cluster. |
| `MethodSettings` | list<[AwsApiGatewayMethodSettings](shapes-1.md#awsapigatewaymethodsettings)> | no |  | Defines the method settings for the stage. |
| `Variables` | map<string, string> | no |  | A map that defines the stage variables for the stage.<br>Variable names can have alphanumeric and underscore characters.<br>Variable values can contain the following characters:<br>- Uppercase and lowercase letters<br>- Numbers<br>- Special characters -.\_~:/?#&=, |
| `DocumentationVersion` | string | no | pattern `\S` | The version of the API documentation that is associated with the stage. |
| `AccessLogSettings` | [AwsApiGatewayAccessLogSettings](shapes-1.md#awsapigatewayaccesslogsettings) | no |  | Settings for logging access for the stage. |
| `CanarySettings` | [AwsApiGatewayCanarySettings](shapes-1.md#awsapigatewaycanarysettings) | no |  | Information about settings for canary deployment in the stage. |
| `TracingEnabled` | boolean | no |  | Indicates whether active tracing with X-Ray is enabled for the stage. |
| `CreatedDate` | string | no | pattern `\S` | Indicates when the stage was created.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `LastUpdatedDate` | string | no | pattern `\S` | Indicates when the stage was most recently updated.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `WebAclArn` | string | no | pattern `\S` | The ARN of the web ACL associated with the stage. |

### AwsApiGatewayV2RouteSettings

- Kind: structure
- Contains route settings for a stage.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DetailedMetricsEnabled` | boolean | no |  | Indicates whether detailed metrics are enabled. |
| `LoggingLevel` | string | no | pattern `\S` | The logging level. The logging level affects the log entries that are pushed to CloudWatch Logs. Supported only for WebSocket APIs.<br>If the logging level is `ERROR`, then the logs only include error-level entries.<br>If the logging level is `INFO`, then the logs include both `ERROR` events and extra informational events.<br>Valid values: `OFF` \| `ERROR` \| `INFO` |
| `DataTraceEnabled` | boolean | no |  | Indicates whether data trace logging is enabled. Data trace logging affects the log entries that are pushed to CloudWatch Logs. Supported only for WebSocket APIs. |
| `ThrottlingBurstLimit` | integer | no |  | The throttling burst limit. |
| `ThrottlingRateLimit` | double | no |  | The throttling rate limit. |

### AwsApiGatewayV2StageDetails

- Kind: structure
- Contains information about a version 2 stage for Amazon API Gateway.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientCertificateId` | string | no | pattern `\S` | The identifier of a client certificate for a stage. Supported only for WebSocket API calls. |
| `CreatedDate` | string | no | pattern `\S` | Indicates when the stage was created.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `Description` | string | no | pattern `\S` | The description of the stage. |
| `DefaultRouteSettings` | [AwsApiGatewayV2RouteSettings](shapes-1.md#awsapigatewayv2routesettings) | no |  | Default route settings for the stage. |
| `DeploymentId` | string | no | pattern `\S` | The identifier of the deployment that the stage is associated with. |
| `LastUpdatedDate` | string | no | pattern `\S` | Indicates when the stage was most recently updated.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `RouteSettings` | [AwsApiGatewayV2RouteSettings](shapes-1.md#awsapigatewayv2routesettings) | no |  | The route settings for the stage. |
| `StageName` | string | no | pattern `\S` | The name of the stage. |
| `StageVariables` | map<string, string> | no |  | A map that defines the stage variables for the stage.<br>Variable names can have alphanumeric and underscore characters.<br>Variable values can contain the following characters:<br>- Uppercase and lowercase letters<br>- Numbers<br>- Special characters -.\_~:/?#&=, |
| `AccessLogSettings` | [AwsApiGatewayAccessLogSettings](shapes-1.md#awsapigatewayaccesslogsettings) | no |  | Information about settings for logging access for the stage. |
| `AutoDeploy` | boolean | no |  | Indicates whether updates to an API automatically trigger a new deployment. |
| `LastDeploymentStatusMessage` | string | no | pattern `\S` | The status of the last deployment of a stage. Supported only if the stage has automatic deployment enabled. |
| `ApiGatewayManaged` | boolean | no |  | Indicates whether the stage is managed by API Gateway. |

### AwsAppSyncGraphQlApiAdditionalAuthenticationProvidersDetails

- Kind: structure
- A list of additional authentication providers for the GraphqlApi API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AuthenticationType` | string | no | pattern `\S` | The type of security configuration for your GraphQL API: API key, Identity and Access Management (IAM), OpenID Connect (OIDC), Amazon Cognito user pools, or Lambda. |
| `LambdaAuthorizerConfig` | [AwsAppSyncGraphQlApiLambdaAuthorizerConfigDetails](shapes-1.md#awsappsyncgraphqlapilambdaauthorizerconfigdetails) | no |  | The configuration for Lambda function authorization. |
| `OpenIdConnectConfig` | [AwsAppSyncGraphQlApiOpenIdConnectConfigDetails](shapes-1.md#awsappsyncgraphqlapiopenidconnectconfigdetails) | no |  | The OpenID Connect configuration. |
| `UserPoolConfig` | [AwsAppSyncGraphQlApiUserPoolConfigDetails](shapes-1.md#awsappsyncgraphqlapiuserpoolconfigdetails) | no |  | The Amazon Cognito user pools configuration. |

### AwsAppSyncGraphQlApiDetails

- Kind: structure
- Provides details about an AppSync Graph QL API, which lets you query multiple databases, microservices, and APIs from a single GraphQL endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApiId` | string | no | pattern `\S` | The unique identifier for the API. |
| `Id` | string | no | pattern `\S` | The unique identifier for the API. |
| `OpenIdConnectConfig` | [AwsAppSyncGraphQlApiOpenIdConnectConfigDetails](shapes-1.md#awsappsyncgraphqlapiopenidconnectconfigdetails) | no |  | Specifies the authorization configuration for using an OpenID Connect compliant service with an AppSync GraphQL API endpoint. |
| `Name` | string | no | pattern `\S` | The API name. |
| `LambdaAuthorizerConfig` | [AwsAppSyncGraphQlApiLambdaAuthorizerConfigDetails](shapes-1.md#awsappsyncgraphqlapilambdaauthorizerconfigdetails) | no |  | Specifies the configuration for Lambda function authorization. |
| `XrayEnabled` | boolean | no |  | Indicates whether to use X-Ray tracing for the GraphQL API. |
| `Arn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the API. |
| `UserPoolConfig` | [AwsAppSyncGraphQlApiUserPoolConfigDetails](shapes-1.md#awsappsyncgraphqlapiuserpoolconfigdetails) | no |  | The Amazon Cognito user pools configuration. |
| `AuthenticationType` | string | no | pattern `\S` | The type of security configuration for your GraphQL API: API key, Identity and Access Management (IAM), OpenID Connect (OIDC), Amazon Cognito user pools, or Lambda. |
| `LogConfig` | [AwsAppSyncGraphQlApiLogConfigDetails](shapes-1.md#awsappsyncgraphqlapilogconfigdetails) | no |  | The Amazon CloudWatch Logs configuration. |
| `AdditionalAuthenticationProviders` | list<[AwsAppSyncGraphQlApiAdditionalAuthenticationProvidersDetails](shapes-1.md#awsappsyncgraphqlapiadditionalauthenticationprovidersdetails)> | no |  | A list of additional authentication providers for the GraphQL API. |
| `WafWebAclArn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the WAF web access control list (web ACL) associated with this GraphQL API, if one exists. |

### AwsAppSyncGraphQlApiLambdaAuthorizerConfigDetails

- Kind: structure
- Specifies the authorization configuration for using an Lambda function with your AppSync GraphQL API endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AuthorizerResultTtlInSeconds` | integer | no |  | The number of seconds a response should be cached for. The default is 5 minutes (300 seconds). |
| `AuthorizerUri` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the Lambda function to be called for authorization. This can be a standard Lambda ARN, a version ARN (.../v3), or an alias ARN. |
| `IdentityValidationExpression` | string | no | pattern `\S` | A regular expression for validation of tokens before the Lambda function is called. |

### AwsAppSyncGraphQlApiLogConfigDetails

- Kind: structure
- Specifies the logging configuration when writing GraphQL operations and tracing to Amazon CloudWatch for an AppSync GraphQL API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CloudWatchLogsRoleArn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the service role that AppSync assumes to publish to CloudWatch Logs in your account. |
| `ExcludeVerboseContent` | boolean | no |  | Set to `TRUE` to exclude sections that contain information such as headers, context, and evaluated mapping templates, regardless of logging level. |
| `FieldLogLevel` | string | no | pattern `\S` | The field logging level. |

### AwsAppSyncGraphQlApiOpenIdConnectConfigDetails

- Kind: structure
- Specifies the authorization configuration for using an OpenID Connect compliant service with your AppSync GraphQL API endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AuthTtL` | long | no |  | The number of milliseconds that a token is valid after being authenticated. |
| `ClientId` | string | no | pattern `\S` | The client identifier of the relying party at the OpenID identity provider. This identifier is typically obtained when the relying party is registered with the OpenID identity provider. You can specify a regular expression so that AppSync can validate against multiple client identifiers at a time. |
| `IatTtL` | long | no |  | The number of milliseconds that a token is valid after it's issued to a user. |
| `Issuer` | string | no | pattern `\S` | The issuer for the OIDC configuration. The issuer returned by discovery must exactly match the value of `iss` in the ID token. |

### AwsAppSyncGraphQlApiUserPoolConfigDetails

- Kind: structure
- Specifies the authorization configuration for using Amazon Cognito user pools with your AppSync GraphQL API endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AppIdClientRegex` | string | no | pattern `\S` | A regular expression for validating the incoming Amazon Cognito user pools app client ID. If this value isn't set, no filtering is applied. |
| `AwsRegion` | string | no | pattern `\S` | The Amazon Web Services Region in which the user pool was created. |
| `DefaultAction` | string | no | pattern `\S` | The action that you want your GraphQL API to take when a request that uses Amazon Cognito user pools authentication doesn't match the Amazon Cognito user pools configuration. |
| `UserPoolId` | string | no | pattern `\S` | The user pool ID. |

### AwsAthenaWorkGroupConfigurationDetails

- Kind: structure
- The configuration of the workgroup, which includes the location in Amazon Simple Storage Service (Amazon S3) where query results are stored, the encryption option, if any, used for query results, whether Amazon CloudWatch metrics are enabled for the workgroup, and the limit for the amount of bytes scanned (cutoff) per query, if it is specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResultConfiguration` | [AwsAthenaWorkGroupConfigurationResultConfigurationDetails](shapes-1.md#awsathenaworkgroupconfigurationresultconfigurationdetails) | no |  | The location in Amazon S3 where query and calculation results are stored and the encryption option, if any, used for query and calculation results. These are known as client-side settings. If workgroup settings override client-side settings, then the query uses the workgroup settings. |

### AwsAthenaWorkGroupConfigurationResultConfigurationDetails

- Kind: structure
- The location in Amazon Simple Storage Service (Amazon S3) where query and calculation results are stored and the encryption option, if any, used for query and calculation results. These are known as client-side settings. If workgroup settings override client-side settings, then the query uses the workgroup settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EncryptionConfiguration` | [AwsAthenaWorkGroupConfigurationResultConfigurationEncryptionConfigurationDetails](shapes-1.md#awsathenaworkgroupconfigurationresultconfigurationencryptionconfigurationdetails) | no |  | Specifies the method used to encrypt the user’s data stores in the Athena workgroup. |

### AwsAthenaWorkGroupConfigurationResultConfigurationEncryptionConfigurationDetails

- Kind: structure
- Specifies the method used to encrypt the user’s data stores in the Athena workgroup.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EncryptionOption` | string | no | pattern `\S` | Indicates whether Amazon Simple Storage Service (Amazon S3) server-side encryption with Amazon S3 managed keys (SSE_S3), server-side encryption with KMS keys (SSE_KMS), or client-side encryption with KMS customer managed keys (CSE_KMS) is used. |
| `KmsKey` | string | no | pattern `\S` | For `SSE_KMS` and `CSE_KMS`, this is the KMS key Amazon Resource Name (ARN) or ID. |

### AwsAthenaWorkGroupDetails

- Kind: structure
- Provides information about an Amazon Athena workgroup.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | pattern `\S` | The workgroup name. |
| `Description` | string | no | pattern `\S` | The workgroup description. |
| `State` | string | no | pattern `\S` | Whether the workgroup is enabled or disabled. |
| `Configuration` | [AwsAthenaWorkGroupConfigurationDetails](shapes-1.md#awsathenaworkgroupconfigurationdetails) | no |  | The configuration of the workgroup, which includes the location in Amazon Simple Storage Service (Amazon S3) where query results are stored, the encryption option, if any, used for query results, whether Amazon CloudWatch metrics are enabled for the workgroup, and the limit for the amount of bytes scanned (cutoff) per query, if it is specified. |

### AwsAutoScalingAutoScalingGroupAvailabilityZonesListDetails

- Kind: structure
- An Availability Zone for the automatic scaling group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | string | no | pattern `\S` | The name of the Availability Zone. |

### AwsAutoScalingAutoScalingGroupDetails

- Kind: structure
- Provides details about an auto scaling group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LaunchConfigurationName` | string | no | pattern `\S` | The name of the launch configuration. |
| `LoadBalancerNames` | list<string> | no |  | The list of load balancers associated with the group. |
| `HealthCheckType` | string | no | pattern `\S` | The service to use for the health checks. Valid values are `EC2` or `ELB`. |
| `HealthCheckGracePeriod` | integer | no |  | The amount of time, in seconds, that Amazon EC2 Auto Scaling waits before it checks the health status of an EC2 instance that has come into service. |
| `CreatedTime` | string | no | pattern `\S` | Indicates when the auto scaling group was created.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `MixedInstancesPolicy` | [AwsAutoScalingAutoScalingGroupMixedInstancesPolicyDetails](shapes-1.md#awsautoscalingautoscalinggroupmixedinstancespolicydetails) | no |  | The mixed instances policy for the automatic scaling group. |
| `AvailabilityZones` | list<[AwsAutoScalingAutoScalingGroupAvailabilityZonesListDetails](shapes-1.md#awsautoscalingautoscalinggroupavailabilityzoneslistdetails)> | no |  | The list of Availability Zones for the automatic scaling group. |
| `LaunchTemplate` | [AwsAutoScalingAutoScalingGroupLaunchTemplateLaunchTemplateSpecification](shapes-1.md#awsautoscalingautoscalinggrouplaunchtemplatelaunchtemplatespecification) | no |  | The launch template to use. |
| `CapacityRebalance` | boolean | no |  | Indicates whether capacity rebalancing is enabled. |

### AwsAutoScalingAutoScalingGroupLaunchTemplateLaunchTemplateSpecification

- Kind: structure
- Details about the launch template to use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LaunchTemplateId` | string | no | pattern `\S` | The identifier of the launch template. You must specify either `LaunchTemplateId` or `LaunchTemplateName`. |
| `LaunchTemplateName` | string | no | pattern `\S` | The name of the launch template. You must specify either `LaunchTemplateId` or `LaunchTemplateName`. |
| `Version` | string | no | pattern `\S` | Identifies the version of the launch template. You can specify a version identifier, or use the values `$Latest` or `$Default`. |

### AwsAutoScalingAutoScalingGroupMixedInstancesPolicyDetails

- Kind: structure
- The mixed instances policy for the automatic scaling group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstancesDistribution` | [AwsAutoScalingAutoScalingGroupMixedInstancesPolicyInstancesDistributionDetails](shapes-1.md#awsautoscalingautoscalinggroupmixedinstancespolicyinstancesdistributiondetails) | no |  | The instances distribution. The instances distribution specifies the distribution of On-Demand Instances and Spot Instances, the maximum price to pay for Spot Instances, and how the Auto Scaling group allocates instance types to fulfill On-Demand and Spot capacity. |
| `LaunchTemplate` | [AwsAutoScalingAutoScalingGroupMixedInstancesPolicyLaunchTemplateDetails](shapes-1.md#awsautoscalingautoscalinggroupmixedinstancespolicylaunchtemplatedetails) | no |  | The launch template to use and the instance types (overrides) to use to provision EC2 instances to fulfill On-Demand and Spot capacities. |

### AwsAutoScalingAutoScalingGroupMixedInstancesPolicyInstancesDistributionDetails

- Kind: structure
- Information about the instances distribution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OnDemandAllocationStrategy` | string | no | pattern `\S` | How to allocate instance types to fulfill On-Demand capacity. The valid value is `prioritized`. |
| `OnDemandBaseCapacity` | integer | no |  | The minimum amount of the Auto Scaling group's capacity that must be fulfilled by On-Demand Instances. |
| `OnDemandPercentageAboveBaseCapacity` | integer | no |  | The percentage of On-Demand Instances and Spot Instances for additional capacity beyond `OnDemandBaseCapacity`. |
| `SpotAllocationStrategy` | string | no | pattern `\S` | How to allocate instances across Spot Instance pools. Valid values are as follows:<br>- `lowest-price`<br>- `capacity-optimized`<br>- `capacity-optimized-prioritized` |
| `SpotInstancePools` | integer | no |  | The number of Spot Instance pools across which to allocate your Spot Instances. |
| `SpotMaxPrice` | string | no | pattern `\S` | The maximum price per unit hour that you are willing to pay for a Spot Instance. |

### AwsAutoScalingAutoScalingGroupMixedInstancesPolicyLaunchTemplateDetails

- Kind: structure
- Describes a launch template and overrides for a mixed instances policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LaunchTemplateSpecification` | [AwsAutoScalingAutoScalingGroupMixedInstancesPolicyLaunchTemplateLaunchTemplateSpecification](shapes-1.md#awsautoscalingautoscalinggroupmixedinstancespolicylaunchtemplatelaunchtemplatespecification) | no |  | The launch template to use for a mixed instances policy. |
| `Overrides` | list<[AwsAutoScalingAutoScalingGroupMixedInstancesPolicyLaunchTemplateOverridesListDetails](shapes-1.md#awsautoscalingautoscalinggroupmixedinstancespolicylaunchtemplateoverrideslistdetails)> | no |  | Property values to use to override the values in the launch template. |

### AwsAutoScalingAutoScalingGroupMixedInstancesPolicyLaunchTemplateLaunchTemplateSpecification

- Kind: structure
- Details about the launch template to use for a mixed instances policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LaunchTemplateId` | string | no | pattern `\S` | The identifier of the launch template. You must specify either `LaunchTemplateId` or `LaunchTemplateName`. |
| `LaunchTemplateName` | string | no | pattern `\S` | The name of the launch template. You must specify either `LaunchTemplateId` or `LaunchTemplateName`. |
| `Version` | string | no | pattern `\S` | Identifies the version of the launch template. You can specify a version identifier, or use the values `$Latest` or `$Default`. |

### AwsAutoScalingAutoScalingGroupMixedInstancesPolicyLaunchTemplateOverridesListDetails

- Kind: structure
- Property values to use to override the values in the launch template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceType` | string | no | pattern `\S` | The instance type. For example, `m3.xlarge`. |
| `WeightedCapacity` | string | no | pattern `\S` | The number of capacity units provided by the specified instance type in terms of virtual CPUs, memory, storage, throughput, or other relative performance characteristic. |

### AwsAutoScalingLaunchConfigurationBlockDeviceMappingsDetails

- Kind: structure
- A block device for the instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeviceName` | string | no | pattern `\S` | The device name that is exposed to the EC2 instance. For example, `/dev/sdh` or `xvdh`. |
| `Ebs` | [AwsAutoScalingLaunchConfigurationBlockDeviceMappingsEbsDetails](shapes-1.md#awsautoscalinglaunchconfigurationblockdevicemappingsebsdetails) | no |  | Parameters that are used to automatically set up Amazon EBS volumes when an instance is launched. |
| `NoDevice` | boolean | no |  | Whether to suppress the device that is included in the block device mapping of the Amazon Machine Image (AMI).<br>If `NoDevice` is `true`, then you cannot specify `Ebs`.> |
| `VirtualName` | string | no | pattern `\S` | The name of the virtual device (for example, `ephemeral0`).<br>You can provide either `VirtualName` or `Ebs`, but not both. |

### AwsAutoScalingLaunchConfigurationBlockDeviceMappingsEbsDetails

- Kind: structure
- Parameters that are used to automatically set up EBS volumes when an instance is launched.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeleteOnTermination` | boolean | no |  | Whether to delete the volume when the instance is terminated. |
| `Encrypted` | boolean | no |  | Whether to encrypt the volume. |
| `Iops` | integer | no |  | The number of input/output (I/O) operations per second (IOPS) to provision for the volume.<br>Only supported for `gp3` or `io1` volumes. Required for `io1` volumes. Not used with `standard`, `gp2`, `st1`, or `sc1` volumes. |
| `SnapshotId` | string | no | pattern `\S` | The snapshot ID of the volume to use.<br>You must specify either `VolumeSize` or `SnapshotId`. |
| `VolumeSize` | integer | no |  | The volume size, in GiBs. The following are the supported volumes sizes for each volume type:<br>- gp2 and gp3: 1-16,384<br>- io1: 4-16,384<br>- st1 and sc1: 125-16,384<br>- standard: 1-1,024<br>You must specify either `SnapshotId` or `VolumeSize`. If you specify both `SnapshotId` and `VolumeSize`, the volume size must be equal or greater than the size of the snapshot. |
| `VolumeType` | string | no | pattern `\S` | The volume type. Valid values are as follows:<br>- `gp2`<br>- `gp3`<br>- `io1`<br>- `sc1`<br>- `st1`<br>- `standard` |

### AwsAutoScalingLaunchConfigurationDetails

- Kind: structure
- Details about a launch configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssociatePublicIpAddress` | boolean | no |  | For Auto Scaling groups that run in a VPC, specifies whether to assign a public IP address to the group's instances. |
| `BlockDeviceMappings` | list<[AwsAutoScalingLaunchConfigurationBlockDeviceMappingsDetails](shapes-1.md#awsautoscalinglaunchconfigurationblockdevicemappingsdetails)> | no |  | Specifies the block devices for the instance. |
| `ClassicLinkVpcId` | string | no | pattern `\S` | The identifier of a ClassicLink-enabled VPC that EC2-Classic instances are linked to. |
| `ClassicLinkVpcSecurityGroups` | list<string> | no |  | The identifiers of one or more security groups for the VPC that is specified in `ClassicLinkVPCId`. |
| `CreatedTime` | string | no | pattern `\S` | The creation date and time for the launch configuration.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `EbsOptimized` | boolean | no |  | Whether the launch configuration is optimized for Amazon EBS I/O. |
| `IamInstanceProfile` | string | no | pattern `\S` | The name or the ARN of the instance profile associated with the IAM role for the instance. The instance profile contains the IAM role. |
| `ImageId` | string | no | pattern `\S` | The identifier of the Amazon Machine Image (AMI) that is used to launch EC2 instances. |
| `InstanceMonitoring` | [AwsAutoScalingLaunchConfigurationInstanceMonitoringDetails](shapes-1.md#awsautoscalinglaunchconfigurationinstancemonitoringdetails) | no |  | Indicates the type of monitoring for instances in the group. |
| `InstanceType` | string | no | pattern `\S` | The instance type for the instances. |
| `KernelId` | string | no | pattern `\S` | The identifier of the kernel associated with the AMI. |
| `KeyName` | string | no | pattern `\S` | The name of the key pair. |
| `LaunchConfigurationName` | string | no | pattern `\S` | The name of the launch configuration. |
| `PlacementTenancy` | string | no | pattern `\S` | The tenancy of the instance. An instance with `dedicated` tenancy runs on isolated, single-tenant hardware and can only be launched into a VPC. |
| `RamdiskId` | string | no | pattern `\S` | The identifier of the RAM disk associated with the AMI. |
| `SecurityGroups` | list<string> | no |  | The security groups to assign to the instances in the Auto Scaling group. |
| `SpotPrice` | string | no | pattern `\S` | The maximum hourly price to be paid for any Spot Instance that is launched to fulfill the request. |
| `UserData` | string | no | pattern `\S` | The user data to make available to the launched EC2 instances. Must be base64-encoded text. |
| `MetadataOptions` | [AwsAutoScalingLaunchConfigurationMetadataOptions](shapes-1.md#awsautoscalinglaunchconfigurationmetadataoptions) | no |  | The metadata options for the instances. |

### AwsAutoScalingLaunchConfigurationInstanceMonitoringDetails

- Kind: structure
- Information about the type of monitoring for instances in the group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | If set to `true`, then instances in the group launch with detailed monitoring.<br>If set to `false`, then instances in the group launch with basic monitoring. |

### AwsAutoScalingLaunchConfigurationMetadataOptions

- Kind: structure
- The metadata options for the instances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HttpEndpoint` | string | no | pattern `\S` | Enables or disables the HTTP metadata endpoint on your instances. By default, the metadata endpoint is enabled. |
| `HttpPutResponseHopLimit` | integer | no |  | The HTTP `PUT` response hop limit for instance metadata requests. The larger the number, the further instance metadata requests can travel. |
| `HttpTokens` | string | no | pattern `\S` | Indicates whether token usage is `required` or `optional` for metadata requests. By default, token usage is `optional`. |

### AwsBackupBackupPlanAdvancedBackupSettingsDetails

- Kind: structure
- Provides a list of backup options for each resource type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BackupOptions` | map<string, string> | no |  | Specifies the backup option for a selected resource. This option is only available for Windows Volume Shadow Copy Service (VSS) backup jobs. Valid values are as follows:<br>- Set to `WindowsVSS: enabled` to enable the WindowsVSS backup option and create a Windows VSS backup.<br>- Set to `WindowsVSS: disabled` to create a regular backup. The `WindowsVSS` option is not enabled by default. |
| `ResourceType` | string | no | pattern `\S` | The name of a resource type. The only supported resource type is Amazon EC2 instances with Windows VSS.<br>The only valid value is `EC2`. |

### AwsBackupBackupPlanBackupPlanDetails

- Kind: structure
- Provides details about an Backup backup plan and an array of `BackupRule` objects, each of which specifies a backup rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BackupPlanName` | string | no | pattern `\S` | The display name of a backup plan. |
| `AdvancedBackupSettings` | list<[AwsBackupBackupPlanAdvancedBackupSettingsDetails](shapes-1.md#awsbackupbackupplanadvancedbackupsettingsdetails)> | no |  | A list of backup options for each resource type. |
| `BackupPlanRule` | list<[AwsBackupBackupPlanRuleDetails](shapes-1.md#awsbackupbackupplanruledetails)> | no |  | An array of `BackupRule` objects, each of which specifies a scheduled task that is used to back up a selection of resources. |

### AwsBackupBackupPlanDetails

- Kind: structure
- Provides details about an Backup backup plan and an array of `BackupRule` objects, each of which specifies a backup rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BackupPlan` | [AwsBackupBackupPlanBackupPlanDetails](shapes-1.md#awsbackupbackupplanbackupplandetails) | no |  | Uniquely identifies the backup plan to be associated with the selection of resources. |
| `BackupPlanArn` | string | no | pattern `\S` | An Amazon Resource Name (ARN) that uniquely identifies the backup plan. |
| `BackupPlanId` | string | no | pattern `\S` | A unique ID for the backup plan. |
| `VersionId` | string | no | pattern `\S` | Unique, randomly generated, Unicode, UTF-8 encoded strings. Version IDs cannot be edited. |

### AwsBackupBackupPlanLifecycleDetails

- Kind: structure
- Provides lifecycle details for the backup plan. A lifecycle defines when a backup is transitioned to cold storage and when it expires.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeleteAfterDays` | long | no |  | Specifies the number of days after creation that a recovery point is deleted. Must be greater than 90 days plus `MoveToColdStorageAfterDays`. |
| `MoveToColdStorageAfterDays` | long | no |  | Specifies the number of days after creation that a recovery point is moved to cold storage. |

### AwsBackupBackupPlanRuleCopyActionsDetails

- Kind: structure
- An array of `CopyAction` objects, each of which contains details of the copy operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DestinationBackupVaultArn` | string | no | pattern `\S` | An Amazon Resource Name (ARN) that uniquely identifies the destination backup vault for the copied backup. |
| `Lifecycle` | [AwsBackupBackupPlanLifecycleDetails](shapes-1.md#awsbackupbackupplanlifecycledetails) | no |  | Defines when a protected resource is transitioned to cold storage and when it expires. Backup transitions and expires backups automatically according to the lifecycle that you define. If you don't specify a lifecycle, Backup applies the lifecycle policy of the source backup to the destination backup.<br>Backups transitioned to cold storage must be stored in cold storage for a minimum of 90 days. |

### AwsBackupBackupPlanRuleDetails

- Kind: structure
- Provides details about an array of `BackupRule` objects, each of which specifies a scheduled task that is used to back up a selection of resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetBackupVault` | string | no | pattern `\S` | The name of a logical container where backups are stored. Backup vaults are identified by names that are unique to the Amazon Web Services account used to create them and the Amazon Web Services Region where they are created. They consist of letters, numbers, and hyphens. |
| `StartWindowMinutes` | long | no |  | A value in minutes after a backup is scheduled before a job will be canceled if it doesn't start successfully. |
| `ScheduleExpression` | string | no | pattern `\S` | A cron expression in UTC specifying when Backup initiates a backup job. |
| `RuleName` | string | no | pattern `\S` | A display name for a backup rule. Must contain 1 to 50 alphanumeric or '-\_.' characters. |
| `RuleId` | string | no | pattern `\S` | Uniquely identifies a rule that is used to schedule the backup of a selection of resources. |
| `EnableContinuousBackup` | boolean | no |  | Specifies whether Backup creates continuous backups capable of point-in-time restore (PITR). |
| `CompletionWindowMinutes` | long | no |  | A value in minutes after a backup job is successfully started before it must be completed, or it is canceled by Backup. |
| `CopyActions` | list<[AwsBackupBackupPlanRuleCopyActionsDetails](shapes-1.md#awsbackupbackupplanrulecopyactionsdetails)> | no |  | An array of `CopyAction` objects, each of which contains details of the copy operation. |
| `Lifecycle` | [AwsBackupBackupPlanLifecycleDetails](shapes-1.md#awsbackupbackupplanlifecycledetails) | no |  | Defines when a protected resource is transitioned to cold storage and when it expires. Backup transitions and expires backups automatically according to the lifecycle that you define. If you don't specify a lifecycle, Backup applies the lifecycle policy of the source backup to the destination backup.<br>Backups transitioned to cold storage must be stored in cold storage for a minimum of 90 days. |

### AwsBackupBackupVaultDetails

- Kind: structure
- Provides details about an Backup backup vault. In Backup, a backup vault is a container that stores and organizes your backups.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BackupVaultArn` | string | no | pattern `\S` | An Amazon Resource Name (ARN) that uniquely identifies a backup vault. |
| `BackupVaultName` | string | no | pattern `\S` | The name of a logical container where backups are stored. Backup vaults are identified by names that are unique to the Amazon Web Services account used to create them and the Amazon Web Services Region where they are created. They consist of lowercase letters, numbers, and hyphens. |
| `EncryptionKeyArn` | string | no | pattern `\S` | The unique ARN associated with the server-side encryption key. You can specify a key to encrypt your backups from services that support full Backup management. If you don't specify a key, Backup creates an KMS key for you by default. |
| `Notifications` | [AwsBackupBackupVaultNotificationsDetails](shapes-1.md#awsbackupbackupvaultnotificationsdetails) | no |  | The Amazon SNS event notifications for the specified backup vault. |
| `AccessPolicy` | string | no | pattern `\S` | A resource-based policy that is used to manage access permissions on the target backup vault. |

### AwsBackupBackupVaultNotificationsDetails

- Kind: structure
- Provides details about the Amazon SNS event notifications for the specified backup vault.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BackupVaultEvents` | list<string> | no |  | An array of events that indicate the status of jobs to back up resources to the backup vault. The following events are supported:<br>- `BACKUP_JOB_STARTED \| BACKUP_JOB_COMPLETED`<br>- `COPY_JOB_STARTED \| COPY_JOB_SUCCESSFUL \| COPY_JOB_FAILED`<br>- `RESTORE_JOB_STARTED \| RESTORE_JOB_COMPLETED \| RECOVERY_POINT_MODIFIED`<br>- `S3_BACKUP_OBJECT_FAILED \| S3_RESTORE_OBJECT_FAILED` |
| `SnsTopicArn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) that uniquely identifies the Amazon SNS topic for a backup vault's events. |

### AwsBackupRecoveryPointCalculatedLifecycleDetails

- Kind: structure
- Specifies how long in days before a recovery point transitions to cold storage or is deleted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeleteAt` | string | no | pattern `\S` | Specifies the number of days after creation that a recovery point is deleted. Must be greater than 90 days plus `MoveToColdStorageAfterDays`. |
| `MoveToColdStorageAt` | string | no | pattern `\S` | Specifies the number of days after creation that a recovery point is moved to cold storage. |

### AwsBackupRecoveryPointCreatedByDetails

- Kind: structure
- Contains information about the backup plan and rule that Backup used to initiate the recovery point backup.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BackupPlanArn` | string | no | pattern `\S` | An Amazon Resource Name (ARN) that uniquely identifies a backup plan. |
| `BackupPlanId` | string | no | pattern `\S` | Uniquely identifies a backup plan. |
| `BackupPlanVersion` | string | no | pattern `\S` | Unique, randomly generated, Unicode, UTF-8 encoded strings that are at most 1,024 bytes long. Version IDs cannot be edited. |
| `BackupRuleId` | string | no | pattern `\S` | Uniquely identifies a rule used to schedule the backup of a selection of resources. |

### AwsBackupRecoveryPointDetails

- Kind: structure
- Contains detailed information about the recovery points stored in an Backup backup vault. A backup, or recovery point, represents the content of a resource at a specified time.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BackupSizeInBytes` | long | no |  | The size, in bytes, of a backup. |
| `BackupVaultArn` | string | no | pattern `\S` | An Amazon Resource Name (ARN) that uniquely identifies a backup vault. |
| `BackupVaultName` | string | no | pattern `\S` | The name of a logical container where backups are stored. Backup vaults are identified by names that are unique to the Amazon Web Services account used to create them and the Amazon Web Services Region where they are created. They consist of lowercase letters, numbers, and hyphens. |
| `CalculatedLifecycle` | [AwsBackupRecoveryPointCalculatedLifecycleDetails](shapes-1.md#awsbackuprecoverypointcalculatedlifecycledetails) | no |  | A `CalculatedLifecycle` object containing `DeleteAt` and `MoveToColdStorageAt` timestamps. |
| `CompletionDate` | string | no | pattern `\S` | The date and time that a job to create a recovery point is completed, in Unix format and UTC. The value of `CompletionDate` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `CreatedBy` | [AwsBackupRecoveryPointCreatedByDetails](shapes-1.md#awsbackuprecoverypointcreatedbydetails) | no |  | Contains identifying information about the creation of a recovery point, including the `BackupPlanArn`, `BackupPlanId`, `BackupPlanVersion`, and `BackupRuleId` of the backup plan that is used to create it. |
| `CreationDate` | string | no | pattern `\S` | The date and time a recovery point is created, in Unix format and UTC. The value of `CreationDate` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `EncryptionKeyArn` | string | no | pattern `\S` | The ARN for the server-side encryption key that is used to protect your backups. |
| `IamRoleArn` | string | no | pattern `\S` | Specifies the IAM role ARN used to create the target recovery point |
| `IsEncrypted` | boolean | no |  | A Boolean value that is returned as `TRUE` if the specified recovery point is encrypted, or `FALSE` if the recovery point is not encrypted. |
| `LastRestoreTime` | string | no | pattern `\S` | The date and time that a recovery point was last restored, in Unix format and UTC. The value of `LastRestoreTime` is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM. |
| `Lifecycle` | [AwsBackupRecoveryPointLifecycleDetails](shapes-1.md#awsbackuprecoverypointlifecycledetails) | no |  | The lifecycle defines when a protected resource is transitioned to cold storage and when it expires. Backup transitions and expires backups automatically according to the lifecycle that you define |
| `RecoveryPointArn` | string | no | pattern `\S` | An ARN that uniquely identifies a recovery point. |
| `ResourceArn` | string | no | pattern `\S` | An ARN that uniquely identifies a resource. The format of the ARN depends on the resource type. |
| `ResourceType` | string | no | pattern `\S` | The type of Amazon Web Services resource saved as a recovery point, such as an Amazon EBS volume or an Amazon RDS database. |
| `SourceBackupVaultArn` | string | no | pattern `\S` | The ARN for the backup vault where the recovery point was originally copied from. If the recovery point is restored to the same account, this value will be null. |
| `Status` | string | no | pattern `\S` | A status code specifying the state of the recovery point. Valid values are as follows:<br>- `COMPLETED`<br>- `DELETING`<br>- `EXPIRED`<br>- `PARTIAL` |
| `StatusMessage` | string | no | pattern `\S` | A message explaining the reason of the recovery point deletion failure. |
| `StorageClass` | string | no | pattern `\S` | Specifies the storage class of the recovery point. Valid values are as follows:<br>- `COLD`<br>- `DELETED`<br>- `WARM` |

### AwsBackupRecoveryPointLifecycleDetails

- Kind: structure
- Contains an array of Transition objects specifying how long in days before a recovery point transitions to cold storage or is deleted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeleteAfterDays` | long | no |  | Specifies the number of days after creation that a recovery point is deleted. Must be greater than 90 days plus `MoveToColdStorageAfterDays`. |
| `MoveToColdStorageAfterDays` | long | no |  | Specifies the number of days after creation that a recovery point is moved to cold storage. |

### AwsCertificateManagerCertificateDetails

- Kind: structure
- Provides details about an Certificate Manager certificate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateAuthorityArn` | string | no | pattern `\S` | The ARN of the private certificate authority (CA) that will be used to issue the certificate. |
| `CreatedAt` | string | no | pattern `\S` | Indicates when the certificate was requested.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `DomainName` | string | no | pattern `\S` | The fully qualified domain name (FQDN), such as www.example.com, that is secured by the certificate. |
| `DomainValidationOptions` | list<[AwsCertificateManagerCertificateDomainValidationOption](shapes-1.md#awscertificatemanagercertificatedomainvalidationoption)> | no |  | Contains information about the initial validation of each domain name that occurs as a result of the `RequestCertificate` request.<br>Only provided if the certificate type is `AMAZON_ISSUED`. |
| `ExtendedKeyUsages` | list<[AwsCertificateManagerCertificateExtendedKeyUsage](shapes-1.md#awscertificatemanagercertificateextendedkeyusage)> | no |  | Contains a list of Extended Key Usage X.509 v3 extension objects. Each object specifies a purpose for which the certificate public key can be used and consists of a name and an object identifier (OID). |
| `FailureReason` | string | no | pattern `\S` | For a failed certificate request, the reason for the failure.<br>Valid values: `NO_AVAILABLE_CONTACTS` \| `ADDITIONAL_VERIFICATION_REQUIRED` \| `DOMAIN_NOT_ALLOWED` \| `INVALID_PUBLIC_DOMAIN` \| `DOMAIN_VALIDATION_DENIED` \| `CAA_ERROR` \| `PCA_LIMIT_EXCEEDED` \| `PCA_INVALID_ARN` \| `PCA_INVALID_STATE` \| `PCA_REQUEST_FAILED` \| `PCA_NAME_CONSTRAINTS_VALIDATION` \| `PCA_RESOURCE_NOT_FOUND` \| `PCA_INVALID_ARGS` \| `PCA_INVALID_DURATION` \| `PCA_ACCESS_DENIED` \| `SLR_NOT_FOUND` \| `OTHER` |
| `ImportedAt` | string | no | pattern `\S` | Indicates when the certificate was imported. Provided if the certificate type is `IMPORTED`.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `InUseBy` | list<string> | no |  | The list of ARNs for the Amazon Web Services resources that use the certificate. |
| `IssuedAt` | string | no | pattern `\S` | Indicates when the certificate was issued. Provided if the certificate type is `AMAZON_ISSUED`.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `Issuer` | string | no | pattern `\S` | The name of the certificate authority that issued and signed the certificate. |
| `KeyAlgorithm` | string | no | pattern `\S` | The algorithm that was used to generate the public-private key pair.<br>Valid values: `RSA_2048` \| `RSA_1024` \|`RSA_4096` \| `EC_prime256v1` \| `EC_secp384r1` \| `EC_secp521r1` |
| `KeyUsages` | list<[AwsCertificateManagerCertificateKeyUsage](shapes-1.md#awscertificatemanagercertificatekeyusage)> | no |  | A list of key usage X.509 v3 extension objects. |
| `NotAfter` | string | no | pattern `\S` | The time after which the certificate becomes invalid.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `NotBefore` | string | no | pattern `\S` | The time before which the certificate is not valid.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `Options` | [AwsCertificateManagerCertificateOptions](shapes-1.md#awscertificatemanagercertificateoptions) | no |  | Provides a value that specifies whether to add the certificate to a transparency log. |
| `RenewalEligibility` | string | no | pattern `\S` | Whether the certificate is eligible for renewal.<br>Valid values: `ELIGIBLE` \| `INELIGIBLE` |
| `RenewalSummary` | [AwsCertificateManagerCertificateRenewalSummary](shapes-1.md#awscertificatemanagercertificaterenewalsummary) | no |  | Information about the status of the Certificate Manager managed renewal for the certificate. Provided only when the certificate type is `AMAZON_ISSUED`. |
| `Serial` | string | no | pattern `\S` | The serial number of the certificate. |
| `SignatureAlgorithm` | string | no | pattern `\S` | The algorithm that was used to sign the certificate. |
| `Status` | string | no | pattern `\S` | The status of the certificate.<br>Valid values: `PENDING_VALIDATION` \| `ISSUED` \| `INACTIVE` \| `EXPIRED` \| `VALIDATION_TIMED_OUT` \| `REVOKED` \| `FAILED` |
| `Subject` | string | no | pattern `\S` | The name of the entity that is associated with the public key contained in the certificate. |
| `SubjectAlternativeNames` | list<string> | no |  | One or more domain names (subject alternative names) included in the certificate. This list contains the domain names that are bound to the public key that is contained in the certificate.<br>The subject alternative names include the canonical domain name (CN) of the certificate and additional domain names that can be used to connect to the website. |
| `Type` | string | no | pattern `\S` | The source of the certificate. For certificates that Certificate Manager provides, `Type` is `AMAZON_ISSUED`. For certificates that are imported with `ImportCertificate`, `Type` is `IMPORTED`.<br>Valid values: `IMPORTED` \| `AMAZON_ISSUED` \| `PRIVATE` |

### AwsCertificateManagerCertificateDomainValidationOption

- Kind: structure
- Contains information about one of the following:<br>- The initial validation of each domain name that occurs as a result of the `RequestCertificate` request<br>- The validation of each domain name in the certificate, as it pertains to Certificate Manager managed renewal

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | no | pattern `\S` | A fully qualified domain name (FQDN) in the certificate. |
| `ResourceRecord` | [AwsCertificateManagerCertificateResourceRecord](shapes-1.md#awscertificatemanagercertificateresourcerecord) | no |  | The CNAME record that is added to the DNS database for domain validation. |
| `ValidationDomain` | string | no | pattern `\S` | The domain name that Certificate Manager uses to send domain validation emails. |
| `ValidationEmails` | list<string> | no |  | A list of email addresses that Certificate Manager uses to send domain validation emails. |
| `ValidationMethod` | string | no | pattern `\S` | The method used to validate the domain name. |
| `ValidationStatus` | string | no | pattern `\S` | The validation status of the domain name. |

### AwsCertificateManagerCertificateExtendedKeyUsage

- Kind: structure
- Contains information about an extended key usage X.509 v3 extension object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | pattern `\S` | The name of an extension value. Indicates the purpose for which the certificate public key can be used. |
| `OId` | string | no | pattern `\S` | An object identifier (OID) for the extension value.<br>The format is numbers separated by periods. |

### AwsCertificateManagerCertificateKeyUsage

- Kind: structure
- Contains information about a key usage X.509 v3 extension object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | pattern `\S` | The key usage extension name. |

### AwsCertificateManagerCertificateOptions

- Kind: structure
- Contains other options for the certificate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateTransparencyLoggingPreference` | string | no | pattern `\S` | Whether to add the certificate to a transparency log.<br>Valid values: `DISABLED` \| `ENABLED` |

### AwsCertificateManagerCertificateRenewalSummary

- Kind: structure
- Contains information about the Certificate Manager managed renewal for an `AMAZON_ISSUED` certificate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainValidationOptions` | list<[AwsCertificateManagerCertificateDomainValidationOption](shapes-1.md#awscertificatemanagercertificatedomainvalidationoption)> | no |  | Information about the validation of each domain name in the certificate, as it pertains to Certificate Manager managed renewal. Provided only when the certificate type is `AMAZON_ISSUED`. |
| `RenewalStatus` | string | no | pattern `\S` | The status of the Certificate Manager managed renewal of the certificate.<br>Valid values: `PENDING_AUTO_RENEWAL` \| `PENDING_VALIDATION` \| `SUCCESS` \| `FAILED` |
| `RenewalStatusReason` | string | no | pattern `\S` | The reason that a renewal request was unsuccessful. This attribute is used only when `RenewalStatus` is `FAILED`.<br>Valid values: `NO_AVAILABLE_CONTACTS` \| `ADDITIONAL_VERIFICATION_REQUIRED` \| `DOMAIN_NOT_ALLOWED` \| `INVALID_PUBLIC_DOMAIN` \| `DOMAIN_VALIDATION_DENIED` \| `CAA_ERROR` \| `PCA_LIMIT_EXCEEDED` \| `PCA_INVALID_ARN` \| `PCA_INVALID_STATE` \| `PCA_REQUEST_FAILED` \| `PCA_NAME_CONSTRAINTS_VALIDATION` \| `PCA_RESOURCE_NOT_FOUND` \| `PCA_INVALID_ARGS` \| `PCA_INVALID_DURATION` \| `PCA_ACCESS_DENIED` \| `SLR_NOT_FOUND` \| `OTHER` |
| `UpdatedAt` | string | no | pattern `\S` | Indicates when the renewal summary was last updated.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |

### AwsCertificateManagerCertificateResourceRecord

- Kind: structure
- Provides details about the CNAME record that is added to the DNS database for domain validation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | pattern `\S` | The name of the resource. |
| `Type` | string | no | pattern `\S` | The type of resource. |
| `Value` | string | no | pattern `\S` | The value of the resource. |

### AwsCloudFormationStackDetails

- Kind: structure
- Nests a stack as a resource in a top-level template. Nested stacks are stacks created as resources for another stack.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Capabilities` | list<string> | no |  | The capabilities allowed in the stack. |
| `CreationTime` | string | no | pattern `\S` | The time at which the stack was created. |
| `Description` | string | no | pattern `\S` | A user-defined description associated with the stack. |
| `DisableRollback` | boolean | no |  | Boolean to enable or disable rollback on stack creation failures. |
| `DriftInformation` | [AwsCloudFormationStackDriftInformationDetails](shapes-1.md#awscloudformationstackdriftinformationdetails) | no |  | Information about whether a stack's actual configuration differs, or has drifted, from its expected configuration, as defined in the stack template and any values specified as template parameters. |
| `EnableTerminationProtection` | boolean | no |  | Whether termination protection is enabled for the stack. |
| `LastUpdatedTime` | string | no | pattern `\S` | The time the nested stack was last updated. This field will only be returned if the stack has been updated at least once. |
| `NotificationArns` | list<string> | no |  | The Amazon Resource Names (ARNs) of the Amazon SNS topic to which stack-related events are published. |
| `Outputs` | list<[AwsCloudFormationStackOutputsDetails](shapes-1.md#awscloudformationstackoutputsdetails)> | no |  | A list of output structures. |
| `RoleArn` | string | no | pattern `\S` | The ARN of an IAM role that's associated with the stack. |
| `StackId` | string | no | pattern `\S` | Unique identifier of the stack. |
| `StackName` | string | no | pattern `\S` | The name associated with the stack. |
| `StackStatus` | string | no | pattern `\S` | Current status of the stack. |
| `StackStatusReason` | string | no | pattern `\S` | Success or failure message associated with the stack status. |
| `TimeoutInMinutes` | integer | no |  | The length of time, in minutes, that CloudFormation waits for the nested stack to reach the `CREATE_COMPLETE` state. |

### AwsCloudFormationStackDriftInformationDetails

- Kind: structure
- Provides information about the stack's conformity to its expected template configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackDriftStatus` | string | no | pattern `\S` | Status of the stack's actual configuration compared to its expected template configuration. |

### AwsCloudFormationStackOutputsDetails

- Kind: structure
- Provides information about the CloudFormation stack output.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no | pattern `\S` | A user-defined description associated with the output. |
| `OutputKey` | string | no | pattern `\S` | The key associated with the output. |
| `OutputValue` | string | no | pattern `\S` | The value associated with the output. |

### AwsCloudFrontDistributionCacheBehavior

- Kind: structure
- Information about a cache behavior for the distribution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ViewerProtocolPolicy` | string | no | pattern `\S` | The protocol that viewers can use to access the files in an origin. You can specify the following options:<br>- `allow-all` - Viewers can use HTTP or HTTPS.<br>- `redirect-to-https` - CloudFront responds to HTTP requests with an HTTP status code of 301 (Moved Permanently) and the HTTPS URL. The viewer then uses the new URL to resubmit.<br>- `https-only` - CloudFront responds to HTTP request with an HTTP status code of 403 (Forbidden). |

### AwsCloudFrontDistributionCacheBehaviors

- Kind: structure
- Provides information about caching for the CloudFront distribution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Items` | list<[AwsCloudFrontDistributionCacheBehavior](shapes-1.md#awscloudfrontdistributioncachebehavior)> | no |  | The cache behaviors for the distribution. |

### AwsCloudFrontDistributionDefaultCacheBehavior

- Kind: structure
- Contains information about the default cache configuration for the CloudFront distribution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ViewerProtocolPolicy` | string | no | pattern `\S` | The protocol that viewers can use to access the files in an origin. You can specify the following options:<br>- `allow-all` - Viewers can use HTTP or HTTPS.<br>- `redirect-to-https` - CloudFront responds to HTTP requests with an HTTP status code of 301 (Moved Permanently) and the HTTPS URL. The viewer then uses the new URL to resubmit.<br>- `https-only` - CloudFront responds to HTTP request with an HTTP status code of 403 (Forbidden). |

### AwsCloudFrontDistributionDetails

- Kind: structure
- A CloudFront distribution configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CacheBehaviors` | [AwsCloudFrontDistributionCacheBehaviors](shapes-1.md#awscloudfrontdistributioncachebehaviors) | no |  | Provides information about the cache configuration for the distribution. |
| `DefaultCacheBehavior` | [AwsCloudFrontDistributionDefaultCacheBehavior](shapes-1.md#awscloudfrontdistributiondefaultcachebehavior) | no |  | The default cache behavior for the configuration. |
| `DefaultRootObject` | string | no | pattern `\S` | The object that CloudFront sends in response to requests from the origin (for example, index.html) when a viewer requests the root URL for the distribution (http://www.example.com) instead of an object in your distribution (http://www.example.com/product-description.html). |
| `DomainName` | string | no | pattern `\S` | The domain name corresponding to the distribution. |
| `ETag` | string | no | pattern `\S` | The entity tag is a hash of the object. |
| `LastModifiedTime` | string | no | pattern `\S` | Indicates when that the distribution was last modified.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `Logging` | [AwsCloudFrontDistributionLogging](shapes-1.md#awscloudfrontdistributionlogging) | no |  | A complex type that controls whether access logs are written for the distribution. |
| `Origins` | [AwsCloudFrontDistributionOrigins](shapes-1.md#awscloudfrontdistributionorigins) | no |  | A complex type that contains information about origins for this distribution. |
| `OriginGroups` | [AwsCloudFrontDistributionOriginGroups](shapes-1.md#awscloudfrontdistributionorigingroups) | no |  | Provides information about the origin groups in the distribution. |
| `ViewerCertificate` | [AwsCloudFrontDistributionViewerCertificate](shapes-1.md#awscloudfrontdistributionviewercertificate) | no |  | Provides information about the TLS/SSL configuration that the distribution uses to communicate with viewers. |
| `Status` | string | no | pattern `\S` | Indicates the current status of the distribution. |
| `WebAclId` | string | no | pattern `\S` | A unique identifier that specifies the WAF web ACL, if any, to associate with this distribution. |

### AwsCloudFrontDistributionLogging

- Kind: structure
- A complex type that controls whether access logs are written for the CloudFront distribution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Bucket` | string | no | pattern `\S` | The S3 bucket to store the access logs in. |
| `Enabled` | boolean | no |  | With this field, you can enable or disable the selected distribution. |
| `IncludeCookies` | boolean | no |  | Specifies whether you want CloudFront to include cookies in access logs. |
| `Prefix` | string | no | pattern `\S` | An optional string that you want CloudFront to use as a prefix to the access log filenames for this distribution. |

### AwsCloudFrontDistributionOriginCustomOriginConfig

- Kind: structure
- A custom origin. A custom origin is any origin that is not an Amazon S3 bucket, with one exception. An Amazon S3 bucket that is [configured with static website hosting](https://docs.aws.amazon.com/AmazonS3/latest/dev/WebsiteHosting.html) is a custom origin.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HttpPort` | integer | no |  | The HTTP port that CloudFront uses to connect to the origin. |
| `HttpsPort` | integer | no |  | The HTTPS port that CloudFront uses to connect to the origin. |
| `OriginKeepaliveTimeout` | integer | no |  | Specifies how long, in seconds, CloudFront persists its connection to the origin. |
| `OriginProtocolPolicy` | string | no | pattern `\S` | Specifies the protocol (HTTP or HTTPS) that CloudFront uses to connect to the origin. |
| `OriginReadTimeout` | integer | no |  | Specifies how long, in seconds, CloudFront waits for a response from the origin. |
| `OriginSslProtocols` | [AwsCloudFrontDistributionOriginSslProtocols](shapes-1.md#awscloudfrontdistributionoriginsslprotocols) | no |  | Specifies the minimum SSL/TLS protocol that CloudFront uses when connecting to your origin over HTTPS. |

### AwsCloudFrontDistributionOriginGroup

- Kind: structure
- Information about an origin group for the CloudFront distribution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FailoverCriteria` | [AwsCloudFrontDistributionOriginGroupFailover](shapes-1.md#awscloudfrontdistributionorigingroupfailover) | no |  | Provides the criteria for an origin group to fail over. |

### AwsCloudFrontDistributionOriginGroupFailover

- Kind: structure
- Provides information about when an origin group fails over.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StatusCodes` | [AwsCloudFrontDistributionOriginGroupFailoverStatusCodes](shapes-1.md#awscloudfrontdistributionorigingroupfailoverstatuscodes) | no |  | Information about the status codes that cause an origin group to fail over. |

### AwsCloudFrontDistributionOriginGroupFailoverStatusCodes

- Kind: structure
- The status codes that cause an origin group to fail over.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Items` | list<integer> | no |  | The list of status code values that can cause a failover to the next origin. |
| `Quantity` | integer | no |  | The number of status codes that can cause a failover. |

### AwsCloudFrontDistributionOriginGroups

- Kind: structure
- Provides information about origin groups that are associated with the CloudFront distribution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Items` | list<[AwsCloudFrontDistributionOriginGroup](shapes-1.md#awscloudfrontdistributionorigingroup)> | no |  | The list of origin groups. |

### AwsCloudFrontDistributionOriginItem

- Kind: structure
- A complex type that describes the Amazon S3 bucket, HTTP server (for example, a web server), or other server from which CloudFront gets your files.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | no | pattern `\S` | Amazon S3 origins: The DNS name of the S3 bucket from which you want CloudFront to get objects for this origin. |
| `Id` | string | no | pattern `\S` | A unique identifier for the origin or origin group. |
| `OriginPath` | string | no | pattern `\S` | An optional element that causes CloudFront to request your content from a directory in your Amazon S3 bucket or your custom origin. |
| `S3OriginConfig` | [AwsCloudFrontDistributionOriginS3OriginConfig](shapes-1.md#awscloudfrontdistributionorigins3originconfig) | no |  | An origin that is an S3 bucket that is not configured with static website hosting. |
| `CustomOriginConfig` | [AwsCloudFrontDistributionOriginCustomOriginConfig](shapes-1.md#awscloudfrontdistributionorigincustomoriginconfig) | no |  | An origin that is not an Amazon S3 bucket, with one exception. If the Amazon S3 bucket is configured with static website hosting, use this attribute. If the Amazon S3 bucket is not configured with static website hosting, use the `S3OriginConfig` type instead. |

### AwsCloudFrontDistributionOriginS3OriginConfig

- Kind: structure
- Information about an origin that is an Amazon S3 bucket that is not configured with static website hosting.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OriginAccessIdentity` | string | no | pattern `\S` | The CloudFront origin access identity to associate with the origin. |

### AwsCloudFrontDistributionOriginSslProtocols

- Kind: structure
- A complex type that contains information about the SSL/TLS protocols that CloudFront can use when establishing an HTTPS connection with your origin.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Items` | list<string> | no |  | A list that contains allowed SSL/TLS protocols for this distribution. |
| `Quantity` | integer | no |  | The number of SSL/TLS protocols that you want to allow CloudFront to use when establishing an HTTPS connection with this origin. |

### AwsCloudFrontDistributionOrigins

- Kind: structure
- A complex type that contains information about origins and origin groups for this CloudFront distribution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Items` | list<[AwsCloudFrontDistributionOriginItem](shapes-1.md#awscloudfrontdistributionoriginitem)> | no |  | A complex type that contains origins or origin groups for this distribution. |

### AwsCloudFrontDistributionViewerCertificate

- Kind: structure
- Provides information about the TLS/SSL configuration that the CloudFront distribution uses to communicate with viewers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcmCertificateArn` | string | no | pattern `\S` | The ARN of the ACM certificate. Used if the certificate is stored in ACM. If you provide an ACM certificate ARN, you must also provide `MinimumCertificateVersion` and `SslSupportMethod`. |
| `Certificate` | string | no | pattern `\S` | The identifier of the certificate. Note that in CloudFront, this attribute is deprecated. |
| `CertificateSource` | string | no | pattern `\S` | The source of the certificate identified by `Certificate`. Note that in CloudFront, this attribute is deprecated. |
| `CloudFrontDefaultCertificate` | boolean | no |  | Whether the distribution uses the CloudFront domain name. If set to `false`, then you provide either `AcmCertificateArn` or `IamCertificateId`. |
| `IamCertificateId` | string | no | pattern `\S` | The identifier of the IAM certificate. Used if the certificate is stored in IAM. If you provide `IamCertificateId`, then you also must provide `MinimumProtocolVersion` and `SslSupportMethod`. |
| `MinimumProtocolVersion` | string | no | pattern `\S` | The security policy that CloudFront uses for HTTPS connections with viewers. If `SslSupportMethod` is `sni-only`, then `MinimumProtocolVersion` must be `TLSv1` or higher. |
| `SslSupportMethod` | string | no | pattern `\S` | The viewers that the distribution accepts HTTPS connections from. |

### AwsCloudTrailTrailDetails

- Kind: structure
- Provides details about a CloudTrail trail.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CloudWatchLogsLogGroupArn` | string | no | pattern `\S` | The ARN of the log group that CloudTrail logs are delivered to. |
| `CloudWatchLogsRoleArn` | string | no | pattern `\S` | The ARN of the role that the CloudWatch Events endpoint assumes when it writes to the log group. |
| `HasCustomEventSelectors` | boolean | no |  | Indicates whether the trail has custom event selectors. |
| `HomeRegion` | string | no | pattern `\S` | The Region where the trail was created. |
| `IncludeGlobalServiceEvents` | boolean | no |  | Indicates whether the trail publishes events from global services such as IAM to the log files. |
| `IsMultiRegionTrail` | boolean | no |  | Indicates whether the trail applies only to the current Region or to all Regions. |
| `IsOrganizationTrail` | boolean | no |  | Whether the trail is created for all accounts in an organization in Organizations, or only for the current Amazon Web Services account. |
| `KmsKeyId` | string | no | pattern `\S` | The KMS key ID to use to encrypt the logs. |
| `LogFileValidationEnabled` | boolean | no |  | Indicates whether CloudTrail log file validation is enabled. |
| `Name` | string | no | pattern `\S` | The name of the trail. |
| `S3BucketName` | string | no | pattern `\S` | The name of the S3 bucket where the log files are published. |
| `S3KeyPrefix` | string | no | pattern `\S` | The S3 key prefix. The key prefix is added after the name of the S3 bucket where the log files are published. |
| `SnsTopicArn` | string | no | pattern `\S` | The ARN of the SNS topic that is used for notifications of log file delivery. |
| `SnsTopicName` | string | no | pattern `\S` | The name of the SNS topic that is used for notifications of log file delivery. |
| `TrailArn` | string | no | pattern `\S` | The ARN of the trail. |

### AwsCloudWatchAlarmDetails

- Kind: structure
- Specifies an alarm and associates it with the specified metric or metric math expression.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ActionsEnabled` | boolean | no |  | Indicates whether actions should be executed during any changes to the alarm state. |
| `AlarmActions` | list<string> | no |  | The list of actions, specified as Amazon Resource Names (ARNs) to execute when this alarm transitions into an `ALARM` state from any other state. |
| `AlarmArn` | string | no | pattern `\S` | The ARN of the alarm. |
| `AlarmConfigurationUpdatedTimestamp` | string | no | pattern `\S` | The time stamp of the last update to the alarm configuration. |
| `AlarmDescription` | string | no | pattern `\S` | The description of the alarm. |
| `AlarmName` | string | no | pattern `\S` | The name of the alarm. If you don't specify a name, CloudFront generates a unique physical ID and uses that ID for the alarm name. |
| `ComparisonOperator` | string | no | pattern `\S` | The arithmetic operation to use when comparing the specified statistic and threshold. The specified statistic value is used as the first operand. |
| `DatapointsToAlarm` | integer | no |  | The number of datapoints that must be breaching to trigger the alarm. |
| `Dimensions` | list<[AwsCloudWatchAlarmDimensionsDetails](shapes-1.md#awscloudwatchalarmdimensionsdetails)> | no |  | The dimensions for the metric associated with the alarm. |
| `EvaluateLowSampleCountPercentile` | string | no | pattern `\S` | Used only for alarms based on percentiles. If `ignore`, the alarm state does not change during periods with too few data points to be statistically significant. If `evaluate` or this parameter is not used, the alarm is always evaluated and possibly changes state no matter how many data points are available. |
| `EvaluationPeriods` | integer | no |  | The number of periods over which data is compared to the specified threshold. |
| `ExtendedStatistic` | string | no | pattern `\S` | The percentile statistic for the metric associated with the alarm. |
| `InsufficientDataActions` | list<string> | no |  | The actions to execute when this alarm transitions to the `INSUFFICIENT_DATA` state from any other state. Each action is specified as an ARN. |
| `MetricName` | string | no | pattern `\S` | The name of the metric associated with the alarm. This is required for an alarm based on a metric. For an alarm based on a math expression, you use `Metrics` instead and you can't specify `MetricName`. |
| `Namespace` | string | no | pattern `\S` | The namespace of the metric associated with the alarm. This is required for an alarm based on a metric. For an alarm based on a math expression, you can't specify `Namespace` and you use `Metrics` instead. |
| `OkActions` | list<string> | no |  | The actions to execute when this alarm transitions to the `OK` state from any other state. Each action is specified as an ARN. |
| `Period` | integer | no |  | The period, in seconds, over which the statistic is applied. This is required for an alarm based on a metric. |
| `Statistic` | string | no | pattern `\S` | The statistic for the metric associated with the alarm, other than percentile. For percentile statistics, use `ExtendedStatistic`.<br>For an alarm based on a metric, you must specify either `Statistic` or `ExtendedStatistic` but not both.<br>For an alarm based on a math expression, you can't specify `Statistic`. Instead, you use `Metrics`. |
| `Threshold` | double | no |  | The value to compare with the specified statistic. |
| `ThresholdMetricId` | string | no | pattern `\S` | n an alarm based on an anomaly detection model, this is the ID of the `ANOMALY_DETECTION_BAND` function used as the threshold for the alarm. |
| `TreatMissingData` | string | no | pattern `\S` | Sets how this alarm is to handle missing data points. |
| `Unit` | string | no | pattern `\S` | The unit of the metric associated with the alarm. |

### AwsCloudWatchAlarmDimensionsDetails

- Kind: structure
- Details about the dimensions for the metric associated with the alarm.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | pattern `\S` | The name of a dimension. |
| `Value` | string | no | pattern `\S` | The value of a dimension. |

### AwsCodeBuildProjectArtifactsDetails

- Kind: structure
- Information about the build artifacts for the CodeBuild project.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ArtifactIdentifier` | string | no | pattern `\S` | An identifier for the artifact definition. |
| `EncryptionDisabled` | boolean | no |  | Indicates whether to disable encryption on the artifact. Only valid when `Type` is `S3`. |
| `Location` | string | no | pattern `\S` | Only used when `Type` is `S3`. The name of the S3 bucket where the artifact is located. |
| `Name` | string | no | pattern `\S` | Only used when Type is S3. The name of the artifact. Used with `NamepaceType` and `Path` to determine the pattern for storing the artifact. |
| `NamespaceType` | string | no | pattern `\S` | Only used when `Type` is `S3`. The value to use for the namespace. Used with `Name` and `Path` to determine the pattern for storing the artifact. |
| `OverrideArtifactName` | boolean | no |  | Whether the name specified in the buildspec file overrides the artifact name. |
| `Packaging` | string | no | pattern `\S` | Only used when `Type` is `S3`. The type of output artifact to create. |
| `Path` | string | no | pattern `\S` | Only used when `Type` is `S3`. The path to the artifact. Used with `Name` and `NamespaceType` to determine the pattern for storing the artifact. |
| `Type` | string | no | pattern `\S` | The type of build artifact. |

### AwsCodeBuildProjectDetails

- Kind: structure
- Information about an CodeBuild project.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EncryptionKey` | string | no | pattern `\S` | The KMS key used to encrypt the build output artifacts.<br>You can specify either the ARN of the KMS key or, if available, the KMS key alias (using the format alias/alias-name). |
| `Artifacts` | list<[AwsCodeBuildProjectArtifactsDetails](shapes-1.md#awscodebuildprojectartifactsdetails)> | no |  | Information about the build artifacts for the CodeBuild project. |
| `Environment` | [AwsCodeBuildProjectEnvironment](shapes-1.md#awscodebuildprojectenvironment) | no |  | Information about the build environment for this build project. |
| `Name` | string | no | pattern `\S` | The name of the build project. |
| `Source` | [AwsCodeBuildProjectSource](shapes-1.md#awscodebuildprojectsource) | no |  | Information about the build input source code for this build project. |
| `ServiceRole` | string | no | pattern `\S` | The ARN of the IAM role that enables CodeBuild to interact with dependent Amazon Web Services services on behalf of the Amazon Web Services account. |
| `LogsConfig` | [AwsCodeBuildProjectLogsConfigDetails](shapes-1.md#awscodebuildprojectlogsconfigdetails) | no |  | Information about logs for the build project. |
| `VpcConfig` | [AwsCodeBuildProjectVpcConfig](shapes-1.md#awscodebuildprojectvpcconfig) | no |  | Information about the VPC configuration that CodeBuild accesses. |
| `SecondaryArtifacts` | list<[AwsCodeBuildProjectArtifactsDetails](shapes-1.md#awscodebuildprojectartifactsdetails)> | no |  | Information about the secondary artifacts for the CodeBuild project. |

### AwsCodeBuildProjectEnvironment

- Kind: structure
- Information about the build environment for this build project.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Certificate` | string | no | pattern `\S` | The certificate to use with this build project. |
| `EnvironmentVariables` | list<[AwsCodeBuildProjectEnvironmentEnvironmentVariablesDetails](shapes-1.md#awscodebuildprojectenvironmentenvironmentvariablesdetails)> | no |  | A set of environment variables to make available to builds for the build project. |
| `PrivilegedMode` | boolean | no |  | Whether to allow the Docker daemon to run inside a Docker container. Set to `true` if the build project is used to build Docker images. |
| `ImagePullCredentialsType` | string | no | pattern `\S` | The type of credentials CodeBuild uses to pull images in your build.<br>Valid values:<br>- `CODEBUILD` specifies that CodeBuild uses its own credentials. This requires that you modify your ECR repository policy to trust the CodeBuild service principal.<br>- `SERVICE_ROLE` specifies that CodeBuild uses your build project's service role.<br>When you use a cross-account or private registry image, you must use `SERVICE_ROLE` credentials. When you use an CodeBuild curated image, you must use `CODEBUILD` credentials. |
| `RegistryCredential` | [AwsCodeBuildProjectEnvironmentRegistryCredential](shapes-1.md#awscodebuildprojectenvironmentregistrycredential) | no |  | The credentials for access to a private registry. |
| `Type` | string | no | pattern `\S` | The type of build environment to use for related builds.<br>The environment type `ARM_CONTAINER` is available only in Regions US East (N. Virginia), US East (Ohio), US West (Oregon), Europe (Ireland), Asia Pacific (Mumbai), Asia Pacific (Tokyo), Asia Pacific (Sydney), and Europe (Frankfurt).<br>The environment type `LINUX_CONTAINER` with compute type build.general1.2xlarge is available only in Regions US East (N. Virginia), US East (N. Virginia), US West (Oregon), Canada (Central), Europe (Ireland), Europe (London), Europe (Frankfurt), Asia Pacific (Tokyo), Asia Pacific (Seoul), Asia Pacific (Singapore), Asia Pacific (Sydney), China (Beijing), and China (Ningxia).<br>The environment type `LINUX_GPU_CONTAINER` is available only in Regions US East (N. Virginia), US East (N. Virginia), US West (Oregon), Canada (Central), Europe (Ireland), Europe (London), Europe (Frankfurt), Asia Pacific (Tokyo), Asia Pacific (Seoul), Asia Pacific (Singapore), Asia Pacific (Sydney), China (Beijing), and China (Ningxia).<br>Valid values: `WINDOWS_CONTAINER` \| `LINUX_CONTAINER` \| `LINUX_GPU_CONTAINER` \| `ARM_CONTAINER` |

### AwsCodeBuildProjectEnvironmentEnvironmentVariablesDetails

- Kind: structure
- Information about an environment variable that is available to builds for the build project.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | pattern `\S` | The name of the environment variable. |
| `Type` | string | no | pattern `\S` | The type of environment variable. |
| `Value` | string | no | pattern `\S` | The value of the environment variable. |

### AwsCodeBuildProjectEnvironmentRegistryCredential

- Kind: structure
- The credentials for access to a private registry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Credential` | string | no | pattern `\S` | The ARN or name of credentials created using Secrets Manager.<br>Note:<br>The credential can use the name of the credentials only if they exist in your current Amazon Web Services Region. |
| `CredentialProvider` | string | no | pattern `\S` | The service that created the credentials to access a private Docker registry.<br>The valid value,`SECRETS_MANAGER`, is for Secrets Manager. |

### AwsCodeBuildProjectLogsConfigCloudWatchLogsDetails

- Kind: structure
- Information about CloudWatch Logs for the build project.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupName` | string | no | pattern `\S` | The group name of the logs in CloudWatch Logs. |
| `Status` | string | no | pattern `\S` | The current status of the logs in CloudWatch Logs for a build project. |
| `StreamName` | string | no | pattern `\S` | The prefix of the stream name of the CloudWatch Logs. |

### AwsCodeBuildProjectLogsConfigDetails

- Kind: structure
- Information about logs for the build project.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CloudWatchLogs` | [AwsCodeBuildProjectLogsConfigCloudWatchLogsDetails](shapes-1.md#awscodebuildprojectlogsconfigcloudwatchlogsdetails) | no |  | Information about CloudWatch Logs for the build project. |
| `S3Logs` | [AwsCodeBuildProjectLogsConfigS3LogsDetails](shapes-1.md#awscodebuildprojectlogsconfigs3logsdetails) | no |  | Information about logs built to an S3 bucket for a build project. |

### AwsCodeBuildProjectLogsConfigS3LogsDetails

- Kind: structure
- Information about logs built to an S3 bucket for a build project.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EncryptionDisabled` | boolean | no |  | Whether to disable encryption of the S3 build log output. |
| `Location` | string | no | pattern `\S` | The ARN of the S3 bucket and the path prefix for S3 logs. |
| `Status` | string | no | pattern `\S` | The current status of the S3 build logs. |

### AwsCodeBuildProjectSource

- Kind: structure
- Information about the build input source code for this build project.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no | pattern `\S` | The type of repository that contains the source code to be built. Valid values are:<br>- `BITBUCKET` - The source code is in a Bitbucket repository.<br>- `CODECOMMIT` - The source code is in an CodeCommit repository.<br>- `CODEPIPELINE` - The source code settings are specified in the source action of a pipeline in CodePipeline.<br>- `GITHUB` - The source code is in a GitHub repository.<br>- `GITHUB_ENTERPRISE` - The source code is in a GitHub Enterprise repository.<br>- `NO_SOURCE` - The project does not have input source code.<br>- `S3` - The source code is in an S3 input bucket. |
| `Location` | string | no | pattern `\S` | Information about the location of the source code to be built.<br>Valid values include:<br>- For source code settings that are specified in the source action of a pipeline in CodePipeline, location should not be specified. If it is specified, CodePipeline ignores it. This is because CodePipeline uses the settings in a pipeline's source action instead of this value.<br>- For source code in an CodeCommit repository, the HTTPS clone URL to the repository that contains the source code and the build spec file (for example, `https://git-codecommit.region-ID.amazonaws.com/v1/repos/repo-name` ).<br>- For source code in an S3 input bucket, one of the following.<br>- The path to the ZIP file that contains the source code (for example, `bucket-name/path/to/object-name.zip`).<br>- The path to the folder that contains the source code (for example, `bucket-name/path/to/source-code/folder/`).<br>- For source code in a GitHub repository, the HTTPS clone URL to the repository that contains the source and the build spec file.<br>- For source code in a Bitbucket repository, the HTTPS clone URL to the repository that contains the source and the build spec file. |
| `GitCloneDepth` | integer | no |  | Information about the Git clone depth for the build project. |
| `InsecureSsl` | boolean | no |  | Whether to ignore SSL warnings while connecting to the project source code. |

### AwsCodeBuildProjectVpcConfig

- Kind: structure
- Information about the VPC configuration that CodeBuild accesses.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcId` | string | no | pattern `\S` | The ID of the VPC. |
| `Subnets` | list<string> | no |  | A list of one or more subnet IDs in your VPC. |
| `SecurityGroupIds` | list<string> | no |  | A list of one or more security group IDs in your VPC. |

### AwsCorsConfiguration

- Kind: structure
- Contains the cross-origin resource sharing (CORS) configuration for the API. CORS is only supported for HTTP APIs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AllowOrigins` | list<string> | no |  | The allowed origins for CORS requests. |
| `AllowCredentials` | boolean | no |  | Indicates whether the CORS request includes credentials. |
| `ExposeHeaders` | list<string> | no |  | The exposed headers for CORS requests. |
| `MaxAge` | integer | no |  | The number of seconds for which the browser caches preflight request results. |
| `AllowMethods` | list<string> | no |  | The allowed methods for CORS requests. |
| `AllowHeaders` | list<string> | no |  | The allowed headers for CORS requests. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/securityhub/service/2018-10-26/securityhub-2018-10-26.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).
- Mentions deprecation: members of the data type `AwsCloudFrontDistributionViewerCertificate`: the model description of `Certificate` says "The identifier of the certificate. Note that in CloudFront, this attribute is deprecated."; the model description of `CertificateSource` says "The source of the certificate identified by Certificate. Note that in CloudFront, this attribute is deprecated." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).

## Related

- [README](README.md)
