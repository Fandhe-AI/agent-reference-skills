---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/network-security-manager/service/2025-10-30/network-security-manager-2025-10-30.json
---

# AWS Network Security Manager Customer API data types (network-security-manager)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `network-security-manager`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/network-security-manager/service/2025-10-30/network-security-manager-2025-10-30.json#L9642-L9652 (shape `SpecializedScopeType`, lines 9642-9652 of the model file, verbatim):

```json
    "com.amazonaws.networksecuritymanager#SpecializedScopeType": {
      "type": "enum",
      "members": {
        "IGW_FIREWALL_SUBNET_CONNECTIVITY_OVERRIDE": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "IGW_FIREWALL_SUBNET_CONNECTIVITY_OVERRIDE"
          }
        }
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You do not have sufficient permissions to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### AccountFilter

- Kind: union
- Determines which accounts are in scope. Exactly one of `includeAll`, `include`, or `exclude` is set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `includeAll` | unit | no |  | Includes all accounts. No account filtering is applied. |
| `include` | [AccountSet](shapes-1.md#accountset) | no |  | Includes only the specified accounts and organizational units. |
| `exclude` | [AccountSet](shapes-1.md#accountset) | no |  | Excludes the specified accounts and organizational units. All others are in scope. |

### AccountReference

- Kind: structure
- A reference to an AWS account, with optional display metadata.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | yes | length 12..12; pattern `^(?:[0-9]{12})$` | The AWS account ID. |
| `name` | string | no | length 1..50; sensitive | The display name of the account. |
| `email` | string | no | length 6..64; sensitive | The email address associated with the account. |

### AccountSet

- Kind: structure
- A set of AWS accounts and organizational units.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountIds` | list<string> | no | length ..1000 | The list of AWS account IDs. |
| `organizationalUnits` | list<string> | no | length ..1000 | The AWS Organizations organizational units (OUs) in the selection. |

### AdminAccountDetails

