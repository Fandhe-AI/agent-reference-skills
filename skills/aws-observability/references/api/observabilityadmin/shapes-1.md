---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/observabilityadmin/service/2018-05-10/observabilityadmin-2018-05-10.json
---

# CloudWatch Observability Admin Service data types (observabilityadmin) (part 1/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `observabilityadmin`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/observabilityadmin/service/2018-05-10/observabilityadmin-2018-05-10.json#L186-L192 (shape `AllSubscriptions`, lines 186-192 of the model file, verbatim):

```json
    "com.amazonaws.observabilityadmin#AllSubscriptions": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "<p>Selects every Azure subscription that Azure role-based access control (Azure RBAC) allows the connector to read. Subscriptions that the connector can read later are included automatically.</p>"
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 400)
- Indicates you don't have permissions to perform the requested operation. The user or role that is making the request must have at least one IAM permissions policy attached that grants the required permissions. For more information, see [Access management for Amazon Web Services resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/access.html) in the IAM user guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `amznErrorType` | string | no |  | The name of the exception. |

### Action

- Kind: enum
- Enumeration of WAF actions that can be matched in filter conditions.

| Value | Description |
|---|---|
| `ALLOW` |  |
| `BLOCK` |  |
| `COUNT` |  |
| `CAPTCHA` |  |
| `CHALLENGE` |  |
| `EXCLUDED_AS_COUNT` |  |

### ActionCondition

- Kind: structure
- Condition that matches based on the specific WAF action taken on the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Action` | [Action](shapes-1.md#action) | no |  | The WAF action to match against (ALLOW, BLOCK, COUNT, CAPTCHA, CHALLENGE, EXCLUDED_AS_COUNT). |

### AdvancedEventSelector

- Kind: structure
- Advanced event selectors let you create fine-grained selectors for management, data, and network activity events.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | An optional, descriptive name for an advanced event selector, such as "Log data events for only two S3 buckets". |
| `FieldSelectors` | list<[AdvancedFieldSelector](shapes-1.md#advancedfieldselector)> | yes |  | Contains all selector statements in an advanced event selector. |

### AdvancedFieldSelector

- Kind: structure
- Defines criteria for selecting resources based on field values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Field` | string | yes |  | The name of the field to use for selection. |
| `Equals` | list<string> | no |  | Matches if the field value equals the specified value. |
| `StartsWith` | list<string> | no |  | Matches if the field value starts with the specified value. |
| `EndsWith` | list<string> | no |  | Matches if the field value ends with the specified value. |
| `NotEquals` | list<string> | no |  | Matches if the field value does not equal the specified value. |
| `NotStartsWith` | list<string> | no |  | Matches if the field value does not start with the specified value. |
| `NotEndsWith` | list<string> | no |  | Matches if the field value does not end with the specified value. |

### AllSubscriptions

- Kind: structure
- Selects every Azure subscription that Azure role-based access control (Azure RBAC) allows the connector to read. Subscriptions that the connector can read later are included automatically.

(no members)

### AzureAwsManagedFlowLogs

- Kind: structure
- Configuration for Flow Log Storage Accounts that the setup creates, one in each Region that ingests Flow Logs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RetentionDays` | integer | yes | range 1..365 | The number of days that the created Storage Accounts keep Flow Logs. |

### AzureConnectorConfiguration

- Kind: structure
- The configuration of a connector to Microsoft Azure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TenantIdentifier` | string | yes | length 36..36; pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The ID of the Microsoft Entra ID tenant. |
| `ClientIdentifier` | string | yes | length 36..36; pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The application (client) ID of the Azure app registration. The app registration must have a federated identity credential that trusts the Amazon Web Services OpenID Connect (OIDC) issuer for your account. |

### AzureConnectorQuery

- Kind: union
- The type of Azure resource to list. Specify one type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ManagementGroups` | [AzureManagementGroupsQuery](shapes-1.md#azuremanagementgroupsquery) | no |  | Lists Azure management groups. |
| `Subscriptions` | [AzureSubscriptionsQuery](shapes-1.md#azuresubscriptionsquery) | no |  | Lists Azure subscriptions. |
| `ResourceTypes` | [AzureResourceTypesQuery](shapes-1.md#azureresourcetypesquery) | no |  | Lists the Azure resource types that have resources in scope. |
| `Regions` | [AzureRegionsQuery](shapes-1.md#azureregionsquery) | no |  | Lists the Azure Regions that have resources in scope. |
| `ResourceIds` | [AzureResourceIdsQuery](shapes-1.md#azureresourceidsquery) | no |  | Lists Azure resources. |
| `EventHubs` | [AzureEventHubsQuery](shapes-1.md#azureeventhubsquery) | no |  | Lists Azure Event Hubs. |

### AzureConnectorQueryResults

- Kind: union
- The results of an Azure discovery query. The populated member matches the member of the query.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ManagementGroups` | list<[AzureManagementGroupSummary](shapes-1.md#azuremanagementgroupsummary)> | no |  | The Azure management groups. |
| `Subscriptions` | list<[AzureSubscriptionSummary](shapes-1.md#azuresubscriptionsummary)> | no |  | The Azure subscriptions. |
| `ResourceTypes` | list<string> | no |  | The Azure resource types. |
| `Regions` | list<string> | no |  | The Azure Regions. |
| `ResourceIds` | list<[AzureResourceIdentifierSummary](shapes-1.md#azureresourceidentifiersummary)> | no |  | The Azure resources. |
| `EventHubs` | list<[AzureEventHubSummary](shapes-1.md#azureeventhubsummary)> | no |  | The Azure Event Hubs. |

### AzureCustomerManagedFlowLogs

- Kind: structure
- Configuration for existing Azure Storage Accounts that already receive your Flow Logs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StorageAccounts` | list<[AzureFlowLogStorageAccountScope](shapes-1.md#azureflowlogstorageaccountscope)> | yes | length 1..100 | The Storage Accounts that store your Flow Logs, listed by Azure Region. Each Region can appear only once, and each Storage Account can appear only once across all Regions. |

### AzureEventHubConfiguration

- Kind: structure
- Configuration of the Azure Event Hubs that the setup creates to deliver resource logs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Tier` | [AzureEventHubTier](shapes-1.md#azureeventhubtier) | yes |  | The Event Hubs namespace tier. |
| `PartitionCount` | integer | yes | range 1..100 | The number of partitions in each Event Hub. The Standard tier allows 1–32 partitions and the Premium tier allows 1–100. On the Standard tier, you can't change this value after the setup creates the Event Hub. |

### AzureEventHubSummary

- Kind: structure
- Information about an Azure Event Hub.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceId` | string | yes | length 1..1024 | The Azure Resource Manager ID of the Event Hub. |
| `EventHubName` | string | yes |  | The name of the Event Hub. |
| `NamespaceName` | string | yes | length 6..50; pattern `^[A-Za-z][A-Za-z0-9-]{4,48}[A-Za-z0-9]$` | The name of the Event Hubs namespace that contains the Event Hub. |
| `FullyQualifiedNamespace` | string | yes |  | The fully qualified host name of the Event Hubs namespace, for example `<namespace>.servicebus.windows.net`. The suffix differs in sovereign clouds. |
| `Region` | string | no | length 1..64; pattern `^[a-z0-9]+$` | The Azure Region of the Event Hub, for example `eastus`. |
| `SubscriptionId` | string | no | length 36..36; pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The Azure subscription that contains the Event Hub. |

### AzureEventHubTier

- Kind: enum

| Value | Description |
|---|---|
| `Standard` |  |
| `Premium` |  |

### AzureEventHubsQuery

- Kind: structure
- A query that lists Azure Event Hubs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Scope` | [AzureQueryScope](shapes-1.md#azurequeryscope) | no |  | Limits the query to a management group or to specific subscriptions. |
| `NamespaceName` | string | no | length 6..50; pattern `^[A-Za-z][A-Za-z0-9-]{4,48}[A-Za-z0-9]$` | Limits the results to Event Hubs in this namespace. |
| `Region` | string | no | length 1..64; pattern `^[a-z0-9]+$` | Limits the results to one Azure Region, for example `eastus`. |

### AzureFlowLogStorageAccountScope

- Kind: structure
- The Azure Storage Accounts in one Azure Region that store Flow Logs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Region` | string | yes | length 1..64; pattern `^[a-z0-9]+$` | The Azure Region of the Storage Accounts, for example `eastus`. |
| `StorageAccountIds` | list<string> | yes | length 1..100 | The Azure Resource Manager IDs of the Storage Accounts. |

### AzureFlowLogsInfrastructure

- Kind: union
- The location of your Flow Logs: your existing Storage Accounts, or Storage Accounts that the setup creates. Specify one.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CustomerManaged` | [AzureCustomerManagedFlowLogs](shapes-1.md#azurecustomermanagedflowlogs) | no |  | Use your existing Storage Accounts that already store Flow Logs. |
| `AwsManaged` | [AzureAwsManagedFlowLogs](shapes-1.md#azureawsmanagedflowlogs) | no |  | Create one Storage Account in each Azure Region that ingests Flow Logs, in the subscription specified by `SubscriptionId`. |

### AzureInfrastructure

- Kind: structure
- The choices for the Azure infrastructure that the setup creates.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubscriptionId` | string | no | length 36..36; pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The Azure subscription in which the setup creates the Event Hubs namespaces and, for `AwsManaged` Flow Logs, the Storage Accounts. You must specify this value if an `AzureScopeItem` collects `ResourceLogs`, or if you specify `EventHubs` or `AwsManaged` Flow Logs. |
| `EventHubs` | list<[AzureEventHubConfiguration](shapes-1.md#azureeventhubconfiguration)> | no | length 1..1 | The Event Hubs configuration. Specify exactly one entry, which applies to the Event Hubs in every Azure Region. This value applies only if an `AzureScopeItem` collects `ResourceLogs`. If you omit it, the setup uses default settings. |
| `FlowLogs` | [AzureFlowLogsInfrastructure](shapes-1.md#azureflowlogsinfrastructure) | no |  | The location of your Flow Logs. You must specify this value if an `AzureScopeItem` collects `FlowLogs`, and you can specify it only in that case. |

### AzureManagementGroupSummary

- Kind: structure
- Information about an Azure management group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..90; pattern `^[-\w._()]+$` | The ID of the management group. |
| `Name` | string | no |  | The name of the management group. |
| `DisplayName` | string | no |  | The display name of the management group. |

### AzureManagementGroupsQuery

- Kind: structure
- A query that lists Azure management groups.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParentManagementGroupId` | string | no | length 1..90; pattern `^[-\w._()]+$` | Lists the management groups under this management group. If you omit this value, the query starts at the tenant root group. |

### AzureQueryScope

- Kind: structure
- Limits a query to a management group or to specific subscriptions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ManagementGroupId` | string | no | length 1..90; pattern `^[-\w._()]+$` | Limits the query to resources under this management group. |
| `SubscriptionIds` | list<string> | no | length 1..1000 | Limits the query to these subscriptions. You can specify 1–1000 subscriptions. |

### AzureRegionsQuery

- Kind: structure
- A query that lists the Azure Regions that have resources in scope.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Scope` | [AzureQueryScope](shapes-1.md#azurequeryscope) | no |  | Limits the query to a management group or to specific subscriptions. |

### AzureResourceIdScope

- Kind: structure
- Azure resources in one Azure Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Region` | string | yes | length 1..64; pattern `^[a-z0-9]+$` | The Azure Region of the resources, for example `eastus`. Required because an Azure resource ID doesn't include the Region. |
| `ResourceIds` | list<string> | yes | length 1..1000 | The Azure Resource Manager IDs of the resources. |

### AzureResourceIdentifierSummary

- Kind: structure
- Information about an Azure resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceId` | string | yes | length 1..1024 | The Azure Resource Manager ID of the resource. |
| `ResourceType` | string | no | length 1..256; pattern `^[A-Za-z0-9]+\.[A-Za-z0-9]+/[A-Za-z0-9/]+$` | The Azure resource type, for example `Microsoft.Compute/virtualMachines`. |
| `Region` | string | no | length 1..64; pattern `^[a-z0-9]+$` | The Azure Region of the resource, for example `eastus`. |
| `SubscriptionId` | string | no | length 36..36; pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The Azure subscription that contains the resource. |
| `Tags` | map<string, string> | no | length 0..50 | The tags on the resource. Absent if the resource has no tags. |

### AzureResourceIdsQuery

- Kind: structure
- A query that lists Azure resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Scope` | [AzureQueryScope](shapes-1.md#azurequeryscope) | no |  | Limits the query to a management group or to specific subscriptions. |
| `ResourceType` | string | no | length 1..256; pattern `^[A-Za-z0-9]+\.[A-Za-z0-9]+/[A-Za-z0-9/]+$` | Limits the results to one Azure resource type, for example `Microsoft.Compute/virtualMachines`. |
| `Region` | string | no | length 1..64; pattern `^[a-z0-9]+$` | Limits the results to one Azure Region, for example `eastus`. |
| `TagFilters` | list<[TagFilter](shapes-1.md#tagfilter)> | no | length 1..50 | Limits the results to resources that have these tags. A resource must match the filters for all tag keys, and any of the values for each key. The service matches tag keys and values case-insensitively, as Azure does. |

### AzureResourceTypesQuery

- Kind: structure
- A query that lists the Azure resource types that have resources in scope.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Scope` | [AzureQueryScope](shapes-1.md#azurequeryscope) | no |  | Limits the query to a management group or to specific subscriptions. |

### AzureScope

- Kind: structure
- The Azure resources to collect telemetry from. These are the resources found by `Subscriptions`, `Regions`, and `ResourceTypes`, optionally narrowed by `TagFilters`, plus any resources listed in `Resources`. You can specify:<br>- `Subscriptions`, `Regions`, and `ResourceTypes` together<br>- `Resources`<br>- Both

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Subscriptions` | [AzureSubscriptionScope](shapes-1.md#azuresubscriptionscope) | no |  | The subscriptions to find resources in: all subscriptions that the connector can read, or a list of subscriptions. Required when you use `Regions` and `ResourceTypes`. |
| `Regions` | list<string> | no | length 1..100 | The Azure Regions to find resources in. Required when you use `Subscriptions` and `ResourceTypes`. |
| `ResourceTypes` | list<string> | no | length 1..100 | The Azure resource types to find. Required when you use `Subscriptions` and `Regions`. |
| `TagFilters` | list<[TagFilter](shapes-1.md#tagfilter)> | no | length 1..50 | Limits the resources found by `Subscriptions`, `Regions`, and `ResourceTypes` to those that have these tags. You can specify up to 50 filters. |
| `Resources` | list<[AzureResourceIdScope](shapes-1.md#azureresourceidscope)> | no | length 1..100 | Specific Azure resources, listed by Azure Region. |

### AzureScopeItem

- Kind: structure
- The telemetry types to collect from a set of Azure resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TelemetryTypes` | list<[AzureTelemetryType](shapes-1.md#azuretelemetrytype)> | yes | length 1..3 | The telemetry types to collect. |
| `Scope` | [AzureScope](shapes-1.md#azurescope) | yes |  | The Azure resources to collect telemetry from. |

### AzureSubscriptionScope

- Kind: union
- The subscriptions to find resources in: all subscriptions that the connector can read, or a list of subscriptions. Specify one.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `All` | [AllSubscriptions](shapes-1.md#allsubscriptions) | no |  | All subscriptions that Azure role-based access control (Azure RBAC) allows the connector to read. Subscriptions that the connector can read later are included automatically. |
| `Ids` | list<string> | no | length 1..1000 | A list of 1–1000 subscription IDs. |

### AzureSubscriptionSummary

- Kind: structure
- Information about an Azure subscription.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubscriptionId` | string | yes | length 36..36; pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The ID of the subscription. |
| `DisplayName` | string | no |  | The display name of the subscription. |
| `State` | string | no |  | The state of the subscription in Azure, for example `Enabled`. |
| `ManagementGroupId` | string | no | length 1..90; pattern `^[-\w._()]+$` | The ID of the management group that contains the subscription. |

### AzureSubscriptionsQuery

- Kind: structure
- A query that lists Azure subscriptions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ManagementGroupId` | string | no | length 1..90; pattern `^[-\w._()]+$` | Limits the results to subscriptions under this management group. |

### AzureTelemetrySourceConfigurationInput

- Kind: structure
- The Microsoft Azure source configuration for a third-party telemetry enrichment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AwsConfigConnectorArn` | string | yes | length 20..2048; pattern `^arn:aws(-[a-z]+)*:config:[a-z0-9\-]+:[0-9]{12}:connector/[^\r\n]+$` | The Amazon Resource Name (ARN) of the Amazon Web Services Config connector for the Microsoft Azure tenant to collect resource metadata from. |

### AzureTelemetrySourceConfigurationOutput

- Kind: structure
- The Microsoft Azure source configuration of a third-party telemetry enrichment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AwsConfigConnectorArn` | string | no | length 20..2048; pattern `^arn:aws(-[a-z]+)*:config:[a-z0-9\-]+:[0-9]{12}:connector/[^\r\n]+$` | The Amazon Resource Name (ARN) of the Amazon Web Services Config connector that the enrichment uses. |
| `ServiceLinkedRecorderArn` | string | no | length 20..2048; pattern `^arn:aws(-[a-z]+)*:config:[a-z0-9\-]+:[0-9]{12}:configuration-recorder/[^\r\n]+$` | The Amazon Resource Name (ARN) of the service-linked configuration recorder that CloudWatch created in your account for the enrichment. |

### AzureTelemetryType

- Kind: enum

| Value | Description |
|---|---|
| `ResourceLogs` |  |
| `Metrics` |  |
| `FlowLogs` |  |

### CentralizationFailureReason

- Kind: enum

| Value | Description |
|---|---|
| `TRUSTED_ACCESS_NOT_ENABLED` |  |
| `DESTINATION_ACCOUNT_NOT_IN_ORGANIZATION` |  |
| `INTERNAL_SERVER_ERROR` |  |

### CentralizationRule

- Kind: structure
- Defines how telemetry data should be centralized across an Amazon Web Services Organization, including source and destination configurations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Source` | [CentralizationRuleSource](shapes-1.md#centralizationrulesource) | yes |  | Configuration determining the source of the telemetry data to be centralized. |
| `Destination` | [CentralizationRuleDestination](shapes-1.md#centralizationruledestination) | yes |  | Configuration determining where the telemetry data should be centralized, backed up, as well as encryption configuration for the primary and backup destinations. |

### CentralizationRuleDestination

- Kind: structure
- Configuration specifying the primary destination for centralized telemetry data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Region` | string | yes | length 1.. | The primary destination region to which telemetry data should be centralized. |
| `Account` | string | no | length 12..12; pattern `^[0-9]{12}$` | The destination account (within the organization) to which the telemetry data should be centralized. |
| `DestinationLogsConfiguration` | [DestinationLogsConfiguration](shapes-1.md#destinationlogsconfiguration) | no |  | Log specific configuration for centralization destination log groups. |
| `DestinationMetricsConfiguration` | [DestinationMetricsConfiguration](shapes-1.md#destinationmetricsconfiguration) | no |  | Metric specific configuration for centralization destination metrics. |
| `DestinationProfilesConfiguration` | [DestinationProfilesConfiguration](shapes-1.md#destinationprofilesconfiguration) | no |  | Profile-specific configuration for centralization destination profiles. |

### CentralizationRuleSource

- Kind: structure
- Configuration specifying the source of telemetry data to be centralized.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Regions` | list<string> | yes | length 1.. | The list of source regions from which telemetry data should be centralized. |
| `Scope` | string | no | length 1..2000 | The organizational scope from which telemetry data should be centralized, specified using organization id, accounts or organizational unit ids. |
| `SourceLogsConfiguration` | [SourceLogsConfiguration](shapes-1.md#sourcelogsconfiguration) | no |  | Log specific configuration for centralization source log groups. |
| `SourceMetricsConfiguration` | [SourceMetricsConfiguration](shapes-1.md#sourcemetricsconfiguration) | no |  | Metric specific configuration for centralization source metrics. |
| `SourceProfilesConfiguration` | [SourceProfilesConfiguration](shapes-1.md#sourceprofilesconfiguration) | no |  | Profile-specific configuration for centralization source profiles. |
| `SourceContextGraphConfiguration` | [SourceContextGraphConfiguration](shapes-1.md#sourcecontextgraphconfiguration) | no |  | Configuration that enables centralization of the context graph for the selected sources. Including this configuration in a rule's source opts the rule into centralizing the context graph for the selected sources. |

### CentralizationRuleSummary

- Kind: structure
- A summary of a centralization rule's key properties and status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleName` | string | no | length 1..100; pattern `^[0-9A-Za-z-_.#/]+$` | The name of the organization centralization rule. |
| `RuleArn` | string | no | length 1..1011; pattern `^arn:aws([a-z0-9\-]+)?:([a-zA-Z0-9\-]+):([a-z0-9\-]+)?:([0-9]{12})?:(.+)$` | The Amazon Resource Name (ARN) of the organization centralization rule. |
| `CreatorAccountId` | string | no |  | The Amazon Web Services Account that created the organization centralization rule. |
| `CreatedTimeStamp` | long | no |  | The timestamp when the organization centralization rule was created. |
| `CreatedRegion` | string | no | length 1.. | The Amazon Web Services region where the organization centralization rule was created. |
| `LastUpdateTimeStamp` | long | no |  | The timestamp when the organization centralization rule was last updated. |
| `RuleHealth` | [RuleHealth](shapes-1.md#rulehealth) | no |  | The health status of the organization centralization rule. |
| `FailureReason` | [CentralizationFailureReason](shapes-1.md#centralizationfailurereason) | no |  | The reason why an organization centralization rule is marked UNHEALTHY. |
| `TagPropagationStatus` | [TagPropagationStatus](shapes-1.md#tagpropagationstatus) | no |  | The health status of tag propagation for this rule. This status is independent of the overall `RuleHealth` for log delivery. Returns `Healthy` when the most recent tag-propagation attempt succeeded, or `Unhealthy` when the most recent attempt failed. |
| `TagPropagationFailureReason` | [TagPropagationFailureReason](shapes-1.md#tagpropagationfailurereason) | no |  | The reason tag propagation is unhealthy for this rule. Only present when `TagPropagationStatus` is `Unhealthy`. |
| `ContextGraphStatus` | [ContextGraphStatus](shapes-1.md#contextgraphstatus) | no |  | The status of context graph centralization for this rule. Returns `Provisioning` while the context graph is being set up, `Healthy` once it is active, or `Unhealthy` if provisioning failed. This status is independent of the overall `RuleHealth` for log delivery. |
| `DestinationAccountId` | string | no |  | The primary destination account of the organization centralization rule. |
| `DestinationRegion` | string | no | length 1.. | The primary destination region of the organization centralization rule. |

### CentralizeWithDataProtection

- Kind: enum
- Specifies the data protection setting that a rule applies to the log events that it centralizes. If you don't specify a value, the rule centralizes the original log events. The following values are supported:<br>- `ENABLED` – The rule centralizes masked log events.<br>- `DISABLED` – The rule centralizes the original log events.

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### CloudtrailParameters

- Kind: structure
- Parameters specific to Amazon Web Services CloudTrail telemetry configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AdvancedEventSelectors` | list<[AdvancedEventSelector](shapes-1.md#advancedeventselector)> | yes |  | The advanced event selectors to use for filtering Amazon Web Services CloudTrail events. |

### Condition

- Kind: structure
- A single condition that can match based on WAF rule action or label name.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ActionCondition` | [ActionCondition](shapes-1.md#actioncondition) | no |  | Matches log records based on the WAF rule action taken (ALLOW, BLOCK, COUNT, etc.). |
| `LabelNameCondition` | [LabelNameCondition](shapes-1.md#labelnamecondition) | no |  | Matches log records based on WAF rule labels applied to the request. |

### ConfigurationSummary

- Kind: structure
- Provides a summary of pipeline configuration components including sources, processors, and destinations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Sources` | list<[Source](shapes-1.md#source)> | no |  | The list of data sources configured in the pipeline. |
| `DataSources` | list<[DataSource](shapes-1.md#datasource)> | no |  | The list of data sources that provide telemetry data to the pipeline. |
| `Processors` | list<string> | no |  | The list of processors configured in the pipeline for data transformation. |
| `ProcessorCount` | integer | no |  | The total number of processors configured in the pipeline. |
| `Sinks` | list<string> | no |  | The list of destinations where processed data is sent. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The requested operation conflicts with the current state of the specified resource or with another request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `ResourceId` | string | no |  | The identifier of the resource which is in conflict with the requested operation. |
| `ResourceType` | string | no |  | The type of the resource which is in conflict with the requested operation. |

### Connector

- Kind: structure
- A connector to a third-party cloud provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length 1..1011; pattern `^arn:aws([a-z0-9\-]+)?:([a-zA-Z0-9\-]+):([a-z0-9\-]+)?:([0-9]{12})?:(.+)$` | The Amazon Resource Name (ARN) of the connector. |
| `Provider` | [ConnectorProvider](shapes-1.md#connectorprovider) | yes |  | The cloud provider that the connector connects to. |
| `ConnectorConfiguration` | [ConnectorConfiguration](shapes-1.md#connectorconfiguration) | yes |  | The configuration for connecting to the third-party cloud provider. |
| `RoleArn` | string | yes | length 20..1011; pattern `^arn:aws([a-z0-9\-]+)?:([a-zA-Z0-9\-]+):([a-z0-9\-]+)?:([0-9]{12})?:(.+)$` | The Amazon Resource Name (ARN) of the Amazon Web Services Identity and Access Management (IAM) role that CloudWatch assumes to obtain credentials for the third-party cloud provider. |
| `Name` | string | no | length 1..256; pattern `^[a-zA-Z][a-zA-Z0-9\-_.]*$` | The name of the connector. |
| `CreatedTimeStamp` | long | no |  | The time when the connector was created, in milliseconds since the Unix epoch. |

### ConnectorConfiguration

- Kind: union
- The configuration for connecting to a third-party cloud provider. Specify one provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Azure` | [AzureConnectorConfiguration](shapes-1.md#azureconnectorconfiguration) | no |  | The configuration of a connector to Microsoft Azure. |

### ConnectorProvider

- Kind: enum

| Value | Description |
|---|---|
| `AZURE` |  |

### ConnectorQuery

- Kind: union
- What to list in a cloud provider. Specify one provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Azure` | [AzureConnectorQuery](shapes-1.md#azureconnectorquery) | no |  | The type of Azure resource to list. |

### ConnectorQueryResults

- Kind: union
- The results of a query. The populated member matches the member of the query.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Azure` | [AzureConnectorQueryResults](shapes-1.md#azureconnectorqueryresults) | no |  | The results of an Azure discovery query. |

### ConnectorSummary

- Kind: structure
- Summary information about a connector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length 1..1011; pattern `^arn:aws([a-z0-9\-]+)?:([a-zA-Z0-9\-]+):([a-z0-9\-]+)?:([0-9]{12})?:(.+)$` | The Amazon Resource Name (ARN) of the connector. |
| `Provider` | [ConnectorProvider](shapes-1.md#connectorprovider) | yes |  | The cloud provider that the connector connects to. |
| `Name` | string | no | length 1..256; pattern `^[a-zA-Z][a-zA-Z0-9\-_.]*$` | The name of the connector. |
| `CreatedTimeStamp` | long | no |  | The time when the connector was created, in milliseconds since the Unix epoch. |

### ContextGraphStatus

- Kind: enum
- The status of context graph centralization for a centralization rule. This status is independent of the overall `RuleHealth` for log delivery. Returns `Provisioning` while the context graph is being set up, `Healthy` once it is active, or `Unhealthy` if provisioning failed.

| Value | Description |
|---|---|
| `Healthy` |  |
| `Unhealthy` |  |
| `Provisioning` |  |

### DataSource

- Kind: structure
- Information about a data source associated with the telemetry pipeline. For CloudWatch Logs sources, this includes both a name and type extracted from the log event metadata. For third-party sources (such as S3), this includes only a name, with the type field left empty.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the data source. For CloudWatch Logs sources, this corresponds to the `data_source_name` from the log event metadata. For third-party sources, this is either the configured `data_source_name` or defaults to the plugin name if not specified. |
| `Type` | string | no |  | The type of the data source. For CloudWatch Logs sources, this corresponds to the `data_source_type` from the log event metadata. For third-party sources, this field is empty. |

### DatasetIntegrationSummary

- Kind: structure
- Contains summary information about a dataset integration, including its ARN, associated IAM role, and creation and update timestamps, as returned by `ListDatasetIntegrations`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length 1..1011; pattern `^arn:aws([a-z0-9\-]+)?:([a-zA-Z0-9\-]+):([a-z0-9\-]+)?:([0-9]{12})?:(.+)$` | The Amazon Resource Name (ARN) of the dataset integration. |
| `RoleArn` | string | no | length 1..1011; pattern `^arn:aws([a-z0-9\-]+)?:([a-zA-Z0-9\-]+):([a-z0-9\-]+)?:([0-9]{12})?:(.+)$` | The Amazon Resource Name (ARN) of the IAM role associated with the dataset integration. |
| `CreatedAt` | timestamp | no |  | The timestamp when the dataset integration was created. |
| `UpdatedAt` | timestamp | no |  | The timestamp when the dataset integration was last updated. |

### DeletionProtection

- Kind: enum
- Specifies the deletion protection setting that a rule applies to the log groups that it creates. If you don't specify a value, the rule doesn't enable deletion protection. The following value is supported:<br>- `ENABLED` – The rule enables deletion protection on log groups that it creates.

| Value | Description |
|---|---|
| `ENABLED` |  |

### DestinationLogsConfiguration

- Kind: structure
- Configuration for centralization destination log groups, including encryption and backup settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LogsEncryptionConfiguration` | [LogsEncryptionConfiguration](shapes-1.md#logsencryptionconfiguration) | no |  | The encryption configuration for centralization destination log groups. |
| `BackupConfiguration` | [LogsBackupConfiguration](shapes-1.md#logsbackupconfiguration) | no |  | Configuration defining the backup region and an optional KMS key for the backup destination. |
| `LogGroupNameConfiguration` | [LogGroupNameConfiguration](shapes-1.md#loggroupnameconfiguration) | no |  | Configuration that specifies a naming pattern for destination log groups created during centralization. The pattern supports static text and dynamic variables that are replaced with source attributes when log groups are created. |
| `TagPropagationConfiguration` | [TagPropagationConfiguration](shapes-1.md#tagpropagationconfiguration) | no |  | Specifies the tag propagation configuration for this centralization rule. When present, `LogGroupNameConfiguration` must use a `LogGroupNamePattern` that contains `${source.logGroup}`, `${source.accountId}`, and `${source.region}`. |
| `LogGroupDeletionProtection` | [DeletionProtection](shapes-1.md#deletionprotection) | no |  | Specifies whether this centralization rule enables deletion protection on the destination log groups that it creates. If you don't specify this setting, the rule doesn't enable deletion protection on the log groups that it creates. If you specify a backup Region in `BackupConfiguration`, the setting also applies to the log groups that the rule creates in the backup Region.<br>When you set this to `ENABLED`, the rule enables deletion protection only on log groups that it creates after you enable the setting. It does not add deletion protection to log groups the rule created before you enabled the setting.<br>If you remove this setting from the rule or delete the rule, deletion protection stays enabled on log groups that already have it. To delete one of these log groups, first disable deletion protection on the log group in the destination account. |

### DestinationMetricsConfiguration

- Kind: structure
- Configuration for centralization destination metrics, including backup settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BackupConfiguration` | [MetricsBackupConfiguration](shapes-1.md#metricsbackupconfiguration) | no |  | Configuration defining the backup region for the metrics backup destination. |

### DestinationProfilesConfiguration

- Kind: structure
- Configuration for centralization destination profiles, including backup settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BackupConfiguration` | [ProfilesBackupConfiguration](shapes-1.md#profilesbackupconfiguration) | no |  | Configuration that defines the backup Region for the profiles backup destination. |

### DestinationType

- Kind: enum

| Value | Description |
|---|---|
| `cloud-watch-logs` |  |

### ELBLoadBalancerLoggingParameters

- Kind: structure
- Configuration parameters for ELB load balancer logging, including output format and field delimiter settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OutputFormat` | [OutputFormat](shapes-1.md#outputformat) | no |  | The format for ELB access log entries (plain text or JSON format). |
| `FieldDelimiter` | string | no |  | The delimiter character used to separate fields in ELB access log entries when using plain text format. |

### EncryptedLogGroupStrategy

- Kind: enum

| Value | Description |
|---|---|
| `ALLOW` |  |
| `SKIP` |  |

### Encryption

- Kind: structure
- Defines the encryption configuration for S3 Table integrations, including the encryption algorithm and KMS key settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SseAlgorithm` | [SSEAlgorithm](shapes-1.md#ssealgorithm) | yes |  | The server-side encryption algorithm used for encrypting data in the S3 Table integration. |
| `KmsKeyArn` | string | no | length 1..1011; pattern `^arn:aws([a-z0-9\-]+)?:([a-zA-Z0-9\-]+):([a-z0-9\-]+)?:([0-9]{12})?:(.+)$` | The Amazon Resource Name (ARN) of the KMS key used for encryption when using customer-managed keys. |

### EncryptionConflictResolutionStrategy

- Kind: enum

| Value | Description |
|---|---|
| `ALLOW` |  |
| `SKIP` |  |

### EncryptionScope

- Kind: enum
- Determines which newly created destination log groups are encrypted with the configured KMS key.

| Value | Description |
|---|---|
| `ENCRYPTED_SOURCE_ONLY` | Only destination log groups whose source log group is encrypted with a customer managed KMS key use the configured `KmsKeyArn`. This is the default behavior. |
| `NEW_DESTINATION_LOG_GROUPS` | Every new destination log group created by this rule uses the configured `KmsKeyArn`, regardless of whether the source log group is encrypted with a customer managed key or Amazon Web Services owned encryption. |

### EncryptionStrategy

- Kind: enum

| Value | Description |
|---|---|
| `CUSTOMER_MANAGED` |  |
| `AWS_OWNED` |  |

### FieldToMatch

- Kind: structure
- Specifies a field in the request to redact from WAF logs, such as headers, query parameters, or body content.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SingleHeader` | [SingleHeader](shapes-1.md#singleheader) | no |  | Redacts a specific header field by name from WAF logs. |
| `UriPath` | string | no |  | Redacts the URI path from WAF logs. |
| `QueryString` | string | no |  | Redacts the entire query string from WAF logs. |
| `Method` | string | no |  | Redacts the HTTP method from WAF logs. |

### Filter

- Kind: structure
- A single filter condition that specifies behavior, requirement, and matching conditions for WAF log records.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Behavior` | [FilterBehavior](shapes-1.md#filterbehavior) | no |  | The action to take for log records matching this filter (KEEP or DROP). |
| `Requirement` | [FilterRequirement](shapes-1.md#filterrequirement) | no |  | Whether the log record must meet all conditions (MEETS_ALL) or any condition (MEETS_ANY) to match this filter. |
| `Conditions` | list<[Condition](shapes-1.md#condition)> | no | length 1.. | The list of conditions that determine if a log record matches this filter. |

### FilterBehavior

- Kind: enum
- Enumeration of filter actions: KEEP to include log records, DROP to exclude them.

| Value | Description |
|---|---|
| `KEEP` |  |
| `DROP` |  |

### FilterRequirement

- Kind: enum
- Enumeration of condition matching requirements: MEETS_ALL requires all conditions to match, MEETS_ANY requires at least one.

| Value | Description |
|---|---|
| `MEETS_ALL` |  |
| `MEETS_ANY` |  |

### IntegrationStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `DELETING` |  |

### IntegrationSummary

- Kind: structure
- Contains summary information about an S3 Table integration for listing operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | length 1..1011; pattern `^arn:aws([a-z0-9\-]+)?:([a-zA-Z0-9\-]+):([a-z0-9\-]+)?:([0-9]{12})?:(.+)$` | The Amazon Resource Name (ARN) of the S3 Table integration. |
| `Status` | [IntegrationStatus](shapes-1.md#integrationstatus) | no |  | The current status of the S3 Table integration. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- Indicates the request has failed to process because of an unknown server error, exception, or failure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `amznErrorType` | string | no |  | The name of the exception. |
| `retryAfterSeconds` | integer | no |  | The number of seconds to wait before retrying the request. |

### InvalidStateException

- Kind: structure (error, client, HTTP 400)
- The requested operation cannot be completed on the specified resource in the current state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### LabelNameCondition

- Kind: structure
- Condition that matches based on WAF rule labels, with label names limited to 1024 characters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LabelName` | string | no | length 1..1024; pattern `^[0-9A-Za-z_\-:.]+$` | The label name to match, supporting alphanumeric characters, underscores, hyphens, colons, and periods. |

### LogDeliveryParameters

- Kind: structure
- The configuration parameters for log delivery, including `logType` settings. Applies to resource types that support configurable log delivery, such as Amazon Bedrock Knowledge Bases, Amazon Bedrock AgentCore payment managers, Amazon Web Services Network Firewall firewalls, Amazon Web Services Config configuration recorders, and Elastic Load Balancing Application Load Balancers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LogTypes` | list<[LogType](shapes-1.md#logtype)> | no |  | The types of logs to collect from the resource. |

### LogGroupNameConfiguration

- Kind: structure
- Configuration that specifies a naming pattern for destination log groups created during centralization. The pattern supports static text and dynamic variables that are replaced with source attributes when log groups are created.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LogGroupNamePattern` | string | yes | length 1..512; pattern `^(?:[\._\-/#A-Za-z0-9]+\|\$\{[A-Za-z]+(?:\.[A-Za-z]+){1,2}\})+$` | The pattern used to generate destination log group names during centralization. The pattern can contain static text and dynamic variables that are replaced with source attributes. If a variable cannot be resolved, it inherits the value from its parent variable in the hierarchy. The pattern must be between 1 and 512 characters.<br>Supported variables:<br>- ${source.logGroup} — The original log group name from the source account.<br>- ${source.accountId} — The Amazon Web Services account ID where the log originated.<br>- ${source.region} — The Amazon Web Services Region where the log originated.<br>- ${source.org.id} — The Amazon Web Services Organization ID of the source account.<br>- ${source.org.ouId} — The organizational unit ID of the source account.<br>- ${source.org.rootId} — The organization Root ID.<br>- ${source.org.path} — The organizational path from account to root. |

### LogType

- Kind: enum
- The following log types are supported for log delivery configuration:<br>- APPLICATION_LOGS – Application-level logs.<br>- USAGE_LOGS – Resource usage logs.<br>- SECURITY_FINDING_LOGS – Security finding logs.<br>- ACCESS_LOGS – Access logs (such as Elastic Load Balancing access logs).<br>- CONNECTION_LOGS – Connection logs.<br>- S3_SERVER_ACCESS_LOGS – Amazon S3 server access logs.<br>- FLOW_LOGS – Amazon Web Services Network Firewall flow logs.<br>- ALERT_LOGS – Amazon Web Services Network Firewall alert logs.<br>- TLS_LOGS – Amazon Web Services Network Firewall TLS logs.<br>- AWS_CONFIG_CONFIGURATION_ITEM_LOGS – Amazon Web Services Config configuration item logs from customer-managed configuration recorders.

| Value | Description |
|---|---|
| `APPLICATION_LOGS` |  |
| `USAGE_LOGS` |  |
| `SECURITY_FINDING_LOGS` |  |
| `ACCESS_LOGS` |  |
| `CONNECTION_LOGS` |  |
| `S3_SERVER_ACCESS_LOGS` |  |
| `ALB_ACCESS_LOGS` |  |
| `ALB_CONNECTION_LOGS` |  |
| `ALB_HEALTH_CHECK_LOGS` |  |
| `FLOW_LOGS` |  |
| `ALERT_LOGS` |  |
| `TLS_LOGS` |  |
| `AWS_CONFIG_CONFIGURATION_ITEM_LOGS` |  |

### LoggingFilter

- Kind: structure
- Configuration that determines which WAF log records to keep or drop based on specified conditions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | list<[Filter](shapes-1.md#filter)> | no | length 1.. | A list of filter conditions that determine log record handling behavior. |
| `DefaultBehavior` | [FilterBehavior](shapes-1.md#filterbehavior) | no |  | The default action (KEEP or DROP) for log records that don't match any filter conditions. |

### LogsBackupConfiguration

- Kind: structure
- Configuration for backing up centralized log data to a secondary region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Region` | string | yes | length 1.. | Logs specific backup destination region within the primary destination account to which log data should be centralized. |
| `KmsKeyArn` | string | no | length 1..1011; pattern `^arn:aws([a-z0-9\-]+)?:([a-zA-Z0-9\-]+):([a-z0-9\-]+)?:([0-9]{12})?:(.+)$` | KMS Key ARN belonging to the primary destination account and backup region, to encrypt newly created central log groups in the backup destination. |

### LogsEncryptionConfiguration

- Kind: structure
- Configuration for encrypting centralized destination log groups. By default, this configuration applies only to destination log groups whose corresponding source log groups are encrypted using customer managed KMS keys. To encrypt all destination log groups created by the rule, set `EncryptionScope` to `NEW_DESTINATION_LOG_GROUPS`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EncryptionStrategy` | [EncryptionStrategy](shapes-1.md#encryptionstrategy) | yes |  | Configuration that determines the encryption strategy of the destination log groups. CUSTOMER_MANAGED uses the configured KmsKeyArn to encrypt newly created destination log groups. |
| `KmsKeyArn` | string | no | length 1..1011; pattern `^arn:aws([a-z0-9\-]+)?:([a-zA-Z0-9\-]+):([a-z0-9\-]+)?:([0-9]{12})?:(.+)$` | KMS Key ARN belonging to the primary destination account and region, to encrypt newly created central log groups in the primary destination. |
| `EncryptionConflictResolutionStrategy` | [EncryptionConflictResolutionStrategy](shapes-1.md#encryptionconflictresolutionstrategy) | no |  | Conflict resolution strategy for centralization if the encryption strategy is set to CUSTOMER_MANAGED and the destination log group is encrypted with an AWS_OWNED KMS Key. ALLOW lets centralization go through while SKIP prevents centralization into the destination log group. |
| `EncryptionScope` | [EncryptionScope](shapes-1.md#encryptionscope) | no |  | Determines which newly created destination log groups are encrypted with the configured `KmsKeyArn` when `EncryptionStrategy` is `CUSTOMER_MANAGED`.<br>If you set this to `ENCRYPTED_SOURCE_ONLY` (the default), only destination log groups whose source log group is encrypted with a customer managed KMS key use the configured `KmsKeyArn`. Destination log groups derived from Amazon Web Services owned encrypted source log groups remain Amazon Web Services owned encrypted.<br>If you set this to `NEW_DESTINATION_LOG_GROUPS`, every new destination log group created by this rule uses the configured `KmsKeyArn`, regardless of the source log group's encryption posture.<br>This field is not valid when `EncryptionStrategy` is `AWS_OWNED`. |

### MetricsBackupConfiguration

- Kind: structure
- Configuration for backing up centralized metrics data to a secondary region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Region` | string | yes | length 1.. | Metrics specific backup destination region within the primary destination account to which metrics data should be centralized. |

### MskEnhancedMonitoringLevel

- Kind: enum
- Enumeration of supported enhanced monitoring levels for Amazon MSK clusters: DEFAULT, PER_BROKER, PER_TOPIC_PER_BROKER, and PER_TOPIC_PER_PARTITION.

| Value | Description |
|---|---|
| `DEFAULT` |  |
| `PER_BROKER` |  |
| `PER_TOPIC_PER_BROKER` |  |
| `PER_TOPIC_PER_PARTITION` |  |

### MskMonitoringParameters

- Kind: structure
- Configuration parameters for Amazon MSK cluster monitoring, including enhanced monitoring level settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnhancedMonitoring` | [MskEnhancedMonitoringLevel](shapes-1.md#mskenhancedmonitoringlevel) | no |  | The level of enhanced monitoring for the MSK cluster. |

### OutputFormat

- Kind: enum
- Enumeration of supported output formats for ELB access logs: PLAIN for space-delimited format, JSON for structured JSON format.

| Value | Description |
|---|---|
| `plain` |  |
| `json` |  |

### PipelineOutput

- Kind: structure
- Contains the output from pipeline test operations, including processed records and any errors encountered.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Record` | [Record](shapes-1.md#record) | no |  | The processed record output from the pipeline test operation. |
| `Error` | [PipelineOutputError](shapes-1.md#pipelineoutputerror) | no |  | Any error that occurred during the pipeline test operation for this record. |

### PipelineOutputError

- Kind: structure
- Contains detailed error information from pipeline test operations, providing structured error responses for better debugging and troubleshooting capabilities.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | The detailed error message describing what went wrong during the pipeline test operation for this record. |

### ProfilesBackupConfiguration

- Kind: structure
- Configuration for backing up centralized profiles data to a secondary Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Region` | string | yes | length 1.. | The backup Region for profiles, within the primary destination account, to which the service centralizes profiles data. |

### Record

- Kind: structure
- Represents a test record structure used for pipeline testing operations to validate data processing.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Data` | string | no |  | The data content of the test record used for pipeline validation. |
| `Type` | [RecordFormat](shapes-1.md#recordformat) | no |  | The type of the test record, indicating the format or category of the data. |

### RecordFormat

- Kind: enum

| Value | Description |
|---|---|
| `STRING` |  |
| `JSON` |  |

### RegionStatus

- Kind: structure
- Represents the status of a multi-region operation in a specific Amazon Web Services Region. This structure is used to report per-region progress for both telemetry evaluation and telemetry rule replication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Region` | string | no | length 1.. | The Amazon Web Services Region code (for example, `eu-west-1` or `us-west-2`) that this status applies to. |
| `Status` | string | no |  | The status of the operation in this region. For telemetry evaluation, valid values include `STARTING`, `RUNNING`, and `FAILED_START`. For telemetry rules, valid values include `PENDING`, `ACTIVE`, and `FAILED`. |
| `FailureReason` | string | no |  | The reason for a failure status in this region. This field is only populated when `Status` indicates a failure. |
| `RuleArn` | string | no | length 1..1011; pattern `^arn:aws([a-z0-9\-]+)?:([a-zA-Z0-9\-]+):([a-z0-9\-]+)?:([0-9]{12})?:(.+)$` | The Amazon Resource Name (ARN) of the telemetry rule in this spoke region. This field is only present for telemetry rule region statuses and is populated when the rule has been successfully created in the spoke region (status is `ACTIVE`). |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified resource (such as a telemetry rule) could not be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `ResourceId` | string | no |  | The identifier of the resource which could not be found. |
| `ResourceType` | string | no |  | The type of the resource which could not be found. |

### ResourceType

- Kind: enum

| Value | Description |
|---|---|
| `AWS::EC2::Instance` |  |
| `AWS::EC2::VPC` |  |
| `AWS::Lambda::Function` |  |
| `AWS::CloudTrail` |  |
| `AWS::EKS::Cluster` |  |
| `AWS::WAFv2::WebACL` |  |
| `AWS::ElasticLoadBalancingV2::LoadBalancer` |  |
| `AWS::Route53Resolver::ResolverEndpoint` |  |
| `AWS::BedrockAgentCore::Runtime` |  |
| `AWS::BedrockAgentCore::Browser` |  |
| `AWS::BedrockAgentCore::CodeInterpreter` |  |
| `AWS::BedrockAgentCore::Gateway` |  |
| `AWS::BedrockAgentCore::Memory` |  |
| `AWS::BedrockAgentCore::WorkloadIdentity` |  |
| `AWS::BedrockAgentCore::PaymentManager` |  |
| `AWS::SecurityHub::Hub` |  |
| `AWS::CloudFront::Distribution` |  |
| `AWS::SecurityHub::HubV2` |  |
| `AWS::CloudWatch::OTelEnrichment` |  |
| `AWS::MSK::Cluster` |  |
| `AWS::S3::Bucket` |  |
| `AWS::Bedrock::KnowledgeBase` |  |
| `AWS::XRay::TransactionSearchConfig` |  |
| `AWS::CloudWatchOmni` |  |
| `AWS::NetworkFirewall::Firewall` |  |
| `AWS::Config::ConfigurationRecorder` |  |

### RuleHealth

- Kind: enum

| Value | Description |
|---|---|
| `Healthy` |  |
| `Unhealthy` |  |
| `Provisioning` |  |

### SSEAlgorithm

- Kind: enum

| Value | Description |
|---|---|
| `aws:kms` |  |
| `AES256` |  |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- The requested operation would exceed the allowed quota for the specified resource type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `ResourceId` | string | no |  | The identifier of the resource which exceeds the service quota. |
| `ResourceType` | string | no |  | The type of the resource which exceeds the service quota. |
| `ServiceCode` | string | no |  | The code for the service of the exceeded quota. |
| `QuotaCode` | string | no |  | The code for the exceeded service quota. |
| `amznErrorType` | string | no |  | The name of the exception. |

### SetupArtifact

- Kind: structure
- A setup artifact, which is one file in the requested format.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FileName` | string | yes | length 1..1024 | The suggested file name, for example `main.bicep`. |
| `Content` | string | yes | length 0..262144 | The content of the artifact. |
| `Format` | [SetupFormat](shapes-1.md#setupformat) | yes |  | The format of the artifact. |
| `ContentType` | string | no | length 1..127 | The content type of the artifact, for example `text/plain`. |

### SetupFormat

- Kind: enum

| Value | Description |
|---|---|
| `BICEP` |  |

### SignalType

- Kind: enum

| Value | Description |
|---|---|
| `LOG` | Log signal type. The pipeline processes log records. |
| `METRIC` | Metric signal type. The pipeline processes metric records. |

### SingleHeader

- Kind: structure
- Structure containing a name field limited to 64 characters for header or query parameter identification.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..64 | The name value, limited to 64 characters. |

### Source

- Kind: structure
- A list of source plugin types used in the pipeline configuration (such as `cloudwatch_logs` or `s3`). Currently supports a single source per pipeline, but is structured as a list to accommodate multiple pipelines in the configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  | The plugin name of the source, such as `cloudwatch_logs` or `s3`. |

### SourceContextGraphConfiguration

- Kind: structure
- Configuration that enables centralization of the context graph for the selected sources. Including this configuration in a rule's source opts the rule into centralizing the context graph for the selected sources.

(no members)

### SourceLogsConfiguration

- Kind: structure
- Configuration for selecting and handling source log groups for centralization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LogGroupSelectionCriteria` | string | no | length 1..2000; model default `"*"` | The selection criteria that specifies which source log groups to centralize. The selection criteria uses the same format as OAM link filters. |
| `DataSourceSelectionCriteria` | string | no | length 1..2000 | The selection criteria that specifies which data sources to centralize. The selection criteria uses the same filter expression format as `LogGroupSelectionCriteria`, but operates on `DataSourceName` and `DataSourceType` operands. When both `LogGroupSelectionCriteria` and `DataSourceSelectionCriteria` are specified, a log event must match both criteria to be centralized. |
| `EncryptedLogGroupStrategy` | [EncryptedLogGroupStrategy](shapes-1.md#encryptedloggroupstrategy) | yes |  | A strategy determining whether to centralize source log groups that are encrypted with customer managed KMS keys (CMK). ALLOW will consider CMK encrypted source log groups for centralization while SKIP will skip CMK encrypted source log groups from centralization. |
| `CentralizeWithDataProtection` | [CentralizeWithDataProtection](shapes-1.md#centralizewithdataprotection) | no |  | Specifies whether this centralization rule centralizes log events with data protection applied. If you don't specify this setting, or you set it to `DISABLED`, the rule centralizes the original log events, including any sensitive data that a data protection policy on the source log group masks.<br>When you set this to `ENABLED`, the rule centralizes the same masked data that anyone in the source account without the `logs:Unmask` permission sees. The rule doesn't copy the original values to the destination, so you can't unmask them in the destination account. The rule centralizes log events from source log groups that don't have a data protection policy without changes.<br>The setting applies only to log events that the rule centralizes after you enable it. It doesn't change log events that the rule already centralized. |

### SourceMetricsConfiguration

- Kind: structure
- Configuration for selecting source metrics for centralization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetricsSelectionCriteria` | string | no | length 1..2000 | The filter expression that selects which source metrics to centralize. Currently, only `*` (all metrics) is supported. Other values return a validation error. |

### SourceProfilesConfiguration

- Kind: structure
- Configuration for selecting source profiles for centralization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProfilesSelectionCriteria` | string | no | length 1..2000 | The filter expression that selects which source profiles to centralize. |

### SourceProgress

- Kind: structure
- A summary of source activation for an external-cloud telemetry pipeline, with the number of active sources and the total number of discovered sources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Active` | integer | no | range 0.. | The number of discovered sources that are active and sending telemetry to the pipeline. |
| `Total` | integer | no | range 0.. | The total number of sources discovered for the pipeline. |

### Status

- Kind: enum

| Value | Description |
|---|---|
| `NOT_STARTED` |  |
| `STARTING` |  |
| `FAILED_START` |  |
| `RUNNING` |  |
| `STOPPING` |  |
| `FAILED_STOP` |  |
| `STOPPED` |  |

### TagConflictResolutionStrategy

- Kind: enum
- The strategy for resolving tag conflicts between source and destination log groups.<br>- `ADD_ONLY` – Only adds new tags from the source without modifying existing destination tags.<br>- `UPDATE_SYNC` – Adds new tags and updates existing tags from the source. Does not remove destination tags that are absent from the source.<br>- `IN_SYNC` – Keeps destination tags fully synchronized with source tags, including removing destination tags that do not exist on the source.

| Value | Description |
|---|---|
| `IN_SYNC` |  |
| `ADD_ONLY` |  |
| `UPDATE_SYNC` |  |

### TagFilter

- Kind: structure
- A tag filter. A resource matches only if it has the tag. Filters for different tag keys must all match; for one tag key, any of the values can match.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..512; pattern `` ^[^<>%&\\?/${}'"`\u0000-\u001F\u007F]+$ `` | The tag key. Up to 512 characters. The characters \< > % & \ ? / $ { } ' " ` and control characters aren't allowed. |
| `Values` | list<string> | yes | length 1..50 | The tag values to match. A resource matches if it has any of these values for the tag key. |

### TagPropagationConfiguration

- Kind: structure
- Specifies configuration for propagating resource tags from source log groups to centralized destination log groups. The service uses a customer-managed IAM role in the destination account to add, update, and remove tags on destination log groups.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DestinationRoleArn` | string | yes | length 20..2048; pattern `^arn:aws[a-zA-Z-]*:iam::\d{12}:role/[\w+=,.@/-]+$` | The ARN of a customer-managed IAM role in the destination account. The service assumes this role to propagate tags to destination log groups. You must have `iam:PassRole` permission on this role. |
| `TagConflictResolutionStrategy` | [TagConflictResolutionStrategy](shapes-1.md#tagconflictresolutionstrategy) | no |  | The strategy for resolving conflicts when a tag key exists on both the source and destination log groups. If not specified, defaults to `UPDATE_SYNC`.<br>- `ADD_ONLY` – Only adds new tags from the source without modifying existing destination tags.<br>- `UPDATE_SYNC` – Adds new tags and updates existing tags from the source. Does not remove destination tags that are absent from the source.<br>- `IN_SYNC` – Keeps destination tags fully synchronized with source tags, including removing destination tags that do not exist on the source. |

### TagPropagationFailureReason

- Kind: enum
- The reason tag propagation is unhealthy for a centralization rule.<br>- `RoleNotAssumable` – The service cannot assume the destination role due to a trust policy or external ID misconfiguration.<br>- `RoleLacksPermissions` – The role was assumed successfully but the tag API call was denied by the role's permissions policy.

| Value | Description |
|---|---|
| `RoleNotAssumable` |  |
| `RoleLacksPermissions` |  |

### TagPropagationStatus

- Kind: enum
- The health status of tag propagation for a centralization rule. This status is independent of the overall `RuleHealth` for log delivery.

| Value | Description |
|---|---|
| `Healthy` |  |
| `Unhealthy` |  |

### TelemetryConfiguration

- Kind: structure
- A model representing the state of a resource within an account according to telemetry config.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountIdentifier` | string | no | length 12..12; pattern `^[0-9]{12}$` | The account ID which contains the resource managed in telemetry configuration. An example of a valid account ID is `012345678901`. |
| `TelemetryConfigurationState` | map<[TelemetryType](shapes-1.md#telemetrytype), [TelemetryState](shapes-1.md#telemetrystate)> | no |  | The configuration state for the resource, for example `{ Logs: NotApplicable; Metrics: Enabled; Traces: NotApplicable; Insights: NotApplicable; }`. |
| `ResourceType` | [ResourceType](shapes-1.md#resourcetype) | no |  | The type of resource, for example `Amazon Web Services::EC2::Instance`, or `Amazon Web Services::EKS::Cluster`, etc. |
| `ResourceIdentifier` | string | no |  | The identifier of the resource, for example for Amazon VPC, it would be `vpc-1a2b3c4d5e6f1a2b3`. |
| `ResourceTags` | map<string, string> | no |  | Tags associated with the resource, for example `{ Name: "ExampleInstance", Environment: "Development" }`. |
| `LastUpdateTimeStamp` | long | no |  | The timestamp of the last change to the telemetry configuration for the resource. For example, `1728679196318`. |
| `TelemetrySourceType` | [TelemetrySourceType](shapes-1.md#telemetrysourcetype) | no |  |  |

### TelemetryEnrichmentStatus

- Kind: enum

| Value | Description |
|---|---|
| `Running` |  |
| `Stopped` |  |
| `Impaired` |  |

### TelemetryManifest

- Kind: structure
- Declares which resources in a cloud provider to collect telemetry from and which telemetry types to collect.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Source` | [TelemetryManifestSource](shapes-1.md#telemetrymanifestsource) | yes |  | The resources to collect telemetry from and the telemetry types to collect. |
| `Infrastructure` | [TelemetryManifestInfrastructure](shapes-1.md#telemetrymanifestinfrastructure) | no |  | The choices for the infrastructure that the setup creates in your cloud provider, such as the subscription that contains the Event Hubs and their size. If you omit this value, the setup uses default settings. If an `AzureScopeItem` collects `ResourceLogs`, you must specify at least the Azure `SubscriptionId`. |

### TelemetryManifestInfrastructure

- Kind: union
- The choices for the infrastructure that the setup creates. Specify one provider, which must match the provider in `Source`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Azure` | [AzureInfrastructure](shapes-1.md#azureinfrastructure) | no |  | The choices for the Azure infrastructure that the setup creates. |

### TelemetryManifestSource

- Kind: union
- The resources to collect telemetry from, for one cloud provider. Specify one provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Azure` | list<[AzureScopeItem](shapes-1.md#azurescopeitem)> | no | length 0..100 | The Azure scope items. Each `AzureScopeItem` specifies a set of Azure resources and the telemetry types to collect from them. You can specify up to 100 scope items. |

### TelemetryPipeline

- Kind: structure
- Represents a complete telemetry pipeline resource with configuration, status, and metadata for data processing and transformation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreatedTimeStamp` | long | no |  | The timestamp when the telemetry pipeline was created. |
| `LastUpdateTimeStamp` | long | no |  | The timestamp when the telemetry pipeline was last updated. |
| `Arn` | string | no | length 1..1011; pattern `^arn:aws([a-z0-9\-]+)?:([a-zA-Z0-9\-]+):([a-z0-9\-]+)?:([0-9]{12})?:(.+)$` | The Amazon Resource Name (ARN) of the telemetry pipeline. |
| `Name` | string | no | length 3..28; pattern `[a-z][a-z0-9\-]+` | The name of the telemetry pipeline. |
| `Configuration` | [TelemetryPipelineConfiguration](shapes-1.md#telemetrypipelineconfiguration) | no |  | The configuration that defines how the telemetry pipeline processes data. |
| `Status` | [TelemetryPipelineStatus](shapes-1.md#telemetrypipelinestatus) | no |  | The current status of the telemetry pipeline. |
| `StatusReason` | [TelemetryPipelineStatusReason](shapes-1.md#telemetrypipelinestatusreason) | no |  | Additional information about the pipeline status, including reasons for failure states. |
| `Tags` | map<string, string> | no |  | The key-value pairs associated with the telemetry pipeline resource. |
| `LastRefreshTimeStamp` | long | no |  | The timestamp when the most recent refresh of the telemetry pipeline started. This field is only present for external-cloud pipelines that you have refreshed. |
| `SourceProgress` | [SourceProgress](shapes-1.md#sourceprogress) | no |  | The progress of source activation for the telemetry pipeline. This field is only present for external-cloud pipelines. |
| `ConfigurationSummary` | [ConfigurationSummary](shapes-1.md#configurationsummary) | no |  | A summary of the pipeline configuration components. |

### TelemetryPipelineConfiguration

- Kind: structure
- Defines the configuration for a pipeline, including how data flows from sources through processors to destinations. The configuration is specified in YAML format and must include a valid pipeline definition with required source and sink components. This pipeline enables end-to-end telemetry data collection, transformation, and delivery while supporting optional processing steps and extensions for enhanced functionality.<br>The primary pipeline configuration section are:<br>- Source: Defines where log data originates from (S3 buckets, CloudWatch Logs, third-party APIs). Each pipeline must have exactly one source.<br>- Processors (optional): Transform, parse, and enrich log data as it flows through the pipeline. Processors are applied sequentially in the order they are defined.<br>- Sink: Defines the destination where processed log data is sent. Each pipeline must have exactly one sink.<br>- Extensions (optional): Provide additional functionality such as Amazon Web Services Secrets Manager integration for credential management.<br>For more details on each configuration section see [CloudWatch pipelines User Guide](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/cloudwatch-pipelines.html). Additional comprehensive configuration examples can be found in the [CreateTelemetryPipeline API docs](https://docs.aws.amazon.com/cloudwatch/latest/observabilityadmin/API_CreateTelemetryPipeline.html#API_CreateTelemetryPipeline_Examples).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Body` | string | yes | length 1..24000 | The pipeline configuration body that defines the data processing rules and transformations. |

### TelemetryPipelineStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `ACTIVE` |  |
| `UPDATING` |  |
| `DELETING` |  |
| `CREATE_FAILED` |  |
| `UPDATE_FAILED` |  |

### TelemetryPipelineStatusReason

- Kind: structure
- Provides detailed information about the status of a telemetry pipeline, including reasons for specific states.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no |  | A description of the pipeline status reason, providing additional context about the current state. |

### TelemetryPipelineSummary

- Kind: structure
- Contains summary information about a telemetry pipeline for listing operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreatedTimeStamp` | long | no |  | The timestamp when the telemetry pipeline was created. |
| `LastUpdateTimeStamp` | long | no |  | The timestamp when the telemetry pipeline was last updated. |
| `Arn` | string | no | length 1..1011; pattern `^arn:aws([a-z0-9\-]+)?:([a-zA-Z0-9\-]+):([a-z0-9\-]+)?:([0-9]{12})?:(.+)$` | The Amazon Resource Name (ARN) of the telemetry pipeline. |
| `Name` | string | no | length 3..28; pattern `[a-z][a-z0-9\-]+` | The name of the telemetry pipeline. |
| `Status` | [TelemetryPipelineStatus](shapes-1.md#telemetrypipelinestatus) | no |  | The current status of the telemetry pipeline. |
| `Tags` | map<string, string> | no |  | The key-value pairs associated with the telemetry pipeline resource. |
| `ConfigurationSummary` | [ConfigurationSummary](shapes-1.md#configurationsummary) | no |  | A summary of the pipeline configuration components. |

### TelemetryRuleSummary

- Kind: structure
- A summary of a telemetry rule's key properties.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleName` | string | no | length 1..100; pattern `^[0-9A-Za-z-_.#/]+$` | The name of the telemetry rule. |
| `RuleArn` | string | no | length 1..1011; pattern `^arn:aws([a-z0-9\-]+)?:([a-zA-Z0-9\-]+):([a-z0-9\-]+)?:([0-9]{12})?:(.+)$` | The Amazon Resource Name (ARN) of the telemetry rule. |
| `CreatedTimeStamp` | long | no |  | The timestamp when the telemetry rule was created. |
| `LastUpdateTimeStamp` | long | no |  | The timestamp when the telemetry rule was last modified. |
| `ResourceType` | [ResourceType](shapes-1.md#resourcetype) | no |  | The type of Amazon Web Services resource the rule applies to. |
| `TelemetryType` | [TelemetryType](shapes-1.md#telemetrytype) | no |  | The type of telemetry (Logs, Metrics, Traces, or Insights) the rule configures. |
| `TelemetrySourceTypes` | list<[TelemetrySourceType](shapes-1.md#telemetrysourcetype)> | no |  | The types of telemetry sources configured for this rule, such as VPC Flow Logs or EKS audit logs. TelemetrySourceTypes must be correlated with the specific resource type. |

### TelemetrySourceConfigurationInput

- Kind: union
- The configuration of the third-party telemetry source that a new enrichment collects resource metadata from. Specify exactly one member.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Azure` | [AzureTelemetrySourceConfigurationInput](shapes-1.md#azuretelemetrysourceconfigurationinput) | no |  | The configuration for a Microsoft Azure source. |

### TelemetrySourceConfigurationOutput

- Kind: union
- The third-party source configuration of an enrichment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Azure` | [AzureTelemetrySourceConfigurationOutput](shapes-1.md#azuretelemetrysourceconfigurationoutput) | no |  | The configuration of the Microsoft Azure source. |

### TelemetrySourceType

- Kind: enum
- Specifies the type of telemetry source for a resource, such as EKS cluster logs.

| Value | Description |
|---|---|
| `VPC_FLOW_LOGS` |  |
| `ROUTE53_RESOLVER_QUERY_LOGS` |  |
| `EKS_AUDIT_LOGS` |  |
| `EKS_AUTHENTICATOR_LOGS` |  |
| `EKS_CONTROLLER_MANAGER_LOGS` |  |
| `EKS_SCHEDULER_LOGS` |  |
| `EKS_API_LOGS` |  |

### TelemetryState

- Kind: enum

| Value | Description |
|---|---|
| `Enabled` |  |
| `Disabled` |  |
| `NotApplicable` |  |

### TelemetryType

- Kind: enum

| Value | Description |
|---|---|
| `Logs` |  |
| `Metrics` |  |
| `Traces` |  |
| `Insights` |  |

### ThirdPartyTelemetryEnrichmentStatus

- Kind: enum
- The status of a third-party telemetry enrichment.

| Value | Description |
|---|---|
| `Initializing` | CloudWatch is setting up the enrichment. Some telemetry can be enriched before setup completes. |
| `Running` | The enrichment is active. CloudWatch adds resource metadata from the telemetry source to your telemetry. |
| `Stopped` | The enrichment is stopped. CloudWatch no longer adds resource metadata from the telemetry source to your telemetry. |
| `Impaired` | The enrichment has a problem that prevents it from working as expected. `StatusReason` describes the problem. |

### ThirdPartyTelemetryEnrichmentSummary

- Kind: structure
- Summary information about a third-party telemetry enrichment, as returned by `ListThirdPartyTelemetryEnrichments`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..64; pattern `^[a-zA-Z][a-zA-Z0-9\-]*$` | The name of the enrichment. |
| `TelemetrySource` | [ThirdPartyTelemetrySource](shapes-1.md#thirdpartytelemetrysource) | no |  | The third-party telemetry source of the enrichment. |
| `Status` | [ThirdPartyTelemetryEnrichmentStatus](shapes-1.md#thirdpartytelemetryenrichmentstatus) | no |  | The current status of the enrichment. Valid values:<br>- `Initializing` - CloudWatch is setting up the enrichment. Some telemetry can be enriched before setup completes.<br>- `Running` - The enrichment is active.<br>- `Stopped` - The enrichment is stopped.<br>- `Impaired` - The enrichment has a problem. `StatusReason` describes the problem. |

### ThirdPartyTelemetrySource

- Kind: enum
- A third-party telemetry source that can provide resource metadata.

| Value | Description |
|---|---|
| `Azure` | `AZURE` - Microsoft Azure. |

### TooManyRequestsException

- Kind: structure (error, client, HTTP 429)
- The request throughput limit was exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### VPCFlowLogParameters

- Kind: structure
- Configuration parameters specific to VPC Flow Logs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LogFormat` | string | no |  | The format in which VPC Flow Log entries should be logged. |
| `TrafficType` | string | no |  | The type of traffic to log (ACCEPT, REJECT, or ALL). |
| `MaxAggregationInterval` | integer | no |  | The maximum interval in seconds between the capture of flow log records. |
| `TagFieldSpecifications` | list<[VPCFlowLogTagFieldSpecification](shapes-2.md#vpcflowlogtagfieldspecification)> | no | length 1..3 | The tag keys whose values are used to populate the Amazon EC2 tag fields in the flow log records. This parameter is required when `LogFormat` includes any of the following fields: `${interface-tag}`, `${interface-tag-2}`, `${instance-tag}`, `${instance-tag-2}`, `${asg-tag}`, or `${asg-tag-2}`.<br>Specify one entry for each resource type whose tag fields are used in `LogFormat`. Don't specify entries for resource types whose tag fields aren't used. |

### ValidationError

- Kind: structure
- Represents a detailed validation error with message, reason, and field mapping for comprehensive error reporting.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | The error message describing the validation issue. |
| `Reason` | string | no |  | The reason code or category for the validation error. |
| `FieldMap` | map<string, string> | no |  | A mapping of field names to specific validation issues within the configuration. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- Indicates input validation failed. Check your request parameters and retry the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Errors` | list<[ValidationError](shapes-1.md#validationerror)> | no |  | The errors in the input which caused the exception. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/observabilityadmin/service/2018-05-10/observabilityadmin-2018-05-10.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
