---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/network-security-manager/service/2025-10-30/network-security-manager-2025-10-30.json
---

# AWS Network Security Manager Customer API operations (network-security-manager) (part 1/2)

## Signature / Usage

Operations of `network-security-manager` (sdkId `Network Security Manager`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `CreateDeployment`

- Creates a deployment. A deployment applies one or more policies to the accounts and resources selected by a scope. Use `isPublished` to create the deployment in published (`ACTIVE`) or draft (`DRAFT`) state. The response includes coverage information and any warnings about the deployment.
- HTTP: `POST /deployments` (success 201)
- CLI: `aws network-security-manager create-deployment`
- boto3: `create_deployment` (client `network-security-manager`)
- IAM actions: `network-security-manager:CreateDeployment`, `network-security-manager:TagResource`
- Idempotent

Request (`CreateDeploymentInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientToken` | string | body | no | length 1..64; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive token that you provide to ensure that the operation completes no more than one time. If you retry a request with the same client token and the same parameters, the service returns the result of the original successful request. |
| `deploymentName` | string | body | yes | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9 _.:/=+\-@]*$` | The name of the deployment. |
| `deploymentDescription` | string | body | no | length ..256; pattern `^[a-zA-Z0-9 _.:/=+\-@]*$` | A description of the deployment. |
| `deploymentConfiguration` | [DeploymentConfiguration](shapes-1.md#deploymentconfiguration) | body | yes |  | The configuration settings for the deployment. |
| `associatedPolicyList` | list<[PolicyReference](shapes-1.md#policyreference)> | body | yes | length 1..2 | The policies associated with the deployment. |
| `associatedScopeList` | list<[ScopeReference](shapes-1.md#scopereference)> | body | yes | length 1..1 | The scope associated with the deployment. A deployment has exactly one scope. |
| `isPublished` | boolean | body | no | model default `true` | Specifies whether to publish the resource. When `true`, the resource is saved in published (`ACTIVE`) state. When `false`, it is saved as a draft (`DRAFT`). Default: `true`. |
| `tags` | map<string, string> | body | no | length ..200 | The tags to add to the resource when it is created. |

Response (`CreateDeploymentOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `deploymentId` | string | body | length 1..64; pattern `^[a-z0-9]{1,64}$` | The service-generated id of the deployment. |
| `deploymentArn` | string | body | length 20..1010; pattern `^arn(:[a-z0-9]+([.-][a-z0-9]+)*){2}(:([a-z0-9]+([.-][a-z0-9]+)*)?){2}:(.+)$` | The Amazon Resource Name (ARN) of the deployment. |
| `deploymentName` | string | body | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9 _.:/=+\-@]*$` | The name of the deployment. |
| `deploymentDescription` | string | body | length ..256; pattern `^[a-zA-Z0-9 _.:/=+\-@]*$` | A description of the deployment. |
| `status` | [EntityStatus](shapes-1.md#entitystatus) | body |  | The current status of the resource: `DRAFT` (unpublished, editable) or `ACTIVE` (published, in use). |
| `deploymentConfiguration` | [DeploymentConfiguration](shapes-1.md#deploymentconfiguration) | body |  | The configuration settings for the deployment. |
| `associatedPolicyList` | list<[AssociatedPolicy](shapes-1.md#associatedpolicy)> | body | length 1..2 | The policies associated with the deployment. |
| `associatedScopeList` | list<[AssociatedScope](shapes-1.md#associatedscope)> | body | length 1..1 | The scope associated with the deployment. A deployment has exactly one scope. |
| `version` | string | body | length 1..10; pattern `^[1-9][0-9]*$` | The version of the resource. |
| `updateToken` | string | body | length 36..36; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | A token used for optimistic concurrency control. Each read and write returns an `updateToken`. Provide the most recent value on your next update to detect and prevent conflicting concurrent modifications. |
| `isSnapshot` | boolean | body |  | Specifies whether the resource is a snapshot of a published version. |
| `hasPublishedVersion` | boolean | body |  | Specifies whether a published version of the resource exists. |
| `deploymentCoverage` | list<[DeploymentCoverageEntry](shapes-1.md#deploymentcoverageentry)> | body | length ..10 | The coverage information for the deployment. For each firewall type, it shows which policies have that firewall type and which in-scope resource types the firewall type protects. |
| `warnings` | list<[DeploymentWarningEntry](shapes-1.md#deploymentwarningentry)> | body | length ..100 | Warnings about potential issues, such as a policy that has no applicable resources in the deployment's scope. |
| `updatedAt` | timestamp | body |  | The time when the resource was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TagPolicyViolationException`](shapes-1.md#tagpolicyviolationexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateDeploymentSnapshot`

- Creates a snapshot of the current published version of the specified deployment.
- HTTP: `POST /deployments/{deploymentIdentifier}/snapshots` (success 201)
- CLI: `aws network-security-manager create-deployment-snapshot`
- boto3: `create_deployment_snapshot` (client `network-security-manager`)
- IAM actions: `network-security-manager:CreateDeploymentSnapshot`, `network-security-manager:TagResource`
- Idempotent

Request (`CreateDeploymentSnapshotInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `deploymentIdentifier` | string | uri | yes | length 1..1010 | The identifier of the deployment. This is the deployment's Amazon Resource Name (ARN). |
| `clientToken` | string | body | no | length 1..64; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive token that you provide to ensure that the operation completes no more than one time. If you retry a request with the same client token and the same parameters, the service returns the result of the original successful request. |
| `tags` | map<string, string> | body | no | length ..200 | The tags to add to the snapshot when it is created. |

Response (`CreateDeploymentSnapshotOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `deploymentId` | string | body | length 1..64; pattern `^[a-z0-9]{1,64}$` | The service-generated id of the deployment. |
| `deploymentArn` | string | body | length 20..1010; pattern `^arn(:[a-z0-9]+([.-][a-z0-9]+)*){2}(:([a-z0-9]+([.-][a-z0-9]+)*)?){2}:(.+)$` | The Amazon Resource Name (ARN) of the deployment. |
| `deploymentName` | string | body | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9 _.:/=+\-@]*$` | The name of the deployment. |
| `deploymentDescription` | string | body | length ..256; pattern `^[a-zA-Z0-9 _.:/=+\-@]*$` | A description of the deployment. |
| `status` | [EntityStatus](shapes-1.md#entitystatus) | body |  | The current status of the resource: `DRAFT` (unpublished, editable) or `ACTIVE` (published, in use). |
| `deploymentConfiguration` | [DeploymentConfiguration](shapes-1.md#deploymentconfiguration) | body |  | The configuration settings for the deployment. |
| `associatedPolicyList` | list<[AssociatedPolicy](shapes-1.md#associatedpolicy)> | body | length 1..2 | The policies associated with the deployment. |
| `associatedScopeList` | list<[AssociatedScope](shapes-1.md#associatedscope)> | body | length 1..1 | The scope associated with the deployment. A deployment has exactly one scope. |
| `version` | string | body | length 1..10; pattern `^[1-9][0-9]*$` | The version of the resource. |
| `updateToken` | string | body | length 36..36; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | A token used for optimistic concurrency control. Each read and write returns an `updateToken`. Provide the most recent value on your next update to detect and prevent conflicting concurrent modifications. |
| `isSnapshot` | boolean | body |  | Specifies whether the resource is a snapshot of a published version. |
| `hasPublishedVersion` | boolean | body |  | Specifies whether a published version of the resource exists. |
| `updatedAt` | timestamp | body |  | The time when the snapshot was created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`TagPolicyViolationException`](shapes-1.md#tagpolicyviolationexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreatePolicy`

- Creates a policy. A policy combines templates and rules with enforcement settings for a firewall type, such as AWS WAF or AWS Shield Advanced. Use `isPublished` to create the policy in published (`ACTIVE`) or draft (`DRAFT`) state.
- HTTP: `POST /policies` (success 201)
- CLI: `aws network-security-manager create-policy`
- boto3: `create_policy` (client `network-security-manager`)
- IAM actions: `network-security-manager:CreatePolicy`, `network-security-manager:TagResource`
- Idempotent

Request (`CreatePolicyInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientToken` | string | body | no | length 1..64; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive token that you provide to ensure that the operation completes no more than one time. If you retry a request with the same client token and the same parameters, the service returns the result of the original successful request. |
| `policyName` | string | body | yes | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9 _.:/=+\-@]*$` | The name of the policy. |
| `policyDescription` | string | body | no | length ..256; pattern `^[a-zA-Z0-9 _.:/=+\-@]*$` | A description of the policy. |
| `priority` | integer | body | yes | range 1.. | The priority of the resource. A lower number indicates a higher priority. |
| `associatedTemplateAndRuleList` | list<[TemplateOrRuleReference](shapes-1.md#templateorrulereference)> | body | no | length 0..100 | The templates and rules to associate with the policy. For AWS WAF policies, specify 1 to 100 templates or rules, of which at most 2 can be templates. For AWS Shield Advanced policies, this list must be empty. |
| `firewallType` | [PolicyFirewallType](shapes-1.md#policyfirewalltype) | body | yes |  | The firewall type associated with the resource. |
| `policyConfiguration` | [PolicyConfiguration](shapes-1.md#policyconfiguration) | body | yes |  | The configuration settings that control the policy's behavior, including remediation and firewall-type-specific settings. |
| `isPublished` | boolean | body | no | model default `true` | Specifies whether to publish the resource. When `true`, the resource is saved in published (`ACTIVE`) state. When `false`, it is saved as a draft (`DRAFT`). Default: `true`. |
| `tags` | map<string, string> | body | no | length ..200 | The tags to add to the resource when it is created. |

Response (`CreatePolicyOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policyId` | string | body | length 1..64; pattern `^[a-z0-9]{1,64}$` | The service-generated id of the policy. |
| `policyArn` | string | body | length 20..1010; pattern `^arn(:[a-z0-9]+([.-][a-z0-9]+)*){2}(:([a-z0-9]+([.-][a-z0-9]+)*)?){2}:(.+)$` | The Amazon Resource Name (ARN) of the policy. |
| `policyName` | string | body | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9 _.:/=+\-@]*$` | The name of the policy. |
| `policyDescription` | string | body | length ..256; pattern `^[a-zA-Z0-9 _.:/=+\-@]*$` | A description of the policy. |
| `status` | [EntityStatus](shapes-1.md#entitystatus) | body |  | The current status of the resource: `DRAFT` (unpublished, editable) or `ACTIVE` (published, in use). |
| `priority` | integer | body | range 1.. | The priority of the resource. A lower number indicates a higher priority. |
| `associatedTemplateAndRuleList` | list<[AssociatedTemplateOrRule](shapes-1.md#associatedtemplateorrule)> | body | length 0..100 | The templates and rules associated with the policy. For AWS WAF policies, this list contains 1 to 100 templates or rules, of which at most 2 can be templates. For AWS Shield Advanced policies, this list is empty. |
| `version` | string | body | length 1..10; pattern `^[1-9][0-9]*$` | The version of the resource. |
| `updateToken` | string | body | length 36..36; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | A token used for optimistic concurrency control. Each read and write returns an `updateToken`. Provide the most recent value on your next update to detect and prevent conflicting concurrent modifications. |
| `isSnapshot` | boolean | body |  | Specifies whether the resource is a snapshot of a published version. |
| `hasPublishedVersion` | boolean | body |  | Specifies whether a published version of the resource exists. |
| `firewallType` | [PolicyFirewallType](shapes-1.md#policyfirewalltype) | body |  | The firewall type associated with the resource. |
| `policyConfiguration` | [PolicyConfiguration](shapes-1.md#policyconfiguration) | body |  | The configuration settings that control the policy's behavior, including remediation and firewall-type-specific settings. |
| `updatedAt` | timestamp | body |  | The time when the resource was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TagPolicyViolationException`](shapes-1.md#tagpolicyviolationexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreatePolicySnapshot`

- Creates a snapshot of the current published version of the specified policy.
- HTTP: `POST /policies/{policyIdentifier}/snapshots` (success 201)
- CLI: `aws network-security-manager create-policy-snapshot`
- boto3: `create_policy_snapshot` (client `network-security-manager`)
- IAM actions: `network-security-manager:CreatePolicySnapshot`, `network-security-manager:TagResource`
- Idempotent

Request (`CreatePolicySnapshotInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `policyIdentifier` | string | uri | yes | length 1..1010 | The identifier of the policy. This is the policy's Amazon Resource Name (ARN). |
| `clientToken` | string | body | no | length 1..64; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive token that you provide to ensure that the operation completes no more than one time. If you retry a request with the same client token and the same parameters, the service returns the result of the original successful request. |
| `tags` | map<string, string> | body | no | length ..200 | The tags to add to the snapshot when it is created. |

Response (`CreatePolicySnapshotOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policyId` | string | body | length 1..64; pattern `^[a-z0-9]{1,64}$` | The service-generated id of the policy. |
| `policyArn` | string | body | length 20..1010; pattern `^arn(:[a-z0-9]+([.-][a-z0-9]+)*){2}(:([a-z0-9]+([.-][a-z0-9]+)*)?){2}:(.+)$` | The Amazon Resource Name (ARN) of the policy. |
| `policyName` | string | body | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9 _.:/=+\-@]*$` | The name of the policy. |
| `policyDescription` | string | body | length ..256; pattern `^[a-zA-Z0-9 _.:/=+\-@]*$` | A description of the policy. |
| `status` | [EntityStatus](shapes-1.md#entitystatus) | body |  | The current status of the resource: `DRAFT` (unpublished, editable) or `ACTIVE` (published, in use). |
| `priority` | integer | body | range 1.. | The priority of the resource. A lower number indicates a higher priority. |
| `associatedTemplateAndRuleList` | list<[AssociatedTemplateOrRule](shapes-1.md#associatedtemplateorrule)> | body | length 0..100 | The templates and rules associated with the policy. For AWS WAF policies, this list contains 1 to 100 templates or rules, of which at most 2 can be templates. For AWS Shield Advanced policies, this list is empty. |
| `version` | string | body | length 1..10; pattern `^[1-9][0-9]*$` | The version of the resource. |
| `updateToken` | string | body | length 36..36; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | A token used for optimistic concurrency control. Each read and write returns an `updateToken`. Provide the most recent value on your next update to detect and prevent conflicting concurrent modifications. |
| `isSnapshot` | boolean | body |  | Specifies whether the resource is a snapshot of a published version. |
| `hasPublishedVersion` | boolean | body |  | Specifies whether a published version of the resource exists. |
| `firewallType` | [PolicyFirewallType](shapes-1.md#policyfirewalltype) | body |  | The firewall type associated with the resource. |
| `policyConfiguration` | [PolicyConfiguration](shapes-1.md#policyconfiguration) | body |  | The configuration settings that control the policy's behavior, including remediation and firewall-type-specific settings. |
| `updatedAt` | timestamp | body |  | The time when the snapshot was created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`TagPolicyViolationException`](shapes-1.md#tagpolicyviolationexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateRule`

- Creates a rule. A rule defines a network security configuration to enforce, such as an AWS WAF rule group or configuration data. Use `isPublished` to create the rule in published (`ACTIVE`) or draft (`DRAFT`) state.
- HTTP: `POST /rules` (success 201)
- CLI: `aws network-security-manager create-rule`
- boto3: `create_rule` (client `network-security-manager`)
- IAM actions: `network-security-manager:CreateRule`, `network-security-manager:TagResource`
- Idempotent

Request (`CreateRuleInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientToken` | string | body | no | length 1..64; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive token that you provide to ensure that the operation completes no more than one time. If you retry a request with the same client token and the same parameters, the service returns the result of the original successful request. |
| `ruleName` | string | body | yes | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9 _.:/=+\-@]*$` | The name of the rule. |
| `firewallType` | [RuleFirewallType](shapes-1.md#rulefirewalltype) | body | yes |  | The firewall type associated with the resource. |
| `ruleType` | [RuleType](shapes-1.md#ruletype) | body | yes |  | The type of the rule. `CONFIGURATION` rules contain firewall settings, and `INSPECTION` rules contain rule groups. |
| `ruleDescription` | string | body | no | length ..256; pattern `^[a-zA-Z0-9 _.:/=+\-@]*$` | A description of the rule. |
| `configuration` | document | body | yes |  | The firewall configuration for the rule, as a JSON document. The structure depends on the rule's firewall type and rule type. For an AWS WAF `INSPECTION` rule, provide an AWS WAF rule group. For an AWS WAF `CONFIGURATION` rule, provide a single web ACL setting, such as `DefaultAction` or `VisibilityConfig`; use `wafConfigDataType` to declare which setting the document contains. For the schema of each setting and complete examples, see [Writing rule configurations](https://docs.aws.amazon.com/network-security-manager/latest/devguide/what-is.html) in the AWS Network Security Manager Developer Guide. |
| `isPublished` | boolean | body | no | model default `true` | Specifies whether to publish the resource. When `true`, the resource is saved in published (`ACTIVE`) state. When `false`, it is saved as a draft (`DRAFT`). Default: `true`. |
| `tags` | map<string, string> | body | no | length ..200 | The tags to add to the resource when it is created. |

Response (`CreateRuleOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ruleId` | string | body | length 1..64; pattern `^[a-z0-9]{1,64}$` | The service-generated id of the rule. |
| `ruleArn` | string | body | length 20..1010; pattern `^arn(:[a-z0-9]+([.-][a-z0-9]+)*){2}(:([a-z0-9]+([.-][a-z0-9]+)*)?){2}:(.+)$` | The Amazon Resource Name (ARN) of the rule. |
| `ruleName` | string | body | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9 _.:/=+\-@]*$` | The name of the rule. |
| `firewallType` | [RuleFirewallType](shapes-1.md#rulefirewalltype) | body |  | The firewall type associated with the resource. |
| `ruleType` | [RuleType](shapes-1.md#ruletype) | body |  | The type of the rule. `CONFIGURATION` rules contain firewall settings, and `INSPECTION` rules contain rule groups. |
| `ruleDescription` | string | body | length ..256; pattern `^[a-zA-Z0-9 _.:/=+\-@]*$` | A description of the rule. |
| `configuration` | document | body |  | The firewall configuration for the rule, as a JSON document. The structure depends on the rule's firewall type and rule type. |
| `status` | [EntityStatus](shapes-1.md#entitystatus) | body |  | The current status of the resource: `DRAFT` (unpublished, editable) or `ACTIVE` (published, in use). |
| `version` | string | body | length 1..10; pattern `^[1-9][0-9]*$` | The version of the resource. |
| `updateToken` | string | body | length 36..36; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | A token used for optimistic concurrency control. Each read and write returns an `updateToken`. Provide the most recent value on your next update to detect and prevent conflicting concurrent modifications. |
| `isSnapshot` | boolean | body |  | Specifies whether the resource is a snapshot of a published version. |
| `hasPublishedVersion` | boolean | body |  | Specifies whether a published version of the resource exists. |
| `updatedAt` | timestamp | body |  | The time when the resource was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TagPolicyViolationException`](shapes-1.md#tagpolicyviolationexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateRuleSnapshot`

- Creates a snapshot of the current published version of the specified rule. A snapshot is an immutable, versioned copy that other resources can reference.
- HTTP: `POST /rules/{ruleIdentifier}/snapshots` (success 201)
- CLI: `aws network-security-manager create-rule-snapshot`
- boto3: `create_rule_snapshot` (client `network-security-manager`)
- IAM actions: `network-security-manager:CreateRuleSnapshot`, `network-security-manager:TagResource`
- Idempotent

Request (`CreateRuleSnapshotInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ruleIdentifier` | string | uri | yes | length 1..1010 | The identifier of the rule. This is the rule's Amazon Resource Name (ARN). |
| `clientToken` | string | body | no | length 1..64; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive token that you provide to ensure that the operation completes no more than one time. If you retry a request with the same client token and the same parameters, the service returns the result of the original successful request. |
| `tags` | map<string, string> | body | no | length ..200 | The tags to add to the snapshot when it is created. |

Response (`CreateRuleSnapshotOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ruleId` | string | body | length 1..64; pattern `^[a-z0-9]{1,64}$` | The service-generated id of the rule. |
| `ruleArn` | string | body | length 20..1010; pattern `^arn(:[a-z0-9]+([.-][a-z0-9]+)*){2}(:([a-z0-9]+([.-][a-z0-9]+)*)?){2}:(.+)$` | The Amazon Resource Name (ARN) of the rule. |
| `ruleName` | string | body | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9 _.:/=+\-@]*$` | The name of the rule. |
| `firewallType` | [RuleFirewallType](shapes-1.md#rulefirewalltype) | body |  | The firewall type associated with the resource. |
| `ruleType` | [RuleType](shapes-1.md#ruletype) | body |  | The type of the rule. `CONFIGURATION` rules contain firewall settings, and `INSPECTION` rules contain rule groups. |
| `ruleDescription` | string | body | length ..256; pattern `^[a-zA-Z0-9 _.:/=+\-@]*$` | A description of the rule. |
| `configuration` | document | body |  | The firewall configuration for the rule, as a JSON document. The structure depends on the rule's firewall type and rule type. |
| `status` | [EntityStatus](shapes-1.md#entitystatus) | body |  | The current status of the resource: `DRAFT` (unpublished, editable) or `ACTIVE` (published, in use). |
| `version` | string | body | length 1..10; pattern `^[1-9][0-9]*$` | The version of the resource. |
| `updateToken` | string | body | length 36..36; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | A token used for optimistic concurrency control. Each read and write returns an `updateToken`. Provide the most recent value on your next update to detect and prevent conflicting concurrent modifications. |
| `isSnapshot` | boolean | body |  | Specifies whether the resource is a snapshot of a published version. |
| `hasPublishedVersion` | boolean | body |  | Specifies whether a published version of the resource exists. |
| `updatedAt` | timestamp | body |  | The time when the snapshot was created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`TagPolicyViolationException`](shapes-1.md#tagpolicyviolationexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateScope`

- Creates a scope. A scope selects the accounts and resources that a deployment applies to. Use `isPublished` to create the scope in published (`ACTIVE`) or draft (`DRAFT`) state.
- HTTP: `POST /scopes` (success 201)
- CLI: `aws network-security-manager create-scope`
- boto3: `create_scope` (client `network-security-manager`)
- IAM actions: `network-security-manager:CreateScope`, `network-security-manager:TagResource`
- Idempotent

Request (`CreateScopeInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientToken` | string | body | no | length 1..64; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive token that you provide to ensure that the operation completes no more than one time. If you retry a request with the same client token and the same parameters, the service returns the result of the original successful request. |
| `scopeName` | string | body | yes | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9 _.:/=+\-@]*$` | The name of the scope. |
| `scopeDescription` | string | body | no | length ..256; pattern `^[a-zA-Z0-9 _.:/=+\-@]*$` | A description of the scope. |
| `scopeConfiguration` | [ScopeConfiguration](shapes-1.md#scopeconfiguration) | body | yes |  | The configuration that defines which accounts and resources are in scope. |
| `specializedScopeType` | [SpecializedScopeType](shapes-1.md#specializedscopetype) | body | no |  | The specialized type of the scope. Omit this value to create a standard scope that you can associate with a deployment. Set it to create a scope that is built for one specific purpose: a specialized scope can be used only for the purpose that its type defines, is validated against that use, and can't be associated with a deployment. This value is set when the scope is created and can't be changed. |
| `isPublished` | boolean | body | no | model default `true` | Specifies whether to publish the resource. When `true`, the resource is saved in published (`ACTIVE`) state. When `false`, it is saved as a draft (`DRAFT`). Default: `true`. |
| `tags` | map<string, string> | body | no | length ..200 | The tags to add to the resource when it is created. |

Response (`CreateScopeOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `scopeId` | string | body | length 1..64; pattern `^[a-z0-9]{1,64}$` | The service-generated id of the scope. |
| `scopeArn` | string | body | length 20..1010; pattern `^arn(:[a-z0-9]+([.-][a-z0-9]+)*){2}(:([a-z0-9]+([.-][a-z0-9]+)*)?){2}:(.+)$` | The Amazon Resource Name (ARN) of the scope. |
| `scopeName` | string | body | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9 _.:/=+\-@]*$` | The name of the scope. |
| `scopeDescription` | string | body | length ..256; pattern `^[a-zA-Z0-9 _.:/=+\-@]*$` | A description of the scope. |
| `scopeConfiguration` | [ScopeConfiguration](shapes-1.md#scopeconfiguration) | body |  | The configuration that defines which accounts and resources are in scope. |
| `specializedScopeType` | [SpecializedScopeType](shapes-1.md#specializedscopetype) | body |  | The specialized type of the scope, if the scope is built for one specific purpose. A scope with no `specializedScopeType` is a standard scope that you can associate with a deployment. A specialized scope can be used only for the purpose that its type defines and can't be associated with a deployment. This value is set when the scope is created and can't be changed. |
| `status` | [EntityStatus](shapes-1.md#entitystatus) | body |  | The current status of the resource: `DRAFT` (unpublished, editable) or `ACTIVE` (published, in use). |
| `version` | string | body | length 1..10; pattern `^[1-9][0-9]*$` | The version of the resource. |
| `updateToken` | string | body | length 36..36; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | A token used for optimistic concurrency control. Each read and write returns an `updateToken`. Provide the most recent value on your next update to detect and prevent conflicting concurrent modifications. |
| `isSnapshot` | boolean | body |  | Specifies whether the resource is a snapshot of a published version. |
| `hasPublishedVersion` | boolean | body |  | Specifies whether a published version of the resource exists. |
| `updatedAt` | timestamp | body |  | The time when the resource was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TagPolicyViolationException`](shapes-1.md#tagpolicyviolationexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateScopeSnapshot`

- Creates a snapshot of the current published version of the specified scope.
- HTTP: `POST /scopes/{scopeIdentifier}/snapshots` (success 201)
- CLI: `aws network-security-manager create-scope-snapshot`
- boto3: `create_scope_snapshot` (client `network-security-manager`)
- IAM actions: `network-security-manager:CreateScopeSnapshot`, `network-security-manager:TagResource`
- Idempotent

Request (`CreateScopeSnapshotInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `scopeIdentifier` | string | uri | yes | length 1..1010 | The identifier of the scope. This is the scope's Amazon Resource Name (ARN). |
| `clientToken` | string | body | no | length 1..64; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive token that you provide to ensure that the operation completes no more than one time. If you retry a request with the same client token and the same parameters, the service returns the result of the original successful request. |
| `tags` | map<string, string> | body | no | length ..200 | The tags to add to the snapshot when it is created. |

Response (`CreateScopeSnapshotOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `scopeId` | string | body | length 1..64; pattern `^[a-z0-9]{1,64}$` | The service-generated id of the scope. |
| `scopeArn` | string | body | length 20..1010; pattern `^arn(:[a-z0-9]+([.-][a-z0-9]+)*){2}(:([a-z0-9]+([.-][a-z0-9]+)*)?){2}:(.+)$` | The Amazon Resource Name (ARN) of the scope. |
| `scopeName` | string | body | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9 _.:/=+\-@]*$` | The name of the scope. |
| `scopeDescription` | string | body | length ..256; pattern `^[a-zA-Z0-9 _.:/=+\-@]*$` | A description of the scope. |
| `scopeConfiguration` | [ScopeConfiguration](shapes-1.md#scopeconfiguration) | body |  | The configuration that defines which accounts and resources are in scope. |
| `specializedScopeType` | [SpecializedScopeType](shapes-1.md#specializedscopetype) | body |  | The specialized type of the scope, if the scope is built for one specific purpose. A scope with no `specializedScopeType` is a standard scope that you can associate with a deployment. A specialized scope can be used only for the purpose that its type defines and can't be associated with a deployment. This value is set when the scope is created and can't be changed. |
| `status` | [EntityStatus](shapes-1.md#entitystatus) | body |  | The current status of the resource: `DRAFT` (unpublished, editable) or `ACTIVE` (published, in use). |
| `version` | string | body | length 1..10; pattern `^[1-9][0-9]*$` | The version of the resource. |
| `updateToken` | string | body | length 36..36; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | A token used for optimistic concurrency control. Each read and write returns an `updateToken`. Provide the most recent value on your next update to detect and prevent conflicting concurrent modifications. |
| `isSnapshot` | boolean | body |  | Specifies whether the resource is a snapshot of a published version. |
| `hasPublishedVersion` | boolean | body |  | Specifies whether a published version of the resource exists. |
| `updatedAt` | timestamp | body |  | The time when the snapshot was created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`TagPolicyViolationException`](shapes-1.md#tagpolicyviolationexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateTemplate`

- Creates a template. A template groups one or more rules to simplify reuse across policies. You can also associate rules with a policy directly, without a template. Use `isPublished` to create the template in published (`ACTIVE`) or draft (`DRAFT`) state.
- HTTP: `POST /templates` (success 201)
- CLI: `aws network-security-manager create-template`
- boto3: `create_template` (client `network-security-manager`)
- IAM actions: `network-security-manager:CreateTemplate`, `network-security-manager:TagResource`
- Idempotent

Request (`CreateTemplateInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientToken` | string | body | no | length 1..64; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive token that you provide to ensure that the operation completes no more than one time. If you retry a request with the same client token and the same parameters, the service returns the result of the original successful request. |
| `templateName` | string | body | yes | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9 _.:/=+\-@]*$` | The name of the template. |
| `templateDescription` | string | body | no | length ..256; pattern `^[a-zA-Z0-9 _.:/=+\-@]*$` | A description of the template. |
| `associatedRuleList` | list<[RuleReference](shapes-1.md#rulereference)> | body | yes | length 1..50 | The rules associated with the template. |
| `firewallType` | [TemplateFirewallType](shapes-1.md#templatefirewalltype) | body | yes |  | The firewall type associated with the resource. |
| `isPublished` | boolean | body | no | model default `true` | Specifies whether to publish the resource. When `true`, the resource is saved in published (`ACTIVE`) state. When `false`, it is saved as a draft (`DRAFT`). Default: `true`. |
| `tags` | map<string, string> | body | no | length ..200 | The tags to add to the resource when it is created. |

Response (`CreateTemplateOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `templateId` | string | body | length 1..64; pattern `^[a-z0-9]{1,64}$` | The service-generated id of the template. |
| `templateArn` | string | body | length 20..1010; pattern `^arn(:[a-z0-9]+([.-][a-z0-9]+)*){2}(:([a-z0-9]+([.-][a-z0-9]+)*)?){2}:(.+)$` | The Amazon Resource Name (ARN) of the template. |
| `templateName` | string | body | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9 _.:/=+\-@]*$` | The name of the template. |
| `templateDescription` | string | body | length ..256; pattern `^[a-zA-Z0-9 _.:/=+\-@]*$` | A description of the template. |
| `status` | [EntityStatus](shapes-1.md#entitystatus) | body |  | The current status of the resource: `DRAFT` (unpublished, editable) or `ACTIVE` (published, in use). |
| `version` | string | body | length 1..10; pattern `^[1-9][0-9]*$` | The version of the resource. |
| `associatedRuleList` | list<[AssociatedRule](shapes-1.md#associatedrule)> | body | length 1..50 | The rules associated with the template. |
| `updateToken` | string | body | length 36..36; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | A token used for optimistic concurrency control. Each read and write returns an `updateToken`. Provide the most recent value on your next update to detect and prevent conflicting concurrent modifications. |
| `isSnapshot` | boolean | body |  | Specifies whether the resource is a snapshot of a published version. |
| `hasPublishedVersion` | boolean | body |  | Specifies whether a published version of the resource exists. |
| `firewallType` | [TemplateFirewallType](shapes-1.md#templatefirewalltype) | body |  | The firewall type associated with the resource. |
| `updatedAt` | timestamp | body |  | The time when the resource was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`TagPolicyViolationException`](shapes-1.md#tagpolicyviolationexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateTemplateSnapshot`

- Creates a snapshot of the current published version of the specified template.
- HTTP: `POST /templates/{templateIdentifier}/snapshots` (success 201)
- CLI: `aws network-security-manager create-template-snapshot`
- boto3: `create_template_snapshot` (client `network-security-manager`)
- IAM actions: `network-security-manager:CreateTemplateSnapshot`, `network-security-manager:TagResource`
- Idempotent

Request (`CreateTemplateSnapshotInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `templateIdentifier` | string | uri | yes | length 1..1010 | The identifier of the template. This is the template's Amazon Resource Name (ARN). |
| `clientToken` | string | body | no | length 1..64; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive token that you provide to ensure that the operation completes no more than one time. If you retry a request with the same client token and the same parameters, the service returns the result of the original successful request. |
| `tags` | map<string, string> | body | no | length ..200 | The tags to add to the snapshot when it is created. |

Response (`CreateTemplateSnapshotOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `templateId` | string | body | length 1..64; pattern `^[a-z0-9]{1,64}$` | The service-generated id of the template. |
| `templateArn` | string | body | length 20..1010; pattern `^arn(:[a-z0-9]+([.-][a-z0-9]+)*){2}(:([a-z0-9]+([.-][a-z0-9]+)*)?){2}:(.+)$` | The Amazon Resource Name (ARN) of the template. |
| `templateName` | string | body | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9 _.:/=+\-@]*$` | The name of the template. |
| `templateDescription` | string | body | length ..256; pattern `^[a-zA-Z0-9 _.:/=+\-@]*$` | A description of the template. |
| `status` | [EntityStatus](shapes-1.md#entitystatus) | body |  | The current status of the resource: `DRAFT` (unpublished, editable) or `ACTIVE` (published, in use). |
| `version` | string | body | length 1..10; pattern `^[1-9][0-9]*$` | The version of the resource. |
| `associatedRuleList` | list<[AssociatedRule](shapes-1.md#associatedrule)> | body | length 1..50 | The rules associated with the template. |
| `updateToken` | string | body | length 36..36; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | A token used for optimistic concurrency control. Each read and write returns an `updateToken`. Provide the most recent value on your next update to detect and prevent conflicting concurrent modifications. |
| `isSnapshot` | boolean | body |  | Specifies whether the resource is a snapshot of a published version. |
| `hasPublishedVersion` | boolean | body |  | Specifies whether a published version of the resource exists. |
| `firewallType` | [TemplateFirewallType](shapes-1.md#templatefirewalltype) | body |  | The firewall type associated with the resource. |
| `updatedAt` | timestamp | body |  | The time when the snapshot was created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`TagPolicyViolationException`](shapes-1.md#tagpolicyviolationexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteAdminAccount`

- Removes the specified AWS Network Security Manager administrator account.
- HTTP: `DELETE /admin-account/{accountId}` (success 204)
- CLI: `aws network-security-manager delete-admin-account`
- boto3: `delete_admin_account` (client `network-security-manager`)
- IAM actions: `network-security-manager:DeleteAdminAccount`
- Idempotent

Request (`DeleteAdminAccountRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountId` | string | uri | yes | length 12..12; pattern `^(?:[0-9]{12})$` | The AWS account ID of the administrator account to remove. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `DeleteAdminAccount`, lines 3049-3055 of the model file, verbatim): Remove an administrator account

```json
          {
            "title": "Remove an administrator account",
            "documentation": "Removes an account's Network Security Manager administrator designation.",
            "input": {
              "accountId": "234567890123"
            }
          }
```

### `DeleteDeployment`

- Deletes the specified deployment.
- HTTP: `DELETE /deployments/{deploymentIdentifier}` (success 204)
- CLI: `aws network-security-manager delete-deployment`
- boto3: `delete_deployment` (client `network-security-manager`)
- IAM actions: `network-security-manager:DeleteDeployment`
- Idempotent

Request (`DeleteDeploymentInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `deploymentIdentifier` | string | uri | yes | length 1..1010 | The identifier of the deployment. This is the deployment's Amazon Resource Name (ARN). |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `DeleteDeployment`, lines 3118-3124 of the model file, verbatim): Delete a deployment

```json
          {
            "title": "Delete a deployment",
            "documentation": "Deletes a deployment by its ARN. Deleting an active deployment stops enforcement and triggers cleanup of managed firewall resources.",
            "input": {
              "deploymentIdentifier": "arn:aws:network-security-manager:us-east-1:123456789012:deployment:def456"
            }
          }
```

### `DeletePolicy`

- Deletes the specified policy.
- HTTP: `DELETE /policies/{policyIdentifier}` (success 204)
- CLI: `aws network-security-manager delete-policy`
- boto3: `delete_policy` (client `network-security-manager`)
- IAM actions: `network-security-manager:DeletePolicy`
- Idempotent

Request (`DeletePolicyInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `policyIdentifier` | string | uri | yes | length 1..1010 | The identifier of the policy. This is the policy's Amazon Resource Name (ARN). |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `DeletePolicy`, lines 3192-3198 of the model file, verbatim): Delete a policy

```json
          {
            "title": "Delete a policy",
            "documentation": "Deletes a policy by its ARN. The policy must not be associated with any deployment.",
            "input": {
              "policyIdentifier": "arn:aws:network-security-manager:us-east-1:123456789012:policy:xyz789"
            }
          }
```

### `DeleteRule`

- Deletes the specified rule.
- HTTP: `DELETE /rules/{ruleIdentifier}` (success 204)
- CLI: `aws network-security-manager delete-rule`
- boto3: `delete_rule` (client `network-security-manager`)
- IAM actions: `network-security-manager:DeleteRule`
- Idempotent

Request (`DeleteRuleInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ruleIdentifier` | string | uri | yes | length 1..1010 | The identifier of the rule. This is the rule's Amazon Resource Name (ARN). |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `DeleteRule`, lines 3266-3272 of the model file, verbatim): Delete a rule

```json
          {
            "title": "Delete a rule",
            "documentation": "Deletes a rule by its ARN. The rule must not be associated with any template or policy.",
            "input": {
              "ruleIdentifier": "arn:aws:network-security-manager:us-east-1:123456789012:rule:abc123"
            }
          }
```

### `DeleteScope`

- Deletes the specified scope.
- HTTP: `DELETE /scopes/{scopeIdentifier}` (success 204)
- CLI: `aws network-security-manager delete-scope`
- boto3: `delete_scope` (client `network-security-manager`)
- IAM actions: `network-security-manager:DeleteScope`
- Idempotent

Request (`DeleteScopeInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `scopeIdentifier` | string | uri | yes | length 1..1010 | The identifier of the scope. This is the scope's Amazon Resource Name (ARN). |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `DeleteScope`, lines 3340-3346 of the model file, verbatim): Delete a scope

```json
          {
            "title": "Delete a scope",
            "documentation": "Deletes a scope by its ARN. The scope must not be associated with any deployment.",
            "input": {
              "scopeIdentifier": "arn:aws:network-security-manager:us-east-1:123456789012:scope:abc123"
            }
          }
```

### `DeleteTemplate`

- Deletes the specified template.
- HTTP: `DELETE /templates/{templateIdentifier}` (success 204)
- CLI: `aws network-security-manager delete-template`
- boto3: `delete_template` (client `network-security-manager`)
- IAM actions: `network-security-manager:DeleteTemplate`
- Idempotent

Request (`DeleteTemplateInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `templateIdentifier` | string | uri | yes | length 1..1010 | The identifier of the template. This is the template's Amazon Resource Name (ARN). |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `DeleteTemplate`, lines 3414-3420 of the model file, verbatim): Delete a template

```json
          {
            "title": "Delete a template",
            "documentation": "Deletes a template by its ARN. The template must not be associated with any policy.",
            "input": {
              "templateIdentifier": "arn:aws:network-security-manager:us-east-1:123456789012:template:xyz789"
            }
          }
```

### `GenerateRuleConfiguration`

- Generates a rule configuration from a natural-language description. Provide a prompt along with the rule's firewall type and rule type. The service returns a configuration that you can use when you create or update a rule. If you also provide an existing configuration, the service edits that configuration instead of generating a new one.
- HTTP: `POST /GenerateRuleConfiguration` (success 200)
- CLI: `aws network-security-manager generate-rule-configuration`
- boto3: `generate_rule_configuration` (client `network-security-manager`)
- IAM actions: `network-security-manager:GenerateRuleConfiguration`

Request (`GenerateRuleConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `prompt` | string | body | yes | length 1..2000; pattern `^[A-Za-z0-9.,?!@&:;()'"\s\-\/\n_=<>+*\#\[\]{}]*$`; length ..32768; sensitive | A natural-language description of the configuration that you want to generate. |
| `ruleFirewallType` | [RuleFirewallType](shapes-1.md#rulefirewalltype) | body | yes |  | The firewall type of the rule. |
| `ruleType` | [RuleType](shapes-1.md#ruletype) | body | yes |  | The type of the rule. `CONFIGURATION` rules contain firewall settings, and `INSPECTION` rules contain rule groups. |
| `wafConfigDataType` | [WAFConfigDataType](shapes-1.md#wafconfigdatatype) | body | no |  | For AWS WAF configuration rules, the specific AWS WAF configuration variant to generate. This is optional; if you omit it, the service selects the variant. |
| `currentConfiguration` | string | body | no | length ..32768 | An existing configuration to edit, as a JSON string. When you provide this value, the operation edits the configuration. When you omit it, the operation generates a new configuration. |
| `clientToken` | string | body | no | length 1..64; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive token that you provide to ensure that the operation completes no more than one time. If you retry a request with the same client token and the same parameters, the service returns the result of the original successful request. |

Response (`GenerateRuleConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `configuration` | string | body | length ..32768 | The generated configuration, as a JSON string. You can use this value in the `configuration` field of a rule. |
| `description` | string | body |  | Reserved for a future human-readable description of the generated configuration. This field is currently not populated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetAdminAccount`

- Retrieves the details of the specified AWS Network Security Manager administrator account.
- HTTP: `GET /admin-account/{accountId}` (success 200)
- CLI: `aws network-security-manager get-admin-account`
- boto3: `get_admin_account` (client `network-security-manager`)
- IAM actions: `network-security-manager:GetAdminAccount`
- Read-only

Request (`GetAdminAccountRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountId` | string | uri | yes | length 12..12; pattern `^(?:[0-9]{12})$` | The AWS account ID of the administrator account to retrieve. |

Response (`GetAdminAccountResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `adminAccountDetails` | [AdminAccountDetails](shapes-1.md#adminaccountdetails) | body |  | The details of the administrator account. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `GetAdminAccount`, lines 4064-4095 of the model file, verbatim): Get an administrator account

```json
          {
            "title": "Get an administrator account",
            "documentation": "Retrieves the details and administrative scope of a Network Security Manager administrator account.",
            "input": {
              "accountId": "234567890123"
            },
            "output": {
              "adminAccountDetails": {
                "adminAccount": "234567890123",
                "priority": 2,
                "adminScope": {
                  "scopeFilter": {
                    "includeOnly": {
                      "organizationalUnits": [
                        {
                          "ouId": "ou-abcd-12345678",
                          "name": "Production"
                        }
                      ]
                    }
                  },
                  "firewallTypeScope": {
                    "allFirewallTypesEnabled": false,
                    "firewallTypes": [
                      "WAF"
                    ]
                  }
                },
                "status": "ONBOARDED"
              }
            }
          }
```

### `GetDeployment`

- Retrieves the details of the specified deployment, including coverage information and any warnings.
- HTTP: `GET /deployments/{deploymentIdentifier}` (success 200)
- CLI: `aws network-security-manager get-deployment`
- boto3: `get_deployment` (client `network-security-manager`)
- IAM actions: `network-security-manager:GetDeployment`
- Read-only

Request (`GetDeploymentInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `deploymentIdentifier` | string | uri | yes | length 1..1010 | The identifier of the deployment. This is the deployment's Amazon Resource Name (ARN). |

Response (`GetDeploymentOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `deploymentId` | string | body | length 1..64; pattern `^[a-z0-9]{1,64}$` | The service-generated id of the deployment. |
| `deploymentArn` | string | body | length 20..1010; pattern `^arn(:[a-z0-9]+([.-][a-z0-9]+)*){2}(:([a-z0-9]+([.-][a-z0-9]+)*)?){2}:(.+)$` | The Amazon Resource Name (ARN) of the deployment. |
| `deploymentName` | string | body | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9 _.:/=+\-@]*$` | The name of the deployment. |
| `deploymentDescription` | string | body | length ..256; pattern `^[a-zA-Z0-9 _.:/=+\-@]*$` | A description of the deployment. |
| `status` | [EntityStatus](shapes-1.md#entitystatus) | body |  | The current status of the resource: `DRAFT` (unpublished, editable), `ACTIVE` (published, in use), or `DISABLED` (deactivated; changes cannot be published until the resource is re-enabled). |
| `deploymentConfiguration` | [DeploymentConfiguration](shapes-1.md#deploymentconfiguration) | body |  | The configuration settings for the deployment. |
| `associatedPolicyList` | list<[AssociatedPolicy](shapes-1.md#associatedpolicy)> | body | length 1..2 | The policies associated with the deployment. |
| `associatedScopeList` | list<[AssociatedScope](shapes-1.md#associatedscope)> | body | length 1..1 | The scope associated with the deployment. A deployment has exactly one scope. |
| `version` | string | body | length 1..10; pattern `^[1-9][0-9]*$` | The version of the resource. |
| `updateToken` | string | body | length 36..36; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | A token used for optimistic concurrency control. Each read and write returns an `updateToken`. Provide the most recent value on your next update to detect and prevent conflicting concurrent modifications. |
| `isSnapshot` | boolean | body |  | Specifies whether the resource is a snapshot of a published version. |
| `hasPublishedVersion` | boolean | body |  | Specifies whether a published version of the resource exists. |
| `updatedAt` | timestamp | body |  | The time when the resource was last updated. |
| `deploymentCoverage` | list<[DeploymentCoverageEntry](shapes-1.md#deploymentcoverageentry)> | body | length ..10 | The coverage information for the deployment. For each firewall type, it shows which policies have that firewall type and which in-scope resource types the firewall type protects. |
| `warnings` | list<[DeploymentWarningEntry](shapes-1.md#deploymentwarningentry)> | body | length ..100 | Warnings about potential issues, such as a policy that has no applicable resources in the deployment's scope. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetPolicy`

- Retrieves the details of the specified policy.
- HTTP: `GET /policies/{policyIdentifier}` (success 200)
- CLI: `aws network-security-manager get-policy`
- boto3: `get_policy` (client `network-security-manager`)
- IAM actions: `network-security-manager:GetPolicy`
- Read-only

Request (`GetPolicyInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `policyIdentifier` | string | uri | yes | length 1..1010 | The identifier of the policy. This is the policy's Amazon Resource Name (ARN). |

Response (`GetPolicyOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policyId` | string | body | length 1..64; pattern `^[a-z0-9]{1,64}$` | The service-generated id of the policy. |
| `policyArn` | string | body | length 20..1010; pattern `^arn(:[a-z0-9]+([.-][a-z0-9]+)*){2}(:([a-z0-9]+([.-][a-z0-9]+)*)?){2}:(.+)$` | The Amazon Resource Name (ARN) of the policy. |
| `policyName` | string | body | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9 _.:/=+\-@]*$` | The name of the policy. |
| `policyDescription` | string | body | length ..256; pattern `^[a-zA-Z0-9 _.:/=+\-@]*$` | A description of the policy. |
| `status` | [EntityStatus](shapes-1.md#entitystatus) | body |  | The current status of the resource: `DRAFT` (unpublished, editable) or `ACTIVE` (published, in use). |
| `priority` | integer | body | range 1.. | The priority of the resource. A lower number indicates a higher priority. |
| `associatedTemplateAndRuleList` | list<[AssociatedTemplateOrRule](shapes-1.md#associatedtemplateorrule)> | body | length 0..100 | The templates and rules associated with the policy. For AWS WAF policies, this list contains 1 to 100 templates or rules, of which at most 2 can be templates. For AWS Shield Advanced policies, this list is empty. |
| `version` | string | body | length 1..10; pattern `^[1-9][0-9]*$` | The version of the resource. |
| `updateToken` | string | body | length 36..36; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | A token used for optimistic concurrency control. Each read and write returns an `updateToken`. Provide the most recent value on your next update to detect and prevent conflicting concurrent modifications. |
| `isSnapshot` | boolean | body |  | Specifies whether the resource is a snapshot of a published version. |
| `hasPublishedVersion` | boolean | body |  | Specifies whether a published version of the resource exists. |
| `firewallType` | [PolicyFirewallType](shapes-1.md#policyfirewalltype) | body |  | The firewall type associated with the resource. |
| `policyConfiguration` | [PolicyConfiguration](shapes-1.md#policyconfiguration) | body |  | The configuration settings that control the policy's behavior, including remediation and firewall-type-specific settings. |
| `updatedAt` | timestamp | body |  | The time when the resource was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetRule`

- Retrieves the details of the specified rule.
- HTTP: `GET /rules/{ruleIdentifier}` (success 200)
- CLI: `aws network-security-manager get-rule`
- boto3: `get_rule` (client `network-security-manager`)
- IAM actions: `network-security-manager:GetRule`
- Read-only

Request (`GetRuleInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ruleIdentifier` | string | uri | yes | length 1..1010 | The identifier of the rule. This is the rule's Amazon Resource Name (ARN). |

Response (`GetRuleOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ruleId` | string | body | length 1..64; pattern `^[a-z0-9]{1,64}$` | The service-generated id of the rule. |
| `ruleArn` | string | body | length 20..1010; pattern `^arn(:[a-z0-9]+([.-][a-z0-9]+)*){2}(:([a-z0-9]+([.-][a-z0-9]+)*)?){2}:(.+)$` | The Amazon Resource Name (ARN) of the rule. |
| `ruleName` | string | body | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9 _.:/=+\-@]*$` | The name of the rule. |
| `firewallType` | [RuleFirewallType](shapes-1.md#rulefirewalltype) | body |  | The firewall type associated with the resource. |
| `ruleType` | [RuleType](shapes-1.md#ruletype) | body |  | The type of the rule. `CONFIGURATION` rules contain firewall settings, and `INSPECTION` rules contain rule groups. |
| `ruleDescription` | string | body | length ..256; pattern `^[a-zA-Z0-9 _.:/=+\-@]*$` | A description of the rule. |
| `configuration` | document | body |  | The firewall configuration for the rule, as a JSON document. The structure depends on the rule's firewall type and rule type. |
| `status` | [EntityStatus](shapes-1.md#entitystatus) | body |  | The current status of the resource: `DRAFT` (unpublished, editable) or `ACTIVE` (published, in use). |
| `version` | string | body | length 1..10; pattern `^[1-9][0-9]*$` | The version of the resource. |
| `updateToken` | string | body | length 36..36; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | A token used for optimistic concurrency control. Each read and write returns an `updateToken`. Provide the most recent value on your next update to detect and prevent conflicting concurrent modifications. |
| `isSnapshot` | boolean | body |  | Specifies whether the resource is a snapshot of a published version. |
| `hasPublishedVersion` | boolean | body |  | Specifies whether a published version of the resource exists. |
| `updatedAt` | timestamp | body |  | The time when the resource was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `GetRule`, lines 4615-4633 of the model file, verbatim): Get a specific version of a rule

```json
          {
            "title": "Get a specific version of a rule",
            "documentation": "Retrieves a specific immutable version (snapshot) of a rule using a version-qualified ARN. The response has isSnapshot set to true. Omitting the version qualifier returns the current published rule instead.",
            "input": {
              "ruleIdentifier": "arn:aws:network-security-manager:us-east-1:123456789012:rule:abc123:3"
            },
            "output": {
              "ruleId": "abc123",
              "ruleArn": "arn:aws:network-security-manager:us-east-1:123456789012:rule:abc123:3",
              "ruleName": "block-known-bad-ips",
              "firewallType": "WAF",
              "ruleType": "INSPECTION",
              "ruleDescription": "Blocks requests from known malicious IP addresses",
              "configuration": {},
              "status": "ACTIVE",
              "version": "3",
              "isSnapshot": true
            }
          }
```

### `GetScope`

- Retrieves the details of the specified scope.
- HTTP: `GET /scopes/{scopeIdentifier}` (success 200)
- CLI: `aws network-security-manager get-scope`
- boto3: `get_scope` (client `network-security-manager`)
- IAM actions: `network-security-manager:GetScope`
- Read-only

Request (`GetScopeInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `scopeIdentifier` | string | uri | yes | length 1..1010 | The identifier of the scope. This is the scope's Amazon Resource Name (ARN). |

Response (`GetScopeOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `scopeId` | string | body | length 1..64; pattern `^[a-z0-9]{1,64}$` | The service-generated id of the scope. |
| `scopeArn` | string | body | length 20..1010; pattern `^arn(:[a-z0-9]+([.-][a-z0-9]+)*){2}(:([a-z0-9]+([.-][a-z0-9]+)*)?){2}:(.+)$` | The Amazon Resource Name (ARN) of the scope. |
| `scopeName` | string | body | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9 _.:/=+\-@]*$` | The name of the scope. |
| `scopeDescription` | string | body | length ..256; pattern `^[a-zA-Z0-9 _.:/=+\-@]*$` | A description of the scope. |
| `scopeConfiguration` | [ScopeConfiguration](shapes-1.md#scopeconfiguration) | body |  | The configuration that defines which accounts and resources are in scope. |
| `specializedScopeType` | [SpecializedScopeType](shapes-1.md#specializedscopetype) | body |  | The specialized type of the scope, if the scope is built for one specific purpose. A scope with no `specializedScopeType` is a standard scope that you can associate with a deployment. A specialized scope can be used only for the purpose that its type defines and can't be associated with a deployment. This value is set when the scope is created and can't be changed. |
| `status` | [EntityStatus](shapes-1.md#entitystatus) | body |  | The current status of the resource: `DRAFT` (unpublished, editable), `ACTIVE` (published, in use), or `DISABLED` (deactivated; changes cannot be published until the resource is re-enabled). |
| `version` | string | body | length 1..10; pattern `^[1-9][0-9]*$` | The version of the resource. |
| `updateToken` | string | body | length 36..36; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | A token used for optimistic concurrency control. Each read and write returns an `updateToken`. Provide the most recent value on your next update to detect and prevent conflicting concurrent modifications. |
| `isSnapshot` | boolean | body |  | Specifies whether the resource is a snapshot of a published version. |
| `hasPublishedVersion` | boolean | body |  | Specifies whether a published version of the resource exists. |
| `updatedAt` | timestamp | body |  | The time when the resource was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetTemplate`

- Retrieves the details of the specified template.
- HTTP: `GET /templates/{templateIdentifier}` (success 200)
- CLI: `aws network-security-manager get-template`
- boto3: `get_template` (client `network-security-manager`)
- IAM actions: `network-security-manager:GetTemplate`
- Read-only

Request (`GetTemplateInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `templateIdentifier` | string | uri | yes | length 1..1010 | The identifier of the template. This is the template's Amazon Resource Name (ARN). |

Response (`GetTemplateOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `templateId` | string | body | length 1..64; pattern `^[a-z0-9]{1,64}$` | The service-generated id of the template. |
| `templateArn` | string | body | length 20..1010; pattern `^arn(:[a-z0-9]+([.-][a-z0-9]+)*){2}(:([a-z0-9]+([.-][a-z0-9]+)*)?){2}:(.+)$` | The Amazon Resource Name (ARN) of the template. |
| `templateName` | string | body | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9 _.:/=+\-@]*$` | The name of the template. |
| `templateDescription` | string | body | length ..256; pattern `^[a-zA-Z0-9 _.:/=+\-@]*$` | A description of the template. |
| `status` | [EntityStatus](shapes-1.md#entitystatus) | body |  | The current status of the resource: `DRAFT` (unpublished, editable) or `ACTIVE` (published, in use). |
| `version` | string | body | length 1..10; pattern `^[1-9][0-9]*$` | The version of the resource. |
| `associatedRuleList` | list<[AssociatedRule](shapes-1.md#associatedrule)> | body | length 1..50 | The rules associated with the template. |
| `updateToken` | string | body | length 36..36; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | A token used for optimistic concurrency control. Each read and write returns an `updateToken`. Provide the most recent value on your next update to detect and prevent conflicting concurrent modifications. |
| `isSnapshot` | boolean | body |  | Specifies whether the resource is a snapshot of a published version. |
| `hasPublishedVersion` | boolean | body |  | Specifies whether a published version of the resource exists. |
| `firewallType` | [TemplateFirewallType](shapes-1.md#templatefirewalltype) | body |  | The firewall type associated with the resource. |
| `updatedAt` | timestamp | body |  | The time when the resource was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListAdminAccounts`

- Lists the AWS Network Security Manager administrator accounts in the organization.
- HTTP: `GET /admin-accounts` (success 200)
- CLI: `aws network-security-manager list-admin-accounts`
- boto3: `list_admin_accounts` (client `network-security-manager`)
- IAM actions: `network-security-manager:ListAdminAccounts`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `adminAccounts`
- Read-only

Request (`ListAdminAccountsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in a single call. Valid range: 1-100. To retrieve the remaining results, use the returned `nextToken` value in a subsequent call. |
| `nextToken` | string | query `nextToken` | no | length 1..4096; pattern `^[0-9A-Za-z:/+=_-]+$` | The token for the next page of results. To retrieve the next page, call the operation again and provide this value. When there are no more results, this value is null. |

Response (`ListAdminAccountsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..4096; pattern `^[0-9A-Za-z:/+=_-]+$` | The token for the next page of results. To retrieve the next page, call the operation again and provide this value. When there are no more results, this value is null. |
| `adminAccounts` | list<[AdminAccountSummary](shapes-1.md#adminaccountsummary)> | body | length ..100 | The list of administrator accounts. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `ListAdminAccounts`, lines 5320-5334 of the model file, verbatim): List administrator accounts

```json
          {
            "title": "List administrator accounts",
            "documentation": "Lists the Network Security Manager administrator accounts for the organization.",
            "input": {
              "maxResults": 10
            },
            "output": {
              "adminAccounts": [
                {
                  "accountId": "234567890123",
                  "priority": 2
                }
              ]
            }
          }
```

### `ListAggregateResourceSynchronizationStatuses`

- Lists the aggregated synchronization statuses of resources across the deployments in your administrator account. You can filter the results by synchronization status and page through them.
- HTTP: `GET /aggregate-sync-statuses` (success 200)
- CLI: `aws network-security-manager list-aggregate-resource-synchronization-statuses`
- boto3: `list_aggregate_resource_synchronization_statuses` (client `network-security-manager`)
- IAM actions: `network-security-manager:ListAggregateResourceSynchronizationStatuses`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `resourceSynchronizationStatuses`
- Read-only

Request (`ListAggregateResourceSynchronizationStatusesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `synchronizationStatus` | [SynchronizationStatus](shapes-1.md#synchronizationstatus) | query `synchronizationStatus` | no |  | Filters the results by synchronization status, such as `IN_SYNC` or `OUT_OF_SYNC`. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in a single call. Valid range: 1-100. To retrieve the remaining results, use the returned `nextToken` value in a subsequent call. |
| `nextToken` | string | query `nextToken` | no | length 1..4096; pattern `^[0-9A-Za-z:/+=_-]+$` | The token for the next page of results. To retrieve the next page, call the operation again and provide this value. When there are no more results, this value is null. |

Response (`ListAggregateResourceSynchronizationStatusesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..4096; pattern `^[0-9A-Za-z:/+=_-]+$` | The token for the next page of results. To retrieve the next page, call the operation again and provide this value. When there are no more results, this value is null. |
| `resourceSynchronizationStatuses` | list<[ResourceSynchronizationStatusSummary](shapes-1.md#resourcesynchronizationstatussummary)> | body | length ..100 | The list of resource synchronization statuses. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `ListAggregateResourceSynchronizationStatuses`, lines 5436-5455 of the model file, verbatim): List synchronization statuses across all deployments

```json
          {
            "title": "List synchronization statuses across all deployments",
            "documentation": "Lists the aggregate synchronization status of resources across all deployments in the account.",
            "input": {
              "synchronizationStatus": "IN_SYNC",
              "maxResults": 10
            },
            "output": {
              "resourceSynchronizationStatuses": [
                {
                  "synchronizationStatus": "IN_SYNC",
                  "accountId": "234567890123",
                  "resourceArn": "arn:aws:elasticloadbalancing:us-east-1:234567890123:loadbalancer/app/my-alb/50dc6c495c0c9188",
                  "resourceType": "AWS::ElasticLoadBalancingV2::LoadBalancer::application",
                  "updatedAt": "2026-08-20T12:00:00Z",
                  "evaluatedAt": "2026-08-20T12:00:00Z"
                }
              ]
            }
          }
```

### `ListDeploymentSnapshots`

- Lists the snapshots of the specified deployment.
- HTTP: `GET /deployments/{deploymentIdentifier}/snapshots` (success 200)
- CLI: `aws network-security-manager list-deployment-snapshots`
- boto3: `list_deployment_snapshots` (client `network-security-manager`)
- IAM actions: `network-security-manager:ListDeploymentSnapshots`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `snapshots`
- Read-only

Request (`ListDeploymentSnapshotsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `deploymentIdentifier` | string | uri | yes | length 1..1010 | The identifier of the deployment. This is the deployment's Amazon Resource Name (ARN). |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in a single call. Valid range: 1-100. To retrieve the remaining results, use the returned `nextToken` value in a subsequent call. |
| `nextToken` | string | query `nextToken` | no | length 1..4096; pattern `^[0-9A-Za-z:/+=_-]+$` | The token for the next page of results. To retrieve the next page, call the operation again and provide this value. When there are no more results, this value is null. |

Response (`ListDeploymentSnapshotsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..4096; pattern `^[0-9A-Za-z:/+=_-]+$` | The token for the next page of results. To retrieve the next page, call the operation again and provide this value. When there are no more results, this value is null. |
| `snapshots` | list<[DeploymentSummary](shapes-1.md#deploymentsummary)> | body | length ..100 | The snapshots of the deployment. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `ListDeploymentSnapshots`, lines 5557-5576 of the model file, verbatim): List the snapshots of a deployment

```json
          {
            "title": "List the snapshots of a deployment",
            "documentation": "Lists the immutable snapshots that have been created for a deployment.",
            "input": {
              "deploymentIdentifier": "arn:aws:network-security-manager:us-east-1:123456789012:deployment:def456",
              "maxResults": 10
            },
            "output": {
              "snapshots": [
                {
                  "deploymentId": "def456",
                  "deploymentArn": "arn:aws:network-security-manager:us-east-1:123456789012:deployment:def456:2",
                  "deploymentName": "prod-us-east-1-deployment",
                  "status": "ACTIVE",
                  "version": "2",
                  "updatedAt": "2026-08-20T12:00:00Z"
                }
              ]
            }
          }
```

### `ListDeployments`

- Lists the deployments in the account. You can filter the results by status and page through them using `maxResults` and `nextToken`.
- HTTP: `GET /deployments` (success 200)
- CLI: `aws network-security-manager list-deployments`
- boto3: `list_deployments` (client `network-security-manager`)
- IAM actions: `network-security-manager:ListDeployments`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `deployments`
- Read-only

Request (`ListDeploymentsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in a single call. Valid range: 1-100. To retrieve the remaining results, use the returned `nextToken` value in a subsequent call. |
| `nextToken` | string | query `nextToken` | no | length 1..4096; pattern `^[0-9A-Za-z:/+=_-]+$` | The token for the next page of results. To retrieve the next page, call the operation again and provide this value. When there are no more results, this value is null. |
| `status` | [EntityStatusFilter](shapes-1.md#entitystatusfilter) | query `status` | no |  | Filters the results by status: `ACTIVE`, `DRAFT`, or `DISABLED`. |

Response (`ListDeploymentsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..4096; pattern `^[0-9A-Za-z:/+=_-]+$` | The token for the next page of results. To retrieve the next page, call the operation again and provide this value. When there are no more results, this value is null. |
| `deployments` | list<[DeploymentSummary](shapes-1.md#deploymentsummary)> | body | length ..100 | The list of deployments. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `ListDeployments`, lines 5680-5700 of the model file, verbatim): List deployments

```json
          {
            "title": "List deployments",
            "documentation": "Lists the published deployments in the account, one page at a time.",
            "input": {
              "maxResults": 10,
              "status": "ACTIVE"
            },
            "output": {
              "deployments": [
                {
                  "deploymentId": "def456",
                  "deploymentArn": "arn:aws:network-security-manager:us-east-1:123456789012:deployment:def456",
                  "deploymentName": "prod-us-east-1-deployment",
                  "status": "ACTIVE",
                  "version": "2",
                  "hasPublishedVersion": true,
                  "updatedAt": "2026-08-20T12:00:00Z"
                }
              ]
            }
          }
```

### `ListEntityCoverages`

- Lists the protected resources that the specified Network Security Manager entity covers. You can filter the results to the resources owned by a single account and page through them. You must call this operation from the administrator account that owns the Network Security Manager entity.
- HTTP: `GET /resource-coverage/entities` (success 200)
- CLI: `aws network-security-manager list-entity-coverages`
- boto3: `list_entity_coverages` (client `network-security-manager`)
- IAM actions: `network-security-manager:ListEntityCoverages`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `resourceCoverages`
- Read-only

Request (`ListEntityCoveragesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `entityArn` | string | query `entityArn` | yes | length 20..1010; pattern `^arn(:[a-z0-9]+([.-][a-z0-9]+)*){2}(:([a-z0-9]+([.-][a-z0-9]+)*)?){2}:(.+)$` | The Amazon Resource Name (ARN) of the Network Security Manager entity to list covered resources for. The ARN must not include a `:DRAFT` qualifier. |
| `resourceOwnerAccountId` | string | query `resourceOwnerAccountId` | no | length 12..12; pattern `^(?:[0-9]{12})$` | Filters the results to the protected resources owned by the specified AWS account. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in a single call. Valid range: 1–100. The default value is 100. To retrieve the remaining results, use the returned `nextToken` value in a subsequent call. |
| `nextToken` | string | query `nextToken` | no | length 1..4096; pattern `^[0-9A-Za-z:/+=_-]+$` | The token for the next page of results. To retrieve the next page, call the operation again and provide this value. When there are no more results, this value is null. |

Response (`ListEntityCoveragesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..4096; pattern `^[0-9A-Za-z:/+=_-]+$` | The token for the next page of results. To retrieve the next page, call the operation again and provide this value. When there are no more results, this value is null. |
| `resourceCoverages` | list<[ResourceCoverageSummary](shapes-1.md#resourcecoveragesummary)> | body | length ..100 | The list of resource coverages for the Network Security Manager entity. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListPolicies`

- Lists the policies in the account. You can filter the results by status and page through them using `maxResults` and `nextToken`.
- HTTP: `GET /policies` (success 200)
- CLI: `aws network-security-manager list-policies`
- boto3: `list_policies` (client `network-security-manager`)
- IAM actions: `network-security-manager:ListPolicies`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `policies`
- Read-only

Request (`ListPoliciesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in a single call. Valid range: 1-100. To retrieve the remaining results, use the returned `nextToken` value in a subsequent call. |
| `nextToken` | string | query `nextToken` | no | length 1..4096; pattern `^[0-9A-Za-z:/+=_-]+$` | The token for the next page of results. To retrieve the next page, call the operation again and provide this value. When there are no more results, this value is null. |
| `status` | [EntityStatusFilter](shapes-1.md#entitystatusfilter) | query `status` | no |  | Filters the results by status, either `ACTIVE` or `DRAFT`. |

Response (`ListPoliciesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..4096; pattern `^[0-9A-Za-z:/+=_-]+$` | The token for the next page of results. To retrieve the next page, call the operation again and provide this value. When there are no more results, this value is null. |
| `policies` | list<[PolicySummary](shapes-1.md#policysummary)> | body | length ..100 | The list of policies. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `ListPolicies`, lines 5899-5921 of the model file, verbatim): List policies

```json
          {
            "title": "List policies",
            "documentation": "Lists the published policies in the account, one page at a time.",
            "input": {
              "maxResults": 10,
              "status": "ACTIVE"
            },
            "output": {
              "policies": [
                {
                  "policyId": "xyz789",
                  "policyArn": "arn:aws:network-security-manager:us-east-1:123456789012:policy:xyz789",
                  "policyName": "web-app-waf-policy",
                  "status": "ACTIVE",
                  "version": "2",
                  "hasPublishedVersion": true,
                  "firewallType": "WAF",
                  "priority": 2,
                  "updatedAt": "2026-08-20T12:00:00Z"
                }
              ]
            }
          }
```

### `ListPolicySnapshots`

- Lists the snapshots of the specified policy.
- HTTP: `GET /policies/{policyIdentifier}/snapshots` (success 200)
- CLI: `aws network-security-manager list-policy-snapshots`
- boto3: `list_policy_snapshots` (client `network-security-manager`)
- IAM actions: `network-security-manager:ListPolicySnapshots`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `snapshots`
- Read-only

Request (`ListPolicySnapshotsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `policyIdentifier` | string | uri | yes | length 1..1010 | The identifier of the policy. This is the policy's Amazon Resource Name (ARN). |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in a single call. Valid range: 1-100. To retrieve the remaining results, use the returned `nextToken` value in a subsequent call. |
| `nextToken` | string | query `nextToken` | no | length 1..4096; pattern `^[0-9A-Za-z:/+=_-]+$` | The token for the next page of results. To retrieve the next page, call the operation again and provide this value. When there are no more results, this value is null. |

Response (`ListPolicySnapshotsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..4096; pattern `^[0-9A-Za-z:/+=_-]+$` | The token for the next page of results. To retrieve the next page, call the operation again and provide this value. When there are no more results, this value is null. |
| `snapshots` | list<[PolicySummary](shapes-1.md#policysummary)> | body | length ..100 | The snapshots of the policy. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `ListPolicySnapshots`, lines 6037-6058 of the model file, verbatim): List the snapshots of a policy

```json
          {
            "title": "List the snapshots of a policy",
            "documentation": "Lists the immutable snapshots that have been created for a policy.",
            "input": {
              "policyIdentifier": "arn:aws:network-security-manager:us-east-1:123456789012:policy:xyz789",
              "maxResults": 10
            },
            "output": {
              "snapshots": [
                {
                  "policyId": "xyz789",
                  "policyArn": "arn:aws:network-security-manager:us-east-1:123456789012:policy:xyz789:2",
                  "policyName": "web-app-waf-policy",
                  "status": "ACTIVE",
                  "version": "2",
                  "firewallType": "WAF",
                  "priority": 2,
                  "updatedAt": "2026-08-20T12:00:00Z"
                }
              ]
            }
          }
```

### `ListProtectedResourceCoverages`

- Lists the AWS Network Security Manager entities that cover the specified protected resource. You can filter the results by entity type and page through them. You must own the resource.
- HTTP: `GET /resource-coverage/protected-resources` (success 200)
- CLI: `aws network-security-manager list-protected-resource-coverages`
- boto3: `list_protected_resource_coverages` (client `network-security-manager`)
- IAM actions: `network-security-manager:ListProtectedResourceCoverages`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `resourceCoverages`
- Read-only

Request (`ListProtectedResourceCoveragesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | query `resourceArn` | yes | length 20..1010; pattern `^arn(:[a-z0-9]+([.-][a-z0-9]+)*){2}(:([a-z0-9]+([.-][a-z0-9]+)*)?){2}:(.+)$` | The Amazon Resource Name (ARN) of the protected resource to list coverage for. You must own the resource. |
| `entityType` | [ServiceResourceType](shapes-1.md#serviceresourcetype) | query `entityType` | no |  | Filters the results by the type of the entity that covers the resource. The only supported value is `Policy`. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in a single call. Valid range: 1–100. The default value is 100. To retrieve the remaining results, use the returned `nextToken` value in a subsequent call. |
| `nextToken` | string | query `nextToken` | no | length 1..4096; pattern `^[0-9A-Za-z:/+=_-]+$` | The token for the next page of results. To retrieve the next page, call the operation again and provide this value. When there are no more results, this value is null. |

Response (`ListProtectedResourceCoveragesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..4096; pattern `^[0-9A-Za-z:/+=_-]+$` | The token for the next page of results. To retrieve the next page, call the operation again and provide this value. When there are no more results, this value is null. |
| `resourceCoverages` | list<[ResourceCoverageSummary](shapes-1.md#resourcecoveragesummary)> | body | length ..100 | The list of resource coverages for the protected resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListResourceAssociations`

- Lists the resources associated with the specified resource.
- HTTP: `GET /resource-associations` (success 200)
- CLI: `aws network-security-manager list-resource-associations`
- boto3: `list_resource_associations` (client `network-security-manager`)
- IAM actions: `network-security-manager:ListResourceAssociations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `resourceAssociations`
- Read-only

Request (`ListResourceAssociationsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceIdentifier` | string | query `resourceIdentifier` | yes | length 1..1010 | The identifier of the resource to list associations for. This is the resource's Amazon Resource Name (ARN). |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in a single call. Valid range: 1-100. To retrieve the remaining results, use the returned `nextToken` value in a subsequent call. |
| `nextToken` | string | query `nextToken` | no | length 1..4096; pattern `^[0-9A-Za-z:/+=_-]+$` | The token for the next page of results. To retrieve the next page, call the operation again and provide this value. When there are no more results, this value is null. |

Response (`ListResourceAssociationsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..4096; pattern `^[0-9A-Za-z:/+=_-]+$` | The token for the next page of results. To retrieve the next page, call the operation again and provide this value. When there are no more results, this value is null. |
| `resourceAssociations` | list<[ResourceAssociation](shapes-1.md#resourceassociation)> | body | length ..100 | The list of resource associations. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `ListResourceAssociations`, lines 6282-6301 of the model file, verbatim): List what references a rule

```json
          {
            "title": "List what references a rule",
            "documentation": "Lists the resources that reference the given rule, such as the templates and policies it is associated with.",
            "input": {
              "resourceIdentifier": "arn:aws:network-security-manager:us-east-1:123456789012:rule:abc123",
              "maxResults": 10
            },
            "output": {
              "resourceAssociations": [
                {
                  "arn": "arn:aws:network-security-manager:us-east-1:123456789012:template:xyz789",
                  "resourceType": "Template"
                },
                {
                  "arn": "arn:aws:network-security-manager:us-east-1:123456789012:policy:xyz789",
                  "resourceType": "Policy"
                }
              ]
            }
          }
```

### `ListResourceSynchronizationStatuses`

- Lists the synchronization statuses of the resources covered by the specified deployment. You can filter the results by synchronization status and page through them.
- HTTP: `GET /resource-sync-statuses` (success 200)
- CLI: `aws network-security-manager list-resource-synchronization-statuses`
- boto3: `list_resource_synchronization_statuses` (client `network-security-manager`)
- IAM actions: `network-security-manager:ListResourceSynchronizationStatuses`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `resourceSynchronizationStatuses`
- Read-only

Request (`ListResourceSynchronizationStatusesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `deploymentIdentifier` | string | query `deploymentIdentifier` | yes | length 1..1010 | The identifier of the deployment to list synchronization statuses for. This is the deployment's Amazon Resource Name (ARN). |
| `synchronizationStatus` | [SynchronizationStatus](shapes-1.md#synchronizationstatus) | query `synchronizationStatus` | no |  | Filters the results by synchronization status, such as `IN_SYNC` or `OUT_OF_SYNC`. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in a single call. Valid range: 1-100. To retrieve the remaining results, use the returned `nextToken` value in a subsequent call. |
| `nextToken` | string | query `nextToken` | no | length 1..4096; pattern `^[0-9A-Za-z:/+=_-]+$` | The token for the next page of results. To retrieve the next page, call the operation again and provide this value. When there are no more results, this value is null. |

Response (`ListResourceSynchronizationStatusesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..4096; pattern `^[0-9A-Za-z:/+=_-]+$` | The token for the next page of results. To retrieve the next page, call the operation again and provide this value. When there are no more results, this value is null. |
| `resourceSynchronizationStatuses` | list<[ResourceSynchronizationStatusSummary](shapes-1.md#resourcesynchronizationstatussummary)> | body | length ..100 | The list of resource synchronization statuses. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `ListResourceSynchronizationStatuses`, lines 6408-6436 of the model file, verbatim): List out-of-sync resources for a deployment

```json
          {
            "title": "List out-of-sync resources for a deployment",
            "documentation": "Lists the resources tracked by a deployment that are out of sync, including the structured reason. Here a CloudFront distribution has no web ACL where the policy requires one.",
            "input": {
              "deploymentIdentifier": "arn:aws:network-security-manager:us-east-1:123456789012:deployment:def456",
              "synchronizationStatus": "OUT_OF_SYNC",
              "maxResults": 10
            },
            "output": {
              "resourceSynchronizationStatuses": [
                {
                  "synchronizationStatus": "OUT_OF_SYNC",
                  "accountId": "123456789012",
                  "resourceArn": "arn:aws:cloudfront::123456789012:distribution/EDFDVBD6EXAMPLE",
                  "deploymentArn": "arn:aws:network-security-manager:us-east-1:123456789012:deployment:def456",
                  "resourceType": "AWS::CloudFront::Distribution",
                  "updatedAt": "2026-08-20T12:00:00Z",
                  "outOfSyncReasons": {
                    "reasons": {
                      "WAF": {
                        "missingFirewall": "No web ACL is associated with the resource"
                      }
                    }
                  },
                  "evaluatedAt": "2026-08-20T12:00:00Z"
                }
              ]
            }
          }
```

### `ListRuleSnapshots`

- Lists the snapshots of the specified rule.
- HTTP: `GET /rules/{ruleIdentifier}/snapshots` (success 200)
- CLI: `aws network-security-manager list-rule-snapshots`
- boto3: `list_rule_snapshots` (client `network-security-manager`)
- IAM actions: `network-security-manager:ListRuleSnapshots`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `snapshots`
- Read-only

Request (`ListRuleSnapshotsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ruleIdentifier` | string | uri | yes | length 1..1010 | The identifier of the rule. This is the rule's Amazon Resource Name (ARN). |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in a single call. Valid range: 1-100. To retrieve the remaining results, use the returned `nextToken` value in a subsequent call. |
| `nextToken` | string | query `nextToken` | no | length 1..4096; pattern `^[0-9A-Za-z:/+=_-]+$` | The token for the next page of results. To retrieve the next page, call the operation again and provide this value. When there are no more results, this value is null. |

Response (`ListRuleSnapshotsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..4096; pattern `^[0-9A-Za-z:/+=_-]+$` | The token for the next page of results. To retrieve the next page, call the operation again and provide this value. When there are no more results, this value is null. |
| `snapshots` | list<[RuleSummary](shapes-1.md#rulesummary)> | body | length ..100 | The snapshots of the rule. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `ListRuleSnapshots`, lines 6556-6587 of the model file, verbatim): List the snapshots of a rule

```json
          {
            "title": "List the snapshots of a rule",
            "documentation": "Lists the immutable snapshots that have been created for a rule.",
            "input": {
              "ruleIdentifier": "arn:aws:network-security-manager:us-east-1:123456789012:rule:abc123",
              "maxResults": 10
            },
            "output": {
              "snapshots": [
                {
                  "ruleId": "abc123",
                  "ruleArn": "arn:aws:network-security-manager:us-east-1:123456789012:rule:abc123:2",
                  "ruleName": "block-known-bad-ips",
                  "firewallType": "WAF",
                  "ruleType": "INSPECTION",
                  "status": "ACTIVE",
                  "version": "2",
                  "updatedAt": "2026-08-20T12:00:00Z"
                },
                {
                  "ruleId": "abc123",
                  "ruleArn": "arn:aws:network-security-manager:us-east-1:123456789012:rule:abc123:3",
                  "ruleName": "block-known-bad-ips",
                  "firewallType": "WAF",
                  "ruleType": "INSPECTION",
                  "status": "ACTIVE",
                  "version": "3",
                  "updatedAt": "2026-08-21T09:30:00Z"
                }
              ]
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/network-security-manager/service/2025-10-30/network-security-manager-2025-10-30.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_network-security-manager.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/network-security-manager/2025-10-30/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- 16 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/network-security-manager/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
