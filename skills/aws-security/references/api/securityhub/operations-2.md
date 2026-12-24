---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/securityhub/service/2018-10-26/securityhub-2018-10-26.json
---

# AWS SecurityHub operations (securityhub) (part 2/5)

## Signature / Usage

Operations of `securityhub` (sdkId `SecurityHub`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `DeleteActionTarget`

- Deletes a custom action target from Security Hub CSPM.<br>Deleting a custom action target does not affect any findings or insights that were already sent to Amazon CloudWatch Events using the custom action.
- HTTP: `DELETE /actionTargets/{ActionTargetArn+}` (success 200)
- CLI: `aws securityhub delete-action-target`
- boto3: `delete_action_target` (client `securityhub`)
- IAM actions: `securityhub:DeleteActionTarget`

Request (`DeleteActionTargetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ActionTargetArn` | string | uri | yes | pattern `\S` | The Amazon Resource Name (ARN) of the custom action target to delete. |

Response (`DeleteActionTargetResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ActionTargetArn` | string | body | pattern `\S` | The ARN of the custom action target that was deleted. |

Errors: [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `DeleteActionTarget`, lines 26625-26634 of the model file, verbatim): To delete a custom action target

```json
          {
            "title": "To delete a custom action target",
            "documentation": "The following example deletes a custom action target that triggers target actions in Amazon CloudWatch Events. Deleting a custom action target doesn't affect findings or insights that were already sent to CloudWatch Events based on the custom action.",
            "input": {
              "ActionTargetArn": "arn:aws:securityhub:us-west-1:123456789012:action/custom/Remediation"
            },
            "output": {
              "ActionTargetArn": "arn:aws:securityhub:us-west-1:123456789012:action/custom/Remediation"
            }
          }
```

### `DeleteAggregatorV2`

- Deletes the Aggregator V2.
- HTTP: `DELETE /aggregatorv2/delete/{AggregatorV2Arn+}` (success 200)
- CLI: `aws securityhub delete-aggregator-v2`
- boto3: `delete_aggregator_v2` (client `securityhub`)
- IAM actions: `securityhub:DeleteAggregatorV2`

Request (`DeleteAggregatorV2Request`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AggregatorV2Arn` | string | uri | yes | pattern `\S` | The ARN of the Aggregator V2. |

Response (`DeleteAggregatorV2Response`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-5.md#conflictexception), [`InternalServerException`](shapes-6.md#internalserverexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

### `DeleteAutomationRuleV2`

- Deletes a V2 automation rule.
- HTTP: `DELETE /automationrulesv2/{Identifier}` (success 200)
- CLI: `aws securityhub delete-automation-rule-v2`
- boto3: `delete_automation_rule_v2` (client `securityhub`)
- IAM actions: `securityhub:DeleteAutomationRuleV2`

Request (`DeleteAutomationRuleV2Request`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Identifier` | string | uri | yes | pattern `\S` | The ARN of the V2 automation rule. |

Response (`DeleteAutomationRuleV2Response`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-5.md#conflictexception), [`InternalServerException`](shapes-6.md#internalserverexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

### `DeleteConfigurationPolicy`

- Deletes a configuration policy. Only the Security Hub CSPM delegated administrator can invoke this operation from the home Region. For the deletion to succeed, you must first disassociate a configuration policy from target accounts, organizational units, or the root by invoking the `StartConfigurationPolicyDisassociation` operation.
- HTTP: `DELETE /configurationPolicy/{Identifier}` (success 200)
- CLI: `aws securityhub delete-configuration-policy`
- boto3: `delete_configuration_policy` (client `securityhub`)
- IAM actions: `securityhub:DeleteConfigurationPolicy`

Request (`DeleteConfigurationPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Identifier` | string | uri | yes | pattern `\S` | The Amazon Resource Name (ARN) or universally unique identifier (UUID) of the configuration policy. |

Response (`DeleteConfigurationPolicyResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception), [`ResourceConflictException`](shapes-7.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `DeleteConfigurationPolicy`, lines 26829-26835 of the model file, verbatim): To delete a configuration policy

```json
          {
            "title": "To delete a configuration policy",
            "documentation": "This operation deletes the specified configuration policy.",
            "input": {
              "Identifier": "arn:aws:securityhub:us-east-1:123456789012:configuration-policy/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
            }
          }
```

### `DeleteConnector`

- Deletes a CSPM connector. When you delete a connector, Security Hub CSPM stops ingesting findings and resource data from the connected cloud provider environment.
- HTTP: `DELETE /connectors/{ConnectorId+}` (success 200)
- CLI: `aws securityhub delete-connector`
- boto3: `delete_connector` (client `securityhub`)
- IAM actions: `securityhub:DeleteConnector`

Request (`DeleteConnectorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConnectorId` | string | uri | yes | pattern `\S` | The unique identifier of the connector to delete. |

Response (`DeleteConnectorResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `EnablementStatus` | [CspmEnablementStatus](shapes-5.md#cspmenablementstatus) | body |  | The enablement status of the connector after the delete request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-5.md#conflictexception), [`InternalServerException`](shapes-6.md#internalserverexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

Example from the model (`smithy.api#examples` of `DeleteConnector`, lines 26901-26910 of the model file, verbatim): To delete a CSPM connector

```json
          {
            "title": "To delete a CSPM connector",
            "documentation": "This operation deletes a CSPM connector.",
            "input": {
              "ConnectorId": "cspm-a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
            },
            "output": {
              "EnablementStatus": "PENDING_DELETION"
            }
          }
```

### `DeleteConnectorV2`

- Grants permission to delete a connectorV2.
- HTTP: `DELETE /connectorsv2/{ConnectorId+}` (success 200)
- CLI: `aws securityhub delete-connector-v2`
- boto3: `delete_connector_v2` (client `securityhub`)
- IAM actions: `securityhub:DeleteConnectorV2`

Request (`DeleteConnectorV2Request`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConnectorId` | string | uri | yes | pattern `\S` | The UUID of the connectorV2 to identify connectorV2 resource. |

Response (`DeleteConnectorV2Response`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `EnablementStatus` | [EnablementStatus](shapes-5.md#enablementstatus) | body |  | The enablement status of the connector after deletion. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-5.md#conflictexception), [`InternalServerException`](shapes-6.md#internalserverexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

### `DeleteFindingAggregator`

- Note:<br>The aggregation Region is now called the home Region.<br>Deletes a finding aggregator. When you delete the finding aggregator, you stop cross-Region aggregation. Finding replication stops occurring from the linked Regions to the home Region.<br>When you stop cross-Region aggregation, findings that were already replicated and sent to the home Region are still visible from the home Region. However, new findings and finding updates are no longer replicated and sent to the home Region.
- HTTP: `DELETE /findingAggregator/delete/{FindingAggregatorArn+}` (success 200)
- CLI: `aws securityhub delete-finding-aggregator`
- boto3: `delete_finding_aggregator` (client `securityhub`)
- IAM actions: `securityhub:DeleteFindingAggregator`

Request (`DeleteFindingAggregatorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FindingAggregatorArn` | string | uri | yes | pattern `\S` | The ARN of the finding aggregator to delete. To obtain the ARN, use `ListFindingAggregators`. |

Response (`DeleteFindingAggregatorResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `DeleteFindingAggregator`, lines 27047-27053 of the model file, verbatim): To delete a finding aggregator

```json
          {
            "title": "To delete a finding aggregator",
            "documentation": "The following example deletes a finding aggregator in Security Hub. Deleting the finding aggregator stops cross-Region aggregation. This operation produces no output.",
            "input": {
              "FindingAggregatorArn": "arn:aws:securityhub:us-east-1:123456789012:finding-aggregator/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
            }
          }
```

### `DeleteInsight`

- Deletes the insight specified by the `InsightArn`.
- HTTP: `DELETE /insights/{InsightArn+}` (success 200)
- CLI: `aws securityhub delete-insight`
- boto3: `delete_insight` (client `securityhub`)
- IAM actions: `securityhub:DeleteInsight`

Request (`DeleteInsightRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `InsightArn` | string | uri | yes | pattern `\S` | The ARN of the insight to delete. |

Response (`DeleteInsightResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `InsightArn` | string | body | pattern `\S` | The ARN of the insight that was deleted. |

Errors: [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `DeleteInsight`, lines 27113-27122 of the model file, verbatim): To delete a custom insight

```json
          {
            "title": "To delete a custom insight",
            "documentation": "The following example deletes a custom insight in Security Hub.",
            "input": {
              "InsightArn": "arn:aws:securityhub:us-west-1:123456789012:insight/123456789012/custom/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
            },
            "output": {
              "InsightArn": "arn:aws:securityhub:eu-central-1:123456789012:insight/123456789012/custom/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
            }
          }
```

### `DeleteInvitations`

- Note:<br>We recommend using Organizations instead of Security Hub CSPM invitations to manage your member accounts. For information, see [Managing Security Hub CSPM administrator and member accounts with Organizations](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-accounts-orgs.html) in the Security Hub CSPM User Guide.<br>Deletes invitations to become a Security Hub CSPM member account.<br>A Security Hub CSPM administrator account can use this operation to delete invitations sent to one or more prospective member accounts.<br>This operation is only used to delete invitations that are sent to prospective member accounts that aren't part of an Amazon Web Services organization. Organization accounts don't receive invitations.
- HTTP: `POST /invitations/delete` (success 200)
- CLI: `aws securityhub delete-invitations`
- boto3: `delete_invitations` (client `securityhub`)
- IAM actions: `securityhub:DeleteInvitations`

Request (`DeleteInvitationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountIds` | list<string> | body | yes |  | The list of member account IDs that received the invitations you want to delete. |

Response (`DeleteInvitationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `UnprocessedAccounts` | list<[Result](shapes-7.md#result)> | body |  | The list of Amazon Web Services accounts for which the invitations were not deleted. For each account, the list includes the account ID and the email address. |

Errors: [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `DeleteInvitations`, lines 27191-27202 of the model file, verbatim): To delete a custom insight

```json
          {
            "title": "To delete a custom insight",
            "documentation": "The following example deletes an invitation sent by the Security Hub administrator account to a prospective member account. This operation is used only for invitations sent to accounts that aren't part of an organization. Organization accounts don't receive invitations.",
            "input": {
              "AccountIds": [
                "123456789012"
              ]
            },
            "output": {
              "UnprocessedAccounts": []
            }
          }
```

### `DeleteMembers`

- Deletes the specified member accounts from Security Hub CSPM.<br>You can invoke this API only to delete accounts that became members through invitation. You can't invoke this API to delete accounts that belong to an Organizations organization.
- HTTP: `POST /members/delete` (success 200)
- CLI: `aws securityhub delete-members`
- boto3: `delete_members` (client `securityhub`)
- IAM actions: `securityhub:DeleteMembers`

Request (`DeleteMembersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountIds` | list<string> | body | yes |  | The list of account IDs for the member accounts to delete. |

Response (`DeleteMembersResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `UnprocessedAccounts` | list<[Result](shapes-7.md#result)> | body |  | The list of Amazon Web Services accounts that were not deleted. For each account, the list includes the account ID and the email address. |

Errors: [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `DeleteMembers`, lines 27269-27281 of the model file, verbatim): To delete a member account

```json
          {
            "title": "To delete a member account",
            "documentation": "The following example deletes the specified member account from Security Hub. This operation can be used to delete member accounts that are part of an organization or that were invited manually.",
            "input": {
              "AccountIds": [
                "123456789111",
                "123456789222"
              ]
            },
            "output": {
              "UnprocessedAccounts": []
            }
          }
```

### `DescribeActionTargets`

- Returns a list of the custom action targets in Security Hub CSPM in your account.
- HTTP: `POST /actionTargets/get` (success 200)
- CLI: `aws securityhub describe-action-targets`
- boto3: `describe_action_targets` (client `securityhub`)
- IAM actions: `securityhub:DescribeActionTargets`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ActionTargets`, pageSize `MaxResults`

Request (`DescribeActionTargetsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ActionTargetArns` | list<string> | body | no |  | A list of custom action target ARNs for the custom action targets to retrieve. |
| `NextToken` | string | body | no |  | The token that is required for pagination. On your first call to the `DescribeActionTargets` operation, set the value of this parameter to `NULL`.<br>For subsequent calls to the operation, to continue listing data, set the value of this parameter to the value returned from the previous response. |
| `MaxResults` | integer | body | no | range 1..100 | The maximum number of results to return. |

Response (`DescribeActionTargetsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ActionTargets` | list<[ActionTarget](shapes-1.md#actiontarget)> | body |  | A list of `ActionTarget` objects. Each object includes the `ActionTargetArn`, `Description`, and `Name` of a custom action target available in Security Hub CSPM. |
| `NextToken` | string | body |  | The pagination token to use to request the next page of results. |

Errors: [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `DescribeActionTargets`, lines 27732-27749 of the model file, verbatim): To return custom action targets

```json
          {
            "title": "To return custom action targets",
            "documentation": "The following example returns a list of custom action targets. You use custom actions on findings and insights in Security Hub to trigger target actions in Amazon CloudWatch Events.",
            "input": {
              "ActionTargetArns": [
                "arn:aws:securityhub:us-west-1:123456789012:action/custom/Remediation"
              ]
            },
            "output": {
              "ActionTargets": [
                {
                  "ActionTargetArn": "arn:aws:securityhub:us-west-1:123456789012:action/custom/Remediation",
                  "Description": "Action to send the finding for remediation tracking",
                  "Name": "Send to remediation"
                }
              ]
            }
          }
```

### `DescribeHub`

- Returns details about the Hub resource in your account, including the `HubArn` and the time when you enabled Security Hub CSPM.
- HTTP: `GET /accounts` (success 200)
- CLI: `aws securityhub describe-hub`
- boto3: `describe_hub` (client `securityhub`)
- IAM actions: `securityhub:DescribeHub`

Request (`DescribeHubRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `HubArn` | string | query `HubArn` | no | pattern `\S` | The ARN of the Hub resource to retrieve. |

Response (`DescribeHubResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `HubArn` | string | body | pattern `\S` | The ARN of the Hub resource that was retrieved. |
| `SubscribedAt` | string | body | pattern `\S` | The date and time when Security Hub CSPM was enabled in the account. |
| `AutoEnableControls` | boolean | body |  | Whether to automatically enable new controls when they are added to standards that are enabled.<br>If set to `true`, then new controls for enabled standards are enabled automatically. If set to `false`, then new controls are not enabled.<br>When you automatically enable new controls, you can interact with the controls in the console and programmatically immediately after release. However, automatically enabled controls have a temporary default status of `DISABLED`. It can take up to several days for Security Hub CSPM to process the control release and designate the control as `ENABLED` in your account. During the processing period, you can manually enable or disable a control, and Security Hub CSPM will maintain that designation regardless of whether you have `AutoEnableControls` set to `true`. |
| `ControlFindingGenerator` | [ControlFindingGenerator](shapes-5.md#controlfindinggenerator) | body |  | Specifies whether the calling account has consolidated control findings turned on. If the value for this field is set to `SECURITY_CONTROL`, Security Hub CSPM generates a single finding for a control check even when the check applies to multiple enabled standards.<br>If the value for this field is set to `STANDARD_CONTROL`, Security Hub CSPM generates separate findings for a control check when the check applies to multiple enabled standards.<br>The value for this field in a member account matches the value in the administrator account. For accounts that aren't part of an organization, the default value of this field is `SECURITY_CONTROL` if you enabled Security Hub CSPM on or after February 23, 2023. |

Errors: [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `DescribeHub`, lines 27840-27852 of the model file, verbatim): To return details about Hub resource

```json
          {
            "title": "To return details about Hub resource",
            "documentation": "The following example returns details about the Hub resource in the calling account. The Hub resource represents the implementation of  the AWS Security Hub service in the calling account.",
            "input": {
              "HubArn": "arn:aws:securityhub:us-west-1:123456789012:hub/default"
            },
            "output": {
              "HubArn": "arn:aws:securityhub:us-west-1:123456789012:hub/default",
              "SubscribedAt": "2019-11-19T23:15:10.046Z",
              "AutoEnableControls": true,
              "ControlFindingGenerator": "SECURITY_CONTROL"
            }
          }
```

### `DescribeOrganizationConfiguration`

- Returns information about the way your organization is configured in Security Hub CSPM. Only the Security Hub CSPM administrator account can invoke this operation.
- HTTP: `GET /organization/configuration` (success 200)
- CLI: `aws securityhub describe-organization-configuration`
- boto3: `describe_organization_configuration` (client `securityhub`)
- IAM actions: `securityhub:DescribeOrganizationConfiguration`

Request (`DescribeOrganizationConfigurationRequest`):

(no members)

Response (`DescribeOrganizationConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AutoEnable` | boolean | body |  | Whether to automatically enable Security Hub CSPM in new member accounts when they join the organization.<br>If set to `true`, then Security Hub CSPM is automatically enabled in new accounts. If set to `false`, then Security Hub CSPM isn't enabled in new accounts automatically. The default value is `false`.<br>If the `ConfigurationType` of your organization is set to `CENTRAL`, then this field is set to `false` and can't be changed in the home Region and linked Regions. However, in that case, the delegated administrator can create a configuration policy in which Security Hub CSPM is enabled and associate the policy with new organization accounts. |
| `MemberAccountLimitReached` | boolean | body |  | Whether the maximum number of allowed member accounts are already associated with the Security Hub CSPM administrator account. |
| `AutoEnableStandards` | [AutoEnableStandards](shapes-1.md#autoenablestandards) | body |  | Whether to automatically enable Security Hub CSPM [default standards](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-standards-enable-disable.html) in new member accounts when they join the organization.<br>If equal to `DEFAULT`, then Security Hub CSPM default standards are automatically enabled for new member accounts. If equal to `NONE`, then default standards are not automatically enabled for new member accounts. The default value of this parameter is equal to `DEFAULT`.<br>If the `ConfigurationType` of your organization is set to `CENTRAL`, then this field is set to `NONE` and can't be changed in the home Region and linked Regions. However, in that case, the delegated administrator can create a configuration policy in which specific security standards are enabled and associate the policy with new organization accounts. |
| `OrganizationConfiguration` | [OrganizationConfiguration](shapes-6.md#organizationconfiguration) | body |  |  |

Errors: [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception)

Example from the model (`smithy.api#examples` of `DescribeOrganizationConfiguration`, lines 27933-27945 of the model file, verbatim): To get information about organization configuration

```json
          {
            "title": "To get information about organization configuration",
            "documentation": "This operation provides information about the way your organization is configured in Security Hub. Only a Security Hub administrator account can invoke this operation.",
            "output": {
              "AutoEnable": false,
              "MemberAccountLimitReached": false,
              "AutoEnableStandards": "NONE",
              "OrganizationConfiguration": {
                "ConfigurationType": "CENTRAL",
                "Status": "ENABLED"
              }
            }
          }
```

### `DescribeProducts`

- Returns information about product integrations in Security Hub CSPM.<br>You can optionally provide an integration ARN. If you provide an integration ARN, then the results only include that integration.<br>If you don't provide an integration ARN, then the results include all of the available product integrations.
- HTTP: `GET /products` (success 200)
- CLI: `aws securityhub describe-products`
- boto3: `describe_products` (client `securityhub`)
- IAM actions: `securityhub:DescribeProducts`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Products`, pageSize `MaxResults`

Request (`DescribeProductsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | query `NextToken` | no |  | The token that is required for pagination. On your first call to the `DescribeProducts` operation, set the value of this parameter to `NULL`.<br>For subsequent calls to the operation, to continue listing data, set the value of this parameter to the value returned from the previous response. |
| `MaxResults` | integer | query `MaxResults` | no | range 1..100 | The maximum number of results to return. |
| `ProductArn` | string | query `ProductArn` | no | pattern `\S` | The ARN of the integration to return. |

Response (`DescribeProductsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Products` | list<[Product](shapes-6.md#product)> | body |  | A list of products, including details for each product. |
| `NextToken` | string | body |  | The pagination token to use to request the next page of results. |

Errors: [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception)

### `DescribeProductsV2`

- Gets information about the product integration.
- HTTP: `GET /productsV2` (success 200)
- CLI: `aws securityhub describe-products-v2`
- boto3: `describe_products_v2` (client `securityhub`)
- IAM actions: `securityhub:DescribeProductsV2`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ProductsV2`, pageSize `MaxResults`

Request (`DescribeProductsV2Request`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | query `NextToken` | no |  | The token required for pagination. On your first call, set the value of this parameter to `NULL`. For subsequent calls, to continue listing data, set the value of this parameter to the value returned in the previous response. |
| `MaxResults` | integer | query `MaxResults` | no | range 1..100 | The maximum number of results to return. |

Response (`DescribeProductsV2Response`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ProductsV2` | list<[ProductV2](shapes-6.md#productv2)> | body |  | Gets information about the product integration. |
| `NextToken` | string | body |  | The pagination token to use to request the next page of results. Otherwise, this parameter is null. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-5.md#conflictexception), [`InternalServerException`](shapes-6.md#internalserverexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

### `DescribeSecurityHubV2`

- Returns details about the service resource in your account.
- HTTP: `GET /hubv2` (success 200)
- CLI: `aws securityhub describe-security-hub-v2`
- boto3: `describe_security_hub_v2` (client `securityhub`)
- IAM actions: `securityhub:DescribeSecurityHubV2`

Request (`DescribeSecurityHubV2Request`):

(no members)

Response (`DescribeSecurityHubV2Response`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `HubV2Arn` | string | body | pattern `\S` | The ARN of the service resource. |
| `SubscribedAt` | string | body |  | The date and time when the service was enabled in the account. |
| `Features` | map<string, [FeatureDetail](shapes-5.md#featuredetail)> | body |  | A map of opt-in features and their current status and metadata for the account in the current Region. |
| `SecurityHubPlan` | [SecurityHubPlan](shapes-9.md#securityhubplan) | body |  | The Security Hub plan for the account in the current Amazon Web Services Region. Valid values are the following:<br>- `SECURITYHUB` - The standard Security Hub plan.<br>- `SECURITYHUB_ESSENTIALS` - The Security Hub Essentials plan, which includes opt-in capabilities you can use, such as network scanning (`NETWORK_SCANNING`), that aren't available with the `SECURITYHUB` plan.<br>After a call to `UpdateSecurityHubV2`, this value can take a short time to show the new plan. |

Errors: [`InternalServerException`](shapes-6.md#internalserverexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

### `DescribeStandards`

- Returns a list of the available standards in Security Hub CSPM.<br>For each standard, the results include the standard ARN, the name, and a description.
- HTTP: `GET /standards` (success 200)
- CLI: `aws securityhub describe-standards`
- boto3: `describe_standards` (client `securityhub`)
- IAM actions: `securityhub:DescribeStandards`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Standards`, pageSize `MaxResults`

Request (`DescribeStandardsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | query `NextToken` | no |  | The token that is required for pagination. On your first call to the `DescribeStandards` operation, set the value of this parameter to `NULL`.<br>For subsequent calls to the operation, to continue listing data, set the value of this parameter to the value returned from the previous response. |
| `MaxResults` | integer | query `MaxResults` | no | range 1..100 | The maximum number of standards to return. |
| `Providers` | list<[StandardsProvider](shapes-8.md#standardsprovider)> | query `Providers` | no |  | A list of cloud providers to filter the standards by. For example, specify `Azure` to return only standards that evaluate Azure resources, or `GCP` to return only standards that evaluate GCP resources. |

Response (`DescribeStandardsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Standards` | list<[Standard](shapes-8.md#standard)> | body |  | A list of available standards. |
| `NextToken` | string | body |  | The pagination token to use to request the next page of results. |

Errors: [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception)

Example from the model (`smithy.api#examples` of `DescribeStandards`, lines 28289-28312 of the model file, verbatim): To get available Azure security standards

```json
          {
            "title": "To get available Azure security standards",
            "documentation": "The following example returns a list of available security standards from a specified provider.",
            "input": {
              "Providers": [
                "Azure"
              ]
            },
            "output": {
              "Standards": [
                {
                  "StandardsArn": "arn:aws:securityhub:us-west-1::standards/cis-azure-foundations-benchmark/v/4.0.0",
                  "Name": "CIS Azure Foundations Benchmark v4.0.0",
                  "Description": "The Center for Internet Security (CIS) Microsoft Azure Foundations Benchmark v4.0.0 is a set of security configuration best practices for Azure. This Security Hub standard automatically checks your compliance readiness against a subset of CIS requirements.",
                  "EnabledByDefault": false,
                  "StandardsManagedBy": {
                    "Company": "AWS",
                    "Product": "Security Hub"
                  },
                  "Provider": "Azure"
                }
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `DescribeStandards`, lines 28313-28336 of the model file, verbatim): To get available GCP security standards

```json
          {
            "title": "To get available GCP security standards",
            "documentation": "The following example returns a list of available security standards from a specified provider.",
            "input": {
              "Providers": [
                "GCP"
              ]
            },
            "output": {
              "Standards": [
                {
                  "StandardsArn": "arn:aws:securityhub:us-west-1::standards/cis-gcp-foundation-benchmark/v/4.0.0",
                  "Name": "CIS Google Cloud Platform Foundation Benchmark v4.0.0",
                  "Description": "The Center for Internet Security (CIS) Google Cloud Platform Foundation Benchmark v4.0.0 is a set of security configuration best practices for Google Cloud Platform. This Security Hub standard automatically checks your compliance readiness against a subset of CIS requirements.",
                  "EnabledByDefault": false,
                  "StandardsManagedBy": {
                    "Company": "AWS",
                    "Product": "Security Hub"
                  },
                  "Provider": "GCP"
                }
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `DescribeStandards`, lines 28337-28410 of the model file, verbatim): To get available Security Hub standards

```json
          {
            "title": "To get available Security Hub standards",
            "documentation": "The following example returns a list of available security standards in Security Hub.",
            "output": {
              "Standards": [
                {
                  "StandardsArn": "arn:aws:securityhub:us-west-1::standards/aws-foundational-security-best-practices/v/1.0.0",
                  "Name": "AWS Foundational Security Best Practices v1.0.0",
                  "Description": "The AWS Foundational Security Best Practices standard is a set of automated security checks that detect when AWS accounts and deployed resources do not align to security best practices. The standard is defined by AWS security experts. This curated set of controls helps improve your security posture in AWS, and cover AWS's most popular and foundational services.",
                  "EnabledByDefault": true,
                  "StandardsManagedBy": {
                    "Company": "AWS",
                    "Product": "Security Hub"
                  },
                  "Provider": "AWS"
                },
                {
                  "StandardsArn": "arn:aws:securityhub:us-west-1::ruleset/cis-aws-foundations-benchmark/v/1.2.0",
                  "Name": "CIS AWS Foundations Benchmark v1.2.0",
                  "Description": "The Center for Internet Security (CIS) AWS Foundations Benchmark v1.2.0 is a set of security configuration best practices for AWS. This Security Hub standard automatically checks for your compliance readiness against a subset of CIS requirements.",
                  "EnabledByDefault": true,
                  "StandardsManagedBy": {
                    "Company": "AWS",
                    "Product": "Security Hub"
                  },
                  "Provider": "AWS"
                },
                {
                  "StandardsArn": "arn:aws::securityhub:us-west-1::standards/cis-aws-foundations-benchmark/v/1.4.0",
                  "Name": "CIS AWS Foundations Benchmark v1.4.0",
                  "Description": "The Center for Internet Security (CIS) AWS Foundations Benchmark v1.4.0 is a set of security configuration best practices for AWS. This Security Hub standard automatically checks for your compliance readiness against a subset of CIS requirements.",
                  "EnabledByDefault": false,
                  "StandardsManagedBy": {
                    "Company": "AWS",
                    "Product": "Security Hub"
                  },
                  "Provider": "AWS"
                },
                {
                  "StandardsArn": "arn:aws:securityhub:us-west-1::standards/pci-dss/v/3.2.1",
                  "Name": "PCI DSS v3.2.1",
                  "Description": "The Payment Card Industry Data Security Standard (PCI DSS) v3.2.1 is an information security standard for entities that store, process, and/or transmit cardholder data. This Security Hub standard automatically checks for your compliance readiness against a subset of PCI DSS requirements.",
                  "EnabledByDefault": false,
                  "StandardsManagedBy": {
                    "Company": "AWS",
                    "Product": "Security Hub"
                  },
                  "Provider": "AWS"
                },
                {
                  "StandardsArn": "arn:aws:securityhub:us-west-1::standards/cis-azure-foundations-benchmark/v/4.0.0",
                  "Name": "CIS Azure Foundations Benchmark v4.0.0",
                  "Description": "The Center for Internet Security (CIS) Microsoft Azure Foundations Benchmark v4.0.0 is a set of security configuration best practices for Azure. This Security Hub standard automatically checks your compliance readiness against a subset of CIS requirements.",
                  "EnabledByDefault": false,
                  "StandardsManagedBy": {
                    "Company": "AWS",
                    "Product": "Security Hub"
                  },
                  "Provider": "Azure"
                },
                {
                  "StandardsArn": "arn:aws:securityhub:us-west-1::standards/cis-gcp-foundation-benchmark/v/4.0.0",
                  "Name": "CIS Google Cloud Platform Foundation Benchmark v4.0.0",
                  "Description": "The Center for Internet Security (CIS) Google Cloud Platform Foundation Benchmark v4.0.0 is a set of security configuration best practices for Google Cloud Platform. This Security Hub standard automatically checks your compliance readiness against a subset of CIS requirements.",
                  "EnabledByDefault": false,
                  "StandardsManagedBy": {
                    "Company": "AWS",
                    "Product": "Security Hub"
                  },
                  "Provider": "GCP"
                }
              ]
            }
          }
```

### `DescribeStandardsControls`

- Returns a list of security standards controls.<br>For each control, the results include information about whether it is currently enabled, the severity, and a link to remediation information.<br>This operation returns an empty list for standard subscriptions where `StandardsControlsUpdatable` has value `NOT_READY_FOR_UPDATES`.
- HTTP: `GET /standards/controls/{StandardsSubscriptionArn+}` (success 200)
- CLI: `aws securityhub describe-standards-controls`
- boto3: `describe_standards_controls` (client `securityhub`)
- IAM actions: `securityhub:DescribeStandardsControls`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Controls`, pageSize `MaxResults`

Request (`DescribeStandardsControlsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `StandardsSubscriptionArn` | string | uri | yes | pattern `\S` | The ARN of a resource that represents your subscription to a supported standard. To get the subscription ARNs of the standards you have enabled, use the `GetEnabledStandards` operation. |
| `NextToken` | string | query `NextToken` | no |  | The token that is required for pagination. On your first call to the `DescribeStandardsControls` operation, set the value of this parameter to `NULL`.<br>For subsequent calls to the operation, to continue listing data, set the value of this parameter to the value returned from the previous response. |
| `MaxResults` | integer | query `MaxResults` | no | range 1..100 | The maximum number of security standard controls to return. |

Response (`DescribeStandardsControlsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Controls` | list<[StandardsControl](shapes-8.md#standardscontrol)> | body |  | A list of security standards controls. |
| `NextToken` | string | body |  | The pagination token to use to request the next page of results. |

Errors: [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception)

### `DisableImportFindingsForProduct`

- Disables the integration of the specified product with Security Hub CSPM. After the integration is disabled, findings from that product are no longer sent to Security Hub CSPM.
- HTTP: `DELETE /productSubscriptions/{ProductSubscriptionArn+}` (success 200)
- CLI: `aws securityhub disable-import-findings-for-product`
- boto3: `disable_import_findings_for_product` (client `securityhub`)
- IAM actions: `securityhub:DisableImportFindingsForProduct`

Request (`DisableImportFindingsForProductRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ProductSubscriptionArn` | string | uri | yes | pattern `\S` | The ARN of the integrated product to disable the integration for. |

Response (`DisableImportFindingsForProductResponse`):

(no members)

Errors: [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `DisableImportFindingsForProduct`, lines 28603-28609 of the model file, verbatim): To end a Security Hub integration

```json
          {
            "title": "To end a Security Hub integration",
            "documentation": "The following example ends an integration between Security Hub and the specified product that sends findings to Security Hub. After the integration ends, the product no longer sends findings to Security  Hub.",
            "input": {
              "ProductSubscriptionArn": "arn:aws:securityhub:us-east-1:517716713836:product/crowdstrike/crowdstrike-falcon"
            }
          }
```

### `DisableOrganizationAdminAccount`

- Disables a Security Hub CSPM administrator account. Can only be called by the organization management account.
- HTTP: `POST /organization/admin/disable` (success 200)
- CLI: `aws securityhub disable-organization-admin-account`
- boto3: `disable_organization_admin_account` (client `securityhub`)
- IAM actions: `securityhub:DisableOrganizationAdminAccount`

Request (`DisableOrganizationAdminAccountRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AdminAccountId` | string | body | yes | pattern `\S` | The Amazon Web Services account identifier of the Security Hub CSPM administrator account. |
| `Feature` | [SecurityHubFeature](shapes-7.md#securityhubfeature) | body | no |  | The feature for which the delegated admin account is disabled. Defaults to Security Hub CSPM if not specified. |

Response (`DisableOrganizationAdminAccountResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception)

Example from the model (`smithy.api#examples` of `DisableOrganizationAdminAccount`, lines 28669-28675 of the model file, verbatim): To remove a Security Hub administrator account

```json
          {
            "title": "To remove a Security Hub administrator account",
            "documentation": "The following example removes the Security Hub administrator account in the Region from which the operation was executed. This operation doesn't remove the delegated administrator account in AWS Organizations.",
            "input": {
              "AdminAccountId": "123456789012"
            }
          }
```

### `DisableSecurityHub`

- Disables Security Hub CSPM in your account only in the current Amazon Web Services Region. To disable Security Hub CSPM in all Regions, you must submit one request per Region where you have enabled Security Hub CSPM.<br>You can't disable Security Hub CSPM in an account that is currently the Security Hub CSPM administrator.<br>When you disable Security Hub CSPM, your existing findings and insights and any Security Hub CSPM configuration settings are deleted after 90 days and cannot be recovered. Any standards that were enabled are disabled, and your administrator and member account associations are removed.<br>If you want to save your existing findings, you must export them before you disable Security Hub CSPM.
- HTTP: `DELETE /accounts` (success 200)
- CLI: `aws securityhub disable-security-hub`
- boto3: `disable_security_hub` (client `securityhub`)
- IAM actions: `securityhub:DisableSecurityHub`

Request (`DisableSecurityHubRequest`):

(no members)

Response (`DisableSecurityHubResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`LimitExceededException`](shapes-6.md#limitexceededexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `DisableSecurityHub`, lines 28741-28744 of the model file, verbatim): To deactivate Security Hub

```json
          {
            "title": "To deactivate Security Hub",
            "documentation": "The following example deactivates Security Hub for the current account and Region."
          }
```

### `DisableSecurityHubFeatureV2`

- Disables an opt-in feature for the calling account in the current Amazon Web Services Region. The operation is idempotent. If the feature is already disabled, no changes are made. You cannot disable a feature that is managed by an organization policy.
- HTTP: `DELETE /hubv2/feature/{FeatureName}` (success 200)
- CLI: `aws securityhub disable-security-hub-feature-v2`
- boto3: `disable_security_hub_feature_v2` (client `securityhub`)
- IAM actions: `securityhub:DisableSecurityHubFeatureV2`

Request (`DisableSecurityHubFeatureV2Request`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FeatureName` | [FeatureName](shapes-5.md#featurename) | uri | yes |  | The name of the feature to disable. |

Response (`DisableSecurityHubFeatureV2Response`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-6.md#internalserverexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

### `DisableSecurityHubV2`

- Disable the service for the current Amazon Web Services Region or specified Amazon Web Services Region. Disabling the service also disables all opt-in features that are currently enabled in that Region.
- HTTP: `DELETE /hubv2` (success 200)
- CLI: `aws securityhub disable-security-hub-v2`
- boto3: `disable_security_hub_v2` (client `securityhub`)
- IAM actions: `securityhub:DisableSecurityHubV2`

Request (`DisableSecurityHubV2Request`):

(no members)

Response (`DisableSecurityHubV2Response`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-6.md#internalserverexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

### `DisassociateFromAdministratorAccount`

- Disassociates the current Security Hub CSPM member account from the associated administrator account.<br>This operation is only used by accounts that are not part of an organization. For organization accounts, only the administrator account can disassociate a member account.
- HTTP: `POST /administrator/disassociate` (success 200)
- CLI: `aws securityhub disassociate-from-administrator-account`
- boto3: `disassociate_from_administrator_account` (client `securityhub`)
- IAM actions: `securityhub:DisassociateFromAdministratorAccount`

Request (`DisassociateFromAdministratorAccountRequest`):

(no members)

Response (`DisassociateFromAdministratorAccountResponse`):

(no members)

Errors: [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `DisassociateFromAdministratorAccount`, lines 28903-28906 of the model file, verbatim): To disassociate requesting account from administrator account

```json
          {
            "title": "To disassociate requesting account from administrator account",
            "documentation": "The following example dissociates the requesting account from its associated administrator account."
          }
```

### `DisassociateFromMasterAccount`

- Deprecated: This API has been deprecated, use DisassociateFromAdministratorAccount API instead.
- This method is deprecated. Instead, use `DisassociateFromAdministratorAccount`.<br>The Security Hub CSPM console continues to use `DisassociateFromMasterAccount`. It will eventually change to use `DisassociateFromAdministratorAccount`. Any IAM policies that specifically control access to this function must continue to use `DisassociateFromMasterAccount`. You should also add `DisassociateFromAdministratorAccount` to your policies to ensure that the correct permissions are in place after the console begins to use `DisassociateFromAdministratorAccount`.<br>Disassociates the current Security Hub CSPM member account from the associated administrator account.<br>This operation is only used by accounts that are not part of an organization. For organization accounts, only the administrator account can disassociate a member account.
- HTTP: `POST /master/disassociate` (success 200)
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `disassociate_from_master_account` (client `securityhub`)
- IAM actions: `securityhub:DisassociateFromMasterAccount`

Request (`DisassociateFromMasterAccountRequest`):

(no members)

Response (`DisassociateFromMasterAccountResponse`):

(no members)

Errors: [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception)

### `DisassociateMembers`

- Disassociates the specified member accounts from the associated administrator account.<br>Can be used to disassociate both accounts that are managed using Organizations and accounts that were invited manually.
- HTTP: `POST /members/disassociate` (success 200)
- CLI: `aws securityhub disassociate-members`
- boto3: `disassociate_members` (client `securityhub`)
- IAM actions: `securityhub:DisassociateMembers`

Request (`DisassociateMembersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountIds` | list<string> | body | yes |  | The account IDs of the member accounts to disassociate from the administrator account. |

Response (`DisassociateMembersResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `DisassociateMembers`, lines 29011-29020 of the model file, verbatim): To disassociate member accounts from administrator account

```json
          {
            "title": "To disassociate member accounts from administrator account",
            "documentation": "The following example dissociates the specified member accounts from the associated administrator account.",
            "input": {
              "AccountIds": [
                "123456789012",
                "111122223333"
              ]
            }
          }
```

### `EnableImportFindingsForProduct`

- Enables the integration of a partner product with Security Hub CSPM. Integrated products send findings to Security Hub CSPM.<br>When you enable a product integration, a permissions policy that grants permission for the product to send findings to Security Hub CSPM is applied.
- HTTP: `POST /productSubscriptions` (success 200)
- CLI: `aws securityhub enable-import-findings-for-product`
- boto3: `enable_import_findings_for_product` (client `securityhub`)
- IAM actions: `securityhub:EnableImportFindingsForProduct`

Request (`EnableImportFindingsForProductRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ProductArn` | string | body | yes | pattern `\S` | The ARN of the product to enable the integration for. |

Response (`EnableImportFindingsForProductResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ProductSubscriptionArn` | string | body | pattern `\S` | The ARN of your subscription to the product to enable integrations for. |

Errors: [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception), [`ResourceConflictException`](shapes-7.md#resourceconflictexception)

Example from the model (`smithy.api#examples` of `EnableImportFindingsForProduct`, lines 29152-29161 of the model file, verbatim): To activate an integration

```json
          {
            "title": "To activate an integration",
            "documentation": "The following example activates an integration between Security Hub and a third party partner product that sends findings to Security Hub.",
            "input": {
              "ProductArn": "arn:aws:securityhub:us-east-1:517716713836:product/crowdstrike/crowdstrike-falcon"
            },
            "output": {
              "ProductSubscriptionArn": "arn:aws:securityhub:us-east-1:517716713836:product-subscription/crowdstrike/crowdstrike-falcon"
            }
          }
```

### `EnableOrganizationAdminAccount`

- Designates the Security Hub CSPM administrator account for an organization. Can only be called by the organization management account.
- HTTP: `POST /organization/admin/enable` (success 200)
- CLI: `aws securityhub enable-organization-admin-account`
- boto3: `enable_organization_admin_account` (client `securityhub`)
- IAM actions: `securityhub:EnableOrganizationAdminAccount`

Request (`EnableOrganizationAdminAccountRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AdminAccountId` | string | body | yes | pattern `\S` | The Amazon Web Services account identifier of the account to designate as the Security Hub CSPM administrator account. |
| `Feature` | [SecurityHubFeature](shapes-7.md#securityhubfeature) | body | no |  | The feature for which the delegated admin account is enabled. Defaults to Security Hub CSPM if not specified. |

Response (`EnableOrganizationAdminAccountResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AdminAccountId` | string | body | pattern `\S` | The Amazon Web Services account identifier of the account to designate as the Security Hub CSPM administrator account. |
| `Feature` | [SecurityHubFeature](shapes-7.md#securityhubfeature) | body |  | The feature where the delegated administrator is enabled. The default is Security Hub CSPM CSPM if no delegated administrator is specified in the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception)

Example from the model (`smithy.api#examples` of `EnableOrganizationAdminAccount`, lines 29228-29234 of the model file, verbatim): To designate a Security Hub administrator

```json
          {
            "title": "To designate a Security Hub administrator",
            "documentation": "The following example designates the specified account as the Security Hub administrator account. The requesting account must be the organization management account.",
            "input": {
              "AdminAccountId": "123456789012"
            }
          }
```

### `EnableSecurityHub`

- Enables Security Hub CSPM for your account in the current Region or the Region you specify in the request.<br>When you enable Security Hub CSPM, you grant to Security Hub CSPM the permissions necessary to gather findings from other services that are integrated with Security Hub CSPM.<br>When you use the `EnableSecurityHub` operation to enable Security Hub CSPM, you also automatically enable the following standards:<br>- Center for Internet Security (CIS) Amazon Web Services Foundations Benchmark v1.2.0<br>- Amazon Web Services Foundational Security Best Practices<br>Other standards are not automatically enabled.<br>To opt out of automatically enabled standards, set `EnableDefaultStandards` to `false`.<br>After you enable Security Hub CSPM, to enable a standard, use the `BatchEnableStandards` operation. To disable a standard, use the `BatchDisableStandards` operation.<br>To learn more, see the [setup information](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-settingup.html) in the Security Hub CSPM User Guide.
- HTTP: `POST /accounts` (success 200)
- CLI: `aws securityhub enable-security-hub`
- boto3: `enable_security_hub` (client `securityhub`)
- IAM actions: `securityhub:EnableSecurityHub`, `securityhub:TagResource`

Request (`EnableSecurityHubRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Tags` | map<string, string> | body | no | length 1..50 | The tags to add to the hub resource when you enable Security Hub CSPM. |
| `EnableDefaultStandards` | boolean | body | no |  | Whether to enable the security standards that Security Hub CSPM has designated as automatically enabled. If you don't provide a value for `EnableDefaultStandards`, it is set to `true`. To not enable the automatically enabled standards, set `EnableDefaultStandards` to `false`. |
| `ControlFindingGenerator` | [ControlFindingGenerator](shapes-5.md#controlfindinggenerator) | body | no |  | This field, used when enabling Security Hub CSPM, specifies whether the calling account has consolidated control findings turned on. If the value for this field is set to `SECURITY_CONTROL`, Security Hub CSPM generates a single finding for a control check even when the check applies to multiple enabled standards.<br>If the value for this field is set to `STANDARD_CONTROL`, Security Hub CSPM generates separate findings for a control check when the check applies to multiple enabled standards.<br>The value for this field in a member account matches the value in the administrator account. For accounts that aren't part of an organization, the default value of this field is `SECURITY_CONTROL` if you enabled Security Hub CSPM on or after February 23, 2023. |

Response (`EnableSecurityHubResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`LimitExceededException`](shapes-6.md#limitexceededexception), [`ResourceConflictException`](shapes-7.md#resourceconflictexception)

Example from the model (`smithy.api#examples` of `EnableSecurityHub`, lines 29313-29322 of the model file, verbatim): To activate Security Hub

```json
          {
            "title": "To activate Security Hub",
            "documentation": "The following example activates the Security Hub service in the requesting AWS account. The service is activated in the current AWS Region or the Region that you specify in the request. Some standards are automatically turned on in your account unless you opt out. To determine which standards are automatically turned on, see the Security Hub documentation.",
            "input": {
              "Tags": {
                "Department": "Security"
              },
              "EnableDefaultStandards": true
            }
          }
```

### `EnableSecurityHubFeatureV2`

- Enables an opt-in feature for the calling account in the current Amazon Web Services Region. The service must be enabled before you can enable a feature. The operation is idempotent. If the feature is already enabled, no changes are made. You cannot enable a feature that is managed by an organization policy.
- HTTP: `POST /hubv2/feature/{FeatureName}` (success 200)
- CLI: `aws securityhub enable-security-hub-feature-v2`
- boto3: `enable_security_hub_feature_v2` (client `securityhub`)
- IAM actions: `securityhub:EnableSecurityHubFeatureV2`

Request (`EnableSecurityHubFeatureV2Request`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FeatureName` | [FeatureName](shapes-5.md#featurename) | uri | yes |  | The name of the feature to enable. |

Response (`EnableSecurityHubFeatureV2Response`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-6.md#internalserverexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

### `EnableSecurityHubV2`

- Enables the service in account for the current Amazon Web Services Region or specified Amazon Web Services Region.
- HTTP: `POST /hubv2` (success 200)
- CLI: `aws securityhub enable-security-hub-v2`
- boto3: `enable_security_hub_v2` (client `securityhub`)
- IAM actions: `securityhub:EnableSecurityHubV2`, `securityhub:TagResource`

Request (`EnableSecurityHubV2Request`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Tags` | map<string, string> | body | no | length 1..50 | The tags to add to the hub V2 resource when you enable Security Hub. |
| `SecurityHubPlan` | [SecurityHubPlan](shapes-9.md#securityhubplan) | body | no |  | The Security Hub plan to enable for the account in the current Amazon Web Services Region. Valid values are the following:<br>- `SECURITYHUB` - The standard Security Hub plan.<br>- `SECURITYHUB_ESSENTIALS` - The Security Hub Essentials plan, which includes opt-in capabilities you can use, such as network scanning (`NETWORK_SCANNING`), that aren't available with the `SECURITYHUB` plan.<br>If you omit this parameter, the default is `SECURITYHUB_ESSENTIALS`.<br>If Security Hub is already enabled with a different plan, the request fails with a `ConflictException`. To change the plan of an enabled account, use `UpdateSecurityHubV2`. If an organization policy sets a plan for the account in the current Amazon Web Services Region, the plan that you specify must match it. |

Response (`EnableSecurityHubV2Response`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `HubV2Arn` | string | body | pattern `\S` | The ARN of the V2 resource that was created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-5.md#conflictexception), [`InternalServerException`](shapes-6.md#internalserverexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

### `GenerateRecommendedPolicyV2`

- Begins the recommended policy generation to remediate a Security Hub finding. `GenerateRecommendedPolicyV2` only supports findings for unused permissions.<br>If the Security Hub Essentials plan isn't enabled for your account, or for the account that owns the finding, this operation returns an `AccessDeniedException`.
- HTTP: `POST /recommendedPolicyV2/{MetadataUid}` (success 200)
- CLI: `aws securityhub generate-recommended-policy-v2`
- boto3: `generate_recommended_policy_v2` (client `securityhub`)
- IAM actions: `securityhub:GenerateRecommendedPolicyV2`

Request (`GenerateRecommendedPolicyV2Request`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MetadataUid` | string | uri | yes | pattern `\S` | The unique identifier (ID) of Security Hub OCSF findings found under the `metadata.uid` field of the finding. |

Response (`GenerateRecommendedPolicyV2Response`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-6.md#internalserverexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

### `GetAdministratorAccount`

- Provides the details for the Security Hub CSPM administrator account for the current member account.<br>Can be used by both member accounts that are managed using Organizations and accounts that were invited manually.
- HTTP: `GET /administrator` (success 200)
- CLI: `aws securityhub get-administrator-account`
- boto3: `get_administrator_account` (client `securityhub`)
- IAM actions: `securityhub:GetAdministratorAccount`

Request (`GetAdministratorAccountRequest`):

(no members)

Response (`GetAdministratorAccountResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Administrator` | [Invitation](shapes-6.md#invitation) | body |  |  |

Errors: [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception)

### `GetAggregatorV2`

- Returns the configuration of the specified Aggregator V2.
- HTTP: `GET /aggregatorv2/get/{AggregatorV2Arn+}` (success 200)
- CLI: `aws securityhub get-aggregator-v2`
- boto3: `get_aggregator_v2` (client `securityhub`)
- IAM actions: `securityhub:GetAggregatorV2`

Request (`GetAggregatorV2Request`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AggregatorV2Arn` | string | uri | yes | pattern `\S` | The ARN of the Aggregator V2. |

Response (`GetAggregatorV2Response`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AggregatorV2Arn` | string | body | pattern `\S` | The ARN of the Aggregator V2. |
| `AggregationRegion` | string | body | pattern `\S` | The Amazon Web Services Region where data is aggregated. |
| `RegionLinkingMode` | string | body | pattern `\S` | Determines how Regions are linked to an Aggregator V2. |
| `LinkedRegions` | list<string> | body |  | The list of Regions that are linked to the aggregation Region. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-5.md#conflictexception), [`InternalServerException`](shapes-6.md#internalserverexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

### `GetAutomationRuleV2`

- Returns an automation rule for the V2 service.
- HTTP: `GET /automationrulesv2/{Identifier}` (success 200)
- CLI: `aws securityhub get-automation-rule-v2`
- boto3: `get_automation_rule_v2` (client `securityhub`)
- IAM actions: `securityhub:GetAutomationRuleV2`

Request (`GetAutomationRuleV2Request`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Identifier` | string | uri | yes | pattern `\S` | The ARN of the V2 automation rule. |

Response (`GetAutomationRuleV2Response`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RuleArn` | string | body | pattern `\S` | The ARN of the V2 automation rule. |
| `RuleId` | string | body | pattern `\S` | The ID of the V2 automation rule. |
| `RuleOrder` | float | body | range 1.0..1000.0 | The value for the rule priority. |
| `RuleName` | string | body | pattern `\S` | The name of the V2 automation rule. |
| `RuleStatus` | [RuleStatusV2](shapes-7.md#rulestatusv2) | body |  | The status of the V2 automation automation rule. |
| `Description` | string | body | pattern `\S` | A description of the automation rule. |
| `Criteria` | [Criteria](shapes-8.md#criteria) | body |  | The filtering type and configuration of the V2 automation rule. |
| `Actions` | list<[AutomationRulesActionV2](shapes-7.md#automationrulesactionv2)> | body | length 1..1 | A list of actions performed when the rule criteria is met. |
| `CreatedAt` | timestamp | body |  | The timestamp when the V2 automation rule was created. |
| `UpdatedAt` | timestamp | body |  | The timestamp when the V2 automation rule was updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-5.md#conflictexception), [`InternalServerException`](shapes-6.md#internalserverexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

### `GetConfigurationPolicy`

- Provides information about a configuration policy. Only the Security Hub CSPM delegated administrator can invoke this operation from the home Region.
- HTTP: `GET /configurationPolicy/get/{Identifier}` (success 200)
- CLI: `aws securityhub get-configuration-policy`
- boto3: `get_configuration_policy` (client `securityhub`)
- IAM actions: `securityhub:GetConfigurationPolicy`

Request (`GetConfigurationPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Identifier` | string | uri | yes | pattern `\S` | The Amazon Resource Name (ARN) or universally unique identifier (UUID) of the configuration policy. |

Response (`GetConfigurationPolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | pattern `\S` | The ARN of the configuration policy. |
| `Id` | string | body | pattern `\S` | The UUID of the configuration policy. |
| `Name` | string | body | pattern `\S` | The name of the configuration policy. |
| `Description` | string | body | pattern `\S` | The description of the configuration policy. |
| `UpdatedAt` | timestamp | body |  | The date and time, in UTC and ISO 8601 format, that the configuration policy was last updated. |
| `CreatedAt` | timestamp | body |  | The date and time, in UTC and ISO 8601 format, that the configuration policy was created. |
| `ConfigurationPolicy` | [Policy](shapes-7.md#policy) | body |  | An object that defines how Security Hub CSPM is configured. It includes whether Security Hub CSPM is enabled or disabled, a list of enabled security standards, a list of enabled or disabled security controls, and a list of custom parameter values for specified controls. If the policy includes a list of security controls that are enabled, Security Hub CSPM disables all other controls (including newly released controls). If the policy includes a list of security controls that are disabled, Security Hub CSPM enables all other controls (including newly released controls). |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `GetConfigurationPolicy`, lines 32010-32051 of the model file, verbatim): To get details about a configuration policy

```json
          {
            "title": "To get details about a configuration policy",
            "documentation": "This operation provides details about the specified configuration policy.",
            "input": {
              "Identifier": "arn:aws:securityhub:us-east-1:123456789012:configuration-policy/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
            },
            "output": {
              "Arn": "arn:aws:securityhub:us-east-1:123456789012:configuration-policy/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
              "Id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
              "Name": "TestConfigurationPolicy",
              "Description": "Configuration policy for testing FSBP and CIS",
              "UpdatedAt": "2023-01-11T06:17:17.154Z",
              "CreatedAt": "2023-01-11T06:17:17.154Z",
              "ConfigurationPolicy": {
                "SecurityHub": {
                  "ServiceEnabled": true,
                  "EnabledStandardIdentifiers": [
                    "arn:aws:securityhub:us-east-1::standards/aws-foundational-security-best-practices/v/1.0.0",
                    "arn:aws:securityhub:::ruleset/cis-aws-foundations-benchmark/v/1.2.0"
                  ],
                  "SecurityControlsConfiguration": {
                    "DisabledSecurityControlIdentifiers": [
                      "CloudWatch.1"
                    ],
                    "SecurityControlCustomParameters": [
                      {
                        "SecurityControlId": "ACM.1",
                        "Parameters": {
                          "daysToExpiration": {
                            "ValueType": "CUSTOM",
                            "Value": {
                              "Integer": 14
                            }
                          }
                        }
                      }
                    ]
                  }
                }
              }
            }
          }
```

### `GetConfigurationPolicyAssociation`

- Returns the association between a configuration and a target account, organizational unit, or the root. The configuration can be a configuration policy or self-managed behavior. Only the Security Hub CSPM delegated administrator can invoke this operation from the home Region.
- HTTP: `POST /configurationPolicyAssociation/get` (success 200)
- CLI: `aws securityhub get-configuration-policy-association`
- boto3: `get_configuration_policy_association` (client `securityhub`)
- IAM actions: `securityhub:GetConfigurationPolicyAssociation`

Request (`GetConfigurationPolicyAssociationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Target` | [Target](shapes-8.md#target) | body | yes |  | The target account ID, organizational unit ID, or the root ID to retrieve the association for. |

Response (`GetConfigurationPolicyAssociationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationPolicyId` | string | body | pattern `\S` | The universally unique identifier (UUID) of a configuration policy. For self-managed behavior, the value is `SELF_MANAGED_SECURITY_HUB`. |
| `TargetId` | string | body | pattern `\S` | The target account ID, organizational unit ID, or the root ID for which the association is retrieved. |
| `TargetType` | [TargetType](shapes-8.md#targettype) | body |  | Specifies whether the target is an Amazon Web Services account, organizational unit, or the organization root. |
| `AssociationType` | [AssociationType](shapes-1.md#associationtype) | body |  | Indicates whether the association between the specified target and the configuration was directly applied by the Security Hub CSPM delegated administrator or inherited from a parent. |
| `UpdatedAt` | timestamp | body |  | The date and time, in UTC and ISO 8601 format, that the configuration policy association was last updated. |
| `AssociationStatus` | [ConfigurationPolicyAssociationStatus](shapes-5.md#configurationpolicyassociationstatus) | body |  | The current status of the association between the specified target and the configuration. Possible values are:<br>- `PENDING` - The association is in progress.<br>- `SUCCESS` - The association succeeded.<br>- `FAILED` - The association failed. For details, see `AssociationStatusMessage`.<br>- `DISABLED` - Central configuration is disabled because the organization is managed by Security Hub CSPM policies in Organizations. |
| `AssociationStatusMessage` | string | body | pattern `\S` | The explanation for a `FAILED` value for `AssociationStatus`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `GetConfigurationPolicyAssociation`, lines 32091-32108 of the model file, verbatim): To get details about a configuration association

```json
          {
            "title": "To get details about a configuration association",
            "documentation": "This operation provides details about configuration associations for a specific target account, organizational unit, or the root.",
            "input": {
              "Target": {
                "AccountId": "111122223333"
              }
            },
            "output": {
              "ConfigurationPolicyId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
              "TargetId": "111122223333",
              "TargetType": "ACCOUNT",
              "AssociationType": "INHERITED",
              "UpdatedAt": "2023-01-11T06:17:17.154Z",
              "AssociationStatus": "FAILED",
              "AssociationStatusMessage": "Configuration Policy a1b2c3d4-5678-90ab-cdef-EXAMPLE11111 couldn't be applied to account 111122223333 in us-east-1 Region. Retry your request."
            }
          }
```

### `GetConnector`

- Retrieves details for a CSPM connector based on the connector ID.
- HTTP: `GET /connectors/{ConnectorId+}` (success 200)
- CLI: `aws securityhub get-connector`
- boto3: `get_connector` (client `securityhub`)
- IAM actions: `securityhub:GetConnector`

Request (`GetConnectorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConnectorId` | string | uri | yes | pattern `\S` | The unique identifier of the connector to retrieve. |

Response (`GetConnectorResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ConnectorArn` | string | body | pattern `\S` | The Amazon Resource Name (ARN) of the connector. |
| `ConnectorId` | string | body | pattern `\S` | The unique identifier of the connector. |
| `Name` | string | body | pattern `\S` | The name of the connector. |
| `Description` | string | body | pattern `\S` | The description of the connector. |
| `CreatedAt` | timestamp | body |  | The ISO 8601 UTC timestamp indicating when the connector was created. |
| `LastUpdatedAt` | timestamp | body |  | The ISO 8601 UTC timestamp indicating when the connector was last updated. |
| `Health` | [CspmHealthCheck](shapes-6.md#cspmhealthcheck) | body |  | The health status of the connector, including connectivity status and last check time. |
| `ProviderDetail` | [CspmProviderDetail](shapes-7.md#cspmproviderdetail) | body |  | The cloud provider configuration details for the connector. |
| `CreatedBy` | string | body | pattern `\S` | The service principal that created the connector. |
| `EnablementStatus` | [CspmEnablementStatus](shapes-5.md#cspmenablementstatus) | body |  | The enablement status of the connector. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-5.md#conflictexception), [`InternalServerException`](shapes-6.md#internalserverexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

Example from the model (`smithy.api#examples` of `GetConnector`, lines 32283-32314 of the model file, verbatim): To get details of a CSPM connector

```json
          {
            "title": "To get details of a CSPM connector",
            "documentation": "This operation retrieves details for a CSPM connector.",
            "input": {
              "ConnectorId": "cspm-a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
            },
            "output": {
              "ConnectorArn": "arn:aws:securityhub:us-east-1:123456789012:connector/cspm-a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
              "ConnectorId": "cspm-a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
              "Name": "MyAzureConnector",
              "Description": "Connector for Azure tenant monitoring",
              "CreatedAt": "2026-01-15T10:30:00.000Z",
              "LastUpdatedAt": "2026-05-20T14:00:00.000Z",
              "Health": {
                "ConnectorStatus": "CONNECTED",
                "LastCheckedAt": "2026-05-20T14:00:00.000Z"
              },
              "ProviderDetail": {
                "Azure": {
                  "AWSConfigConnectorArn": "arn:aws:config:us-east-1:123456789012:connector/azure-connector-1234",
                  "ScopeConfiguration": {
                    "ScopeType": "TENANT"
                  },
                  "AzureRegions": [
                    "eastus",
                    "westus2"
                  ]
                }
              },
              "CreatedBy": "securityhub.amazonaws.com"
            }
          }
```

### `GetConnectorV2`

- Grants permission to retrieve details for a connectorV2 based on connector id.
- HTTP: `GET /connectorsv2/{ConnectorId+}` (success 200)
- CLI: `aws securityhub get-connector-v2`
- boto3: `get_connector_v2` (client `securityhub`)
- IAM actions: `securityhub:GetConnectorV2`

Request (`GetConnectorV2Request`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConnectorId` | string | uri | yes | pattern `\S` | The UUID of the connectorV2 to identify connectorV2 resource. |

Response (`GetConnectorV2Response`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ConnectorArn` | string | body | pattern `\S` | The Amazon Resource Name (ARN) of the connectorV2. |
| `ConnectorId` | string | body | pattern `\S` | The UUID of the connectorV2 to identify connectorV2 resource. |
| `Name` | string | body | pattern `\S` | The name of the connectorV2. |
| `Description` | string | body | pattern `\S` | The description of the connectorV2. |
| `KmsKeyArn` | string | body | pattern `\S` | The Amazon Resource Name (ARN) of KMS key used for the connectorV2. |
| `CreatedAt` | timestamp | body |  | ISO 8601 UTC timestamp for the time create the connectorV2. |
| `LastUpdatedAt` | timestamp | body |  | ISO 8601 UTC timestamp for the time update the connectorV2 connectorStatus. |
| `Health` | [HealthCheck](shapes-6.md#healthcheck) | body |  | The current health status for connectorV2 |
| `ProviderDetail` | [ProviderDetail](shapes-7.md#providerdetail) | body |  | The third-party provider detail for a service configuration. |
| `EnablementStatus` | [EnablementStatus](shapes-5.md#enablementstatus) | body |  | The enablement status of the connector. |
| `EnablementStatusReason` | string | body | pattern `\S` | The reason for the current enablement status. Provides additional context when the connector is in a failed state. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-5.md#conflictexception), [`InternalServerException`](shapes-6.md#internalserverexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

### `GetEnabledStandards`

- Returns a list of the standards that are currently enabled.
- HTTP: `POST /standards/get` (success 200)
- CLI: `aws securityhub get-enabled-standards`
- boto3: `get_enabled_standards` (client `securityhub`)
- IAM actions: `securityhub:GetEnabledStandards`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `StandardsSubscriptions`, pageSize `MaxResults`

Request (`GetEnabledStandardsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `StandardsSubscriptionArns` | list<string> | body | no | length 1..25 | The list of the standards subscription ARNs for the standards to retrieve. |
| `NextToken` | string | body | no |  | The token that is required for pagination. On your first call to the `GetEnabledStandards` operation, set the value of this parameter to `NULL`.<br>For subsequent calls to the operation, to continue listing data, set the value of this parameter to the value returned from the previous response. |
| `MaxResults` | integer | body | no | range 1..100 | The maximum number of results to return in the response. |
| `Providers` | list<[StandardsProvider](shapes-8.md#standardsprovider)> | body | no |  | A list of cloud providers to filter the enabled standards by. For example, specify `Azure` to return only enabled standards that evaluate Azure resources, or `GCP` to return only enabled standards that evaluate GCP resources. |

Response (`GetEnabledStandardsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `StandardsSubscriptions` | list<[StandardsSubscription](shapes-8.md#standardssubscription)> | body |  | The list of `StandardsSubscriptions` objects that include information about the enabled standards. |
| `NextToken` | string | body |  | The pagination token to use to request the next page of results. |

Errors: [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception)

Example from the model (`smithy.api#examples` of `GetEnabledStandards`, lines 32583-32602 of the model file, verbatim): To return a list of enabled standards

```json
          {
            "title": "To return a list of enabled standards",
            "documentation": "The following example returns a list of Security Hub standards that are currently enabled in your account.  ",
            "input": {
              "StandardsSubscriptionArns": [
                "arn:aws:securityhub:us-west-1:123456789012:subscription/pci-dss/v/3.2.1"
              ]
            },
            "output": {
              "StandardsSubscriptions": [
                {
                  "StandardsArn": "arn:aws:securityhub:us-west-1::standards/pci-dss/v/3.2.1",
                  "StandardsInput": {},
                  "StandardsStatus": "READY",
                  "StandardsSubscriptionArn": "arn:aws:securityhub:us-west-1:123456789012:subscription/pci-dss/v/3.2.1",
                  "Provider": "AWS"
                }
              ]
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/securityhub/service/2018-10-26/securityhub-2018-10-26.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: the operation `DisassociateFromMasterAccount` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This API has been deprecated, use DisassociateFromAdministratorAccount API instead.").
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_securityhub.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/securityhub/2018-10-26/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- 1 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/securityhub/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