- Kind: structure
- The details of an AWS Network Security Manager administrator account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `adminAccount` | string | yes | length 12..12; pattern `^(?:[0-9]{12})$` | The AWS account ID of the administrator account. |
| `priority` | integer | yes | range 1..10 | The priority assigned to the administrator account. |
| `adminScope` | [AdminScope](shapes-1.md#adminscope) | no |  | The administrative scope, which defines the accounts, organizational units, and firewall types that the administrator can manage. |
| `status` | [AdminAccountStatus](shapes-1.md#adminaccountstatus) | no |  | The status of the administrator account, either `ONBOARDED` or `OFFBOARDED`. |

### AdminAccountStatus

- Kind: enum

| Value | Description |
|---|---|
| `ONBOARDED` |  |
| `OFFBOARDED` |  |

### AdminAccountSummary

- Kind: structure
- Summary information about an AWS Network Security Manager administrator account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | yes | length 12..12; pattern `^(?:[0-9]{12})$` | The AWS account ID. |
| `priority` | integer | no | range 1..10 | The priority assigned to the administrator account. |
| `name` | string | no | length ..256; sensitive | The name of the administrator account. |
| `email` | string | no | length ..256; sensitive | The email address associated with the account. |

### AdminFirewallTypeScope

- Kind: structure
- Defines the firewall types that an administrator can create and manage.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `allFirewallTypesEnabled` | boolean | no |  | Specifies whether the administrator can manage all firewall types, except for third-party firewall types. |
| `firewallTypes` | list<[PolicyFirewallType](shapes-1.md#policyfirewalltype)> | no | length ..10 | The list of firewall types that the administrator can manage. |

### AdminScope

- Kind: structure
- Defines the accounts, organizational units, and firewall types that an administrator can manage.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scopeFilter` | [AdminScopeFilter](shapes-1.md#adminscopefilter) | no |  | The filter that determines which accounts and organizational units are in the administrator's scope. |
| `firewallTypeScope` | [AdminFirewallTypeScope](shapes-1.md#adminfirewalltypescope) | no |  | The firewall types that the administrator can create and manage. |

### AdminScopeFilter

- Kind: union
- Determines which accounts and organizational units are in an administrator's scope. This is the reference form, which includes display metadata.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `includeAll` | unit | no |  | All accounts and organizational units are in scope. |
| `includeOnly` | [AdminScopeSelection](shapes-1.md#adminscopeselection) | no |  | Only the specified accounts and organizational units are in the administrator's scope. |
| `excludeOnly` | [AdminScopeSelection](shapes-1.md#adminscopeselection) | no |  | The accounts and organizational units to exclude from the administrator's scope. All others are in scope. |

### AdminScopeFilterInput

- Kind: union
- Determines which accounts and organizational units are in an administrator's scope. This is the input form, which uses account and organizational unit IDs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `includeAll` | unit | no |  | All accounts and organizational units are in scope. |
| `includeOnly` | [AdminScopeSelectionInput](shapes-1.md#adminscopeselectioninput) | no |  | Only the specified accounts and organizational units are in the administrator's scope. |
| `excludeOnly` | [AdminScopeSelectionInput](shapes-1.md#adminscopeselectioninput) | no |  | The accounts and organizational units to exclude from the administrator's scope. All others are in scope. |

### AdminScopeInput

- Kind: structure
- The administrative scope configuration provided on input, using account and organizational unit IDs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scopeFilter` | [AdminScopeFilterInput](shapes-1.md#adminscopefilterinput) | no |  | The filter that determines which accounts and organizational units are in the administrator's scope. |
| `firewallTypeScope` | [AdminFirewallTypeScope](shapes-1.md#adminfirewalltypescope) | no |  | The firewall types that the administrator can create and manage. |

### AdminScopeSelection

- Kind: structure
- A selection of accounts and organizational units. This is the reference form, which includes display metadata.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accounts` | list<[AccountReference](shapes-1.md#accountreference)> | no | length ..1000 | The AWS accounts in the selection. |
| `organizationalUnits` | list<[OrganizationalUnitReference](shapes-1.md#organizationalunitreference)> | no | length ..1000 | The AWS Organizations organizational units (OUs) in the selection. |

### AdminScopeSelectionInput

- Kind: structure
- A selection of accounts and organizational units. This is the input form, which uses account and organizational unit IDs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accounts` | list<string> | no | length ..1000 | The AWS accounts in the selection. |
| `organizationalUnits` | list<string> | no | length ..100 | The AWS Organizations organizational units (OUs) in the selection. |

### AlbConfiguration

- Kind: structure
- Filter criteria specific to Application Load Balancers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scheme` | [Scheme](shapes-1.md#scheme) | no |  | The scheme of the Application Load Balancer, either `internet-facing` or `internal`. |
| `ipAddressType` | [IpAddressType](shapes-1.md#ipaddresstype) | no |  | The IP address type of the Application Load Balancer. |

### AssociatedPolicy

- Kind: structure
- An association between a deployment and a policy, as returned in outputs. The corresponding request structure is `PolicyReference`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyArn` | string | yes | length 20..1010; pattern `^arn(:[a-z0-9]+([.-][a-z0-9]+)*){2}(:([a-z0-9]+([.-][a-z0-9]+)*)?){2}:(.+)$` | The ARN of the associated policy, including its version qualifier when a specific published version is pinned (for example, `...:policy:abc123:3`). |

### AssociatedRule

- Kind: structure
- An association between a template and a rule, as returned in outputs. The corresponding request structure is `RuleReference`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ruleArn` | string | yes | length 20..1010; pattern `^arn(:[a-z0-9]+([.-][a-z0-9]+)*){2}(:([a-z0-9]+([.-][a-z0-9]+)*)?){2}:(.+)$` | The ARN of the associated rule. |

### AssociatedScope

- Kind: structure
- An association between a deployment and a scope, as returned in outputs. The corresponding request structure is `ScopeReference`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scopeArn` | string | yes | length 20..1010; pattern `^arn(:[a-z0-9]+([.-][a-z0-9]+)*){2}(:([a-z0-9]+([.-][a-z0-9]+)*)?){2}:(.+)$` | The ARN of the associated scope. |

### AssociatedTemplateOrRule

- Kind: union
- An association between a policy and either a template or a rule, as returned in outputs. Exactly one of `templateArn` or `ruleArn` is set. The corresponding request structure is `TemplateOrRuleReference`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `templateArn` | string | no | length 20..1010; pattern `^arn(:[a-z0-9]+([.-][a-z0-9]+)*){2}(:([a-z0-9]+([.-][a-z0-9]+)*)?){2}:(.+)$` | The ARN of the associated template. |
| `ruleArn` | string | no | length 20..1010; pattern `^arn(:[a-z0-9]+([.-][a-z0-9]+)*){2}(:([a-z0-9]+([.-][a-z0-9]+)*)?){2}:(.+)$` | The ARN of the associated rule. |

### ConfigurationIssue

- Kind: structure
- Describes a single configuration value that does not match the intended configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `configurationName` | string | no |  | The name of the configuration setting that is in conflict. |
| `expectedValue` | string | no |  | The configuration value that AWS Network Security Manager expected. |
| `actualValue` | string | no |  | The configuration value that was found on the resource. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The request conflicts with the current state of the resource. For example, the resource was modified concurrently, or it is in a state that does not allow the requested operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceId` | string | no |  | The ID of the resource that is in conflict with the request. |
| `resourceType` | string | no |  | The type of the resource that is in conflict with the request. |

### CoverageStatus

- Kind: enum

| Value | Description |
|---|---|
| `IN_EFFECT` |  |
| `SUPERSEDED` |  |

### DefaultSubnetConnectivity

- Kind: enum

| Value | Description |
|---|---|
| `flexible` |  |
| `bidirectional` |  |
| `outbound-only` |  |

### DeploymentConfiguration

- Kind: structure
- Configuration settings that control a deployment's behavior.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enableCrossAccountVisibility` | boolean | yes | model default `false` | Specifies whether aggregate synchronization status details for the resources covered by this deployment are visible across accounts. Default: `false`. |

### DeploymentCoverageEntry

- Kind: structure
- Coverage information for one firewall type within a deployment. It lists the deployment's policies that have this firewall type. It also lists the resource types in the deployment's scope that the firewall type protects.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `firewallType` | [PolicyFirewallType](shapes-1.md#policyfirewalltype) | yes |  | The firewall type that the policies in this entry share. |
| `policyArns` | list<string> | yes | length ..100 | The Amazon Resource Names (ARNs) of the deployment's policies that have this firewall type. |
| `inScopeResourceTypes` | list<[ScopeResourceType](shapes-1.md#scoperesourcetype)> | yes | length ..50 | The resource types in the deployment's scope that this firewall type protects. This list is empty if the scope does not select any resource types that the firewall type protects. |

### DeploymentSummary

- Kind: structure
- Summary information about a deployment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `deploymentId` | string | yes | length 1..64; pattern `^[a-z0-9]{1,64}$` | The service-generated id of the deployment. |
| `deploymentArn` | string | yes | length 20..1010; pattern `^arn(:[a-z0-9]+([.-][a-z0-9]+)*){2}(:([a-z0-9]+([.-][a-z0-9]+)*)?){2}:(.+)$` | The Amazon Resource Name (ARN) of the deployment. |
| `deploymentName` | string | no | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9 _.:/=+\-@]*$` | The name of the deployment. |
| `status` | [EntityStatus](shapes-1.md#entitystatus) | no |  | The current status of the resource: `DRAFT` (unpublished, editable), `ACTIVE` (published, in use), or `DISABLED` (deactivated; changes cannot be published until the resource is re-enabled). |
| `version` | string | no | length 1..10; pattern `^[1-9][0-9]*$` | The version of the resource. |
| `hasPublishedVersion` | boolean | no |  | Specifies whether a published version of the resource exists. |
| `updatedAt` | timestamp | no |  | The time when the resource was last updated. For a snapshot, this is the time when the snapshot was created. |

### DeploymentWarningEntry

- Kind: structure
- A warning about a potential issue with a deployment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | string | yes |  | A code that identifies the type of warning. |
| `policyArn` | string | yes | length 20..1010; pattern `^arn(:[a-z0-9]+([.-][a-z0-9]+)*){2}(:([a-z0-9]+([.-][a-z0-9]+)*)?){2}:(.+)$` | The ARN of the policy that the warning relates to. |
| `message` | string | yes |  | A human-readable description of the warning. |

### EntityStatus

- Kind: enum

| Value | Description |
|---|---|
| `DRAFT` |  |
| `ACTIVE` |  |
| `DISABLED` |  |

### EntityStatusFilter

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `DRAFT` |  |
| `DISABLED` |  |

### ExistingCustomerWebACLResolution

- Kind: enum

| Value | Description |
|---|---|
| `RETROFIT` |  |
| `OVERRIDE_ASSOCIATION` |  |
| `NO_REMEDIATION` |  |

### FirewallSyncReason

- Kind: union
- Describes why a firewall is out of sync. Exactly one of `missingFirewall`, `invalidFirewall`, or `invalidResource` contains a value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `missingFirewall` | string | no |  | Indicates that an expected firewall is missing. The value describes the missing firewall. |
| `invalidFirewall` | [InvalidFirewallReasons](shapes-1.md#invalidfirewallreasons) | no |  | Details about a firewall whose configuration does not match the intended configuration. |
| `invalidResource` | map<[ScopeResourceType](shapes-1.md#scoperesourcetype), list<[InvalidResourceIssue](shapes-1.md#invalidresourceissue)>> | no | length ..10 | A map of related resources whose configuration does not match the intended configuration, grouped by resource type. Each entry lists the resources of that type that are out of sync. For example, subnets whose connectivity type differs from the connectivity type that the policy specifies. |

### IgwFirewallConfig

- Kind: structure
- Policy configuration settings for Network Firewall automated internet firewall policies.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `defaultSubnetConnectivity` | [DefaultSubnetConnectivity](shapes-1.md#defaultsubnetconnectivity) | no |  | The default internet connectivity treatment that AWS Network Security Manager applies to subnets in scope, unless a subnet connectivity override applies. Required for Network Firewall automated internet firewall policies. Valid values:<br>- `flexible` – Sets the connectivity for each network interface in the subnet based on whether it is associated with a public IP address. A network interface with a public IP address gets bidirectional internet connectivity. A network interface without a public IP address gets outbound-only connectivity. All traffic is inspected against your firewall rules.<br>- `bidirectional` – Provides bidirectional internet connectivity to every network interface that has a public IP association. Any network interface without a public IP cannot communicate with the internet unless a NAT device is explicitly inserted in the path. All inbound and outbound traffic is inspected against your firewall rules.<br>- `outbound-only` – Provides egress-only connectivity for all network interfaces in the subnet. All outbound traffic and inbound responses are inspected against your firewall rules. Unsolicited inbound connections are dropped. For IPv4 traffic, the Network Firewall automated internet firewall performs NAT. |
| `subnetConnectivityOverrides` | list<[SubnetConnectivityOverride](shapes-1.md#subnetconnectivityoverride)> | no | length ..4 | An ordered list of overrides that apply a different connectivity treatment to the subnets that a scope selects. When a subnet matches more than one override, the first matching override in the list applies. You can specify at most one override for each connectivity type. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- The request processing failed because of an internal error in the service. This is a retryable error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### InvalidFirewallReasons

- Kind: structure
- Details about the ways in which a firewall's configuration differs from the intended configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `incorrectSingleValueConfigurations` | list<[ConfigurationIssue](shapes-1.md#configurationissue)> | no | length ..100 | Single-value configuration settings whose values do not match the expected values. |
| `missingAppendableConfigurationValues` | list<[ConfigurationIssue](shapes-1.md#configurationissue)> | no | length ..100 | Appendable configuration values that are expected but missing. |
| `unexpectedAppendableConfigurationValues` | list<[ConfigurationIssue](shapes-1.md#configurationissue)> | no | length ..100 | Appendable configuration values that are present but not expected. |
| `incorrectAppendableConfigurationOrder` | list<[ConfigurationIssue](shapes-1.md#configurationissue)> | no | length ..100 | Appendable configuration values that are present but in the wrong order. |
| `missingMergeableConfigurationValues` | list<[ConfigurationIssue](shapes-1.md#configurationissue)> | no | length ..100 | Mergeable configuration values that are expected but missing. |
| `unexpectedMergeableConfigurationValues` | list<[ConfigurationIssue](shapes-1.md#configurationissue)> | no | length ..100 | Mergeable configuration values that are present but not expected. |

### InvalidResourceIssue

- Kind: structure
- Describes a single related resource whose configuration does not match the intended configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceId` | string | no |  | The identifier of the resource, such as a subnet ARN. |
| `expectedValue` | string | no |  | The attribute value that the policy configuration requires, such as the connectivity type for a subnet. |
| `actualValue` | string | no |  | The current attribute value on the resource. |

### IpAddressType

- Kind: enum

| Value | Description |
|---|---|
| `ipv4` |  |
| `dualstack` |  |
| `dualstack-without-public-ipv4` |  |

### NotVisibleMarker

- Kind: structure
- Indicates that details are not visible because of cross-account restrictions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `reason` | string | yes |  | The reason the details are not visible. |

### OrganizationalUnitReference

- Kind: structure
- A reference to an AWS Organizations organizational unit (OU), with optional display metadata.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ouId` | string | yes | length 16..68; pattern `^(ou-[0-9a-z]{4,32}-[a-z0-9]{8,32})$` | The ID of the AWS Organizations organizational unit (OU). |
| `name` | string | no |  | The display name of the organizational unit. |

### OutOfSyncReasonsView

- Kind: union
- The out-of-sync reasons for a resource, or a marker indicating that the details are not visible. Exactly one member is set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `reasons` | map<[PolicyFirewallType](shapes-1.md#policyfirewalltype), [FirewallSyncReason](shapes-1.md#firewallsyncreason)> | no | length ..10 | The out-of-sync reasons, keyed by firewall type. |
| `notVisible` | [NotVisibleMarker](shapes-1.md#notvisiblemarker) | no |  | Indicates that the details are not visible because of cross-account restrictions. |

### PolicyConfiguration

- Kind: structure
- Configuration settings that control a policy's behavior.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `remediationEnabled` | boolean | yes | model default `false` | Specifies whether AWS Network Security Manager automatically remediates noncompliant resources. Default: `false`. |
| `resourcesCleanUp` | boolean | yes | model default `false` | Specifies whether AWS Network Security Manager automatically removes the resources it created when they are no longer needed. This member is required, and the only supported value is `true`. |
| `wafConfig` | [WafConfig](shapes-1.md#wafconfig) | no |  | AWS WAF-specific policy settings. This is populated only for AWS WAF policies. |
| `igwFirewallConfig` | [IgwFirewallConfig](shapes-1.md#igwfirewallconfig) | no |  | Policy settings for Network Firewall automated internet firewall policies. Specify these settings only for this policy type. |

### PolicyFirewallType

- Kind: enum

| Value | Description |
|---|---|
| `WAF` |  |
| `SHIELD_ADVANCED` |  |
| `IGW_FIREWALL` |  |

### PolicyReference

- Kind: structure
- A reference to a policy in a create or update request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyIdentifier` | string | yes | length 1..1010 | The identifier of the policy. This is the policy's Amazon Resource Name (ARN), optionally version-qualified to pin a specific published version. |

### PolicySummary

- Kind: structure
- Summary information about a policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyId` | string | yes | length 1..64; pattern `^[a-z0-9]{1,64}$` | The service-generated id of the policy. |
| `policyArn` | string | yes | length 20..1010; pattern `^arn(:[a-z0-9]+([.-][a-z0-9]+)*){2}(:([a-z0-9]+([.-][a-z0-9]+)*)?){2}:(.+)$` | The Amazon Resource Name (ARN) of the policy. |
| `policyName` | string | no | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9 _.:/=+\-@]*$` | The name of the policy. |
| `status` | [EntityStatus](shapes-1.md#entitystatus) | no |  | The current status of the resource: `DRAFT` (unpublished, editable) or `ACTIVE` (published, in use). |
| `version` | string | no | length 1..10; pattern `^[1-9][0-9]*$` | The version of the resource. |
| `hasPublishedVersion` | boolean | no |  | Specifies whether a published version of the resource exists. |
| `firewallType` | [PolicyFirewallType](shapes-1.md#policyfirewalltype) | no |  | The firewall type associated with the resource. |
| `priority` | integer | no | range 1.. | The priority of the resource. A lower number indicates a higher priority. |
| `updatedAt` | timestamp | no |  | The time when the resource was last updated. For a snapshot, this is the time when the snapshot was created. |

### RemediationIssueDetails

- Kind: structure
- Details about a remediation issue for a firewall type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `issueType` | string | no |  | The type of remediation issue. |
| `message` | string | no |  | A human-readable description of the remediation issue. |
| `correctiveAction` | string | no |  | A recommended action for resolving the remediation issue. |

### RemediationIssuesView

- Kind: union
- Remediation issue details for a resource, or a marker indicating that the details are not visible. Exactly one member is set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `issues` | map<[PolicyFirewallType](shapes-1.md#policyfirewalltype), [RemediationIssueDetails](shapes-1.md#remediationissuedetails)> | no | length ..10 | The remediation issues, keyed by firewall type. |
| `notVisible` | [NotVisibleMarker](shapes-1.md#notvisiblemarker) | no |  | Indicates that the details are not visible because of cross-account restrictions. |

### ResourceAssociation

- Kind: structure
- Describes an association between a resource and another entity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 20..1010; pattern `^arn(:[a-z0-9]+([.-][a-z0-9]+)*){2}(:([a-z0-9]+([.-][a-z0-9]+)*)?){2}:(.+)$` | The ARN of the associated resource. |
| `resourceType` | [ServiceResourceType](shapes-1.md#serviceresourcetype) | yes |  | The type of the associated resource, such as `Policy`, `Template`, or `Deployment`. |

### ResourceCoverageSummary

- Kind: structure
- Describes how an AWS Network Security Manager entity covers a protected resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | no | length 20..1010; pattern `^arn(:[a-z0-9]+([.-][a-z0-9]+)*){2}(:([a-z0-9]+([.-][a-z0-9]+)*)?){2}:(.+)$` | The Amazon Resource Name (ARN) of the protected resource. |
| `entityType` | [ServiceResourceType](shapes-1.md#serviceresourcetype) | no |  | The type of the entity that covers the resource, such as `Policy`. |
| `entityArn` | string | no | length 20..1010; pattern `^arn(:[a-z0-9]+([.-][a-z0-9]+)*){2}(:([a-z0-9]+([.-][a-z0-9]+)*)?){2}:(.+)$` | The Amazon Resource Name (ARN) of the entity that covers the resource. |
| `resourceOwnerAccountId` | string | no | length 12..12; pattern `^(?:[0-9]{12})$` | The AWS account ID that owns the protected resource. This can differ from the account that owns the entity. |
| `resourceType` | [ScopeResourceType](shapes-1.md#scoperesourcetype) | no |  | The type of the protected resource, in AWS CloudFormation format. |
| `firewallType` | [PolicyFirewallType](shapes-1.md#policyfirewalltype) | no |  | The firewall type of the policy that covers the resource. This is present when `entityType` is `Policy`. |
| `coverageStatus` | [CoverageStatus](shapes-1.md#coveragestatus) | no |  | Specifies whether the entity contributes to the effective configuration of the resource for its firewall type. For firewall types that combine policies, such as AWS WAF and AWS Shield Advanced, every policy that covers the resource is `IN_EFFECT`. For firewall types that apply a single policy, only the highest-priority policy is `IN_EFFECT` and the others are `SUPERSEDED`. |
| `deploymentArns` | list<string> | no | length ..100 | The Amazon Resource Names (ARNs) of the deployments through which the entity covers the resource. |
| `updatedAt` | timestamp | no |  | The time when AWS Network Security Manager last evaluated the coverage. |

### ResourceCriteria

- Kind: union
- A leaf condition that matches resources by tag or by resource-type-specific configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | no | length ..100 | Tag key-value pairs used to match resources. |
| `albConfig` | [AlbConfiguration](shapes-1.md#albconfiguration) | no |  | Filter criteria specific to Application Load Balancers. |

### ResourceLogicalExpression

- Kind: union
- A logical expression that selects resources. Exactly one of `criteria`, `and`, `or`, or `not` is set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `criteria` | [ResourceCriteria](shapes-1.md#resourcecriteria) | no |  | A leaf condition that matches resources by tag or by resource-type-specific configuration. |
| `and` | list<[ResourceLogicalExpression](shapes-1.md#resourcelogicalexpression)> | no | length ..20 | A list of subexpressions that must all match. |
| `or` | list<[ResourceLogicalExpression](shapes-1.md#resourcelogicalexpression)> | no | length ..20 | A list of subexpressions of which at least one must match. |
| `not` | [ResourceLogicalExpression](shapes-1.md#resourcelogicalexpression) | no |  | A subexpression that must not match. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified resource was not found. Verify that the resource identifier is correct and that the resource exists, then try your request again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceId` | string | no |  | The ID of the resource that could not be found. |
| `resourceType` | string | no |  | The type of the resource that could not be found. |

### ResourceScope

- Kind: structure
- Defines which resources of a given type are in scope. Exactly one of `includeAll`, `include`, or `exclude` is set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `includeAll` | boolean | no |  | Includes all resources of the resource type. |
| `include` | [ResourceSet](shapes-1.md#resourceset) | no |  | Includes the resources that match the specified criteria or explicit ARNs. |
| `exclude` | [ResourceSet](shapes-1.md#resourceset) | no |  | Excludes the resources that match the specified criteria or explicit ARNs. |

### ResourceSet

- Kind: structure
- A set of resources defined by explicit ARNs, a logical expression, or both.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `explicitArns` | list<string> | no | length ..100 | An explicit list of resource ARNs. |
| `expression` | [ResourceLogicalExpression](shapes-1.md#resourcelogicalexpression) | no |  | A logical expression that selects resources by combining criteria with AND, OR, and NOT operators. |

### ResourceSynchronizationStatusSummary

- Kind: structure
- The synchronization status of a resource covered by a deployment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `synchronizationStatus` | [SynchronizationStatus](shapes-1.md#synchronizationstatus) | yes |  | The synchronization status of the resource, such as `IN_SYNC` or `OUT_OF_SYNC`. |
| `accountId` | string | yes | length 12..12; pattern `^(?:[0-9]{12})$` | The AWS account ID that owns the resource. |
| `resourceArn` | string | yes | length 20..1010; pattern `^arn(:[a-z0-9]+([.-][a-z0-9]+)*){2}(:([a-z0-9]+([.-][a-z0-9]+)*)?){2}:(.+)$` | The ARN of the resource whose synchronization status is reported. |
| `deploymentArn` | string | no | length 20..1010; pattern `^arn(:[a-z0-9]+([.-][a-z0-9]+)*){2}(:([a-z0-9]+([.-][a-z0-9]+)*)?){2}:(.+)$` | The ARN of the deployment that the synchronization status is associated with. This is absent for aggregate (cross-deployment) statuses. |
| `resourceType` | [ResourceType](shapes-1.md#resourcetype) | no |  | The type of the resource, in AWS CloudFormation format. |
| `updatedAt` | timestamp | yes |  | The time when the resource was last updated. |
| `outOfSyncReasons` | [OutOfSyncReasonsView](shapes-1.md#outofsyncreasonsview) | no |  | The reasons the resource is out of sync, keyed by firewall type. This is null when the resource is in sync. |
| `remediationIssues` | [RemediationIssuesView](shapes-1.md#remediationissuesview) | no |  | Details about remediation issues, keyed by firewall type. This is null when there are no remediation issues. |
| `evaluatedAt` | timestamp | no |  | The time when the synchronization status was last evaluated. |

### ResourceType

- Kind: enum

| Value | Description |
|---|---|
| `AWS::ApiGateway::Stage` |  |
| `AWS::CloudFront::Distribution` |  |
| `AWS::EC2::EIP` |  |
| `AWS::ElasticLoadBalancingV2::LoadBalancer::application` |  |
| `AWS::ElasticLoadBalancing::LoadBalancer` |  |
| `AWS::WAFv2::WebACL` |  |
| `AWS::Shield::Protection` |  |
| `AWS::ShieldRegional::Protection` |  |
| `AWS::EC2::VPC` |  |

### RuleFirewallType

- Kind: enum

| Value | Description |
|---|---|
| `WAF` |  |
| `IGW_FIREWALL` |  |

### RuleReference

- Kind: structure
- A reference to a rule in a create or update request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ruleIdentifier` | string | yes | length 1..1010 | The identifier of the rule. This is the rule's Amazon Resource Name (ARN). |

### RuleSummary

- Kind: structure
- Summary information about a rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ruleId` | string | yes | length 1..64; pattern `^[a-z0-9]{1,64}$` | The service-generated id of the rule. |
| `ruleArn` | string | yes | length 20..1010; pattern `^arn(:[a-z0-9]+([.-][a-z0-9]+)*){2}(:([a-z0-9]+([.-][a-z0-9]+)*)?){2}:(.+)$` | The Amazon Resource Name (ARN) of the rule. |
| `ruleName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9 _.:/=+\-@]*$` | The name of the rule. |
| `firewallType` | [RuleFirewallType](shapes-1.md#rulefirewalltype) | no |  | The firewall type associated with the resource. |
| `ruleType` | [RuleType](shapes-1.md#ruletype) | no |  | The type of the rule. `CONFIGURATION` rules contain firewall settings, and `INSPECTION` rules contain rule groups. |
| `status` | [EntityStatus](shapes-1.md#entitystatus) | no |  | The current status of the resource: `DRAFT` (unpublished, editable) or `ACTIVE` (published, in use). |
| `version` | string | no | length 1..10; pattern `^[1-9][0-9]*$` | The version of the resource. |
| `hasPublishedVersion` | boolean | no |  | Specifies whether a published version of the resource exists. |
| `updatedAt` | timestamp | no |  | The time when the resource was last updated. For a snapshot, this is the time when the snapshot was created. |

### RuleType

- Kind: enum

| Value | Description |
|---|---|
| `CONFIGURATION` |  |
| `INSPECTION` |  |

### Scheme

- Kind: enum

| Value | Description |
|---|---|
| `internet-facing` |  |
| `internal` |  |

### ScopeConfiguration

- Kind: structure
- Defines which accounts and resources are in scope.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountFilter` | [AccountFilter](shapes-1.md#accountfilter) | no |  | The account filter that determines which accounts are in scope. When set, exactly one of `includeAll`, `include`, or `exclude` is set.<br>Organization administrators must include an account filter in every scope configuration. Single-account administrators must omit it: a scope without an account filter applies only to the administrator's own account. The presence of an account filter is fixed when the scope is created: an update can't add an account filter to a scope that was created without one, or remove the account filter from a scope that was created with one. |
| `resourceScopes` | map<[ScopeResourceType](shapes-1.md#scoperesourcetype), [ResourceScope](shapes-1.md#resourcescope)> | yes | length ..20 | The resource-level scoping configuration, keyed by resource type, that defines which resources within the selected accounts are in scope. |

### ScopeReference

- Kind: structure
- A reference to a scope in a create or update request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scopeIdentifier` | string | yes | length 1..1010 | The identifier of the scope. This is the scope's Amazon Resource Name (ARN). |

### ScopeResourceType

- Kind: enum

| Value | Description |
|---|---|
| `AWS::ApiGateway::Stage` |  |
| `AWS::CloudFront::Distribution` |  |
| `AWS::EC2::EIP` |  |
| `AWS::ElasticLoadBalancingV2::LoadBalancer::application` |  |
| `AWS::ElasticLoadBalancing::LoadBalancer` |  |
| `AWS::EC2::VPC` |  |
| `AWS::EC2::Subnet` |  |

### ScopeSummary

- Kind: structure
- Summary information about a scope.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scopeId` | string | yes | length 1..64; pattern `^[a-z0-9]{1,64}$` | The service-generated id of the scope. |
| `scopeArn` | string | yes | length 20..1010; pattern `^arn(:[a-z0-9]+([.-][a-z0-9]+)*){2}(:([a-z0-9]+([.-][a-z0-9]+)*)?){2}:(.+)$` | The Amazon Resource Name (ARN) of the scope. |
| `scopeName` | string | no | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9 _.:/=+\-@]*$` | The name of the scope. |
| `specializedScopeType` | [SpecializedScopeType](shapes-1.md#specializedscopetype) | no |  | The specialized type of the scope, if the scope is built for one specific purpose. A scope with no `specializedScopeType` is a standard scope that you can associate with a deployment. A specialized scope can be used only for the purpose that its type defines and can't be associated with a deployment. This value is set when the scope is created and can't be changed. |
| `status` | [EntityStatus](shapes-1.md#entitystatus) | no |  | The current status of the resource: `DRAFT` (unpublished, editable), `ACTIVE` (published, in use), or `DISABLED` (deactivated; changes cannot be published until the resource is re-enabled). |
| `version` | string | no | length 1..10; pattern `^[1-9][0-9]*$` | The version of the resource. |
| `hasPublishedVersion` | boolean | no |  | Specifies whether a published version of the resource exists. |
| `updatedAt` | timestamp | no |  | The time when the resource was last updated. For a snapshot, this is the time when the snapshot was created. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- The request would exceed a service quota.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `quotaCode` | string | no |  | The code that identifies the service quota that was exceeded. |
| `serviceCode` | string | no |  | The code for the AWS service that owns the quota that was exceeded. |
| `resourceId` | string | no |  | The ID of the resource associated with the quota that was exceeded. |
| `resourceType` | string | no |  | The type of the resource associated with the quota that was exceeded. |

### ServiceResourceType

- Kind: enum

| Value | Description |
|---|---|
| `Rule` |  |
| `Template` |  |
| `Policy` |  |
| `Deployment` |  |
| `Scope` |  |

### ServiceUnavailableException

- Kind: structure (error, server, HTTP 503)
- The service is temporarily unavailable. This is a retryable error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `retryAfterSeconds` | integer | no |  | The number of seconds to wait before retrying the request. |

### SpecializedScopeType

- Kind: enum

| Value | Description |
|---|---|
| `IGW_FIREWALL_SUBNET_CONNECTIVITY_OVERRIDE` |  |

### SubnetConnectivity

- Kind: enum

| Value | Description |
|---|---|
| `flexible` |  |
| `bidirectional` |  |
| `outbound-only` |  |
| `exclude` |  |

### SubnetConnectivityOverride

- Kind: structure
- An override that applies a connectivity treatment to the subnets that a scope selects, instead of the policy's `defaultSubnetConnectivity`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `connectivityType` | [SubnetConnectivity](shapes-1.md#subnetconnectivity) | yes |  | The connectivity treatment to apply to the selected subnets. You select both the override value as well as the subnets they apply to. The Network Firewall automated internet firewall applies the override value to the specified subnets, and applies the default connectivity to the rest of the subnets. Valid values:<br>- `flexible` – Sets the connectivity for each network interface in the subnet based on whether it is associated with a public IP address. A network interface with a public IP address gets bidirectional internet connectivity. A network interface without a public IP address gets outbound-only connectivity. All traffic is inspected against your firewall rules.<br>- `bidirectional` – Provides bidirectional internet connectivity to every network interface that has a public IP association. Any network interface without a public IP cannot communicate with the internet unless a NAT device is explicitly inserted in the path. All inbound and outbound traffic is inspected against your firewall rules.<br>- `outbound-only` – Provides egress-only connectivity for all network interfaces in the subnet. All outbound traffic and inbound responses are inspected against your firewall rules. Unsolicited inbound connections are dropped. For IPv4 traffic, the Network Firewall automated internet firewall performs NAT.<br>- `exclude` – The Network Firewall automated internet firewall doesn't inspect traffic for the selected subnets. The subnets bypass the firewall entirely, and their traffic passes directly through the internet gateway. You can specify this value only in an override, not as the `defaultSubnetConnectivity`. |
| `scopes` | list<string> | yes | length ..1 | A list that contains the Amazon Resource Name (ARN) of the scope that selects the subnets to override. The list must contain exactly one scope ARN. The deployment determines which accounts are in scope, and the referenced scope selects subnets within those accounts. |

### SynchronizationStatus

- Kind: enum

| Value | Description |
|---|---|
| `IN_SYNC` |  |
| `OUT_OF_SYNC` |  |
| `NOT_APPLICABLE` |  |

### TagPolicyViolationException

- Kind: structure (error, client, HTTP 400)
- The request violates a tag policy that is in effect for the account or organization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### TemplateFirewallType

- Kind: enum

| Value | Description |
|---|---|
| `WAF` |  |
| `IGW_FIREWALL` |  |

### TemplateOrRuleReference

- Kind: union
- A reference to either a template or a rule in a create or update request. Set exactly one of `templateIdentifier` or `ruleIdentifier`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `templateIdentifier` | string | no | length 1..1010 | The identifier of the template. This is the template's Amazon Resource Name (ARN). |
| `ruleIdentifier` | string | no | length 1..1010 | The identifier of the rule. This is the rule's Amazon Resource Name (ARN). |

### TemplateOwner

- Kind: enum

| Value | Description |
|---|---|
| `CUSTOMER` |  |
| `AWS` |  |

### TemplateSummary

- Kind: structure
- Summary information about a template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `templateId` | string | yes | length 1..64; pattern `^[a-z0-9]{1,64}$` | The service-generated id of the template. |
| `templateArn` | string | yes | length 20..1010; pattern `^arn(:[a-z0-9]+([.-][a-z0-9]+)*){2}(:([a-z0-9]+([.-][a-z0-9]+)*)?){2}:(.+)$` | The Amazon Resource Name (ARN) of the template. |
| `templateName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9 _.:/=+\-@]*$` | The name of the template. |
| `templateOwner` | [TemplateOwner](shapes-1.md#templateowner) | no |  | The owner of the template. Valid values:<br>- `CUSTOMER` – The template is in your account.<br>- `AWS` – The template is an AWS managed template. |
| `status` | [EntityStatus](shapes-1.md#entitystatus) | no |  | The current status of the resource: `DRAFT` (unpublished, editable) or `ACTIVE` (published, in use). |
| `version` | string | no | length 1..10; pattern `^[1-9][0-9]*$` | The version of the resource. |
| `hasPublishedVersion` | boolean | no |  | Specifies whether a published version of the resource exists. |
| `firewallType` | [TemplateFirewallType](shapes-1.md#templatefirewalltype) | no |  | The firewall type associated with the resource. |
| `updatedAt` | timestamp | no |  | The time when the resource was last updated. For a snapshot, this is the time when the snapshot was created. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied because of request throttling. Reduce your request rate and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `retryAfterSeconds` | integer | no |  | The number of seconds to wait before retrying the request. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The request failed validation. For details, see the `reason` and `fieldList` members of the response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `reason` | [ValidationExceptionReason](shapes-1.md#validationexceptionreason) | no |  | The reason that the request failed validation. |
| `fieldList` | list<[ValidationExceptionField](shapes-1.md#validationexceptionfield)> | no | length ..100 | The list of request fields that failed validation, if any. |

### ValidationExceptionField

- Kind: structure
- Describes a single request field that failed validation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name of the field that failed validation. |
| `message` | string | yes |  | A message describing the validation error for the field. |

### ValidationExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `ACCOUNT_NOT_ONBOARDED` |  |
| `FIELD_VALIDATION_FAILED` |  |
| `OTHER` |  |

### WAFConfigDataType

- Kind: enum

| Value | Description |
|---|---|
| `DefaultAction` |  |
| `VisibilityConfig` |  |
| `CaptchaConfig` |  |
| `ChallengeConfig` |  |
| `CustomResponseBodies` |  |
| `LoggingConfiguration` |  |
| `DataProtectionConfig` |  |
| `AssociationConfig` |  |
| `OnSourceDDoSProtectionConfig` |  |
| `TokenDomains` |  |

### WAFConflictResolutionOptions

- Kind: enum

| Value | Description |
|---|---|
| `MERGE_WHERE_APPLICABLE` |  |

### WafConfig

- Kind: structure
- AWS WAF-specific policy configuration settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `existingCustomerWebACLResolution` | [ExistingCustomerWebACLResolution](shapes-1.md#existingcustomerwebaclresolution) | yes |  | Determines how AWS Network Security Manager handles remediation when a resource already has a customer-created web ACL. Required for AWS WAF policies. |
| `conflictResolution` | [WAFConflictResolutionOptions](shapes-1.md#wafconflictresolutionoptions) | yes |  | The conflict-resolution strategy for AWS WAF policies. Required for AWS WAF policies. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/network-security-manager/service/2025-10-30/network-security-manager-2025-10-30.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
