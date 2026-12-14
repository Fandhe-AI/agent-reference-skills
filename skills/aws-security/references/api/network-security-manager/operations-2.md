---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/network-security-manager/service/2025-10-30/network-security-manager-2025-10-30.json
---

# AWS Network Security Manager Customer API operations (network-security-manager) (part 2/2)

## Signature / Usage

Operations of `network-security-manager` (sdkId `Network Security Manager`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `ListRules`

- Lists the rules in the account. You can filter the results by status and page through them using `maxResults` and `nextToken`.
- HTTP: `GET /rules` (success 200)
- CLI: `aws network-security-manager list-rules`
- boto3: `list_rules` (client `network-security-manager`)
- IAM actions: `network-security-manager:ListRules`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `rules`
- Read-only

Request (`ListRulesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in a single call. Valid range: 1-100. To retrieve the remaining results, use the returned `nextToken` value in a subsequent call. |
| `nextToken` | string | query `nextToken` | no | length 1..4096; pattern `^[0-9A-Za-z:/+=_-]+$` | The token for the next page of results. To retrieve the next page, call the operation again and provide this value. When there are no more results, this value is null. |
| `status` | [EntityStatusFilter](shapes-1.md#entitystatusfilter) | query `status` | no |  | Filters the results by status, either `ACTIVE` or `DRAFT`. |

Response (`ListRulesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..4096; pattern `^[0-9A-Za-z:/+=_-]+$` | The token for the next page of results. To retrieve the next page, call the operation again and provide this value. When there are no more results, this value is null. |
| `rules` | list<[RuleSummary](shapes-1.md#rulesummary)> | body | length ..100 | The list of rules. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `ListRules`, lines 6691-6713 of the model file, verbatim): List rules

```json
          {
            "title": "List rules",
            "documentation": "Lists the published rules in the account, one page at a time.",
            "input": {
              "maxResults": 10,
              "status": "ACTIVE"
            },
            "output": {
              "rules": [
                {
                  "ruleId": "abc123",
                  "ruleArn": "arn:aws:network-security-manager:us-east-1:123456789012:rule:abc123",
                  "ruleName": "block-known-bad-ips",
                  "firewallType": "WAF",
                  "ruleType": "INSPECTION",
                  "status": "ACTIVE",
                  "version": "2",
                  "hasPublishedVersion": true,
                  "updatedAt": "2026-08-20T12:00:00Z"
                }
              ]
            }
          }
```

### `ListScopeSnapshots`

- Lists the snapshots of the specified scope.
- HTTP: `GET /scopes/{scopeIdentifier}/snapshots` (success 200)
- CLI: `aws network-security-manager list-scope-snapshots`
- boto3: `list_scope_snapshots` (client `network-security-manager`)
- IAM actions: `network-security-manager:ListScopeSnapshots`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `snapshots`
- Read-only

Request (`ListScopeSnapshotsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `scopeIdentifier` | string | uri | yes | length 1..1010 | The identifier of the scope. This is the scope's Amazon Resource Name (ARN). |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in a single call. Valid range: 1-100. To retrieve the remaining results, use the returned `nextToken` value in a subsequent call. |
| `nextToken` | string | query `nextToken` | no | length 1..4096; pattern `^[0-9A-Za-z:/+=_-]+$` | The token for the next page of results. To retrieve the next page, call the operation again and provide this value. When there are no more results, this value is null. |

Response (`ListScopeSnapshotsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..4096; pattern `^[0-9A-Za-z:/+=_-]+$` | The token for the next page of results. To retrieve the next page, call the operation again and provide this value. When there are no more results, this value is null. |
| `snapshots` | list<[ScopeSummary](shapes-1.md#scopesummary)> | body | length ..100 | The snapshots of the scope. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `ListScopeSnapshots`, lines 6816-6835 of the model file, verbatim): List the snapshots of a scope

```json
          {
            "title": "List the snapshots of a scope",
            "documentation": "Lists the immutable snapshots that have been created for a scope.",
            "input": {
              "scopeIdentifier": "arn:aws:network-security-manager:us-east-1:123456789012:scope:abc123",
              "maxResults": 10
            },
            "output": {
              "snapshots": [
                {
                  "scopeId": "abc123",
                  "scopeArn": "arn:aws:network-security-manager:us-east-1:123456789012:scope:abc123:2",
                  "scopeName": "production-web-apps",
                  "status": "ACTIVE",
                  "version": "2",
                  "updatedAt": "2026-08-20T12:00:00Z"
                }
              ]
            }
          }
```

### `ListScopes`

- Lists the scopes in the account. You can filter the results by status and page through them using `maxResults` and `nextToken`.
- HTTP: `GET /scopes` (success 200)
- CLI: `aws network-security-manager list-scopes`
- boto3: `list_scopes` (client `network-security-manager`)
- IAM actions: `network-security-manager:ListScopes`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `scopes`
- Read-only

Request (`ListScopesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in a single call. Valid range: 1-100. To retrieve the remaining results, use the returned `nextToken` value in a subsequent call. |
| `nextToken` | string | query `nextToken` | no | length 1..4096; pattern `^[0-9A-Za-z:/+=_-]+$` | The token for the next page of results. To retrieve the next page, call the operation again and provide this value. When there are no more results, this value is null. |
| `status` | [EntityStatusFilter](shapes-1.md#entitystatusfilter) | query `status` | no |  | Filters the results by status: `ACTIVE`, `DRAFT`, or `DISABLED`. |

Response (`ListScopesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..4096; pattern `^[0-9A-Za-z:/+=_-]+$` | The token for the next page of results. To retrieve the next page, call the operation again and provide this value. When there are no more results, this value is null. |
| `scopes` | list<[ScopeSummary](shapes-1.md#scopesummary)> | body | length ..100 | The list of scopes. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Lists the tags associated with the specified resource.
- HTTP: `GET /tags/{resourceArn}` (success 200)
- CLI: `aws network-security-manager list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `network-security-manager`)
- IAM actions: `network-security-manager:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 20..1010; pattern `^arn(:[a-z0-9]+([.-][a-z0-9]+)*){2}(:([a-z0-9]+([.-][a-z0-9]+)*)?){2}:(.+)$` | The ARN of the resource to list tags for. The ARN must not include a `:DRAFT` qualifier. |

Response (`ListTagsForResourceOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | body | length ..200 | The tags associated with the resource. Each tag is a key-value pair. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `ListTagsForResource`, lines 7075-7087 of the model file, verbatim): List the tags on a resource

```json
          {
            "title": "List the tags on a resource",
            "documentation": "Lists the tags associated with a Network Security Manager resource.",
            "input": {
              "resourceArn": "arn:aws:network-security-manager:us-east-1:123456789012:policy:xyz789"
            },
            "output": {
              "tags": {
                "Environment": "Production",
                "Team": "NetworkSecurity"
              }
            }
          }
```

### `ListTemplateSnapshots`

- Lists the snapshots of the specified template.
- HTTP: `GET /templates/{templateIdentifier}/snapshots` (success 200)
- CLI: `aws network-security-manager list-template-snapshots`
- boto3: `list_template_snapshots` (client `network-security-manager`)
- IAM actions: `network-security-manager:ListTemplateSnapshots`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `snapshots`
- Read-only

Request (`ListTemplateSnapshotsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `templateIdentifier` | string | uri | yes | length 1..1010 | The identifier of the template. This is the template's Amazon Resource Name (ARN). |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in a single call. Valid range: 1-100. To retrieve the remaining results, use the returned `nextToken` value in a subsequent call. |
| `nextToken` | string | query `nextToken` | no | length 1..4096; pattern `^[0-9A-Za-z:/+=_-]+$` | The token for the next page of results. To retrieve the next page, call the operation again and provide this value. When there are no more results, this value is null. |

Response (`ListTemplateSnapshotsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..4096; pattern `^[0-9A-Za-z:/+=_-]+$` | The token for the next page of results. To retrieve the next page, call the operation again and provide this value. When there are no more results, this value is null. |
| `snapshots` | list<[TemplateSummary](shapes-1.md#templatesummary)> | body | length ..100 | The snapshots of the template. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `ListTemplateSnapshots`, lines 7163-7183 of the model file, verbatim): List the snapshots of a template

```json
          {
            "title": "List the snapshots of a template",
            "documentation": "Lists the immutable snapshots that have been created for a template.",
            "input": {
              "templateIdentifier": "arn:aws:network-security-manager:us-east-1:123456789012:template:xyz789",
              "maxResults": 10
            },
            "output": {
              "snapshots": [
                {
                  "templateId": "xyz789",
                  "templateArn": "arn:aws:network-security-manager:us-east-1:123456789012:template:xyz789:2",
                  "templateName": "standard-waf-template",
                  "status": "ACTIVE",
                  "version": "2",
                  "firewallType": "WAF",
                  "updatedAt": "2026-08-20T12:00:00Z"
                }
              ]
            }
          }
```

### `ListTemplates`

- Lists the templates in the account. You can filter the results by status and page through them using `maxResults` and `nextToken`.
- HTTP: `GET /templates` (success 200)
- CLI: `aws network-security-manager list-templates`
- boto3: `list_templates` (client `network-security-manager`)
- IAM actions: `network-security-manager:ListTemplates`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `templates`
- Read-only

Request (`ListTemplatesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in a single call. Valid range: 1-100. To retrieve the remaining results, use the returned `nextToken` value in a subsequent call. |
| `nextToken` | string | query `nextToken` | no | length 1..4096; pattern `^[0-9A-Za-z:/+=_-]+$` | The token for the next page of results. To retrieve the next page, call the operation again and provide this value. When there are no more results, this value is null. |
| `status` | [EntityStatusFilter](shapes-1.md#entitystatusfilter) | query `status` | no |  | Filters the results by status, either `ACTIVE` or `DRAFT`. |
| `templateOwner` | [TemplateOwner](shapes-1.md#templateowner) | query `templateOwner` | no |  | Specifies which templates to list. The default is `CUSTOMER`. Valid values:<br>- `CUSTOMER` – Lists the templates in your account.<br>- `AWS` – Lists the AWS managed templates. |

Response (`ListTemplatesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..4096; pattern `^[0-9A-Za-z:/+=_-]+$` | The token for the next page of results. To retrieve the next page, call the operation again and provide this value. When there are no more results, this value is null. |
| `templates` | list<[TemplateSummary](shapes-1.md#templatesummary)> | body | length ..100 | The list of templates. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `ListTemplates`, lines 7287-7308 of the model file, verbatim): List templates

```json
          {
            "title": "List templates",
            "documentation": "Lists the published templates in the account, one page at a time.",
            "input": {
              "maxResults": 10,
              "status": "ACTIVE"
            },
            "output": {
              "templates": [
                {
                  "templateId": "xyz789",
                  "templateArn": "arn:aws:network-security-manager:us-east-1:123456789012:template:xyz789",
                  "templateName": "standard-waf-template",
                  "status": "ACTIVE",
                  "version": "2",
                  "hasPublishedVersion": true,
                  "firewallType": "WAF",
                  "updatedAt": "2026-08-20T12:00:00Z"
                }
              ]
            }
          }
```

### `PutAdminAccount`

- Sets the AWS account that serves as an AWS Network Security Manager administrator account, and optionally configures the scope of resources that the administrator can manage.<br>You can't set an administrator account again immediately after you remove it, or while the service creates its service-linked role. Retry the request after a few minutes.
- HTTP: `PUT /admin-account` (success 200)
- CLI: `aws network-security-manager put-admin-account`
- boto3: `put_admin_account` (client `network-security-manager`)
- IAM actions: `network-security-manager:PutAdminAccount`
- Idempotent

Request (`PutAdminAccountRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountId` | string | body | yes | length 12..12; pattern `^(?:[0-9]{12})$` | The AWS account ID to set as the AWS Network Security Manager administrator account. |
| `priority` | integer | body | yes | range 1..10 | The priority to assign to the administrator account. |
| `adminScope` | [AdminScopeInput](shapes-1.md#adminscopeinput) | body | no |  | The scope of accounts, organizational units, and firewall types that the administrator can manage. |

Response (`PutAdminAccountResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `adminAccountDetails` | [AdminAccountDetails](shapes-1.md#adminaccountdetails) | body |  | The details of the administrator account that was set. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `PutAdminAccount`, lines 8332-8379 of the model file, verbatim): Designate an administrator account

```json
          {
            "title": "Designate an administrator account",
            "documentation": "Designates an account as a Network Security Manager administrator, scoped to a specific organizational unit and the WAF firewall type.",
            "input": {
              "accountId": "234567890123",
              "priority": 2,
              "adminScope": {
                "scopeFilter": {
                  "includeOnly": {
                    "organizationalUnits": [
                      "ou-abcd-12345678"
                    ]
                  }
                },
                "firewallTypeScope": {
                  "allFirewallTypesEnabled": false,
                  "firewallTypes": [
                    "WAF"
                  ]
                }
              }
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

### `TagResource`

- Adds or overwrites the specified tags on the given resource.
- HTTP: `POST /tags/{resourceArn}` (success 204)
- CLI: `aws network-security-manager tag-resource`
- boto3: `tag_resource` (client `network-security-manager`)
- IAM actions: `network-security-manager:TagResource`
- Idempotent

Request (`TagResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 20..1010; pattern `^arn(:[a-z0-9]+([.-][a-z0-9]+)*){2}(:([a-z0-9]+([.-][a-z0-9]+)*)?){2}:(.+)$` | The ARN of the resource to tag. The ARN must not include a `:DRAFT` qualifier. |
| `tags` | map<string, string> | body | yes | length ..200 | The tags to add to the resource. |

Response (`TagResourceOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TagPolicyViolationException`](shapes-1.md#tagpolicyviolationexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `TagResource`, lines 9867-9877 of the model file, verbatim): Tag a resource

```json
          {
            "title": "Tag a resource",
            "documentation": "Adds tags to a Network Security Manager resource.",
            "input": {
              "resourceArn": "arn:aws:network-security-manager:us-east-1:123456789012:policy:xyz789",
              "tags": {
                "Environment": "Production",
                "Team": "NetworkSecurity"
              }
            }
          }
```

### `UntagResource`

- Removes the specified tags from the given resource.
- HTTP: `DELETE /tags/{resourceArn}` (success 204)
- CLI: `aws network-security-manager untag-resource`
- boto3: `untag_resource` (client `network-security-manager`)
- IAM actions: `network-security-manager:UntagResource`
- Idempotent

Request (`UntagResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 20..1010; pattern `^arn(:[a-z0-9]+([.-][a-z0-9]+)*){2}(:([a-z0-9]+([.-][a-z0-9]+)*)?){2}:(.+)$` | The ARN of the resource to remove tags from. The ARN must not include a `:DRAFT` qualifier. |
| `tagKeys` | list<string> | query `tagKeys` | yes | length ..200 | The keys of the tags to remove from the resource. |

Response (`UntagResourceOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TagPolicyViolationException`](shapes-1.md#tagpolicyviolationexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `UntagResource`, lines 10272-10281 of the model file, verbatim): Remove tags from a resource

```json
          {
            "title": "Remove tags from a resource",
            "documentation": "Removes the specified tag keys from a Network Security Manager resource.",
            "input": {
              "resourceArn": "arn:aws:network-security-manager:us-east-1:123456789012:policy:xyz789",
              "tagKeys": [
                "Environment"
              ]
            }
          }
```

### `UpdateDeployment`

- Updates the specified deployment. To prevent conflicting concurrent updates, provide the current `updateToken`. Use `isPublished` to publish the update or keep the deployment as a draft.
- HTTP: `PATCH /deployments/{deploymentIdentifier}` (success 200)
- CLI: `aws network-security-manager update-deployment`
- boto3: `update_deployment` (client `network-security-manager`)
- IAM actions: `network-security-manager:UpdateDeployment`
- Idempotent

Request (`UpdateDeploymentInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `deploymentIdentifier` | string | uri | yes | length 1..1010 | The identifier of the deployment. This is the deployment's Amazon Resource Name (ARN). |
| `updateToken` | string | body | yes | length 36..36; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | A token used for optimistic concurrency control. Each read and write returns an `updateToken`. Provide the most recent value on your next update to detect and prevent conflicting concurrent modifications. |
| `deploymentDescription` | string | body | no | length ..256; pattern `^[a-zA-Z0-9 _.:/=+\-@]*$` | A description of the deployment. |
| `deploymentConfiguration` | [DeploymentConfiguration](shapes-1.md#deploymentconfiguration) | body | no |  | The configuration settings for the deployment. |
| `associatedPolicyList` | list<[PolicyReference](shapes-1.md#policyreference)> | body | no | length 1..2 | The policies associated with the deployment. |
| `associatedScopeList` | list<[ScopeReference](shapes-1.md#scopereference)> | body | no | length 1..1 | The scope associated with the deployment. A deployment has exactly one scope. |
| `isPublished` | boolean | body | yes |  | Specifies whether to publish the resource. When `true`, the resource is saved in published (`ACTIVE`) state. When `false`, it is saved as a draft (`DRAFT`). |
| `clientToken` | string | body | no | length 1..64; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive token that you provide to ensure that the operation completes no more than one time. If you retry a request with the same client token and the same parameters, the service returns the result of the original successful request. |

Response (`UpdateDeploymentOutput`):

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

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdatePolicy`

- Updates the specified policy. To prevent conflicting concurrent updates, provide the current `updateToken`. Use `isPublished` to publish the update or keep the policy as a draft.
- HTTP: `PATCH /policies/{policyIdentifier}` (success 200)
- CLI: `aws network-security-manager update-policy`
- boto3: `update_policy` (client `network-security-manager`)
- IAM actions: `network-security-manager:UpdatePolicy`
- Idempotent

Request (`UpdatePolicyInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `policyIdentifier` | string | uri | yes | length 1..1010 | The identifier of the policy. This is the policy's Amazon Resource Name (ARN). |
| `updateToken` | string | body | yes | length 36..36; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | A token used for optimistic concurrency control. Each read and write returns an `updateToken`. Provide the most recent value on your next update to detect and prevent conflicting concurrent modifications. |
| `policyDescription` | string | body | no | length ..256; pattern `^[a-zA-Z0-9 _.:/=+\-@]*$` | A description of the policy. |
| `priority` | integer | body | no | range 1.. | The priority of the resource. A lower number indicates a higher priority. |
| `associatedTemplateAndRuleList` | list<[TemplateOrRuleReference](shapes-1.md#templateorrulereference)> | body | no | length 0..100 | The templates and rules to associate with the policy. For AWS WAF policies, specify 1 to 100 templates or rules, of which at most 2 can be templates. For AWS Shield Advanced policies, this list must be empty. |
| `policyConfiguration` | [PolicyConfiguration](shapes-1.md#policyconfiguration) | body | no |  | The configuration settings that control the policy's behavior, including remediation and firewall-type-specific settings. |
| `isPublished` | boolean | body | yes |  | Specifies whether to publish the resource. When `true`, the resource is saved in published (`ACTIVE`) state. When `false`, it is saved as a draft (`DRAFT`). |
| `clientToken` | string | body | no | length 1..64; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive token that you provide to ensure that the operation completes no more than one time. If you retry a request with the same client token and the same parameters, the service returns the result of the original successful request. |

Response (`UpdatePolicyOutput`):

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

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateRule`

- Updates the specified rule. To prevent conflicting concurrent updates, provide the current `updateToken`. Use `isPublished` to publish the update or keep the rule as a draft.
- HTTP: `PATCH /rules/{ruleIdentifier}` (success 200)
- CLI: `aws network-security-manager update-rule`
- boto3: `update_rule` (client `network-security-manager`)
- IAM actions: `network-security-manager:UpdateRule`
- Idempotent

Request (`UpdateRuleInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ruleIdentifier` | string | uri | yes | length 1..1010 | The identifier of the rule. This is the rule's Amazon Resource Name (ARN). |
| `updateToken` | string | body | yes | length 36..36; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | A token used for optimistic concurrency control. Each read and write returns an `updateToken`. Provide the most recent value on your next update to detect and prevent conflicting concurrent modifications. |
| `ruleType` | [RuleType](shapes-1.md#ruletype) | body | no |  | The type of the rule. `CONFIGURATION` rules contain firewall settings, and `INSPECTION` rules contain rule groups. |
| `ruleDescription` | string | body | no | length ..256; pattern `^[a-zA-Z0-9 _.:/=+\-@]*$` | A description of the rule. |
| `configuration` | document | body | no |  | The firewall configuration for the rule, as a JSON document. The structure depends on the rule's firewall type and rule type. For an AWS WAF `INSPECTION` rule, provide an AWS WAF rule group. For an AWS WAF `CONFIGURATION` rule, provide a single web ACL setting, such as `DefaultAction` or `VisibilityConfig`; use `wafConfigDataType` to declare which setting the document contains. For the schema of each setting and complete examples, see [Writing rule configurations](https://docs.aws.amazon.com/network-security-manager/latest/devguide/what-is.html) in the AWS Network Security Manager Developer Guide. |
| `isPublished` | boolean | body | yes |  | Specifies whether to publish the resource. When `true`, the resource is saved in published (`ACTIVE`) state. When `false`, it is saved as a draft (`DRAFT`). |
| `clientToken` | string | body | no | length 1..64; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive token that you provide to ensure that the operation completes no more than one time. If you retry a request with the same client token and the same parameters, the service returns the result of the original successful request. |

Response (`UpdateRuleOutput`):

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

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateScope`

- Updates the specified scope. To prevent conflicting concurrent updates, provide the current `updateToken`. Use `isPublished` to publish the update or keep the scope as a draft.
- HTTP: `PATCH /scopes/{scopeIdentifier}` (success 200)
- CLI: `aws network-security-manager update-scope`
- boto3: `update_scope` (client `network-security-manager`)
- IAM actions: `network-security-manager:UpdateScope`
- Idempotent

Request (`UpdateScopeInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `scopeIdentifier` | string | uri | yes | length 1..1010 | The identifier of the scope. This is the scope's Amazon Resource Name (ARN). |
| `updateToken` | string | body | yes | length 36..36; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | A token used for optimistic concurrency control. Each read and write returns an `updateToken`. Provide the most recent value on your next update to detect and prevent conflicting concurrent modifications. |
| `scopeDescription` | string | body | no | length ..256; pattern `^[a-zA-Z0-9 _.:/=+\-@]*$` | A description of the scope. |
| `scopeConfiguration` | [ScopeConfiguration](shapes-1.md#scopeconfiguration) | body | no |  | The configuration that defines which accounts and resources are in scope. If you don't include this member, the scope keeps its existing configuration.<br>A new configuration can change which accounts and resources are selected, but it can't add or remove the account filter itself: a scope created for multi-account use stays multi-account, and a scope created for single-account use stays single-account. |
| `isPublished` | boolean | body | yes |  | Specifies whether to publish the resource. When `true`, the resource is saved in published (`ACTIVE`) state. When `false`, it is saved as a draft (`DRAFT`). |
| `clientToken` | string | body | no | length 1..64; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive token that you provide to ensure that the operation completes no more than one time. If you retry a request with the same client token and the same parameters, the service returns the result of the original successful request. |

Response (`UpdateScopeOutput`):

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

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateTemplate`

- Updates the specified template. To prevent conflicting concurrent updates, provide the current `updateToken`. Use `isPublished` to publish the update or keep the template as a draft.
- HTTP: `PATCH /templates/{templateIdentifier}` (success 200)
- CLI: `aws network-security-manager update-template`
- boto3: `update_template` (client `network-security-manager`)
- IAM actions: `network-security-manager:UpdateTemplate`
- Idempotent

Request (`UpdateTemplateInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `templateIdentifier` | string | uri | yes | length 1..1010 | The identifier of the template. This is the template's Amazon Resource Name (ARN). |
| `updateToken` | string | body | yes | length 36..36; pattern `^([0-9a-f]{8})-([0-9a-f]{4}-){3}([0-9a-f]{12})$` | A token used for optimistic concurrency control. Each read and write returns an `updateToken`. Provide the most recent value on your next update to detect and prevent conflicting concurrent modifications. |
| `templateDescription` | string | body | no | length ..256; pattern `^[a-zA-Z0-9 _.:/=+\-@]*$` | A description of the template. |
| `associatedRuleList` | list<[RuleReference](shapes-1.md#rulereference)> | body | no | length 1..50 | The rules associated with the template. |
| `isPublished` | boolean | body | yes |  | Specifies whether to publish the resource. When `true`, the resource is saved in published (`ACTIVE`) state. When `false`, it is saved as a draft (`DRAFT`). |
| `clientToken` | string | body | no | length 1..64; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive token that you provide to ensure that the operation completes no more than one time. If you retry a request with the same client token and the same parameters, the service returns the result of the original successful request. |

Response (`UpdateTemplateOutput`):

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

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/network-security-manager/service/2025-10-30/network-security-manager-2025-10-30.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_network-security-manager.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/network-security-manager/2025-10-30/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- 6 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/network-security-manager/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
