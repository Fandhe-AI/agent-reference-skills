---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/securityhub/service/2018-10-26/securityhub-2018-10-26.json
---

# AWS SecurityHub operations (securityhub) (part 4/4)

## Signature / Usage

Operations of `securityhub` (sdkId `SecurityHub`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `ListStandardsControlAssociations`

- Specifies whether a control is currently enabled or disabled in each enabled standard in the calling account.<br>This operation omits standards control associations for standard subscriptions where `StandardsControlsUpdatable` has value `NOT_READY_FOR_UPDATES`.
- HTTP: `GET /associations` (success 200)
- CLI: `aws securityhub list-standards-control-associations`
- boto3: `list_standards_control_associations` (client `securityhub`)
- IAM actions: `securityhub:DescribeStandardsControls`, `securityhub:ListStandardsControlAssociations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `StandardsControlAssociationSummaries`, pageSize `MaxResults`

Request (`ListStandardsControlAssociationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SecurityControlId` | string | query `SecurityControlId` | yes | pattern `\S` | The identifier of the control (identified with `SecurityControlId`, `SecurityControlArn`, or a mix of both parameters) that you want to determine the enablement status of in each enabled standard. |
| `NextToken` | string | query `NextToken` | no |  | Optional pagination parameter. |
| `MaxResults` | integer | query `MaxResults` | no | range 1..100 | An optional parameter that limits the total results of the API response to the specified number. If this parameter isn't provided in the request, the results include the first 25 standard and control associations. The results also include a `NextToken` parameter that you can use in a subsequent API call to get the next 25 associations. This repeats until all associations for the specified control are returned. The number of results is limited by the number of supported Security Hub CSPM standards that you've enabled in the calling account. |

Response (`ListStandardsControlAssociationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `StandardsControlAssociationSummaries` | list<[StandardsControlAssociationSummary](shapes-8.md#standardscontrolassociationsummary)> | body |  | An array that provides the enablement status and other details for each security control that applies to each enabled standard. |
| `NextToken` | string | body |  | A pagination parameter that's included in the response only if it was included in the request. |

Errors: [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception)

### `ListTagsForResource`

- Returns a list of tags associated with a resource.
- HTTP: `GET /tags/{ResourceArn}` (success 200)
- CLI: `aws securityhub list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `securityhub`)
- IAM actions: `securityhub:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | pattern `^arn:aws:securityhub:` | The ARN of the resource to retrieve tags for. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Tags` | map<string, string> | body | length 1..50 | The tags associated with a resource. |

Errors: [`InternalException`](shapes-6.md#internalexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `ListTagsForResource`, lines 36965-36977 of the model file, verbatim): To get a list of tags for a resource

```json
          {
            "title": "To get a list of tags for a resource",
            "documentation": "The following example returns a list of tags associated with the specified resource.",
            "input": {
              "ResourceArn": "arn:aws:securityhub:us-west-1:123456789012:hub/default"
            },
            "output": {
              "Tags": {
                "Department": "Operations",
                "Area": "USMidwest"
              }
            }
          }
```

### `RegisterConnectorV2`

- Grants permission to complete the authorization based on input parameters.
- HTTP: `POST /connectorsv2/register` (success 200)
- CLI: `aws securityhub register-connector-v2`
- boto3: `register_connector_v2` (client `securityhub`)
- IAM actions: not listed in the Service Authorization Reference

Request (`RegisterConnectorV2Request`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AuthCode` | string | body | yes | pattern `\S` | The authCode retrieved from authUrl to complete the OAuth 2.0 authorization code flow. |
| `AuthState` | string | body | yes | pattern `\S` | The authState retrieved from authUrl to complete the OAuth 2.0 authorization code flow. |

Response (`RegisterConnectorV2Response`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ConnectorArn` | string | body | pattern `\S` | The Amazon Resource Name (ARN) of the connectorV2. |
| `ConnectorId` | string | body | pattern `\S` | The UUID of the connectorV2 to identify connectorV2 resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-5.md#conflictexception), [`InternalServerException`](shapes-6.md#internalserverexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

### `StartConfigurationPolicyAssociation`

- Associates a target account, organizational unit, or the root with a specified configuration. The target can be associated with a configuration policy or self-managed behavior. Only the Security Hub CSPM delegated administrator can invoke this operation from the home Region.
- HTTP: `POST /configurationPolicyAssociation/associate` (success 200)
- CLI: `aws securityhub start-configuration-policy-association`
- boto3: `start_configuration_policy_association` (client `securityhub`)
- IAM actions: `securityhub:StartConfigurationPolicyAssociation`

Request (`StartConfigurationPolicyAssociationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConfigurationPolicyIdentifier` | string | body | yes | pattern `\S` | The Amazon Resource Name (ARN) of a configuration policy, the universally unique identifier (UUID) of a configuration policy, or a value of `SELF_MANAGED_SECURITY_HUB` for a self-managed configuration. |
| `Target` | [Target](shapes-8.md#target) | body | yes |  | The identifier of the target account, organizational unit, or the root to associate with the specified configuration. |

Response (`StartConfigurationPolicyAssociationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationPolicyId` | string | body | pattern `\S` | The UUID of the configuration policy. |
| `TargetId` | string | body | pattern `\S` | The identifier of the target account, organizational unit, or the organization root with which the configuration is associated. |
| `TargetType` | [TargetType](shapes-8.md#targettype) | body |  | Indicates whether the target is an Amazon Web Services account, organizational unit, or the organization root. |
| `AssociationType` | [AssociationType](shapes-1.md#associationtype) | body |  | Indicates whether the association between the specified target and the configuration was directly applied by the Security Hub CSPM delegated administrator or inherited from a parent. |
| `UpdatedAt` | timestamp | body |  | The date and time, in UTC and ISO 8601 format, that the configuration policy association was last updated. |
| `AssociationStatus` | [ConfigurationPolicyAssociationStatus](shapes-5.md#configurationpolicyassociationstatus) | body |  | The current status of the association between the specified target and the configuration. Possible values are:<br>- `PENDING` - The association is in progress.<br>- `SUCCESS` - The association succeeded.<br>- `FAILED` - The association failed. For details, see `AssociationStatusMessage`.<br>- `DISABLED` - Central configuration is disabled because the organization is managed by Security Hub CSPM policies in Organizations. |
| `AssociationStatusMessage` | string | body | pattern `\S` | An explanation for a `FAILED` value for `AssociationStatus`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `StartConfigurationPolicyAssociation`, lines 47075-47093 of the model file, verbatim): To associate a configuration with a target

```json
          {
            "title": "To associate a configuration with a target",
            "documentation": "This operation associates a configuration policy or self-managed behavior with the target account, organizational unit, or the root.",
            "input": {
              "ConfigurationPolicyIdentifier": "arn:aws:securityhub:us-east-1:123456789012:configuration-policy/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
              "Target": {
                "AccountId": "111122223333"
              }
            },
            "output": {
              "ConfigurationPolicyId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
              "TargetId": "111122223333",
              "TargetType": "ACCOUNT",
              "AssociationType": "APPLIED",
              "UpdatedAt": "2023-01-11T06:17:17.154Z",
              "AssociationStatus": "SUCCESS",
              "AssociationStatusMessage": "This field is populated only if the association fails"
            }
          }
```

### `StartConfigurationPolicyDisassociation`

- Disassociates a target account, organizational unit, or the root from a specified configuration. When you disassociate a configuration from its target, the target inherits the configuration of the closest parent. If there’s no configuration to inherit, the target retains its settings but becomes a self-managed account. A target can be disassociated from a configuration policy or self-managed behavior. Only the Security Hub CSPM delegated administrator can invoke this operation from the home Region.
- HTTP: `POST /configurationPolicyAssociation/disassociate` (success 200)
- CLI: `aws securityhub start-configuration-policy-disassociation`
- boto3: `start_configuration_policy_disassociation` (client `securityhub`)
- IAM actions: `securityhub:StartConfigurationPolicyDisassociation`

Request (`StartConfigurationPolicyDisassociationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Target` | [Target](shapes-8.md#target) | body | no |  | The identifier of the target account, organizational unit, or the root to disassociate from the specified configuration. |
| `ConfigurationPolicyIdentifier` | string | body | yes | pattern `\S` | The Amazon Resource Name (ARN) of a configuration policy, the universally unique identifier (UUID) of a configuration policy, or a value of `SELF_MANAGED_SECURITY_HUB` for a self-managed configuration. |

Response (`StartConfigurationPolicyDisassociationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `StartConfigurationPolicyDisassociation`, lines 47207-47216 of the model file, verbatim): To disassociate a configuration from a target

```json
          {
            "title": "To disassociate a configuration from a target",
            "documentation": "This operation disassociates a configuration policy or self-managed behavior from the target account, organizational unit, or the root.",
            "input": {
              "Target": {
                "RootId": "r-f6g7h8i9j0example"
              },
              "ConfigurationPolicyIdentifier": "SELF_MANAGED_SECURITY_HUB"
            }
          }
```

### `StartExportJobV2`

- Starts an ad hoc export job that writes Security Hub findings to an Amazon Simple Storage Service (Amazon S3) bucket that you own. Because the export runs asynchronously, this operation returns only the `ExportJobId` of the new job; it doesn't wait for the export to finish. Use `GetExportJobV2` to poll the job, and `ListExportJobsV2` to view the export jobs in your account.<br>Security Hub allows only one export job in the `RUNNING` state per account at a time. If an export job is already running, this operation returns a `ServiceQuotaExceededException`. Wait for the running job to finish, or cancel it with `CancelExportJobV2`, before you start a new one.<br>Specify the destination bucket and Amazon Web Services Key Management Service (Amazon Web Services KMS) key in the `Destination` parameter, and the output format (`CSV` or `OCSF_JSON`), optional filters, and field selection in the `OutputConfiguration` parameter. Before you call this operation, you must grant Security Hub permission to write to your bucket and use your Amazon Web Services KMS key by adding the bucket policy and key policy statements shown in the Examples section.<br>Two identities use your Amazon Web Services KMS key, and each needs its own permission. Security Hub uses the key when it writes the export objects to your bucket. The IAM principal that calls `StartExportJobV2` must also have `kms:GenerateDataKey` and `kms:Decrypt` permissions on the key. The Examples section shows both grants.<br>A delegated administrator can use the optional `Scopes` parameter to export findings for specific organizations or organizational units (OUs).<br>To make the request idempotent, provide a `ClientToken`. If you retry a `StartExportJobV2` request with the same `ClientToken` and the same request parameters, Security Hub returns the `ExportJobId` of the original job instead of starting a new one. If you reuse a `ClientToken` with different request parameters, this operation returns a `ConflictException`.
- HTTP: `POST /exportjobsv2` (success 202)
- CLI: `aws securityhub start-export-job-v2`
- boto3: `start_export_job_v2` (client `securityhub`)
- IAM actions: `securityhub:GetFindings`, `securityhub:StartExportJobV2`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `kms:GenerateDataKey`, `kms:Decrypt`

Request (`StartExportJobV2Request`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | body | no | length 1..256 | An optional, user-provided name for the export job that helps you identify it in `ListExportJobsV2` results. The value can be 1–256 characters. Alphanumeric characters, spaces, and the following ASCII characters are permitted: `. _ , : ( ) / + -`. |
| `Destination` | [ExportDestination](shapes-7.md#exportdestination) | body | yes |  | The destination that Security Hub writes the export to. You must specify exactly one destination type. Currently, the only supported type is Amazon S3. |
| `OutputConfiguration` | [ExportOutput](shapes-8.md#exportoutput) | body | yes |  | Specifies what data to export and how to format it. You must specify exactly one output type. Currently, the only supported type is `Findings`. |
| `Scopes` | [ExportScopes](shapes-5.md#exportscopes) | body | no |  | Limits the export to findings from specific organizational units (OUs) or from the delegated administrator's organization. Only the delegated administrator account can use this parameter; other accounts that specify it receive an `AccessDeniedException`.<br>This parameter is optional. If you omit it, the delegated administrator exports findings from all accounts across the entire organization, and other accounts export only their own findings.<br>You can specify up to 10 entries in `Scopes.AwsOrganizations`. If you specify multiple entries, Security Hub combines them using OR logic. |
| `ClientToken` | string | body | no | length 1..63; pattern `^[\x21-\x7E]{1,64}$` | A unique identifier used to ensure idempotency. |

Response (`StartExportJobV2Response`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ExportJobId` | string | body | length 1..64; pattern `^[a-z0-9]+$` | The unique identifier of the export job that Security Hub started. Use this value with `GetExportJobV2` or `CancelExportJobV2`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-5.md#conflictexception), [`InternalServerException`](shapes-6.md#internalserverexception), [`OrganizationalUnitNotFoundException`](shapes-6.md#organizationalunitnotfoundexception), [`OrganizationNotFoundException`](shapes-6.md#organizationnotfoundexception), [`ServiceQuotaExceededException`](shapes-7.md#servicequotaexceededexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

Example from the model (`smithy.api#examples` of `StartExportJobV2`, lines 47291-47344 of the model file, verbatim): Example – Starting a CSV export of critical findings

```json
          {
            "title": "Example \u2013 Starting a CSV export of critical findings",
            "documentation": "The following example starts an export that writes selected fields of new, critical findings to an Amazon S3 bucket in CSV format.",
            "input": {
              "Name": "quarterly-critical-findings",
              "Destination": {
                "S3": {
                  "BucketArn": "arn:aws:s3:::amzn-s3-demo-bucket",
                  "KmsKeyArn": "arn:aws:kms:aa-example-1:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab",
                  "ObjectPrefix": "security-hub-exports/2026-Q1"
                }
              },
              "OutputConfiguration": {
                "Findings": {
                  "Format": "CSV",
                  "SelectedFields": [
                    "finding_info.title",
                    "severity",
                    "status",
                    "cloud.account.uid",
                    "resources.uid"
                  ],
                  "Filters": {
                    "CompositeOperator": "AND",
                    "CompositeFilters": [
                      {
                        "Operator": "AND",
                        "StringFilters": [
                          {
                            "FieldName": "severity",
                            "Filter": {
                              "Value": "Critical",
                              "Comparison": "EQUALS"
                            }
                          },
                          {
                            "FieldName": "status",
                            "Filter": {
                              "Value": "New",
                              "Comparison": "EQUALS"
                            }
                          }
                        ]
                      }
                    ]
                  }
                }
              },
              "ClientToken": "b3d1f9a2-1c4e-4b9a-9f2e-EXAMPLE11111"
            },
            "output": {
              "ExportJobId": "a1b2c3d4e5f6"
            }
          },
```

Example from the model (`smithy.api#examples` of `StartExportJobV2`, lines 47345-47391 of the model file, verbatim): Example – Starting an OCSF JSON export scoped to an organizational unit

```json
          {
            "title": "Example \u2013 Starting an OCSF JSON export scoped to an organizational unit",
            "documentation": "The following example, run by a delegated administrator, starts an export of the last 30 days of findings for a specific organizational unit (OU) in OCSF JSON format.",
            "input": {
              "Destination": {
                "S3": {
                  "BucketArn": "arn:aws:s3:::amzn-s3-demo-bucket",
                  "KmsKeyArn": "arn:aws:kms:aa-example-1:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab"
                }
              },
              "OutputConfiguration": {
                "Findings": {
                  "Format": "OCSF_JSON",
                  "Filters": {
                    "CompositeOperator": "AND",
                    "CompositeFilters": [
                      {
                        "Operator": "AND",
                        "DateFilters": [
                          {
                            "FieldName": "finding_info.last_seen_time_dt",
                            "Filter": {
                              "DateRange": {
                                "Value": 30,
                                "Unit": "DAYS",
                                "Comparison": "WITHIN"
                              }
                            }
                          }
                        ]
                      }
                    ]
                  }
                }
              },
              "Scopes": {
                "AwsOrganizations": [
                  {
                    "OrganizationalUnitId": "ou-1234-a1b2c3d4"
                  }
                ]
              }
            },
            "output": {
              "ExportJobId": "f6e5d4c3b2a1"
            }
          }
```

### `TagResource`

- Adds one or more tags to a resource.
- HTTP: `POST /tags/{ResourceArn}` (success 200)
- CLI: `aws securityhub tag-resource`
- boto3: `tag_resource` (client `securityhub`)
- IAM actions: `securityhub:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | pattern `^arn:aws:securityhub:` | The ARN of the resource to apply the tags to. |
| `Tags` | map<string, string> | body | yes | length 1..50 | The tags to add to the resource. You can add up to 50 tags at a time. The tag keys can be no longer than 128 characters. The tag values can be no longer than 256 characters. |

Response (`TagResourceResponse`):

(no members)

Errors: [`InternalException`](shapes-6.md#internalexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `TagResource`, lines 47760-47770 of the model file, verbatim): To tag a resource

```json
          {
            "title": "To tag a resource",
            "documentation": "The following example adds the 'Department' and 'Area' tags to the specified resource.",
            "input": {
              "ResourceArn": "arn:aws:securityhub:us-west-1:123456789012:hub/default",
              "Tags": {
                "Department": "Operations",
                "Area": "USMidwest"
              }
            }
          }
```

### `UntagResource`

- Removes one or more tags from a resource.
- HTTP: `DELETE /tags/{ResourceArn}` (success 200)
- CLI: `aws securityhub untag-resource`
- boto3: `untag_resource` (client `securityhub`)
- IAM actions: `securityhub:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | pattern `^arn:aws:securityhub:` | The ARN of the resource to remove the tags from. |
| `TagKeys` | list<string> | query `tagKeys` | yes | length 1..50 | The tag keys associated with the tags to remove from the resource. You can remove up to 50 tags at a time. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`InternalException`](shapes-6.md#internalexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `UntagResource`, lines 48393-48402 of the model file, verbatim): To remove tags from a resource

```json
          {
            "title": "To remove tags from a resource",
            "documentation": "The following example removes the 'Department' tag from the specified resource.",
            "input": {
              "ResourceArn": "arn:aws:securityhub:us-west-1:123456789012:hub/default",
              "TagKeys": [
                "Department"
              ]
            }
          }
```

### `UpdateActionTarget`

- Updates the name and description of a custom action target in Security Hub CSPM.
- HTTP: `PATCH /actionTargets/{ActionTargetArn+}` (success 200)
- CLI: `aws securityhub update-action-target`
- boto3: `update_action_target` (client `securityhub`)
- IAM actions: `securityhub:UpdateActionTarget`

Request (`UpdateActionTargetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ActionTargetArn` | string | uri | yes | pattern `\S` | The ARN of the custom action target to update. |
| `Name` | string | body | no | pattern `\S` | The updated name of the custom action target. |
| `Description` | string | body | no | pattern `\S` | The updated description for the custom action target. |

Response (`UpdateActionTargetResponse`):

(no members)

Errors: [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `UpdateActionTarget`, lines 48506-48514 of the model file, verbatim): To update the name and description of a custom action target

```json
          {
            "title": "To update the name and description of a custom action target",
            "documentation": "The following example updates the name and description of a custom action target in Security Hub. You can create custom actions to automatically respond to Security Hub findings using Amazon EventBridge. ",
            "input": {
              "ActionTargetArn": "arn:aws:securityhub:us-west-1:123456789012:action/custom/Remediation",
              "Name": "Chat custom action",
              "Description": "Sends specified findings to customer service chat"
            }
          }
```

### `UpdateAggregatorV2`

- Udpates the configuration for the Aggregator V2.
- HTTP: `PATCH /aggregatorv2/update/{AggregatorV2Arn+}` (success 200)
- CLI: `aws securityhub update-aggregator-v2`
- boto3: `update_aggregator_v2` (client `securityhub`)
- IAM actions: `securityhub:UpdateAggregatorV2`

Request (`UpdateAggregatorV2Request`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AggregatorV2Arn` | string | uri | yes | pattern `\S` | The ARN of the Aggregator V2. |
| `RegionLinkingMode` | string | body | yes | pattern `\S` | Determines how Amazon Web Services Regions should be linked to the Aggregator V2. |
| `LinkedRegions` | list<string> | body | no |  | A list of Amazon Web Services Regions linked to the aggegation Region. |

Response (`UpdateAggregatorV2Response`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AggregatorV2Arn` | string | body | pattern `\S` | The ARN of the Aggregator V2. |
| `AggregationRegion` | string | body | pattern `\S` | The Amazon Web Services Region where data is aggregated. |
| `RegionLinkingMode` | string | body | pattern `\S` | Determines how Amazon Web Services Regions should be linked to the Aggregator V2. |
| `LinkedRegions` | list<string> | body |  | A list of Amazon Web Services Regions linked to the aggegation Region. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-5.md#conflictexception), [`InternalServerException`](shapes-6.md#internalserverexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

### `UpdateAutomationRuleV2`

- Updates a V2 automation rule.
- HTTP: `PATCH /automationrulesv2/{Identifier}` (success 200)
- CLI: `aws securityhub update-automation-rule-v2`
- boto3: `update_automation_rule_v2` (client `securityhub`)
- IAM actions: `securityhub:UpdateAutomationRuleV2`

Request (`UpdateAutomationRuleV2Request`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Identifier` | string | uri | yes | pattern `\S` | The ARN of the automation rule. |
| `RuleStatus` | [RuleStatusV2](shapes-7.md#rulestatusv2) | body | no |  | The status of the automation rule. |
| `RuleOrder` | float | body | no | range 1.0..1000.0 | Represents a value for the rule priority. |
| `Description` | string | body | no | pattern `\S` | A description of the automation rule. |
| `RuleName` | string | body | no | pattern `\S` | The name of the automation rule. |
| `Criteria` | [Criteria](shapes-8.md#criteria) | body | no |  | The filtering type and configuration of the automation rule. |
| `Actions` | list<[AutomationRulesActionV2](shapes-7.md#automationrulesactionv2)> | body | no | length 1..1 | A list of actions to be performed when the rule criteria is met. |

Response (`UpdateAutomationRuleV2Response`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-5.md#conflictexception), [`InternalServerException`](shapes-6.md#internalserverexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

### `UpdateConfigurationPolicy`

- Updates a configuration policy. Only the Security Hub CSPM delegated administrator can invoke this operation from the home Region.
- HTTP: `PATCH /configurationPolicy/{Identifier}` (success 200)
- CLI: `aws securityhub update-configuration-policy`
- boto3: `update_configuration_policy` (client `securityhub`)
- IAM actions: `securityhub:UpdateConfigurationPolicy`

Request (`UpdateConfigurationPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Identifier` | string | uri | yes | pattern `\S` | The Amazon Resource Name (ARN) or universally unique identifier (UUID) of the configuration policy. |
| `Name` | string | body | no | pattern `\S` | The name of the configuration policy. Alphanumeric characters and the following ASCII characters are permitted: `-, ., !, *, /`. |
| `Description` | string | body | no | pattern `\S` | The description of the configuration policy. |
| `UpdatedReason` | string | body | no | pattern `\S` | The reason for updating the configuration policy. |
| `ConfigurationPolicy` | [Policy](shapes-7.md#policy) | body | no |  | An object that defines how Security Hub CSPM is configured. It includes whether Security Hub CSPM is enabled or disabled, a list of enabled security standards, a list of enabled or disabled security controls, and a list of custom parameter values for specified controls. If you provide a list of security controls that are enabled in the configuration policy, Security Hub CSPM disables all other controls (including newly released controls). If you provide a list of security controls that are disabled in the configuration policy, Security Hub CSPM enables all other controls (including newly released controls).<br>When updating a configuration policy, provide a complete list of standards that you want to enable and a complete list of controls that you want to enable or disable. The updated configuration replaces the current configuration. |

Response (`UpdateConfigurationPolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | pattern `\S` | The ARN of the configuration policy. |
| `Id` | string | body | pattern `\S` | The UUID of the configuration policy. |
| `Name` | string | body | pattern `\S` | The name of the configuration policy. |
| `Description` | string | body | pattern `\S` | The description of the configuration policy. |
| `UpdatedAt` | timestamp | body |  | The date and time, in UTC and ISO 8601 format, that the configuration policy was last updated. |
| `CreatedAt` | timestamp | body |  | The date and time, in UTC and ISO 8601 format, that the configuration policy was created. |
| `ConfigurationPolicy` | [Policy](shapes-7.md#policy) | body |  | An object that defines how Security Hub CSPM is configured. It includes whether Security Hub CSPM is enabled or disabled, a list of enabled security standards, a list of enabled or disabled security controls, and a list of custom parameter values for specified controls. If the request included a list of security controls that are enabled in the configuration policy, Security Hub CSPM disables all other controls (including newly released controls). If the request included a list of security controls that are disabled in the configuration policy, Security Hub CSPM enables all other controls (including newly released controls). |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception), [`ResourceConflictException`](shapes-7.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `UpdateConfigurationPolicy`, lines 48857-48930 of the model file, verbatim): To update a configuration policy

```json
          {
            "title": "To update a configuration policy",
            "documentation": "This operation updates the specified configuration policy.",
            "input": {
              "Identifier": "arn:aws:securityhub:us-east-1:123456789012:configuration-policy/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
              "Name": "TestConfigurationPolicy",
              "Description": "Updated configuration policy for testing FSBP and CIS",
              "UpdatedReason": "Enabling ACM.2",
              "ConfigurationPolicy": {
                "SecurityHub": {
                  "ServiceEnabled": true,
                  "EnabledStandardIdentifiers": [
                    "arn:aws:securityhub:us-east-1::standards/aws-foundational-security-best-practices/v/1.0.0",
                    "arn:aws:securityhub:::ruleset/cis-aws-foundations-benchmark/v/1.2.0"
                  ],
                  "SecurityControlsConfiguration": {
                    "DisabledSecurityControlIdentifiers": [
                      "CloudWatch.1",
                      "CloudWatch.2"
                    ],
                    "SecurityControlCustomParameters": [
                      {
                        "SecurityControlId": "ACM.1",
                        "Parameters": {
                          "daysToExpiration": {
                            "ValueType": "CUSTOM",
                            "Value": {
                              "Integer": 21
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
              "Description": "Updated configuration policy for testing FSBP and CIS",
              "UpdatedAt": "2023-01-12T06:17:17.154Z",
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
                      "CloudWatch.1",
                      "CloudWatch.2"
                    ],
                    "SecurityControlCustomParameters": [
                      {
                        "SecurityControlId": "ACM.1",
                        "Parameters": {
                          "daysToExpiration": {
                            "ValueType": "CUSTOM",
                            "Value": {
                              "Integer": 21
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

### `UpdateConnector`

- Updates a CSPM connector's configuration, such as the scope or regions for the connected cloud provider.
- HTTP: `PATCH /connectors/{ConnectorId+}` (success 200)
- CLI: `aws securityhub update-connector`
- boto3: `update_connector` (client `securityhub`)
- IAM actions: `securityhub:UpdateConnector`

Request (`UpdateConnectorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConnectorId` | string | uri | yes | pattern `\S` | The unique identifier of the connector to update. |
| `Description` | string | body | no | pattern `\S` | The updated description of the connector. |
| `Provider` | [CspmProviderUpdateConfiguration](shapes-7.md#cspmproviderupdateconfiguration) | body | no |  | The updated cloud provider configuration for the connector. |

Response (`UpdateConnectorResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ConnectorStatus` | [CspmConnectorStatus](shapes-5.md#cspmconnectorstatus) | body |  | The connectivity status of the connector after the update. |
| `EnablementStatus` | [CspmEnablementStatus](shapes-5.md#cspmenablementstatus) | body |  | The enablement status of the connector after the update. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-5.md#conflictexception), [`InternalServerException`](shapes-6.md#internalserverexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

Example from the model (`smithy.api#examples` of `UpdateConnector`, lines 49063-49090 of the model file, verbatim): To update a CSPM connector

```json
          {
            "title": "To update a CSPM connector",
            "documentation": "This operation updates the configuration of a CSPM connector.",
            "input": {
              "ConnectorId": "cspm-a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
              "Description": "Updated connector description",
              "Provider": {
                "Azure": {
                  "ScopeConfiguration": {
                    "ScopeType": "SUBSCRIPTION",
                    "ScopeValues": [
                      "sub-1234-5678-abcd",
                      "sub-9012-3456-efgh"
                    ]
                  },
                  "AzureRegions": [
                    "eastus",
                    "westus2",
                    "northeurope"
                  ]
                }
              }
            },
            "output": {
              "ConnectorStatus": "CONNECTED",
              "EnablementStatus": "PENDING_UPDATE"
            }
          }
```

### `UpdateConnectorV2`

- Grants permission to update a connectorV2 based on its id and input parameters.
- HTTP: `PATCH /connectorsv2/{ConnectorId+}` (success 200)
- CLI: `aws securityhub update-connector-v2`
- boto3: `update_connector_v2` (client `securityhub`)
- IAM actions: `securityhub:UpdateConnectorV2`

Request (`UpdateConnectorV2Request`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConnectorId` | string | uri | yes | pattern `\S` | The UUID of the connectorV2 to identify connectorV2 resource. |
| `Description` | string | body | no | pattern `\S` | The description of the connectorV2. |
| `Provider` | [ProviderUpdateConfiguration](shapes-7.md#providerupdateconfiguration) | body | no |  | The third-party provider’s service configuration. |

Response (`UpdateConnectorV2Response`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ConnectorStatus` | [ConnectorStatus](shapes-5.md#connectorstatus) | body |  | The status of the connector after the update. |
| `EnablementStatus` | [EnablementStatus](shapes-5.md#enablementstatus) | body |  | The enablement status of the connector after the update. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-5.md#conflictexception), [`InternalServerException`](shapes-6.md#internalserverexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

### `UpdateFindingAggregator`

- Note:<br>The aggregation Region is now called the home Region.<br>Updates cross-Region aggregation settings. You can use this operation to update the Region linking mode and the list of included or excluded Amazon Web Services Regions. However, you can't use this operation to change the home Region.<br>You can invoke this operation from the current home Region only.
- HTTP: `PATCH /findingAggregator/update` (success 200)
- CLI: `aws securityhub update-finding-aggregator`
- boto3: `update_finding_aggregator` (client `securityhub`)
- IAM actions: `securityhub:UpdateFindingAggregator`

Request (`UpdateFindingAggregatorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FindingAggregatorArn` | string | body | yes | pattern `\S` | The ARN of the finding aggregator. To obtain the ARN, use `ListFindingAggregators`. |
| `RegionLinkingMode` | string | body | yes | pattern `\S` | Indicates whether to aggregate findings from all of the available Regions in the current partition. Also determines whether to automatically aggregate findings from new Regions as Security Hub CSPM supports them and you opt into them.<br>The selected option also determines how to use the Regions provided in the Regions list.<br>The options are as follows:<br>- `ALL_REGIONS` - Aggregates findings from all of the Regions where Security Hub CSPM is enabled. When you choose this option, Security Hub CSPM also automatically aggregates findings from new Regions as Security Hub CSPM supports them and you opt into them.<br>- `ALL_REGIONS_EXCEPT_SPECIFIED` - Aggregates findings from all of the Regions where Security Hub CSPM is enabled, except for the Regions listed in the `Regions` parameter. When you choose this option, Security Hub CSPM also automatically aggregates findings from new Regions as Security Hub CSPM supports them and you opt into them.<br>- `SPECIFIED_REGIONS` - Aggregates findings only from the Regions listed in the `Regions` parameter. Security Hub CSPM does not automatically aggregate findings from new Regions.<br>- `NO_REGIONS` - Aggregates no data because no Regions are selected as linked Regions. |
| `Regions` | list<string> | body | no |  | If `RegionLinkingMode` is `ALL_REGIONS_EXCEPT_SPECIFIED`, then this is a space-separated list of Regions that don't replicate and send findings to the home Region.<br>If `RegionLinkingMode` is `SPECIFIED_REGIONS`, then this is a space-separated list of Regions that do replicate and send findings to the home Region.<br>An `InvalidInputException` error results if you populate this field while `RegionLinkingMode` is `NO_REGIONS`. |

Response (`UpdateFindingAggregatorResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `FindingAggregatorArn` | string | body | pattern `\S` | The ARN of the finding aggregator. |
| `FindingAggregationRegion` | string | body | pattern `\S` | The home Region. Findings generated in linked Regions are replicated and sent to the home Region. |
| `RegionLinkingMode` | string | body | pattern `\S` | Indicates whether to link all Regions, all Regions except for a list of excluded Regions, or a list of included Regions. |
| `Regions` | list<string> | body |  | The list of excluded Regions or included Regions. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `UpdateFindingAggregator`, lines 49263-49283 of the model file, verbatim): To update cross-Region aggregation settings

```json
          {
            "title": "To update cross-Region aggregation settings",
            "documentation": "The following example updates the cross-Region aggregation configuration. You use this operation to change the list of linked Regions and the treatment of new Regions. However, you cannot use this operation to change the aggregation Region.",
            "input": {
              "FindingAggregatorArn": "arn:aws:securityhub:us-east-1:123456789012:finding-aggregator/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
              "RegionLinkingMode": "SPECIFIED_REGIONS",
              "Regions": [
                "us-west-1",
                "us-west-2"
              ]
            },
            "output": {
              "FindingAggregatorArn": "arn:aws:securityhub:us-east-1:123456789012:finding-aggregator/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
              "FindingAggregationRegion": "us-east-1",
              "RegionLinkingMode": "SPECIFIED_REGIONS",
              "Regions": [
                "us-west-1",
                "us-west-2"
              ]
            }
          }
```

### `UpdateFindings`

- `UpdateFindings` is a deprecated operation. Instead of `UpdateFindings`, use the `BatchUpdateFindings` operation.<br>The `UpdateFindings` operation updates the `Note` and `RecordState` of the Security Hub CSPM aggregated findings that the filter attributes specify. Any member account that can view the finding can also see the update to the finding.<br>Finding updates made with `UpdateFindings` aren't persisted if the same finding is later updated by the finding provider through the `BatchImportFindings` operation. In addition, Security Hub CSPM doesn't record updates made with `UpdateFindings` in the finding history.
- HTTP: `PATCH /findings` (success 200)
- CLI: `aws securityhub update-findings`
- boto3: `update_findings` (client `securityhub`)
- IAM actions: `securityhub:UpdateFindings`

Request (`UpdateFindingsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Filters` | [AwsSecurityFindingFilters](shapes-8.md#awssecurityfindingfilters) | body | yes |  | A collection of attributes that specify which findings you want to update. |
| `Note` | [NoteUpdate](shapes-6.md#noteupdate) | body | no |  | The updated note for the finding. |
| `RecordState` | [RecordState](shapes-6.md#recordstate) | body | no |  | The updated record state for the finding. |

Response (`UpdateFindingsResponse`):

(no members)

Errors: [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception)

### `UpdateInsight`

- Updates the Security Hub CSPM insight identified by the specified insight ARN.
- HTTP: `PATCH /insights/{InsightArn+}` (success 200)
- CLI: `aws securityhub update-insight`
- boto3: `update_insight` (client `securityhub`)
- IAM actions: `securityhub:UpdateInsight`

Request (`UpdateInsightRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `InsightArn` | string | uri | yes | pattern `\S` | The ARN of the insight that you want to update. |
| `Name` | string | body | no | pattern `\S` | The updated name for the insight. |
| `Filters` | [AwsSecurityFindingFilters](shapes-8.md#awssecurityfindingfilters) | body | no |  | The updated filters that define this insight. |
| `GroupByAttribute` | string | body | no | pattern `\S` | The updated `GroupBy` attribute that defines this insight. |

Response (`UpdateInsightResponse`):

(no members)

Errors: [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `UpdateInsight`, lines 49451-49472 of the model file, verbatim): To update an insight

```json
          {
            "title": "To update an insight",
            "documentation": "The following example updates the specified Security Hub insight.",
            "input": {
              "InsightArn": "arn:aws:securityhub:us-west-1:123456789012:insight/123456789012/custom/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
              "Name": "High severity role findings",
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
                    "Value": "HIGH"
                  }
                ]
              }
            }
          }
```

### `UpdateOrganizationConfiguration`

- Updates the configuration of your organization in Security Hub CSPM. Only the Security Hub CSPM administrator account can invoke this operation.
- HTTP: `POST /organization/configuration` (success 200)
- CLI: `aws securityhub update-organization-configuration`
- boto3: `update_organization_configuration` (client `securityhub`)
- IAM actions: `securityhub:UpdateOrganizationConfiguration`

Request (`UpdateOrganizationConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AutoEnable` | boolean | body | yes |  | Whether to automatically enable Security Hub CSPM in new member accounts when they join the organization.<br>If set to `true`, then Security Hub CSPM is automatically enabled in new accounts. If set to `false`, then Security Hub CSPM isn't enabled in new accounts automatically. The default value is `false`.<br>If the `ConfigurationType` of your organization is set to `CENTRAL`, then this field is set to `false` and can't be changed in the home Region and linked Regions. However, in that case, the delegated administrator can create a configuration policy in which Security Hub CSPM is enabled and associate the policy with new organization accounts. |
| `AutoEnableStandards` | [AutoEnableStandards](shapes-1.md#autoenablestandards) | body | no |  | Whether to automatically enable Security Hub CSPM [default standards](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-standards-enable-disable.html) in new member accounts when they join the organization.<br>The default value of this parameter is equal to `DEFAULT`.<br>If equal to `DEFAULT`, then Security Hub CSPM default standards are automatically enabled for new member accounts. If equal to `NONE`, then default standards are not automatically enabled for new member accounts.<br>If the `ConfigurationType` of your organization is set to `CENTRAL`, then this field is set to `NONE` and can't be changed in the home Region and linked Regions. However, in that case, the delegated administrator can create a configuration policy in which specific security standards are enabled and associate the policy with new organization accounts. |
| `OrganizationConfiguration` | [OrganizationConfiguration](shapes-6.md#organizationconfiguration) | body | no |  |  |

Response (`UpdateOrganizationConfigurationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception), [`ResourceConflictException`](shapes-7.md#resourceconflictexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `UpdateOrganizationConfiguration`, lines 49556-49566 of the model file, verbatim): To update organization configuration

```json
          {
            "title": "To update organization configuration",
            "documentation": "This operation updates the way your organization is configured in Security Hub. Only a Security Hub administrator account can invoke this operation.",
            "input": {
              "AutoEnable": false,
              "AutoEnableStandards": "NONE",
              "OrganizationConfiguration": {
                "ConfigurationType": "CENTRAL"
              }
            }
          }
```

### `UpdateSecurityControl`

- Updates the properties of a security control.
- HTTP: `PATCH /securityControl/update` (success 200)
- CLI: `aws securityhub update-security-control`
- boto3: `update_security_control` (client `securityhub`)
- IAM actions: `securityhub:UpdateSecurityControl`, `securityhub:UpdateStandardsControl`

Request (`UpdateSecurityControlRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SecurityControlId` | string | body | yes | pattern `\S` | The Amazon Resource Name (ARN) or ID of the control to update. |
| `Parameters` | map<string, [ParameterConfiguration](shapes-6.md#parameterconfiguration)> | body | yes |  | An object that specifies which security control parameters to update. |
| `LastUpdateReason` | string | body | no | pattern `^([^\u0000-\u007F]\|[-_ a-zA-Z0-9])+$` | The most recent reason for updating the properties of the security control. This field accepts alphanumeric characters in addition to white spaces, dashes, and underscores. |

Response (`UpdateSecurityControlResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception), [`ResourceInUseException`](shapes-7.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `UpdateSecurityControl`, lines 49641-49657 of the model file, verbatim): To update security control properties

```json
          {
            "title": "To update security control properties",
            "documentation": "The following example updates the specified security control. Specifically, this example updates control parameters.",
            "input": {
              "SecurityControlId": "ACM.1",
              "Parameters": {
                "maxCredentialUsageAge": {
                  "ValueType": "CUSTOM",
                  "Value": {
                    "Integer": 15
                  }
                }
              },
              "LastUpdateReason": "Comply with internal requirements"
            },
            "output": {}
          }
```

### `UpdateSecurityHubConfiguration`

- Updates configuration options for Security Hub CSPM.
- HTTP: `PATCH /accounts` (success 200)
- CLI: `aws securityhub update-security-hub-configuration`
- boto3: `update_security_hub_configuration` (client `securityhub`)
- IAM actions: `securityhub:UpdateSecurityHubConfiguration`

Request (`UpdateSecurityHubConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AutoEnableControls` | boolean | body | no |  | Whether to automatically enable new controls when they are added to standards that are enabled.<br>By default, this is set to `true`, and new controls are enabled automatically. To not automatically enable new controls, set this to `false`.<br>When you automatically enable new controls, you can interact with the controls in the console and programmatically immediately after release. However, automatically enabled controls have a temporary default status of `DISABLED`. It can take up to several days for Security Hub CSPM to process the control release and designate the control as `ENABLED` in your account. During the processing period, you can manually enable or disable a control, and Security Hub CSPM will maintain that designation regardless of whether you have `AutoEnableControls` set to `true`. |
| `ControlFindingGenerator` | [ControlFindingGenerator](shapes-5.md#controlfindinggenerator) | body | no |  | Updates whether the calling account has consolidated control findings turned on. If the value for this field is set to `SECURITY_CONTROL`, Security Hub CSPM generates a single finding for a control check even when the check applies to multiple enabled standards.<br>If the value for this field is set to `STANDARD_CONTROL`, Security Hub CSPM generates separate findings for a control check when the check applies to multiple enabled standards.<br>For accounts that are part of an organization, this value can only be updated in the administrator account. |

Response (`UpdateSecurityHubConfigurationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `UpdateSecurityHubConfiguration`, lines 49734-49741 of the model file, verbatim): To update Security Hub settings

```json
          {
            "title": "To update Security Hub settings",
            "documentation": "The following example updates Security Hub settings to turn on consolidated control findings, and to automatically enable new controls in enabled standards.",
            "input": {
              "AutoEnableControls": true,
              "ControlFindingGenerator": "SECURITY_CONTROL"
            }
          }
```

### `UpdateStandardsControl`

- Used to control whether an individual security standard control is enabled or disabled.<br>Calls to this operation return a `RESOURCE_NOT_FOUND_EXCEPTION` error when the standard subscription for the control has `StandardsControlsUpdatable` value `NOT_READY_FOR_UPDATES`.
- HTTP: `PATCH /standards/control/{StandardsControlArn+}` (success 200)
- CLI: `aws securityhub update-standards-control`
- boto3: `update_standards_control` (client `securityhub`)
- IAM actions: `securityhub:UpdateStandardsControl`

Request (`UpdateStandardsControlRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `StandardsControlArn` | string | uri | yes | pattern `\S` | The ARN of the security standard control to enable or disable. |
| `ControlStatus` | [ControlStatus](shapes-5.md#controlstatus) | body | no |  | The updated status of the security standard control. |
| `DisabledReason` | string | body | no | pattern `\S` | A description of the reason why you are disabling a security standard control. If you are disabling a control, then this is required. |

Response (`UpdateStandardsControlResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `UpdateStandardsControl`, lines 49805-49813 of the model file, verbatim): To update the enablement status of a standard control

```json
          {
            "title": "To update the enablement status of a standard control",
            "documentation": "The following example disables the specified control in the specified security standard.",
            "input": {
              "StandardsControlArn": "arn:aws:securityhub:us-west-1:123456789012:control/pci-dss/v/3.2.1/PCI.AutoScaling.1",
              "ControlStatus": "DISABLED",
              "DisabledReason": "Not applicable to my service"
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/securityhub/service/2018-10-26/securityhub-2018-10-26.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Mentions deprecation: the model description of the operation `UpdateFindings` says "UpdateFindings is a deprecated operation. Instead of UpdateFindings, use the BatchUpdateFindings operation." (no `smithy.api#deprecated` trait; the text may refer to another item or to a status value, so read it for what is deprecated).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_securityhub.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/securityhub/2018-10-26/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/securityhub/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
