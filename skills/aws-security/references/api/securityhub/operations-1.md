---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/securityhub/service/2018-10-26/securityhub-2018-10-26.json
---

# AWS SecurityHub operations (securityhub) (part 1/5)

## Signature / Usage

Operations of `securityhub` (sdkId `SecurityHub`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `AcceptAdministratorInvitation`

- Note:<br>We recommend using Organizations instead of Security Hub CSPM invitations to manage your member accounts. For information, see [Managing Security Hub CSPM administrator and member accounts with Organizations](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-accounts-orgs.html) in the Security Hub CSPM User Guide.<br>Accepts the invitation to be a member account and be monitored by the Security Hub CSPM administrator account that the invitation was sent from.<br>This operation is only used by member accounts that are not added through Organizations.<br>When the member account accepts the invitation, permission is granted to the administrator account to view findings generated in the member account.
- HTTP: `POST /administrator` (success 200)
- CLI: `aws securityhub accept-administrator-invitation`
- boto3: `accept_administrator_invitation` (client `securityhub`)
- IAM actions: `securityhub:AcceptAdministratorInvitation`

Request (`AcceptAdministratorInvitationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AdministratorId` | string | body | yes | pattern `\S` | The account ID of the Security Hub CSPM administrator account that sent the invitation. |
| `InvitationId` | string | body | yes | pattern `\S` | The identifier of the invitation sent from the Security Hub CSPM administrator account. |

Response (`AcceptAdministratorInvitationResponse`):

(no members)

Errors: [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `AcceptAdministratorInvitation`, lines 134-141 of the model file, verbatim): To accept an invitation be a member account

```json
          {
            "title": "To accept an invitation be a member account",
            "documentation": "The following example demonstrates how an account can accept an invitation from the Security Hub administrator account to be a member account. This operation is applicable only to member accounts that are not added through AWS Organizations.",
            "input": {
              "AdministratorId": "123456789012",
              "InvitationId": "7ab938c5d52d7904ad09f9e7c20cc4eb"
            }
          }
```

### `AcceptInvitation`

- Deprecated: This API has been deprecated, use AcceptAdministratorInvitation API instead.
- This method is deprecated. Instead, use `AcceptAdministratorInvitation`.<br>The Security Hub CSPM console continues to use `AcceptInvitation`. It will eventually change to use `AcceptAdministratorInvitation`. Any IAM policies that specifically control access to this function must continue to use `AcceptInvitation`. You should also add `AcceptAdministratorInvitation` to your policies to ensure that the correct permissions are in place after the console begins to use `AcceptAdministratorInvitation`.<br>Accepts the invitation to be a member account and be monitored by the Security Hub CSPM administrator account that the invitation was sent from.<br>This operation is only used by member accounts that are not added through Organizations.<br>When the member account accepts the invitation, permission is granted to the administrator account to view findings generated in the member account.
- HTTP: `POST /master` (success 200)
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `accept_invitation` (client `securityhub`)
- IAM actions: `securityhub:AcceptInvitation`

Request (`AcceptInvitationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MasterId` | string | body | yes | pattern `\S` | The account ID of the Security Hub CSPM administrator account that sent the invitation. |
| `InvitationId` | string | body | yes | pattern `\S` | The identifier of the invitation sent from the Security Hub CSPM administrator account. |

Response (`AcceptInvitationResponse`):

(no members)

Errors: [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception)

### `BatchDeleteAutomationRules`

- Deletes one or more automation rules.
- HTTP: `POST /automationrules/delete` (success 200)
- CLI: `aws securityhub batch-delete-automation-rules`
- boto3: `batch_delete_automation_rules` (client `securityhub`)
- IAM actions: `securityhub:BatchDeleteAutomationRules`

Request (`BatchDeleteAutomationRulesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AutomationRulesArns` | list<string> | body | yes | length 1..100 | A list of Amazon Resource Names (ARNs) for the rules that are to be deleted. |

Response (`BatchDeleteAutomationRulesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ProcessedAutomationRules` | list<string> | body | length 1..100 | A list of properly processed rule ARNs. |
| `UnprocessedAutomationRules` | list<[UnprocessedAutomationRule](shapes-8.md#unprocessedautomationrule)> | body |  | A list of objects containing `RuleArn`, `ErrorCode`, and `ErrorMessage`. This parameter tells you which automation rules the request didn't delete and why. |

Errors: [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `BatchDeleteAutomationRules`, lines 21449-21470 of the model file, verbatim): To delete one or more automation rules

```json
          {
            "title": "To delete one or more automation rules",
            "documentation": "The following example deletes the specified automation rules.",
            "input": {
              "AutomationRulesArns": [
                "arn:aws:securityhub:us-east-1:123456789012:automation-rule/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
                "arn:aws:securityhub:us-east-1:123456789012:automation-rule/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222"
              ]
            },
            "output": {
              "ProcessedAutomationRules": [
                "arn:aws:securityhub:us-east-1:123456789012:automation-rule/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
              ],
              "UnprocessedAutomationRules": [
                {
                  "RuleArn": "arn:aws:securityhub:us-east-1:123456789012:automation-rule/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
                  "ErrorCode": 500,
                  "ErrorMessage": "InternalException"
                }
              ]
            }
          }
```

### `BatchDisableStandards`

- Disables the standards specified by the provided `StandardsSubscriptionArns`.<br>For more information, see [Security Standards](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-standards.html) section of the Security Hub CSPM User Guide.
- HTTP: `POST /standards/deregister` (success 200)
- CLI: `aws securityhub batch-disable-standards`
- boto3: `batch_disable_standards` (client `securityhub`)
- IAM actions: `securityhub:BatchDisableStandards`

Request (`BatchDisableStandardsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `StandardsSubscriptionArns` | list<string> | body | yes | length 1..25 | The ARNs of the standards subscriptions to disable. |

Response (`BatchDisableStandardsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `StandardsSubscriptions` | list<[StandardsSubscription](shapes-8.md#standardssubscription)> | body |  | The details of the standards subscriptions that were disabled. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception)

Example from the model (`smithy.api#examples` of `BatchDisableStandards`, lines 21543-21563 of the model file, verbatim): To disable one or more security standards

```json
          {
            "title": "To disable one or more security standards",
            "documentation": "The following example disables a security standard in Security Hub.",
            "input": {
              "StandardsSubscriptionArns": [
                "arn:aws:securityhub:us-west-1:123456789012:subscription/pci-dss/v/3.2.1"
              ]
            },
            "output": {
              "StandardsSubscriptions": [
                {
                  "StandardsArn": "arn:aws:securityhub:eu-central-1::standards/pci-dss/v/3.2.1",
                  "StandardsInput": {},
                  "StandardsStatus": "DELETING",
                  "StandardsSubscriptionArn": "arn:aws:securityhub:us-west-1:123456789012:subscription/pci-dss/v/3.2.1",
                  "StandardsControlsUpdatable": "NOT_READY_FOR_UPDATES",
                  "Provider": "AWS"
                }
              ]
            }
          }
```

### `BatchEnableStandards`

- Enables the standards specified by the provided `StandardsArn`. To obtain the ARN for a standard, use the `DescribeStandards` operation.<br>For more information, see the [Security Standards](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-standards.html) section of the Security Hub CSPM User Guide.
- HTTP: `POST /standards/register` (success 200)
- CLI: `aws securityhub batch-enable-standards`
- boto3: `batch_enable_standards` (client `securityhub`)
- IAM actions: `securityhub:BatchEnableStandards`

Request (`BatchEnableStandardsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `StandardsSubscriptionRequests` | list<[StandardsSubscriptionRequest](shapes-8.md#standardssubscriptionrequest)> | body | yes | length 1..25 | The list of standards checks to enable. |

Response (`BatchEnableStandardsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `StandardsSubscriptions` | list<[StandardsSubscription](shapes-8.md#standardssubscription)> | body |  | The details of the standards subscriptions that were enabled. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception)

Example from the model (`smithy.api#examples` of `BatchEnableStandards`, lines 21630-21652 of the model file, verbatim): To enable security standards

```json
          {
            "title": "To enable security standards",
            "documentation": "The following example enables the security standard specified by the StandardArn. You can use this operation to enable one or more Security Hub standards.",
            "input": {
              "StandardsSubscriptionRequests": [
                {
                  "StandardsArn": "arn:aws:securityhub:us-west-1::standards/pci-dss/v/3.2.1"
                }
              ]
            },
            "output": {
              "StandardsSubscriptions": [
                {
                  "StandardsArn": "arn:aws:securityhub:us-west-1::standards/pci-dss/v/3.2.1",
                  "StandardsInput": {},
                  "StandardsStatus": "PENDING",
                  "StandardsSubscriptionArn": "arn:aws:securityhub:us-west-1:123456789012:subscription/pci-dss/v/3.2.1",
                  "StandardsControlsUpdatable": "NOT_READY_FOR_UPDATES",
                  "Provider": "AWS"
                }
              ]
            }
          }
```

### `BatchGetAutomationRules`

- Retrieves a list of details for automation rules based on rule Amazon Resource Names (ARNs).
- HTTP: `POST /automationrules/get` (success 200)
- CLI: `aws securityhub batch-get-automation-rules`
- boto3: `batch_get_automation_rules` (client `securityhub`)
- IAM actions: `securityhub:BatchGetAutomationRules`

Request (`BatchGetAutomationRulesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AutomationRulesArns` | list<string> | body | yes | length 1..100 | A list of rule ARNs to get details for. |

Response (`BatchGetAutomationRulesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Rules` | list<[AutomationRulesConfig](shapes-9.md#automationrulesconfig)> | body |  | A list of rule details for the provided rule ARNs. |
| `UnprocessedAutomationRules` | list<[UnprocessedAutomationRule](shapes-8.md#unprocessedautomationrule)> | body |  | A list of objects containing `RuleArn`, `ErrorCode`, and `ErrorMessage`. This parameter tells you which automation rules the request didn't retrieve and why. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `BatchGetAutomationRules`, lines 21722-21811 of the model file, verbatim): To update one ore more automation rules

```json
          {
            "title": "To update one ore more automation rules",
            "documentation": "The following example updates the specified automation rules.",
            "input": {
              "AutomationRulesArns": [
                "arn:aws:securityhub:us-east-1:123456789012:automation-rule/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
                "arn:aws:securityhub:us-east-1:123456789012:automation-rule/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222"
              ]
            },
            "output": {
              "Rules": [
                {
                  "RuleName": "sample-rule-name-1",
                  "RuleOrder": 1,
                  "RuleArn": "arn:aws:securityhub:us-east-1:123456789012:automation-rule/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
                  "RuleStatus": "ENABLED",
                  "Description": "sample rule description 1",
                  "Criteria": {
                    "AwsAccountId": [
                      {
                        "Value": "111122223333",
                        "Comparison": "EQUALS"
                      }
                    ],
                    "Type": [
                      {
                        "Value": "Software and Configuration Checks/Industry and Regulatory Standards",
                        "Comparison": "EQUALS"
                      }
                    ],
                    "FirstObservedAt": [
                      {
                        "DateRange": {
                          "Unit": "DAYS",
                          "Value": 5
                        }
                      }
                    ]
                  },
                  "Actions": [
                    {
                      "Type": "FINDING_FIELDS_UPDATE",
                      "FindingFieldsUpdate": {
                        "Workflow": {
                          "Status": "RESOLVED"
                        }
                      }
                    }
                  ],
                  "CreatedBy": "AROAJURBUYQQNL5OL2TIM:TEST-16MJ75L9VBK14",
                  "CreatedAt": "2022-08-31T01:52:33.250Z",
                  "UpdatedAt": "2022-08-31T01:52:33.250Z"
                },
                {
                  "RuleName": "sample-rule-name-2",
                  "RuleOrder": 2,
                  "RuleArn": "arn:aws:securityhub:us-east-1:123456789012:automation-rule/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
                  "RuleStatus": "ENABLED",
                  "Description": "Sample rule description 2",
                  "Criteria": {
                    "SeverityLabel": [
                      {
                        "Value": "INFORMATIONAL",
                        "Comparison": "EQUALS"
                      }
                    ],
                    "ResourceType": [
                      {
                        "Value": "Ec2Instance",
                        "Comparison": "EQUALS"
                      }
                    ]
                  },
                  "Actions": [
                    {
                      "Type": "FINDING_FIELDS_UPDATE",
                      "FindingFieldsUpdate": {
                        "Workflow": {
                          "Status": "RESOLVED"
                        }
                      }
                    }
                  ],
                  "CreatedBy": "AROAJURBUYQQNL5OL2TIM:TEST-16MJ75L9VBK14",
                  "CreatedAt": "2022-08-31T01:52:33.250Z",
                  "UpdatedAt": "2022-08-31T01:52:33.250Z"
                }
              ]
            }
          }
```

### `BatchGetConfigurationPolicyAssociations`

- Returns associations between an Security Hub CSPM configuration and a batch of target accounts, organizational units, or the root. Only the Security Hub CSPM delegated administrator can invoke this operation from the home Region. A configuration can refer to a configuration policy or to a self-managed configuration.
- HTTP: `POST /configurationPolicyAssociation/batchget` (success 200)
- CLI: `aws securityhub batch-get-configuration-policy-associations`
- boto3: `batch_get_configuration_policy_associations` (client `securityhub`)
- IAM actions: `securityhub:BatchGetConfigurationPolicyAssociations`

Request (`BatchGetConfigurationPolicyAssociationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConfigurationPolicyAssociationIdentifiers` | list<[ConfigurationPolicyAssociation](shapes-8.md#configurationpolicyassociation)> | body | yes |  | Specifies one or more target account IDs, organizational unit (OU) IDs, or the root ID to retrieve associations for. |

Response (`BatchGetConfigurationPolicyAssociationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationPolicyAssociations` | list<[ConfigurationPolicyAssociationSummary](shapes-8.md#configurationpolicyassociationsummary)> | body |  | Describes associations for the target accounts, OUs, or the root. |
| `UnprocessedConfigurationPolicyAssociations` | list<[UnprocessedConfigurationPolicyAssociation](shapes-8.md#unprocessedconfigurationpolicyassociation)> | body |  | An array of configuration policy associations, one for each configuration policy association identifier, that was specified in the request but couldn’t be processed due to an error. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `BatchGetConfigurationPolicyAssociations`, lines 21887-21928 of the model file, verbatim): To get configuration associations for a batch of targets

```json
          {
            "title": "To get configuration associations for a batch of targets",
            "documentation": "This operation provides details about configuration associations for a batch of target accounts, organizational units, or the root.",
            "input": {
              "ConfigurationPolicyAssociationIdentifiers": [
                {
                  "Target": {
                    "AccountId": "111122223333"
                  }
                },
                {
                  "Target": {
                    "RootId": "r-f6g7h8i9j0example"
                  }
                }
              ]
            },
            "output": {
              "ConfigurationPolicyAssociations": [
                {
                  "ConfigurationPolicyId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
                  "TargetId": "111122223333",
                  "TargetType": "ACCOUNT",
                  "AssociationType": "INHERITED",
                  "UpdatedAt": "2023-01-11T06:17:17.154Z",
                  "AssociationStatus": "SUCCESS",
                  "AssociationStatusMessage": "This field is only populated for a failed association"
                }
              ],
              "UnprocessedConfigurationPolicyAssociations": [
                {
                  "ErrorCode": "400",
                  "ErrorReason": "You do not have sufficient access to perform this action.",
                  "ConfigurationPolicyAssociationIdentifiers": {
                    "Target": {
                      "RootId": "r-f6g7h8i9j0example"
                    }
                  }
                }
              ]
            }
          }
```

### `BatchGetSecurityControls`

- Provides details about a batch of security controls for the current Amazon Web Services account and Amazon Web Services Region.
- HTTP: `POST /securityControls/batchGet` (success 200)
- CLI: `aws securityhub batch-get-security-controls`
- boto3: `batch_get_security_controls` (client `securityhub`)
- IAM actions: `securityhub:BatchGetSecurityControls`, `securityhub:DescribeStandardsControls`

Request (`BatchGetSecurityControlsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SecurityControlIds` | list<string> | body | yes |  | A list of security controls (identified with `SecurityControlId`, `SecurityControlArn`, or a mix of both parameters). The security control ID or Amazon Resource Name (ARN) is the same across standards. |

Response (`BatchGetSecurityControlsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SecurityControls` | list<[SecurityControl](shapes-8.md#securitycontrol)> | body |  | An array that returns the identifier, Amazon Resource Name (ARN), and other details about a security control. The same information is returned whether the request includes `SecurityControlId` or `SecurityControlArn`. |
| `UnprocessedIds` | list<[UnprocessedSecurityControl](shapes-8.md#unprocessedsecuritycontrol)> | body |  | A security control (identified with `SecurityControlId`, `SecurityControlArn`, or a mix of both parameters) for which details cannot be returned. |

Errors: [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception)

Example from the model (`smithy.api#examples` of `BatchGetSecurityControls`, lines 21998-22051 of the model file, verbatim): To get security control details 

```json
          {
            "title": "To get security control details ",
            "documentation": "The following example gets details for the specified controls in the current AWS account and AWS Region.",
            "input": {
              "SecurityControlIds": [
                "ACM.1",
                "APIGateway.1"
              ]
            },
            "output": {
              "SecurityControls": [
                {
                  "SecurityControlId": "ACM.1",
                  "SecurityControlArn": "arn:aws:securityhub:us-west-2:123456789012:security-control/ACM.1",
                  "Title": "Imported and ACM-issued certificates should be renewed after a specified time period",
                  "Description": "This AWS control checks whether ACM Certificates in your account are marked for expiration within a specified time period. Certificates provided by ACM are automatically renewed. ACM does not automatically renew certificates that you import.",
                  "RemediationUrl": "https://docs.aws.amazon.com/console/securityhub/ACM.1/remediation",
                  "SeverityRating": "MEDIUM",
                  "SecurityControlStatus": "ENABLED",
                  "UpdateStatus": "UPDATING",
                  "Parameters": {
                    "daysToExpiration": {
                      "ValueType": "DEFAULT",
                      "Value": {
                        "Integer": 30
                      }
                    }
                  },
                  "LastUpdateReason": "Stayed with default value",
                  "Provider": "AWS"
                },
                {
                  "SecurityControlId": "APIGateway.1",
                  "SecurityControlArn": "arn:aws:securityhub:us-west-2:123456789012:security-control/APIGateway.1",
                  "Title": "API Gateway REST and WebSocket API execution logging should be enabled",
                  "Description": "This control checks whether all stages of Amazon API Gateway REST and WebSocket APIs have logging enabled. The control fails if logging is not enabled for all methods of a stage or if loggingLevel is neither ERROR nor INFO.",
                  "RemediationUrl": "https://docs.aws.amazon.com/console/securityhub/APIGateway.1/remediation",
                  "SeverityRating": "MEDIUM",
                  "SecurityControlStatus": "ENABLED",
                  "UpdateStatus": "UPDATING",
                  "Parameters": {
                    "loggingLevel": {
                      "ValueType": "CUSTOM",
                      "Value": {
                        "Enum": "ERROR"
                      }
                    }
                  },
                  "LastUpdateReason": "Updated control parameters to comply with internal requirements",
                  "Provider": "AWS"
                }
              ]
            }
          }
```

### `BatchGetStandardsControlAssociations`

- For a batch of security controls and standards, identifies whether each control is currently enabled or disabled in a standard.<br>Calls to this operation return a `RESOURCE_NOT_FOUND_EXCEPTION` error when the standard subscription for the association has a `NOT_READY_FOR_UPDATES` value for `StandardsControlsUpdatable`.
- HTTP: `POST /associations/batchGet` (success 200)
- CLI: `aws securityhub batch-get-standards-control-associations`
- boto3: `batch_get_standards_control_associations` (client `securityhub`)
- IAM actions: `securityhub:BatchGetStandardsControlAssociations`, `securityhub:DescribeStandardsControls`

Request (`BatchGetStandardsControlAssociationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `StandardsControlAssociationIds` | list<[StandardsControlAssociationId](shapes-8.md#standardscontrolassociationid)> | body | yes |  | An array with one or more objects that includes a security control (identified with `SecurityControlId`, `SecurityControlArn`, or a mix of both parameters) and the Amazon Resource Name (ARN) of a standard. This field is used to query the enablement status of a control in a specified standard. The security control ID or ARN is the same across standards. |

Response (`BatchGetStandardsControlAssociationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `StandardsControlAssociationDetails` | list<[StandardsControlAssociationDetail](shapes-8.md#standardscontrolassociationdetail)> | body |  | Provides the enablement status of a security control in a specified standard and other details for the control in relation to the specified standard. |
| `UnprocessedAssociations` | list<[UnprocessedStandardsControlAssociation](shapes-8.md#unprocessedstandardscontrolassociation)> | body |  | A security control (identified with `SecurityControlId`, `SecurityControlArn`, or a mix of both parameters) whose enablement status in a specified standard cannot be returned. |

Errors: [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception)

### `BatchImportFindings`

- Imports security findings generated by a finding provider into Security Hub CSPM. This action is requested by the finding provider to import its findings into Security Hub CSPM.<br>`BatchImportFindings` must be called by one of the following:<br>- The Amazon Web Services account that is associated with a finding if you are using the [default product ARN](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-custom-providers.html#securityhub-custom-providers-bfi-reqs) or are a partner sending findings from within a customer's Amazon Web Services account. In these cases, the identifier of the account that you are calling `BatchImportFindings` from needs to be the same as the `AwsAccountId` attribute for the finding.<br>- An Amazon Web Services account that Security Hub CSPM has allow-listed for an official partner integration. In this case, you can call `BatchImportFindings` from the allow-listed account and send findings from different customer accounts in the same batch.<br>The maximum allowed size for a finding is 240 Kb. An error is returned for any finding larger than 240 Kb.<br>After a finding is created, `BatchImportFindings` cannot be used to update the following finding fields and objects, which Security Hub CSPM customers use to manage their investigation workflow.<br>- `Note`<br>- `UserDefinedFields`<br>- `VerificationState`<br>- `Workflow`<br>Finding providers also should not use `BatchImportFindings` to update the following attributes.<br>- `Confidence`<br>- `Criticality`<br>- `RelatedFindings`<br>- `Severity`<br>- `Types`<br>Instead, finding providers use `FindingProviderFields` to provide values for these attributes.
- HTTP: `POST /findings/import` (success 200)
- CLI: `aws securityhub batch-import-findings`
- boto3: `batch_import_findings` (client `securityhub`)
- IAM actions: `securityhub:BatchImportFindings`

Request (`BatchImportFindingsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Findings` | list<[AwsSecurityFinding](shapes-9.md#awssecurityfinding)> | body | yes | length 1..100 | A list of findings to import. To successfully import a finding, it must follow the [Amazon Web Services Security Finding Format](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-findings-format.html). Maximum of 100 findings per request. |

Response (`BatchImportFindingsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `FailedCount` | integer | body |  | The number of findings that failed to import. |
| `SuccessCount` | integer | body |  | The number of findings that were successfully imported. |
| `FailedFindings` | list<[ImportFindingsError](shapes-6.md#importfindingserror)> | body |  | The list of findings that failed to import. |

Errors: [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception)

Example from the model (`smithy.api#examples` of `BatchImportFindings`, lines 22192-22232 of the model file, verbatim): To import security findings from a third party provider to Security Hub

```json
          {
            "title": "To import security findings from a third party provider to Security Hub",
            "documentation": "The following example imports findings from a third party provider to Security Hub.",
            "input": {
              "Findings": [
                {
                  "AwsAccountId": "123456789012",
                  "CreatedAt": "2020-05-27T17:05:54.832Z",
                  "Description": "Vulnerability in a CloudTrail trail",
                  "FindingProviderFields": {
                    "Severity": {
                      "Label": "LOW",
                      "Original": "10"
                    },
                    "Types": [
                      "Software and Configuration Checks/Vulnerabilities/CVE"
                    ]
                  },
                  "GeneratorId": "TestGeneratorId",
                  "Id": "Id1",
                  "ProductArn": "arn:aws:securityhub:us-west-1:123456789012:product/123456789012/default",
                  "Resources": [
                    {
                      "Id": "arn:aws:cloudtrail:us-west-1:123456789012:trail/TrailName",
                      "Partition": "aws",
                      "Region": "us-west-1",
                      "Type": "AwsCloudTrailTrail"
                    }
                  ],
                  "SchemaVersion": "2018-10-08",
                  "Title": "CloudTrail trail vulnerability",
                  "UpdatedAt": "2020-06-02T16:05:54.832Z"
                }
              ]
            },
            "output": {
              "FailedCount": 123,
              "SuccessCount": 123,
              "FailedFindings": []
            }
          }
```

### `BatchUpdateAutomationRules`

- Updates one or more automation rules based on rule Amazon Resource Names (ARNs) and input parameters.
- HTTP: `PATCH /automationrules/update` (success 200)
- CLI: `aws securityhub batch-update-automation-rules`
- boto3: `batch_update_automation_rules` (client `securityhub`)
- IAM actions: `securityhub:BatchUpdateAutomationRules`

Request (`BatchUpdateAutomationRulesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `UpdateAutomationRulesRequestItems` | list<[UpdateAutomationRulesRequestItem](shapes-9.md#updateautomationrulesrequestitem)> | body | yes | length 1..100 | An array of ARNs for the rules that are to be updated. Optionally, you can also include `RuleStatus` and `RuleOrder`. |

Response (`BatchUpdateAutomationRulesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ProcessedAutomationRules` | list<string> | body | length 1..100 | A list of properly processed rule ARNs. |
| `UnprocessedAutomationRules` | list<[UnprocessedAutomationRule](shapes-8.md#unprocessedautomationrule)> | body |  | A list of objects containing `RuleArn`, `ErrorCode`, and `ErrorMessage`. This parameter tells you which automation rules the request didn't update and why. |

Errors: [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `BatchUpdateAutomationRules`, lines 22327-22349 of the model file, verbatim): To update one ore more automation rules

```json
          {
            "title": "To update one ore more automation rules",
            "documentation": "The following example updates the specified automation rules.",
            "input": {
              "UpdateAutomationRulesRequestItems": [
                {
                  "RuleArn": "arn:aws:securityhub:us-east-1:123456789012:automation-rule/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
                  "RuleStatus": "ENABLED",
                  "RuleOrder": 15
                },
                {
                  "RuleArn": "arn:aws:securityhub:us-east-1:123456789012:automation-rule/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
                  "RuleStatus": "DISABLED"
                }
              ]
            },
            "output": {
              "ProcessedAutomationRules": [
                "arn:aws:securityhub:us-east-1:123456789012:automation-rule/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
                "arn:aws:securityhub:us-east-1:123456789012:automation-rule/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222"
              ]
            }
          }
```

### `BatchUpdateFindings`

- Used by Security Hub CSPM customers to update information about their investigation into one or more findings. Requested by administrator accounts or member accounts. Administrator accounts can update findings for their account and their member accounts. A member account can update findings only for their own account. Administrator and member accounts can use this operation to update the following fields and objects for one or more findings:<br>- `Confidence`<br>- `Criticality`<br>- `Note`<br>- `RelatedFindings`<br>- `Severity`<br>- `Types`<br>- `UserDefinedFields`<br>- `VerificationState`<br>- `Workflow`<br>If you use this operation to update a finding, your updates don’t affect the value for the `UpdatedAt` field of the finding. Also note that it can take several minutes for Security Hub CSPM to process your request and update each finding specified in the request.<br>You can configure IAM policies to restrict access to fields and field values. For example, you might not want member accounts to be able to suppress findings or change the finding severity. For more information see [Configuring access to BatchUpdateFindings](https://docs.aws.amazon.com/securityhub/latest/userguide/finding-update-batchupdatefindings.html#batchupdatefindings-configure-access) in the Security Hub CSPM User Guide.
- HTTP: `PATCH /findings/batchupdate` (success 200)
- CLI: `aws securityhub batch-update-findings`
- boto3: `batch_update_findings` (client `securityhub`)
- IAM actions: `securityhub:BatchUpdateFindings`

Request (`BatchUpdateFindingsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FindingIdentifiers` | list<[AwsSecurityFindingIdentifier](shapes-5.md#awssecurityfindingidentifier)> | body | yes |  | The list of findings to update. `BatchUpdateFindings` can be used to update up to 100 findings at a time.<br>For each finding, the list provides the finding identifier and the ARN of the finding provider. |
| `Note` | [NoteUpdate](shapes-6.md#noteupdate) | body | no |  |  |
| `Severity` | [SeverityUpdate](shapes-7.md#severityupdate) | body | no |  | Used to update the finding severity. |
| `VerificationState` | [VerificationState](shapes-8.md#verificationstate) | body | no |  | Indicates the veracity of a finding.<br>The available values for `VerificationState` are as follows.<br>- `UNKNOWN` – The default disposition of a security finding<br>- `TRUE_POSITIVE` – The security finding is confirmed<br>- `FALSE_POSITIVE` – The security finding was determined to be a false alarm<br>- `BENIGN_POSITIVE` – A special case of `TRUE_POSITIVE` where the finding doesn't pose any threat, is expected, or both |
| `Confidence` | integer | body | no | range 0..100 | The updated value for the finding confidence. Confidence is defined as the likelihood that a finding accurately identifies the behavior or issue that it was intended to identify.<br>Confidence is scored on a 0-100 basis using a ratio scale, where 0 means zero percent confidence and 100 means 100 percent confidence. |
| `Criticality` | integer | body | no | range 0..100 | The updated value for the level of importance assigned to the resources associated with the findings.<br>A score of 0 means that the underlying resources have no criticality, and a score of 100 is reserved for the most critical resources. |
| `Types` | list<string> | body | no |  | One or more finding types in the format of namespace/category/classifier that classify a finding.<br>Valid namespace values are as follows.<br>- Software and Configuration Checks<br>- TTPs<br>- Effects<br>- Unusual Behaviors<br>- Sensitive Data Identifications |
| `UserDefinedFields` | map<string, string> | body | no |  | A list of name/value string pairs associated with the finding. These are custom, user-defined fields added to a finding. |
| `Workflow` | [WorkflowUpdate](shapes-9.md#workflowupdate) | body | no |  | Used to update the workflow status of a finding.<br>The workflow status indicates the progress of the investigation into the finding. |
| `RelatedFindings` | list<[RelatedFinding](shapes-6.md#relatedfinding)> | body | no |  | A list of findings that are related to the updated findings. |

Response (`BatchUpdateFindingsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ProcessedFindings` | list<[AwsSecurityFindingIdentifier](shapes-5.md#awssecurityfindingidentifier)> | body |  | The list of findings that were updated successfully. |
| `UnprocessedFindings` | list<[BatchUpdateFindingsUnprocessedFinding](shapes-5.md#batchupdatefindingsunprocessedfinding)> | body |  | The list of findings that were not updated. |

Errors: [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception)

Example from the model (`smithy.api#examples` of `BatchUpdateFindings`, lines 22419-22472 of the model file, verbatim): To update Security Hub findings

```json
          {
            "title": "To update Security Hub findings",
            "documentation": "The following example updates Security Hub findings. The finding identifier parameter specifies which findings to update. Only specific finding fields can be updated with this operation.",
            "input": {
              "FindingIdentifiers": [
                {
                  "Id": "arn:aws:securityhub:us-west-1:123456789012:subscription/pci-dss/v/3.2.1/PCI.Lambda.2/finding/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
                  "ProductArn": "arn:aws:securityhub:us-west-1::product/aws/securityhub"
                },
                {
                  "Id": "arn:aws:securityhub:us-west-1:123456789012:subscription/pci-dss/v/3.2.1/PCI.Lambda.2/finding/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
                  "ProductArn": "arn:aws:securityhub:us-west-1::product/aws/securityhub"
                }
              ],
              "Note": {
                "Text": "Known issue that is not a risk.",
                "UpdatedBy": "user1"
              },
              "Severity": {
                "Label": "LOW"
              },
              "VerificationState": "TRUE_POSITIVE",
              "Confidence": 80,
              "Criticality": 80,
              "Types": [
                "Software and Configuration Checks/Vulnerabilities/CVE"
              ],
              "UserDefinedFields": {
                "reviewedByCio": "true"
              },
              "Workflow": {
                "Status": "RESOLVED"
              },
              "RelatedFindings": [
                {
                  "Id": "arn:aws:securityhub:us-west-1:123456789012:subscription/pci-dss/v/3.2.1/PCI.Lambda.2/finding/a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
                  "ProductArn": "arn:aws:securityhub:us-west-1::product/aws/securityhub"
                }
              ]
            },
            "output": {
              "ProcessedFindings": [
                {
                  "Id": "arn:aws:securityhub:us-west-1:123456789012:subscription/pci-dss/v/3.2.1/PCI.Lambda.2/finding/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
                  "ProductArn": "arn:aws:securityhub:us-west-1::product/aws/securityhub"
                },
                {
                  "Id": "arn:aws:securityhub:us-west-1:123456789012:subscription/pci-dss/v/3.2.1/PCI.Lambda.2/finding/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
                  "ProductArn": "arn:aws:securityhub:us-west-1::product/aws/securityhub"
                }
              ],
              "UnprocessedFindings": []
            }
          }
```

### `BatchUpdateFindingsV2`

- Updates information about a customer's investigation into a finding. Delegated administrator accounts can update findings for their account and their member accounts. Member accounts can update findings for their own account.<br>`BatchUpdateFindings` and `BatchUpdateFindingsV2` both use `securityhub:BatchUpdateFindings` in the `Action` element of an IAM policy statement. You must have permission to perform the `securityhub:BatchUpdateFindings` action. You can configure IAM policies to restrict access to specific finding fields or field values by using the `securityhub:OCSFSyntaxPath/<fieldName>` condition key, where `<fieldName>` is one of the following supported fields: `SeverityId`, `StatusId`, or `Comment`.<br>To prevent a user from updating a specific field, use a `Null` condition with `securityhub:OCSFSyntaxPath/<fieldName>` set to `"false"`. To prevent a user from setting a field to a specific value, use a `StringEquals` condition with `securityhub:OCSFSyntaxPath/<fieldName>` set to the disallowed value or list of values.<br>Updates from `BatchUpdateFindingsV2` don't affect the value of `finding_info.modified_time`, `finding_info.modified_time_dt`, `time`, or `time_dt` for a finding.
- HTTP: `PATCH /findingsv2/batchupdatev2` (success 200)
- CLI: `aws securityhub batch-update-findings-v2`
- boto3: `batch_update_findings_v2` (client `securityhub`)
- IAM actions: `securityhub:BatchUpdateFindings`

Request (`BatchUpdateFindingsV2Request`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MetadataUids` | list<string> | body | no | length 0..100 | The list of finding `metadata.uid` to indicate findings to update. Finding `metadata.uid` is a globally unique identifier associated with the finding. Customers cannot use `MetadataUids` together with `FindingIdentifiers`. |
| `FindingIdentifiers` | list<[OcsfFindingIdentifier](shapes-6.md#ocsffindingidentifier)> | body | no | length 0..100 | Provides information to identify a specific V2 finding. |
| `Comment` | string | body | no | pattern `\S` | The updated value for a user provided comment about the finding. Minimum character length 1. Maximum character length 512. |
| `SeverityId` | integer | body | no |  | The updated value for the normalized severity identifier. The severity ID is an integer with the allowed enum values [0, 1, 2, 3, 4, 5, 6, 99]. When customer provides the updated severity ID, the string sibling severity will automatically be updated in the finding. |
| `StatusId` | integer | body | no |  | The updated value for the normalized status identifier. The status ID is an integer with the allowed enum values [0, 1, 2, 3, 4, 5, 99]. When customer provides the updated status ID, the string sibling status will automatically be updated in the finding. |

Response (`BatchUpdateFindingsV2Response`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ProcessedFindings` | list<[BatchUpdateFindingsV2ProcessedFinding](shapes-6.md#batchupdatefindingsv2processedfinding)> | body |  | The list of findings that were updated successfully. |
| `UnprocessedFindings` | list<[BatchUpdateFindingsV2UnprocessedFinding](shapes-6.md#batchupdatefindingsv2unprocessedfinding)> | body |  | The list of V2 findings that were not updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-5.md#conflictexception), [`InternalServerException`](shapes-6.md#internalserverexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

### `BatchUpdateStandardsControlAssociations`

- For a batch of security controls and standards, this operation updates the enablement status of a control in a standard.
- HTTP: `PATCH /associations` (success 200)
- CLI: `aws securityhub batch-update-standards-control-associations`
- boto3: `batch_update_standards_control_associations` (client `securityhub`)
- IAM actions: `securityhub:BatchUpdateStandardsControlAssociations`, `securityhub:UpdateStandardsControl`

Request (`BatchUpdateStandardsControlAssociationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `StandardsControlAssociationUpdates` | list<[StandardsControlAssociationUpdate](shapes-8.md#standardscontrolassociationupdate)> | body | yes |  | Updates the enablement status of a security control in a specified standard.<br>Calls to this operation return a `RESOURCE_NOT_FOUND_EXCEPTION` error when the standard subscription for the control has `StandardsControlsUpdatable` value `NOT_READY_FOR_UPDATES`. |

Response (`BatchUpdateStandardsControlAssociationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `UnprocessedAssociationUpdates` | list<[UnprocessedStandardsControlAssociationUpdate](shapes-8.md#unprocessedstandardscontrolassociationupdate)> | body |  | A security control (identified with `SecurityControlId`, `SecurityControlArn`, or a mix of both parameters) whose enablement status in a specified standard couldn't be updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception)

Example from the model (`smithy.api#examples` of `BatchUpdateStandardsControlAssociations`, lines 22827-22860 of the model file, verbatim): To update enablement status of a batch of controls

```json
          {
            "title": "To update enablement status of a batch of controls",
            "documentation": "The following example disables CloudWatch.12 in CIS AWS Foundations Benchmark v1.2.0. The example returns an error for CloudTrail.1 because an invalid standard ARN is provided.",
            "input": {
              "StandardsControlAssociationUpdates": [
                {
                  "SecurityControlId": "CloudTrail.1",
                  "StandardsArn": "arn:aws:securityhub:::ruleset/sample-standard/v/1.1.0",
                  "AssociationStatus": "DISABLED",
                  "UpdatedReason": "Not relevant to environment"
                },
                {
                  "SecurityControlId": "CloudWatch.12",
                  "StandardsArn": "arn:aws:securityhub:::ruleset/cis-aws-foundations-benchmark/v/1.2.0",
                  "AssociationStatus": "DISABLED",
                  "UpdatedReason": "Not relevant to environment"
                }
              ]
            },
            "output": {
              "UnprocessedAssociationUpdates": [
                {
                  "ErrorCode": "INVALID_INPUT",
                  "ErrorReason": "Invalid Standards Arn: 'arn:aws:securityhub:::ruleset/sample-standard/v/1.1.0'",
                  "StandardsControlAssociationUpdate": {
                    "AssociationStatus": "DISABLED",
                    "SecurityControlId": "CloudTrail.1",
                    "StandardsArn": "arn:aws:securityhub:::ruleset/sample-standard/v/1.1.0",
                    "UpdatedReason": "Test Reason"
                  }
                }
              ]
            }
          }
```

### `CancelExportJobV2`

- Cancels a findings export job that is in progress. Security Hub transitions a running job to the `CANCELLED` state and returns the `ExportJobId` and its new `Status`. Canceling a job that is already in the `CANCELLED` state succeeds and returns the same result, so you can safely retry a cancel request.<br>You can't cancel an export job that has already reached a terminal `SUCCEEDED` or `FAILED` state; in that case, this operation returns a `ConflictException`. If no export job matches the `ExportJobId` that you provide, this operation returns a `ResourceNotFoundException`.<br>The `Status` value returned by this operation reflects the cancellation immediately, even though the job can take a short time to stop completely.
- HTTP: `POST /exportjobsv2/{ExportJobId}/cancel` (success 200)
- CLI: `aws securityhub cancel-export-job-v2`
- boto3: `cancel_export_job_v2` (client `securityhub`)
- IAM actions: `securityhub:CancelExportJobV2`

Request (`CancelExportJobV2Request`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ExportJobId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The unique identifier of the export job to cancel. This is the value returned by `StartExportJobV2`. |

Response (`CancelExportJobV2Response`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ExportJobId` | string | body | length 1..64; pattern `^[a-z0-9]+$` | The unique identifier of the export job. |
| `Status` | [ExportStatus](shapes-5.md#exportstatus) | body |  | The state of the export job after the cancel request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-5.md#conflictexception), [`InternalServerException`](shapes-6.md#internalserverexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

Example from the model (`smithy.api#examples` of `CancelExportJobV2`, lines 22967-22977 of the model file, verbatim): Example – Canceling a running export job

```json
          {
            "title": "Example \u2013 Canceling a running export job",
            "documentation": "The following example cancels an export job that is in progress. Security Hub transitions the job to the CANCELLED state and returns its new status.",
            "input": {
              "ExportJobId": "a1b2c3d4e5f6"
            },
            "output": {
              "ExportJobId": "a1b2c3d4e5f6",
              "Status": "CANCELLED"
            }
          }
```

### `CreateActionTarget`

- Creates a custom action target in Security Hub CSPM.<br>You can use custom actions on findings and insights in Security Hub CSPM to trigger target actions in Amazon CloudWatch Events.
- HTTP: `POST /actionTargets` (success 200)
- CLI: `aws securityhub create-action-target`
- boto3: `create_action_target` (client `securityhub`)
- IAM actions: `securityhub:CreateActionTarget`

Request (`CreateActionTargetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | body | yes | pattern `\S` | The name of the custom action target. Can contain up to 20 characters. |
| `Description` | string | body | yes | pattern `\S` | The description for the custom action target. |
| `Id` | string | body | yes | pattern `\S` | The ID for the custom action target. Can contain up to 20 alphanumeric characters. |

Response (`CreateActionTargetResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ActionTargetArn` | string | body | pattern `\S` | The Amazon Resource Name (ARN) for the custom action target. |

Errors: [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception), [`ResourceConflictException`](shapes-7.md#resourceconflictexception)

Example from the model (`smithy.api#examples` of `CreateActionTarget`, lines 23992-24003 of the model file, verbatim): To create a custom action target

```json
          {
            "title": "To create a custom action target",
            "documentation": "The following example creates a custom action target in Security Hub. Custom actions on findings and insights automatically trigger actions in Amazon CloudWatch Events.",
            "input": {
              "Name": "Send to remediation",
              "Description": "Action to send the finding for remediation tracking",
              "Id": "Remediation"
            },
            "output": {
              "ActionTargetArn": "arn:aws:securityhub:us-west-1:123456789012:action/custom/Remediation"
            }
          }
```

### `CreateAggregatorV2`

- Enables aggregation across Amazon Web Services Regions.
- HTTP: `POST /aggregatorv2/create` (success 200)
- CLI: `aws securityhub create-aggregator-v2`
- boto3: `create_aggregator_v2` (client `securityhub`)
- IAM actions: `securityhub:CreateAggregatorV2`, `securityhub:TagResource`

Request (`CreateAggregatorV2Request`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RegionLinkingMode` | string | body | yes | pattern `\S` | Determines how Regions are linked to an Aggregator V2. |
| `LinkedRegions` | list<string> | body | no |  | The list of Regions that are linked to the aggregation Region. |
| `Tags` | map<string, string> | body | no | length 1..50 | A list of key-value pairs to be applied to the AggregatorV2. |
| `ClientToken` | string | body | no | length 1..63; pattern `^[\x21-\x7E]{1,64}$` | A unique identifier used to ensure idempotency. |

Response (`CreateAggregatorV2Response`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AggregatorV2Arn` | string | body | pattern `\S` | The ARN of the AggregatorV2. |
| `AggregationRegion` | string | body | pattern `\S` | The Amazon Web Services Region where data is aggregated. |
| `RegionLinkingMode` | string | body | pattern `\S` | Determines how Regions are linked to an Aggregator V2. |
| `LinkedRegions` | list<string> | body |  | The list of Regions that are linked to the aggregation Region. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-5.md#conflictexception), [`InternalServerException`](shapes-6.md#internalserverexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-7.md#servicequotaexceededexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

### `CreateAutomationRule`

- Creates an automation rule based on input parameters.
- HTTP: `POST /automationrules/create` (success 200)
- CLI: `aws securityhub create-automation-rule`
- boto3: `create_automation_rule` (client `securityhub`)
- IAM actions: `securityhub:CreateAutomationRule`, `securityhub:TagResource`

Request (`CreateAutomationRuleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Tags` | map<string, string> | body | no | length 1..50 | User-defined tags associated with an automation rule. |
| `RuleStatus` | [RuleStatus](shapes-7.md#rulestatus) | body | no |  | Whether the rule is active after it is created. If this parameter is equal to `ENABLED`, Security Hub CSPM starts applying the rule to findings and finding updates after the rule is created. To change the value of this parameter after creating a rule, use [`BatchUpdateAutomationRules`](https://docs.aws.amazon.com/securityhub/1.0/APIReference/API_BatchUpdateAutomationRules.html). |
| `RuleOrder` | integer | body | yes | range 1..1000 | An integer ranging from 1 to 1000 that represents the order in which the rule action is applied to findings. Security Hub CSPM applies rules with lower values for this parameter first. |
| `RuleName` | string | body | yes | pattern `\S` | The name of the rule. |
| `Description` | string | body | yes | pattern `\S` | A description of the rule. |
| `IsTerminal` | boolean | body | no |  | Specifies whether a rule is the last to be applied with respect to a finding that matches the rule criteria. This is useful when a finding matches the criteria for multiple rules, and each rule has different actions. If a rule is terminal, Security Hub CSPM applies the rule action to a finding that matches the rule criteria and doesn't evaluate other rules for the finding. By default, a rule isn't terminal. |
| `Criteria` | [AutomationRulesFindingFilters](shapes-8.md#automationrulesfindingfilters) | body | yes |  | A set of ASFF finding field attributes and corresponding expected values that Security Hub CSPM uses to filter findings. If a rule is enabled and a finding matches the conditions specified in this parameter, Security Hub CSPM applies the rule action to the finding. |
| `Actions` | list<[AutomationRulesAction](shapes-9.md#automationrulesaction)> | body | yes | length 1..1 | One or more actions to update finding fields if a finding matches the conditions specified in `Criteria`. |

Response (`CreateAutomationRuleResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RuleArn` | string | body | pattern `\S` | The Amazon Resource Name (ARN) of the automation rule that you created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception)

Example from the model (`smithy.api#examples` of `CreateAutomationRule`, lines 24195-24257 of the model file, verbatim): To create an automation rule

```json
          {
            "title": "To create an automation rule",
            "documentation": "The following example creates an automation rule.",
            "input": {
              "Tags": {
                "important-resources-rule": "s3-bucket"
              },
              "RuleStatus": "ENABLED",
              "RuleOrder": 1,
              "RuleName": "Elevate severity for important resources",
              "Description": "Elevate finding severity to Critical for important resources",
              "IsTerminal": false,
              "Criteria": {
                "ProductName": [
                  {
                    "Value": "Security Hub",
                    "Comparison": "EQUALS"
                  }
                ],
                "ComplianceStatus": [
                  {
                    "Value": "FAILED",
                    "Comparison": "EQUALS"
                  }
                ],
                "RecordState": [
                  {
                    "Value": "ACTIVE",
                    "Comparison": "EQUALS"
                  }
                ],
                "WorkflowStatus": [
                  {
                    "Value": "NEW",
                    "Comparison": "EQUALS"
                  }
                ],
                "ResourceId": [
                  {
                    "Value": "arn:aws:s3:::examplebucket/developers/design_info.doc",
                    "Comparison": "EQUALS"
                  }
                ]
              },
              "Actions": [
                {
                  "Type": "FINDING_FIELDS_UPDATE",
                  "FindingFieldsUpdate": {
                    "Severity": {
                      "Label": "CRITICAL"
                    },
                    "Note": {
                      "Text": "This is a critical S3 bucket, please look into this ASAP",
                      "UpdatedBy": "test-user"
                    }
                  }
                }
              ]
            },
            "output": {
              "RuleArn": "arn:aws:securityhub:us-east-1:123456789012:automation-rule/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
            }
          }
```

### `CreateAutomationRuleV2`

- Creates a V2 automation rule.
- HTTP: `POST /automationrulesv2/create` (success 200)
- CLI: `aws securityhub create-automation-rule-v2`
- boto3: `create_automation_rule_v2` (client `securityhub`)
- IAM actions: `securityhub:CreateAutomationRuleV2`, `securityhub:TagResource`

Request (`CreateAutomationRuleV2Request`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RuleName` | string | body | yes | pattern `\S` | The name of the V2 automation rule. |
| `RuleStatus` | [RuleStatusV2](shapes-7.md#rulestatusv2) | body | no |  | The status of the V2 automation rule. |
| `Description` | string | body | yes | pattern `\S` | A description of the V2 automation rule. |
| `RuleOrder` | float | body | yes | range 1.0..1000.0 | The value for the rule priority. |
| `Criteria` | [Criteria](shapes-8.md#criteria) | body | yes |  | The filtering type and configuration of the automation rule. |
| `Actions` | list<[AutomationRulesActionV2](shapes-7.md#automationrulesactionv2)> | body | yes | length 1..1 | A list of actions to be performed when the rule criteria is met. |
| `Tags` | map<string, string> | body | no | length 1..50 | A list of key-value pairs associated with the V2 automation rule. |
| `ClientToken` | string | body | no | length 1..63; pattern `^[\x21-\x7E]{1,64}$` | A unique identifier used to ensure idempotency. |

Response (`CreateAutomationRuleV2Response`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RuleArn` | string | body | pattern `\S` | The ARN of the V2 automation rule. |
| `RuleId` | string | body | pattern `\S` | The ID of the V2 automation rule. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-5.md#conflictexception), [`InternalServerException`](shapes-6.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-7.md#servicequotaexceededexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

### `CreateConfigurationPolicy`

- Creates a configuration policy with the defined configuration. Only the Security Hub CSPM delegated administrator can invoke this operation from the home Region.
- HTTP: `POST /configurationPolicy/create` (success 200)
- CLI: `aws securityhub create-configuration-policy`
- boto3: `create_configuration_policy` (client `securityhub`)
- IAM actions: `securityhub:CreateConfigurationPolicy`, `securityhub:TagResource`

Request (`CreateConfigurationPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | body | yes | pattern `\S` | The name of the configuration policy. Alphanumeric characters and the following ASCII characters are permitted: `-, ., !, *, /`. |
| `Description` | string | body | no | pattern `\S` | The description of the configuration policy. |
| `ConfigurationPolicy` | [Policy](shapes-7.md#policy) | body | yes |  | An object that defines how Security Hub CSPM is configured. It includes whether Security Hub CSPM is enabled or disabled, a list of enabled security standards, a list of enabled or disabled security controls, and a list of custom parameter values for specified controls. If you provide a list of security controls that are enabled in the configuration policy, Security Hub CSPM disables all other controls (including newly released controls). If you provide a list of security controls that are disabled in the configuration policy, Security Hub CSPM enables all other controls (including newly released controls). |
| `Tags` | map<string, string> | body | no | length 1..50 | User-defined tags associated with a configuration policy. For more information, see [Tagging Security Hub CSPM resources](https://docs.aws.amazon.com/securityhub/latest/userguide/tagging-resources.html) in the Security Hub CSPM user guide. |

Response (`CreateConfigurationPolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | pattern `\S` | The Amazon Resource Name (ARN) of the configuration policy. |
| `Id` | string | body | pattern `\S` | The universally unique identifier (UUID) of the configuration policy. |
| `Name` | string | body | pattern `\S` | The name of the configuration policy. |
| `Description` | string | body | pattern `\S` | The description of the configuration policy. |
| `UpdatedAt` | timestamp | body |  | The date and time, in UTC and ISO 8601 format, that the configuration policy was last updated. |
| `CreatedAt` | timestamp | body |  | The date and time, in UTC and ISO 8601 format, that the configuration policy was created. |
| `ConfigurationPolicy` | [Policy](shapes-7.md#policy) | body |  | An object that defines how Security Hub CSPM is configured. It includes whether Security Hub CSPM is enabled or disabled, a list of enabled security standards, a list of enabled or disabled security controls, and a list of custom parameter values for specified controls. If the request included a list of security controls that are enabled in the configuration policy, Security Hub CSPM disables all other controls (including newly released controls). If the request included a list of security controls that are disabled in the configuration policy, Security Hub CSPM enables all other controls (including newly released controls). |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception), [`ResourceConflictException`](shapes-7.md#resourceconflictexception)

Example from the model (`smithy.api#examples` of `CreateConfigurationPolicy`, lines 24501-24570 of the model file, verbatim): To create a configuration policy

```json
          {
            "title": "To create a configuration policy",
            "documentation": "This operation creates a configuration policy in Security Hub.",
            "input": {
              "Name": "TestConfigurationPolicy",
              "Description": "Configuration policy for testing FSBP and CIS",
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

### `CreateConnector`

- Creates a connector to a third-party cloud provider in Security Hub CSPM. A connector establishes a connection between Security Hub CSPM and a third-party cloud provider, enabling Security Hub CSPM to ingest security findings and resource data from the connected environment.
- HTTP: `POST /connectors` (success 200)
- CLI: `aws securityhub create-connector`
- boto3: `create_connector` (client `securityhub`)
- IAM actions: `securityhub:CreateConnector`, `securityhub:TagResource`

Request (`CreateConnectorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | body | yes | pattern `\S` | The name of the connector. Must be unique within the account. |
| `Description` | string | body | no | pattern `\S` | The description of the connector. |
| `Provider` | [CspmProviderConfiguration](shapes-7.md#cspmproviderconfiguration) | body | yes |  | The configuration for the cloud provider to connect to. Currently supports Azure. |
| `Tags` | map<string, string> | body | no | length 1..50 | The tags to add to the connector resource. |
| `ClientToken` | string | body | no | length 1..63; pattern `^[\x21-\x7E]{1,64}$` | A unique identifier used to ensure idempotency of the request. |

Response (`CreateConnectorResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ConnectorArn` | string | body | pattern `\S` | The Amazon Resource Name (ARN) of the connector. |
| `ConnectorId` | string | body | pattern `\S` | The unique identifier of the connector. |
| `ConnectorStatus` | [CspmConnectorStatus](shapes-5.md#cspmconnectorstatus) | body |  | The connectivity status of the connector. |
| `EnablementStatus` | [CspmEnablementStatus](shapes-5.md#cspmenablementstatus) | body |  | The enablement status of the connector. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-5.md#conflictexception), [`InternalServerException`](shapes-6.md#internalserverexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-7.md#servicequotaexceededexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

Example from the model (`smithy.api#examples` of `CreateConnector`, lines 24702-24726 of the model file, verbatim): To create a CSPM connector

```json
          {
            "title": "To create a CSPM connector",
            "documentation": "This operation creates a CSPM connector to connect Security Hub to an Azure environment.",
            "input": {
              "Name": "MyAzureConnector",
              "Description": "Connector for Azure tenant monitoring",
              "Provider": {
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
              }
            },
            "output": {
              "ConnectorArn": "arn:aws:securityhub:us-east-1:123456789012:connector/cspm-a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
              "ConnectorId": "cspm-a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
              "EnablementStatus": "PENDING_ENABLEMENT"
            }
          }
```

### `CreateConnectorV2`

- Grants permission to create a connectorV2 based on input parameters.<br>To create an Azure connector, the Security Hub Essentials plan must be enabled for your account. Otherwise, this operation returns an `AccessDeniedException`.
- HTTP: `POST /connectorsv2` (success 200)
- CLI: `aws securityhub create-connector-v2`
- boto3: `create_connector_v2` (client `securityhub`)
- IAM actions: `securityhub:CreateConnectorV2`, `securityhub:TagResource`

Request (`CreateConnectorV2Request`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | body | yes | pattern `\S` | The unique name of the connectorV2. |
| `Description` | string | body | no | pattern `\S` | The description of the connectorV2. |
| `Provider` | [ProviderConfiguration](shapes-7.md#providerconfiguration) | body | yes |  | The third-party provider’s service configuration. |
| `KmsKeyArn` | string | body | no | pattern `\S` | The Amazon Resource Name (ARN) of KMS key used to encrypt secrets for the connectorV2. |
| `Tags` | map<string, string> | body | no | length 1..50 | The tags to add to the connectorV2 when you create. |
| `ClientToken` | string | body | no | length 1..63; pattern `^[\x21-\x7E]{1,64}$` | A unique identifier used to ensure idempotency. |

Response (`CreateConnectorV2Response`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ConnectorArn` | string | body | pattern `\S` | The Amazon Resource Name (ARN) of the connectorV2. |
| `ConnectorId` | string | body | pattern `\S` | The UUID of the connectorV2 to identify connectorV2 resource. |
| `AuthUrl` | string | body | pattern `\S` | The Url provide to customers for OAuth auth code flow. |
| `ConnectorStatus` | [ConnectorStatus](shapes-5.md#connectorstatus) | body |  | The current status of the connectorV2. |
| `EnablementStatus` | [EnablementStatus](shapes-5.md#enablementstatus) | body |  | The enablement status of the connector after creation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-5.md#conflictexception), [`InternalServerException`](shapes-6.md#internalserverexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-7.md#servicequotaexceededexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

### `CreateFindingAggregator`

- Note:<br>The aggregation Region is now called the home Region.<br>Used to enable cross-Region aggregation. This operation can be invoked from the home Region only.<br>For information about how cross-Region aggregation works, see [Understanding cross-Region aggregation in Security Hub CSPM](https://docs.aws.amazon.com/securityhub/latest/userguide/finding-aggregation.html) in the Security Hub CSPM User Guide.
- HTTP: `POST /findingAggregator/create` (success 200)
- CLI: `aws securityhub create-finding-aggregator`
- boto3: `create_finding_aggregator` (client `securityhub`)
- IAM actions: `securityhub:CreateFindingAggregator`

Request (`CreateFindingAggregatorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RegionLinkingMode` | string | body | yes | pattern `\S` | Indicates whether to aggregate findings from all of the available Regions in the current partition. Also determines whether to automatically aggregate findings from new Regions as Security Hub CSPM supports them and you opt into them.<br>The selected option also determines how to use the Regions provided in the Regions list.<br>The options are as follows:<br>- `ALL_REGIONS` - Aggregates findings from all of the Regions where Security Hub CSPM is enabled. When you choose this option, Security Hub CSPM also automatically aggregates findings from new Regions as Security Hub CSPM supports them and you opt into them.<br>- `ALL_REGIONS_EXCEPT_SPECIFIED` - Aggregates findings from all of the Regions where Security Hub CSPM is enabled, except for the Regions listed in the `Regions` parameter. When you choose this option, Security Hub CSPM also automatically aggregates findings from new Regions as Security Hub CSPM supports them and you opt into them.<br>- `SPECIFIED_REGIONS` - Aggregates findings only from the Regions listed in the `Regions` parameter. Security Hub CSPM does not automatically aggregate findings from new Regions.<br>- `NO_REGIONS` - Aggregates no data because no Regions are selected as linked Regions. |
| `Regions` | list<string> | body | no |  | If `RegionLinkingMode` is `ALL_REGIONS_EXCEPT_SPECIFIED`, then this is a space-separated list of Regions that don't replicate and send findings to the home Region.<br>If `RegionLinkingMode` is `SPECIFIED_REGIONS`, then this is a space-separated list of Regions that do replicate and send findings to the home Region.<br>An `InvalidInputException` error results if you populate this field while `RegionLinkingMode` is `NO_REGIONS`. |

Response (`CreateFindingAggregatorResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `FindingAggregatorArn` | string | body | pattern `\S` | The ARN of the finding aggregator. You use the finding aggregator ARN to retrieve details for, update, and stop cross-Region aggregation. |
| `FindingAggregationRegion` | string | body | pattern `\S` | The home Region. Findings generated in linked Regions are replicated and sent to the home Region. |
| `RegionLinkingMode` | string | body | pattern `\S` | Indicates whether to link all Regions, all Regions except for a list of excluded Regions, or a list of included Regions. |
| `Regions` | list<string> | body |  | The list of excluded Regions or included Regions. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception)

Example from the model (`smithy.api#examples` of `CreateFindingAggregator`, lines 24973-24992 of the model file, verbatim): To enable cross-Region aggregation

```json
          {
            "title": "To enable cross-Region aggregation",
            "documentation": "The following example creates a finding aggregator. This is required to enable cross-Region aggregation.",
            "input": {
              "RegionLinkingMode": "SPECIFIED_REGIONS",
              "Regions": [
                "us-west-1",
                "us-west-2"
              ]
            },
            "output": {
              "FindingAggregatorArn": "arn:aws:securityhub:us-east-1:222222222222:finding-aggregator/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
              "FindingAggregationRegion": "us-east-1",
              "RegionLinkingMode": "SPECIFIED_REGIONS",
              "Regions": [
                "us-west-1",
                "us-west-2"
              ]
            }
          }
```

### `CreateInsight`

- Creates a custom insight in Security Hub CSPM. An insight is a consolidation of findings that relate to a security issue that requires attention or remediation.<br>To group the related findings in the insight, use the `GroupByAttribute`.
- HTTP: `POST /insights` (success 200)
- CLI: `aws securityhub create-insight`
- boto3: `create_insight` (client `securityhub`)
- IAM actions: `securityhub:CreateInsight`

Request (`CreateInsightRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | body | yes | pattern `\S` | The name of the custom insight to create. |
| `Filters` | [AwsSecurityFindingFilters](shapes-8.md#awssecurityfindingfilters) | body | yes |  | One or more attributes used to filter the findings included in the insight. The insight only includes findings that match the criteria defined in the filters. |
| `GroupByAttribute` | string | body | yes | pattern `\S` | The attribute used to group the findings for the insight. The grouping attribute identifies the type of item that the insight applies to. For example, if an insight is grouped by resource identifier, then the insight produces a list of resource identifiers. |

Response (`CreateInsightResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `InsightArn` | string | body | pattern `\S` | The ARN of the insight created. |

Errors: [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception), [`ResourceConflictException`](shapes-7.md#resourceconflictexception)

Example from the model (`smithy.api#examples` of `CreateInsight`, lines 25083-25107 of the model file, verbatim): To create a custom insight

```json
          {
            "title": "To create a custom insight",
            "documentation": "The following example creates a custom insight in Security Hub. An insight is a collection of findings that relate to a security issue.",
            "input": {
              "Name": "Critical role findings",
              "Filters": {
                "ResourceType": [
                  {
                    "Comparison": "EQUALS",
                    "Value": "AwsIamRole"
                  }
                ],
                "SeverityLabel": [
                  {
                    "Comparison": "EQUALS",
                    "Value": "CRITICAL"
                  }
                ]
              },
              "GroupByAttribute": "ResourceId"
            },
            "output": {
              "InsightArn": "arn:aws:securityhub:us-west-1:123456789012:insight/123456789012/custom/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
            }
          }
```

### `CreateMembers`

- Creates a member association in Security Hub CSPM between the specified accounts and the account used to make the request, which is the administrator account. If you are integrated with Organizations, then the administrator account is designated by the organization management account.<br>`CreateMembers` is always used to add accounts that are not organization members.<br>For accounts that are managed using Organizations, `CreateMembers` is only used in the following cases:<br>- Security Hub CSPM is not configured to automatically add new organization accounts.<br>- The account was disassociated or deleted in Security Hub CSPM.<br>This action can only be used by an account that has Security Hub CSPM enabled. To enable Security Hub CSPM, you can use the `EnableSecurityHub` operation.<br>For accounts that are not organization members, you create the account association and then send an invitation to the member account. To send the invitation, you use the `InviteMembers` operation. If the account owner accepts the invitation, the account becomes a member account in Security Hub CSPM.<br>Accounts that are managed using Organizations don't receive an invitation. They automatically become a member account in Security Hub CSPM.<br>- If the organization account does not have Security Hub CSPM enabled, then Security Hub CSPM and the default standards are automatically enabled. Note that Security Hub CSPM cannot be enabled automatically for the organization management account. The organization management account must enable Security Hub CSPM before the administrator account enables it as a member account.<br>- For organization accounts that already have Security Hub CSPM enabled, Security Hub CSPM does not make any other changes to those accounts. It does not change their enabled standards or controls.<br>A permissions policy is added that permits the administrator account to view the findings generated in the member account.<br>To remove the association between the administrator and member accounts, use the `DisassociateFromMasterAccount` or `DisassociateMembers` operation.
- HTTP: `POST /members` (success 200)
- CLI: `aws securityhub create-members`
- boto3: `create_members` (client `securityhub`)
- IAM actions: `securityhub:CreateMembers`

Request (`CreateMembersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountDetails` | list<[AccountDetails](shapes-1.md#accountdetails)> | body | yes | length 1..50 | The list of accounts to associate with the Security Hub CSPM administrator account. For each account, the list includes the account ID and optionally the email address. |

Response (`CreateMembersResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `UnprocessedAccounts` | list<[Result](shapes-7.md#result)> | body |  | The list of Amazon Web Services accounts that were not processed. For each account, the list includes the account ID and the email address. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception), [`ResourceConflictException`](shapes-7.md#resourceconflictexception)

Example from the model (`smithy.api#examples` of `CreateMembers`, lines 25195-25211 of the model file, verbatim): To add a member account

```json
          {
            "title": "To add a member account",
            "documentation": "The following example creates a member association between the specified accounts and the administrator account (the account that makes the request). This operation is used to add accounts that aren't part of an organization.",
            "input": {
              "AccountDetails": [
                {
                  "AccountId": "123456789012"
                },
                {
                  "AccountId": "111122223333"
                }
              ]
            },
            "output": {
              "UnprocessedAccounts": []
            }
          }
```

### `CreateTicketV2`

- Grants permission to create a ticket in the chosen ITSM based on finding information for the provided finding metadata UID.
- HTTP: `POST /ticketsv2` (success 200)
- CLI: `aws securityhub create-ticket-v2`
- boto3: `create_ticket_v2` (client `securityhub`)
- IAM actions: `securityhub:CreateTicketV2`

Request (`CreateTicketV2Request`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConnectorId` | string | body | yes | pattern `\S` | The UUID of the connectorV2 to identify connectorV2 resource. |
| `FindingMetadataUid` | string | body | yes | pattern `\S` | The the unique ID for the finding. |
| `ClientToken` | string | body | no | length 1..63; pattern `^[\x21-\x7E]{1,64}$` | The client idempotency token. |
| `Mode` | [TicketCreationMode](shapes-8.md#ticketcreationmode) | body | no |  | The mode for ticket creation. When set to DRYRUN, the ticket is created using a Security Hub owned template test finding to verify the integration is working correctly. |

Response (`CreateTicketV2Response`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TicketId` | string | body | pattern `\S` | The ID for the ticketv2. |
| `TicketSrcUrl` | string | body | pattern `\S` | The url to the created ticket. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-5.md#conflictexception), [`InternalServerException`](shapes-6.md#internalserverexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

### `DeclineInvitations`

- Note:<br>We recommend using Organizations instead of Security Hub CSPM invitations to manage your member accounts. For information, see [Managing Security Hub CSPM administrator and member accounts with Organizations](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-accounts-orgs.html) in the Security Hub CSPM User Guide.<br>Declines invitations to become a Security Hub CSPM member account.<br>A prospective member account uses this operation to decline an invitation to become a member.<br>Only member accounts that aren't part of an Amazon Web Services organization should use this operation. Organization accounts don't receive invitations.
- HTTP: `POST /invitations/decline` (success 200)
- CLI: `aws securityhub decline-invitations`
- boto3: `decline_invitations` (client `securityhub`)
- IAM actions: `securityhub:DeclineInvitations`

Request (`DeclineInvitationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountIds` | list<string> | body | yes |  | The list of prospective member account IDs for which to decline an invitation. |

Response (`DeclineInvitationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `UnprocessedAccounts` | list<[Result](shapes-7.md#result)> | body |  | The list of Amazon Web Services accounts that were not processed. For each account, the list includes the account ID and the email address. |

Errors: [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `DeclineInvitations`, lines 26549-26561 of the model file, verbatim): To decline invitation to become a member account

```json
          {
            "title": "To decline invitation to become a member account",
            "documentation": "The following example declines an invitation from the Security Hub administrator account to become a member account. The invited account makes the request.",
            "input": {
              "AccountIds": [
                "123456789012",
                "111122223333"
              ]
            },
            "output": {
              "UnprocessedAccounts": []
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/securityhub/service/2018-10-26/securityhub-2018-10-26.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: the operation `AcceptInvitation` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This API has been deprecated, use AcceptAdministratorInvitation API instead.").
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_securityhub.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/securityhub/2018-10-26/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/securityhub/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
